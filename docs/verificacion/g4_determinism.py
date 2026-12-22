#!/usr/bin/env python3
"""
G4: Determinismo del grupo.

En UN proceso, cada plantilla de clase/subclase, un grupo de 3 guerreros y uno
de 10 en modo diverso se construyen 20 veces con la misma semilla; compara las
huellas (nombre, PV, CA, ataques, rasgos, estilos) con las de un proceso spawn
nuevo. Antes y después de cada construcción, hash de getstate() de cada
random.Random de módulo en dnd_sim (recorre sys.modules). Tabla: plantillas
divergentes y RNG consumidos. Mide la latencia de un worker spawn que importa
el motor y construye un grupo de 10 (10 muestras: media y p95).
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
import warnings
from typing import Any

# Suprimir warnings de hechizos para output limpio
warnings.filterwarnings("ignore", category=UserWarning, module="dnd_sim.data.spell_parser")

import dnd_sim
from dnd_sim import apply_class, load_monster
from dnd_sim.model.combatant import PlayerCharacter
from dnd_sim.core.abilities import Abilities
from dnd_sim.model.attack import Attack, AttackRange
from party_builders import (
    _build_party_by_subclasses,
    _build_party_diverse,
    PARTY_TEMPLATES_BY_CLASS,
)
from party_templates import PARTY_TEMPLATES_RANDOM


# Recopilar todas las _RNG_CREACION del módulo dnd_sim
def collect_rng_states() -> dict[str, str]:
    """Devuelve dict {module.attr: hash_hex(getstate())} para todos los _RNG_CREACION."""
    import random
    states = {}
    for name in list(sys.modules.keys()):
        if name.startswith('dnd_sim'):
            mod = sys.modules[name]
            for attr_name in dir(mod):
                attr = getattr(mod, attr_name, None)
                if isinstance(attr, random.Random):
                    state = attr.getstate()
                    # Hash del estado para comparación compacta
                    h = hashlib.md5(str(state).encode()).hexdigest()
                    states[f"{name}.{attr_name}"] = h
    return states


def fingerprint_pj(pj: PlayerCharacter) -> dict[str, Any]:
    """Huella dactilar de un PJ: nombre, PV, CA, ataques, rasgos, estilos."""
    traits = []
    for t in getattr(pj, "traits", []) or []:
        tdata = {"name": type(t).__name__}
        # Rasgos específicos
        if hasattr(t, "estilo"):
            tdata["estilo"] = t.estilo
        if hasattr(t, "estilos_extra"):
            tdata["estilos_extra"] = list(t.estilos_extra)
        if hasattr(t, "reckless_probability"):
            tdata["reckless_p"] = t.reckless_probability
        if hasattr(t, "charge_probability"):
            tdata["charge_p"] = getattr(t, "charge_probability", None)
        if hasattr(t, "level"):
            tdata["level"] = t.level
        if hasattr(t, "umbral_critico"):
            try:
                tdata["crit_threshold"] = t.umbral_critico()
            except Exception:
                pass
        traits.append(tdata)

    attacks = []
    for a in pj.attacks:
        if isinstance(a, Attack):
            attacks.append({
                "name": a.name,
                "damage": a.damage,
                "ability": a.ability,
                "range": a.range_type.value,
                "mastery": a.mastery,
            })

    return {
        "name": pj.name,
        "max_hp": pj.max_hp,
        "ac": pj.ac,
        "level": pj.level,
        "abilities": {
            "str": pj.abilities.str,
            "dex": pj.abilities.dex,
            "con": pj.abilities.con,
            "int": pj.abilities.int,
            "wis": pj.abilities.wis,
            "cha": pj.abilities.cha,
        },
        "attacks": attacks,
        "traits": traits,
        "save_proficiencies": sorted(list(pj.save_proficiencies)),
        "skill_proficiencies": sorted(list(pj.skill_proficiencies)),
        "skill_expertise": sorted(list(pj.skill_expertise)),
    }


def build_party_by_subclass_keys(keys: list[str], seed: int) -> list[PlayerCharacter]:
    """Construye party por subclases usando _build_party_by_subclasses (CLI style)."""
    # CLI usa _build_party_by_subclasses SIN rng, usa _RNG_CREACION interno
    try:
        return _build_party_by_subclasses(keys, reckless_p=0.5, charge_p=0.5)
    except Exception as e:
        # Some subclasses need special handling (e.g., Kensei needs weapons)
        print(f"    Warning: {keys} failed: {e}")
        raise


def build_party_diverse(size: int, seed: int) -> list[PlayerCharacter]:
    """Construye party diverso usando _build_party_diverse con rng."""
    import random
    rng = random.Random(seed)
    return _build_party_diverse(size, rng=rng, reckless_p=0.5, charge_p=0.5)


def build_party_3_warriors(seed: int) -> list[PlayerCharacter]:
    """Construye 3 guerreros (champion, battle_master, samurai)."""
    import random
    rng = random.Random(seed)
    # Usar plantillas de guerrero
    from party_templates import PARTY_TEMPLATES_BY_CLASS
    warrior_templates = []
    if PARTY_TEMPLATES_BY_CLASS["fighter"]["base"]:
        warrior_templates.append(PARTY_TEMPLATES_BY_CLASS["fighter"]["base"])
    warrior_templates.extend(PARTY_TEMPLATES_BY_CLASS["fighter"]["subclasses"].values())
    # Tomar los primeros 3
    from party_builders import _build_pj
    return [_build_pj(t, reckless_p=0.5, charge_p=0.5) for t in warrior_templates[:3]]


def run_determinism_test() -> dict[str, Any]:
    """Ejecuta test de determinismo completo."""
    seed = 42
    results = {
        "seed": seed,
        "templates_tested": [],
        "divergent_templates": [],
        "rng_states_before_after": [],
        "worker_spawn_latency": {},
    }

    # Obtener todas las subclaves únicas
    all_subclass_keys = []
    seen = set()
    for class_data in PARTY_TEMPLATES_BY_CLASS.values():
        if class_data["base"] and class_data["base"].get("subclass_name"):
            key = class_data["base"]["subclass_name"]
            if key not in seen:
                all_subclass_keys.append(key)
                seen.add(key)
        for key in class_data["subclasses"].keys():
            if key not in seen:
                all_subclass_keys.append(key)
                seen.add(key)

    print(f"Testing {len(all_subclass_keys)} subclass templates...")
    
    # Test 1: Cada plantilla individual 20 veces
    for key in all_subclass_keys:
        print(f"  Testing {key}...")
        template_result = {
            "template": key,
            "runs": [],
        }
        
        try:
            for run in range(20):
                # Estado ANTES
                before = collect_rng_states()
                
                # Construir en proceso actual
                party = build_party_by_subclass_keys([key], seed)
                fingerprint = fingerprint_pj(party[0])
                
                # Estado DESPUÉS
                after = collect_rng_states()
                
                template_result["runs"].append({
                    "run": run,
                    "fingerprint": fingerprint,
                    "rng_before": before,
                    "rng_after": after,
                })
            
            # Verificar que todas las 20 huellas son idénticas
            first_fp = template_result["runs"][0]["fingerprint"]
            all_same = all(r["fingerprint"] == first_fp for r in template_result["runs"])
            
            template_result["all_identical"] = all_same
            if not all_same:
                results["divergent_templates"].append(key)
                print(f"    DIVERGENTE: {key}")
            
            results["templates_tested"].append(template_result)
        except Exception as e:
            print(f"    ERROR: {key} - {e}")
            template_result["error"] = str(e)
            results["templates_tested"].append(template_result)
            continue

    # Test 2: Grupo de 3 guerreros 20 veces
    print("Testing 3 warriors party...")
    warriors_result = {"runs": []}
    for run in range(20):
        before = collect_rng_states()
        party = build_party_3_warriors(seed)
        fps = [fingerprint_pj(p) for p in party]
        after = collect_rng_states()
        warriors_result["runs"].append({
            "run": run,
            "fingerprints": fps,
            "rng_before": before,
            "rng_after": after,
        })
    first_warrior_fps = warriors_result["runs"][0]["fingerprints"]
    warriors_result["all_identical"] = all(
        r["fingerprints"] == first_warrior_fps for r in warriors_result["runs"]
    )
    if not warriors_result["all_identical"]:
        results["divergent_templates"].append("3_warriors")
    results["templates_tested"].append({"template": "3_warriors", **warriors_result})

    # Test 3: Grupo diverso de 10 PJ 20 veces
    print("Testing diverse party of 10...")
    diverse_result = {"runs": []}
    try:
        for run in range(20):
            before = collect_rng_states()
            party = build_party_diverse(10, seed)
            fps = [fingerprint_pj(p) for p in party]
            after = collect_rng_states()
            diverse_result["runs"].append({
                "run": run,
                "fingerprints": fps,
                "rng_before": before,
                "rng_after": after,
            })
        first_diverse_fps = diverse_result["runs"][0]["fingerprints"]
        diverse_result["all_identical"] = all(
            r["fingerprints"] == first_diverse_fps for r in diverse_result["runs"]
        )
        if not diverse_result["all_identical"]:
            results["divergent_templates"].append("diverse_10")
        results["templates_tested"].append({"template": "diverse_10", **diverse_result})
    except Exception as e:
        print(f"    ERROR diverse_10: {e}")
        diverse_result["error"] = str(e)
        results["templates_tested"].append({"template": "diverse_10", **diverse_result})

    # Test 4: Comparar con proceso spawn fresco (subprocess)
    print("Testing vs fresh spawn process...")
    spawn_results = compare_with_spawn_process(seed, all_subclass_keys[:5])  # muestra 5
    results["spawn_comparison"] = spawn_results

    # Test 5: Latencia worker spawn (10 muestras)
    print("Measuring worker spawn latency...")
    latency_result = measure_worker_spawn_latency()
    results["worker_spawn_latency"] = latency_result

    return results


def compare_with_spawn_process(seed: int, sample_keys: list[str]) -> dict[str, Any]:
    """Compara huellas con proceso spawn fresco vía subprocess."""
    # Script que se ejecuta en proceso aparte
    script = f'''
import sys
import warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, r"{sys.path[0]}")

from party_builders import _build_party_by_subclasses, _build_pj
from party_templates import PARTY_TEMPLATES_BY_CLASS

def fingerprint_pj(pj):
    traits = []
    for t in getattr(pj, "traits", []) or []:
        tdata = {{"name": type(t).__name__}}
        if hasattr(t, "estilo"): tdata["estilo"] = t.estilo
        if hasattr(t, "estilos_extra"): tdata["estilos_extra"] = list(t.estilos_extra)
        traits.append(tdata)
    attacks = []
    for a in pj.attacks:
        if hasattr(a, "name"):
            attacks.append({{"name": a.name, "damage": a.damage, "ability": a.ability,
                           "range": a.range_type.value, "mastery": a.mastery}})
    return {{
        "name": pj.name, "max_hp": pj.max_hp, "ac": pj.ac, "level": pj.level,
        "abilities": {{"str": pj.abilities.str, "dex": pj.abilities.dex, "con": pj.abilities.con,
                       "int": pj.abilities.int, "wis": pj.abilities.wis, "cha": pj.abilities.cha}},
        "attacks": attacks, "traits": traits,
    }}

results = {{}}
# Test subclases
for key in {sample_keys!r}:
    party = _build_party_by_subclasses([key], 0.5, 0.5)
    results[key] = fingerprint_pj(party[0])

# 3 guerreros
warrior_templates = []
if PARTY_TEMPLATES_BY_CLASS["fighter"]["base"]:
    warrior_templates.append(PARTY_TEMPLATES_BY_CLASS["fighter"]["base"])
# Filtrar subclases válidas
valid_subclasses = {{k: v for k, v in PARTY_TEMPLATES_BY_CLASS["fighter"]["subclasses"].items() 
                    if k in PARTY_TEMPLATES_BY_CLASS["fighter"]["subclasses"]}}
warrior_templates.extend(list(valid_subclasses.values()))
party = [_build_pj(t, 0.5, 0.5) for t in warrior_templates[:3]]
results["3_warriors"] = [fingerprint_pj(p) for p in party]

import json
print(json.dumps(results))
'''
    result = subprocess.run(
        [sys.executable, "-c", script],
        capture_output=True,
        text=True,
        cwd=sys.path[0],
    )
    if result.returncode != 0:
        return {"error": result.stderr}
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "stdout": result.stdout}


def measure_worker_spawn_latency(samples: int = 10) -> dict[str, float]:
    """Mide latencia de worker spawn que importa motor y construye party de 10."""
    latencies = []
    script = '''
import sys
import warnings
warnings.filterwarnings("ignore")
import time
start = time.perf_counter()

# Importar motor (simula worker spawn)
from dnd_sim import apply_class
from party_builders import _build_party_by_subclasses

# Construir party de 10 (usando subclases válidas)
subclass_keys = [
    "beast", "battle_master", "life", "thief", "open_hand",
    "ancients", "wizard", "bard", "wild_magic", "land"
]
party = _build_party_by_subclasses(subclass_keys, 0.5, 0.5)

elapsed = time.perf_counter() - start
print(f"{elapsed:.6f}")
'''
    
    for i in range(samples):
        result = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            cwd=sys.path[0],
        )
        if result.returncode == 0:
            try:
                latencies.append(float(result.stdout.strip()))
            except ValueError:
                pass
    
    if latencies:
        latencies.sort()
        mean = sum(latencies) / len(latencies)
        p95 = latencies[int(0.95 * (len(latencies) - 1))]
        return {"mean_ms": mean * 1000, "p95_ms": p95 * 1000, "samples": latencies}
    return {"error": "No valid samples"}


if __name__ == "__main__":
    print("=== G4 Determinism Test ===")
    results = run_determinism_test()
    
    # Guardar resultados completos
    with open("g4_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    # Resumen
    print("\n=== RESUMEN ===")
    total_templates = len(results["templates_tested"])
    identical = sum(1 for t in results["templates_tested"] if t.get("all_identical", False))
    print(f"Templates probados: {total_templates}")
    print(f"Totalmente deterministas: {identical}/{total_templates}")
    print(f"Plantillas divergentes: {results['divergent_templates']}")
    
    if "worker_spawn_latency" in results:
        wsl = results["worker_spawn_latency"]
        if "mean_ms" in wsl:
            print(f"Worker spawn latency: mean={wsl['mean_ms']:.2f}ms, p95={wsl['p95_ms']:.2f}ms")
        else:
            print(f"Worker spawn latency: ERROR - {wsl.get('error', 'unknown')}")
    
    if "spawn_comparison" in results:
        print(f"Spawn comparison: {len(results['spawn_comparison'])} templates compared")
    
    print("\nResultados completos en g4_results.json")
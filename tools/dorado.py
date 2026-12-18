"""Comparación dorada (paso O0 del plan): red de seguridad del RNG.

Guarda o compara las estadísticas completas de tres combates generales y
uno por cada subclase registrada, con semilla fija. Cualquier refactor que
cambie el orden de consumo de RNG altera la salida y `--comparar` lo detecta.

Uso:
    python tools/dorado.py --guardar    # crea tools/dorado.json
    python tools/dorado.py --comparar   # imprime OK o la primera diferencia

Sin red: los monstruos salen de `cache/` (ya descargados).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import sys
import warnings

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter  # noqa: E402
from dnd_sim.data.loader import load_monster  # noqa: E402
from dnd_sim.engine.stats import simulate  # noqa: E402
from dnd_sim.rules.classes.base import CLASSES, apply_class  # noqa: E402
from party_templates import PARTY_TEMPLATES  # noqa: E402

# Avisos de datos sin efecto (hechizos ignorados etc.) ensucian la salida.
warnings.filterwarnings("ignore")

# Windows usa cp932 en consola y los DEBUG con 'ú' tumban el proceso
# (y los workers de multiprocessing heredan esa codificación).
for _salida in (sys.stdout, sys.stderr):
    if hasattr(_salida, "reconfigure"):
        _salida.reconfigure(encoding="utf-8", errors="replace")

RUTA_JSON = RAIZ / "tools" / "dorado.json"
N = 300  # combates por escenario: suficiente y rápido (~segundos)

# Escenarios generales: bárbaro, lanzador (EK) y legendario con guarida.
# La matriz de subclases se añade automáticamente desde el registro.
ESCENARIOS = {
    "barbaro_vs_gladiador": {"seed": 12345, "party": ["Bárbaro"], "monster": "gladiator"},
    "ek_vs_ogro": {"seed": 67890, "party": ["Guerrero"], "monster": "ogre"},
    "grupo_vs_lich": {"seed": 24680, "party": ["Guerrero", "Bárbaro"], "monster": "lich"},
    # Monk base (sin subclase) nivel 5 y 20
    "monk_base_5": {"seed": 42, "party": ["Monje"], "monster": "ogre", "level": 5},
    "monk_base_20": {
        "seed": 123,
        "party": ["Monje"],
        "monster": "gladiator",
        "level": 20,
        "extra_monsters": ["ogre"],
    },
}


def _escenarios_subclases() -> dict[str, dict]:
    """Crea una entrada dorada por cada subclase registrada.

    Storm Herald tiene tres claves de registro para sus entornos; se toma
    Desert como configuración representativa de esa única subclase.
    Kensei se omite porque tiene escenario personalizado con armas kensei.
    Long Death se omite porque tiene escenario personalizado con área y aliados.
    Mercy se omite porque tiene escenario personalizado con aliados para curaciones.
    Open Hand se omite porque tiene escenario personalizado con Flurry y
    Quivering Palm.
    Shadow se omite porque tiene escenario personalizado con Shadow Step,
    Improved Shadow Step y Cloak of Shadows.
    Sun Soul se omite porque tiene escenario personalizado con Radiant Sun
    Bolt, Searing Arc Strike, Searing Sunburst y Sun Shield.
    """
    escenarios: dict[str, dict] = {}
    vistos: set[tuple[str, str]] = set()
    # Marcar Kensei, Long Death, Mercy, Open Hand, Shadow, Sun Soul,
    # Drunken Master y Elements como ya vistos para saltar su generación automática
    vistos.add(("monk", "kensei"))
    vistos.add(("monk", "long_death"))
    vistos.add(("monk", "mercy"))
    vistos.add(("monk", "open_hand"))
    vistos.add(("monk", "shadow"))
    vistos.add(("monk", "sun_soul"))
    vistos.add(("monk", "drunken_master"))
    vistos.add(("monk", "elements"))
    # Arcana Domain, Forge Domain, Order Domain, Trickery Domain, Twilight Domain,
    # War Domain requieren parámetros especiales y tienen escenarios personalizados;
    # saltar generación automática
    vistos.add(("cleric", "arcana"))
    vistos.add(("cleric", "forge"))
    vistos.add(("cleric", "order"))
    vistos.add(("cleric", "trickery"))
    vistos.add(("cleric", "twilight"))
    vistos.add(("cleric", "war"))
    for clase, definicion in sorted(CLASSES.items()):
        for clave, _subclase in sorted(definicion.subclasses.items()):
            grupo = "storm_herald" if clave.startswith("storm_herald_") else clave
            identidad = (clase, grupo)
            if identidad in vistos:
                continue
            vistos.add(identidad)
            nombre = f"subclase_{clase}_{grupo}"
            digest = hashlib.sha256(nombre.encode("utf-8")).digest()
            semilla = int.from_bytes(digest[:4], "big")
            clave_registro = "storm_herald_desert" if grupo == "storm_herald" else clave
            escenarios[nombre] = {
                "class_name": clase,
                "subclass_name": clave_registro,
                "seed": semilla,
                "monster": "gladiator",
            }
    # Escenario extra del Inquisitive a nivel 17: cubre Insightful
    # Fighting y Eye for Weakness (el de registro usa el nivel de la
    # plantilla del Pícaro).
    escenarios["subclase_rogue_inquisitive_17"] = {
        "class_name": "rogue",
        "subclass_name": "inquisitive",
        "seed": 20201117,
        "monster": "gladiator",
        "level": 17,
    }
    # Escenario extra del Mastermind a nivel 13: añade un segundo monstruo
    # para que Misdirection tenga candidatos a cobertura en el combate.
    escenarios["subclase_rogue_mastermind_13"] = {
        "class_name": "rogue",
        "subclass_name": "mastermind",
        "seed": 20201213,
        "monster": "gladiator",
        "level": 13,
        "extra_monsters": ["ogre"],
    }
    # Escenario extra del Phantom a nivel 17: dos enemigos dan segundo
    # objetivo a Wails y muertes para crear trinkets.
    escenarios["subclase_rogue_phantom_17"] = {
        "class_name": "rogue",
        "subclass_name": "phantom",
        "seed": 20211217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
    }
    # Escenario extra del Scout a nivel 17: dos enemigos y un aliado para
    # Ambush Master y Sudden Strike.
    escenarios["subclase_rogue_scout_17"] = {
        "class_name": "rogue",
        "subclass_name": "scout",
        "seed": 20221217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20221218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Soulknife a nivel 17: dos enemigos y un aliado
    # para hojas psiquicas, Homing Strikes y Rend Mind.
    escenarios["subclase_rogue_soulknife_17"] = {
        "class_name": "rogue",
        "subclass_name": "soulknife",
        "seed": 20231217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20231218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Swashbuckler a nivel 17: dos enemigos y un
    # aliado para Rakish Audacity («a solas» y con companero), Panache
    # (desventaja contra otros y fin por ataque aliado) y Master Duelist.
    escenarios["subclase_rogue_swashbuckler_17"] = {
        "class_name": "rogue",
        "subclass_name": "swashbuckler",
        "seed": 20241217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20241218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Thief a nivel 17: dos enemigos y un aliado para
    # Golpe Furtivo con cobertura, Panache no aplica y el segundo turno
    # de Thief's Reflexes en la ronda 1.
    escenarios["subclase_rogue_thief_17"] = {
        "class_name": "rogue",
        "subclass_name": "thief",
        "seed": 20251217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20251218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Ascendant Dragon a nivel 17: dos enemigos y un
    # aliado para Breath of the Dragon (área), Aspect of the Wyrm (aura
    # con aliados/enemigos), Explosive Fury y Augment Breath.
    escenarios["subclase_monk_ascendant_dragon_17"] = {
        "class_name": "monk",
        "subclass_name": "ascendant_dragon",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Astral Self a nivel 17: dos enemigos y un
    # aliado para Arms (explosión + golpes Sab/Fuerza), Visage/Body
    # (aura con Deflect Energy, Empowered Arms), Awakened (+2 CA,
    # Astral Barrage 3 golpes).
    escenarios["subclase_monk_astral_self_17"] = {
        "class_name": "monk",
        "subclass_name": "astral_self",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Kensei a nivel 17: dos enemigos y un aliado
    # para Kensei Weapons (melee + ranged), Agile Parry, Kensei's Shot,
    # One with the Blade (Magic Kensei Weapons + Deft Strike),
    # Sharpen the Blade, Unerring Accuracy.
    escenarios["subclase_monk_kensei_17"] = {
        "class_name": "monk",
        "subclass_name": "kensei",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
        "kensei_weapons": ("Espada kensei", "Arco kensei"),
        "attacks": [
            ("Espada kensei", "1d8", "dex", "melee"),
            ("Arco kensei", "1d8", "dex", "ranged"),
        ],
    }
    # Escenario extra del Long Death a nivel 17: dos enemigos y un aliado
    # para Touch of Death (PG temporales), Hour of Reaping (área con aliados),
    # Mastery of Death (supervivencia), Touch of the Long Death (necrótico).
    escenarios["subclase_monk_long_death_17"] = {
        "class_name": "monk",
        "subclass_name": "long_death",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Mercy a nivel 17: dos enemigos y un aliado
    # para Hand of Harm (necrótico), Hand of Healing (curación a aliado
    # herido en combate), Flurry of Healing and Harm (sustitución
    # masiva de golpes por curaciones y Hand of Harm gratis),
    # Physician's Touch (Poisoned + fin de condiciones).
    escenarios["subclase_monk_mercy_17"] = {
        "class_name": "monk",
        "subclass_name": "mercy",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Open Hand a nivel 17: dos enemigos y un aliado
    # para Open Hand Technique (Topple en Flurry), Wholeness of Body
    # (curación propia), y Quivering Palm (inicio y fin de vibraciones).
    escenarios["subclase_monk_open_hand_17"] = {
        "class_name": "monk",
        "subclass_name": "open_hand",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Shadow a nivel 17: dos enemigos y un aliado
    # para Shadow Step (ventaja en ataque melee), Improved Shadow Step
    # (1 PF, golpe inmediato con ventaja), Cloak of Shadows (Invisible
    # persistente + Shadow Flurry), Partially Incorporeal (dato).
    escenarios["subclase_monk_shadow_17"] = {
        "class_name": "monk",
        "subclass_name": "shadow",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Sun Soul a nivel 17: dos enemigos y un aliado
    # para Radiant Sun Bolt (ataques a distancia), Searing Arc Strike
    # (cono Burning Hands), Searing Sunburst (esfera 20 ft) y Sun Shield
    # (reacción daño radiante).
    escenarios["subclase_monk_sun_soul_17"] = {
        "class_name": "monk",
        "subclass_name": "sun_soul",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Drunken Master a nivel 17: tres enemigos y un
    # aliado para Redirect Attack (fallo cuerpo a cuerpo), Drunkard's Luck
    # (cancelar desventaja) e Intoxicated Frenzy (hasta 6 golpes a
    # criaturas distintas).
    escenarios["subclase_monk_drunken_master_17"] = {
        "class_name": "monk",
        "subclass_name": "drunken_master",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre", "ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Warrior of the Elements a nivel 17: tres enemigos
    # y un aliado para Elemental Attunement (activación inicio turno),
    # Elemental Burst (esfera, 3 dados, mitad si supera), Elemental Epitome
    # (Damage Resistance + Empowered Strikes 1/turno) y Destructive Stride
    # (Step of the Wind gratis + daño a enemigos en área).
    escenarios["subclase_monk_elements_17"] = {
        "class_name": "monk",
        "subclass_name": "elements",
        "seed": 20261217,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre", "ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Arcane Trickster a nivel 17: dos enemigos
    # (uno lanzador: lich) y un aliado para Spell Thief.
    escenarios["subclase_rogue_arcane_trickster_17"] = {
        "class_name": "rogue",
        "subclass_name": "arcane_trickster",
        "seed": 20261217,
        "monster": "lich",
        "level": 17,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261218,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Forge Domain a nivel 17: Clérigo Forge con armadura
    # pesada, campeón aliado, contra gladiador, ogro, stone-golem (armadura
    # metálica para Heat Metal) y adult-red-dragon (fuego para probar
    # inmunidad Saint of Forge and Fire).
    escenarios["subclase_cleric_forge_17"] = {
        "class_name": "cleric",
        "subclass_name": "forge",
        "seed": 20261208,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre", "stone-golem", "adult-red-dragon"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261209,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Order Domain a nivel 17: Clérigo Order con campeón
    # aliado y segundo aliado con arma (para Voice of Authority y Order's Wrath).
    # Enemigos: gladiador, ogro, goblin-boss (humanoid para Hold Person) y
    # otro no inmune a Encantado (para Order's Demand).
    escenarios["subclase_cleric_order_17"] = {
        "class_name": "cleric",
        "subclass_name": "order",
        "seed": 20261209,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre", "goblin-boss", "wolf"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261210,
                "level": 17,
            },
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261211,
                "level": 17,
            },
        ],
    }
    # Escenario extra del Trickery Domain a nivel 17: Clérigo Trickery con
    # Invoke Duplicity (4 duplicados, Ventaja en ataques de hechizo),
    # Cloak of Shadows (Invisible 2 rondas con breaks), Mirror Image
    # (75% miss chance) y Blink (50% miss + etéreo).
    # Enemigos: gladiador, ogro, gargoyle (elemental para probar miss chances
    # en ataques de área) y un aliado campeón.
    escenarios["subclase_cleric_trickery_17"] = {
        "class_name": "cleric",
        "subclass_name": "trickery",
        "seed": 20261209,
        "monster": "gladiator",
        "level": 17,
        "extra_monsters": ["ogre", "gargoyle"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261212,
                "level": 17,
            }
        ],
    }
    # Escenario extra del Drakewarden a nivel 5: drake Small, sin aliento,
    # Infused Strikes, órdenes Bonus Action.
    escenarios["subclase_ranger_drakewarden_5"] = {
        "class_name": "ranger",
        "subclass_name": "drakewarden",
        "seed": 20261213,
        "monster": "gladiator",
        "level": 5,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261214,
                "level": 5,
            }
        ],
    }
    # Escenario extra del Drakewarden a nivel 11: drake Medium, aliento 8d6,
    # Infused Strikes, Drake's Breath, órdenes Bonus Action.
    escenarios["subclase_ranger_drakewarden_11"] = {
        "class_name": "ranger",
        "subclass_name": "drakewarden",
        "seed": 20261213,
        "monster": "gladiator",
        "level": 11,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261214,
                "level": 11,
            }
        ],
    }
    # Escenario extra del Drakewarden a nivel 15: drake Large, aliento 10d6,
    # Infused Strikes, Drake's Breath, Reflexive Resistance, Empowered Bite.
    escenarios["subclase_ranger_drakewarden_15"] = {
        "class_name": "ranger",
        "subclass_name": "drakewarden",
        "seed": 20261213,
        "monster": "gladiator",
        "level": 15,
        "extra_monsters": ["ogre"],
        "extra_allies": [
            {
                "class_name": "fighter",
                "subclass_name": "champion",
                "seed": 20261214,
                "level": 15,
            }
        ],
    }
    return escenarios


ESCENARIOS.update(_escenarios_subclases())


def _combatientes(nombre_party: list[str], monstruo: str) -> list:
    """PJ de `main.PARTY_TEMPLATES` por nombre + monstruo de cache."""
    import main  # importa la CLI aquí para no arrastrar sus avisos

    por_nombre = {t["name"]: t for t in main.PARTY_TEMPLATES}
    pjs = []
    for nombre in nombre_party:
        por_nombre[nombre]
        # _build_party construye de la plantilla 0..n-1; para elegir por
        # nombre reconstruimos solo esa entrada.
        idx = [t["name"] for t in main.PARTY_TEMPLATES].index(nombre)
        pjs.append(main._build_party(idx + 1)[idx])
    pjs.append(load_monster(monstruo))
    return pjs


def _combatiente_subclase(escenario: dict) -> object:
    """Construye el combatiente de una subclase con RNG de creación explícito."""

    from party_templates import PARTY_TEMPLATES_BY_CLASS

    clase = escenario["class_name"]
    subclass_name = escenario["subclass_name"]

    # Buscar plantilla base y subclase
    if clase in PARTY_TEMPLATES_BY_CLASS:
        class_data = PARTY_TEMPLATES_BY_CLASS[clase]
        plantilla_base = class_data.get("base")
        plantilla_subclass = class_data.get("subclasses", {}).get(subclass_name)

        if plantilla_subclass is not None:
            plantilla = plantilla_subclass
            plantilla_nombre = plantilla["name"]
            perfil_especifico = True
        elif plantilla_base is not None:
            plantilla = plantilla_base
            plantilla_nombre = plantilla["name"]
            perfil_especifico = True
        else:
            plantilla = None
            plantilla_nombre = clase
            perfil_especifico = False
    else:
        # Fallback a búsqueda en PARTY_TEMPLATES plano
        plantilla_nombre = {
            "barbarian": "Bárbaro",
            "fighter": "Guerrero",
            "rogue": "Pícaro",
            "monk": "Monje",
            "cleric": "Clérigo",
        }.get(clase)
        plantilla = None
        if plantilla_nombre is not None:
            plantilla = next(
                (t for t in PARTY_TEMPLATES if t["name"] == plantilla_nombre),
                None,
            )
        else:
            plantilla = next(
                (t for t in PARTY_TEMPLATES if t.get("class_name") == clase),
                None,
            )
        perfil_especifico = plantilla is not None
        if plantilla is None:
            plantilla = PARTY_TEMPLATES[0]
            plantilla_nombre = clase

    habilidades = plantilla.get("skill_proficiencies", ()) if perfil_especifico else ()
    # Usar ataques personalizados del escenario si existen, sino los de la plantilla
    ataques_datos = escenario.get("attacks", plantilla.get("attacks", []))
    ataques = [
        Attack(
            datos[0],
            datos[1],
            ability=datos[2],
            range_type=AttackRange(datos[3] if len(datos) > 3 else "melee"),
        )
        for datos in ataques_datos
    ]
    pj = PlayerCharacter(
        name=f"{plantilla_nombre} [{escenario['subclass_name']}]",
        max_hp=plantilla["max_hp"],
        ac=plantilla["ac"],
        level=escenario.get("level", plantilla["level"]),
        save_proficiencies=set(
            plantilla.get("save_proficiencies", ()) if perfil_especifico else ()
        ),
        skill_proficiencies=set(habilidades),
        skill_expertise=set(plantilla.get("skill_expertise", ()) if perfil_especifico else ()),
        abilities=Abilities(**plantilla["abilities"]),
        attacks=ataques,
    )
    subclase = CLASSES[clase].subclasses[escenario["subclass_name"]]
    extras: dict = {"rng": random.Random(escenario["seed"] ^ 0xC1A55)}
    # Pasar kensei_weapons si el escenario lo especifica
    if "kensei_weapons" in escenario:
        extras["kensei_weapons"] = escenario["kensei_weapons"]
    if subclase.spellcasting is not None:
        from dnd_sim.data.class_spells import load_class_spell_list

        extras["lista"] = load_class_spell_list(
            subclase.spellcasting.lista_clase,
            nivel_lanzador=plantilla["level"],
        )
    apply_class(
        pj,
        clase,
        escenario["subclass_name"],
        skills=habilidades,
        level=escenario.get("level", plantilla["level"]),
        **extras,
    )
    return pj


def reseed_creation_rngs(seed: int) -> None:
    """Reseeda los 37 _RNG_CREACION de módulo para que la construcción sea
    determinista e independiente del orden de escenarios.

    Descubre instancias dinámicamente en sys.modules para no romper si se
    añaden/quitan subclases.
    """
    import sys

    rng = random.Random(seed)
    for mod in sys.modules.values():
        val = getattr(mod, "_RNG_CREACION", None)
        if isinstance(val, random.Random):
            val.seed(rng.getrandbits(64))


def _simular_escenario(par: tuple[str, dict]) -> tuple[str, dict]:
    """Ejecuta un escenario completo (construcción + simulación) en worker.

    Se llama desde ProcessPoolExecutor. Recibe (nombre, escenario).
    """
    nombre, esc = par
    reseed_creation_rngs(esc["seed"])
    if "subclass_name" in esc:
        combatientes = [_combatiente_subclase(esc), load_monster(esc["monster"])]
        for extra in esc.get("extra_monsters", ()):
            combatientes.append(load_monster(extra))
        for extra in esc.get("extra_allies", ()):
            combatientes.append(_combatiente_subclase(extra))
    else:
        combatientes = _combatientes(esc["party"], esc["monster"])
    return nombre, simulate(combatientes, n=N, seed=esc["seed"])


def calcular() -> dict:
    # Paralelo: construcción+simulación por escenario en ProcessPoolExecutor.
    # reseed_creation_rngs() hace la construcción determinista e independiente
    # del orden; cada worker recibe su semilla vía el escenario.
    # max_workers=8 evita presión de memoria (116 escenarios × 300 combates).
    import os
    from concurrent.futures import ProcessPoolExecutor

    workers = min(8, os.cpu_count() or 8)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return dict(pool.map(_simular_escenario, ESCENARIOS.items(), chunksize=4))


def _primera_diferencia(esperado: dict, actual: dict, camino: str = "") -> str | None:
    """Devuelve la ruta de la primera diferencia o None si son iguales."""
    if isinstance(esperado, dict) and isinstance(actual, dict):
        for clave in sorted(set(esperado) | set(actual)):
            sub = f"{camino}.{clave}" if camino else str(clave)
            if clave not in esperado:
                return f"{sub}: solo en la salida nueva"
            if clave not in actual:
                return f"{sub}: falta en la salida nueva"
            dif = _primera_diferencia(esperado[clave], actual[clave], sub)
            if dif:
                return dif
        return None
    if isinstance(esperado, list) and isinstance(actual, list):
        if len(esperado) != len(actual):
            return f"{camino}: longitudes {len(esperado)} != {len(actual)}"
        for i, (a, b) in enumerate(zip(esperado, actual, strict=False)):
            dif = _primera_diferencia(a, b, f"{camino}[{i}]")
            if dif:
                return dif
        return None
    if esperado != actual:
        return f"{camino}: {esperado!r} != {actual!r}"
    return None


def guardar() -> int:
    datos = calcular()
    RUTA_JSON.write_text(
        json.dumps(datos, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8"
    )
    print(f"OK guardado {RUTA_JSON.relative_to(RAIZ)} ({len(datos)} escenarios, n={N})")
    return 0


def comparar() -> int:
    if not RUTA_JSON.exists():
        print(
            "FALTA: tools/dorado.json no existe; ejecuta --guardar antes de tocar código fuente.",
            file=sys.stderr,
        )
        return 1
    esperado = json.loads(RUTA_JSON.read_text(encoding="utf-8"))
    actual = calcular()
    dif = _primera_diferencia(esperado, actual)
    if dif is None:
        print("OK")
        return 0
    print(f"DIFF: {dif}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument(
        "--guardar", action="store_true", help="guarda la referencia en tools/dorado.json"
    )
    grupo.add_argument("--comparar", action="store_true", help="repite y compara con la referencia")
    args = parser.parse_args()
    return guardar() if args.guardar else comparar()


if __name__ == "__main__":
    raise SystemExit(main())

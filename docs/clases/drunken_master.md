# Way of the Drunken Master (Xanathar's Guide to Everything)

## Resumen

Implementación de la subclase **Way of the Drunken Master** para el Monje PHB 2024, adaptada de las reglas 2014 (XGE).

- **Fuente**: Xanathar's Guide to Everything
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Bonus Proficiencies + Drunken Technique

**Bonus Proficiencies** (DATO)
- Competencia en **Performance** (Performance): se registra en `apply_drunken_master`.
- Competencia en **herramientas de cervecero** (brewer's supplies): dato sin efecto (no hay modelo de herramientas/artesanía).

**Drunken Technique** (DATO)
- Al usar Flurry of Blows: beneficio de Disengage + 10 ft velocidad hasta fin de turno.
- Todo es movimiento; sin efecto en el simulador (sin posiciones).

---

### Nivel 6 — Tipsy Sway

**Leap to Your Feet** (DATO)
- Levantarse Prone cuesta 5 ft en vez de mitad de velocidad.
- Dato sin efecto (sin movimiento/posiciones).

**Redirect Attack** (EFECTO)
- **Reacción**, coste: **1 PF**.
- **Disparador**: una criatura **FALLA** al Monje con tirada de ataque **cuerpo a cuerpo** (arma o hechizo).
- **Efecto**: el ataque **IMPACTA** a otra criatura distinta del atacante, que el Monje vea a ≤5 ft.
- **Candidatos**: enemigos del Monje distintos del atacante (usa `valid_targets` como proxy para "ve" y ≤5 ft; sin posiciones, todos los hostiles cuentan). Aliados fuera.
- **Ofrecimiento**: solo si hay ≥1 candidato y ≥1 PF. Objetivo: `pick` uniforme.
- **Resolución**: impacto **automático** (no crítico), daño normal del ataque original contra el nuevo objetivo, pasa por resistencias/inmunidades/vulnerabilidades.
- **Efectos al impactar** (veneno, agarrar, etc.): **NO** se aplican (motor no los separa sin cambiar RNG).
- **No se vuelve a tirar el ataque** ni se activan reacciones del nuevo objetivo.
- **Comparte reacción** con Deflect Attacks (nivel 3+): una sola reacción por ronda. Si ambos aplican al mismo fallo, `pick` uniforme entre "deflect", "redirect", "ninguno". En la práctica, Deflect Attacks dispara en IMPACTO y Redirect Attack en FALLO, así que no compiten por el mismo evento, pero comparten el pool de reacción por ronda.

---

### Nivel 11 — Drunkard's Luck

**Drunkard's Luck** (EFECTO)
- Cuando el Monje hace una **prueba de característica**, **tirada de ataque** o **salvación** y tiene **desventaja neta** en esa tirada, puede gastar **2 PF** para **cancelar la desventaja** en ESA tirada.
- **Ofrecimiento**: solo si la tirada tiene desventaja neta (sin fuentes de ventaja que la compensen) y hay ≥2 PF.
- Si ventaja y desventaja se anulan (modo NORMAL), **no se ofrece** (decisión de diseño).
- **Decisión**: `pick` uniforme; sin RNG si no hay desventaja o PF.
- **Resultado**: la tirada se hace en modo NORMAL (sin desventaja).
- **Aplica a**: ataques, salvaciones y pruebas del propio Monje.
- **Implementación**: hook `cancel_disadvantage` en `attack_modifiers`, `save_modifiers`, `check_modifiers`. Limpia `disadvantage_sources` si decide usarlo.

---

### Nivel 17 — Intoxicated Frenzy

**Intoxicated Frenzy** (EFECTO)
- Al usar **Flurry of Blows**, el Monje puede hacer hasta **TRES golpes adicionales** (máx **6 golpes total**: 3 base nivel 10+ + 3 adicionales), siempre que **CADA golpe vaya a criatura distinta** ese turno.
- **Coste**: el mismo 1 PF de Flurry of Blows; Frenzy no añade coste.
- **Disponibilidad**: variante de Flurry; se ofrece solo si hay **MÁS enemigos vivos que golpes base** (nivel 17: base = 3, así que ≥4 enemigos).
- **Decisión**: con variante disponible, `pick` uniforme entre "Flurry normal" y "Flurry con Frenzy".
- **En Frenzy**: cada golpe a enemigo distinto (`pick` uniforme sin repetición), número de golpes = `min(6, enemigos vivos distintos)`.
- **Cada golpe**: golpe sin armas normal; Stunning Strike sigue 1/turno.
- **Punto de extensión**: `get_flurry_variant(actor, ctx, rng)` devuelve dict con `max_attacks`, `distinct_targets`, `cost_pf_extra`, `enemies_pool`. Otras subclases pueden sobrescribir.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Bonus Proficiencies | Performance registrada; herramientas dato sin efecto |
| Drunken Technique | Movimiento → dato sin efecto |
| Leap to Your Feet | Movimiento → dato sin efecto |
| Redirect Attack | Reacción a FALLO melee; `valid_targets` para candidatos; impacto auto, daño normal, sin críticos, sin efectos al impactar; comparte reacción con Deflect Attacks |
| Drunkard's Luck | Cancela desventaja neta en ataques/salvaciones/pruebas; 2 PF; hook `cancel_disadvantage`; no se ofrece si ventaja anula desventaja |
| Intoxicated Frenzy | Variante de Flurry; máx 6 golpes a objetivos distintos; `pick` normal vs frenzy; punto de extensión `get_flurry_variant` |

---

## DUDAS DE REGLA

1. **Redirect Attack — efectos al impactar**: El texto original dice "the attack hits... and deals damage". No está claro si efectos secundarios (veneno, agarrar) viajan con el ataque redirigido. **Decisión**: NO se aplican (motor no separa daño de efectos al impactar sin cambiar RNG).

2. **Redirect Attack — daño del ataque original**: El ataque falló, así que no se tiró daño. En reglas, el ataque redirigido "hace su daño normal". **Simulación**: se tira el daño del arma del atacante (primer melee encontrado). **Limitación**: el motor no pasa el ataque original al hook `_reaccionar_al_fallo`.

3. **Drunkard's Luck — desventaja neta vs compensada**: Si hay ventaja y desventaja que se anulan (modo NORMAL), **no se ofrece** el rasgo. **Decisión de diseño** (más conservadora que "ofrecer si hay desventaja bruta").

4. **Intoxicated Frenzy — "total de cinco" vs 6 golpes**: Texto original (2014) parte de Flurry de 2 golpes → "total de cinco". En 2024 Flurry base es 3 (nivel 10+). **Decisión confirmada por maintainer**: máx 6 golpes (3 base + 3 adicionales), lectura literal.

---

## Puntos de extensión

### `get_flurry_variant` (nivel 17 Drunken Master)

Punto de extensión para **variantes de Flurry of Blows**. Permite a subclases modificar:
- Número máximo de golpes (`max_attacks`)
- Política de objetivos distintos (`distinct_targets`)
- Coste extra en PF (`cost_pf_extra`)
- Pool de enemigos (`enemies_pool`)

```python
def get_flurry_variant(self, actor: Any, ctx: Any, rng: Any) -> dict | None:
    return {
        "max_attacks": 6,
        "distinct_targets": True,
        "cost_pf_extra": 0,
        "enemies_pool": [...]
    }
```

El motor (`FlurryOfBlowsAction.execute`) consulta este método en todos los traits del actor. Si devuelve dict no-None, usa la variante.

---

## Tests

Archivo: `tests/clases/monk/test_drunken_master.py`

Cubre:
- Registro y ValueError por nivel/clase
- Datos de nivel 3 y 6 (Bonus Proficiencies, Drunken Technique, Leap to Your Feet)
- Redirect Attack: coste PF, solo melee, candidatos, impacto auto, compartir reacción
- Drunkard's Luck: 2 PF, cancela desventaja neta en ataque/salvación/prueba, no si ventaja compensa, no sin PF
- Intoxicated Frenzy: solo con > enemigos que golpes base, máx 6, objetivos distintos
- Reproducibilidad: combate completo con semilla fija
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/drunken_master.py`
- `tests/clases/monk/test_drunken_master.py`
- `docs/clases/drunken_master.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: DrunkenMasterFeatures, apply_drunken_master)
- `dnd_sim/rules/classes/monk/actions.py` (FlurryOfBlowsAction: punto de extensión `get_flurry_variant`)
- `dnd_sim/rules/roll_modifiers.py` (hooks `cancel_disadvantage` en `attack_modifiers`, `save_modifiers`, `check_modifiers`)
- `TODO.md` (plan O30 + subclases pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_drunken_master.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O30a: plan de Drunken Master y reconocimiento`
- `O30b: esqueleto de Drunken Master y datos de nivel 3 y 6`
- `O30c: Redirect Attack`
- `O30d: Drunkard's Luck`
- `O30e: Intoxicated Frenzy`
- `O30f: cierre de Drunken Master`
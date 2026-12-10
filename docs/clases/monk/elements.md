# Warrior of the Elements (PHB 2024)

## Resumen

Implementación de la subclase **Warrior of the Elements** para el Monje PHB 2024.

- **Fuente**: Player's Handbook 2024, p. 106
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF); CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Elemental Attunement

**Activación** (EFECTO)
- Al **INICIO DE SU TURNO** (hook `on_turn_start`), cuesta **1 PF**.
- Solo si no está ya activo y hay ≥1 PF.
- `pick` uniforme entre activar o no.
- Dura **100 rondas** (10 min) o hasta que el Monje queda **Incapacitado**.
- Mismo patrón de estado temporal que Ascendant Dragon (O28) y Astral Self (O29).

**Mientras está activo:**

| Letra | Rasgo | Tipo | Detalles |
|-------|-------|------|----------|
| a) | **Reach** | DATO | Alcance de golpes sin armas +10 ft. Sin posiciones → sin efecto. |
| b) | **Elemental Strikes** | EFECTO | Al impactar con golpe sin armas, puede hacer que su daño sea **ácido, frío, fuego, rayo o trueno** en lugar del tipo normal. Entra en la decisión ÚNICA de tipo del golpe sin armas (punto de extensión "tipos alternativos del golpe sin armas" de O28): alternativas = tipo normal, los 5 elementales, y **Force** si Empowered Strikes del Monk base (nivel 6) ya está disponible. Una sola `pick` por golpe; sin RNG si todas son equivalentes contra el objetivo. Solo golpes sin armas. |
| c) | **Empuje/atracción** | DATO | Cuando el daño es de uno de los 5 tipos elementales, puede forzar una salvación de Fuerza del objetivo (CD de PF); si falla, lo mueve hasta 10 ft hacia él o alejándolo. Es movimiento → sin efecto. |

**Manipulate Elements** (DATO)
- Conoce el conjuro **Elementalism** (Sabiduría como característica).
- No tiene efecto en combate. No se añade a las listas de hechizos de PJ.

---

### Nivel 6 — Elemental Burst

**EFECTO** (Magic action)
- Es una **acción normal** (NO es un conjuro: no pasa por Spellcasting, no se puede contrarrestar, no dispara reacciones de hechizo).
- Cuesta **2 PF** y se ofrece solo con ≥2 PF y al menos un enemigo elegible.
- Elige un punto a ≤120 ft y crea una **esfera de 20 ft de radio**.
- Elige un tipo elemental con `pick` uniforme (ácido, frío, fuego, rayo, trueno).
- Cada enemigo que devuelva la política de `area.py` hace **salvación de Destreza** contra la CD de PF:
  - Fallo: recibe daño de ese tipo igual a **3 tiradas del dado de Artes Marciales**.
  - Éxito: **la mitad**.
- El daño pasa por el flujo normal de daño (resistencias, inmunidades, vulnerabilidades).
- **Decisión**: es una opción más de la **ACCIÓN del turno** (junto a Atacar y las demás): `pick` uniforme entre las acciones disponibles, como hacen las otras acciones de PJ. No requiere Elemental Attunement activo.
- No consume el golpe adicional ni el Flurry (son acción adicional).
- Patrón de explosión con salvación y mitad: **Breath of the Dragon** (O28c).

---

### Nivel 11 — Stride of the Elements

**DATO**
- Mientras Elemental Attunement está activo, tiene **velocidad de vuelo y de nado** iguales a su velocidad.
- Sin posiciones → sin efecto.

---

### Nivel 17 — Elemental Epitome

Mientras Elemental Attunement esté activo, además obtiene:

#### Damage Resistance (EFECTO)
- **Resistencia a UNO de los cinco tipos elementales**.
- Al inicio de **cada uno de sus turnos** (y en el turno en que se activa Attunement) puede cambiar la elección.
- **Implementación**: al inicio de cada turno propio con Attunement activo, UNA `pick` uniforme entre los 5 tipos (puede repetir el actual); la resistencia vigente es la del último tipo elegido.
- Mismo mecanismo de resistencias temporales que **O28d** (Aspect of the Wyrm); la resistencia termina con Attunement.

#### Empowered Strikes (de la subclase) (EFECTO)
- Una vez en **cada turno propio**, cuando impacta con un **golpe sin armas**, hace daño extra igual a **UNA tirada del dado de Artes Marciales**, del **mismo tipo** que el daño de ese golpe.
- Los dados se duplican en crítico como los demás dados extra del motor.
- Sin RNG propio.
- Patrón: **Empowered Arms** de Astral Self (O29d).

#### Destructive Stride (EFECTO)
- Al usar **Step of the Wind**, su velocidad sube 20 ft hasta el final del turno (DATO) y cada criatura de su elección que pase a **≤5 ft de él durante el movimiento** recibe daño igual a **UNA tirada del dado de Artes Marciales**; el tipo es uno de los cinco elementales (una `pick` por uso); una misma criatura solo recibe este daño **una vez por turno**. **Sin salvación**.
- **Implementación**:
  - Step of the Wind es un DATO en el Monk base (O27: movimiento sin efecto).
  - Para esta subclase se OFRECE como opción de la **acción adicional** SOLO si:
    - Nivel ≥17
    - Attunement activo
    - Hay ≥1 enemigo elegible
  - Se ofrece **únicamente la versión GRATUITA** (solo Dash): la versión de 1 PF (Disengage + Dash) está dominada sin efecto mecánico y no se ofrece (R3).
  - No cambies el comportamiento de Step of the Wind en el Monk base ni en otras subclases.
  - **Enemigos alcanzados**: los que devuelva la política de `area.py` para "criaturas de tu elección a ≤5 ft durante el movimiento" (si area.py no distingue ese caso, usa su política de enemigos a ≤5 ft o de aura).
  - Solo enemigos.
  - Compite con Flurry of Blows, Patient Defense y el golpe adicional por la acción adicional: `pick` uniforme entre las opciones disponibles.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Elemental Attunement | Activación al inicio del turno (hook `on_turn_start`), 1 PF, 100 rondas, fin por Incapacitado. |
| Elemental Strikes | Integrado en punto de extensión "tipos alternativos del golpe sin armas" (O28). Solo con Attunement activo. |
| Reach, empuje/atracción, Manipulate Elements, Stride | Datos sin efecto (movimiento, no hay modelo de idiomas/hechizos utilitarios). |
| Elemental Burst | Acción normal (Magic action), 2 PF, esfera 20 ft via `area.py`, 3dAM, mitad si éxito, tipo `pick`. No requiere Attunement. |
| Damage Resistance | Pick por turno entre 5 tipos; termina con Attunement. Patrón O28d. |
| Empowered Strikes (subclase) | 1dAM extra 1/turno, mismo tipo que el golpe, duplica en crítico. Patrón O29d. |
| Destructive Stride | Solo versión gratuita de Step of the Wind como opción de acción adicional; daño 1dAM a enemigos via `area.py`, 1 vez/criatura/turno, tipo `pick`. Compite con otras acciones bonus. |

---

## DUDAS DE REGLA

1. **Destructive Stride — alcance "a ≤5 ft durante el movimiento"**: El texto original dice "each creature of your choice that you move within 5 feet of". Sin posiciones ni movimiento real, se usa la política de `area.py` (enemigos a ≤5 ft / aura). Si `area.py` no distingue ese caso exacto, se usa su política de enemigos a ≤5 ft o de aura. **Anotado aquí**.

2. **Elemental Burst — "choose a point within 120 feet"**: Sin posiciones, todos los hostiles son elegibles (misma simplificación que Breath of the Dragon). **Anotado aquí**.

3. **Elemental Strikes — "you can cause the strike to deal acid, cold, fire, lightning, or thunder damage"**: La regla no dice "en lugar del tipo normal", pero la decisión de diseño del proyecto (O28) integra los tipos alternativos en la decisión única de `get_unarmed_damage_type`. **Consistente con O28**.

---

## Puntos de extensión

### `get_flurry_variant` (nivel 17 Drunken Master, O30)
Punto de extensión para **variantes de Flurry of Blows**. Permite a subclases modificar:
- Número máximo de golpes (`max_attacks`)
- Política de objetivos distintos (`distinct_targets`)
- Coste extra en PF (`cost_pf_extra`)
- Pool de enemigos (`enemies_pool`)

### "Tipos alternativos del golpe sin armas" (O28, O29, O30, O31)
El método `_tipos_alternativos_golpe_sin_armas()` en cada subclase devuelve una lista de tipos de daño adicionales que `MonkFeatures.get_unarmed_damage_type()` incluye en su `pick` uniforme.

---

## Tests

Archivo: `tests/clases/monk/test_elements.py`

Cubre:
- Registro y ValueError por nivel/clase
- Datos de nivel 3, 6, 11, 17 (Attunement, Burst, Stride, Epitome)
- Elemental Strikes: tipos elementales solo con Attunement
- Elemental Burst: coste PF, esfera `area.py`, 3dAM, mitad si éxito, tipo `pick`, no requiere Attunement
- Damage Resistance: solo con nivel ≥17 y Attunement; pick por turno; termina con Attunement
- Empowered Strikes (subclase): 1/turno, 1dAM mismo tipo, duplica en crítico, no afecta armas
- Destructive Stride: solo se ofrece en esta subclase ≥17, Attunement activo, enemigos
- Reproducibilidad: combate completo con semilla fija
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/elements.py`
- `tests/clases/monk/test_elements.py`
- `docs/clases/elements.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: ElementsFeatures, apply_elements)
- `dnd_sim/rules/roll_modifiers.py` (no tocado; Drunken Master usa hooks existentes)
- `TODO.md` (plan O31 + quita Warrior of the Elements de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_elements.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O31a: plan de Warrior of the Elements y reconocimiento`
- `O31b: esqueleto de Warrior of the Elements y Elemental Attunement`
- `O31c: Elemental Burst`
- `O31d: Damage Resistance y Empowered Strikes de Elemental Epitome`
- `O31e: Destructive Stride`
- `O31f: cierre de Warrior of the Elements`
# Warrior of Shadow (PHB 2024)

## Resumen

Implementación de la subclase **Warrior of Shadow** para el Monje PHB 2024.

- **Fuente**: Player's Handbook 2024
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Shadow Arts

Tres **DATOS SIN EFECTO** (fuera de alcance del simulador):

- **Darkness**: el Monje puede gastar 1 PF para lanzar Darkness sin componentes, ve dentro del área y puede mover el área hasta 60 ft de él. Es un conjuro con concentración, esfera de oscuridad y efectos de visibilidad: fuera de alcance. No se añade a las listas de hechizos de PJ ni se ofrece como acción. Anotado en TODO.md: "Darkness de Shadow Arts: requiere concentración del PJ y un modelo de visibilidad/oscurecimiento".
- **Darkvision** (60 ft o +60 ft si ya la tiene): DATO.
- **Shadowy Figments** (conoce Minor Illusion, Sabiduría): DATO.

---

### Nivel 6 — Shadow Step

- **EFECTO CONDICIONADO**. Acción adicional, SIN coste de PF.
- El Monje se teletransporta (DATO: movimiento) y, a continuación, tiene **VENTAJA** en el **siguiente ataque CUERPO A CUERPO** que haga antes del final de ese turno. La exigencia de luz se da por cumplida (convención).
- Se ofrece solo si el motor puede resolver la acción adicional ANTES de un ataque cuerpo a cuerpo del mismo turno. Si el motor resuelve la acción adicional DESPUÉS de la acción, la ventaja no puede tener efecto (mismo caso que Kensei's Shot O32c). En ese caso Shadow Step queda como DATO SIN EFECTO, se anota en DUDAS y en TODO.md ("Shadow Step requiere acción adicional antes de la acción").
- Implementación: usa el patrón `ventaja_pendiente` del Rogue (Steady Aim, O26). Flag `shadow_step_pending` que se consume al siguiente ataque cuerpo a cuerpo y se limpia al final del turno.
- No cuesta PF. Compite con las demás opciones de la acción adicional por `pick` uniforme.

---

### Nivel 11 — Improved Shadow Step

- **EFECTO**. Variante de Shadow Step con **1 PF**.
- Elimina la exigencia de luz (con la convención de luz siempre cumplida, esa parte NO tiene efecto; documéntalo en DUDAS).
- Como parte de la misma acción adicional, el Monje hace un **golpe sin armas inmediatamente después del teletransporte**.
  - Ese golpe es el "siguiente ataque cuerpo a cuerpo" tras el teletransporte, así que tiene **VENTAJA** (se consume en él).
  - Es un golpe sin armas normal (dado AM, DEX, Stunning Strike, etc.). NO cuenta como golpe de Flurry of Blows ni como parte de la acción Atacar (no activa Open Hand Technique ni Agile Parry de otras subclases).
  - Objetivo: `pick` uniforme entre los enemigos válidos (mismo helper que el golpe adicional de Martial Arts).
  - Se ofrece solo con ≥1 PF y ≥1 enemigo. Funciona AUNQUE el motor resuelva la acción adicional DESPUÉS de la acción (no depende del orden).
- Opciones de la acción adicional a partir del nivel 11: Shadow Step (si procede), Improved Shadow Step (con ≥1 PF) y las demás del Monk: `pick` uniforme. Solo una por turno.

---

### Nivel 17 — Cloak of Shadows

- **EFECTO**. Magic action que cuesta **3 PF**. Se ofrece solo con ≥3 PF y sin la capa ya activa. Dura **10 rondas** o hasta que el Monje quede **Incapacitado** ("terminar el turno en Luz brillante" nunca ocurre).
- Mientras dura obtiene:
  a) **Invisibility persistente**: reutiliza la condición Invisible con `break_on_attack=False` (patrón Superior Invisibility O27). NO se rompe al atacar, hacer daño ni lanzar un conjuro. Las criaturas que ignoren Invisible (visión verdadera, vista ciega, etc.) siguen la lógica existente.
  b) **Partially Incorporeal** (atravesar espacios ocupados como terreno difícil): **DATO SIN EFECTO** (movimiento).
  c) **Shadow Flurry**: Flurry of Blows no cuesta PF mientras la capa esté activa. Punto de extensión "coste de Flurry of Blows" (coste 0 PF con la capa activa; el Flurry sigue siendo acción adicional, se ofrece aunque el Monje tenga 0 PF).
- Decisión de activar: `pick` uniforme entre las acciones disponibles del turno.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| LUZ (convención) | Monje SIEMPRE en Luz tenue/Oscuridad; exigencia cumplida; no hay parámetros de luz |
| Shadow Arts (3) | Tres DATOS sin efecto (Darkness, Darkvision, Shadowy Figments) |
| Shadow Step (6) | Acción adicional gratis; flag `shadow_step_pending` (patrón Steady Aim); ventaja en 1 ataque melee; 1/turno; se limpia al inicio de turno; no cuesta PF; solo si acción adicional antes de acción melee |
| Improved Shadow Step (11) | 1 PF; golpe melee inmediato CON ventaja; usa mismo flag `shadow_step_pending`; objetivo `pick`; funciona sin importar orden acción/acción adicional; no es Flurry ni Atacar |
| Cloak of Shadows (17) | Magic action 3 PF; Invisible persistente (`break_on_attack=False`); 10 rondas / Incapacitado; Shadow Flurry = Flurry gratis (punto de extensión `get_flurry_cost_modifier`); Partially Incorporeal = dato |

---

## DUDAS DE REGLA

1. **Shadow Step — orden acción/acción adicional**: Si el motor resuelve la acción adicional DESPUÉS de la acción, la ventaja no se usa. Igual que Kensei's Shot O32c. Anotado en DUDAS y TODO.md.
2. **Improved Shadow Step — orden**: Funciona SIEMPRE porque el golpe inmediato se hace DENTRO de la acción adicional, no depende del orden.
3. **Cloak of Shadows — Invisible persistente**: Usa `break_on_attack=False` (patrón Superior Invisibility O27). No se rompe al atacar, dañar ni lanzar hechizos.
4. **Shadow Flurry**: Punto de extensión `get_flurry_cost_modifier` en FlurryOfBlowsAction. Coste 0 PF si capa activa.
5. **LUZ**: Convención global: Monje siempre en penumbra/oscuridad. No hay parámetros de luz.

---

## Tests

Archivo: `tests/clases/monk/test_shadow.py` (27 tests)

Cubre:
- Registro y ValueError por nivel/clase
- Shadow Arts: tres datos sin efecto registrados
- Shadow Step: acción adicional gratis, flag `shadow_step_pending`, ventaja en siguiente ataque melee, no en ranged, se limpia al inicio de turno
- Improved Shadow Step: 1 PF, golpe inmediato con ventaja, usa `shadow_step_pending`, objetivo `pick`, no es Flurry ni Atacar, funciona aunque acción adicional después
- Cloak of Shadows: 3 PF, Invisible persistente (`break_on_attack=False`), 10 rondas / Incapacitado, Shadow Flurry (Flurry gratis), Partially Incorporeal dato
- LUZ: sin parámetros de luz en API pública
- Reproducibilidad: combate completo semilla fija niveles 3, 6, 17
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements, Kensei, Long Death, Mercy, Open Hand idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/shadow.py`
- `tests/clases/monk/test_shadow.py`
- `docs/clases/shadow.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: ShadowFeatures, apply_shadow)
- `dnd_sim/rules/classes/monk/actions.py` (punto de extensión `get_flurry_cost_modifier`)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_shadow_17`)
- `TODO.md` (plan O36 + quita Shadow de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_shadow.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O36a: plan de Shadow y reconocimiento`
- `O36b: esqueleto de Shadow y datos de Shadow Arts`
- `O36c: Shadow Step`
- `O36d: Improved Shadow Step`
- `O36e: Cloak of Shadows`
- `O36f: cierre de Shadow`
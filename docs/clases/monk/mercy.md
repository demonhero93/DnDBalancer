# Warrior of Mercy (PHB 2024)

## Resumen

Implementación de la subclase **Warrior of Mercy** para el Monje PHB 2024.

- **Fuente**: Player's Handbook 2024
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Implements of Mercy, Hand of Harm, Hand of Healing

#### Implements of Mercy — DATO
Competencia en **Insight** (Perspicacia) y **Medicine** (Medicina), y con el kit de herbolario. Se registran las dos habilidades si el modelo lo permite; el kit es dato sin efecto.

#### Hand of Harm — EFECTO
Una vez por turno, cuando el Monje impacta a una criatura con un **golpe sin armas** y le hace daño, puede gastar 1 PF para hacerle **daño necrótico extra** igual a "dado de Artes Marciales + mod Sab" (mínimo 0).

- Cuenta cualquier golpe sin armas: acción Atacar, golpe adicional de Martial Arts, golpes de Flurry of Blows.
- **No** cuenta ataques con arma.
- Límite "una vez por turno" se reinicia al inicio de cada turno propio.
- Decisión: `pick` uniforme por golpe elegible (≥1 PF, no usado ya este turno).
- El daño extra pasa por el flujo normal de daño (resistencia/inmunidad a necrótico).
- El dado de Artes Marciales se duplica en crítico; el mod Sab **no**.
- Es independiente del tipo de daño del golpe (no lo cambia).

#### Hand of Healing — EFECTO
**Magic action** (acción normal, NO conjuro) que cuesta 1 PF: el Monje toca a una criatura y le devuelve PG iguales a "dado de Artes Marciales + mod Sab" (mínimo 1), sin superar sus PG máximos.

- **Objetivo**: `pick` uniforme entre elegibles: el Monje o un aliado vivo (misma facción) con PG < máximo.
- Se ofrece solo con ≥1 PF y ≥1 objetivo elegible.
- Usa el mecanismo de curación del motor; semántica a 0 PG no se cambia.
- **Variante dentro de Flurry of Blows**: al usar Flurry of Blows (1 PF), puede **SUSTITUIR UNO** de los golpes sin armas por Hand of Healing **sin gastar el PF de la curación**.
  - Reutiliza y amplía el punto de extensión "variantes de Flurry of Blows" de O30e con concepto genérico: SUSTITUIR un golpe por otra acción.
  - Mecánica: un Flurry tiene N golpes (2, o 3 desde Heightened Focus, nivel 10). Para cada hueco, `pick` uniforme entre: (a) golpe sin armas normal; (b) Hand of Healing gratis, solo si hay objetivo elegible y se permite otra sustitución. Sin RNG si solo hay una opción.
  - Niveles 3-10: máximo **UN** golpe del Flurry puede sustituirse.
  - Nivel 11+: ver Flurry of Healing and Harm.
  - El Flurry sigue costando 1 PF aunque todos sus golpes se sustituyan.

---

### Nivel 6 — Physician's Touch

#### Hand of Harm — EFECTO
Cuando se usa Hand of Harm, la criatura queda **Poisoned** (Envenenada) hasta el final del siguiente turno del Monje, **sin salvación**.

- Se aplica siempre que se use Hand of Harm (no hay decisión extra).
- Respeta la inmunidad a Poisoned (hook `blocks_condition`).
- Patrón de duración: igual que Frightened de O33c (duration_rounds=1 = hasta final siguiente turno del dueño).

#### Hand of Healing — EFECTO
Al curar a una criatura, también puede terminar **UNA** de estas condiciones que tenga: **Blinded, Paralyzed, Poisoned, Stunned** (Deafened no se modela en el motor).

- Si tiene varias, `pick` uniforme; si no tiene ninguna, no hay efecto extra.
- Desde este nivel, un objetivo con una de esas condiciones es elegible **aunque tenga los PG al máximo** (la curación es 0, pero termina la condición).
- Alcanza a las dos variantes (Magic action y sustitución dentro de Flurry).

---

### Nivel 11 — Flurry of Healing and Harm

**EFECTO**. Reserva de usos = **mod Sab del Monje (mínimo 1) POR COMBATE** (el combate no tiene descansos), con el mismo patrón de reinicio por combate que la reserva de PF (se recarga en `reset()`).

Al **empezar un Flurry of Blows**, si quedan usos, `pick` uniforme (usar o no el rasgo en este Flurry); si lo usa, gasta 1 uso y, **SOLO en ese Flurry**:

a) Puede sustituir **CADA** golpe por Hand of Healing sin gastar PF para la curación (cada hueco: `pick` entre golpe y curación según reglas de arriba; **sin el tope de uno**).

b) Cuando hace un golpe sin armas del Flurry y le hace daño, puede usar **Hand of Harm con ese golpe SIN gastar el PF** de Hand of Harm (sigue valiendo **una sola vez por turno**).

- Si no lo usa (o no quedan usos), rige la regla del nivel 3: un solo golpe sustituible y Hand of Harm cuesta 1 PF.

---

### Nivel 17 — Hand of Ultimate Mercy

**DATO SIN EFECTO** (decisión confirmada por el maintainer): el simulador no revive combatientes.

Texto de referencia (para la doc): Magic action; el Monje gasta 5 PF y toca el cadáver de una criatura que murió en las últimas 24 horas; vuelve a la vida con 4d10 + mod Sab PG y sin las condiciones Blinded, Deafened, Paralyzed, Poisoned, Stunned; una vez por descanso largo.

- Regístralo con su nivel, documéntalo en `docs/clases/mercy.md` y no lo ofrezcas como acción.
- Anotado en TODO.md: "revivir combatientes (Hand of Ultimate Mercy; también útil para futuros rasgos de resurrección): requiere que el motor conserve a los muertos del combate y reinicie su estado".

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Hand of Harm | Solo golpe sin armas; 1 PF; daño necrótico = dAM + Sab (mín 0); dAM se duplica en crítico, Sab no; 1/turno |
| Hand of Healing | Magic action (acción), 1 PF; cura dAM + Sab (mín 1) sin pasar max HP; objetivo: Monje o aliado vivo con HP < max (niv 6+: también con condición terminable) |
| Variante Flurry (3-10) | Máx 1 sustitución por Flurry; gratis (sin PF extra); `pick` por hueco si hay objetivo |
| Physician's Touch (Harm) | Poisoned 1 ronda (hasta fin siguiente turno Monje), sin salvación, respeta inmunidad |
| Physician's Touch (Healing) | Termina 1 de {Blinded, Paralyzed, Poisoned, Stunned} (pick); elegible con HP máx si tiene condición |
| Flurry of Healing and Harm (11) | Usos = mod Sab (mín 1) por combate; en Flurry activado: todas las sustituciones gratis + Hand of Harm gratis (1/turno) |
| Hand of Ultimate Mercy (17) | Dato sin efecto (no revive); anotado en TODO.md |

---

## DUDAS DE REGLA

1. **Hand of Healing — "Magic action"**: En PHB 2024 es "Magic action" pero NO es conjuro (no pasa por Spellcasting, no se contrarresta). Implementado como acción normal (`ActionType.ACTION`) sin flag `es_accion_magia`.
2. **Hand of Healing — curación a 0 PG**: Usa el mecanismo de curación del motor; semántica para criaturas a 0 PG (no revive) no se cambia; documentado aquí.
3. **Physician's Touch — Deafened**: No se modela en el motor (EXCLUDED_CONDITIONS); solo se terminan Blinded, Paralyzed, Poisoned, Stunned.
4. **Flurry of Healing and Harm — Hand of Harm gratis**: Sigue limitado a 1/turno (flag `hand_of_harm_used_this_turn`); el PF no se gasta pero el límite persiste.
5. **Hand of Ultimate Mercy — resurrección**: Dato sin efecto; requiere que el motor guarde cadáveres y permita revivir; anotado en TODO.md.

---

## Tests

Archivo: `tests/clases/monk/test_mercy.py` (32 tests)

Cubre:
- Registro y ValueError por nivel/clase
- Implements of Mercy: Insight y Medicine registradas
- Hand of Harm: 1 PF, solo golpe sin armas, 1/turno, daño necrótico = dAM+Sab, crítico duplica dAM, respeta resistencia necrótico
- Hand of Healing: Magic action 1 PF, cura dAM+Sab sin pasar max HP, objetivo Monje/aliado herido, no cura muertos, no se ofrece sin PF ni sin objetivo
- Variante Flurry (3-10): 1 sustitución gratis por Flurry; `pick` por hueco si hay objetivo
- Physician's Touch (Harm): Poisoned 1 ronda sin salvación, respeta inmunidad
- Physician's Touch (Healing): termina 1 de {Blinded, Paralyzed, Poisoned, Stunned} (pick); elegible con HP máx si tiene condición; pick entre varias
- Flurry of Healing and Harm (11): usos = mod Sab (mín 1) por combate; recarga en reset; en Flurry activado: todas sustituciones gratis + Hand of Harm gratis (1/turno)
- Sin Flurry of Healing and Harm: rige regla nivel 3
- Hand of Ultimate Mercy: dato sin efecto, no se ofrece
- Reproducibilidad: combate completo con semilla fija en niveles 3, 6, 11
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements, Kensei, Long Death idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/mercy.py`
- `tests/clases/monk/test_mercy.py`
- `docs/clases/mercy.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: MercyFeatures, apply_mercy)
- `dnd_sim/rules/classes/monk/actions.py` (ampliación punto de extensión Flurry)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_mercy_17`)
- `TODO.md` (plan O34 + quita Mercy de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_mercy.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O34a: plan de Mercy y reconocimiento`
- `O34b: esqueleto de Mercy y Hand of Harm`
- `O34c: Hand of Healing`
- `O34d: Physician's Touch`
- `O34e: Flurry of Healing and Harm`
- `O34f: cierre de Mercy`
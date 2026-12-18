# Clase: Sorcerer (Hechicero) — PHB 2024

**Fuente:** PHB 2024 | **Tipo:** Lanzador completo (Full Caster) | **Característica:** Carisma | **Lista:** `sorcerer`

## Tabla de rasgos por nivel

| Nivel | Rasgos |
|-------|--------|
| 1 | Spellcasting |
| 2 | Font of Magic, Metamagic (2 opciones) |
| 3 | Sorcerous Origin |
| 4 | Ability Score Improvement |
| 6 | Sorcerous Origin Feature |
| 8 | Ability Score Improvement |
| 10 | Metamagic (+1), Sorcerous Origin Feature |
| 12 | Ability Score Improvement |
| 14 | Sorcerous Origin Feature |
| 16 | Ability Score Improvement |
| 17 | Metamagic (+1) |
| 19 | Epic Boon |
| 20 | Sorcerous Restoration |

## Salvaciones y Habilidades

- **Salvaciones:** Destreza, Carisma
- **Habilidades (elige 2):** Arcana, Deception, Insight, Intimidation, Persuasion, Religion

## Progresión de conjuros

Lanzador completo (progresión `"full"`, nivel mínimo 1):
- Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)
- Hechizos preparados: tabla PHB 2024 full caster
- Espacios de hechizo: tabla PHB 2024 full caster

## Puntos de Hechicería (Sorcery Points)

Nivel 2+: pool de puntos que escala 2 (nv2) → 20 (nv20).

- **Font of Magic (nv 2):**
  - Crear slot de hechizo (Action): gasta puntos según coste (1er=2, 2do=3, 3er=5, 4to=6, 5to=7). Máx nivel creable = bonus de competencia.
  - Convertir slot gastado en puntos (Bonus Action): gana 1 punto por nivel de slot.
- Recarga: descanso largo completa el pool.

## Metamagic (10 opciones PHB 2024)

| Opción | Coste (pts) |
|--------|-------------|
| Careful Spell | 1 |
| Distant Spell | 1 |
| Empowered Spell | 1 |
| Extended Spell | 1 |
| Heightened Spell | 3 |
| Quickened Spell | 2 (acción→bonus action, 1/turno, sin level 1+ antes/después) |
| Subtle Spell | 1 |
| Transmuted Spell | 1 |
| Seeking Spell | 1 |
| Twinned Spell | 1 |

Conocidas: 2 (nv 2), +1 (nv 10), +1 (nv 17) = 4 máx en nivel 20.

## Sorcerous Restoration (nivel 20)

Al terminar descanso corto: recupera hasta nivel//2 (10 en nv 20) puntos de hechicería, 1 vez por descanso largo.

## Subclases (Orígenes Hechiceros)

| Clave | Nombre | Fuente | Nivel |
|-------|--------|--------|-------|
| `draconic` | Draconic Bloodline | PHB 2024 | 3 |
| `wild_magic` | Wild Magic | PHB 2024 | 3 |
| `aberrant_mind` | Aberrant Mind | PHB 2024 / TCE | 3 |
| `clockwork_soul` | Clockwork Soul | TCE | 3 |
| `divine_soul` | Divine Soul | XGE | 3 |
| `shadow_magic` | Shadow Magic | XGE | 3 |
| `storm_sorcery` | Storm Sorcery | XGE / SCAG | 3 |

## Notas de simulación

- Los hechizos de origen (Sorcerous Origin Spells) se añaden como **siempre preparados** y no cuentan contra el límite de preparados.
- Wild Magic Surge: tabla de 50 entradas (d100), se lanza al obtener 1 en d20 al lanzar hechizo nivel 1+.
- Aberrant Mind: Psionic Spells según PHB 2024 p145 (niveles 3, 5, 7, 9).
- Divine Soul: acceso a lista de cleric + hechizo de affinidad (no cuenta contra conocidos).
- Quickened Spell: no puede usarse si ya se lanzó un hechizo nivel 1+ en el turno actual, ni se puede lanzar nivel 1+ después.

## Uso

```python
from dnd_sim import apply_class

pj = make_pj(level=5)
apply_class(
    pj,
    "sorcerer",
    "draconic",
    level=5,
    dragon_type="red",
    skills=["arcana", "persuasion"],
    metamagic=["quickened", "subtle"],
)
```

## Tests

- `tests/clases/sorcerer/test_sorcerer_base.py` — base, sorcery points, metamagic, font of magic, restoration, cache
- `tests/clases/sorcerer/test_draconic.py` — Draconic Bloodline
- `tests/clases/sorcerer/test_wild_magic_features.py` — Wild Magic
- `tests/clases/sorcerer/test_aberrant_mind.py` — Aberrant Mind
- `tests/clases/sorcerer/test_clockwork_soul.py` — Clockwork Soul
- `tests/clases/sorcerer/test_divine_soul.py` — Divine Soul
- `tests/clases/sorcerer/test_shadow_magic.py` — Shadow Magic
- `tests/clases/sorcerer/test_storm_sorcery.py` — Storm Sorcery
- `tests/clases/sorcerer/test_sorcerer_subclasses.py` — integración 7 subclases

## Pendiente

- **Golden scenarios:** `tools/dorado.py --guardar` bloqueado por error preexistente de Druid (monstruo `quipper` no existe en API). Una vez resuelto, Sorcerer se incluye automáticamente (ya está registrado en `SORCERER_CLASS` y `PARTY_TEMPLATES_BY_CLASS["sorcerer"]`).
# Plan de Implementación — Phase 4: Spellcasting Base Classes + Wizard (Mago)

## Resumen del estado actual

- **Full Caster**: ya existe infraestructura en `shared.py` (`FULL_CASTER_*`, `full_caster_*`) y `spellcasting.py` (`SpellcastingDef` con `progresion="full"`). Clases: Bard, Cleric, Druid usan esta infraestructura directamente.
- **Half Caster**: ya existe en `shared.py` (`HALF_CASTER_*`, `half_caster_*`) y `spellcasting.py` (`SpellcastingDef` con `progresion="half"`). Clases: Paladin, Ranger usan `third_caster.py` → `make_partial_caster_def` + `ThirdCasterFeatures` mixin.
- **Third Caster**: ya existe en `third_caster.py` (`THIRD_CASTER_*`, `make_third_caster_def`, `ThirdCasterFeatures` mixin). Clases: Eldritch Knight, Arcane Trickster.

**Lo que falta**: clases base abstractas unificadas (`FullCaster`, `HalfCaster`, `ThirdCaster`) en la capa `core/classes/` que encapsulen la lógica común y reduzcan duplicación en las clases concretas.

---

## 1. Arquitectura propuesta

### 1.1 Nuevos archivos en `dnd_sim/core/classes/`

| Archivo | Propósito |
|---------|-----------|
| `base_caster.py` | Clase base abstracta `CasterFeatures` + mixins `FullCaster`, `HalfCaster`, `ThirdCaster` |
| `wizard.py` | Tablas de datos puras del Mago (PHB 2024) — equivalente a `cleric.py`/`bard.py` |

### 1.2 Jerarquía de clases (capa core — datos puros)

```
CasterFeatures (base abstracta, sin lógica de combate)
├── FullCaster     # Bard, Cleric, Druid, Sorcerer, Wizard
├── HalfCaster     # Paladin, Ranger  
└── ThirdCaster    # Eldritch Knight, Arcane Trickster
```

**Nota**: `ThirdCasterFeatures` ya existe en `third_caster.py` y se usa en `rules/`. La idea es **unificar** la interfaz y mover la lógica común a `core/classes/base_caster.py` manteniendo compatibilidad.

---

## 2. Phase 4A — Base Caster Classes (core/classes/base_caster.py)

### 2.1 `CasterFeatures` (dataclass base)
```python
@dataclass
class CasterFeatures:
    level: int = 1
    owner: Any = field(default=None, repr=False)
    # Atributos que subclases definen:
    progression: str          # "full" | "half" | "third"
    characteristic: str       # "int" | "wis" | "cha"
    spell_list: str           # "wizard" | "cleric" | "druid" | "bard" | "paladin" | "ranger"
    min_level: int = 1        # nivel mínimo para lanzar (1 full, 2 half, 3 third)
    
    # Propiedades computadas (delegadas a shared.py / spellcasting.py):
    @property def cantrips_known(self) -> int: ...
    @property def prepared_spells_count(self) -> int: ...
    @property def spell_slots(self) -> tuple[int, ...]: ...
    @property def spell_save_dc(self) -> int: ...
    @property def spell_attack_bonus(self) -> int: ...
    
    def reset(self): pass
    def on_turn_start(self, actor, ctx): pass
    def prepare_spells(self, pj, spell_list, rng, *, cantrips=None, spells=None): ...
```

### 2.2 `FullCaster(CasterFeatures)`
- `progression = "full"`
- `min_level = 1`
- Usa `FULL_CASTER_CANTRIPS_KNOWN`, `FULL_CASTER_PREPARED_SPELLS`, `FULL_CASTER_SPELL_SLOTS`
- `characteristic` y `spell_list` definidos por subclase concreta

### 2.3 `HalfCaster(CasterFeatures)`
- `progression = "half"`
- `min_level = 2`
- Usa `HALF_CASTER_CANTRIPS` (0), `HALF_CASTER_PREPARED_SPELLS`, `HALF_CASTER_SPELL_SLOTS`

### 2.4 `ThirdCaster(CasterFeatures)` — reemplaza/extiende `ThirdCasterFeatures` actual
- `progression = "third"`
- `min_level = 3`
- Usa tablas específicas por clase (EK vs AT vs Paladin vs Ranger) vía `third_caster.py` selectores
- Mantiene hooks: `war_magic_options`, `eldritch_strike_mark`, `magical_ambush_save`, etc.

### 2.4 Factory functions unificadas
```python
def make_full_caster_def(*, characteristic: str, spell_list: str, 
                         cantrips_table=None, prepared_table=None, escuelas=None) -> SpellcastingDef
def make_half_caster_def(*, characteristic: str, spell_list: str,
                         cantrips_table=None, prepared_table=None, escuelas=None) -> SpellcastingDef
def make_third_caster_def(*, caster_class: CasterClass, ...) -> SpellcastingDef  # ya existe
```

---

## 3. Phase 4B — Wizard (Mago) en `core/classes/wizard.py`

### 3.1 Estructura (igual que `cleric.py` / `bard.py`)

**Constantes de nivel**:
- `WIZARD_ASI_LEVELS = ASI_LEVELS` (4, 8, 12, 16)
- `WIZARD_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL` (19)
- `WIZARD_SUBCLASS_LEVEL = SUBCLASS_LEVEL` (3)
- `WIZARD_SUBCLASS_FEATURE_LEVELS = SUBCLASS_FEATURE_LEVELS_COMMON` (3, 6, 10, 14)

**Salvaciones / Habilidades** (PHB 2024):
- Saves: `("int", "wis")`
- Skills: `("arcana", "history", "insight", "investigation", "medicine", "religion")` → elige 2

**Progresión de conjuros** (Full Caster):
- `wizard_cantrips_known = full_caster_cantrips_known` (2/3/4)
- `wizard_prepared_spells = full_caster_prepared_spells` (tabla PHB 2024)

**Características por nivel** (`WIZARD_FEATURES` dict):
| Nivel | Rasgos |
|-------|--------|
| 1 | Spellcasting, Arcane Recovery |
| 2 | Wizard Subclass |
| 3 | — |
| 4 | Ability Score Improvement |
| 5 | — |
| 6 | Subclass Feature |
| 7 | — |
| 8 | Ability Score Improvement |
| 9 | — |
| 10 | Subclass Feature |
| 11 | — |
| 12 | Ability Score Improvement |
| 13 | — |
| 14 | Subclass Feature |
| 15 | — |
| 16 | Ability Score Improvement |
| 17 | — |
| 18 | Spell Mastery |
| 19 | Epic Boon |
| 20 | Signature Spells |

**Arcane Recovery** (nivel 1): 1/short rest, recupera slots totales ≤ nivel/2 redondeado arriba (máx 6º nivel).

**Spell Mastery** (nivel 18): 2 trucos + 1 hechizo nivel 1/2 siempre preparados, no cuentan contra límite, pueden lanzarse a nivel base sin gastar slot.

**Signature Spells** (nivel 20): 2 hechizos nivel 3 siempre preparados, pueden lanzarse 1/short rest cada uno sin gastar slot.

**Subclases (Escuelas / Tradiciones Arcana) PHB 2024**:
- Abjuration
- Divination  
- Enchantment
- Evocation
- Illusion
- Necromancy
- Transmutation

Cada subclase tiene rasgos en niveles 2, 6, 10, 14.

### 3.2 Archivo `core/classes/wizard.py` — solo datos puros

Exporta:
- `WIZARD_ASI_LEVELS`, `WIZARD_EPIC_BOON_LEVEL`, `WIZARD_SUBCLASS_LEVEL`, `WIZARD_SUBCLASS_FEATURE_LEVELS`
- `WIZARD_SAVES`, `WIZARD_SKILLS`
- `WIZARD_FEATURES`
- `wizard_cantrips_known`, `wizard_prepared_spells`
- `arcane_recovery_slots_max`, `arcane_recovery_max_level`
- `spell_mastery_count`, `signature_spells_count`
- Tablas de hechizos de subclase (ej. `ABJURATION_SCHOOL_SPELLS`, etc.)

---

## 4. Phase 4C — Wizard en capa `rules/classes/wizard/`

### 4.1 Estructura de directorios
```
dnd_sim/rules/classes/wizard/
├── __init__.py          # Registro WIZARD_CLASS + WIZARD_SPELLS
├── features.py          # WizardFeatures + apply_wizard
├── actions.py           # ArcaneRecoveryAction, SpellMasteryAction, SignatureSpellsAction
└── subclasses/
    ├── __init__.py      # Registro de escuelas
    ├── abjuration.py
    ├── divination.py
    ├── enchantment.py
    ├── evocation.py
    ├── illusion.py
    ├── necromancy.py
    └── transmutation.py
```

### 4.2 `WizardFeatures` (hereda de `FullCaster` vía `base_caster.py` o `Trait` directo)

```python
@dataclass
class WizardFeatures(FullCaster):  # o Trait + mixin FullCaster
    level: int
    owner: Any
    # Arcane Recovery
    arcane_recovery_used: bool = False
    # Spell Mastery (nivel 18): hechizos elegidos
    spell_mastery_spells: list[str] = field(default_factory=list)  # índices
    # Signature Spells (nivel 20): hechizos elegidos
    signature_spells: list[str] = field(default_factory=list)
    
    def reset(self):
        super().reset()
        self.arcane_recovery_used = False
    
    def on_short_rest(self, actor, ctx):
        if self.level >= 1 and not self.arcane_recovery_used:
            # Recuperar slots según arcane_recovery_slots_max(level)
            self.arcane_recovery_used = True
    
    def on_long_rest(self, actor, ctx):
        self.arcane_recovery_used = False
        # Spell Mastery / Signature Spells no gastan slots
```

### 4.3 `apply_wizard(pj, skills=(), level=None, rng=None, arcane_recovery=True, lista=None, spell_mastery=(), signature_spells=())`

- Valida skills (2 de la lista de la clase)
- Aplica `WizardFeatures`
- `aplicar_lanzamiento(pj, level, WIZARD_SPELLS, lista, rng=rng)`
- Configura Arcane Recovery, Spell Mastery (nivel 18+), Signature Spells (nivel 20+)
- Añade acciones bonus: `ArcaneRecoveryAction` (nivel 1+), `SpellMasteryAction` (nivel 18+), `SignatureSpellsAction` (nivel 20+)

### 4.4 `WIZARD_SPELLS` (SpellcastingDef)
```python
WIZARD_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="int",
    lista_clase="wizard",
    trucos_conocidos={n: wizard_cantrips_known(n) for n in range(1, 21)},
    preparados={n: wizard_prepared_spells(n) for n in range(1, 21)},
    escuelas=None,  # Sin restricción base (subclases pueden restringir)
    min_level=1,
)
```

### 4.5 Subclases (Escuelas) — cada una en su archivo

Patrón similar a `Cleric` dominios:
- `apply_abjuration(pj, level=None)` → `AbjurationFeatures`
- Rasgos: Arcane Ward (nivel 2), Projected Ward (nivel 6), Improved Abjuration (nivel 10), Spell Resistance (nivel 14)
- Hechizos de escuela siempre preparados (no cuentan contra límite) — tabla `ABJURATION_SCHOOL_SPELLS` en `wizard.py`

---

## 5. Integración y registro

### 5.1 `core/classes/__init__.py` — añadir exports de `wizard.py` y `base_caster.py`

### 5.2 `rules/classes/__init__.py` — importar `wizard` package

### 5.3 `rules/classes/wizard/__init__.py` — registrar `WIZARD_CLASS`

```python
from ..base import ClassDef, SubclassDef, register_class
from ....core.spellcasting import SpellcastingDef
from ....core.classes import wizard_cantrips_known, wizard_prepared_spells
from .features import WizardFeatures, apply_wizard
from .subclasses import (AbjurationFeatures, apply_abjuration, ...)

WIZARD_SPELLS = SpellcastingDef(...)  # ver 4.4

WIZARD_CLASS = register_class(ClassDef(
    name="wizard",
    apply=apply_wizard,
    subclasses={...},  # 7 escuelas
    spellcasting=WIZARD_SPELLS,
))
```

---

## 6. Tests y validación

### 6.1 Tests unitarios (core)
- `test_base_caster.py`: propiedades `cantrips_known`, `prepared_spells_count`, `spell_slots` para cada progresión en niveles 1, 5, 10, 15, 20
- `test_wizard_core.py`: `wizard_cantrips_known`, `wizard_prepared_spells`, `arcane_recovery_slots_max`, `WIZARD_FEATURES` keys

### 6.2 Tests de integración (rules)
- `test_wizard_apply.py`: `apply_wizard` crea `spellcasting_pc` con slots/trucos/preparados correctos
- `test_wizard_subclasses.py`: cada escuela aplica sus hechizos siempre preparados
- `test_arcane_recovery.py`: recupera slots en short rest, no en long rest
- `test_spell_mastery.py`: nivel 18, hechizos elegidos se lanzan sin slot
- `test_signature_spells.py`: nivel 20, 2 hechizos nivel 3 1/short rest sin slot

### 6.3 Tests de combate (engine)
- Simular Wizard nivel 5, 10, 15, 20 vs dummies → verificar CD, attack bonus, slots gastados/recuperados

---

## 7. Preguntas para clarificar antes de implementar

1. **¿Arcane Recovery en PHB 2024?** En 2014 recuperaba slots totales ≤ nivel/2 redondeado arriba. En 2024 sigue igual o ¿cambia? (Verificar: PHB 2024 dice "recover expended spell slots... combined level equal to half your wizard level rounded up, none higher than 6th level").

2. **¿Spell Mastery en PHB 2024?** En 2014: 1 hechizo nivel 1 y 1 nivel 2. En 2024: **2 trucos + 1 hechizo nivel 1/2** siempre preparados, se lanzan a nivel base sin gastar slot. Confirmar.

3. **¿Signature Spells en PHB 2024?** En 2014: 2 hechizos nivel 3, 1/short rest cada uno sin slot. En 2024: igual. Confirmar.

4. **¿Escuelas de magia en PHB 2024?** Las 7 clásicas (Abjuration, Divination, Enchantment, Evocation, Illusion, Necromancy, Transmutation) siguen siendo las subclases base. ¿Hay nuevas? (Bladesinger está en SCAG/TCE, no PHB 2024).

5. **¿Hechizos de escuela siempre preparados?** En 2014 no existían (eran features). En 2024 cada escuela tiene hechizos de dominio que siempre están preparados y no cuentan contra el límite. Necesito la tabla exacta por escuela y nivel (PHB 2024 p. XXX).

6. **¿Compatibilidad `ThirdCasterFeatures` actual?** El `ThirdCasterFeatures` en `third_caster.py` se usa en `rules/classes/fighter/subclasses/eldritch_knight.py` y `rogue/subclasses/arcane_trickster.py`. ¿Debo:
   - (A) Mantener `ThirdCasterFeatures` tal cual y crear `ThirdCaster` nuevo en `base_caster.py` que lo extienda?
   - (B) Refactorizar `ThirdCasterFeatures` → `ThirdCaster` en `base_caster.py` y actualizar imports en `rules/`?

   **Recomendación**: (B) para unificar, pero requiere tocar `rules/classes/fighter/subclasses/eldritch_knight.py` y `rogue/subclasses/arcane_trickster.py`. ¿Aceptable?

7. **¿Sorcerer (Hechicero) también en Phase 4?** El plan menciona solo Full/Half/Third base classes + Wizard. ¿Sorcerer va en Phase 5 o también ahora? (Sorcerer = Full Caster, CHA, lista sorcerer, Metamagia, Origen Hechicero).

8. **¿Testing framework?** ¿Usan `pytest`? ¿Hay tests existentes para otras clases (cleric, bard) que pueda usar como plantilla?

---

## 8. Estimación de tiempo

| Fase | Tarea | Horas estimadas |
|------|-------|-----------------|
| 4A | `base_caster.py` (CasterFeatures, FullCaster, HalfCaster, ThirdCaster, factories) | 1.5 |
| 4B | `wizard.py` (core data: tablas, features, subclases spells) | 1.5 |
| 4C | `rules/classes/wizard/` (features, actions, 7 subclases, registro) | 3-4 |
| — | Tests unitarios + integración | 1.5 |
| **Total** | | **7.5-9h** |

> Nota: La estimación original de 3-4h para Phase 4 solo cubría las base classes. Añadir Wizard completo (7 subclases) añade ~4-5h más.

---

## 9. Orden de implementación recomendado

1. **Crear `core/classes/base_caster.py`** — unificar interfaz, exportar en `__init__.py`
2. **Crear `core/classes/wizard.py`** — solo datos, usar `FullCaster` de base_caster
3. **Crear `rules/classes/wizard/features.py`** — `WizardFeatures` + `apply_wizard`
4. **Crear `rules/classes/wizard/actions.py`** — `ArcaneRecoveryAction`, `SpellMasteryAction`, `SignatureSpellsAction`
5. **Crear 7 subclases en `rules/classes/wizard/subclasses/`** — una por escuela
6. **Crear `rules/classes/wizard/__init__.py`** — registro `WIZARD_CLASS` + `WIZARD_SPELLS`
7. **Actualizar `core/classes/__init__.py`** y `rules/classes/__init__.py`
8. **Tests** — unitarios + integración + combate
9. **Verificación** — `python -m pytest tests/ -xvs -k wizard`

---

## 10. Riesgos y mitigaciones

| Riesgo | Mitigación |
|--------|------------|
| Tablas de hechizos de escuela (PHB 2024) no disponibles en API SRD | Hardcodear en `wizard.py` basándose en PHB 2024 físico/PDF; validar con `load_class_spell_list("wizard")` en runtime |
| `ThirdCasterFeatures` refactor rompe EK/AT | Hacer PR separado: primero añadir `ThirdCaster` en `base_caster.py` sin tocar `third_caster.py`, luego migrar EK/AT en commit aparte |
| Arcane Recovery / Spell Mastery / Signature Spells lógica compleja | Implementar como `Action` separadas en `actions.py` (patrón `ChannelDivinityAction`), testear aisladamente |
| Subclases de Wizard comparten mucha lógica (Arcane Ward, Portent, Sculpt Spells, etc.) | Crear `SchoolFeatures` base mixin en `features.py` o `subclasses/__init__.py` con hooks comunes |

---

## 11. Próximos pasos inmediatos

**Necesito que me confirmes/aclares:**
1. Respuestas a preguntas en §7 (especialmente 1, 2, 3, 5, 6)
2. ¿Procedo con (B) refactor de `ThirdCasterFeatures` o mantenemos (A) compatibilidad?
3. ¿Sorcerer en esta phase o en la siguiente?
4. ¿Hay tests existentes para `apply_cleric`/`apply_bard` que use como plantilla?

Una vez confirmado, inicio con **4A → `base_caster.py`**.
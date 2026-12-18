# DnDBalancer Codebase Review

## Executive Summary

The DnDBalancer is a Python-based D&D 5e combat simulator and class balancer. The codebase follows a separation between **core mechanics** (`dnd_sim/core/classes/`) and **rules implementations** (`dnd_sim/rules/classes/`). While the architecture is sound, there is **significant code duplication** (10+ classes repeating identical utility functions) and **inconsistent patterns** across class implementations.

---

## Architecture Overview

```
dnd_sim/
├── core/
│   ├── classes/          # 10 class files (barbarian, bard, cleric, druid, fighter, monk, paladin, ranger, rogue, third_caster)
│   ├── character.py      # Character base class
│   ├── combat.py         # Combat simulation
│   ├── stats.py          # Stat calculations
│   └── dice.py           # Dice rolling
└── rules/
    └── classes/
        ├── fighter/subclasses/   # 7 subclasses
        ├── rogue/subclasses/     # 8 subclasses
        ├── bard/                 # Bard subclasses
        ├── cleric/               # Cleric domains
        └── ...                   # Other class rules
```

---

## Critical Issues (High Priority)

### 1. Massive Code Duplication - `_clamp()` Function
**Location:** Every single class file in `dnd_sim/core/classes/` (10+ copies)
```python
# Identical in barbarian.py, bard.py, cleric.py, druid.py, fighter.py, monk.py, paladin.py, ranger.py, rogue.py, third_caster.py
def _clamp(value: int, min_val: int, max_val: int) -> int:
    return max(min_val, min(value, max_val))
```
**Fix:** Move to `dnd_sim/core/utils.py` or `dnd_sim/core/helpers.py` and import.

### 2. Duplicated `_proficiency_bonus()` 
**Location:** Multiple class files (at least barbarian, fighter, monk, paladin, ranger, rogue)
```python
# Identical implementation repeated
def _proficiency_bonus(level: int) -> int:
    return (level - 1) // 4 + 2
```
**Fix:** Centralize in shared utilities.

### 3. Caster Utilities Duplicated
**Location:** `bard.py`, `cleric.py`, `druid.py` (full casters)
- `spell_save_dc()` - identical
- `spell_attack_bonus()` - identical
- `cantrips_known` table - identical values
- `prepared_spells` table - identical values
- Spell slot tables - identical

### 4. `extra_attacks_for()` Duplicated
**Location:** `fighter.py`, `barbarian.py`, `monk.py`, `paladin.py`, `ranger.py`
```python
# Identical logic in 5 files
def extra_attacks_for(level: int) -> int:
    if level >= 20:
        return 3  # Fighter 20
    if level >= 11:
        return 2  # Fighter 11 / Ranger 11
    if level >= 5:
        return 2  # Fighter 5 / Barbarian 5 / Monk 5 / Paladin 5 / Ranger 5
    return 1
```
**Note:** Monk gets extra attack at 5 but different progression. Needs verification.

### 5. `channel_divinity_uses()` Duplicated
**Location:** `cleric.py`, `paladin.py` - **identical implementation**
```python
def channel_divinity_uses(level: int) -> int:
    if level >= 18:
        return 3
    if level >= 6:
        return 2
    return 1
```

### 6. ASI/Epic Boon Levels as Repeated Constants
**Location:** Every class file
```python
# Repeated 10 times
ASI_LEVELS = {4, 8, 12, 16, 19}
EPIC_BOON_LEVELS = {19}  # or similar
```
**Fix:** Centralize in shared constants module.

### 7. Third Caster Tables Duplicated Internally
**Location:** `third_caster.py`
- Eldritch Knight and Arcane Trickster tables appear **twice** (once as `EK_*`, once as `AT_*`)
- They are identical - should be single source of truth

---

## Medium Priority Issues

### 8. Subclass Factory Pattern Repetition
**Pattern in every subclass file** (`rules/classes/*/subclasses/*.py`):
```python
# Repeated ~15 times across fighter/rogue/bard/cleric subclasses
def apply_<subclass>(character: Character, **kwargs) -> Trait:
    if not isinstance(character, Character):
        raise TypeError("...")
    if character.level < 3:
        raise ValueError("...")
    trait = <SubclassTrait>(...)
    character.add_trait(trait)
    return trait
```
**Fix:** Create base factory function or decorator.

### 9. Inconsistent Level Validation
Some classes use `_clamp(level, MIN_LEVEL, MAX_LEVEL)`, others inline checks, others don't validate at all.

### 10. Spell Slot Tables Repeated
Full casters (bard, cleric, druid) have identical spell slot progression tables. Half-casters (paladin, ranger) share tables. Third-casters (EK/AT) share tables.

### 11. Missing Type Hints in Some Functions
Several utility functions lack return type annotations.

### 12. No Shared Base Class for Spellcasters
Full/half/third casters have no common abstraction - each reimplements spellcasting logic.

---

## Low Priority / Code Quality

### 13. Mixed Naming Conventions
- Some constants `UPPER_SNAKE_CASE`, others `lower_snake_case`
- `ASI_LEVELS` vs `asi_levels` in different files

### 14. Docstrings Inconsistent
Some functions have full docstrings, others have none.

### 15. Magic Numbers in Tables
Level progression tables use raw numbers without named constants for tier boundaries (5, 11, 17, 20).

---

## Positive Patterns (Keep)

1. **Separation of core vs rules** - Good architecture
2. **Trait dataclass pattern** for subclasses - Clean, extensible
3. **Hook-based system** (`modify_attack_modifiers`, `after_dealing_hit`, etc.) - Well designed
4. **Pure functions** for class features - Testable, no side effects
5. **Factory functions** (`apply_*`) with validation - Good encapsulation
6. **Level clamping** concept - Correct approach, just duplicated

---

## Recommended Refactoring Plan

### Phase 1: Shared Utilities (1-2 hours)
Create `dnd_sim/core/shared.py` with:
- `_clamp()`
- `_proficiency_bonus()`
- `spell_save_dc()`
- `spell_attack_bonus()`
- `extra_attacks_for()` (with class-specific overrides if needed)
- `channel_divinity_uses()`
- `ASI_LEVELS`, `EPIC_BOON_LEVELS` constants
- Shared spell slot tables (full/half/third caster)

### Phase 2: Update Core Classes (2-3 hours)
Import from shared, remove duplicates. Verify all tests pass.

### Phase 3: Subclass Factory Abstraction (1-2 hours)
Create base factory helper to reduce boilerplate in 15+ subclass files.

### Phase 4: Spellcasting Base Classes (3-4 hours)
Create `FullCaster`, `HalfCaster`, `ThirdCaster` base classes with shared spell logic.

---

## Risk Assessment

| Risk | Likelihood | Impact |
|------|------------|--------|
| Breaking existing tests during deduplication | Medium | High |
| Subtle differences in duplicated functions | Low | Medium |
| Import circularity with shared module | Low | Low |

**Mitigation:** Run full test suite after each phase. Use git commits per phase for easy rollback.

---

## Files to Modify (Priority Order)

1. `dnd_sim/core/classes/*.py` (10 files) - Remove duplicate utilities
2. `dnd_sim/core/shared.py` (new) - Centralized utilities
3. `dnd_sim/rules/classes/*/subclasses/*.py` (15+ files) - Factory abstraction
4. `dnd_sim/core/classes/third_caster.py` - Remove duplicate EK/AT tables
5. Spellcaster base classes (new files)

---

## Test Coverage Note

No test files found during exploration. **Recommend adding tests** before major refactoring, especially for:
- Level progression calculations
- Spell slot tables
- Subclass trait application
- Combat simulation accuracy
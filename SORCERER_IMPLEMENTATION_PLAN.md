# Plan de Implementación — Sorcerer (Hechicero, PHB 2024)

## Resumen
- **Clase**: Full Caster, Carisma, lista `sorcerer`
- **Subclases (7)**: Draconic Bloodline, Wild Magic, Aberrant Mind, Clockwork Soul, Divine Soul, Shadow Magic, Storm Sorcery
- **Metamagia**: 10 opciones PHB 2024 completas
- **Puntos de Hechicería**: Pool completo con conversión slots↔puntos
- **Fase**: Phase 4 (mismo phase que Wizard)

---

## Estructura de Archivos

### Capa Core (datos puros)
```
dnd_sim/core/classes/
├── sorcerer.py          # Tablas nivel, progresión, features, tablas subclase
```

### Capa Rules (simulación)
```
dnd_sim/rules/classes/sorcerer/
├── __init__.py          # Registro SORCERER_CLASS + SORCERER_SPELLS
├── features.py          # SorcererFeatures + apply_sorcerer
├── actions.py           # MetamagicAction, FontOfMagicAction, SorceryPointAction
└── subclasses/
    ├── __init__.py      # Registro de 7 orígenes
    ├── draconic.py      # Draconic Bloodline
    ├── wild_magic.py    # Wild Magic
    ├── aberrant_mind.py # Aberrant Mind
    ├── clockwork_soul.py# Clockwork Soul
    ├── divine_soul.py   # Divine Soul
    ├── shadow_magic.py  # Shadow Magic
    └── storm_sorcery.py # Storm Sorcery
```

---

## 1. Capa Core — `core/classes/sorcerer.py`

### Constantes de nivel (PHB 2024)
```python
MIN_LEVEL = 1
MAX_LEVEL = 20

SORCERER_ASI_LEVELS = ASI_LEVELS  # 4, 8, 12, 16
SORCERER_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL  # 19
SORCERER_SUBCLASS_LEVEL = SUBCLASS_LEVEL  # 3
SORCERER_SUBCLASS_FEATURE_LEVELS = (3, 6, 10, 14)

SORCERER_SAVES = ("dex", "cha")  # Salvaciones
SORCERER_SKILLS = (  # Elige 2
    "arcana",
    "deception",
    "insight",
    "intimidation",
    "persuasion",
    "religion",
)
```

### Progresión de conjuros (Full Caster - usa tablas shared.py)
```python
sorcerer_cantrips_known = full_caster_cantrips_known  # 2/3/4
sorcerer_prepared_spells = full_caster_prepared_spells  # Tabla PHB 2024
```

### Puntos de Hechicería por nivel
```python
SORCERY_POINTS_BY_LEVEL: dict[int, int] = {
    1: 0,
    2: 2,
    3: 3,
    4: 4,
    5: 5,
    6: 6,
    7: 7,
    8: 8,
    9: 9,
    10: 10,
    11: 11,
    12: 12,
    13: 13,
    14: 14,
    15: 15,
    16: 16,
    17: 17,
    18: 18,
    19: 19,
    20: 20,
}
```

### Metamagic Costs (PHB 2024)
```python
METAMAGIC_COSTS: dict[str, int] = {
    "careful": 1,  # Careful Spell
    "distant": 1,  # Distant Spell
    "empowered": 1,  # Empowered Spell
    "extended": 1,  # Extended Spell
    "heightened": 3,  # Heightened Spell
    "quickened": 2,  # Quickened Spell
    "subtle": 1,  # Subtle Spell
    "transmuted": 1,  # Transmuted Spell
    "seeking": 1,  # Seeking Spell (PHB 2024)
}
```

### Font of Magic - Slot creation costs
```python
SPELL_SLOT_COST: dict[int, int] = {
    1: 2,
    2: 3,
    3: 5,
    4: 6,
    5: 7,
}
# Máx nivel slot creable = proficiency bonus (redondeo arriba)
```

### Metamagic Known by Level
```python
METAMAGIC_KNOWN: dict[int, int] = {
    2: 2,
    3: 2,
    4: 2,
    5: 2,
    6: 2,
    7: 2,
    8: 2,
    9: 2,
    10: 3,
    11: 3,
    12: 3,
    13: 3,
    14: 3,
    15: 3,
    16: 3,
    17: 4,
    18: 4,
    19: 4,
    20: 4,
}
```

### Sorcerous Origin Spells (siempre preparados, no cuentan contra límite)
Cada origen tiene tabla `ORIGIN_SPELLS: dict[int, list[str]]` en su archivo de subclase.

### SORCERER_FEATURES (documentación/paridad)
```python
SORCERER_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting",),
    2: ("Font of Magic", "Metamagic"),
    3: ("Sorcerous Origin",),
    4: ("Ability Score Improvement",),
    5: (),
    6: ("Sorcerous Origin Feature",),
    7: (),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Metamagic", "Sorcerous Origin Feature"),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Sorcerous Origin Feature",),
    15: (),
    16: ("Ability Score Improvement",),
    17: ("Metamagic",),
    18: (),
    19: ("Epic Boon",),
    20: ("Sorcerous Restoration",),
}
```

### SpellcastingDef Factory
```python
SORCERER_SPELLS = make_full_caster_def(
    characteristic="cha",
    spell_list="sorcerer",
    min_level=1,
)
```

---

## 2. Capa Rules — `rules/classes/sorcerer/features.py`

### SorcererFeatures (hereda de FullCaster via base_caster)
```python
@dataclass
class SorcererFeatures(FullCaster):
    level: int
    owner: Any

    # Font of Magic
    sorcery_points_max: int = 0
    sorcery_points_current: int = 0

    # Metamagic
    metamagic_known: list[str] = field(default_factory=list)  # keys de METAMAGIC_COSTS

    # Sorcerous Restoration (nivel 20)
    sorcerous_restoration: bool = False

    def reset(self):
        super().reset()
        self.sorcery_points_current = self.sorcery_points_max

    def on_long_rest(self, actor, ctx):
        super().on_long_rest(actor, ctx)
        if self.sorcerous_restoration and self.level >= 20:
            self.sorcery_points_current = min(
                self.sorcery_points_max, self.sorcery_points_current + 4
            )

    def on_short_rest(self, actor, ctx):
        # Font of Magic no recarga en short rest por defecto
        pass

    def can_apply_metamagic(self, metamagic: str) -> bool:
        return metamagic in self.metamagic_known

    def spend_sorcery_points(self, cost: int) -> bool:
        if self.sorcery_points_current >= cost:
            self.sorcery_points_current -= cost
            return True
        return False

    def create_spell_slot(self, slot_level: int) -> bool:
        cost = SPELL_SLOT_COST.get(slot_level, 99)
        max_creatable = proficiency_bonus(self.level)
        if slot_level > max_creatable:
            return False
        return self.spend_sorcery_points(cost)

    def convert_slot_to_points(self, slot_level: int) -> int:
        """Convierte slot gastado en puntos. Retorna puntos ganados."""
        self.sorcery_points_current = min(
            self.sorcery_points_max, self.sorcery_points_current + slot_level
        )
        return slot_level
```

### apply_sorcerer(pj, skills=(), level=None, rng=None, metamagic=(), origin_spells=())
- Valida 2 skills de SORCERER_SKILLS
- Configura sorcery_points_max/current desde tabla
- Configura metamagic_known (2 en nivel 2, +1 en 10, +1 en 17 = 4 max)
- Aplica Spellcasting via `aplicar_lanzamiento(pj, level, SORCERER_SPELLS, lista, rng=rng)`
- Añade MetamagicAction (nivel 2+), FontOfMagicAction (nivel 2+)

---

## 3. Capa Rules — `rules/classes/sorcerer/actions.py`

### MetamagicAction (Bonus Action / Free Action según metamagia)
- **Careful Spell** (1 pt): Aliados auto-salvan en área
- **Distant Spell** (1 pt): Rango doble (touch→30ft, ranged×2)
- **Empowered Spell** (1 pt): Re-roll dmg dice (hasta mod CHA)
- **Extended Spell** (1 pt): Duración ×2 (máx 24h)
- **Heightened Spell** (3 pts): Desventaja en primera salvación
- **Quickened Spell** (2 pts): Acción → Bonus Action (1/turno)
- **Subtle Spell** (1 pt): Sin componentes V/S
- **Transmuted Spell** (1 pt): Cambia tipo daño (acid/cold/fire/lightning/poison/thunder)
- **Seeking Spell** (1 pt): Re-roll attack roll (PHB 2024)

### FontOfMagicAction
- Create Spell Slot (Action): Gasta puntos → crea slot
- Convert Slot (Bonus Action): Gasta slot → gana puntos = nivel slot

### SorceryPointAction
- Tracker visual para debugging

---

## 4. Subclases (7 Orígenes Hechiceros)

### 4.1 Draconic Bloodline (PHB 2024)
| Nivel | Rasgo |
|-------|-------|
| 1 | Dragon Ancestor (elige tipo dragón → tipo daño, idioma) |
| 1 | Draconic Resilience: HP max +1/nivel, CA = 13 + DEX (sin armadura) |
| 6 | Elemental Affinity: +mod CHA a daño del tipo dragón, gasta 1 pt → resistencia 1h |
| 14 | Dragon Wings: Vuelo 30ft (no armadura media/pesada), gasta 1 pt |
| 18 | Draconic Presence: Aura 60ft, frightened/charmed, gasta 5 pts |

**Hechizos de origen**: Por tipo dragón (ej. Red: burning-hands, dragon's-breath, fireball, wall-of-fire)

### 4.2 Wild Magic (PHB 2024)
| Nivel | Rasgo |
|-------|-------|
| 1 | Wild Magic Surge: d20 al lanzar hechizo nivel 1+, en 1 → tabla surge |
| 1 | Tides of Chaos: Ventaja en 1 attack/check/save, recarga long rest (o surge) |
| 6 | Bend Luck: Reacción, 1d4 a attack/check/save aliado/enemigo (costa 1 sorcery pt) |
| 14 | Controlled Chaos: Roll 2d20 en surge, elige |
| 18 | Spell Bombardment: Re-roll max damage die, suma |

**Tabla Wild Magic Surge**: 50 entradas (PHB 2024)

### 4.3 Aberrant Mind (TCE)
| Nivel | Rasgo |
|-------|-------|
| 1 | Telepathic Speech: Telepatía 30ft × nivel |
| 1 | Psionic Sorcery: Hechizos psiónicos usan sorcery points en vez de slots |
| 6 | Psychic Defenses: Resistencia psychic, ventaja vs charmed/frightened |
| 14 | Revelation in Flesh: Gasta 1-5 pts → ver invisibles, vuelo, natación, etc |
| 18 | Warping Implosion: Teleport 30ft + 3d6 force, gasta 3 pts |

**Hechizos psiónicos**: detect-thoughts, calm-emotions, mind-spike, etc.

### 4.4 Clockwork Soul (TCE)
| Nivel | Rasgo |
|-------|-------|
| 1 | Restore Balance: Anula advantage/disadvantage (PB uses/long rest) |
| 1 | Trance of Order: 1 min, attack/check/save = 10 si ≤10 (1/long rest) |
| 6 | Bastion of Law: Crea ward 1d8+level temp HP (PB uses) |
| 14 | Clockwork Cavalcade: Espíritus 30ft, cura/fix/end conditions (1/long rest) |

### 4.5 Divine Soul (XGE)
| Nivel | Rasgo |
|-------|-------|
| 1 | Favored by the Gods: +2d4 a save/attack fallido (1/short rest) |
| 1 | Divine Magic: Acceso a lista cleric + 1 hechizo dominio elegido |
| 6 | Empowered Healing: Re-roll healing dice (1 sorcery pt) |
| 14 | Otherworldly Wings: Vuelo 30ft (bonus action), gasta 1 pt |
| 18 | Unearthly Recovery: Curación 1d8+level al terminar turno (si < half HP) |

### 4.6 Shadow Magic (XGE)
| Nivel | Rasgo |
|-------|-------|
| 1 | Eyes of the Dark: Darkvision 120ft, gasta 2 pts → darkness (ve a través) |
| 1 | Strength of the Grave: Save vs death (1/long rest) |
| 6 | Hound of Ill Omen: Bonus action, hound ataca (sorcerer pt cost) |
| 14 | Shadow Walk: Bonus action, teleport 120ft en dim light/darkness |
| 18 | Umbral Form: Resistencia daño, move through creatures, gasta 6 pts/turno |

### 4.7 Storm Sorcery (XGE/SCAG)
| Nivel | Rasgo |
|-------|-------|
| 1 | Wind Speaker: Habla primario (auran) |
| 1 | Tempestuous Magic: Vuelo 10ft sin OA tras lanzar hechizo nivel 1+ |
| 6 | Heart of the Storm: Resistencia lightning/thunder, reaction damage |
| 14 | Storm Guide: Control weather local, stop rain/wind |
| 18 | Storm's Fury: Reaction lightning/thunder damage a atacantes melee |

---

## 5. Registro — `rules/classes/sorcerer/__init__.py`

```python
SORCERER_CLASS = register_class(
    ClassDef(
        name="sorcerer",
        apply=apply_sorcerer,
        subclasses={
            "draconic": SubclassDef("Draconic Bloodline", "sorcerer", 3, apply_draconic),
            "wild_magic": SubclassDef("Wild Magic", "sorcerer", 3, apply_wild_magic),
            "aberrant_mind": SubclassDef("Aberrant Mind", "sorcerer", 3, apply_aberrant_mind),
            "clockwork_soul": SubclassDef("Clockwork Soul", "sorcerer", 3, apply_clockwork_soul),
            "divine_soul": SubclassDef("Divine Soul", "sorcerer", 3, apply_divine_soul),
            "shadow_magic": SubclassDef("Shadow Magic", "sorcerer", 3, apply_shadow_magic),
            "storm_sorcery": SubclassDef("Storm Sorcery", "sorcerer", 3, apply_storm_sorcery),
        },
        spellcasting=SORCERER_SPELLS,
    )
)
```

---

## 6. Tests

### Unitarios (core)
- `test_sorcerer_core.py`: cantrips, prepared, sorcery_points, metamagic_known por nivel
- `test_metamagic_costs.py`: costos correctos por opción

### Integración (rules)
- `test_sorcerer_apply.py`: apply_sorcerer crea spellcasting_pc correcto
- `test_font_of_magic.py`: create slot / convert slot
- `test_metamagic.py`: cada metamagic aplica efecto correcto
- `test_sorcerous_restoration.py`: nivel 20 recupera 4 pts long rest

### Subclases (1 test por subclase)
- `test_draconic.py`: resilience, affinity, wings, presence
- `test_wild_magic.py`: surge, tides, bend luck, controlled chaos, bombardment
- `test_aberrant_mind.py`: telepathy, psionic sorcery, psychic defenses, revelation, implosion
- `test_clockwork_soul.py`: restore balance, trance, bastion, cavalcade
- `test_divine_soul.py`: favored, divine magic, empowered healing, wings, recovery
- `test_shadow_magic.py`: eyes, grave, hound, walk, umbral
- `test_storm_sorcery.py`: wind, tempestuous, heart, guide, fury

### Combate (engine)
- Simular Sorcerer nivel 5, 10, 15, 20 vs dummies
- Verificar CD, attack bonus, sorcery points gastados/recuperados
- Verificar metamagic en combate real

---

## 7. Integración y Archivos a Modificar

### `core/classes/__init__.py`
```python
from .sorcerer import (
    SORCERER_ASI_LEVELS,
    SORCERER_EPIC_BOON_LEVEL,
    SORCERER_SUBCLASS_LEVEL,
    SORCERER_SUBCLASS_FEATURE_LEVELS,
    SORCERER_SAVES,
    SORCERER_SKILLS,
    SORCERER_FEATURES,
    sorcerer_cantrips_known,
    sorcerer_prepared_spells,
    SORCERY_POINTS_BY_LEVEL,
    METAMAGIC_COSTS,
    METAMAGIC_KNOWN,
    SPELL_SLOT_COST,
    SORCERER_SPELLS,
    # Origin spells tables
)
```

### `rules/classes/__init__.py`
```python
from .sorcerer import SORCERER_CLASS, SorcererFeatures, apply_sorcerer
```

---

## 8. Orden de Implementación

| Paso | Archivo/Tarea | Estimación |
|------|---------------|------------|
| 1 | `core/classes/sorcerer.py` (datos puros, tablas, SORCERER_SPELLS) | 2h |
| 2 | `rules/classes/sorcerer/features.py` (SorcererFeatures, apply_sorcerer) | 2h |
| 3 | `rules/classes/sorcerer/actions.py` (MetamagicAction, FontOfMagicAction) | 2h |
| 4 | `rules/classes/sorcerer/subclasses/draconic.py` | 1.5h |
| 5 | `rules/classes/sorcerer/subclasses/wild_magic.py` (tabla surge) | 2h |
| 6 | `rules/classes/sorcerer/subclasses/aberrant_mind.py` | 1.5h |
| 7 | `rules/classes/sorcerer/subclasses/clockwork_soul.py` | 1.5h |
| 8 | `rules/classes/sorcerer/subclasses/divine_soul.py` | 1.5h |
| 9 | `rules/classes/sorcerer/subclasses/shadow_magic.py` | 1.5h |
| 10 | `rules/classes/sorcerer/subclasses/storm_sorcery.py` | 1.5h |
| 11 | `rules/classes/sorcerer/subclasses/__init__.py` | 0.5h |
| 12 | `rules/classes/sorcerer/__init__.py` (registro) | 0.5h |
| 13 | Tests unitarios + integración + subclases | 3h |
| 14 | Verificación completa (pytest, dorado, graphify) | 1h |
| **Total** | | **~22h** |

---

## 9. Dudas de Regla / Decisiones Pendientes

1. **Wild Magic Surge table**: ¿Usar tabla completa 50 entradas PHB 2024 o subconjunto?
2. **Psionic Sorcery (Aberrant Mind)**: ¿Implementar lista completa de hechizos psiónicos con costes en sorcery points?
3. **Divine Soul domain spells**: ¿El hechizo de dominio nivel 1 es adicional a los preparados o reemplaza?
4. **Metamagic interaction**: Quickened Spell (bonus action) + otro hechizo acción - ¿validar 1 hechizo nivel 1+ por turno?
5. **Sorcerous Restoration (nivel 20)**: ¿Recupera 4 puntos al terminar short rest O long rest? (PHB: "whenever you finish a short rest")

---

## 10. Riesgos y Mitigaciones

| Riesgo | Mitigación |
|--------|------------|
| 10 metamagics = lógica compleja | Implementar cada una como método separado, testear aislada |
| Wild Magic Surge 50 entradas | Hardcodear tabla en `wild_magic.py`, testear distribución |
| Aberrant Mind psionic spells | Usar patrón `Cleric` domain spells (buscar en múltiples listas) |
| Font of Magic slot conversion | Validar límites: max slot creable = PB, no crea slots >5 |
| 7 subclases = mucho código | Crear `OriginFeatures` base mixin con hooks comunes |
| Testing coverage | 1 test por subclase + tests parametrizados para metamagic |

---

## 11. Próximos Pasos Inmediatos

1. **Crear `core/classes/sorcerer.py`** con todas las tablas y constantes
2. **Crear `rules/classes/sorcerer/features.py`** con `SorcererFeatures` + `apply_sorcerer`
3. **Crear `rules/classes/sorcerer/actions.py`** con acciones de metamagia
4. **Implementar subclases** en orden: draconic → wild_magic → aberrant_mind → clockwork_soul → divine_soul → shadow_magic → storm_sorcery
5. **Registrar clase** en `__init__.py` y actualizar exports
6. **Tests** y verificación

---

**Graphify actualizado**: ✓ (commit `748aaf7c`, 14326 nodos, 410 comunidades)
**Base caster unificada**: ✓ (`core/classes/base_caster.py` con `FullCaster`)
**Patrón establecido**: Bard, Wizard, Cleric, Druid ya usan esta arquitectura
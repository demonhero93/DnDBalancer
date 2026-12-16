# Documentación de `dnd_sim/core`

Capa inferior del simulador (ver `ARCHITECTURE.md`): **core < model < rules < engine/data < facade**.

La capa `core` contiene **primitivas puras** y **tablas de progresión de clases**. Ningún módulo de esta carpeta importa otro módulo de `dnd_sim`, por lo que cualquier capa superior puede importarla sin riesgo de ciclos de importación.

> **Regla de diseño**: `core` es de solo lectura para el resto del simulador. Aquí no hay lógica de combate ni simulación; solo datos, tablas de nivel, constantes y funciones puras.

## Estructura de archivos

```
dnd_sim/core/
├── __init__.py        # Docstring de la capa (sin exportaciones)
├── abilities.py       # 6 características + normalización + Abilities
├── backgrounds.py     # Transfondos (datos puros)
├── combat_state.py    # Estado de combate de un combatiente (CombatState)
├── dice.py            # Tiradas de dados (roll_dice, roll_d20, d20)
├── enums.py           # DamageType, AttackRange, parse_damage_type
├── log.py             # log_line, LogColor, colorize
├── proficiency.py     # proficiency_bonus, MIN_LEVEL, MAX_LEVEL
├── randomness.py      # pick, sample (aleatoriedad reproducible)
├── races.py           # Razas / species (datos puros)
├── shared.py          # Utilidades y tablas compartidas (clase-agnóstico)
├── skills.py          # 18 habilidades, alias ES/EN, normalize_skill
├── spellcasting.py    # FULL/HALF/THIRD slots, SpellcastingDef, SpellSlots
├── targeting.py       # valid_targets, living_teams, combat_finished
└── classes/           # Tablas de nivel por clase (barbarian, bard, ...)
    ├── __init__.py    # Fachada perezosa (__getattr__) + carga eager
    ├── base_caster.py # CasterFeatures (Full/Half/Third), factories
    ├── barbarian.py
    ├── bard.py
    ├── cleric.py
    ├── druid.py
    ├── fighter.py
    ├── monk.py
    ├── paladin.py
    ├── ranger.py
    ├── rogue.py
    ├── sorcerer.py
    ├── third_caster.py
    └── wizard.py
```

## Módulos de primitivas

### `abilities.py` — Características de D&D

Define las 6 características (STR, DEX, CON, INT, WIS, CHA), la tabla de alias (`ABILITY_ALIASES`) y dos funciones clave:

- `ability_mod(score: int) -> int` — `(score - 10) // 2`.
- `normalize_ability(value) -> str` — Normaliza `'DEX'`, `'Dexterity'`, `'dex'`, etc. a la abreviatura canónica (`str/dex/con/int/wis/cha`). Acepta coincidencia por prefijo y por nombre parcial (>=3 caracteres).
- `Abilities` — `@dataclass` con los 6 campos (default 10) y `.mod(name)`.

### `dice.py` — Tiradas de dados

- `RollMode` — `Enum(NORMAL, ADVANTAGE, DISADVANTAGE)`.
- `D20Result` — `@dataclass(value, rolls, mode)`.
- `roll_dice(expr, rng, crit=False, floor=None) -> int` — Tira expresiones tipo `'2d6+3'`. En crítico duplica los dados (no el bonus). `floor` aplica Great Weapon Fighting (dados por debajo del piso cuentan como el piso). Expresión vacía o `'0'` → 0.
- `doblar_dados(expr) -> str` — Duplica los dados de una expresión (`'1d8+2'` → `'2d8+2'`).
- `roll_d20(rng, mode=RollMode.NORMAL) -> D20Result` — Tira d20 con ventaja/desventaja. NORMAL consume 1 llamada al RNG.
- `d20(rng) -> int` — Compatibilidad: devuelve solo el valor.

### `enums.py` — Enums puros del dominio

- `DamageType` — `str, Enum`: ACID, BLUDGEONING, COLD, FIRE, FORCE, LIGHTNING, NECROTIC, PIERCING, POISON, PSYCHIC, RADIANT, SLASHING, THUNDER.
- `parse_damage_type(value) -> DamageType` — Convierte str/DamageType, tolerante a mayúsculas/espacios.
- `AttackRange` — `Enum(MELEE, RANGED, MELEE_OR_RANGED)`.

Estos viven en `core` porque `model` los necesita para **defaults de campos**; si vivieran en `rules` abriría un ciclo `model → rules → model`.

### `log.py` — Registro de líneas del combate

- `LogColor` — Códigos ANSI por categoría (rondas, equipos, ataques, daño, curación, condiciones, especiales).
- `colorize(text, color, enabled=True) -> str` — Aplica color ANSI si está habilitado.
- `log_line(ctx, line, color=None, color_enabled=True) -> None` — Añade `line` al log del contexto si existe. Las excepciones al escribir jamás interrumpen un combate.

Antes estaba copiado como `_log_line` en 7 módulos (area, attach, conditions, legendary, saves, traits, usage).

### `proficiency.py` — Bonificación de competencia

- `MIN_LEVEL = 1`, `MAX_LEVEL = 20`.
- `proficiency_bonus(level: int) -> int` — Tabla PHB 5e: +2 (1-4), +3 (5-8), +4 (9-12), +5 (13-16), +6 (17-20). Nivel recortado al rango 1-20.

### `randomness.py` — Aleatoriedad reproducible

- `pick(rng, options) -> T` — Elige uniformemente de `options`. **Con una sola opción la devuelve sin consumir el RNG** (convención clave para no alterar la secuencia de tiradas cuando solo hay una opción real).
- `sample(rng, options, k) -> list[T]` — Elige `k` elementos distintos sin reemplazo. Si `k >= len(options)` devuelve todos sin consumir RNG.

### `skills.py` — Habilidades de D&D 5e

- `SKILL_ABILITIES` — dict `{"acrobatics": "dex", ...}` con las 18 habilidades del PHB → característica asociada.
- `DEFAULT_SKILL_BY_ABILITY` — `{"str": "athletics", "dex": "acrobatics"}`.
- `normalize_skill(value) -> str` — Nombre canónico. Acepta inglés con espacios/guiones y español con/sin acentos. Lanza `ValueError` si no existe.
- `skill_ability(skill) -> str` — Característica asociada (`"stealth"` → `"dex"`).

### `spellcasting.py` — Espacios de conjuro y SpellcastingDef

Tablas de espacios por nivel de hechizo 1-9 (sin ceros finales):

- `FULL_SLOTS` — Lanzador total (Bard, Cleric, Druid, Sorcerer, Wizard).
- `HALF_SLOTS` — Semilanzador (Paladin, Ranger).
- `THIRD_SLOTS` — Tercio (Eldritch Knight, Arcane Trickster).
- `PROGRESIONES = ("full", "half", "third")`.
- `spell_slots_for(progresion, nivel) -> tuple[int, ...]` — Devuelve espacios para una progresión y nivel.
- `SpellcastingDef` — `@dataclass` con `progresion`, `caracteristica`, `lista_clase`, `trucos_conocidos`, `preparados`, `escuelas`, `min_level`. Método `.espacios(nivel)`.
- `SpellSlots` — `@dataclass` con `maximos` y `actuales`. Métodos `.can_cast(nivel)`, `.niveles_disponibles(desde)`, `.spend(nivel)`, `.reset()`. Factory `.from_def(def_, nivel)`.

> El Brujo (Pact Magic) queda fuera de estas progresiones.

### `targeting.py` — Selección de objetivos

- `valid_targets(actor, ctx, combatants, enemies, atk) -> list` — Objetivos hostiles vivos (no el propio actor, no aliados, no muertos, no desterrados). Con `atk` opcional aplica restricción de enganche (cloaker Bite).
- `living_teams(combatants) -> set` — Equipos con algún combatiente en pie.
- `combat_finished(combatants) -> bool` — Solo queda un equipo (o ninguno) en pie.

No consume RNG. Duck-typed: lee `alive`, `team`, `is_hostile_to`, `banished`.

### `combat_state.py` — Estado de combate por combatiente

`CombatState` — `@dataclass` con campos como `at_range`, `reaction_used`, `attached_to`, `marked_by`, `attacked_this_turn`, `dodging`, marcas de maestría de armas (vex, sap, goading, cavalier, distracting), runas de Rune Knight, Espíritu de Fuego/Piedra, turnos extra de Samurai, etc. Los campos de dict son `field(default_factory=dict, repr=False, compare=False)` para no alterar serialización canónica del dorado.

Los campos sin anotación (`ambush_master`, `panache`) son atributos de clase para no ser fields de dataclass.

### `backgrounds.py` — Transfondos

- `normalize_tool(value) -> str` — `"Thieves' Tools"` → `"thieves-tools"`.
- `Background` — `@dataclass(index, name, skill_proficiencies, tool_proficiencies, languages)`.

### `races.py` — Razas / species

- `Race` — `@dataclass(index, name, skill_proficiencies, skill_choices, spells)`. Los bonos de característica racial **no** se recogen aquí (asumidos ya reflejados en las características del PJ).

## `shared.py` — Utilidades y tablas compartidas

Centraliza funciones y tablas que se repetían en 10+ archivos de clase. Importable por cualquier capa sin riesgo de ciclo.

### Constantes globales

- `MIN_LEVEL = 1`, `MAX_LEVEL = 20`.
- `ASI_LEVELS = (4, 8, 12, 16)`, `EPIC_BOON_LEVEL = 19`.
- `SUBCLASS_LEVEL = 3`.
- `SUBCLASS_FEATURE_LEVELS_COMMON = (3, 6, 10, 14)`, y variantes FIGHTER `(3, 6, 7, 10, 14, 15, 18)`, MONK `(3, 6, 11, 17)`, ROGUE `(3, 9, 13, 17)`, BARD `(3, 6, 14)`.

### Funciones base

- `clamp(value, min_val=MIN_LEVEL, max_val=MAX_LEVEL) -> int`.
- `proficiency_bonus(level: int) -> int`.
- `spell_save_dc(level, casting_mod) -> int` — `8 + mod + competencia`.
- `spell_attack_bonus(level, casting_mod) -> int` — `competencia + mod`.

### Tablas de hechizos

Full caster: `FULL_CASTER_CANTRIPS_KNOWN`, `FULL_CASTER_PREPARED_SPELLS`, `FULL_CASTER_SPELL_SLOTS` + funciones `full_caster_cantrips_known`, `full_caster_prepared_spells`.

Half caster: `HALF_CASTER_CANTRIPS`, `HALF_CASTER_PREPARED_SPELLS`, `HALF_CASTER_SPELL_SLOTS` + `half_caster_prepared_spells`.

Third caster: `EK_THIRD_CASTER_CANTRIPS`, `AT_THIRD_CASTER_CANTRIPS`, `EK_THIRD_CASTER_PREPARED`, `AT_THIRD_CASTER_PREPARED` + `third_caster_cantrips_by_class`, `third_caster_prepared_by_class`.

### Ataques Extra

- `extra_attacks_standard(level)` — 1/2/3/4 en 1/5/11/20 (Paladin, Ranger).
- `extra_attacks_barbarian_monk(level)` — 1/2 en 1/5+ (Barbarian, Monk).
- `fighter_extra_attacks(level)` — 1/2/3/4 en 1/5/11/20 (Fighter).

### Canalizar Divinidad / Naturaleza

- `channel_divinity_uses(level)` — 0 (<2), 2 (2-5), 3 (6-17), 4 (18-20).
- `channel_nature_uses(level)` — idéntico.

### CR y curación

- `cr_to_float(cr: str) -> float` — `'1/2'` → 0.5, `'5'` → 5.0, inválido → 0.0.
- `heal_pool_split(pool, caps) -> list[int]` — Reparte PG entre objetivos con topes (Preserve Life). Alias `preserve_life_split`.

### Aliases de compatibilidad

`_proficiency_bonus = proficiency_bonus`, `preserve_life_split = heal_pool_split`.

## `core/classes/` — Tablas de nivel por clase

Cada archivo `core/classes/<clase>.py` contiene **solo datos y funciones puras**: tablas de nivel (`<CLASE>_FEATURES`), salvaciones (`<CLASE>_SAVES`), habilidades (`<CLASE>_SKILLS`), hechizos de dominio/origen/escuela, y funciones de progresión (usos de rasgo, dados de daño, etc.).

La simulación de los rasgos vive en `dnd_sim.rules.classes.<clase>`. El motor consulta el `level` directo.

### `__init__.py` — Fachada perezosa

Usa `__getattr__` con carga diferida por módulo (`bard`, `rogue`, `barbarian`, `monk`, `cleric`, `paladin`, `ranger`, `druid`, `third_caster`, `base_caster`, `wizard`, `sorcerer`, `fighter`). Carga eager de `third_caster`, `paladin`, `ranger`, `base_caster`, `wizard`, `sorcerer` para importaciones directas.

Cada clase expone sus nombres propios (ver `__all__` del `__init__.py`, ~300 nombres).

### Clases documentadas por archivo

| Archivo | Clases / contenido clave |
|---------|-------------------------|
| `barbarian.py` | `rage_uses`, `rage_damage`, `extra_attacks_for`, `BARBARIAN_FEATURES`, `BARBARIAN_SKILLS`, `BARBARIAN_PRIMAL_SKILLS` |
| `bard.py` | `bard_cantrips_known`, `bard_prepared_spells`, `bardic_inspiration_die`, `font_of_inspiration`, `song_of_rest_die`, `jack_of_all_trades`, `countercharm`, `magical_secrets_count`, `superior_inspiration`, `TALES_FROM_BEYOND_TABLE`, `BLADE_FLOURISH_OPTIONS`, `BARD_FEATURES`, `BARD_SKILLS`, `BARD_SAVES` |
| `cleric.py` | `cleric_cantrips_known`, `cleric_prepared_spells`, `divine_spark_dice`, `divine_strike_dice`, `preserve_life_split`, `channel_divinity_uses`, `CLERIC_FEATURES`, `CLERIC_SKILLS`, `CLERIC_SAVES`, `LIFE/LIGHT/ARCANA/FORGE/GRAVE/ORDER/PEACE/TRICKERY/TWILIGHT/WAR_DOMAIN_SPELLS`, `ARCANA_BANISHMENT_CR_THRESHOLD`, `ARCANA_ABJURATION_TYPES` |
| `druid.py` | `wild_shape_uses`, `wild_shape_max_cr`, `wild_shape_swim_fly`, `druid_cantrips_known`, `druid_prepared_spells`, `DRUID_FEATURES`, `DRUID_SKILLS`, `DRUID_SAVES`, Land spells (ARID/POLAR/TEMPERATE/TROPICAL), `MOON_CIRCLE_FORMS_CR`, `SEA_*`, `STARRY_FORMS`, `SPORES_*`, `WILD_SHAPE_FORMS_BY_CR`, `WILD_SHAPE_SWIM_FORMS`, `WILD_SHAPE_FLY_FORMS`, Dreams/Shepherd/Wildfire datos |
| `fighter.py` | `action_surge_uses`, `second_wind_uses`, `indomitable_uses`, `weapon_mastery_count`, `arcane_shot_options_known`, `arcane_shot_uses`, `superiority_dice_count`, `superiority_die_sides`, `maneuvers_known_count`, `cavalier_mark_uses`, `warding_maneuver_uses`, `champion_crit_threshold`, `psionic_dice_count`, `psionic_die_sides`, `runes_known_count`, `RUNES`, `FIGHTER_FEATURES`, `FIGHTER_SKILLS`, `FIGHTER_STYLES`, `BATTLE_MASTER_MANEUVERS` |
| `monk.py` | `martial_arts_die`, `focus_points`, `unarmored_movement_bonus`, `extra_attacks_for`, `monk_save_dc`, `stunning_strike_dc`, `deflect_reduce_damage`, `deflect_redirect_damage`, aliento de dragón (breath_*), `MONK_FEATURES`, `MONK_SKILLS`, `MONK_SAVES` |
| `paladin.py` | `paladin_prepared_spells`, `PALADIN_SPELL_SLOTS`, `paladin_extra_attacks_for`, `PALADIN_FEATURES`, `PALADIN_SKILLS`, `PALADIN_SAVES`, `PALADIN_STYLES`, `make_paladin_spellcasting_def` |
| `ranger.py` | `ranger_prepared_spells`, `RANGER_SPELL_SLOTS`, `ranger_extra_attacks_for`, `RANGER_FEATURES`, `RANGER_SKILLS`, `RANGER_SAVES`, `RANGER_STYLES`, `make_ranger_spellcasting_def`, Primal Companion (max_hp, ac, attack_bonus, spell_save_dc, beasts_strike_damage, etc.), Drake Companion (max_hp, ac, bite_bonus, essence_dice, breath_dice, breath_dc) |
| `rogue.py` | `sneak_attack_dice`, `expertise_count`, `rogue_weapon_mastery_count`, `cunning_strike_max_effects`, `assassinate_extra_damage`, `stroke_of_luck_uses`, `unerring_eye_uses`, `eye_for_weakness_dice`, `wails_from_the_grave_dice/uses`, `tokens_of_the_departed_max`, `superior_mobility_bonus`, `swashbuckler_initiative_bonus`, `ROGUE_FEATURES`, `ROGUE_SKILLS`, `ROGUE_SAVES`, `ROGUE_CUNNING_ACTIONS`, `ROGUE_CUNNING_STRIKES` |
| `sorcerer.py` | `sorcerer_cantrips_known`, `sorcerer_prepared_spells`, `SORCERY_POINTS_BY_LEVEL`, `sorcery_points_max`, `METAMAGIC_COSTS`, `METAMAGIC_KNOWN`, `metamagic_known_count`, `SPELL_SLOT_COST`, `max_creatable_slot_level`, `slot_to_sorcery_points`, `sorcerous_restoration_points`, `DRACONIC_FIRE_SPELLS`, `ABERRANT_MIND_PSIONIC_SPELLS`, `CLOCKWORK_SOUL_SPELLS`, `DIVINE_SOUL_AFFINITY_SPELLS`, `SHADOW_MAGIC_SPELLS`, `STORM_SORCERY_SPELLS`, `WILD_MAGIC_SURGE_TABLE`, `WILD_MAGIC_SURGE_D100`, `SORCERER_SPELLS`, `SORCERER_FEATURES`, `SORCERER_SKILLS`, `SORCERER_SAVES` |
| `wizard.py` | `wizard_cantrips_known`, `wizard_prepared_spells`, `arcane_recovery_slots_max`, `arcane_recovery_max_slot_level`, `SPELL_MASTERY_*`, `SIGNATURE_SPELLS_*`, escuela spells (ABJURATION/DIVINATION/ENCHANTMENT/EVOCATION/ILLUSION/NECROMANCY/TRANSMUTATION), `SCHOOL_SPELLS_MAP`, `WIZARD_SPELLS`, `WIZARD_FEATURES`, `WIZARD_SKILLS`, `WIZARD_SAVES` |
| `base_caster.py` | `CasterFeatures` (mixin base), `FullCaster`, `HalfCaster`, `ThirdCaster`, `make_full_caster_def`, `make_half_caster_def`, `make_third_caster_def` |
| `third_caster.py` | `EK/AT_THIRD_CASTER_CANTRIPS/PREPARED`, `PALADIN/RANGER_HALF_CASTER_CANTRIPS/PREPARED`, `CasterProgression`, `CasterClass`, selectores `third_caster_*_by_class`, `ThirdCasterFeatures`, `ConcentrationTrait`, `make_partial_caster_def`, `make_third_caster_def` |

### Flujo de dependencias entre archivos de clases

```
shared.py ──► proficiency.py
spellcasting.py ──► shared.py
third_caster.py ──► spellcasting.py
base_caster.py ──► shared.py, third_caster.py, spellcasting.py
<clase>.py ──► shared.py, spellcasting.py, base_caster.py, third_caster.py
classes/__init__.py ──► todos los archivos de clase (carga perezosa)
```

Ningún archivo de `core/classes/` importa de `dnd_sim.rules` ni de `dnd_sim.model`.

## Convenciones y reglas

1. **Sin dependencias internas**: ningún módulo de `core` importa otro módulo de `dnd_sim`. Excepción documentada: `core/classes/third_caster.py` importa de `dnd_sim.core.spellcasting` (misma capa `core`, permitido).
2. **Datos y funciones puras**: no hay estado mutable compartido ni lógica de combate.
3. **Documentación en español**: docstrings de módulo en español, comentarios de tabla con niveles PHB 2024.
4. **`from __future__ import annotations`**: en todos los módulos.
5. **UTF-8**: todos los archivos.
6. **Alias de compatibilidad**: nombres con guion bajo (`_proficiency_bonus`, `_clamp`, `_spell_save_dc`, etc.) para código legacy.
7. **`__all__` explícito**: cada archivo define su lista de exportaciones.

## Regla de capa (test_arquitectura)

`core` es la capa más baja. Puede ser importada por `model`, `rules`, `engine`, `data` y `facade` sin riesgo de ciclo. La única excepción documentada en las reglas de capa es `dnd_sim.model.combatant → dnd_sim.rules.conditions` (no involucra a `core`).

## Archivos relacionados

- `ARCHITECTURE.md` — reglas de capa y arquitectura general.
- `docs/clases/sorcerer.md` — documentación de la subclase hechicero.
- `SORCERER_IMPLEMENTATION_PLAN.md` — plan de implementación del hechicero (Phase 4).
- `PHASE4_SPELLCASTING_PLAN.md` — plan de hechicería base (Wizard + abstracciones).
- `tests/arquitectura/test_arquitectura.py` — test que valida las reglas de capa.
- `tests/clases/` — tests de clases (barbarian, bard, cleric, druid, fighter, monk, paladin, ranger, rogue, sorcerer, wizard).

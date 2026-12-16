# Documentación de `dnd_sim/data`

Capa de datos del simulador (ver `ARCHITECTURE.md`): **core < model < rules < engine/data < facade**.

La capa `data` es el puente entre la **API de dnd5eapi.co** (SRD 2024) y el simulador. Descarga (o lee de caché en disco) el JSON de monstruos, hechizos, clases, razas, transfondos y rasgos, y los **interpreta** en objetos de combate (`Combatant`, `Attack`, `ConditionEffect`, `SaveAction`, `Spell`, etc.) que consumen `model`, `rules` y `engine`.

> **Regla de diseño**: `data` importa de `core`, `model` y `rules`, pero **`rules` y `model` no importan de `data`**. Esto evita ciclos: `data` es el consumidor de bajo nivel que traduce datos externos al dominio interno.

## Estructura de archivos

```
dnd_sim/data/
├── __init__.py        # Docstring de la capa
├── api_client.py      # Cliente HTTP + caché en disco (get_monster, get_spell, ...)
├── class_spells.py    # Listas de hechizos de clase jugable (load_class_spell_list)
├── loader.py          # Carga monstruos como Combatant (load_monster)
├── spell_parser.py    # Interpreta JSON de hechizos -> Spell (parse_spell)
├── trait_parser.py    # Interpreta special_abilities -> Trait (parse_traits)
├── condition_parser.py# Interpreta condiciones de texto libre -> ConditionEffect
├── escape_parser.py   # Interpreta pruebas de escape -> EscapeCheck
├── background_parser.py# Interpreta transfondos -> Background (load_background)
├── race_parser.py     # Interpreta razas/species -> Race (load_race)
├── multiattack_parser.py# Interpreta Multiataque -> AttackEntry (resolver)
├── legendary_parser.py# Interpreta acciones legendarias -> LegendaryState
├── lair_loader.py     # Carga acciones de guarida desde ficheros del repo
├── area_classifier.py # Heurística: ¿una acción dc+daño es de área?
└── save_builder.py    # Construye SaveDamage, SaveAction, AreaSaveAction, ConditionAction
└── usage_parser.py    # Interpreta campo usage -> ActionUsage
```

## Mapa de responsabilidades

| Módulo | Qué hace | Objetos que produce |
|--------|----------|---------------------|
| `api_client` | HTTP + caché disco contra dnd5eapi.co | `dict` JSON crudo |
| `class_spells` | Lista de hechizos de una clase jugable | `ClassSpellList` |
| `loader` | Monstruo API -> `Monster` (Combatant) | `Monster`, `Attack` |
| `spell_parser` | Hechizo API -> `Spell` | `Spell` |
| `trait_parser` | special_abilities -> `Trait` | `Trait` |
| `condition_parser` | Texto de condición -> `ConditionEffect` | `ConditionEffect` |
| `escape_parser` | Prueba de escape -> `EscapeCheck` | `EscapeCheck` |
| `background_parser` | Transfondo -> `Background` | `Background` |
| `race_parser` | Raza/species -> `Race` | `Race` |
| `multiattack_parser` | Multiataje -> `AttackEntry` | `AttackEntry` |
| `legendary_parser` | Acciones legendarias -> `LegendaryState` | `LegendaryState` |
| `lair_loader` | Fichero JSON de guarida -> `LairAction` | `LairAction` |
| `area_classifier` | ¿dc+daño es área? | `bool` |
| `save_builder` | dc+daño -> `SaveDamage`/acciones | `SaveDamage`, `SaveAction`, `AreaSaveAction`, `ConditionAction` |
| `usage_parser` | campo `usage` -> `ActionUsage` | `ActionUsage` |

## `api_client.py` — Cliente HTTP y caché en disco

Cliente sobre **dnd5eapi.co** (versión fija `API_VERSION = "2024"`, `API_BASE_URL = https://www.dnd5eapi.co/api/2024`).

### Excepciones

- `MonsterNotFoundError(ValueError)` — el índice no existe en la API (HTTP 404).
- `NetworkError(RuntimeError)` — sin red, DNS, timeout o HTTP != 404.

### Funciones públicas

- `get_monster(index, force_refresh=False, timeout=15, cache_dir=None) -> dict` — JSON del monstruo. Caché en `cache/monsters/<index>.json`.
- `get_spell(index, ...) -> dict` — JSON del hechizo. Caché en `cache/spells/<index>.json`.
- `get_race(index, ...) -> dict` — JSON de la raza (endpoint `species`). Caché en `cache/races/<index>.json`.
- `get_trait(index, ...) -> dict` — JSON del rasgo (endpoint `traits`). Caché en `cache/traits/<index>.json`.
- `get_background(index, ...) -> dict` — JSON del transfondo. Caché en `cache/backgrounds/<index>.json`.

### Mecánica de caché (todas las funciones)

1. Si existe el fichero de caché y no se fuerza refresco → leer de disco.
2. Si no → petición HTTP a la API.
3. Si tiene éxito → guardar en caché para futuras ejecuciones (si no se puede escribir, no falla).
4. Caché corrupta (JSON inválido) → se ignora y se reintenta la red.

Los directorios de caché están en `.gitignore` (`cache/`) y no se versionan.

## `loader.py` — Carga monstruos como `Combatant`

Función principal: **`load_monster(index, team="NPC") -> Monster`**.

Flujo:
1. `get_monster(index)` trae el JSON crudo.
2. Construye `Abilities` de las 6 características de la ficha.
3. `_parse_proficiencies` — extrae salvaciones y habilidades de `proficiencies` (overrides y competencias).
4. `_parse_monster_attacks` — extrae ataques, acciones de salvación y multiataque.
5. `build_spell_actions` — hechizos del monstruo (cantrips a voluntad + hechizos con slot).
6. `_build_traits` — rasgos pasivos, enganche (cloaker Bite), armas mágicas, magic resistance.
7. `_parse_damage_modifiers` — resistencias, vulnerabilidades, inmunidades (incluye forma «no mágica» B/P/S).
8. `_parse_condition_immunities` — inmunidades a condiciones.
9. Construye `Monster` con todos los campos (nombre, PV, CA, tamaño, habilidades, ataques, etc.).

### Helpers internos clave

- `_armor_class_value(raw)` — CA como número, lista o dict.
- `_parse_damage_modifiers(values)` — separa tipos simples del tipo completo «bludgeoning, piercing, and slashing from nonmagical weapons» (no mágico). Textos complejos se omiten con `warnings.warn`.
- `_parse_condition_immunities(values)` — condiciones inmunes; omite `exhaustion` y las de `EXCLUDED_CONDITIONS`.
- `_parse_attack_actions` — clasifica cada acción: ataque regular, salvación, condición, estado (enlarge/invisibility) o multiataje (texto libre, se salta).
- `_parse_multiattack` — segunda pasada: resuelve Multiataje estructurado vs texto libre.
- `_build_legendary` — envuelve acciones y añade acciones de guarida (`load_lair`).

### Relación con el bloqueo quipper (O43h)

`load_monster` lanza `MonsterNotFoundError` cuando el monstruo no existe (quipper, CR 0.5, estaba en `WILD_SHAPE_FORMS_BY_CR` del druida pero no en la API ni en caché). El fix en `druid/features.py:_get_beast_statblock` captura esta excepción para que Wild Shape falle silenciosamente en vez de estrellar el combate.

## `spell_parser.py` — Interpreta hechizos de la API

Función principal: **`parse_spell(raw, monster_name, spellcasting) -> Spell | None`**.

La API 2024 devuelve hechizos con campos de texto libre (no estructurados como la SRD 2014). El parser usa expresiones regulares para extraer:

- **Nivel, escuela, tiempo de lanzamiento, alcance, duración, concentración.**
- **Daño**: objeto `damage` con `damage_at_slot_level`, o texto («base damage is 12d6», «increases by 1d6 for each slot level above 1»).
- **Curación**: «regains X Hit Points» (+ upcast).
- **Ataque de hechizo**: «Make a ranged/melee spell attack», con elementos separados (Magic Missile: 3 dardos).
- **Salvación**: «a Constitution saving throw», «half as much damage».
- **Condición**: «have the Charmed condition», «or fall Prone», «Failure: The target has the Paralyzed condition».
- **Escalado de cantrips**: «levels 5 (2d6), 11 (3d6), and 17 (4d6)».

### Hechizos con parseo especial (vocabulario cerrado)

Cada dominio de clérigo y algunos hechizos base tienen función propia:

- **Life**: Aid, Lesser/Greater Restoration, Mass Cure Wounds, Death Ward, Bless, Aura of Life.
- **Arcana**: Magic Missile (3 dardos de fuerza), Magic Weapon (+1/+2/+3).
- **Forge**: Searing Smite, Heat Metal, Elemental Weapon, Protection from Energy.
- **Order**: Hold Person, Heroism, Slow, Compulsion, Dominate Person, Mass Healing Word, Zone of Truth, Locate Creature, Commune.
- **Trickery**: Mirror Image (75% miss), Blink (50% miss + etéreo).
- **War**: Shield of Faith (+2 CA), Spiritual Weapon, Crusader's Mantle, Spirit Guardians, Freedom of Movement, Stoneskin.
- **Grave**: Ray of Enfeeblement, Vampiric Touch, Blight, Death Ward, Antilife Shell.
- **Peace**: Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity.
- **Twilight**: Moonbeam, See Invisibility, Aura of Vitality, Aura of Life.
- **Base**: True Strike.

### Estado de hechizos (`SPELL_STATES`)

Vocabulario cerrado de hechizos de estado: guidance, charm person, faerie fire, enlarge/reduce, divine favor, hunter's mark. Cada uno mapea a `(condición, destino, necesita salvación)`.

### Hechizos ignorados

Rituales, utilidades y efectos sin combate se marcan con `spell.ignored` y se omiten del pool de PJ. Ejemplos: Zone of Truth, Locate Creature, Commune, Sending, etc.

## `trait_parser.py` — Interpreta rasgos de monstruos

Función principal: **`parse_traits(monster_json) -> list[Trait]`**.

Recorre `special_abilities` y `reactions` de la ficha. Solo devuelve rasgos registrados en `dnd_sim.rules.traits.TRAIT_CLASSES`; el resto (flavor, exploración, gestionado por otro módulo) se ignoran **sin aviso**. Si la clase del rasgo declara un campo `usage`, se convierte con `parse_usage`.

## `condition_parser.py` — Interpreta condiciones de texto libre

Función principal: **`parse_condition_effects(action, monster_name, dc_info, allow_extra_patterns=False) -> list[ConditionEffect]`**.

Cuatro casos:

- **(a)** Condición tras fallo de salvación: «saving throw or be <cond>». CD del campo `dc` o del texto.
- **(a2)** Texto 2024: «Failure: The target has the <cond> condition» (CD en «X Saving Throw: DC N»).
- **(b)** Condición sin salvación pero con prueba de escape: «DC 12 Strength check» o «escape DC 16».
- **(b2)** Texto 2024: «it has the Prone condition» sin salvación (dura 1 ronda, como knocked prone).
- **(c)** Condición mencionada sin salida (ni salvación ni escape): aviso y no se aplica.

Condiciones excluidas (`EXCLUDED_CONDITIONS`): aviso y no se aplican. Duraciones: «for 1 minute» = 10 rondas, «for 1 hour» = fin del combate, «until the end of ... next turn» = 1 ronda.

## `escape_parser.py` — Pruebas de escape

Función principal: **`parse_escape(desc, monster_name, action_name) -> EscapeCheck | None`**.

Formatos:
- «DC 12 Strength check»: prueba explícita con característica (FUE o DES → Atletismo/Acrobacias), puede consumir acción («As an action»).
- «escape DC 16»: sin característica, se usa FUE o DES, no consume acción.

Devuelve `None` si no hay prueba de escape.

## `background_parser.py` — Transfondos

Funciones: **`parse_background(data) -> Background`**, **`load_background(index) -> Background`**.

Extrae competencias del JSON: skills (`skill-*` o nombres libres 2014), herramientas (`tool-*`, `instrument-*`, «Tools», «Kit», etc.), idiomas (`language-*`). Textos de elección («Choose any two...») se ignoran. No hay catálogo local: solo se descarga el transfondo que se pide.

## `race_parser.py` — Razas / species

Funciones: **`parse_race(data, traits) -> Race`**, **`load_race(index) -> Race`**.

Extrae de la raza y sus rasgos:
- Habilidades fijas y a elegir (normalizadas con `normalize_skill`).
- Hechizos que aprende: frases del SRD en la descripción del rasgo («know the X cantrip», «learn the X spell», tabla «Level N. X»).

Los bonos de característica racial **no** se recogen (se asumen ya reflejados en las características del PJ).

## `multiattack_parser.py` — Multiataje

Funciones: **`extract_multiattack_alternatives(raw_action)`**, **`resolve_multiattack(alternatives_raw, attacks, actions, monster_name)`**.

Formatos de la API:
- `multiattack_type: "actions"`: una alternativa con todos los ataques.
- `multiattack_type: "action_options"`: una alternativa por opción (cada opción puede ser grupo o acción única).

Las entradas se resuelven contra los ataques y acciones ya cargados del monstruo. Entradas sin coincidencia (p. ej. Presencia aterradora) se ignoran. Conteos no numéricos (hidra) se omiten con aviso.

## `legendary_parser.py` — Acciones legendarias

Función principal: **`parse_legendary(monster_json, loaded_actions) -> LegendaryState | None`**.

Clasificación de cada entrada (en orden):
1. **Datos estructurados**: attack_bonus + damage, o dc + damage, o dc + condición.
2. **Referencia por nombre** a una acción ya cargada del monstruo (vocabulario cerrado, palabra completa).
3. **Texto libre con patrón cerrado** (`DC N <ability> saving throw or take NdN+X <type> damage`).
4. **Omisión con aviso**: movimiento, detección, curación, conjuro, utilidad.

También lee **Resistencia legendaria** de `special_abilities` (usos por día). Puntos legendarios por ronda: valor base de tabla (`LEGENDARY_POINTS_OVERRIDES`) + `LEGENDARY_LAIR_BONUS` (la API no los da, es lore del SRD).

## `lair_loader.py` — Acciones de guarida

Función principal: **`load_lair(index) -> list[LairAction]`**.

Lee ficheros del repo en `data/lairs/<index>.json` (datos del repo, no de la API). Esquema estricto: lista de acciones con `kind` en `{attack, save_damage, area_save_damage, condition}`. Cualquier campo desconocido lanza `ValueError` (error de escritura, no caso a omitir). Un monstruo sin fichero no tiene guarida (no se avisa).

## `area_classifier.py` — ¿Es área?

Función: **`is_area_action(action) -> bool`**.

Heurística conservadora sobre el texto `desc`: área si contiene «each creature» + palabras clave (`in that area`, `in that line`, `cone`, `radius`, `sphere`). Validado contra las 36 acciones dc+daño de la SRD 2014 (33 área, 3 objetivo único). Frágil por naturaleza (texto libre).

## `save_builder.py` — Construcción de efectos de salvación

Funciones:
- **`damage_options(entry)`** — opciones de daño (formato con `choose`/`from`/`options`).
- **`damage_dice_of(entry)`** — dados de una entrada de daño.
- **`damage_type_of(entry)`** — tipo de daño (default bludgeoning).
- **`build_save_effect(dc_info, damage_entry) -> SaveDamage | None`** — efecto de daño con salvación (`magical=False` por defecto).
- **`build_save_action(action, effect, usage, condition)`** — `SaveAction` o `AreaSaveAction` según el clasificador de área.
- **`build_condition_action(action, effect, usage)`** — `ConditionAction` (área o objetivo único).

## `usage_parser.py` — Campo `usage` de la API

Función principal: **`parse_usage(raw_usage, monster_name, action_name) -> ActionUsage | None`**.

Formatos soportados:
- `None` / «at will»: sin uso limitado (devuelve `None`).
- `per day` con `times`: uso por día (un combate = un día con descansos hechos).
- `recharge on roll` con `dice` y `min_value`: recarga por tirada.
- `recharge after rest`: se trata como uso por combate (1 uso).

Cualquier otro tipo lanza `UnknownUsageError` (tras avisar) y la acción se omite.

## Convenciones y reglas

1. **`data` consume, no es consumido por `rules`/`model`**: `rules` y `model` no importan de `data`. `data` traduce JSON externo al dominio interno.
2. **Caché en disco**: todas las descargas se guardan en `cache/` (`.gitignore` lo excluye). Los tests usan fixtures y no acceden a la red.
3. **Texto libre frágil**: los parsers de hechizos, condiciones y multiataje usan regex sobre `desc`. Si un monstruo o hechizo se clasifica mal, hay que añadir una excepción documentada con `# TODO`.
4. **Omitir sin romper**: entradas malformadas o no modeladas se omiten (con `warnings.warn` cuando aporta información útil), nunca estrellan la carga de un monstruo.
5. **Documentación en español**: docstrings y comentarios en español, UTF-8, `from __future__ import annotations`.

## Archivos relacionados

- `ARCHITECTURE.md` — reglas de capa y arquitectura general.
- `docs/core.md` — documentación de la capa `dnd_sim/core` (primitivas y tablas de clases).
- `tests/datos/` — tests de la capa data.
- `cache/` — caché de API no versionada (monsters, spells, classes, backgrounds, races, traits).
- `data/lairs/` — ficheros de guarida del repo (datos estructurados, no de la API).

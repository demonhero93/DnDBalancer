# Matriz de campos del Editor de PJ — soporte del motor (dnd_sim)

Tabla de referencia para decidir qué campos del `EditorPanel` son editables y cuáles son solo lectura (`[MOTOR NO CONECTADO]` / `[PENDIENTE]`).

Fuente de verdad leída: `dnd_sim/model/combatant.py` (`Combatant`, `PlayerCharacter`), `dnd_sim/rules/classes/base.py` (`apply_class`). No se modifica el motor desde la GUI.

## Leyenda

- **Editable**: el motor acepta el campo y la GUI lo guarda (vía `overrides` → `_apply_overrides`).
- **Solo lectura (motor)**: el motor lo calcula o lo carga de plantilla; la GUI lo muestra pero no permite editarlo.
- **[PENDIENTE]**: campo que el motor declara pero aún no conecta completamente con el flujo de generación/vista previa de la GUI. Se muestra con aviso `[PENDIENTE]`.
- **[MOTOR NO CONECTADO]**: campo que el motor tiene (`race`, `background`, `traits`) pero la GUI no puede escribir porque no hay ruta de guardado/validación en el pipeline. Se indica en la UI.

## Campos por pestaña del EditorPanel

### Base (clase, subclase, nivel)

| Campo | Estado | Notas |
|-------|--------|-------|
| `class_key` | Editable | `apply_class(pj, class_name, ...)` valida que exista en `CLASSES`. |
| `subclass_key` | Editable | `apply_class` valida que pertenezca a la clase; `min_level` vía `get_subclass_min_level`. |
| `level` | Editable | `PlayerCharacter.level`; recalcula `proficiency` (tabla PHB). |

### Estadísticas (características, PV, CA, competencia)

| Campo | Estado | Notas |
|-------|--------|-------|
| `abilities` (STR/DEX/CON/INT/WIS/CHA) | Editable | `Combatant.abilities` (`Abilities`). `apply_overrides` acepta `abilities` parcial (solo las distintas). |
| `hp` / `max_hp` | Editable | `Combatant.max_hp` / `hp`. |
| `ac` | Editable | `Combatant.ac`. |
| `proficiency` | Solo lectura (motor) | `proficiency_bonus(level)`; se recalcula automáticamente al cambiar `level`. No se edita directamente. |

### Ataques

| Campo | Estado | Notas |
|-------|--------|-------|
| `attacks[]` (name, damage, ability, range) | Editable | `Combatant.attacks` (`list[Attack]`). `apply_overrides` valida cada ataque: `name, damage, ability, range` requeridos; `ability ∈ {str,dex}`; `range ∈ {melee, ranged, "melee or ranged"}`; `mastery` opcional. |
| Ataque por defecto de plantilla | Solo lectura (motor) | Viene de `party_templates.py`; se sobreescribe si el usuario añade ataques en overrides. |

### Equipo (arma, armadura, escudo, objetos)

| Campo | Estado | Notas |
|-------|--------|-------|
| Todo el equipo | **[MOTOR NO CONECTADO]** | `Combatant.weapons` existe pero el motor no lo usa en el flujo de PJ/preview. Se muestra `—` con aviso `equipment.notice` (`[PENDIENTE]`). |

### Hechizos

| Campo | Estado | Notas |
|-------|--------|-------|
| `spellcasting_ability`, `spell_save_dc`, `spell_attack_bonus` | Solo lectura (motor) | Calculado por `rules.spells.aplicar_lanzamiento` / `base_caster.py`; no se edita a mano. |
| `spell_slots` (slots por nivel) | Solo lectura (motor) | `Combatant.spell_slots` (`SpellSlots`); `reset()` los restaura (un combate = un día). |
| Lista de hechizos conocidos / preparados | **[PENDIENTE]** | `race.spells` / `spell_list` existen en `apply_class` kwargs pero "pendientes de conectar con el sistema de hechizos". Se muestra `spells.notice` (`[PENDIENTE]`). |

### Origen (raza, trasfondo, rasgos)

| Campo | Estado | Notas |
|-------|--------|-------|
| `race` | **[MOTOR NO CONECTADO]** | `PlayerCharacter.race` + `apply_race()` existen, pero la GUI no tiene ruta de guardado. Solo lectura con aviso. |
| `background` | **[MOTOR NO CONECTADO]** | `PlayerCharacter.background` + `apply_background()` existen (añaden `skill_proficiencies`/`tool_proficiencies`), pero no conectados al editor. Solo lectura con aviso. |
| Rasgos por nivel (features/traits) | Solo lectura (motor) | `Combatant.traits` (rellena `load_monster`) + features de clase/subclase. La GUI los lista como solo lectura con `origin.traits`. Avisa si el nivel no tiene rasgos de subclase (`warning_no_subclass_features`). |

## Reglas de guardado (overrides)

`buildPartyRecipe()` envía por miembro `{class_key, subclass_key, level, overrides, template_name}`.

`overrides` = diff del miembro actual vs su `baseline` (plantilla al generarse). Solo claves válidas del backend (`_apply_overrides`):

- `level`, `abilities` (parcial, solo las distintas), `hp`, `max_hp`, `ac`, `attacks`, `skills`, `save_proficiencies`, `skill_expertise`, `spell_list`, `race`, `background`.

`name` NO se guarda en overrides (no está en `valid_keys` del backend).

## Decisiones de UI

- Campos **[MOTOR NO CONECTADO]** (`race`, `background`, equipo) se renderizan con `[MOTOR NO CONECTADO]` y valor `—`, sin inputs editables.
- Campos **[PENDIENTE]** (hechizos conocidos, equipo) se renderizan con aviso `[PENDIENTE]` (`spells.notice`, `equipment.notice`).
- Al cambiar `class_key`/`subclass_key`, `save_editor` pone `party_mode: "manual"` (re-claseo exige rebuild manual del grupo).

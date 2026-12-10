## Eldritch Knight (PHB 2024)

Primera clase/subclase lanzadora real sobre la mecánica común:

- **Registro**: `CLASSES["fighter"].subclasses["eldritch_knight"]`
  (`rules/classes/fighter/subclasses/eldritch_knight.py`), nivel 3,
  `ELDRITCH_KNIGHT_SPELLS` = INT, lista `wizard`, progresión `third`,
  `escuelas is None` (sin restricción PHB de evocación/abjuración;
  decisión del maintainer, ver «Eldritch Knight: plan de sesión» en
  `TODO.md`). Tablas de preparados/trucos en `core/classes.py`.
- **Punto de consulta de sustitución**: `_sustituir_ataque_por_hechizo`
  en `model/actions.py` (duck-typing, SIN entrada en `HOOK_NAMES`),
  llamado por los bucles de `MultiattackAction` y `WeaponAttackAction`
  antes de la utilitaria, con `saltar`/`consumidos`/`total_ataques`.
  War Magic (7) reemplaza UN ataque por un truco; Improved War Magic
  (18) añade hechizos nivel 1-2 a coste 2 con UN `pick` conjunto
  equiprobable (decisión: `["no", *etiquetas]`). Solo gasta RNG si el
  rasgo está elegible; NO restringe la Oleada de Acción (la Oleada
  excluye solo `es_accion_magia`).
- **Eldritch Strike (10)**: `after_attack_roll` (hook ya existente,
  despacho solo sobre rasgos del ATACANTE) marca
  `strike_marks[nombre] = ronda + 2` (shortcut Vex para «hasta el
  final de tu siguiente turno») y `modificar_salvacion` (duck-typing vía
  `roll_modifiers._modificar_tirada`) da desventaja una sola vez,
  solo con `ctx.actor is owner` (shortcut documentado de «contra
  hechizo del dueño»). `reset()` limpia las marcas.
- **Reenvío de kwargs**: `apply_class` (`rules/classes/base.py`)
  separa los kwargs que solo declara el apply de la subclase
  (`lista`/`cantrips`/`spells`) y se los pasa; los compartidos
  (`rng`) van a ambas llamadas. Los calls existentes no cambian.
- **Datos sin efecto (freeze en `tests/clases/fighter/test_eldritch_knight.py`)**
  War Bond (3) y Arcane Charge (15); límites: distancia/movimiento,
  reacciones de hechizo, rituales/utilidad.
- **Plantilla CLI**: 6ª entrada de `PARTY_TEMPLATES` en `main.py`
  («Caballero», `spell_list="wizard"`), con `lista` cargada de forma
  perezosa solo si la plantilla declara la clave (caché de
  `load_class_spell_list` primero; red solo sin caché).


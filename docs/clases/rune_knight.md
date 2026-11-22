## Rune Knight (TCE)

- **Rune Carver (3)**: tablas nuevas `runes_known_count` /
  `giants_might_die_sides` / `rune_uses` / `runic_shield_uses` /
  `giants_might_uses` + pool `RUNES` en `core/classes.py`; runas
  conocidas 2/3/4/5 por nivel, kwarg `runes` validado (patrón
  maniobras de Battle Master) y `sample` con RNG de creación; una
  invocación por combate y runa (`rune_uses`: 1; 2 desde 15 con
  Master of Runes); CD de runas y de Fire/Stone 8 + PB + mod CON.
- **Giant's Might (3)**: `GiantsMightAction` (usos = PB); durante
  todo el combate Grande (`size_base`, patrón Giant Stature), ventaja
  en pruebas y salvaciones de FUE (consulta A3) y daño extra 1d6
  (d8 desde 10, d10 desde 18) una vez por turno.
- **Consulta A3 en `roll_modifiers`**: `modificar_salvacion` /
  `modificar_prueba` por duck-typing (sin entrada en `HOOK_NAMES`,
  con `fusionar_modo`); complementa a los hooks existentes y
  `skill_check` pasa la característica efectiva.
- **Runic Shield (7)**: walker NUEVO `_repetir_d20_del_bando` (sin
  `HOOK_NAMES`) + método `repetir_d20` en el rasgo: reacción que
  fuerza al atacante de un aliado impactado a repetir el d20; usos =
  PB.
- **Runas (7-15)**: frost (+2 pruebas/salvaciones FUE y CON vía
  consulta A3) e hill (resistencias temporales a F/P/C con lista de
  fuente propia + resistencia pasiva a veneno), ambas con
  `RuneInvokeAction`; fire (`extra_attack_damage`: 2d6 fuego +
  salvación → `RESTRAINED` con marcas `fire_runa`/`fire_runa_hasta`
  en `CombatState`); stone (`on_any_turn_end` → Hechizado +
  Incapacitado, CD con `_cd_runa`); storm (`grant_attack_modifiers`
  en `HOOK_NAMES`: ventaja/desventaja por alianza, pick de reacción
  patrón Protección); cloud (walker `_redirigir_del_bando` +
  `redirigir_ataque` en el punto de Warding, CA recalculada contra
  el nuevo objetivo).
- **Ganchos nuevos (6)**: `on_any_turn_start` / `on_any_turn_end` en
  `Trait`, en `HOOK_NAMES` (28 hooks) y dispatch en
  `engine/combat/encounter.py`.
- **Master of Runes (15)**: 5 runas conocidas y 2 invocaciones por
  runa (tablas A1).
- **Datos sin efecto (freeze en `tests/clases/fighter/test_rune_knight.py`)**:
  Bonus Proficiencies, crecimiento de Great Stature, alcance +5 ft y
  velocidad 0 de Stone, runas despertadas, pruebas características de
  Storm y ventaja de Hill en salvaciones de veneno.


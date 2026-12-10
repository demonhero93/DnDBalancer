## Samurai (XGE)

- **Tablas A1**: `fighting_spirit_uses` (3), `fighting_spirit_temp_hp`
  (0/5/10/15) y pool `SAMURAI_BONUS_SKILLS` en `core/classes.py`.
- **Fighting Spirit (3)**: activación en `on_turn_start` con `pick`
  «no»/«sí» (decisión documentada: la ACTION va antes que la BONUS y
  no existe punto previo); gasta la acción adicional en
  `ctx.resources`, PV temporales sin acumulación (política `max`,
  patrón Vitality Surge), ventaja en `modify_attack_modifiers` solo
  con arma del MISMO turno; el flag se apaga en `on_any_turn_end`.
- **Elegant Courtier (7)**: salvación de SAB o INT/CAR con `pick` en
  `apply_samurai` (semilla 0 de creación); el bonificador igual al
  mod SAB en Perspicacia/Persuasión es dato sin efecto.
- **Rapid Strike (15)**: consulta duck-typing `renunciar_ventaja` en
  `engine/combat/attack.py` tras el modo de ventaja y antes del d20
  (sin entrada en `HOOK_NAMES`); al renunciar → modo normal sin
  desventaja añadida + ataque adicional al FINAL de `attack_roll`,
  flag por turno limpiado en `on_turn_start`.
- **Strength Before Death (18) — versión DIFERIDA (decisión del
  mantainer)**: `on_reduced_to_zero_hp` con guards SIN RNG (nivel 18,
  1 uso, reacción libre, sin Incapacitado, `ctx`/`rng`) y `pick`
  «no»/«sí» pone `Combatant.en_pie_pendiente` (lo cuenta
  `Combatant.alive`) y encola en `CombatState.turnos_extra_pendientes`
  (campo no serializado). `encounter._procesar_turnos_extra` corre al
  final de `_turno` (antes de la guarida) y juega el turno extra con
  la MISMA función `_turno`; sin curación acaba a 0 → `mark_dead`.
  Daño adicional durante el pendiente lo retira de la cola y lo mata
  (`_liberar_turno_extra` en `rules/damage_mitigation.py`); curación por encima
  de 0 lo libera. Sin salvaciones de muerte (aproximación); no se
  encadena (1 uso por combate).
- **Datos sin efecto (freeze en `tests/clases/fighter/test_samurai.py`)**: idioma
  alternativo de Bonus Proficiency, bonificador social de Elegant
  Courtier, Tireless Spirit y salvaciones de muerte; reaperturas
  condicionadas en `TODO.md`.


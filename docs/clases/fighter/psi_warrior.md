## Psi Warrior (PHB 2024)

- **Psionic Power (3)**: tablas nuevas `psionic_dice_count` /
  `psionic_die_sides` / `bulwark_targets` en `core/classes.py`;
  reserva única de dados (2 × PB) compartida por todos los rasgos;
  un combate = un día descansado (`reset` los rellena).
- **Protective Field (3)**: walker NUEVO `_proteccion_psionica` en la
  fase 1a de `rules/damage_mitigation.py` (entre `reduce_damage_to_allies` y los
  PV temporales), que recorre TODOS los combatientes incluido el
  target; duck-typing por `getattr`, sin entrada en `HOOK_NAMES`.
  Guards sin RNG (nivel ≥ 3, daño > 0, objetivo = dueño o aliado
  vivo — nunca enemigos —, reacción libre compartida, dados) y
  `pick` «no»/«sí»; reduce `max(1, dado + mod INT)` sin bajar de 0.
- **Psionic Strike (3)**: walker NUEVO `_dano_extra_de_rasgo` en
  `engine/combat/attack.py`, tras el `inflict_damage` principal y
  antes del bucle `extra_damage` (duck-typing, sin `HOOK_NAMES`);
  daño de fuerza `dado + mod INT` una vez por turno (flag; solo
  armas — `spell_attack` queda excluido —, los naturales cuentan).
- **Telekinetic Thrust (7)**: al gastarse el dado, salvación de FUE
  CD 8 + PB + mod INT → `PRONE` con `EscapeCheck`; el empuje de 10 ft
  es dato sin efecto.
- **Guarded Mind (10)**: resistencia permanente a psíquico (patrón
  Storm Soul, sin acumular) + purga de Hechizado/Asustado en
  `on_turn_start` con `pick` y `remove_condition`.
- **Bulwark of Force (15)**: `PsiBulwarkAction` (acción bonus,
  `usage=None`); campo nuevo `cobertura_bulwark` (ref al dueño) en
  `CombatState` + `effective_ac` +2 (máx. con `at_range`, sin sumar)
  y salvaciones de DES +2 mientras el dueño siga vivo y sin estar
  Incapacitado (`can_act`); uso gratuito primero y luego un dado.
- **Telekinetic Master (18)**: `TelekineticMasterAction` +
  `TelekineticMasterAttackAction` (helper `attack_roll` +
  `copy.copy(context)`, patrón Unwavering Mark); concentración
  SIMPLE: flag mientras el dueño no esté Incapacitado ni muerto, SIN
  salvaciones de CON («concentración parcial» en `TODO.md`).
- **Datos sin efecto (freeze en `tests/clases/fighter/test_psi_warrior.py`)**:
  Telekinetic Movement y Psi-Powered Leap (sin movimiento), empuje
  de 10 ft de Thrust, distancias de 30 ft y el efecto de Telekinesis
  (solo concede el ataque adicional).


## Cavalier (XGE)

- **Warding Maneuver (7)**: hook nuevo `defensa_ante_ataque` en
  `HOOK_NAMES`; el motor lo consulta en el paso 6 de `attack_roll`
  con `_defensa_del_bando` (enumera el bando del OBJETIVO con
  `_bando_del`, la misma enumeración que `reduce_damage_to_allies`)
  cuando el golpe iba a entrar o es crítico. Devuelve
  `SimpleNamespace(ac_extra, resistencia)`: la CA extra recalcula el
  impacto (el 20 natural siempre impacta) y la resistencia es una
  concesión temporal del tipo SOLO durante `apply_damage_modifiers`
  (no se acumula con la resistencia previa del tipo). Reacción
  compartida con Parry/Riposte/Hold the Line.
- **Unwavering Mark (3)**: marca tras impactar (`after_attack_roll`),
  desventaja en `consumir_marcas` (campo propio `marca_cavalier`),
  ataque especial `CavalierMarkAttackAction` armado desde
  `inflict_damage` (punto central con fuente: cubre salvaciones y
  área).
- **Hold the Line (10)**: `_oportunidad_contra_bando` al FINAL de
  `attack_roll` (duck-typing, NO en `HOOK_NAMES`, guard
  `ctx.is_reaction`) llama al `ataque_de_oportunidad` del bando del
  atacado. Reinterpretación documentada: sin movimiento en el sim, el
  ataque de oportunidad abstracto se dispara cuando un enemigo ataca
  con tirada a un aliado distinto del dueño (los hechizos de
  salvación no pasan por `attack_roll`).
- **Vigilant Defender (18)**: segunda reacción por ronda
  (`especial_usada_en_ronda` comparada con `ctx.round`) exclusiva de
  Hold the Line, consumida antes que la normal y solo fuera del turno
  propio; simplificación: sin identificador de turno ajeno en `ctx`
  no se aplica la restricción «mismo turno que otra reacción».
- **Ferocious Charger (15)**: `_evaluar_carga` desde
  `after_attack_roll` — UNA evaluación por turno en el primer
  impacto cuerpo a cuerpo, patrón Reckless: constante
  `CHARGE_MOVE_PROBABILITY` = 0.5 en `core/classes.py` y CLI
  `--charge-p` en `main.py` (0.0/1.0 sin RNG); si hay carga, `pick`
  «no»/«sí» y salvación de FUE CD 8 + PB + mod FUE → `PRONE` con el
  `EscapeCheck` de Topple.
- **Datos sin efecto (freeze en `tests/clases/fighter/test_cavalier.py`)**: Born to
  the Saddle (monturas), velocidad 0 de la marca (modelo sin campo
  de velocidad) y los 5 ft de Warding (el sim no guarda posiciones).


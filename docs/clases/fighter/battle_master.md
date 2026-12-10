## Battle Master (PHB 2024)

- **Reacciones (sesión 2)**: Parry (`reducir_dano_recibido`, sobre el
  atacado, antes de `inflict_damage`), Riposte (`reaccionar_al_fallo`,
  tras un fallo cuerpo a cuerpo) y Commander's Strike
  (`sustituir_ataque`, paso 2b). Las tres son duck-typing sobre el
  dueño del rasgo, sin entrada en `HOOK_NAMES`; guards SIN RNG y
  decisión `pick` «no»/«sí». El dado sale de `_tirar_dado`
  (Relentless incluido) y, en los ataques de reacción, viaja en
  `ctx.dano_reaccion` (plano: `daño_base_arma` lo suma sin duplicarlo
  en crítico).
- **Commander's Strike — sesgo documentado, NO deuda**: el aliado se
  elige ANTES de la tirada (paso 2b), mientras que las maniobras de
  impacto se deciden después de conocer el resultado; la decisión no
  es equiprobable con ellas. El dueño gasta el dado, el aliado gasta
  SU reacción. El ataque aliado lleva `r_ctx.is_reaction=True`: no
  reentra en Commander's Strike ni activa maniobras de la sesión 1.
  Congelado en `test_commanders_strike_*` de
  `tests/clases/fighter/test_battle_master.py`.
- **Rally (B1, acción bonus)**: `BattleMasterRallyAction` con
  `usage=None` y patrón Feinting (guards sin RNG + pick «no»/«sí»).
  Exige la maniobra conocida; PV temporales = max(1, dado + mod CAR
  del dueño) con política `max(actual, cantidad)` (no se acumulan,
  patrón aura tundra). No consume la reacción de nadie.
- **Ambush (B3, iniciativa)**: `bonus_iniciativa` lo consulta
  `roll_initiative` con duck-typing puro (el motor no importa
  rules): guards sin RNG + pick «no»/«sí» + un dado de superioridad
  sumado antes del mod DES. La parte de Sigilo es dato sin efecto
  (el motor no tira habilidades en combate). El mismo bucle consulta
  `ventaja_iniciativa()`/`desventaja_iniciativa()` (Champion,
  Remarkable Athlete) y combina las fuentes con la regla estándar:
  solo Champion consume RNG nuevo aquí.


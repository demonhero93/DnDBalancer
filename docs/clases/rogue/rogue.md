## Rogue / Pícaro (PHB 2024)

Base implementada de niveles 1-20, con Assassin (PHB 2024) e
Inquisitive (XGE) como subclases reales. Tablas y funciones
puras en `core/classes/rogue.py` (`ROGUE_*`, `sneak_attack_dice`,
`expertise_count`, `cunning_strike_max_effects`, `stroke_of_luck_uses`);
el rasgo vive en `rules/classes/rogue/features.py` y las acciones bonus
en `rules/classes/rogue/actions.py`. `apply_rogue(pj, skills=(), level=None,
rng=None, expertise=(), poisoner_kit=False)` añade salvaciones de
Destreza e Inteligencia (Sabiduría y Carisma desde nivel 15), herramientas
de ladrón, habilidades validadas, Expertise, Maestría con Armas y las
acciones de nivel 2/3. No toca PG, CA ni ataques.

- **Expertise (1/6)**: 2 habilidades (4 desde nivel 6). Con `expertise=`
  se valida que sean competentes y no se pase del cupo; sin lista se
  eligen con `sample` (RNG de creación). Se suman a
  `pj.skill_expertise`.
- **Weapon Mastery (1)**: 2 armas, `asignar_maestrias` compartido de
  `rules/classes/common.py` (mismo orden de RNG que Fighter).
- **Sneak Attack (1)**: `extra_attack_damage` suma `ceil(nivel/2)d6`
  una vez por turno (flag `sneak_used_this_turn`, se reinicia en
  `on_any_turn_start`). Requiere arma con `properties={"finesse"}` o
  ataque a distancia, Ventaja neta o aliado capaz
  (`_condicion_posicional`), y nada de Desventaja. Los dados se doblan
  en crítico y conservan el tipo de daño del arma. La Ventaja se detecta
  por `ctx.ataque_con_ventaja`/`ctx.ataque_con_desventaja`, que fija
  `attack_damage._resolver_dano_y_efectos` con el modo neto y limpia
  después.
- **Cunning Action (2)**: solo Hide se ofrece
  (`CunningHideAction`, acción bonus, prueba de Sigilo CD 15 → Invisible
  con `break_on_attack=False`, sin cobertura por falta de posiciones).
  Dash y Disengage son dato sin efecto (sin movimiento) y no se ofrecen.
- **Steady Aim (3)**: `SteadyAimAction` marca `ventaja_pendiente`; el
  siguiente ataque gasta la marca y recibe Ventaja
  (`modify_attack_modifiers`). Caduca al empezar el turno propio
  (patrón Feinting Attack).
- **Cunning Strike (5) / Improved (11)**: antes de tirar el Sneak
  Attack se elige con `pick` uniforme entre «sin efecto» y los efectos
  elegibles; los dados pagados se restan antes de tirar y el crítico
  dobla los restantes. Un efecto hasta nivel 10; dos efectos distintos
  desde 11. Efectos: Poison (1d6, exige `poisoner_kit`, CON o
  Envenenado 10 rondas con repetición de CON), Trip (1d6, objetivo
  Large o menor, DES o Derribado con escape STR/DEX CD 10), Daze (2d6,
  CON o el objetivo conserva solo mover/acción/bonus en su siguiente
  turno), Obscure (3d6, DES o Cegado 1 ronda) y Knock Out (6d6, CON o
  Inconsciente 10 rondas con repetición de CON y fin al recibir daño).
  CD = 8 + mod DES + competencia. Se aplican en `after_dealing_hit` solo
  si hubo daño y el objetivo sigue en pie. Withdraw es dato sin efecto
  (sin movimiento).
- **Uncanny Dodge (5)**: `reducir_dano_recibido` gasta la reacción
  compartida del turno para reducir el daño a la mitad (redondeo hacia
  abajo) si ve al atacante y el daño es > 0; la decisión es `pick`
  «no»/«sí».
- **Evasion (7)**: `rules/saves.py` consulta `evasion(ability,
  on_success)` por duck-typing. Salvación de Destreza con `on_success=
  "half"`: éxito → 0, fallo → mitad; sin efecto si está Incapacitado.
- **Reliable Talent (7)**: `modify_check_modifiers` pone
  `minimum_total = 10 + bono` en pruebas de habilidad competentes, que
  equivale a `max(d20, 10) + bono` sin RNG extra.
- **Elusive (18)**: `rules/roll_modifiers.attack_modifiers` descarta las
  fuentes de Ventaja contra el pícaro (antes de la cancelación con
  Desventaja) salvo Incapacitado. La Desventaja se mantiene.
- **Stroke of Luck (20)**: un uso por combate (`reset()` lo restablece)
  para convertir en 20 una prueba (`after_failed_check`), una salvación
  (`after_failed_save`) o un ataque fallido (`golpe_de_suerte`, helper
  duck-typed en `engine/combat/attack.py`; el 20 impacta y es crítico).
  La decisión de gastarlo es `pick` «no»/«sí».

Datos sin efecto congelados por test: Thieves' Cant (sin idiomas) y
Cunning Action Dash/Disengage y Cunning Strike Withdraw (sin
movimiento/posiciones).

### Cómo añadir una subclase

1. Crear `rules/classes/rogue/subclasses/<clave>.py` con un
   `SubclassDef(name="<nombre visible>", class_name="rogue",
   min_level=3, apply=...)` y su rasgo (`Trait`). Si crece, paquete con
   `__init__.py`, `features.py` y `actions.py` (patrón `battle_master/`).
2. Registrarla en `rules/classes/rogue/__init__.py` dentro del dict
   `subclasses` de `ROGUE_CLASS`.
3. Reexportar los símbolos nuevos en `rules/classes/__init__.py` y en la
   fachada `dnd_sim/__init__.py` si son API pública.
4. Tests en `tests/clases/rogue/test_<clave>.py` con
   `apply_class(pj, "rogue", "<clave>", level=3)`; el contrato de
   registro (nivel mínimo 3, subclase desconocida) ya está congelado en
   `tests/clases/rogue/test_subclases.py`.
5. Actualizar `ARCHITECTURE.md` (tabla de paquetes con fachada) y el
   bloque Pícaro de `PASOS-ANTERIORES.txt`.

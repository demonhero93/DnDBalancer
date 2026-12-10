## Monk / Monje (PHB 2024)

Base implementada de niveles 1-20, sin subclases. Tablas y funciones
puras en `core/classes/monk.py` (`MONK_*`, `martial_arts_die`,
`focus_points`, `unarmored_movement_bonus`, `extra_attacks_for`,
`monk_save_dc`, `stunning_strike_dc`, `deflect_reduce_damage`,
`deflect_redirect_damage`); el rasgo vive en
`rules/classes/monk/features.py` y las acciones bonus en
`rules/classes/monk/actions.py`. `apply_monk(pj, skills=(), level=None,
rng=None)` añade salvaciones de Fuerza y Destreza, las 2 habilidades
indicadas (validadas contra la lista de la clase). No toca PG, CA ni
ataques: el PJ llega con sus características finales. Unarmored Defense
se aplica como `max(ac, 10+DEX+WIS)` (patrón Bárbaro).

- **Unarmored Defense (1)**: sin armadura ni escudo, CA = 10 + mod DES
  + mod SAB. Dato sin efecto si lleva armadura/escudo.
- **Martial Arts (1)**: solo sin armadura/escudo y con arma de Monje
  (cuerpo a cuerpo simple o marcial con Light) o golpe sin armas:
  a) dado de Artes Marciales sustituye al dado base (usa el mayor);
  b) ataque y daño con DEX en lugar de FUE (mayor de los dos, como
     Finesse); c) golpe sin armas adicional como acción adicional (NO
     exige acción Atacar en 2024). `MartialArtsBonusAction` usa `pick`
     y `attack_roll`.
- **Monk's Focus (2)**: reserva de PF = nivel (0 en nivel 1). Se
  recarga en `reset()` (patrón Psi Warrior). CD = 8 + mod SAB + PB.
- **Flurry of Blows (2)**: acción adicional, gasta 1 PF, 2 golpes sin
  armas (3 desde nivel 10). No exige acción Atacar. Alternativa al
  golpe adicional gratuito. `FlurryOfBlowsAction`.
- **Patient Defense (2)**: acción adicional, gasta 1 PF = Dodge.
  Nivel 10: +2dAM PG temporales. Dodge da desventaja a atacantes y
  ventaja en salvaciones de DES (usa `state.dodging` existente).
  `PatientDefenseAction`.
- **Step of the Wind (2)**: Dash/Disengage/saltos = dato sin efecto.
- **Deflect Attacks (3, reacción)**: reduce daño 1d10+DEX+nivel
  (mín 0) si daño es contundente/perforante/cortante. Si reduce a 0,
  gasta 1 PF para redirigir 2dAM+DEX a criatura ≤5 pies (cuerpo) o
  ≤60 pies (distancia); salvación DES (CD de PF) o recibe daño del
  tipo original. `reducir_dano_recibido` hook duck-typing.
- **Extra Attack (5)**: 2 ataques con acción Atacar (tabla
  `extra_attacks_for` compartida con Bárbaro).
- **Stunning Strike (5)**: 1/turno al impactar con arma de Monje o
  golpe sin armas, gasta 1 PF. Objetivo salvación CON (CD de PF).
  Fallo: Stunned hasta inicio siguiente turno del Monje. Éxito:
  marca para ventaja en siguiente ataque contra él (patrón Ambush
  Master). `after_dealing_hit` hook.
- **Empowered Strikes (6)**: daño de golpes sin armas = bludgeoning o
  force (pick uniforme). `get_unarmed_damage_type()`.
- **Evasion (7)**: reutiliza implementación del Rogue (salvación DES
  `half`: éxito 0, fallo mitad; sin efecto si Incapacitado).
- **Heightened Focus (10)**: Flurry = 3 golpes; Patient Defense =
  +2dAM PG temporales. Flag `heightened_focus`.
- **Self-Restoration (10)**: fin de turno, termina uno de
  Charmed/Frightened/Poisoned (pick uniforme). `on_turn_end`.
- **Deflect Energy (13)**: Deflect Attacks vale para cualquier tipo
  de daño (quita filtro B/P/S).
- **Disciplined Survivor (14)**: competencia en TODAS las salvaciones;
  tras fallar una, gasta 1 PF y repite (pick), patrón Indomitable.
  `after_failed_save` + `apply_disciplined_survivor_proficiencies()`.
- **Perfect Focus (15)**: dato sin efecto (PF ya al máximo al empezar
  combate).
- **Superior Defense (18)**: inicio de turno, gasta 3 PF para
  resistencia a todo daño salvo Fuerza (10 rondas / 1 min o hasta
  Incapacitado). Pick uniforme. `modify_incoming_damage` hook (fase
  1) + `on_turn_start` para activar/decay.
- **Epic Boon (19)**: dato sin efecto (tabla).
- **Body and Mind (20)**: dato sin efecto (características finales ya
  en ficha).

Datos sin efecto congelados por test: Unarmored Movement (movimiento),
Step of the Wind, Slow Fall, Acrobatic Movement, Perfect Focus,
Uncanny Metabolism, Body and Mind, Epic Boon.

### Cómo añadir una subclase

Ver `docs/receta_subclase_monk.md`.

### Escenario dorado

`subclase_monk_base_5` (Monje nivel 5 vs Orco, semilla 42) y
`subclase_monk_base_20` (Monje nivel 20 vs Ogro + Gladiador, semilla
123). Ver `tools/dorado.py`.
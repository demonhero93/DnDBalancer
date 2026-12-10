## Assassin / Asesino (Pícaro, PHB 2024)

Primera subclase real del Pícaro. Requiere `apply_rogue(pj)` previo y
nivel >= 3. El rasgo vive en
`rules/classes/rogue/subclasses/assassin.py`; la tabla de daño extra
(`assassinate_extra_damage`) está en `core/classes/rogue.py`. Se registra
como `"assassin"` en `ROGUE_CLASS` y se aplica con
`apply_class(pj, "rogue", "assassin", level=...)` o
`apply_assassin(pj, level=...)`.

- **Assassinate (3)**: tres efectos automáticos.
  - `ventaja_iniciativa()` da Ventaja en Iniciativa con el enganche
    duck-typed de Feral Instinct (`roll_initiative`); único RNG extra.
  - `modify_attack_modifiers` añade `"Assassinate"` a las fuentes de
    Ventaja en la ronda 1 contra criaturas que aún no están en
    `ctx.turn_taken` (el motor marca ahí a quien empieza su turno
    normal; los turnos extra no cuentan).
  - `dano_de_asesino` suma un extra fijo igual al nivel de Pícaro si el
    Sneak Attack se aplicó en la ronda 1. El extra es una cifra: el
    crítico no lo duplica y no depende de los dados que gaste Cunning
    Strike. Se inyecta antes de resistencias.
- **Assassin's Tools (3)**: competencia con Disguise Kit y Poisoner's
  Kit. Activa `RogueFeatures.poisoner_kit`, que habilita la opción
  Poison de Cunning Strike.
- **Infiltration Expertise (9)**: Masterful Mimicry y Roving Aim son
  datos sin efecto (`masterful_mimicry`, `roving_aim`): el simulador no
  modela disfraces ni movimiento. Sin hook ni RNG.
- **Envenom Weapons (13)**: con el flag `RogueFeatures.envenom_weapons`,
  cada salvación de Poison fallida (la inicial y cada repetición) añade
  2d6 de veneno aparte. Ese daño ignora la resistencia al veneno pero no
  la inmunidad (`apply_damage_modifiers(..., ignore_resistance=True)`).
  La instancia Envenenado guarda `envenom=True` para que `end_turn`
  repita el daño.
- **Death Strike (17)**: si el Sneak Attack se aplicó en la ronda 1, el
  objetivo hace una salvación de Constitución con CD 8 + mod DES +
  competencia (la misma de Cunning Strike). Al fallar, se duplica todo
  el daño del ataque antes de inmunidad/resistencia/vulnerabilidad,
  incluido el extra de Assassinate. El veneno de Envenom Weapons se
  aplica después y no se duplica. Usa `saving_throw` +
  `registrar_resistencia` (Resistencia legendaria).

Decisiones fijas: sin `pick` nuevo (todo es automático); el duplicado de
Death Strike se expone como segundo valor de `dano_de_asesino` y
`engine/combat/attack_damage.py` ya lo aplicaba antes de
`apply_damage_modifiers`; sin el rasgo no se consume RNG.

Tests: `tests/clases/rogue/test_assassin.py`,
`test_assassin_iniciativa.py`, `test_assassin_primera_ronda.py`,
`test_assassin_infiltracion.py`, `test_assassin_envenom.py` y
`test_assassin_death_strike.py`. Escenario dorado:
`subclase_rogue_assassin` en `tools/dorado.json`.

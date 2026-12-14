## College of Swords / Colegio de las Espadas (Bardo, XGE 2017 / TCE 2020)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/swords.py`; se registra como `"swords"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "swords", level=..., fighting_style=...)`
o `apply_swords(pj, level=..., fighting_style="dueling")`.

- **Bonus Proficiencies (3)**: Medium armor, scimitars, Performance (dato sin efecto de combate adicional). Se documentan en `apply_swords`.
- **Fighting Style (3)**: `fighting_style` en `apply_swords` ("dueling" | "two_weapon").
  - *Dueling*: +2 daño con arma de una mano (no two-handed/heavy). Implementado en `SwordsFeatures.get_fighting_style_bonus()`, encadenado en `BardFeatures.get_fighting_style_bonus`.
  - *Two-Weapon Fighting*: añade mod de habilidad a ataque off-hand. `SwordsFeatures.applies_two_weapon_fighting()` encadenado en `BardFeatures.applies_two_weapon_fighting`.
- **Blade Flourish (3)**: Extiende `BardicInspirationAction`. Tras ataque que impacta, gasta 1 inspiración y elige:
  - *Defensive Flourish*: +dado inspiración a AC hasta siguiente turno (`actor.blade_flourish_ac_bonus`).
  - *Slashing Flourish*: +dado daño a objetivo + otra criatura 5ft (splash).
  - *Mobile Flourish*: push 5ft + movimiento gratis sin OA (dato).
  Implementado en `SwordsFeatures.blade_flourish_attack()`, encadenado en `BardFeatures.blade_flourish_attack`. Decisión: `pick` 1/3 si no se especifica.
- **Extra Attack (6)**: Ataca dos veces. `SwordsFeatures.extra_attack = True` encadenado en `BardFeatures.extra_attack`.
- **Master's Flourish (14)**: Blade Flourish con `MASTERS_FLOURISH_DIE` (d6) sin gastar inspiración. `SwordsFeatures.masters_flourish = True`; método `masters_flourish_attack()` encadenado en `BardFeatures.masters_flourish_attack`.

Decisiones fijas: Bonus Proficiencies son dato; Fighting Style depende de armas equipadas (dueling = +2 si arma 1 mano; two_weapon = mod habilidad off-hand); Blade Flourish `pick` 1/3 uniforme; Master's Flourish siempre d6 sin gasto.

Tests: `tests/clases/bard/test_swords.py` (bonus proficiencies, fighting style, blade flourish, extra attack, master's flourish). Escenario dorado: `subclase_bard_swords` en `tools/dorado.json`.
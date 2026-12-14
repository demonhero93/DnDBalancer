## College of Valor / Colegio del Valor (Bardo, PHB 2024)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/valor.py`; se registra como `"valor"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "valor", level=...)`
o `apply_valor(pj, level=...)`.

- **Bonus Proficiencies (3)**: Armadura media, escudos, armas marciales.
  Dato sin efecto (el modelo no guarda competencias de armadura/arma).
- **Combat Inspiration (3)**: La Inspiración Barda gana dos usos
  adicionales:
  - **Daño**: tras impactar con ataque, gasta 1 inspiración y suma
    `bardic_inspiration_die` al daño. Implementado en
    `ValorFeatures.combat_inspiration_damage(attacker, target, rng, ctx)`
    encadenado en `BardFeatures.combat_inspiration_damage`. Decisión:
    `pick` 50% «no»/«sí».
  - **CA**: tras ser atacado (reacción implícita), gasta 1 inspiración y
    resta `bardic_inspiration_die` al ataque enemigo. Implementado en
    `ValorFeatures.combat_inspiration_ac(attacker, target, rng, ctx)`
    encadenado en `BardFeatures.combat_inspiration_ac`. El motor lee
    `ctx.combat_inspiration_ac_reduction`. Decisión: `pick` 50%
    «no»/«sí».
- **Extra Attack (6)**: 2 ataques con la acción Atacar. Se maneja en el
  motor via `extra_attacks_for(level)` (heredado de Fighter).
- **Battle Magic (14)**: Tras lanzar un hechizo con acción bonus, puede
  hacer un ataque con arma como parte de esa misma acción bonus.
  Implementado: `on_spell_cast_bonus` marca `_spell_cast_this_bonus`;
  `battle_magic_extra_attack` consulta la marca y decide con `pick` 50%
  «no»/«sí». `on_turn_start` limpia la marca. Hooks encadenados en
  `BardFeatures`.

Decisiones fijas: Combat Inspiration (daño y CA) usan `pick` 50% y
consumen inspiración solo si se deciden; Battle Magic usa `pick` 50%.
Sin el rasgo no se consume RNG. Extra Attack es dato de tabla sin RNG.

Tests: `tests/clases/bard/test_valor.py` (combat inspiration daño/CA,
extra attack, battle magic). Escenario dorado: `subclase_bard_valor` en
`tools/dorado.json`.
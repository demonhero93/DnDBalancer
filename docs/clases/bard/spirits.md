## College of Spirits / Colegio de los Espíritus (Bardo, TCE 2020)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/spirits.py`; se registra como `"spirits"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "spirits", level=...)`
o `apply_spirits(pj, level=..., spiritual_focus_item="")`.

- **Guiding Whispers (3)**: *guidance* cantrip gratis, no cuenta contra límite,
  alcance 60ft (vs 30ft normal). Se añade a `pj.extra_cantrips` en `apply_spirits`.
- **Spiritual Focus (3/6)**: Objeto usado como foco de conjuros (dato: `spiritual_focus_item`).
  - Nivel 6+: hechizos de la lista de bardo que curan o dañan añaden
    `spiritual_focus_bonus_die` (d6 nivel 6-10, d8 nivel 11-15, d10 nivel 16+).
    Se encadena en `BardFeatures.apply_spell_damage`.
  - Nivel 6+: Tales from Beyond tira dos veces y elige (50% cada una).
- **Tales from Beyond (3)**: Bonus action, gasta 1 uso de Inspiración Barda,
  `pick` uniforme 1/12 sobre `TALES_FROM_BEYOND_TABLE`. Efectos:
  1. Beast: 1 enemigo 30ft 1d6 necrotic + push 10ft (Str save)
  2. Traveler: 1 aliado 30ft +10ft speed, no OA 1 ronda
  3. Beggar: 1 criatura 30ft heal 1d6 (si full -> temp HP)
  4. Dragon: cono 15ft 1d6 fire (Dex save mitad)
  5. Fiend: 1 enemigo 30ft 1d6 fire, adv next attack vs it
  6. Queen: 1 aliado 30ft +2 AC 1 ronda
  7. Ghost: 1 enemigo 30ft 1d6 necrotic, desadv next save
  8. Hero: 1 aliado 30ft adv next attack/ability check
  9. Mage: recupera 1 slot nivel <= ceil(PB/2)
  10. Mind: 1 enemigo 30ft 1d6 psychic, desadv next attack
  11. Monster: 1 enemigo 30ft 1d6 force, Wis save o frightened 1 ronda
  12. Star: hasta 3 aliados 30ft 1d6 HP cada uno
  Implementado en `SpiritsFeatures.tales_from_beyond` y
  `SpiritsFeatures.tales_from_beyond_twice` (nivel 6+).
- **Mystical Connection (14)**: 1/short rest usa Tales from Beyond sin gastar
  inspiración. Contador `mystical_connection_used` reseteado en short/long rest.
  Se encadena en `BardFeatures.use_mystical_connection`.

Decisiones fijas: `pick` 50% para elegir entre las 2 tiradas en nivel 6+;
`pick` 1/12 uniforme para tabla base; `pick` 50% para decisión de gastar
inspiración en Tales (a nivel de AI, no en la feature). Guiding Whispers es
dato (cantrip extra). Spiritual Focus bonus solo hechizos lista "bard".

Tests: `tests/clases/bard/test_spirits.py` (guiding whispers, spiritual focus,
tales from beyond, mystical connection). Escenario dorado:
`subclase_bard_spirits` en `tools/dorado.json`.
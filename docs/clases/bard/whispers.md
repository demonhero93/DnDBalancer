## College of Whispers / Colegio de los Susurros (Bardo, XGE 2017)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/whispers.py`; se registra como `"whispers"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "whispers", level=...)`
o `apply_whispers(pj, level=...)`.

- **Psychic Blades (3)**: Bonus action tras impactar con ataque de arma,
  gasta 1 uso de Inspiración Barda, suma `psychic_blades_die` (escala con
  `bardic_inspiration_die`: d6/d8/d10/d12) daño psíquico.
  Implementado en `WhispersFeatures.psychic_blades_damage(attacker, target, rng, ctx)`
  encadenado en `BardFeatures.psychic_blades_damage`. Decisión: `pick` 50%
  «no»/«sí»; solo gasta inspiración si se decide.

- **Words of Terror (3)**: 1 minuto hablando a un humanoide → Wis save →
  frightened 1 hora. Dato sin efecto en combate (fuera de combate).

- **Mantle of Whispers (6)**: Reacción al ver morir un humanoide → adopta su
  apariencia 1 hora. Dato sin efecto en combate (disguise social).

- **Shadow Lore (14)**: Acción, gasta 1 inspiración, 1 criatura 30ft Wis save
  (CD = `shadow_lore_save_dc` = 8 + competencia + mod CHA) → falla =
  `charmed` 8 horas (480 rondas), obedece órdenes no suicidas.
  Implementado en `WhispersFeatures.shadow_lore_charm(actor, target, ctx, rng)`
  encadenado en `BardFeatures.shadow_lore_charm`. 1/long rest
  (`shadow_lore_used` reseteado en `reset_long_rest`).

Decisiones fijas: Psychic Blades usa `pick` 50% como Combat Inspiration;
Shadow Lore 1/long rest, consume inspiración, impone condición `charmed`
con duración fija. Words of Terror y Mantle of Whispers son datos sin efecto
en combate.

Tests: `tests/clases/bard/test_whispers.py` (psychic blades, shadow lore,
reset long rest). Escenario dorado: `subclase_bard_whispers` en
`tools/dorado.json`.
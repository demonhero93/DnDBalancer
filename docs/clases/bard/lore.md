## College of Lore / Colegio del Conocimiento (Bardo, PHB 2024)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/lore.py`; se registra como `"lore"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "lore", level=...)`
o `apply_lore(pj, level=..., bonus_skills=(), additional_secrets=())`.

- **Bonus Proficiencies (3)**: 3 habilidades cualesquiera (válidas o no
  para la clase Bardo). Se validan/normalizan y se añaden a
  `pj.skill_proficiencies` en `apply_lore`. Sin efecto de combate
  adicional.
- **Cutting Words (3)**: Reacción tras ver tirada de ataque, daño o
  prueba de habilidad enemiga. Gasta 1 uso de Inspiración Barda y resta
  `bardic_inspiration_die` al d20 enemigo. Implementado en
  `LoreFeatures.cutting_words_reduce(attacker, target, roll, ctx, rng,
  roll_type)` que devuelve el nuevo roll o None. Se encadena en
  `BardFeatures.cutting_words_reduce` (duck-typing). Decisión: `pick`
  50% «no»/«sí»; sin RNG si no hay usos de inspiración.
- **Additional Magical Secrets (6)**: 2 hechizos extra de cualquier
  lista, siempre preparados, no cuentan contra límite. Se pasan en
  `apply_lore(additional_secrets=[...])` y se preparan gratis en el
  caster.
- **Peerless Skill (14)**: Tras fallar una prueba de habilidad o tirada
  de ataque propia, gasta 1 uso de Inspiración Barda y suma
  `bardic_inspiration_die` al d20. Implementado en
  `LoreFeatures.peerless_skill_boost(actor, roll, ctx, rng, roll_type)`
  encadenado en `BardFeatures.peerless_skill_boost`. Decisión: `pick`
  50% «no»/«sí»; solo si `peerless_skill=True` (nivel >= 14).

Decisiones fijas: sin `pick` nuevo en Bonus Proficiencies ni Additional
Magical Secrets (datos); Cutting Words y Peerless Skill usan `pick`
50% y consumen inspiración solo si se deciden.

Tests: `tests/clases/bard/test_lore.py` (bonus skills, cutting words,
additional secrets, peerless skill). Escenario dorado:
`subclase_bard_lore` en `tools/dorado.json`.
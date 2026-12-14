# College of Eloquence (Colegio de la Elocuencia) — PHB 2024 / TCE 2021

> **Master the Art of Persuasion**
>
> Bards of the College of Eloquence master the art of oratory. Persuasion is their weapon, and words are their spells. They learn to sway minds with logic and emotion, and to unravel the defenses of those who oppose them.

---

## Resumen de Rasgos

| Nivel | Rasgo | Tipo | Descripción |
|-------|-------|------|-------------|
| 3 | **Silver Tongue** | Passive | Ventaja en checks CHA (Persuasion/Deception); si fallas, gastas 1 inspiración para reroll sumando el dado |
| 3 | **Unsettling Words** | Reaction | Gasta 1 inspiración: resta dado de inspiración a próximo saving throw enemigo ≤60ft |
| 6 | **Unfailing Inspiration** | Passive | Si una tirada con inspiración falla (attack/check/save), el uso no se gasta (se devuelve) |
| 6 | **Universal Speech** | Passive | Entiendes/hablas todos los idiomas; puedes gastar 1 inspiración para dar entendimiento a otros 1h — **dato sin efecto** |
| 14 | **Infectious Inspiration** | Passive | Cuando criatura usa tu inspiración y tiene éxito, das inspiración a otra criatura (sin gasto, 1/turno) |

---

## Silver Tongue (Nivel 3)

**Ventaja en Persuasion/Deception.** Tienes ventaja en cualquier prueba de Carisma (Persuasión) o Carisma (Engaño).

**Reroll con Inspiración.** Si fallas una prueba de Persuasión o Engaño, puedes gastar un uso de tu Inspiración Barda para volver a tirar el d20 y **sumar el resultado de tu dado de Inspiración Barda** al nuevo resultado.

### Implementación en el Simulador

- `EloquenceFeatures.silver_tongue_advantage(actor, skill)` → `bool` (True para persuasion/deception)
- `EloquenceFeatures.silver_tongue_reroll(actor, roll, skill, ctx, rng)` → `int | None` (nuevo d20 + dado inspiración)

> **Hook:** El motor de skill checks debería consultar `silver_tongue_advantage` para dar ventaja, y en caso de fallo llamar a `silver_tongue_reroll` si el jugador decide gastar inspiración.

---

## Unsettling Words (Nivel 3)

**Trigger:** Una criatura que puedes ver a ≤60ft hace una tirada de salvación.

**Coste:** 1 uso de Inspiración Barda (reacción).

**Efecto:** Tiras tu dado de Inspiración Barda y **restas** el resultado a la tirada de salvación de la criatura.

### Implementación en el Simulador

- `EloquenceFeatures.can_unsettling_words(rasgo_bard)` → `bool`
- `EloquenceFeatures.unsettling_words_penalty(actor, enemy, ctx, rng)` → `int | None` (penalidad = valor del dado)

> **Hook:** `BardFeatures.on_enemy_save(actor, enemy, ctx, rng)` encadena a `unsettling_words_penalty`.

---

## Unfailing Inspiration (Nivel 6)

**Efecto:** Cuando una criatura (incluido tú) gasta un uso de tu Inspiración Barda en una tirada de ataque, prueba de habilidad o tirada de salvación, **y la tirada falla**, el uso de Inspiración Barda **no se gasta** (se devuelve al contador).

### Implementación en el Simulador

- `EloquenceFeatures.unfailing_inspiration_check(actor, roll, roll_type, ctx, rng)` → `bool` (True si devolvió el uso)

> **Hook:** Se llama desde `BardicInspirationAction.execute` modificado cuando la tirada falla. El motor debe informar si la tirada tuvo éxito o falló.

---

## Universal Speech (Nivel 6)

**Efecto:** Entiendes y hablas todos los idiomas. Como acción, puedes gastar 1 uso de Inspiración Barda para elegir una criatura a ≤60ft; esa criatura te entiende y tú la entiendes por 1 hora.

> **Nota:** En el simulador no hay sistema de idiomas. Se implementa como **dato sin efecto** con log informativo.

### Implementación en el Simulador

- Log al aplicar la subclase: `"Universal Speech: entiende/habla todos los idiomas [dato sin efecto]"`

---

## Infectious Inspiration (Nivel 14)

**Trigger:** Una criatura (no tú) usa un dado de tu Inspiración Barda y **la tirada tiene éxito**.

**Coste:** Ninguno (no gasta uso de inspiración).

**Límite:** 1 vez por turno.

**Efecto:** Eliges otra criatura a ≤60ft (no tú, no la que usó la inspiración) que no esté incapacitada. Esa criatura gana un dado de Inspiración Barda (mismo tamaño de dado) que puede usar en la próxima hora.

### Implementación en el Simulador

- `EloquenceFeatures.infectious_inspiration_trigger(actor, target, ctx, rng)` → `bool`
- Estado `_infectious_used_this_turn` reseteado en `on_turn_start`

> **Hook:** El motor debería llamar a este método cuando un aliado gasta inspiración con éxito.

---

## Archivos de Implementación

| Archivo | Contenido |
|---------|-----------|
| `dnd_sim/rules/classes/bard/subclasses/eloquence.py` | `EloquenceFeatures` trait + `apply_eloquence()` |
| `dnd_sim/rules/classes/bard/subclasses/__init__.py` | Export `EloquenceFeatures`, `apply_eloquence` |
| `dnd_sim/rules/classes/bard/__init__.py` | Registro en `BARD_CLASS.subclasses["eloquence"]` |
| `dnd_sim/rules/classes/__init__.py` | Fachada pública |
| `dnd_sim/__init__.py` | Fachada pública raíz |
| `docs/clases/bard/eloquence.md` | Documentación completa |

---

## Uso Programático

```python
from dnd_sim import apply_eloquence, EloquenceFeatures, BardFeatures
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim import PlayerCharacter, Abilities

# Crear bardo nivel 14 con College of Eloquence
pj = PlayerCharacter(name="Cassandra", level=14, abilities=Abilities(8, 14, 12, 13, 11, 18), max_hp=80, ac=14)
apply_bard(pj, level=14)
apply_eloquence(pj, level=14)

eloquence = next(t for t in pj.traits if isinstance(t, EloquenceFeatures))
print(eloquence.silver_tongue)           # True
print(eloquence.unsettling_words)        # True
print(eloquence.unfailing_inspiration)   # True
print(eloquence.universal_speech)        # True
print(eloquence.infectious_inspiration)  # True

# Silver Tongue advantage
has_adv = eloquence.silver_tongue_advantage(pj, "persuasion")  # True
has_adv = eloquence.silver_tongue_advantage(pj, "intimidation")  # False
```

---

## Referencias

- **Player's Handbook (2024)**, p. 66–67: College of Eloquence
- **Tasha's Cauldron of Everything (2021)**, p. 60–61: College of Eloquence
- **Código fuente:** `dnd_sim/rules/classes/bard/subclasses/eloquence.py`
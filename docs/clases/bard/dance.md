# College of Dance (Colegio de la Danza) — PHB 2024 p64

> **Move in Harmony with the Cosmos**
>
> Bards of the College of Dance know that the Words of Creation can't be contained within speech or song; the words are uttered by the movements of celestial bodies and flow through the motions of the smallest creatures. These Bards practice a way of being in harmony with the whirling cosmos that emphasizes agility, speed, and grace.

---

## Resumen de Rasgos

| Nivel | Rasgo | Tipo | Descripción |
|-------|-------|------|-------------|
| 3 | **Dazzling Footwork** | Passive + Action | Unarmored Defense (10+DEX+CHA), Advantage Performance (dance), Agile Strikes (Unarmed Strike al gastar inspiración), Bardic Damage (DEX para atq, daño = dado inspiración + DEX bludgeoning) |
| 6 | **Inspiring Movement** | Reaction | Enemigo termina turno ≤5ft → gasta 1 inspiración → bardo mueve mitad speed + aliado ≤30ft mueve mitad speed (sin OA) |
| 6 | **Tandem Footwork** | Initiative | Al tirar iniciativa, gasta 1 inspiración → tira dado → bonus iniciativa a ti y aliados ≤30ft que ven/oyen |
| 14 | **Leading Evasion** | Passive | DEX save half damage: éxito = 0 daño, fallo = mitad. Comparte con aliados ≤5ft mismo save. No si incapacitado |

---

## Dazzling Footwork (Nivel 3)

**Unarmored Defense.** Mientras no lleves armadura ni escudo, tu CA base = 10 + modificador DEX + modificador CHA.

**Dance Virtuoso.** Ventaja en cualquier prueba de Carisma (Actuación) que involucre baile.

**Agile Strikes.** Cuando gastas un uso de tu Inspiración Barda como parte de una acción, acción bonus o reacción, puedes hacer un **Golpe Desarmado** (Unarmed Strike) como parte de esa misma acción, acción bonus o reacción.

**Bardic Damage.**
- Usas **DEX** en lugar de STR para los tiros de ataque de tus Golpes Desarmados.
- Cuando infliges daño con un Golpe Desarmado, puedes infligir **daño contundente (bludgeoning) igual a una tirada de tu dado de Inspiración Barda + tu modificador DEX**, en lugar del daño normal del golpe.
- **Esta tirada no gasta el dado** de inspiración.

### Implementación en el Simulador

- `DanceFeatures.get_unarmored_ac(actor)` → retorna AC calculado (10+DEX+CHA) si no hay armadura/escudo.
- `DanceFeatures.uses_dex_for_unarmed()` → `True` indica usar DEX para attack rolls de unarmed strike.
- `DanceFeatures.bardic_damage_unarmed(actor, target, ctx, rng)` → retorna daño = dado inspiración + DEX (bludgeoning).
- `DanceFeatures.agile_strikes_unarmed(actor, ctx, rng)` → `True` si se hace el unarmed strike extra (50% chance).

> **Nota:** La integración completa con el motor de combate requiere que `BardicInspirationAction.execute` llame a `agile_strikes_unarmed` y el motor resuelva el unarmed strike usando `bardic_damage_unarmed`.

---

## Inspiring Movement (Nivel 6)

**Trigger:** Cuando un enemigo que puedes ver termina su turno a 5 pies o menos de ti.

**Coste:** 1 uso de Inspiración Barda (reacción).

**Efecto:**
1. Te mueves hasta la mitad de tu velocidad.
2. Un aliado de tu elección a 30 pies o menos también puede moverse hasta la mitad de su velocidad usando su reacción.
3. **Ninguno de estos movimientos provoca ataques de oportunidad.**

### Implementación en el Simulador

- `DanceFeatures.can_inspiring_movement(rasgo_bard)` → `bool`
- `DanceFeatures.inspiring_movement_trigger(actor, enemy, ctx, rng)` → `(bool, half_speed)` — retorna si se activó y distancia de movimiento del bardo.
- `DanceFeatures.inspiring_movement_ally_move(actor, ctx, rng)` → `bool` — si un aliado también se mueve.

> **Hook:** `BardFeatures.on_enemy_turn_end(actor, enemy, ctx, rng)` encadena a `inspiring_movement_trigger`.

---

## Tandem Footwork (Nivel 6)

**Trigger:** Al tirar Iniciativa (si no tienes la condición *Incapacitated*).

**Coste:** 1 uso de Inspiración Barda.

**Efecto:** Tiras tu dado de Inspiración Barda; tú y cada aliado a 30 pies que te pueda ver u oír gana un **bonus a Iniciativa igual al número tirado**.

### Implementación en el Simulador

- `DanceFeatures.tandem_footwork_initiative(actor, ctx, rng)` → `int | None` (bonus a iniciativa o None si no se usa).

> **Hook:** `BardFeatures.on_initiative(actor, ctx, rng)` encadena a `tandem_footwork_initiative`.

---

## Leading Evasion (Nivel 14)

**Trigger:** Eres sometido a un efecto que permite una tirada de salvación de DEX para recibir solo la mitad de daño. **No funciona si tienes la condición *Incapacitated*.**

**Efecto:**
- **Éxito en la salvación:** Recibes **0 daño** (en lugar de mitad).
- **Fallo en la salvación:** Recibes **mitad de daño** (regla normal).

**Aura (5 pies):** Si cualquier criatura a 5 pies de ti está haciendo la **misma** tirada de salvación de DEX, puede compartir este beneficio para esa salvación.

### Implementación en el Simulador

- `DanceFeatures.leading_evasion_modify_save(actor, save_result, damage_half, ctx, allies_nearby)` → `(new_result, final_damage)`
  - `save_result`: `"success"` | `"fail"`
  - `damage_half`: daño a la mitad (valor numérico)
  - Retorna: `("success", 0)` o `("fail", damage_half)`
- `DanceFeatures.leading_evasion_aura(actor, ctx)` → `list[Any]` (aliados ≤5ft, dato sin efecto en modelo sin posiciones).

> **Hook:** `BardFeatures.on_dex_save(actor, save_result, damage_half, ctx)` encadena a `leading_evasion_modify_save`.

---

## Archivos de Implementación

| Archivo | Contenido |
|---------|-----------|
| `dnd_sim/rules/classes/bard/subclasses/dance.py` | `DanceFeatures` trait + `apply_dance()` |
| `dnd_sim/rules/classes/bard/subclasses/__init__.py` | Export `DanceFeatures`, `apply_dance` |
| `dnd_sim/rules/classes/bard/__init__.py` | Registro en `BARD_CLASS.subclasses["dance"]` |
| `dnd_sim/rules/classes/__init__.py` | Fachada pública |
| `dnd_sim/__init__.py` | Fachada pública raíz |

---

## Uso Programático

```python
from dnd_sim import apply_dance, BardFeatures
from dnd_sim.rules.classes.bard import apply_bard

# Crear bardo nivel 14
pj = PlayerCharacter(name="Ariana", level=14, abilities=...)
apply_bard(pj, level=14)
apply_dance(pj, level=14)

# Ver rasgos
dance = next(t for t in pj.traits if isinstance(t, DanceFeatures))
print(dance.dazzling_footwork)      # True
print(dance.inspiring_movement)     # True
print(dance.tandem_footwork)        # True
print(dance.leading_evasion)        # True

# Unarmored AC
ac = dance.get_unarmored_ac(pj)     # 10 + DEX + CHA
```

---

## Referencias

- **Player's Handbook (2024)**, p. 64–65: College of Dance
- **Código fuente:** `dnd_sim/rules/classes/bard/subclasses/dance.py`
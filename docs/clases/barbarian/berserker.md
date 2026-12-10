# Berserker (Camino del Berserker, PHB 2024)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Frenzy | Primera acertada que cualifica/turno: +`rage_damage` d6 al mismo paquete de daño. Cualifica: Furia + Ataque Temerario decidido + turno propio + ataque FUE. Sin agotamiento (PHB 2024) |
| 6 | Mindless Rage | Con Furia: inmune a Hechizado y Aterrorizado. Al entrar en Furia termina esas condiciones existentes |
| 10 | Retaliation | Reacción: ataque melee contra quien te acierta en melee (misma arma que Beast). Sin Frenzy, sin ventaja Temerario |
| 14 | Intimidating Presence | Acción bonus: SAB CD (8+FUE+PB) a enemigos (área). Fallo → Aterrorizado 10 rondas (repetición fin de turno). 1 uso gratis/día + adicional gastando uso de Furia (restaura el gratis) |

## Datos sin efecto

- **Weapon Mastery / Brutal Strike**: features de clase, no de subclase (# TODO en features de la clase).

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Frenzy (3)** | En `extra_attack_damage`: se evalúa en **cada** acertada hasta que una paga. Flags: `frenzy_pagado` por turno. Cualifica: Furia activa + `reckless_active_this_turn` + turno propio (no reacción) + ataque FUE. `roll_dice(rage_damage(level)d6)`. Sin RNG → se abstiene. | PHB 2024: "on your first hit... add rage damage". "No longer causes exhaustion". |
| **Mindless Rage (6)** | `blocks_condition` → `True` para CHARMED/FRIGHTENED con Furia. `on_rage_start` → `remove_condition` de ambas. | PHB 2024: "ends instead of postponing". |
| **Retaliation (10)** | En `after_being_hit`: si melee, objetivo vivo, atacante vivo, no a distancia, tiene reacción → `pick` arma melee (attacks/weapons/dynamic_weapons), `attack_roll` con `is_reaction=True` (no Temerario). | "When you take damage from a creature within 5 feet...". Sin Frenzy. |
| **Intimidating Presence (14)** | `IntimidatingPresenceAction` (bonus action). Objetivos: `select_area_targets` (convención área = número aleatorio enemigos). CD = 8+FUE+PB. Pago: `pick` entre uso gratis (1/día, `ActionUsage PER_DAY`) y uso de Furia (gasta Furia, restaura gratis). Fallo → Aterrorizado 10 rondas + `RepeatSave("wis", dc)`. | "Action... Wisdom save... frightened for 1 minute... repeat save at end of each of its turns". "Additional uses requiring an expenditure of your rage". |

## Escenario dorado: `subclase_barbarian_berserker_14`

**Nivel:** 14

**PJ:**
- Bárbaro Berserker 14 (FUE 18, CON 16, HP ~150, Furia 5 usos, presencia intimidante 1/día)
- Clérigo aliado 14

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Frenzy**: +d6 (nivel 3) → +2d6 (nivel 14) en primera acertada con Temerario
- **Mindless Rage**: inmune Hechizado/Aterrorizado en Furia; los termina al entrar
- **Retaliation**: reacción melee contra atacante melee
- **Intimidating Presence**: bonus action, CD 8+FUE+PB, Aterrorizado 10 rondas, pago gratis vs Furia

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/berserker.py` | `BerserkerFeatures`, `IntimidatingPresenceAction`, `apply_berserker`, `BERSERKER_FEATURES` |
| `dnd_sim/rules/classes/barbarian/features.py` | `BarbarianFeatures` (Furia, Ataque Temerario, `reckless_active_this_turn`) |
| `tests/clases/barbarian/test_berserker.py` | Tests (frenzy, mindless, retaliation, presence) |
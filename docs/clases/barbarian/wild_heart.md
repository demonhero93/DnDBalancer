# Wild Heart (Corazón Salvaje, TCoE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Magic Awareness | Acción bonus: detecta magia 30m (concentración 10 min). **No modelado** (utilidad) |
| 6 | Bolstering Magic | Al entrar en Furia o acción bonus: tú + hasta 2 aliados (pick) → 1d3 (d6/2) a tirada ataque/salvación/prueba (1/turno cada uno). 1 uso/día + adicionales gastando Furia (restaura 1/día). 10 min (100 rondas) |
| 10 | Unstable Backlash | Enemigo que te golpea melee: salvación SAB CD (8+PB+SAB). Fallo → 2d6 fuerza + Aterrorizado 1 ronda (no repetición) |
| 14 | Bolstering Magic (mejorado) | Dado sube a 1d6 (en lugar de 1d3). Al usar Bolstering Magic: tú + 2 aliados + 1d6 a tiradas (1/turno) |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Magic Awareness (3)** | Filtrado (utilidad, concentración, fuera de combate). | Acción bonus, 10 min, detecta magia. |
| **Bolstering Magic (6/14)** | Usos/día = 1 + competencia (`bolstering_uses`). Activación: al entrar en Furia (`on_rage_start`) O acción bonus (`BolsteringMagicAction`). Duración 100 rondas (10 min). Efecto: `bolstering_active` + `bolstering_die` (1d3 nivel 6, 1d6 nivel 14). En `grant_attack_modifiers`/`grant_save_modifiers`: si `bolstering_active` y `bolstering_uses_this_turn` no usado → +1d3/1d6 (`dice_bonus`), marca usado. Se resetea en `on_turn_start` del beneficiario. | "When you enter rage or as bonus action... you and up to 2 other creatures... gain d3/d6... once per turn". 10 min = 100 rondas. |
| **Unstable Backlash (10)** | En `after_damage_taken`: si melee, atacante vivo → SAB CD (8+PB+SAB). Fallo → 2d6 fuerza (`inflict_damage` force) + Aterrorizado 1 ronda (`duration_rounds=1`, sin `RepeatSave`). | "When a creature hits you... Wisdom save... force damage... frightened until end of its next turn". |
| **Bolstering Magic mejorado (14)** | `bolstering_die` = "1d6" en lugar de "1d3". Mismos aliados (hasta 2). | "The die becomes a d6". |

## Datos sin efecto

- **Magic Awareness (3)**: utilidad detectar magia.

## Escenario dorado: `subclase_barbarian_wild_heart_14`

**Nivel:** 14

**PJ:**
- Bárbaro Wild Heart 14 (FUE 18, CON 16, SAB 14, HP ~150, Furia 5 usos, competencia +5 → 6 usos Bolstering)
- 2 Aliados PJs

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Bolstering Magic**: al entrar en Furia O bonus action → 100 rondas, tú + 2 aliados, 1d6 a ataque/salvación 1/turno cada uno
- **Unstable Backlash**: atacante melee → SAB CD, fallo = 2d6 fuerza + Aterrorizado 1 ronda
- **Magic Awareness**: filtrado (no se prueba)

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/wild_heart.py` | `WildHeartFeatures`, `BolsteringMagicAction`, `apply_wild_heart`, `WILD_HEART_FEATURES` |
| `tests/clases/barbarian/test_wild_heart.py` | Tests (bolstering, backlash, mejorado) |
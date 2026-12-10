# Storm Herald (Heraldo de la Tormenta, XGtE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Storm Aura | Al entrar en Furia: elige entorno (pick: Desierto/Mar/Tundra). Emanación 3m (cobertura 1.0). Efecto por entorno al inicio de cada turno |
| 6 | Storm Soul | Resistencia al tipo del entorno. Inmune a efectos ambientales extremos (dato). Nadar/trepar (Mar/Tundra) — no modelado |
| 10 | Shielding Storm | Aliados en aura ganan Resistencia al tipo del entorno |
| 14 | Raging Storm | Reacción/bonus según entorno: Desierto → 2d6 fuego a quien te golpea melee; Mar → derriba (Prone) a quien termina turno en aura; Tundra → 1d6 frío a quien te golpea melee |

## Entornos (pick al entrar en Furia)

| Entorno | Tipo | Aura (inicio turno) | Storm Soul (6) | Shielding Storm (10) | Raging Storm (14) |
|---------|------|---------------------|----------------|----------------------|-------------------|
| Desierto | Fuego | 2d6 fuego a enemigos en aura | Resistencia Fuego | Aliados: Resistencia Fuego | Reacción: 2d6 fuego a atacante melee |
| Mar | Rayo | 1d6 rayo a 1 enemigo en aura (pick) | Resistencia Rayo, nadar | Aliados: Resistencia Rayo | Bonus: derriba (Prone) a quien termina turno en aura |
| Tundra | Frío | 2d6 frío a 1 enemigo en aura (pick) | Resistencia Frío, trepar | Aliados: Resistencia Frío | Reacción: 1d6 frío a atacante melee |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Storm Aura (3)** | `pick` entorno al entrar en Furia (`on_rage_start`). `StormAuraAction` no usada (efecto automático). En `on_turn_start` del bárbaro (con Furia): aplica efecto a enemigos vivos (cobertura 1.0). Desierto: todos 2d6 fuego. Mar/Tundra: pick 1 enemigo → 1d6/2d6. | "When you enter rage... choose... aura... at the start of each of your turns". Sin posiciones = todos. |
| **Storm Soul (6)** | Resistencia al tipo añadida a `owner.resistances` mientras dure Furia (se quita en `on_rage_end`). Inmunidad ambiental / nadar/trepar: datos sin efecto. | "You gain resistance... immunity to extreme...". |
| **Shielding Storm (10)** | En `grant_resistance_modifiers` (hook): aliados en aura (cobertura 1.0) ganan Resistencia al tipo. | "Allies in your aura gain resistance...". |
| **Raging Storm (14)** | Desierto: `after_damage_taken` (reacción) → 2d6 fuego a atacante melee. Mar: `on_any_turn_end` (bonus) → enemigos en aura salvación FUE CD (8+FUE+PB) → fallo = Prone. Tundra: `after_damage_taken` (reacción) → 1d6 frío a atacante melee. | "When a creature hits you...", "When a creature ends its turn...", "When a creature hits you...". |

## Datos sin efecto

- **Inmunidad ambiental / nadar/trepar (6)**: no modelado.

## Escenario dorado: `subclase_barbarian_storm_herald_14`

**Nivel:** 14

**PJ:**
- Bárbaro Storm Herald 14 (FUE 18, CON 16, HP ~150, Furia 5 usos)
- 2 Aliados PJs

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija (se ejecuta 3 veces, una por entorno)

**Qué prueba (por entorno):**
- **Desierto**: Aura 2d6 fuego/turno a todos enemigos. Resistencia fuego a bárbaro + aliados. Reacción 2d6 fuego a atacante melee
- **Mar**: Aura 1d6 rayo/turno a 1 enemigo (pick). Resistencia rayo. Bonus: derriba (Prone) a quien termina turno en aura
- **Tundra**: Aura 2d6 frío/turno a 1 enemigo (pick). Resistencia frío. Reacción 1d6 frío a atacante melee

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/storm_herald.py` | `StormHeraldFeatures`, `StormAuraAction`, `apply_storm_herald`, `ENTORNOS`, `STORM_HERALD_FEATURES` |
| `tests/clases/barbarian/test_storm_herald.py` | Tests (3 entornos, aura, soul, shielding, raging) |
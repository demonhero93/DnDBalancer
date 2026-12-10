# Battlerager (Guerrero Puntiagudo, SCAG)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Battlerager Armor | Competencia con armadura de púas; acción bonus para atacar con ella (1d4 perforante) |
| 6 | Reckless Abandon | PV temporales = mod CON al usar Ataque Temerario (máx 1/turno) |
| 10 | Battlerager Charge | Si usas Acción para Correr, ataque bonus con armadura de púas |
| 14 | Spiked Retribution | Enemigo que te golpea cuerpo a cuerpo recibe 3 de perforante |

## Datos sin efecto

- **Battlerager Armor**: competencia armadura de púas (dato, no modelado, se asume).
- **Battlerager Charge (10)**: Correr + ataque bonus — no modelado (requiere movimiento/posición).

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Battlerager Armor (3)** | Acción bonus `SpikedArmorAction`: 1d4 perforante, mod FUE. Disponible cada turno con Furia. | "When you attack with it..." → acción bonus independiente. |
| **Reckless Abandon (6)** | En `on_turn_start` del bárbaro: si `reckless_active_this_turn` y hay RNG, da `CON mod` PV temporales (máx 1/turno, `max(actual, nuevo)`). | PHB: "when you use Reckless Attack, you gain temporary HP equal to your CON mod". |
| **Battlerager Charge (10)** | Filtrado. | Requiere Correr + movimiento. Sin posiciones. |
| **Spiked Retribution (14)** | En `after_damage_taken`: si atacante cuerpo a cuerpo vivo y a ≤30 ft (cobertura 1.0), inflige 3 perforante al atacante. | "When a creature hits you with a melee attack while you are wearing the armor..." |

## Escenario dorado: `subclase_barbarian_battlerager_14`

**Nivel:** 14

**PJ:**
- Bárbaro Battlerager 14 (FUE 18, CON 16, HP ~150, armadura de púas)
- Clérigo aliado 14

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150)
- 2 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Spiked Armor**: acción bonus 1d4 perforante cada turno
- **Reckless Abandon**: PV temporales = mod CON al activar Ataque Temerario
- **Spiked Retribution**: 3 perforante a atacantes cuerpo a cuerpo

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/battlerager.py` | `BattleragerFeatures`, `SpikedArmorAction`, `apply_battlerager` |
| `tests/clases/barbarian/test_battlerager.py` | Tests (armor, reckless abandon, retribution) |
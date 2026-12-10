# Beast (Camino de la Bestia, TCoE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Form of the Beast | Al entrar en Furia: elige forma (pick uniforme: Mordisco/Garras/Cola). Arma natural entra en `dynamic_weapons` |
| 3 | Mordisco (Bite) | 1d8 perforante. Cura = competencia si daño > 0 y PG < mitad máx (1/turno) |
| 3 | Garras (Claws) | 1d6 cortante. Ataque extra de garras dentro de acción Atacar (1/turno, pick objetivo) |
| 3 | Cola (Tail) | 1d8 perforante. Reacción +1d8 CA contra melee (estilo Parry) |
| 6 | Bestial Soul | Armas naturales son mágicas. Nadar/trepar/saltar +20 ft — **no modelado** |
| 10 | Infectious Fury | Impacto con arma natural en Furia: SAB CD (8+CON+PB), fallo → 2d12 psíquico O contraataque con reacción |
| 14 | Call the Hunt | Al entrar en Furia: hasta mod CON (mín 1) aliados PJs → 5 PV temporales cada uno + 1d6 daño/turno mientras dure Furia. 1 uso/día (competencia) |

## Datos sin efecto

- **Bestial Soul (6)**: nadar/trepar/saltar — sin posiciones.
- **Weapon Mastery**: no se aplica a armas naturales (sin propiedad de maestría).

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Form of the Beast (3)** | `pick` uniforme entre 3 formas al entrar en Furia (`on_rage_start`). Arma natural en `dynamic_weapons` (no muta `weapons`). Se retira en `on_rage_end`/`reset`. | "Choose one of the following...". Aleatoriedad pura, nada de estrategia. |
| **Mordisco** | En `after_dealing_hit`: si daño > 0 y PG < mitad máx y no curado este turno → cura competencia. 1/turno (`bite_heal_round`). | "When you hit... regain HP equal to proficiency bonus". Solo turno propio. |
| **Garras** | En `after_attack_roll` (acierte o falle): si acción Atacar (`ctx.in_attack_action`), 1/turno (`claws_extra_round`), pick objetivo vivo, `attack_roll`. | "When you take the Attack action... make one additional attack". |
| **Cola** | En `defensive_ac_bonus` (hook estilo Parry): si melee, ve al atacante, tiene reacción, 1d8, solo si con el dado el ataque falla. Gasta reacción. | "When a creature you can see hits you... roll 1d8, add to AC". |
| **Bestial Soul (6)** | Armas naturales construidas con `magical=True` desde nivel 6 (`natural_attacks` dict). Nadar/trepar/saltar: no modelado. | "Your natural weapons count as magical". |
| **Infectious Fury (10)** | Usos/día = competencia (`infectious_uses`). En `after_dealing_hit` con arma natural: SAB CD (8+CON+PB). Fallo → `pick` entre daño 2d12 psíquico O contraataque con reacción (si tiene aliados y arma melee). | "Psychic damage... or use reaction to attack". `allow_friendly=True` solo para contraataque. |
| **Call the Hunt (14)** | Usos/día = competencia (`hunt_uses`). Al entrar en Furia: `sample` sin reemplazo de hasta mod CON (mín 1) aliados PJs. PV temporales = 5 × elegidos (no se apilan: `max(actual, nuevo)`). Añade rasgo `CallTheHuntBonus` (+1d6 daño/turno a cada aliado). Duración = Furia. Se retira en `on_rage_end`/`reset`. | "Choose up to CON mod willing creatures... temporary HP... deal extra 1d6". |

## Escenario dorado: `subclase_barbarian_beast_14`

**Nivel:** 14

**PJ:**
- Bárbaro Bestia 14 (FUE 18, CON 16, HP ~150, competencia +5 → 5 usos Fiereza/Caza)
- 2 Aliados PJs (Arquero, Guerrero)

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Form of the Beast**: pick forma al entrar en Furia, arma natural dinámica
- **Mordisco/Garras/Cola**: cada forma con sus efectos específicos
- **Bestial Soul**: armas naturales mágicas
- **Infectious Fury**: 2d12 psíquico O contraataque aliado
- **Call the Hunt**: 5 aliados × 5 PV temporales + 1d6 daño/turno

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/beast.py` | `BeastFeatures`, `CallTheHuntBonus`, `FormOfTheBeast`, `NaturalWeapon`, `apply_beast` |
| `dnd_sim/rules/classes/barbarian/features.py` | `BarbarianFeatures` (Furia, Ataque Temerario) |
| `tests/clases/barbarian/test_beast.py` | Tests (formas, mordisco, garras, cola, fiereza, caza) |
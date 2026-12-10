# Ancestral Guardian (Guardián Ancestral, XGtE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Ancestral Protectors | Marca al primer enemigo golpeado en turno con Furia: el marcado tiene Desventaja contra otros y hace la mitad de daño a otros (salvo al bárbaro) |
| 6 | Spirit Shield | Reacción: reduce daño a aliado (2d6/3d6/4d6 según nivel). Requiere Furia |
| 10 | Consult the Spirits | Augury/Clairvoyance utilidad — **no modelado** |
| 14 | Vengeful Ancestors | Lo que Spirit Shield evita vuelve al atacante como daño de fuerza |

## Datos sin efecto

- **Consult the Spirits**: utilidad con descanso corto, no modelado en combate.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Ancestral Protectors** | Marca en `state.marked_by` del objetivo. `attack_modifiers` quita ventaja salvo contra el bárbaro. `attack_roll` reduce a la mitad el daño principal a otros. Solo primera criatura golpeada en turno, solo con Furia. Muere con Furia o al inicio del siguiente turno del bárbaro. | "Within 30 feet / you can see" → cobertura 1.0 (sin posiciones). "First creature you hit on your turn" = una por turno. |
| **Spirit Shield** | Reacción (`state.reaction_used` como Parry). Reduce daño vía `reduce_damage_to_allies` hook. Dados: 2d6 (3-9), 3d6 (10-13), 4d6 (14+). Solo con Furia activa. | PHB: "reduce the damage by Xd6". Solo a aliados (`target is not self.owner`). |
| **Vengeful Ancestors (14)** | Si `level >= 14`, el daño evitado se inflige al atacante como fuerza (`inflict_damage` force). | "The attacker takes force damage equal to the amount your Spirit Shield prevented." |
| **Consult the Spirits (10)** | Filtrado (utilidad). | Descanso corto, fuera de alcance. |

## Escenario dorado: `subclase_barbarian_ancestral_guardian_14`

**Nivel:** 14 (Vengeful Ancestors activo)

**PJ:**
- Bárbaro Guardián Ancestral 14 (FUE 18, CON 16, HP ~150, Furia 5 usos)
- Clérigo aliado 14 (HP ~120)

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150)
- 2 Ogros (CR 2, gran maza, HP ~59 c/u)

**Semilla:** fija (reproducible)

**Qué prueba:**
- **Ancestral Protectors**: marca al primer golpeado, Desventaja a sus ataques contra otros, daño a la mitad contra otros
- **Spirit Shield**: reacción reduce 2d6/3d6/4d6 de daño a aliado
- **Vengeful Ancestors**: daño evitado vuelve al atacante como fuerza

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/ancestral_guardian.py` | `AncestralGuardianFeatures`, `apply_ancestral_guardian`, `ANCESTRAL_FEATURES` |
| `dnd_sim/rules/classes/barbarian/features.py` | `BarbarianFeatures` (base Furia) |
| `dnd_sim/rules/traits/defense.py` | `_ve_al_atacante` (visibilidad) |
| `tests/clases/barbarian/test_ancestral_guardian.py` | Tests (marca, shield, vengeful, Furia) |
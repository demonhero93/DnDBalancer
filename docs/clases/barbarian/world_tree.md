# World Tree (Árbol del Mundo, Bigby Presents: Glory of the Giants)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | World Tree Magic | Druidcraft (truco) + alcance 9m (dato). Al entrar en Furia: ramas 9m → 1 aliado (pick) +1d6 fuerza a ataques (1/turno). Cobertura 1.0 |
| 6 | Branches of the Tree | Ramas: alcance 18m. Como bonus action: teletransporta a 1 aliado a 18m (dato) O derriba (Prone) a 1 enemigo a 18m (salvación FUE). 1 uso/día + adicionales gastando Furia |
| 10 | Nature's Bounty | Al terminar descanso corto (reset combate): tú + hasta 5 aliados (pick) → 1d6+SAB PV. 1 uso/día + adicionales gastando Furia |
| 14 | World Tree's Blessing | Mientras Furia: tú + aliados a 18m (cobertura 1.0) → Ventaja en salvaciones de SAB/INT/CAR + Resistencia psíquica. Si caes a 0 PV: terminas Furia, quedas a 1 PV, terminas todas las condiciones, curas 1d6+SAB + 1d6 por aliado en rango (máx 5). 1 vez/día |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **World Tree Magic (3)** | `druidcraft_data = True` (dato). Al entrar en Furia: `branches_active = True`, `branches_range = 9`, `branch_bonus_die = "1d6"`. Pick 1 aliado → `BranchBonus` trait (+1d6 fuerza a ataques, 1/turno, `extra_attack_damage`). Duración = Furia. | "Druidcraft... branches... one creature... add d6 to attack roll". Cobertura 1.0. |
| **Branches of the Tree (6)** | `BranchesOfTheTreeAction` (bonus action). Usos/día = 1 + competencia. Opción A: teletransporta aliado (dato). Opción B: derriba enemigo → FUE CD (8+PB+SAB), fallo = Prone. Gasta uso de Furia → restaura 1 uso/día. | "Bonus action... teleport... or knock prone... Strength save". |
| **Nature's Bounty (10)** | En `reset()` (fin descanso corto/combate): si `natures_bounty_uses > 0` → pick hasta 5 aliados + tú → cura 1d6+SAB cada uno. Usos/día = 1 + competencia. Gasta uso de Furia → restaura 1 uso/día. | "When you finish a short rest... you and up to 5 creatures... regain 1d6+WIS". |
| **World Tree's Blessing (14)** | `world_tree_blessing_active = True` mientras Furia. `grant_save_modifiers`: aliados en rango (cobertura 1.0) → Ventaja SAB/INT/CAR. `grant_resistance_modifiers`: Resistencia psíquica. `on_reduced_to_zero_hp`: si activo → termina Furia, HP = 1, quita TODAS las condiciones, cura 1d6+SAB + 1d6 × min(5, aliados en rango). 1 uso/día (`world_tree_blessing_usage`). | "Advantage on WIS/INT/CHA saves... resistance to psychic... if you would drop to 0 HP... instead drop to 1 HP, end conditions, heal...". |

## Datos sin efecto

- **Druidcraft (3)**: truco utilidad.
- **Teletransporte ramas (6)**: posición no modelada.

## Escenario dorado: `subclase_barbarian_world_tree_14`

**Nivel:** 14

**PJ:**
- Bárbaro World Tree 14 (FUE 18, CON 16, SAB 14, HP ~150, Furia 5 usos, competencia +5 → 6 usos ramas/bounty/blessing)
- 5 Aliados PJs

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 4 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **World Tree Magic**: ramas 9m → 1 aliado +1d6 fuerza/ataque/turno
- **Branches of the Tree**: bonus action, derriba enemigo (FUE CD) O teleport aliado (dato), gasta Furia
- **Nature's Bounty**: reset → tú + 5 aliados cura 1d6+SAB
- **World Tree's Blessing**: Furia → aliados 18m Ventaja SAB/INT/CAR + Resistencia psíquica. Caída a 0 → 1 PV, limpia condiciones, cura 1d6+SAB + 1d6 × aliados (máx 5)

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/world_tree.py` | `WorldTreeFeatures`, `BranchBonus`, `BranchesOfTheTreeAction`, `apply_world_tree`, `WORLD_TREE_COVERAGE_PROBABILITY`, `WORLD_TREE_FEATURES` |
| `tests/clases/barbarian/test_world_tree.py` | Tests (magic, branches, bounty, blessing) |
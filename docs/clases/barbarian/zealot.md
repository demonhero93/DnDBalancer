# Zealot (Fanático, XGtE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Divine Fury | Primera acertada/turno con arma: +1d6 + mitad nivel bárbaro (redondeado arriba) daño radiante/necrótico (pick). Solo turno propio, arma (no hechizo) |
| 6 | Warrior of the Gods | Cura sin gastar espacio: si hechizo de curación te afecta, +1d6+SAB extra. Resurrección no gasta componente material (dato) |
| 10 | Fanatical Focus | 1/turno: si fallas salvación, la repites (ventaja). Se gasta antes de saber resultado (decisión pick). 1 uso/día |
| 14 | Zealous Presence | Acción bonus: tú + hasta 10 aliados (pick/sample) → Ventaja en ataques y salvaciones 1 turno. 1 uso/día + adicionales gastando Furia (restaura 1/día) |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Divine Fury (3)** | En `extra_attack_damage`: si `level >= 3`, `attacker is owner`, turno propio (no reacción), arma → `pick("radiant", "necrotic")`, daño = `1d6 + ceil(level/2)`. Flag `divine_fury_pagado` por turno (se resetea en `on_turn_start`). | "First time you hit... radiant or necrotic... 1d6 + half barbarian level". Solo arma, no hechizo. |
| **Warrior of the Gods (6)** | `heal_amount_warrior`: si curado por hechizo (`kind == "spell"`) → +1d6+SAB. `resurrection_data = True` (dato, no gasta diamante). | "Whenever a spell... restores hit points... additional 1d6+WIS". "Spells... don't require material components". |
| **Fanatical Focus (10)** | En `grant_save_modifiers`: si `level >= 10`, `fanatical_focus_usage.available`, salvación → `pick("no", "si")` → si "si": gasta uso, `advantage_sources.append("Fanatical Focus")`. 1 uso/día (`ActionUsage PER_DAY`). Decisión **antes** de tirar (no sabe si fallará). | "When you fail a saving throw... reroll... must use new roll". "Once per long rest". Decisión sin saber resultado = pick. |
| **Zealous Presence (14)** | `ZealousPresenceAction` (bonus action). Usos/día = 1 + competencia. Objetivos: `sample` hasta 10 aliados (incluye a sí mismo). Efecto: `zealous_presence_active = True`, `zealous_presence_rounds = 1`. En `grant_attack_modifiers`/`grant_save_modifiers`: si activo → `advantage_sources.append("Zealous Presence")`. Duración 1 ronda (se limpia en `on_turn_start` del bárbaro). Pago: `pick` entre uso gratis y uso de Furia (gasta Furia, restaura gratis). | "Bonus action... up to 10 creatures... advantage on attack rolls and saving throws until start of your next turn". "Additional uses... expend a use of rage". |

## Datos sin efecto

- **Resurrección sin componente (6)**: dato, no modelado (fuera de combate).

## Escenario dorado: `subclase_barbarian_zealot_14`

**Nivel:** 14

**PJ:**
- Bárbaro Zealot 14 (FUE 18, CON 16, SAB 14, HP ~150, Furia 5 usos, competencia +5 → 6 usos Fanatical/Zealous)
- 10 Aliados PJs

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 9 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Divine Fury**: primera acertada/turno +1d6+7 (nivel 14) radiante/necrótico (pick)
- **Warrior of the Gods**: hechizo curación → +1d6+SAB extra
- **Fanatical Focus**: 1/turno pick → si sí, Ventaja en salvación (gasta uso)
- **Zealous Presence**: bonus action, hasta 10 aliados → Ventaja ataques/salvaciones 1 ronda, pick gratis vs Furia

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/zealot.py` | `ZealotFeatures`, `WarriorHealAction`, `ZealousPresenceAction`, `apply_zealot`, `ZEALOT_COVERAGE_PROBABILITY`, `ZEALOT_FEATURES` |
| `tests/clases/barbarian/test_zealot.py` | Tests (divine fury, warrior, fanatical, zealous) |
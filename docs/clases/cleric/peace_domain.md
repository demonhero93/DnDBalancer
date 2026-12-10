# Peace Domain (Dominio de la Paz, TCoE 2021)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Implement of Peace | Competencia con armadura pesada + Insight/Performance/Persuasion (dato) |
| 3 | Emboldening Bond | Acción, gasta 1 CD. Forma vínculo entre hasta PB aliados (10 min). 1/turno: 1d4 a ataque/salvación/prueba de car. |
| 3 | Domain Spells | Hechizos siempre preparados (tabla abajo) |
| 3 | Channel Divinity: Balm of Peace | Acción, gasta 1 CD. Clérigo + aliados a ≤30 ft: 2d6 + mod SAB + nivel PG, reparto aleatorio |
| 6 | Protective Bond | Reacción: aliado vinculado recibe daño → Clérigo (u otro vinculado) lo recibe en su lugar |
| 8 | Potent Spellcasting | +mod SAB a daño de trucos de Clérigo (dato, conflictua con Divine Strike) |
| 17 | Expansive Bond | Rango vínculo 60 ft; Protective Bond da Resistencia al receptor del daño redirigido |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Heroism, Sanctuary, Aid, Warding Bond | Heroism reutilizado (Order), Aid (Life) |
| 5 | Beacon of Hope, Warding Bond | Warding Bond se gana a nivel 5 |
| 7 | Aura of Purity, Greater Restoration | Greater Restoration reutilizado (Life) |
| 9 | Greater Restoration | Sending, Otiluke's Resilient Sphere, Rary's Telepathic Bond filtrados |

## Datos sin efecto

| Dato | Nivel | Motivo |
|------|-------|--------|
| Implement of Peace (armadura pesada, Insight/Performance/Persuasion) | 3 | No hay pruebas de habilidad en combate |
| Sending | 5 | Comunicación, sin efecto en combate |
| Otiluke's Resilient Sphere | 7 | Requiere posiciones/esferas, fuera de alcance |
| Rary's Telepathic Bond | 9 | Comunicación/utilidad, fuera de combate |

## Dudas de regla

1. **Emboldening Bond - "una vez por turno"**: Flag `emboldening_bond_used_this_turn` en cada aliado vinculado, reseteado en `on_turn_start` del aliado. Decisión aleatoria `pick` ("sí"/"no") por uso.

2. **Emboldening Bond - alcance sin posiciones**: "a ≤30 pies" = cobertura 1.0 (todos los aliados vivos). Máximo PB criaturas vinculadas.

3. **Balm of Peace - reparto aleatorio**: Pool = 2d6 + mod SAB + nivel. Reparto igualitario: `pool // n` a cada uno, resto distribuido al azar (sample sin reemplazo). No hay topes por PG máximos (diferente de Preserve Life).

4. **Protective Bond - redirección de daño**: Usa `modify_incoming_damage` en el objetivo original devolviendo 0, y `inflict_damage` al protector. Reacción compartida (`state.reaction_used`). Preferencia: Clérigo → otro vinculado.

5. **Protective Bond - "otro aliado vinculado"**: El PHB dice "tú u otro aliado vinculado". Implementado: busca protectores entre [Clérigo] + vinculados del objetivo, elige primero al Clérigo si tiene reacción libre.

6. **Expansive Bond (17) - Resistencia**: En `apply_protective_bond`, si nivel ≥ 17, el protector gana Resistencia (daño // 2).

7. **Sanctuary - defensa ante ataque**: Intercepta en `defensa_ante_ataque`. Atacante hace save SAB (CD del Clérigo). Falla → ataque falla (devolvemos `ataque_falla=True`). Solo contra enemigos. Ventaja en salvaciones via `grant_save_modifiers`.

8. **Warding Bond - reflexión de daño**: Trait en objetivo: +1 CA/salvaciones, Resistencia (mitad daño entrante). `after_damage_taken` inflige mismo daño al Clérigo (sin Resistencia). Duración 1 hora = 600 rondas (no expira en combate).

9. **Beacon of Hope - curación máxima**: Flag `beacon_of_hope_active` en Clérigo. `HealEffect.amount` lee `supreme_healing`-like flag para dados máximos. Ventaja en SAB y tiradas de muerte via `grant_save_modifiers`.

10. **Aura of Purity - inmunidad Envenenado**: Trait con `blocks_condition(POISONED)=True`. Resistencia veneno via `modify_incoming_damage`. Ventaja en salvaciones vs 6 condiciones via `grant_save_modifiers`.

11. **Potent Spellcasting (8) vs Divine Strike**: Dato en rasgo. `apply_cleric` ya configura `damage_bonus_from_ability=True` en trucos si `blessed_strikes="potent_spellcasting"`. Conflictúa: PJ elige uno en build.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Emboldening Bond** | Hook `grant_attack_modifiers`/`grant_save_modifiers` + flag por aliado. `pick` aleatorio. | Reutiliza hooks de Bless. 1/turno por aliado via flag reset en `on_turn_start`. |
| **Balm of Peace** | `apply_balm_of_peace` en acción Channel Divinity. Pool 2d6+MOD+nivel. Reparto igualitario + resto aleatorio. | Algoritmo simple, distinto de `preserve_life_split`. Sin topes = más rápido. |
| **Protective Bond** | `modify_incoming_damage` devuelve 0 + `inflict_damage` a protector. `state.reaction_used`. | Intercepta en pipeline de daño estándar. Expansive Bond = Resistencia (//2). |
| **Sanctuary** | `defensa_ante_ataque` intercepta antes de tirada. Save SAB → falla = `ataque_falla=True`. | Coherente con Warding Flare (Light). Ventaja saves via hook. |
| **Warding Bond** | Trait en objetivo: +1 CA/saves, Resistencia. `after_damage_taken` refleja al Clérigo. | Patrón nuevo: reflexión post-daño. Duración 600 rondas. |
| **Beacon of Hope** | Flag en Clérigo + hooks `grant_save_modifiers` (SAB/muerte) + `HealEffect.amount` (máximo). | Reutiliza patrón Supreme Healing (Life) + hooks de ventaja. |
| **Aura of Purity** | Trait en Clérigo: `blocks_condition(POISONED)`, `modify_incoming_damage` (veneno //2), `grant_save_modifiers` (ventaja vs 6 condiciones). | Concentración 10 rondas. Inmunidad condicional via `blocks_condition`. |
| **Potent Spellcasting** | Configurado en `apply_cleric` nivel 8+ si `blessed_strikes="potent_spellcasting"`. | Dato de build, no lógica runtime. Conflictúa con Divine Strike. |

## Escenario dorado: `subclase_cleric_peace_17`

**Nivel:** 17 (Expansive Bond + todos los hechizos)

**Equipo PJ (Peace Domain):**
- Clérigo Peace 17 (WIS 16, CON 14, HP ~120, Potent Spellcasting, CD 3 usos)
- Arquero aliado 1 (HP ~60, arco largo)
- Arquero aliado 2 (HP ~60, arco largo)

**Enemigos:**
- Guerrero 1 (CR ~3, multiataque, HP ~90, CA 14)
- Guerrero 2 (CR ~3, multiataque, HP ~90, CA 14)
- Guerrero 3 (CR ~3, multiataque, HP ~90, CA 14)
- Guerrero 4 (CR ~3, multiataque, HP ~90, CA 14)

**Semilla:** fija (reproducible, distinto patrón que otras subclases)

**Qué prueba:**
- **Emboldening Bond**: vínculos 3 aliados (PB=6, max 3), 1d4/turno ataques/salvaciones
- **Balm of Peace**: CD, curación 2d6+3+17=2d6+20 repartida entre 3
- **Sanctuary**: bonus action, aliado1 save SAB vs ataques, ventaja saves
- **Warding Bond**: action, aliado2 +1 CA/saves, Resistencia, daño reflejado a Clérigo
- **Beacon of Hope → Aura of Purity**: concentración, 10 rondas, ventajas + resistencias
- **Protective Bond + Expansive Bond**: reacción, redirige 20 dmg a Clérigo → Resistencia = 10 dmg
- **Warding Bond reflexión**: aliado2 recibe dmg → Clérigo recibe mismo dmg
- **Potent Spellcasting**: +3 a daño de trucos (dato)

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `PEACE_DOMAIN_SPELLS`, `_proficiency_bonus` |
| `dnd_sim/rules/classes/cleric/subclasses/peace.py` | `PeaceFeatures`, `apply_peace`, todos los rasgos + hooks |
| `dnd_sim/rules/classes/cleric/actions.py` | (no requiere cambios; usa hooks del rasgo) |
| `dnd_sim/rules/spells/actions.py` | `SanctuaryTrait`, `SanctuaryAction`, `WardingBondTrait`, `WardingBondAction`, `BeaconOfHopeTrait`, `BeaconOfHopeAction`, `AuraOfPurityTrait`, `AuraOfPurityAction` |
| `dnd_sim/rules/spells/__init__.py` | Exports de las nuevas acciones |
| `dnd_sim/rules/classes/cleric/subclasses/__init__.py` | Registro `PeaceFeatures`, `apply_peace` |
| `dnd_sim/__init__.py` | Re-export público |
| `tests/clases/test_peace_domain.py` | Tests unitarios por rasgo |
| `tests/clases/test_peace_domain_golden.py` | Escenario dorado nivel 17 |
| `docs/clases/peace_domain.md` | Este documento |

## Tests mínimos

- La subclase no existe por debajo del nivel 3; ValueError con nivel <3 o clase distinta de Cleric; Protective Bond no existe antes del 6, Expansive Bond antes del 17, Potent Spellcasting antes del 8.
- Implement of Peace: dato registrado en nivel 3+.
- Emboldening Bond: acción que gasta 1 CD; forma vínculos hasta PB aliados (10 min = 100 rondas); 1/turno por aliado 1d4 a ataque/salvación (pick aleatorio, flag reset en on_turn_start); no se ofrece sin CD, con <2 aliados, o Clérigo Incapacitado.
- Balm of Peace: acción que gasta 1 CD; pool = 2d6 + mod SAB + nivel; reparto igualitario + resto aleatorio entre aliados vivos (incluido Clérigo); no cura > max_hp; no activa Disciple of Life/Blessed Healer (no es hechizo).
- Protective Bond (nivel 6): reacción cuando aliado vinculado recibe daño; redirige a Clérigo (preferido) u otro vinculado con reacción libre; devuelve 0 para objetivo original, inflige daño a protector; consume reacción del protector; no se ofrece sin vínculo activo, sin reacción, o Clérigo Incapacitado.
- Expansive Bond (nivel 17): Protective Bond da Resistencia (daño // 2) al protector; rango vínculo conceptual 60 ft (cobertura 1.0 igual que 30 ft sin posiciones).
- Potent Spellcasting (nivel 8): dato `potent_spellcasting_data=True`; `apply_cleric` ya configura `damage_bonus_from_ability=True` en trucos si `blessed_strikes="potent_spellcasting"`.
- Sanctuary: bonus action, 10 rondas; objetivo: ventaja en todas las salvaciones; ataques enemigos contra él: save SAB (CD Clérigo) o fallan; no afecta ataques de aliados.
- Warding Bond: action, 600 rondas (1 hora); objetivo: +1 CA, +1 salvaciones, Resistencia (mitad daño entrante); cuando recibe daño, Clérigo recibe mismo daño (post-Resistencia) via `after_damage_taken`.
- Beacon of Hope: acción, concentración 10 rondas; aliados a 30 ft: curación máxima (dados al máximo), ventaja en salvaciones SAB y tiradas de muerte; usa flag en Clérigo + hooks.
- Aura of Purity: acción, concentración 10 rondas; aliados a 30 ft: Resistencia veneno, Inmunidad Envenenado (blocks_condition), ventaja en salvaciones vs Envenenado/Paralizado/Aturdido/Inconsciente/Encantado/Asustado.
- Domain spells: Heroism, Sanctuary, Aid, Warding Bond (3), Beacon of Hope, Warding Bond (5), Aura of Purity, Greater Restoration (7), Greater Restoration (9); siempre preparados, no cuentan contra límite; Sending, Otiluke's Resilient Sphere, Rary's Telepathic Bond filtrados (no se añaden).
- Hechizos reutilizados: Heroism (Order), Aid (Life), Greater Restoration (Life) — no duplicados.
- Reset: limpia todos los estados (vínculos, hechizos, banderas, duraciones).
- Un combate completo del Cleric Peace a niveles 3, 6, 8, 14 y 17 corre con semilla fija y es reproducible; el Cleric base, Life, Light, Arcana, Forge, Grave, Order y las demás clases conservan exactamente su RNG.
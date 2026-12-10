# Wild Magic (Magia Salvaje, TCoE)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Magic Awareness | Igual que Wild Heart — **filtrado** |
| 3 | Wild Surge | Al entrar en Furia: tira en tabla (d8). Efecto inmediato + posible efecto persistente |
| 6 | Bolstering Magic | Igual que Wild Heart (1d3 → 1d6 a 14) |
| 10 | Unstable Backlash | Igual que Wild Heart |
| 14 | Controlled Surge | Al tirar Wild Surge: tira 2 veces en tabla, elige 1. Si ambas son iguales, elige cualquiera |

## Tabla Wild Surge (d8)

| d8 | Efecto | Tipo | Notas simulación |
|----|--------|------|------------------|
| 1 | Necrotic burst | Inmediato | 1d12 necrótico a todos a 9m (cobertura 1.0, enemigos y aliados) |
| 2 | Teleport | Inmediato | Bárbaro teletransporta 9m (no modelado posición) + 1d6 fuerza a 1 enemigo a 9m (pick) |
| 3 | Resistant | Persistente | Resistencia a 1 tipo aleatorio (pick: ácido/frío/fuego/fuerza/rayo/necrótico/psíquico/radiante/veneno/trueno) hasta fin de Furia |
| 4 | Allies | Persistente | Hasta 3 aliados (pick/sample) ganan 1d6 fuerza a ataques (1/turno cada uno) hasta fin de Furia |
| 5 | Plants | Persistente | Vegetación difícil (no modelado) + 1d6 veneno a enemigos que terminan turno en aura (cobertura 1.0) |
| 6 | Arcane | Persistente | Bárbaro gana 1 truco de mago (pick: fire bolt/ray of frost/acid splash/poison spray/shocking grasp) — usa acción bonus, CD 8+PB+SAB |
| 7 | Shadow | Persistente | Luz tenue 9m (dato). Enemigos en aura: Desventaja en ataques contra bárbaro |
| 8 | Fey | Persistente | Bárbaro: teletransporta 9m como acción bonus (1/turno, no modelado posición). Aliados en aura: +1 CA |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Wild Surge (3)** | Al entrar en Furia (`on_rage_start`): `roll_dice("1d8")` → efecto de `WILD_SURGE_TABLE`. Efectos inmediatos se ejecutan ya. Persistentes se guardan en `surge_effect` y aplican via hooks. Probabilidad cobertura = `WILD_MAGIC_COVERAGE_PROBABILITY` (1.0 por defecto). | "Roll on the Wild Surge table...". Tabla hardcodeada (no en API). |
| **Controlled Surge (14)** | En `on_rage_start` si `level >= 14`: `roll_dice("1d8")` dos veces, `pick` entre las dos. Si iguales, cualquiera. | "Roll twice... choose one". |
| **Efectos inmediatos** | Se ejecutan en `on_rage_start` con RNG. 1: necrotic burst a todos (enemigos + aliados). 2: teleport (dato) + 1d6 fuerza a 1 enemigo (pick). | "Each creature within 30 feet...", "Teleport... force damage to one creature". |
| **Efectos persistentes** | Guardados en `surge_effect` (dict). Aplican via hooks: `grant_resistance_modifiers` (3), `extra_attack_damage` (4), `on_any_turn_end` (5), `grant_ac_modifiers` (7/8), acción bonus custom (6/8). Se limpian en `on_rage_end`/`reset`. | Duración = Furia. |
| **Bolstering Magic (6/14)** | Igual que Wild Heart: `BolsteringMagicAction`, `bolstering_uses` (1+competencia/día), `bolstering_die` = 1d3 (6-13) / 1d6 (14+). | Compartido con Wild Heart. |
| **Unstable Backlash (10)** | Igual que Wild Heart: `after_damage_taken` melee → SAB CD (8+PB+SAB) → 2d6 fuerza + Aterrorizado 1 ronda. | Compartido con Wild Heart. |

## Datos sin efecto

- **Magic Awareness (3)**: filtrado.
- **Teleport (Surge 2)**: posición no modelada.
- **Plants difficult terrain (Surge 5)**: no modelado.
- **Shadow dim light (Surge 7)**: dato.
- **Fey teleport bonus (Surge 8)**: posición no modelada.

## Escenario dorado: `subclase_barbarian_wild_magic_14`

**Nivel:** 14 (Controlled Surge)

**PJ:**
- Bárbaro Wild Magic 14 (FUE 18, CON 16, SAB 14, HP ~150, Furia 5 usos)
- 2 Aliados PJs

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija (se ejecuta 8 veces, una por surge)

**Qué prueba (por surge):**
- **1 Necrotic**: 1d12 a todos (enemigos + aliados)
- **2 Teleport**: dato + 1d6 fuerza a 1 enemigo
- **3 Resistant**: resistencia tipo aleatorio hasta fin Furia
- **4 Allies**: hasta 3 aliados +1d6 fuerza/ataque/turno
- **5 Plants**: 1d6 veneno/turno a enemigos en aura
- **6 Arcane**: truco mago (bonus action, CD 8+PB+SAB)
- **7 Shadow**: Desventaja ataques enemigos contra bárbaro
- **8 Fey**: +1 CA a aliados en aura

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbarian/subclasses/wild_magic.py` | `WildMagicFeatures`, `WildSurgeAction`, `apply_wild_magic`, `WILD_MAGIC_COVERAGE_PROBABILITY`, `WILD_SURGE_TABLE`, `WILD_MAGIC_FEATURES` |
| `tests/clases/barbarian/test_wild_magic.py` | Tests (8 surges, controlled surge, bolstering, backlash) |
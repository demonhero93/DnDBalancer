# Life Domain (Dominio de la Vida, PHB 2024)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Disciple of Life | Al lanzar hechizo de curación con espacio, el objetivo recupera PG extra = 2 + nivel del espacio |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 3 | Preserve Life | Opción de Canalizar Divinidad: pool 5×nivel repartido entre bloodied (PG ≤ mitad) |
| 6 | Blessed Healer | Al curar a *otra* criatura con hechizo de espacio, autocuración = 2 + nivel del espacio (1/vez) |
| 8 | Divine Strike | Solo daño radiante (sin pick necrótico/radiante) al impactar con arma |
| 17 | Supreme Healing | Dados de curación al máximo (hechizos + Divine Spark curar) |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Aid, Bless, Cure Wounds, Lesser Restoration | — |
| 5 | Mass Healing Word, Revivify | Revivify **no soportado** (fuera de alcance) |
| 7 | Aura of Life, Death Ward | — |
| 9 | Greater Restoration, Mass Cure Wounds | — |

## Datos sin efecto

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

- **Aid**: bonus de PG máximos se revierte en `reset()` (duración 8h = 1 combate). No se apila.
- **Death Ward**: protege contra 1 muerte por daño (queda a 1 PG). No modela muerte instantánea sin daño.
- **Aura of Life**: "PG máximos no reducibles" no se modela (el motor no reduce PG máx).
- **Greater Restoration**: solo elimina condiciones modeladas (Blinded, Deafened, Paralyzed, Poisoned, Charmed, Petrified). No modela: Agotamiento, maldiciones, reducción de características/PG máx.

## DUDAS DE REGLA

1. **Revivify**: fuera de alcance (revivir aliados). Queda en tabla de dominio pero `hechizo_soportado = False`.
2. **Aid stacking**: ¿Puede un aliado tener Aid dos veces? Implementación: no se ofrece a quien ya tiene `has_aid = True`.
3. **Preserve Life + Disciple of Life**: confirmado que **no** se activan (no es hechizo con espacio).
4. **Blessed Healer + Preserve Life**: confirmado que **no** se activan (no es hechizo con espacio).
5. **Bless / Aura of Life + Concentración**: lanzar otro hechizo de concentración termina el anterior. Recibir daño fuerza salvación CON (CD max(10, daño/2)). Quedar Incapacitado/muerto termina concentración.
4. **Orden de curación Aura of Life vs Salvaciones de Muerte**: en `begin_turn`, `on_turn_start` se ejecuta **antes** de las salvaciones de muerte. Correcto: el aliado a 0 PG recupera 1 PG y ya no hace salvación de muerte.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Disciple of Life** | Se aplica por criatura curada, solo hechizos con espacio (slot ≥ 1). No a Divine Spark, Preserve Life, Divine Intervention. | Según PHB 2024: "cuando lanzas un hechizo con un espacio...". |
| **Blessed Healer** | Una vez por lanzamiento, solo si al menos una criatura **distinta del Clérigo** recuperó PG > 0. | "otra criatura" = distinta de ti. |
| **Supreme Healing** | Duck-typing: `HealEffect.amount()` detecta `supreme_healing` en rasgos del caster. También en `_divine_spark_heal`. | Mínimo invasivo, reutiliza infraestructura existente. |
| **Preserve Life** | Algoritmo exacto (6.2): reparto por cuotas iguales, resto en orden de lista. Topes = mitad PG máx. | Sin RNG salvo desempate final. Despierta caídos (quita UNCONSCIOUS). |
| **Divine Strike (Life)** | Solo radiant (sobrescribe `after_dealing_hit` en base). | Life Domain PHB: "damage is radiant". |
| **Bless** | +1d4 via `dice_bonus` en `AttackModifiers`/`SaveModifiers`. Hasta 3 + 1/nivel sobre 1. Concentración. | Usa hooks `grant_attack_modifiers` / `grant_save_modifiers`. |
| **Aura of Life** | Resistencia necrótica a aliados (set `resistances`). 1 PG al inicio de turno a 0 PG (antes salvaciones muerte). PG máx no reducibles: no modelado. | Cobertura 1.0 (sin posiciones). `on_turn_start` antes que salvaciones muerte. |
| **Death Ward** | Trait `on_reduced_to_zero_hp` → queda a 1 PG, consume ward. 1 vez por criatura. | Reutiliza patrón Undead Fortitude / Relentless Rage. |
| **Revivify** | Filtrado por `hechizo_soportado = False`. Queda en tabla (fiel a PHB). | Fuera de alcance. |
| **Divine Intervention + Mass Cure Wounds** | Cura sin gastar espacio, **sin** Disciple of Life ni Blessed Healer. | Intervención Divina lanza "sin espacio". |

## Escenario dorado: `subclase_cleric_life_17`

**Nivel:** 17 (Supreme Healing activo)

**Equipo PJ (Life Domain):**
- Clérigo Life 17 (WIS 16, CON 14, HP ~130, Divine Strike 2d8 radiant, Supreme Healing)
- Campeón aliado (Guerrero 17, HP ~160, 3 ataques)
- Clérigo aliado 17 (HP ~120, hechizos de curación)

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150)
- 3 Ogros (CR 2 cada uno, gran maza, HP ~59 c/u)

**Semilla:** fija (reproducible)

**Qué prueba:**
- **Preserve Life** (nivel 17 → pool 85 PG) sobre varios bloodied
- **Mass Healing Word** (acción bonus, hasta 6, 1 tirada 2d4+3)
- **Mass Cure Wounds** (acción, hasta 6, 1 tirada 5d8+3) con Supreme Healing = 40+3 = 43 PG
- **Aura of Life** (concentración, resistencia necrótica, 1 PG/turno a 0 PG)
- **Bless** (concentración, +1d4, reemplazo mutuo con Aura)
- **Divine Intervention** (1/combate, Mass Cure Wounds sin espacio, sin Disciple/Blessed)
- **Supreme Healing**: Cure Wounds 2d8+3 → max 19; Divine Spark 3d8+3 → max 27

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | Tablas de nivel, `LIFE_DOMAIN_SPELLS`, `preserve_life_split` |
| `dnd_sim/rules/classes/cleric/subclasses/life.py` | `LifeFeatures`, `apply_life`, `Preserve Life`, hooks |
| `dnd_sim/rules/classes/cleric/actions.py` | `ChannelDivinityAction` (incluye Preserve Life) |
| `dnd_sim/data/spell_parser.py` | `_parse_life_domain_spells` (Aid, Bless, etc.) |
| `dnd_sim/rules/spells/actions.py` | `BlessAction`, `AuraOfLifeAction`, `AidAction`, `ConditionRemovalAction`, `DeathWardAction`, `MultiTargetHealAction` |
| `dnd_sim/rules/spells/effects.py` | Concentración, limpieza al perder, Supreme Healing en `HealEffect` |
| `dnd_sim/rules/spells/casting.py` | `spell_action` crea acciones con upcast |
| `tests/clases/test_life_domain.py` | 27 tests (split vectors, Preserve Life, Disciple/Blessed/Supreme, hechizos) |
| `tests/fixtures/spells/*.json` | 8 fixtures nuevos (aid, lesser-restoration, mass-healing-word, aura-of-life, death-ward, greater-restoration, mass-cure-wounds, revivify) |
| `docs/clases/life_domain.md` | Este documento |
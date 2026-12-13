# Arcana Domain (Dominio Arcano, SCAG 2014)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Arcane Initiate | Dos trucos de la lista de Wizard (usando CD/ataque de SAB, escalan por nivel) |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 3 | Channel Divinity: Arcane Abjuration | Acción, gasta 1 uso CD. Celestial/elemental/fey/fiend, salvación SAB. Fallo sin destierro: Asustado+Incapacitado 10r (termina al daño). Fallo con destierro (nivel 5+, CR ≤ umbral): desterrado 10r |
| 6 | Spell Breaker | **DATO sin efecto**. Requiere registro de efectos de hechizo con nivel |
| 8 | Potent Spellcasting | **DATO sin efecto**. Ya cubierto por Blessed Strikes opción Potent Spellcasting de la clase base |
| 17 | Arcane Mastery | Cuatro hechizos de Wizard niveles 6,7,8,9 (siempre preparados, no cuentan contra límite) |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Detect Magic, Magic Missile, Magic Weapon, Nystul's Magic Aura | Detect Magic y Nystul's filtrados (utilidad) |
| 5 | Dispel Magic, Magic Circle | Dispel Magic filtrado (motor no registra efectos con nivel), Magic Circle filtrado (utilidad) |
| 7 | Arcane Eye, Leomund's Secret Chest | Ambos filtrados (utilidad/planares) |
| 9 | Planar Binding, Teleportation Circle | Ambos filtrados (utilidad/planares) |

## Soportados (con efecto en combate)

- **Magic Missile** (nivel 1): 3 dardos de fuerza impacto automático (1d4+1 cada uno), +1 dardo por nivel de slot sobre 1. Cada dardo elige objetivo por separado con `pick` entre enemigos vivos. Reutiliza `SpellFixedDamageAction`.
- **Magic Weapon** (nivel 2, concentración, acción bonus): +1 a ataque y daño de arma no mágica (slot 2), +2 (slot 3-4), +3 (slot 5+). Se ofrece solo si hay aliado con arma no mágica. El bonus se aplica al ataque vía trait con `grant_attack_modifiers`.

## Filtrados (sin efecto de combate modelable)

Los siguientes hechizos permanecen en la tabla de dominio (fiel a SCAG) pero `hechizo_soportado` devuelve `False` y no se ofrecen en combate:

- **Detect Magic**: ritual, utilidad
- **Nystul's Magic Aura**: ilusión, utilidad
- **Dispel Magic**: el motor NO registra efectos de hechizo activos con nivel/origen; no se puede implementar Spell Breaker ni Dispel Magic. Quedan como DATO.
- **Magic Circle**: 1 minuto casteo / utilidad / planares
- **Arcane Eye**: utilidad, sin daño
- **Leomund's Secret Chest**: planares, utilidad
- **Planar Binding**: 1 minuto casteo / planares
- **Teleportation Circle**: 1 minuto casteo / teleporte

## Datos sin efecto (DATO)

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

| Dato | Nivel | Motivo |
|------|-------|--------|
| Spell Breaker | 6 | Motor no registra efectos de hechizo con nivel/origen; no hay API para terminar uno |
| Dispel Magic | 3 (hechizo dominio) | Filtrado por `hechizo_soportado` = False; misma razón que Spell Breaker |
| Potent Spellcasting | 8 | **Sí tiene efecto**. Clase base 2024 da +SAB a daño de trucos de Clérigo vía Blessed Strikes (opción Potent Spellcasting). Los trucos de Wizard de **Arcane Initiate también reciben el bonificador** (PHB 2024: "cuentan como trucos de Clérigo para ti"). Un Clérigo que eligió Divine Strike NO obtiene bonificador. Implementado en `apply_cleric` (base) y `_validar_arcane_initiate` (dominio). |

## DUDAS DE REGLA

1. **Arcane Abjuration "turned" vs Turn Undead**: Texto 2014 dice "huir, Dash/Dodge, sin reacciones". Modelo usa Asustado+Incapacitado (termina al daño). **Decisión**: Reutilizar helper Turn Undead parametrizando tipos. Aproximación anotada.

2. **Destierro "fuera de su plano de origen"**: Se asume SIEMPRE cierto (basta tipo + CR). No modelamos planos. **Decisión**: Destierro siempre elegible por tipo y CR.

3. **Spell Breaker / Dispel Magic**: Motor no registra efectos con nivel. **Decisión**: Quedan como DATO. Si en futuro se añade `spell_level` a `ConditionInstance` y helpers de consulta, se puede implementar.

4. **Arcane Mastery hechizos nivel 6-9**: Elegidos 4 que motor soporte (Chain Lightning, Finger of Death, Sunburst, Meteor Swarm). Si alguno no soportado, sustituir por otro del mismo nivel.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Arcane Abjuration tipos** | Helper `_turn_undead` parametrizado con `{"celestial","elemental","fey","fiend"}` | Reutiliza Turn Undead (Asustado+Incapacitado, ends_on_damage). No hay Sear Undead. |
| **Destierro (estado banished)** | `banished=True`, `alive=True` (cuenta para fin de combate), `can_act=False`, no es objetivo válido (`valid_targets` excluye), rompe concentración, reaparece a las 10 rondas (`ctx.round >= hasta_ronda`) | Mínimo invasivo, aditivo. Criatura desterrada no actúa pero combate no termina. |
| **Magic Missile** | 3 dardos base (1d4+1 force), +1 dardo por nivel slot >1. Cada dardo `pick` objetivo vivo (puede repetir). Si objetivo muere, siguientes dardos eligen otro. `SpellFixedDamageAction` con `elements` dinámico. | Reutiliza daño automático existente. |
| **Magic Weapon** | Bonus plano (+1/+2/+3 según slot) a `Attack` con arma no mágica (`Attack.magical == False`). Trait `_MagicWeaponTrait` con `grant_attack_modifiers`. Concentración. | Similar a Bless pero bonus plano a arma. |
| **Reaparición desterrado** | `on_any_turn_end` decrementa contador; a las 10 rondas `banished=False`, `can_act=True`, HP intactos. | Estado ligero, no persiste entre combates (`reset()` limpia). |
| **Combate con todos desterrados** | `valid_targets` devuelve [] → PJ pasa turno. Combate continúa hasta reaparecer o `max_rounds`. | Sin posiciones, comportamiento consistente. |
| **Potent Spellcasting + Arcane Initiate** | Trucos de Wizard de Arcane Initiate reciben `damage_bonus_from_ability = True` si el Clérigo tiene `blessed_strikes="potent_spellcasting"` y nivel ≥ 8. Se aplica en `_validar_arcane_initiate`. | PHB 2024: los trucos de Wizard de Arcane Initiate "cuentan como trucos de Clérigo para ti". |

## Escenario dorado: `subclase_cleric_arcana_17`

**Nivel:** 17 (Arcane Mastery activo)

**Equipo PJ (Arcana Domain):**
- Clérigo Arcana 17 (WIS 16, CON 14, HP ~130, Divine Strike 2d8 radiante, Potent Spellcasting +SAB a trucos Clérigo + Arcane Initiate)
- **Campeón aliado** (Guerrero 17, HP ~160, 3 ataques/turno)
- **2 trucos Wizard**: fire-bolt, ray-of-frost (usan CD/ataque SAB, reciben Potent Spellcasting)
- **4 hechizos Arcane Mastery**: chain-lightning (6), finger-of-death (7), sunburst (8), meteor-swarm (9) — siempre preparados

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150, CA 16)
- Ogro (CR 2, gran maza, HP ~59)
- Imp (fiend, CR 1/2, HP ~20) — desterrable nivel 5+
- Gargoyle (elemental, CR 2, HP ~40) — desterrable nivel 8+

**Semilla:** fija (reproducible, distinto patrón que Life/Light)

**Qué prueba:**
- **Arcane Initiate**: 2 trucos Wizard compiten con trucos Clérigo, usan SAB, escalan, reciben Potent Spellcasting
- **Magic Missile**: 3+ dardos force, upcast +1 dardo/nivel, cada uno objetivo al azar
- **Magic Weapon**: bonus action, concentración, +1/+2/+3 a arma aliada no mágica
- **Arcane Abjuration**: CD 14 (8+3+3), elige Imp/Gargoyle (fiend/elemental). Imp CR 0.5 ≤ umbral 4 (nivel 17) → DESTERRADO 10r. Gargoyle CR 2 ≤ 4 → DESTERRADO.
- **Destierro**: Imp desaparece (no actúa, no objetivo, rompe concentración), reaparece ronda +10. Combate sigue con Gladiador+Ogro.
- **Arcane Mastery**: 4 hechizos nivel 6/7/8/9 Wizard siempre preparados, no cuentan contra límite.
- **Spell Breaker / Dispel Magic**: DATO (no implementados).
- **Potent Spellcasting**: +SAB a daño de trucos de Clérigo Y trucos de Wizard de Arcane Initiate (si blessed_strikes="potent_spellcasting").

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `ARCANA_DOMAIN_SPELLS`, `ARCANA_BANISHMENT_CR_THRESHOLD`, `ARCANA_ABJURATION_TYPES`, `_cr_to_float`, `arcana_banishment_cr_threshold` |
| `dnd_sim/rules/classes/cleric/subclasses/arcana.py` | `ArcanaFeatures`, `apply_arcana`, validaciones, Arcane Abjuration, destierro |
| `dnd_sim/rules/classes/cleric/actions.py` | `_tiene_arcana_domain`, `_opciones_elegibles` añade `arcane_abjuration`, `_arcane_abjuration` |
| `dnd_sim/data/spell_parser.py` | `_parse_arcana_domain_spells` (Magic Missile, Magic Weapon) |
| `dnd_sim/rules/spells/casting.py` | `spell_action` actualiza `elements` para Magic Missile upcast |
| `dnd_sim/core/targeting.py` | `valid_targets` excluye `banished=True`; `living_teams` cuenta desterrados como vivos |
| `tests/fixtures/spells/magic-missile.json` | Fixture Magic Missile (3 dardos 1d4+1 force, +1 dardo/nivel >1) |
| `tests/fixtures/spells/magic-weapon.json` | Fixture Magic Weapon (+1 slot 2, +2 slot 3-4, +3 slot 5+, concentración) |
| `tests/clases/test_arcana_domain.py` | Tests por tema: Arcane Initiate, Domain Spells, Arcane Abjuration, Destierro, Spell Breaker/Dispel Magic DATO, Arcane Mastery |
| `docs/clases/arcana_domain.md` | Este documento |
# War Domain (Dominio de la Guerra, PHB 2024)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 1 | War Priest | Acción bonus: ataque con arma. Usos = max(1, mod SAB). Recarga en descanso largo (reset de combate). |
| 2 | Channel Divinity: Guided Strike | Tras ver la tirada de ataque, +10 al resultado. Gasta 1 uso CD. |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 6 | Channel Divinity: War God's Blessing | Aliado a ≤30 pies (cobertura 1.0) gana +10 a tirada de ataque o salvación. Gasta 1 uso CD. |
| 8 | Divine Strike | Una vez por turno, ataque con arma añade 1d8 daño radiante o necrótico (pick). Usa Blessed Strikes = divine_strike. |
| 17 | Avatar of Battle | Resistencia a contundente/perforante/cortante no mágico. Velocidad de vuelo = velocidad de tierra. |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Divine Favor, Shield of Faith | — |
| 5 | Magic Weapon, Spiritual Weapon | Magic Weapon ya en Arcana Domain |
| 7 | Crusader's Mantle, Spirit Guardians | — |
| 9 | Freedom of Movement, Stoneskin | — |

## Datos sin efecto

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

- **Divine Favor**: daño extra 1d4 radiante en ataques con arma — **modelado** (state spell con hook en ataques).
- **Shield of Faith**: +2 CA — **modelado** (state spell con hook grant_attack_modifiers).
- **Magic Weapon**: +1 a ataque y daño de arma no mágica, concentración — **modelado** (state spell, ya en Arcana Domain).
- **Spiritual Weapon**: arma espectral 1d8 fuerza, acción bonus — **modelado** (fixed spell, damage_at_slot_level).
- **Crusader's Mantle**: 1d4 radiante extra a ataques de arma del caster y aliados a 30 pies, concentración — **modelado** (state spell, efecto en WarFeatures hooks).
- **Spirit Guardians**: 3d8 radiante/necrótico a enemigos en 15 pies, concentración — **modelado** (state spell con area=True, daño escalado por slot).
- **Freedom of Movement**: inmunidad a terreno difícil, agarre, restrained — **modelado** (state spell, sin efecto directo en combate sin posiciones).
- **Stoneskin**: resistencia a contundente/perforante/cortante no mágico, concentración — **modelado** (state spell, efecto via grant_damage_resistance hook).

## DUDAS DE REGLA

1. **War Priest - "you can make one weapon attack"**: se modela como ataque bonus con arma elegida al azar (pick) si hay varias. No se verifica si ya atacó esta acción (regla: "When you take the Attack action...").
2. **War Priest - usos = mod SAB (mín 1)**: recarga en `reset()` (descanso largo = un combate en simulación).
3. **Guided Strike - "when you make an attack roll"**: se dispara tras ver el resultado (hook after_attack_roll o similar). Decisión `pick` uniforme ("no"/"sí"); "no" no gasta uso CD.
3. **War God's Blessing - "within 30 feet"**: sin posiciones = cobertura 1.0 (todos los aliados válidos). Elige un aliado al azar (pick).
4. **War God's Blessing - +10 a "attack roll or saving throw"**: se aplica tanto en `grant_attack_modifiers` (+10 bonus) como en `grant_save_modifiers` (+10 bonus). Se limpia tras usarse una vez.
5. **Divine Strike - radiant or necrotic (pick)**: PHB 2024 permite elegir. Implementado con `pick(radiant, necrotic)` en `after_dealing_hit`.
6. **Avatar of Battle - "resistance to bludgeoning, piercing, and slashing damage from nonmagical attacks"**: implementado en `grant_damage_resistance` hook verificando que el source no sea mágico (spell_attack o SpellAction).
7. **Avatar of Battle - "flying speed equal to your walking speed"**: implementado en `grant_speed_modifiers` hook con `fly_speed_bonus = base_speed`.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **War Priest - acción bonus** | `apply_war_priest(ctx, rng)` llamado manualmente (no hook). Decisión `pick("no","sí")`; "no" no gasta uso. | PHB: "you can make one weapon attack as a bonus action". Sin hook nativo para bonus action attack en motor. |
| **War Priest - recarga** | `reset()` recarga `war_priest_current = war_priest_max`. | Un combate = descanso largo en simulación. |
| **Guided Strike - hook** | Se dispara en `after_attack_roll` (nuevo hook) o `defensa_ante_ataque` en ataque propio. `WarFeatures.apply_guided_strike` suma +10. | PHB: "when you make an attack roll... gain a +10 bonus". |
| **War God's Blessing - selección** | `apply_war_gods_blessing` elige aliado al azar (pick), marca `_war_gods_blessing_active` y `_war_gods_blessing_source`. Hooks dan +10 y limpian tras uso. | "one creature of your choice... gains a +10 bonus". Sin posiciones → pick al azar. |
| **Divine Strike - tipo de daño** | `pick(radiant, necrotic)` en `after_dealing_hit`. Crítico duplica dados. | PHB 2024: "radiant or necrotic (your choice)". |
| **Avatar of Battle - resistencia no mágica** | `grant_damage_resistance` hook: si damage_type en (bludgeoning, piercing, slashing) Y source no mágico → resistencia. | "resistance to bludgeoning, piercing, and slashing damage from nonmagical attacks". |
| **Avatar of Battle - vuelo** | `grant_speed_modifiers` hook: `fly_speed_bonus = base_speed` (30ft típico). | "flying speed equal to your walking speed". |
| **Domain Spells** | Se añaden a `caster.preparados` (no cuentan contra límite) en `apply_war` tras `apply_cleric`. | PHB: "always prepared, don't count against limit". |

## Escenario dorado: `subclase_cleric_war_17`

**Nivel:** 17 (Avatar of Battle activo)

**Equipo PJ (War Domain):**
- Clérigo War 17 (WIS 20 → mod +5, War Priest 5 usos, Channel Divinity 4 usos, Divine Strike 2d8, Avatar of Battle: resistencia B/P/S no mágico + vuelo 30ft)
- **Campeón aliado** (Guerrero 17, HP ~160, 3 ataques/turno, Action Surge)
- **Clérigo Life 17** (aliado para probar War God's Blessing en salvaciones)

**Enemigos:**
- Gladiador (CR 5, multiataque 3, HP ~150, CA 16)
- 2 Ogres (CR 2 c/u, gran maza 2d6+5, HP ~59 c/u, CA 11)
- 1 Hill Giant (CR 5, multiataque 2, gran maza 3d6+5, HP ~105, CA 13)

**Semilla:** fija (reproducible, distinto patrón que O30f/O31f/O34h/O38h/O40i/O42i)

**Qué prueba:**
- **War Priest** (5 usos, acción bonus): ataque extra con arma cada turno. Gasta acción bonus, decisión aleatoria.
- **Guided Strike** (Channel Divinity): +10 a tirada de ataque tras ver resultado. Decisión aleatoria, gasta uso CD.
- **War God's Blessing** (Channel Divinity, nivel 6+): elige aliado al azar, +10 a siguiente ataque o salvación. Se limpia tras uso.
- **Divine Strike** (nivel 8+): 1/turno, 2d8 radiante/necrótico (pick) al impactar con arma.
- **Avatar of Battle** (nivel 17): resistencia a B/P/S no mágico (no a mágico), vuelo 30ft.
- **Spirit Guardians** (concentración): 3d8 radiante/necrótico (pick) a enemigos en 15ft (cobertura 1.0), escalado +1d8/slot >3.
- **Crusader's Mantle** (concentración): 1d4 radiante extra a ataques de arma del caster y aliados (cobertura 1.0).
- **Shield of Faith** (concentración): +2 CA al caster.
- **Spiritual Weapon** (acción bonus): 1d8 fuerza + mod SAB, escala +1d8/slot >2.
- **Freedom of Movement**: sin efecto directo (inmunidad terrain/agrapple no modelada sin posiciones).
- **Stoneskin** (concentración): resistencia a B/P/S no mágico (similar a Avatar pero concentra).

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `WAR_DOMAIN_SPELLS`, tablas de nivel |
| `dnd_sim/rules/classes/cleric/subclasses/war.py` | `WarFeatures`, `apply_war`, hooks |
| `dnd_sim/rules/classes/cleric/actions.py` | Channel Divinity options: Guided Strike, War God's Blessing |
| `dnd_sim/data/spell_parser.py` | `_parse_war_domain_spells` para hechizos de dominio |
| `tests/clases/cleric/test_war_domain.py` | 27 tests: War Priest, Guided Strike, War God's Blessing, Divine Strike, Avatar of Battle, integración |
| `docs/clases/cleric/war_domain.md` | Este documento |
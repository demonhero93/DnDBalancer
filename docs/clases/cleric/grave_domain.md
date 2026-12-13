# Grave Domain (Dominio de la Tumba, XGE 2014 / TCE 2021)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Circle of Mortality | Al lanzar hechizo de curación con espacio a objetivo a 0 PG: dados al máximo. *Spare the Dying* truco extra (acción bonus, estabiliza: hp=1, quita UNCONSCIOUS, resetea death saves) |
| 3 | Eyes of the Grave | **DATO sin efecto**. Acción, detecta no-muertos 60 ft hasta fin siguiente turno. Usos = max(1, mod SAB) |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 3 | Channel Divinity: Path to the Grave | Acción, gasta 1 CD. Maldice criatura 30 ft hasta fin siguiente turno. Siguiente impacto (propio o aliado) contra maldito: vulnerabilidad a TODO el daño de ese ataque (doble) |
| 6 | Sentinel at Death's Door | Reacción: crítico contra Clérigo o aliado → convierte en golpe normal, anula efectos de crítico. Usos = max(1, mod SAB) |
| 8 | Divine Strike | **DATO sin efecto** (clase base 2024 ya da Divine Strike vía Blessed Strikes) |
| 17 | Keeper of Souls | Enemigo muere a ≤60 ft → cura a Clérigo o aliado (pick) PG = Hit Dice del enemigo. 1/turno, no si incapacitado |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Bane, False Life, Gentle Repose, Ray of Enfeeblement | Gentle Repose filtrado (utilidad) |
| 5 | Revivify, Vampiric Touch | Revivify filtrado (fuera de alcance) |
| 7 | Blight, Death Ward | — |
| 9 | Antilife Shell, Raise Dead | Ambos filtrados (utilidad/posiciones) |

## Soportados (con efecto en combate)

- **Bane** (nivel 1, concentración, acción): Hasta 3 criaturas, save CAR → -1d4 a ataques/salvaciones (dice_bonus negativo). Upcast +1 objetivo/slot >1.
- **False Life** (nivel 1, acción): 1d4+4 PG temporales (nivel 1), upcast +5 PG/slot >1. No concentración.
- **Ray of Enfeeblement** (nivel 2, concentración, acción): 2d8 necrótico + save CON (mitad si pasa). Fallo: Desventaja en ataques de arma hasta inicio siguiente turno del Clérigo. Upcast +1d8/slot >2.
- **Vampiric Touch** (nivel 3, acción): Ataque hechizo melee, 3d6 necrótico. Al impactar: cura al lanzador = daño // 2. Upcast +1d6/slot >3. No concentra.
- **Blight** (nivel 4, acción): 8d8 necrótico, save CON (mitad). Upcast +1d8/slot >4.
- **Death Ward** (nivel 4, acción, 8 horas = 480r): Objetivo gana rasgo `on_reduced_to_zero_hp` → queda a 1 PG, consume ward. 1 vez.

## Filtrados (sin efecto de combate modelable)

Los siguientes hechizos permanecen en la tabla de dominio (fiel a XGE/TCE) pero `hechizo_soportado` devuelve `False` y no se ofrecen en combate:

- **Gentle Repose**: ritual, utilidad, protege cadáver
- **Revivify**: revive aliado muerto (fuera de alcance del motor de combate)
- **Antilife Shell**: requiere posiciones (emanación 10 ft, enemigos no pueden entrar)
- **Raise Dead**: revive muerto, 1 hora casteo, fuera de combate

## Datos sin efecto (DATO)

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

| Dato | Nivel | Motivo |
|------|-------|--------|
| Eyes of the Grave | 3 | Detecta no-muertos sin posiciones → sin ventaja mecánica |
| Divine Strike | 8 | Clase base 2024 ya da Divine Strike vía Blessed Strikes; Grave no añade daño extra |
| Gentle Repose | 3 (hechizo) | Filtrado por `hechizo_soportado` = False |
| Revivify | 5 (hechizo) | Filtrado |
| Antilife Shell | 9 (hechizo) | Filtrado |
| Raise Dead | 9 (hechizo) | Filtrado |

## DUDAS DE REGLA

1. **Circle of Mortality + Spare the Dying:** *Spare the dying* en 5e estabiliza (no cura PG). En sim, criatura a 0 PG está `UNCONSCIOUS` y hace death saves. **Implementado:** acción bonus que pone `hp = 1`, quita `UNCONSCIOUS`, resetea death saves. Añadido a `caster.trucos` (no cuenta contra límite). Acción `SpareTheDyingAction` (bonus action).

2. **Eyes of the Grave:** Sin posiciones, "detectar no-muertos" no da ventaja mecánica. **Confirmado: dato sin efecto + test congelado.**

3. **Path to the Grave — vulnerabilidad:** "all of that attack's damage" = daño total (incluyendo dados extra de Divine Strike, Sneak Attack, extra_damage del ataque). **Implementado:** vulnerabilidad a todos los tipos de daño del ataque (main + extra_damage) via hook `after_attack_roll`; se limpia en `after_dealing_hit`.

4. **Sentinel at Death's Door — "efectos de crítico cancelados":** En sim, crítico = `is_crit = True` en `AttackResult`. Efectos que chequean `is_crit` deben ignorarse. **Implementado:** hook `defensa_ante_ataque` devuelve `cancel_crit=True` → motor pone `is_crit = False` antes de resolver efectos post-impacto. Heurística crítico: `total >= ca + 10`.

5. **Keeper of Souls — Hit Dice del enemigo:** `Monster` no tenía `hit_dice`. **Añadido** `hit_dice: int` a `Combatant`/`Monster` en `loader.py` (parsea "11d10+22" → 11).

6. **Bane — dado negativo (-1d4):** `AttackModifiers`/`SaveModifiers` tienen `dice_bonus: str` (para Bless +1d4). **Soportado:** parser `roll_dice("-1d4", rng)` → negativo, restar al total.

7. **Ray of Enfeeblement — "half damage from weapon attacks":** Implementado daño 2d8 necrótico + save CON (éxito = mitad). Factory custom en `spell_action` para `ray-of-enfeeblement` crea `RayOfEnfeeblementAction` con trait `_RayOfEnfeeblementTrait` (`modify_incoming_damage`) → half weapon damage en fallo de save.

8. **Vampiric Touch — ataque hechizo melee, 3d6 necrótico, cura mitad:** Implementado via hook `after_dealing_hit` en `GraveFeatures`. Detecta ataque `Vampiric Touch` y cura al lanzador `damage // 2`. No concentra, instantáneo. Upcast +1d6/slot sobre 3.

9. **Blight — save CON, 8d8 necrótico:** Implementado como `SpellStateAction` genérico (`kind="save"`). Daño 8d8 necrótico, save CON (éxito = mitad). Upcast +1d8 por nivel sobre 4. No concentra, instantáneo.

10. **Death Ward — protege contra muerte:** Implementado en `DeathWardAction` con trait `on_reduced_to_zero_hp` → 1 PG. Integración completa en parser via factory custom en `spell_action` (kind="utility"). Acción creada por parser, trait `has_death_ward` + hook `on_reduced_to_zero_hp` → 1 PG, consume ward.

11. **Antilife Shell:** Requiere posiciones (emanación 10 pies, enemigos no pueden entrar). **Filtrado, dato sin efecto.**

12. **Circle of Mortality + Supreme Healing (Life):** Life Domain ya tiene `supreme_healing` flag que usa `max_roll` en `HealEffect.amount`. Circle of Mortality solo aplica a **objetivo a 0 PG**. **No chocan:** Circle of Mortality fuerza max roll solo si objetivo `hp <= 0`; Supreme Healing fuerza max roll siempre (nivel 17+).

13. **Domain Spells nivel 9 vs 17:** XGE lista antilife shell / raise dead en "9th" (nivel de hechizo 5). En sim, dominios PHB usan claves 3, 5, 7, 9 (nivel Clérigo). **Decidido: clave 9** (consistente con Forge/Light/Life).

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Circle of Mortality** | En `after_spell_cast`, si `spell.heal` y objetivo `hp <= 0` → forzar `max_roll` en `HealEffect.amount` (pasando `target` a `amount`). *Spare the Dying*: truco extra en `caster.trucos`, acción bonus `SpareTheDyingAction` → `hp = 1`, quita `UNCONSCIOUS`, resetea death saves. | PHB: "when you cast a spell... restore hit points... use the highest number possible". Solo a 0 PG. |
| **Eyes of the Grave** | Reserva de usos (`eyes_of_the_grave_uses`), acción que marca `detect_undead_until_round = ctx.round + 1`. **Sin efecto de combate** → test `..._es_dato_sin_efecto`. | Sin posiciones, no hay ventaja mecánica detectable. |
| **Path to the Grave** | Marca `path_to_the_grave_target` y `path_to_the_grave_until_round`. Hook `after_attack_roll`: si atacante es owner/aliado y objetivo == target maldito → añade vulnerabilidad temporal a **todos los tipos de daño del ataque** (main + extra_damage). Hook `after_dealing_hit`: limpia vulnerabilidades y maldición. | PHB: "the next time... the target takes damage... it has vulnerability to all of that attack's damage". |
| **Sentinel at Death's Door** | Hook `defensa_ante_ataque` (como Warding Flare). Si `total >= ca + 10` (heurística crítico) y objetivo es owner/aliado → `pick` ("no"/"sí"), "sí" gasta uso + reacción, devuelve `cancel_crit=True` → motor pone `is_crit = False`. Usos = max(1, mod SAB), recarga en `reset()`. | PHB: "when a creature... scores a critical hit... you can use your reaction to turn the critical hit into a normal hit". |
| **Keeper of Souls** | Hook `on_creature_death`. Si `muerto.hostile` y `not owner.incapacitated` y `not used_this_turn` → `pick` entre owner + aliados vivos, cura `muerto.hit_dice` PG, `used_this_turn = True`. Reset en `on_turn_start` del owner. | PHB: "when an enemy you can see dies... you or one creature of your choice... regains hit points equal to the enemy's number of Hit Dice". |
| **Spare the Dying** | Truco extra en `caster.trucos` (no cuenta contra límite). Acción bonus `SpareTheDyingAction`: objetivo `hp <= 0` y `alive` → `hp = 1`, quita `UNCONSCIOUS`, resetea `death_save_successes/failures`. | PHB: "you learn the spare the dying cantrip... stabilizes". En sim = hp=1 + quita inconsciente. |
| **Bane** | Concentración, 1 min. Hasta 3 + 1/nivel>1 objetivos. Save CAR → `dice_bonus = "-1d4"` en `AttackModifiers`/`SaveModifiers`. Upcast +1 objetivo/slot >1. | PHB: "targets must subtract a d4 from attack rolls and saving throws". |
| **False Life** | Acción, 1d4+4 PG temporales (slot 1), upcast +5 PG/slot >1. No concentración. PG temporales no se acumulan (`max`). | PHB: "gain 1d4+4 temporary hit points". |
| **Ray of Enfeeblement** | Concentración, 1 min. Pick 1 enemigo. Daño 2d8 necrótico + save CON (éxito = mitad). Si falla save: Desventaja en ataques de arma hasta inicio siguiente turno del Clérigo (trait `_RayOfEnfeeblementTrait` con `modify_incoming_damage` → half weapon damage). Upcast +1d8/slot >2. | PHB: "2d8 necrotic... Strength save... on a failed save, the target has Disadvantage on weapon attack rolls". |
| **Vampiric Touch** | Acción, ataque hechizo melee 3d6 necrótico. Al impactar: cura lanzador `damage // 2`. Upcast +1d6/slot >3. No concentra. Hook `after_dealing_hit` en `GraveFeatures` detecta ataque `Vampiric Touch`. | PHB: "3d6 necrotic... you regain hit points equal to half the amount of necrotic damage dealt". |
| **Blight** | Acción, pick 1 enemigo. 8d8 necrótico + save CON (mitad). Upcast +1d8/slot >4. `SpellStateAction` genérico (`kind="save"`). | PHB: "8d8 necrotic... Constitution save... half on success". |
| **Death Ward** | Acción, 8 horas = 480 rondas (no expira en combate). Trait en objetivo: `has_death_ward = True`, hook `on_reduced_to_zero_hp` → `hp = 1`, consume ward. Factory custom en parser (kind="utility"). | PHB: "the first time the target would drop to 0 hit points... instead drops to 1 hit point". |
| **Antilife Shell** | Filtrado por `hechizo_soportado = False`. | Requiere posiciones. |
| **Divine Strike** | Dato: `divine_strike_data = True` pero no sobrescribe `after_dealing_hit`. Clase base maneja Divine Strike vía Blessed Strikes. | Grave Domain no añade daño extra a Divine Strike. |
| **Domain Spells** | Se añaden a `caster.preparados` (no cuentan contra límite) en `apply_grave` tras `apply_cleric`. | PHB: "always prepared, don't count against limit". |

## Escenario dorado: `subclase_cleric_grave_17`

**Nivel:** 17 (Keeper of Souls activo)

**Equipo PJ (Grave Domain):**
- Clérigo Grave 17 (WIS 16, CON 14, HP ~130, Path to the Grave CD, Sentinel 3 usos, Keeper of Souls, Divine Strike 2d8 radiante base)
- **Campeón aliado** (Guerrero 17, HP ~160, 3 ataques/turno)
- **Clérigo Life 17** (aliado para probar curaciones Circle of Mortality)

**Enemigos:**
- Gladiador (CR 5, multiataque 3, HP ~150, CA 16)
- 2 Ogros (CR 2 c/u, gran maza 2d6+5, HP ~59 c/u, CA 11)
- Espectro (undead, CR 1, HP ~22, incorpóreo) — para Path to the Grave + Keeper of Souls
- Vampiro (undead, CR 13, HP ~144, regeneración) — para Keeper of Souls (hit_dice alto)

**Semilla:** fija (reproducible, distinto patrón que otras subclases)

**Qué prueba:**
- **Circle of Mortality**: Cure Wounds a aliado a 0 PG → dados al máximo. Spare the Dying (truco, acción bonus) estabiliza caído (hp=1).
- **Eyes of the Grave**: DATO (se ofrece, gasta uso, no hace nada mecánico).
- **Path to the Grave** (Canalizar Divinidad): Maldice objetivo (Espectro/Vampiro). Siguiente impacto (Clérigo o Campeón) → vulnerabilidad a TODO el daño (doble). Se limpia tras el impacto.
- **Sentinel at Death's Door** (reacción, 3 usos): Convierte crítico en normal, anula efectos de crítico. Heurística `total >= CA + 10`.
- **Keeper of Souls** (nivel 17): Enemigo muere (Espectro 2 HD → 2 PG; Vampiro ~13 HD → 13 PG) → cura a Clérigo o aliado (pick). 1/turno.
- **Bane**: Concentración, -1d4 a ataques/salvaciones de hasta 3 enemigos.
- **False Life**: 1d4+4 PG temporales (acción, no concentración).
- **Ray of Enfeeblement**: Concentración, 2d8 necrótico + save CON (mitad). Fallo = Desventaja ataques arma.
- **Vampiric Touch**: Ataque melee 3d6 necrótico, cura mitad al Clérigo.
- **Blight**: 8d8 necrótico + save CON (mitad).
- **Death Ward**: 480r, al bajar a 0 PG → 1 PG (consume ward).
- **Antilife Shell / Raise Dead / Gentle Repose / Revivify**: Filtrados (DATO).
- **Divine Strike**: 2d8 radiante (base, 1/turno).

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `GRAVE_DOMAIN_SPELLS`, `_GRAVE_DOMAIN_SUPPORTED` |
| `dnd_sim/rules/classes/cleric/subclasses/grave.py` | `GraveFeatures`, `apply_grave`, `SpareTheDyingAction`, hooks |
| `dnd_sim/data/spell_parser.py` | `_parse_grave_domain_spells` (Bane, False Life, Ray of Enfeeblement, Vampiric Touch, Blight, Death Ward) |
| `dnd_sim/rules/spells/actions.py` | `SpareTheDyingAction`, `RayOfEnfeeblementAction`, `RayOfEnfeeblementTrait`, `DeathWardAction` |
| `dnd_sim/rules/classes/cleric/__init__.py` | Registro subclase `grave` en `CLERIC_CLASS` |
| `tests/fixtures/spells/vampiric-touch.json`, `blight.json` | Fixtures de hechizos |
| `tests/clases/test_grave_domain.py` | 39 tests por tema |
| `docs/clases/grave_domain.md` | Este documento |

## Tests mínimos

- La subclase no existe por debajo del nivel 3; ValueError con nivel <3 o clase distinta de Cleric; Sentinel no existe antes del 6, Keeper of Souls antes del 17, Divine Strike (dato) antes del 8.
- Circle of Mortality: flag nivel 3, max roll objetivo a 0 PG, roll normal objetivo sano; Spare the Dying truco en caster.trucos, acción bonus estabiliza (hp=1).
- Eyes of the Grave: dato sin efecto, sin usos no se ofrece, incapacitado no se ofrece.
- Path to the Grave: gasta Canalizar Divinidad, vulnerabilidad duplica daño (incluye extra_damage), se limpia tras impacto.
- Sentinel at Death's Door: requiere nivel 6, usos = mod SAB, convierte crítico en normal (heurística total >= CA + 10), sin reacción no se ofrece, no se ofrece si Clérigo incapacitado.
- Keeper of Souls: requiere nivel 17, cura al morir enemigo = hit_dice, 1/turno (flag `used_this_turn` reset en `on_turn_start`), no si incapacitado.
- Spare the Dying: truco en caster.trucos, acción bonus estabiliza (hp=1, quita UNCONSCIOUS, resetea death saves), sin elegibles no se ofrece.
- Bane: concentración, hasta 3 + 1/nivel>1 objetivos, save CAR → dice_bonus="-1d4".
- False Life: acción, 1d4+4 PG temporales (slot 1), upcast +5/slot>1, no concentración, no se acumulan (max).
- Ray of Enfeeblement: concentración, pick 1 enemigo, daño 2d8 + save CON (mitad), fallo = Desventaja ataques arma (trait modify_incoming_damage half weapon).
- Vampiric Touch: ataque melee 3d6 necrótico, cura mitad daño al lanzador (hook after_dealing_hit), upcast +1d6/slot>3, no cura en fallo.
- Blight: pick 1 enemigo, daño 8d8 necrótico + save CON (mitad), upcast +1d8/slot>4.
- Death Ward: acción, 480r, trait has_death_ward + hook on_reduced_to_zero_hp → 1 PG, consume ward.
- Domain spells: Bane, False Life, Ray of Enfeeblement, Vampiric Touch, Blight, Death Ward siempre preparados desde su nivel de Clérigo; Gentle Repose, Revivify, Antilife Shell, Raise Dead filtrados; no cuentan contra límite.
- Hechizos reutilizados: ninguno (Bane/False Life/Ray of Enfeeblement/Vampiric Touch/Blight/Death Ward son específicos).
- Reset: limpia todos los estados (usos, maldiciones, flags, duraciones).
- Un combate completo del Cleric Grave a niveles 3, 6, 8, 14 y 17 corre con semilla fija y es reproducible; el Cleric base, Life, Light, Arcana, Forge, Order, Peace, Trickery, Twilight, War y las demás clases conservan exactamente su RNG.
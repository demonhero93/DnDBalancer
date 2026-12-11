# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-12-07.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt y ARCHITECTURE.md.

## SIGUIENTE

O43c — Hooks estándar para terceros lanzadores. 1. War Magic / Improved War Magic (EK 7/18): `sustituir_ataque_por_hechizo` → renombrar a hook estándar `war_magic_options(attacker, ctx, rng) -> list[tuple[str, action, coste]]`. 2. Eldritch Strike (EK 10): `after_attack_roll` + `modificar_salvacion` → unificar en `eldritch_strike_mark(target, ctx, rng)` y `eldritch_strike_save(target, ctx, rng)` (hooks estándar). 3. Magical Ambush (AT 9): `modificar_salvacion` → hook `magical_ambush_save(target, ctx, rng)` en `saving_throw`. 4. Versatile Trickster (AT 13): `trip_objetivos_adicionales` → hook `versatile_trickster_extra_target(primary, ctx, rng) -> list[target]`. 5. Spell Thief (AT 17): `spell_thief_intercept` → hook `spell_thief_intercept(source, effect, ctx, rng) -> bool` en `saving_throw` / `apply_condition`.

## PLAN OPTIMIZACIÓN — Light Domain (O34)

- [x] O34a — Reconocimiento y plan (sin código). Responde por escrito K1-K10 en `TODO.md` y escribe el plan final con criterio de "hecho" por fase.
- [x] O34b — Esqueleto de la subclase. `rules/classes/cleric/subclasses/light.py` (`LightFeatures`, `apply_light`), registro, nivel mínimo 3 y clase Clérigo, tabla de hechizos de dominio como datos (con los 4 filtrados marcados como no soportados), conexión al proveedor de siempre preparados, helper de tests para un PJ Clérigo-Light, fachada, MAPA. Tests de alta, de errores y de registro. Wall of Fire figura en la tabla pero queda **filtrado hasta O34g**.
- [x] O34c — Warding Flare y Improved Warding Flare. Reserva de `max(1, mod SAB)` usos con `reset()`, reacción previa a la tirada de ataque con Desventaja, PG temporales (2d6 + SAB) del nivel 6. Tests: usos = mod SAB (SAB 5 → 5; SAB 0 o negativo → 1); no se ofrece sin usos, sin reacción, Incapacitado, ni ante ataques de aliados, ni si el ataque ya tiene Desventaja; consume la reacción; Desventaja cancela Ventaja; PG temporales no se acumulan (10 existentes y 7 nuevos → 10); sin Improved no hay PG temporales.
- [x] O34d — Radiance of the Dawn. Acción que gasta un uso de Canalizar Divinidad, una tirada de 2d10 + nivel de Clérigo, salvación de CON con CD de conjuros, mitad (redondeo abajo) si pasa, solo enemigos. Tests de legalidad (sin usos o sin enemigos no se ofrece), de daño (nivel 17 → 2d10 + 17), de que no daña a aliados y de una sola tirada compartida.
- [x] O34e — Corona of Light. Reserva de usos, activación (acción Mágica), 10 rondas o fin al caer el Clérigo, y la **Desventaja en salvaciones** de los enemigos contra Radiance of the Dawn y hechizos de Fuego/Radiante **de cualquier lanzador aliado**. Tests: con Corona activa, un hechizo aliado de Fuego (por ejemplo un Fireball de EK/AT o un fixture simulado) se tira con Desventaja; Sacred Flame y Flame Strike también; **no** con daño no-hechizo (Divine Spark, Sear Undead, Divine Strike) ni con hechizos de otro tipo de daño; sin Corona no hay Desventaja; termina a las 10 rondas y cuando el Clérigo cae.
- [x] O34f — Hechizos de daño de dominio. Fixtures en `tests/fixtures/spells/` y soporte para Burning Hands, Fireball, Flame Strike y Scorching Ray (reutiliza lo que exista; añade lo mínimo en `rules/spells` solo si falta, sin importar de `rules/classes`). Tests por hechizo: coste de espacio, escalado por nivel, una sola tirada compartida (D9), salvación y mitad, Scorching Ray con tantas tiradas como rayos y objetivos al azar (con semilla), efecto con Corona activa.
- [x] O34g — Faerie Fire y Wall of Fire simplificado. Sobre la concentración de PJ de O33f. Faerie Fire (D7) y Wall of Fire (D6, con `WALL_OF_FIRE_MAX_TARGETS = 3`). Tests: Faerie Fire da Ventaja a los ataques contra los que fallan y no a los que pasan, termina al romper la concentración o a las 10 rondas, no se ofrece si ya se concentra en él; Wall of Fire: tirada inicial compartida, 3 afectados máximo (todos sin RNG si hay ≤3), daño de fin de turno sin salvación y con tirada propia, termina con la concentración, escala +1d8 por nivel sobre 4, Corona da Desventaja a la salvación inicial.
- [x] O34h — Cierre. Escenario dorado `subclase_cleric_light_17` (nivel 17; el Clérigo Light + un campeón aliado + un **lanzador aliado** que lance hechizos de Fuego, por ejemplo un Eldritch Knight, para ejercitar la lectura literal de Corona; contra gladiador y 3 ogros; semilla propia, mismo patrón que O30f/O31f). `docs/clases/light_domain.md` (secciones "Datos sin efecto", "DUDAS DE REGLA", "Decisiones de simulación", "Escenario dorado"); actualiza `ARCHITECTURE.md` (tabla de paquetes y lista de subclases), `docs/receta_subclase_cleric.md` si la receta aprendió algo, `MAPA.md`, `AGENTS.md` §6, `python tools/estado.py`, verificación completa y `python -m graphify update .`.

---

## PLAN OPTIMIZACIÓN — Arcana Domain (O38)

- [x] O38a — Reconocimiento y plan (sin código). Lee la receta del Cleric, docs/clases/cleric.md, docs/clases/life_domain.md, docs/clases/light_domain.md, AGENTS.md §6 y docs/clases/hechizos_pj.md. Localiza con MAPA.md/graphify y responde por escrito en la entrada de PASOS: A1–A10. Escribe el checklist en TODO.md.
- [x] O38a — Reconocimiento y plan (sin código). Lee la receta del Cleric, docs/clases/cleric.md, docs/clases/life_domain.md, docs/clases/light_domain.md, AGENTS.md §6 y docs/clases/hechizos_pj.md. Localiza con MAPA.md/graphify y responde por escrito en la entrada de PASOS: A1–A10. Escribe el checklist en TODO.md.
- [x] O38b — Esqueleto y nivel 3 (parte 1): módulo de la subclase, registro, ValueError por nivel/clase, Arcane Initiate (parámetro, validación, trucos de Clérigo), tabla de hechizos de dominio con el proveedor de siempre preparados y los filtrados.
- [x] O38c — Arcane Abjuration (parte 1): acción, elegibilidad por tipo, salvación de SAB y efecto "turned" con el helper de Turn Undead.
- [x] O38d — Arcane Abjuration (parte 2): destierro (tabla de CR por nivel), estado Desterrado en el motor, reaparición a las 10 rondas.
- [x] O38e — Hechizos de dominio con efecto: Magic Missile y Magic Weapon, con sus fixtures.
- [x] O38f — Spell Breaker y Dispel Magic: registro como DATO (motor no registra efectos de hechizo con nivel), Dispel Magic filtrado y nota en TODO.md.
- [x] O38g — Arcane Mastery (parámetro, validación, siempre preparados, filtrado) y Potent Spellcasting como dato.
- [x] O38h — Cierre: escenario dorado explícito `subclase_cleric_arcana_17` (nivel 17; Clérigo Arcana con sus dos trucos de Wizard y sus cuatro hechizos de Arcane Mastery, un campeón aliado, contra gladiador, ogro y al menos dos enemigos desterrables por tipo y CR ≤4 para que Arcane Abjuration y el destierro se ofrezcan; los escenarios existentes NO cambian), docs/clases/arcana_domain.md completo, índices de §5, `python tools/mapa.py`, verificación completa y `graphify update .`. Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo pendiente real (quita Arcana de las subclases pendientes del Cleric; mantén Trickery y War y las notas vigentes: Revivify, hechizos de dominio filtrados de Life y Light, Wall of Fire con posiciones reales, Greater Divine Intervention, EK/AT sobre el helper genérico, verificación final de Fighter EK; añade los hechizos de Arcana filtrados y, si procede, Spell Breaker y Dispel Magic).

---

## PLAN OPTIMIZACIÓN — Grave Domain (O40)

- [x] O40a — Reconocimiento y plan (sin código). Fuente XGE 2014 / TCE 2021. Decisiones de simulación documentadas (10 dudas resueltas).
- [x] O40b — Esqueleto y datos: `GRAVE_DOMAIN_SPELLS` en `core/classes/cleric.py`, `GraveFeatures` + `apply_grave` en `subclasses/grave.py`, registro en `__init__.py`, fachada, helper `hit_dice` en `Combatant`/`Monster`. Tests de alta, errores, registro, hechizos preparados.
- [x] O40c — Circle of Mortality: `HealEffect.amount` acepta `target`, max roll si objetivo a 0 PG y caster tiene `circle_of_mortality`. Spare the dying → TODO.
- [x] O40d — Eyes of the Grave: reserva usos, dato sin efecto, test congelado.
- [x] O40e — Path to the Grave: Channel Divinity, `after_attack_roll` añade vulnerabilidad a todos los tipos de daño del ataque (main + extra_damage), `after_dealing_hit` limpia.
- [x] O40f — Sentinel at Death's Door: `defensa_ante_ataque`, convierte crítico en normal (`cancel_crit=True`), anula efectos de crítico.
- [x] O40g — Keeper of Souls: `on_creature_death`, cura = `hit_dice` del enemigo, 1/turno, no si incapacitado.
- [x] O40h — Hechizos de dominio: bane, false-life, death-ward tienen fixtures; ray-of-enfeeblement, vampiric-touch, blight, antilife-shell en TODO (filtrados/parciales).
- [x] O40i — Cierre: `docs/clases/grave_domain.md`, `ARCHITECTURE.md`, `AGENTS.md` §6 (5 subclases), `MAPA.md`, `tools/estado.py`, verificación completa. Commit: `O40i: cierre de Grave Domain`.

---

## Respuestas A1-A10 (O38a)

**A1 — Turn Undead: helper de la condición (Asustado + Incapacitado, fin al daño) y cómo parametrizar los tipos de criatura.**
- **Helper:** `_turn_undead` en `dnd_sim/rules/classes/cleric/actions.py` línea 269-316. Usa `apply_condition` con `Condition.FRIGHTENED` y `Condition.INCAPACITATED`, `duration_rounds=10`, `ends_on_damage=True`. `creature_type == "undead"` filtra objetivos.
- **Parametrizar:** Extraer la lógica a función `_turn_creatures(owner, ctx, rng, wis_mod, dc, level, creature_types: set[str], sear_dice: str | None)` que acepte conjunto de tipos (`{"undead"}`, `{"celestial","elemental","fey","fiend"}`) y dados de Sear Undead (o None). Arcane Abjuration no tiene Sear Undead.

**A2 — `Monster.type` y subtipos (cómo se lee "fiend (devil)") y el CR numérico (½ = 0.5).**
- **`creature_type`:** `Combatant` (línea 129 en `model/combatant.py`) tiene `creature_type: str = ""`. `load_monster` en `data/loader.py` lo parsea desde `data.get("type")` (ej. "undead", "fiend", "celestial", "elemental", "fey", "humanoid"). Subtipos ("devil", "demon") están en `data.get("subtype")` pero **no se parsean** hoy.
- **CR numérico:** `Monster` (hereda de `Combatant`) trae `challenge_rating` del JSON (string "1/2", "1", "5"). En `loader.py` línea 327 se guarda como string. Para comparar: convertir "1/2" → 0.5, "1/4" → 0.25, "1/8" → 0.125, "0" → 0, resto → int(). Helper `_cr_to_float(cr: str) -> float` en `core/classes/cleric.py` o `rules/classes/cleric/actions.py`.

**A3 — Cómo trata el motor una criatura que desaparece: selección de objetivos, áreas, turnos, acciones legendarias, fase de guarida, fin de combate, ronda máxima y turno sin objetivos.**
- **Selección de objetivos:** `valid_targets` (línea 50 en `rules/area.py`) filtra `hostile=True` y `alive=True`. Una criatura desterrada debe tener `alive=False` o un flag `banished=True` para que `valid_targets` la excluya.
- **Áreas:** `select_area_targets` usa `valid_targets` → excluye desterrados.
- **Turnos:** El bucle de combate (`encounter.py` `_turno`) itera sobre `estado.order` y salta `if not actor.alive`. Desterrados no deben actuar: marcar `alive=False` o `can_act=False` (pero deben seguir contando como "vivos para fin de combate").
- **Acciones legendarias / fase de guarida:** Se disparan tras turnos de criaturas en `order`. Si desterrado está en `order` pero `alive=False`, `_turno` lo salta y `legendary_phase` no le da acciones.
- **Fin de combate:** `combat_finished` (línea 12 en `core/targeting.py`) usa `living_teams` que mira `c.alive and not c.dead`. Desterrados deben contar como `alive=True` para que el combate no termine, pero `can_act=False` para que no actúen.
- **Ronda máxima:** `max_rounds=100` en `run_combat`. No cambia.
- **Turno sin objetivos:** Si todos los enemigos están desterrados, `valid_targets` devuelve lista vacía → `_pasada` devuelve `True` sin ejecutar acción → el PJ "pasa el turno". El combate continúa hasta que reaparecen o acaba `max_rounds`.

**A4 — Registro de efectos de hechizo activos: ¿listar por criatura, nivel, origen y terminar uno? DECIDE Spell Breaker y Dispel Magic: implementación o DATO.**
- **Estado actual:** El motor NO registra efectos de hechizo con nivel/origen en el objetivo. Las condiciones se guardan en `ConditionTracker` (instancias con `source`, `magical`, `spell_level`, `spell_index`, `spell_name` en `ConditionInstance` — líneas 147-174 en `conditions.py`). PERO: `ConditionInstance` NO guarda el nivel del hechizo que la originó (solo `spell_level` opcional). No hay API para "listar efectos de hechizo enemigos sobre aliado con nivel ≤ X".
- **Decisión:** Spell Breaker y Dispel Magic quedan como **DATO sin efecto** (nivel 6 y hechizo de dominio nivel 3 respectivamente). Se documentan en `docs/clases/arcana_domain.md` y `TODO.md` qué falta. NO se construye el registro. Si en el futuro se añade `spell_level` a `ConditionInstance` y helpers de consulta, se puede implementar.

**A5 — Magic Weapon: mecanismo de bonificador a ataque y daño de arma (el de Bless), concentración y modelo de arma del PJ.**
- **Bless:** `BlessAction` (línea 375 en `spells/actions.py`) añade trait `_BlessTrait` al caster con `grant_attack_modifiers`/`grant_save_modifiers` poniendo `mods.dice_bonus = "1d4"`. Los objetivos se marcan en `caster.blessed_targets` (set).
- **Magic Weapon:** Similar: al lanzar, elegir un aliado con arma no mágica (`pick` entre elegibles). Añadir trait `_MagicWeaponTrait` al aliado (o al caster referenciando al aliado) con `grant_attack_modifiers` que ponga `mods.bonus = bonus` (plano, no dado) si el ataque es con arma (no truco/hechizo, no unarmed). El bonus = `spell.slot_level` (o según fixture: +1 nivel 2, +2 nivel 3, +3 nivel 4+).
- **Concentración:** El hechizo requiere concentración (según SRD). Usar `apply_concentration` en caster. Si se pierde, quitar trait.
- **Modelo de arma:** PJ tiene `attacks` (lista de `Attack`). Si distingue armas, elegir una al azar (`pick`) y aplicar bonus solo a ese `Attack`. Si no distingue, aplicar a todos los `Attack` con `range_type != "spell"`.

**A6 — Magic Missile y ataques múltiples de hechizo; `hechizo_soportado` de los hechizos de dominio y de los candidatos de Arcane Mastery; valores de la API (2014 o 2024).**
- **Magic Missile:** `SpellFixedDamageAction` (línea 90 en `spells/actions.py`) — daño automático, `elements` = nº de dardos. Cada dardo elige objetivo con `pick` entre `valid_targets`. Upcast: +1 dardo por nivel sobre 1 (parser `ONE_MORE_ELEMENT_RE` en `spell_parser.py` línea 142).
- **`hechizo_soportado`:** En `spells/preparation.py`. Filtra: rituales, tiempo de casteo largo, solo utilidad, reacciones/acción bonus sin soporte, sin efecto de combate. Domain spells filtrados (Detect Magic, Nystul's Magic Aura, etc.) devuelven `False`.
- **Arcane Mastery candidatos:** Nivel 6: Chain Lightning, Circle of Death, Disintegrate, Globe of Invulnerability. Nivel 7: Finger of Death, Fire Storm, Plane Shift, Reverse Gravity. Nivel 8: Dominate Monster, Incendiary Cloud, Maze, Power Word Stun, Sunburst. Nivel 9: Meteor Swarm, Power Word Kill, Time Stop, Wish. Solo los que el motor ya soporte (Chain Lightning, Finger of Death, Sunburst, Meteor Swarm probables). Fixtures mínimas para los 4 elegidos.
- **Valores API:** PHB 2014 (SCAG) para la subclase, pero hechizos vienen de API 2024. Usar fixtures 2024.

**A7 — Lista de Wizard offline (`load_class_spell_list`, caché, fixtures); cómo se marcan los trucos de Arcane Initiate como trucos de Clérigo y cómo escalan por nivel.**
- **`load_class_spell_list("wizard", ...)`** en `data/class_spells.py` → lista de `Spell` ya parseados. Caché en `cache/classes/wizard.json`. Tests usan fixture `get_spell` sustituto.
- **Trucos de Clérigo:** En `apply_arcana`, validar los 2 índices contra la lista de Wizard (filtrar `spell.level == 0`). Añadir los `Spell` al `caster.trucos` del PJ (lista de trucos). Como son trucos, escalan con nivel de personaje (cantrip upgrade en `damage_table`/`heal_table` con clave "5"/"11"/"17"). Usan CD y ataque de SAB del Clérigo (el caster ya tiene `ability="wis"`). Reciben Potent Spellcasting si el PJ lo eligió (en `apply_cleric` línea 322: `spell.damage_bonus_from_ability = True` para trucos).

**A8 — Proveedor de siempre preparados y cómo una subclase de Cleric recibe parámetros del PJ.**
- **Proveedor:** En `apply_life`/`apply_light` (línea 236/311 en `subclasses/life.py` y `light.py`): `_añadir_hechizos_dominio(pj, caster, nivel, lista_clase)` itera `LIFE_DOMAIN_SPELLS`/`LIGHT_DOMAIN_SPELLS` según nivel del PJ, busca en `lista_clase` por `index`, añade a `caster.preparados` y crea `PJSpellAction`.
- **Parámetros del PJ:** `apply_arcana(pj, level, rng, lista, arcane_initiate_cantrips: list[str], arcane_mastery_spells: list[str])`. Parámetros opcionales (None = no aplicar validación si nivel < 3/17). En `apply_cleric` no se pasan; la subclase los valida en su `apply_*`.

**A9 — Hook "tras lanzar hechizo": qué recibe (objetivos curados, nivel de espacio).**
- **Hook:** `after_spell_cast(actor, spell, slot_level, ctx)` en `HOOK_NAMES` (línea 450 `traits/base.py`). Disparado en `PJSpellAction.execute` (línea 162-166 `caster.py`) tras `interno.execute(context)`. Recibe `slot_level` (int, nivel de espacio gastado) y `spell` (objeto Spell). `ctx.last_heal_targets` (lista) lo rellenan `HealAction`/`MultiTargetHealAction` antes del hook.

**A10 — Fixtures de monstruo existentes de tipo celestial, elemental, fey o fiend con CR ≤4 para el dorado.**
- **Fixtures en `cache/monsters/` / `tests/fixtures/monsters/`:** `imp.json` (fiend, CR 1), `gargoyle.json` (elemental, CR 2), `sprite.json` (fey, CR 1/4), `couatl.json` (celestial, CR 4). Si faltan, crear mínimos: `imp` (fiend, CR 1), `gargoyle` (elemental, CR 2), `mephit` (elemental, CR 1/2), `quasit` (fiend, CR 1).

---

## PREGUNTAS ABIERTAS (Arcana Domain)

1. **Arcane Abjuration — "turned" vs Turn Undead:** El texto 2014 dice "huir, Dash/Dodge, sin reacciones". El modelo usa Asustado+Incapacitado (termina al daño). **Decisión:** Reutilizar Turn Undead helper parametrizando tipos. Anotar en DUDAS DE REGLA la aproximación.
2. **Destierro — "fuera de su plano de origen":** Se asume SIEMPRE cierto (basta tipo + CR). No modelamos planos. Anotar en DUDAS.
3. **Magic Weapon — arma no mágica:** ¿Cómo detectar "arma no mágica"? En el modelo, `Attack.magical` (bool, línea 37 en `model/attack.py`). Si `True`, no se ofrece. Si el PJ tiene varias armas no mágicas, `pick` una.
4. **Spell Breaker / Dispel Magic — DATO:** Confirmado que motor no registra efectos con nivel. Quedan como dato. Anotar qué falta.
5. **Arcane Mastery — hechizos nivel 6-9:** Elegir 4 que el motor soporte. Candidatos: Chain Lightning (6, save/área), Finger of Death (7, save), Sunburst (8, save/área), Meteor Swarm (9, save/área). Si alguno no soportado, sustituir por otro del mismo nivel.

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Hechizos de dominio sin efecto de combate: Detect Magic, Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest, Planar Binding, Teleportation Circle (filtrados, en TODO.md).
- Spell Breaker y Dispel Magic (requieren registro de efectos de hechizo con nivel).
- Greater Divine Intervention (Wish).
- Lanzadores MEDIO y PACTO.

---

## PLAN OPTIMIZACIÓN — War Domain (O44)

- [x] O44a — Reconocimiento y plan (sin código). Lee la receta del Cleric, docs/clases/cleric.md, docs/clases/life_domain.md, docs/clases/light_domain.md, docs/clases/arcana_domain.md, docs/clases/grave_domain.md, docs/clases/trickery_domain.md, AGENTS.md §6 y docs/clases/hechizos_pj.md. Localiza con MAPA.md/graphify y responde por escrito en la entrada de PASOS: W1–W10. Escribe el checklist en TODO.md.
- [x] O44b — Esqueleto y datos: `WAR_DOMAIN_SPELLS` en `core/classes/cleric.py`, `WarFeatures` + `apply_war` en `subclasses/war.py`, registro en `__init__.py`, fachada, helper de tests para PJ Clérigo-War. Tests de alta, errores, registro, hechizos preparados.
- [x] O44c — War Priest (nivel 1): bonus action attack, usos = mod SAB (mín 1), recarga en `reset()` (descanso largo). Hook para bonus action attack en `on_turn_start` o acción propia.
- [x] O44d — Channel Divinity: Guided Strike (nivel 2): +10 a tirada de ataque tras ver el resultado. Hook `after_attack_roll` (nuevo) o `defensa_ante_ataque` en ataque del Clérigo.
- [x] O44e — Channel Divinity: War God's Blessing (nivel 6): aliado a ≤30 pies (cobertura 1.0) +10 a tirada de ataque o salvación. Hook `grant_attack_modifiers` / `grant_save_modifiers`.
- [x] O44f — Divine Strike (nivel 8): usa hook `after_dealing_hit` de ClericFeatures (ya existe, Blessed Strikes = divine_strike). Sobrescribe para daño radiante/necrótico (pick) si War Domain lo elige.
- [x] O44g — Avatar of Battle (nivel 17): resistencia a contundente/perforante/cortante no mágico + velocidad de vuelo = velocidad de tierra. Hook `grant_damage_resistance` (nuevo) y `grant_speed_modifiers`.
- [x] O44h — Hechizos de dominio con efecto: Shield of Faith, Spiritual Weapon, Crusader's Mantle, Spirit Guardians, Freedom of Movement, Stoneskin. Parseo en `_parse_war_domain_spells` (data/spell_parser.py). Fixtures y tests.
- [x] O44i — Cierre: escenario dorado `subclase_cleric_war_17` (nivel 17; Clérigo War con War Priest, Guided Strike, War God's Blessing, Divine Strike, Avatar of Battle, contra enemigos variados). `docs/clases/war_domain.md` (secciones "Datos sin efecto", "DUDAS DE REGLA", "Decisiones de simulación", "Escenario dorado"); actualiza `ARCHITECTURE.md` (tabla de paquetes y lista de subclases), `AGENTS.md` §6 (9 subclases), `MAPA.md`, `tools/estado.py`, verificación completa y `python -m graphify update .`. Commit: `O44i: cierre de War Domain`.

---

## Respuestas K1-K10 (O34a)

**K1 — Reacciones: patrón existente para una reacción que actúe **antes** de resolver la tirada de ataque (`defensa_ante_ataque`, Deflect Attacks, Shield, Parry...); economía de la reacción por ronda; política de decisión sí/no.**
- **Patrón:** Hook `defensa_ante_ataque` en `HOOK_NAMES` (línea 456 en `traits/base.py`), disparado en `engine/combat/attack.py` línea 90-98 (`_defensa_del_bando`) **antes** de resolver la tirada de ataque, cuando el ataque iba a impactar o es crítico. El hook recibe `target`, `attacker`, `rango`, `total`, `ca`, `ctx`, `rng` y puede devolver `SimpleNamespace(ac_extra, resistencia)`.
- **Economía:** Una reacción por ronda por combatiente (`state.reaction_used` en `CombatState`, línea 46 en `core/combat_state.py`). Se recarga al inicio del turno propio (`begin_turn` en `model/combatant.py` línea 317 pone `reaction_used = False`). `TurnResources` (línea 23 en `model/actions.py`) gestiona la disponibilidad.
- **Política de decisión:** En `CavalierFeatures.defensa_ante_ataque` (línea 310 en `cavalier.py`) usa `pick(rng, ("no", "si"))` → decisión aleatoria uniforme. "no" = no gasta uso ni reacción; "sí" = gasta uso + marca `reaction_used = True`. **Sin nueva probabilidad inventada**: reutiliza este patrón con `pick` uniforme.

**K2 — "ve al atacante" / ceguera / invisibilidad: ¿qué modela el motor?**
- **Ceguera (`Condition.BLINDED`):** En `roll_modifiers.py` línea 290, el atacante cegado tiene desventaja en sus ataques.
- **Invisibilidad (`Condition.INVISIBLE`):** En `roll_modifiers.py` línea 355, el objetivo invisible da ventaja a sus atacantes; además el atacante invisible ataca con ventaja (línea 363). No hay check de "línea de visión" para Warding Flare: se da por cierto que el Clérigo ve al atacante salvo que esté Cegado.
- **Decisión por defecto:** No añadir check de visión; si el Clérigo tiene BLINDED, el hook no se ofrece (guard en `defensa_ante_ataque`).

**K3 — PG temporales: helper y no-acumulación (O32f).**
- **Helper:** `Combatant.temp_hp` (línea 122 en `model/combatant.py`). En `damage.py` líneas 290-297, `_absorber_pv_temporales` usa `temp_hp` antes que HP reales.
- **No-acumulación:** Patrón universal `max(actual, nuevo)` (no suma). Ejemplos: `LongDeathFeatures` (línea 199), `WorldTreeFeatures` (línea 135), `WildMagicFeatures` (línea 139), `BattleMasterRallyAction` (línea 118), `SamuraiFeatures` (línea 141).
- **Reset:** `Combatant.reset()` (línea 302) pone `temp_hp = 0`.
- **Para Improved Warding Flare:** `target.temp_hp = max(int(getattr(target, "temp_hp", 0) or 0), roll_dice("2d6", rng) + wis_mod)`

**K4 — Salvaciones: ¿puede el sitio de la salvación conocer el hechizo y sus tipos de daño?; dónde imponer Desventaja condicionada.**
- **`saving_throw`** (línea 53 en `rules/saves.py`) recibe `kind: str | None = None` → se pasa a `save_modifiers` (línea 87). `kind` identifica el tipo de efecto (ej. `"turn"` para Turn Undead).
- **Hooks en `save_modifiers`** (línea 87 en `roll_modifiers.py`): `modify_save_modifiers` (rasgos del objetivo) y `grant_save_modifiers` (rasgos de otros combatientes) reciben `kind`.
- **Para Corona of Light:** Necesito saber si la salvación viene de un hechizo de Fuego/Radiante. El `kind` actual solo tiene `"turn"`. **Decisión:** Extender `saving_throw` para pasar `spell_damage_types: list[str]` o `spell_index` como parámetro opcional, y propagar a `kind` o nuevo parámetro `spell_info`. Los hechizos de PJ (EK/AT) llaman a `saving_throw` con `kind=spell.index` o similar.
- **Dónde imponer Desventaja:** En `CoronaOfLightTrait.grant_save_modifiers` (nuevo trait en Clérigo Light) → si `spell_damage_types` contiene "fire" o "radiant", `mods.disadvantage_sources.append("Corona of Light")`.

**K5 — Reservas con usos y `reset()`: cómo se hizo la de Canalizar Divinidad (O32e) y los usos "= mod SAB (mín 1)".**
- **Canalizar Divinidad** (línea 95-99 en `features.py`): `channel_divinity_max`/`current` enteros. `reset()` (línea 107-111) pone `channel_divinity_current = channel_divinity_max`. `use_channel_divinity` gasta uno.
- **Usos = mod SAB (mín 1):** Patrón en `CavalierFeatures` (línea 306): `warding_usos` es `ActionUsage` con `max = max(1, wis_mod)`. `reset()` recarga.
- **Para Warding Flare y Corona of Light:** Cada uno con su `ActionUsage` propio, `max = max(1, wis_mod)`, recarga en `reset()`.

**K6 — Hechizos de PJ ya soportados: ¿Burning Hands, Fireball y Flame Strike como daño de área?; ¿Scorching Ray (ataques múltiples de hechizo)?; criterio de objetivos de área de PJ (`rules/area.py`).**
- **Área de daño (Burning Hands, Fireball, Flame Strike):** Usan `AreaSaveAction` (línea 64 en `area.py`). `select_area_targets` (línea 43) elige `k` objetivos hostiles vivos (`valid_targets`). Una sola tirada de daño compartida, luego salvación por objetivo (orden RNG documentado líneas 8-13).
- **Scorching Ray:** No existe aún. Requiere acción multi-ataque de hechizo: 3 rayos (o más con upcast), cada uno tirada de ataque de hechizo, 2d6 Fuego. Objetivo al azar entre enemigos vivos (con reemplazo posible entre rayos). Reutiliza `AttackAction` o crea `SpellMultiAttackAction`.
- **Criterio de objetivos:** `valid_targets` (línea 50 en `area.py`) = hostiles vivos (nunca aliados, ni lanzador, ni muertos). `AreaTargeting` con `min_targets`/`max_targets`.

**K7 — Ventaja contra un objetivo por efecto de hechizo (Guiding Bolt, Help) y negación de Invisible; efecto por objetivo ligado a la concentración.**
- **Guiding Bolt / Marked:** `Condition.MARKED` (línea 40 en `conditions.py`). En `roll_modifiers.py` línea 375-385, `grant_attack_modifiers` de `MARKED` da ventaja al atacante si el objetivo tiene la marca.
- **Help:** No implementado como acción.
- **Invisible:** `Condition.INVISIBLE` (línea 44). En `roll_modifiers.py` línea 355, objetivo invisible da desventaja a atacantes; línea 363, atacante invisible tiene ventaja. `break_on_attack` en `StateEffect` (línea 41 en `effects.py`) quita la condición al atacar.
- **Efecto por objetivo ligado a concentración:** No hay framework genérico. `SpellStateAction` (línea 215 en `actions.py`) aplica condición con `duration_rounds` fija; si el lanzador pierde concentración, la condición en el objetivo **no se quita automáticamente**.
- **Decisión para Faerie Fire:** Trait `_FaerieFireTrait` en objetivos con `on_turn_start`/`on_any_turn_end` que chequea si caster sigue concentrando; si no, quita `MARKED`.

**K8 — Wall of Fire: `on_any_turn_end`, dónde guardar el estado de la zona y la lista de afectados, límite de 10 rondas.**
- **Hook `on_any_turn_end`** (línea 297 en `traits/base.py`, disparado en `encounter.py` línea 139): recibe `actor` (quien termina turno) y `ctx`. Usado por `RuneKnightFeatures` (línea 407) para daño de runa al final de turno enemigo.
- **Estado del muro:** Guardar en trait del caster: `wall_of_fire_targets: set[Combatant]`, `wall_of_fire_damage: str`, `wall_of_fire_rounds_left: int`.
- **Al lanzar:** `wall_of_fire_targets = select_area_targets(actor, ctx, AreaTargeting(min=1, max=3))`; `wall_of_fire_rounds_left = 10`; `wall_of_fire_damage = "5d8"` (+ upcast).
- **En `on_any_turn_end`:** Si `actor in wall_of_fire_targets` y vivo → `aplicar_daño(wall_of_fire_damage)` sin salvación; decrementar `rounds_left`; si 0, limpiar `wall_of_fire_targets`.
- **Límite 10 rondas:** `wall_of_fire_rounds_left` decrece cada `on_any_turn_end` del caster (o contador global).

**K9 — Duraciones de "1 minuto": cómo cuentan rondas otros rasgos (Corona, Wall, Faerie Fire).**
- **1 minuto = 10 rondas** (constante en `BlessAction` línea 389: `duration_rounds = 10`; `AuraOfLifeAction` línea 483: `duration_rounds = 100` para 10 min = 100 rondas → 1 min = 10).
- **Concentración:** `apply_concentration` (línea 85 en `effects.py`) pone `duration_rounds`. Al perder concentración, `chequeo_concentracion_al_danio` limpia la condición.
- **Corona of Light:** 1 min = 10 rondas (`duration_rounds = 10`).
- **Faerie Fire / Wall of Fire:** 1 min = 10 rondas.

**K10 — Qué hechizos de la tabla 6.2 carga y soporta hoy el parser/loader desde la API y si traen valores de 2014 o de 2024.**
- **Parser** (`parse_spell` en `spell_parser.py` línea 670): Usa caché en `cache/classes/` y `cache/spells/`. API por defecto 2014; endpoint 2024 existe (`/api/2024/spells/...`) pero el loader lo intenta.
- **Soportados hoy (con fixture en `tests/fixtures/spells/`):**
  - Cure Wounds (heal), Healing Word (heal, bonus action), Guiding Bolt (attack), Inflict Wounds (save), Bless (state, conc), Burning Hands (save/área), Fireball (save/área), Scorching Ray (falta), Faerie Fire (falta), Fireball (save/área), Flame Strike (falta), Wall of Fire (falta).
- **Fixture existente:** `bless.json`, `burning-hands.json`, `fireball.json`, `faerie-fire.json` (verificar), `scorching-ray.json` (verificar), `flame-strike.json` (verificar), `wall-of-fire.json` (verificar).
- **Valores:** API 2024 tiene `damage_at_slot_level` / `heal_at_slot_level` para upcasting. Fixtures deben reflejar PHB 2024.
- **Para O34f:** Crear fixtures faltantes y parser en `_parse_life_domain_spells` / nuevo `_parse_light_domain_spells`.

---

## PREGUNTAS ABIERTAS

1. **Corona of Light — lectura literal "cualquier lanzador aliado":** ¿incluye al propio Clérigo? PHB dice "enemigos en la Luz Brillante tienen Desventaja en salvaciones contra Radiance of the Dawn y cualquier hechizo que cause daño de Fuego o Radiante" — no dice "aliados", dice "cualquier hechizo". **Decisión por defecto:** sí, incluye al propio Clérigo y a aliados PJ/monstruos. Si rompe dorados EK/AT, restringir y anotar.
2. **Corona of Light — hechizos de ataque (Scorching Ray) vs salvaciones:** La Corona dice "salvaciones". Hechizos de ataque no hacen salvar al objetivo. **Decisión:** Corona NO afecta a Scorching Ray (no hay salvación). Sacred Flame (truco con salvación) SÍ cuenta.
3. **Wall of Fire — "un lado inflige daño" y movimiento:** Simplificación D6: 3 objetivos fijos, daño de fin de turno sin salvación. Si el motor añade posiciones reales, rehacer. Anotar en DUDAS DE REGLA.
4. **Corona of Light + Sacred Flame:** Sacred Flame es truco (nivel 0) con salvación DEX y daño Radiante. Cuenta como "hechizo que cause daño Radiante"? **Decisión por defecto:** SÍ (es hechizo, causa Radiante, tiene salvación). Anotar en DUDAS.
5. **Scorching Ray — upcast +1 rayo/nivel:** Implementar `elements` dinámico en `SpellAction` o acción propia multi-rayo.
5. **Divine Intervention + Corona:** Divine Intervention lanza hechizo sin espacio. Si Clérigo usa Divine Intervention para Fireball, ¿Corona da Desventaja? **Decisión:** SÍ, Divine Intervention lanza un hechizo de Clérigo de Fuego/Radiante. Anotar.

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Hechizos de dominio sin efecto de combate: See Invisibility, Daylight, Arcane Eye, Scrying (filtrados, en TODO.md).
- Wall of Fire con posiciones reales (anotado en DUDAS DE REGLA).
- Revivify (Life Domain), See Invisibility, etc.
- Dominios Trickery y War.
- Greater Divine Intervention (Wish).
- Lanzadores MEDIO y PACTO.

---

## Respuestas C1-C10 (O32a)

**C1 — Tabla de espacios (`spell_slots_for`):**
- Archivo: `dnd_sim/core/spellcasting.py` líneas 18-55, 58-79.
- Soporta tres progresiones: `"full"` (FULL_SLOTS), `"half"` (HALF_SLOTS), `"third"` (THIRD_SLOTS). El Clérigo usa `"full"`.
- `SpellcastingDef` (líneas 82-123) guarda `progresion`, `caracteristica`, `lista_clase`, `trucos_conocidos`, `preparados`, `escuelas`, `min_level`.
- `spell_slots_for("full", nivel)` devuelve tupla sin ceros finales (p. ej. nivel 1 → `(2,)`, nivel 3 → `(4, 2)`).
- **Conclusión:** COMPLETO ya existe y está listo para el Clérigo.

**C2 — Gasto/recarga de espacios y política de nivel gastado:**
- `SpellSlots` (líneas 126-178): `maximos` + `actuales` (lista mutable). Métodos: `can_cast(nivel)`, `niveles_disponibles(desde)`, `spend(nivel)`, `reset()`.
- Gasto único en `PJSpellAction.execute()` (líneas 115-127 en `caster.py`): `pick` sobre `niveles_disponibles(nivel_hechizo)`, luego `slots.spend(slot)`. El nivel de espacio gastado (`slot`) se pasa a `construir(slot)` → `spell_action(spell, sc, slot_level=slot)`.
- `spell_action` (líneas 301-359 en `casting.py`) usa `slot` para upcasting (reescala daño/curación con `damage_table`/`heal_table`).
- Recarga: `SpellSlots.reset()` restaura `actuales = list(maximos)`. Lo llama `Combatant.reset()` → un combate = un día descansado.
- **Política de nivel gastado:** `pick` uniforme sobre `niveles_disponibles(nivel_hechizo)` (sobrecarga uniforme, mínimo posible si solo uno).
- **Conclusión:** Gasto en un punto (`PJSpellAction.execute`), recarga en `reset()`, nivel de espacio en resultado (se pasa a `spell_action`). Listo para Clérigo.

**C3 — Acción de curación de hechizo y helper de curar; qué pasa a 0 PG:**
- `HealAction` en `rules/spells/actions.py` líneas 147-203: solo contra aliado herido (`_aliados_heridos` filtra `hp < max_hp`). `effect: HealEffect` (líneas 15-25 en `effects.py`) con `amount(rng)` → `roll_dice(self.heal, rng)`.
- En `execute`: `objetivo.hp = min(max_hp, antes + cantidad)`. **No revive a 0 PG** (solo cura si `hp > 0` porque `alive` implica `hp > 0`).
- Mercy Monk usa `HandOfHealingAction` (hereda de `CombatAction`, similar a `HealAction`) y Zealot usa `WarriorHealAction`.
- PG temporales: `_absorber_pv_temporales` en `inflict_damage` (`damage.py`) usa `max(actual, nuevo)`.
- **Conclusión:** `HealAction` + `HealEffect` ya existen. Para "curar a 0 PG" (R9) habría que añadir lógica: si `objetivo.hp <= 0`, `hp = cantidad`, quitar inconsciente, reiniciar salvaciones de muerte. Mercy/Zealot no lo hacen; es **nuevo** para Clérigo (Cure Wounds/Healing Word pueden revivir).

**C4 — Concentración y regla de acción adicional (R5):**
- Concentración: `apply_concentration` en `effects.py` líneas 54-74. `SpellAction.execute` (línea 337-338) la llama si `spell.concentration`. `chequeo_concentracion_al_danio` (líneas 77-114) hace salvación CON CD `max(10, daño//2)` al recibir daño.
- **Regla R5 (acción adicional):** NO modelada en el motor. `PJSpellAction` tiene `es_accion_magia: bool = True` y `ActionSurge` la excluye (línea 77-78 en `caster.py`), pero no hay comprobación de "si lanzaste hechizo con acción adicional, no puedes lanzar otro salvo truco de 1 acción".
- **Conclusión:** Concentración YA funciona (Bless, Shield of Faith, Spirit Guardians la usan). R5 **falta**; si se añade de forma general y rompe dorados EK/AT, restringir al Clérigo con bandera y anotar.

**C5 — `ClassDef`/`SubclassDef` y lanzador de clase:**
- `ClassDef` (líneas 42-50 en `base.py`) tiene `spellcasting: SpellcastingDef | None = None` (nivel de clase).
- `SubclassDef` (líneas 29-39) tiene `spellcasting: SpellcastingDef | None = None` (nivel de subclase).
- EK registra `spellcasting=ELDRITCH_KNIGHT_SPELLS` en `SubclassDef` (línea 50 en `eldritch_knight.py`).
- AT registra `spellcasting=ARCANE_TRICKSTER_SPELLS` en `SubclassDef` (línea 56 en `arcane_trickster.py`).
- `apply_class` (líneas 81-132) llama `clase.apply()` y luego `sub.apply()`; el lanzador se construye en cada `apply_*` vía `aplicar_lanzamiento`.
- **Conclusión:** El lanzador de **clase** (nivel 1) se declara en `ClassDef.spellcasting`. EK/AT son de subclase. Para Clérigo: añadir `spellcasting=CLERIC_SPELLS` en `ClassDef` y llamar `aplicar_lanzamiento` en `apply_cleric`.

**C6 — Carga de lista de clase y plantilla EK en `build_party`:**
- `main.py` líneas 287-293: si `template.get("spell_list")`, carga `load_class_spell_list(template["spell_list"], nivel_lanzador=template["level"])` y pasa `extra["lista"]` a `apply_class`.
- EK plantilla (línea 91): `"spell_list": "wizard"`.
- API: usa `dnd5eapi.co` (2014 por defecto; 2024 si existe endpoint). Cache en `cache/classes/<index>.json`.
- **Conclusión:** Para Clérigo: plantilla con `"spell_list": "cleric"` y `class_name="cleric"`. La API 2024 usa `/api/2024/classes/cleric/spells` (verificar en fixture/cache).

**C7 — `Monster.type`, fixture de zombi, helper `_en_60_pies`:**
- `Monster` NO tiene campo `type` (tipo de criatura: undead, humanoid...). La API lo trae en `"type": "undead"` (zombie.json línea 93) pero `loader.py` no lo parsea.
- Zombi: fixture `cache/monsters/zombie.json` + test `test_undead_fortitude.py` usa `UndeadFortitude` trait (parseado de `special_abilities`).
- `_en_60_pies` en `zealot.py` línea 109: usa `_cobertura(rng, ZEALOT_COVERAGE_PROBABILITY)` (1.0 = sin RNG).
- **Conclusión:** Para Turn Undead: añadir `creature_type: str` a `Monster` (parsear `data.get("type")` en `load_monster`), y helper `_es_no_muerto(criatura)` que mire `creature_type == "undead"`. Reutilizar `_en_60_pies` (probabilidad 1.0 = todos).

**C8 — PG temporales y no-acumulación:**
- `inflict_damage` en `damage.py` llama `_absorber_pv_temporales(target, daño_final, dt, source, ctx, rng)` → usa `max(actual, nuevo)` (no se acumulan, queda el mayor).
- `HealAction` cura PV reales (`hp = min(max_hp, hp + cantidad)`).
- **Conclusión:** Helper existe. Para Improved Blessed Strikes (PG temporales = 2×mod SAB): usar misma lógica `max(actual, nuevo)`.

**C9 — Hooks disponibles (`tools/puntos.py`):**
- Hooks registrados en `HOOK_NAMES` (42 hooks). Relevantes:
  - `after_dealing_hit` (Sneak Attack, Divine Strike patrón): disparado tras impacto con arma.
  - `after_attack_roll` (Eldritch Strike): disparado tras tirada, acierte o falle.
  - `on_turn_start` / `on_any_turn_start`: inicio de turno.
  - `reset`: inicio de combate.
- **Falta:** hook "tras lanzar hechizo con espacio" (para Disciple of Life, Blessed Healer). No existe en `HOOK_NAMES`.
- **Conclusión:** Añadir **un** hook genérico `after_spell_cast` (o similar) en `HOOK_NAMES` y dispararlo en `PJSpellAction.execute` tras `interno.execute(context)`, pasando `slot_level` gastado. Proveedor vacío de "siempre preparados": campo en `SpellcastingDef` o en `ClassDef` (lista de índices).

**C10 — Reset de Monk y límite "una vez por turno":**
- `MonkFeatures.reset()` (líneas 139-147): recarga `focus_points_current = focus_points_max`, limpia flags `flurry_used_this_turn`, `patient_defense_active`, `deflect_used_this_round`, `stunning_strike_used_this_turn`, `superior_defense_active`, `superior_defense_rounds_left`.
- "Una vez por turno": flags booleanos (`stunning_strike_used_this_turn`) reiniciados en `on_turn_start` (línea 319).
- `SpellSlots.reset()` (línea 176-178): `self.actuales = list(self.maximos)`.
- **Conclusión:** Patrón claro: recurso con `max`/`current`, `reset()` lo llena, flags por turno en `on_turn_start`. Clérigo: `channel_divinity_max`/`current`, `divine_intervention_used`, `divine_strike_used_this_turn`, `blessed_strike_used_this_turn` (Potent Spellcasting no gasta recurso).

---

## Respuestas L1-L10 (O33a)

**L1 — Hook "tras lanzar hechizo" (`after_spell_cast`):**
- **Existe:** Sí, en `HOOK_NAMES` (línea 450 en `traits/base.py`) y disparado en `PJSpellAction.execute` (líneas 162-166 en `caster.py`).
- **Parámetros que recibe:** `actor` (lanzador), `spell` (objeto Spell), `slot_level` (int, nivel de espacio gastado), `ctx` (CombatContext).
- **Qué falta:** Nada para Disciple of Life / Blessed Healer. El hook ya pasa el nivel de espacio y el hechizo. Para saber qué PG se restauraron, el hechizo ya se ejecutó antes del hook; se puede consultar `ctx.log` o guardar estado en el rasgo. **Decisión:** en `after_spell_cast` del rasgo, volver a curar el extra (el hechizo ya curó; el hook añade PG adicionales). Para Blessed Healer, autocurar al lanzador.

**L2 — Proveedor de "siempre preparados" (domain spells):**
- **Firma:** No hay helper genérico. EK/AT añaden sus hechizos en `apply_*` accediendo a `caster.preparados` (lista) y creando `PJSpellAction` para cada uno.
- **Cómo registra una subclase:** En `apply_life`, buscar `caster = pj.spellcasting_pc`, iterar `LIFE_DOMAIN_SPELLS` según nivel, buscar en `lista_clase` por `index`, añadir a `caster.preparados` si no está y crear acción.
- **Hechizos no soportados:** `hechizo_soportado(spell)` filtra (devuelve `False` para reacciones, acciones bonus sin soporte, utilidad, rituales). Revivify queda en la tabla pero no se añade a preparados porque `hechizo_soportado` = False.

**L3 — Acción de curación de hechizo:**
- **Single-target:** `HealAction` (línea 147 en `actions.py`) → un objetivo (`pick` entre aliados heridos). Una tirada de curación por lanzamiento.
- **Multi-target (área):** No existe acción de curación en área nativa. `Mass Healing Word` / `Mass Cure Wounds` necesitan acción propia que elija hasta 6 aliados, una tirada compartida (D4).
- **Escalado por espacio:** `spell_action` (líneas 335-337 en `casting.py`) usa `heal_table` y `dado_por_nivel` con `sc.heal_modifier` (mod SAB). **Listo para upcasting.**

**L4 — Concentración en lanzadores de PJ:**
- **Existe:** `apply_concentration` (líneas 54-74 en `effects.py`), `SpellAction.execute` la llama si `spell.concentration`. `chequeo_concentracion_al_danio` (líneas 77-114) hace salvación CON CD `max(10, daño//2)`. Al morir/Incapacitado, `Combatant.die()` y `reset()` limpian la condición.
- **Reemplazo:** `apply_concentration` remueve Concentración anterior antes de aplicar la nueva (líneas 65-69).
- **Efectos en objetivos:** No hay framework genérico para "efecto por objetivo que expira con concentración". `SpellStateAction` aplica condición con `duration_rounds` fija; si el lanzador pierde concentración, la condición en el objetivo **no se quita automáticamente**.
- **Qué falta para Bless/Aura of Life:** Un mecanismo para que al perder concentración, se remueva la condición de los beneficiarios. **Decisión:** en `grant_attack_modifiers`/`grant_save_modifiers`, comprobar si el lanzador sigue teniendo `Condition.CONCENTRATION`; si no, no dar el bono. La condición `BLESSED` en los objetivos puede quedarse (inofensiva) o limpiarse en `reset()`.

**L5 — Bonificadores a tiradas (+1d4 a ataques y salvaciones):**
- **Módulo:** `rules/roll_modifiers.py` → `attack_modifiers` (devuelve `AttackModifiers`) y `save_modifiers` (devuelve `SaveModifiers`).
- **Estructura actual:** `AttackModifiers` tiene `advantage_sources`, `disadvantage_sources`, `bonus` (plano), `auto_crit_on_hit`. `SaveModifiers` tiene `advantage_sources`, `disadvantage_sources`, `minimum_total`, `auto_fail`. **No hay campo para "dado extra" (1d4).**
- **Hooks:** `grant_attack_modifiers` (rasgos de otros) y `grant_save_modifiers` (rasgos de otros) reciben el objeto `mods` y pueden añadir fuentes de ventaja/desventaja/bonus plano.
- **Qué falta:** Añadir `dice_bonus: str = ""` a `AttackModifiers` y `SaveModifiers`. En `attack_roll` (engine/combat/attack.py) y `saving_throw` (rules/saves.py), si `mods.dice_bonus`, tirar `roll_dice(mods.dice_bonus, rng)` y sumar al total. El rasgo de Bless implementa `grant_attack_modifiers` y `grant_save_modifiers` poniendo `mods.dice_bonus = "1d4"`.

**L6 — PG máximos y `reset()` / patrón "caer a 1 PG":**
- **`hp_max` mutable:** Sí, `Combatant.max_hp` es `int` mutable. `Aid` sube `max_hp` y `hp` actuales; al hacer `reset()`, `Combatant.reset()` (línea 295) pone `self.hp = self.max_hp` → **pierde el bonus de Aid** (correcto: Aid dura 8 horas = un día = un combate en el sim). Para que Aid dure el combate, no tocar `max_hp` en `reset()` (solo `hp`). **Decisión:** en `reset()`, guardar `max_hp_base`, restaurar `max_hp = max_hp_base` y `hp = min(hp, max_hp)`.
- **Patrón "caer a 1 PG":** `UndeadFortitude` (zombi, línea 147 en `zealot.py`): en `on_reduced_to_zero_hp`, si salva, `return 1`. `Relentless Rage` (Bárbaro, línea 165 en `features.py`): similar. `Death Ward`: al bajar a 0 PG por daño, queda a 1 PG y hechizo termina. **Reutilizar:** trait con `on_reduced_to_zero_hp` que devuelve `1` si tiene ward activa.

**L7 — Condiciones y helper para quitar una:**
- **Existentes en `Condition` Enum:** BLINDED, CHARMED, CONCENTRATION, ENLARGED, FRIGHTENED, GUIDED, MARKED, INCAPACITATED, INVISIBLE, PARALYZED, PETRIFIED, POISONED, PRONE, GRAPPLED, RESTRAINED, STUNNED, UNCONSCIOUS, HUNTERS_MARK, DIVINE_FAVOR.
- **Excluidas (no modeladas):** DEAFENED (sentidos), EXHAUSTED (depende de edición).
- **Helper para quitar:** `remove_condition(objetivo, Condition.XXX, ctx)` en `conditions.py` (línea 400+). `Lesser/Greater Restoration`: iterar condiciones eliminables del objetivo, `pick` una, `remove_condition`.

**L8 — Resistencias temporales a tipo de daño y hook inicio de turno para aliados a 0 PG:**
- **Resistencias temporales:** `Combatant.resistances` es `set[DamageType]`. Se puede añadir/quitar dinámicamente (ej. `Rage of the Gods` en Zealot línea 271). Para Aura of Life: al aplicar aura, añadir `DamageType.NECROTIC` a `resistances` de aliados; al perder concentración, quitar.
- **Hook inicio de turno:** `on_turn_start(actor, ctx)` en `Trait` (línea 300+ en `traits/base.py`). El motor lo llama al inicio de cada turno (ver `engine/combat/encounter.py`). Para Aura of Life: en `on_turn_start` del rasgo, iterar aliados vivos a 0 PG, curar 1 PG (antes de salvaciones de muerte? Ver orden real en `begin_turn`).
- **Orden del turno:** En `engine/combat/encounter.py`, `begin_turn` llama `on_turn_start` **antes** de procesar salvaciones de muerte (ver `Combatant.begin_turn` en `model/combatant.py`). **Correcto:** aura cura 1 PG antes de la salvación de muerte.

**L9 — Hechizos de la tabla 6.3 que carga y soporta el parser/loader:**
- **Cure Wounds:** Ya en fixtures (`cure-wounds.json`), `kind="heal"`, `heal="2d8 + MOD"`, `heal_table` con upcast. **Soportado.**
- **Aid:** No en fixtures. Parser lo cargaría como `kind=""` (utilidad) porque sube PG máximos, no cura. **No soportado** → necesita fixture/action propia.
- **Lesser Restoration:** No en fixtures. Quita condiciones → necesita `kind="condition"` o action propia con `remove_condition`.
- **Bless:** No en fixtures. Concentración, +1d4 a ataques/salvaciones → necesita fixture + `dice_bonus` en modifiers (L5).
- **Mass Healing Word:** No en fixtures. Acción bonus, curación en área (hasta 6) → necesita action propia multi-target.
- **Aura of Life:** No en fixtures. Concentración, resistencia Necrótica + 1 PG inicio de turno a 0 PG → necesita trait + aura logic.
- **Death Ward:** No en fixtures. 8 horas, caer a 1 PG → necesita trait con `on_reduced_to_zero_hp`.
- **Greater Restoration:** No en fixtures. Quita agotamiento/condiciones → similar a Lesser Restoration pero más opciones.
- **Mass Cure Wounds:** No en fixtures. Curación en área (hasta 6) → similar a Mass Healing Word.
- **Revivify:** Fuera de alcance (D11).
- **Conclusión:** Solo Cure Wounds existe. Los demás necesitan fixtures y soporte en `rules/spells` (acciones, efectos, traits).

**L10 — Aliados y alcance (`_es_aliado`, `_en_60_pies`):**
- **Aliados:** `_es_aliado_vivo(owner, c)` en `rules/classes/common.py` (línea 20): `not owner.is_hostile_to(c) and c.alive`. `is_hostile_to` compara `combatant_type` (PJ vs monstruo).
- **Alcance sin posiciones:** `_cobertura(rng, prob)` en `rules/classes/common.py` (línea 12). `_en_60_pies` en `zealot.py` (línea 109) usa `_cobertura(rng, ZEALOT_COVERAGE_PROBABILITY=1.0)`. **Convención:** "a ≤30 pies" = cobertura 1.0 (todos los aliados válidos sin RNG).
- **Reutilizar:** `_es_aliado_vivo` y `_cobertura(rng, 1.0)` (sin RNG). Para "hasta 6 aliados", si hay más de 6, `sample` (pick sin reemplazo); si ≤6, todos sin RNG (D4).

---

## PREGUNTAS ABIERTAS

1. **R5 (regla acción adicional):** Implementar globalmente en `PJSpellAction.can_use` (bloquear si ya lanzó hechizo de acción no-truco y quiere lanzar de acción adicional, y viceversa). Verificar que no rompe dorados EK/AT.
2. **Curar a 0 PG (R9):** Genérico en `HealAction.execute`: si `antes <= 0`, `hp = cantidad`, `remove_condition(UNCONSCIOUS)`, reiniciar `death_save_successes/failures = 0`.
3. **`dice_bonus` en `AttackModifiers`/`SaveModifiers`:** Añadir campo `dice_bonus: str = ""` y usarlo en `attack_roll` y `saving_throw`. Capa `rules` (roll_modifiers, saves) y `engine` (attack) afectadas.
4. **Concentración y fin de efectos en objetivos:** No hay hook automático. Estrategia: en `grant_*_modifiers`, comprobar `owner.conditions.has(Condition.CONCENTRATION)`; si no, no dar bono. La condición `BLESSED` en objetivos se queda (inofensiva) o se limpia en `reset()`.
5. **Aid y `max_hp` en `reset()`:** `Combatant.reset()` pone `hp = max_hp` (línea 295). Si Aid subió `max_hp`, el reset lo conserva. **Decisión:** en `reset()`, guardar `max_hp_base` al crear PJ, restaurar `max_hp = max_hp_base` y `hp = min(hp, max_hp)`.
6. **Orden de curación aura vs salvación muerte:** `begin_turn` llama `on_turn_start` antes de `death_save`. Correcto.

---

## PLAN OPTIMIZACIÓN — Trickery Domain (O42)

- [x] O42a — Reconocimiento y plan (sin código). Lee la receta del Cleric, docs/clases/cleric.md, docs/clases/life_domain.md, docs/clases/light_domain.md, docs/clases/arcana_domain.md, docs/clases/grave_domain.md, AGENTS.md §6 y docs/clases/hechizos_pj.md. Localiza con MAPA.md/graphify y responde por escrito en la entrada de PASOS: T1–T10. Escribe el checklist en TODO.md.
- [x] O42b — Esqueleto y datos: `TRICKERY_DOMAIN_SPELLS` en `core/classes/cleric.py`, `TrickeryFeatures` + `apply_trickery` en `subclasses/trickery.py`, registro en `__init__.py`, fachada, helper de tests para PJ Clérigo-Trickery. Tests de alta, errores, registro, hechizos preparados.
- [x] O42c — Blessing of the Trickster (nivel 1): dato sin efecto (ventaja en Stealth fuera de combate) → congelar con test `*_son_dato_sin_efecto`.
- [x] O42d — Invoke Duplicity (nivel 2, Channel Divinity): acción Mágica, crea duplicado ilusorio (10 rondas o hasta dismiss). El duplicado puede ser objetivo de hechizos del Clérigo (lanzar desde su posición). Sin posiciones: el duplicado concede Ventaja en ataques de hechizo del Clérigo contra enemigos a ≤30 pies (cobertura 1.0) e ignora cobertura. Estado en `TrickeryFeatures` con `invoke_duplicity_active`, `invoke_duplicity_rounds_left`. Tests: legalidad (sin usos CD o duplicado activo no se ofrece), duración 10 rondas, Ventaja en ataques de hechizo, no se rompe al atacar/cast.
- [x] O42e — Cloak of Shadows (nivel 6, Channel Divinity): acción Mágica, Invisible (condición) hasta final de próximo turno del Clérigo o hasta atacar/lanzar/dañar (`break_on_attack=True` + `break_on_cast=True` + `break_on_damage=True`). Tests: se ofrece en nivel 6+, gasta uso CD, da Invisible, se rompe al atacar/lanzar conjuro/dañar, dura hasta final de próximo turno del Clérigo (2 turnos: el actual y el siguiente).
- [x] O42f — Divine Strike (nivel 8): sobrescribe `can_divine_strike`/`apply_divine_strike` para daño psíquico (pick entre radiante/psíquico en PHB 2024). Tests: nivel 8+ con `blessed_strikes="divine_strike"`, una vez por turno, daño psíquico/radiante (pick), crítico duplica dados.
- [x] O42g — Improved Duplicity (nivel 17): hasta 4 duplicados (en vez de 1). Bonus action para moverlos. En simulación: al activar Invoke Duplicity, `invoke_duplicity_count = 4`. Cada duplicado adicional da +1 a la Ventaja de ataques de hechizo (máx +4). Tests: nivel 17+, 4 duplicados, Ventaja acumulativa en ataques de hechizo.
- [x] O42h — Hechizos de dominio con efecto: mirror image (75% miss) y blink (50% miss + etéreo) → fixtures y soporte mínimo. Tests por hechizo.
- [x] O42i — Cierre: escenario dorado `subclase_cleric_trickery_17` (nivel 17; Clérigo Trickery con Invoke Duplicity 4 duplicados + Cloak of Shadows + mirror image/blink, contra gladiador + ogro + gargoyle). `docs/clases/trickery_domain.md` (secciones "Datos sin efecto", "DUDAS DE REGLA", "Decisiones de simulación", "Escenario dorado"); actualiza `ARCHITECTURE.md` (tabla de paquetes y lista de subclases), `AGENTS.md` §6 (8 subclases), `MAPA.md`, `tools/estado.py`, verificación completa y `python -m graphify update .`. Commit: `O42i: cierre de Trickery Domain`.

---

## Respuestas T1-T10 (O42a)

**T1 — Invoke Duplicity: helper existente para duplicado/ilusión, cómo modelar "lanzar desde posición del duplicado" sin posiciones.**
- **Helper:** No hay helper genérico de "duplicado ilusorio" en el motor. `Mirror Image` (hechizo) no existe aún. `Cloak of Shadows` (Monje Shadow) usa `Condition.INVISIBLE` con `break_on_attack=False`.
- **Decisión:** En `TrickeryFeatures`, estado `invoke_duplicity_active: bool`, `invoke_duplicity_rounds_left: int`, `invoke_duplicity_count: int` (1 base, 4 en nivel 17+). Sin posiciones: el duplicado concede Ventaja en ataques de hechizo del Clérigo contra enemigos (cobertura 1.0) e ignora cobertura. No permite "lanzar desde su posición" (requiere posiciones). Hook sugerido: `grant_attack_modifiers` en el Clérigo que añade `advantage_sources.append("Invoke Duplicity")` si `invoke_duplicity_active`.

**T2 — Cloak of Shadows: Condition.INVISIBLE con múltiples condiciones de rotura (attack, cast, damage), duración hasta final próximo turno del Clérigo.**
- **Condition.INVISIBLE:** En `conditions.py` línea 44. En `roll_modifiers.py` línea 355: objetivo invisible da Desventaja a atacantes; línea 363: atacante invisible tiene Ventaja. `break_on_attack` en `StateEffect` (línea 41 en `effects.py`) quita la condición al atacar.
- **Decisión:** Usar `apply_condition` con `Condition.INVISIBLE`, `duration_rounds=2` (turno actual + próximo turno), `break_on_attack=True`, `break_on_cast=True`, `break_on_damage=True`. En `on_any_turn_end` del rasgo, decrementar `cloak_rounds_left` y si llega a 0, remover condición. El hook `break_on_cast` no existe hoy → extender `StateEffect` o manejar en `after_spell_cast` del rasgo base.

**T3 — Mirror Image: probabilidad fija 75% (3/4) de que ataque falle contra duplicado; no afecta salvaciones.**
- **Decisión:** En `TrickeryFeatures`, hook `defensa_ante_ataque`: si `mirror_image_active`, `pick(rng, ("hit", "miss", "miss", "miss"))` → si "miss", devuelve `SimpleNamespace(resistencia=True, ac_extra=0)` y log "Mirror Image: ataque absorbido por duplicado". No afecta salvaciones (solo ataques). Duración: concentración, 1 minuto = 10 rondas.

**T4 — Blink: 50% miss chance en ataques contra Clérigo mientras concentra; al final de cada turno, 50% "desaparece" (inmune a todo).**
- **Decisión:** En `TrickeryFeatures`, hook `defensa_ante_ataque`: si `blink_active`, `pick(rng, ("hit", "miss"))` → 50% miss. Además, en `on_any_turn_end`: `pick(rng, ("stay", "ethereal"))` → si "ethereal", `blink_ethereal = True` (inmune a daño, no puede ser objetivo, no actúa). Al inicio del turno del Clérigo (`on_turn_start`), `blink_ethereal = False`. Duración: concentración, 1 minuto = 10 rondas.

**T5 — Divine Strike psíquico/radiante: sobrescribe `apply_divine_strike` para `pick(radiant, psychic)` en vez de `pick(radiant, necrotic)`.**
- **Base:** `ClericFeatures.apply_divine_strike` (línea 168-190 en `features.py`) hace `pick(rng, (("necrotic", "necrótico"), ("radiant", "radiante")))`.
- **Decisión:** En `TrickeryFeatures`, sobrescribir `apply_divine_strike` para `pick(rng, (("radiant", "radiante"), ("psychic", "psíquico")))`. Mantener resto igual (crítico duplica dados, Improved Blessed Strikes nivel 14).

**T6 — Improved Duplicity (nivel 17): 4 duplicados → Ventaja acumulativa en ataques de hechizo (hasta +4 fuentes de Ventaja).**
- **Decisión:** En `invoke_duplicity_count = 4` (nivel 17+). En `grant_attack_modifiers` del rasgo: si `invoke_duplicity_active`, añadir `invoke_duplicity_count` fuentes de Ventaja (`advantage_sources.extend(["Invoke Duplicity"] * invoke_duplicity_count)`). El motor ya maneja múltiples fuentes de Ventaja (una basta, pero log muestra todas).

**T7 — Domain spells filtrados: charm person, disguise self, pass without trace, dispel magic, dimension door, polymorph, dominate person, modify memory → utilidad/sin posiciones/no soportados.**
- **Decisión:** En `TRICKERY_DOMAIN_SPELLS` en `core/classes/cleric.py` incluir todos para paridad con tabla PHB, pero en `_añadir_hechizos_dominio` filtrar con `hechizo_soportado(spell)` (devuelve False para estos). Solo `mirror-image` y `blink` tendrán fixture y soporte en `spell_parser.py` (`_parse_trickery_domain_spells`).

**T8 — Channel Divinity options: Invoke Duplicity (nivel 2) y Cloak of Shadows (nivel 6) se añaden a `ChannelDivinityAction._opciones_elegibles` igual que Preserve Life, Radiance of the Dawn, etc.**
- **Helper:** `_tiene_trickery_domain` en `actions.py` (patrón `_tiene_life_domain`, `_tiene_light_domain`). `TrickeryFeatures.can_invoke_duplicity(ctx, rng)` y `can_cloak_of_shadows(ctx, rng)`.
- **Decisión:** Añadir `_tiene_trickery_domain` y `_invoke_duplicity` / `_cloak_of_shadows` en `actions.py`. `Invoke Duplicity` gasta 1 uso CD, activa `invoke_duplicity_active` por 10 rondas. `Cloak of Shadows` gasta 1 uso CD, aplica `Condition.INVISIBLE` con breaks.

**T9 — Fixtures de hechizos: mirror-image.json, blink.json en `tests/fixtures/spells/`. Parser en `data/spell_parser.py` (`_parse_trickery_domain_spells`).**
- **Mirror Image:** `kind="state"`, concentración, `duration_rounds=10`, efecto: 75% miss chance en ataques (hook defensa_ante_ataque).
- **Blink:** `kind="state"`, concentración, `duration_rounds=10`, efecto: 50% miss chance ataques + 50% etéreo fin de turno (inmune).

**T10 — Escenario dorado `subclase_cleric_trickery_17`: Clérigo Trickery 17 (Invoke Duplicity 4 duplicados, Cloak of Shadows, Mirror Image, Blink) + campeón aliado vs gladiador + ogro + enemigo con ataques de área (para probar miss chances). Semilla propia, patrón O30f/O31f/O34h/O38h/O40i.**

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Hechizos de dominio sin efecto de combate: Detect Magic, Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest, Planar Binding, Teleportation Circle (filtrados, en TODO.md).
- Spell Breaker y Dispel Magic (requieren registro de efectos de hechizo con nivel).
- Greater Divine Intervention (Wish).
- Lanzadores MEDIO y PACTO.

---

## PLAN OPTIMIZACIÓN — Refactor EK-AT (O43)

Objetivo: unificar código de terceros lanzadores (Eldritch Knight, Arcane Trickster) y preparar base para Paladín, Ranger, Artificier.

### O43a — Reconocimiento y plan (sin código) ✓
- Leer `third_caster.py`, `eldritch_knight.py`, `arcane_trickster.py`, `fighter/features.py`, `rogue/features.py`, `rules/spells/preparation.py`, `rules/saves.py`, `engine/combat/attack.py`
- Responder K1-K10 en PASOS-ANTERIORES.txt; escribir checklist en TODO.md

### O43b — Base genérica `ThirdCasterFeatures` (trait mixin) ✓
- Extraer lógica común: `reset()`, `spellcasting` property, `level` check, `owner`, `rng_creacion`
- Mover `make_third_caster_def` a `core/classes/third_caster.py` (ya está)
- Añadir `third_caster_prepared_by_class(class_name: str)` y `third_caster_cantrips_by_class(class_name: str)` que devuelvan la tabla correcta (EK vs AT vs Paladin vs Ranger)
- `SpellcastingDef` con `progresion="third"` + factory que acepte tabla custom
- `ThirdCasterFeatures` como mixin (no hereda Trait para evitar core->rules)
- Tablas half-caster para Paladin/Ranger
- Factory `make_partial_caster_def` con `caster_class`

### O43c — Hooks estándar para terceros lanzadores ✓
1. **War Magic / Improved War Magic (EK 7/18)**: `sustituir_ataque_por_hechizo` → renombrar a hook estándar `war_magic_options(attacker, ctx, rng) -> list[tuple[str, action, coste]]`
2. **Eldritch Strike (EK 10)**: `after_attack_roll` + `modificar_salvacion` → unificar en `eldritch_strike_mark(target, ctx, rng)` y `eldritch_strike_save(target, ctx, rng)` (hooks estándar)
3. **Magical Ambush (AT 9)**: `modificar_salvacion` → hook `magical_ambush_save(target, ctx, rng)` en `saving_throw`
4. **Versatile Trickster (AT 13)**: `trip_objetivos_adicionales` → hook `versatile_trickster_extra_target(primary, ctx, rng) -> list[target]`
5. **Spell Thief (AT 17)**: `spell_thief_intercept` → hook `spell_thief_intercept(source, effect, ctx, rng) -> bool` en `saving_throw` / `apply_condition`

### O43d — Concentración en PJ (pre-requisito)
- Completar `apply_concentration` / `chequeo_concentracion_al_danio` en PJ (ya existe en `rules/effects.py`)
- Añadir `ConcentrationTrait` mixin que los terceros lanzadores hereden
- Hook `on_lose_concentration` para limpiar efectos en objetivos (Bless, Mirror Image, etc.)

### O43e — Refactor EK
- `EldritchKnightFeatures` hereda `ThirdCasterFeatures` + `ConcentrationTrait`
- `apply_eldritch_knight` usa `make_third_caster_def` + `ThirdCasterFeatures.__init__`
- War Magic → `war_magic_options` hook
- Eldritch Strike → `after_attack_roll` (marca) + `eldritch_strike_save` hook
- War Bond / Arcane Charge → datos sin efecto (tests congelados)

### O43f — Refactor AT
- `ArcaneTricksterFeatures` hereda `ThirdCasterFeatures` + `ConcentrationTrait`
- `apply_arcane_trickster` usa `make_third_caster_def` + `ThirdCasterFeatures.__init__`
- Mage Hand Legerdemain → dato sin efecto
- Magical Ambush → `magical_ambush_save` hook
- Versatile Trickster → `versatile_trickster_extra_target` hook
- Spell Thief → `spell_thief_intercept` hook (en `saving_throw` y `apply_condition`)

### O43g — Paladín / Ranger (esqueletos)
- `core/classes/third_caster.py`: añadir tablas `PALADIN_THIRD_CASTER_PREPARED`, `PALADIN_THIRD_CASTER_CANTRIPS`, `RANGER_THIRD_CASTER_PREPARED`, `RANGER_THIRD_CASTER_CANTRIPS`
- `ThirdCasterFeatures` base lista para heredar
- Subclases: `apply_paladin`, `apply_ranger` (solo clase base, sin oath/archetype aún)

### O43h — Cierre y verificación
- Tests de EK y AT pasan (mismo RNG)
- Tests nuevos: Paladín/Ranger base (creación PJ, espacios, preparación)
- `tools/dorado.py`: añadir escenarios `subclase_fighter_eldritch_knight_17`, `subclase_rogue_arcane_trickster_17`
- `docs/clases/eldritch_knight.md`, `docs/clases/arcane_trickster.md` actualizados
- `ARCHITECTURE.md`, `AGENTS.md`, `MAPA.md`, `tools/estado.py`, `graphify update .`
- Commit: `O43h: cierre refactor EK-AT`

---

## PLAN OPTIMIZACIÓN — Revisión Completa Clérigo y Subclases (O45-O53)

### O45 — Refactor Channel Divinity Registry
- [x] O45a — Crear registry pattern en `actions.py`: `CHANNEL_DIVINITY_OPTIONS: dict[str, Callable]`
- [x] O45b — Cada subclase registra sus opciones via función de registro (no decorator por simplicidad)
- [x] O45c — Eliminar las 10+ funciones `_tiene_*_domain` hardcodeadas en `_opciones_elegibles`
- [x] O45d — Tests: verificar que todas las opciones CD siguen funcionando (Life, Light, Arcana, Forge, Grave, Order, Peace, Trickery, Twilight, War)

### O46 — Unificar Domain Spell Addition
- [x] O46a — Crear helper `_añadir_hechizos_dominio_genérico(pj, caster, nivel, lista, DOMAIN_SPELLS_TABLE)` en `features.py`
- [x] O46b — Refactorizar las 9 subclases para usar la función común (eliminar `_añadir_hechizos_dominio` duplicado)
- [x] O46c — Tests: verificar hechizos preparados en cada nivel (3, 5, 7, 9) para todos los dominios

### O47 — Estandarizar Hook Chaining
- [ ] O47a — Crear helper `_encadenar_hook(base, domain, hook_name)` en `features.py`
- [ ] O47b — Unificar `_encadenar_hooks`, `_encadenar_after_spell_cast`, `_encadenar_after_dealing_hit`, etc.
- [ ] O47c — Tests: verificar que hooks se disparan en orden correcto (base → domain)

### O48 — Divine Strike Consistency
- [ ] O48a — Documentar comportamiento base vs overrides en docstring de `ClericFeatures.apply_divine_strike`
- [ ] O48b — Añadir atributo `divine_strike_damage_types: tuple[tuple[str,str], ...] = (("necrotic","necrótico"),("radiant","radiante"))` en `ClericFeatures` para evitar overrides completos
- [ ] O48c — Life Domain: solo radiante (ya sobrescribe `after_dealing_hit`)
- [ ] O48d — Trickery Domain: radiante/psíquico (ya sobrescribe `after_dealing_hit`)
- [ ] O48e — War Domain: radiante/necrótico (ya sobrescribe `after_dealing_hit`)
- [ ] O48f — Tests: verificar tipos de daño por dominio (Life=radiante, Light=radiante/necrótico base, Arcana=radiante/necrótico base, Forge=radiante/necrótico base, Grave=radiante/necrótico base, Order=radiante/necrótico base, Peace=radiante/necrótico base, Trickery=radiante/psíquico, Twilight=radiante, War=radiante/necrótico)

### O49 — Completar Spell Parsing (Forge, Grave, Order, Peace, Twilight)
- [ ] O49a — Forge: completar `_parse_forge_domain_spells` (Heat Metal, Elemental Weapon, Protection from Energy, Wall of Fire)
- [ ] O49b — Grave: completar `_parse_grave_domain_spells` (Ray of Enfeeblement, Vampiric Touch, Blight, Antilife Shell)
- [ ] O49c — Order: completar `_parse_order_domain_spells` (Zone of Truth, Slow, Compulsion, Locate Creature, Commune, Dominate Person)
- [ ] O49d — Peace: completar `_parse_peace_domain_spells` (Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity)
- [ ] O49e — Twilight: completar `_parse_twilight_domain_spells` (Moonbeam, See Invisibility, Aura of Vitality, Aura of Life)
- [ ] O49f — Tests por hechizo con efecto de combate

### O50 — Revisar Documentación y DUDAS DE REGLA
- [ ] O50a — Completar secciones "DUDAS DE REGLA" en cada `*_domain.md`
- [ ] O50b — Verificar que "Decisiones de simulación" coinciden con implementación actual
- [ ] O50c — Actualizar "Escenario dorado" si cambió la implementación
- [ ] O50d — Documentar Sear Undead (nivel 5) en base class docstring
- [ ] O50e — Documentar Potent Spellcasting: solo trucos de Clérigo (no Arcana Domain wizard cantrips)

### O51 — Tests de Integración Cross-Domain
- [ ] O51a — Tests que combinen múltiples dominios en un mismo combate (ej. Light + Life allies)
- [ ] O51b — Tests de Channel Divinity con múltiples opciones disponibles (pick uniforme)
- [ ] O51c — Tests de Divine Intervention con hechizos de dominio (incluir domain spells nivel ≤5)
- [ ] O51d — Tests de Blessed Strikes: Potent Spellcasting solo en trucos de Clérigo (no Arcana wizard cantrips)

### O52 — Optimizaciones de Rendimiento
- [ ] O52a — Cachear `spell_save_dc` y `divine_spark_dice` en `ClericFeatures` (se recalculan mucho)
- [ ] O52b — Revisar imports diferidos en hot paths (`_rasgo_cleric`, imports en `_opciones_elegibles`)
- [ ] O52c — Benchmark antes/después con `tools/verificar.py`

### O53 — Cierre y Verificación Final
- [ ] O53a — Suite completa de tests (`pytest tests/clases/cleric -q`)
- [ ] O53b — `tools/verificar.py` todo OK
- [ ] O53c — Actualizar `ARCHITECTURE.md`, `AGENTS.md`, `MAPA.md`
- [ ] O53d — `python tools/estado.py`, `graphify update .`
- [ ] O53e — Commit: `O53: cierre revisión completa Clérigo y subclases`

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Hechizos de dominio sin efecto de combate: Detect Magic, Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest, Planar Binding, Teleportation Circle (filtrados, en TODO.md).
- Spell Breaker y Dispel Magic (requieren registro de efectos de hechizo con nivel).
- Greater Divine Intervention (Wish).
- Lanzadores MEDIO y PACTO.
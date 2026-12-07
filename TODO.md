# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-12-07.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt y ARCHITECTURE.md.

## SIGUIENTE

O32h.2 — Light Domain (Warding Flare, Radiance of the Dawn, Improved Radiance, Corona of Light). Receta en `docs/receta_subclase_cleric.md`.

## PLAN OPTIMIZACIÓN — Life Domain (O33)

- [x] O33a — Reconocimiento y plan (sin código). Responde por escrito L1-L10 en `TODO.md` y escribe el plan final con criterio de "hecho" por fase.
- [x] O33b — Esqueleto de la subclase. `rules/classes/cleric/subclasses/life.py` (`LifeFeatures`, `apply_life`), registro en el registro de subclases, nivel mínimo 3 y clase Clérigo, tabla de hechizos de dominio como datos (con Revivify marcado no soportado), conexión al proveedor de siempre preparados, helper de tests para un PJ Clérigo-Life, fachada, MAPA. Tests de alta, de errores y de registro.
- [x] O33c — Curación potenciada. Disciple of Life, Blessed Healer y Supreme Healing. Hook genérico de "dados de curación al máximo" en `HealEffect.amount()` (duck-typing), compartido por hechizos y Divine Spark. Tests: extra = 2 + nivel de espacio por criatura curada; no se aplica a Divine Spark, Preserve Life ni Divine Intervention; Blessed Healer una vez por lanzamiento y no si solo se cura a sí mismo; con Supreme Healing la curación es el máximo (Cure Wounds 16 + mod en espacio 1; Healing Word 8 + mod; Divine Spark en nivel 17 = 24 + mod).
- [x] O33d — Preserve Life. Función pura `preserve_life_split` con los 7 vectores de 6.2 y una acción que gasta un uso de Canalizar Divinidad, calcula topes, reparte y cura (despertando a los caídos). Tests de legalidad (sin heridos o sin usos no se ofrece), de tope (nadie pasa de la mitad de su máximo), de reparto igual, de que no activa Disciple of Life ni Blessed Healer.
- [x] O33e — Hechizos de dominio sin concentración. Fixtures en `tests/fixtures/spells/` y soporte para Aid, Lesser Restoration, Greater Restoration, Death Ward, Mass Healing Word y Mass Cure Wounds (reutiliza lo que ya exista; añade lo mínimo en `rules/spells` solo si falta, sin importar de `rules/classes`). Tests por hechizo: coste de espacio, escalado por nivel, D4 (una tirada, tope de 6, sin RNG con ≤6), D6 (Aid se revierte en `reset()`), D7, D8, R5 con Lesser Restoration y Mass Healing Word, y que **Revivify queda filtrado** (`hechizo_soportado` = falso). Divine Intervention con Mass Cure Wounds cura sin gastar espacio y sin Disciple of Life.
- [x] O33f — Concentración y hechizos de concentración. Bless (+1d4 a ataques y salvaciones de los afectados, hasta 3 + 1 por nivel sobre 1, `dice_bonus` en `AttackModifiers`/`SaveModifiers`) y Aura of Life (resistencia Necrótica, PG máximos no reducibles, 1 PG al inicio del turno de aliados a 0 PG). Tests: reemplazo de concentración, ruptura por daño, fin al quedar Incapacitado, el efecto desaparece al romperse, orden del turno del aura.
- [x] O33g — Cierre. Escenario dorado `subclase_cleric_life_17` (nivel 17; el Clérigo Life + un campeón aliado + un segundo aliado, contra gladiador y 3 ogros, para que Preserve Life, Mass Healing Word, Mass Cure Wounds y Aura of Life tengan varios objetivos; semilla propia, mismo patrón que O30f/O31f). `docs/clases/life_domain.md` (secciones "Datos sin efecto", "DUDAS DE REGLA", "Decisiones de simulación", "Escenario dorado"); actualiza `ARCHITECTURE.md` (tabla de paquetes y lista de subclases), `docs/receta_subclase_cleric.md` si la receta aprendió algo, `MAPA.md`, `AGENTS.md` §6 (resumen de reglas), `python tools/estado.py`, verificación completa y `python -m graphify update .`.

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

## PENDIENTES CONOCIDOS (no hacer ahora)

- Refactor puro de EK/AT sobre helper genérico del lanzador de clase (riesgo RNG/dorado).
- Lanzadores MEDIO (Paladín/Explorador) y PACTO (Brujo) — solo tabla y `SpellcastingDef`.
- Dominios Light, Trickery, War — estructura en O32h, implementación futura.
- Greater Divine Intervention (Wish) — `hechizo_soportado` ya excluye Wish; anotar.
- Verificación final pendiente de Fighter EK (ver TODO.md original).

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Refactor puro de EK/AT sobre helper genérico del lanzador de clase (riesgo RNG/dorado).
- Lanzadores MEDIO (Paladín/Explorador) y PACTO (Brujo) — solo tabla y `SpellcastingDef`.
- Concentración si faltara (ya funciona).
- Dominios Life, Light, Trickery, War — estructura en O32h, implementación futura.
- Greater Divine Intervention (Wish) — `hechizo_soportado` ya excluye Wish; anotar.
- Verificación final pendiente de Fighter EK (ver TODO.md original).
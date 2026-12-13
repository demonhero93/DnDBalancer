# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-12-12. Verificación completa: OK arquitectura, recuento 3142, capas, dorado, dorado datos, mapa, puntos. Tests: 3142 passed. O52a/O52c done: cache spell_save_dc + divine_spark_dice in ClericFeatures.

### O50 — Revisar Documentación y DUDAS DE REGLA
- [x] O50a — Completar secciones "DUDAS DE REGLA" en cada `*_domain.md` (9 dominios: Arcana, Light, Life, Order, Peace, Trickery, War, Forge, Grave + Twilight creado)
- [x] O50b — Verificar que "Decisiones de simulación" coinciden con implementación actual (todos los dominios)
- [x] O50c — Actualizar "Escenario dorado" si cambió la implementación (todos los dominios, Twilight creado)
- [x] O50d — Documentar Sear Undead (nivel 5) en base class docstring
- [x] O50e — Documentar Potent Spellcasting: **APLICA a trucos de Clérigo Y Arcane Initiate wizard cantrips** (PHB 2024: "cuentan como trucos de Clérigo para ti"). Corregida documentación en arcana_domain.md, arcana.py docstring, features.py base class docstring.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt y ARCHITECTURE.md.

## SIGUIENTE

**PLAN REVISIÓN COMPLETA CLÉRIGO (O47-O53) — pendiente real**

### O47 — Estandarizar Hook Chaining
- [x] O47a — Crear helper `_encadenar_hooks(base, domain, hooks_config)` en `features.py` (4 modos: chain/short_circuit/accumulate/modify)
- [x] O47b — Unificar hooks en subclases Clérigo (Life, Light, Grave, Order, Peace, Trickery, Twilight, War, Forge) - Arcana sin hooks
- [x] O47b — Unificar hooks en subclases Paladín (Devotion, Ancients, Vengeance, Crown, Glory, Watchers, Conquest, Redemption)
- [x] O47c — Fix crítico: `_encadenar_hooks` ahora quita el `self` del rasgo base al llamar al hook del dominio (ya estaba ligado a su instancia). Afecta a Clérigo y Paladín.
- [x] Tests corregidos: Light Domain `_encadenar_hooks` config, Warding Flare decision="no" retorna None, War Domain Divine Strike requiere `atk` parameter
- [x] O47c — Tests: verificar que hooks se disparan en orden correcto (base → domain) — *ejecutar: python -m pytest tests/clases/cleric/ tests/clases/paladin/ -q*

### O48 — Divine Strike Consistency
- [x] O48a — Documentar comportamiento base vs overrides en docstring de `ClericFeatures.apply_divine_strike`
- [x] O48b — Atributo `divine_strike_damage_types` ya existe en `ClericFeatures` (base necrótico/radiante)
- [x] O48c — Life Domain: usa `divine_strike_damage_types = (("radiant","radiante"),)` en `apply_life`
- [x] O48d — Trickery Domain: usa `divine_strike_damage_types = (("radiant","radiante"),("psychic","psíquico"))` en `apply_trickery`
- [x] O48e — War Domain: usa `divine_strike_damage_types = (("radiant","radiante"),("necrotic","necrótico"))` en `apply_war` (quitado `after_dealing_hit` custom)
- [x] O48f — Tests: verificar tipos de daño por dominio (Life=radiante, Light=radiante/necrótico base, Arcana=radiante/necrótico base, Forge=radiante/necrótico base, Grave=radiante/necrótico base, Order=solo psíquico, Peace=radiante/necrótico base, Trickery=radiante/psíquico, Twilight=radiante, War=radiante/necrótico)

### O49 — Completar Spell Parsing (Forge, Grave, Order, Peace, Twilight)
- [x] O49a — Forge: completar `_parse_forge_domain_spells` (Heat Metal, Elemental Weapon, Protection from Energy, Wall of Fire — genérico)
- [x] O49b — Grave: completar `_parse_grave_domain_spells` (Ray of Enfeeblement, Vampiric Touch, Blight, Antilife Shell — ya implementados)
- [x] O49c — Order: completar `_parse_order_domain_spells` (Slow, Compulsion, Dominate Person, Mass Healing Word; Zone of Truth, Locate Creature, Commune marcados como ignorados)
- [x] O49d — Peace: completar `_parse_peace_domain_spells` (Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity — ya implementados)
- [x] O49e — Twilight: completar `_parse_twilight_domain_spells` (Moonbeam, See Invisibility, Aura of Vitality, Aura of Life — ya implementados)
- [x] O49f — Tests por hechizo con efecto de combate (Order domain: 6 tests nuevos)

### O50 — Revisar Documentación y DUDAS DE REGLA
- [x] O50a — Completar secciones "DUDAS DE REGLA" en cada `*_domain.md`
- [x] O50b — Verificar que "Decisiones de simulación" coinciden con implementación actual
- [x] O50c — Actualizar "Escenario dorado" si cambió la implementación
- [x] O50d — Documentar Sear Undead (nivel 5) en base class docstring
- [x] O50e — Documentar Potent Spellcasting: **APLICA a trucos de Clérigo Y Arcane Initiate wizard cantrips** (PHB 2024: "cuentan como trucos de Clérigo para ti"). Corregida documentación en arcana_domain.md, arcana.py docstring, features.py base class docstring.

### O51 — Tests de Integración Cross-Domain
- [x] O51a — Tests que combinen múltiples dominios en un mismo combate (ej. Light + Life allies)
- [x] O51b — Tests de Channel Divinity con múltiples opciones disponibles (pick uniforme)
- [x] O51c — Tests de Divine Intervention con hechizos de dominio (incluir domain spells nivel ≤5)
- [x] O51d — Tests de Blessed Strikes: Potent Spellcasting en trucos de Clérigo **Y Arcane Initiate wizard cantrips** (PHB 2024: "cuentan como trucos de Clérigo para ti")

### O52 — Optimizaciones de Rendimiento
- [x] O52a — Cachear `spell_save_dc` y `divine_spark_dice` en `ClericFeatures` (se recalculan mucho)
- [x] O52b — Revisar imports diferidos en hot paths (`_rasgo_cleric`, imports en `_opciones_elegibles`) — movidos a nivel de módulo en `actions.py`
- [x] O52c — Benchmark antes/después con `tools/verificar.py` (3142 tests pass, verification OK)

### O53 — Cierre y Verificación Final
- [x] O53a — Suite completa de tests (`pytest tests/clases/cleric -q`) — 415 passed
- [x] O53b — `tools/verificar.py` todo OK — arquitectura, suite, recuento 3142, capas, dorado, dorado datos, mapa, puntos
- [x] O53c — Actualizar `ARCHITECTURE.md`, `AGENTS.md`, `MAPA.md` — MAPA.md regenerado (171 módulos)
- [x] O53d — `python tools/estado.py` (171 módulos, 50704 líneas, 3142 tests), `graphify update .` (10505 nodos, 301 comunidades)
- [x] O53e — Commit: `O53: cierre revisión completa Clérigo y subclases`

---

## HECHO (resumen)

### Clérigo — Dominios completados
- Life Domain (O32)
- Light Domain (O34)
- Arcana Domain (O38)
- Forge Domain (O33)
- Grave Domain (O40)
- Order Domain (O38 O38a-O38i)
- Peace Domain (O39 O39a-O39i)
- Trickery Domain (O42 O42a-O42i)
- War Domain (O44 O44a-O44i)

### Clérigo — Infraestructura completada
- O45: Refactor Channel Divinity Registry (actions.py)
- O46: Helper genérico `_añadir_hechizos_dominio_genérico` (features.py) + Life Domain

### Paladín — Subclases 2024 PHB (O50-O54)
- Oath of Devotion, Ancients, Vengeance, Crown, Glory, Watchers

### Paladín — Subclases XGTE (O55-O57)
- Conquest, Redemption

### EK/AT Refactor (O43)
- ThirdCasterFeatures base genérica
- Hooks estándar para War Magic, Eldritch Strike, Magical Ambush, Versatile Trickster, Spell Thief
- ConcentrationTrait para terceros lanzadores

---

## PENDIENTES CONOCIDOS (no hacer ahora)

- Hechizos de dominio sin efecto de combate: Detect Magic, Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest, Planar Binding, Teleportation Circle, See Invisibility, Daylight, Scrying (filtrados, documentados en cada `*_domain.md`)
- Spell Breaker y Dispel Magic (requieren registro de efectos de hechizo con nivel en el motor)
- Greater Divine Intervention (Wish)
- Lanzadores MEDIO (Paladín/Ranger completo con oath/archetype) y PACTO (Warlock)
- Blessing of the Forge sobre aliados (futuro)
- Wall of Fire con posiciones reales (simplificado D6 hoy)
- Revivify (Life Domain)

---

## DUDAS DE REGLA (abiertas, ver secciones en cada `*_domain.md`)

1. Voice of Authority (Order): cómo el aliado decide usar su reacción (política de reacciones del proyecto)
2. Order's Demand (Order): semántica de Encantado en el motor (restricción de objetivo al Clérigo)
3. Hold Person (Order): condición Paralizado y salvación repetida al final del turno ligada a concentración
4. Heroism (Order): PG temporales (no acumulación) e inmunidad temporal a Asustado
5. Embodiment of the Law (Order): orden acción/acción adicional del motor (R5: tras acción adicional solo truco 1 acción)
5. Divine Strike psíquico (Order): reutilizar el de Blessed Strikes sin duplicar "una vez por turno"
6. Order's Wrath (Order): cómo identificar aliados distintos del Clérigo para el rider
7. Corona of Light (Light): lectura literal "cualquier lanzador aliado" — incluye al propio Clérigo?
8. Corona of Light (Light): hechizos de ataque (Scorching Ray) vs salvaciones — no hay salvación, ¿cuenta?
9. Wall of Fire (Light): "un lado inflige daño" y movimiento — simplificación D6 hoy
10. Corona of Light + Sacred Flame (Light): Sacred Flame es truco con salvación DEX y daño Radiante — ¿cuenta?
11. Arcane Abjuration (Arcana): "turned" vs Turn Undead helper parametrizado
12. Destierro (Arcana): "fuera de su plano de origen" — se asume SIEMPRE cierto
13. Magic Weapon (Arcana): arma no mágica — detectar via `Attack.magical` bool
14. Spell Breaker / Dispel Magic (Arcana): DATO sin efecto (motor no registra efectos con nivel)
15. Invoke Duplicity (Trickery): "lanzar desde posición del duplicado" — sin posiciones, da Ventaja en ataques de hechizo
16. Cloak of Shadows (Trickery): Invisible con múltiples breaks (attack, cast, damage) — `break_on_cast` no existe hoy
17. Mirror Image (Trickery): 75% miss chance en ataques, no afecta salvaciones
18. Blink (Trickery): 50% miss + 50% etéreo fin de turno (inmune)
19. War Priest (War): bonus action attack, economía de bonus action
20. Guided Strike (War): +10 a tirada de ataque tras ver resultado — hook `after_attack_roll`
21. War God's Blessing (War): +10 a aliado ≤30 pies — hook `grant_attack_modifiers` / `grant_save_modifiers`
22. Avatar of Battle (War): resistencia a contundente/perforante/cortante no mágico + vuelo — hooks nuevos `grant_damage_resistance` y `grant_speed_modifiers`
23. R5 (regla acción adicional): no modelada en motor — implementar globalmente o con bandera por clase
24. Curar a 0 PG (R9): genérico en `HealAction.execute`
25. `dice_bonus` en `AttackModifiers`/`SaveModifiers`: falta campo para Bless (+1d4)
26. Concentración y fin de efectos en objetivos: no hay hook automático — estrategia: comprobar `owner.conditions.has(Condition.CONCENTRATION)` en `grant_*_modifiers`
27. Aid y `max_hp` en `reset()`: `Combatant.reset()` pone `hp = max_hp` — guardar `max_hp_base` al crear PJ
28. Sear Undead (nivel 5): daño automático a no-muertos "turned" — documentar en base class
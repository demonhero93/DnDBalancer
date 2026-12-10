# Order Domain (Dominio del Orden, TCoE 2014)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Bonus Proficiencies | Competencia con armadura pesada e Intimidation o Persuasion (dato) |
| 3 | Voice of Authority | Al lanzar hechizo con espacio que apunta a aliado, este puede reaccionar para atacar a un enemigo |
| 3 | Domain Spells | Hechizos siempre preparados (tabla abajo) |
| 3 | Channel Divinity: Order's Demand | Acción, gasta 1 CD. Enemigos salvación SAB → Encantado hasta final siguiente turno o daño |
| 6 | Embodiment of the Law | Hechizo encantamiento (1 acción) → acción adicional. Usos = max(1, mod SAB) |
| 8 | Divine Strike (psíquico) | 1d8 psíquico al impactar con arma (2d8 nivel 14). Reutiliza contador base |
| 17 | Order's Wrath | Al infligir Divine Strike, maldice objetivo. Próximo impacto aliado → 2d8 psíquico extra |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Command, Heroism, Hold Person, Zone of Truth | — |
| 5 | Mass Healing Word, Slow | Mass Healing Word reutilizado (Life) |
| 7 | Compulsion, Locate Creature | — |
| 9 | Commune, Dominate Person | — |

## Datos sin efecto

| Dato | Nivel | Motivo |
|------|-------|--------|
| Bonus Proficiencies (armadura pesada, Intimidation/Persuasion) | 3 | No hay pruebas de habilidad en combate |
| Command | 3 | Utilidad, sin efecto en combate modelable |
| Zone of Truth | 3 | Utilidad, sin efecto en combate modelable |
| Slow | 5 | Requiere posiciones/velocidad, no modelado |
| Compulsion | 7 | Utilidad/movimiento, no modelado |
| Locate Creature | 7 | Utilidad, sin efecto en combate |
| Commune | 9 | Ritual/utilidad, fuera de combate |
| Dominate Person | 9 | Cambio de bando, fuera de alcance |

## Dudas de regla

1. **Voice of Authority - política de reacciones**: El aliado decide usar su reacción con `state.reaction_used` (política del proyecto). No se modela probabilidad adicional.

2. **Order's Demand - semántica Encantado**: El motor restringe objetivos del encantado (no puede elegir al Clérigo). `ends_on_damage=True` + `duration_rounds=1` modela "hasta siguiente turno o daño".

3. **Hold Person - Paralizado + salvación repetida**: Usa `ConditionEffect(condition=PARALYZED, repeat_save=True)` ligado a concentración. Salvación SAB al final del turno del objetivo.

4. **Heroism - PG temporales + inmunidad Asustado**: `HeroismTrait` con `on_turn_start` (PG temporales = mod SAB, no se acumulan) + `blocks_condition(FRIGHTENED)=True`. Rastrea en `caster.heroism_targets` para limpieza al perder concentración.

5. **Embodiment of the Law - regla R5**: Variante acción adicional ofrecida junto a normal. Verifica `bonus_action_spell_cast` (tras acción adicional solo truco 1 acción). Solo encantamiento con tiempo 1 acción normal.

6. **Divine Strike psíquico - reutiliza Blessed Strikes**: `can_divine_strike_order`/`apply_divine_strike_order` comparten `divine_strike_used_this_turn` con base. Tipo fijo: psíquico. Con Potent Spellcasting: mantiene +SAB a trucos + Divine Strike psíquico.

7. **Order's Wrath - rider al impacto aliado**: `_check_order_wrath_consumption` en `attack_effects.py` verifica objetivo maldito + atacante aliado (distinto del Clérigo). Consume maldición → 2d8 psíquico (crítico duplica). Incluye ataque Voice of Authority.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Voice of Authority** | Hook `after_spell_cast` + pick aliado con reacción libre y arma. Aliado decide con `state.reaction_used`. Objetivo = pick enemigos. | Reutiliza hook existente y política de reacciones del proyecto. |
| **Order's Demand** | `apply_condition(CHARMED, duration_rounds=1, ends_on_damage=True)` a todos los enemigos elegibles. | Misma aproximación que Turn Undead. Encantado no elige al Clérigo como objetivo (motor). |
| **Hold Person** | `kind="condition"`, `ConditionEffect(PARALYZED, repeat_save=True)`. Concentración. Objetivos: humanoides. | Patrón Faerie Fire/Wall of Fire (efecto por objetivo + repeat_save). |
| **Heroism** | `HeroismAction` (tipo Bless) + `HeroismTrait` (`on_turn_start` temp HP + `blocks_condition(FRIGHTENED)`). Rastrea en `caster.heroism_targets`. | Similar a Bless/Aura of Life. PG temporales no acumulan (max). Inmunidad via `blocks_condition`. |
| **Embodiment of the Law** | `EmbodimentOfLawAction` (BONUS_ACTION). Lista hechizos elegibles (enchantment, 1 acción, slot≥1). Pick uniforme. Gasta uso, marca `bonus_action_spell_cast`. | Variante ofrecida junto a normal (pick). Respeta R5 (`bonus_action_spell_cast`). |
| **Divine Strike psíquico** | `can_divine_strike_order`/`apply_divine_strike_order` comparten `divine_strike_used_this_turn` con base. Tipo fijo: psíquico. Improved Blessed Strikes (niv14) solo si base = divine_strike. | Evita doble Divine Strike/turno. Reutiliza contador base. Con Potent Spellcasting: +SAB a trucos + DS psíquico. |
| **Order's Wrath** | `_check_order_wrath_consumption` en `attack_effects.py` tras cada impacto. Busca Clérigo Order con `_wrath_target==objetivo` + atacante aliado. Consume → 2d8 psíquico. | Se dispara siempre (sin decisión). Cuenta cualquier ataque aliado con tirada (incluye Voice of Authority). No cuenta salvaciones/áreas. |

## Escenario dorado: `subclase_cleric_order_17`

**Nivel:** 17 (Order's Wrath activo)

**Equipo PJ (Order Domain):**
- Clérigo Order 17 (WIS 16, CON 14, HP ~130, Divine Strike 2d8 psíquico, Embodiment 3 usos, Order's Wrath)
- Campeón aliado (Guerrero 17, HP ~160, 3 ataques/turno)
- Guerrero aliado 17 con arma (para Voice of Authority y Order's Wrath)

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150, CA 16)
- Ogro (CR 2, gran maza, HP ~59)
- Goblin Boss (humanoid, para Hold Person)
- Lobo (no inmune a Encantado, para Order's Demand)

**Semilla:** fija (reproducible, distinto patrón que otras subclases)

**Qué prueba:**
- **Voice of Authority**: lanza Heroism/Bless/Hold Person → aliado ataca con reacción (1 ataque, pick enemigo)
- **Order's Demand**: CD, Encantado enemigos (duration_rounds=1 + ends_on_damage). Encantado no ataca al Clérigo.
- **Hold Person**: humanoides (Goblin Boss), salvación SAB → Paralizado, repeat_save fin de turno. Concentración.
- **Heroism**: PG temporales = mod SAB/turno (no se acumulan), inmunidad Asustado. Dispara Voice of Authority.
- **Embodiment of the Law**: 3 usos (max(1, mod SAB=3)). Hechizos encantamiento (Heroism, Hold Person, Bless) como acción adicional (gasta 1 uso). Respeta R5.
- **Divine Strike psíquico**: 2d8 psíquico 1/turno al impactar arma. Crítico duplica. Con Potent Spellcasting: +SAB a trucos + DS psíquico.
- **Order's Wrath**: al impactar DS psíquico → maldición 1 ronda. Próximo impacto aliado (arma o hechizo con tirada, incluye Voice of Authority) → 2d8 psíquico extra (crítico duplica). Expira al inicio siguiente turno del Clérigo.

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `ORDER_DOMAIN_SPELLS`, tablas de nivel |
| `dnd_sim/rules/classes/cleric/subclasses/order.py` | `OrderFeatures`, `apply_order`, Voice of Authority, Order's Demand, Divine Strike psíquico, Embodiment, Order's Wrath |
| `dnd_sim/rules/classes/cleric/actions.py` | `_tiene_order_domain`, `_order_demand` (Channel Divinity) |
| `dnd_sim/rules/spells/actions.py` | `HeroismTrait`, `HeroismAction`, `EmbodimentOfLawAction` |
| `dnd_sim/engine/combat/attack_effects.py` | `_check_order_wrath_consumption` (Order's Wrath) |
| `dnd_sim/data/spell_parser.py` | `_parse_order_domain_spells` (Hold Person, Heroism) |
| `dnd_sim/rules/classes/cleric/__init__.py` | Registro subclase `order` |
| `tests/fixtures/spells/hold-person.json`, `heroism.json` | Fixtures de hechizos |
| `tests/clases/test_order_domain.py` | Tests por tema |
| `docs/clases/order_domain.md` | Este documento |

## Tests mínimos

- La subclase no existe por debajo del nivel 3; ValueError con nivel <3 o clase distinta de Cleric; Embodiment no existe antes del 6, Divine Strike psíquico antes del 8 ni Order's Wrath antes del 17.
- Voice of Authority: se activa al lanzar con espacio hechizo que apunta a aliado (incluido el Clérigo); no con trucos, Divine Spark, Divine Intervention ni hechizos de objetivo enemigo; con varios aliados elige uno por pick entre los que tienen reacción libre y arma; el aliado decide con política de reacciones del proyecto; hace UN ataque con arma contra enemigo elegido por pick; consume su reacción; si no hay aliado elegible, no ocurre nada; sin enemigos vivos no se ataca.
- Hechizos de dominio: cada hechizo está siempre preparado desde su nivel de Clérigo y no se duplica con la lista aleatoria; no cuentan contra el límite; Command, Zone of Truth, Slow, Compulsion, Locate Creature, Commune y Dominate Person no se ofrecen; Mass Healing Word se ofrece desde el nivel 5.
- Hold Person: solo sobre enemigos humanoid; salvación de SAB contra CD de conjuros; fallo → Paralizada con condición del motor; salvación repetida al final de su turno que termina el efecto; termina con la concentración o a las 10 rondas; objetivos adicionales por nivel de espacio según la fixture; no se ofrece sin humanoides; es hechizo de encantamiento (admite Embodiment).
- Heroism: PG temporales iguales al mod SAB al inicio de cada turno del objetivo, sin acumularse; inmunidad a Asustado; no se ofrece si ya se concentra en él; termina con la concentración; dispara Voice of Authority sobre el objetivo.
- Order's Demand: acción que gasta 1 uso de Canalizar Divinidad; salvación de SAB de cada enemigo contra CD de conjuros; fallo → Encantado hasta final siguiente turno del Clérigo o hasta recibir daño; no afecta a aliados; no se ofrece sin usos, con Clérigo Incapacitado ni si todos los enemigos son inmunes a Encantado o ya están encantados por el Clérigo; el encantado no elige al Clérigo como objetivo.
- Embodiment of the Law: usos = max(1, mod SAB) (SAB 4 → 4; SAB 0 o negativo → 1) y se rellenan en `reset()`; solo se ofrece variante de acción adicional para hechizos de encantamiento lanzados con espacio y de tiempo normal 1 acción; gasta 1 uso; respeta regla de la acción adicional (solo un truco de 1 acción como hechizo después); no se ofrece sin usos ni con la acción adicional ya usada; no afecta a hechizos de otras escuelas (ej. Cure Wounds).
- Divine Strike psíquico: 2d8 de daño psíquico una vez por turno al impactar con arma (nivel 17), dados duplicados en crítico; no hay dos Divine Strike por turno aunque el PJ eligiera Divine Strike en Blessed Strikes (se aplica el psíquico); con Potent Spellcasting se mantiene el bonificador a trucos y se añade el Divine Strike psíquico; respeta resistencias e inmunidades al psíquico; el RNG de PJ que no son Order no cambia.
- Order's Wrath: al infligir el Divine Strike el objetivo queda maldito hasta el inicio del siguiente turno del Clérigo; el siguiente impacto de un aliado (distinto del Clérigo) hace 2d8 psíquicos extra (duplicados en crítico) y termina la maldición; no se consume con daño sin tirada de ataque, con ataques del propio Clérigo ni con fallos; el ataque por reacción de Voice of Authority sí cuenta; la maldición expira al inicio del siguiente turno del Clérigo y al morir el objetivo; como máximo una maldición activa.
- Un combate completo del Cleric con la subclase a niveles 3, 6, 8, 14 y 17 corre con semilla fija y es reproducible; el Cleric base, Life, Light, Arcana, Forge, Grave y las demás clases conservan exactamente su RNG.
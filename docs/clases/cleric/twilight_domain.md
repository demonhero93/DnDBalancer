# Twilight Domain (Dominio del Crepúsculo, TCoE 2021)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 1 | Eyes of Night | Visión en la oscuridad 300 ft, compartible (dato sin efecto en combate) |
| 2 | Channel Divinity: Twilight Sanctuary | Acción, gasta 1 uso CD. Esfera luz tenue 30 ft, 1 min (10r). Aliados que terminan turno en ella: PG temporales = 1d6 + nivel (nivel 17: 2d6 + nivel). Acción bonus: mover 60 ft. |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 6 | Steps of Night | Acción bonus, 1 uso (max(1, mod SAB), recarga descanso largo). Clérigo o aliado a ≤30 ft gana vuelo = velocidad tierra por 1 min (10r). |
| 8 | Twilight Shroud | Aliados en Twilight Sanctuary tienen Ventaja en salvaciones |
| 8 | Divine Strike | Solo radiante (1d8/2d8 nivel 14+) al impactar con arma, 1/turno |
| 17 | Improved Twilight Sanctuary | PG temporales de Twilight Sanctuary = 2d6 + nivel |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Faerie Fire, Sleep, Moonbeam, See Invisibility | Sleep filtrado (no soportado por HP) |
| 5 | Aura of Vitality, Leomund's Tiny Hut | Tiny Hut filtrado (utilidad/planar) |
| 7 | Aura of Life, Greater Invisibility | Greater Invisibility filtrado (concentración, utilidad) |
| 9 | Circle of Power, Dominate Person | Ambos filtrados (utilidad, fuera de alcance) |

## Soportados (con efecto en combate)

- **Faerie Fire** (nivel 1, concentración, acción): DEX save → MARKED (Ventaja a ataques). Ventaja solo a los que fallan.
- **Moonbeam** (nivel 2, concentración, acción): 2d10 radiante, save CON (mitad), cilindro 5ft/40ft. Al inicio de cada turno del Clérigo: daño a enemigos en área (save CON). Upcast +1d10/slot >2.
- **See Invisibility** (nivel 2, concentración, acción): Detecta invisibles. Sin efecto directo en combate (dato).
- **Aura of Vitality** (nivel 3, concentración, acción bonus): 2d6 curación a criatura, 10r, hasta 10 usos. Curación acción bonus cada turno.
- **Aura of Life** (nivel 4, concentración, acción): Resistencia necrótica a aliados 30ft. 1 PG al inicio de turno a 0 PG (antes salvaciones muerte). PG máx no reducibles: no modelado.

## Filtrados (sin efecto de combate modelable)

Los siguientes hechizos permanecen en la tabla de dominio (fiel a TCoE) pero `hechizo_soportado` devuelve `False` y no se ofrecen en combate:

- **Sleep**: no modelado (depende de HP total de enemigos, sin posiciones)
- **Leomund's Tiny Hut**: 1 minuto casteo / utilidad / planares
- **Greater Invisibility**: concentración, utilidad (invisibilidad no modelada en detalle)
- **Circle of Power**: concentración, ventajas en salvaciones (duplicado de otros rasgos)
- **Dominate Person**: cambio de bando, fuera de alcance

## Datos sin efecto (DATO)

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

| Dato | Nivel | Motivo |
|------|-------|--------|
| Eyes of Night | 1 | Visión en la oscuridad 300 ft, sin posiciones no da ventaja mecánica |
| Twilight Sanctuary (mover esfera) | 2 | Acción bonus mover 60 ft; sin posiciones = no hace nada (cobertura 1.0) |
| See Invisibility | 3 (hechizo) | Filtrado por `hechizo_soportado` = False |
| Sleep | 3 (hechizo) | Filtrado por `hechizo_soportado` = False |
| Leomund's Tiny Hut | 5 (hechizo) | Filtrado |
| Greater Invisibility | 7 (hechizo) | Filtrado |
| Circle of Power | 9 (hechizo) | Filtrado |
| Dominate Person | 9 (hechizo) | Filtrado |

## DUDAS DE REGLA

1. **Twilight Sanctuary - "al terminar el turno"**: PG temporales se aplican en `on_any_turn_end` (después de que todos actúan). **Decisión**: implementado así; PG temporales de la ronda N se usan en ronda N+1.

2. **Twilight Sanctuary - cobertura sin posiciones**: "aliados que terminan turno en la esfera (30 ft)" = cobertura 1.0 (todos los aliados vivos). **Decisión**: implementado con cobertura 1.0.

3. **Twilight Sanctuary - movimiento de esfera**: Acción bonus mover hasta 60 ft. Sin posiciones = no hace nada. **Decisión**: se ofrece pero no cambia nada (documentado como DATO).

4. **Steps of Night - "velocidad de vuelo = velocidad de tierra"**: Se aplica via hook `grant_speed_modifiers` con `fly_speed_bonus = base_speed` (30 ft típico). No modela ascenso/descenso. **Decisión**: implementado como velocidad de vuelo plana.

5. **Steps of Night - recarga**: Usos = max(1, mod SAB), recarga en `reset()` (descanso largo = 1 combate en simulación). **Decisión**: implementado en `reset()`.

6. **Twilight Shroud - Ventaja en salvaciones**: Solo si `twilight_sanctuary_active` Y objetivo es aliado. Hook `grant_save_modifiers` añade `"Twilight Shroud"` a `advantage_sources`. **Decisión**: implementado así.

7. **Divine Strike - solo radiante**: Sobrescribe `divine_strike_damage_types = (("radiant","radiante"),)` en rasgo base. Reutiliza contador base `divine_strike_used_this_turn`. **Decisión**: implementado en `apply_twilight`.

8. **Aura of Vitality - 10 usos, acción bonus**: Cada uso cura 2d6, acción bonus. No concentra (es hechizo de 3er nivel, concentración 1 min). **Decisión**: implementado como acción bonus que cura, hasta 10 veces.

9. **Aura of Life - PG máx no reducibles**: Motor no reduce PG máximos. **Decisión**: no modelado (DATO).

10. **Moonbeam - daño inicio de turno**: Al inicio de cada turno del Clérigo, enemigos en área hacen save CON (mitad). **Decisión**: implementado via hook `on_turn_start` del caster.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Twilight Sanctuary - PG temporales** | Una tirada compartida por ronda (`1d6 + nivel` o `2d6 + nivel` nivel 17) aplicada a todos los aliados vivos al final de cada turno (`on_any_turn_end`). No se acumulan (`max`). | PHB: "each creature gains temporary hit points equal to 1d6 + your cleric level". |
| **Twilight Sanctuary - duración** | 10 rondas (1 min). Termina si Clérigo cae a 0 PG. | Sin posiciones, duración en rondas. |
| **Twilight Sanctuary - termina si Clérigo cae** | Verificado en `on_any_turn_end` antes de aplicar PG temporales. | PHB: "until you fall unconscious or end it". |
| **Steps of Night** | Hook `grant_speed_modifiers` → `fly_speed_bonus = base_speed` (30 ft). Duración 10r. Usos = max(1, mod SAB), recarga en `reset()`. | PHB: "flying speed equal to your walking speed". |
| **Twilight Shroud** | Hook `grant_save_modifiers`: si `twilight_sanctuary_active` y objetivo aliado vivo → `advantage_sources.append("Twilight Shroud")`. | PHB: "creatures... have Advantage on saving throws". |
| **Divine Strike** | Hook `after_dealing_hit` (sobrescribe rasgo base): 1d8 radiante, 1/turno, `pick` uniforme. Crítico duplica. Comparte `divine_strike_used_this_turn` con base. | PHB: "damage is radiant". Reutiliza contador base para evitar doble DS/turno. |
| **Faerie Fire** | Concentración, 10 min. DEX save → MARKED (Ventaja a ataques). Ventaja solo a los que fallan. | PHB: "Attack rolls against an affected creature... have Advantage". |
| **Moonbeam** | Concentración, 10 min. 2d10 radiante, save CON (mitad). Al inicio del turno del caster: daño a enemigos en área (save CON). Upcast +1d10/slot >2. | PHB: "when a creature enters... or starts its turn there". |
| **See Invisibility** | Filtrado (`hechizo_soportado = False`). | Utilidad, sin efecto en combate. |
| **Aura of Vitality** | Acción bonus, concentración 1 min. 2d6 curación a objetivo, hasta 10 usos. Upcast +1d6/slot >3. | PHB: "can use a bonus action... to heal". |
| **Aura of Life** | Concentración, 10 min. Resistencia necrótica (set `resistances`). 1 PG al inicio de turno a 0 PG (antes salvaciones muerte). PG máx no reducibles: no modelado. | PHB: "resistance to necrotic... regain 1 hit point". `on_turn_start` antes que salvaciones muerte. |
| **Domain Spells** | Se añaden a `caster.preparados` (no cuentan contra límite) en `apply_twilight` tras `apply_cleric`. | PHB: "always prepared, don't count against limit". |

## Escenario dorado: `subclase_cleric_twilight_17`

**Nivel:** 17 (Improved Twilight Sanctuary + Twilight Shroud + Divine Strike + Steps of Night)

**Equipo PJ (Twilight Domain):**
- Clérigo Twilight 17 (WIS 16, CON 14, HP ~130, Twilight Sanctuary 2d6+17 PG temp, Steps of Night 3 usos, Twilight Shroud, Divine Strike 2d8 radiante)
- Campeón aliado (Guerrero 17, HP ~160, 3 ataques/turno)
- Arquero aliado (Guerrero 17, HP ~120, arco largo)

**Enemigos:**
- Gladiador (CR 5, multiataque 3, HP ~150, CA 16)
- 3 Ogros (CR 2 c/u, gran maza 2d6+5, HP ~59 c/u, CA 11)

**Semilla:** fija (reproducible, distinto patrón que otras subclases)

**Qué prueba:**
- **Twilight Sanctuary** (Canalizar Divinidad, 3 usos): 10 rondas, PG temporales 2d6+17 al final de cada turno a todos los aliados, termina si Clérigo cae a 0 PG. Mover esfera (acción bonus) = DATO.
- **Steps of Night** (3 usos, acción bonus): Vuelo 30 ft por 10 rondas a Clérigo o aliado. Reacción no requerida.
- **Twilight Shroud** (nivel 8): Ventaja en salvaciones de aliados mientras Twilight Sanctuary activo.
- **Divine Strike** (nivel 8+): 2d8 radiante 1/turno al impactar con arma.
- **Faerie Fire**: Concentración, DEX save → MARKED → Ventaja ataques.
- **Moonbeam**: Concentración, 2d10 radiante + save CON (mitad), daño inicio turno caster.
- **Aura of Vitality**: Acción bonus, 2d6 curación ×10, hasta 10 turnos.
- **Aura of Life**: Concentración, resistencia necrótica + 1 PG/turno a 0 PG.
- **Hechizos filtrados**: Sleep, Tiny Hut, Greater Invisibility, Circle of Power, Dominate Person.

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `TWILIGHT_DOMAIN_SPELLS`, tablas de nivel |
| `dnd_sim/rules/classes/cleric/subclasses/twilight.py` | `TwilightFeatures`, `apply_twilight`, Twilight Sanctuary, Steps of Night, Twilight Shroud, Divine Strike |
| `dnd_sim/rules/classes/cleric/actions.py` | `_tiene_twilight_domain`, `_registrar_opciones_twilight_domain` (Channel Divinity) |
| `dnd_sim/data/spell_parser.py` | `_parse_twilight_domain_spells` (Faerie Fire, Moonbeam, Aura of Vitality, Aura of Life) |
| `dnd_sim/rules/spells/actions.py` | Acciones de hechizo (AreaSaveAction, ConditionAction) |
| `dnd_sim/rules/classes/cleric/__init__.py` | Registro subclase `twilight` |
| `tests/clases/test_twilight_domain.py` | Tests por tema: Twilight Sanctuary, Steps of Night, Twilight Shroud, Divine Strike, hechizos |
| `docs/clases/twilight_domain.md` | Este documento |

## Tests mínimos

- La subclase no existe por debajo del nivel 3; ValueError con nivel <3 o clase distinta de Cleric; Steps of Night no existe antes del 6, Twilight Shroud/Divine Strike antes del 8, Improved Twilight Sanctuary antes del 17.
- Eyes of Night: dato registrado en nivel 1+.
- Twilight Sanctuary: acción que gasta 1 CD; 10 rondas; PG temporales 1d6+nivel (2d6+nivel nivel 17) al final de cada turno a aliados vivos; termina si Clérigo cae a 0 PG; mover esfera (acción bonus) no hace nada en cobertura 1.0.
- Steps of Night: acción bonus, gasta 1 uso (max(1, mod SAB)), otorga vuelo = velocidad tierra 10r; hook `grant_speed_modifiers`; recarga en `reset()`; no se ofrece sin usos, Clérigo Incapacitado, ni si ya activo en el mismo objetivo.
- Twilight Shroud: nivel 8+, Ventaja en salvaciones de aliados mientras Twilight Sanctuary activo; hook `grant_save_modifiers`.
- Divine Strike: nivel 8+, 1d8 radiante (2d8 nivel 14+) 1/turno al impactar con arma; `pick` uniforme; crítico duplica; comparte contador `divine_strike_used_this_turn` con base (evita doble DS/turno).
- Domain spells: Faerie Fire, Moonbeam, Aura of Vitality, Aura of Life siempre preparados desde su nivel de Clérigo y no se duplican; Sleep, Tiny Hut, Greater Invisibility, Circle of Power, Dominate Person filtrados; no cuentan contra límite de preparados.
- Un combate completo del Cleric Twilight a niveles 3, 6, 8, 14 y 17 corre con semilla fija y es reproducible; el Cleric base, Life, Light, Arcana, Forge, Grave, Order, Peace, Trickery, War y las demás clases conservan exactamente su RNG.
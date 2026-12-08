# Light Domain (Dominio de la Luz, PHB 2024)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Warding Flare | Reacción: impone Desventaja a una tirada de ataque contra el Clérigo o un aliado. Usos = max(1, mod SAB). |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 3 | Radiance of the Dawn | Opción de Canalizar Divinidad: daño Radiante 2d10 + nivel, salvación CON (mitad), emanación 30 pies, solo enemigos. |
| 6 | Improved Warding Flare | Al usar Warding Flare, el objetivo del ataque gana PG temporales = 2d6 + mod SAB. |
| 17 | Corona of Light | Acción Mágica, 10 rondas o hasta caer a 0 PG. Enemigos en Luz Brillante (60 pies) tienen Desventaja en salvaciones vs Radiance of the Dawn y hechizos Fuego/Radiante de **cualquier lanzador aliado**. Usos = max(1, mod SAB). |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Burning Hands, Faerie Fire, Scorching Ray, See Invisibility | — |
| 5 | Daylight, Fireball | Daylight no modelado (utilidad) |
| 7 | Arcane Eye, Wall of Fire | Arcane Eye no modelado (utilidad) |
| 9 | Flame Strike, Scrying | Scrying no modelado (utilidad) |

## Datos sin efecto

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

- **Daylight**: no modelado (utilidad, sin efecto en combate).
- **Arcane Eye**: no modelado (utilidad, sin efecto en combate).
- **Scrying**: no modelado (utilidad, sin efecto en combate).
- **See Invisibility**: no modelado (utilidad, sin efecto en combate).
- **Wall of Fire** (daño de fin de turno): el daño a criaturas que terminan su turno a ≤10 pies del lado dañino no está implementado (requiere hook de fin de turno).
- **Wall of Fire** (max 3 objetivos): el límite de 3 afectados (WALL_OF_FIRE_MAX_TARGETS = 3) no se aplica en el parser actual; el área afecta a todos los hostiles vivos (cobertura 1.0).
- **Corona of Light** (luz brillante 60 pies): sin posiciones, "en Luz Brillante" = cobertura 1.0 (todos los enemigos válidos).
- **Corona of Light** (hechizos de ataque): Scorching Ray no hace salvación → no afectado por la Desventaja de Corona.
- **Corona of Light** (efectos no-hechizo): Divine Spark, Sear Undead, Divine Strike no son hechizos → no afectados.

## DUDAS DE REGLA

1. **Corona of Light - "cualquier lanzador aliado"**: se interpreta literalmente: Desventaja en salvaciones contra hechizos de Fuego/Radiante lanzados por **cualquier aliado** (no solo el Clérigo). Incluye Eldritch Knight, Arcane Trickster, etc.
2. **Corona of Light - Scorching Ray**: es un hechizo de Fuego pero usa ataque de hechizo (no salvación) → la Desventaja de Corona no se aplica.
3. **Corona of Light - Divine Spark / Sear Undead / Divine Strike**: no son hechizos → no afectados por Corona.
4. **Wall of Fire - max 3 afectados**: PHB dice "hasta 3 criaturas" para el daño inicial. Implementación actual: cobertura 1.0 (todos los hostiles). Test documenta comportamiento esperado.
5. **Wall of Fire - daño fin de turno**: PHB daña a criaturas que terminan turno a ≤10 pies del lado dañino o dentro del muro. No implementado (requiere hook `on_turn_end` que verifique posición).
6. **Faerie Fire - concentración**: si el PJ ya concentra, Faerie Fire se ofrece pero rompe la concentración anterior. Comportamiento actual: SÍ se ofrece (no verifica concentración previa).
7. **Radiance of the Dawn - uso compartido**: una sola tirada de daño para todos los enemigos (mitad si salvan). Confirmado.
8. **Improved Warding Flare - PG temporales no se acumulan**: `max(actual, nuevo)`. Confirmado.

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Warding Flare - usos** | `max(1, mod SAB)` recargado en `reset()`. Decisión `pick` uniforme ("no"/"sí"); "no" no gasta uso ni reacción. | PHB 2024: "uses equal to your Wisdom modifier (minimum once)". |
| **Warding Flare - solo enemigos** | No se ofrece ante ataques de aliados (`is_hostile_to`). | "enemy attacks you or an ally". |
| **Warding Flare - no si ya hay Desventaja** | No se verifica en el hook; decisión "no" por `pick` lo cubre implícitamente. | "no effect if already disadvantage" → decisión aleatoria lo evita. |
| **Warding Flare - Desventaja = `resistencia=True`** | Hook devuelve `resistencia=True` (no `ac_extra`). Motor la traduce a Desventaja. | Cancela Ventaja existente según reglas 5e. |
| **Improved Warding Flare** | `2d6 + mod SAB` PG temporales al objetivo del ataque. No se acumulan (`max`). | PHB 2024: "temporary hit points equal to 2d6 + your Wisdom modifier". |
| **Radiance of the Dawn** | Un uso de Canalizar Divinidad. `2d10 + nivel` daño Radiante. Salvación CON (mitad). Una sola tirada compartida. Solo enemigos. | PHB 2024: "each creature in a 30-foot emanation...". |
| **Corona of Light** | Acción Mágica, 10 rondas o hasta 0 PG. Usos = max(1, mod SAB). Desventaja en salvaciones de enemigos vs Radiance of the Dawn y hechizos Fuego/Radiante de **cualquier lanzador aliado**. | Lectura literal PHB: "any ally's spell". Sin posiciones → cobertura 1.0. |
| **Corona - solo hechizos** | Verifica `ctx.spell_info.damage_types` para "fire" o "radiant". No-hechizos (Divine Spark, Sear Undead, Divine Strike) excluidos. | "any spell that deals Fire or Radiant damage". |
| **Faerie Fire** | Concentración, 10 min. DEX save → MARKED (Ventaja a ataques). Ventaja solo a los que fallan. | PHB 2024: "Attack rolls against an affected creature... have Advantage". |
| **Wall of Fire** | Concentración, 10 min. Daño inicial 5d8 (slot 4), DEX save (mitad), área. Escala +1d8/slot >4. Daño fin de turno no implementado. | PHB 2024: "5d8 Fire damage... increases by 1d8 for each spell slot level above 4". |
| **Domain Spells** | Se añaden a `caster.preparados` (no cuentan contra límite) en `apply_light` tras `apply_cleric`. | PHB: "always prepared, don't count against limit". |

## Escenario dorado: `subclase_cleric_light_17`

**Nivel:** 17 (Corona of Light activa)

**Equipo PJ (Light Domain):**
- Clérigo Light 17 (WIS 20 → mod +5, Warding Flare 5 usos, Corona 5 usos, Divine Strike 2d8 radiante)
- **Campeón aliado** (Guerrero 17, HP ~160, 3 ataques/turno, Action Surge)
- **Lanzador aliado** (Eldritch Knight 17, INT 18, Fireball/Scorching Ray/Shield, Action Surge, hechizos de Fuego)

**Enemigos:**
- Gladiador (CR 5, multiataque 3, HP ~150, CA 16)
- 3 Ogros (CR 2 c/u, gran maza 2d6+5, HP ~59 c/u, CA 11)

**Semilla:** fija (reproducible, distinto patrón que O30f/O31f)

**Qué prueba:**
- **Warding Flare** (5 usos, reacciones): Desventaja en ataques contra Clérigo/aliados, gasta reacción. Con Improved Warding Flare → PG temporales al objetivo (2d6+5).
- **Radiance of the Dawn** (Canalizar Divinidad, 3 usos): 2d10+17 Radiante, salvación CON (mitad), una tirada compartida, solo enemigos.
- **Corona of Light** (5 usos, acción Mágica, 10 rondas): Activa → Desventaja en salvaciones de enemigos vs:
  - Radiance of the Dawn
  - Fireball del EK aliado
  - Scorching Ray del EK aliado (NO: ataque de hechizo, sin salvación)
  - Flame Strike (si la lanza el Clérigo)
  - Flame Strike del EK (si la tiene)
- **Faerie Fire** (concentración): DEX save → MARKED → Ventaja a ataques. No se ofrece si ya concentra (comportamiento actual: sí se ofrece).
- **Wall of Fire** (concentración): tirada inicial 5d8 (slot 4) compartida, DEX save (mitad), escala +1d8/slot. Corona da Desventaja en la salvación inicial. Daño fin de turno no implementado.
- **Hechizos de dominio**: Burning Hands (3d6), Fireball (8d6/10d6 upcast), Scorching Ray (3 rayos 2d6), Flame Strike (4d6+4d6 Radiante/Fire).
- **Divine Strike** (2d8 radiante, 1/turno al impactar).

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `LIGHT_DOMAIN_SPELLS`, tablas de nivel |
| `dnd_sim/rules/classes/cleric/subclasses/light.py` | `LightFeatures`, `apply_light`, Warding Flare, Radiance, Corona, hooks |
| `dnd_sim/rules/classes/cleric/actions.py` | `ChannelDivinityAction` (incluye Radiance of the Dawn, Corona of Light) |
| `dnd_sim/data/spell_parser.py` | Parsing de hechizos de dominio (Burning Hands, Fireball, Flame Strike, Scorching Ray, Faerie Fire, Wall of Fire) |
| `dnd_sim/rules/spells/actions.py` | Acciones de hechizo (AreaSaveAction, ConditionAction, SpellAttackAction) |
| `dnd_sim/rules/spells/casting.py` | `spell_action` con upcast |
| `tests/clases/test_light_domain.py` | 50 tests (Warding Flare, Radiance, Corona, hechizos, Faerie Fire, Wall of Fire) |
| `tests/fixtures/spells/*.json` | 6 fixtures (burning-hands, fireball, flame-strike, scorching-ray, faerie-fire, wall-of-fire) |
| `docs/clases/light_domain.md` | Este documento |
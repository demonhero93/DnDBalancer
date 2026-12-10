# Forge Domain (Dominio de la Forja, XGE 2014)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Bonus Proficiencies | Competencia con armadura pesada y herramientas de herrero (dato) |
| 3 | Blessing of the Forge | Al empezar el combate, bendice armadura (+1 CA) o arma (+1 atq/daño, mágica) |
| 3 | Domain Spells | Hechizos siempre preparados (ver tabla abajo) |
| 3 | Channel Divinity: Artisan's Blessing | **DATO sin efecto** (ritual 1 hora para fabricar objetos de metal) |
| 6 | Soul of the Forge | Resistencia a fuego; +1 CA si armadura pesada |
| 8 | Divine Strike | **DATO sin efecto** (clase base 2024 ya da Divine Strike en Blessed Strikes) |
| 17 | Saint of Forge and Fire | Inmunidad a fuego; con armadura pesada, resistencia B/P/S no mágica |

## Hechizos de dominio

| Nivel Clérigo | Hechizos | Notas |
|---------------|----------|-------|
| 3 | Identify, Searing Smite, Heat Metal, Magic Weapon | Identify filtrado (utilidad) |
| 5 | Elemental Weapon, Protection from Energy | — |
| 7 | Fabricate, Wall of Fire | Fabricate filtrado (utilidad/planar) |
| 9 | Animate Objects, Creation | Ambos filtrados (utilidad/planar) |

## Soportados (con efecto en combate)

- **Magic Weapon** (nivel 2, concentración, acción bonus): +1 a ataque y daño de arma no mágica (slot 2), +2 (slot 3-4), +3 (slot 5+). Reutilizado de Arcana Domain.
- **Wall of Fire** (nivel 4, concentración): daño de fuego en área, simplificado (sin posiciones). Reutilizado de Light Domain.
- **Searing Smite** (nivel 1, concentración, acción bonus): rider al impactar cuerpo a cuerpo con arma; daño de fuego extra + arde (salvación CON al inicio de turnos, termina al superar).
- **Heat Metal** (nivel 2, concentración, acción): simplificado. Objetivo: enemigo con armadura metálica (o humanoid si el modelo no distingue). Daño de fuego al lanzar sin salvación; salvación CON, si falla = Desventaja en ataques hasta inicio siguiente turno del Clérigo. Repetible como acción adicional mientras concentre.
- **Elemental Weapon** (nivel 3, concentración, acción): +1 atq, +1d4 daño elemental (ácido/frío/fuego/rayo/trueno, `pick` al lanzar) a arma no mágica aliada. Upcast: +2 atq/2d4 (slot 5-6), +3 atq/2d4 (slot 7+).
- **Protection from Energy** (nivel 3, concentración, acción): resistencia a un tipo (ácido/frío/fuego/rayo/trueno, `pick` entre los que algún enemigo pueda infligir).

## Filtrados (sin efecto de combate modelable)

Los siguientes hechizos permanecen en la tabla de dominio (fiel a XGE) pero `hechizo_soportado` devuelve `False` y no se ofrecen en combate:

- **Identify**: ritual, utilidad
- **Fabricate**: 1 minuto casteo / utilidad
- **Animate Objects**: 1 minuto casteo / concentración / utilidad
- **Creation**: 1 minuto casteo / utilidad

## Datos sin efecto (DATO)

Los siguientes datos existen en la implementación pero no tienen efecto mecánico en combate:

| Dato | Nivel | Motivo |
|------|-------|--------|
| Artisan's Blessing | 3 (CD) | Ritual 1 hora, fuera de combate |
| Divine Strike | 8 | Clase base 2024 ya da Divine Strike vía Blessed Strikes. Un Clérigo Forge NO obtiene daño de fuego extra por este rasgo. |

## DUDAS DE REGLA

1. **Heat Metal "armadura metálica"**: El motor no modela objetos metálicos en detalle. Criterio usado: enemigo vivo con `creature_type == "humanoid"` O armadura en lista conocida (`_METAL_ARMORS`: ring mail, chain shirt, scale mail, breastplate, half plate, plate, splint, chain mail). Si el modelo de Monster no conserva el dato de armadura, se usa `humanoid` como criterio alternativo. **Decisión**: implementado con ambos criterios; documentado en `_METAL_ARMORS` y en la comprobación de `creature_type`.

2. **Saint of Forge and Fire "ataque no mágico"**: Cómo decide el motor que un ataque es mágico. Se reutiliza `Attack.magical` (hechizos, armas mágicas, Bestial Soul nivel 6+) y el rasgo "Magic Weapons" de monstruo (loader fija `attack.magical = True` si la ficha tiene la habilidad). Si el motor no distingue, la resistencia se aplica a todo ataque de arma o natural salvo monstruos con Magic Weapons. **Decisión**: reutilizado `Attack.magical` + rasgo Magic Weapons; anotado en DUDAS.

3. **Blessing of the Forge punto de decisión**: Se toma en `on_turn_start` del rasgo ForgeFeatures en la primera ronda (`ctx.round == 1`), que se llama desde `begin_turn` antes de la política del turno. Su `pick` solo consume RNG para PJ Forge; el RNG de los demás no cambia. Se revierte en `reset()` del rasgo (limpia AC, quita `magical` del arma, quita trait de bonus).

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Blessing of the Forge** | `pick` uniforme entre armadura (si CA > 10+DEX) y arma no mágica cuerpo a cuerpo (si hay). Si solo una opción, sin RNG. Armadura: +1 CA. Arma: +1 atq/daño, `magical=True`, trait `grant_attack_modifiers`. Revierte en `reset()`. | Sin descansos, al empezar cada combate. Solo al propio Clérigo. |
| **Heat Metal simplificado** | Objetivo: enemigo vivo con armadura metálica (lista `_METAL_ARMORS`) O `humanoid`. Daño fuego al lanzar (sin salvación). Salvación CON vs CD conjuros: si falla = Desventaja en ataques hasta inicio siguiente turno del Clérigo. Repetible como acción adicional (compitiendo con otras) mientras concentre y objetivo viva. No gasta slot, no activa R5 (no es lanzar hechizo). | Motor no modela objetos metálicos. "Soltar objeto" y pruebas de característica = DATO. |
| **Soul of the Forge (6)** | Resistencia a fuego (añade `DamageType.FIRE` a `resistances`). +1 CA si `armadura_pesada=True` (parámetro de `apply_forge`, por defecto True). Se suma a Blessing of the Forge. | Aplicado al construir PJ (nivel ≥6), sin RNG. |
| **Saint of Forge and Fire (17)** | Inmunidad a fuego (quita resistencia, añade a `immunities`). Si `armadura_pesada`: resistencia a contundente/perforante/cortante **no mágico** (añade a `nonmagical_resistances`). Reutiliza `Attack.magical` + rasgo Magic Weapons para distinguir ataques mágicos. | Inmunidad sustituye a resistencia. Resistencia B/P/S solo contra no mágico. |
| **Elemental Weapon** | Solo arma no mágica (`magical==False`) sin otro hechizo de arma activo. Tipo de daño `pick` entre 5 al lanzar. Bonus atq/daño según slot (tabla en fixture). Daño extra pasa por resistencias, crítico duplica dados. Termina con concentración. | Reutiliza mecanismo Magic Weapon + concentración PJ. |
| **Protection from Energy** | Resistencia a 1 tipo (`pick` entre los 5 que AL MENOS UN enemigo pueda infligir). Si motor no puede enumerar tipos de daño de enemigo, `pick` entre los 5. No se ofrece si ya concentra en él ni si no hay tipo con efecto posible. Termina con concentración. | Reutiliza mecanismo resistencia temporal de Aura of Life. |
| **Searing Smite** | Acción adicional, concentración. Rider en primer impacto cuerpo a cuerpo con arma: daño fuego extra (fixture, escala por slot, críticos duplican). Objetivo arde: salvación CON fixture al inicio de sus turnos; éxito termina. Pierde concentración = termina rider y ardor. Respeta R5 (solo truco 1 acción si usa acción adicional para esto). | Patrón: riders `after_dealing_hit` (Stunning Strike Monk) + efectos por objetivo ligados a concentración (Faerie Fire). |

## Escenario dorado: `subclase_cleric_forge_17`

**Nivel:** 17 (Saint of Forge and Fire activo)

**Equipo PJ (Forge Domain):**
- Clérigo Forge 17 (WIS 16, CON 14, HP ~130, armadura pesada, Divine Strike 2d8 radiante)
- **Campeón aliado** (Guerrero 17, HP ~160, 3 ataques/turno)
- Armadura pesada (CA base +1 Soul of the Forge +1 Blessing of the Forge si elige armadura)

**Enemigos:**
- Gladiador (CR 5, multiataque, HP ~150, CA 16)
- Ogro (CR 2, gran maza, HP ~59)
- Stone Golem (CR 10, armadura metálica para Heat Metal, HP ~178)
- Adult Red Dragon (CR 17, daño de fuego para probar inmunidad, HP ~256)

**Semilla:** fija (reproducible, distinto patrón que Life/Light/Arcana)

**Qué prueba:**
- **Blessing of the Forge**: +1 CA (armadura) O +1 atq/daño arma mágica (pick)
- **Soul of the Forge**: Resistencia fuego + CA total (base +1 Soul +1 Blessing si armadura)
- **Searing Smite**: Acción adicional, rider cuerpo a cuerpo, daño fuego extra + arde (salvación CON)
- **Heat Metal**: Sobre Stone Golem (armadura metálica). Daño fuego + salvación CON → Desventaja ataques si falla. Repetible acción adicional.
- **Elemental Weapon**: Acción, concentración, +1 atq +1d4 elemental (pick 5 tipos) a arma aliada no mágica
- **Protection from Energy**: Resistencia a tipo que enemigo inflija (pick entre tipos de daño de enemigos)
- **Saint of Forge and Fire**: Inmunidad fuego (daño 0 vs Red Dragon). Resistencia B/P/S no mágica (vs Gladiador/Ogro/Golem ataques naturales). No reduce daño mágico (hechizos, Magic Weapons).
- **Artisan's Blessing / Divine Strike**: DATO (no añaden daño ni opciones).

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/core/classes/cleric.py` | `FORGE_DOMAIN_SPELLS`, `_METAL_ARMORS`, `_FORGE_DOMAIN_SUPPORTED`, `_FORGE_ELEMENTAL_TYPES` |
| `dnd_sim/rules/classes/cleric/subclasses/forge.py` | `ForgeFeatures`, `apply_forge`, Blessing of the Forge, Heat Metal, Elemental Weapon, Protection from Energy, Searing Smite |
| `dnd_sim/data/spell_parser.py` | `_parse_forge_domain_spells` (Searing Smite, Heat Metal, Elemental Weapon, Protection from Energy) |
| `dnd_sim/rules/classes/cleric/__init__.py` | Registro subclase `forge` en `CLERIC_CLASS` |
| `tests/fixtures/spells/searing-smite.json` | Fixture Searing Smite |
| `tests/fixtures/spells/heat-metal.json` | Fixture Heat Metal |
| `tests/fixtures/spells/elemental-weapon.json` | Fixture Elemental Weapon |
| `tests/fixtures/spells/protection-from-energy.json` | Fixture Protection from Energy |
| `tests/clases/test_forge_domain.py` | Tests por tema: Blessing of the Forge, Soul of the Forge, hechizos, Saint of Forge and Fire, Heat Metal, Searing Smite |
| `docs/clases/forge_domain.md` | Este documento |
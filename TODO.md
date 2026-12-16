# TODO — Drakewarden (O42)

## Plan
- [x] O42a · Reconocimiento y plan (sin cambios de código)
- [x] O42b · Extraer lo común del compañero (refactor puro, condicional) — omitido: la lógica del Beast Master (turno durante Ranger, sacrificar ataque, stat block PHB 2024) difiere sustancialmente del Drakewarden (turno después de Ranger, solo Bonus Action, stat block Fizban's). No hay base común generalizable sin forzar abstracción.
- [x] O42c · Núcleo puro de escala (core/classes/ranger.py)
- [x] O42d · El drake como Combatant (rules/classes/ranger/subclasses/drakewarden.py)
- [x] O42e · Turno, órdenes e invocación
- [x] O42f · Infused Strikes
- [x] O42g · Nivel 7 y parte ofensiva del 15 (Magic Fang, Resistance, Empowered Bite)
- [x] O42h · Nivel 11: Drake's Breath
- [x] O42i · Reflexive Resistance (nivel 15) - ya implementado como parte de O42g
- [x] O42j · Cierre (dorado, docs, verificación completa)

## Pendiente (aplazado, con razón y dónde retomarlo)

- O42i: Reflexive Resistance - si cuesta más de un paso o rompe alguna invariante, déjalo descrito aquí sin implementarlo

## Sorcerer (O43) — Implementado ✓

- [x] O43a · core/classes/sorcerer.py (datos puros, tablas, Metamagic costs, Wild Magic Surge 50, Psionic Spells, Divine Soul affinity)
- [x] O43b · rules/classes/sorcerer/features.py (SorcererFeatures, apply_sorcerer, Font of Magic, Sorcerous Restoration)
- [x] O43c · rules/classes/sorcerer/actions.py (FontOfMagicAction, MetamagicAction)
- [x] O43d · 7 subclases: draconic, wild_magic, aberrant_mind, clockwork_soul, divine_soul, shadow_magic, storm_sorcery
- [x] O43e · Registro SORCERER_CLASS + exports en core/classes y rules/classes
- [x] O43f · Tests unitarios + integración (121 tests, todos pasan)
- [x] O43g · Graphify actualizado (14,885 nodos)

## Pendiente Sorcerer (O43)

- [ ] O43h · Golden scenarios: tools/dorado.py --guardar (bloqueado por error preexistente Druid quipper)
- [ ] O43i · docs/clases/sorcerer.md — CREADO
- [ ] O43j · Actualizar TODO.md y PASOS-ANTERIORES.txt — PENDIENTE

## Dudas de regla (resueltas)

- Wild Magic Surge: tabla completa 50 entradas PHB 2024 ✓
- Aberrant Mind Level 3: Psionic Spells PHB'24 p145 ✓
- Divine Soul XGE p50: acceso lista cleric + hechizo affinidad ✓
- Quickened Spell: coste 2pts, no level 1+ antes/después mismo turno ✓
- Sorcerous Restoration: nivel 20, short rest, nivel//2 pts, 1/long rest ✓
- [x] O42a · Reconocimiento y plan (sin cambios de código)
- [x] O42b · Extraer lo común del compañero (refactor puro, condicional) — omitido: la lógica del Beast Master (turno durante Ranger, sacrificar ataque, stat block PHB 2024) difiere sustancialmente del Drakewarden (turno después de Ranger, solo Bonus Action, stat block Fizban's). No hay base común generalizable sin forzar abstracción.
- [x] O42c · Núcleo puro de escala (core/classes/ranger.py)
- [x] O42d · El drake como Combatant (rules/classes/ranger/subclasses/drakewarden.py)
- [x] O42e · Turno, órdenes e invocación
- [x] O42f · Infused Strikes
- [x] O42g · Nivel 7 y parte ofensiva del 15 (Magic Fang, Resistance, Empowered Bite)
- [x] O42h · Nivel 11: Drake's Breath
- [x] O42i · Reflexive Resistance (nivel 15) - ya implementado como parte de O42g
- [x] O42j · Cierre (dorado, docs, verificación completa)

## Pendiente (aplazado, con razón y dónde retomarlo)
- O42i: Reflexive Resistance - si cuesta más de un paso o rompe alguna invariante, déjalo descrito aquí sin implementarlo

## Dudas de regla
- (se irán añadiendo según avancen los pasos)
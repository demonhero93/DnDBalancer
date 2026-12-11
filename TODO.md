## SIGUIENTE
- [x] Implementar Peace Domain (Cleric subclase) — O39a–O39i
- [x] Trickery Domain y War Domain del Cleric

## PLAN OPTIMIZACIÓN
- [x] O38a: Reconocimiento y plan (sin código)
- [x] O38b: Esqueleto de Order Domain y hechizos de dominio
- [x] O38c: Divine Strike psíquico (nivel 8, 2d8 en el 14), reutilizando Blessed Strikes
- [x] O38d: Voice of Authority (nivel 3): ataque por reacción de aliado tras lanzar hechizo
- [x] O38e: Channel Divinity: Order's Demand (nivel 3): Encantado hasta siguiente turno o daño
- [x] O38f: Hechizos de dominio con efecto: Hold Person y Heroism, con fixtures
- [x] O38g: Embodiment of the Law (nivel 6): reserva de usos y variante acción adicional
- [x] O38h: Order's Wrath (nivel 17): maldición al impactar Divine Strike, 2d8 psíquico al aliado
- [x] O38i: Cierre: escenario dorado, docs, índices, verificación, graphify
- [x] O39a: Reconocimiento y plan Peace Domain
- [x] O39b: Esqueleto Peace Domain + Implement of Peace + Potent Spellcasting + Domain Spells
- [x] O39c: Emboldening Bond (acción, vínculos, 1d4/turno)
- [x] O39d: Balm of Peace (Channel Divinity, reparto curación)
- [x] O39e: Protective Bond (nivel 6) + Expansive Bond (nivel 17)
- [x] O39f: Beacon of Hope + Aura of Purity (hechizos concentración)
- [x] O39g: Warding Bond (hechizo, +1 CA/saves, Resistencia, reflexión)
- [x] O39h: Sanctuary (hechizo bonus action, save SAB vs ataques)
- [x] O39i: Cierre: escenario dorado nivel 17, docs, verificación
- [x] EK/AT sobre helper genérico (ya implementado en third_caster.py)
- [x] Escenario dorado `subclase_cleric_grave_17` (Grave + Campeón vs Gladiador + Ogros + Undead)

## PLAN REVISIÓN COMPLETA CLÉRIGO (O45-O53)
- [x] O45: Refactor Channel Divinity Registry (actions.py)
- [x] O46: Helper genérico _añadir_hechizos_dominio_genérico (features.py) + Life Domain
- [x] O47: Estandarizar Hook Chaining (_encadenar_hook en features.py)
- [x] O48: Divine Strike Consistency (divine_strike_damage_types en ClericFeatures)
- [x] O49: Completar Spell Parsing (Grave, Peace, Twilight domain spells)
- [ ] O50: Revisar Documentación y DUDAS DE REGLA
- [ ] O51: Tests de Integración Cross-Domain
- [ ] O52: Optimizaciones de Rendimiento
- [ ] O53: Cierre y Verificación Final

## DUDAS DE REGLA
- Voice of Authority: cómo el aliado decide usar su reacción (política de reacciones del proyecto)
- Order's Demand: semántica de Encantado en el motor (restricción de objetivo al Clérigo)
- Hold Person: condición Paralizado y salvación repetida al final del turno ligada a concentración
- Heroism: PG temporales (no acumulación) e inmunidad temporal a Asustado
- Embodiment of the Law: orden acción/acción adicional del motor (R5: tras acción adicional solo truco 1 acción)
- Divine Strike psíquico: reutilizar el de Blessed Strikes sin duplicar "una vez por turno"
- Order's Wrath: cómo identificar aliados distintos del Clérigo para el rider

## PENDIENTES CONOCIDOS
- [x] Trickery Domain y War Domain del Cleric
- [x] Hechizos de dominio filtrados de Life, Light, Arcana, Forge (Order: Command, Zone of Truth, Slow, Compulsion, Locate Creature, Commune, Dominate Person)
- [x] Wall of Fire con posiciones reales
- [ ] Greater Divine Intervention
- [ ] Verificación final de Fighter EK
- [ ] Blessing of the Forge sobre aliados (futuro)
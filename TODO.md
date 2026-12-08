## SIGUIENTE
- (completado) Forge Domain implementado y verificado

## PLAN OPTIMIZACIÓN
- [x] O<N>a: Reconocimiento y plan (sin código)
- [x] O<N>b: Esqueleto de Forge Domain y hechizos de dominio
- [x] O<N>c: Blessing of the Forge
- [x] O<N>d: Soul of the Forge (nivel 6)
- [x] O<N>e: Elemental Weapon y Protection from Energy
- [x] O<N>f: Searing Smite y Heat Metal simplificado
- [x] O<N>g: Saint of Forge and Fire (nivel 17)
- [x] O<N>h: Cierre: escenario dorado, docs, índices, verificación

## DUDAS DE REGLA
- Heat Metal: criterio para "armadura metálica" — si Monster no conserva el dato, usar `creature_type == "humanoid"` como criterio alternativo (implementado con lista `_METAL_ARMORS` + check `creature_type`)
- Saint of Forge and Fire: cómo decide el motor que un ataque es mágico — reutilizar `Attack.magical` y rasgo "Magic Weapons" de monstruo (implementado)
- Blessing of the Forge: punto exacto de preparación de combate donde se toma la decisión sin alterar RNG de otras clases — `on_turn_start` en primera ronda (`ctx.round == 1`) desde `begin_turn` (implementado)

## PENDIENTES CONOCIDOS
- Trickery Domain y War Domain del Cleric
- Hechizos de dominio filtrados de Life, Light, Arcana, Forge (añadidos Forge)
- Wall of Fire con posiciones reales
- Greater Divine Intervention
- EK/AT sobre helper genérico
- Verificación final de Fighter EK
- Blessing of the Forge sobre aliados (futuro)
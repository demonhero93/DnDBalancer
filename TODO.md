# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-12-07.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt y ARCHITECTURE.md.

## SIGUIENTE

O30f — Drunken Master: añadir escenario dorado `subclase_monk_drunken_master_17` a `tools/dorado.py` (nivel 17, gladiador, ogro, campeón aliado, suficientes enemigos para Frenzy), docs/clases/drunken_master.md completo, índices, `python tools/mapa.py`, verificación completa, `graphify update .`. Commit: "O30f: cierre de Drunken Master".

O31f — Warrior of Elements: añadir escenario dorado `subclase_monk_elements_17` a `tools/dorado.py` (nivel 17, gladiador, ogro, campeón aliado, suficientes enemigos para Burst y Destructive Stride), docs/clases/elements.md completo, índices, `python tools/mapa.py`, verificación completa, `graphify update .`. Commit: "O31f: cierre de Warrior of Elements".

## PLAN OPTIMIZACIÓN — resumen

O0–O27: **completados** (historia en PASOS-ANTERIORES.txt). Incluye: refactor core/classes, inventario puntos de extensión, estado cuantitativo, comparación dorada, poda de contexto, verificador único, red seguridad datos, funciones largas, engine/combat/attack, 2ª pasada tests, limpieza mecánica + damage.py, Rogue PHB 2024 (base + 9 subclases: Assassin, Inquisitive, Mastermind, Phantom, Scout, Soulknife, Swashbuckler, Thief, Arcane Trickster), Monk PHB 2024 (base + 10 subclases: Ascendant Dragon, Astral Self, Drunken Master, Warrior of Elements, Kensei, Long Death, Mercy, Open Hand, Shadow, Sun Soul).

Pendientes de cierre explícito (escenario dorado + docs + índices + verificación):
- [x] O28f — Ascendant Dragon (nivel 17) ✓
- [x] O29f — Astral Self (nivel 17) ✓
- [ ] O30f — Drunken Master (nivel 17) — falta escenario en dorado.py
- [ ] O31f — Warrior of Elements (nivel 17) — falta escenario en dorado.py
- [x] O32f — Kensei (nivel 17) ✓
- [x] O33f — Long Death ✓
- [x] O34f — Mercy ✓
- [x] O35f — Open Hand ✓
- [x] O36f — Shadow ✓
- [x] O37f — Sun Soul ✓

## DUDAS DE REGLA

(Sin entradas — formato: `DUDA DE REGLA: <habilidad> — <qué no quedó claro> — <interpretación elegida>`)

## PENDIENTES CONOCIDOS (compactados)

### Simulador
- Skirmisher (Scout): sin movimiento/posiciones → dato sin efecto.
- `_RNG_CREACION` módulo no se resemilla por PJ: creación depende del historial de `apply_class` en el proceso. Dorado estable en proceso nuevo. Reabrir solo como paso propio.
- LSP `vscode-html` y `vscode-css`: desactivar para este repo.
- Push a `origin`: commits locales sin push (`git log origin/main..HEAD`).

### Monje: subclases PHB 2024
- **Completadas (O28–O37)**: Ascendant Dragon, Astral Self, Drunken Master, Warrior of Elements, Kensei, Long Death, Mercy, Open Hand, Shadow, Sun Soul — 10/10.
- **Pendientes**: Otras a decidir por el maintainer.

### Fighter: pendientes reales
- Subclases: 8/8 registradas (Arcane Archer, Battle Master, Cavalier, Champion, Eldritch Knight, Psi Warrior, Rune Knight, Samurai).
- EK: verificación final pytest+capas pendiente en PASOS.
- EK pendientes (solo si sim modela): distancia/movimiento, reacciones de hechizo, rituales/utilidad, restricción escuelas PHB, "contra hechizo del dueño" exacto, War Bond y Arcane Charge = datos sin efecto.
- Samurai: 4 datos sin efecto congelados (idioma, pruebas sociales, recuperación Fighting Spirit, salvaciones de muerte).
- Maestrías: Cleave, Nick pendientes; Push, Slow = `EFECTOS_SIN_EFECTO` (sin movimiento).
- Two-Weapon Fighting: dato sin efecto.
- Arcane Archer: 7 efectos parciales (sin movimiento/visión/posiciones); Ever-Ready Shot = decisión de diseño congelada.
- Psi Warrior: Protective Field en fase 1a; Concentración simple; recuperación dados en descanso corto cuando exista.
- Champion: Heroic Warrior, Defy Death = datos sin efecto.
- Rune Knight: límites congelados como datos sin efecto (sin posiciones/movimiento/salvaciones tipadas).

### Pícaro: pendientes reales
- Subclases: 9/9 implementadas (falta Arcane Trickster — receta en `docs/receta_subclase_rogue.md`).
- Datos sin efecto congelados: Thieves' Cant, Cunning Action Dash/Disengage/Withdraw, Hide ignora cobertura.
- Poisoner's Kit: kwarg de creación `poisoner_kit=True`.
- Stroke of Luck: 1 uso/combate; recuperación en descanso corto fuera de alcance.
- Validación armas: hoy solo Finesse; oficial permite simples/marciales con Finesse o Light — cambiar en paso propio.

### Hechizos PJ: límites del modelo (no deuda)
- Rituales: `ignored` (10 min no modelados).
- Utilidad/buffs sin efecto de combate: `ignored` (Jump, Mage Hand, Detect Magic, Invisibility...).
- Reacciones de hechizo: fuera del pool (`action_type != ACTION`).
- Acción bonus: requiere modelar regla PHB "tras bonus no queda acción ≥1".
- Pact Magic (Brujo): `ValueError` a propósito; necesita tabla + tests.
- Preparar/cambiar entre combates: `preparar_hechizos` fija al crear PJ.
- Componentes/materiales: sin coste ni foco.
- Recuperación espacios en jornada: `reset()` solo al empezar combate.
- Distancias/rango: sin comprobación.
- `spell_slots_spent` no agregado en `run_many` (~4 líneas, patrón `action_uses`).

### Cómo añadir clase lanzadora / subclase Fighter
- Recetas en secciones completas del TODO original (archivadas en PASOS-ANTERIORES.txt).

## TODOs en código (marcados `# TODO`)

- Path of the Giant: Mighty Impel alcance 9 m y "criatura voluntaria" no modelados.
- Path of Wild Magic: tabla Wild Surge de memoria (entrada 8 = "Pendiente"); Bolstering Magic sin espacios de conjuro → dato.
- Path of the World Tree: `Attack.properties`/`mastery` nuevos con defaults vacíos; loader no los rellena.

## Grafo y verificación

- `.graphify_labels.pending.json`: etiquetas sin confirmar.
- Mantener GRAPH_REPORT.md y grafo al día tras cambios.
- Verificación obligatoria: `python tools/verificar.py`; `--rapido` omite suite completa. Si cambia estructura: `graphify update .`.

## Rutina sugerida al abrir sesión

1. Leer este archivo.
2. `git status` → ¿trabajo sin commitear?
3. `pytest -q` → ¿suite en verde? (sin red; usa `cache/monsters/`)
4. Empezar tarea nueva.
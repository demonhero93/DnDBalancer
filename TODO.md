# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-11-22.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt
(bloques de cada sesión) y ARCHITECTURE.md.

## SIGUIENTE

O3 · Tests: helpers compartidos: confirmar repetición con
`grep -c "def _abilities"` etc., crear `tests/helpers/` + `conftest.py`
mínimo, migrar por lotes de ~5 ficheros (mismo recuento y verde en
cada lote).

## PLAN OPTIMIZACIÓN

O0 · Medición y red de seguridad (2026-11-22) — [x]
- Línea base: 1729 tests coleccionados · 1724 en verde · 5 rojos
  (preexistentes de a3a75e5: `PARTY_TEMPLATES` bajó de 5 a 2
  plantillas; los tests piden `_build_party(5)`) · pytest ~46 s.
- `tools/medir.py` (nuevo, se conserva): 164 ficheros · 52 705
  líneas (dnd_sim 24 271 + tests 28 075 + tools) · 47 ficheros >400
  líneas · 19 funciones >80 líneas.
- Top ficheros: `test_battle_master.py` 1739, `test_rune_knight.py`
  1737, `test_fighter.py` 1254, `attack.py` 1026, `spell_parser.py`
  744, `conditions.py` 654, `arcane_archer.py` 636, `loader.py` 610.
- Top funciones: `load_monster` 452, `attack_roll` 318,
  `_run_combat` 261, `parse_spell` 257, `parse_condition_effects`
  189, `simulate` 142, `attack_modifiers` 142.
- Tokens aprox. (chars/4): AGENTS 2 275 · ARCHITECTURE 6 636 ·
  TODO 2 675 · PASOS 7 348 · GRAPH_REPORT 11 050 · PROMPT 4 073.
- `tools/dorado.py` (nuevo): 3 escenarios × n=300 semillas fijas
  (Barbaro/gladiator, Eldrich_Knight/ogre, grupo/lich);
  `tools/dorado.json` guardado ANTES de tocar fuente; `--comparar`
  imprime `OK`.
- Duraciones top: `test_politica_elige_el_aliento…` 2.14 s,
  `test_un_1_natural_sigue_fallando…` 1.98 s.

F0 · Reparar 5 tests rojos de a3a75e5 — [x] (commit «F0: …»)
- `test_beast::test_plantilla_barbaro_con_beast`,
  `test_cavalier::test_el_flag_charge_p_llega_al_rasgo`,
  2× `test_eldritch_knight::test_build_party…`,
  `test_skills::test_las_habilidades_de_los_pj_salen_de_la_clase`.
- Causa: `a3a75e5` dejó `PARTY_TEMPLATES` con 2 plantillas;
  `_build_party(5)` lanzaba `ValueError: El grupo debe tener entre 1
  y 2 personajes` (y el test del Cavalier reventaba con `lista` en
  `apply_fighter`). Solución: restaurar las 6 plantillas
  (Guerrero/Pícaro/Monje/Clérigo/Barbaro/Eldrich_Knight) manteniendo
  los valores de a3a75e5 (Barbaro hp60/beast, nombre
  `Eldrich_Knight`). 1729/1729 en verde.
- `tools/dorado.json` regenerado (el stream de `_RNG_CREACION`
  cambió con el layout; ver PENDIENTES).

O1 · Arranque barato — [x] (2026-11-22, commits a4e5fae + 5b17972)
- `AGENTS.md` reescrito: 120 líneas (antes 209) con invariante Temerario,
  §2, §3, §4, §6 (resumen) y §7 del prompt. Overlay rldyour previo
  preservado en `.opencode/AGENTS-rldyour-overlay.md` (era un fichero
  externo sin relación con este repo; el repo `rldyour-opencode` no
  existe en local).
- `tools/mapa.py` → `MAPA.md` (104 líneas, 100 módulos): ruta · líneas ·
  primera frase del docstring · hasta 6 nombres públicos. Añadido a
  VERIFICACIÓN HABITUAL (PASOS) y a «Cómo comprobar que todo sigue en
  orden» (ARCHITECTURE.md).
- TODO/PASOS ya estaban reordenados en O0 (SIGUIENTE/PLAN/DUDAS/
  PENDIENTES).
- Verificación: 1729 passed · dorado OK · capas 1 excepción ·
  arquitectura 3 passed · mapa OK · graphify OK.

O2 · ARCHITECTURE.md ligero — [x] (2026-11-22)
- `grep -rn ARCHITECTURE tests tools`: solo docstrings (test de
  arquitectura:11 y capas.py:10), ningún test lee el fichero → seguro
  mover.
- 9 ficheros en `docs/clases/` (copia literal, 327 líneas):
  arcane_archer, battle_master, cavalier, champion, psi_warrior,
  rune_knight, samurai, hechizos_pj, eldritch_knight.
- ARCHITECTURE.md 453 → 146 líneas: secciones de clase sustituidas por
  índice «## Clases, subclases y hechizos: detalle» con enlaces;
  carpetas/capas/excepción/fachadas/guaridas/imports diferidos/
  «Cómo comprobar» intactos.
- Verificación: 1729 passed · dorado OK · capas 1 excepción ·
  arquitectura 3 passed · mapa OK · graphify OK.

O3 · Tests: helpers compartidos — [ ]
- `grep -c "def _abilities"` etc. para confirmar repetición.
- `tests/helpers/` + `conftest.py` mínimo; migrar por lotes de ~5
  ficheros; mismo recuento y verde en cada lote.
- Ficheros >600 líneas con temas mezclados: partir.

O4 · Fuente: helpers repetidos en clases — [ ]
- Verificar con `grep` equivalencia de `_en_5_pies`, `_es_aliado`,
  `_orden_tamano`, `_armas_melee_*`, `_aliados_elegibles`, `_rasgo`,
  `_contexto` antes de unificar en `rules/classes/common`.

O5 · Fuente: puntos calientes — [ ]
- `attack_roll` (318 líneas): descomponer en privadas SIN cambiar
  orden de RNG; preferir funciones en el mismo módulo (§3.6).
- `load_monster` (452), `_run_combat` (261), `parse_spell` (257):
  partir solo si supera umbral justificado.
- Un fichero por paso.

O6 · Cierre — [ ]
- `graphify update .`; tabla antes/después en PASOS; limpiar TODO.

## DUDAS DE REGLA

(Formato de §6.1.4: `DUDA DE REGLA: <habilidad> — <qué no quedó
claro> — <interpretación elegida>`. Sin entradas.)

## PENDIENTES CONOCIDOS

Lo previo de este archivo (secciones siguientes) queda como bloque de
pendientes conocidos.

- Push a `origin`: hay commits locales sin push (ver
  `git log origin/main..HEAD`).
- `_RNG_CREACION` de módulo (`rules/classes/*`: `random.Random(0)`
  a nivel de módulo) NO se resemilla por PJ: la creación depende del
  historial de `apply_class` en el proceso. Detectado por
  `tools/dorado.py` (escenario grupo variaba entre corridas en el
  mismo proceso). Dorado es estable en proceso nuevo. Reabrir SOLO
  como paso propio: resembrar cambiaría picks de creación (comportamiento).

## TODOs en código (marcados `# TODO`)

- Path of the Giant (`rules/classes/barbarian/subclasses/giant.py`):
  - Mighty Impel: alcance 9 m y «o criatura voluntaria» no modelados;
    solo se usa contra un enemigo con GRAPPLED (simplificación del
    enunciado). La decisión de usarlo o no la hace el `pick` del
    encuentro entre acciones candidatas (patrón Intimidating
    Presence).
- Path of Wild Magic (`rules/classes/barbarian/subclasses/wild_magic.py`):
  - La tabla Wild Surge de 8 efectos va de memoria [VERIFICAR]: si el
    usuario aporta el texto oficial, ese manda. La entrada 8 ocupa la
    ranura con «Pendiente» (sin efecto mecánico).
  - Bolstering Magic (6): acción adicional que da 1d3 a ataques y
    pruebas o recupera un espacio de conjuro [VERIFICAR texto]: sin
    bono plano a la tirada ni espacios de conjuro en el motor, sin
    efecto — solo dato (no se creó un hook solo por esto).
- Path of the World Tree (`rules/classes/barbarian/subclasses/world_tree.py`):
  - `Attack.properties`/`Attack.mastery` son campos nuevos con defaults
    vacíos: el loader NO los rellena, así que Battering Roots solo se
    activa en armas construidas en código con esas propiedades.

## Fighter: pendientes reales

- **Subclase pendiente**: Ninguna — las 8/8 registradas en
  `CLASSES["fighter"].subclasses`: Arcane Archer, Battle Master,
  Cavalier, Champion, Eldritch Knight (añadida 2026-11-16, commits
  A1-A7), Psi Warrior, Rune Knight y Samurai.
- **EK — verificación final sin marcar**: la casilla del plan quedó
  abierta (el grafo sí se regeneró, commit 1102662); falta constancia
  de pytest + capas en PASOS. Marcarla o anotar el motivo.
- **EK — pendientes reales** (reabrir SOLO con regla nueva del sim):
  distancia/movimiento (War Magic y hechizos sin alcance modelado),
  reacciones de hechizo, rituales/utilidad del pool, restricción PHB
  de escuelas (evocación/abjuración) si la confirma el maintainer,
  «contra hechizo del dueño» exacto (marker en
  `PJSpellAction.execute` en vez del shortcut `ctx.actor is owner`);
  War Bond y Arcane Charge = datos sin efecto.
- **Samurai — datos sin efecto congelados** (reabrir SOLO si el sim
  modela la mecánica; tests en `tests/clases/fighter/test_samurai.py`):
  - Bonus Proficiency: el idioma alternativo (sin modelo de idiomas).
  - Elegant Courtier: bonificador igual al mod SAB en
    Perspicacia/Persuasión (sin pruebas sociales en combate).
  - Tireless Spirit: recuperar 1 uso de Fighting Spirit al tirar
    iniciativa (cada combate empieza con usos completos, criterio
    Ever-Ready Shot).
  - Strength Before Death: salvaciones de muerte (SBD difiere el
    turno extra; reabrir SOLO si existan salvaciones de muerte).
- **Maestrías sin efecto** (`rules/mastery.py`): Cleave (segundo
  objetivo adyacente) y Nick (ataque ligero extra) pendientes; Push y
  Slow son `EFECTOS_SIN_EFECTO` con `# TODO` (sin sistema de
  movimiento).
- **Two-Weapon Fighting**: dato sin efecto hasta que exista el ataque
  adicional (docstring de `fighter/features.py`).
- **Arcane Archer — efectos parciales** (motivo en el docstring de
  `arcane_archer.py`):
  - Grasping Arrow: velocidad -10 y 2d6 al moverse → sin sistema de
    movimiento; hoy solo daño.
  - Shadow Arrow: «no ve a más de 5 pies» → sin modelo de visión;
    hoy solo daño + salvación DES.
  - Banishing Arrow: la inatacabilidad del destino no está modelada;
    hoy incapacitado 2 rondas.
  - Seeking Arrow: «aprendes la ubicación» y «sin camino → la flecha
    desaparece» → sin posiciones; daño + salvación completos.
  - Enfeebling Arrow (aproximación documentada): mitad solo de ataques
    con arma no mágicos y hasta la ronda+1 («hasta el inicio de tu
    siguiente turno»).
  - Ever-Ready Shot (10): decisión de diseño (NO deuda), congelada en
    `test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate`:
    cada combate empieza con los usos completos. Reabrir solo si el
    sim modela más de un combate por descanso.
- **Psi Warrior**: Protective Field usa el punto central de
  `inflict_damage` (fase 1a), así que no aplica el «solo daño de
  ataques». Concentración de Telekinetic Master = versión simple (sin
  salvaciones de CON, ver PASOS casilla A8). Recuperación de dados por
  descanso corto: cuando existan descansos.
- **Champion**: Heroic Warrior y Defy Death son dato sin efecto:
  reabrir SOLO si el sim modela Inspiración Heroica o salvaciones de
  muerte, respectivamente.
- **Rune Knight**: límites congelados como dato sin efecto en
  `tests/clases/fighter/test_rune_knight.py` (velocidad, alcance, distancias, runas
  despertadas, pruebas características de Storm, ventaja de Hill en
  salvaciones de veneno): sin posiciones ni movimiento, ningún efecto
  mide distancia. Reabrir solo si existe sistema de movimiento/
  posiciones o salvaciones tipadas.

## Fighter: cómo añadir una subclase

Receta (patrón bárbaro, ver `barbarian/subclasses/`; ejemplos de
fighter: `arcane_archer.py`, `cavalier.py`, `champion.py`,
`psi_warrior.py`, `samurai.py` y `eldritch_knight.py`; en paquete
`battle_master/` y `rune_knight/`):

1. Crear `rules/classes/fighter/subclasses/<clave>.py` con un
   `SubclassDef(name="<nombre visible>", class_name="fighter",
   min_level=3, apply=...)` y su rasgo (`Trait`) con los hooks
   necesarios. Si supera ~700 líneas, paquete con `__init__.py`
   (docstring de decisiones + `apply_*` + `_RNG_CREACION` + reexport),
   `features.py` (rasgo) y `actions.py` (acciones bonus); reapuntar los
   `monkeypatch` de `bm_mod`/`rk_mod` al submódulo donde vive el nombre
   parcheado (ver `battle_master/`, `rune_knight/`).
2. Registrar en `rules/classes/fighter/__init__.py`: importar la
   `SubclassDef` y añadirla al dict `subclasses` del `FIGHTER_CLASS`.
3. Reexportar la API en `rules/classes/__init__.py` y en la fachada
   `dnd_sim/__init__.py` (import + `__all__`) si expone símbolos
   nuevos.
4. Tests: `tests/clases/<clase>/test_<clave>.py` en español (registro, apply por
   `apply_class("fighter", subclass_name="<clave>", level=3)`, rasgos).
   Si un test existente congela el registro de subclases del fighter,
   explicarlo ANTES de tocarlo.
5. Actualizar `ARCHITECTURE.md` (tabla de paquetes con fachada) y el
   bloque Guerrero de `PASOS-ANTERIORES.txt`.

## Hechizos de PJ: pendientes reales

Límites del modelo actual (NO son deuda: cada uno se cierra aquí con
motivo y dependencia):

- **Rituales** (`ritual: true`): el parser los marca `ignored` (10 min
  de canalización no modelados). Dependencia: decidir si un ritual
  cuenta como acción o como tiempo fuera de combate.
- **Utilidad sin efecto de combate** (Jump, Mage Hand, Detect Magic...):
  `ignored` porque no alteran PV/CA/condiciones. Dependencia: modelo
  de objetos y movimiento (fuera de alcance de la sesión).
- **Buffs sin efecto modelable** (Invisibility: «ilusión sin estado en
  el rival»): ídem, mismo motivo y dependencia.
- **Reacciones de hechizo** (Shield, Absorb Elements, Counterspell):
  `action_type != ACTION` → fuera del pool. Dependencia: decidir cómo
  encaja una reacción de PJ en el helper de reacción del encuentro
  (hoy pensado para monstruos) y el gasto de espacio en turno ajeno.
- **Acción bonus** (Healing Word, Misty Step): antes de admitirlas hay
  que modelar la regla PHB «tras una acción bonus no queda otra
  acción de nivel ≥ 1 en el turno» (apuntada en el plan; si no es
  barato, se queda aquí).
- **Pact Magic (Brujo)**: progresión propia de espacios distinta de
  las tres tablas; `spell_slots_for` lanza `ValueError` a propósito.
  Dependencia: tabla + tests del brujo (sesión aparte).
- **Preparar/cambiar hechizos entre combates**: `preparar_hechizos`
  fija las listas al crear el PJ (diseño: «un combate = un día»).
  Cambiarlas entre combates requiere decisión de API.
- **Componentes y materiales**: sin coste de componentes ni foco.
- **Recuperación de espacios en medio de la jornada**: `reset()` solo
  restaura al empezar el combate; descansos cortos/largos entre
  combates no existen aún.
- **Distancias/rango**: sin posición ni distancia (fuera de alcance):
  los hechizos se resuelven sin comprobar rango.
- **`stats.py`**: `spell_slots_spent` (de `CombatResult`) no se agrega
  todavía en `run_many`; si hace falta, es el mismo patrón de
  `action_uses` (~4 líneas).

## Hechizos de PJ: cómo añadir una clase lanzadora

Receta (patrón del mago de test de `tests/reglas/spells/test_hechizos_pj.py`):

1. Declarar la `SpellcastingDef` en `core/spellcasting.py`:
   progresión (full/half/third), característica, `trucos_conocidos` y
   `preparados` por nivel, `min_level`, `escuelas` si la clase las
   restringe.
2. Poner `spellcasting=` en el `ClassDef` de la clase (o en la
   `SubclassDef`, p. ej. Eldritch Knight): el campo ya existe con
   default `None`.
3. En el `apply` correspondiente, llamar
   `aplicar_lanzamiento(pj, nivel, def, lista_clase, *, rng, trucos,
   hechizos)` (`rules/spells/caster.py`): crea `PCSpellcasting`
   (CD/ataque del propio PJ), pone `pj.spell_slots` (lo restaura
   `reset()`), prepara con `preparar_hechizos` (o kwargs explícitos
   validados) y añade una `PJSpellAction` por hechizo a `pj.actions`.
4. Cargar la lista desde la capa `data` (la llama quien compone el
   PJ, nunca `rules`):
   `load_class_spell_list("<index>", ..., spellcasting=estadisticas_lanzador(pj,
   def.caracteristica, nivel))` — los trucos escalan al parsear según
   el nivel del PJ.
5. Tests: `apply` crea espacios y acciones; `run_combat` con semilla
   gasta sin exceder; pool (`hechizo_soportado`) deja fuera lo no
   modelado. La prohibición de la Oleada la cubre ya A7 por código, no
   hace falta repetirla por clase.

## Grafo y verificación

- `.graphify_labels.pending.json` tiene etiquetas sin confirmar.
- Mantener `graphify update .` y GRAPH_REPORT.md al día tras cambios.
- Verificación obligatoria tras cada cambio (regla 7):
  `pytest tests/arquitectura/test_arquitectura.py`, `pytest`,
  `python tools/capas.py` (con `PYTHONIOENCODING=utf-8` en Windows),
  `graphify update .`.

## Rutina sugerida al abrir sesión

1. Leer este archivo.
2. `git status` → ¿trabajo sin commitear?
3. `pytest -q` → ¿suite en verde? (sin red; usa `cache/monsters/`)
4. Empezar tarea nueva.

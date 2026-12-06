# TODO — DnDBalancer / dnd_sim

Revisar al principio de cada sesión. Última revisión: 2026-11-24.
Solo tareas SIN implementar. Lo ya hecho: PASOS-ANTERIORES.txt
(bloques de cada sesión) y ARCHITECTURE.md.

## SIGUIENTE

O27g — Cierre: escenario(s) dorado(s), docs/clases/monk.md
completo, índices, `python tools/mapa.py`, verificación completa y
`graphify update .`. Commit: "O27g: cierre del Monk".

## PLAN OPTIMIZACIÓN

O0–O6 — [x] (2026-11-23). Historia, métricas y verificaciones en
PASOS-ANTERIORES.txt; los pendientes conocidos siguen abajo.

O7 · `core/classes.py` por clase — [x] (2026-11-23; ver PASOS)
- Paquete `core/classes/` con fachada y módulos barbarian/fighter;
  conservar los 43 exports y no modificar el test congelado.

O8 · Inventario autogenerado de puntos de extensión — [x] (2026-11-23; ver PASOS)
- `tools/puntos.py` genera `docs/puntos_de_extension.md` y admite `--check`.

O9 · Estado cuantitativo centralizado — [x] (2026-11-23; ver PASOS)
- `tools/estado.py` informa módulos, líneas y tests actuales.

O10 · Comparación dorada por subclase — [x] (2026-11-23; ver PASOS)
- `tools/dorado.py` detecta subclases registradas y las compara con semilla fija.

O11 ? Contexto fijo y ruido del grafo ? [x] (2026-11-24; ver PASOS)
- Inventario de arranque y exclusiones Graphify; acciones aprobadas cerradas en O12.

O12 ? Aplicar poda de contexto aprobada ? [x] (2026-11-24; ver PASOS)
- Movidos los recursos [ok], desactivados MCP/LSP aprobados y corregido instructions.

O12b ? Un solo comando de verificacion ? [x] (2026-11-24; ver PASOS)
- `tools/verificar.py` centraliza los checks; baseline actual: 1729 tests.

O13 ? Red de seguridad de datos ? [x] (2026-11-24; ver PASOS)
- Hash dorado canonico de 371 salidas de load_monster y parse_spell; sin red.

O14 ? Funciones largas restantes ? [x] (2026-11-24; un commit por funcion)
- [x] `parse_spell` por efecto, con precedencia congelada por O13.
- [x] `_parse_attack_actions` por rama (224 -> 41).
- [x] `load_monster` por ramas (182 -> 70).
- [x] `parse_condition_effects` por ramas (189 -> 62).
- [x] `attack_roll` por fases (200 -> 72).
- [x] `attack_modifiers` por bloques (142 -> 36).
- [x] `spell_action` por tipo de efecto (138 -> 59).
- [x] `simulate` por acumuladores (142 -> 77).
- [x] `_resolver_dano_y_efectos` por bloques (131 -> 72).
- [x] `_run_combat` con @dataclass `_EstadoCombate` (261 -> 12).
- [x] Funciones >80 restantes hasta quedar <=12 (21 -> 10).

O15 · `engine/combat/attack.py` por hermanos — [x] (2026-11-24; ver PASOS)
- [x] Símbolos parcheados por tests siguen en `attack.py` (regla 6.2).
- [x] `attack.py` 1103 → 463; `attack_roll` 72; 4 módulos ASCII nuevos.
- [x] `ARCHITECTURE.md` y `MAPA.md` actualizados; test de arquitectura intacto.

O16 · Tests: segunda pasada — [x] (2026-11-25; ver PASOS)
- [x] `pj*`, `abilities*`, `_ctx`, `_aliado`, `_furia`, `_salvacion`,
  `_load_fixture` y `_RngExplota` viven solo en `tests/helpers/`;
  `espia` sigue anidado por diseño.
- [x] `pytest.mark.parametrize` con ids en Champion (datos) y
  Battle Master (Rally); recuento global 1729 intacto.
- [x] Líneas de tests: 26507 (inicio 27894) con recorte autorizado de
  docstrings de función/clase y comentarios de línea completa; se
  conservan docstrings de módulo, separadores `# ---` y TODO/noqa.
- [x] `test_beast.py` no se partió: con la métrica ya cumplida, trocear
  añadía imports/setup y líneas. `test_berserker` (600) y
  `test_world_tree` (443) quedan por debajo de ~600.

O17 · Limpieza mecánica y `rules/damage.py` — [x] (2026-11-26; ver PASOS)
- [x] `ruff F401,F841`: 205 imports y 18 variables muertas en tests;
  fuente: `Any`, `SimpleNamespace`, `UsageKind`, `_TAMANOS`, `Combatant`,
  `TYPE_CHECKING` y `n_required`. Fachadas con `# noqa: F401` (reexport
  real, probado por consumidores/`__all__`).
- [x] `vulture`: sin hallazgos reales; `tipo_dano` es parámetro del
  contrato `proteccion_psionica` y `lairs_dir` activa un fixture pytest.
- [x] `__all__` de `dnd_sim`: `resolve_maestria` no existía; corregido a
  `resolver_maestria`.
- [x] `damage.py` 508 → 435; `_mitigacion_de_otros`,
  `_proteccion_psionica` y `_liberar_turno_extra` a
  `rules/damage_mitigation.py` (92 líneas). Sigue >400: núcleo genérico
  de daño; excepción orientativa anotada. Sin ciclos ni RNG nuevo.

O18 · Clase Rogue (Pícaro) PHB 2024 — [x] (2026-11-28; ver PASOS)
- [x] O18a · Esqueleto: `core/classes/rogue.py` (tablas y funciones
  puras), registro de la clase, `apply_rogue` mínimo (salvaciones,
  habilidades, herramientas), `subclasses/` vacío y fachada. Tests de
  tablas, registro y "sin subclase". Cierre: verde y `apply_class`
  equivale a `apply_rogue`.
- [x] O18b · Competencias y datos: Expertise, Weapon Mastery
  (extrayendo el helper a `rules/classes/common.py` en commit propio),
  Reliable Talent, Slippery Mind y datos sin efecto con tests. Cierre:
  verde, RNG de Fighter idéntico y helpers compartidos.
- [x] O18c · Sneak Attack: condiciones, una vez por turno, dados por
  nivel, crítico, tipo de daño, log e integración en
  `engine/combat/attack_damage.py`. Cierre: verde y sin RNG para
  no-Pícaro.
- [x] O18d · Acciones de turno: Cunning Action (Hide) y Steady Aim.
  Cierre: verde, solo Hide se ofrece y Steady Aim reutiliza marcas.
- [x] O18e · Defensa: Uncanny Dodge, Evasion y Elusive. Cierre: verde,
  reacción compartida y sin cambios para no-Pícaro.
- [x] O18f · Cunning Strike + Improved Cunning Strike: Poison y Trip,
  hasta dos efectos. Cierre: verde, dados pagados antes de tirar.
- [x] O18g · Devious Strikes (Daze, Knock Out, Obscure) + Stroke of
  Luck. Cierre: verde, usos por combate y ataque convertido en crítico.
- [x] O18h · Cierre y preparación de subclases: test de contrato con
  subclase falsa, `docs/clases/rogue.md` con receta, TODO de
  subclases/diferidos, AGENTS.md §6, PASOS, MAPA y puntos de extensión.
  Cierre: verde, documentación sincronizada y "O0-O18 cerrados".

O19 · Subclase Assassin (Pícaro) PHB 2024 — [x]
- [x] O19a · Esqueleto: `AssassinFeatures`, `apply_assassin` (errores de
  clase y nivel), registro en Rogue, fachada, Assassin's Tools
  (Poisoner's Kit habilita Poison). Tests de alta, equivalencia con
  `apply_class` y activación por nivel. Cierre: verde y Rogue base
  idéntico.
- [x] O19b · Assassinate (iniciativa): Ventaja en iniciativa con el
  enganche de Feral Instinct. Cierre: verde y solo cambia el RNG del
  Assassin.
- [x] O19c · Assassinate (primera ronda): seguimiento de «ha tenido
  turno», Ventaja en ronda 1 y daño extra fijo = nivel con Sneak
  Attack. Cierre: verde, sin duplicar en crítico ni con dados de
  Cunning Strike agotados.
- [x] O19d · Infiltration Expertise: Masterful Mimicry y Roving Aim
  como dato sin efecto. Cierre: verde con un test por rasgo.
- [x] O19e · Envenom Weapons: 2d6 en cada salvación fallida (inicial y
  repeticiones), ignora resistencia pero no inmunidad, efecto aparte.
  Cierre: verde.
- [x] O19f · Death Strike: salvación de CON, duplicado de todo el daño
  del ataque antes de resistencias, solo en ronda 1 con Sneak Attack,
  no duplica Envenom. Cierre: verde y orden congelado por test.
- [x] O19g · Cierre: escenario Assassin en `tools/dorado.py`,
  `docs/clases/assassin.md`, AGENTS.md §6, ARCHITECTURE.md, PASOS,
  TODO, MAPA y puntos de extensión. Cierre: verde y O0-O19 cerrados.

O20 · Subclase Inquisitive (Pícaro) XGE — [x]
- [x] O20a · Esqueleto: `InquisitiveFeatures`, `apply_inquisitive`
  (errores de clase y nivel), registro en Rogue, fachada, datos sin
  efecto (Ear for Deceit, Eye for Detail, Unerring Eye con su función
  de usos). Tests de alta, equivalencia con `apply_class`, activación
  por nivel y Rogue sin subclase/Assassin idénticos. Cierre: verde.
- [x] O20b · Insightful Fighting: acción adicional elegible, objetivo
  uniforme, prueba enfrentada (empate falla), marca de 10 rondas con
  reemplazo, tercer supuesto de Sneak Attack. Cierre: verde, solo RNG
  del Inquisitive.
- [x] O20c · Steady Eye: Ventaja en Percepción e Investigación desde
  el nivel 9 vía `modify_check_modifiers`. Cierre: verde.
- [x] O20d · Eye for Weakness: +3d6 aparte del pool, tras los costes
  de Cunning Strike, duplicado en crítico, solo con marca y Sneak
  Attack aplicado. Cierre: verde y no sacrificable.
- [x] O20e · Cierre: escenario Inquisitive en `tools/dorado.py`,
  `docs/clases/inquisitive.md`, AGENTS.md §6, ARCHITECTURE.md, PASOS,
  TODO, MAPA y puntos de extensión. Cierre: verde y O0-O20 cerrados.

O21 · Subclase Mastermind (Pícaro) XGE — [6/6]
- [x] O21a · Sanear "dorado datos": regenerar la entrada del baseline
  y dejar tools/verificar.py verde. Cierre: diff solo aditivo.
- [x] O21b · Receta común `docs/receta_subclase_rogue.md` y enlace en
  AGENTS.md. Cierre: sin código, verificar verde.
- [x] O21c · Esqueleto: `MastermindFeatures`, `apply_mastermind`,
  registro, fachada, entrada autogenerada del dorado y datos sin
  efecto (Master of Intrigue, Insightful Manipulator, Soul of Deceit).
  Cierre: verde, Rogue base y Assassin/Inquisitive idénticos.
- [x] O21d · Master of Tactics: Help como acción adicional, aliado y
  enemigo con `pick`, marca de Ventaja consumida en el siguiente
  ataque del aliado. Cierre: verde y solo RNG del Mastermind.
- [x] O21e · Misdirection: hook previo a la tirada, cobertura al azar,
  redirección sin encadenar y gasto de reacción. Cierre: verde.
- [x] O21f · Cierre: escenario `subclase_rogue_mastermind_13`,
  documentación, registros e índices. Cierre: O0-O21 cerrados.

O22 · Subclase Phantom (Pícaro) TCE — [6/6]
- [x] O22a · Esqueleto y datos: `PhantomFeatures`, `apply_phantom`,
  registro, fachada, entrada autogenerada del dorado, datos sin efecto
  (Whispers of the Dead y pregunta al espíritu) y funciones puras de
  tabla. Cierre: verde y Rogue base/Assassin/Inquisitive/Mastermind
  idénticos.
- [x] O22b · Wails from the Grave (3): mitad de dados de Sneak Attack,
  segundo objetivo, uso o trinket, daño necrótico y orden respecto a
  Cunning Strike. Cierre: verde.
- [x] O22c · Tokens of the Departed (9): reacción de muerte, contador de
  trinkets, Ventaja en salvaciones de Constitución y Wails gratis.
  Cierre: verde.
- [x] O22d · Ghost Walk (13): acción adicional, Desventaja contra el
  Phantom, duración y coste con trinket. Cierre: verde.
- [x] O22e · Death's Friend (17): daño de Wails a ambas criaturas y
  trinket inicial. Cierre: verde.
- [x] O22f · Cierre: escenario `subclase_rogue_phantom_17`, docs,
  registros e índices. Cierre: O0-O22 cerrados.

O23 · Subclase Scout (Pícaro) XGE — [4/4]
- [x] O23a · Esqueleto y datos: `ScoutFeatures`, `apply_scout`,
  registro, fachada, entrada autogenerada del dorado, datos sin efecto
  (Skirmisher), Survivalist y funciones puras de tabla. Cierre: verde y
  Rogue base/Assassin/Inquisitive/Mastermind/Phantom idénticos.
- [x] O23b · Ambush Master (13): Ventaja en iniciativa, primera marca de
  la ronda 1 y Ventaja contra el marcado hasta el siguiente turno.
  Cierre: verde.
- [x] O23c · Sudden Strike (17): ataque adicional y segundo Sneak Attack
  contra otro objetivo. Cierre: verde.
- [x] O23d · Cierre: escenario `subclase_rogue_scout_17`, docs,
  registros e índices. Cierre: O0-O23 cerrados.

O24 · Subclase Soulknife (Pícaro) PHB 2024 — [7/7]
- [x] O24a · Esqueleto y recursos: `SoulknifeFeatures`, `apply_soulknife`,
  registro, fachada, entrada autogenerada del dorado, dados psiónicos
  (reutilizando `psionic_dice_count`/`psionic_die_sides` del Psi Warrior),
  datos sin efecto (Psychic Whispers) y funciones puras de tabla.
  Cierre: verde y Rogue base/O19-O23 idénticos.
- [x] O24b · Psychic Blades (3): hoja psíquica en la elección de arma,
  ataque de oportunidad si existe y hoja adicional 1d4. Cierre: verde.
- [x] O24c · Psi-Bolstered Knack (3): dado a una prueba fallida con
  competencia, gastado solo si convierte el fallo en éxito. Cierre: verde.
- [x] O24d · Homing Strikes (9): dado a una tirada de ataque fallida con
  la hoja, gastado solo si convierte el fallo en impacto. Cierre: verde.
- [x] O24e · Psychic Veil (13): acción de Magia, Invisible 1 hora, uso
  gratuito o dado, fin al dañar o forzar salvación. Cierre: verde.
- [x] O24f · Rend Mind (17): tras Sneak Attack con la hoja, salvación de
  SAB o Stunned con repetición; uso gratuito o 3 dados. Cierre: verde.
- [x] O24g · Cierre: escenario `subclase_rogue_soulknife_17`, docs,
  registros e índices. Cierre: O0-O24 cerrados.

O25 · Subclase Swashbuckler (Pícaro) XGE — [5/5]
- [x] O25a · Esqueleto y datos: `SwashbucklerFeatures`,
  `apply_swashbuckler`, registro, fachada, entrada autogenerada del
  dorado, datos sin efecto (Fancy Footwork, Elegant Maneuver, rama no
  hostil de Panache) y funciones puras de tabla. Cierre: verde y Rogue
  base/O19-O24 idénticos.
- [x] O25b · Rakish Audacity (3): Carisma a iniciativa y Sneak Attack sin
  Ventaja con la convención "a solas". Cierre: verde.
- [x] O25c · Panache (9): acción, prueba enfrentada, desventaja contra
  otros y terminaciones. Cierre: verde.
- [x] O25d · Master Duelist (17): repetición con Ventaja, un uso por
  combate, antes de Stroke of Luck. Cierre: verde.
- [x] O25e · Cierre: escenario `subclase_rogue_swashbuckler_17`, docs,
  registros e índices. Cierre: O0-O25 cerrados.

O26 · Subclase Thief (Pícaro) PHB 2024 — [4/4]
- [x] O26a · Esqueleto y datos: `ThiefFeatures`, `apply_thief`,
  registro, fachada, entrada autogenerada del dorado, datos sin efecto
  (Fast Hands, Second-Story Work, Use Magic Device) y funciones puras de
  tabla. Cierre: verde y Rogue base/O19-O25 idénticos.
- [x] O26b · Supreme Sneak (9): opción Golpe Furtivo (Stealth Attack) de
  Cunning Strike, cobertura y conservación de Invisible. Cierre: verde.
- [x] O26c · Thief's Reflexes (17): segundo turno en la ronda 1 a
  iniciativa -10. Cierre: verde.
- [x] O26d · Cierre: escenario `subclase_rogue_thief_17`, docs,
  registros e índices. Cierre: O0-O26 cerrados.

O27 · Subclase Arcane Trickster (Pícaro) PHB 2024 — [4/5]
- [x] O27a · Esqueleto y lanzamiento: `ArcaneTricksterFeatures`,
  `apply_arcane_trickster`, registro, fachada, tabla de espacios y
  preparados (3.2), trucos y hechizos preparados con validación (3.3),
  datos sin efecto (3.4) y entrada autogenerada del dorado con hechizos.
- [x] O27b · Magical Ambush (9): desventaja en la salvación del hechizo
  lanzado estando Invisible. Cierre: verde.
- [x] O27c · Versatile Trickster (13): segundo objetivo de Trip con la
  mano espectral. Cierre: verde.
- [x] O27d · Spell Thief (17): reacción para negar y robar un hechizo.
  Cierre: verde.
- [x] O27e · Cierre: escenario `subclase_rogue_arcane_trickster_17`,
  docs, registros e índices. Cierre: O0-O27 cerrados.

O27 · Clase Monk (Monje, PHB 2024) — [7/7]
- [x] O27a · Reconocimiento y plan: lee AGENTS.md (§2-§4, §6, §7),
  docs/clases/rogue.md y la receta del Rogue. Localiza con MAPA.md/
  graphify los patrones citados en §4 y responde: ¿existe Dodge? ¿PG
  temporales? ¿cómo se declara la reserva por combate y se reinicia?
  ¿cómo se detecta un arma de Monje / Finesse? Escribe el checklist en
  TODO.md. Commit: "O27a: plan del Monk y reconocimiento".
- [x] O27b · Tablas: core/classes/monk.py + carga perezosa + tests
  parametrizados de §4.2. Commit: "O27b: tablas de nivel del Monk".
- [x] O27c · Esqueleto y nivel 1: paquete rules/classes/monk (registro
  de clase y de subclases vacío), apply_monk con competencias,
  Unarmored Defense, Martial Arts y golpe adicional; helper pj_monje;
  fachada. Commit: "O27c: esqueleto del Monk y rasgos de nivel 1".
- [x] O27d · Enfoque y ofensiva: reserva de PF, Flurry of Blows,
  Patient Defense (y Dodge si procede), Extra Attack, Stunning Strike,
  Empowered Strikes, Heightened Focus. Commit: "O27d: Puntos de
  Enfoque y rasgos ofensivos del Monk".
- [x] O27e · Defensa: Deflect Attacks/Energy, Evasion, Self-Restoration,
  Disciplined Survivor, Superior Defense, y los DATOS sin efecto
  registrados por nivel. Commit: "O27e: rasgos defensivos del Monk".
- [x] O27f · Estructura de subclases: registro vacío, test con subclase
  falsa, receta del Monk, TODO.md con subclases pendientes. Commit:
  "O27f: estructura de subclases del Monk".
- [x] O27g · Cierre: escenario(s) dorado(s), docs/clases/monk.md
  completo, índices, `python tools/mapa.py`, verificación completa y
  `graphify update .`. Commit: "O27g: cierre del Monk".

O28 · Subclase Way of the Ascendant Dragon (Fizban's Treasury of Dragons) — [6/6]
- [x] O28a · Reconocimiento y plan: lee receta del Monk,
  docs/clases/monk.md y docs/clases/thief.md. Localiza con MAPA.md/
  graphify: política de rules/area.py (¿cubre aliados, auras, conos y
  líneas?), mecanismo de sustitución de ataque, punto de decisión de
  Empowered Strikes, helper de CD de PF y reserva de PF del Monk,
  cómo se declara una subclase en el registro, patrón de auras y de
  Frightened con salvación repetida. Responde por escrito en la entrada
  de PASOS y escribe el checklist en TODO.md. Commit:
  "O28a: plan de Ascendant Dragon y reconocimiento".
- [x] O28b · Esqueleto y nivel 3 (parte 1): módulo de la subclase,
  registro, ValueError por nivel/clase, Draconic Disciple (Draconic
  Strike integrado en la decisión de Empowered Strikes con el punto de
  extensión genérico; Draconic Presence y Tongue como datos) y Wings
  Unfurled como dato. Commit: "O28b: esqueleto de Ascendant Dragon y
  Draconic Disciple".
- [x] O28c · Breath of the Dragon (niveles 3 y 11): sustitución de
  ataque, usos por competencia, coste de 2 PF sin usos, salvación de
  Destreza, mitad de daño. Commit: "O28c: Breath of the Dragon".
- [x] O28d · Aspect of the Wyrm (nivel 11): aura de 10 rondas,
  Frightful Presence y Resistance, 1 uso gratis y 3 PF para repetir.
  Commit: "O28d: Aspect of the Wyrm".
- [x] O28e · Ascendant Aspect (nivel 17): Augment Breath, Explosive
  Fury y Blindsight como dato. Commit: "O28e: Ascendant Aspect".
- [ ] O28f · Cierre: escenario dorado explícito
  `subclase_monk_ascendant_dragon_17` (nivel 17, gladiador, ogro y un
  campeón aliado, como el del Thief; los escenarios existentes NO
  cambian), docs/clases/ascendant_dragon.md completo, índices de §5,
  `python tools/mapa.py`, verificación completa y `graphify update .`.
  Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo pendiente real
  (quita Ascendant Dragon de las subclases pendientes del Monk; mantén
  el resto). Commit: "O28f: cierre de Ascendant Dragon".

O29 · Subclase Way of the Astral Self (Tasha's Cauldron of Everything) — [6/6]
- [x] O29a · Reconocimiento y plan: lee la receta del Monk,
  docs/clases/monk.md, docs/clases/ascendant_dragon.md y
  docs/clases/thief.md. Localiza con MAPA.md/graphify: cómo O28d
  implementó el estado temporal con duración en rondas y el fin por
  Incapacitado; cómo O27e implementó la reacción de Deflect Attacks y
  su límite de una reacción por ronda; si el motor hace pruebas de
  Fuerza para PJ; dónde se decide el tipo de daño del golpe sin armas
  (punto de extensión de O28); cómo se calcula el modificador de
  ataque/daño de un golpe sin armas del Monk (Des) para meter Sab;
  cómo se decide el número de ataques de la acción Atacar (para Astral
  Barrage) y cómo se ofrecen las acciones adicionales. Responde por
  escrito en la entrada de PASOS y escribe el checklist en TODO.md.
  Commit: "O29a: plan de Astral Self y reconocimiento".
- [x] O29b · Esqueleto y Arms (nivel 3): módulo de la subclase,
  registro, ValueError, estado por combate, activación de Arms (1 PF,
  acción adicional, explosión por area.py), duración de 100 rondas y
  fin por Incapacitado, Sabiduría en salvaciones (y pruebas si
  procede) de Fuerza.
  Commit: "O29b: esqueleto de Astral Self y Arms of the Astral Self".
- [x] O29c · Golpes con los brazos: todos los golpes sin armas usan
  los brazos, Sab como modificador, daño de fuerza (tipo fijo, sin la
  decisión de tipos alternativos), Flurry y golpe adicional incluidos,
  Stunning Strike compatible; alcance como dato.
  Commit: "O29c: golpes con los brazos astrales".
- [x] O29d · Visage y Body (niveles 6 y 11): Visage como dato antes
  del 11 y opción de acción adicional desde el 11 (solo rostro y
  brazos+rostro), cuerpo derivado, Deflect Energy de la subclase
  (reparto de la reacción con Deflect Attacks) y Empowered Arms.
  Commit: "O29d: Visage y Body of the Astral Self".
- [x] O29e · Awakened Astral Self (nivel 17): 5 PF, invoca todo sin
  explosión, +2 CA, Astral Barrage con `pick`, fin por Incapacitado.
  Commit: "O29e: Awakened Astral Self".
- [ ] O29f · Cierre: escenario dorado explícito
  `subclase_monk_astral_self_17` (nivel 17, gladiador, ogro y un
  campeón aliado, como el Thief; los escenarios existentes NO
  cambian), docs/clases/astral_self.md completo, índices de §5,
  `python tools/mapa.py`, verificación completa y `graphify update .`.
  Actualiza "ESTADO ACTUAL" (O0-O29 cerrados) y deja en TODO.md solo lo
  pendiente real (quita Astral Self de las subclases pendientes del
  Monk; mantén el resto).
  Commit: "O29f: cierre de Astral Self".

O30 · Subclase Way of the Drunken Master (Xanathar's Guide to Everything) — [0/6]
- [ ] O30a · Reconocimiento y plan: lee la receta del Monk,
   docs/clases/monk.md, docs/clases/ascendant_dragon.md y
   docs/clases/astral_self.md. Localiza con MAPA.md/graphify: cómo O27e/O29d
   reparten la reacción única; el helper "enemigos a ≤5 ft"; en qué
   punto del attack_roll se sabe que un ataque falló y qué hook o
   mecanismo permite reaccionar a un fallo; cómo se separan daño y
   efectos al impactar; dónde se determina el modo ventaja/desventaja de
   ataques, salvaciones y pruebas; cómo se ofrece y resuelve Flurry of
   Blows y cómo se eligen sus objetivos (O27d). Responde por escrito en
   la entrada de PASOS y escribe el checklist en TODO.md.
   Commit: "O30a: plan de Drunken Master y reconocimiento".
- [ ] O30b · Esqueleto y datos: módulo de la subclase, registro,
   ValueError, Bonus Proficiencies, Drunken Technique y Leap to Your
   Feet como datos (con su nivel).
   Commit: "O30b: esqueleto de Drunken Master y datos de nivel 3 y 6".
- [ ] O30c · Redirect Attack (nivel 6): reacción a un fallo cuerpo a
   cuerpo, candidatos, impacto automático sin crítico, reparto de la
   reacción única.
   Commit: "O30c: Redirect Attack".
- [ ] O30d · Drunkard's Luck (nivel 11): cancelar desventaja con 2 PF
   en ataques, salvaciones y pruebas.
   Commit: "O30d: Drunkard's Luck".
- [ ] O30e · Intoxicated Frenzy (nivel 17): variante de Flurry con
   hasta 6 golpes a criaturas distintas y punto de extensión de
   variantes de Flurry.
   Commit: "O30e: Intoxicated Frenzy".
- [ ] O30f · Cierre: escenario dorado explícito
   `subclase_monk_drunken_master_17` (nivel 17, gladiador, ogro y un
   campeón aliado, como el del Thief; añade enemigos suficientes para
   que Frenzy pueda ofrecerse si con ese escenario no ocurre nunca; los
   escenarios existentes NO cambian), docs/clases/drunken_master.md
   completo, índices de §5, `python tools/mapa.py`, verificación
   completa y `graphify update .`. Actualiza "ESTADO ACTUAL" (O0-O30
   cerrados) y deja en TODO.md solo lo pendiente real (quita Drunken
   Master de las subclases pendientes del Monk; mantén el resto).
   Commit: "O30f: cierre de Drunken Master".

O31 · Subclase Warrior of the Elements (PHB 2024) — [0/6]
- [ ] O31a · Reconocimiento y plan: lee la receta del Monk,
   docs/clases/monk.md, docs/clases/ascendant_dragon.md y
   docs/clases/astral_self.md. Localiza con MAPA.md/graphify: cómo O28-O29
   implementaron el estado temporal con duración en rondas y fin por
   Incapacitado; el punto de extensión de tipos alternativos del golpe
   sin armas; cómo se hacen resistencias temporales (O28d); cómo se
   implementó Empowered Arms (O29d); la política de rules/area.py para
   esferas, auras y criaturas "a ≤5 ft"; cómo se ofrecen las acciones
   adicionales (O27d) y las acciones normales del turno; el hook
   `on_turn_start`. Responde por escrito en la entrada de PASOS y
   escribe el checklist en TODO.md.
   Commit: "O31a: plan de Warrior of the Elements y reconocimiento".
- [ ] O31b · Esqueleto y nivel 3: módulo de la subclase, registro,
   ValueError por nivel/clase, Elemental Attunement (activación al
   inicio del turno, 1 PF, 100 rondas, fin por Incapacitado),
   Elemental Strikes integrado en la decisión de tipos del golpe sin
   armas, y los DATOS (Reach, empuje/atracción, Manipulate Elements,
   Stride of the Elements).
   Commit: "O31b: esqueleto de Warrior of the Elements y Elemental Attunement".
- [ ] O31c · Elemental Burst (nivel 6): acción, 2 PF, esfera por
   area.py, salvación de Destreza, 3 dados, mitad si supera, tipo por
   `pick`, sin tratarla como conjuro.
   Commit: "O31c: Elemental Burst".
- [ ] O31d · Elemental Epitome (parte 1, nivel 17): Damage Resistance
  (una pick por turno) y Empowered Strikes de la subclase (una vez por
  turno).
  Commit: "O31d: Damage Resistance y Empowered Strikes de Elemental Epitome".
- [ ] O31e · Elemental Epitome (parte 2): Destructive Stride (Step of
  the Wind gratuito como opción de acción adicional solo en esta
  subclase, daño a enemigos por area.py, una vez por criatura y turno).
  Commit: "O31e: Destructive Stride".
- [ ] O31f · Cierre: escenario dorado explícito
  `subclase_monk_elements_17` (nivel 17, gladiador, ogro y un campeón
  aliado, como el del Thief; añade enemigos suficientes para que Burst y
  Destructive Stride se ofrezcan; los escenarios existentes NO cambian),
  docs/clases/elements.md completo, índices de §5, `python tools/mapa.py`,
  verificación completa y `graphify update .`. Actualiza "ESTADO
  ACTUAL" (O0-O31 cerrados) y deja en TODO.md solo lo pendiente real
  (quita Warrior of the Elements de las subclases pendientes del Monk;
  mantén el resto).
  Commit: "O31f: cierre de Warrior of the Elements".

O32 · Subclase Way of the Kensei (Xanathar's Guide to Everything) — [0/6]
- [ ] O32a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md
  y la doc de una subclase ya hecha. Localiza con MAPA.md/graphify y
  responde por escrito en la entrada de PASOS: cómo guardan los PJ sus
  armas y las propiedades de las armas (heavy, special, ranged, finesse,
  bono mágico); el helper de "arma de Monje" de O27c; cómo se decide el
  arma de cada ataque (aleatoria uniforme) y si hay ataques a distancia de
  PJ; si el motor modela qué empuña un PJ; en qué orden se resuelven
  acción y acción adicional en un turno (clave para Kensei's Shot); cómo
  decide el motor si un ataque es "mágico" para las resistencias; dónde y
  cómo se haría un reroll de ataque fallado. Escribe el checklist en
  TODO.md.
  Commit: "O32a: plan de Kensei y reconocimiento".
- [ ] O32b · Esqueleto y nivel 3 (parte 1): módulo de la subclase,
  registro, ValueError, Kensei Weapons (declaración, validación, topes
  por nivel, punto de extensión de armas de Monje adicionales) y Way of
  the Brush como dato.
  Commit: "O32b: esqueleto de Kensei y armas kensei".
- [ ] O32c · Nivel 3 (parte 2): Agile Parry y Kensei's Shot (o su
  registro como dato si el orden del turno lo impide).
  Commit: "O32c: Agile Parry y Kensei's Shot".
- [ ] O32d · One with the Blade (nivel 6): Magic Kensei Weapons, Deft
  Strike y el tipo de arma adicional.
  Commit: "O32d: One with the Blade".
- [ ] O32e · Sharpen the Blade (nivel 11) y Unerring Accuracy (nivel
  17), con sus tipos de arma adicionales.
  Commit: "O32e: Sharpen the Blade y Unerring Accuracy".
- [ ] O32f · Cierre: escenario dorado explícito
  `subclase_monk_kensei_17` (nivel 17, gladiador, ogro y un campeón
  aliado, como el del Thief; con un arma kensei cuerpo a cuerpo y otra a
  distancia; los escenarios existentes NO cambian), docs/clases/kensei.md
  completo, índices de §5, `python tools/mapa.py`, verificación completa
  y `graphify update .`. Actualiza "ESTADO ACTUAL" y deja en TODO.md solo
  lo pendiente real (quita Kensei de las subclases pendientes del Monk;
  mantén el resto y cualquier nota de Kensei's Shot).
  Commit: "O32f: cierre de Kensei".

O33 · Subclase Way of the Long Death (Sword Coast Adventurer's Guide) — [6/6]
- [x] O33a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md y la
  doc de una subclase ya hecha. Localiza con MAPA.md/graphify y responde por
  escrito en la entrada de PASOS: qué hook o mecanismo avisa de que una criatura
  cae a 0 PG y qué datos da (quién, con qué tipo de ataque); cómo funcionan los
  PG temporales en el modelo y si se acumulan; cómo se aplicó la condición
  Frightened con duración y origen en O28d; la política de rules/area.py para
  áreas centradas en el Monje (¿incluye aliados?); el hook de supervivencia a 0 PG
  y cómo trata la muerte instantánea; el helper de "enemigos a ≤5 ft". Escribe
  el checklist en TODO.md.
  Commit: "O33a: plan de Long Death y reconocimiento".
- [x] O33b · Esqueleto y nivel 3: módulo de la subclase, registro, ValueError,
  Touch of Death (muertes cuerpo a cuerpo y por rasgos a ≤5 ft, PG temporales
  sin acumular).
  Commit: "O33b: esqueleto de Long Death y Touch of Death".
- [x] O33c · Hour of Reaping (nivel 6): acción sin coste, área centrada en el
  Monje con aliados incluidos por area.py, salvación de Sabiduría, Frightened
  hasta el final del siguiente turno del Monje.
  Commit: "O33c: Hour of Reaping".
- [x] O33d · Mastery of Death (nivel 11): 1 PF para quedarse a 1 PG.
  Commit: "O33d: Mastery of Death".
- [x] O33e · Touch of the Long Death (nivel 17): acción, 1 a 10 PF, salvación
  de Constitución, 2d10 necróticos por PF, mitad si supera.
  Commit: "O33e: Touch of the Long Death".
- [x] O33f · Cierre: escenario dorado explícito `subclase_monk_long_death_17`
  (nivel 17, gladiador, ogro y un campeón aliado, como el del Thief; con ≥2
  enemigos para que ambas acciones se ofrezcan y con el aliado dentro del área
  de Hour of Reaping; los escenarios existentes NO cambian), docs/clases/long_death.md
  completo, índices de §5, `python tools/mapa.py`, verificación completa y
  `graphify update .`. Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo
  pendiente real (quita Long Death de las subclases pendientes del Monk; mantén
  el resto).
  Commit: "O33f: cierre de Long Death".

O34 · Subclase Warrior of Mercy (PHB 2024) — [6/6]
- [x] O34a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md y la
  doc de una subclase ya hecha. Localiza con MAPA.md/graphify y responde por
  escrito en la entrada de PASOS: el mecanismo de curación (Second Wind,
  hechizos, etc.) y su semántica a 0 PG; cómo se eligen aliados cercanos en
  rules/area.py; el punto de extensión de variantes de Flurry de O30e y cómo se
  estructura un Flurry (huecos de golpe); cómo se ofrecen las Magic actions y
  las acciones normales; el patrón de condición con duración "hasta el final
  del siguiente turno del dueño" (O33c); el patrón de reserva por combate; qué
  condiciones modela el motor de entre Blinded, Deafened, Paralyzed, Poisoned y
  Stunned. Escribe el checklist en TODO.md.
  Commit: "O34a: plan de Mercy y reconocimiento".
- [x] O34b · Esqueleto y Hand of Harm: módulo de la subclase, registro, ValueError
  por nivel/clase, Implements of Mercy como dato, Hand of Harm (una vez por
  turno, 1 PF, daño necrótico).
  Commit: "O34b: esqueleto de Mercy y Hand of Harm".
- [x] O34c · Hand of Healing: Magic action, selección de objetivo, curación sin
  superar PG máximos, y la sustitución de UN golpe de Flurry (ampliando el
  punto de extensión de variantes de Flurry).
  Commit: "O34c: Hand of Healing".
- [x] O34d · Physician's Touch (nivel 6): Poisoned tras Hand of Harm y fin de
  condiciones con Hand of Healing (incluida la elegibilidad por condición con
  PG al máximo).
  Commit: "O34d: Physician's Touch".
- [x] O34e · Flurry of Healing and Harm (nivel 11): reserva de usos por combate,
  sustitución de todos los golpes y Hand of Harm gratis en un golpe de Flurry;
  Hand of Ultimate Mercy como dato y nota en TODO.md.
  Commit: "O34e: Flurry of Healing and Harm".
- [x] O34f · Cierre: escenario dorado explícito `subclase_monk_mercy_17` (nivel
  17, gladiador, ogro y un campeón aliado, como el del Thief; asegúrate de que
  el aliado recibe daño para que las curaciones se ofrezcan; los escenarios
  existentes NO cambian), docs/clases/mercy.md completo, índices de §5,
  `python tools/mapa.py`, verificación completa y `graphify update .`.
  Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo pendiente real (quita
  Mercy de las subclases pendientes del Monk; mantén el resto y la nota de
  revivir). Commit: "O34f: cierre de Mercy".

O35 · Subclase Warrior of the Open Hand (PHB 2024) — [6/6]
- [x] O35a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md y la
  doc de una subclase ya hecha. Localiza con MAPA.md/graphify y responde por
  escrito en la entrada de PASOS: cómo se estructura un Flurry y si el ataque
  sabe que viene de Flurry; la condición Prone y cómo se aplica con salvación
  (Trip Attack, Topple); el hook `blocks_condition` para inmunidades; el
  mecanismo de curación propia y su semántica a 0 PG; el patrón de reserva por
  combate (O34e); la sustitución de un ataque de la acción Atacar (O28c) y el
  cálculo de salvación con mitad de daño; el patrón de marcas sobre un objetivo
  y su limpieza; qué pasa al morir una criatura marcada. Escribe el checklist
  en TODO.md.
  Commit: "O35a: plan de Open Hand y reconocimiento".
- [x] O35b · Esqueleto y nivel 3: módulo de la subclase, registro, ValueError
  por nivel/clase, Open Hand Technique (Topple siempre que proceda; Addle y
  Push como datos) y la marca de origen Flurry si hace falta.
  Commit: "O35b: esqueleto de Open Hand y Open Hand Technique".
- [x] O35c · Wholeness of Body (nivel 6) y Fleet Step como dato (nivel 11).
  Commit: "O35c: Wholeness of Body y Fleet Step".
- [x] O35d · Quivering Palm (parte 1): marca de vibraciones, inicio con 4 PF,
  un solo objetivo, fin de las vibraciones si el objetivo muere.
  Commit: "O35d: inicio de Quivering Palm".
- [x] O35e · Quivering Palm (parte 2): terminar las vibraciones sustituyendo un
  ataque de la acción Atacar, salvación de Constitución, 10d12 de fuerza (mitad
  si supera).
  Commit: "O35e: fin de Quivering Palm".
- [x] O35f · Cierre: escenario dorado explícito
  `subclase_monk_open_hand_17` (nivel 17, gladiador, ogro y un campeón aliado,
  como el del Thief; asegúrate de que el Monje usa Flurry, de que hay un
  objetivo que no esté Prone y de que los PF alcanzan para Quivering Palm; los
  escenarios existentes NO cambian), docs/clases/open_hand.md completo, índices
  de §5, `python tools/mapa.py`, verificación completa y `graphify update .`.
  Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo pendiente real (quita
  Open Hand de las subclases pendientes del Monk; mantén el resto, p. ej.
  Warrior of Shadow). Commit: "O35f: cierre de Open Hand".

O36 · Subclase Warrior of Shadow (PHB 2024) — [6/6]
- [x] O36a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md y la
  doc de una subclase ya hecha. Localiza con MAPA.md/graphify y responde por
  escrito en la entrada de PASOS: el orden acción/acción adicional (respuesta de
  O32a); cómo se implementa Steady Aim y cómo se consume una ventaja "en el
  siguiente ataque"; cómo funciona la condición Invisible (qué la rompe, cómo la
  persiste Superior Invisibility); cómo se ofrece y cuesta Flurry of Blows
  (O27d) y dónde poner el punto de extensión de coste; el patrón de Magic action;
  el patrón de estado temporal con fin por Incapacitado; cómo se hace el golpe
  sin armas con objetivo `pick` fuera de la acción Atacar. Escribe el checklist
  en TODO.md.
  Commit: "O36a: plan de Shadow y reconocimiento".
- [x] O36b · Esqueleto y nivel 3: módulo de la subclase, registro, ValueError
  por nivel/clase, los tres DATOS de Shadow Arts (Darkness, Darkvision, Shadowy
  Figments), nota de TODO sobre Darkness y sobre el modelo de luz.
  Commit: "O36b: esqueleto de Shadow y datos de Shadow Arts".
- [x] O36c · Shadow Step (nivel 6): ventaja en el siguiente ataque cuerpo a
  cuerpo (o registro como dato si el orden del turno lo impide).
  Commit: "O36c: Shadow Step".
- [x] O36d · Improved Shadow Step (nivel 11): 1 PF, golpe sin armas inmediato
  con ventaja.
  Commit: "O36d: Improved Shadow Step".
- [x] O36e · Cloak of Shadows (nivel 17): Magic action de 3 PF, Invisible
  persistente, Shadow Flurry con el punto de extensión de coste de Flurry,
  Partially Incorporeal como dato.
  Commit: "O36e: Cloak of Shadows".
- [x] O36f · Cierre: escenario dorado explícito
  `subclase_monk_shadow_17` (nivel 17, gladiador, ogro y un campeón aliado,
  como el del Thief; los escenarios existentes NO cambian),
  docs/clases/shadow.md completo, índices de §5, `python tools/mapa.py`,
  verificación completa y `graphify update .`. Actualiza "ESTADO ACTUAL" y deja
  en TODO.md solo lo pendiente real: quita Warrior of Shadow de las subclases
  pendientes del Monk (con esta, las cuatro del PHB 2024 quedan hechas; mantén
  "otras a decidir por el maintainer") y conserva las notas de Darkness, modelo
  de luz, revivir combatientes y Kensei's Shot si siguen vigentes.
  Commit: "O36f: cierre de Shadow".

O37 · Subclase Way of the Sun Soul (SCAG/XGE) — [7/7]
- [x] O37a · Reconocimiento y plan: lee la receta del Monk, docs/clases/monk.md, AGENTS.md
  §6 y docs/clases/hechizos_pj.md, y la doc de una subclase ya hecha. Localiza con
  MAPA.md/graphify y responde por escrito en la entrada de PASOS: cómo lanza hechizos el
  Eldritch Knight (¿con espacios?, ¿se puede lanzar sin espacios?, ¿se puede elegir nivel
  superior?, ¿escalado por nivel?); cómo se carga un hechizo de la API y qué formato tienen
  las fixtures; cómo se hace un ataque de hechizo a distancia de PJ y una opción de ataque
  especial del PJ (Psychic Blades); el orden acción/acción adicional (respuesta de O32a/O36a)
  y qué significa para Sun Bolt (bonus) y Arc Strike; la política de rules/area.py para
  conos y esferas; el mecanismo de represalias y de reacción única por ronda. DECIDE el
  camino A o B de Searing Arc Strike y regístralo. Escribe el checklist en TODO.md.
  Commit: "O37a: plan de Sun Soul y reconocimiento".
- [x] O37b · Esqueleto y nivel 3 (parte 1): módulo de la subclase, registro, ValueError por
  nivel/clase, Radiant Sun Bolt como opción de ataque de la acción Atacar (ataque de hechizo a
  distancia, daño radiante, sin Stunning Strike).
  Commit: "O37b: esqueleto de Sun Soul y Radiant Sun Bolt".
- [x] O37c · Radiant Sun Bolt como acción adicional (1 PF, dos ataques, solo si usó Sun Bolt
  en la acción Atacar de este turno) o su registro como dato si el orden del turno lo impide.
  Commit: "O37c: Radiant Sun Bolt como acción adicional".
- [x] O37d · Searing Arc Strike (nivel 6): Burning Hands (camino A o B), PF 2 a nivel//2,
  escalado por nivel, cono por area.py.
  Commit: "O37d: Searing Arc Strike".
- [x] O37e · Searing Sunburst (nivel 11): acción, esfera de 20 ft por area.py, salvación de
  Constitución, 2d6 + 2d6 por PF (0-3), sin mitad.
  Commit: "O37e: Searing Sunburst".
- [x] O37f · Sun Shield (nivel 17): reacción de 5 + Sab radiante a quien impacta cuerpo a
  cuerpo, reparto de la reacción única.
  Commit: "O37f: Sun Shield".
- [x] O37g · Cierre: escenario dorado explícito `subclase_monk_sun_soul_17` (nivel 17,
  gladiador, ogro y un campeón aliado, como el del Thief; con ≥2 enemigos para que
  Sunburst y Arc Strike se ofrezcan y con enemigos que atacan cuerpo a cuerpo para que Sun
  Shield se active; los escenarios existentes NO cambian), docs/clases/sun_soul.md completo,
  índices de §5, `python tools/mapa.py`, verificación completa y `graphify update .`.
  Actualiza "ESTADO ACTUAL" y deja en TODO.md solo lo pendiente real (quita Sun Soul de las
  subclases pendientes del Monk; mantén el resto y las notas vigentes: Darkness, modelo de
  luz, revivir combatientes, Kensei's Shot/Shadow Step/Sun Soul si dependen del orden del
  turno). Commit: "O37g: cierre de Sun Soul".

## DUDAS DE REGLA

(Formato de §6.1.4: `DUDA DE REGLA: <habilidad> — <qué no quedó
claro> — <interpretación elegida>`. Sin entradas.)

## PENDIENTES CONOCIDOS

Lo previo de este archivo (secciones siguientes) queda como bloque de
pendientes conocidos.

- Skirmisher (Scout) no conectado: el motor tiene `ataque_de_oportunidad`
  abstracto (Cavalier, Hold the Line), pero no hay movimiento ni
  posiciones que Skirmisher pueda alterar. Se deja como dato sin efecto.

### O11: acciones opcionales, requieren [ok]
Solo ejecutar cada acci?n despu?s de marcarla `[ok]`; las acciones aprobadas se registran en PASOS.

- [ ] Desactivar el LSP `vscode-html` para este repo.
- [ ] Desactivar el LSP `vscode-css` para este repo.

Discrepancia resuelta en O12: el overlay se declar? externo, pero estaba tracked;
se movi? a la configuraci?n global con el nombre `AGENTS-rldyour-overlay.md`.

- Push a `origin`: hay commits locales sin push (ver
  `git log origin/main..HEAD`).
- `_RNG_CREACION` de módulo (`rules/classes/*`: `random.Random(0)`
  a nivel de módulo) NO se resemilla por PJ: la creación depende del
  historial de `apply_class` en el proceso. Detectado por
  `tools/dorado.py` (escenario grupo variaba entre corridas en el
  mismo proceso). Dorado es estable en proceso nuevo. Reabrir SOLO
  como paso propio: resembrar cambiaría picks de creación (comportamiento).

### Monje: subclases pendientes (PHB 2024)
- Warrior of Mercy (PHB 2024) — **COMPLETADO (O34)**
- Warrior of Shadow (PHB 2024) — **COMPLETADO (O36)**
- Warrior of the Elements (PHB 2024) — **COMPLETADO (O31)**
- Warrior of the Open Hand (PHB 2024) — **COMPLETADO (O35)**
- Way of the Ascendant Dragon (Fizban's) — **COMPLETADO (O28)**
- Way of the Astral Self (Tasha's) — **COMPLETADO (O29)**
- Way of the Drunken Master (XGE) — **COMPLETADO (O30)**
- Way of the Kensei (XGE) — **COMPLETADO (O32)**
- Way of the Long Death (SCAG) — **COMPLETADO (O33)**
- Way of the Sun Soul (SCAG/XGE) — **COMPLETADO (O37)**
- Otras a decidir por el maintainer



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

## Pícaro: pendientes reales

- **Subclases pendientes**: Assassin, Inquisitive, Mastermind, Phantom,
  Scout, Soulknife, Swashbuckler y Thief ya están implementadas y
  registradas. Falta Arcane Trickster; la receta está en
  `docs/receta_subclase_rogue.md` y el contrato de registro (nivel 3,
  subclase desconocida) ya está congelado en
  `tests/clases/rogue/test_subclases.py`.
- **Datos sin efecto congelados** (reabrir SOLO si el sim modela la
  mecánica; tests en `tests/clases/rogue/`):
  - Thieves' Cant: sin modelo de idiomas.
  - Cunning Action Dash/Disengage y Cunning Strike Withdraw: sin
    movimiento/posiciones.
  - Cunning Action Hide ignora cobertura: sin posiciones; aplica
    Invisible con `break_on_attack=False`.
- **Poisoner's Kit**: `apply_rogue(poisoner_kit=True)` es un kwarg de
  creación; no hay inventario ni objeto que lo conceda. Sin el kwarg,
  Poison no se ofrece en Cunning Strike.
- **Stroke of Luck**: un uso por combate; recuperarlo con un descanso
  corto queda fuera hasta que existan descansos (criterio Ever-Ready
  Shot).
- **Revisar validación de armas de `apply_rogue`**: el texto oficial
  permite armas simples y marciales con Finesse o Light; hoy solo se
  valida Finesse. No hay test congelado que lo impida, pero el cambio
  afecta al Pícaro base y debe hacerse en un paso propio.

## Versiones 2024 pendientes de evaluar

Anotadas sin implementar; el repo usa la versión indicada en cada
subclase ya congelada.

- **Swashbuckler** (D&D: World of Warcraft, nov 2026): revisar si
  sustituye a la versión XGE de O25.
- **Phantom** (Ravenloft: The Horrors Within): revisar si sustituye a
  la versión TCE de O22.
- **Ancestral Guardian** (probablemente Path of the Spiritual Guardian
  en WoW): revisar si sustituye a la versión XGE del Bárbaro.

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

## Grafo y verificacion

- `.graphify_labels.pending.json` tiene etiquetas sin confirmar.
- Mantener GRAPH_REPORT.md y grafo al dia tras cambios.
- Verificacion obligatoria: `python tools/verificar.py`;
  `--rapido` omite la suite completa. Si cambia estructura: `graphify update .`.

## Rutina sugerida al abrir sesión

1. Leer este archivo.
2. `git status` → ¿trabajo sin commitear?
3. `pytest -q` → ¿suite en verde? (sin red; usa `cache/monsters/`)
4. Empezar tarea nueva.

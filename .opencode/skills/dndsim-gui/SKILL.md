---
name: dndsim-gui
description: Usar cuando se cree o modifique pantallas, componentes, estilos, textos i18n, guardado/carga de encuentros, gráficas de resultados, el indicador de dificultad o el backend de la GUI de DnD Sim.
---

# dndsim-gui — Skill de proyecto para la GUI de DnD Sim

## Contexto del proyecto (resumen)

**DnD Sim** es un simulador de combate por turnos de D&D 5e (SRD 2024). Enfrenta PJ contra monstruos de `dnd5eapi.co`, repite el combate *n* veces y mide victorias, daño, rondas y riesgo. Resultados reproducibles por semilla.

- Solo biblioteca estándar, Python 3.10+. `cache/` (no versionado) guarda monstruos, hechizos y listas de clase tras la primera descarga.
- Capas: `core < model < rules < engine/data < fachada (dnd_sim/__init__.py)`. Una capa solo importa de la suya o de una inferior.
- API pública usada por la GUI: `Abilities`, `Attack`, `AttackRange`, `PlayerCharacter`, `apply_class(pj, clase, subclase, level=, skills=)`, `load_monster`, `run_combat(combatientes, rng, verbose=)`, `simulate(combatientes, n=, seed=)`, `print_report`. La CLI ofrece `--json-report`, `--list-classes`, `--list-subclasses`.
- Claves de clase: `barbarian`, `fighter`, `rogue`, `monk`, `cleric`, `paladin`, `druid`, `ranger`, `generic`, `sorcerer`. 60+ subclases (ej.: `ancestral_guardian`, `berserker`, `champion`, `battle_master`). El catálogo se lee del registro del motor: **NUNCA** lo copies a mano en la GUI.
- Parámetros de simulación y defaults CLI: `-n 1000`, `--seed 1`, `--party 4` (rango 1-10), `--legendary-p 1.0`, `--resistance-p 1.0`, `--legendary-points None`, `--reckless-p 0.5`, `--charge-p 0.5`, `--utility-p 0.05`. Encuentro por defecto: `troll:1 goblin-minion:3 goblin-boss:1`.
- Modos de grupo CLI: aleatorio (`--party N`), por clase (`--party-class`), subclases concretas (`--party-subclass`) y diverso (`--party-diverse N`).
- `party_templates.py` contiene plantillas por clase/subclase: base de la "ficha prediseñada". `party_builders.py` construye los grupos.
- El proyecto tiene soporte (tests) de razas, trasfondos, habilidades y espacios de conjuro. **Verifica** qué soporta realmente el motor antes de listar campos editables. Lo no soportado queda como `[PENDIENTE]`.

## Decisiones de diseño cerradas (reglas duras)

### A. Stack y arquitectura → leer `references/stack.md`
- Web local servida por Python. Backend: FastAPI + uvicorn en extra opcional `[gui]`. Frontend: React + TypeScript + Vite, compilado a estáticos que sirve el backend. Gráficas: Apache ECharts en local. i18n: i18next (es/en). Estilos: CSS variables para tokens y temas claro/oscuro.
- La GUI es una capa por encima de la fachada: el backend **solo importa de `dnd_sim` (API pública)**. NUNCA de subpaquetes internos.
- NO modificar el motor desde la GUI. Si falta algo (ej.: callback de progreso en `simulate`), propone un cambio mínimo en la fachada y pide confirmación.
- Núcleo = solo biblioteca estándar. Dependencias GUI en extra `[gui]` (`pip install dnd-sim[gui]`).
- Rendimiento: simulación en pool de procesos, NUNCA en hilo del servidor ni de la interfaz, con barra de progreso y botón Cancelar. Backend devuelve resultados AGREGADOS; solo el log del primer combate viaja completo.
- `[PENDIENTE]` Reproducibilidad al paralelizar: derivar sub-semillas puede cambiar resultados respecto a CLI. Comprueba `simulate` y NO decidas sin consultar.
- Catálogos (clases, subclases, monstruos) se leen del motor y de la caché.

### B. Pantalla principal "Encuentro" (tres zonas) → leer `references/screens.md`
Grupo | Enemigos | Simulación. Barra superior con pestañas (Encuentro, Resultados), selector ES|EN, botones Guardar y SIMULAR siempre visibles.

### C. Zona Grupo (1-10 PJ) → leer `references/screens.md`
- Tarjetas PJ (clase, subclase, nivel, PV/CA) y botón "+ PJ".
- Modos: Manual, Aleatorio, Diverso (N clases distintas, subclase aleatoria). Tarjeta aleatoria tiene botón de re-sorteo.
- Al elegir clase/subclase carga plantilla de `party_templates.py`. Campos editables marcados con asterisco. "Restablecer" por campo y global.
- Editor lateral con pestañas: Base, Estadísticas, Ataques, Equipo, Hechizos, Origen. Rasgos por nivel en solo lectura. Avisa si nivel no tiene rasgos de subclase.

### D. Zona Enemigos (máx. 20) → leer `references/screens.md`
- Buscador con autocompletado sobre catálogo (caché) y filtros CR/tipo/tamaño.
- Un tipo = una fila con contador `[-]n[+]`. Muestra CR, PV, CA, insignias legendario/guarida. Contador total "n/20".
- Máximo 20 = constante configurable `[PENDIENTE]` pruebas de carga.
- Controles de acciones legendarias, resistencia y puntos legendarios solo si hay monstruo que los use.
- Medidor dificultad oficial en vivo → `references/difficulty.md`.

### E. Zona Simulación → leer `references/screens.md`
- Número de combates (slider con atajos 100/1k/5k/10k y campo libre), tiempo estimado, semilla con botón dado, casilla "Ver primer combate", sección plegada "Comportamiento IA" (reckless-p, charge-p, utility-p) con tooltips en lenguaje llano.

### F. Resultados (pestañas) → leer `references/screens.md`
Resumen | Combatientes | Rondas | Riesgo | Log | Datos.
- Resumen: barra apilada victorias PJ/monstruos/empates con margen error (1.96√(p(1-p)/n)), KPIs (rondas medias, P(PJ cae), P(derrota)), dos indicadores dificultad.
- Combatientes: tabla ordenable (daño infligido/recibido, PV restantes). Con 20 enemigos, agregar por tipo con conmutador "ver individuales".
- Rondas: histograma con mediana. Riesgo: percentiles PV y mapa calor qué PJ cae y en qué ronda. Condiciones y escapes: barras.
- Log: SOLO texto. Rondas plegables, color por equipo, filtros (solo daño, ocultar fallos, por combatiente). Virtualizado y plegado para eficiencia.
- Datos: exportar JSON, reusando estructura `--json-report` más campo `schema`.

### G. Alcance por fases → leer `references/screens.md` (sección fases)
1. **Fase 1 (MVP)**: todo B-F, guardar/cargar JSON, ES/EN, descarga offline. Hito distribución: ejecutables descargables (Windows, macOS, Linux) en Releases GitHub + `pip install`.
2. **Fase 2**: escalado de monstruos.
3. **Fase 3**: replay visual con barras PV e imágenes PJ/NPC (subidas por usuario + iconos genéricos; no redistribuir arte oficial).
4. **Fase 4**: comparador A/B (dos configs lado a lado con deltas), barridos de parámetros, historial de ejecuciones (en memoria, persiste solo si usuario exporta). Resultado ejecución = objeto serializable autocontenido (config + semilla + resultados).
5. **Fase 5**: versión móvil.
- Móvil NO es requisito hasta fase 5: diseña y verifica solo escritorio.
- Deja puntos de extensión razonables para fases 2-4 sin implementarlas.

### H. Guardado, semilla y JSON → leer `references/encounter-schema.md`
- NO autoguardado. Solo botones explícitos "Guardar encuentro" y "Guardar resultados" (ambos exportan JSON). Aviso al cerrar con cambios sin guardar. Borrador en memoria.
- Una semilla general. Deriva sub-semillas para grupo aleatorio y simulación de forma determinista. Comprueba `main.py --seed` para generación de grupo y respeta ese comportamiento.
- Archivo guarda solo overrides sobre plantilla + `schema`, versión motor y versión plantillas. En modos aleatorio/diverso guarda también miembros resueltos para reproducibilidad aunque cambie catálogo.
- Validación al cargar con errores claros y migración por `schema`.
- Formato de referencia documentado en `references/encounter-schema.md`.

### I. Dificultad oficial vs simulada → leer `references/difficulty.md`
- **Oficial (SRD 5.2.1, 2024)**: tres niveles (Baja, Moderada, Alta). Presupuesto XP por personaje según nivel; se multiplica por nº PJ (niveles mixtos = suma). NO multiplicador por nº monstruos. XP total = suma XP cada monstruo (campo `xp` o tabla CR). Etiqueta = dificultad más baja cuyo presupuesto cubre XP; si supera todo → "Superior a Alta".
- Valores presupuesto en `xp_budget.json` (tabla SRD 5.2.1). NO de memoria. Comprobación: nivel 5 = 500/750/1100 XP por PJ (4 PJ = 2000/3000/4400).
- **Simulada (estimación)**: P(PJ cae) y P(derrota). Umbrales iniciales VALIDADOS por autor y editables en ajustes: Baja si P(PJ cae) < 25%; Moderada 25-60%; Alta si > 60% o P(derrota) > 5%; "Superior" si P(derrota) > 25%. Guardar en `difficulty_thresholds.json` con comentario "valores de partida, calibrar con ejecuciones reales".
- UI muestra ambos medidores juntos, tooltip: simulada es estimación de un único combate, no sustituye tabla oficial.

### J. Offline, i18n, nombres contenido y licencias → leer `references/design-system.md`
- Asistente primera ejecución "Descargar catálogo para uso offline" (monstruos, hechizos, listas clase) con progreso y reanudación. Insignia "Offline ✓". Lo que falte se descarga al vuelo si hay conexión.
- Todos recursos (fuentes, iconos, librería gráficas) empaquetados en local. **NUNCA CDN**.
- i18n: `es.json` y `en.json`, cambio idioma inmediato, claves tipo `pantalla.seccion.elemento`. **NUNCA textos hardcodeados en componentes**.
- Nombres monstruos, hechizos, rasgos se muestran en inglés tal como vienen de la API, también con interfaz en español. Toda visualización pasa por función única `display_name(tipo, clave)` que hoy devuelve original, para añadir traducciones después. **NO crear `names.es.json` ahora**.
- Atribuciones: nota SRD 5.2 (CC BY 4.0; verifica texto exacto) en pestaña "Acerca de" y README. Si `game-icons.net` (CC BY 3.0), atribuir también.

### K. Estética → leer `references/design-system.md`
- Fantasía legible. Tema oscuro "taberna" por defecto y claro "pergamino". Paleta: burdeos, oro envejecido, verde bosque, tinta. Tokens color (CSS variables) contraste AA (4.5:1) documentados.
- Colores equipo aptos daltonismo: azul/teal PJ, naranja/rojo monstruos, reforzados con icono (escudo/calavera). No depender solo del color. Gráficas misma paleta.
- Tipografía: decorativa estilo clásico SOLO para títulos (licencia OFL); fuente legible con cifras tabulares para tablas, log, números. Empaquetadas en local.
- Divulgación progresiva: lo común visible, lo avanzado plegado. Tooltips jerga 5e. Tarjetas PJ modo rápido: stats salen de plantilla y solo se ven al pulsar "Editar".

### L. Verificación → leer `references/verification.md`
- Tras **CADA** cambio visual: levanta app, captura pantalla, revisa consola antes de dar tarea por terminada, con Playwright MCP o Chrome DevTools MCP. Capturas no se versionan.
- Matriz mínima: escritorio 1440px y 1280px; tema claro y oscuro; ES y EN (comprobar desbordes textos largos); consola sin errores; estados vacío, 10 PJ, 20 enemigos, resultados muchos combatientes.
- Prueba sin red: con caché descargada, app debe cargar y simular.
- Informa de lo NO verificado; no lo des por hecho.

### M. Distribución y empaquetado → leer `references/packaging.md`
- Ahora: `pip` con extra opcional `[gui]`. Tras estabilizar fase 1: ejecutables en Releases con PyInstaller sobre estáticos compilados `[PENDIENTE confirmar herramienta]`. Avisar en Releases: ejecutables sin firmar pueden provocar avisos antivirus/SmartScreen en Windows.
- Reglas desde día 1 para no bloquear empaquetado:
  - Ninguna ruta relativa al directorio de trabajo.
  - Caché y guardados en directorio datos usuario configurable (`cache/` solo default en desarrollo).
  - Recursos estáticos localizados mediante función de rutas que funcione en modo empaquetado.
  - App arranca sin red.
  - Versión app visible en "Acerca de".
- No crear automatización Releases aún.

### N. Pendientes visibles (TODO) — no son decisiones cerradas
1. Reproducibilidad al paralelizar simulación `[PENDIENTE, ver A]`.
2. ~~Estructura carpetas, comandos arranque, build frontend, test: rellenar al crear esqueleto proyecto.~~ **HECHO** (ver README sección GUI y `references/packaging.md`).
3. Confirmar PyInstaller como herramienta empaquetado cuando fase 1 estable `[PENDIENTE]`.
4. Campos editables no soportados por motor (razas, trasfondos, hechizos, equipo) `[PENDIENTE hasta verificar]`.

**Decisiones YA CERRADAS (no son TODO):** stack web local, distribución, contenido fase 4, nombres en inglés, umbrales dificultad simulada.

## Flujo de trabajo para el agente

1. **Lee el archivo de referencia correspondiente** según la tarea (ver "Divulgación progresiva" abajo).
2. **Verifica en el código** lo que la skill dice (catálogos, API, defaults, plantillas). Si el código contradice a la skill, **gana el código** y anótalo en el informe.
3. **Implementa lo mínimo** que cumpla la especificación. No inventes features de fases futuras.
4. **Ejecuta verificación visual** (`references/verification.md`) tras cada cambio visual.
5. **Actualiza memories** si creas hechos duraderos (arquitectura, diseño, tokens).

## Divulgación progresiva — ¿qué archivo leer y cuándo?

| Situación | Archivo a leer |
|-----------|----------------|
| Stack, backend, frontend, capas, rendimiento, catálogos | `references/stack.md` |
| Wireframes, comportamiento pantallas, zonas, editor, fases | `references/screens.md` |
| Formato JSON encuentro, semilla, guardado, migración | `references/encounter-schema.md` |
| Dificultad oficial (XP) vs simulada (probabilidades), umbrales | `references/difficulty.md` |
| Tokens, temas, tipografía, iconos, colores, licencias, i18n | `references/design-system.md` |
| Verificación visual, matriz, consola, offline | `references/verification.md` |
| Empaquetado, PyInstaller, rutas, versión, Releases | `references/packaging.md` |

## Checklist final (antes de dar tarea por terminada)

- [ ] Cambio respeta capas: backend solo importa de `dnd_sim` (API pública).
- [ ] Textos usan claves i18n (`pantalla.seccion.elemento`), no hardcodeados.
- [ ] Recursos (fuentes, iconos, ECharts) empaquetados en local, sin CDN.
- [ ] Simulación corre en pool de procesos, no en hilo servidor/UI.
- [ ] Backend devuelve resultados agregados; solo log primer combate completo.
- [ ] Semilla única, derivación determinista para grupo aleatorio y simulación.
- [ ] Guardado solo botones explícitos, no autoguardado; aviso al cerrar con cambios.
- [ ] Formato JSON incluye `schema`, versión motor, versión plantillas, overrides.
- [ ] Dificultad oficial calculada con `xp_budget.json` (SRD 5.2.1), no de memoria.
- [ ] Dificultad simulada usa umbrales de `difficulty_thresholds.json` (editables).
- [ ] Colores equipo con iconos (daltonismo), contraste AA documentado.
- [ ] Verificación visual ejecutada: matriz mínima, consola limpia, offline OK.
- [ ] No se implementa nada de fases 2-5 (solo puntos de extensión).
- [ ] `[PENDIENTE]` visibles en código/comentarios donde corresponda.
- [ ] Informe final incluye: árbol archivos, resumen, discrepancias código vs skill, lista `[PENDIENTE]`, bloque AGENTS.md propuesto (sin aplicar).
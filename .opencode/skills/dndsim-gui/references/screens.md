# Wireframes y comportamiento de pantallas — dndsim-gui

## Estructura general

```
+--------------------------------------------------------------------------+
| DnD Sim  [Encuentro]  [Resultados]           ES|EN  [Guardar]  [SIMULAR] |
+--------------------------+------------------------+----------------------+
| GRUPO (4/10)      [+ PJ] | ENEMIGOS (5/20)        | SIMULACION           |
| ( Manual|Azar|Diverso )  | [ Buscar... ] [CR v]   | Combates: [ 1000 ]   |
| > Guerrero - B. Master   | > Troll   CR5 [-]1[+]  | Semilla [ 1 ] [🎲]   |
|   Nv 5 | PV 50 | CA 18   | > Gob.min 1/8 [-]3[+]  | [x] Ver 1er combate  |
| > Clerigo - Life         | > Gob.jefe CR1 [-]1[+] | > Avanzado (IA)      |
|   Nv 5 | PV 38 | CA 18   |                        | Tiempo est.: ~12 s   |
| ... (+2 PJ)              | XP total: 2,075        | Catalogo: offline OK |
|                          | [#|#----|-----|-----]  |                      |
|                          | Oficial: MODERADA      |                      |
+--------------------------+------------------------+----------------------+
```

- **Barra superior**: título, pestañas (Encuentro / Resultados), selector idioma (ES|EN), botones Guardar encuentro / SIMULAR siempre visibles.
- **Tres zonas** en Encuentro: Grupo (izq), Enemigos (centro), Simulación (der). En pestaña Resultados, las tres zonas se reemplazan por la vista de resultados.

---

## Zona Grupo (1–10 PJ)

### Vista tarjetas (lista)

- Cada tarjeta muestra: **clase - subclase**, **nivel**, **PV**, **CA**.
- Botón **"+"** para añadir PJ (abre editor en modo creación).
- Selector de **modo de creación** (radio/group): `Manual` | `Aleatorio` | `Diverso`.
  - **Manual**: usuario elige clase, subclase, nivel; se carga plantilla; edita campos.
  - **Aleatorio**: elige N al azar de `PARTY_TEMPLATES_RANDOM` (sin repetir). Cada tarjeta tiene botón **🔄 re-sorteo** (reemplaza esa tarjeta por otra aleatoria).
  - **Diverso**: N clases **distintas** (de `classes_with_templates`), subclase aleatoria cada una. Botón 🔄 re-sorteo por tarjeta.
- Límite: **10 PJ** (constante configurable, hardcoded en UI por ahora).
- Al elegir clase + subclase → **carga plantilla de `party_templates.py`** (clave exacta del registro).
- **Campos editables**: cada campo modificado sobre la plantilla se marca con **asterisco (*)**.
- Botón **"Restablecer"** por campo (vuelve a valor plantilla) y **"Restablecer todo"** (vuelve a plantilla completa).

### Editor de personaje (panel lateral / modal)

Pestañas:
1. **Base**: Clase (select con búsqueda), Subclase (select en cascada con búsqueda, filtrado por clase), Nivel (1–20, control global + override por PJ).
2. **Estadísticas**: 6 características (valor + modificador calculado), PV (auto/manual), CA (auto/manual), Competencia (calculada por nivel).
3. **Ataques**: lista de ataques (nombre, dado, habilidad, rango). Añadir/eliminar/editar.
4. **Equipo**: `[PENDIENTE]` verificar soporte motor para equipamiento.
5. **Hechizos**: `[PENDIENTE]` verificar soporte motor para listas de hechizos y slots.
6. **Origen**: Raza y trasfondo. `[PENDIENTE]` verificar soporte motor (`load_race`, `load_background`, `apply_class` con raza/trasfondo).
- **Rasgos por nivel**: solo lectura, muestra lo que da la subclase en cada nivel. **Avisa en UI** si el nivel elegido no tiene rasgos de la subclase (ej.: subclase da rasgo en nivel 3 y PJ es nivel 2).

---

## Zona Enemigos (máx. 20)

### Buscador y filtros

- Input **buscar con autocompletado** sobre catálogo local (`cache/` + motor). Debounce ~150ms.
- Filtros (selects): **CR** (rango), **Tipo**, **Tamaño**.
- **Escalado de monstruos NO entra en esta fase** (fase 2).

### Lista de enemigos

- Cada **tipo de monstruo = una fila** con:
  - Nombre (clave API, ej. `troll`, `goblin-minion`)
  - CR, PV, CA
  - Insignias: ⚔️ Legendario, 🏰 Guarida (si aplica)
  - Contador `[-] n [+]` (mín 1, máx limitado por total 20)
- **Contador total**: `n/20` (ej. `5/20`).
- **Máximo 20** = constante configurable `[PENDIENTE pruebas de carga]`.
- Controles de **acciones legendarias, resistencia legendaria, puntos legendarios** aparecen **SOLO si hay al menos un monstruo que los use** (ver ficha: `legendary_actions`, `legendary_resistance`, `legendary_points`).

### Medidor de dificultad oficial (en vivo)

- Barrita visual: `[#|#----|-----|-----]` con etiqueta **Baja / Moderada / Alta / Superior a Alta**.
- Cálculo: ver `references/difficulty.md` (oficial = XP budget SRD 5.2.1).
- Se actualiza al cambiar enemigos, contador, o grupo (nivel PJ).
- Tooltip: explica presupuesto XP y nivel de PJ.

---

## Zona Simulación

- **Número de combates**: slider logarítmico + atajos botones `100` `1k` `5k` `10k` + campo numérico libre (1–100000).
- **Tiempo estimado**: texto dinámico basado en N, nº combatientes, heurística simple (ej. `~12 s`).
- **Semilla**: input numérico + botón **🎲** (genera aleatoria `crypto.randomUUID()` o `Math.random()`).
- **Casilla**: `[x] Ver primer combate` (si marcada, backend devuelve log completo del primer combate).
- **Sección plegada "Comportamiento de la IA"** (colapsada por defecto):
  - `reckless-p` (slider 0–1, default 0.5) — tooltip: "Probabilidad de que un bárbaro use Ataque Temerario cada turno"
  - `charge-p` (slider 0–1, default 0.5) — tooltip: "Probabilidad de que un Cavalier cargue con Ferocious Charger"
  - `utility-p` (slider 0–1, default 0.05) — tooltip: "Probabilidad de usar acción utilitaria (Esquivar/Agarrar/Empujar) en vez de atacar"
  - `legendary-p` (slider 0–1, default 1.0) — tooltip: "Probabilidad de que monstruos usen acción legendaria"
  - `resistance-p` (slider 0–1, default 1.0) — tooltip: "Probabilidad de que Legendary Resistance convierta fallo en éxito"
  - `legendary-points` (input numérico opcional) — tooltip: "Puntos legendarios fijos por monstruo (sin bonus guarida)"

---

## Pestaña Resultados (vista aparte)

Tabs: **Resumen** | **Combatientes** | **Rondas** | **Riesgo** | **Log** | **Datos**

### Resumen

- **Barra apilada** victorias: PJ (verde/teal) | Monstruos (naranja/rojo) | Empates (gris). Con **margen de error** `±1.96·√(p(1-p)/n)`.
- **KPIs**: Rondas medias, P(algún PJ cae), P(derrota).
- **Dos indicadores dificultad** uno junto al otro:
  - Oficial (XP): barrita con etiqueta
  - Simulada (estimación): barrita con etiqueta
  - Tooltip en simulada: *"Estimación de un único combate; no sustituye a la tabla oficial SRD"*
- **Mini-gráficas**: histograma de rondas + daño por combatiente (responsive, se apilan en móvil).

### Combatientes

- Tabla ordenable (click en cabecera): columnas = Nombre, Tipo (PJ/Monstruo), Daño infligido, Daño recibido, PV restantes (media ± DE), Victorias %.
- Con **20 enemigos**: conmutador **"Ver individuales"** (OFF = agregado por tipo monstruo; ON = filas individuales). Default OFF si > 10 filas.

### Rondas

- **Histograma** (ECharts) de nº rondas por combate. Línea vertical = **mediana**.
- Tooltip en barra: cuenta, porcentaje.

### Riesgo

- **Percentiles de PV** (P10, P25, P50, P75, P90) por equipo (PJ / Monstruos) — gráfico de áreas o box-plot.
- **Mapa de calor**: filas = PJ, columnas = ronda, color = probabilidad de que ese PJ caiga en esa ronda.
- **Condiciones y escapes**: barras apiladas (condición × cuenta total).

### Log (SOLO TEXTO en fase 1)

- **Rondas plegables** (acordeón). Cada ronda expandible.
- **Color por equipo**: PJ = azul/teal, Monstruos = naranja/rojo (icono escudo/calavera + color).
- **Filtros** (chips/checkboxes):
  - `[ ] Solo daño`
  - `[ ] Ocultar fallos`
  - `[ ] Por combatiente` (select multi)
- **Virtualizado**: solo renderiza rondas visibles + plegado. Con muchos combatientes (ej. 20 enemigos × 1000 combates), el log del **primer combate** debe ser eficiente.

### Datos

- Botón **Exportar JSON** → descarga archivo con estructura `--json-report` + campo `schema`.
- Botón **Guardar resultados** → guarda en encuentro actual (campo `results` en JSON encuentro).

---

## Alcance por fases (resumen)

| Fase | Contenido | Hito distribución |
|------|-----------|-------------------|
| **1 (MVP)** | Todo lo anterior (B–F), guardar/cargar JSON, ES/EN, offline-first | Ejecutables Windows/macOS/Linux en GitHub Releases + `pip install dnd-sim[gui]` |
| **2** | Escalado de monstruos (ajustar PV, CA, daño, CR por nivel de grupo) | — |
| **3** | Replay visual: barras PV animadas, imágenes PJ/NPC (subidas por usuario + iconos genéricos). **No redistribuir arte oficial** | — |
| **4** | Comparador A/B (dos configs lado a lado, deltas victorias/rondas/riesgo), barridos parámetros (gráfica líneas), historial ejecuciones (en memoria, persiste solo si exporta). Resultado = objeto serializable autocontenido (config + semilla + resultados) | — |
| **5** | Versión móvil (responsive, touch) | — |

**Regla:** Móvil NO es requisito hasta fase 5. Diseña y verifica **solo escritorio**. Deja puntos de extensión razonables (interfaces, tipos) para fases 2–4 sin implementarlas.

---

## Estados de UI a verificar (matriz mínima)

| Estado | Descripción |
|--------|-------------|
| Vacío | 0 PJ, 0 enemigos, sin resultados |
| 10 PJ | Límite superior grupo |
| 20 enemigos | Límite superior enemigos |
| Muchos combatientes | Resultados con n=10000, log virtualizado |
| Tema claro / oscuro | Ambos temas |
| ES / EN | Ambos idiomas, textos largos en EN (desbordes) |
| Offline | Caché descargada, sin red, simula OK |
| Consola | Sin errores JS, sin warnings React |
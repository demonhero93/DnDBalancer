# Stack y arquitectura — dndsim-gui

## Decisión cerrada: Web local servida por Python

**Modo por defecto:** abrir navegador en `http://127.0.0.1:<puerto>`  
**Opcional:** ventana propia con `pywebview` sin cambiar código (misma URL).

## Backend (extra `[gui]`)

- **Framework:** FastAPI + uvicorn
- **Expone:**
  - Catálogos: clases, subclases, monstruos (leídos del motor + caché)
  - Encuentros: CRUD, validación, migración por `schema`
  - Simulación: endpoint que lanza pool de procesos, emite progreso por **SSE** (Server-Sent Events), soporta cancelación
- **Red:** escucha **SOLO en 127.0.0.1** por defecto; puerto configurable
- **Capa:** el backend **SOLO importa de `dnd_sim` (API pública)**. NUNCA de subpaquetes internos (`dnd_sim.core`, `dnd_sim.rules`, etc.)
- **NO modificar el motor** desde la GUI. Si falta algo (ej.: callback de progreso en `simulate`), propone cambio mínimo en la fachada (`dnd_sim/__init__.py`) y pide confirmación.
- **Dependencias:** van en `pyproject.toml` bajo `optional-dependencies.gui`. El núcleo sigue siendo **solo biblioteca estándar**.

## Frontend

- **Stack:** React 18 + TypeScript + Vite
- **Build:** compilado a estáticos (`dist/`) que sirve el backend FastAPI (`StaticFiles`)
- **Desarrollo:** servidor Vite con proxy al backend (`/api` → `http://127.0.0.1:<puerto_backend>`)
- **Gráficas:** **Apache ECharts** empaquetado en local (`npm i echarts`), **NUNCA CDN**
- **i18n:** `i18next` con `es.json` y `en.json` en `public/locales/` (o `src/locales/` copiados al build)
- **Log virtualizado:** lista con plegado de rondas y renderizado bajo demanda
- **Estilos:** **CSS variables** para tokens y temas claro/oscuro (ver `references/design-system.md`)

## Capas y límites de importación

```
GUI Frontend (React/TS)
       ↓ HTTP/SSE
GUI Backend (FastAPI)  ←── SOLO importa de dnd_sim (fachada pública)
       ↓
dnd_sim (core < model < rules < engine/data < fachada)
```

**Regla de oro:** el backend de la GUI es una **capa por encima de la fachada**. No rompe el orden de capas del motor.

## Rendimiento y concurrencia

- La simulación (`simulate`) corre en un **pool de procesos** (`concurrent.futures.ProcessPoolExecutor` o `multiprocessing.Pool`), **NUNCA** en el hilo del servidor ni de la interfaz.
- El backend expone endpoint `/api/simulate` que:
  1. Recibe configuración + semilla
  2. Lanza worker(s) en pool
  3. Emite progreso por SSE (eventos: `progress`, `done`, `error`, `cancelled`)
  4. Devuelve **resultados AGREGADOS** (no datos por combate individual)
  5. **Solo el log del primer combate** viaja completo (para pestaña Log)
- Barra de progreso en frontend + botón **Cancelar** (cancela task en pool).
- `[PENDIENTE]` **Reproducibilidad al paralelizar:** derivar una semilla por combate o por lote puede cambiar los resultados respecto a la CLI con la misma semilla. **Comprueba cómo funciona hoy `simulate` en `dnd_sim/engine/stats.py` y NO decidas sin consultar.**

## Catálogos (clases, subclases, monstruos)

- **Fuente única:** el motor (`dnd_sim`) y la caché local (`cache/`)
- **NUNCA** copiar a mano listas de clases/subclases/monstruos en la GUI
- Backend expone endpoints que leen del registro del motor:
  - `GET /api/classes` → lista clases con subclases (clave, nombre, nivel base)
  - `GET /api/monsters?search=&cr=&type=&size=` → autocompletado + filtros
  - `GET /api/monsters/<index>` → ficha completa para zona Enemigos
- Caché: primera descarga guarda en `cache/`; posteriores usan disco. Asistente offline en primera ejecución (ver `references/design-system.md`).

## Verificación de capas (tools/verificar.py)

`tools/verificar.py` ejecuta `tools/capas.py` que verifica el orden de importaciones. **Propón (sin aplicar) cómo incluir la GUI como capa superior:**

```python
# En tools/capas.py, añadir excepción para la GUI:
EXCEPCION_GUI = "dnd_sim_gui.backend (capa GUI) -> dnd_sim (fachada pública)"
# Y en capas_ok(), permitir esta excepción además de EXCEPCION_CAPA
```

La GUI backend debe vivir en `dnd_sim_gui/` (paquete separado) o en `gui/backend/` para que el checker de capas la vea como capa distinta.

## Variables de entorno relevantes

- `DNDSIM_GUI_PORT` — puerto backend (default: 8765)
- `DNDSIM_GUI_HOST` — host bind (default: 127.0.0.1)
- `DNDSIM_DATA_DIR` — directorio datos usuario (cache, guardados, config). Default: `./cache` en desarrollo, directorio datos app en empaquetado (ver `references/packaging.md`).
- `DNDSIM_OFFLINE` — "1" para forzar modo offline (no descargas al vuelo)
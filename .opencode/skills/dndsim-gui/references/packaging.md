# Distribución y empaquetado — dndsim-gui

## Estrategia actual (fase 1)

**Instalación principal:** `pip install dnd-sim[gui]`
- Extra opcional `[gui]` en `pyproject.toml` con dependencias: `fastapi`, `uvicorn`, `python-multipart`, `jinja2`, `watchfiles` (dev).
- Frontend compilado a estáticos (`gui/frontend/dist/`) incluido en `package_data` / `MANIFEST.in`.
- Entry point: `dndsim-gui` → lanza backend + abre navegador.

**Post-fase 1 (estable):** Ejecutables descargables en **GitHub Releases**.
- Windows: `.exe` (firmado si posible, sino avisar SmartScreen)
- macOS: `.app` / `.dmg` (notarizado si posible, sino avisar Gatekeeper)
- Linux: `AppImage` / `.tar.gz` (binario standalone)
- **Herramienta:** `[PENDIENTE confirmar] PyInstaller` / `pyoxidizer` / `Nuitka` / `cx_Freeze`. Decidir cuando fase 1 esté estable.

---

## Reglas desde el día 1 (no bloquear empaquetado futuro)

### 1. Ninguna ruta relativa al directorio de trabajo (cwd)

```python
# MAL
with open("cache/monsters.json") as f:
    ...

# BIEN
from dndsim_gui.paths import data_dir

with open(data_dir() / "cache" / "monsters.json") as f:
    ...
```

### 2. Caché y guardados en directorio de datos de usuario configurable

```python
# dndsim_gui/paths.py
import os
from pathlib import Path


def data_dir() -> Path:
    """Directorio de datos persistentes de la app."""
    # 1. Variable de entorno (prioridad alta)
    if env := os.environ.get("DNDSIM_DATA_DIR"):
        return Path(env).expanduser().resolve()

    # 2. Modo desarrollo (repo local)
    if (Path.cwd() / "pyproject.toml").exists() and (Path.cwd() / "dnd_sim").exists():
        return Path.cwd() / "cache"  # Solo en desarrollo

    # 3. Directorio estándar por OS (producción / empaquetado)
    if os.name == "nt":  # Windows
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        return base / "DnDSim"
    elif sys.platform == "darwin":  # macOS
        return Path.home() / "Library" / "Application Support" / "DnDSim"
    else:  # Linux / Unix
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
        return base / "dndsim"


def ensure_data_dir() -> Path:
    d = data_dir()
    d.mkdir(parents=True, exist_ok=True)
    (d / "cache").mkdir(exist_ok=True)
    return d
```

**Uso en backend:**
```python
from dndsim_gui.paths import ensure_data_dir

CACHE_DIR = ensure_data_dir() / "cache"
SAVES_DIR = ensure_data_dir() / "saves"
```

### 3. Recursos estáticos localizados mediante función de rutas

```python
# dndsim_gui/paths.py (continuación)
import sys
from pathlib import Path


def static_dir() -> Path:
    """Directorio con archivos estáticos compilados (frontend/dist)."""
    # 1. Empaquetado (PyInstaller: sys._MEIPASS, Nuitka: sys.frozen_dir, etc.)
    if getattr(sys, "frozen", False):
        # PyInstaller
        if hasattr(sys, "_MEIPASS"):
            return Path(sys._MEIPASS) / "gui" / "frontend" / "dist"
        # Nuitka / otros
        return Path(sys.executable).parent / "gui" / "frontend" / "dist"

    # 2. Desarrollo / pip install: paquete instalado
    try:
        import dndsim_gui

        return Path(dndsim_gui.__file__).parent / "static"
    except ImportError:
        pass

    # 3. Desarrollo local (repo)
    return Path(__file__).parent.parent / "gui" / "frontend" / "dist"
```

**En FastAPI:**
```python
from fastapi.staticfiles import StaticFiles
from dndsim_gui.paths import static_dir

app.mount("/", StaticFiles(directory=static_dir(), html=True), name="static")
```

### 4. La app arranca sin red

- Backend: no hace llamadas de red al iniciar (solo carga catálogos de `cache/` o `data_dir()`).
- Frontend: todos los assets (JS, CSS, fuentes, iconos, ECharts) en `static_dir()`.
- Si falta caché: descarga al vuelo **solo cuando el usuario lo pide** (botón "Descargar catálogo"), no al arranque.

### 5. Versión de la app visible en "Acerca de"

```python
# dndsim_gui/__about__.py
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("dnd-sim")
except PackageNotFoundError:
    __version__ = "dev"

__app_name__ = "DnD Sim GUI"
__author__ = "Jose Maria"
__license__ = "MIT + CC BY 4.0 (SRD 5.2)"
```

**Frontend:** `import { version } from 'dndsim-gui/__about__'` (o inyectada en `index.html` via Vite `define`).

---

## Estructura de archivos para empaquetado

```
dnd_sim/                 # Motor (solo stdlib)
  __init__.py
  core/, model/, rules/, engine/, data/
gui/
  backend/               # FastAPI app (extra [gui])
    main.py              # create_app(), lifespan, routes
    paths.py             # data_dir(), static_dir(), cache_dir()
    routes/
      encounters.py
      simulation.py
      catalog.py
    __about__.py
  frontend/              # React + TS + Vite
    src/
    public/
    dist/                # Generado por `npm run build` (copiado a paquete)
    package.json
    vite.config.ts
pyproject.toml           # [project.optional-dependencies.gui]
MANIFEST.in              # include gui/backend/** gui/frontend/dist/**
```

**`pyproject.toml` relevante:**
```toml
[project]
name = "dnd-sim"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = []  # Solo stdlib

[project.optional-dependencies]
gui = [
    "fastapi>=0.110",
    "uvicorn[standard]>=0.29",
    "python-multipart>=0.0.9",
    "jinja2>=3.1",
    "watchfiles>=0.21",  # Solo dev, para reload
]

[tool.setuptools.packages.find]
where = ["."]
include = ["dnd_sim*", "gui*"]

[tool.setuptools.package-data]
"*" = ["gui/frontend/dist/**", "gui/backend/**"]
```

---

## Entry point (pip install)

```toml
[project.scripts]
dndsim = "dnd_sim.__main__:main"           # CLI actual
dndsim-gui = "gui.backend.main:cli_entry"  # GUI
```

**`gui/backend/main.py`:**
```python
import uvicorn
from .app import create_app
from ..paths import ensure_data_dir


def cli_entry():
    ensure_data_dir()  # Crea cache/, saves/
    app = create_app()
    uvicorn.run(app, host="127.0.0.1", port=8765, log_level="info")
```

---

## PyInstaller (cuando se confirme) — especificación preliminar

```python
# gui/pyinstaller.spec (preliminar)
block_cipher = None

a = Analysis(
    ["gui/backend/main.py"],
    pathex=[],
    binaries=[],
    datas=[
        ("gui/frontend/dist", "gui/frontend/dist"),
        ("dnd_sim", "dnd_sim"),
        ("cache", "cache"),  # Solo plantilla, vacía
    ],
    hiddenimports=[
        "dnd_sim",
        "dnd_sim.core",
        "dnd_sim.model",
        "dnd_sim.rules",
        "dnd_sim.engine",
        "dnd_sim.data",
        "party_templates",
        "party_builders",
        "fastapi",
        "uvicorn",
        "starlette",
        "pydantic",
        "multiprocessing",
        "concurrent.futures",
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=["pytest", "tkinter", "matplotlib"],
    cipher=block_cipher,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="dndsim-gui",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Ventana sin consola (GUI)
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,  # [PENDIENTE] firma Windows/macOS
    entitlements_file=None,
)
```

**Notas:**
- `console=False` en Windows/macOS (app nativa). En Linux `console=True` opcional.
- `codesign_identity`: configurar en CI para firma real. Sin firma → aviso en Release.
- `datas` incluye `gui/frontend/dist` (estáticos) y `dnd_sim` (motor).
- `cache/` vacía como plantilla; `data_dir()` crea la real en runtime.

---

## GitHub Releases — automatización (fase 1+)

**NO crear aún.** Cuando fase 1 estable:

1. Workflow `release.yml` en `.github/workflows/`:
   - Trigger: tag `v*`
   - Matrix: `windows-latest`, `macos-latest`, `ubuntu-latest`
   - Steps: checkout → setup python → `pip install -e .[gui]` → `npm ci && npm run build` (frontend) → PyInstaller → upload artifacts
   - Release: draft con assets `.exe`, `.dmg`/`.app`, `.AppImage`/`.tar.gz`
   - Body: changelog + **aviso**: "Ejecutables sin firmar pueden provocar avisos de antivirus (Windows SmartScreen) o Gatekeeper (macOS). Verificar checksums SHA256 publicados."

2. Checksums: `sha256sum` de cada asset en notas de release.

---

## Versionado y actualizaciones

- Versión única: `dnd-sim` (motor + GUI). `pyproject.toml` `version = "x.y.z"`.
- Backend expone `GET /api/version` → `{ "version": "x.y.z", "engine": "x.y.z" }`.
- Frontend muestra en "Acerca de" y en footer (opcional).
- **No auto-update** en fase 1. Usuario descarga nueva versión de Releases o `pip install -U`.

---

## Checklist de empaquetado (validar antes de release)

- [ ] `pip install -e .[gui]` → `dndsim-gui` arranca, abre navegador, simula OK.
- [ ] `data_dir()` resuelve correctamente en dev, pip, y empaquetado (test manual).
- [ ] `static_dir()` sirve frontend en dev, pip, y empaquetado.
- [ ] App arranca **sin red** (desconectar WiFi, probar).
- [ ] Caché en `data_dir()/cache/`, guardados en `data_dir()/saves/`.
- [ ] Versión visible en "Acerca de" y `GET /api/version`.
- [ ] Fuentes, iconos, ECharts cargados de local (Network tab: 0 requests externos).
- [ ] PyInstaller build genera ejecutable que arranca y simula (test manual en VM limpia).
- [ ] Aviso SmartScreen/Gatekeeper en notas de Release.
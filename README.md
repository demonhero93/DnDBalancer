# DnD Sim

Simulador de combate de **D&D 5e (SRD 2024)** por turnos. Enfrenta grupos de
personajes jugador (PJ) contra monstruos cargados desde
[dnd5eapi.co](https://www.dnd5eapi.co/) y ejecuta el mismo combate miles de
veces para medir victorias, daño, rondas y riesgo.

El motor resuelve iniciativa, economía de acciones, tiradas de ataque con
ventaja/desventaja, críticos, salvaciones, condiciones, áreas de efecto,
maestrías de arma, acciones legendarias y de guarida, resistencias y rasgos
de monstruo. Incluye clases jugables con subclases (bárbaro, guerrero, pícaro,
monje, clérigo, paladín, druida, explorador, bardo, hechicero, mago) y
políticas de decisión aleatorias reproducibles por semilla.

## Características

- Combate completo por rondas con log detallado del primer enfrentamiento.
- Simulación masiva (`n` combates) con informe de dificultad.
- Monstruos desde la API oficial, con caché en disco (`cache/`).
- **11 clases de PJ** con **60+ subclases** totales:
  - Bárbaro (12 subclases), Guerrero (8), Pícaro (9), Monje (10),
  - Clérigo (8), Paladín (8), Druida (8), Explorador (3),
  - Bardo (7), Hechicero, Mago (genérico).
- Acciones legendarias, resistencia legendaria y fase de guarida.
- Condiciones, escapes, enganche, áreas, hechizos y rasgos de monstruo.
- Resultados reproducibles: misma semilla, mismos resultados.
- Solo biblioteca estándar de Python; sin dependencias de ejecución.
- Salida coloreada en terminal (desactivable con `--no-color`).
- Reporte JSON opcional para gráficas/parseo (`--json-report`).
- Comandos de lista: `--list-classes`, `--list-subclasses <clase>`.

## Requisitos

- **Python 3.10 o superior** (probado con 3.12).
- Conexión a internet la primera vez que se carga un monstruo, un hechizo o
  una lista de clase no cacheada. Después se usa `cache/`.
- `pytest` solo si vas a ejecutar la suite de tests.
- No hay dependencias de ejecución: el simulador usa solo la biblioteca
  estándar.

## Instalación

```bash
git clone <url-del-repositorio>
cd DnDBalancer

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install pytest   # opcional, solo para tests
```

En Windows, si `python` del PATH abre la Microsoft Store, usa el intérprete
del entorno virtual directamente:

```bash
.venv/Scripts/python.exe main.py
```

## Uso

### CLI

```bash
python main.py [opciones]
```

Sin argumentos se simulan 1000 combates de 4 PJ aleatorios contra 1 troll + 3
goblins minion + 1 goblin boss.

| Flag | Alias | Default | Efecto |
|------|-------|---------|--------|
| `--monster` | `-m` | `troll:1 goblin-minion:3 goblin-boss:1` | Monstruo de la API. Formato `index` o `index:cantidad`. Repetible. |
| `--simulations` | `-n` | `1000` | Número de combates simulados. |
| `--seed` | — | `1` | Semilla del RNG (combate de ejemplo y simulación). |
| `--party` | — | `4` | Tamaño del grupo de PJ (1-10, usando selección aleatoria). |
| `--party-class` | — | — | Filtrar grupo por clase (barbarian, fighter, rogue, monk, cleric, paladin, druid, ranger, generic, sorcerer). Elige al azar entre base y subclases de esa clase. |
| `--party-subclass` | — | — | Subclase específica para el grupo (repetible). Ej: `--party-subclass ancestral_guardian --party-subclass berserker` |
| `--party-diverse` | `-d` | — | Grupo diverso: N personajes de clases **distintas** con subclase aleatoria cada uno. |
| `--list-classes` | — | — | Lista todas las clases y subclases disponibles y sale. |
| `--list-subclasses` | — | — | Lista las subclases de una clase específica y sale. |
| `--no-color` | — | — | Desactiva colores en la salida. |
| `--json-report` | — | — | Imprime reporte en JSON (para gráficas/parseo). |
| `--legendary-p` | — | `1.0` | Probabilidad de usar acción legendaria por disparo (0.0-1.0). |
| `--resistance-p` | — | `1.0` | Probabilidad de que Legendary Resistance convierta un fallo en éxito (0.0-1.0). |
| `--legendary-points` | — | `None` | Puntos legendarios por monstruo (sin bonus de guarida). |
| `--reckless-p` | — | `0.5` | Probabilidad de Ataque Temerario por turno en cada bárbaro. |
| `--charge-p` | — | `0.5` | Probabilidad de carga de Ferocious Charger (Cavalier). |
| `--utility-p` | — | `0.05` | Probabilidad de usar una acción utilitaria (Esquivar/Agarrar/Empujar) en vez de la prevista. |

**Modos de construcción del grupo de PJ (mutuamente excluyentes):**

1. **`--party N`** (default: 4) — Selección aleatoria sin repetir entre todas las plantillas base + subclases.
2. **`--party-class <clase> --party N`** — Elige al azar entre base y subclases de esa clase.
3. **`--party-subclass <key> ...`** — Subclases específicas (repetible). Ignora `--party`.
4. **`--party-diverse N`** — N personajes de clases **distintas**, subclase aleatoria cada uno.

**Clases disponibles para `--party-class`:**
`barbarian`, `fighter`, `rogue`, `monk`, `cleric`, `paladin`, `druid`, `ranger`, `generic` (wizard/bard/paladin genéricos), `sorcerer`.

Usa `--list-classes` para ver todas las subclases con sus claves.

### Ejemplos

Un owlbear contra el grupo por defecto (4 PJ aleatorios):

```bash
python main.py -m owlbear
```

Tres goblins contra cuatro PJ aleatorios, con 5000 simulaciones:

```bash
python main.py -m goblin:3 --party 4 -n 5000
```

Varios tipos de monstruo en el mismo encuentro:

```bash
python main.py -m adult-red-dragon -m kobold:6 -n 2000 --seed 42
```

Dragón legendario con acciones legendarias al 80 % y resistencia legendaria
al 50 %:

```bash
python main.py -m adult-red-dragon --legendary-p 0.8 --resistance-p 0.5
```

Grupo de 5 bárbaros (subclases aleatorias):

```bash
python main.py -m troll:2 --party-class barbarian --party 5
```

Grupo con subclases específicas (Guardian Ancestral + Berserker + Campeón):

```bash
python main.py -m adult-red-dragon --party-subclass ancestral_guardian --party-subclass berserker --party-subclass champion
```

Grupo diverso de 6 clases distintas:

```bash
python main.py -m adult-red-dragon --party-diverse 6
```

Bárbaro prudente: Ataque Temerario solo el 20 % de los turnos:

```bash
python main.py -m troll:2 --party 5 --reckless-p 0.2
```

Listar todas las clases y subclases:

```bash
python main.py --list-classes
```

Listar subclases de clérigo:

```bash
python main.py --list-subclasses cleric
```

Salida JSON para procesamiento externo:

```bash
python main.py -m troll:2 --json-report
```

La salida incluye el log del primer combate (coloreado), el ganador, y un
informe con:

- porcentaje de victorias por equipo y empates;
- rondas (media, mediana y máximo);
- PV medios restantes y daño infligido/recibido por combatiente;
- condiciones aplicadas, escapes y ataques a distancia;
- métricas de dificultad: probabilidad de que algún PJ caiga, percentiles de
  PV y distribución de rondas.

### Como biblioteca

La fachada pública está en `dnd_sim/__init__.py`.

```python
import random

from dnd_sim import (
    Abilities,
    Attack,
    AttackRange,
    PlayerCharacter,
    apply_class,
    load_monster,
    run_combat,
)
from dnd_sim.engine.stats import print_report, simulate

# PJ de nivel 5 con clase y subclase.
pj = PlayerCharacter(
    name="Guerrero",
    max_hp=50,
    ac=18,
    level=5,
    abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
    attacks=[Attack("Espada larga", "1d8", ability="str", range_type=AttackRange.MELEE)],
)
apply_class(pj, "fighter", "battle_master", level=5, skills=("athletics", "perception"))

# Monstruo desde la API (o desde cache/).
monstruo = load_monster("owlbear")

# Un combate con semilla fija y log.
resultado = run_combat([pj, monstruo], random.Random(1), verbose=True)
print("\n".join(resultado.log))
print(resultado.winner, resultado.rounds)

# 1000 combates y informe.
informe = simulate([pj, monstruo], n=1000, seed=1)
print_report(informe)
```

## Estructura del proyecto

```
dnd_sim/
  core/     primitivas puras: dados, habilidades, estado, apuntado
  model/    dominio: Combatant, Monster, PlayerCharacter, acciones
  rules/    reglas 5e: condiciones, daño, salvaciones, clases, hechizos
  engine/   motor de combate, tácticas e informes
  data/     carga y parseo de fichas de la API
main.py     CLI de ejemplo
cli.py      Parser de argumentos y utilidades de color
party_templates.py   Plantillas de PJ por clase/subclase
party_builders.py    Funciones de construcción de parties
tests/      suite de tests
cache/      respuestas de la API cacheadas (no versionado)
```

Capas: `core < model < rules < engine / data < fachada`. Una capa solo
importa de la suya o de una inferior. Detalle en `ARCHITECTURE.md`.

## Tests

```bash
python -m pytest
```

Verificación completa del proyecto (capas, tests y estado):

```bash
python tools/verificar.py              # 8 checks por defecto (~58s)
python tools/verificar.py --rapido     # omite suite pytest (~58s)
python tools/verificar.py --listar     # lista los 14 checks disponibles
python tools/verificar.py --solo dorado,capas,mapa  # solo checks nombrados
```

## GUI (interfaz gráfica) — extra opcional `[gui]`

La GUI es una aplicación web local servida por Python (FastAPI + React/TypeScript).
Requiere el extra `[gui]` con dependencias: FastAPI, uvicorn, etc.

### Instalación con GUI

```bash
pip install -e .[gui]
# O para desarrollo:
pip install -e .[gui]
cd gui/frontend && npm install
```

### Arranque

```bash
# Producción (sirve frontend compilado)
dndsim-gui

# Opciones
dndsim-gui --port 8765 --no-browser

# Desarrollo (frontend en Vite con hot-reload)
dndsim-gui --dev --reload
```

Por defecto abre `http://127.0.0.1:8765` en el navegador.

### Build del frontend (para producción)

```bash
cd gui/frontend
npm run build
# Genera gui/frontend/dist/ que el backend sirve como estáticos
```

### Tests de la GUI

```bash
# Backend
python -m pytest gui/backend/tests -v

# Frontend
cd gui/frontend
npm run test        # Vitest
npm run typecheck   # TypeScript
npm run lint        # ESLint
```

### Verificación completa (incluye GUI)

```bash
python tools/verificar.py              # 8 checks por defecto (~58s)
python tools/verificar.py --rapido     # omite suite pytest
python tools/verificar.py --listar     # lista los 14 checks disponibles
python tools/verificar.py --solo dorado,capas,mapa  # solo checks nombrados
```

### Estructura de la GUI

```
gui/
  backend/           # FastAPI app (dndsim_gui)
    main.py          # Entry point, create_app()
    paths.py         # data_dir(), static_dir() para empaquetado
    routes/          # Endpoints: /api/health, /api/version, /api/catalog/*
    tests/           # pytest tests
  frontend/          # React + TypeScript + Vite
    src/
      pages/         # EncounterPage, ResultsPage
      components/    # Header, PartyZone, EnemiesZone, SimulationZone
      context/       # ThemeContext (dark/light)
      styles/        # tokens.css, themes.css, globals.css
      i18n.ts        # i18next config (es/en)
    public/
      locales/       # es.json, en.json
    package.json
    vite.config.ts
```

### Decisiones de diseño clave

- **Stack**: FastAPI (backend) + React/TS/Vite (frontend), ECharts para gráficas.
- **Offline-first**: caché en `cache/`, asistente de descarga en primera ejecución.
- **i18n**: ES/EN con claves `pantalla.seccion.elemento`, sin textos hardcodeados.
- **Temas**: Taberna (oscuro) y Pergamino (claro) via CSS variables.
- **Sin CDN**: fuentes, iconos, ECharts empaquetados en local.
- **Empaquetado**: `pip install dnd-sim[gui]` ahora; ejecutables en Releases tras fase 1.
- **Verificación**: Playwright MCP / Chrome DevTools MCP obligatorio tras cambios visuales.
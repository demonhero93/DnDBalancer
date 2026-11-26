# DnD Sim

Simulador de combate de **D&D 5e (SRD 2024)** por turnos. Enfrenta grupos de
personajes jugador (PJ) contra monstruos cargados desde
[dnd5eapi.co](https://www.dnd5eapi.co/) y ejecuta el mismo combate miles de
veces para medir victorias, daño, rondas y riesgo.

El motor resuelve iniciativa, economía de acciones, tiradas de ataque con
ventaja/desventaja, críticos, salvaciones, condiciones, áreas de efecto,
maestrías de arma, acciones legendarias y de guarida, resistencias y rasgos
de monstruo. Incluye clases jugables con subclases (bárbaro y guerrero) y
políticas de decisión aleatorias reproducibles por semilla.

## Características

- Combate completo por rondas con log detallado del primer enfrentamiento.
- Simulación masiva (`n` combates) con informe de dificultad.
- Monstruos desde la API oficial, con caché en disco (`cache/`).
- Clases de PJ: **bárbaro** (10 subclases) y **guerrero** (8 subclases).
- Acciones legendarias, resistencia legendaria y fase de guarida.
- Condiciones, escapes, enganche, áreas, hechizos y rasgos de monstruo.
- Resultados reproducibles: misma semilla, mismos resultados.
- Solo biblioteca estándar de Python; sin dependencias de ejecución.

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

Sin argumentos se simulan 1000 combates de 2 PJ contra 2 trolls.

| Flag | Alias | Default | Efecto |
|------|-------|---------|--------|
| `--monster` | `-m` | `troll:2` | Monstruo de la API. Formato `index` o `index:cantidad`. Repetible. |
| `--simulations` | `-n` | `1000` | Número de combates simulados. |
| `--seed` | — | `1` | Semilla del RNG (combate de ejemplo y simulación). |
| `--party` | — | `2` | Tamaño del grupo de PJ (1-6). |
| `--legendary-p` | — | `1.0` | Probabilidad de usar acción legendaria por disparo. |
| `--resistance-p` | — | `1.0` | Probabilidad de que Legendary Resistance convierta un fallo en éxito. |
| `--legendary-points` | — | `None` | Puntos legendarios por monstruo (sin bonus de guarida). |
| `--reckless-p` | — | `0.5` | Probabilidad de Ataque Temerario por turno en cada bárbaro. |
| `--charge-p` | — | `0.5` | Probabilidad de carga de Ferocious Charger (Cavalier). |
| `--utility-p` | — | `0.05` | Probabilidad de usar una acción utilitaria en vez de la prevista. |

El grupo de PJ se construye con plantillas fijas en `main.py`, en este orden:
Guerrero (Battle Master), Pícaro, Monje, Clérigo, Bárbaro (Beast) y
Eldritch Knight. `--party N` toma las primeras `N`.

### Ejemplos

Un owlbear contra el grupo por defecto:

```bash
python main.py -m owlbear
```

Tres goblins contra cuatro PJ, con 5000 simulaciones:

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

Bárbaro prudente: Ataque Temerario solo el 20 % de los turnos:

```bash
python main.py -m troll:2 --party 5 --reckless-p 0.2
```

La salida incluye el log del primer combate, el ganador, y un informe con:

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
    Abilities, Attack, AttackRange, PlayerCharacter,
    apply_class, load_monster, run_combat,
)
from dnd_sim.engine.stats import print_report, simulate

# PJ de nivel 5 con clase y subclase.
pj = PlayerCharacter(
    name="Guerrero",
    max_hp=50,
    ac=18,
    level=5,
    abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
    attacks=[Attack("Espada larga", "1d8", ability="str",
                    range_type=AttackRange.MELEE)],
)
apply_class(pj, "fighter", "battle_master", level=5,
            skills=("athletics", "perception"))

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
python tools/verificar.py
```

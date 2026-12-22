# AGENTS.md — DnDBalancer / dnd_sim

Resumen de arranque del plan; detalle en `docs/PROMPT_OPTIMIZACION_OPENCODE.md`.
Overlay OpenCode previo: `.opencode/AGENTS-rldyour-overlay.md` (no es de este repo).

## Invariante del simulador

- Ataque Temerario es SIEMPRE una decisión aleatoria por turno
  (`RECKLESS_USE_PROBABILITY`, por defecto 0.5), nunca estrategia fija.

## §2 Invariantes del plan (no negociables)

1. Refactor puro: mismas salidas, **mismo orden de consumo de RNG**
   (semillas y referencias A/B), mismos nombres públicos, misma fachada.
2. No edites `tests/arquitectura/test_arquitectura.py` ni cambies reglas
   de capa en ARCHITECTURE.md. Si un cambio lo exige: **para**, anótalo en
   TODO.md y sigue con otro paso.
3. No se pierde ningún test: mismo recuento antes y después de cada paso.
4. Un paso = una idea = un commit, con todo en verde.
5. Si un paso falla dos veces, revierte, anota en TODO.md y sigue con otro.

## §3 Reglas del proyecto

Capas: `core < model < rules < engine / data < fachada (dnd_sim)`.

1. Una capa solo importa de la suya o de una inferior. `core`: cero
   imports internos. `model`: solo `core`. `rules`: `core`, `model` y sí
   mismo. `engine` y `data`: paralelas (no se importan entre sí), ven
   `core`/`model`/`rules`.
2. La fachada `dnd_sim/__init__.py` reexporta la API pública ordenada por
   capa. Dentro del paquete jamás `from dnd_sim import X`: se importa el
   módulo concreto (`from ..core.dice import roll_d20`).
3. Única excepción de capa: `model/combatant.py → rules.conditions`. La
   lista EXCEPCIONES no puede crecer ni tener entradas muertas.
4. Imports dentro de una función o de `if TYPE_CHECKING` no cuentan como
   capa (cortan ciclos; pueden apuntar hacia arriba).
5. Paquetes con fachada: `core/classes/` (barbarian, fighter, rogue, monk),
   `rules/traits/`, `rules/spells/`,
   `rules/classes/` (base, barbarian, fighter, rogue, monk) y `engine/combat/`
   (attack, encounter). El `__init__` reexporta la misma API; el grafo
   interno es acíclico.
6. Tests: un test que parchea un símbolo apunta al módulo que lo
   **define** (`import dnd_sim.engine.combat.attack as combat_mod`).
   **Al mover un símbolo, actualiza los `monkeypatch` que lo usan.**
   Nombres en español con la afirmación dentro. Fixtures JSON en
   `tests/fixtures/`. `pytest.ini`: `testpaths = tests`;
   `norecursedirs = .venv Main .git cache`.
7. Código: docstring de módulo en español (qué hace y cómo se usa);
   `from __future__ import annotations` en módulos con anotaciones;
   UTF-8; `.gitignore` con `cache/` y `__pycache__/`, nunca binarios.
8. Commits: uno = una idea; el mensaje describe el cambio real.

Ruta real del test de arquitectura: `tests/arquitectura/test_arquitectura.py` (no existe `tests/test_arquitectura.py`).

## §4 Disciplina de contexto (ahorro de tokens)

- **Localiza antes de leer:** `MAPA.md`, `rg -n`/`grep -rn` (primero `-l`).
- **Nunca abras entero** `graphify-out/GRAPH_REPORT.md`, `graph.json` ni
  `graph.html`.
- Antes de abrir un fichero: `wc -l`. Si pasa de 250 líneas:
  `grep -n "^def \|^class "` y lee solo el rango. No releas lo ya leído.
- Para saber quién usa un símbolo, `grep`; no abras a los usuarios.
- Edita con parches pequeños; no reescribas ficheros enteros.
- Verificacion: `python tools/verificar.py` (hasta 8 lineas, ~58s); durante un paso, solo los
  tests del área; la suite completa al cerrarlo.
  Flags: `--rapido` (omite suite), `--listar` (14 checks), `--solo NOMBRE[,NOMBRE...]`.
- ARCHITECTURE.md: lee solo la sección que tocas (`grep -n "^## "`).
- Tus mensajes, mínimos; el detalle va a PASOS-ANTERIORES.txt. Si el
  contexto pasa de ~60 %, cierra el paso, registra y para.

## §6 Reglas de habilidades (resumen; texto completo en el prompt)

Para añadir una subclase del Rogue, sigue docs/receta_subclase_rogue.md.
Para añadir una subclase del Clérigo (Dominio), sigue docs/receta_subclase_cleric.md.

Orden de fuentes: 1) **el repo** (lo implementado y congelado por tests
ES la especificación; en un refactor no se consulta ninguna regla del 5e);
2) §6 del prompt; 3) API dnd5eapi.co solo si sigue sin entender (primero
`cache/`, máx 2 consultas, resumen en `docs/reglas/<habilidad>.md`,
gana lo implementado; XGE/TCE no son SRD); 4) si no: interpretación más
simple + `DUDA DE REGLA:` en TODO.md. **Prohibido buscar reglas en la web
abierta.**

Convenciones: tablas de nivel en `core/classes/{barbarian,fighter,rogue}.py`;
rasgo `*Features` en
la subclase; decisiones con `pick`; guards **antes y sin RNG**;
`_RNG_CREACION` (semilla 0) o kwargs explícitos al crear PJ; hooks de
`HOOK_NAMES` o duck-typing (no añadas hooks si basta); una reacción por
ronda compartida; `reset()` = un combate = un día descansado; CD = 8 + PB
+ mod; PV temporales `max(actual, nuevo)`; crítico por rango ampliado
cuenta en todos los consumidores; datos sin efecto se documentan, se
congelan con test y se apuntan en TODO.md. Decisiones de diseño
documentadas (Ever-Ready Shot, Commander's Strike) **no son deuda**.

Simplificaciones fijas: sin movimiento/posiciones/distancias; sin
salvaciones de muerte ni Inspiración; hechizos de PJ sin rituales,
utilidad, buffs, reacciones, acción bonus, Pact Magic, preparar entre
combates, componentes ni recuperación en combate; legendarios siempre en
guarida. Ya congelado: Bárbaro (10 subclases), Guerrero (8), Pícaro
base (niveles 1-20) con Assassin, Inquisitive, Mastermind, Phantom,
Scout, Soulknife, Swashbuckler, Thief y **Arcane Trickster** (9 subclases);
Monje base (niveles 1-20) con **Ascendant Dragon** (1), **Astral Self** (1), **Drunken Master** (1), **Warrior of the Elements** (1), **Kensei** (1), **Long Death** (1), **Warrior of Mercy** (1), **Warrior of the Open Hand** (1), **Warrior of Shadow** (1) y **Way of the Sun Soul** (1) — **10 subclases**;
Clérigo base (niveles 1-20) con **Life Domain** (1), **Light Domain** (1), **Arcana Domain** (1), **Forge Domain** (1), **Grave Domain** (1), **Order Domain** (1), **Peace Domain** (1), **Trickery Domain** (1), **War Domain** (1) — **9 subclases**;
Bardo base (niveles 1-20) con **College of Lore** (1), **College of Valor** (1), **College of Creation** (1), **College of Dance** (1), **College of Eloquence** (1), **College of Glamour** (1), **College of Spirits** (1), **College of Swords** (1), **College of Whispers** (1) — **9 subclases**;
Ranger base (niveles 1-20) con **Beast Master** (1), **Hunter** (1) — **2 subclases**;
Paladín base (niveles 1-20) con **Oath of Devotion** (1), **Oath of the Ancients** (1), **Oath of Vengeance** (1), **Oath of the Crown** (1), **Oath of Glory** (1), **Oath of the Watchers** (1), **Oath of Conquest** (1), **Oath of Redemption** (1) — **8 subclases**;

legendarios/guaridas, inmunidades, resistencia a la magia, Ataque
Temerario (0.5), utilitarias (0.05).

## §7 Registro y pendientes

- `PASOS-ANTERIORES.txt`: solo al final; `tail -60`, nunca entero. Cada
  paso cierra con fecha+título, Qué, Ficheros, Antes→después,
  Verificación, Commit, Decisiones. `ESTADO ACTUAL` ≤25 líneas; lo
  antiguo se mueve a HISTÓRICO.
- `TODO.md` (orden fijo, sin borrar lo previo): `## SIGUIENTE` (≤5
  líneas), `## PLAN OPTIMIZACIÓN` ([ ]/[x]), `## DUDAS DE REGLA`,
  `## PENDIENTES CONOCIDOS`. Al cerrar: marca `[x]`, actualiza SIGUIENTE,
  mueve lo hecho a PASOS-ANTERIORES.txt.

## §8 Trabaja de forma económica en peticiones y tokens, porque el proveedor tiene límites de tasa (HTTP 429)
1. Antes de empezar, haz un plan corto y ejecútalo por pasos pequeños.
   Una tarea o un archivo a la vez, sin saltar entre muchos frentes.
2. No leas archivos completos si no hace falta. Usa búsquedas (grep/glob)
   y lee solo los rangos de líneas relevantes.
3. No lances subagentes ni tareas en paralelo. Haz las llamadas a
   herramientas de una en una.
4. **Agrupa lecturas relacionadas: pide varios ficheros en una sola ronda
   de herramientas y responde una sola vez con el análisis completo.**
5. Agrupa las ediciones: un solo cambio por archivo en lugar de muchos
   parches pequeños.
6. No vuelvas a leer ni a verificar lo que ya revisaste, salvo que haya
   cambiado.
7. Si recibes un error 429 o de límite de tasa, NO reintentes de inmediato
   ni en bucle. Detente, dime qué tarea estabas haciendo y qué falta, y
   espera a que te diga que continúe.
8. Mantén tus respuestas breves y evita repetir código que no cambió.
9. **Usa `grep -l` / `glob` antes de `read`** — localiza ficheros primero,
   luego lee solo los que importan.
10. **Limita salidas de herramientas:** `grep -c` en vez de `grep -n`,
    `pytest -q`, `tail -15` en logs. Parámetro `limit` en `grep`/`glob`.
11. **Comprime contexto proactivamente:** si la conversación pasa ~60 %,
    usa `compress` *antes* de seguir (no esperes al harness).
12. **Evita `read` de ficheros >250 líneas enteros:** `grep -n "^def \|^class "`
    + `read` con `offset`/`limit` al rango.
13. **Una herramienta por tipo por ronda:** si necesitas 3 `read`, 2 `grep`,
    1 `glob` → lánzalos todos juntos, no intercalados con respuestas.

# Reglas del proyecto (GUI)

## Alcance
- Solo se modifica `gui/` y `docs/`: ni `dnd_sim/` (ningún subdirectorio), ni `tests/`,
  `tools/`, `cli.py`, `main.py`, `party_*.py` ni `pyproject.toml`.
- Prohibido formatear, limpiar, mover, renombrar o borrar archivos fuera de `gui/` y
  `docs/` sin permiso explícito para esa tarea concreta. Un permiso de limpieza no es permanente.
- Prohibido `--no-verify`, push, rebase, amend y force.

## Evidencia
- Cada afirmación lleva salida literal de un comando. Sin evidencia = no hecho.
- Prohibido xfail y skip para que algo pase, bajar umbrales o tolerancias, debilitar
  aserciones de un test que falla o editar baselines.
- No declarar "cerrado" un hito con pendientes que afecten a su criterio de aceptación.
- Respetar las paradas: tras cada etapa, informe y esperar "Continúa con X".

## Decisiones del usuario (no decidir solo)
- Cambios que alteren resultados frente a la CLI (paralelización, semillas, RNG), y
  cualquier cambio de motor o fachada: proponer, no aplicar.

## Producto
- i18n: ningún texto literal en componentes, sin excepciones "preexistentes".
  Claves `pantalla.seccion.elemento`.
- Sin localStorage, sessionStorage ni IndexedDB para datos del encuentro (solo idioma y
  tema). Guardar = acción explícita del usuario.
- `/api/simulate` recibe la receta (`party_recipe`), nunca el grupo serializado. Semilla
  única; paridad exacta con la CLI por defecto.

## Antes de commitear (salida literal)
- `git diff --stat --cached` (solo gui/ y docs/), `pytest gui/backend/tests -q -rxX`
  (sin xfail ni xpassed), `pytest -q` en la raíz (4357), vitest, typecheck, lint, build y e2e.

## Verificacion al cerrar cada paso

```bash
python tools/verificar.py              # 8 checks por defecto (~58s)
python tools/verificar.py --rapido     # omite la suite pytest
python tools/verificar.py --listar     # lista los 14 checks disponibles
python tools/verificar.py --solo dorado,capas,mapa  # solo checks nombrados
```

`python tools/verificar.py --rapido` omite la suite completa. Al anadir tests,
usa `python tools/verificar.py --actualizar-baseline`. Tras cambios de estructura,
ejecuta tambien `graphify update .`.

Python del repo: `.venv/Scripts/python.exe` (el `python` del PATH es alias
de la Microsoft Store).

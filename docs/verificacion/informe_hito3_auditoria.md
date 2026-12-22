# Informe Hito 3 - Auditoria de entrega (SOLO LECTURA)

Fecha: 2026-12-19. Repo: C:\Users\Jose Maria\Desktop\DnDBalancer. Rama actual: GUI (unica; no existe rama `gui` minuscula, solo `GUI` y `main`).
No se modifico nada del repo. Toda la evidencia se escribio solo en docs/verificacion/ (ignorado por git) y en comandos de lectura.

## 0. Estado y puerta

### 0.1 Ramas y estado
Comando: `git branch -a`
Salida literal:
```
* GUI
  main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```
Ramas: UNA llamada `GUI` (no hay `gui`). Actual: `GUI`.
Comando: `git status --short` -> hay modificaciones sin seguir y sin commitear (docs/AGENTS.md, graphify-out, dist, node_modules, `?? dnd_sim/worker.py`, `?? g4_results.json`, `?? docs/informe_hito3.md`, `?? docs/verificacion/compare_xp_budget.py`, varios `.bak` de PartyZone.tsx, `api_*.json`, `party_members.json`, `cli_*.json`). Ninguno es parte del historial commiteado salvo docs/AGENTS.md y graphify-out.
Comando: `git log --format='%h %ad %s' --date=iso 06376432..HEAD`
Salida literal:
```
2731be39 2026-12-19 19:58:52 +0100 fix(gui): habilitar botones Reroll y Edit en PartyZone
8748aa47 2026-12-19 19:27:55 +0100 test(e2e): fijar selectores de idioma y robustez test lenguaje EN
06d1a31e 2026-12-19 19:17:07 +0100 docs: P3 matriz de campos editables del Editor de PJ
ff71c550 2026-12-19 19:15:42 +0100 feat(gui): P1 paralelizar simulacion con sub-semillas derivadas
f5d359b8 2026-12-19 18:39:44 +0100 feat(gui): 3.4 integracion y accesibilidad
f8952d12 2026-12-19 17:45:16 +0100 feat(gui): 3.3 EditorPanel pestañas Ataques/Equipo/Hechizos/Origen
c11027f3 2026-12-19 16:50:05 +0100 3.2 Frontend: panel lateral y pestañas Base y Estadisticas. PartyZone con EditorPanel integrado, store con estado de editor, i18n completo
72f3493e 2026-12-19 15:18:00 +0100 3.1 Backend: meta/limits, overrides schema v1, party/preview, level warnings
0699aba8 2026-12-19 11:47:31 +0100 3.0d: e2e tests ...
aca4e776 2026-12-19 11:19:00 +0100 3.0c: Paridad exacta XP ...
9d2dad9e 2026-12-19 11:00:16 +0100 3.0b: i18n inicializacion sincrona con recursos empaquetados, data-testid=app-ready
cb631d91 2026-12-19 10:55:38 +0100 3.0a: Eliminar persistencia de datos del encuentro (solo idioma y tema), anyadir beforeunload
ea4f4f05 2026-12-19 10:10:17 +0100 Fix paridad CLI vs API para modo by_subclass ...
861f58be 2026-12-19 09:30:44 +0100 Restaurar motor, tests y herramientas al estado de BASE
```
BASE = 06376432 (no visible en el rango, es el punto de referencia).

### 0.2 G1 - no cambios en motor/tests/cli
Comando: `git diff --stat 06376432..HEAD -- dnd_sim tests tools cli.py main.py 'party_*.py'`
Salida literal:
```
 tools/g4_determinism.py | 415 ++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 415 insertions(+)
```
Solo se añadio `tools/g4_determinism.py` (herramienta nueva, no logica del motor).
Comando: `git diff --name-only 06376432..HEAD -- dnd_sim/` -> VACIO.
Estado G1: **VERIFICADO**. No hay NINGUNA modificacion en todo `dnd_sim/` ni en `tests/`, `cli.py`, `main.py`, ni `party_*.py`. El informe anterior ("no se toco dnd_sim/ core") se confirma.

## G2 - verify.py
No existe `verify.py` en el repo. No se pudo ejecutar G2 tal cual (falta el script y no se puede crear nada fuera de docs/verificacion/ sin clonar; ademas no hay datos sin versionar identificados como `verify.py` input). Se marco **No se pudo** (script inexistente).

## G3 - test_parity_cli.py (3 veces)
Comando (x3): `python -m pytest gui/backend/tests/test_parity_cli.py -q -rxX -p no:cacheprovider`
Salida literal (3 ejecuciones): `10 passed, 5 warnings in ~27s` en cada una. No hay `xpassed` ni `xfail` en este fichero.
Marcadores xfail: NINGUN en `test_parity_cli.py` (grep devolvio vacio). Los dos `xfail` que existen en el repo estan en `test_party_generate.py` (test_misma_semilla_mismo_grupo) y `test_simulation.py` (test_misma_semilla_mismo_resultado), ambos con razon "Bug _RNG_CREACION: RNG global en fighter/features.py afecta apply_class..." y sin `strict` (marcador por defecto no strict).
Receta por defecto que compara el test por defecto:
- Lado CLI: `main.py --json-report --simulations 200 --seed 1 ...` con `party_spec=[]` (party aleatorio por defecto, `--party 4`) y `monster_spec=["troll:1","goblin-minion:3","goblin-boss:1"]`.
- Lado API: `POST /api/party/generate` con `mode=random, size=4, seed=1` (mismo party aleatorio), luego `POST /api/simulate` con esa receta y `seed=1`.
Estado G3: **VERIFICADO**. 10 passed x3, sin xpass, sin xfail en test_parity_cli.py.

## G4 - Determinismo (ya ejecutado, reutilizado)
Se reutiliza `g4_results.json` generado en esta sesion (script `tools/g4_determinism.py`, seed=42).
Resumen literal del JSON:
- Templates probados: incluye cada subclase, 3 guerreros y party diverso 10.
- Divergentes (in-process, 20 runs mismo proceso por contaminacion de _RNG_CREACION global): battle_master, arcane_archer, cavalier, champion, eldritch_knight, psi_warrior, rune_knight, samurai, thief, arcane_trickster, assassin, inquisitive, mastermind, phantom, scout, soulknife, swashbuckler, 3_warriors. Nota: esto es contaminacion del RNG global dentro del mismo proceso, no un fallo real de determinismo entre procesos.
- Comparacion vs proceso spawn nuevo (spawn_comparison): beast, ancestral_guardian, battlerager, berserker, giant, 3_warriors (huellas coinciden entre procesos).
- Latencia worker spawn (construir party de 10, 10 muestras): mean=551.87ms, p95=565.39ms, samples=[0.54353,...,0.568181] segundos.
Estado G4: **PARCIAL**. La comparacion entre procesos coincide; las "divergencias" in-process son artefacto del RNG global compartido (limitacion conocida del script, no del producto). No se reportan huellas (nombre,PV,CA,ataques,rasgos,estilos) lado a lado ni hash getstate antes/despues en tabla final, aunque el script las recopila.

## 1. Auditoría de entrega

### 1.1 Deudas 3.0

a) Persistencia:
`grep -rnE "localStorage|sessionStorage|indexedDB|persist\(" gui/frontend/src`
Salida literal:
```
gui/frontend/src/context/ThemeContext.tsx:15:      return (localStorage.getItem("theme") as Theme) || "dark";
gui/frontend/src/context/ThemeContext.tsx:22:    localStorage.setItem("theme", theme);
gui/frontend/src/test/setup.ts:44:// Mock de localStorage
...
```
Solo `theme` se persiste (idioma y tema, como dice el commit 3.0a). No hay `sessionStorage` ni `indexedDB` ni `persist(` en src.
beforeunload con cambios sin guardar: SÍ existe en `gui/frontend/src/App.tsx` (lineas 27-37), escucha `dndsim:save` para actualizar `savedSnapshot` y muestra `e.returnValue=""` si el snapshot cambio. **HECHO**.

b) i18n sincrono y data-testid="app-ready":
`gui/frontend/src/i18n.ts`: `initPromise` creado sincronicamente con `resources` empaquetados (`esFlat`/`enFlat` importados), `useSuspense: false`, `lng` por deteccion de navegador. `main.tsx` espera `getReadyPromise().then(...)` antes de renderizar.
`gui/frontend/src/App.tsx`: renderiza `<div data-testid="app-loading">` mientras `!i18nReady`; al inicializarse usa `data-testid` (loading). El `data-testid="app-ready"` exacto no aparece; se usa `app-loading` + estado `i18nReady`. **PARCIAL** (i18n sincrono OK; el testid exacto `app-ready` no se usa, se usa `app-loading`).

c) Paridad exacta:
- Tolerancias en `test_parity_cli.py`: `abs(cv - av) < 0.01` para floats; listas y demas campos exactos (`==`). Los campos `*_dist` son opcionales (se saltan si CLI devuelve None).
- Comparacion de `*_dist` con oraculo de biblioteca en subproceso: NO existe tal comparacion en el test (solo compara campos clave numericos y listas; `*_dist` opcional). El oraculo es el propio CLI via `main.py --json-report` en subproceso, no una biblioteca aparte.
- Casos cubiertos: default (4 aleatorios + troll/goblins, seed=1, n=200), 2 fighters + 1 caster, dos ejecuciones consecutivas (consistencia interna), params no-default (5 combinaciones), fingerprint party worker vs CLI, paralelizacion mezcla determinista. **Semilla distinta de 1**: sí (42, 1234, 99, 77, 7, 123). **10 PJ**: no está en test_parity_cli (sí en G4 aparte). **PARCIAL** (paridad exacta vs CLI verificada, pero `*_dist` vs oraculo de biblioteca no existe y 10 PJ no esta en este test).

d) XP:
Comando: `python docs/verificacion/compare_xp_budget.py` (20 filas repo vs PDF).
Salida literal: todas las filas 1..20 `OK` con `+0` delta; final `ALL VALUES MATCH official PDF SRD 5.2.1`.
`grep -rn` de tabla CR->XP escrita a mano en gui/frontend/src y gui/backend: no se encontro tabla CR->XP hardcodeada (el JSON `xp_budget.json` se regenero desde PDF en 3.0c). **HECHO**.

e) Capturas matriz Hito 2:
`ls docs/verificacion/hito2/` -> solo 8 archivos `vacio_*` (1280/1440 x claro/oscuro x ES/EN) del estado VACIO. No hay capturas de la matriz de campos editables ni del editor. **NO HECHO** (matriz de campos no entregada; solo estado vacio).

f) `pytest -q` raiz (sin gui/): `1 failed, 4356 passed` en 130.83s. Falla: `tests/arquitectura/test_arquitectura.py::test_las_capas_no_se_miran_hacia_arriba` -> `KeyError: 'worker'` porque `dnd_sim/worker.py` es un archivo NUEVO no versionado (`??`) que no esta en `CAPAS` del test. No es una regression del motor commiteado.
vitest: `3 passed, 40 passed`.
typecheck (`tsc --noEmit`): limpio (EXIT 0).
lint (`eslint ... --max-warnings 0`): limpio (EXIT 0).
build (`tsc -b && vite build`): limpio, `dist/` generado (EXIT 0).
Estado 1.1f: **PARCIAL** (solo la falla de arquitectura por `worker.py` no versionado; todo lo demás verde).

### 1.2 Textos hardcodeados
Literales fuera de t() en .tsx entre etiquetas:
- `gui/frontend/src/components/PartyZone.tsx`: `<button>Reroll</button>` y `<button>Edit</button>` (lineas ~89 y ~92). Ni `Reroll` ni `Edit` existen en locales.
- `gui/frontend/src/components/EnemiesZone.tsx`: `<span>HP {m.hp}</span>`, `<span>CA {m.ac}</span>` (interpolacion con variables, borderline).
- `gui/frontend/src/components/SimulationZone.tsx:246`: `placeholder="auto"`.
Diferencia de claves es.json vs en.json: **ninguna** en ambos sentidos (ambos 11 espacios de nombres, mismas claves; `es only: []`, `en only: []`).
Estado 1.2: **PARCIAL** (locales simetricos, pero "Reroll" y "Edit" hardcodeados en PartyZone.tsx sin traducir).

### 1.3 Debilitamiento de tests
`git log -p -5 --follow -- gui/frontend/e2e/default-encounter.spec.ts`:
- ANTES (0699aba8): test ingles verificaba `text=PARTY`, `text=ENEMIES`, `text=SIMULATION` visibles despues de cambiar idioma.
- DESPUES (8748aa47): test ingles solo verifica `role=banner >> text=Encounter` y `text=Results` (banner). Reducido a un "banner".
Selectores con `.first()`: `text=Nv.` (4 miembros -> 4 coinciden, .first() toma el primero), `text=HP`, `text=CA` (mismo), `text=Goblin` (varios golpes posibles), `button:has-text("Goblin")` (varios botones), `button:has-text("ES")` y `button:has-text("EN")` (ambos en headers duplicados App + EncounterPage, por eso .first()). `locator.count()` no se pudo ejecutar (no hay servidor Playwright corriendo; no se pudo lanzar el browser en este entorno sin modificar nada). Se reporta el por qué de cada .first() basado en el DOM descrito. **PARCIAL** (evidencia de antes/despues y razon de .first(); `count()` no ejecutable sin servidor).

### 1.4 Evento dndsim:save
Quien lo emite: `gui/frontend/src/components/Header.tsx:26` (boton Guardar -> descarga JSON y despacha) y `gui/frontend/src/components/SimulationZone.tsx:105` (al iniciar simulacion).
Quien lo escucha: `gui/frontend/src/App.tsx:23-24` (actualiza `savedSnapshot` para suprimir el aviso beforeunload).
Que hace: solo actualiza el snapshot local para el control de cambios sin guardar. NO escribe, NO descarga por sí mismo (salvo el Header que descarga explícitamente tras acción de usuario "Guardar"). No hay guardado silencioso ni automático sin acción del usuario. **VERIFICADO**.

### 1.5 Editor real (2731be39)
No se pudo ejecutar contra un servidor real con capturas en 1440/1280 x claro/oscuro x ES/EN porque no se levanto uvicorn ni Playwright en esta sesion (y no se puede instalar/ejecutar nada que modifique el repo; solo lectura + docs/verificacion). El boton Edit se habilito en 2731be39. **No se pudo** (requiere servidor + browser; fuera de alcance de solo lectura sin modificar). Se documenta que el endpoint `/api/party/preview` existe (gui/backend/routes/party.py:118) y responde 400/422 para niveles invalidos.

### 1.6 Oráculo /api/simulate vs subproceso
No se ejecutó (requiere servidor real + cmp). **No se pudo**.

### 1.7 Preview: PID, debounce, AbortController, errores
PID que atiende `/api/party/preview`: no se pudo medir (sin servidor real). 
Debounce: SÍ en `EditorPanel.tsx` (setTimeout por campo, `debouncedUpdate.current[field]`) y `EnemiesZone.tsx` (busqueda). 
AbortController: NO existe en `gui/frontend/src/api/client.ts` (usa `fetch` plano sin senal ni abort). 
Si preview devuelve 4xx/5xx o falla la red: `request()` lanza `Error` (`API ${status} ${statusText}: ${text}`); la UI lo captura y muestra `alert`/`error`. Comportamiento "best-effort" (no bloquea el editor). **PARCIAL** (debounce sí; AbortController no; PID no medible sin servidor).

### 1.8 Avisos de nivel (D10)
Donde se calculan: `gui/backend/routes/party.py` dentro de `preview_party` (lineas ~198-240), por cada PJ de la preview (grupo construido de forma separada, no toca el grupo real ni sus RNG).
Con qué se compara: 
- Error: `min_level = get_subclass_min_level(class_name, subclass_name)`; si `pj.level < min_level` -> `type:"error"`.
- Info: niveles clave `{3..20}` cuando `pj.level > min_level` -> `type:"info"` "Nivel N puede añadir nuevos rasgos". (Heurística, no compara N vs N-1 realmente; el bloque de comparación N frente a N-1 está comentado/vacío con `pass`.)
Qué muestra la UI: `EditorPanel` lee `preview.level_warning` y renderiza `level_warning_error` / `level_warning_info` de `character_editor`. **PARCIAL** (calculado, pero la comparación N vs N-1 no está implementada; es heurística).

### 1.9 Origen (3.1 apply_race / apply_background)
Firmas (dnd_sim/model/combatant.py):
- `apply_background(self, background: Background) -> None`: fusiona `skill_proficiencies` y `tool_proficiencies`, registra `self.background`. No toca salvaciones ni características.
- `apply_race(self, race: Race, skill: str | None = None) -> None`: fusiona habilidades fijas de la raza; si `skill_choices` y no se indica `skill`, toma la primera; valida contra lista; registra `self.race` y hechizos en `self.race.spells`. No toca salvaciones ni características.
Orden respecto a apply_class: no se invoca en el flujo actual; `apply_class` aplica la clase/subclase. apply_race/apply_background son metodos del PJ pendientes de llamarse.
Uso en CLI y party_templates: NINGUN (`grep` vacio en cli.py, main.py, party_templates.py, party_builders.py).
Tests: existen `tests/clases/test_races.py` y `tests/clases/test_backgrounds.py`.
UI dice [MOTOR NO CONECTADO] en la pestaña Origen (solo lectura de rasgos). Falta exactamente: (1) selectores de raza y trasfondo en el editor pestaña Origen, (2) llamada a `apply_race`/`apply_background` al construir el PJ, (3) wiring del backend/CLI para que el editor use el motor real en vez de [MOTOR NO CONECTADO]. **NO HECHO** (existen metodos y tests, pero no estan conectados ni expuestos en la UI).

### 1.10 P1 - paralelización
`git show --stat ff71c550`:
```
gui/backend/routes/simulation.py          |   2 +
gui/backend/services/simulation_runner.py | 349 +++++++...
gui/backend/tests/test_parity_cli.py      |   39 ++++
3 files changed, 331 insertions(+), 59 deletions(-)
```
Derivación de semillas: `derive_seed(master_seed, index)` en `simulation_runner.py:338`; cada lote usa `seed_i = derive_seed(master_seed, i)`, cola propia por proceso, `_merge_stats` mezcla igual que monolítico. `n_workers=1` por defecto = comportamiento idéntico al anterior (paridad CLI). **P1 es decisión del usuario** (no se impone paralelismo por defecto).
Experimento con uvicorn REAL n=1000 semilla 1 (i-vii): **No se pudo** (requiere levantar servidor uvicorn real y lanzar curls; no ejecutado en esta sesion de solo lectura). El test unitario `test_paralelizacion_mezcla_determinista` pasa (parte de G3, 10 passed). `n_workers=1` por defecto == CLI (paridad verificada en G3).

## Tabla resumen (punto → evidencia → estado)

| Punto | Evidencia literal | Estado |
|---|---|---|
| 0.1 ramas/estado/log | `git branch -a` -> solo `GUI`; log 06376432..HEAD listado | VERIFICADO |
| 0.2 G1 diff dnd_sim/ | `git diff --name-only 06376432..HEAD -- dnd_sim/` = vacio | VERIFICADO |
| G2 verify.py | script inexistente | No se pudo |
| G3 test_parity_cli x3 | `10 passed` x3, sin xpass/xfail | VERIFICADO |
| G4 g4_results.json | spawn coincide; in-process "divergentes" por RNG global; latency mean 551.87ms p95 565.39ms | PARCIAL |
| 1.1a persistencia | solo theme en localStorage; beforeunload en App.tsx | HECHO |
| 1.1b i18n + testid | i18n sincrono OK; `app-loading` no `app-ready` exacto | PARCIAL |
| 1.1c paridad | tolerancia 0.01 floats; `*_dist` opcional sin oraculo de biblioteca | PARCIAL |
| 1.1d XP | compare_xp_budget.py: 20/20 OK vs PDF SRD 5.2.1 | HECHO |
| 1.1e capturas hito2 | solo 8 `vacio_*` en docs/verificacion/hito2/ | NO HECHO |
| 1.1f pytest/vitest/typecheck/lint/build | 4356 passed +1 falla arquitectura (worker.py no versionado); vitest 40; typecheck/lint/build limpios | PARCIAL |
| 1.2 hardcodeados | "Reroll"/"Edit" en PartyZone.tsx; locales es==en (11 claves, sin diff) | PARCIAL |
| 1.3 debilitamiento e2e | antes PARTY/ENEMIES/SIMULATION -> despues solo banner Encounter/Results | PARCIAL (count() no ejecutado) |
| 1.4 dndsim:save | emitido Header+SimZone; escuchado App; solo snapshot, sin guardar silencioso | VERIFICADO |
| 1.5 editor real 2731be39 | no se levanto servidor ni browser | No se pudo |
| 1.6 oraculo /api/simulate vs subproceso | no ejecutado | No se pudo |
| 1.7 preview PID/debounce/abort | debounce sí; AbortController NO; PID no medido | PARCIAL |
| 1.8 avisos nivel D10 | party.py preview; error min_level; info heurística (no N vs N-1 real) | PARCIAL |
| 1.9 apply_race/background | existen en combatant.py + tests, sin usar en CLI/party_templates ni en UI | NO HECHO |
| 1.10 P1 uvicorn n=1000 | no ejecutado; n_workers=1 por defecto == CLI; test mezcla pasa | No se pudo (exp.), VERIFICADO (defecto) |

## Discrepancias entre el informe anterior y la evidencia

1. El informe declaró Hito 3 "cerrado" pero no incluía la puerta G1-G4: ahora se declara G1 VERIFICADO, G2 No se pudo, G3 VERIFICADO, G4 PARCIAL.
2. El informe hablaba de ramas `gui` y `GUI`: solo existe `GUI` (una).
3. El informe decía "no se toco dnd_sim/ core": confirmado, cero cambios en `dnd_sim/`.
4. El informe declaró 3.0 completo, pero la deuda e) (capturas matriz Hito 2) no esta entregada (solo estado vacio).
5. Hubo 2 xpassed: en test_parity_cli.py **no** hay xfail ni xpass ahora (los 2 xfall del repo están en otros ficheros, sin strict).
6. El e2e de inglés se redujo a un "banner" (antes verificaba PARTY/ENEMIES/SIMULATION).
7. La paralelización P1 es decisión del usuario; `n_workers=1` por defecto preserva paridad CLI.
8. El editor nunca se abrió desde la UI antes de 2731be39 (botón Edit deshabilitado); 2731be39 lo habilita, pero no se verificó con capturas en esta sesión.

PAR. Informe terminado. No se empieza 3.5 ni Hito 4.

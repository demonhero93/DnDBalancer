# Optimizar DnDBalancer: legibilidad, modularidad y menos tokens

## 0. Contexto

Trabajas en **DnDBalancer** (paquete `dnd_sim`): simulador Monte Carlo de combates de D&D 5e (reglas 2024) en Python. Enfrenta a un grupo de PJ contra monstruos, repite el combate cientos o miles de veces (semilla reproducible) y devuelve tasa de victoria por bando, rondas, PG restantes y usos de habilidades.

- **Sin IA:** toda decisión (acción, objetivo, arma, uso de rasgos) es aleatoria y uniforme, vía `pick` (`core/randomness.py`).
- **Datos:** monstruos y hechizos se cargan de dnd5eapi.co con caché en disco (`cache/`); solo los PJ se definen en código.
- **Fuera de alcance:** movimiento y posiciones, concentración completa con espacios, resto de clases.
- **Estado (medido 2026-11-17/18):** 93 módulos y 24 079 líneas en `dnd_sim/`; `tests/` con 60 ficheros, 27 711 líneas y 1726 tests en verde. Hechos: Bárbaro (10 subclases) y Guerrero (8 subclases).

## 1. Objetivo y criterios de éxito

Reorganizar **sin cambiar el comportamiento** para que el código se lea mejor, sea modular (crecer sin romperse) y cada sesión tuya gaste **muchos menos tokens** (leer menos, localizar más rápido, tests y docs más compactos).

Fija la línea base en el paso O0 y compara al final:

- Los 1726 tests siguen en verde y `pytest --collect-only -q` da el mismo recuento.
- La comparación dorada (§5) da salida idéntica con las mismas semillas.
- Menos líneas/tokens (≈ caracteres/4) en tests y docs que se leen a menudo.
- Objetivos orientativos: ningún fichero fuente > ~400 líneas ni función > ~80 salvo justificación anotada. Ajusta los umbrales con los datos de O0 y anota la decisión.
- Arranque de sesión ≤ ~3 000 tokens (AGENTS.md + `tail` de PASOS-ANTERIORES.txt + sección SIGUIENTE de TODO.md).

## 2. Invariantes (no negociables)

1. Refactor puro: mismas salidas, **mismo orden de consumo de RNG** (las semillas y las referencias A/B exactas de los tests dependen de ello), mismos nombres públicos, misma fachada.
2. No edites `tests/arquitectura/test_arquitectura.py` ni cambies una sola regla de capa en ARCHITECTURE.md. Si un cambio lo exige, **para**, anótalo en TODO.md y pasa al siguiente paso.
3. No se pierde ningún test: mismo recuento antes y después de cada paso.
4. Un paso = una idea = un commit, con todo en verde.
5. Si un paso falla dos veces, revierte, anota en TODO.md qué intentaste y sigue con otro.

## 3. Reglas del proyecto (compactas)

Capas: `core < model < rules < engine / data < fachada (dnd_sim)`.

1. Una capa solo importa de la suya o de una inferior. `core`: cero imports internos. `model`: solo `core`. `rules`: `core`, `model` y sí mismo. `engine` y `data`: paralelas (no se importan entre sí), ven `core`/`model`/`rules`.
2. La fachada `dnd_sim/__init__.py` reexporta la API pública ordenada por capa. Dentro del paquete jamás `from dnd_sim import X`: se importa el módulo concreto (`from ..core.dice import roll_d20`). Nadie importa la fachada por dentro.
3. Única excepción de capa: `model/combatant.py → rules.conditions`. La lista EXCEPCIONES no puede crecer ni tener entradas muertas.
4. Los imports dentro de una función o de `if TYPE_CHECKING` no cuentan como capa (cortan ciclos; pueden apuntar hacia arriba).
5. Paquetes con fachada: `rules/traits/`, `rules/spells/`, `rules/classes/` (base, barbarian, fighter) y `engine/combat/` (attack, encounter). El `__init__` reexporta la misma API, así que lo de fuera no cambia al partir un fichero. Grafo interno acíclico.
6. Tests: un test que parchea un símbolo apunta al módulo que lo **define** (`import dnd_sim.engine.combat.attack as combat_mod`). **Al mover un símbolo, actualiza los `monkeypatch` que lo usan.** Nombres en español con la afirmación dentro. Fixtures JSON en `tests/fixtures/`. `pytest.ini`: `testpaths = tests`; `norecursedirs = .venv Main .git cache`.
7. Código: docstring de módulo en español (qué hace y cómo se usa); `from __future__ import annotations` en módulos con anotaciones; UTF-8; `.gitignore` con `cache/` y `__pycache__/`, nunca binarios.
8. Commits: uno = una idea; el mensaje describe el cambio real, no la intención vaga.

Ruta del test de arquitectura: la documentación la cita como `tests/arquitectura/test_arquitectura.py` y también como `tests/test_arquitectura.py`. Comprueba la real con `ls tests/**/test_arquitectura.py`, úsala siempre y corrige la otra en los docs.

## 4. Disciplina de contexto (ahorro de tokens)

- **Localiza antes de leer:** `MAPA.md` (cuando exista), `graphify query "<símbolo>"`, `rg -n`/`grep -rn` (primero `-l`).
- **Nunca abras entero** `graphify-out/GRAPH_REPORT.md` (~44 KB), `graph.json` ni `graph.html`.
- Antes de abrir un fichero: `wc -l`. Si pasa de 250 líneas: `grep -n "^def \|^class "` y lee solo el rango (`sed -n 'a,bp'`). No releas lo ya leído en la sesión.
- Para saber quién usa un símbolo, `grep`; no abras a los usuarios.
- Edita con parches pequeños; no reescribas ficheros enteros.
- Salidas acotadas: `pytest -q -x 2>&1 | tail -15`. Durante el paso, solo los tests del área; la suite completa al cerrarlo.
- ARCHITECTURE.md: lee solo la sección que tocas (`grep -n "^## "`).
- Tus mensajes, mínimos. El detalle va a PASOS-ANTERIORES.txt, no al chat.
- Si el contexto pasa de ~60 %, cierra el paso en curso, registra y para.

## 5. Red de seguridad: comparación dorada (paso O0)

Los tests no garantizan por sí solos que el RNG se consuma igual. Crea `tools/dorado.py` con dos modos:

- `--guardar`: ejecuta 3 combates representativos con semilla fija y N moderado (p. ej. un Bárbaro contra un monstruo normal, el «Caballero» con hechizos, un legendario con guarida) y guarda las estadísticas completas en `tools/dorado.json`.
- `--comparar`: repite y compara. Imprime `OK` o la primera diferencia.

Usa `python main.py --help` (una vez, `| head -40`) para ver los flags. **Sin red:** usa monstruos que ya estén en `cache/` o en `tests/fixtures/`. Guarda la referencia **antes** de tocar código fuente.

## 6. Reglas de habilidades: no las busques, ya están aquí

### 6.1 Orden de fuentes (para en la primera que baste)

1. **El repo.** Tablas por nivel en `core/classes.py`; clase `*Features` y tests de la subclase; sección de la clase en ARCHITECTURE.md o `docs/`. Lo ya implementado y congelado por tests **es** la especificación. **En un refactor no se consulta ninguna regla del 5e.**
2. **Este §6.**
3. **API dnd5eapi.co**, solo si tras 1 y 2 sigues sin entender el texto de una regla:
   - Primero `cache/`; la red es el último recurso.
   - Máximo 2 consultas por habilidad. Resume 3-5 líneas en `docs/reglas/<habilidad>.md` para no repetir la búsqueda.
   - La API cubre monstruos, hechizos y contenido SRD y puede devolver texto 2014. Si difiere de lo implementado, **gana lo implementado**. Las subclases de XGE/TCE (Arcane Archer, Cavalier, Samurai, Rune Knight…) no son SRD: no las busques ahí.
4. Si sigue sin quedar claro: elige la interpretación más simple, anota `DUDA DE REGLA: <habilidad> — <qué no quedó claro> — <interpretación elegida>` en TODO.md y sigue. **Prohibido buscar reglas en la web abierta.**

### 6.2 Cómo se traduce una habilidad a código (convenciones vigentes)

- **Dónde va cada cosa:** tablas de nivel (usos, dados, CD, conocidos) en `core/classes.py`; rasgo `*Features` y acciones en la subclase; `apply_<subclase>` la registra en `CLASSES[...]`. Estructura común a todas las subclases: imítala.
- **Decisiones:** siempre `pick`, con opciones «no»/«sí» para usos opcionales. Los *guards* (nivel, recurso, reacción libre, objetivo válido) van **antes** y **sin RNG**: si no es elegible, no se consume RNG. Elecciones al crear el PJ: `_RNG_CREACION` (semilla 0) o kwargs explícitos validados.
- **Puntos de extensión:** los 28 hooks de `HOOK_NAMES` (`rules/traits`) o **duck-typing sin entrada en `HOOK_NAMES`** (`sustituir_ataque`, `resolver_maestria`, `umbral_critico`, `reducir_dano_recibido`, `reaccionar_al_fallo`, `bonus_iniciativa`, `modificar_salvacion`/`modificar_prueba`, `renunciar_ventaja`, `repetir_d20`, `redirigir_ataque`…). No añadas hooks si el duck-typing basta.
- **Recursos:** usos propios de la acción (`usage=None` si el rasgo gestiona su reserva), reserva de dados compartida (superioridad, psiónicos), **una reacción por ronda compartida** entre todos los rasgos reactivos, flags por turno limpiados en `on_turn_start`. `reset()` restaura todo: **un combate = un día descansado**.
- **Números fijos:** CD = 8 + PB + mod; ataque de conjuro = PB + mod (ataques de conjuro llevan `spell_attack=True`; `magical` no sirve para eso). PV temporales: política `max(actual, nuevo)`, no se acumulan. Resistencias temporales no se acumulan con la previa. Un crítico por rango ampliado cuenta como crítico en todos los consumidores; el 20 natural siempre impacta.
- **Datos sin efecto:** lo que el sim no modela se documenta, se congela con un test y se apunta en TODO.md (reabrir solo si el sim lo modela). ASI y Don Épico son datos de tabla. Las decisiones de diseño y sesgos documentados (Ever-Ready Shot, Commander's Strike) **no son deuda**.

### 6.3 Simplificaciones fijas del simulador

- Sin movimiento, posiciones ni distancias (alcances y áreas de 5/10/30 ft son datos).
- Sin salvaciones de muerte ni Inspiración Heroica.
- Hechizos de PJ: espacios y concentración con CON CD `max(10, daño//2)`. Fuera del modelo: rituales, utilidad, buffs sin efecto, reacciones de hechizo, acción bonus de hechizo, Pact Magic, preparar entre combates, componentes, recuperar espacios en combate. La Oleada de Acción no lanza conjuros.
- Legendarios: siempre en guarida (puntos = base + 4 de guarida). Fase de guarida en iniciativa 20 solo si existe `data/lairs/<index>.json`. Efectos regionales ignorados.

### 6.4 Ya implementado y congelado: no investigar

Bárbaro: Beast, Battlerager, Ancestral Guardian, Berserker, Giant, Storm Herald, Wild Heart, Wild Magic, World Tree, Zealot. Guerrero: Arcane Archer, Battle Master, Cavalier, Champion, Eldritch Knight (primer lanzador real), Psi Warrior, Rune Knight, Samurai. Además: legendarios y guaridas, inmunidades a condiciones, resistencia a la magia, Ataque Temerario (`RECKLESS_USE_PROBABILITY` 0.5), acciones utilitarias (Dodge/Agarrar/Empujar, `UTILITY_ACTION_PROBABILITY` 0.05).

## 7. Plan, registro y pendientes

**Si TODO.md no tiene la sección «PLAN OPTIMIZACIÓN», tu primera acción es crearla (pasos O0…O6 de §8, afinados con tus mediciones) antes de tocar código.**

### PASOS-ANTERIORES.txt (qué se hizo)

Solo se añade **al final**. Nunca lo leas entero: `tail -60`. Cada paso cerrado deja una entrada:

```
[AAAA-MM-DD] O3 — título corto
  Qué:          una o dos líneas
  Ficheros:     creados / movidos / borrados
  Antes → después: líneas X → Y · tests 1726 → 1726 · tokens aprox. docs
  Verificación: arquitectura ✔ · pytest ✔ · capas ✔ · dorado ✔ · graphify ✔
  Commit:       <hash> "mensaje"
  Decisiones:   lo que otro agente necesitaría saber
```

La cabecera «ESTADO ACTUAL» sí se reescribe, en ≤ 25 líneas. El detalle antiguo se **mueve** (no se borra) a una sección HISTÓRICO al final.

### TODO.md (qué queda)

Orden fijo, sin borrar lo que ya había:

```
## SIGUIENTE              (≤ 5 líneas: el próximo paso exacto)
## PLAN OPTIMIZACIÓN      (O0…O6 con [ ] / [x])
## DUDAS DE REGLA         (formato de §6.1.4)
## PENDIENTES CONOCIDOS   (lo previo: .graphify_labels.pending.json, TODOs de clases…)
```

Al cerrar un paso: márcalo `[x]`, actualiza SIGUIENTE y mueve lo hecho a PASOS-ANTERIORES.txt.

## 8. Plan sugerido (de menor a mayor riesgo)

Basado en el GRAPH_REPORT del 2026-11-18. El grafo es un mapa para priorizar, no un veredicto: **mide antes de actuar**.

**O0 · Medición y red de seguridad** (sin tocar código fuente)
- Línea base: `pytest -q | tail -3`, `pytest --collect-only -q | tail -1`, `pytest --durations=10`.
- Top 15 ficheros fuente y top 15 de tests por líneas; funciones más largas con un script `ast` (`tools/medir.py`, se conserva); tokens aprox. de AGENTS.md/ARCHITECTURE.md/TODO.md/PASOS-ANTERIORES.txt/GRAPH_REPORT.md.
- Crea la comparación dorada (§5). Escribe el plan en TODO.md.

**O1 · Arranque barato**
- `AGENTS.md` (≤ 120 líneas) con §2, §3, §4, §6 y §7 de este prompt, para no repetirlos cada sesión.
- `tools/mapa.py` → `MAPA.md`: una línea por módulo (ruta · líneas · primera frase del docstring · hasta 6 nombres públicos). Añádelo a la verificación y a la sección de verificación de ARCHITECTURE.md.
- Reordena TODO.md y PASOS-ANTERIORES.txt según §7.

**O2 · ARCHITECTURE.md ligero**
- Copia **literal** las secciones por clase/subclase y «Hechizos de PJ» a `docs/clases/<nombre>.md` y deja en ARCHITECTURE.md carpetas, reglas de dependencia, excepción, paquetes con fachada, guaridas y un índice de una línea por clase. Cero cambios de contenido en las reglas.
- Si algún test lee ARCHITECTURE.md (`grep -rn ARCHITECTURE tests tools`), no lo muevas y anótalo en TODO.md.

**O3 · Tests: helpers compartidos** (el mayor ahorro de líneas)
- El grafo lista `_abilities`, `_ctx`, `_pj`, `_barbaro`, `_RngSi`/`_RngNo`/`_RngExplota`/`_RngFalla`, `_load_fixture`, `_d20_fijo`, `_firmas`, `espia` repetidos en decenas de ficheros. Compruébalo con `grep -c "def _abilities"` y similares.
- Crea `tests/helpers/` (constructores de abilities/PJ/ctx/monstruo, RNG falsos, cargador de fixtures) y un `conftest.py` mínimo. Migra por lotes (una carpeta o ~5 ficheros por commit), borra las copias idénticas y deja con nombre propio las variantes que difieran.
- Cada lote: mismo recuento de tests y todo en verde. Parte un fichero de tests solo si supera ~600 líneas y mezcla temas.

**O4 · Fuente: helpers repetidos en clases**
- Indicios en el grafo: `_en_5_pies`, `_es_aliado`, `_orden_tamano` (también en `rules/utility.py`), `_armas_melee_*`/`_armas_propias`, `_aliados_elegibles`, `_rasgo`, `_contexto`. Verifica con `grep` que son equivalentes antes de unificar.
- Destino: un módulo común en `rules/classes/` (grafo `base ← common ← features ← subclasses`), respetando capas.

**O5 · Fuente: puntos calientes** (el más delicado; un fichero por paso)
- `engine/combat/attack.py`: `attack_roll` (234 aristas) y comunidad de baja cohesión. Primero descompón `attack_roll` en funciones privadas por paso (la documentación ya habla de «paso 2b», «paso 6»), sin cambiar el orden de RNG. **Prefiere funciones pequeñas dentro del mismo módulo antes que partir el módulo**: partirlo obliga a retocar los `monkeypatch` (§3.6).
- `data/` (parsers y constructores de acciones: `build_condition_action`, `build_save_action`, `parse_attach_effects`…): divide solo si el fichero supera el umbral medido en O0.
- Cualquier otro fichero o función que O0 muestre fuera de umbral.

**O6 · Cierre**
- `graphify update .`; actualiza la tabla de carpetas y los recuentos de ARCHITECTURE.md; añade a PASOS-ANTERIORES.txt la tabla antes/después (líneas, tokens aprox., nº de ficheros, tiempo de pytest); limpia TODO.md.

## 9. Verificación y commit al cerrar cada paso

```bash
pytest tests/arquitectura/test_arquitectura.py -q
pytest -q 2>&1 | tail -5
pytest --collect-only -q 2>&1 | tail -1     # mismo nº de tests
python tools/capas.py                        # sin violaciones nuevas
python tools/dorado.py --comparar            # OK
python tools/mapa.py                         # tras O1
graphify update .                            # si cambió la estructura de ficheros
```

Después: registra en PASOS-ANTERIORES.txt, actualiza TODO.md y haz el commit (regla 8).

## 10. Arranque

1. `tail -60 PASOS-ANTERIORES.txt` y `sed -n '1,40p' TODO.md`.
2. Sin «PLAN OPTIMIZACIÓN» → ejecuta O0. Con plan → primer paso sin marcar.
3. Continúa paso a paso mientras el contexto lo permita; al parar, deja SIGUIENTE claro.

---

**Prompt corto para sesiones posteriores** (una vez exista AGENTS.md):

> Continúa el plan de optimización de DnDBalancer. Lee `AGENTS.md`, `tail -60 PASOS-ANTERIORES.txt` y la sección SIGUIENTE de `TODO.md`; ejecuta el siguiente paso, verifica, registra y haz commit.

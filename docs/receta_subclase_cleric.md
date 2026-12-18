# Receta para añadir una subclase del Cleric (Dominio)

Documento operativo para agentes. Si choca con AGENTS.md o ARCHITECTURE.md, mandan estos. Cada prompt de subclase aporta solo: reglas, decisiones de traducción y pasos propios.

## 1. Entorno

- Python: `.venv/Scripts/python.exe` (el `python` del PATH es el alias roto de la Microsoft Store). Las herramientas de tools/ necesitan `PYTHONIOENCODING=utf-8`.
- Tests dirigidos: `.venv/Scripts/python.exe -m pytest tests/clases/cleric -k <tema> -q`
- Arquitectura: `.venv/Scripts/python.exe -m pytest tests/arquitectura/test_arquitectura.py`
- Capas: `PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/capas.py` (solo debe salir la excepción model.combatant -> rules.conditions)
- Suite completa: `.venv/Scripts/python.exe -m pytest`
- Verificación completa: `PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py` (~58s)
- Regeneración de índices: tools/mapa.py, tools/puntos.py, tools/estado.py (mismo prefijo) y `graphify update .`
- main.py puede tener cambios del mantenedor sin commitear: no lo toques ni lo incluyas. Commitea siempre con rutas explícitas, nunca `git add -A`.

## 2. Reglas de trabajo

1. Las reglas de la subclase vienen en el prompt y son la autoridad. No las busques en dnd5eapi.co, ni en la web, ni en docs/. Solo si, tras releer una regla, sigue sin entenderse: una consulta a la API por duda, anotada en PASOS-ANTERIORES.txt y en "DUDAS DE REGLA" de docs/clases/<subclase>.md.
2. Ahorro de contexto: lee primero esta receta, las entradas de la subclase anterior en PASOS-ANTERIORES.txt y su docs/clases/<subclase>.md (dicen dónde está cada pieza). Después el código, con MAPA.md, GRAPH_REPORT.md, grep y lectura por rangos. Los nombres que da el prompt son pistas: verifícalos con grep; si no existen, busca el equivalente, no inventes.
3. Plan primero: antes de escribir código, bloque "O<n>" en TODO.md con los pasos y su criterio de cierre, en el formato existente ([ ] -> [x]).
4. Registro continuo: al cerrar cada paso, una entrada en PASOS-ANTERIORES.txt con el formato de la última (Que / Ficheros / Antes->despues / Verificacion / Commit / Decisiones / Revertir) y fecha de `date +%F`, insertada antes de ESTADO ACTUAL con el ancla única "ESTADO ACTUAL\n   - Cifras vigentes". Lo diferido o descartado va a TODO.md con el motivo.
5. Atasco: si una mecánica no sale en 2 intentos sin tocar el motor de forma invasiva, no insistas: TODO.md con el motivo, regístralo y sigue.
6. Un commit por paso, con el cambio real en el mensaje ("O32h: Life Domain - Disciple of Life").
7. Límites: no edites tests/arquitectura/test_arquitectura.py; no implementes otras subclases; no cambies el comportamiento del Cleric base ni de las subclases ya hechas (solo enganches mínimos y retrocompatibles, justificados en Decisiones); no añadas dependencias; no commitees cache/ ni binarios; no regeneres baselines salvo la entrada nueva del dorado de la subclase. Si algo choca con AGENTS.md o ARCHITECTURE.md, para y pregunta.

## 3. Patrón de código

- `dnd_sim/rules/classes/cleric/subclasses/<nombre>.py`: `<Nombre>Features` + `apply_<nombre>`; SubclassDef registrada en el ClassDef de cleric; reexport en la fachada `dnd_sim/__init__.py` por capa.
- Funciones puras de tabla en `dnd_sim/core/classes/cleric.py` (core sin imports internos).
- Si la subclase modifica hechizos de dominio, Channel Divinity, Divine Strike o añade acciones, usa enganches por duck-typing en ClericFeatures (patrón: `marca_permite_...`, `modifica_...`). Nunca lógica de subclase dentro de ClericFeatures.
- Acciones de subclase: clase propia, añadida SOLO por `apply_<nombre>`, para que el Cleric base y las demás subclases mantengan idéntica su lista de acciones y su RNG.
- Estado por combate (marcas con duración): campos en `<Nombre>Features`, medidos con `ctx.round` (marca vale mientras `ctx.round <= marca_hasta`, con `marca_hasta = ronda + duración - 1`) y reiniciados en `reset()`.
- Docstring de módulo en español, `from __future__ import annotations`, nunca `from dnd_sim import X` dentro del paquete.

## 4. Convenciones del simulador

- Toda elección opcional es `pick` uniforme sobre opciones ELEGIBLES; con una sola opción no se consume RNG; nada nuevo altera el RNG de quien no tenga el rasgo.
- Dato sin efecto: no se ofrece como acción ni en ningún `pick`; test con nombre "..._son_dato_sin_efecto".
- Sin posiciones: las condiciones posicionales siguen la convención existente (`aliados_capaces`, `_condicion_posicional`); no inventes otra salvo que el prompt dicte la suya.
- Pruebas enfrentadas: reutiliza `skill_check`; el empate falla (compara contra el total del otro + 1).
- 1 minuto = 10 rondas.
- Concentración: las habilidades de concentración (como en algunos dominios) están fuera de alcance hasta que exista soporte de concentración en PJ.

## 5. Enganches disponibles en ClericFeatures

- `after_spell_cast(actor, spell, slot_level, ctx)`: hook ya en HOOK_NAMES. Se dispara tras lanzar hechizo con slot >= 1. Para Disciple of Life, Blessed Healer.
- `after_dealing_hit(target, attacker, rango, ctx, atk, damage)`: hook para Divine Strike. Para dominios que añaden efectos al impacto.
- `can_divine_strike(attacker, atk, ctx, rng)`: se puede sobrescribir o extender en la subclase.
- `apply_divine_strike(target, ctx, rng)`: se puede llamar y extender (ej. añadir efectos extra).
- `divine_spark_heal_amount(rng)`: cantidad base de curación/daño.
- `channel_divinity_max/current`: pool de usos. Subclases pueden añadir opciones en ChannelDivinityAction.

## 6. Pasos tipo

a) Esqueleto y datos sin efecto (spell list del dominio, features sin mecánica).
b..) Una mecánica por paso, de menor a mayor riesgo.
Último) Cierre: doc, AGENTS.md, ARCHITECTURE.md, mapa, puntos, estado, graphify, dorado.

## 7. Verificación escalonada

- A (el paso solo añade ficheros de la subclase y sus tests): tests dirigidos + test_arquitectura + tools/capas.py.
- B (toca código compartido: cleric/features.py, cleric/actions.py, core/classes/cleric.py, engine/combat/, rules/, model/; y siempre en el cierre): además suite completa, tools/verificar.py, comprobación del dorado y `graphify update .`.
- Dorado: `_escenarios_subclases` autogenera la entrada de cada subclase. Guárdala con `tools/dorado.py --guardar` y comprueba que el diff solo toca esa entrada. Escenario explícito extra `subclase_cleric_<nombre>_<nivel>` solo si la subclase tiene mecánica de combate desde el nivel 9, al nivel de su último rasgo con mecánica.

## 8. Cierre (checklist)

- docs/clases/<nombre>.md (reglas, traducción, decisiones, DUDAS DE REGLA, tests, escenario)
- AGENTS.md §6 (nº de subclases)
- ARCHITECTURE.md (listas y enlace, sin cambiar reglas)
- PASOS-ANTERIORES.txt (ESTADO ACTUAL)
- TODO.md (subclases pendientes y lo diferido)
- mapa, puntos, estado, graphify
- commit "O<n>f: cierre de <Dominio>"

## 9. Trampas de tests

- Los enemigos de test deben ser `Monster`: `PlayerCharacter.is_hostile_to` trata el mismo `combatant_type` como no hostil.
- `contexto(actor, combatants, seed=..., round_=...)` fija `ctx.round`; helpers `RngMax` y `RngExplota` en tests/helpers; fábricas de tests/helpers, sin redefinir locales.
- El helper `_dano` parchea `cleric_features.pick` para que Divine Strike/Channel Divinity no consuma RNG de otro; para forzar efectos, pasa el orden de `disponibles`.
- Tests en `tests/clases/cleric/test_<nombre>*.py`, partidos por tema; nombres en español con la afirmación dentro; fixtures JSON en `tests/fixtures/`.
- Dominios con hechizos de concentración: fuera de alcance mientras no exista soporte. Se deja como dato sin efecto congelado con test.
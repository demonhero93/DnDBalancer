# Arquitectura de `dnd_sim`

Documento para humanos **y** para IA: qué carpetas hay, qué reglas de
importación siguen y cómo comprobar que siguen cumpliéndose.

```
core  <  model  <  rules  <  engine / data  <  fachada (dnd_sim)
```

Una capa solo importa de la suya o de una inferior. De abajo arriba:
primitivas puras (`core`), el dominio (`model`), las reglas del 5e
(`rules`), la orquestación (`engine` y `data`, hermanas: ninguna depende
de la otra) y, al final, la fachada pública `dnd_sim/__init__.py`.

## Carpetas

| Carpeta | Contenido |
|---|---|
| `dnd_sim/core/` | Dados, habilidades, enums, estado de combate, log, aleatoriedad, apuntado, tablas de espacios de conjuro. **Cero imports internos.** |
| `dnd_sim/model/` | Dataclasses del dominio: `Combatant`, `Monster`, `PlayerCharacter`, ataques y acciones. |
| `dnd_sim/rules/` | Reglas 5e: condiciones, daño, salvaciones, pruebas, modificadores, legendario, uso, enganche, área, clases, maestrías, umbral crítico. |
| `dnd_sim/rules/traits/` | Los rasgos de monstruo (paquete, ver abajo). |
| `dnd_sim/rules/spells/` | Hechizos (paquete): casting, acciones, efectos, reacciones, preparación y lanzamiento de PJ. |
| `dnd_sim/engine/` | Tácticas (políticas de objetivo) e informes (`stats`). |
| `dnd_sim/engine/combat/` | El motor: tirada de ataque y bucle de rondas (paquete). |
| `dnd_sim/data/` | Carga de fichas de la API: parsers por tipo de dato y listas de hechizos de clase. |
| `dnd_sim/__init__.py` | Fachada: reexporta la API pública ordenada por capa. |

Las cifras vigentes de módulos, líneas y tests se calculan con
`python tools/estado.py`; no se mantienen copiadas en este documento.

## Reglas de dependencia

1. **`core` no importa nada de dentro de `dnd_sim`.** Es la base: si algo de
   `core` necesita `rules`, el sitio de ese algo no es `core`.
2. **`model` solo puede ver `core`.** Un combatiente no debe conocer las
   reglas; quien aplica reglas es `rules`/`engine`.
3. **`rules` puede ver `core` y `model`, y a sí mismo.** Las reglas se
   aplican *sobre* el dominio.
4. **`engine` y `data` pueden ver las tres capas de abajo.** `engine`
   orquesta la simulación; `data` construye combatientes desde JSON.
5. **La fachada lo reexporta todo y nadie la importa por dentro.** Dentro
   del paquete jamás se hace `from dnd_sim import X`; se importa el módulo
   concreto (`from ..core.dice import roll_d20`).

### Excepción única admitida

`model/combatant.py` → `rules.conditions` (capa 1 mirando a la 2). Es la
única violación consciente del paquete: `Combatant` necesita crear sus
condiciones y `conditions` necesita el tipo de combatiente. Prefiere
`Combatant` importar `rules.conditions` a esconderlo en un import diferido.

Está **congelada** en `tests/arquitectura/test_arquitectura.py`, que falla si aparece
una segunda violación o si esta desaparece (lista muerta).

## Paquetes con fachada

Los módulos grandes se partieron en paquetes cuyo `__init__` reexporta la
misma API, así que **las importaciones de fuera no cambiaron**:

| Paquete | Módulos | Contenido |
|---|---|---|
| `core/classes/` | `barbarian` · `fighter` · `rogue` · `monk` | Tablas de nivel, rasgos, habilidades y funciones puras de cada clase; `__init__` conserva la API con carga perezosa para no añadir imports internos de nivel superior en `core`. |
| `rules/traits/` | `base` · `offense` · `defense` · `survival` · `stealth` | `Trait`, `HOOK_NAMES` (28 hooks, incl. `on_any_turn_start`, `on_any_turn_end`, `after_failed_check` y `defensa_ante_ataque`), `hooks` y `TRAIT_CLASSES` en el `__init__`; los 12 rasgos agrupados por intención. |
| `rules/spells/` | `effects` · `reactions` · `actions` · `casting` | Efectos y concentración, represalias al recibir daño, las 5 acciones de hechizo y `Spell`/`Spellcasting`/`spell_action`. |
| `rules/classes/` | `base` · `barbarian/features` · `barbarian/subclasses/{ancestral_guardian,battlerager,beast,berserker,giant,storm_herald,wild_heart,wild_magic,world_tree,zealot}` · `fighter/features` · `fighter/subclasses/{arcane_archer,battle_master,cavalier,champion,eldritch_knight,psi_warrior,rune_knight,samurai}` · `rogue/{features,actions}` · `rogue/subclasses/{assassin,inquisitive,mastermind,phantom,scout,soulknife,swashbuckler,thief}` · `monk/{features,actions}` · `monk/subclasses/{ascendant_dragon,astral_self}` · `cleric/features` · `cleric/actions` · `cleric/subclasses/{life,light,arcana,forge,grave,order,peace,trickery,twilight,war}` | Registro genérico de clases y subclases (`CLASSES`, `apply_class`) y las clases bárbaro, guerrero, pícaro, monje y clérigo con sus subclases (Path of the…, Arcane Archer, Battle Master, Cavalier, Champion, Eldritch Knight, Psi Warrior, Rune Knight, Samurai, Assassin, Inquisitive, Mastermind, Phantom, Scout, Soulknife, Swashbuckler, Thief, Ascendant Dragon, Astral Self, **Life Domain**, **Light Domain**, **Arcana Domain**, **Forge Domain**, **Grave Domain**, **Order Domain**, **Peace Domain**, **Trickery Domain**, **Twilight Domain**, **War Domain**). |
| `engine/combat/` | `attack` · `attack_bonuses` · `attack_defense` · `attack_damage` · `attack_effects` · `encounter` | `attack` orquesta la tirada completa (modificadores, ventajas, críticos por umbral `evaluar_d20`, sustitución `sustituir_ataque` en el paso 2b, represalias); los hermanos agrupan bonificadores y daño base, reacciones del bando defensor, daño/etiqueta del log y riders/disparadores del impacto. `daño_base_arma` sigue disponible desde `attack`. Más iniciativa, política de objetivo, bucle de rondas (`_turno(actor)` reutilizable: la pasada completa de un actor, sin cambio de RNG; al final procesa la cola de turnos extra antes de la guarida) y `CombatResult`. |

Dentro de cada paquete el grafo es acíclico:

* `core/classes`: `__init__` carga bajo demanda `barbarian`, `fighter` o
  `rogue`; no hay imports internos entre las tablas de clase.
* `traits`: `base` ← {`offense`, `defense`, `survival`, `stealth`}
* `spells`: `effects` ← `actions` ← `casting`, `reactions` ← `actions`
* `combat`: `attack` importa `attack_bonuses`, `attack_defense`,
  `attack_damage` y `attack_effects`; `attack_damage` importa a su vez
  `attack_bonuses` y `attack_effects`. Ningún hermano importa `attack` en
  el nivel superior: los nombres que los tests parchean en `attack`
  (`roll_dice`, `inflict_damage`, `apply_damage_modifiers`,
  `_reducir_dano_recibido`, `_mode_tag`) se leen con import diferido
  dentro de la función, y `attack_roll` para Rapid Strike también.
* `classes`: `base` ← `barbarian.features` ← `barbarian.subclasses` y
  `base` ← `fighter.features` ← `fighter.subclasses`;
  el `__init__` de cada clase reexporta `features` y declara la clase
  en el registro.

El personaje se define en código con sus características finales: ASI
(4/6/8/12/14/16) y Don Épico (19) del Guerrero solo son datos de tabla
en `FighterFeatures` (`asi_levels`, `epic_boon_level`), sin efecto
mecánico.

Los tests que parchean un símbolo apuntan al módulo que lo **define**
(`import dnd_sim.engine.combat.attack as combat_mod`), porque el
`monkeypatch` sustituye un nombre del espacio de nombres de ese módulo.

## Guaridas: política fija

Se asume **siempre** que la criatura legendaria está en su guarida; no
hay interruptor de encuentro.

- **Puntos legendarios**: `points_max = base + LEGENDARY_LAIR_BONUS`
  (MM 2024: 3, o 4 en guarida → siempre 4) para todo monstruo legendario.
  `DEFAULT_LEGENDARY_POINTS` es la base; `LEGENDARY_POINTS_OVERRIDES`
  guarda excepciones de base por índice; el CLI `--legendary-points N`
  fija el valor final sin sumar el bonus.
- **Fase de guarida** (`rules/legendary.py: lair_phase`): corre en la
  iniciativa 20 (empates perdidos) en cada ronda, cortado en
  `engine/combat/encounter.py`. Una acción por dueño y ronda, sin repetir
  la de la ronda anterior, `pick` entre elegibles (sin RNG con una sola
  opción), sin gastar recursos de turno ni puntos legendarios.
- **Sin fichero** `data/lairs/<index>.json` no hay fase, ni aviso, ni RNG.
  Los datos reales los aporta el maintainer; `data/lairs/` está vacío.
- **Efectos regionales**: ignorados por diseño.

## Imports diferidos

Los imports dentro de una función o de `if TYPE_CHECKING` no son
dependencias: existen para cortar ciclos de importación que ninguna capa
puede romper por sí sola. Por eso sí pueden apuntar hacia arriba
(`rules.traits.defense` importa `engine.combat` dentro de una función).

`python tools/capas.py` imprime las dos listas por separado y las
violaciones de capa. El criterio (solo nivel de módulo) está congelado en
`tests/arquitectura/test_arquitectura.py`.

## Clases, subclases y hechizos: detalle

Detalle literal movido a `docs/clases/` (contenido sin cambios; la
verificación de capas no lee este fichero, solo lo citan docstrings):

- [Arcane Archer (XGE)](docs/clases/arcane_archer.md)
- [Battle Master (PHB 2024)](docs/clases/battle_master.md)
- [Cavalier (XGE)](docs/clases/cavalier.md)
- [Champion (PHB 2024)](docs/clases/champion.md)
- [Psi Warrior (PHB 2024)](docs/clases/psi_warrior.md)
- [Rune Knight (TCE)](docs/clases/rune_knight.md)
- [Samurai (XGE)](docs/clases/samurai.md)
- [Eldritch Knight (PHB 2024)](docs/clases/eldritch_knight.md)
- [Rogue / Pícaro (PHB 2024)](docs/clases/rogue.md)
- [Assassin / Asesino (Pícaro, PHB 2024)](docs/clases/assassin.md)
- [Inquisitive (Pícaro, XGE)](docs/clases/inquisitive.md)
- [Mastermind (Pícaro, XGE)](docs/clases/mastermind.md)
- [Phantom (Pícaro, TCE)](docs/clases/phantom.md)
- [Scout (Pícaro, XGE)](docs/clases/scout.md)
- [Soulknife (Pícaro, PHB 2024)](docs/clases/soulknife.md)
- [Swashbuckler (Pícaro, XGE)](docs/clases/swashbuckler.md)
- [Thief (Pícaro, PHB 2024)](docs/clases/thief.md)
- [Ascendant Dragon (Monje, Fizban's)](docs/clases/ascendant_dragon.md)
- [Astral Self (Monje, Tasha's)](docs/clases/astral_self.md)
- [Hechizos de PJ (PHB 2024)](docs/clases/hechizos_pj.md)
- [Life Domain / Dominio de la Vida (Clérigo, PHB 2024)](docs/clases/life_domain.md)
- [Light Domain / Dominio de la Luz (Clérigo, PHB 2024)](docs/clases/light_domain.md)
- [Arcana Domain / Dominio Arcano (Clérigo, SCAG 2014)](docs/clases/arcana_domain.md)
- [Forge Domain / Dominio de la Forja (Clérigo, XGE 2014)](docs/clases/forge_domain.md)
- [Grave Domain / Dominio de la Tumba (Clérigo, XGE 2014 / TCE 2021)](docs/clases/grave_domain.md)
- [Order Domain / Dominio del Orden (Clérigo, TCoE 2014)](docs/clases/order_domain.md)
- [Ranger / Explorador (PHB 2024)](docs/clases/ranger.md)
- [Beast Master / Maestro de Bestias (Ranger, PHB 2024)](docs/clases/ranger/beast_master.md)
- [Hunter / Cazador (Ranger, PHB 2024)](docs/clases/ranger/hunter.md)

## Cómo comprobar que todo sigue en orden

```bash
python tools/verificar.py              # 8 checks por defecto (~58s)
python tools/verificar.py --rapido     # omite la suite pytest
python tools/verificar.py --listar     # lista los 14 checks disponibles
python tools/verificar.py --solo dorado,capas,mapa  # solo checks nombrados
```

`MAPA.md` (raíz) es el índice de una línea por módulo de `dnd_sim`:
ruta · líneas · primera frase del docstring · hasta 6 nombres públicos.
Usalo para localizar antes de leer. `python tools/mapa.py` regenera el
indice y el verificador lo comprueba.

Al añadir un módulo nuevo basta con meterlo en su carpeta: si intenta
importar de una capa superior, `test_las_capas_no_se_miran_hacia_arriba`
lo dice con el par exacto `origen -> destino`.

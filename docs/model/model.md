# Documentación de `dnd_sim/model`

Capa **model** del simulador (ver `ARCHITECTURE.md`): **core < model < rules < engine/data < facade**.

La capa `model` es el estado sobre el que operan las reglas. Contiene las dataclasses del dominio: combatientes (PJ y monstruos), acciones de combate y la definición de un ataque. Importa a `core` sin más y, de forma admitida y documentada, a `rules` (porta el estado vivo de las condiciones).

> **Regla de diseño**: `model` importa de `core` y de `rules` (solo para condiciones y hooks de rasgos). `core` no importa de `model`. `rules` e `engine` consumen el estado de `model`.

## Estructura de archivos

```
dnd_sim/model/
├── __init__.py    # Docstring de la capa
├── actions.py     # Economía de acciones y contexto de combate
├── attack.py      # Definición de un ataque (Attack, ExtraDamage)
└── combatant.py   # Personajes (PJ) y monstruos (NPC): Combatant, PlayerCharacter, Monster
```

## Mapa de responsabilidades

| Archivo | Qué define | Objetos clave |
|---------|-----------|---------------|
| `actions.py` | Economía de acciones, contexto de combate, acciones de turno | `ActionType`, `CombatAction`, `AttackEntry`, `TurnResources`, `CombatContext`, `AttackAction`, `MultiattackAction`, `WeaponAttackAction`, `SaveAction` |
| `attack.py` | Definición de un ataque de arma/hechizo | `ExtraDamage`, `Attack` |
| `combatant.py` | Combatientes, PJ y monstruos | `CombatantType`, `Combatant`, `PlayerCharacter`, `Monster` |

## `attack.py` — Definición de un ataque

### `ExtraDamage`

Daño adicional de un arma en cada impacto (sin salvación). Ejemplos reales: el Warhammer del azer inflige 1d8+3 contundente **más** 1d6 de fuego, y el mordisco de un dragón añade daño de ácido/fuego sobre el perforante. Son entradas adicionales («plus ... damage»), no alternativas: se acumulan al daño principal.

- `damage: str` — solo dados ("1d6", "2d6"...).
- `damage_type: DamageType` — tipo propio por entrada (default FIRE).

Cada entrada lleva su propio tipo de daño, de modo que la resistencia, vulnerabilidad o inmunidad del objetivo se resuelve por separado para cada una. No lleva bonificador de característica ni salvación.

### `Attack`

Definición de un ataque de arma o hechizo:

- `name: str` — nombre del ataque.
- `damage: str` — dados de daño ("1d8", "2d6+2"...).
- `ability: str = "str"` — característica usada (str/dex/...).
- `proficient: bool = True` — suma bonificador de competencia.
- `attack_bonus: int | None = None` — fija el ataque (útil en fichas de monstruo).
- `damage_bonus: int | None = None` — fija el bonus al daño; si None usa el mod de característica.
- `damage_type: DamageType = DamageType.SLASHING` — tipo de daño.
- `only_in_multiattack: bool = False` — si True, no se ofrece como acción suelta.
- `save_riders: list` — daño con salvación adicional (condiciones).
- `usage: Any = None` — uso limitado opcional del ataque.
- `range_type: AttackRange = AttackRange.MELEE` — alcance (cuerpo a cuerpo / a distancia / ambos).
- `condition_riders: list` — condiciones que aplica si el ataque impacta.
- `on_hit_effects: list` — efectos que ocurren si el ataque impacta (p. ej. enganche del cloaker). Firma: `execute(attacker, target, ctx, modifiers)`.
- `enlarged_damage: str | None = None` — dados agrandados (Enlarge del duergar).
- `extra_damage: list` — daño adicional por impacto, cada entrada con su propio tipo (`ExtraDamage`).
- `magical: bool = False` — el efecto ES mágico (hechizos, armas mágicas, armas naturales con Bestial Soul). Las `nonmagical_resistances` / `nonmagical_immunities` solo aplican si el daño NO es mágico.
- `properties: set[str]` — propiedades del arma ("heavy", "versatile"...).
- `mastery: str = ""` — maestría del arma ("topple", "push"...).
- `spell_attack: bool = False` — es una tirada de ataque de hechizo (el umbral crítico de Champion no le afecta).

## `actions.py` — Economía de acciones y contexto de combate

### `ActionType` (Enum)

`ACTION`, `BONUS_ACTION`, `REACTION`, `MOVEMENT`.

### `CombatAction`

Acción genérica de combate:

- `name: str = ""`
- `action_type: ActionType = ActionType.ACTION`
- `usage: ActionUsage | None = None` — uso limitado opcional; el estado de uso vive en la acción, nunca en el combatiente.
- `can_use(*args, **kwargs) -> bool` — acepta (resources), (context) o ambos. Comprueba uso limitado, actor vivo y recursos de turno (`TurnResources.can_use`).
- `execute(context) -> None` — lanza `NotImplementedError`.

### `AttackEntry`

Entrada de multiataje: `attack_name: str`, `count: int = 1`, `is_action: bool = False` (True si es una acción del monstruo, p. ej. Aliento de fuego de la quimera).

### `TurnResources` (@dataclass)

Recursos de un turno:

- `action_used`, `bonus_action_used`, `reaction_used`, `movement_used: bool = False`.
- `bonus_action_spell_cast: bool = False`, `action_noncantrip_spell_cast: bool = False` — regla 5e: si se lanzó hechizo de acción adicional, solo se permiten trucos de acción (y viceversa).
- `can_use(action_type) -> bool` — devuelve si el recurso de ese tipo está libre.
- `use(action_type)` / `spend(action_type)` — marca el recurso como usado.

### `CombatContext` (@dataclass)

Contexto compartido de un turno/combate:

- `rng: random.Random`, `actor: Combatant`, `combatants: list`, `round: int`.
- `log: list[str] | None = None`, `verbose: bool = False`.
- `resources: TurnResources | None = None`.
- `available_actions`, `action_uses`, `area_targets_hit`, `conditions_applied`, `escape_attempts`, `escape_successes`, `attacks_at_range`, `legendary_stats` — estadísticas del combate en curso (compartidas por todos los contextos).
- `skip_turn: bool = False` — motor marca aquí los turnos perdidos por incapacitación.
- `turn_taken: list` — combatientes que ya empezaron su primer turno (Assassinate).
- `is_reaction: bool = False` — True solo en ataques de reacción.
- `in_flurry: bool = False` — True mientras se resuelven golpes de Flurry of Blows.
- `enemies` (property) — `valid_targets(self.actor, ctx=self)`.
- `living_enemies()` — alias de la fuente única `valid_targets`.

### `actor_is_alive(context) -> bool`

¿Sigue vivo el actor? Una habilidad no se lanza con PV <= 0. Todas las `execute()` lo comprueban antes de gastar dados.

### `_en_accion_de_ataque(context, action_type)` (contextmanager)

Marca `context.in_attack_action` mientras se ejecuta un ataque (solo si es acción de Atacar, no bonus/reacción). Los rasgos que se activan «al atacar con la acción de Atacar» (las Garras del Path of the Beast) lo comprueban. Restaura el valor anterior (acciones anidadas no dejan la marca). También pone `context.attacked_this_turn = True` (Sudden Strike, Scout 17).

### `_sustituir_ataque_por_hechizo(actor, restantes, ctx)`

Punto de consulta perezoso: ¿este ataque se sustituye por un hechizo? Duck-typing: si ningún rasgo del actor define `sustituir_ataque_por_hechizo(restantes, ctx)`, devuelve `None` sin consumir RNG. El primer rasgo que responda gana. Devuelve `(accion, coste)`: `accion.execute(ctx)` sustituye al ataque y `coste` (1 = War Magic / 2 = Improved War Magic) indica cuántos ataques consume.

### `AttackAction(CombatAction)`

Ejecuta un ataque suelto: elige un objetivo aleatorio entre los hostiles vivos (`pick`), resuelve con `attack_roll`. Puede ser sustituida por una utilitaria (Agarrar/Empujar) vía `ataque_utilitario`.

### `MultiattackAction(CombatAction)`

Acción de multiataque: elige una alternativa y ejecuta sus entradas. Una alternativa es una lista de entradas (ataques sueltos y/o acciones como un aliento). Las alternativas que incluyen una acción con uso limitado agotado no son viables.

- `options`, `action_type`, `name`, `combatant`, `usage`, `action_entries` (dict nombre → acción del monstruo).
- `_accion_por_nombre(actor, name)` — busca una acción del multiataque por nombre (primero `action_entries`, luego acciones del combatiente excluyendo el propio multiataque y ataques sueltos).
- `_entrada_viable(entry, actor)` — ¿se puede usar esta entrada ahora? (uso limitado disponible).
- `execute(context)` — elige alternativa viable (`pick`), permite a los rasgos modificarla (`modify_multiattack_options`), ejecuta cada entrada (ataque suelto con `attack_roll` o acción del monstruo con `accion.execute`). Gasta usos limitados. Corta si el actor muere o no quedan enemigos.

### `WeaponAttackAction(CombatAction)`

Acción de ataque con armas (ataque suelto con Extra Attack):

- `name="Atacar"`, `action_type=ACTION`.
- Elige un arma de `actor.weapons` + `actor.dynamic_weapons` (ficha + armas naturales del Path of the Beast, sin mutar la ficha).
- `total = 1 + extra_attacks` ataques.
- Sustitución por hechizo (War Magic / Improved War Magic) antes de elegir el arma.
- Utilitaria (Agarrar/Empujar) puede sustituir cada ataque.

Alias: `WeaponAction = WeaponAttackAction`, `Multiattack = MultiattackAction`.

### `SaveAction(CombatAction)`

Acción de salvación (daño con salvación, objetivo único o área):

- `effect: Any = None` (SaveDamage), `name: str = "Salvación"`.
- Elige un objetivo vivo aleatorio entre los hostiles, construye `SaveDamage` si no lo es, y llama `resolve_save_damage(actor, target, effect, context)`.

## `combatant.py` — Personajes (PJ) y monstruos

### `CombatantType` (Enum str)

`PLAYER = "PLAYER"`, `NPC = "NPC"`.

### `Combatant` (@datacantic)

Estado de un combatiente (PJ o monstruo):

**Campos principales:**
- `name: str`, `max_hp: int`, `ac: int`, `abilities: Abilities`.
- `attacks: list[Attack]`, `proficiency: int = 2`, `combatant_type: CombatantType = NPC`.

**Daño mágico vs no mágico:**
- `resistances`, `vulnerabilities`, `immunities: set[DamageType]` — resistencias/inmunidades incondicionales (Furia del bárbaro no cambia con la bandera `magical`).
- `nonmagical_resistances`, `nonmagical_immunities: set[DamageType]` — solo cuentan contra daño NO mágico.

**Salvaciones:**
- `save_overrides: dict[str, int]` — totales de ficha de monstruo (mandan sobre mod + competencia).
- `save_proficiencies`, `saves_with_advantage`, `saves_with_disadvantage: set[str]`.
- `magic_resistance: bool = False` — ventaja en salvaciones contra hechizos/efectos mágicos (estado puro, no Trait).

**Inmunidades a condiciones:**
- `condition_immunities: set[Condition]` — condiciones que nunca puede recibir.

**Nuevos campos:**
- `weapons`, `dynamic_weapons: list[Attack]` — armas de la ficha y armas dinámicas (Path of the Beast).
- `extra_attacks: int = 0` — ataques extra por acción Atacar.
- `attacks_with_advantage`, `attacks_with_disadvantage: bool = False`.
- `grants_advantage_to_attackers`, `grants_disadvantage_to_attackers: bool = False`.
- `initiative_with_advantage: bool = False` — Feral Instinct (bárbaro 7).
- `multiattack: Any = None` — multiataque opcional (sustituye a ataques sueltos como ACTION).
- `actions: list[Any]` — acciones adicionales/construidas (WeaponAttackAction, AttackAction...).

**Estado de combate (init=False, se rellena en `__post_init__` y `reset`):**
- `conditions: ConditionTracker`, `state: CombatState`.
- `checks_with_advantage`, `checks_with_disadvantage`, `check_proficiencies: set[str]`.
- `skill_proficiencies`, `skill_expertise: set[str]`.
- `tool_proficiencies: set[str]`.
- `skill_overrides: dict[str, int]` — totales de ficha de monstruo.
- `legendary: LegendaryState | None = None` — estado legendario (rellena `load_monster`).
- `traits: list[Any]` — rasgos especiales pasivos (rellena `load_monster` / trait_parser).
- `hp: int` (init=False), `temp_hp: int = 0`.
- `size: str = "medium"`, `size_base: str = ""` — tamaño (restaura reset).
- `speed: dict[str, int]` — velocidades de movimiento.
- `creature_type: str = ""` — tipo de criatura (consume Turn Undead).
- `challenge_rating: str = ""` — CR (consume Arcane Abjuration).
- `hit_dice: int = 0` — dados de golpe (consume Keeper of Souls).
- `initiative: int` (init=False).
- `dead: bool = False` — estado de muerte definitivo (lo pone `inflict_damage`; solo lo limpia `reset`).
- `en_pie_pendiente: bool = False` — Strength Before Death (Samurai): 0 PV sigue en pie hasta su turno extra.
- `min_hp_reached: int` (init=False) — PV mínimos del combate (riesgo real de `engine.stats`).
- `spell_slots: SpellSlots | None = None` — espacios de conjuro de PJ lanzador (un combate = un día descansado).

**Propiedades:**
- `team` (solo lectura) — "PJ" si PLAYER, "NPC" si NPC.
- `alive` — `dead` manda; a 0 PV con `en_pie_pendiente` sigue vivo; si no, `_sobrevive_a_cero()`.
- `can_act` — vivo, no desterrado, no incapacitado.
- `can_react` — vivo, no incapacitado.

**Métodos:**
- `mark_dead()` — marca como muerto (estado definitivo). Limpia concentración.
- `_sobrevive_a_cero()` — ¿un rasgo mantiene vivo con 0 PV? (hook `survives_at_zero_hp`).
- `reset()` — nuevo combate: revive a todos, limpia muerte, PV temporales, spell_slots, tamaño, condiciones, estado de combate (`state`), usos limitados de acciones, estado legendario, hooks `reset` de rasgos.
- `is_hostile_to(other)` — mismo bando no es hostil; hechizado invierte objetivos.
- `is_charmed` / `charmed_by` — estado de hechizado y quién lo hechizó.
- `is_ally_of(other)` — mismo tipo y objeto distinto.
- `to_hit(atk) -> int` — `attack_bonus` si lo tiene, si no `mod(ability) + competencia`.
- `dmg_bonus(atk) -> int` — `damage_bonus` si lo tiene, si no `mod(ability)`.
- `saving_throw_bonus(ability) -> int` — override de ficha, si no `mod(ability) + competencia` si es competente.
- `check_bonus(ability) -> int` — prueba de característica (+ competencia si es competente).
- `skill_bonus(skill, ability=None) -> int` — prueba de habilidad (override de ficha manda; si no mod característica asociada + competencia, doble con expertise).

**Construcción automática de acciones (`__post_init__`):**
- Si `multiattack is None`: crea `AttackAction` por cada ataque (salvo `only_in_multiattack`).
- Si `multiattack is not None`: usa el multiataque.
- Si `weapons`: añade `WeaponAttackAction`.
- Añade las `actions` del combatiente.
- Asigna `multiattack.combatant = self` si procede.

### `PlayerCharacter(Combatant)`

- `level: int | None = None` — nivel total (manda sobre `proficiency`, recalculado con tabla PHB).
- `background: Background | None = None`, `race: Race | None = None`.
- `__post_init__` — pone `combatant_type = PLAYER`, recalcula `proficiency` si hay `level`.
- `apply_background(background)` — fusiona skills y herramientas del transfondo (sin duplicar, normalizados).
- `apply_race(race, skill=None)` — fusiona habilidades fijas de la raza; si hay `skill_choices`, toma `skill` (validada) o la primera. Los hechizos quedan en `race.spells`.

### `Monster(Combatant)`

- `__post_init__` — pone `combatant_type = NPC`, llama `_anadir_acciones_de_rasgos()`.
- `_anadir_acciones_de_rasgos()` — añade acciones que aporten los rasgos (hook `extra_actions`), una vez al construir el monstruo (p. ej. Superior Invisibility no viene en `actions` de la ficha sino que la aporta su rasgo).

**Reexportación:** `valid_targets` se reexporta desde `core.targeting` (API pública histórica; la fuente única de verdad vive en `dnd_sim.core.targeting`).

## Convenciones y reglas

1. **`model` es el estado, no la lógica**: las dataclasses guardan datos; la lógica de combate vive en `engine` y `rules`.
2. **`model` importa de `core` y de `rules` (condiciones)**: la única excepción documentada a las reglas de capa es `model.combatant → rules.conditions`. `core` no importa de `model`.
3. **`dead` es definitivo**: quien queda marcado como muerto ya no vuelve en el combate; `reset()` lo limpia para el siguiente combate Monte Carlo.
4. **Estado de uso vive en las acciones**: usos limitados (por día, recargas) viven en `ActionUsage` de cada acción, no en el combatiente; `reset()` los reinicia.
5. **Documentación en español**: docstrings y comentarios en español, UTF-8, `from __future__ import annotations`.

## Archivos relacionados

- `ARCHITECTURE.md` — reglas de capa y arquitectura general.
- `docs/core.md` — documentación de la capa `dnd_sim/core`.
- `docs/data.md` — documentación de la capa `dnd_sim/data`.
- `docs/engine/engine.md` — documentación de la capa `dnd_sim/engine`.
- `tests/model/` — tests de la capa model.
- `tests/clases/` — tests de clases (usan `PlayerCharacter`, `Monster`).

# Formato JSON de encuentro, semilla y guardado — dndsim-gui

## Principios

- **NO autoguardado en disco**. Solo botones explícitos: "Guardar encuentro" y "Guardar resultados" (ambos exportan JSON).
- **Aviso al cerrar** con cambios sin guardar (confirmación nativa `beforeunload`).
- **Borrador vive en memoria** durante la sesión (React state / Zustand / Redux).
- **Una única semilla general** (`seed`). De ella se derivan **determinísticamente** las sub-semillas para:
  - Generación de grupo aleatorio / diverso
  - Simulación (pool de procesos)
- **Comportamiento `main.py --seed`**: la semilla se usa para el RNG del combate de ejemplo Y para `simulate`. La generación del grupo aleatorio usa el mismo RNG (ver `main.py` línea 60: `rng = random.Random(args.seed)`). **Respetar este comportamiento exacto**.
- Archivo guarda **solo diferencias (overrides)** sobre la plantilla, más metadatos.
- En modos **aleatorio** y **diverso**: guarda también los **miembros resueltos** (clase, subclave, nivel, overrides) para reproducibilidad aunque cambie el catálogo.
- **Validación al cargar** con errores claros y migración por `schema` (versión).

---

## Formato de referencia (schema v1)

```json
{
  "schema": 1,
  "name": "Emboscada goblin",
  "seed": 1,
  "party": {
    "mode": "diverse",
    "members": [
      {
        "class": "fighter",
        "subclass": "battle_master",
        "level": 5,
        "overrides": {
          "abilities": { "str": 18 }
        }
      }
    ]
  },
  "enemies": [
    { "index": "troll", "count": 1 },
    { "index": "goblin-minion", "count": 3 }
  ],
  "simulation": {
    "n": 1000,
    "show_first_combat": true,
    "legendary_p": 1.0,
    "resistance_p": 1.0,
    "legendary_points": null,
    "reckless_p": 0.5,
    "charge_p": 0.5,
    "utility_p": 0.05
  },
  "results": null
}
```

---

## Esquema completo (TypeScript-like)

```typescript
interface EncounterFile {
  schema: 1;                    // Versión del formato. Incrementar en breaking changes.
  name: string;                 // Nombre legible del encuentro
  seed: number;                 // Semilla maestra (int32)
  party: PartyConfig;
  enemies: EnemySpec[];
  simulation: SimulationConfig;
  results: SimulationResults | null;  // Null si no se ha simulado; objeto si "Guardar resultados"
  engine_version?: string;      // Versión del motor (dnd_sim) - opcional, para migración
  templates_version?: string;   // Versión/fecha de party_templates.py - opcional
}

type PartyMode = "manual" | "random" | "diverse" | "by_class" | "by_subclass";

interface PartyConfig {
  mode: PartyMode;
  class_filter?: string;        // Para by_class: clave clase (ej. "fighter")
  subclass_keys?: string[];     // Para by_subclass: claves subclase
  members: PartyMember[];       // SIEMPRE presente: resueltos (para aleatorio/diverso) o definidos (manual)
}

interface PartyMember {
  class: string;                // Clave clase (ej. "fighter")
  subclass: string;             // Clave subclase (ej. "battle_master")
  level: number;                // 1-20
  overrides: Partial<CharacterOverrides>;  // Solo campos modificados vs plantilla
}

interface CharacterOverrides {
  name?: string;
  abilities?: Partial<Abilities>;  // { str?: number, dex?: number, ... }
  max_hp?: number;
  ac?: number;
  save_proficiencies?: string[];
  skill_proficiencies?: string[];
  skill_expertise?: string[];
  attacks?: AttackOverride[];
  // [PENDIENTE] equipo, hechizos, raza, trasfondo - verificar soporte motor
}

interface AttackOverride {
  name: string;
  damage_die: string;           // ej. "1d8"
  ability: "str" | "dex" | "con" | "int" | "wis" | "cha";
  range: "melee" | "ranged" | "reach";
  // [PENDIENTE] mastery, properties, etc.
}

interface EnemySpec {
  index: string;                // Clave API monstruo (ej. "troll", "goblin-minion")
  count: number;                // 1-20 (validado por total <= 20)
  // [Fase 2] scaling?: MonsterScaling;
}

interface SimulationConfig {
  n: number;                    // 1-100000
  show_first_combat: boolean;
  legendary_p: number;          // 0.0-1.0
  resistance_p: number;         // 0.0-1.0
  legendary_points: number | null;
  reckless_p: number;           // 0.0-1.0
  charge_p: number;             // 0.0-1.0
  utility_p: number;            // 0.0-1.0
}

interface SimulationResults {
  // Estructura compatible con --json-report de CLI + campo schema
  schema: 1;
  seed: number;
  n: number;
  party_wins: number;
  monster_wins: number;
  draws: number;
  rounds: {
    mean: number;
    median: number;
    max: number;
    histogram: Record<number, number>;  // ronda -> cuenta
  };
  combatants: CombatantSummary[];
  difficulty: {
    official: DifficultyLabel;
    simulated: DifficultyLabel;
    p_any_pj_falls: number;
    p_party_defeat: number;
  };
  conditions: Record<string, number>;
  escapes: number;
  first_combat_log?: string[];  // Solo si show_first_combat=true
}

type DifficultyLabel = "Baja" | "Moderada" | "Alta" | "Superior a Alta";

interface CombatantSummary {
  name: string;
  type: "PJ" | "Monstruo";
  damage_dealt_mean: number;
  damage_taken_mean: number;
  hp_remaining_mean: number;
  hp_remaining_p10: number;
  hp_remaining_p90: number;
  win_rate: number;  // % combates que sobrevive (para PJ) / gana (para monstruo)
}
```

---

## Reglas de serialización (overrides)

- **Solo guarda lo que difiere** de la plantilla base (`party_templates.py`).
- Comparación profunda: si `abilities.str` en plantilla es 16 y usuario pone 18 → guarda `{ "abilities": { "str": 18 } }`.
- Si usuario **no toca** un campo → **no aparece** en `overrides`.
- Botón "Restablecer" por campo → elimina esa clave de `overrides`.
- Botón "Restablecer todo" → `overrides = {}`.

## Modos de partido y miembros resueltos

| Modo | `party.mode` | `party.members` |
|------|--------------|-----------------|
| Manual | `"manual"` | Exactamente lo que el usuario definió (clase, subclase, nivel, overrides) |
| Aleatorio | `"random"` | **Miembros resueltos** tras el sorteo (para reproducibilidad si catálogo cambia) |
| Diverso | `"diverse"` | **Miembros resueltos** (una por clase distinta, subclase aleatoria) |
| Por clase | `"by_class"` | Miembros resueltos (sorteo dentro de la clase) |
| Por subclase | `"by_subclass"` | Exactamente las subclases elegidas (orden = orden usuario) |

## Semilla y derivación determinista

```python
# Pseudocódigo de referencia (backend Python)
import random


def derive_seeds(master_seed: int) -> tuple[int, int]:
    """Deriva sub-semillas determinísticamente."""
    rng = random.Random(master_seed)
    party_seed = rng.randrange(2**31)
    sim_seed = rng.randrange(2**31)
    return party_seed, sim_seed


# Uso:
party_seed, sim_seed = derive_seeds(encounter.seed)
party_rng = random.Random(party_seed)
sim_rng = random.Random(sim_seed)

# Grupo aleatorio/diverso usa party_rng
# simulate() usa sim_seed (se pasa a simulate(combatants, n, seed=sim_seed))
```

**Frontend** debe replicar esta derivación si necesita previsualizar o validar (usar mismo algoritmo, ej. `seedrandom` o implementación portable).

## Validación al cargar

1. **Schema version**: si `schema > 1` → error "versión posterior, actualiza la app". Si `schema < 1` → migración automática (ver abajo).
2. **Campos requeridos**: `schema`, `name`, `seed`, `party`, `enemies`, `simulation`.
3. **Valores**: `seed` int32, `n` 1-100000, `count` >=1, total enemies <= 20, `level` 1-20, probabilidades 0-1.
4. **Claves válidas**: `party.members[].class` en catálogo motor, `subclass` en subclases de esa clase, `enemies[].index` en catálogo monstruos (o en caché).
5. **Errores claros**: "Subclase 'foo' no existe para clase 'fighter'", "Monstruo 'dragon' no encontrado en catálogo", etc.
6. **Migración v0 → v1** (si existiera v0): añadir `schema: 1`, `name` desde primer enemigo, `party.mode` inferido, `simulation` con defaults CLI.

## Migración futura (schema v2+)

- Incrementar `schema` solo en **breaking changes** (campos renombrados, eliminados, cambio de tipo).
- Mantener `migrate_v1_to_v2(data)` en backend que transforme y devuelva v2.
- Frontend: si carga v1 y app es v2 → migra silenciosamente y muestra toast "Encuentro actualizado al formato nuevo".

## Endpoints backend sugeridos

- `POST /api/encounters` — crear (valida, devuelve ID)
- `GET /api/encounters/:id` — leer
- `PUT /api/encounters/:id` — actualizar (valida)
- `POST /api/encounters/:id/simulate` — lanza simulación (SSE progreso)
- `GET /api/encounters/:id/results` — resultados guardados
- `POST /api/encounters/validate` — validación en seco (usada por editor antes de guardar)
- `POST /api/encounters/migrate` — migración explícita
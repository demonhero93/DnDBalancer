# Trickery Domain (Dominio del Engaño)

Fuente: PHB 2024 / TCoE 2021 (Tasha's Cauldron of Everything).

## Rasgos por nivel

| Nivel | Rasgo | Tipo | Notas |
|-------|-------|------|-------|
| 1 | Blessing of the Trickster | Dato | Ventaja en Sigilo (fuera de combate) |
| 2 | Invoke Duplicity | Channel Divinity | Duplicado ilusorio 10r, Ventaja en ataques de hechizo |
| 3 | Domain Spells | Preparados | mirror image, blink (efecto); resto filtrados |
| 6 | Cloak of Shadows | Channel Divinity | Invisible 2r, breaks en attack/cast/damage |
| 8 | Divine Strike | Arma | Daño psíquico/radiante (pick) |
| 17 | Improved Duplicity | Mejora | 4 duplicados, Ventaja acumulativa |

## Hechizos de dominio (Tabla PHB)

| Nivel Clérigo | Hechizos |
|---------------|----------|
| 3 | charm person, disguise self, **mirror image**, pass without trace |
| 5 | **blink**, dispel magic |
| 7 | dimension door, polymorph |
| 9 | dominate person, modify memory |

**Solo mirror image y blink tienen efecto de combate** en el simulador.
El resto son utilidad / sin posiciones / no soportados → filtrados por `hechizo_soportado`.

## Decisiones de simulación

### Invoke Duplicity (nivel 2, Channel Divinity)
- **Regla PHB**: Acción mágica, crea duplicado ilusorio 1 min. Puedes lanzar conjuros desde su espacio. Gasta 1 uso CD.
- **Sin posiciones**: El duplicado concede **Ventaja en ataques de hechizo** del Clérigo contra enemigos (cobertura 1.0) e **ignora cobertura**.
- **No se rompe** al atacar ni al castear (el duplicado no es el Clérigo).
- **Duración**: 10 rondas (1 min = 10r).
- **Nivel 17 (Improved Duplicity)**: Hasta 4 duplicados → +4 fuentes de Ventaja en ataques de hechizo.

### Cloak of Shadows (nivel 6, Channel Divinity)
- **Regla PHB**: Acción mágica, te vuelves invisible hasta final de tu próximo turno o hasta que ataques/lances un conjuro/dañes.
- **Implementación**: `Condition.INVISIBLE` con `duration_rounds=2` (turno actual + próximo), `break_on_attack=True`, `ends_on_damage=True`, `magical=True`.
- **Break on cast**: Hook `after_spell_cast` en `TrickeryFeatures` llama a `_terminar_cloak()`.
- **Gasta 1 uso de Channel Divinity**.

### Mirror Image (hechizo de dominio nivel 2)
- **Regla PHB**: Concentración, 1 min. 3 duplicados ilusorios. Ataque contra ti → 75% (3/4) golpea duplicado.
- **Sin posiciones**: Probabilidad fija 75% (pick entre "hit", "miss", "miss", "miss") de que el ataque falle contra un duplicado.
- **No afecta salvaciones**, solo ataques.
- **Duración**: Concentración, 10 rondas.
- **Efecto en motor**: Hook `defensa_ante_ataque` en `TrickeryFeatures` devuelve `resistencia=True` si falla.

### Blink (hechizo de dominio nivel 3)
- **Regla PHB**: Concentración, 1 min. Al final de cada turno, 50% (d20 ≥ 11) → Plano Etéreo (inmune a todo). Al inicio de tu turno, reapareces.
- **Sin posiciones**: 
  - 50% miss chance en ataques contra el Clérigo (pick "hit"/"miss").
  - Al final de cada turno (`on_any_turn_end`): 50% chance `blink_ethereal = True` (inmune total, no objetivo válido, no actúa).
  - Al inicio del turno del Clérigo (`on_turn_start`): `blink_ethereal = False`.
- **Duración**: Concentración, 10 rondas.

### Divine Strike (nivel 8)
- **Regla PHB**: Al impactar con arma 1/turno, +1d8 psíquico.
- **Implementación**: Sobrescribe `apply_divine_strike` en `TrickeryFeatures` para `pick(radiant, psychic)` en vez de `pick(radiant, necrotic)`.
- **Nivel 14+**: Improved Blessed Strikes → PG temporales = 2 × mod SAB.

### Improved Duplicity (nivel 17)
- **Regla PHB**: Hasta 4 duplicados. Bonus action para moverlos.
- **Simulación**: `invoke_duplicity_count = 4`. Cada duplicado añade una fuente de Ventaja en `grant_attack_modifiers` (máx +4). El motor ya maneja múltiples fuentes de Ventaja (una basta, pero log muestra todas).

## Datos sin efecto (congelados con test `*_son_dato_sin_efecto`)

| Rasgo / Hechizo | Motivo |
|-----------------|--------|
| Blessing of the Trickster (nivel 1) | Ventaja en Sigilo fuera de combate |
| charm person | Utilidad, sin efecto de combate |
| disguise self | Utilidad, sin efecto de combate |
| pass without trace | Utilidad, movimiento/sigilo grupal |
| dispel magic | Motor no registra efectos de hechizo con nivel |
| dimension door | Movimiento / teletransporte |
| polymorph | Transformación compleja / fuera de alcance |
| dominate person | Control mental / requiere posiciones |
| modify memory | Utilidad / fuera de combate |

## DUDAS DE REGLA

1. **Invoke Duplicity - "lanzar desde posición del duplicado"**: PHB dice "puedes lanzar conjuros como si estuvieras en el espacio del duplicado". Sin posiciones, modelamos solo Ventaja en ataques de hechizo + ignora cobertura. No modelamos cambio de origen del hechizo.

2. **Mirror Image - AC de duplicados**: PHB dice "AC = 10 + mod DES". En nuestra simulación sin posiciones, usamos 75% miss fija (3 duplicados = 3/4). No modelamos AC individual.

3. **Blink - "aparece en espacio desocupado 10 pies"**: Sin posiciones, reaparece automáticamente al inicio del turno (`on_turn_start`). No modelamos desplazamiento.

4. **Improved Duplicity - "bonus action para mover duplicados"**: Sin posiciones, no modelamos movimiento de duplicados. Solo Ventaja acumulativa.

## Tests

Archivo: `tests/clases/test_trickery_domain.py` (27 tests)

- **Blessing of the Trickster**: 2 tests (flag dato)
- **Invoke Duplicity**: 8 tests (legalidad, activación, duración, nivel 17, Ventaja)
- **Cloak of Shadows**: 6 tests (legalidad, activación, breaks, duración)
- **Divine Strike**: 1 test (pick psíquico/radiante)
- **Improved Duplicity**: 2 tests (4 duplicados, 4 Ventajas)
- **Domain spells**: 4 tests (tabla, parser, Channel Divinity options)
- **Mirror Image / Blink**: 2 tests (75% miss, 50% miss + etéreo)
- **Validaciones**: 2 tests (nivel mínimo, Clérigo base requerido)

## Escenario dorado

Nombre: `subclase_cleric_trickery_17`
- Clérigo Trickery nivel 17 (Invoke Duplicity 4 duplicados, Cloak of Shadows, Mirror Image, Blink)
- Aliado: Campeón (Fighter 17)
- Enemigos: Gladiador + Ogro + Gargoyle (elemental, para probar miss chances en ataques de área)
- Semilla: 20261209

## Fixtures de hechizos

- `tests/fixtures/spells/mirror-image.json` (nivel 2, concentración, state)
- `tests/fixtures/spells/blink.json` (nivel 3, concentración, state)

## Parser

- `dnd_sim/data/spell_parser.py`: `_parse_trickery_domain_spells()`
  - Mirror Image → `kind="state"`, `concentration=True`, `duration="1 minute"`
  - Blink → `kind="state"`, `concentration=True`, `duration="1 minute"`

## Hooks encadenados en `_encadenar_hooks`

1. `defensa_ante_ataque` → Mirror Image (75% miss) + Blink (50% miss + etéreo)
2. `grant_attack_modifiers` → Invoke Duplicity (Ventaja × num duplicados)
3. `apply_divine_strike` → Psíquico/radiante (nivel 8+)
4. `after_spell_cast` → Rompe Cloak of Shadows al castear
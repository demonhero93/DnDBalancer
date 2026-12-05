# Arcane Trickster (Pícaro, PHB 2024)

Subclase lanzadora del Pícaro: progresión de tercer lanzador (tabla idéntica a
Eldritch Knight), característica de lanzamiento **Inteligencia**, lista de
hechizos del **Mago**.

## Rasgos por nivel

| Nivel | Rasgo                          |
|-------|--------------------------------|
| 3     | Spellcasting, Mage Hand Legerdemain, Arcane Focus |
| 9     | Magical Ambush                 |
| 13    | Versatile Trickster            |
| 17    | Spell Thief                    |

## Spellcasting (3)

- **CD de salvación**: 8 + competencia + mod Int
- **Modificador de ataque de hechizo**: competencia + mod Int
- **Trucos conocidos**: 3 (niveles 3-9), 4 (nivel 10+). Mage Hand obligatoria.
- **Hechizos preparados**: según tabla PHB 2024 (ver abajo).
- **Espacios de conjuro**: progresión de tercer lanzador (idéntica a EK).
- **Reemplazo al subir de nivel**: 1 truco (excepto Mage Hand) y 1 hechizo.

### Tabla de espacios y preparados

| Nivel Rogue | Trucos | Preparados | Espacios (1/2/3/4) |
|-------------|--------|------------|-------------------|
| 3           | 3      | 3          | 2 / 0 / 0 / 0     |
| 4           | 3      | 4          | 3 / 0 / 0 / 0     |
| 5           | 3      | 4          | 3 / 0 / 0 / 0     |
| 6           | 3      | 4          | 3 / 0 / 0 / 0     |
| 7           | 3      | 5          | 4 / 2 / 0 / 0     |
| 8           | 3      | 6          | 4 / 2 / 0 / 0     |
| 9           | 3      | 6          | 4 / 2 / 0 / 0     |
| 10          | 4      | 7          | 4 / 3 / 0 / 0     |
| 11          | 4      | 8          | 4 / 3 / 0 / 0     |
| 12          | 4      | 8          | 4 / 3 / 0 / 0     |
| 13          | 4      | 9          | 4 / 3 / 2 / 0     |
| 14          | 4      | 10         | 4 / 3 / 2 / 0     |
| 15          | 4      | 10         | 4 / 3 / 2 / 0     |
| 16          | 4      | 11         | 4 / 3 / 3 / 0     |
| 17          | 4      | 11         | 4 / 3 / 3 / 0     |
| 18          | 4      | 11         | 4 / 3 / 3 / 0     |
| 19          | 4      | 12         | 4 / 3 / 3 / 1     |
| 20          | 4      | 13         | 4 / 3 / 3 / 1     |

## Mage Hand Legerdemain (3) — dato sin efecto

La mano espectral se asume **activa desde el inicio de cada combate**.
No hay acción de lanzamiento, duración ni control manual en el simulador.

- Lanzar como acción adicional: no modelado.
- Mano invisible: no modelado (no hay visión/percepción).
- Controlar con acción adicional (Sleight of Hand): no modelado.

## Arcane Focus (3) — dato sin efecto

No hay componentes materiales en el simulador.

## Magical Ambush (9)

**Regla PHB 2024**: Si el AT tiene la condición **Invisible** al lanzar un
hechizo sobre una criatura, esa criatura tiene **Desventaja** en cualquier
salvación contra ese hechizo ese turno.

**Implementación**:
- Evalúa `Invisible` en el momento del lanzamiento (antes de romperse por
  lanzar).
- Fuente de Invisible indiferente: Hide, Psychic Veil, hechizo, etc.
- Hechizos de área: **todos** los objetivos afectados sufren Desventaja.
- Se cancela con Ventaja (reglas normales de anulación).
- Hook: `modificar_salvacion` en `ArcaneTricksterFeatures` (duck-typing
  consultado por `rules.roll_modifiers.modificar_salvacion`).

## Versatile Trickster (13)

**Regla PHB 2024**: Al usar la opción **Trip** de Cunning Strike, el AT
aplica Trip a una **segunda criatura** a 5 pies de la mano espectral.

**Implementación**:
- Segundo objetivo: `pick` uniforme entre enemigos vivos, hostiles, distintos
  del primer objetivo, tamaño **Large o menor**.
- Proximidad a la mano: **siempre cumplida** (mano activa desde inicio).
- Mismo coste (1d6), **no cuenta** para el límite de Improved Cunning Strike.
- Salvación de DES propia del segundo objetivo, misma CD, Prone si falla.
- Hook: `trip_objetivos_adicionales` en `ArcaneTricksterFeatures` (duck-typing
  consultado por `RogueFeatures._aplicar_cunning_strike` al resolver Trip).

## Spell Thief (17)

**Regla PHB 2024**: Reacción tras ser objetivo de un hechizo (o incluido en
área). Fuerza al lanzador a salvación de **Inteligencia** contra CD de
hechizos del AT.

- **Si falla**: (1) efecto contra AT **anulado**; (2) AT **roba** el hechizo
  (si nivel ≥ 1 y ≤ mayor espacio del AT): lo añade a sus hechizos conocidos
  por el resto del combate (usa sus espacios, no cuenta contra preparados);
  (3) lanzador **no puede volver a lanzarlo** en el combate.
- **Si supera**: hechizo se resuelve normal; reacción y uso se consumen.
- Un uso por combate (descanso largo = un combate en el simulador).
- Consume la **reacción compartida** (no habrá Uncanny Dodge si la usa).
- Hook: `spell_thief_intercept` en `ArcaneTricksterFeatures` (duck-typing
  consultado por `rules.saves.apply_save_damage` y
  `rules.conditions.apply_condition` **antes** de aplicar efecto al objetivo).

### Limitaciones conocidas

- Solo implementado para hechizos con salvación (`SaveDamage`) y condiciones
  (`ConditionEffect`). Hechizos de ataque de hechizo no interceptados.
- El robo requiere que el motor pueda modelar el hechizo (`hechizo_soportado`);
  si no, solo se anula y bloquea al lanzador.
- El bloqueo del lanzador usa un conjunto `hechizos_bloqueados_spell_thief`
  en el combatiente; la selección de hechizos de monstruos no consulta este
  conjunto (pendiente de integración completa).

## DUDAS DE REGLA

- **Escuelas de hechizos**: PHB playtest exigía Encantamiento/Ilusión; no
  confirmado en PHB 2024 final → **no se validan** (congelado en TODO.md).
- **Magical Ambush en área**: interpretación «todos los objetivos» elegida.
- **Spell Thief - característica de lanzamiento del lanzador**: se usa
  Inteligencia (mismo rasgo de AT) como fallback si no tiene rasgo
  Spellcasting.
- **Mano espectral siempre activa**: decisión del mantenedor; no hay acción
  ni estado de duración.
- **Versatile Trickster sin coste adicional**: el 1d6 de Trip paga una sola
  vez; segundo objetivo gratis.
- **8 horas = resto del combate**: criterio Ever-Ready Shot.

## Archivos principales

- `dnd_sim/rules/classes/rogue/subclasses/arcane_trickster.py`
- `dnd_sim/core/classes/rogue.py` (tablas `arcane_trickster_cantrips`,
  `arcane_trickster_prepared`)
- `tests/clases/rogue/test_arcane_trickster.py`
- `tools/dorado.py` (escenario `subclase_rogue_arcane_trickster_17`)
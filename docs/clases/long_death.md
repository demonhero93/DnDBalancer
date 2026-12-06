# Way of the Long Death (Sword Coast Adventurer's Guide)

## Resumen

Implementación de la subclase **Way of the Long Death** para el Monje PHB 2024, adaptada de las reglas 2014 (SCAG).

- **Fuente**: Sword Coast Adventurer's Guide
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Touch of Death

- **EFECTO**. Cuando el Monje reduce a 0 PG a una criatura a ≤5 ft de él, gana
  PG temporales iguales a su mod de Sabiduría + su nivel de Monje (mínimo 1).
- Sin posiciones, "a ≤5 ft" se modela por el origen del daño. CUENTA el daño
  del Monje que deja a la criatura a 0 PG si procede de:
  a) un ataque CUERPO A CUERPO suyo (golpe sin armas, golpe adicional, golpes
     de Flurry of Blows o ataque con arma cuerpo a cuerpo),
  b) Touch of the Long Death (nivel 17, a ≤5 ft por definición),
  c) la redirección de Deflect Attacks (O27e) cuando el ataque original fue
     cuerpo a cuerpo (el objetivo está a ≤5 ft).
  - NO cuenta: ataques a distancia (arma o aliento), daño de aliados, ni
    ningún otro daño.
  - Úsalo con el mecanismo de muerte/0 PG que ya exista (hook
    `on_creature_death` u otro); mira qué datos da (atacante, tipo de ataque).
  - PG temporales: NO se acumulan; el Monje se queda con el mayor entre los
    que tenía y los nuevos. Reutiliza el mecanismo de PG temporales que ya
    exista en el modelo (Patient Defense de O27d, Rune Knight, etc.).
  - Si la criatura queda a 1 PG por un rasgo que evita el 0 (p. ej. Undead
    Fortitude), NO cuenta: solo cuando de verdad cae a 0 PG.

### Nivel 6 — Hour of Reaping

- **EFECTO**. Es una acción. NO cuesta PF y no tiene límite de usos. Cada
  criatura a ≤30 ft del Monje que pueda verlo hace una salvación de
  Sabiduría contra la CD de PF; si falla queda Frightened (Asustada) DEL
  MONJE hasta el final del siguiente turno del Monje.
- Decisión confirmada por el maintainer (literal): el efecto afecta a CADA
  criatura a ≤30 ft del Monje que lo vea, **ALIADOS INCLUIDOS**, y el Monje no
  puede excluirlos. Los aliados también hacen la salvación (con sus propios
  modificadores y rasgos) y pueden quedar Asustados. Qué enemigos y qué
  aliados quedan dentro de los 30 ft lo decide la política de rules/area.py
  (si area.py no distingue aliados para este caso, extiéndelo de la forma
  mínima, con tests y sin alterar el consumo de RNG existente, y anótalo en
  Decisiones). El propio Monje no se ve afectado.
- "Que pueda verlo": se excluyen las criaturas Blinded (y cualquier
  condición equivalente que el motor ya modele). Las criaturas inmunes a
  Frightened (hook `blocks_condition`) no se asustan, pero siguen siendo
  objetivo del efecto.
- Disponibilidad: se ofrece solo si hay ≥1 ENEMIGO elegible (visible, no
  inmune y que no esté ya Asustado del Monje). Que haya aliados cerca no es
  motivo para ofrecerla; si se ofrece, los aliados que devuelva area.py
  también tiran la salvación.
- Frightened: reutiliza la condición ya modelada (con origen = el Monje y
  las desventajas ya implementadas) y el patrón de duración "hasta el final
  del siguiente turno del dueño" de las condiciones del Monk (O28d/O30). No
  se repite la salvación mientras dura.

### Nivel 11 — Mastery of Death

- **EFECTO**. Cuando el Monje queda reducido a 0 PG, puede gastar 1 PF (sin
  acción) para quedarse a 1 PG en su lugar. `pick` uniforme (usar o no); se
  ofrece solo con ≥1 PF. No hay otro límite de usos que los PF.
- Impleméntalo con el mismo hook de supervivencia a 0 PG que usan otros
  rasgos (`survives_at_zero_hp`, `on_reduced_to_zero_hp`; patrón: Relentless
  Rage del Bárbaro, Undying Sentinel). La interacción con la muerte
  instantánea por daño masivo la decide la semántica de ESE hook en el
  motor: no la cambies; documéntala en DUDAS.
- Importante: el RNG solo cambia cuando el Monje cae a 0 PG con esta
  subclase.

### Nivel 17 — Touch of the Long Death

- **EFECTO**. Es una acción: el Monje toca a una criatura a ≤5 ft y gasta de 1
  a 10 PF. El objetivo hace una salvación de Constitución contra la CD de
  PF; si falla recibe 2d10 de daño necrótico POR CADA PF gastado, y la mitad
  si supera la salvación (redondeo hacia abajo). No es una tirada de ataque
  (no hay crítico).
- Se ofrece solo con ≥1 PF y al menos un enemigo a ≤5 ft (helper de O27e).
- Decisiones: objetivo = `pick` uniforme entre los enemigos a ≤5 ft; PF =
  `pick` uniforme entre 1 y min(10, PF disponibles).
- El daño pasa por el flujo normal de daño (resistencias, inmunidades,
  vulnerabilidades al necrótico). Si deja al objetivo a 0 PG, activa Touch
  of the Long Death → Touch of Death (nivel 3) con la regla b) de arriba.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Touch of Death | PG temporales = mod Sab + nivel (mín 1); solo muertes melee del Monje (incluye Flurry, redirección Deflect Attacks, Touch of the Long Death); NO se acumulan (max); no si criatura queda en 1 PG (Undead Fortitude) |
| Hour of Reaping | Acción, sin coste PF, área 30 ft centrada en Monje (usa `area.py` con aliados incluidos), salvación SAB CD PF, Frightened hasta inicio siguiente turno del Monje; afecta a TODOS (aliados incluidos); no afecta al Monje; solo si hay ≥1 enemigo elegible; Blinded no se afecta; inmunes a Frightened no se asustan |
| Mastery of Death | 1 PF al caer a 0 PG → queda a 1 PG; `pick` usar/no usar; solo si ≥1 PF; hook `survives_at_zero_hp`; RNG solo cambia al caer a 0 PG |
| Touch of the Long Death | Acción, 1-10 PF, objetivo `pick` uniforme entre enemigos ≤5 ft; 2d10 necrótico/PF, CON CD PF, mitad si éxito; sin crítico; respeta resistencias/inmunidades; al matar activa Touch of Death (regla b) |

---

## DUDAS DE REGLA

1. **Touch of Death — "a ≤5 ft"**: Sin posiciones, se usa `valid_targets` como proxy para "ve y está a ≤5 ft". Si el motor refina esto, revisar.
2. **Touch of Death — muerte por rasgos ajenos**: Solo cuenta daño del Monje. Si un aliado mata, no da PG temporales.
3. **Hour of Reaping — aliados en área**: `area.py` no distingue aliados/enemigos para "esfera centrada en Monje". Se incluyen todos los no-ciegos. Si `area.py` cambia, revisar.
3. **Hour of Reaping — Frightened duration**: "Hasta el final del siguiente turno del Monje" = 1 ronda completa. Implementado con `duration_rounds=1` en `apply_condition`.
4. **Mastery of Death — muerte instantánea**: El hook `survives_at_zero_hp` decide si aplica contra muerte masiva. No lo cambies; documentado en DUDAS.
5. **Touch of the Long Death — "toque"**: No es tirada de ataque, no hay crítico. Salvación CON, daño necrótico 2d10/PF, mitad si éxito.

---

## Tests

Archivo: `tests/clases/monk/test_long_death.py`

Cubre:
- Registro y ValueError por nivel/clase
- Touch of Death: PG temporales = Sab + nivel (mín 1) al matar con ataque melee (golpe sin armas, golpe adicional, Flurry, arma melee); no se activa con ataque a distancia ni daño de aliados; no se activa si criatura queda a 1 PG por rasgo; no se acumula con PG temporales previos (max); también se activa al matar con Touch of the Long Death y con redirección Deflect Attacks de ataque melee
- Hour of Reaping: acción sin coste PF; salvación SAB CD PF; Frightened del Monje hasta fin siguiente turno; afecta también a ALIADOS (area.py); no afecta al Monje; no afecta a Blinded; inmunes a Frightened no se asustan; no se ofrece sin enemigo elegible no asustado
- Mastery of Death: al caer a 0 PG con ≥1 PF y `pick` favorable → 1 PG, gasta 1 PF; sin PF no se ofrece; puede repetirse mientras haya PF
- Touch of the Long Death: gasta 1-10 PF; 2d10 necrótico por PF, mitad si éxito CON; solo enemigos a ≤5 ft; respeta resistencias/inmunidades; no se ofrece sin PF ni sin enemigo a ≤5 ft; no hay crítico
- Reproducibilidad: combate completo con semilla fija
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements, Kensei idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/long_death.py`
- `tests/clases/monk/test_long_death.py`
- `docs/clases/long_death.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: LongDeathFeatures, apply_long_death)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_long_death_17`)
- `TODO.md` (plan O33 + quita Long Death de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_long_death.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O33a: plan de Long Death y reconocimiento`
- `O33b: esqueleto de Long Death y Touch of Death`
- `O33c: Hour of Reaping`
- `O33d: Mastery of Death`
- `O33e: Touch of the Long Death`
- `O33f: cierre de Long Death`
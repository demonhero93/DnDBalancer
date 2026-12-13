# Beast Master (PHB 2024) — Primal Companion

> Subclase del Ranger. Fuente: *Player's Handbook 2024*, Explorer / Beast Master.

---

## Resumen

El Beast Master invoca un **Primal Companion** (Bestia Primordial) que escala con el nivel del Ranger. Tres arquetipos: **Land** (Tierra), **Sea** (Mar), **Sky** (Cielo). La bestia actúa durante el turno del Ranger (sin iniciativa propia), hace Dodge por defecto y ataca cuando se le ordena (Bonus Action o sacrificando un ataque).

---

## Rasgos por nivel

### Nivel 3 — Primal Companion
El Ranger elige uno de tres stat blocks (Land, Sea, Sky) y la apariencia cosmética del animal.

| Stat Block | Tamaño | Tipo | CA | PG máximos | Velocidad |
|------------|--------|------|-----|------------|-----------|
| **Land** | Medium | Beast | 13 + mod SAB | 5 + 5 × nivel | 40 ft, climb 40 |
| **Sea** | Medium | Beast | 13 + mod SAB | 5 + 5 × nivel | 5 ft, swim 60 |
| **Sky** | Small | Beast | 13 + mod SAB | 4 + 4 × nivel | 10 ft, fly 60 |

**Habilidades base (STR/DEX/CON/INT/WIS/CHA):**
- Land: 14 / 14 / 15 / 8 / 14 / 11
- Sea: 14 / 14 / 15 / 8 / 14 / 11
- Sky: 6 / 16 / 13 / 8 / 14 / 11

**Beast's Strike** (acción, cuerpo a cuerpo 5 ft):
- Bono de ataque = **PB + mod SAB** del Ranger (ataque con hechizo)
- Daño base + mod SAB:
  - Land: 1d8 + 2 + mod SAB (bludgeoning / piercing / slashing, a elegir al invocar)
  - Sea: 1d6 + 2 + mod SAB (bludgeoning / piercing, a elegir al invocar)
  - Sky: 1d4 + 3 + mod SAB (slashing)

**Efectos adicionales al impactar:**
- **Land (Charge):** Si la bestia se movió ≥ 20 ft en línea recta hacia el objetivo antes del impacto, +1d6 daño del mismo tipo y el objetivo queda **Prone** (si es Large o menor). Probabilidad constante `CHARGE_PROBABILITY` (patrón Cavalier).
- **Sea (Grapple):** El objetivo queda **Grappled** (CD escape = CD de conjuros del Ranger = 8 + PB + mod SAB). Sin límite de tamaño ni restricción de "un solo objetivo".
- **Sky (Flyby):** La bestia no provoca ataques de oportunidad al salir volando del alcance enemigo (dato, sin posiciones no se modela).

**Primal Bond:** La bestia suma el **PB del Ranger** a cualquier prueba de característica o salvación que haga.

**Restauración (acción Magic + slot):** Si la bestia murió hace < 1 hora, el Ranger puede usar su acción Magic, tocarla y gastar un espacio de conjuro; la bestia revive tras 1 minuto (10 rondas) con PG máximos. *No implementado en la simulación actual (ver TODO).*

**Sustitución (descanso largo):** Tras un descanso largo puede invocar una bestia distinta (a ≤ 5 ft); la anterior desaparece. En la simulación cada combate empieza tras descanso largo: la bestia empieza viva con PG máximos.

---

### Nivel 7 — Exceptional Training
1. **Bonus Action propia de la bestia:** Cuando el Ranger gasta su Bonus Action para ordenar una acción a la bestia, ésta puede además usar su propia Bonus Action para **Dodge** o **Help** (si hay enemigo vivo). Elección por `pick` uniforme. Dash/Disengage no tienen efecto sin posiciones.
2. **Force damage opcional:** Cada vez que la bestia impacta y causa daño, el Ranger puede elegir que sea **daño Force** en lugar de su tipo normal. En simulación: `pick([True, False])` por impacto.

---

### Nivel 11 — Bestial Fury
1. **Dos ataques:** Cuando se ordena Beast's Strike (ya sea por Bonus Action o sacrificando un ataque), la bestia lo usa **dos veces**.
2. **Hunter's Mark extra:** La **primera vez cada turno** que la bestia impacta a una criatura bajo el *Hunter's Mark* del Ranger, causa **daño Force extra** igual al dado del *Hunter's Mark* (1d6 base, d10 con Foe Slayer). Crítico duplica los dados.

---

### Nivel 15 — Share Spells
Cuando el Ranger lanza un conjuro que lo tiene a **él como objetivo** (target "Self"), la bestia también recibe sus efectos si está a **30 ft o menos**. En simulación (sin posiciones): se asume que sí está a 30 ft.

---

## Decisiones de simulación

1. **Combatant independiente:** La bestia es un `Combatant` del bando `PLAYER`, creado al construir el grupo con las cifras finales del Ranger (nivel, PB, mod SAB). No se carga de la API (no existe en SRD y depende de nivel/PB/SAB). Excepción documentada a "monstruos siempre de la API".

2. **Sin iniciativa propia:** La bestia actúa **dentro del turno del Ranger** (hook `on_turn_end`). No tira iniciativa. No altera el orden de consumo de RNG de combates sin Beast Master.

3. **Órdenes (decisión aleatoria uniforme):**
   - Ranger usa **Bonus Action** para ordenar Beast's Strike (acción `Command Companion`).
   - Ranger **sacrifica un ataque** al hacer Attack (desde nivel 5, si tiene Extra Attack).
   - Sin orden → bestia hace **Dodge** al final del turno del Ranger (sin RNG).
   - Si Ranger **Incapacitated** → bestia actúa por su cuenta: elige entre Beast's Strike (si hay objetivo), Dodge o Help (`pick` uniforme).

4. **Sin posiciones:**
   - **Charge (Land):** Probabilidad constante `CHARGE_PROBABILITY` (copia patrón `charge_probability` del Cavalier).
   - **Dash/Disengage:** No entran en el pool de decisión (precedente Cunning Action / Step of the Wind).
   - **Reacción propia (AOOs):** Se ignora.
   - **Grapple (Sea):** Usa sistema de enganche existente (`enganchador_de`, `intentar_desenganche`, `desenganchar`). CD escape = CD conjuros del Ranger.
   - **Prone:** Se aplica via `apply_condition`.

5. **Parámetros de plantilla (configuración, no decisión de combate):**
   - `beast_kind`: `land` / `sea` / `sky` (default: `land`)
   - `beast_damage_type`: tipo de daño elegido al invocar (default: Land=slashing, Sea=piercing, Sky=slashing)

6. **Force vs daño normal (niv 7):** `pick([True, False])` por impacto.

7. **Bonus Action propia de la bestia (niv 7):** Elegible entre Dodge y Help (si hay enemigo vivo). Una vez que el Ranger ordenó con Bonus Action, se usa siempre que haya opción elegible.

8. **Hunter's Mark (niv 11):** Reutiliza estado `hunters_mark_target` del Ranger (`HuntersMarkAction`). Si no expone la criatura marcada, se amplía mínimamente.

9. **Muerte del Ranger:** La bestia se retira del combate (`hp = 0`, `alive = False`) via hook `on_creature_death`.

---

## Datos sin efecto (PHB 2024)
- Apariencia del animal (cosmética, no afecta stats).
- Sentidos (Darkvision 60/90 ft, Passive Perception) — solo informativos.
- Amphibious (Sea) — sin efecto sin agua/posición.
- Flyby (Sky) — sin posiciones no se modelan AOOs.
- Restauración con acción Magic + slot — no implementado (ver TODO).
- Sustitución tras descanso largo — en simulación cada combate = descanso largo.

---

## DUDAS DE REGLA
- **DES de Sea Beast:** Libro impreso y D&D Beyond discrepan (12 vs 14). Usado 14 según instrucciones del prompt; solo afecta su salvación de Destreza.
- **Charge sin posiciones:** Modelado con probabilidad constante `CHARGE_PROBABILITY` (patrón Cavalier). No verifica movimiento real de 20 ft en línea recta.
- **Grapple sin límite de tamaño:** PHB 2024 elimina la restricción de tamaño y "un solo objetivo" de 2014. Implementado sin límites.
- **Share Spells a 30 ft:** Sin posiciones, se asume que la bestia está a ≤ 30 ft.

---

## Escenario dorado
- **subclase_ranger_beast_master_5**: Ranger nivel 5, Beast Master (Land, slashing) vs Owlbear. Verifica: bestia invocada con PG/CA/ataque correctos, orden por Bonus Action, Bestial Fury (nivel 11 no aplica), Force opcional.
- **subclase_ranger_beast_master_11**: Ranger nivel 11, Beast Master (Sea, piercing) vs Gladiator + Ogre. Verifica: Bestial Fury (2 ataques + Hunter's Mark extra), Grapple en Sea, Exceptional Training (Bonus Action bestia + Force).

---

## Tests relacionados
- `tests/clases/ranger/test_primal_companion_core.py` — 75 tests del núcleo puro (tabla 4.4, todos los niveles 3–20).
- Tests de integración: simulación con `--party-class ranger --party-subclass beast_master`.

---

## Archivos clave
- `dnd_sim/core/classes/ranger.py` — Núcleo puro: tablas y funciones de escala.
- `dnd_sim/rules/classes/ranger/subclasses/beast_master.py` — Implementación completa (rasgos, hooks, órdenes).
- `party_templates.py` — Plantillas con `beast_kind` y `beast_damage_type`.
- `docs/clases/ranger/beast_master.md` — Esta documentación.
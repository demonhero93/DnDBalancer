## College of Creation / Colegio de la Creación (Bardo, TCE 2021)

Requiere `apply_bard(pj)` previo y nivel >= 3. El rasgo vive en
`rules/classes/bard/subclasses/creation.py`; se registra como `"creation"` en
`BARD_CLASS` y se aplica con `apply_class(pj, "bard", "creation", level=...)`
o `apply_creation(pj, level=...)`.

- **Mote of Potential (3)**: Modifica usos de Inspiración Barda existentes.
  Al gastar inspiración, el beneficiario elige el tipo de beneficio:
  - *Prueba de habilidad*: suma el dado de inspiración al total.
  - *Tirada de ataque*: suma el dado al daño y empuja 5 ft (sin posiciones: dato).
  - *Salvación*: suma el dado al d20 de la salvación.
  Implementado extendiendo `BardicInspirationAction.execute` en `apply_creation`.
  Decisión: `pick` 50% por uso; log descriptivo; sin RNG si no hay inspiración.

- **Performance of Creation (3)**: `PerformanceOfCreationAction` (acción).
  Crea objeto no mágico (valor máx. 20 gp × nivel). 1/descanso largo.
  Dato sin efecto (sin inventario/posiciones). Log + test congelado.

- **Animating Performance (6)**: `AnimateObjectAction` (bonus action).
  Gasta 1 inspiración, spawnea `AnimatedObject` (Tiny construct) patrón Drakewarden:
  - HP = 5 × nivel, CA = 13 + PB, atq = +spell_mod (fuerza), dmg = 1d6+spell_mod (fuerza).
  - Turno después del bardo, obedece órdenes (Attack, Dodge, Help).
  - Duración 1 hora (10 rondas) o hasta 0 HP / dismiss.
  Se añade a `ctx.combatants` si existe.

- **Creative Crescendo (14)**: Mejora Performance of Creation:
  - Items máximos: 1 (14), 2 (15), 3 (16), 4 (17), 5 (18), 6 (19), 7 (20).
  - Valor gp cada uno = 20 × nivel.
  - Permanentes (no expiran) — dato sin efecto extendido.

Decisiones fijas: Mote of Potential usa `pick` 50% y consume inspiración solo si se decide.
Performance of Creation y Creative Crescendo son dato sin efecto congelados por test.
Animating Performance usa `pick` 50% para spawn y órdenes; sin el rasgo no consume RNG.

Tests: `tests/clases/bard/test_creation.py` (mote, performance, animating, creative crescendo).
Escenario dorado: `subclase_bard_creation` en `tools/dorado.json`.
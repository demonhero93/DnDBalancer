## Arcane Archer (XGE)

- **Punto de sustitución del ataque**: `sustituir_ataque` en el paso 2b
  de `attack_roll` (patrón `resolver_maestria`, duck-typing, NO hook en
  `HOOK_NAMES`). Sin rasgos o con `None` → flujo idéntico sin RNG; con
  resultado (`rules.traits.base.AtaqueSustituido`) → se devuelve sin
  d20, sin `after_attack_roll` ni maestrías. Lo usan Piercing/Seeking.
- **Helper de daño**: `daño_base_arma` en `engine/combat/attack.py`
  extrae el daño bruto del arma (misma función para un impacto normal
  y para «daño como si hubiera impactado»), sin cambiar el orden de
  `roll_dice`/RNG.
- **Ever-Ready Shot (10) es una decisión de diseño, NO deuda**: cada
  combate empieza con los usos de Arcane Shot completos, así que su
  ventaja es inalcanzable por diseño. Congelada en
  `test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate`;
  reabrir solo si el sim modela más de un combate por descanso.


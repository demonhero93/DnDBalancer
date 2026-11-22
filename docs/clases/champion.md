## Champion (PHB 2024)

- **Rango crítico ampliado (3/15)**: helpers nuevos
  `umbral_critico(attacker, atk)` y `evaluar_d20(roll, attacker, atk)`
  en `rules/roll_modifiers.py`; el motor los usa en `attack_roll`
  (decisión de crítico/impacto automático y de 1 natural, sustituyendo
  el `roll == 20` literal). `umbral_critico` recorre los traits del
  ATACANTE por duck-typing (`fn(atk)`, sin entrada en `HOOK_NAMES`) y
  devuelve el mínimo con 20; sin rasgo → 20 sin RNG.
  `ChampionFeatures.umbral_critico` devuelve
  `champion_crit_threshold(nivel)` de `core/classes.py` (20 / 19
  desde el 3 / 18 desde el 15) y 20 para ataques de hechizo gracias
  al campo nuevo `spell_attack` (default `False` en `model/attack.py`;
  `spells/casting.py` lo pone a `True` — `magical` no sirve: también
  lo llevan armas mágicas y naturales). Un crítico por rango ampliado
  cuenta como crítico en todos los consumidores (dados doblados,
  Warding Maneuver, Sweeping, Studied Attacks, reacciones,
  Precision).
- **Remarkable Athlete (3)**: `ventaja_iniciativa()` en
  `ChampionFeatures` lo consulta `roll_initiative` (recuento de
  fuentes: flag `initiative_with_advantage` o trait, contra
  `desventaja_iniciativa()`; solo ventaja/desventaja tira dos d20 con
  `roll_d20`, ambas o ninguna → `d20` normal, RNG del resto exacto).
  `modify_check_modifiers` añade ventaja en Atletismo (patrón Furia;
  se anula con desventaja en `CheckModifiers.mode`; sin competencia
  añadida). Moverse tras un crítico: `# TODO` dato sin efecto.
- **Additional Fighting Style (7)**: `FighterFeatures.estilos_extra`
  + propiedad `estilos` (principal + adicionales); los 6 hooks de
  estilos comprueban pertenencia al conjunto (el atributo `estilo` y
  la mutación Defense de `apply_fighter` quedan intactos).
  `apply_champion` valida siempre el kwarg `additional_fighting_style`
  (en el pool y ≠ primero) y, solo con nivel ≥ 7, elige con `pick`
  entre `FIGHTER_STYLES` menos el primero (semilla 0 vía
  `_RNG_CREACION`) y aplica `+1 CA` si el segundo es Defense —una
  sola vez, el pool excluye el primero—. `apply_class` no reenvía
  `**kwargs`: el kwarg se pasa llamando a `apply_champion` directo.
- **Heroic Rally (18)**: `on_turn_start` con guards (nivel ≥ 18,
  dueño, vivo, ≥ 1 PG, Bloodied `pg * 2 <= pg_max`); cura
  `min(heroic_rally_amount(mod CON), pg_max - pg)` vía `log_line`,
  sin RNG.
- **Datos sin efecto (freeze en `tests/clases/fighter/test_champion.py`)**: Heroic
  Warrior (sin Inspiración Heroica) y Defy Death (sin salvaciones de
  muerte); reabrir solo si el sim los modela (condiciones en
  `TODO.md`).


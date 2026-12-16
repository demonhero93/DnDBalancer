# Documentación de `dnd_sim/engine`

Capa **engine** del simulador (ver `ARCHITECTURE.md`): **core < model < rules < engine/data < facade**.

La capa `engine` orquesta la simulación: bucle de combate, políticas de selección de objetivo y simulaciones estadísticas repetidas. Depende de `core`, `model` y `rules`.

> **Regla de diseño**: `engine` consume `core`, `model` y `rules`. No es consumido por capas inferiores. Aquí vive todo lo que implica "hacer que luche": iniciativa, turnos, acciones, daño, condiciones, fases legendarias y de guarida, y agregación de estadísticas Monte Carlo.

## Estructura de archivos

```
dnd_sim/engine/
├── __init__.py        # Docstring de la capa
├── stats.py           # Simulaciones repetidas y estadísticas (simulate, print_report)
├── tactics.py         # Políticas de decisión (random_policy, first_target_policy)
└── combat/            # Motor de combate
    ├── __init__.py    # Reexporta: resolve_roll_mode, attack_roll, _tag_modificadores,
    │                   CombatResult, roll_initiative, run_combat, _invoke_policy,
    │                   valid_targets
    ├── encounter.py   # Bucle de combate: iniciativa, turnos, fases legendaria/guarida
    ├── attack.py      # Tirada de ataque completa (d20, CA, críticos, daño, efectos)
    ├── attack_bonuses.py  # Modificadores de tirada y daño base del arma
    ├── attack_damage.py   # Daño del golpe, modificadores, riders, efectos tras impacto
    ├── attack_defense.py  # Reacciones del bando defensor (Warding, Runic Shield, Cloud Rune)
    └── attack_effects.py  # Riders de condición y disparadores de rasgos tras impacto
```

## `stats.py` — Simulaciones repetidas y estadísticas

Función principal: **`simulate(combatants, n=1000, seed=None) -> dict`**.

Ejecuta `n` combates con `run_combat` y agrega estadísticas:

- **Resultado**: `win_rate` por equipo, `draw_rate`.
- **Rondas**: media, mediana, máx, desviación típica, percentiles P10/P50/P90/P99.
- **PV**: media restante absoluta y % del máximo por combatiente.
- **Daño medio**: infligido y recibido por combatiente.
- **Uso de acciones**: media y total por nombre; límites de uso (`action_limits`).
- **Áreas**: usos totales y objetivos medios por área.
- **Condiciones**: aplicaciones medias por combate y turnos perdidos por incapacitación.
- **Escapes**: intentos y éxitos medios por combate.
- **Ataques a distancia**: media por combate.
- **Leyenda**: acciones legendarias usadas, puntos gastados, resistencias usadas.
- **Riesgo**: `any_pj_downed_rate` (algún PJ a 0 PV), `multi_pj_downed_rate` (2+ PJ a la vez), `pj_downed_rate` por nombre.
- **Cola de PV mínimos**: P5/P10/P25 del grupo (mínimo entre PJ de cada combate) y P10 por combatiente.
- **Distribuciones** (opcional): `rounds_dist`, `hp_left_dist`, `damage_dealt_dist`, `damage_received_dist`.

### Reporte

**`print_report(stats, json_output=False, color=True)`** — imprime el reporte de simulación por consola con colores ANSI opcionales. Si `json_output=True`, imprime JSON estructurado (excluye claves `_dist`) para gráficas.

### Helpers internos

- `_percentil(valores, p)` — percentil por rango más cercano.
- `_acumular_resultados(results)` — suma usos, condiciones, escapes y leyenda de todos los combates.
- `_limites_de_acciones(combatants)` — límite de uso de acciones con uso limitado.
- `_metricas_de_riesgo(...)` — PV mínimos por combate, PJ caídos.
- `_hp_metrics(...)` — PV medios restantes.

## `tactics.py` — Políticas de decisión

Políticas que eligen una acción entre las candidatas disponibles (ya filtradas por `can_use`).

- **`random_policy(*args, **kwargs)`** — elige uniformemente entre las opciones (si hay una sola, no consume RNG gracias a `core.randomness.pick`). No es estratégica: un dragón con Multiataque y Aliento cargado elige entre ambos con ~50%.
- **`first_target_policy(*args, **kwargs)`** — siempre la primera opción disponible (determinista).
- **`default_policy = random_policy`** — alias de compatibilidad.

El motor (_`invoke_policy`) soporta varias convenciones: `policy(ctx)`, `policy(candidates, rng)`, `policy(ctx, candidates)` y `policy(ctx)`.

## `combat/__init__.py` — Reexportaciones

Reexporta: `resolve_roll_mode`, `attack_roll`, `_tag_modificadores`, `CombatResult`, `roll_initiative`, `run_combat`, `_invoke_policy`, `valid_targets`.

## `combat/encounter.py` — Bucle de combate

### `CombatResult`

`@dataclass` con: `winner`, `rounds`, `survivors` (nombre → hp restante), `log`, `action_uses`, `area_targets_hit`, `damage_dealt`, `damage_received`, `conditions_applied`, `turns_lost_incapacitated`, `escape_attempts`, `escape_successes`, `attacks_vs_at_range`, `legendary_actions_used`, `legendary_points_spent`, `legendary_resistances_used`, `spell_slots_spent`, `min_hp`.

### `roll_initiative(combatants, rng) -> list[Combatant]`

Tira iniciativa por combatiente con `d20`. Fuente de ventaja/desventaja:
- Flag `initiative_with_advantage` (Feral Instinct).
- Duck-typing `ventaja_iniciativa()` / `desventaja_iniciativa()` (Remarkable Athlete, Champion) — sin imports de `rules`, cada rasgo aplica sus guards.
- Si hay ambos, se anulan y se tira normal (regla estándar).
- Bonus de iniciativa por rasgo (`bonus_iniciativa`, p. ej. Ambush de Battle Master).
- Orden: iniciativa descendente, desempate por Destreza.

### `run_combat(combatants, rng, verbose=False, max_rounds=100, policy=None) -> CombatResult`

Ejecuta un combate y devuelve el resultado. Registra daño durante el combate con `DamageRecorder` para el informe de daño medio por combatiente. Asume la guarida del monstruo legendario (fase de guarida en iniciativa 20 si existe `data/lairs/<index>.json`).

### Bucle interno

- **`_EstadoCombate`** — estado mutable compartido (rng, orden, log, estadísticas, contexto).
- **`_luchar(estado)`** — bucle de rondas: programa de turnos (iniciativa), fase de guarida (iniciativa 20, empates perdidos), Thief's Reflexes (Pícaro 17: segundo turno en ronda 1 a iniciativa -10), turnos y corte por combate terminado.
- **`_turno(estado, actor, turno_extra=False)`** — turno completo: inicio de turno y recargas, ganchos «cualquier turno», pasadas ACTION/BONUS/Oleada, cierre (salvaciones de repetición), fase legendaria, turnos extra (Strength Before Death).
- **`_pasada(estado, actor, resources, ctx, action_type, permitir_magia=True)`** — ejecuta como mucho una acción de un tipo. Filtra candidatos por `action_type`, `can_use`, `es_accion_magia` (Oleada no lanza conjuros de PJ). Utilitaria Esquivar sustituye ACTION si toca. Política → `chosen.execute(ctx)` → gasto de uso limitado → estadísticas → fin si no quedan enemigos.
- **`_procesar_turnos_extra(estado)`** — Strength Before Death: resuelve turnos extra pendientes al final de cada turno (una sola vez por entrada).
- **`_resultado(estado)`** — ganador, rondas, supervivientes, estadísticas finales.

### Fase legendaria y de guarida

La fase legendaria (`legendary_phase`) corre tras el turno de cada combatiente. La fase de guarida (`lair_phase`) corre en iniciativa 20 (o al inicio/final de ronda si todos tienen iniciativa >= 20). Sin fichero de guarida no hay fase, ni aviso, ni RNG.

## `combat/attack.py` — Tirada de ataque

### `attack_roll(attacker, target, atk, rng, log=None, verbose=False, ctx=None, allow_friendly=False)`

Resuelve un ataque completo. Secuencia documentada:

1. `resolve_attack_range` — decide el rango (un arma "cuerpo a cuerpo o a distancia" se decide con `pick` en **cada** ataque, consumiendo RNG).
2. Actualiza `attacker.state.at_range` (ataque a distancia → a distancia; cuerpo a cuerpo → cerca).
3. `attack_modifiers` con el rango resuelto (atacante invisible → ventaja).
4. Tirada del d20 con el modo obtenido.
5. CA efectiva del objetivo (+2 si está a distancia).
6. Rasgos del defensor suben su CA contra este ataque (Parry) — se consulta solo si el golpe iba a entrar y no es crítico.
7. La invisibilidad del atacante termina («until it attacks») — aquí, y no antes.
8. Si impacta: daño y efectos. Si falla: log y efectos tras tirada.

`allow_friendly=True` salta la salvaguarda de fuego amigo (efectos que fuerzan a un combatiente a atacar a su propio bando).

### Funciones internas clave (duck-typing, sin `HOOK_NAMES`)

Todas consultan rasgos del atacante/objetivo con `getattr(rasgo, "<metodo>", None)` y no consumen RNG si ningún rasgo las define:

- `_pre_resolve_attack_range` — rasgos modifican el ataque antes de resolver rango.
- `_sustituir_ataque` — rasgo reemplaza la tirada (Piercing/Seeking Arrow) sin d20.
- `_redirigir_antes_de_tirada` — objetivo cambia antes de calcular modificadores (Misdirection).
- `_decidir_maniobra` — Battle Master: corrige hit/total tras conocer la tirada (Precision Attack).
- `_decidir_homing_strike` — Soulknife 9: dado psiónico a hoja fallida.
- `_decidir_master_duelist` — Swashbuckler 17: repite fallo con Ventaja.
- `_golpe_de_suerte` — Pícaro 20: convierte fallo en 20 natural.
- `_reducir_dano_recibido` — objetivo reduce daño (Parry).
- `_reaccionar_al_fallo` — objetivo reacciona al fallo (Riposte).

### Orden de resolución de defensas (`_resolver_defensas`)

Bonificador CA del defensor (Parry) → Warding Maneuver (CA extra + resistencia) → Runic Shield (repetir d20) → Cloud Rune (redirigir objetivo) → cálculo de `hit` → maniobra → Homing Strikes → Master Duelist → Golpe de Suerte → crítico automático (objetivo paralizado/inconsciente a cuerpo a cuerpo).

## `combat/attack_bonuses.py` — Modificadores de tirada y daño base

- `_bonus_de_tamano(attacker, atk, rng)` — +1d4 de armas agrandadas por Enlarge/Reduce (solo FUE, no hechizos).
- `_bonus_de_rasgos(attacker, target, rango, crit, ctx, rng, log, atk)` — daño extra de rasgos (hoy: Martial Advantage de hobgoblin).
- `_piso_dados_rasgos(...)` — piso de dados de daño por rasgos (máximo gana).
- `_bonus_defensivo(target, attacker, rango, total, ca, ctx, rng)` — CA extra del defensor (hoy: Parry de hobgoblin warlord).
- `_renunciar_ventaja(attacker, atk, mode, ctx, rng)` — Rapid Strike (Samurai): renuncia a ventaja por ataque extra.
- `_actualizar_distancia(attacker, rango, log)` — atacante queda a distancia tras ataque a distancia.

## `combat/attack_damage.py` — Daño del golpe y efectos

### `daño_base_arma(attacker, target, atk, rango, *, crit, ctx, rng, log=None) -> int`

Daño bruto del arma antes de resistencias. Incluye: dados (con piso GWF si lo hay), mod de característica, bonus de tamaño, bonus de rasgos (Martial Advantage), mitigación de Enfeebling Arrow (mitad de daño mientras la marca vigente, solo armas no mágicas), bonus de reacción (Riposte/Commander's Strike, plano, no se duplica en crítico).

### Funciones internas (duck-typing sobre rasgos del atacante)

- `_dano_extra_de_rasgo(...)` — Psionic Strike (Psi Warrior): daño de fuerza extra tras impactar.
- `_wails_from_the_grave(...)` — Phantom: daño necrótico a segundo objetivo.
- `_dano_extra_de_arma(...)` — daño adicional del arma (tipo propio por entrada) + daño por condiciones del atacante (Marca del cazador, Favor divino).
- `_dano_de_asesino(...)` — Assassinate / Death Strike (Assassin): extra fijo y posible duplicado de todo el daño del ataque, antes de inmunidad/resistencia.

### `_resolver_dano_y_efectos(...)`

Aplica daño y efectos en orden original:
1. Daño base del arma.
2. Assassinate (extra fijo + duplicado).
3. Inmunidad/resistencia/vulnerabilidad (única fuente; incluye resistencia por estar petrificado y Warding Maneuver temporal).
4. Resistencia por marca del defensor (Protectoros Ancestrales: mitad si ataca a quien no es su marcador).
5. Parry (reducción de daño justo antes de aplicar).
6. `inflict_damage` — aplica el daño final (crit y rng viajan para rasgos como Undead Fortitude).
7. Wails from the Grave → Psionic Strike → daño adicional del arma.
8. `_efectos_de_impacto` y `_reaccion_si_procede` (Hellish Rebuke).

### `_tag_modificadores(raw, final, dt, target, *, magical=False)`

Etiqueta del log con lo que hicieron inmunidad/resistencia/vulnerabilidad. Derivado del resultado real de `apply_damage_modifiers` (refleja resistencia por estar petrificado).

## `combat/attack_defense.py` — Reacciones del bando defensor

- `_bando_del(target, ctx)` — target + sus aliados vivos del contexto (sin RNG).
- `_repetir_d20_del_bando(...)` — Runic Shield: primera repetición de d20 que el bando del defensor fuerza (una sola por ataque).
- `_redirigir_del_bando(...)` — Cloud Rune: bando del defensor cambia el objetivo (roll/total/crit no cambian, solo CA).

## `combat/attack_effects.py` — Riders y disparadores tras impacto

- **`_efectos_de_impacto(attacker, target, atk, rango, dmg, modifiers, ctx, rng, log, log_enabled)`** — riders de salvación/condición y disparadores tras el impacto.
- **`_apply_condition_riders(...)`** — aplica condiciones del ataque si el objetivo falla la salvación (o al impactar si no hay salvación). Soporta `repeat_save`.
- **`_trigger_after_being_hit(...)`** — rasgos del objetivo que reaccionan a ser golpeado (hoy: Heated Body del azer).
- **`_trigger_after_dealing_hit(...)`** — rasgos del atacante que reaccionan a impactar (hoy: Protectores Ancestrales, Mordisco de la Bestia) + `on_ally_weapon_hit` (Infused Strikes de Drakewarden) + Order's Wrath (Order Domain 17).
- **`_trigger_after_attack_roll(...)`** — rasgos del atacante tras su tirada (impacte o falle).
- **`_reaccion_si_procede(target, ctx)`** — reacción del objetivo al recibir daño (Hellish Rebuke).

## Convenciones y reglas

1. **`engine` consume, no es consumido por capas inferiores**: `core`, `model` y `rules` no importan de `engine`.
2. **Duck-typing sobre rasgos**: la mayoría de decisiones de combate (maniobras, redirecciones, repeticiones, bonificaciones) se resuelven consultando `getattr(rasgo, "<metodo>", None)` en los rasgos del atacante/objetivo. Sin rasgo que lo define, ni consulta ni RNG.
3. **Orden de RNG preservado**: el orden de llamadas a `roll_dice` / `roll_d20` es intencional y documentado; cambios aquí alteran la secuencia de resultados de Monte Carlo.
4. **Sin imports de `rules` en puntos de decisión clave**: `roll_initiative` y los hooks de ataque usan duck-typing para evitar ciclos; los rasgos aplican sus propios guards.
5. **Documentación en español**: docstrings y comentarios en español, UTF-8, `from __future__ import annotations`.

## Archivos relacionados

- `ARCHITECTURE.md` — reglas de capa y arquitectura general.
- `docs/core.md` — documentación de la capa `dnd_sim/core`.
- `docs/data.md` — documentación de la capa `dnd_sim/data`.
- `tests/motor/` — tests del motor de combate.
- `tools/dorado.py` — genera escenarios dorados usando `simulate`.
- `tools/verificar.py` — ejecuta arquitectura, suite, baseline, capas, dorado.

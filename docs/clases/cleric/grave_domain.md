# Grave Domain (Dominio de la Tumba, XGE 2014 / TCE 2021)

## Regla original (XGE p19 / TCE p34)

**Circle of Mortality (1 → sim nivel 3):** Al lanzar un hechizo que restaura PG a una criatura a 0 PG, usa el valor máximo de cada dado. Aprendes *spare the dying* (truco extra, no cuenta contra límite, alcance 30 pies, acción bonus).

**Eyes of the Grave (1 → sim nivel 3):** Acción, detectas no-muertos a 60 pies hasta fin de tu siguiente turno. Usos = max(1, mod SAB), recarga en descanso largo.

**Channel Divinity: Path to the Grave (2 → sim nivel 3):** Acción, maldices a una criatura a 30 pies hasta fin de tu siguiente turno. El siguiente impacto tuyo o de un aliado contra el maldito: vulnerabilidad a **todo el daño de ese ataque** (doble), luego termina la maldición.

**Sentinel at Death's Door (6):** Reacción ante un crítico contra ti o aliado a 30 pies → convierte en golpe normal, anula efectos de crítico. Usos = max(1, mod SAB), recarga en descanso largo.

**Keeper of Souls (17):** `on_creature_death` → enemigo muere a ≤60 pies, curas a ti o aliado (pick) PG = Dados de Golpe del enemigo. 1/turno, no si incapacitado.

**Domain Spells:**
- 3: bane, false life, gentle repose, ray of enfeeblement
- 5: revivify, vampiric touch
- 7: blight, death ward
- 9: antilife shell, raise dead

---

## Decisiones de simulación

1. **Sin posiciones:** "a ≤30/60 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
2. **Circle of Mortality:** En `after_spell_cast`, si `spell.heal` y objetivo `hp <= 0` → forzar `max_roll` en `HealEffect.amount`. *Spare the dying*: truco extra, acción bonus, alcance 30 ft, estabiliza (hp=1, quita UNCONSCIOUS, resetea death saves). Añadido a `caster.trucos` (no cuenta contra límite). Acción `SpareTheDyingAction` (bonus action).
3. **Eyes of the Grave:** Reserva de usos, acción que marca `detect_undead_until_round = ctx.round + 1`. **Sin efecto de combate** → test `..._es_dato_sin_efecto`.
4. **Path to the Grave:** Marca `path_to_the_grave_target` y `path_to_the_grave_until_round`. Hook `after_attack_roll`: si atacante es owner/aliado y objetivo == target maldito → añade vulnerabilidad temporal a **todos los tipos de daño del ataque** (main + extra_damage). Hook `after_dealing_hit`: limpia vulnerabilidades y maldición.
5. **Sentinel at Death's Door:** Hook `defensa_ante_ataque` (como Warding Flare). Si `total >= ca + 10` (heurística crítico) y objetivo es owner/aliado → `pick` ("no"/"sí"), "sí" gasta uso + reacción, devuelve `cancel_crit=True` → motor pone `is_crit = False` antes de resolver efectos post-impacto.
6. **Keeper of Souls:** Hook `on_creature_death`. Si `muerto.hostile` y `not owner.incapacitated` y `not used_this_turn` → `pick` entre owner + aliados vivos, cura `muerto.hit_dice` PG, `used_this_turn = True`.
7. **Hechizos de dominio:**
   - **bane, false-life, ray-of-enfeeblement, vampiric-touch, blight, death-ward, antilife-shell:** Fixtures existen. Soporte parcial/completo en parser/acciones.
   - **gentle repose, revivify, raise dead:** Filtrados (fuera de combate / utilidad).
   - **antilife-shell:** Filtrado (requiere posiciones) → TODO.
8. **Hit Dice:** Añadido `hit_dice: int` a `Combatant`/`Monster` en `loader.py` (parsea "11d10+22" → 11).

---

## DUDAS DE REGLA

1. **Circle of Mortality + Spare the Dying:** *Spare the dying* en 5e estabiliza (no cura PG). En sim, criatura a 0 PG está `UNCONSCIOUS` y hace death saves. **Dejado en TODO:** implementar como acción bonus que pone `hp = 1`, quita `UNCONSCIOUS`, resetea death saves.
2. **Eyes of the Grave:** Sin posiciones, "detectar no-muertos" no da ventaja mecánica. **Confirmado: dato sin efecto + test congelado.**
3. **Path to the Grave — vulnerabilidad:** "all of that attack's damage" = daño total (incluyendo dados extra de Divine Strike, Sneak Attack, extra_damage del ataque). **Implementado:** vulnerabilidad a todos los tipos de daño del ataque (main + extra_damage).
4. **Sentinel at Death's Door — "efectos de crítico cancelados":** En sim, crítico = `is_crit = True` en `AttackResult`. Efectos que chequean `is_crit` deben ignorarse. **Implementado:** hook devuelve `cancel_crit=True` → motor pone `is_crit = False`.
5. **Keeper of Souls — Hit Dice del enemigo:** `Monster` no tenía `hit_dice`. **Añadido** `hit_dice: int` a `Combatant`/`Monster` en `loader.py` (parsea "11d10+22" → 11).
6. **Bane — dado negativo (-1d4):** `AttackModifiers`/`SaveModifiers` tienen `dice_bonus: str` (para Bless +1d4). **Soportado:** parser `roll_dice("-1d4", rng)` → negativo, restar al total.
7. **Ray of Enfeeblement — "half damage from weapon attacks":** Implementado daño 2d8 necrótico + save CON (éxito = mitad). **Integrado:** factory custom en `spell_action` para `ray-of-enfeeblement` crea `RayOfEnfeeblementAction` con trait `_RayOfEnfeeblementTrait` (`modify_incoming_damage`) → half weapon damage en fallo de save.

8. **Vampiric Touch — ataque hechizo melee, 3d6 necrótico, cura mitad:** Implementado via hook `after_dealing_hit` en `GraveFeatures`. Detecta ataque `Vampiric Touch` y cura al lanzador `damage // 2`. No concentra, instantáneo. Upcast +1d6/slot sobre 3.

9. **Blight — save CON, 8d8 necrótico:** Implementado como `SpellStateAction` genérico (`kind="save"`). Daño 8d8 necrótico, save CON (éxito = mitad). Upcast +1d8 por nivel sobre 4. No concentra, instantáneo.

10. **Death Ward — protege contra muerte:** Implementado en `DeathWardAction` con trait `on_reduced_to_zero_hp` → 1 PG. Integración completa en parser via factory custom en `spell_action` (kind="utility"). Acción creada por parser, trait `has_death_ward` + hook `on_reduced_to_zero_hp` → 1 PG, consume ward.
8. **Antilife Shell:** Requiere posiciones (emanación 10 pies, enemigos no pueden entrar). **Filtrado, dato sin efecto → TODO.**
9. **Circle of Mortality + Supreme Healing (Life):** Life Domain ya tiene `supreme_healing` flag que usa `max_roll` en `HealEffect.amount`. Circle of Mortality solo aplica a **objetivo a 0 PG**. **No chocan:** Circle of Mortality fuerza max roll solo si objetivo `hp <= 0`; Supreme Healing fuerza max roll siempre (nivel 17+).
10. **Domain Spells nivel 9 vs 17:** XGE lista antilife shell / raise dead en "9th" (nivel de hechizo 5). En sim, dominios PHB usan claves 3, 5, 7, 9 (nivel Clérigo). **Decidido: clave 9** (consistente con Forge/Light/Life).

---

## Tests

Archivo: `tests/clases/test_grave_domain.py`

- **Esqueleto:** tabla de hechizos, nivel mínimo, registro, hechizos preparados, reset, on_turn_start, fachada.
- **Circle of Mortality:** flag nivel 3, max roll objetivo a 0 PG, roll normal objetivo sano.
- **Eyes of the Grave:** dato sin efecto, sin usos no se ofrece, incapacitado no se ofrece.
- **Path to the Grave:** gasta Canalizar Divinidad, vulnerabilidad duplica daño.
- **Sentinel at Death's Door:** requiere nivel 6, usos = mod SAB, convierte crítico en normal, sin reacción no se ofrece.
- **Keeper of Souls:** requiere nivel 17, cura al morir enemigo = hit_dice, 1/turno, no si incapacitado.
- **Spare the Dying:** truco en caster.trucos, acción bonus estabiliza (hp=1), sin elegibles no se ofrece.
- **Ray of Enfeeblement:** pick 1 enemigo, daño 2d8 + save CON (mitad si pasa), concentración 10r.
- **Vampiric Touch:** ataque melee 3d6 necrótico, cura mitad del daño, upcast +1d6/slot, no cura en fallo.
- **Blight:** pick 1 enemigo, daño 8d8 necrótico + save CON (mitad si pasa), upcast +1d8/slot.
- **Death Ward:** se prepara correctamente (acción custom no integrada en parser). TODO: integrar DeathWardAction.
- **Fachada:** exporta GraveFeatures y apply_grave.

---

## Archivos modificados/creados

### Nuevos
- `dnd_sim/rules/classes/cleric/subclasses/grave.py` — `GraveFeatures` + `apply_grave` + `SpareTheDyingAction` + `after_dealing_hit` (Vampiric Touch)
- `tests/fixtures/spells/vampiric-touch.json`, `blight.json`
- `tests/clases/test_grave_domain.py` — 39 tests (incl. 3 Spare the Dying, 2 Vampiric Touch, 4 Blight)
- `docs/clases/grave_domain.md` — este documento

### Modificados
- `dnd_sim/core/classes/cleric.py` — `GRAVE_DOMAIN_SPELLS`
- `dnd_sim/core/classes/__init__.py` — exporta `GRAVE_DOMAIN_SPELLS`
- `dnd_sim/rules/classes/cleric/subclasses/__init__.py` — registra GraveFeatures, apply_grave
- `dnd_sim/rules/classes/cleric/__init__.py` — ClassDef + subclass "grave" + exports
- `dnd_sim/__init__.py` — fachada exporta GraveFeatures, apply_grave
- `dnd_sim/rules/spells/effects.py` — `HealEffect.amount` acepta `target` para Circle of Mortality
- `dnd_sim/rules/spells/actions.py` — `HealAction`/`MultiTargetHealAction` pasan `target` a `amount`
- `dnd_sim/model/combatant.py` — `hit_dice: int` en `Combatant`
- `dnd_sim/data/loader.py` — parsea `hit_dice` de la API

---

## Verificación

```bash
# Tests de la subclase
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/test_grave_domain.py -v

# Suite completa
.venv/Scripts/python.exe -m pytest --tb=short

# Arquitectura y capas
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido
# OK arquitectura
# OK recuento — 2761 (baseline 2735)
# OK capas
# FALLA dorado — exit 1 (bug pre-existente KeyError: 'Barbaro' en tools/dorado.py)
# OK dorado datos
# OK mapa
# OK puntos
```

---

## Pendientes (TODO.md)

- [ ] Spare the dying (Circle of Mortality): implementar como acción bonus
- [ ] Ray of Enfeeblement: implementar acción de hechizo (saves CON, Desventaja en ataques de arma)
- [ ] Vampiric Touch: implementar acción de hechizo (ataque hechizo, 3d6 necrótico, cura mitad)
- [ ] Blight: implementar acción de hechizo (save CON, 8d8 necrótico)
- [ ] Death Ward: implementar (8 horas, al bajar a 0 PG → 1 PG via `on_reduced_to_zero_hp`)
- [ ] Antilife Shell: filtrado (posiciones) → TODO
- [ ] Gentle Repose, Revivify, Raise Dead: filtrados (utilidad/fuera de combate)
- [ ] Escenario dorado `subclase_cleric_grave_17` (nivel 17; Grave + aliado campeón + lanzador aliado vs gladiador + ogros + undead)
- [ ] Actualizar `ARCHITECTURE.md` (tabla paquetes, lista subclases)
- [ ] Actualizar `AGENTS.md` §6 (subclases Cleric: Life, Light, Arcana, Forge, **Grave** = 5)
- [ ] `python tools/mapa.py`, `python tools/estado.py`, `graphify update .`
- [ ] Commit: `O40i: cierre de Grave Domain`
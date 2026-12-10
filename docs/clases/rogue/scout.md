# Scout (Pícaro, Xanathar's Guide to Everything)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
No existe versión 2024 del Scout; el texto autoritativo es el de XGE.

Código: `dnd_sim/rules/classes/rogue/subclasses/scout.py`.
Registro: `ROGUE_CLASS.subclasses["scout"]`.
Tests: `tests/clases/rogue/test_scout*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Skirmisher | Dato sin efecto: no hay movimiento ni posiciones. |
| 3 | Survivalist | Competencia y Expertise en Naturaleza y Supervivencia. |
| 9 | Superior Mobility | Dato sin efecto: no se modifica la Velocidad. |
| 13 | Ambush Master | Ventaja en iniciativa y marca de Ventaja contra el primer objetivo. |
| 17 | Sudden Strike | Ataque adicional y segundo Sneak Attack contra otro objetivo. |

## Skirmisher (3)

Dato sin efecto. El motor tiene un `ataque_de_oportunidad` abstracto
(Cavalier, Hold the Line), pero no hay movimiento ni posiciones que
Skirmisher pueda alterar. No se conecta y queda anotado en TODO.md.

## Survivalist (3)

`apply_scout` añade competencia y Expertise en `nature` y `survival`
directamente a `skill_proficiencies` y `skill_expertise`. Es una
concesión, no una elección: no consume los cupos de Expertise del
Pícaro, no se limita a su lista de habilidades y no duplica nada si el
PJ ya era competente o experto. Reliable Talent se aplica por ser
competente. Sin Scout no cambia ninguna habilidad.

## Superior Mobility (9)

Dato sin efecto. `superior_mobility_bonus(nivel)` devuelve 10 desde el
nivel 9, pero no se modifica la Velocidad del PJ porque el simulador no
usa movimiento.

## Ambush Master (13)

- Ventaja en iniciativa mediante `ventaja_iniciativa`, el mismo hook
  que Assassinate y Feral Instinct. Solo el Scout consume esa tirada.
- La primera criatura a la que el Scout impacta con una tirada de ataque
  en la ronda 1 queda marcada. Vale cualquier ataque, incluidos los de
  oportunidad y los de 0 daño. Una sola marca por combate; si no impacta
  en la ronda 1, no hay marca.
- La marca vive en el objetivo (`target.state.ambush_master`) y la leen
  los modificadores de ataque de cualquier atacante: añade «Ambush
  Master» a las ventajas. Se cancela con Desventaja por las reglas
  normales. Si un aliado Rogue ataca con esa Ventaja, su Sneak Attack se
  activa por su regla normal.
- Expira al inicio del siguiente turno del Scout, si el Scout muere o en
  `reset()`.

## Sudden Strike (17)

`SuddenStrikeAction` («Golpe Repentino») es una acción adicional que solo
añade `apply_scout` a nivel 17.

- Se ofrece si el Scout usó la acción de Atacar este turno, la acción
  adicional está libre y hay al menos un enemigo válido. El flag
  `ctx.attacked_this_turn` se marca solo con `ActionType.ACTION`.
- Ejecuta un ataque con arma adicional reutilizando `WeaponAttackAction`
  como acción adicional: misma elección uniforme de arma y objetivo.
  Cuenta para Sneak Attack, Cunning Strike, maestrías y Ambush Master.
- El límite normal de Sneak Attack una vez por turno se mantiene. El
  ataque de Sudden Strike puede usar otro Sneak Attack si el objetivo no
  ha recibido ya Sneak Attack este turno. Se registran los objetivos en
  `RogueFeatures.sneak_targets_this_turn`, se reinicia al inicio del
  turno de cualquier criatura y se consulta con el hook
  `permite_sneak_extra`. Las condiciones normales (arma Finesse o a
  distancia, Ventaja o aliado, sin Desventaja) se exigen también.
- Rogue base y las demás subclases no cambian.

## Alta

```python
apply_rogue(pj, level=17)
apply_scout(pj, level=17)
# o, equivalente:
apply_class(pj, "rogue", "scout", level=17)
```

`apply_scout` exige `RogueFeatures` y nivel >= 3, con los mismos
errores y mensajes que las demás subclases del Pícaro. No consume RNG al
crear el rasgo.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_scout` con el nivel de la
plantilla del Pícaro. Añade además `subclase_rogue_scout_17` (nivel 17,
gladiador, ogro y un campeón aliado): dos enemigos y un aliado para
Ambush Master y Sudden Strike. Los escenarios anteriores no cambian.

## DUDAS DE REGLA

Sin entradas.

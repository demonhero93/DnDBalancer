# Inquisitive (Pícaro, Xanathar's Guide to Everything)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
No existe versión 2024 del Inquisitive; el texto autoritativo es el de
XGE. Su Sneak Attack es compatible con «sin Ventaja».

Código: `dnd_sim/rules/classes/rogue/subclasses/inquisitive.py`.
Registro: `ROGUE_CLASS.subclasses["inquisitive"]`.
Tests: `tests/clases/rogue/test_inquisitive*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Ear for Deceit | Dato sin efecto: no hay mentiras que detectar. NO se aplica a Insightful Fighting. |
| 3 | Eye for Detail | Dato sin efecto: no hay criaturas/objetos ocultos ni pistas. |
| 3 | Insightful Fighting | Acción adicional, prueba enfrentada y marca. |
| 9 | Steady Eye | Ventaja en Percepción e Investigación. |
| 13 | Unerring Eye | Dato sin efecto; usos `max(1, mod SAB)` en `unerring_eye_uses`. |
| 17 | Eye for Weakness | +3d6 al Sneak Attack contra el objetivo marcado. |

## Insightful Fighting (3)

`InsightfulFightingAction` es una acción adicional que solo se añade al
PJ al aplicar la subclase (el Pícaro base y el Assassin no la tienen).

- Elegible solo con al menos un enemigo vivo, visible (el Pícaro no está
  Cegado y el objetivo no está Invisible), no Incapacitated y distinto de
  la marca vigente.
- Uso opcional con `pick("no", "si")`, como las demás acciones del
  Pícaro; objetivo con `pick` uniforme. Con una sola opción no se consume
  RNG.
- Prueba enfrentada: Sabiduría (Intuición) del Pícaro contra Carisma
  (Engaño) del objetivo. Se reutiliza `skill_check`: la prueba del
  objetivo fija la CD y la del Pícaro se tira con `total > objetivo`
  (empate = fallo). Reliable Talent, Stroke of Luck y Guía se aplican
  por el camino normal.
- Fallar gasta la acción adicional y no cambia la marca.
- Ganar marca al objetivo 10 rondas (1 minuto). La marca se sustituye
  solo con otro éxito, se borra si el objetivo muere o expira, y
  `reset()` la limpia entre combates.
- Efecto: tercer supuesto de Sneak Attack en `extra_attack_damage`,
  mediante el duck-typing `marca_permite_sneak`. No anula la Desventaja
  y mantiene el límite de una vez por turno. Ventaja o aliado cercano
  siguen funcionando como antes.

La duración se mide por ronda de combate (`marca_hasta = ronda + 9`), no
con una `ConditionInstance`: la marca no impone ningún estado visible.

## Steady Eye (9)

`modify_check_modifiers` añade Ventaja solo en las pruebas de habilidad
`perception` e `investigation`. «No moverse más de la mitad de la
Velocidad» siempre se cumple porque el modelo no tiene movimiento.

En combate nada dispara estas pruebas: el efecto se comprueba llamando
directamente a `check_modifiers` o `skill_check`. No afecta a ataques ni
salvaciones.

## Unerring Eye (13)

Sin ilusiones ni cambiaformas detectables en el modelo. Se conserva el
dato y la función pura `unerring_eye_uses(wis_mod) = max(1, wis_mod)`.

## Eye for Weakness (17)

Cuando el Sneak Attack de ese ataque se aplica contra el objetivo
marcado, se suman 3d6 aparte del pool:

- se añaden después de restar los dados que paga Cunning Strike;
- no se pueden sacrificar para pagar costes;
- no cuentan para el límite de efectos ni de coste;
- se duplican en crítico;
- si el pool queda a cero por los costes, el 3d6 sigue aplicándose;
- sin marca, sin Sneak Attack o por debajo del nivel 17 no se tira nada.

Se engancha con el duck-typing `dano_ojo_debilidad` en
`RogueFeatures.extra_attack_damage`.

## Alta

```python
apply_rogue(pj, level=9)
apply_inquisitive(pj, level=9)
# o, equivalente:
apply_class(pj, "rogue", "inquisitive", level=9)
```

`apply_inquisitive` exige `RogueFeatures` y nivel >= 3, con los mismos
errores que `apply_assassin`. No concede competencias: Intuición,
Percepción, Investigación y Expertise vienen de `apply_rogue`.

## Escenario dorado

`tools/dorado.py` añade `subclase_rogue_inquisitive_17` (nivel 17,
gladiador) además del escenario automático de registro. Cubre la marca y
Eye for Weakness. Los escenarios previos no cambian.

## DUDAS DE REGLA

Sin entradas.

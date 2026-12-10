# Thief (Pícaro, PHB 2024)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
El texto autoritativo es el del PHB 2024; las notas de XGE se usan solo
para contrastar los rasgos que no cambiaron.

Código: `dnd_sim/rules/classes/rogue/subclasses/thief.py`.
Registro: `ROGUE_CLASS.subclasses["thief"]`.
Tests: `tests/clases/rogue/test_thief*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Fast Hands | Dato sin efecto: no hay cerraduras, trampas, bolsillos ni objetos mágicos. |
| 3 | Second-Story Work | Dato sin efecto: no hay movimiento ni posiciones. |
| 9 | Supreme Sneak | Opción Golpe Furtivo (Stealth Attack) de Cunning Strike. |
| 13 | Use Magic Device | Dato sin efecto: no hay objetos mágicos ni pergaminos. |
| 17 | Thief's Reflexes | Segundo turno completo en la ronda 1 a iniciativa -10. |

## Fast Hands (3)

Dato sin efecto. El simulador no modela cerraduras, trampas, bolsillos ni
objetos mágicos, así que no hay una acción adicional que ofrecer. No se
crea ninguna acción ni se consume RNG.

## Second-Story Work (3)

Dato sin efecto. No hay movimiento, trepa ni salto; no se modifica
ninguna Velocidad ni distancia.

## Supreme Sneak (9) — Golpe Furtivo (Stealth Attack)

Opción adicional de Cunning Strike, disponible solo para el Thief:

- **Requisitos**: Pícaro con Cunning Strike (nivel >= 5), Thief de nivel
  >= 9 y el atacante Invisible por la acción Esconderse. La invisibilidad
  de Psychic Veil u otras fuentes no habilita la opción.
- **Coste**: 1d6 del pool de Sneak Attack, como las demás opciones. Cuenta
  para el límite de efectos de Cunning Strike y puede combinarse con otro
  efecto desde el nivel 11.
- **Resolución**: al elegirse, se hace un `pick` uniforme entre «con
  cobertura» y «sin cobertura» (el simulador no tiene posiciones).
  - Con cobertura: se conserva exactamente la instancia de Invisible del
    Esconderse, con su duración original.
  - Sin cobertura: se retira esa instancia tras el ataque.
- Se resuelve justo después del daño e **incluso si el objetivo muere**,
  porque el efecto afecta al atacante y no al objetivo.
- La invisibilidad de Esconderse se distingue de las demás por una marca
  interna `origen = "hide"` en su instancia de condición. Sin la marca,
  la opción no se ofrece.

La versión 2024 no da Ventaja en pruebas de Sigilo; no se añade ningún
bono a Esconderse.

## Use Magic Device (13)

Dato sin efecto. El simulador no tiene objetos mágicos, cargas de objeto
ni pergaminos que usar, así que no se ofrece ninguna acción. No se
inventa un límite de sintonización sin uso real.

## Thief's Reflexes (17)

En la **primera ronda** el Thief juega dos turnos:

- El primero, en su iniciativa normal, sin cambios.
- El segundo, completo, a iniciativa - 10. Se ordena con el mismo
  desempate que la iniciativa normal: `(iniciativa, Destreza)`
  descendente.
- El segundo turno es un turno normal: reinicia acción, acción adicional
  y reacción; dispara los ganchos de inicio y fin de turno; permite un
  Sneak Attack nuevo porque el límite por turno se reinicia; procesa
  salvaciones de fin de turno y duraciones «hasta el inicio de tu
  siguiente turno».
- `ctx.round` sigue siendo 1. No se reutiliza la cola de turnos extra de
  Strength Before Death.
- La segunda entrada NO cuenta como «primer turno» para Assassinate ni
  altera Ambush Master u otros rasgos de primera ronda.
- Desde la ronda 2 el orden es el normal. Sin un Thief de nivel 17 vivo,
  el orden, el comportamiento y el RNG son idénticos a antes.
- Si el Thief muere o queda Incapacitated antes del segundo turno, el
  motor lo trata como cualquier turno: se salta o se corta el combate.

## Datos sin efecto

- **Fast Hands**: sin cerraduras, trampas, bolsillos ni objetos mágicos.
- **Second-Story Work**: sin movimiento, trepa ni salto.
- **Use Magic Device**: sin objetos mágicos, cargas ni pergaminos.
- **Sordera para Panache/condiciones**: no aplica aquí; el modelo no
  tiene `Condition.DEAFENED`.

## Alta

```python
apply_rogue(pj, level=17)
apply_thief(pj, level=17)
# o, equivalente:
apply_class(pj, "rogue", "thief", level=17)
```

`apply_thief` exige `RogueFeatures` y nivel >= 3, con los mismos errores
y mensajes que las demás subclases del Pícaro. No impone competencias ni
consume RNG al crearse.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_thief` con el nivel de la
plantilla del Pícaro. Añade `subclase_rogue_thief_17` (nivel 17,
gladiador, ogro y un campeón aliado): dos enemigos y un aliado para
ejercitar la cobertura de Golpe Furtivo y el segundo turno de Thief's
Reflexes. Los escenarios anteriores no cambian.

## DUDAS DE REGLA

Estos detalles se han fijado sin consultar el libro; se implementan así y
se revisarán si el mantenedor aporta el texto exacto:

1. **Golpe Furtivo con el objetivo muerto**: se resuelve igualmente, porque
   el efecto protege al atacante y no depende de que el objetivo siga vivo.
2. **Cobertura 50/50**: el simulador no modela posiciones ni coberturas, así
   que se decide con un `pick` uniforme entre «con cobertura» y «sin
   cobertura» solo cuando la opción se elige.
3. **Origen de la invisibilidad**: solo la acción Esconderse marca
   `origen = "hide"`; Psychic Veil y otras fuentes no habilitan Golpe
   Furtivo.
4. **Desempate de Thief's Reflexes**: se usa `(iniciativa, Destreza)`
   descendente, el mismo criterio que `roll_initiative`.
5. **Cláusula de sorpresa de 2014**: la versión 2024 no la incluye; no se
   implementa ningún turno extra por sorpresa.

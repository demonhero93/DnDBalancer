# Phantom (Pícaro, Tasha's Cauldron of Everything)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
No existe versión 2024 del Phantom; el texto autoritativo es el de TCE.

Código: `dnd_sim/rules/classes/rogue/subclasses/phantom.py`.
Registro: `ROGUE_CLASS.subclasses["phantom"]`.
Tests: `tests/clases/rogue/test_phantom*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Whispers of the Dead | Dato sin efecto: no hay descansos ni competencias temporales. |
| 3 | Wails from the Grave | Daño necrótico al segundo objetivo tras el Sneak Attack. |
| 9 | Tokens of the Departed | Trinkets por muertes, ventaja en CON y Wails gratis. |
| 13 | Ghost Walk | Acción adicional espectral con Desventaja a los ataques recibidos. |
| 17 | Death's Friend | Wails también al primer objetivo y trinket inicial. |

## Whispers of the Dead (3)

Dato sin efecto. El simulador no tiene descansos entre combates ni
competencias temporales; el rasgo se expone en la ficha y no se ofrece
como acción ni entra en ningún `pick`.

## Wails from the Grave (3)

Se evalúa justo después del daño principal del ataque, solo si ese ataque
aplicó Sneak Attack (`RogueFeatures.sneak_aplicado`) y es el turno del
Phantom. No se recalcula el Sneak Attack.

- El segundo objetivo debe estar vivo, ser enemigo del Phantom, distinto
  del primero y visible (el Phantom no está Cegado y el objetivo no está
  Invisible). Los 30 pies se consideran siempre cumplidos.
- Sin segundo objetivo no se ofrece Wails ni se consume RNG.
- Opciones elegibles, con `pick` uniforme: «sin Wails», gastar un uso y,
  desde nivel 9, destruir un trinket. Después se elige el segundo
  objetivo con `pick` uniforme.
- Usos = bono de competencia, llenos al empezar cada combate (`reset()`).
- Daño: mitad de los dados de Sneak Attack (redondeo hacia arriba), en
  `d6` de necrótico, sin modificadores, sin tirada de ataque, sin
  salvación y sin duplicarse en crítico. Se aplican resistencia,
  vulnerabilidad e inmunidad del objetivo; los PV temporales siguen el
  cauce normal de `inflict_damage`.
- Orden: daño del Sneak Attack, Wails (incluido Death's Friend), daño
  extra del arma y después Cunning Strike. Así Knock Out no se deshace
  con el necrótico de Death's Friend.
- Help para pruebas de característica no existe aquí: Wails solo hace
  daño.

## Tokens of the Departed (9)

Cada criatura distinta del Phantom que muera a su vista permite crear un
trinket con la reacción. Los 30 pies, la mano libre y llevar los trinkets
se consideran siempre ciertos.

- Solo se ofrece si el Phantom está vivo, no Incapacitated, tiene la
  reacción libre y no ha alcanzado el máximo (bono de competencia).
- La decisión de usar la reacción es un `pick` uniforme «no»/«sí». Al
  usarla se incrementa el contador y se gasta la reacción. Si no se usa,
  no se crea nada.
- El aviso de muerte es un hook mínimo `on_creature_death` del motor; sin
  rasgos que lo implementen no hay RNG.
- Con al menos un trinket, `modify_save_modifiers` añade Ventaja a las
  salvaciones de Constitución. La Ventaja en salvaciones de muerte es
  dato sin efecto: el simulador no las modela.
- Destruir un trinket permite usar Wails sin gastar un uso (nivel 9).
- La pregunta al espíritu es dato sin efecto: no se ofrece como acción
  ni en ningún `pick`.

## Ghost Walk (13)

`GhostWalkAction` («Caminar Fantasmal») es una acción adicional que solo
añade `apply_phantom` a nivel 13 o superior.

- Se ofrece si no está activa y queda el uso libre del descanso largo o
  al menos un trinket. El uso libre se gasta primero; no hay `pick` para
  elegir la ruta.
- Dura 10 minutos (100 rondas) medidas con `ctx.round`. Termina al
  cumplirse la duración, al quedar el Phantom Incapacitated o al morir;
  no hay forma voluntaria de terminarla. `reset()` la limpia.
- Mientras está activa, `grant_attack_modifiers` añade Desventaja a los
  ataques contra el Phantom. Es el mismo cauce que Elusive y se cancela
  con Ventaja por las reglas normales.
- Volar 10 pies, atravesar criaturas u objetos y el 1d10 de fuerza al
  terminar dentro de uno son dato sin efecto: no hay posiciones ni
  movimiento.

## Death's Friend (17)

- El mismo resultado de Wails se aplica también al primer objetivo, con
  su propia resistencia, vulnerabilidad o inmunidad. No se vuelve a
  tirar y no se duplica en crítico.
- El Phantom empieza cada combate con al menos un trinket si no tiene
  ninguno (`reset()` y creación del rasgo).

## Alta

```python
apply_rogue(pj, level=17)
apply_phantom(pj, level=17)
# o, equivalente:
apply_class(pj, "rogue", "phantom", level=17)
```

`apply_phantom` exige `RogueFeatures` y nivel >= 3, con los mismos
errores y mensajes que las demás subclases del Pícaro. No concede
competencias de habilidad ni consume RNG al crear el rasgo.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_phantom` con el nivel de la
plantilla del Pícaro. Añade además `subclase_rogue_phantom_17` (nivel 17,
gladiador y ogro): el segundo enemigo da objetivo a Wails y las muertes
permiten crear trinkets. Los escenarios anteriores no cambian.

## DUDAS DE REGLA

Sin entradas.

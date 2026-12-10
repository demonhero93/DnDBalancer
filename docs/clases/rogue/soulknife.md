# Soulknife (Pícaro, PHB 2024)

Sexta subclase real del Pícaro. Se implementa con el texto del PHB 2024
sobre el Pícaro 2024 del simulador; no se usa el texto de TCE.

Código: `dnd_sim/rules/classes/rogue/subclasses/soulknife.py`.
Registro: `ROGUE_CLASS.subclasses["soulknife"]`.
Tests: `tests/clases/rogue/test_soulknife*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Psionic Power | Dados psiónicos por combate. |
| 3 | Psychic Blades | Hoja psíquica como arma y ataque adicional con 1d4. |
| 3 | Psi-Bolstered Knack | Dado a una prueba de habilidad fallida. |
| 3 | Psychic Whispers | Dato sin efecto. |
| 9 | Soul Blades | Homing Strikes; Psychic Teleportation es dato sin efecto. |
| 13 | Psychic Veil | Acción de Magia que aplica Invisible. |
| 17 | Rend Mind | Stunned tras el Sneak Attack con la hoja. |

## Dados psiónicos

Reutilizan la tabla pura del Psi Warrior:
`psionic_dice_count(level)` y `psionic_die_sides(level)` de
`dnd_sim/core/classes/fighter.py`. Número: 4 en niveles 3-4, 6 en 5-8,
8 en 9-12, 10 en 13-16 y 12 en 17+. Tamaño: d6 en 3-4, d8 en 5-10, d10
en 11-16 y d12 en 17+. Empiezan llenos en cada combate y `reset()` los
restaura; los descansos no se modelan.

## Psychic Blades (3)

La hoja psíquica es un `Attack` dinámico que solo añade `apply_soulknife`
a `pj.dynamic_weapons`: arma simple, mágica, con Finesse y Thrown (el
motor la trata como `MELEE_OR_RANGED`, igual que otras armas arrojadizas),
1d6 psíquico y el modificador de Destreza. Entra en la elección uniforme
de arma de la acción de Atacar junto a las armas de la ficha. Sin otras
armas, es la única y no consume RNG.

La hoja adicional es `PsychicBladeBonusAction` («Hoja Psíquica
Adicional»), acción adicional añadida solo por el Soulknife. Se ofrece si
este turno ya se atacó con la hoja, la acción adicional está libre y hay
un enemigo válido; el objetivo se elige con `pick` uniforme de la política
vigente. Inflige 1d4 + modificador y pasa por `attack_roll`, así que
cuenta para Sneak Attack, Cunning Strike, maestrías y marcas. El flag de
ataque con la hoja vive en el contexto del turno y lo pone
`after_attack_roll`.

Los ataques de oportunidad no se modelan como ataques con elección de
arma; no hay nada que enganchar. Queda anotado en TODO.md.

## Psi-Bolstered Knack (3)

Enganche `after_failed_check`. Solo para pruebas de habilidad en las que
el Soulknife es competente (las pruebas de herramienta no se modelan). Si
quedan dados, `pick` uniforme «no»/«sí»; el dado se tira y se suma al
total. Solo se gasta si la prueba pasa a superarse. Sin competencia o sin
dados no se ofrece y no hay RNG.

## Homing Strikes (9)

Tras fallar una tirada de ataque con la hoja psíquica, si quedan dados,
`pick` uniforme «no»/«sí». El dado se suma a la tirada; un 1 natural sigue
fallando siempre. Solo se gasta si convierte el fallo en impacto y hay un
único intento por ataque. No se ofrece con otras armas.

## Psychic Veil (13)

`PsychicVeilAction` («Velo Psíquico») es una acción principal que compite
por `pick` uniforme con las demás. Se ofrece si el Soulknife no está ya
Invisible y queda el uso gratuito del combate o al menos un dado. El uso
gratuito se gasta primero; solo después se paga un dado. Aplica la
condición Invisible existente durante 600 rondas (una hora aproximada) y
la distingue con `_veil_activa` para no romper un Esconderse previo.
Termina al infligir daño con un ataque; `reset()` la limpia.

## Rend Mind (17)

Se evalúa después de Cunning Strike, porque el hook `after_dealing_hit`
del Soulknife corre después del de `RogueFeatures`. Solo con daño de Sneak
Attack en ese mismo ataque y con la hoja psíquica; el contexto lleva
`sneak_en_este_ataque` para no confundirlo con un Sneak anterior del
turno.

Opciones elegibles con `pick` uniforme: «no»; «gratis» si queda el uso
del combate; «dados» si hay al menos 3 dados. La CD es 8 + modificador de
Destreza + competencia. El objetivo hace una salvación de Sabiduría con la
infraestructura normal (Respuesta legendaria y Resistencia a la magia
incluidas). Si falla, queda Stunned 10 rondas y repite la salvación al
final de cada uno de sus turnos. El recurso se gasta al elegir la opción,
aunque la salvación tenga éxito.

## Datos sin efecto

- **Psychic Whispers**: no hay telepatía ni duraciones fuera de combate.
- **Psychic Teleportation**: no hay posiciones.
- **Mano libre**: se considera siempre cumplida.
- **Duración de una hora de Psychic Veil**: se aproxima a 600 rondas; no
  llega a importar en combate.
- **Pruebas de herramienta de Psi-Bolstered Knack**: el modelo solo tiene
  pruebas de habilidad; no se ofrecen.

## Alta

```python
apply_rogue(pj, level=17)
apply_soulknife(pj, level=17)
# o, equivalente:
apply_class(pj, "rogue", "soulknife", level=17)
```

`apply_soulknife` exige `RogueFeatures` y nivel >= 3, con los mismos
errores y mensajes que las demás subclases. No impone competencias ni
consume RNG al crearse.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_soulknife` con el nivel de la
plantilla del Pícaro. Añade `subclase_rogue_soulknife_17` (nivel 17,
gladiador, ogro y un campeón aliado): el segundo enemigo da objetivo a
Wails y a los ataques, y el aliado permite el Sneak Attack posicional. Los
escenarios anteriores no cambian.

## DUDAS DE REGLA

Estos detalles se han fijado sin consultar el libro; se implementan así y
se revisarán si el mantenedor aporta el texto exacto:

1. **Final anticipado de Psychic Veil**: termina al infligir daño o al
   forzar una salvación. El simulador solo engancha el daño; los efectos
   del Soulknife que fuerzan salvación ya infligen daño en el mismo
   ataque, así que no se añade un segundo desencadenante.
2. **CD y salvación de Rend Mind**: CD 8 + modificador de Destreza +
   competencia, salvación de Sabiduría, repetición al final de cada turno
   del objetivo.
3. **Gasto condicionado del dado de Psi-Bolstered Knack**: el dado solo se
   gasta si el total supera la CD; un fallo que sigue fallando no lo
   consume.
4. **Daño de la hoja adicional**: 1d4 + modificador de característica,
   igual que la hoja principal cambia 1d6 por 1d4.

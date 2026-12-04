# Swashbuckler (Pícaro, Xanathar's Guide to Everything)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
No existe versión 2024 de este arquetipo en el material usado; el texto
autoritativo es el de XGE (2014). La versión de D&D: World of Warcraft
(nov 2026) no se implementa y queda anotada en `TODO.md`.

Código: `dnd_sim/rules/classes/rogue/subclasses/swashbuckler.py`.
Registro: `ROGUE_CLASS.subclasses["swashbuckler"]`.
Tests: `tests/clases/rogue/test_swashbuckler*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Fancy Footwork | Dato sin efecto: no hay movimiento ni posiciones. |
| 3 | Rakish Audacity | Carisma (nunca negativo) a Iniciativa y Sneak Attack «a solas». |
| 9 | Panache | Acción principal: marca con desventaja y terminaciones. |
| 13 | Elegant Maneuver | Dato sin efecto: no hay pruebas encadenadas a la acción adicional. |
| 17 | Master Duelist | Repite un fallo con Ventaja, un uso por combate. |

## Fancy Footwork (3)

Dato sin efecto. El motor tiene un `ataque_de_oportunidad` abstracto
(Cavalier, Hold the Line), pero no hay movimiento ni posiciones que Fancy
Footwork pueda alterar. No se conecta.

## Rakish Audacity (3)

Dos efectos independientes, ambos sin RNG adicional:

- **Iniciativa**: `bonus_iniciativa` devuelve
  `swashbuckler_initiative_bonus(nivel, mod_carisma)`, que es
  `max(0, mod_carisma)`. El texto dice «puede sumar», así que un Carisma
  negativo no resta. El motor suma el bono después de tirar el d20, por lo
  que el orden de consumo de RNG no cambia.
- **Sneak Attack sin Ventaja**: se añade una vía por el hook
  `marca_permite_sneak` de `RogueFeatures`, el mismo que usa Insightful
  Fighting. Se evalúa como último recurso, solo si el ataque no cumple ya
  por Ventaja ni por aliado a 5 pies, y solo si se cumplen:
  - ataque cuerpo a cuerpo con arma Finesse (un ataque a distancia o
    lanzado no entra: el rasgo exige estar a 5 pies);
  - sin Desventaja en la tirada;
  - Sneak Attack aún no usado este turno («el resto de reglas siguen
    aplicándose»);
  - condición «a solas».

**Convención «a solas»**: N es el número de criaturas vivas, de cualquier
bando, distintas del Swashbuckler y del objetivo. Si N = 0 se cumple sin
RNG. Si N > 0 se hace un `pick` uniforme sobre `["a solas"] + N
criaturas`; se cumple solo si sale `"a solas"` (probabilidad 1/(N+1)).

## Panache (9)

`PanacheAction` es una acción principal que solo añade `apply_swashbuckler`
a nivel 9. Compite por `pick` uniforme con las demás acciones principales
elegibles, incluida Atacar.

- **Elegibilidad**: al menos un enemigo vivo, hostil, no Incapacitated y
  sin Panache activo de este Swashbuckler. La sordera no se modela (no hay
  `Condition.DEAFENED`). El objetivo se elige con `pick` uniforme.
- **Prueba enfrentada**: Carisma (Persuasión) del Swashbuckler contra
  Sabiduría (Intuición) del objetivo, con `skill_check`. El empate falla
  (la Persuasión se compara contra `insight.total + 1`). Reliable Talent,
  Stroke of Luck y la competencia del monstruo entran por el camino
  normal. Un fallo gasta la acción sin más efecto.
- **Éxito**: el objetivo queda marcado durante 10 rondas (1 minuto,
  `ctx.round`). Mientras dure, tiene Desventaja en sus tiradas de ataque
  contra objetivos distintos del Swashbuckler (no en salvaciones ni
  efectos de área). Se cancela con Ventaja por las reglas normales.
- **Terminación**: (1) expira a las 10 rondas; (2) un compañero del
  Swashbuckler ataca al objetivo o le inflige daño (incluido el de
  hechizos), aplicado DESPUÉS de resolver el ataque o el daño; (3) el
  Swashbuckler muere. Los ataques del propio Swashbuckler NO la terminan.
  No termina por quedar el Swashbuckler Incapacitated.
- Se pueden marcar varios objetivos a la vez; uno ya marcado no se vuelve
  a ofrecer. `reset()` retira las marcas.

Estado: `target.state.panache` es un dict `nombre -> (ronda de caducidad,
ref)`, consultado en `consumir_marcas` (desventaja) y retirado en caliente
con `romper_panache` tras ataque o daño. Es un atributo de clase sin
anotación para no alterar el dorado de datos.

## Elegant Maneuver (13)

Dato sin efecto. Ninguna prueba de Acrobatics o Athletics sigue a la
acción adicional en un combate, así que no se ofrece para no gastar
acciones adicionales por nada.

## Master Duelist (17)

Un uso por combate (`master_duelist_usos`, restaurado en `reset()`).

- Tras fallar una tirada de ataque propia (arma o hechizo), si queda el
  uso, un `pick` uniforme decide usar/no usar. Sin uso no se consume RNG.
- Si se usa, el ataque se tira de nuevo con Ventaja. El resultado nuevo
  sustituye al original y el uso se gasta aunque la repetición vuelva a
  fallar. Un 1 natural sigue fallando.
- La Ventaja se combina con el modo ya resuelto (`fusionar_modo`): una
  Desventaja previa la cancela.
- Se resuelve antes de Stroke of Luck. Si aquel también puede actuar sobre
  el mismo fallo, va después y solo si el resultado sigue siendo un fallo.

## Datos sin efecto

- **Fancy Footwork**: sin movimiento ni posiciones.
- **Elegant Maneuver**: sin pruebas encadenadas a la acción adicional.
- **Panache contra no hostiles**: todo enemigo es hostil; la rama de
  hechizar no se ofrece.
- **Requisito de idioma y oído**: no modelados.
- **60 pies**: se considera siempre cumplido.
- **«No puede hacer ataques de oportunidad contra otros»**: sin modelo de
  ataques de oportunidad por posición.

## Alta

```python
apply_rogue(pj, level=17)
apply_swashbuckler(pj, level=17)
# o, equivalente:
apply_class(pj, "rogue", "swashbuckler", level=17)
```

`apply_swashbuckler` exige `RogueFeatures` y nivel >= 3, con los mismos
errores y mensajes que las demás subclases del Pícaro. No impone
competencias ni consume RNG al crearse. A nivel 9+ añade `PanacheAction`.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_swashbuckler` con el nivel de
la plantilla del Pícaro. Añade `subclase_rogue_swashbuckler_17` (nivel 17,
gladiador, ogro y un campeón aliado): dos enemigos y un aliado para que la
convención «a solas» recorra ambas ramas y para ejercitar Panache y Master
Duelist. Los escenarios anteriores no cambian.

## DUDAS DE REGLA

Estos detalles se han fijado sin consultar el libro; se implementan así y
se revisarán si el mantenedor aporta el texto exacto:

1. **Carisma negativo en Iniciativa**: se aplica `max(0, mod)`, porque el
   texto dice «puede sumar» y no obliga a restar.
2. **Rakish Audacity solo cuerpo a cuerpo**: el rasgo exige estar a 5 pies,
   así que no se aplica a ataques a distancia ni a armas lanzadas.
3. **Convención «a solas»**: un `pick` uniforme sobre `["a solas"] + N
   criaturas`, con probabilidad 1/(N+1), en línea con Misdirection.
4. **Fin de Panache al morir el Swashbuckler**: no está en el texto; se
   añade por analogía con Unwavering Mark del Cavalier.
5. **Cobertura parcial de «afecta con un hechizo»**: se cubren los
   hechizos con tirada de ataque o daño; los efectos sin daño no tienen un
   enganche barato y quedan fuera.
6. **Idioma y oído**: no modelados; se consideran siempre cumplidos.
7. **Ventaja del Master Duelist frente a Desventaja**: se aplica la regla
   estándar de cancelación; el texto no la exime.
@981@
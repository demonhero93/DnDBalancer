# Mastermind (Pícaro, Xanathar's Guide to Everything)

Subclase del Pícaro implementada sobre las reglas 2024 del Pícaro base.
No existe versión 2024 del Mastermind; el texto autoritativo es el de XGE.

Código: `dnd_sim/rules/classes/rogue/subclasses/mastermind.py`.
Registro: `ROGUE_CLASS.subclasses["mastermind"]`.
Tests: `tests/clases/rogue/test_mastermind*.py`.

## Rasgos

| Nivel | Rasgo | Estado en el simulador |
|---|---|---|
| 3 | Master of Intrigue | Disguise Kit y Forgery Kit como competencias; idiomas, juego e imitación son dato sin efecto. |
| 3 | Master of Tactics | Acción adicional de Help con marca de Ventaja. |
| 9 | Insightful Manipulator | Dato sin efecto: no hay observación fuera de combate. |
| 13 | Misdirection | Reacción para redirigir a quien da cobertura. |
| 17 | Soul of Deceit | Dato sin efecto: no hay lectura de mentes ni magia de verdad. |

## Master of Intrigue (3)

`apply_mastermind` añade Disguise Kit y Forgery Kit con `normalize_tool`,
el mismo mecanismo que usó Assassin para sus herramientas. No impone
competencias de habilidad.

Los dos idiomas, el juego a elegir y la imitación del habla son dato sin
efecto: no se ofrecen como acción ni entran en ningún `pick`. Sus tests
son `test_master_of_intrigue_es_dato_sin_efecto` y
`test_mastermind_no_impone_competencias_de_habilidad`.

## Master of Tactics (3)

`MasterOfTacticsAction` («Ayuda Táctica») es una acción adicional que
solo añade `apply_mastermind`; el Pícaro base, Assassin e Inquisitive
conservan su lista de acciones intacta.

- Elegible solo si hay al menos un aliado capaz (`aliados_capaces`, sin
  contarse a sí mismo) y al menos un enemigo vivo y hostil al Mastermind.
  No se ofrece si falta cualquiera de los dos.
- El aliado y el enemigo se eligen con `pick` uniforme, en ese orden. Con
  una sola opción en cada caso no se consume RNG.
- La marca concede Ventaja al siguiente ataque del aliado contra ese
  enemigo. Entra por `grant_attack_modifiers`, el mismo cauce que otras
  marcas externas, así que se cancela con Desventaja por las reglas
  normales. Se consume en la primera tirada de ataque contra ese enemigo,
  acierte o falle.
- Una sola marca por Mastermind: una nueva sustituye a la anterior. Vale
  hasta el inicio del siguiente turno del Mastermind (`ayuda_hasta =
  ronda + 1`, limpiada por `on_turn_start` y por el guard de ronda) y
  `reset()` la borra entre combates.
- Los 30 pies y «el objetivo puede verlo u oírlo» se consideran siempre
  cumplidos: el modelo no tiene posiciones ni sentidos.
- Help para pruebas de característica es dato sin efecto.

## Insightful Manipulator (9)

Dato sin efecto. No hay observación de un minuto fuera de combate ni
comparación de Inteligencia, Sabiduría, Carisma o niveles de clase. El
rasgo se expone en la ficha y no se ofrece como acción ni en ningún
`pick`.

## Misdirection (13)

Reacción para que un ataque con tirada de ataque contra el Mastermind
pase a tener como objetivo a la criatura que le da cobertura.

- El motor consulta por duck-typing
  `redirigir_ataque_antes_de_tirada` en `attack.py`, después del rango y
  la sustitución del ataque, y antes de calcular modificadores y tirar el
  d20. Si ningún rasgo lo define, no hay RNG ni cambio de flujo.
- Solo se aplica a ataques con tirada (arma o hechizo), incluidos los de
  oportunidad; no a salvaciones ni a efectos de área. Exige que el
  Mastermind esté vivo, no Incapacitated y tenga la reacción disponible.
- Candidatos: combatientes vivos distintos del Mastermind y del atacante,
  de cualquier bando. Sin candidatos no hay cobertura y no se consume RNG.
- Con N candidatos, un único `pick` uniforme sobre
  `["sin cobertura", *candidatos]` decide si hay cobertura (probabilidad
  N/(N+1)) y quién la da. Solo si hay cobertura se hace otro `pick` para
  decidir si se usa la reacción. Esa primera elección se hace una vez por
  ataque y solo con reacción disponible.
- Si la usa, se gasta la reacción, el ataque cambia de objetivo y se
  recalculan CA y modificadores contra él. Un ataque se redirige como
  máximo una vez, aunque el nuevo objetivo también tenga Misdirection. La
  reacción gastada impide Uncanny Dodge en ese ataque. La redirección se
  registra en el log.

## Soul of Deceit (17)

Dato sin efecto: no hay telepatía, lectura de pensamientos ni magia que
determine la verdad. El rasgo se expone en la ficha y no se ofrece como
acción ni en ningún `pick`.

## Alta

```python
apply_rogue(pj, level=13)
apply_mastermind(pj, level=13)
# o, equivalente:
apply_class(pj, "rogue", "mastermind", level=13)
```

`apply_mastermind` exige `RogueFeatures` y nivel >= 3, con los mismos
errores y mensajes que `apply_assassin` y `apply_inquisitive`. No concede
competencias de habilidad. Crear el rasgo no consume RNG.

## Escenario dorado

`tools/dorado.py` autogenera `subclase_rogue_mastermind` con el nivel de
la plantilla del Pícaro. Añade además `subclase_rogue_mastermind_13`
(nivel 13, gladiador y ogro): el tercer combatiente da candidatos a
cobertura para Misdirection. Los escenarios anteriores no cambian.

## DUDAS DE REGLA

Sin entradas.

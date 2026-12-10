# Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)

Subclase del Monje PHB 2024 adaptada de *Fizban's Treasury of Dragons*.
Donde el texto original dice "ki" se usan los **Puntos de Enfoque (PF)** y la
**CD de PF del Monje** (8 + mod Sab + competencia). La subclase original es de
reglas 2014; esta adaptación es la decisión del proyecto.

## Resumen de rasgos

| Nivel | Rasgo | Estado en el simulador |
|-------|-------|------------------------|
| 3 | Draconic Disciple | Draconic Strike (integrado en Empowered Strikes), Draconic Presence (dato), Tongue of Dragons (dato) |
| 3 | Breath of the Dragon | Sustituye un ataque, usos = PB, 2 PF sin usos, 2dAM/3dAM, Dex save, mitad |
| 6 | Wings Unfurled | Dato sin efecto (movimiento) |
| 11 | Aspect of the Wyrm | Aura 10ft/10rondas, Frightful Presence / Resistance, 1 gratis + 3 PF |
| 17 | Ascendant Aspect | Augment Breath, Explosive Fury, Blindsight (dato) |

## Draconic Disciple (3)

### Draconic Strike
**EFECTO**: Cuando el golpe sin armas del Monje daña, su tipo de daño puede
cambiarse a uno de los cinco elementales (ácido, frío, fuego, rayo, veneno).
Se une al daño de Fuerza (Force) de **Empowered Strikes** (nivel 6 del Monje)
en UNA sola decisión por golpe: `pick` uniforme entre las opciones disponibles
(tipo normal, Force si nivel ≥ 6, y los 5 elementales); sin RNG si todas son
equivalentes contra el objetivo. Solo golpes sin armas, no armas de Monje.

Implementación: punto de extensión genérico
`_tipos_alternativos_golpe_sin_armas()` en `MonkFeatures`, sobrescrito por
`AscendantDragonFeatures`. `get_unarmed_damage_type()` elige uniformemente
entre todas las opciones.

### Draconic Presence
**DATO**: Repetir una prueba fallida de Intimidation o Persuasion una vez por
descanso largo. No hay pruebas sociales en combate → dato sin efecto.

### Tongue of Dragons
**DATO**: Idioma dracónico. No hay modelo de idiomas → dato sin efecto.

## Breath of the Dragon (3 y 11)

Cuando el Monje usa la acción **Atacar**, puede **SUSTITUIR** uno de los
ataques por un aliento.

- **Forma**: cono 20 ft o línea 30 ft × 5 ft (elige con `pick` uniforme).
- **Tipo elemental**: ácido, frío, fuego, rayo, veneno (elige con `pick`).
- **Salvación**: Destreza CD de PF del Monje.
- **Daño**: 2 tiradas del dado de Artes Marciales (3 desde nivel 11). Mitad si
  supera la salvación.
- **Usos**: bono de competencia por combate (un combate = un día descansado).
- **Sin usos**: puede gastar 2 PF para usarlo otra vez.
- **Decisiones**: `pick` ("atacar"/"aliento") si hay uso o 2 PF; luego `pick`
  tipo y forma.
- **Flujo de daño**: pasa por resistencias, inmunidades, vulnerabilidades del
  motor.
- **Implementación**: `sustituir_ataque` (duck-typing, paso 2b de
  `attack_roll`) + `AreaSaveAction` / `select_area_targets` de `rules/area.py`.
- **Sin posiciones**: todos los hostiles vivos son elegibles para el área.

Desde nivel 11: 3 dados de AM en lugar de 2.

## Wings Unfurled (6)

**DATO**: Al usar Step of the Wind puede desplegar alas espectrales y volar a su
velocidad hasta el final de su turno. Usos = PB por descanso largo. Movimiento
no modelado → dato sin efecto.

## Aspect of the Wyrm (11)

**Acción adicional**: crea un aura de 10 ft durante 10 rondas (1 minuto) con UN
efecto a elegir:

### a) Frightful Presence
Al crearla, y como acción adicional en turnos posteriores, el Monje elige una
criatura dentro del aura. Esa criatura hace salvación de Sabiduría contra la CD
de PF; si falla queda **Frightened** (Aterrorizada) del Monje durante 10
rondas; repite la salvación al final de cada uno de sus turnos y la termina si
la supera.

Patrón: `IntimidatingPresenceAction` del Berserker, `RepeatSave` estándar.

### b) Resistance
Elige un tipo elemental; el Monje y sus **aliados** dentro del aura tienen
**resistencia** a ese daño mientras el aura dura.

Patrón de auras: `StormHeraldFeatures` / `_aliados_en_aura` del Storm Herald.
Resistencias temporales con duración en rondas (como Rage). Sin posiciones,
quién está "dentro" se fija al activarla según `area.py`.

### Usos
- 1 uso gratis por combate.
- Para crearla otra vez cuesta 3 PF.
- Decisiones: activar (acción adicional compite con Flurry y golpe adicional:
  `pick` uniforme entre opciones), modo (`pick` frightful/resistance), tipo
  (`pick` elemental para resistance), criatura a asustar (`pick` entre
  elegibles de la política de `area.py`; sin RNG con una sola), y asustar de
  nuevo en turnos posteriores (opción de acción adicional solo si hay enemigos
  elegibles no asustados).

### Implementación
- `AscendantDragonFeatures.activar_aura()` + `AspectOfTheWyrmAction`
  (bonus action).
- Estado: `aspect_active`, `aspect_rounds_left`, `aspect_mode`,
  `aspect_damage_type`, `aspect_uses_free`.
- `modify_incoming_damage` (fase 1) para resistance; `on_turn_start` para
  decrementar duración.
- Frightened con `RepeatSave("wis", dc)`.

## Ascendant Aspect (17)

### Augment Breath
Al usar **Breath of the Dragon** puede gastar **1 PF EXTRA** (sobre el coste
de 2 PF si ya no tenía usos) para ampliarlo:
- Cono 60 ft o línea 90 ft × 5 ft.
- Daño: 4 tiradas del dado de Artes Marciales (mitad si supera la salvación).
- `pick` uniforme ("normal"/"ampliar") si hay ≥1 PF.

### Explosive Fury
Cada vez que activa **Aspect of the Wyrm** (con cualquiera de los dos modos),
elige **cualquier número de criaturas** que vea dentro del aura; cada una hace
salvación de Destreza contra la CD de PF o recibe **3d10** de daño de un tipo
elemental a elección (`pick`). Se aplica solo a enemigos, a todos los que
devuelva la política de `area.py`. El daño pasa por el flujo normal de daño.

### Blindsight
**DATO** (10 ft; ve lo que no esté tras cobertura total, incluso invisible
salvo que se esconda con éxito). Sin posiciones; anotado en DUDAS DE REGLA por
si más adelante se quiere usar contra Invisible.

## Tests

Archivo: `tests/clases/monk/test_ascendant_dragon.py` (14 tests + tests de
integración en suite completa).

Cubren: registro, ValueError por nivel/clase, propiedades por nivel, tipos
alternativos de Draconic Strike, integración con `get_unarmed_damage_type`,
datos sin efecto (Draconic Presence, Tongue, Wings Unfurled), elección
uniforme de tipo elemental, registro limpio de subclase falsa.

## DUDAS DE REGLA

1. **Blindsight vs Invisible**: ¿se puede usar contra criaturas Invisible
   que no están escondidas? Sin posiciones no se modela; anotado para
   futuro.

2. **Cobertura del aura**: `area.py` usa `valid_targets` (hostiles vivos)
   para enemigos y `_aliados_en_aura` para aliados. ¿Es correcto que
   _aliados_en_aura no filtre por distancia? Sin posiciones, convención
   actual = todos los aliados vivos no hostiles.

3. **Frightful Presence repetición**: la opción de asustar de nuevo en
   turnos posteriores compite por la acción adicional. ¿Debe ofrecerse
   siempre o solo si hay enemigos no asustados? Implementado: solo si hay
   enemigos elegibles no asustados.

4. **Augment Breath con 0 PF**: el texto dice "gasta 1 PF extra". Si no
   tiene PF, no se ofrece la opción (guardia en `sustituir_ataque`).

## Decisiones de diseño

- **Draconic Strike** no duplica punto de decisión: amplía el de
  `Empowered Strikes` vía punto de extensión genérico.
- **Breath of the Dragon** usa `sustituir_ataque` (patrón Commander's Strike)
  + `AreaSaveAction` (patrón alientos de monstruo).
- **Aspect of the Wyrm** reutiliza patrón de aura (Storm Herald) y
  Frightened con RepeatSave (Berserker).
- **Sin posiciones**: `_aliados_en_aura` / `_enemigos_en_aura` usan
  `valid_targets` y filtro de hostilidad.
- **Explosive Fury**: afecta a TODOS los enemigos en el aura (sin pick de
  objetivos), 3d10, tipo pick por activación.
- **Blindsight**: dato sin efecto, propiedad `ascendant_aspect = True`.

## Escenario dorado

`subclase_monk_ascendant_dragon_17` (nivel 17, semilla 20261217):
Monje Ascendant Dragon vs Gladiador + Ogro, con un Campeón (Guerrero)
aliado. Ejercita: Breath of the Dragon (área), Aspect of the Wyrm (aura
con aliados y enemigos), Explosive Fury, Augment Breath.

## Registro

- Módulo: `dnd_sim/rules/classes/monk/subclasses/ascendant_dragon.py`
- Registro: `MONK_CLASS.subclasses["ascendant_dragon"]`
- Fachada: `dnd_sim.AscendantDragonFeatures`, `dnd_sim.apply_ascendant_dragon`
- Clave: `ascendant_dragon` (normalizada)
- Nivel mínimo: 3
# Way of the Astral Self (Monje, Tasha's Cauldron of Everything)

Subclase del Monje PHB 2024 adaptada de *Tasha's Cauldron of Everything*.
Donde el texto original dice "ki" se usan los **Puntos de Enfoque (PF)** y la
**CD de PF del Monje** (8 + mod Sab + competencia). La subclase original es de
reglas 2014; esta adaptación es la decisión del proyecto.

## Resumen de rasgos

| Nivel | Rasgo | Estado en el simulador |
|-------|-------|------------------------|
| 3 | Arms of the Astral Self | Explosión al activar (1 PF, 2dAM fuerza, Dex save CD PF, sin daño si éxito), 100 rondas, fin por Incapacitado. Sab en salvaciones/pruebas de Fuerza. Golpes con brazos: Sab > Fue/Des, daño Force fijo, sin decisión de tipos alternativos. |
| 6 | Visage of the Astral Self | Dato sin efecto (Astral Sight, Wisdom of the Spirit, Word of the Spirit). Se ofrece como acción bonus desde nivel 11. |
| 11 | Body of the Astral Self | Derivado (existe si brazos+rostro). Deflect Energy subclase (reacción, 1d10+Sab mín 1, tipos ácido/frío/fuego/fuerza/rayo/trueno, cualquier origen, comparte reacción con Deflect Attacks). Empowered Arms (1 dado AM extra 1/turno con brazos). |
| 17 | Awakened Astral Self | 5 PF, invoca todo SIN explosión, +2 CA, Astral Barrage (pick 3 golpes vs 2). |

## Arms of the Astral Self (3)

### Activación
- Acción adicional, cuesta 1 PF.
- Solo si los brazos NO están ya activos (se ofrece solo con ≥1 PF).
- Al activarlos, cada enemigo en el área (política `area.py`) hace salvación DEX CD de PF.
- Si falla: recibe 2dAM de daño de fuerza (Force).
- Si supera: NO recibe daño (no hay mitad).
- Duran 100 rondas (10 minutos) o hasta Incapacitado/muerte.

### Efectos mientras están activos
a) **Sabiduría en salvaciones de Fuerza**: usa Sab en lugar de Fue si es mayor (hook `modify_save_modifiers`). Sin RNG.
b) **Sabiduría en pruebas de Fuerza (Athletics)**: usa Sab en lugar de Fue si es mayor (hook `modify_check_modifiers`). EFECTO solo si el simulador hace pruebas de Fuerza para PJ.
c) **Golpes con los brazos**: TODOS los golpes sin armas (Atacar, Martial Arts bonus, Flurry) usan los brazos:
   - Modificador: mayor de Fue/Des/Sab (hook `modify_attack_modifiers`).
   - Daño: Force fijo (override `get_unarmed_damage_type_override` → "force").
   - Sin decisión de tipos alternativos (`_tipos_alternativos_golpe_sin_armas` devuelve []).
   - Stunning Strike compatible (usa `_es_arma_monje_o_golpe_sin_armas`).
   - Martial Arts `extra_attack_damage` sustituye dado por dado AM → funciona con brazos.
d) **Alcance +5 ft**: DATO (sin posiciones).

## Visage of the Astral Self (6)

- Activación: acción adicional (o parte de la que activa brazos), 1 PF.
- Dura 100 rondas.
- Beneficios (DATOS sin efecto en combate):
  - Astral Sight: ver en oscuridad mágica/no mágica a 120 ft.
  - Wisdom of the Spirit: ventaja en Insight/Intimidation.
  - Word of the Spirit: hablar a criatura a ≤60 ft o amplificar voz a 600 ft.
- Antes del nivel 11: solo dato registrado, no se ofrece como acción.
- Desde nivel 11: opción de acción adicional (solo rostro si brazos activos 1 PF, o brazos+rostro juntos 2 PF).

## Body of the Astral Self (11)

- **Derivado**: existe automáticamente cuando brazos Y rostro están activos. No tiene acción ni coste propios. No tiene duración propia.
- Mientras está presente:
  a) **Deflect Energy (subclase)**: reacción al recibir daño ácido/frío/fuego/fuerza/rayo/trueno de CUALQUIER origen (ataque o salvación). Reduce 1d10 + mod Sab (mín 1). Sin redirección.
     - Comparte reacción con Deflect Attacks (Monje base): una sola reacción por ronda.
     - Si ambos aplican al mismo daño: `pick` uniforme entre usar Deflect Attacks, Deflect Energy, o ninguno.
  b) **Empowered Arms**: 1 vez/turno propio, al impactar con los brazos, 1 dado AM extra de fuerza (hook `extra_attack_damage`, sin RNG). Solo con brazos, solo turno propio, no reacciones.

## Awakened Astral Self (17)

- Activación: acción adicional, 5 PF (solo si ≥5 PF y sin despertar activo).
- Invoca brazos, rostro y cuerpo a la vez SIN explosión (la explosión es solo del rasgo Arms de 1 PF).
- Duran 100 rondas.
- Efectos:
  a) **Armor of the Spirit**: +2 CA (hook `defensive_ac_bonus`).
  b) **Astral Barrage**: al usar acción Atacar con Extra Attack (2 golpes), `pick` uniforme entre "normal" (2 golpes) y "barrage" (3 golpes con los brazos). Hook `modify_multiattack_options` cambia count de "Golpe sin armas" de 2 a 3.
  c) Todo termina si Incapacitado/muerte (hook `on_incapacitated` + `reset`).

## Tests

Archivo: `tests/clases/monk/test_astral_self.py` (17 tests).

Cubren: registro, ValueError por nivel/clase, propiedades por nivel, activación Arms (PF, explosión), Sab en salvaciones/pruebas, golpes con brazos (Sab/Fuerza, override Force, sin tipos alternativos), Stunning Strike compatible, Visage dato antes del 11, Body derivado, registro limpio.

## DUDAS DE REGLA

1. **Awakened sin explosión**: el maintainer confirmó que invocar brazos mediante Awakened NO dispara la explosión de 2 dados; esa explosión es solo del rasgo Arms de 1 PF.

2. **Pruebas de Fuerza (Athletics)**: el simulador no modela agarres/escapes → `modify_check_modifiers` para Athletics es EFECTO solo si el motor hace pruebas de Fuerza para PJ; si no, DATO.

3. **Body derivado vs duración**: el cuerpo no tiene duración propia; existe mientras brazos+rostro. Si uno termina, el cuerpo termina.

4. **Deflect Energy vs Deflect Attacks**: ambos usan la misma reacción/round. Si ambos aplican al mismo daño, `pick` uniforme entre las tres opciones (Deflect Attacks, Deflect Energy, ninguno). La reducción de Deflect Energy es 1d10+Sab (mín 1) contra 6 tipos, de CUALQUIER origen.

5. **Astral Barrage solo con brazos**: el barrage solo aplica si TODOS los ataques son con los brazos (3 golpes). Si el monje usa un arma, no hay barrage.

## Decisiones de diseño

- **Arms explosión**: usa `area.py` (`valid_targets` + `select_area_targets`), 2dAM fuerza, Dex save CD PF, **sin daño si éxito** (diferente de Breath of the Dragon que hace mitad).
- **Sabiduría en Fue/Des/Sab**: hook `modify_attack_modifiers` usa el mayor de los tres para ataque y daño con los brazos.
- **Damage type Force fijo**: `get_unarmed_damage_type_override` devuelve "force" cuando brazos activos; `_tipos_alternativos_golpe_sin_armas` devuelve [] → no hay decisión de tipos alternativos (diferente de Ascendant Dragon).
- **Body derivado**: propiedad `body_active = arms_active and visage_active`. No es un estado independiente.
- **Deflect Energy subclase**: tipos ácido/frío/fuego/fuerza/rayo/trueno. CUALQUIER origen (ataque o efecto de salvación). 1d10+Sab mín 1. Sin redirección. Comparte reacción con Deflect Attacks (`pick` si ambos).
- **Empowered Arms**: 1 dado AM extra 1/turno, solo con brazos, solo turno propio, sin RNG (hook `extra_attack_damage`).
- **Awakened sin explosión**: confirmado por maintainer.
- **Astral Barrage**: hook `modify_multiattack_options` en `MultiattackAction`, `decide_astral_barrage` hace `pick` ("normal"/"barrage"), si barrage → count "Golpe sin armas" 2→3.
- **AwakenedAstralSelfAction**: bonus action nivel 17+, 5 PF, solo sin despertar activo.
- **Fin por Incapacitado**: hook `on_incapacitated` + `reset` limpian todo.

## Datos sin efecto

- Visage (nivel 6-10): Astral Sight, Wisdom of the Spirit, Word of the Spirit.
- Visage (nivel 11+): se ofrece como acción bonus pero sus efectos siguen siendo datos.
- Alcance +5 ft de los brazos.
- Body: "no requiere acción ni gasto" (derivado).

## Tests

Archivo: `tests/clases/monk/test_astral_self.py` (17 tests + tests de integración en suite completa).

## Escenario dorado

`subclase_monk_astral_self_17` (nivel 17, semilla 20261217):
Monje Astral Self vs Gladiador + Ogro, con un Campeón (Guerrero) aliado.
Ejercita: Arms (explosión + golpes Sab/Fuerza), Visage/Body (aura con Deflect Energy, Empowered Arms), Awakened (+2 CA, Astral Barrage 3 golpes).

## Registro

- Módulo: `dnd_sim/rules/classes/monk/subclasses/astral_self.py`
- Registro: `MONK_CLASS.subclasses["astral_self"]`
- Fachada: `dnd_sim.AstralSelfFeatures`, `dnd_sim.apply_astral_self`
- Clave: `astral_self` (normalizada)
- Nivel mínimo: 3
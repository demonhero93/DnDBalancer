# Way of the Kensei (Xanathar's Guide to Everything)

## Resumen

Implementación de la subclase **Way of the Kensei** para el Monje PHB 2024, adaptada de las reglas 2014 (XGE).

- **Fuente**: Xanathar's Guide to Everything
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Path of the Kensei

**Kensei Weapons** (EFECTO — configuración del PJ en código)
- El PJ declara sus TIPOS de arma kensei al aplicar la subclase
  (`apply_kensei(pj, kensei_weapons=(...))`; mira cómo guardan los PJ
  sus armas y sus propiedades). Reglas:
  a) Cada tipo debe ser un arma simple o marcial SIN las propiedades heavy
     ni special. Única excepción expresa: el arco largo (longbow) es
     válido aunque sea heavy.
  b) Siempre debe incluir al menos un tipo cuerpo a cuerpo y al menos uno
     a distancia.
  c) Tope de tipos: 2 en nivel 3-5; 3 desde nivel 6; 4 desde nivel 11; 5
     desde nivel 17 (en esos niveles se añade un tipo, cuerpo a cuerpo o
     a distancia).
  d) Si no se cumple algo de lo anterior: ValueError con mensaje claro
     (arma heavy/special rechazada, falta de melee o de ranged, demasiados
     tipos para el nivel).
  e) Competencia con esas armas: se registra si el modelo de competencias
     lo permite.
  f) Las armas de esos tipos son armas de Monje para este PJ. Hazlo con un
     PUNTO DE EXTENSIÓN en el helper de "arma de Monje" de O27c ("armas de
     Monje adicionales" por PJ/subclase), documentado en
     docs/puntos_de_extension.md. Consecuencias ya cubiertas por las
     reglas del Monk base y que deben funcionar con estas armas sin código
     extra: dado de Artes Marciales (se usa el mayor entre el del arma y
     el de AM, como en O27), Destreza en ataque y daño, golpe adicional
     tras atacar con ellas, Stunning Strike.
  g) Un arma a distancia kensei usa Destreza como cualquier arma a
     distancia; no cambia el comportamiento a distancia de otras clases.

**Agile Parry** (EFECTO)
- Si el Monje hace al menos un golpe sin armas como parte de la acción
  Atacar de su turno y está empuñando un arma kensei CUERPO A CUERPO,
  obtiene +2 a la CA hasta el inicio de su siguiente turno, mientras siga
  empuñando el arma y no esté Incapacitado. El golpe adicional de Martial
  Arts y los golpes de Flurry of Blows NO cuentan (no son parte de la
  acción Atacar).
  - "Empuñar": si el motor no modela qué lleva en la mano un PJ, se entiende
    que empuña un arma kensei cuerpo a cuerpo si el PJ la tiene equipada
    entre sus armas. Anótalo en DUDAS.
  - Implementación: hook `defensive_ac_bonus` con un estado que se activa
    durante la acción Atacar cuando se cumple la condición y se limpia al
    inicio del siguiente turno del Monje (o al quedar Incapacitado). No se
    acumula: +2 una sola vez.

**Kensei's Shot** (DATO / EFECTO CONDICIONAL)
- Acción adicional: hasta el final del turno, cada impacto a distancia con
  un arma kensei hace 1d4 de daño extra del tipo del arma. Se ofrece solo si
  el PJ tiene un arma kensei a distancia, no está ya activo, y el motor
  puede resolver la acción adicional ANTES del ataque a distancia (si el
  motor resuelve siempre la acción adicional después de la acción, el rasgo
  no puede tener efecto: en ese caso es DATO, anótalo en DUDAS y deja en
  TODO.md "Kensei's Shot requiere acción adicional antes de la acción"; no
  reordenes el turno del motor). Compite con las demás opciones de la
  acción adicional por `pick` uniforme.

**Way of the Brush** (DATO)
- Competencia en suministros de calígrafo o de pintor.

---

### Nivel 6 — One with the Blade

- Añade un tipo de arma kensei (ver tope en el nivel 3).
- **Magic Kensei Weapons** (EFECTO): los ataques con armas kensei cuentan
  como mágicos a efectos de superar resistencia e inmunidad al daño de
  ataques no mágicos. Mira cómo el motor decide si un ataque es "mágico"
  para las resistencias de los monstruos (resistencia a B/P/S de ataques
  no mágicos); si no existe ese concepto, añade la marca mínima necesaria
  con tests y sin cambiar el consumo de RNG, y anótalo en Decisiones. Solo
  armas kensei: el resto de armas y los golpes sin armas no cambian.
- **Deft Strike** (EFECTO): cuando impacta con un arma kensei, puede gastar
  1 PF para que el arma haga daño extra igual a UNA tirada del dado de
  Artes Marciales (tipo del arma), una vez por turno. `pick` uniforme por
  impacto elegible (≥1 PF y no usado ya en este turno).

---

### Nivel 11 — Sharpen the Blade

- Añade un tipo de arma kensei.
- **EFECTO**. Acción adicional: gasta de 1 a 3 PF; un arma kensei que
  "toca" recibe un bono igual a los PF gastados (+1 a +3) a las tiradas
  de ataque y de daño con ella. Dura 10 rondas o hasta que se use otra
  vez. No tiene efecto sobre un arma mágica que ya tenga bono de ataque
  y daño.
  - Se ofrece solo con ≥1 PF, nivel ≥11, al menos una arma kensei
    elegible (sin bono mágico propio) y SIN un bono de Sharpen ya activo
    (decisión de diseño: no se sobrescribe mientras dura; anótalo en
    DUDAS).
  - Decisiones: arma = `pick` uniforme entre las kensei elegibles; PF =
    `pick` uniforme entre 1 y min(3, PF disponibles). Sin RNG con una
    sola opción.
  - Estado temporal con duración en rondas, patrón de O28d/O29. El bono
    solo vale para el arma elegida.

---

### Nivel 17 — Unerring Accuracy

- Añade un tipo de arma kensei.
- **EFECTO**. Decisión confirmada por el maintainer (estricta): solo con
  ARMAS de Monje (las del Monk base de O27c más las kensei); el golpe sin
  armas NO cuenta. Anótalo en DUDAS.
  Una vez en cada turno propio, si falla una tirada de ataque con un arma
  de Monje, la repite y se queda con la nueva tirada.
  - Es gratuita y siempre ventajosa: no hay decisión ni RNG de elección;
    se usa siempre que se cumpla la condición. El reroll mantiene el modo
    (ventaja/desventaja) y los modificadores de la tirada original. Solo
    consume RNG cuando se hace el reroll.
  - Condiciones: es el turno del Monje, el ataque falló (también con un
    1 natural), el arma es de Monje y no se usó ya en este turno. No se
    aplica a ataques de oportunidad fuera de su turno ni a ataques de
    otros combatientes.
  - Pistas: `evaluar_d20` en engine/combat; cómo se implementan otros
    rerolls (Lucky, Indomitable, etc.). Si hace falta un hook nuevo en
    rules/traits/base.py, comprueba antes si algún test congelado fija la
    lista o el número de hooks (28); si lo fija, aplica R5.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Kensei Weapons | Validación estricta al aplicar: heavy/special prohibidos (salvo longbow), mínimo 1 melee + 1 ranged, tope por nivel. Armas kensei = armas de Monje vía punto de extensión. |
| Agile Parry | Se activa tras impacto de golpe sin armas DENTRO de acción Atacar (no Flurry/golpe adicional), con arma kensei melee equipada. +2 CA hasta inicio siguiente turno propio. |
| Kensei's Shot | Acción adicional gratis; +1d4 daño a impactos a distancia con arma kensei hasta fin de turno. Se ofrece solo si hay arma kensei ranged equipada. **DUDO**: si el motor resuelve acción adicional DESPUÉS de la acción, no tiene efecto → dato. |
| Magic Kensei Weapons | Marca `Attack.magical = True` en armas kensei. |
| Deft Strike | 1 PF, +1dAM extra del tipo del arma, 1/turno, `pick` uniforme. |
| Sharpen the Blade | Acción bonus, 1-3 PF, elige arma kensei sin bono mágico propio, +1 a +3 a ataque y daño (se duplica en crítico), 10 rondas o hasta reusar. No se sobrescribe mientras activa. |
| Unerring Accuracy | Reroll fallo con arma de Monje (base + kensei), NO golpe sin armas. 1/turno, gratis, mantiene modo. Hook `decidir_master_duelist` pattern. |

---

## DUDAS DE REGLA

1. **Kensei's Shot — orden de acciones**: El rasgo dice "como acción adicional, hasta el final del turno, tus ataques a distancia con armas kensei hacen +1d4". Si el motor resuelve la acción adicional DESPUÉS de la acción principal, el bono nunca se aplica a los ataques de la acción. **Decisión**: se registra como dato si el orden no permite efecto; anotado en TODO.md.

2. **Agile Parry — "empuñar"**: El motor no modela qué arma lleva en la mano. **Decisión**: se considera que empuña un arma kensei melee si la tiene en su lista de ataques. Anotado en DUDAS.

3. **Unerring Accuracy — "arma de Monje"**: El texto original dice "weapon attack". **Decisión confirmada por maintainer**: solo ARMAS de Monje (base + kensei), NO el golpe sin armas. Anotado en DUDAS.

4. **Sharpen the Blade — sobrescritura**: Si ya hay un bono activo, ¿se puede sobrescribir? **Decisión**: no se sobrescribe mientras dura; anotado en DUDAS.

5. **Magic Kensei Weapons — implementación**: ¿El motor tiene concepto de "arma mágica" para resistencias? Si no, hay que añadir la marca `Attack.magical = True` a las armas kensei. **Decisión**: se usa `Attack.magical = True`.

---

## Puntos de extensión

### "Armas de Monje adicionales" (Kensei Weapons, O32b)
El método `_tipos_armas_kensei()` en `KenseiFeatures` devuelve la lista de nombres de armas kensei declaradas. El helper `_es_arma_monje_o_golpe_sin_armas` en `MonkFeatures` consulta este método para tratar esas armas como armas de Monje (dado AM, Dex, golpe adicional, Stunning Strike).

```python
def _tipos_armas_kensei(self) -> list[str]:
    return list(self.kensei_weapon_types)
```

---

## Tests

Archivo: `tests/clases/monk/test_kensei.py`

Cubre:
- Registro y ValueError por nivel/clase/armas inválidas
- Kensei Weapons: validación heavy/special, longbow permitido, melee+ranged obligatorio, tope por nivel
- Kensei Weapons = armas de Monje (dado AM, Dex, golpe adicional, Stunning Strike)
- Agile Parry: +2 CA tras golpe sin armas en acción Atacar con kensei melee
- Kensei's Shot: dato si orden acción/bonus no permite efecto
- Way of the Brush: dato
- One with the Blade: Magic Kensei Weapons (mágico), Deft Strike (1 PF, 1dAM extra, 1/turno)
- Sharpen the Blade: acción bonus, 1-3 PF, +bono a ataque y daño, 10 rondas, no sobrescribe
- Unerring Accuracy: reroll fallo con arma Monje (kensei incluida), NO golpe sin armas, 1/turno, gratis
- Reproducibilidad: combate completo con semilla fija
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/kensei.py`
- `tests/clases/monk/test_kensei.py`
- `docs/clases/kensei.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: KenseiFeatures, apply_kensei)
- `dnd_sim/rules/classes/monk/features.py` (punto de extensión `_tipos_armas_kensei` en `_es_arma_monje_o_golpe_sin_armas` — **pendiente de implementar en O32b**)
- `dnd_sim/rules/roll_modifiers.py` (no tocado; Unerring Accuracy usa hook existente)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_kensei_17` con armas kensei)
- `TODO.md` (plan O32 + quita Kensei de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_kensei.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O32a: plan de Kensei y reconocimiento`
- `O32b: esqueleto de Kensei y armas kensei`
- `O32c: Agile Parry y Kensei's Shot`
- `O32d: One with the Blade`
- `O32e: Sharpen the Blade y Unerring Accuracy`
- `O32f: cierre de Kensei`
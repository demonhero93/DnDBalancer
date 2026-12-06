# Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)

## Resumen

Implementación de la subclase **Way of the Sun Soul** para el Monje PHB 2024.

- **Fuente**: Sword Coast Adventurer's Guide / Xanathar's Guide to Everything
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Radiant Sun Bolt
- **EFECTO**. Nueva opción de ataque del Monje: es una opción más de CADA
  ataque de la acción Atacar (con Extra Attack, desde el nivel 5, puede
  usarse en cualquiera de ellos).
  - Es un **ATAQUE DE HECHIZO A DISTANCIA** con alcance de 30 ft. El Monje
    tiene competencia con él y suma su mod de Destreza a la tirada de
    ataque y de daño (bono = competencia + mod Des).
  - Daño **RADIANTE**: UNA tirada del dado de Artes Marciales del Monje
    (O27b) + mod Des. Se duplica el dado en crítico.
  - **NO** es un arma ni un golpe sin armas: no recibe el dado de Artes
    Marciales como sustitución de otro, no se beneficia de Martial Arts ni
    de rasgos ligados a armas de Monje o a golpes sin armas (en concreto,
    Stunning Strike **NO** se aplica, porque en 2024 exige golpe sin armas
    o arma de Monje), y no cuenta como "golpe sin armas" para Hand of Harm,
    Open Hand Technique ni nada de otras subclases.
  - Trátalo como un ataque de hechizo del motor (críticos, resistencias,
    ventaja y desventaja como cualquier ataque de hechizo a distancia). Si
    el motor ya aplica una regla a los ataques a distancia de PJ (p. ej.
    desventaja con un enemigo adyacente), aplícala igual; no crees reglas
    nuevas. Patrón: opciones de ataque especiales del PJ (Psychic Blades
    del Soulknife, ataques a distancia del Arcane Archer).
  - Decisión: en cada ataque de la acción Atacar, `pick` uniforme entre
    las opciones de ataque del PJ (armas, golpe sin armas y Radiant Sun
    Bolt), como hace el motor con el resto.
- **Radiant Sun Bolt (bonus)** — EFECTO CONDICIONADO por el orden del turno:
  Si en esta acción Atacar el Monje usó Radiant Sun Bolt en al menos uno
  de sus ataques, puede gastar 1 PF para hacer **DOS** ataques de Radiant
  Sun Bolt como acción adicional.
  - Decisión confirmada por la lectura literal del texto: son **DOS**
    ataques (la mejora de Heightened Focus del nivel 10 **NO** se aplica
    aquí; anótalo en DUDAS).
  - Cada ataque elige objetivo por separado (`pick` uniforme entre
    enemigos válidos).
  - Se ofrece solo con ≥1 PF, nivel ≥3, y si ya usó Radiant Sun Bolt en la
    acción Atacar de este turno. Compite con las demás opciones de la
    acción adicional (Flurry of Blows, golpe adicional de Martial Arts,
    Patient Defense, Searing Arc Strike...) por `pick` uniforme.

---

### Nivel 6 — Searing Arc Strike
- **EFECTO**. Inmediatamente después de realizar la acción Atacar, el Monje
  puede gastar 2 PF para lanzar el hechizo **BURNING HANDS** (Manos
  ardientes) como **ACCIÓN ADICIONAL**. Puede gastar PF adicionales para
  lanzarlo con un nivel de espacio superior: cada PF extra sube el nivel
  del conjuro en 1 y aplica el escalado del propio hechizo.
- Límite de PF: el total gastado (2 + extras) no puede superar la **MITAD**
  del nivel de Monje (redondeo hacia abajo): nivel 6-7: 3; 8-9: 4; 10-11: 5;
  12-13: 6; 14-15: 7; 16-17: 8; 18-19: 9; 20: 10. Con el mínimo de 2 PF,
  el hechizo es de nivel 1.
- PF gastados: `pick` uniforme entre 2 y min(mitad del nivel, PF
  disponibles); sin RNG si solo cabe 2. Se ofrece solo con ≥2 PF, tras una
  acción Atacar de este turno y con ≥1 enemigo.
- CD de salvación y característica de lanzamiento: la CD de PF del Monje
  (Sabiduría).
- Cono y salvación: los datos de Burning Hands (daño, tipo, salvación,
  mitad, escalado por nivel, tamaño del cono) salen de la API/fixture del
  hechizo, **NO** de este prompt. El cono lo resuelve la política de
  rules/area.py (solo enemigos).
- Sin espacios de conjuro: no consume ni exige espacios; el coste es solo
  en PF.
- **CAMINO B** (red de seguridad): el diseño congelado de hechizos de PJ
  **NO** permite lanzar sin espacios o subir de nivel. Implementa Searing
  Arc Strike como **ACCIÓN PROPIA** (como Elemental Burst, O31c: no pasa
  por Spellcasting) usando los datos de Burning Hands cargados de la API
  (daño base, escalado por nivel, salvación, mitad, cono). Anota en
  DUDAS y en TODO.md qué impidió el camino A.
- Efectos secundarios del hechizo (inflamar objetos): DATO.

---

### Nivel 11 — Searing Sunburst
- **EFECTO**. Es una **ACCIÓN** (no acción adicional, no Magic action, no
  es un hechizo): el Monje crea un orbe y lo lanza a un punto a ≤150 ft,
  que estalla en una esfera de luz radiante de 20 ft de radio. Cada
  criatura en la esfera hace una salvación de **CONSTITUCIÓN** contra la CD
  de PF; si falla recibe 2d6 de daño radiante; si supera **NO** recibe
  daño (no hay mitad).
- Cobertura total opuesta al centro: DATO (no hay cobertura ni posiciones).
- PF extra: el Monje puede gastar de 0 a 3 PF; cada PF aumenta el daño en
  2d6 (hasta 8d6 en total). `pick` uniforme entre 0 y min(3, PF
  disponibles); sin RNG si solo cabe 0.
- Alcance: los enemigos que devuelva la política de rules/area.py (solo
  enemigos; el Monje elige el punto). Se ofrece con ≥1 enemigo y no
  exige PF.
- Compite con Atacar y las demás acciones del turno por `pick` uniforme.
  El daño pasa por el flujo normal (resistencias, inmunidades,
  vulnerabilidades al radiante). No es un ataque: no hay crítico.
- Patrón: explosión con salvación de Elemental Burst (O31c), sin mitad
  al superar.

---

### Nivel 17 — Sun Shield
- **Luz**: el Monje irradia luz brillante a 30 ft y luz tenue otros 30 ft;
  puede apagarla o encenderla como acción adicional. **DATO** (no hay
  luz): se asume **SIEMPRE encendida**; apagarla no tiene efecto y no se
  ofrece.
- **EFECTO**. Si una criatura impacta al Monje con un ataque **CUERPO A
  CUERPO** mientras la luz está encendida (siempre), el Monje puede usar
  su **REACCIÓN** para hacer a esa criatura daño radiante igual a
  **5 + su mod de Sabiduría**. Sin coste de PF, sin tirada de ataque ni
  salvación.
- Comparte la única reacción por ronda con Deflect Attacks (O27e),
  Redirect Attack (O30c) y cualquier otra reacción del PJ: si en una
  misma ronda varias aplican, `pick` uniforme entre ellas; usar o no usar
  la reacción también es `pick` (sin RNG con una sola opción).
- Solo ataques cuerpo a cuerpo (arma o conjuro cuerpo a cuerpo). No se
  activa con ataques a distancia.
- Usa el mecanismo de represalias al recibir daño que ya exista (hook
  `defensa_ante_ataque` / `modify_incoming_damage` / lo que use
  rules/spells/reactions); respeta su semántica de momento (después del
  impacto) y de si funciona cuando el ataque deja al Monje a 0 PG. No la
  cambies; documéntala en DUDAS.
- El daño pasa por el flujo normal (resistencia/inmunidad al radiante).

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| LUZ (convención) | Monje siempre en penumbra/oscuridad; exigencia cumplida; no hay parámetros de luz |
| Radiant Sun Bolt | Ataque de hechizo a distancia (spell_attack=True); 1dAM+Des radiante; dado duplica en crítico; NO Stunning Strike; opción en cada ataque de Atacar; `pick` uniforme |
| Radiant Sun Bolt (bonus) | 1 PF, 2 ataques; solo si usó Sun Bolt en Atacar este turno; Heightened Focus NO mejora; `pick` por ataque |
| Searing Arc Strike | CAMINO B: acción propia tipo Elemental Burst; Burning Hands de fixture; 2 PF mín, máx nivel//2 PF; cono solo enemigos; CD = CD PF (Sab) |
| Searing Sunburst | Acción (no bonus, no magia); esfera 20 ft; salvación CON CD PF; fallo 2d6+2d6/PF extra (máx 3 PF); éxito = 0 daño; sin crítico |
| Sun Shield | Reacción a melee hit; 5+Sab radiante; comparte reacción (pick); solo melee; luz siempre encendida (dato) |
| Orden acción/bonus | Sun Bolt bonus y Arc Strike requieren acción adicional DESPUÉS de Atacar; si motor resuelve bonus antes, quedan como DATO (caso Kensei's Shot O32c, Shadow Step O36c) |
| LUZ | Convención global: Monje siempre en penumbra/oscuridad; no hay parámetros de luz |

---

## DUDAS DE REGLA

1. **Radiant Sun Bolt — "golpe de Flurry"**: ¿Cómo distinguir golpes de Flurry vs acción Atacar vs Martial Arts? Implementado con flag `ctx.in_flurry` en `FlurryOfBlowsAction`. Si el motor cambia el orden de resolución, revisar.
2. **Sun Bolt bonus — Heightened Focus**: El texto dice "dos ataques" sin mencionar la mejora de nivel 10. Decidido: NO mejora (siempre 2 ataques). Anotado en DUDAS.
3. **Searing Arc Strike — camino A vs B**: El diseño de hechizos de PJ está CONGELADO (no permite lanzar sin espacios ni subir nivel). Tomado **CAMINO B**: acción propia estilo Elemental Burst. Anotado en DUDAS y TODO.md.
4. **Searing Arc Strike — orden acción/bonus**: Requiere acción Atacar previa en el mismo turno. Si motor resuelve bonus antes, efecto anulado (caso Kensei's Shot O32c, Shadow Step O36c). Anotado en DUDAS.
5. **Searing Sunburst — "esfera"**: `area.py` con solo enemigos (el Monje elige el punto, aliados fuera). Cobertura total = dato.
5. **Sun Shield — Invisible/True Seeing**: Criaturas que ignoran Invisible siguen la lógica existente (visión verdadera, vista ciega). No se modela visibilidad.
6. **LUZ**: Convención global: Monje siempre en penumbra/oscuridad. No hay parámetros de luz en API pública.

---

## Tests

Archivo: `tests/clases/monk/test_sun_soul.py` (27 tests)

Cubre:
- Registro y ValueError por nivel/clase
- Radiant Sun Bolt: ataque de hechizo a distancia con bono competencia+Des; daño radiante = dAM+Des (mín 1); opción en cada ataque de Atacar; NO Stunning Strike; NO cuenta como golpe sin armas; respeta resist/inmunidad radiante
- Sun Bolt bonus: acción adicional 1 PF, 2 ataques; solo si usó Sun Bolt en Atacar; no mejora con Heightened Focus; no se ofrece sin PF
- Searing Arc Strike: 2 PF mín, máx nivel//2 PF; Burning Hands de fixture; cono solo enemigos; CD PF; escalado por nivel; solo tras acción Atacar; 1/turno
- Searing Sunburst: acción, esfera 20 ft (area.py), salvación CON CD PF, fallo 2d6+2d6/PF (máx 3 PF), éxito 0 daño; respeta resist/inmunidad; no crítico; PF extra 0-3
- Sun Shield: reacción tras melee hit, 5+Sab radiante, comparte reacción (pick), 1/turno, solo melee, luz dato
- LUZ: sin parámetros de luz en API pública
- Reproducibilidad: combate completo semilla fija niveles 3, 6, 17
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements, Kensei, Long Death, Mercy, Open Hand, Shadow idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/sun_soul.py`
- `tests/clases/monk/test_sun_soul.py`
- `docs/clases/sun_soul.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: SunSoulFeatures, apply_sun_soul)
- `dnd_sim/rules/classes/monk/actions.py` (punto de extensión `get_flurry_cost_modifier` ya existía; se amplió docstring)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_sun_soul_17`)
- `TODO.md` (plan O37 + quita Sun Soul de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_sun_soul.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O37a: plan de Sun Soul y reconocimiento`
- `O37b: esqueleto de Sun Soul y Radiant Sun Bolt`
- `O37c: Radiant Sun Bolt como acción adicional`
- `O37d: Searing Arc Strike`
- `O37e: Searing Sunburst`
- `O37f: Sun Shield`
- `O37g: cierre de Sun Soul`
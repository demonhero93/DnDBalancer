# Warrior of the Open Hand (PHB 2024)

## Resumen

Implementación de la subclase **Warrior of the Open Hand** para el Monje PHB 2024.

- **Fuente**: Player's Handbook 2024
- **Clase base**: Monk (PHB 2024)
- **Niveles de rasgo**: 3, 6, 11, 17
- **Recurso**: Puntos de Enfoque (PF) en lugar de ki; CD = 8 + mod Sab + competencia

---

## Rasgos por nivel

### Nivel 3 — Open Hand Technique

- EFECTO PARCIAL. Cuando el Monje **IMPACTA** a una criatura con un ataque **DADO POR Flurry of Blows** (los golpes del propio Flurry; NO el golpe adicional de Martial Arts ni los de la acción Atacar), puede imponerle UNO de estos efectos:
  a) **Addle**: la criatura no puede hacer ataques de oportunidad hasta el inicio de su siguiente turno. **DATO SIN EFECTO** (no se modelan los ataques de oportunidad).
  b) **Push**: la criatura hace una salvación de Fuerza; si falla, es empujada hasta 15 ft alejándose del Monje. **DATO SIN EFECTO** (no hay posiciones).
  c) **Topple**: la criatura hace una salvación de Destreza; si falla, queda **Prone** (Derribada). **EFECTO**.
- Decisión confirmada por el maintainer: como Addle y Push no tienen efecto simulable, el Monje impone **Topple SIEMPRE** que el objetivo no esté ya Prone y pueda quedar Prone (si no hay inmunidad a Prone; hook `blocks_condition`). No hay `pick` de elección entre opciones ni de usar o no usar; no cuesta PF. Si el objetivo ya está Prone o es inmune, no ocurre nada ni se consume RNG.
- Condición **Prone**: reutiliza la que ya modela el motor (Trip Attack del Battle Master, maestría Topple, etc.) con sus efectos (ventaja a ataques cuerpo a cuerpo contra la criatura y desventaja a los de a distancia; desventaja en los ataques de la propia criatura; levantarse). No cambies esa semántica.
- Orden dentro de un Flurry: el efecto se resuelve justo después del impacto, así que los golpes siguientes del mismo Flurry ya se benefician de que el objetivo esté Prone.
- Detección de origen Flurry: se usa una marca en el `CombatContext` (`in_flurry = True`) que se pone en `FlurryOfBlowsAction.execute()` antes del bucle de golpes y se quita después. En `after_dealing_hit` se comprueba `ctx.in_flurry`.

---

### Nivel 6 — Wholeness of Body

- **EFECTO**. Acción adicional: el Monje tira su dado de Artes Marciales y recupera PG iguales al resultado más su mod de Sabiduría (mínimo 1 PG recuperado), sin superar sus PG máximos. No cuesta PF.
- Usos: tantos como el mod de Sabiduría (mínimo 1) **POR COMBATE** (el combate no tiene descansos), con el mismo patrón de reserva y reinicio por combate que Flurry of Healing and Harm (O34e).
- Se ofrece solo si quedan usos y los PG del Monje son inferiores a su máximo. Compite con Flurry of Blows, Patient Defense, el golpe adicional y las demás acciones adicionales por `pick` uniforme. Usa el mecanismo de curación que ya exista (el de Hand of Healing, O34c) y su semántica a 0 PG; no la cambies.

---

### Nivel 11 — Fleet Step

- **DATO SIN EFECTO**. Texto de referencia: cuando el Monje usa una acción adicional que no sea Step of the Wind, puede usar además Step of the Wind justo después como parte de esa acción. Step of the Wind es un dato sin efecto en el Monk base (movimiento) y esta subclase no lo modifica: regístralo con su nivel y documéntalo, y no lo ofrezcas.

---

### Nivel 17 — Quivering Palm

- **EFECTO**. Dos fases:
  1) **Iniciar las vibraciones**. Cuando el Monje impacta a una criatura con un **golpe sin armas** (de cualquier origen), puede gastar **4 PF** para iniciar vibraciones imperceptibles en ella. Duran un número de días igual a su nivel de Monje (es decir, todo el combate). Son inofensivas hasta que se terminan (fase 2).
     - Solo puede haber **UNA** criatura con vibraciones a la vez: se ofrece iniciarlas solo si no hay otra criatura con vibraciones activas, hay ≥4 PF y el objetivo está vivo.
     - Decisión: `pick` uniforme por golpe elegible entre iniciarlas o no.
     - Si la criatura con vibraciones muere por cualquier causa, las vibraciones terminan.
  2) **Terminarlas**. Cuando el Monje usa la acción Atacar, puede renunciar a **UNO de los ataques** para terminar las vibraciones. (La alternativa del texto, gastar la acción entera, está DOMINADA por ésta y no se ofrece; anótalo en DUDAS.) Ambos deben estar en el mismo plano: siempre cierto en el simulador. Al terminarlas, la criatura hace una salvación de **Constitución**: si falla recibe **10d12** de daño de **fuerza** (Force); si supera, la mitad (redondeo hacia abajo). El daño pasa por el flujo normal de daño (resistencia/inmunidad al daño de fuerza, rasgos de supervivencia a 0 PG de monstruos). No es un ataque: no hay crítico ni tirada de ataque. Usa el mismo mecanismo de salvación y daño con mitad que Breath of the Dragon (O28c) y la misma sustitución de ataque de la acción Atacar.
     - Se ofrece solo si hay una criatura con vibraciones viva. En cada hueco de ataque de la acción Atacar: `pick` uniforme entre atacar con normalidad o terminar las vibraciones (sin RNG si no hay vibraciones activas).
     - Puede terminarlas en el mismo turno en que las inició (sustituyendo el siguiente ataque de la acción Atacar). Anótalo en DUDAS.
  - Terminarlas de forma inofensiva sin acción no tiene efecto mecánico y no se modela.
  - Estado de vibraciones: marca sobre el objetivo (referencia al Monje) con el patrón de marcas ya existente (Scout, Stunning Strike). Se limpia al terminar el combate y no puede afectar a otro combate.

---

## Decisiones de simulación

| Rasgo | Decisión |
|-------|----------|
| Open Hand Technique | Solo Topple tiene efecto (Addle, Push = datos); siempre Topple si procede; 1/Flurry; gratis; solo golpes de Flurry; Prone 1 ronda |
| Wholeness of Body | Acción adicional, gratis; cura dAM+Sab (mín 1); usos = mod Sab (mín 1)/combate; no si HP=max; reset en reset() |
| Fleet Step | Dato sin efecto (no se ofrece) |
| Quivering Palm (inicio) | 4 PF; golpe sin armas que impacta; 1 objetivo a la vez; pick iniciar; 4 PF; fin si objetivo muere |
| Quivering Palm (fin) | Sustituye 1 ataque de acción Atacar; pick por hueco; salvación CON CD PF; 10d12 fuerza; mitad si éxito; no crítico; fin si objetivo muere |

---

## DUDAS DE REGLA

1. **Open Hand Technique — "golpe de Flurry"**: ¿Cómo distinguir golpes de Flurry vs acción Atacar vs Martial Arts? Implementado con flag `ctx.in_flurry` en `FlurryOfBlowsAction`. Si el motor cambia el orden de resolución, revisar.
2. **Quivering Palm — "acción entera vs un ataque"**: El texto ofrece "gastar la acción" O "renunciar a un ataque". La segunda DOMINA a la primera (más flexible). Solo se ofrece la sustitución de 1 ataque.
3. **Quivering Palm — mismo turno**: Puede iniciarse y terminarse en el mismo turno (Flurry inicia, Atacar termina). Documentado.
4. **Quivering Palm — muerte del objetivo**: Si el objetivo muere antes de terminar, las vibraciones terminan sin efecto. El motor limpia la marca.
5. **Quivering Palm — plano**: "Mismo plano" siempre cierto en simulador sin planos.
6. **Fleet Step — Step of the Wind**: Step of the Wind es dato sin efecto (movimiento). Fleet Step no añade nada.

---

## Tests

Archivo: `tests/clases/monk/test_open_hand.py` (31 tests)

Cubre:
- Registro y ValueError por nivel/clase
- Open Hand Technique: Topple solo en golpes de Flurry que impactan; no en acción Atacar ni Martial Arts; Prone 1 ronda; no si ya Prone o inmune; solo si `ctx.in_flurry`
- Wholeness of Body: acción adicional gratis; cura dAM+Sab (mín 1) sin pasar max HP; usos = mod Sab (mín 1) por combate; reset en reset(); no si HP=max
- Fleet Step: dato sin efecto, no se ofrece
- Quivering Palm: inicio 4 PF, golpe sin armas, 1 objetivo, pick iniciar; fin sustituye 1 ataque de Atacar, pick por hueco, salvación CON CD PF, 10d12 fuerza (mitad si éxito), respeta resistencia/inmunidad fuerza, no crítico, fin si objetivo muere, puede iniciar y terminar mismo turno
- Reproducibilidad: combate completo semilla fija niveles 3, 6, 17
- RNG inalterado: Monk base, Ascendant Dragon, Astral Self, Drunken Master, Elements, Kensei, Long Death, Mercy idénticos

---

## Archivos modificados

### Nuevos
- `dnd_sim/rules/classes/monk/subclasses/open_hand.py`
- `tests/clases/monk/test_open_hand.py`
- `docs/clases/open_hand.md` (este archivo)

### Existentes
- `dnd_sim/rules/classes/monk/subclasses/__init__.py` (registro + reexport)
- `dnd_sim/rules/classes/monk/__init__.py` (SubclassDef en MONK_CLASS)
- `dnd_sim/__init__.py` (fachada: OpenHandFeatures, apply_open_hand)
- `dnd_sim/model/actions.py` (campo `in_flurry` en CombatContext)
- `dnd_sim/rules/classes/monk/actions.py` (flag `in_flurry` en FlurryOfBlowsAction)
- `dnd_sim/tools/dorado.py` (escenario `subclase_monk_open_hand_17`)
- `TODO.md` (plan O35 + quita Open Hand de pendientes)
- `PASOS-ANTERIORES.txt` (entradas por paso)

---

## Verificación

```bash
# Verificación rápida
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe tools/verificar.py --rapido

# Tests específicos
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest tests/clases/monk/test_open_hand.py -v

# Suite completa
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m pytest
```

---

## Commits

- `O35a: plan de Open Hand y reconocimiento`
- `O35b: esqueleto de Open Hand y Open Hand Technique`
- `O35c: Wholeness of Body y Fleet Step`
- `O35d: inicio de Quivering Palm`
- `O35e: fin de Quivering Palm`
- `O35f: cierre de Open Hand`
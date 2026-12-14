# College of Glamour (Colegio del Glamour)

**Fuente:** PHB 2024, p. 65-66

El Colegio del Glamour traza sus orígenes a la magia seductora del Feywild. Los bardos que estudian esta magia entretejen hilos de belleza y terror en sus canciones e historias, y los más poderosos entre ellos pueden cubrirse con una majestuosidad de otro mundo. Sus interpretaciones despiertan una añoranza melancólica por la inocencia perdida, evocan recuerdos inconscientes de miedos arraigados y tocan las emociones de los oyentes más endurecidos.

---

## Rasgos de Clase

### Nivel 3: Magia Seductora (Beguiling Magic)

Siempre tienes preparados los hechizos **Encantar Persona** (*Charm Person*) e **Imagen Espejo** (*Mirror Image*). Estos hechizos no cuentan contra tu límite de hechizos preparados.

Además, inmediatamente después de lanzar un hechizo de **Encantamiento** (*Enchantment*) o **Ilusión** (*Illusion*) usando un espacio de hechizo, puedes hacer que una criatura que puedas ver a 60 pies haga una tirada de salvación de Sabiduría contra tu CD de hechizo. En un fallo, el objetivo obtiene la condición **Encantado** (*Charmed*) o **Aterrorizado** (*Frightened*) (a tu elección) durante 1 minuto. El objetivo repite la tirada al final de cada uno de sus turnos, terminando el efecto en sí mismo con un éxito.

Una vez que usas este beneficio, no puedes usarlo de nuevo hasta que termines un **Descanso Largo**. También puedes recuperar su uso gastando un uso de tu **Inspiración Barda** (no requiere acción).

**Mecánica en el simulador:**
- Trigger: post-casting de hechizo Enchantment/Illusion con slot
- Objetivo: 1 criatura a 60 pies (enemigo)
- Tirada: Sabiduría vs CD de hechizo del bardo
- Efecto: Charmed o Frightened (elige el bardo) 1 min (10 rondas), repite save cada turno
- Uso: 1/Descanso Largo, recuperable gastando 1 Inspiración Barda (no action)

---

### Nivel 3: Manto de Inspiración (Mantle of Inspiration)

Puedes entretejer magia feérica en una canción o danza para infundir vigor a otros. Como **Acción Bonus**, puedes gastar un uso de Inspiración Barda, tirando un dado de Inspiración Barda. Al hacerlo, elige un número de otras criaturas a 60 pies de ti, hasta un número igual a tu modificador de Carisma (mínimo 1). Cada una de esas criaturas gana un número de **Puntos de Golpe Temporales** igual a **dos veces** el número sacado en el dado de Inspiración Barda, y luego cada una puede usar su **Reacción** para moverse hasta su velocidad sin provocar Ataques de Oportunidad.

**Mecánica en el simulador:**
- Tipo: Acción Bonus
- Coste: 1 uso de Inspiración Barda
- Dado: se tira el dado de Inspiración Barda (d6/d8/d10/d12 según nivel)
- PG Temporales: 2 × resultado del dado
- Objetivos: hasta mod CHA aliados a 60 pies (mín 1, excluye al bardo)
- Extra: cada objetivo puede usar Reacción para moverse su velocidad sin OA (dato sin efecto en modelo sin posiciones)
- Política de uso: 50% probabilidad (RECKLESS_USE_PROBABILITY)

---

### Nivel 6: Manto de Majestad (Mantle of Majesty)

Siempre tienes preparado el hechizo **Comando** (*Command*). Este hechizo no cuenta contra tu límite de hechizos preparados.

Como **Acción Bonus**, lanzas *Comando* sin gastar un espacio de hechizo, y asumes una apariencia ultraterrena durante 1 minuto o hasta que pierdas la **Concentración**. Durante este tiempo, puedes lanzar *Comando* como Acción Bonus sin gastar un espacio de hechizo.

Cualquier criatura **Encantada por ti** falla automáticamente su tirada de salvación contra el *Comando* que lanzas con este rasgo.

Una vez que usas este rasgo, no puedes usarlo de nuevo hasta que termines un **Descanso Largo**. También puedes recuperar su uso gastando un espacio de hechizo de **nivel 3 o superior** (no requiere acción).

**Mecánica en el simulador:**
- Tipo: Acción Bonus (activación), luego Concentración 1 min (10 rondas)
- Coste inicial: 1/Descanso Largo (gratis)
- Recarga: gastar slot nivel 3+ (no action)
- Efecto continuo: *Comando* como Acción Bonus sin slot
- Auto-fallo: criaturas Charmed por el bardo fallan save vs Command automáticamente
- Termina: al perder Concentración, 10 rondas, o Incapacitado
- Política de uso: 50% probabilidad

---

### Nivel 14: Majestad Inquebrantable (Unbreakable Majesty)

Como **Acción Bonus**, puedes asumir una presencia majestuosa mágica durante 1 minuto o hasta que tengas la condición **Incapacitado**. Durante este tiempo, cada vez que una criatura te golpee con una tirada de ataque por **primera vez en un turno**, el atacante debe superar una tirada de salvación de Carisma contra tu CD de hechizo, o el ataque falla en su lugar, ya que la criatura se estremece ante tu majestuosidad.

Una vez que asumes esta presencia majestuosa, no puedes hacerlo de nuevo hasta que termines un **Descanso Corto o Largo**.

**Mecánica en el simulador:**
- Tipo: Acción Bonus
- Coste: 1/Descanso Corto o Largo
- Duración: 1 min (10 rondas) o hasta Incapacitado
- Efecto: primer golpe por atacante por turno → save CHA vs CD hechizo o ataque falla
- Contador: se resetea al inicio del turno del bardo
- Política de uso: 50% probabilidad

---

## Hechizos Siempre Preparados

| Nivel | Hechizos |
|-------|----------|
| 3 | *Charm Person* (Encantar Persona), *Mirror Image* (Imagen Espejo) |
| 6 | *Command* (Comando) |

Estos hechizos **no cuentan** contra el límite de hechizos preparados del bardo.

---

## Resumen de Recursos

| Rasgo | Frecuencia | Recarga |
|-------|------------|---------|
| Beguiling Magic (trigger reactivo) | 1/Descanso Largo | Descanso Largo o 1 Inspiración Barda (no action) |
| Mantle of Inspiration | Por uso (gasta 1 Inspiración) | Descanso Corto/Largo (vía Font of Inspiration) |
| Mantle of Majesty | 1/Descanso Largo | Descanso Largo o slot nivel 3+ (no action) |
| Unbreakable Majesty | 1/Descanso Corto o Largo | Descanso Corto o Largo |

---

## Implementación en el Simulador

### Archivos Principales

- `dnd_sim/core/classes/bard.py` — Tablas y funciones puras (constantes, cálculos)
- `dnd_sim/rules/classes/bard/subclasses/glamour.py` — Trait `GlamourFeatures` + `apply_glamour`
- `dnd_sim/rules/classes/bard/subclasses/actions.py` — Acciones `MantleOfInspirationAction`, `MantleOfMajestyAction`, `UnbreakableMajestyAction`

### Registro

```python
# En dnd_sim/rules/classes/bard/__init__.py
"glamour": SubclassDef(
    name="College of Glamour", class_name="bard",
    min_level=3, apply=apply_glamour,
),
```

### Hooks Integrados en `BardFeatures`

| Hook | Rasgo | Descripción |
|------|-------|-------------|
| `on_spell_cast` | Beguiling Magic | Post Enchantment/Illusion spell slot → trigger |
| `on_damage_taken` | Unbreakable Majesty | Primer golpe/atacante/turno → save CHA o miss |
| `on_concentration_lost` | Mantle of Majesty | Termina Mantle of Majesty si se pierde concentración |
| `on_spell_resolve` | Mantle of Majesty | Command auto-fail si objetivo Charmed por bardo |
| `on_turn_start` | Ambos mantos | Decrementa duraciones, limpia contadores |
| `on_short_rest` | Unbreakable Majesty | Recarga uso |
| `on_long_rest` | Todos | Recarga todos los usos |

### Acciones Disponibles

| Acción | Nivel | Tipo | Coste |
|--------|-------|------|-------|
| `MantleOfInspirationAction` | 3 | Bonus Action | 1 Inspiración Barda |
| `MantleOfMajestyAction` | 6 | Bonus Action | 1/LR o slot 3+ |
| `UnbreakableMajestyAction` | 14 | Bonus Action | 1/SR/LR |

---

## Notas de Diseño

1. **Beguiling Magic**: El bardo elige Charmed vs Frightened al fallar el objetivo (implementado como 50/50 aleatorio). La condición dura 10 rondas con save repetido cada turno del objetivo.

2. **Mantle of Inspiration**: No incluye al propio bardo ("other creatures"). El movimiento por Reacción sin OA es "dato sin efecto" en el modelo sin posiciones/tablero.

3. **Mantle of Majesty**: "Charmed by you" incluye objetivos de Beguiling Magic. El auto-fallo en save vs Command se implementa marcando al objetivo antes de resolver el hechizo.

4. **Unbreakable Majesty**: "First time on a turn" = por atacante por turno del atacante. El contador se resetea en `on_turn_start` del bardo.

5. **Política de uso**: Todas las acciones opcionales usan `RECKLESS_USE_PROBABILITY = 0.5` (50% deciden usarla cuando están disponibles).

---

## Verificación

- ✅ Arquitectura (capas core/rules separadas)
- ✅ Registro en `BARD_CLASS` con key `"glamour"`
- ✅ Fachadas actualizadas (`rules/classes/__init__.py`, `dnd_sim/__init__.py`)
- ✅ Documentación en `docs/clases/bard/glamour.md`
- ✅ AGENTS.md actualizado (6 subclases: Lore, Valor, Creation, Dance, Eloquence, Glamour)
- ✅ Tests de arquitectura, capas, dorado, mapa, puntos pasan
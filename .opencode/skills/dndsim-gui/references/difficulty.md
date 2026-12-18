# Dificultad oficial vs simulada — dndsim-gui

## Dificultad OFICIAL (SRD 5.2.1, edición 2024)

### Regla canónica

- **Tres niveles**: **Baja**, **Moderada**, **Alta**.
- **Presupuesto XP por personaje** depende del **nivel** del personaje.
- **NO hay multiplicador por número de monstruos** (a diferencia de ediciones anteriores).
- **XP total del encuentro** = suma del XP de cada monstruo individual.
  - XP por monstruo: campo `xp` de la ficha de la API, o tabla de CR si no viene.
- **Presupuesto del grupo** = suma del presupuesto de **cada PJ** (si niveles mixtos, se suma el de cada uno).
- **Etiqueta** = la dificultad **más baja** cuyo presupuesto cubre el XP total.
  - Si XP total ≤ presupuesto Baja → "Baja"
  - Si XP total ≤ presupuesto Moderada → "Moderada"
  - Si XP total ≤ presupuesto Alta → "Alta"
  - Si XP total > presupuesto Alta → **"Superior a Alta"**

### Tabla de presupuesto XP (SRD 5.2.1)

Valores **oficiales** guardados en `xp_budget.json` (cargados al inicio, **NO de memoria**).

| Nivel PJ | Baja | Moderada | Alta |
|----------|------|----------|------|
| 1        |  50  |    75    | 100  |
| 2        | 100  |   150    | 200  |
| 3        | 150  |   225    | 350  |
| 4        | 250  |   375    | 500  |
| 5        | 500  |   750    | 1100 |
| 6        | 600  |   900    | 1400 |
| 7        | 750  |  1100    | 1700 |
| 8        | 900  |  1400    | 2100 |
| 9        | 1100 |  1600    | 2400 |
| 10       | 1200 |  1900    | 2800 |
| 11       | 1600 |  2400    | 3600 |
| 12       | 2000 |  3000    | 4500 |
| 13       | 2100 |  3100    | 5100 |
| 14       | 2400 |  3600    | 5700 |
| 15       | 2800 |  4200    | 6400 |
| 16       | 3200 |  4800    | 7200 |
| 17       | 3900 |  5900    | 8800 |
| 18       | 4200 |  6300    | 9500 |
| 19       | 4900 |  7300    | 10900 |
| 20       | 5700 |  8500    | 12700 |

**Comprobación rápida**: nivel 5 = 500/750/1100 por PJ. 4 PJ nivel 5 = 2000/3000/4400 XP totales.

### Cálculo en backend

```python
# Pseudocódigo
def calculate_official_difficulty(party_levels: list[int], monsters_xp: list[int]) -> str:
    # 1. Presupuesto por nivel (desde xp_budget.json)
    budget_per_level = load_xp_budget()  # {1: {"low": 50, "med": 75, "high": 100}, ...}
    
    # 2. Presupuesto total del grupo = suma por cada PJ
    total_budget = {"low": 0, "med": 0, "high": 0}
    for lvl in party_levels:
        b = budget_per_level[lvl]
        total_budget["low"] += b["low"]
        total_budget["med"] += b["med"]
        total_budget["high"] += b["high"]
    
    # 3. XP total del encuentro
    encounter_xp = sum(monsters_xp)
    
    # 4. Etiqueta
    if encounter_xp <= total_budget["low"]:
        return "Baja"
    if encounter_xp <= total_budget["med"]:
        return "Moderada"
    if encounter_xp <= total_budget["high"]:
        return "Alta"
    return "Superior a Alta"
```

### UI: Medidor oficial (en vivo en zona Enemigos)

- Barrita visual: `[#|#----|-----|-----]` con 3 segmentos (Baja, Moderada, Alta).
- Etiqueta dinámica: **Baja / Moderada / Alta / Superior a Alta**.
- Tooltip al pasar ratón:
  ```
  Presupuesto grupo (4 PJ niv.5): 2.000 / 3.000 / 4.400 XP
  XP encuentro: 2.075
  → Dificultad: Moderada
  ```

---

## Dificultad SIMULADA (estimación probabilística)

### Definición

Estimación basada en **resultados de la simulación** (un único combate, no el promedio de n):

- **P(algún PJ cae)** = probabilidad de que al menos un PJ llegue a 0 PV en un combate.
- **P(derrota)** = probabilidad de que el grupo de PJ pierda (todos caen o huyen).

### Umbrales iniciales (VALIDADOS por autor, editables en ajustes)

Guardados en **`difficulty_thresholds.json`** con comentario:
> Valores de partida, calibrar con ejecuciones reales.

```json
{
  "simulated": {
    "low_max_p_fall": 0.25,      // Baja si P(PJ cae) < 25%
    "medium_max_p_fall": 0.60,   // Moderada 25-60%
    // Alta si P(PJ cae) > 60%  O  P(derrota) > 5%
    "high_min_p_fall": 0.60,
    "high_max_p_defeat": 0.05,
    // Superior si P(derrota) > 25%
    "extreme_min_p_defeat": 0.25
  }
}
```

### Algoritmo de etiqueta simulada

```python
def calculate_simulated_difficulty(p_fall: number, p_defeat: number, thresholds: dict) -> str:
    t = thresholds["simulated"]
    if p_defeat > t["extreme_min_p_defeat"]:
        return "Superior"
    if p_fall > t["high_min_p_fall"] or p_defeat > t["high_max_p_defeat"]:
        return "Alta"
    if p_fall > t["low_max_p_fall"]:
        return "Moderada"
    return "Baja"
```

### UI: Medidor simulado (junto al oficial en Resultados > Resumen)

- Misma barrita visual 3 segmentos + "Superior".
- Etiqueta: **Baja / Moderada / Alta / Superior**.
- **Tooltip obligatorio**:
  > "Dificultad simulada: estimación basada en un único combate (P(PJ cae)=XX%, P(derrota)=YY%). No sustituye a la tabla oficial SRD 5.2.1 basada en presupuesto de XP."
- Los umbrales son **editables en Ajustes** (pestaña "Dificultad") → persisten en `difficulty_thresholds.json`.

---

## Archivos de datos requeridos

### `xp_budget.json` (solo lectura, versión fija SRD 5.2.1)

```json
{
  "source": "SRD 5.2.1 (2024), tabla presupuesto XP por nivel",
  "budget": {
    "1":  { "low": 50,   "med": 75,   "high": 100  },
    "2":  { "low": 100,  "med": 150,  "high": 200  },
    "3":  { "low": 150,  "med": 225,  "high": 350  },
    "4":  { "low": 250,  "med": 375,  "high": 500  },
    "5":  { "low": 500,  "med": 750,  "high": 1100 },
    "6":  { "low": 600,  "med": 900,  "high": 1400 },
    "7":  { "low": 750,  "med": 1100, "high": 1700 },
    "8":  { "low": 900,  "med": 1400, "high": 2100 },
    "9":  { "low": 1100, "med": 1600, "high": 2400 },
    "10": { "low": 1200, "med": 1900, "high": 2800 },
    "11": { "low": 1600, "med": 2400, "high": 3600 },
    "12": { "low": 2000, "med": 3000, "high": 4500 },
    "13": { "low": 2100, "med": 3100, "high": 5100 },
    "14": { "low": 2400, "med": 3600, "high": 5700 },
    "15": { "low": 2800, "med": 4200, "high": 6400 },
    "16": { "low": 3200, "med": 4800, "high": 7200 },
    "17": { "low": 3900, "med": 5900, "high": 8800 },
    "18": { "low": 4200, "med": 6300, "high": 9500 },
    "19": { "low": 4900, "med": 7300, "high": 10900 },
    "20": { "low": 5700, "med": 8500, "high": 12700 }
  }
}
```

### `difficulty_thresholds.json` (editable por usuario)

```json
{
  "_comment": "Valores de partida, calibrar con ejecuciones reales. Editar en Ajustes > Dificultad.",
  "simulated": {
    "low_max_p_fall": 0.25,
    "medium_max_p_fall": 0.60,
    "high_min_p_fall": 0.60,
    "high_max_p_defeat": 0.05,
    "extreme_min_p_defeat": 0.25
  }
}
```

---

## Resumen de diferencias clave

| Aspecto | Oficial (XP) | Simulada (Probabilidades) |
|---------|--------------|---------------------------|
| Base | Tabla SRD 5.2.1 | Simulación Monte Carlo (n combates) |
| Métrica | XP total vs presupuesto por nivel | P(PJ cae), P(derrota) |
| Monstruos | Suma XP individual, **sin multiplicador** | Comportamiento real (acciones, legendarias, IA) |
| Grupo | Suma presupuesto por PJ (niveles mixtos OK) | Composición real (clases, subclases, sinergias) |
| Precisión | Regla de diseño de encuentros | Estimación empírica, depende de IA y n |
| Uso | Diseño de aventuras, balance oficial | Ajuste fino, "qué tan peligroso se siente" |

---

## Verificación

- Cargar `xp_budget.json` al iniciar backend. Validar estructura.
- `difficulty_thresholds.json`: si no existe, crear con defaults arriba. Si existe, cargar y validar claves.
- Test unitario: nivel 5 × 4 PJ + troll (1800 XP) + 3×goblin (50 XP c/u) + goblin boss (200 XP) = 2075 XP → **Moderada** (2000 ≤ 2075 ≤ 3000).
#!/usr/bin/env python3
"""
Genera xp_budget.json desde el PDF del SRD 5.2.1 con metadatos de fuente.

El script usa la tabla verificada manualmente del PDF (páginas 221-222)
y genera un JSON con:
- Niveles 1-20 con low/moderate/high
- Campo 'source' con documento, versión, páginas, fecha de extracción
"""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path


JSON_PATH = Path(__file__).parents[1].parent / "gui" / "backend" / "xp_budget.json"


# Tabla oficial verificada del PDF SRD 5.2.1 (páginas 221-222)
# Formato: nivel -> (baja, moderada, alta)
PDF_TABLE = {
    1: (50, 75, 100),
    2: (100, 150, 200),
    3: (150, 225, 400),
    4: (250, 375, 500),
    5: (500, 750, 1100),
    6: (600, 1000, 1400),
    7: (750, 1300, 1700),
    8: (1000, 1700, 2100),
    9: (1300, 2000, 2600),
    10: (1600, 2300, 3100),
    11: (1900, 2900, 4100),
    12: (2200, 3700, 4700),
    13: (2600, 4200, 5400),
    14: (2900, 4900, 6200),
    15: (3300, 5400, 7800),
    16: (3800, 6100, 9800),
    17: (4500, 7200, 11700),
    18: (5000, 8700, 14200),
    19: (5500, 10700, 17200),
    20: (6400, 13200, 22000),
}


def build_xp_budget() -> dict:
    """Construye el JSON completo con metadatos de fuente."""
    levels = {}
    for nivel in range(1, 21):
        baja, moderada, alta = PDF_TABLE[nivel]
        levels[str(nivel)] = {
            "low": baja,
            "moderate": moderada,
            "high": alta,
        }

    return {
        "$schema": "https://json-schema.org/draft/2024-01/schema",
        "title": "XP Budget por nivel (SRD 5.2.1)",
        "description": (
            "Presupuesto de XP por personaje según nivel para cálculo de dificultad oficial "
            "(SRD 5.2.1, 2024). Fuente: https://dnd.wizards.com/articles/features/rules-and-rules-updates-5-2 "
            "(SRD 5.2.1 - Combat Encounter Difficulty). NO multiplicador por nº de monstruos. "
            "Etiqueta = dificultad más baja cuyo presupuesto cubre XP total; si supera todo -> 'Superior a Alta'."
        ),
        "source": {
            "document": "SRD 5.2.1 - Combat Encounter Difficulty",
            "version": "5.2.1",
            "pages": "221-222",
            "extraction_date": date.today().isoformat(),
            "extraction_method": "manual verification of PDF tables",
            "source_url": "https://dnd.wizards.com/articles/features/rules-and-rules-updates-5-2",
        },
        "levels": levels,
        "notes": [
            "Presupuesto de grupo = suma de presupuesto por PJ (niveles mixtos = suma).",
            "XP total = suma XP cada monstruo (campo xp o tabla CR).",
            "Sin multiplicador por número de monstruos (regla SRD 5.2.1).",
            "Etiqueta: Baja/Moderada/Alta = más baja que cubre XP; si supera Alta -> 'Superior a Alta'.",
        ],
    }


def main() -> int:
    print("Generando xp_budget.json desde tabla verificada del PDF SRD 5.2.1 (páginas 221-222)")

    print("Niveles:")
    for n in range(1, 21):
        t = PDF_TABLE[n]
        print(f"  {n}: low={t[0]}, moderate={t[1]}, high={t[2]}")

    xp_budget = build_xp_budget()

    # Escribir JSON
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(xp_budget, f, indent=2, ensure_ascii=False)

    print(f"\n✓ Generado: {JSON_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
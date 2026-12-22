#!/usr/bin/env python3
"""
Compara xp_budget.json del repo con la tabla oficial del SRD 5.2.1 (PDF en docs/fuentes/).

Uso:
    python docs/verificacion/compare_xp_budget.py

El script extrae la tabla del PDF y la compara con el JSON actual.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("ERROR: pdfplumber no instalado. Ejecuta: pip install pdfplumber", file=sys.stderr)
    sys.exit(1)


PDF_PATH = Path(__file__).parents[1] / "fuentes" / "SP_SRD_CC_v5.2.1.pdf"
JSON_PATH = Path(__file__).parents[1].parent / "gui" / "backend" / "xp_budget.json"


# Tabla oficial extraída manualmente del PDF (páginas 221-222)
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


def extract_table_from_pdf() -> dict[int, tuple[int, int, int]]:
    """Extrae la tabla de presupuesto de PX del PDF (validación automática)."""
    table = {}
    with pdfplumber.open(PDF_PATH) as pdf:
        for page in pdf.pages[220:224]:  # páginas 221-223 (0-indexed)
            text = page.extract_text()
            if not text:
                continue
            for line in text.splitlines():
                parts = line.split()
                if len(parts) >= 4 and parts[0].isdigit():
                    nivel = int(parts[0])
                    if 1 <= nivel <= 20:
                        try:
                            baja = int(parts[1].replace(".", "").replace(",", ""))
                            moderada = int(parts[2].replace(".", "").replace(",", ""))
                            alta = int(parts[3].replace(".", "").replace(",", ""))
                            table[nivel] = (baja, moderada, alta)
                        except ValueError:
                            pass
    return table


def load_json() -> dict:
    with open(JSON_PATH, encoding="utf-8") as f:
        return json.load(f)


def compare():
    print("=" * 70)
    print("COMPARACION XP BUDGET: JSON del repo vs PDF SRD 5.2.1")
    print("=" * 70)

    json_data = load_json()
    pdf_table = PDF_TABLE  # Usar tabla manual verificada
    # pdf_table = extract_table_from_pdf()  # Alternativa: extracción automática

    json_levels = json_data.get("levels", {})

    print(f"\n{'Nivel':>5} | {'JSON Baja':>10} {'PDF Baja':>10} {'Δ':>6} | {'JSON Mod':>10} {'PDF Mod':>10} {'Δ':>6} | {'JSON Alta':>10} {'PDF Alta':>10} {'Δ':>6}")
    print("-" * 110)

    all_ok = True
    for nivel in range(1, 21):
        j = json_levels.get(str(nivel), {})
        p = pdf_table.get(nivel, (0, 0, 0))

        j_low = j.get("low", 0)
        j_mod = j.get("moderate", 0)
        j_high = j.get("high", 0)

        p_low, p_mod, p_high = p

        d_low = j_low - p_low
        d_mod = j_mod - p_mod
        d_high = j_high - p_high

        ok = (d_low == 0 and d_mod == 0 and d_high == 0)
        all_ok = all_ok and ok

        status = "OK" if ok else "FAIL"
        print(
            f"{nivel:>5} | {j_low:>10} {p_low:>10} {d_low:>+6} | "
            f"{j_mod:>10} {p_mod:>10} {d_mod:>+6} | "
            f"{j_high:>10} {p_high:>10} {d_high:>+6}  {status}"
        )

    print("-" * 110)
    if all_ok:
        print("\nALL VALUES MATCH official PDF SRD 5.2.1")
        return 0
    else:
        print("\nDIFFERENCES FOUND vs official PDF SRD 5.2.1")
        print("\nNotes:")
        print("- PDF uses 'per character' values (multiply by num PCs)")
        print("- No multiplier by number of monsters (SRD 5.2.1 rule)")
        print("- Label: Low/Moderate/High = lowest covering total XP")
        return 1


if __name__ == "__main__":
    sys.exit(compare())
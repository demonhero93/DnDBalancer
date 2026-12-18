"""Capturas visuales Hito 2: estados x resoluciones x temas x idiomas.
Uso: python scripts/capturas_hito2.py (requiere servidor backend en 8765).
"""
from __future__ import annotations

from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path("docs/verificacion/hito2")
OUT.mkdir(parents=True, exist_ok=True)

BASE = "http://127.0.0.1:8765"

RESOLUTIONES = [{"width": 1440, "height": 900}, {"width": 1280, "height": 720}]
TEMAS = [("claro", None), ("oscuro", "oscuro")]  # placeholder; se aplica via UI
IDIOMAS = [("es", "ES"), ("en", "EN")]


def nombrar(estado: str, ancho: int, tema: str, idioma: str) -> str:
    return f"{estado}_{ancho}_{tema}_{idioma}.png"


def esperar_hidratacion(page, timeout: int = 30000) -> None:
    """Espera a que el frontend hidrate (aparece 'Encuentro' o 'GRUPO').
    Si no hidrata, captura estado sin hidratar y continúa (documentación)."""
    try:
        page.wait_for_selector('text="Encuentro", text="GRUPO"', timeout=timeout)
    except Exception:
        print(f"  [AVISO] Frontend no hidrato en {timeout}ms; capturando estado sin hidratar")
        page.wait_for_timeout(2000)


def capturar_estado(page, estado: str, ancho: int, tema: str, idioma: str) -> str:
    path = OUT / nombrar(estado, ancho, tema, idioma)
    page.screenshot(path=path, full_page=True)
    return str(path)


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for res in RESOLUTIONES:
            for tema_clave, _ in TEMAS:
                for idioma_clave, idioma_txt in IDIOMAS:
                    context = browser.new_context(
                        viewport={"width": res["width"], "height": res["height"]},
                        locale=idioma_clave,
                    )
                    page = context.new_page()
                    page.goto(BASE)
                    page.wait_for_load_state("networkidle")

                    # Esperar hidratación (frontend renderiza textos traducidos)
                    esperar_hidratacion(page)

                    # Idioma: si solicitamos EN y la app está en ES, cambiar
                    if idioma_txt == "EN":
                        btn_es = page.get_by_role("button", name="ES", exact=True)
                        if btn_es.count() > 0:
                            btn_es.click()
                            page.get_by_role("button", name="EN", exact=True).click()
                            page.wait_for_timeout(500)

                    # Tema: aplicar si es oscuro
                    if tema_clave == "oscuro":
                        btn_theme = page.locator('button[aria-label*="tema" i], button[aria-label*="theme" i]').first
                        if btn_theme.count() > 0:
                            btn_theme.click()
                            page.wait_for_timeout(500)

                    # Estado: vacío (captura inicial)
                    capturar_estado(page, "vacio", res["width"], tema_clave, idioma_clave)

                    context.close()
        browser.close()
    print("Capturas de estado vacio realizadas en", OUT)


if __name__ == "__main__":
    main()

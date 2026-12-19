"""FastAPI app factory y punto de entrada CLI para la GUI."""

from __future__ import annotations

import argparse
import webbrowser
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .paths import ensure_data_dirs, static_dir
from .routes import (
    catalog,
    catalog_status,
    difficulty,
    encounters,
    health,
    meta,
    monsters,
    party,
    simulation,
)
from .routes import version as version_route
from .services.simulation_runner import shutdown_executor


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    ensure_data_dirs()
    yield
    # Shutdown
    shutdown_executor()


def create_app() -> FastAPI:
    app = FastAPI(
        title="DnD Sim GUI",
        description="Backend para la interfaz gráfica del simulador D&D 5e",
        version="0.1.0",
        lifespan=lifespan,
    )

    # Rutas API
    app.include_router(health.router, prefix="/api")
    app.include_router(version_route.router, prefix="/api")
    app.include_router(catalog.router, prefix="/api")
    app.include_router(catalog_status.router, prefix="/api")
    app.include_router(difficulty.router, prefix="/api")
    app.include_router(meta.router, prefix="/api")
    app.include_router(monsters.router, prefix="/api")
    app.include_router(party.router, prefix="/api")
    app.include_router(simulation.router, prefix="/api")
    app.include_router(encounters.router, prefix="/api")

    # Estáticos (frontend compilado) - debe ir al final para no interceptar /api/*
    static_path = static_dir()
    if static_path.exists():
        app.mount("/", StaticFiles(directory=static_path, html=True), name="static")

    return app


def cli_entry() -> None:
    """Punto de entrada instalado: `dndsim-gui`."""
    parser = argparse.ArgumentParser(description="DnD Sim GUI - Servidor local")
    parser.add_argument(
        "--port", type=int, default=8765, help="Puerto del servidor (default: 8765)"
    )
    parser.add_argument(
        "--host", type=str, default="127.0.0.1", help="Host bind (default: 127.0.0.1)"
    )
    parser.add_argument(
        "--no-browser", action="store_true", help="No abrir navegador automáticamente"
    )
    parser.add_argument(
        "--dev",
        action="store_true",
        help="Modo desarrollo (usa servidor Vite para frontend, no estáticos compilados)",
    )
    parser.add_argument(
        "--reload", action="store_true", help="Recarga automática en cambios (solo --dev)"
    )
    args = parser.parse_args()

    ensure_data_dirs()

    if args.dev:
        # En modo dev, el frontend lo sirve Vite en otro puerto
        # Aquí solo arrancamos la API
        uvicorn.run(
            "gui.backend.main:create_app",
            host=args.host,
            port=args.port,
            reload=args.reload,
            factory=True,
            log_level="info",
        )
    else:
        # Producción: servimos estáticos compilados
        app = create_app()
        if not args.no_browser:
            url = f"http://{args.host}:{args.port}"
            # Pequeño delay para que el servidor esté listo
            import threading
            import time

            def open_browser():
                time.sleep(0.5)
                webbrowser.open(url)

            threading.Thread(target=open_browser, daemon=True).start()

        uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    cli_entry()

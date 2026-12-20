"""FastAPI app factory y punto de entrada CLI para la GUI."""

from __future__ import annotations

import argparse
import os
import signal
import sys
import webbrowser
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from .paths import cache_dir, data_dir, ensure_data_dirs, static_dir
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

# PID file path for process management
PID_FILE = data_dir() / "dndsim-gui.pid"
START_TIME = datetime.now()


def write_pid_file() -> None:
    """Write current process PID to file."""
    PID_FILE.parent.mkdir(parents=True, exist_ok=True)
    PID_FILE.write_text(str(os.getpid()))


def remove_pid_file() -> None:
    """Remove PID file on shutdown."""
    if PID_FILE.exists():
        PID_FILE.unlink()


def read_pid_file() -> int | None:
    """Read PID from file, return None if doesn't exist or invalid."""
    if not PID_FILE.exists():
        return None
    try:
        return int(PID_FILE.read_text().strip())
    except (ValueError, OSError):
        return None


def is_process_running(pid: int) -> bool:
    """Check if process with given PID is running."""
    if sys.platform == "win32":
        import ctypes
        return ctypes.windll.kernel32.OpenProcess(0x1000, False, pid) != 0
    else:
        try:
            os.kill(pid, 0)
            return True
        except (OSError, ProcessLookupError):
            return False


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    ensure_data_dirs()
    write_pid_file()
    yield
    # Shutdown
    shutdown_executor()
    remove_pid_file()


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

    # Endpoint de status con información detallada
    @app.get("/api/status", include_in_schema=False)
    async def status_endpoint() -> dict:
        """Status detallado del servidor con PID y uptime."""
        uptime_seconds = (datetime.now() - START_TIME).total_seconds()
        return {
            "status": "running",
            "pid": os.getpid(),
            "uptime_seconds": round(uptime_seconds, 2),
            "started_at": START_TIME.isoformat(),
            "data_dir": str(data_dir()),
            "static_dir": str(static_dir()),
            "frontend_available": static_dir().exists(),
        }

    # Estáticos (frontend compilado) - debe ir al final para no interceptar /api/*
    static_path = static_dir()
    if static_path.exists():
        app.mount("/", StaticFiles(directory=static_path, html=True), name="static")

    return app


def stop_server() -> int:
    """Stop the running server via PID file. Returns 0 on success."""
    pid = read_pid_file()
    if pid is None:
        print("Server is not running (no PID file found)")
        return 1
    
    if not is_process_running(pid):
        remove_pid_file()
        print(f"Server process (PID {pid}) not found, cleaning up PID file")
        return 1
    
    try:
        if sys.platform == "win32":
            import ctypes
            PROCESS_TERMINATE = 0x0001
            handle = ctypes.windll.kernel32.OpenProcess(PROCESS_TERMINATE, False, pid)
            if handle:
                ctypes.windll.kernel32.TerminateProcess(handle, 0)
                ctypes.windll.kernel32.CloseHandle(handle)
        else:
            os.kill(pid, signal.SIGTERM)
        print(f"Server stopped (PID {pid})")
        remove_pid_file()
        return 0
    except (ProcessLookupError, PermissionError) as e:
        print(f"Failed to stop server (PID {pid}): {e}")
        return 1


def status_server() -> int:
    """Check server status. Returns 0 if running, 1 if not."""
    pid = read_pid_file()
    if pid is None:
        print("Server is not running (no PID file found)")
        return 1
    
    if is_process_running(pid):
        print(f"Server is running (PID {pid})")
        return 0
    else:
        print(f"Server is not running (stale PID file for PID {pid})")
        remove_pid_file()
        return 1


def cli_entry() -> None:
    """Punto de entrada instalado: `dndsim-gui`."""
    parser = argparse.ArgumentParser(
        description="DnD Sim GUI - Servidor local con gestión de proceso",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  dndsim-gui start              Iniciar el servidor
  dndsim-gui start --port 3000  Iniciar en puerto diferente
  dndsim-gui stop               Detener el servidor
  dndsim-gui status             Verificar si está corriendo
  dndsim-gui --port 8080        Iniciar (opciones de servidor)
"""
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Comando a ejecutar")
    
    # Subcomando start
    start_parser = subparsers.add_parser("start", help="Iniciar el servidor")
    start_parser.add_argument(
        "--port", type=int, default=8765, help="Puerto del servidor (default: 8765)"
    )
    start_parser.add_argument(
        "--host", type=str, default="127.0.0.1", help="Host bind (default: 127.0.0.1)"
    )
    start_parser.add_argument(
        "--no-browser", action="store_true", help="No abrir navegador automáticamente"
    )
    start_parser.add_argument(
        "--dev", action="store_true", help="Modo desarrollo (API solo, sin frontend estático)"
    )
    start_parser.add_argument(
        "--reload", action="store_true", help="Recarga automática (solo --dev)"
    )
    
    # Subcomando stop
    subparsers.add_parser("stop", help="Detener el servidor")
    
    # Subcomando status
    subparsers.add_parser("status", help="Verificar estado del servidor")
    
    args = parser.parse_args()
    
    # Manejo de subcomandos
    if args.command == "stop":
        sys.exit(stop_server())
    elif args.command == "status":
        sys.exit(status_server())
    
    # Si no hay subcomando o es 'start', proceder con inicio del servidor
    ensure_data_dirs()

    if args.command == "start":
        args_dict = vars(args)
    else:
        # Default: run as start with defaults
        args_dict = {
            "port": args.port if hasattr(args, "port") else 8765,
            "host": args.host if hasattr(args, "host") else "127.0.0.1",
            "no_browser": args.no_browser if hasattr(args, "no_browser") else False,
            "dev": args.dev if hasattr(args, "dev") else False,
            "reload": args.reload if hasattr(args, "reload") else False,
        }
    
    if args_dict["dev"]:
        uvicorn.run(
            "gui.backend.main:create_app",
            host=args_dict["host"],
            port=args_dict["port"],
            reload=args_dict["reload"],
            factory=True,
            log_level="info",
        )
    else:
        app = create_app()
        if not args_dict["no_browser"]:
            url = f"http://{args_dict['host']}:{args_dict['port']}"
            import threading
            import time

            def open_browser():
                time.sleep(0.5)
                webbrowser.open(url)

            threading.Thread(target=open_browser, daemon=True).start()

        uvicorn.run(app, host=args_dict["host"], port=args_dict["port"], log_level="info")


if __name__ == "__main__":
    cli_entry()

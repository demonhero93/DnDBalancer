#!/usr/bin/env python3
"""
Script de lanzamiento para DnD Sim GUI.
Compila el frontend si es necesario y lanza el servidor.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"
DIST_DIR = FRONTEND_DIR / "dist"


def check_frontend() -> bool:
    """Check if frontend is built and up to date."""
    if not DIST_DIR.exists():
        return False
    
    # Check if any source file is newer than dist
    for src in list(FRONTEND_DIR.glob("src/**/*.ts*")) + list(FRONTEND_DIR.glob("src/**/*.tsx")):
        dest = DIST_DIR / src.relative_to(FRONTEND_DIR / "src").name
        dest = DIST_DIR / dest.name  # Vite writes differently
        if src.stat().st_mtime > dest.stat().st_mtime if dest.exists() else True:
            return False
    return True


def build_frontend() -> int:
    """Build frontend with npm. Returns 0 on success."""
    package_json = FRONTEND_DIR / "package.json"
    if not package_json.exists():
        print("Frontend package.json not found")
        return 1
    
    print("Building frontend...")
    try:
        result = subprocess.run(
            ["npm", "run", "build"],
            cwd=FRONTEND_DIR,
            check=True,
            capture_output=True,
            text=True,
        )
        print("Frontend built successfully")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"Frontend build failed: {e.stderr}")
        return 1
    except FileNotFoundError:
        print("npm not found. Please install Node.js.")
        return 1


def main() -> int:
    """Main entry point."""
    import argparse
    from gui.backend.main import create_app
    import uvicorn
    
    parser = argparse.ArgumentParser(description="DnD Sim GUI - Lanzador completo")
    parser.add_argument("--rebuild", action="store_true", help="Rebuild frontend even if up to date")
    parser.add_argument("--port", type=int, default=8765, help="Puerto del servidor")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Host bind")
    parser.add_argument("--no-browser", action="store_true", help="No abrir navegador")
    parser.add_argument("--dev", action="store_true", help="Modo desarrollo")
    args = parser.parse_args()
    
    # Build frontend if needed
    if not args.dev and not check_frontend() or args.rebuild:
        if build_frontend() != 0:
            return 1
    
    # Ensure data dirs exist
    from gui.backend.paths import ensure_data_dirs
    ensure_data_dirs()
    
    print(f"Starting server on http://{args.host}:{args.port}")
    print(f"PID file: {ensure_data_dirs().__dict__.get('data_dir', Path.cwd()) / 'dndsim-gui.pid'}")
    
    uvicorn.run(
        create_app(),
        host=args.host,
        port=args.port,
        log_level="info",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
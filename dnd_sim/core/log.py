"""Registro de líneas en el log del combate.

Función compartida por todos los módulos que añaden una línea al log del
contexto (``ctx.log``): antes estaba copiada como ``_log_line`` en siete
módulos (area, attach, conditions, legendary, saves, traits y usage).

Si el contexto no tiene log (combate no ``verbose``) no se hace nada y las
excepciones al escribir jamás interrumpen un combate.
"""
from __future__ import annotations

from typing import Any


class LogColor:
    """Códigos ANSI para colorear el log de combate."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Rondas y fases
    ROUND = "\033[1;36m"       # Bold cyan

    # Equipos
    PJ = "\033[32m"            # Green
    NPC = "\033[31m"           # Red

    # Ataques
    ATTACK = "\033[33m"        # Yellow
    HIT = "\033[33m"           # Yellow
    MISS = "\033[90m"          # Gray
    CRIT = "\033[1;31m"        # Bold red

    # Daño y curación
    DAMAGE = "\033[31m"        # Red
    HEAL = "\033[32m"          # Green

    # Condiciones y efectos
    CONDITION = "\033[35m"     # Magenta
    SAVE = "\033[34m"          # Blue
    SAVE_SUCCESS = "\033[32m"  # Green
    SAVE_FAIL = "\033[31m"     # Red

    # Especiales
    DEATH = "\033[1;37;41m"    # Bold white on red
    LEGENDARY = "\033[1;35m"   # Bold magenta
    RAGE = "\033[1;31m"        # Bold red
    SPELL = "\033[36m"         # Cyan
    UTILITY = "\033[33m"       # Yellow


def colorize(text: str, color: str, enabled: bool = True) -> str:
    """Aplica color ANSI si está habilitado."""
    if not enabled:
        return text
    return f"{color}{text}{LogColor.RESET}"


def log_line(ctx: Any, line: str, color: str | None = None, color_enabled: bool = True) -> None:
    """Añade ``line`` al log del combate si el contexto lo tiene.

    Args:
        ctx: Contexto de combate (puede tener atributo ``log``).
        line: Texto a añadir.
        color: Código de color ANSI opcional (p. ej. ``LogColor.HIT``).
        color_enabled: Si False, no aplica color aunque se pase ``color``.
    """
    log = getattr(ctx, "log", None)
    if log is None:
        return
    try:
        if color and color_enabled:
            line = colorize(line, color)
        log.append(line)
    except Exception:
        pass


__all__ = ["log_line", "LogColor", "colorize"]

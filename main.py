"""Ejemplo de uso: python main.py

Simulador de combate D&D 5e con logging coloreado y plantillas por clase.
"""
import random
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from dnd_sim import (load_monster, run_combat)
from dnd_sim.engine.stats import print_report, simulate

from cli import build_parser, handle_list_commands, setup_colors, _colorize_log_line
from party_builders import (
    _build_party,
    _build_party_random,
    _build_party_by_class,
    _build_party_by_subclasses,
    _build_party_diverse,
    _load_party,
)
from party_templates import (
    PARTY_TEMPLATES,
    PARTY_TEMPLATES_RANDOM,
    PARTY_TEMPLATES_BY_CLASS,
)


# Re-export para compatibilidad con tests
__all__ = [
    "PARTY_TEMPLATES",
    "PARTY_TEMPLATES_RANDOM",
    "PARTY_TEMPLATES_BY_CLASS",
]


def main() -> None:
    args = build_parser().parse_args()
    
    # Comandos de lista
    if handle_list_commands(args):
        return
    
    # Configurar colores
    color_enabled, _ = setup_colors(args)
    
    # Configurar probabilidad de utilitarias
    if args.utility_p is not None:
        from dnd_sim.rules import utility
        utility.UTILITY_ACTION_PROBABILITY = float(args.utility_p)
    
    # Cargar monstruos
    specs = args.monster if args.monster else ["troll:1", "goblin-minion:3", "goblin-boss:1"]
    monsters = _load_party(specs, legendary_p=args.legendary_p,
                           resistance_p=args.resistance_p,
                           legendary_points=args.legendary_points)
    
    # Construir grupo de PJ según opciones
    rng = random.Random(args.seed)
    
    if args.party_diverse:
        # Grupo diverso: clases distintas, subclase aleatoria
        party = _build_party_diverse(args.party_diverse, rng,
                                     reckless_p=args.reckless_p,
                                     charge_p=args.charge_p)
    elif args.party_subclass:
        # Subclases específicas
        party = _build_party_by_subclasses(args.party_subclass,
                                           reckless_p=args.reckless_p,
                                           charge_p=args.charge_p)
    elif args.party_class:
        # Filtrar por clase
        party = _build_party_by_class(args.party_class, args.party, rng,
                                      reckless_p=args.reckless_p,
                                      charge_p=args.charge_p)
    else:
        # Comportamiento original: aleatorio
        party = _build_party_random(args.party, rng,
                                    reckless_p=args.reckless_p,
                                    charge_p=args.charge_p)
    
    combatants = party + monsters
    
    # Un combate de ejemplo con semilla fija para el log.
    res = run_combat(combatants, random.Random(args.seed), verbose=True)
    
    # Imprimir log con colores
    for line in res.log:
        print(_colorize_log_line(line, color_enabled))
    
    winner_line = f"\nGanador: {res.winner} en {res.rounds} rondas"
    print(_colorize_log_line(winner_line, color_enabled))
    
    # Estadísticas
    report = simulate(combatants, n=args.simulations, seed=args.seed)
    print_report(report, json_output=args.json_report, color=color_enabled)


if __name__ == "__main__":
    main()
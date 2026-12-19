"""Debug del Eldritch Knight: hook ``modify_multiattack_options`` directo.

Convertido de script suelto (ejecutaba al importar y rompía la colección
de pytest) a test real. Ver ``tests/clases/fighter/test_eldritch_knight.py``.
"""

from __future__ import annotations

from dnd_sim import Abilities, Monster
from dnd_sim.model.actions import AttackEntry, MultiattackAction
from dnd_sim.rules.classes.fighter import EldritchKnightFeatures
from tests.clases.fighter.test_eldritch_knight import _ek
from tests.helpers import contexto as ctx


class _RngTruco:
    """pick elige siempre «truco» (índice 1 de ``["no", "truco"]``)."""

    def randrange(self, n):
        return n - 1


def test_ek_hook_modify_multiattack_options_sustituye_por_truco():
    # _ek convierte índices ("fire-bolt") a objetos Spell; pasar strings
    # a apply_eldritch_knight no está en el pool legal y lanza ValueError.
    ek = _ek(7, cantrips=["fire-bolt"], spells=["magic-missile"])
    victima = Monster(name="Orco", max_hp=100, ac=12,
                      abilities=Abilities(), attacks=[])

    # La acción de multiataque existe (chequeo original del script).
    multi = next(a for a in ek.actions if isinstance(a, MultiattackAction))
    assert multi is not None

    context = ctx(ek, [victima], rng=_RngTruco())
    context.in_attack_action = True

    trait = next(t for t in ek.traits if isinstance(t, EldritchKnightFeatures))
    chosen = [AttackEntry(attack_name="Espada larga", count=2)]
    # Firma real: (actor, chosen, ctx, rng) — ver MultiattackAction.execute.
    nuevo = trait.modify_multiattack_options(ek, chosen, context, context.rng)

    assert nuevo is not None
    assert [e.attack_name for e in nuevo] == ["Fire Bolt"]

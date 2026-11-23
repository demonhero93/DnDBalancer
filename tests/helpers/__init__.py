"""Constructores y utilidades de test compartidos (O3).

Cuerpos idénticos a los que había copiados en cada fichero de tests;
cada fichero los usa vía `from helpers import X as _n`.
"""


from __future__ import annotations

import json
import random
from pathlib import Path
from types import SimpleNamespace

from dnd_sim import Abilities, Attack, BarbarianFeatures, Monster, PlayerCharacter
from dnd_sim.data.loader import load_monster
from dnd_sim.model.actions import CombatContext, TurnResources

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


# abilities_1 — _abilities idéntico en 8 ficheros: test_giant.py, test_reckless.py, test_storm_herald.py, test_utility.py, test_wild_heart.py, test_wild_magic.py, test_world_tree.py, test_zealot.py
def abilities_1(**kwargs) -> Abilities:
    base = dict(str=16, dex=10, con=14, int=10, wis=10, cha=10)
    base.update(kwargs)
    return Abilities(**base)


# abilities_2 — _abilities idéntico en 7 ficheros: test_ancestral_guardian.py, test_backgrounds.py, test_barbarian.py, test_berserker.py, test_proficiency.py, test_races.py, test_skills.py
def abilities_2(**kwargs) -> Abilities:
    base = dict(str=10, dex=10, con=10, int=10, wis=10, cha=10)
    base.update(kwargs)
    return Abilities(**base)


# abilities_3 — _abilities idéntico en 7 ficheros: test_arcane_archer.py, test_battle_master.py, test_cavalier.py, test_champion.py, test_clases.py, test_fighter.py, test_sustituir_ataque.py
def abilities_3(**kwargs) -> Abilities:
    base = dict(str=16, dex=14, con=16, int=10, wis=12, cha=10)
    base.update(kwargs)
    return Abilities(**base)


# abilities_4 — _abilities idéntico en 3 ficheros: test_psi_warrior.py, test_rune_knight.py, test_samurai.py
def abilities_4(**kwargs) -> Abilities:
    base = dict(str=16, dex=14, con=16, int=14, wis=12, cha=10)
    base.update(kwargs)
    return Abilities(**base)


# barbaro_1 — _barbaro idéntico en 8 ficheros: test_ancestral_guardian.py, test_berserker.py, test_giant.py, test_storm_herald.py, test_wild_heart.py, test_wild_magic.py, test_world_tree.py, test_zealot.py
def barbaro_1(pj) -> BarbarianFeatures:
    return next(t for t in pj.traits if isinstance(t, BarbarianFeatures))


# ctx_1 — _ctx idéntico en 5 ficheros: test_giant.py, test_storm_herald.py, test_wild_heart.py, test_wild_magic.py, test_world_tree.py
def ctx_1(actor, combatants, seed=0):
    return SimpleNamespace(actor=actor, combatants=list(combatants),
                           rng=random.Random(seed), log=[], round=1)


# ctx_2 — _ctx idéntico en 5 ficheros: test_death.py, test_parry.py, test_relentless.py, test_superior_invisibility.py, test_undead_fortitude.py
def ctx_2(actor, combatantes, semilla: int = 1) -> CombatContext:
    return CombatContext(rng=random.Random(semilla), actor=actor,
                         combatants=list(combatantes), round=1, log=[],
                         verbose=True, resources=TurnResources())


# ctx_3 — _ctx idéntico en 4 ficheros: test_azer.py, test_enlarge.py, test_invisibility.py, test_spells.py
def ctx_3(actor, combatants, rng=None, log=None) -> CombatContext:
    return CombatContext(rng=rng or random.Random(1), actor=actor,
                         combatants=list(combatants), round=1,
                         log=log if log is not None else [], verbose=True,
                         resources=TurnResources())


# ctx_4 — _ctx idéntico en 2 ficheros: test_eldritch_knight.py, test_hechizos_pj.py
def ctx_4(actor, otros=(), rng=None) -> CombatContext:
    return CombatContext(
        rng=rng if rng is not None else random.Random(1), actor=actor,
        combatants=[actor, *otros], round=1, log=[], verbose=False,
        resources=TurnResources())


# ctx_5 — _ctx idéntico en 2 ficheros: test_condition_immunities.py, test_conditions.py
def ctx_5(actor=None, combatants=(), rng=None, log=None) -> CombatContext:
    return CombatContext(rng=rng or random.Random(1), actor=actor,
                         combatants=list(combatants), round=1,
                         log=log if log is not None else [],
                         verbose=True, resources=TurnResources())


# ctx_6 — _ctx idéntico en 2 ficheros: test_martial_advantage.py, test_pack_tactics.py
def ctx_6(actor, combatantes, semilla: int = 1) -> CombatContext:
    return CombatContext(rng=random.Random(semilla), actor=actor,
                         combatants=list(combatantes), round=1,
                         log=[], verbose=True, resources=TurnResources())


# mon_1 — _mon idéntico en 5 ficheros: test_giant.py, test_wild_heart.py, test_wild_magic.py, test_world_tree.py, test_zealot.py
def mon_1(name: str = "Orco") -> Monster:
    return Monster(name=name, max_hp=500, ac=12, abilities=abilities_1())


# monstruo_1 — _monstruo idéntico en 2 ficheros: test_ancestral_guardian.py, test_berserker.py
def monstruo_1(**kwargs) -> Monster:
    kwargs.setdefault("name", "Orco")
    kwargs.setdefault("max_hp", 500)
    kwargs.setdefault("ac", 12)
    kwargs.setdefault("abilities", abilities_2())
    kwargs.setdefault("attacks", [Attack("Hacha orca", "1d6", ability="str",
                                         attack_bonus=30)])
    return Monster(**kwargs)


# pj_1 — _pj idéntico en 6 ficheros: test_giant.py, test_storm_herald.py, test_wild_heart.py, test_wild_magic.py, test_world_tree.py, test_zealot.py
def pj_1(level: int = 5) -> PlayerCharacter:
    return PlayerCharacter(
        name="Thor", max_hp=500, ac=15, level=level, abilities=abilities_1(),
        attacks=[Attack("Hacha de batalla", "1d12", ability="str")],
    )


# pj_2 — _pj idéntico en 2 ficheros: test_cavalier.py, test_champion.py
def pj_2(**kwargs) -> PlayerCharacter:
    defaults = dict(
        name="Camila", max_hp=70, ac=15, level=5, abilities=abilities_3(),
        attacks=[Attack("Espada larga", "1d8", ability="str")],
    )
    defaults.update(kwargs)
    return PlayerCharacter(**defaults)


# pj_3 — _pj idéntico en 3 ficheros: test_psi_warrior.py, test_rune_knight.py, test_samurai.py
def pj_3(**kwargs) -> PlayerCharacter:
    defaults = dict(
        name="Camila", max_hp=70, ac=15, level=5, abilities=abilities_4(),
        attacks=[Attack("Espada larga", "1d8", ability="str")],
    )
    defaults.update(kwargs)
    return PlayerCharacter(**defaults)


# pj_4 — _pj idéntico en 3 ficheros: test_backgrounds.py, test_proficiency.py, test_races.py
def pj_4(**kwargs) -> PlayerCharacter:
    kwargs.setdefault("name", "Guerrero")
    kwargs.setdefault("max_hp", 50)
    kwargs.setdefault("ac", 11)
    kwargs.setdefault("abilities", abilities_2())
    kwargs.setdefault("attacks", [])
    return PlayerCharacter(**kwargs)


# pj_5 — _pj idéntico en 2 ficheros: test_ancestral_guardian.py, test_berserker.py
def pj_5(**kwargs) -> PlayerCharacter:
    kwargs.setdefault("name", "Thor")
    kwargs.setdefault("max_hp", 500)
    kwargs.setdefault("ac", 15)
    kwargs.setdefault("level", 5)
    kwargs.setdefault("abilities", abilities_2())
    kwargs.setdefault("attacks", [Attack("Hacha de batalla", "1d12",
                                         ability="str")])
    return PlayerCharacter(**kwargs)


# pj_6 — _pj idéntico en 2 ficheros: test_clases.py, test_fighter.py
def pj_6(**kwargs) -> PlayerCharacter:
    defaults = dict(
        name="Thor", max_hp=80, ac=12, level=5, abilities=abilities_3(),
        attacks=[Attack("Hacha de batalla", "1d12", ability="str")],
    )
    defaults.update(kwargs)
    return PlayerCharacter(**defaults)


# pj_7 — _pj idéntico en 2 ficheros: test_superior_invisibility.py, test_undead_fortitude.py
def pj_7() -> PlayerCharacter:
    return PlayerCharacter(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
        attacks=[Attack(name="Espada", damage="1d8", ability="str",
                        attack_bonus=5, damage_bonus=3)],
    )


# _firmas — _firmas idéntico en 7 ficheros: test_clases.py, test_arcane_archer.py, test_battle_master.py, test_cavalier.py, test_champion.py, test_fighter.py, test_psi_warrior.py
def _firmas(pj) -> tuple:
    """(rasgos, acciones, salvaciones, habilidades, CA) para comparar."""
    return (
        [type(t).__name__ for t in pj.traits],
        [type(a).__name__ for a in pj.actions],
        set(pj.save_proficiencies),
        set(pj.skill_proficiencies),
        pj.ac,
    )


# _RngSi — _RngSi idéntico en 2 ficheros: test_arcane_archer.py, test_battle_master.py
class _RngSi:
    """randrange siempre el último elemento («si» / última opción)."""

    def randrange(self, n: int) -> int:
        return n - 1

    def random(self) -> float:
        return 1.0

    def randint(self, a: int, b: int) -> int:
        return b


# _RngNo — _RngNo idéntico en 2 ficheros: test_arcane_archer.py, test_battle_master.py
class _RngNo:
    """randrange siempre 0 («no»)."""

    def randrange(self, n: int) -> int:
        return 0


# _RngFalla — _RngFalla idéntico en 2 ficheros: test_arcane_archer.py, test_battle_master.py
class _RngFalla:
    """«si» a la decisión, última opción conocida y d20 siempre 1."""

    def randrange(self, n: int) -> int:
        return n - 1

    def random(self) -> float:
        return 1.0

    def randint(self, a: int, b: int) -> int:
        return a


# _load_fixture — _load_fixture idéntico en 2 ficheros: test_usage.py, test_skills.py
def _load_fixture(monkeypatch, index: str):
    data = json.loads((FIXTURES / f"{index}.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    return load_monster(index)



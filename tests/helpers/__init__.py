"""Constructores y utilidades de test compartidos.

Una sola fábrica por concepto (O16): los perfiles de `abilities`, `pj`,
`aliado` y `contexto` conservan los valores que antes estaban copiados
en cada fichero de tests. Los alias numerados de O3 se mantienen solo
como compatibilidad temporal.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from types import SimpleNamespace

from dnd_sim import (
    Abilities, Attack, BarbarianFeatures, Monster, PlayerCharacter,
    RollMode, SaveResult,
)
from dnd_sim.core.enums import AttackRange
from dnd_sim.data.loader import load_monster
from dnd_sim.model.actions import CombatContext, TurnResources

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


# --- habilidades ------------------------------------------------------------

_ABILITIES = {
    "fisico": dict(str=16, dex=10, con=14, int=10, wis=10, cha=10),
    "neutro": dict(str=10, dex=10, con=10, int=10, wis=10, cha=10),
    "fisico14": dict(str=16, dex=14, con=16, int=10, wis=12, cha=10),
    "fisico_int": dict(str=16, dex=14, con=16, int=14, wis=12, cha=10),
    "fisico_dx": dict(str=16, dex=12, con=14, int=10, wis=12, cha=8),
    "fuerza14": dict(str=14, dex=14, con=14, int=10, wis=10, cha=10),
    "clerigo": dict(str=12, dex=12, con=12, int=10, wis=16, cha=14),
}


def abilities(perfil: str = "neutro", **kwargs) -> Abilities:
    """Habilidades con el perfil pedido y overrides por característica."""
    base = dict(_ABILITIES[perfil])
    base.update(kwargs)
    return Abilities(**base)


# --- personajes -------------------------------------------------------------

def _hacha(nombre: str = "Hacha de batalla") -> list[Attack]:
    return [Attack(nombre, "1d12", ability="str")]


def _espada(ability: str = "str", nombre: str = "Espada larga") -> list[Attack]:
    return [Attack(nombre, "1d8", ability=ability)]


def _espada_fija(ability: str = "str") -> list[Attack]:
    return [Attack(name="Espada", damage="1d8", ability=ability,
                   attack_bonus=5, damage_bonus=3)]


_PJ = {
    "thor": lambda: dict(
        name="Thor", max_hp=500, ac=15, level=5,
        abilities=abilities("fisico"), attacks=_hacha()),
    "camila": lambda: dict(
        name="Camila", max_hp=70, ac=15, level=5,
        abilities=abilities("fisico14"), attacks=_espada()),
    "camila_int": lambda: dict(
        name="Camila", max_hp=70, ac=15, level=5,
        abilities=abilities("fisico_int"), attacks=_espada()),
    "guerrero": lambda: dict(
        name="Guerrero", max_hp=50, ac=11,
        abilities=abilities("neutro"), attacks=[]),
    "thor500": lambda: dict(
        name="Thor", max_hp=500, ac=15, level=5,
        abilities=abilities("neutro"), attacks=_hacha()),
    "thor80": lambda: dict(
        name="Thor", max_hp=80, ac=12, level=5,
        abilities=abilities("fisico14"), attacks=_hacha()),
    "thor80_neutro": lambda: dict(
        name="Thor", max_hp=80, ac=12, level=5,
        abilities=abilities("neutro"), attacks=_hacha()),
    "thor300": lambda: dict(
        name="Thor", max_hp=300, ac=15, level=5,
        abilities=abilities(str=16, dex=14, con=16), attacks=_hacha()),
    "thor_reckless": lambda: dict(
        name="Thor", max_hp=50, ac=12, level=2,
        abilities=abilities("fisico"), attacks=_hacha("Hacha")),
    "legolas": lambda: dict(
        name="Legolas", max_hp=70, ac=15, level=5,
        abilities=abilities("fisico14"),
        attacks=[Attack("Arco corto", "1d6", ability="dex",
                        range_type="ranged")]),
    "legolas_ranged": lambda: dict(
        name="Legolas", max_hp=70, ac=15, level=5,
        abilities=abilities("fisico14"),
        attacks=[Attack("Arco corto", "1d6", ability="dex",
                        range_type=AttackRange.RANGED)]),
    "rolando": lambda: dict(
        name="Rolando", max_hp=70, ac=15, level=5,
        abilities=abilities("fisico14"), attacks=_espada()),
    "aldric": lambda: dict(
        name="Aldric", max_hp=30, ac=16, level=3,
        abilities=abilities(str=16, dex=14, con=16, int=16, wis=12, cha=10),
        attacks=_espada()),
    "guerrero500": lambda: dict(
        name="Guerrero", max_hp=500, ac=11, proficiency=2,
        abilities=abilities("neutro"), attacks=[]),
    "guerrero60_arma": lambda: dict(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada_fija()),
    "guerrero_arma": lambda: dict(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada_fija()),
    "thor100": lambda: dict(
        name="Thor", max_hp=100, ac=15, level=5, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada()),
    "pj50": lambda: dict(name="PJ", max_hp=50, ac=10),
    "guerrero100": lambda: dict(
        name="Guerrero", max_hp=100, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[]),
    "picaro": lambda: dict(
        name="Pícaro", max_hp=50, ac=11,
        abilities=abilities("neutro"), attacks=[]),
    "clerigo": lambda: dict(
        name="Clerigo", max_hp=30, ac=15, proficiency=2,
        abilities=abilities("clerigo"), attacks=[]),
    "guerrero_sin_arma": lambda: dict(
        name="Guerrero", max_hp=30, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[]),
    "guerrero_fijo": lambda: dict(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada_fija()),
    "guerrero60_opcional": lambda: dict(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[]),
    "parry": lambda: dict(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada_fija()),
    "relentless": lambda: dict(
        name="Guerrero", max_hp=150, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"),
        attacks=[Attack(name="Daga", damage="1d4", ability="str",
                        attack_bonus=5, damage_bonus=0)]),
    "mago": lambda: dict(
        name="Mago", max_hp=200, ac=12, proficiency=2,
        abilities=abilities(int=16, dex=14, con=12, wis=10, cha=8),
        attacks=[]),
}


def pj(perfil: str = "thor", **kwargs) -> PlayerCharacter:
    """PJ con los valores del perfil; cada kwarg sustituye el valor."""
    defaults = _PJ[perfil]()
    defaults.update(kwargs)
    return PlayerCharacter(**defaults)


def pj_death(hp: int = 50, golpe: int = 30) -> PlayerCharacter:
    """Golpe siempre certero (bono enorme) para que el desenlace sea fijo."""
    return PlayerCharacter(
        name="Guerrero", max_hp=hp, ac=18, proficiency=2,
        abilities=abilities("fisico_dx"),
        attacks=[Attack(name="Espada", damage="1d8", ability="str",
                        attack_bonus=golpe, damage_bonus=10)])


def pj_guerrero500(name: str = "Guerrero", hp: int = 500,
                   ac: int = 11) -> PlayerCharacter:
    """Guerrero de pruebas con la armadura y habilidades neutras."""
    return PlayerCharacter(
        name=name, max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("neutro"), attacks=[])


def pj_con_espada(name: str = "Guerrero", hp: int = 60, ac: int = 15,
                  ability: str = "str") -> PlayerCharacter:
    """Guerrero con espada de bono fijo; `ability` elige la característica."""
    return PlayerCharacter(
        name=name, max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("fisico_dx"),
        attacks=[Attack(name="Espada", damage="1d8", ability=ability,
                        attack_bonus=5, damage_bonus=3)])


def pj_lair(name: str, hp: int = 100, ac: int = 10) -> PlayerCharacter:
    """PJ sintético para los tests de temporización y semántica."""
    return PlayerCharacter(name=name, max_hp=hp, ac=ac)


def pj_legendary(name: str = "Guerrero", hp: int = 100000,
                 ac: int = 18, **kwargs) -> PlayerCharacter:
    """PJ de prueba (los monstruos siempre vienen de la API)."""
    return PlayerCharacter(
        name=name, max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[], **kwargs)


def pj_multiattack(name: str = "Guerrero", hp: int = 900) -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=hp, ac=15, proficiency=2,
        abilities=abilities("fuerza14"), attacks=[])


def pj_area(name: str, hp: int = 100, **kwargs) -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=hp, ac=15, proficiency=2,
        abilities=abilities("fuerza14"), attacks=[], **kwargs)


def pj_guerrero100(name: str = "Guerrero", hp: int = 100, ac: int = 15,
                   **kwargs) -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[], **kwargs)


def pj_lanzador(hp: int = 200) -> PlayerCharacter:
    """Mago de prueba: INT 16, PB 2 fija y sin armas."""
    return pj("mago", max_hp=hp)


def pj_dano(hp: int = 200) -> PlayerCharacter:
    """Guerrero CA 10 con espada fija para los tests de daño extra."""
    return pj_con_espada(hp=hp, ac=10)


def pj_guerrero_sin_armas(hp: int = 60, ac: int = 15) -> PlayerCharacter:
    return PlayerCharacter(
        name="Guerrero", max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[])


def pj_attach(name: str = "Guerrero", hp: int = 60, ac: int = 15,
              con_ataque: bool = False) -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=hp, ac=ac, proficiency=2,
        abilities=abilities("fisico_dx"),
        attacks=_espada_fija() if con_ataque else [])


def pj_parry(ataques: list[Attack] | None = None) -> PlayerCharacter:
    return PlayerCharacter(
        name="Guerrero", max_hp=60, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"),
        attacks=ataques if ataques is not None else _espada_fija())


def pj_regeneracion(hp: int = 300) -> PlayerCharacter:
    return PlayerCharacter(
        name="Guerrero", max_hp=hp, ac=16, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=_espada_fija())


def pj_guerrero_sin_arma(name: str = "Guerrero",
                         hp: int = 30) -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=hp, ac=15, proficiency=2,
        abilities=abilities("fisico_dx"), attacks=[])


# --- aliados ----------------------------------------------------------------

def aliado(name: str = "Aliado", *, perfil: str = "fisico",
           hp: int | None = None, ac: int = 15, level: int = 5,
           attacks=None) -> PlayerCharacter:
    """Aliado del mismo equipo; `perfil` elige habilidades y armas."""
    if attacks is None:
        attacks = ([] if perfil == "sin_armas"
                   else [Attack("Daga", "1d4", ability="str")])
    aliado_pj = PlayerCharacter(
        name=name, max_hp=500, ac=ac, level=level,
        abilities=abilities(perfil if perfil != "sin_armas" else "fisico"),
        attacks=attacks)
    if hp is not None:
        aliado_pj.hp = hp
    return aliado_pj


def aliado_thor(**kwargs) -> PlayerCharacter:
    kwargs.setdefault("name", "Ally")
    return pj("thor500", **kwargs)


def aliado_espada(name: str = "Aliado") -> PlayerCharacter:
    return PlayerCharacter(
        name=name, max_hp=400, ac=14, level=5,
        abilities=abilities("fisico"), attacks=_espada())


def aliado_monstruo(name: str = "Compañero") -> Monster:
    """Otro NPC vivo: aliado del hobgoblin o del lobo."""
    return Monster(name=name, max_hp=20, ac=12,
                   abilities=Abilities(), attacks=[])


def aliado_ns(pj, nombre: str = "Aliado") -> SimpleNamespace:
    """Aliado mínimo (nombre, vivo y bando) para rasgos que no atacan."""
    return SimpleNamespace(name=nombre, alive=True,
                           combatant_type=pj.combatant_type)


def barbaro(pj: PlayerCharacter) -> BarbarianFeatures:
    return next(t for t in pj.traits if isinstance(t, BarbarianFeatures))


def furia(pj: PlayerCharacter, level: int, aplicar, *,
          metodo: str = "on_rage_start", seed: int = 0,
          combatants=None, entorno: str | None = None):
    """Aplica la subclase, activa Furia y dispara el método del rasgo."""
    if entorno is not None:
        rasgo = aplicar(pj, level, entorno)
    else:
        rasgo = aplicar(pj, level)
    barb = barbaro(pj)
    barb.activate(1)
    ctx = ctx_turno(pj, combatants if combatants is not None else [pj],
                    seed=seed)
    getattr(rasgo, metodo)(pj, ctx)
    return rasgo, barb, ctx


def furia_de(aplicar, **fijos):
    """Furia ligada a una subclase; conserva ``_furia(pj, level, seed)``."""
    def ejecutar(pj, level, seed=0, **kwargs):
        return furia(pj, level, aplicar, seed=seed, **fijos, **kwargs)
    return ejecutar


def furia_con_entorno(aplicar, *, metodo, entorno="desert"):
    """Furia con ``entorno`` como tercer argumento (Storm Herald)."""
    def ejecutar(pj, level, entorno_=entorno, seed=0, combatants=None):
        return furia(pj, level, aplicar, metodo=metodo, entorno=entorno_,
                     seed=seed, combatants=combatants)
    return ejecutar


# --- contextos --------------------------------------------------------------

_NO_DADO = object()


def contexto(actor=None, combatants=None, *, seed: int = 0, rng=None,
             round_: int = 1, log=_NO_DADO, verbose: bool = True,
             resources=_NO_DADO, simple: bool = False):
    """Fábrica única de contextos; `simple` usa SimpleNamespace."""
    rng = rng if rng is not None else random.Random(seed)
    if combatants is None:
        combatants = [actor] if actor is not None else []
    log = ([] if log is _NO_DADO else log)
    if simple:
        return SimpleNamespace(
            actor=actor, combatants=list(combatants), round=round_, rng=rng,
            log=log,
            resources=(None if resources is _NO_DADO else resources))
    return CombatContext(
        rng=rng, actor=actor, combatants=list(combatants), round=round_,
        log=log, verbose=verbose,
        resources=(TurnResources() if resources is _NO_DADO else resources))


def ctx_simple(combatants, round_=1, seed=0):
    return SimpleNamespace(combatants=list(combatants), round=round_,
                           rng=random.Random(seed), log=[])


def ctx_turno(actor, combatants=None, round_=1, seed=0):
    return SimpleNamespace(
        actor=actor,
        combatants=combatants if combatants is not None else [actor],
        round=round_, rng=random.Random(seed), log=[],
        resources=TurnResources(), verbose=False)


def ctx_berserker(combatants, round_=1, seed=0, actor=None):
    return SimpleNamespace(combatants=list(combatants), round=round_,
                           rng=random.Random(seed), log=[],
                           **({"actor": actor} if actor is not None else {}))


def ctx_reckless(pj, rng, actor=None):
    return SimpleNamespace(actor=pj if actor is None else actor, round=1,
                           rng=rng, log=[])


def ctx_min(actor, round_=1, rng=None):
    return SimpleNamespace(actor=actor, round=round_,
                           rng=rng or random.Random(1), log=[],
                           resources=None)


def ctx_basico(actor, combatants, rng):
    """SimpleNamespace mínimo con actor, combatants, rng y log."""
    return SimpleNamespace(actor=actor, combatants=combatants, rng=rng, log=[])


def ctx_combat(actor, combatants, rng=None, log=None, resources=None):
    return contexto(
        actor, combatants, seed=1, rng=rng, log=([] if log is None else log),
        resources=(TurnResources() if resources is None else resources))


def ctx_combat_quieto(actor, combatants, rng=None, round_=1, log=None,
                      resources=None):
    return contexto(actor, combatants, seed=1, rng=rng, round_=round_,
                    log=log, verbose=False, resources=resources)


def ctx_semilla(actor, combatantes, semilla: int = 1):
    return contexto(actor, combatantes, seed=semilla)


def ctx_quieto(actor, combatants, rng=None):
    """Combate silencioso con recursos y semilla 1 (salvaciones mágicas)."""
    return contexto(actor, combatants, seed=1, rng=rng, log=None,
                    verbose=False, resources=TurnResources())


def ctx_dano(actor, combatants, rng=None, log=None, semilla: int = 6):
    """Contexto verboso del daño; la semilla 6 es la del golpe de prueba."""
    return contexto(actor, combatants, seed=semilla, rng=rng,
                    log=([] if log is None else log),
                    verbose=True, resources=TurnResources())


def ctx_skills(actor=None, rng=None, log=None):
    return contexto(actor, [actor] if actor else [], rng=rng,
                    log=([] if log is None else log))


def ctx_mastery(rng=None, ronda=1, combatants=()):
    return SimpleNamespace(round=ronda, rng=rng or random.Random(1),
                           log=list(), combatants=list(combatants),
                           resources=None)


class RngMax:
    """RNG de test: siempre el máximo (1d10 → 10)."""

    def randint(self, a: int, b: int) -> int:
        return b

    def random(self) -> float:
        return 1.0


def ctx_fighter(pj, rng=None):
    return SimpleNamespace(actor=pj, rng=rng or RngMax(), round=1,
                           resources=None)


def ctx_recursos(pj, **kwargs):
    ctx = ctx_fighter(pj)
    ctx.resources = TurnResources(**kwargs)
    return ctx


def ctx_samurai(pj: PlayerCharacter, *otros: PlayerCharacter):
    return SimpleNamespace(
        round=1, actor=pj, rng=random.Random(1),
        combatants=[pj, *otros], log=[], verbose=False,
        resources=TurnResources(), is_reaction=False, skip_turn=False)


def ctx_ataque(pj, *otros):
    ctx = ctx_samurai(pj, *otros)
    ctx.in_attack_action = True
    return ctx


def ctx_runas(*combatantes) -> SimpleNamespace:
    """Contexto mínimo con ``combatants`` para la consulta."""
    return SimpleNamespace(round=1, actor=combatantes[0],
                           rng=random.Random(1),
                           combatants=list(combatantes), log=[])


def ctx_attach(actor, combatants, seed: int = 1, log=None):
    return contexto(actor, combatants, seed=seed,
                    log=([] if log is None else log))


def ctx_curving(pj, rng, enemigos) -> SimpleNamespace:
    return SimpleNamespace(actor=pj, rng=rng,
                           combatants=[pj, *enemigos], log=None)


# --- salvaciones y RNG ------------------------------------------------------

def stub_salvacion(salva: bool, llamadas=None):
    """``saving_throw`` falso: éxito/fallo fijo y registro opcional."""
    def stub(target, ability, dc, rng, mode=None, *, kind=None,
             magical=False, **kwargs):
        if llamadas is not None:
            llamadas.append((ability, dc))
        total = 30 if salva else 1
        return SaveResult(ability=ability, dc=dc, rolls=[total], bonus=0,
                          total=total, success=salva,
                          mode=RollMode.NORMAL)
    return stub


def parchear_salvacion(monkeypatch, modulo, *, pasa: bool = True,
                       simple: bool = False, llamadas: list | None = None):
    """Parchea ``saving_throw`` en el módulo consumidor y registra (hab, CD)."""
    if llamadas is None:
        llamadas = []

    def fake(target, ability, dc, rng, mode=None, **kwargs):
        llamadas.append((ability, dc))
        if simple:
            return SimpleNamespace(success=pasa)
        return SaveResult(ability=ability, dc=dc, rolls=[1], bonus=0,
                          total=1, success=pasa,
                          mode=mode or RollMode.NORMAL)

    monkeypatch.setattr(modulo, "saving_throw", fake)
    return llamadas


class RngExplota:
    """Cualquier acceso al RNG hace fallar el test (guard sin RNG)."""

    def __getattr__(self, nombre: str):
        raise AssertionError(f"RNG no debería usarse: {nombre}")


# --- datos ------------------------------------------------------------------

def load_fixture(monkeypatch, index: str):
    data = json.loads((FIXTURES / f"{index}.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    return load_monster(index)


def _firmas(pj) -> tuple:
    """(rasgos, acciones, salvaciones, habilidades, CA) para comparar."""
    return (
        [type(t).__name__ for t in pj.traits],
        [type(a).__name__ for a in pj.actions],
        set(pj.save_proficiencies),
        set(pj.skill_proficiencies),
        pj.ac,
    )


class _RngSi:
    """randrange siempre el último elemento («si» / última opción)."""

    def randrange(self, n: int) -> int:
        return n - 1

    def random(self) -> float:
        return 1.0

    def randint(self, a: int, b: int) -> int:
        return b


class _RngNo:
    """randrange siempre 0 («no»)."""

    def randrange(self, n: int) -> int:
        return 0


class _RngFalla:
    """«si» a la decisión, última opción conocida y d20 siempre 1."""

    def randrange(self, n: int) -> int:
        return n - 1

    def random(self) -> float:
        return 1.0

    def randint(self, a: int, b: int) -> int:
        return a


# --- alias de compatibilidad (O3; se retiran al migrar los tests) -----------

abilities_1 = lambda **kw: abilities("fisico", **kw)
abilities_2 = lambda **kw: abilities("neutro", **kw)
abilities_3 = lambda **kw: abilities("fisico14", **kw)
abilities_4 = lambda **kw: abilities("fisico_int", **kw)

barbaro_1 = barbaro
ctx_1 = lambda actor, combatants, seed=0: SimpleNamespace(
    actor=actor, combatants=list(combatants), round=1,
    rng=random.Random(seed), log=[])
ctx_2 = ctx_semilla
ctx_3 = ctx_combat
def ctx_4(actor, otros=(), rng=None):
    return contexto(actor, [actor, *otros], seed=1, rng=rng, verbose=False)


def ctx_5(actor=None, combatants=(), rng=None, log=None, resources=None):
    return contexto(actor, combatants, seed=1, rng=rng,
                    log=([] if log is None else log),
                    resources=(_NO_DADO if resources is None else resources))
ctx_6 = ctx_semilla
mon_1 = lambda name="Orco": Monster(name=name, max_hp=500, ac=12,
                                    abilities=abilities("fisico"))
monstruo_1 = lambda **kw: Monster(
    **{**dict(name="Orco", max_hp=500, ac=12,
              abilities=abilities("neutro"),
              attacks=[Attack("Hacha orca", "1d6", ability="str",
                              attack_bonus=30)]), **kw})
pj_1 = lambda level=5: pj("thor", level=level)
pj_2 = lambda **kw: pj("camila", **kw)
pj_3 = lambda **kw: pj("camila_int", **kw)
pj_4 = lambda **kw: pj("guerrero", **kw)
pj_5 = lambda **kw: pj("thor500", **kw)
pj_6 = lambda **kw: pj("thor80", **kw)
pj_7 = lambda: pj("guerrero_fijo")

_load_fixture = load_fixture
_RngExplota = RngExplota

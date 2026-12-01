"""Wails from the Grave (Phantom 3): daño necrótico al segundo objetivo."""
from __future__ import annotations

from dnd_sim import D20Result, Monster, RollMode, apply_rogue
from dnd_sim.core.enums import DamageType
from dnd_sim.engine.combat.attack import attack_roll
from dnd_sim.rules.classes.rogue.subclasses import apply_phantom

import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.phantom as phantom_mod

from helpers import RngExplota, RngMax, aliado, contexto, pj_picaro


def _preparar(level=3, *, enemigos=2):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_phantom(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=10)
               for i in range(enemigos)]
    ctx = contexto(pj, [pj, *rivales], seed=7)
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return pj, rogue, trait, rivales, ctx


def _explota(*args, **kwargs):
    raise AssertionError("Wails no debería consumir RNG")


def _d20_fijo(monkeypatch, valor=15):
    monkeypatch.setattr(
        "dnd_sim.engine.combat.attack.roll_d20",
        lambda rng, mode=None: D20Result(
            value=valor, rolls=[valor], mode=mode or RollMode.NORMAL),
    )


def _sin_segundo(monkeypatch):
    monkeypatch.setattr(phantom_mod, "pick", _explota)
    monkeypatch.setattr(phantom_mod, "roll_dice", _explota)


def test_sin_segundo_objetivo_no_hay_rng(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(enemigos=1)
    rogue.sneak_aplicado = True
    _sin_segundo(monkeypatch)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])


def test_sin_sneak_aplicado_no_hay_rng(monkeypatch):
    pj, _rogue, trait, rivales, ctx = _preparar()
    _sin_segundo(monkeypatch)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])


def test_fuera_del_turno_del_phantom_no_hay_rng(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    rogue.sneak_aplicado = True
    ctx.actor = rivales[0]
    _sin_segundo(monkeypatch)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])


def test_opciones_incluyen_sin_wails_uso_y_trinket(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 2
    trait.trinkets = 1
    vistos = []

    def _pick(rng, opciones):
        vistos.append(list(opciones))
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert vistos[0] == ["sin Wails", "gastar uso", "destruir trinket"]


def test_usar_wails_gasta_uso_y_dana_al_segundo(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 2
    trait.trinkets = 1

    def _pick(rng, opciones):
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert trait.wails_usos == 1
    assert trait.trinkets == 1
    assert rivales[1].hp == 94


def test_destruir_trinket_no_gasta_uso(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 2
    trait.trinkets = 1

    def _pick(rng, opciones):
        return "destruir trinket" if "destruir trinket" in opciones \
            else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert trait.wails_usos == 2
    assert trait.trinkets == 0
    assert rivales[1].hp == 94


def test_sin_usos_ni_trinkets_solo_hay_sin_wails(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 0
    trait.trinkets = 0

    monkeypatch.setattr(phantom_mod, "roll_dice", _explota)
    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngExplota(),
        atk=pj.attacks[0], log=[])


def test_wails_aplica_resistencia_necrotrica(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 2
    rivales[1].resistances = {DamageType.NECROTIC}

    def _pick(rng, opciones):
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert rivales[1].hp == 91


def test_wails_no_duplica_dados_en_critico(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=9)
    rogue.sneak_aplicado = True
    trait.wails_usos = 2

    def _pick(rng, opciones):
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, crit=True, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert rivales[1].hp == 94


def test_solo_elige_entre_enemigos(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    rogue.sneak_aplicado = True
    companero = aliado("Compañero")
    ctx.combatants.append(companero)
    vistos = []

    def _pick(rng, opciones):
        vistos.append(list(opciones))
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert companero not in vistos[1]
    assert rivales[1] in vistos[1]


def test_attack_roll_dispara_wails_tras_el_sneak(monkeypatch):
    pj, _rogue, trait, rivales, ctx = _preparar(level=3)
    _d20_fijo(monkeypatch)
    monkeypatch.setattr(rogue_features, "_condicion_posicional",
                        lambda *a, **k: True)

    def _pick(rng, opciones):
        return "gastar uso" if "gastar uso" in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: 6)

    attack_roll(pj, rivales[0], pj.attacks[0], ctx.rng, ctx=ctx, log=[])

    assert rivales[1].hp == 94
    assert trait.wails_usos == 1

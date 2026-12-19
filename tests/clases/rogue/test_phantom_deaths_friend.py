"""Death's Friend (Phantom 17): Wails también al primer objetivo y trinket inicial."""
from __future__ import annotations

from dnd_sim import Monster, apply_rogue
from dnd_sim.core.enums import DamageType
from dnd_sim.rules.classes.rogue.subclasses import apply_phantom

import dnd_sim.rules.classes.rogue.subclasses.phantom as phantom_mod

from helpers import RngMax, contexto, pj_picaro


def _preparar(level=17, *, enemigos=2):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_phantom(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=10)
               for i in range(enemigos)]
    ctx = contexto(pj, [pj, *rivales], seed=7)
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return pj, rogue, trait, rivales, ctx


def _usar_wails(monkeypatch, pj, rogue, trait, primero, ctx,
                *, eleccion="gastar uso", valor=6):
    rogue.sneak_aplicado = True

    def _pick(rng, opciones):
        return eleccion if eleccion in opciones else opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", lambda *a, **k: valor)
    trait.aplicar_wails_from_the_grave(
        primero, pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])


def test_deaths_friend_empieza_el_combate_con_un_trinket():
    _pj, _rogue, trait, _rivales, _ctx = _preparar()
    assert trait.trinkets == 1


def test_deaths_friend_no_da_trinket_antes_del_nivel_17():
    _pj, _rogue, trait, _rivales, _ctx = _preparar(level=16)
    assert trait.trinkets == 0


def test_deaths_friend_reset_vuelve_a_dejar_un_trinket():
    _pj, _rogue, trait, _rivales, _ctx = _preparar()
    trait.trinkets = 0
    trait.reset()
    assert trait.trinkets == 1


def test_deaths_friend_wails_dana_al_primero_y_al_segundo(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    _usar_wails(monkeypatch, pj, rogue, trait, rivales[0], ctx)
    assert rivales[0].hp == 94
    assert rivales[1].hp == 94


def test_deaths_friend_aplica_resistencias_por_separado(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    rivales[0].resistances = {DamageType.NECROTIC}
    _usar_wails(monkeypatch, pj, rogue, trait, rivales[0], ctx)
    assert rivales[0].hp == 97
    assert rivales[1].hp == 94


def test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar(level=16)
    _usar_wails(monkeypatch, pj, rogue, trait, rivales[0], ctx)
    assert rivales[0].hp == 100
    assert rivales[1].hp == 94


def test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    _usar_wails(monkeypatch, pj, rogue, trait, rivales[0], ctx,
                eleccion="sin Wails")
    assert rivales[0].hp == 100
    assert rivales[1].hp == 100


def test_deaths_friend_usa_una_sola_tirada_para_los_dos(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    tiradas = []

    def _roll_dados(*args, **kwargs):
        tiradas.append(args)
        return 6

    rogue.sneak_aplicado = True

    def _pick(rng, opciones):
        if "gastar uso" in opciones:
            return "gastar uso"
        return opciones[0]

    monkeypatch.setattr(phantom_mod, "pick", _pick)
    monkeypatch.setattr(phantom_mod, "roll_dice", _roll_dados)

    trait.aplicar_wails_from_the_grave(
        rivales[0], pj.attacks[0], 10, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0], log=[])

    assert len(tiradas) == 1
    assert rivales[0].hp == rivales[1].hp == 94


def test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(monkeypatch):
    pj, rogue, trait, rivales, ctx = _preparar()
    trait.wails_usos = 0
    _usar_wails(monkeypatch, pj, rogue, trait, rivales[0], ctx,
                eleccion="destruir trinket")
    assert trait.trinkets == 0
    assert rivales[0].hp == 94
    assert rivales[1].hp == 94

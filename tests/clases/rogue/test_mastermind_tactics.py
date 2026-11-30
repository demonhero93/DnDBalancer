"""Master of Tactics (3): Help como acción adicional del Mastermind."""
from __future__ import annotations

from dnd_sim import Monster, apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_mastermind
from dnd_sim.rules.roll_modifiers import attack_modifiers

import dnd_sim.rules.classes.rogue.subclasses.mastermind as mm_mod

from helpers import RngExplota, aliado, contexto, pj_picaro


def _preparar(level=3, *, con_aliado=True, enemigos=1):
    maestro = pj_picaro(level=level)
    apply_rogue(maestro, level=level)
    trait = apply_mastermind(maestro, level=level)
    companero = aliado("Compañero") if con_aliado else None
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=12)
               for i in range(enemigos)]
    combatientes = [maestro] + ([companero] if companero else []) + rivales
    ctx = contexto(actor=maestro, combatants=combatientes, seed=7)
    return maestro, trait, companero, rivales, ctx


def _accion(trait):
    return next(a for a in trait.owner.actions
                if type(a).__name__ == "MasterOfTacticsAction")


def test_help_no_se_ofrece_sin_aliado_capaz():
    maestro, trait, _aliado, rivales, ctx = _preparar(con_aliado=False)
    assert _accion(trait).can_use(ctx) is False


def test_help_no_se_ofrece_sin_enemigo_vivo():
    maestro, trait, companero, rivales, ctx = _preparar(enemigos=1)
    rivales[0].hp = 0
    assert _accion(trait).can_use(ctx) is False


def test_help_se_ofrece_con_aliado_y_enemigo_sin_gastar_rng():
    maestro, trait, companero, rivales, ctx = _preparar()
    ctx.rng = RngExplota()
    assert _accion(trait).can_use(ctx) is True


def test_help_marca_al_aliado_contra_el_enemigo():
    maestro, trait, companero, rivales, ctx = _preparar()
    _accion(trait).execute(ctx)
    assert trait.ayuda_aliado is companero
    assert trait.ayuda_objetivo is rivales[0]


def test_help_da_ventaja_y_se_consume_en_la_primera_tirada():
    maestro, trait, companero, rivales, ctx = _preparar()
    _accion(trait).execute(ctx)
    atk = companero.attacks[0]

    mods = attack_modifiers(companero, rivales[0], atk, ctx=ctx)
    assert "Master of Tactics" in mods.advantage_sources
    assert trait.ayuda_aliado is None

    otra = attack_modifiers(companero, rivales[0], atk, ctx=ctx)
    assert "Master of Tactics" not in otra.advantage_sources


def test_help_no_vale_contra_otro_enemigo():
    maestro, trait, companero, rivales, ctx = _preparar(enemigos=2)
    _accion(trait).execute(ctx)
    otro = next(r for r in rivales if r is not trait.ayuda_objetivo)
    mods = attack_modifiers(companero, otro, companero.attacks[0], ctx=ctx)
    assert "Master of Tactics" not in mods.advantage_sources
    assert trait.ayuda_aliado is companero


def test_help_se_cancela_con_desventaja_por_las_reglas_normales():
    maestro, trait, companero, rivales, ctx = _preparar()
    rivales[0].state.dodging = True
    _accion(trait).execute(ctx)
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Master of Tactics" in mods.advantage_sources
    assert mods.disadvantage_sources


def test_help_caduca_al_inicio_del_siguiente_turno_del_maestro():
    maestro, trait, companero, rivales, ctx = _preparar()
    _accion(trait).execute(ctx)
    trait.on_turn_start(maestro, ctx)
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Master of Tactics" not in mods.advantage_sources


def test_help_no_sobrevive_al_limite_de_ronda():
    maestro, trait, companero, rivales, ctx = _preparar()
    _accion(trait).execute(ctx)
    ctx.round = 5
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Master of Tactics" not in mods.advantage_sources


def test_help_nueva_sustituye_a_la_anterior(monkeypatch):
    maestro, trait, companero, rivales, ctx = _preparar(enemigos=2)
    elecciones = iter([companero, rivales[0], companero, rivales[1]])
    monkeypatch.setattr(mm_mod, "pick",
                        lambda rng, opciones: next(elecciones))
    accion = _accion(trait)
    accion.execute(ctx)
    primero = trait.ayuda_objetivo
    accion.execute(ctx)
    assert primero is rivales[0]
    assert trait.ayuda_objetivo is rivales[1]


def test_reset_limpia_la_ayuda():
    maestro, trait, companero, rivales, ctx = _preparar()
    _accion(trait).execute(ctx)
    maestro.reset()
    assert trait.ayuda_aliado is None
    assert trait.ayuda_objetivo is None
    assert trait.ayuda_hasta == 0


def test_picaro_base_no_tiene_la_ventaja_de_help():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    companero = aliado("Compañero")
    rival = Monster(name="Rival", max_hp=100, ac=12)
    ctx = contexto(actor=base, combatants=[base, companero, rival], seed=1)
    mods = attack_modifiers(companero, rival, companero.attacks[0], ctx=ctx)
    assert "Master of Tactics" not in mods.advantage_sources

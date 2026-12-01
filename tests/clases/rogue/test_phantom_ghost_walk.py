"""Ghost Walk (Phantom 13): forma espectral, usos y Desventaja defensiva."""
from __future__ import annotations

from dnd_sim import Monster, apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_phantom
from dnd_sim.rules.conditions import Condition, apply_condition
from dnd_sim.rules.roll_modifiers import attack_modifiers

from helpers import RngExplota, contexto, pj_picaro


def _preparar(level=13):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_phantom(pj, level=level)
    enemigo = Monster(name="Enemigo", max_hp=500, ac=12)
    ctx = contexto(actor=pj, combatants=[pj, enemigo], seed=7)
    return pj, trait, enemigo, ctx


def _accion(trait):
    return next((a for a in trait.owner.actions
                 if type(a).__name__ == "GhostWalkAction"), None)


def test_ghost_walk_no_existe_antes_del_nivel_13():
    _, trait, _, _ = _preparar(level=9)
    assert _accion(trait) is None


def test_ghost_walk_se_anade_al_nivel_13():
    _, trait, _, _ = _preparar()
    assert _accion(trait) is not None


def test_ghost_walk_no_se_ofrece_sin_uso_ni_trinket():
    _, trait, _, ctx = _preparar()
    trait.ghost_walk_usos = 0
    trait.trinkets = 0
    assert _accion(trait).can_use(ctx) is False


def test_ghost_walk_no_se_ofrece_si_ya_esta_activa():
    _, trait, _, ctx = _preparar()
    assert _accion(trait).can_use(ctx) is True
    _accion(trait).execute(ctx)
    assert _accion(trait).can_use(ctx) is False


def test_ghost_walk_gasta_primero_el_uso_libre():
    _, trait, _, ctx = _preparar()
    trait.trinkets = 2
    _accion(trait).execute(ctx)
    assert trait.ghost_walk_usos == 0
    assert trait.trinkets == 2


def test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre():
    _, trait, _, ctx = _preparar()
    trait.ghost_walk_usos = 0
    trait.trinkets = 2
    _accion(trait).execute(ctx)
    assert trait.trinkets == 1
    assert trait.ghost_walk_en_curso(ctx) is True


def test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom():
    pj, trait, enemigo, ctx = _preparar()
    _accion(trait).execute(ctx)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert "Ghost Walk" in mods.disadvantage_sources


def test_ghost_walk_no_da_desventaja_sin_activar():
    pj, trait, enemigo, ctx = _preparar()
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert "Ghost Walk" not in mods.disadvantage_sources


def test_ghost_walk_se_cancela_con_ventaja_por_las_reglas_normales():
    pj, trait, enemigo, ctx = _preparar()
    _accion(trait).execute(ctx)
    apply_condition(enemigo, Condition.INVISIBLE, ctx, source=enemigo)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert mods.mode.name == "NORMAL"


def test_ghost_walk_termina_con_incapacitado():
    pj, trait, _, ctx = _preparar()
    _accion(trait).execute(ctx)
    apply_condition(pj, Condition.INCAPACITATED, ctx, source=pj)
    assert trait.ghost_walk_en_curso(ctx) is False


def test_ghost_walk_caduca_a_las_100_rondas():
    _, trait, _, ctx = _preparar()
    _accion(trait).execute(ctx)
    assert trait.ghost_walk_en_curso(ctx) is True
    ctx.round = trait.ghost_walk_hasta + 1
    assert trait.ghost_walk_en_curso(ctx) is False


def test_ghost_walk_se_reinicia_entre_combates():
    _, trait, _, ctx = _preparar()
    _accion(trait).execute(ctx)
    trait.trinkets = 3
    trait.reset()
    assert trait.ghost_walk_usos == 1
    assert trait.trinkets == 0
    assert trait.ghost_walk_en_curso(ctx) is False


def test_ghost_walk_no_consume_rng_al_ofrecerse():
    _, trait, _, ctx = _preparar()
    ctx.rng = RngExplota()
    assert _accion(trait).can_use(ctx) is True


def test_ghost_walk_vuelo_y_dano_por_objeto_son_dato_sin_efecto():
    _, trait, _, _ = _preparar()
    assert not hasattr(trait, "velocidad_vuelo")
    assert not hasattr(trait, "dano_por_terminar_dentro")

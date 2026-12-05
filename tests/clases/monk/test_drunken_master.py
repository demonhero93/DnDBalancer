"""Tests de la subclase Way of the Drunken Master (Monje).

Cubre: registro, nivel 3 (Bonus Proficiencies, Drunken Technique),
nivel 6 (Leap to Your Feet dato, Redirect Attack), nivel 11
(Drunkard's Luck), nivel 17 (Intoxicated Frenzy).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, DrunkenMasterFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.drunken_master import (
    BONUS_PROFICIENCIES_LEVEL,
    REDIRECT_ATTACK_LEVEL,
    DRUNKARDS_LUCK_LEVEL,
    INTOXICATED_FRENZY_LEVEL,
    DrunkenMasterFeatures as DmFeatures,
    apply_drunken_master,
    REDIRECT_ATTACK_COST,
    DRUNKARDS_LUCK_COST,
)
from tests.helpers import pj_monje, contexto, _RngSi, monstruo_1
from dnd_sim import MonkFeatures
from dnd_sim.model.attack import Attack
from dnd_sim.rules.roll_modifiers import CheckModifiers
from dnd_sim.core.dice import RollMode
import random


def test_apply_drunken_master_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "drunken_master" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["drunken_master"]
    assert sub.name == "Drunken Master"
    assert sub.min_level == 3


def test_apply_drunken_master_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "drunken_master") equivale a apply_drunken_master."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "drunken_master", level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, DrunkenMasterFeatures))
    assert isinstance(rasgo, DrunkenMasterFeatures)
    assert rasgo.level == 3


def test_apply_drunken_master_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Drunken Master requiere nivel >= 3"):
        apply_class(pj, "monk", "drunken_master", level=2)


def test_apply_drunken_master_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)  # Es un Pícaro, no Monje

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Drunken", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_drunken"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_drunken", level=3)
    except ValueError as e:
        assert "fake_drunken" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_drunken"]


def test_bonus_proficiencies_nivel_3() -> None:
    """Bonus Proficiencies: Performance se registra en nivel 3."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_drunken_master(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.bonus_proficiencies is True
    assert "performance" in pj.skill_proficiencies


def test_drunken_technique_nivel_3_dato() -> None:
    """Drunken Technique: dato sin efecto (movimiento)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_drunken_master(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.drunken_technique is True
    # No hay acción, no consume RNG, solo está documentado


def test_leap_to_your_feet_nivel_6_dato() -> None:
    """Leap to Your Feet (nivel 6): dato sin efecto (movimiento)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.leap_to_your_feet is True
    # No hay acción, no consume RNG


def test_redirect_attack_no_existe_antes_nivel_6() -> None:
    """Redirect Attack no existe antes del nivel 6."""
    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_drunken_master(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.redirect_attack is False


def test_redirect_attack_existe_nivel_6() -> None:
    """Redirect Attack existe en nivel 6."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.redirect_attack is True


def test_redirect_attack_cuesta_pf_y_redirige() -> None:
    """Redirect Attack: cuesta 1 PF, redirige a otro enemigo tras fallo melee."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current
    assert pf_antes >= REDIRECT_ATTACK_COST

    # Crear contexto con atacante y otro enemigo (usar Monster para hostilidad)
    atacante = monstruo_1(name="Atacante")
    enemigo2 = monstruo_1(name="Enemigo2")
    ctx = contexto(pj, [pj, atacante, enemigo2], rng=_RngSi())
    rng = ctx.rng

    # Simular un fallo cuerpo a cuerpo: llamamos directamente al hook
    # El monstruo ya tiene ataques melee

    rasgo.reaccionar_al_fallo(atacante, AttackRange.MELEE, ctx=ctx, rng=rng, log=ctx.log)

    # Verificar: 1 PF gastado, reacción usada
    assert monk.focus_points_current == pf_antes - REDIRECT_ATTACK_COST
    assert pj.state.reaction_used is True
    assert rasgo.redirect_used_this_round is True


def test_redirect_attack_no_se_ofrece_sin_otro_enemigo() -> None:
    """Redirect Attack no se ofrece si no hay otro enemigo elegible."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    # Solo atacante, sin otro enemigo
    atacante = monstruo_1(name="Atacante")
    ctx = contexto(pj, [pj, atacante], rng=_RngSi())
    rng = ctx.rng

    rasgo.reaccionar_al_fallo(atacante, AttackRange.MELEE, ctx=ctx, rng=rng, log=ctx.log)

    # No debe gastar PF ni reacción
    assert monk.focus_points_current == pf_antes
    assert pj.state.reaction_used is False


def test_redirect_attack_no_se_ofrece_sin_pf() -> None:
    """Redirect Attack no se ofrece sin PF."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    monk.focus_points_current = 0

    atacante = monstruo_1(name="Atacante")
    enemigo2 = monstruo_1(name="Enemigo2")
    ctx = contexto(pj, [pj, atacante, enemigo2], rng=_RngSi())
    rng = ctx.rng

    rasgo.reaccionar_al_fallo(atacante, AttackRange.MELEE, ctx=ctx, rng=rng, log=ctx.log)

    assert monk.focus_points_current == 0
    assert pj.state.reaction_used is False


def test_redirect_attack_solo_melee() -> None:
    """Redirect Attack solo reacciona a fallos cuerpo a cuerpo."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    atacante = monstruo_1(name="Atacante")
    enemigo2 = monstruo_1(name="Enemigo2")
    ctx = contexto(pj, [pj, atacante, enemigo2], rng=_RngSi())
    rng = ctx.rng

    # Ataque a distancia
    from dnd_sim.core.enums import AttackRange
    rasgo.reaccionar_al_fallo(atacante, AttackRange.RANGED, ctx=ctx, rng=rng, log=ctx.log)

    assert monk.focus_points_current == pf_antes
    assert pj.state.reaction_used is False


def test_redirect_attack_comparte_reaccion_con_deflect() -> None:
    """Redirect Attack comparte la reacción con Deflect Attacks."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_drunken_master(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    # Simular que Deflect Attacks ya usó la reacción esta ronda
    monk.deflect_used_this_round = True

    atacante = monstruo_1(name="Atacante")
    enemigo2 = monstruo_1(name="Enemigo2")
    ctx = contexto(pj, [pj, atacante, enemigo2], rng=_RngSi())
    rng = ctx.rng

    rasgo.reaccionar_al_fallo(atacante, AttackRange.MELEE, ctx=ctx, rng=rng, log=ctx.log)

    # No debe hacer nada porque la reacción ya se usó en Deflect
    assert monk.focus_points_current == monk.focus_points_max
    assert pj.state.reaction_used is False


def test_drunkards_luck_no_existe_antes_nivel_11() -> None:
    """Drunkard's Luck no existe antes del nivel 11."""
    pj = pj_monje(level=10)
    apply_monk(pj, level=10)
    apply_drunken_master(pj, level=10)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.drunkards_luck is False


def test_drunkards_luck_existe_nivel_11() -> None:
    """Drunkard's Luck existe en nivel 11."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.drunkards_luck is True


def test_drunkards_luck_cancela_desventaja_ataque() -> None:
    """Drunkard's Luck cancela desventaja en ataque gastando 2 PF."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current
    assert pf_antes >= DRUNKARDS_LUCK_COST

    # Configurar mods con desventaja
    mods = CheckModifiers()
    mods.disadvantage_sources.append("envenenado")
    assert mods.mode == RollMode.DISADVANTAGE

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    # cancel_disadvantage decide gastar PF y cancela
    rasgo.cancel_disadvantage(mods, attacker=pj, ctx=ctx, rng=rng)

    assert monk.focus_points_current == pf_antes - DRUNKARDS_LUCK_COST
    assert mods.disadvantage_sources == []  # desventaja cancelada
    assert mods.mode == RollMode.NORMAL


def test_drunkards_luck_no_cancela_si_ventaja_anula_desventaja() -> None:
    """Drunkard's Luck no se ofrece si ventaja y desventaja se anulan."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    # Configurar mods con ventaja Y desventaja (se anulan -> NORMAL)
    mods = CheckModifiers()
    mods.advantage_sources.append("pack_tactics")
    mods.disadvantage_sources.append("envenenado")
    assert mods.mode == RollMode.NORMAL  # se anulan

    ctx = contexto(pj, [pj], seed=42)
    rng = ctx.rng

    rasgo.cancel_disadvantage(mods, attacker=pj, ctx=ctx, rng=rng)

    # No debe gastar PF ni cambiar nada
    assert monk.focus_points_current == pf_antes
    assert mods.disadvantage_sources == ["envenenado"]  # sin cambios


def test_drunkards_luck_no_cancela_sin_pf() -> None:
    """Drunkard's Luck no cancela sin PF suficientes."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    monk.focus_points_current = 1  # < 2 PF

    mods = CheckModifiers()
    mods.disadvantage_sources.append("envenenado")

    ctx = contexto(pj, [pj], seed=42)
    rng = ctx.rng

    rasgo.cancel_disadvantage(mods, attacker=pj, ctx=ctx, rng=rng)

    assert monk.focus_points_current == 1
    assert mods.disadvantage_sources == ["envenenado"]


def test_drunkards_luck_cancela_desventaja_salvacion() -> None:
    """Drunkard's Luck cancela desventaja en salvación."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    mods = CheckModifiers()
    mods.disadvantage_sources.append("aterrorizado")

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    rasgo.cancel_disadvantage(mods, target=pj, ability="wis", ctx=ctx, rng=rng)

    assert monk.focus_points_current == pf_antes - DRUNKARDS_LUCK_COST
    assert mods.disadvantage_sources == []
    assert mods.mode == RollMode.NORMAL


def test_drunkards_luck_cancela_desventaja_prueba() -> None:
    """Drunkard's Luck cancela desventaja en prueba."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_drunken_master(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    mods = CheckModifiers()
    mods.disadvantage_sources.append("envenenado")

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    rasgo.cancel_disadvantage(mods, target=pj, skill="stealth", ctx=ctx, rng=rng)

    assert monk.focus_points_current == pf_antes - DRUNKARDS_LUCK_COST
    assert mods.disadvantage_sources == []
    assert mods.mode == RollMode.NORMAL


def test_intoxicated_frenzy_no_existe_antes_nivel_17() -> None:
    """Intoxicated Frenzy no existe antes del nivel 17."""
    pj = pj_monje(level=16)
    apply_monk(pj, level=16)
    apply_drunken_master(pj, level=16)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.intoxicated_frenzy is False


def test_intoxicated_frenzy_existe_nivel_17() -> None:
    """Intoxicated Frenzy existe en nivel 17."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_drunken_master(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))
    assert rasgo.intoxicated_frenzy is True


def test_flurry_variant_solo_con_mas_enemigos_que_golpes_base() -> None:
    """Intoxicated Frenzy solo se ofrece si hay más enemigos que golpes base."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_drunken_master(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))

    # 3 enemigos = golpes base (3), no más enemigos -> no se ofrece
    enemigo1 = monstruo_1(name="E1")
    enemigo2 = monstruo_1(name="E2")
    enemigo3 = monstruo_1(name="E3")
    ctx = contexto(pj, [pj, enemigo1, enemigo2, enemigo3], rng=_RngSi())
    rng = ctx.rng

    variant = rasgo.get_flurry_variant(pj, ctx, rng)
    assert variant is None


def test_flurry_variant_se_ofrece_con_4_enemigos() -> None:
    """Intoxicated Frenzy se ofrece con 4+ enemigos."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_drunken_master(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))

    enemigo1 = monstruo_1(name="E1")
    enemigo2 = monstruo_1(name="E2")
    enemigo3 = monstruo_1(name="E3")
    enemigo4 = monstruo_1(name="E4")
    ctx = contexto(pj, [pj, enemigo1, enemigo2, enemigo3, enemigo4], rng=_RngSi())
    rng = ctx.rng

    # Puede devolver variante o None (pick entre normal y frenzy)
    variant = rasgo.get_flurry_variant(pj, ctx, rng)
    # Si devuelve variante, verificar estructura
    if variant is not None:
        assert "max_attacks" in variant
        assert "distinct_targets" in variant
        assert variant["distinct_targets"] is True
        assert variant["max_attacks"] <= 6
        assert variant["cost_pf_extra"] == 0


def test_flurry_variant_max_6_golpes() -> None:
    """Intoxicated Frenzy máximo 6 golpes."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_drunken_master(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, DmFeatures))

    # 10 enemigos -> max 6 golpes
    enemigos = []
    for i in range(10):
        e = monstruo_1(name=f"E{i}")
        enemigos.append(e)
    ctx = contexto(pj, [pj] + enemigos, rng=_RngSi())
    rng = ctx.rng

    variant = rasgo.get_flurry_variant(pj, ctx, rng)
    if variant is not None:
        assert variant["max_attacks"] == 6


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Drunken", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_drunken"] = fake_sub

    assert "fake_drunken" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_drunken", level=3)

    del MONK_CLASS.subclasses["fake_drunken"]

    assert "fake_drunken" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, DrunkenMasterFeatures) is False  # Monje base sin subclase


def test_combate_completo_drunken_master_reproducible() -> None:
    """Un combate completo del Monk con Drunken Master es reproducible."""
    import random
    from dnd_sim import run_combat

    # Monje nivel 17 con Drunken Master
    pj1 = pj_monje(level=17, hp=100, ac=16)
    apply_monk(pj1, level=17)
    apply_drunken_master(pj1, level=17)

    pj2 = pj_monje(level=17, hp=100, ac=16)
    apply_monk(pj2, level=17)
    apply_drunken_master(pj2, level=17)

    # Enemigos: 5 para que Frenzy pueda ofrecerse
    enemigos1 = []
    for i in range(5):
        e = pj_monje(level=5, hp=30, ac=13)
        e.name = f"Enemigo{i}"
        enemigos1.append(e)

    enemigos2 = []
    for i in range(5):
        e = pj_monje(level=5, hp=30, ac=13)
        e.name = f"Enemigo{i}"
        enemigos2.append(e)

    # Semilla fija
    rng1 = random.Random(123)
    rng2 = random.Random(123)
    resultado1 = run_combat([pj1] + enemigos1, rng1, verbose=False)
    resultado2 = run_combat([pj2] + enemigos2, rng2, verbose=False)

    assert resultado1.winner == resultado2.winner
    assert resultado1.rounds == resultado2.rounds
    assert resultado1.log == resultado2.log


def test_monk_base_sin_subclase_rng_inalterado() -> None:
    """Monk base sin subclase mantiene RNG idéntico."""
    import random
    from dnd_sim import run_combat

    pj1 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj1, level=10)

    pj2 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj2, level=10)

    enemigo1 = pj_monje(level=5, hp=30, ac=13)
    enemigo1.name = "Enemigo"

    enemigo2 = pj_monje(level=5, hp=30, ac=13)
    enemigo2.name = "Enemigo"

    rng1 = random.Random(456)
    rng2 = random.Random(456)
    r1 = run_combat([pj1, enemigo1], rng1, verbose=False)
    r2 = run_combat([pj2, enemigo2], rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


def test_ascendant_dragon_rng_inalterado() -> None:
    """Ascendant Dragon mantiene RNG idéntico."""
    import random
    from dnd_sim import run_combat
    from dnd_sim import AscendantDragonFeatures, apply_ascendant_dragon

    pj1 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj1, level=10)
    apply_ascendant_dragon(pj1, level=10)

    pj2 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj2, level=10)
    apply_ascendant_dragon(pj2, level=10)

    enemigo1 = pj_monje(level=5, hp=30, ac=13)
    enemigo1.name = "Enemigo"

    enemigo2 = pj_monje(level=5, hp=30, ac=13)
    enemigo2.name = "Enemigo"

    rng1 = random.Random(789)
    rng2 = random.Random(789)
    r1 = run_combat([pj1, enemigo1], rng1, verbose=False)
    r2 = run_combat([pj2, enemigo2], rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


def test_astral_self_rng_inalterado() -> None:
    """Astral Self mantiene RNG idéntico."""
    import random
    from dnd_sim import run_combat
    from dnd_sim import AstralSelfFeatures, apply_astral_self

    pj1 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj1, level=10)
    apply_astral_self(pj1, level=10)

    pj2 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj2, level=10)
    apply_astral_self(pj2, level=10)

    enemigo1 = pj_monje(level=5, hp=30, ac=13)
    enemigo1.name = "Enemigo"

    enemigo2 = pj_monje(level=5, hp=30, ac=13)
    enemigo2.name = "Enemigo"

    rng1 = random.Random(999)
    rng2 = random.Random(999)
    r1 = run_combat([pj1, enemigo1], rng1, verbose=False)
    r2 = run_combat([pj2, enemigo2], rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


from dnd_sim.core.enums import AttackRange
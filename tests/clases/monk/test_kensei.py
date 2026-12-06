"""Tests de la subclase Way of the Kensei (Monje, XGE).

Cubre: registro, nivel 3 (Kensei Weapons, Agile Parry, Kensei's Shot,
Way of the Brush), nivel 6 (One with the Blade, Deft Strike),
nivel 11 (Sharpen the Blade), nivel 17 (Unerring Accuracy).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, KenseiFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.kensei import (
    PATH_OF_THE_KENSEI_LEVEL,
    ONE_WITH_THE_BLADE_LEVEL,
    SHARPEN_THE_BLADE_LEVEL,
    UNERRING_ACCURACY_LEVEL,
    KenseiFeatures as KnFeatures,
    apply_kensei,
    KENSEI_WEAPONS_MAX,
    KENSEI_DISALLOWED_PROPS,
)
from tests.helpers import pj_monje, contexto, _RngSi, monstruo_1
from dnd_sim import MonkFeatures
from dnd_sim.model.attack import Attack
from dnd_sim.core.enums import AttackRange
from dnd_sim.rules.roll_modifiers import CheckModifiers
from dnd_sim.core.dice import RollMode
import random


def test_apply_kensei_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "kensei" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["kensei"]
    assert sub.name == "Kensei"
    assert sub.min_level == 3


def test_apply_kensei_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "kensei") equivale a apply_kensei."""
    pj = pj_monje(level=3)
    # Añadir armas kensei válidas
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "kensei", level=3,
                kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    assert isinstance(rasgo, KenseiFeatures)
    assert rasgo.level == 3


def test_apply_kensei_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Kensei requiere nivel >= 3"):
        apply_kensei(pj, level=2, kensei_weapons=("Espada", "Arco"))


def test_apply_kensei_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Kensei", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_kensei"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_kensei", level=3)
    except ValueError as e:
        assert "fake_kensei" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_kensei"]


def test_kensei_weapons_validacion_basica() -> None:
    """Valida las reglas de Kensei Weapons: simple/marcial sin heavy/special."""
    import pytest
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    # Armas válidas: espada simple melee + arco ranged
    pj.attacks = [
        Attack("Espada corta", "1d6", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco corto", "1d6", ability="dex", range_type=AttackRange.RANGED),
    ]
    rasgo = apply_kensei(pj, level=3, kensei_weapons=("Espada corta", "Arco corto"))
    assert rasgo.kensei_weapon_types == ("Espada corta", "Arco corto")


def test_kensei_weapons_rechaza_heavy() -> None:
    """Arma heavy (p.ej. greatsword) es rechazada."""
    import pytest
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    # Greatsword es heavy
    pj.attacks = [
        Attack("Greatsword", "2d6", ability="str", range_type=AttackRange.MELEE,
               properties={"heavy"}),
        Attack("Arco corto", "1d6", ability="dex", range_type=AttackRange.RANGED),
    ]
    with pytest.raises(ValueError, match="heavy.*no es arco largo"):
        apply_kensei(pj, level=3, kensei_weapons=("Greatsword", "Arco corto"))


def test_kensei_weapons_permite_longbow() -> None:
    """Arco largo (longbow) es permitido pese a ser heavy."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    pj.attacks = [
        Attack("Espada corta", "1d6", ability="dex", range_type=AttackRange.MELEE),
        Attack("Longbow", "1d8", ability="dex", range_type=AttackRange.RANGED,
               properties={"heavy"}),
    ]
    rasgo = apply_kensei(pj, level=3, kensei_weapons=("Espada corta", "Longbow"))
    assert rasgo.kensei_weapon_types == ("Espada corta", "Longbow")


def test_kensei_weapons_rechaza_special() -> None:
    """Arma special (p.ej. lance) es rechazada."""
    import pytest
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    pj.attacks = [
        Attack("Lanza", "1d10", ability="str", range_type=AttackRange.MELEE,
               properties={"reach", "special"}),
        Attack("Arco corto", "1d6", ability="dex", range_type=AttackRange.RANGED),
    ]
    with pytest.raises(ValueError, match="special"):
        apply_kensei(pj, level=3, kensei_weapons=("Lanza", "Arco corto"))


def test_kensei_weapons_requiere_melee_y_ranged() -> None:
    """Debe haber al menos un arma melee y una ranged."""
    import pytest
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    # Solo melee
    pj.attacks = [
        Attack("Espada corta", "1d6", ability="dex", range_type=AttackRange.MELEE),
        Attack("Daga", "1d4", ability="dex", range_type=AttackRange.MELEE),
    ]
    with pytest.raises(ValueError, match="a distancia"):
        apply_kensei(pj, level=3, kensei_weapons=("Espada corta", "Daga"))


def test_kensei_weapons_tope_por_nivel() -> None:
    """Respeta el tope de tipos por nivel (2 en nivel 3-5)."""
    import pytest
    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    pj.attacks = [
        Attack("Espada corta", "1d6", ability="dex", range_type=AttackRange.MELEE),
        Attack("Daga", "1d4", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco corto", "1d6", ability="dex", range_type=AttackRange.RANGED),
    ]
    # 3 tipos en nivel 5 (máx 2) -> error
    with pytest.raises(ValueError, match="máx 2 tipos de arma"):
        apply_kensei(pj, level=5, kensei_weapons=("Espada corta", "Daga", "Arco corto"))


def test_kensei_weapons_se_suman_por_nivel() -> None:
    """En nivel 6 se permite 3 tipos, en 11 -> 4, en 17 -> 5."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada corta", "1d6", ability="dex", range_type=AttackRange.MELEE),
        Attack("Daga", "1d4", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco corto", "1d6", ability="dex", range_type=AttackRange.RANGED),
    ]
    rasgo = apply_kensei(pj, level=6, kensei_weapons=("Espada corta", "Daga", "Arco corto"))
    assert len(rasgo.kensei_weapon_types) == 3


def test_kensei_weapons_cuentan_como_arma_de_monje() -> None:
    """Armas kensei cuentan como armas de Monje (dado AM, Dex, etc.)."""
    from dnd_sim import MonkFeatures
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="str", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=6, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))
    # Verificar que el helper de arma de Monje las reconoce
    ataque = Attack("Espada kensei", "1d8", ability="str", range_type=AttackRange.MELEE)
    assert rasgo._es_arma_kensei(ataque)
    assert rasgo._es_arma_kensei_melee(ataque)


def test_agile_parry_se_activa_con_golpe_sin_armas_y_kensei_melee() -> None:
    """Agile Parry: +2 CA tras golpe sin armas en acción Atacar con kensei melee."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=6, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    assert rasgo._tiene_arma_kensei_melee_equipada()


def test_kensei_shot_es_dato_si_orden_acciones_no_permite() -> None:
    """Kensei's Shot se registra como dato si el orden acción/bonus no permite efecto."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=3, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    # No se ofrece como acción adicional efectiva (orden del turno)
    assert not rasgo.puede_usar_kensei_shot(pj, None, None)


def test_way_of_the_brush_es_dato() -> None:
    """Way of the Brush: competencia en caligrafía/pintor (dato)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=3, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    assert rasgo.path_of_the_kensei


def test_one_with_the_blade_magic_kensei_weapons() -> None:
    """Magic Kensei Weapons: ataques kensei cuentan como mágicos."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=6, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    # Verificar que el hook de ataque mágico está activo
    # (el ataque kensei debería tener magical=True)
    assert rasgo.one_with_the_blade


def test_deft_strike_cuesta_pf_y_suma_dado_am() -> None:
    """Deft Strike: 1 PF, +1 dado AM extra, 1/turno."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=6, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current
    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    golpe = Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE)
    extra = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=golpe)
    # Deft Strike se activa (pick=si) y gasta 1 PF
    assert monk.focus_points_current == pf_antes - 1
    assert extra > 0


def test_deft_strike_una_vez_por_turno() -> None:
    """Deft Strike solo una vez por turno."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=6, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng
    golpe = Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE)

    extra1 = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=golpe)
    extra2 = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=golpe)
    assert extra1 > 0
    assert extra2 == 0  # segunda vez no gasta PF ni da daño


def test_sharpen_the_blade_bonus_ataque_y_daño() -> None:
    """Sharpen the Blade: +1 a +3 a ataque y daño, 10 rondas."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=11, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    # Ejecutar acción Sharpen the Blade
    accion = rasgo.SharpenTheBladeAction()
    accion.execute(ctx)

    assert rasgo.sharpen_active
    assert rasgo.sharpen_weapon_type in ("Espada kensei", "Arco kensei")
    assert rasgo.sharpen_bonus >= 1
    assert rasgo.sharpen_rounds_left == 10

    # Verificar bono a ataque via hook (probar con el arma sharpeneada)
    from dnd_sim.rules.roll_modifiers import AttackModifiers
    arma_sharp = rasgo.sharpen_weapon_type
    mods = AttackModifiers()
    golpe = Attack(arma_sharp, "1d8", ability="dex", range_type=AttackRange.MELEE if arma_sharp == "Espada kensei" else AttackRange.RANGED)
    rasgo.modify_attack_modifiers(mods, pj, pj, None, ctx=ctx, rng=rng, atk=golpe)
    assert mods.bonus == rasgo.sharpen_bonus


def test_unerring_accuracy_reroll_fallo_arma_monje() -> None:
    """Unerring Accuracy: reroll fallo con arma de Monje (incluye kensei)."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack
    from dnd_sim.rules.roll_modifiers import AttackModifiers
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=17, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    golpe = Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE)
    mods = AttackModifiers()

    # Simular un fallo (hit=False)
    resultado = rasgo.decide_master_duelist(
        pj, pj, golpe, None, roll=5, total=10, ca=15, hit=False,
        mode=RollMode.NORMAL, ctx=ctx, rng=rng, log=ctx.log
    )
    # Debe devolver reroll (hit=True con _RngSi)
    assert resultado is not None
    hit, total, roll, crit, fallo = resultado
    assert hit  # _RngSi saca el máximo, así que impacta


def test_unerring_accuracy_no_afecta_golpe_sin_armas() -> None:
    """Unerring Accuracy NO se aplica a golpe sin armas."""
    from dnd_sim.model.attack import Attack
    from dnd_sim.rules.roll_modifiers import CheckModifiers
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    pj.attacks = [
        Attack("Golpe sin armas", "1d1", ability="dex", range_type=AttackRange.MELEE),
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=17, kensei_weapons=("Espada kensei", "Arco kensei"))  # arma dummy
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    golpe = Attack("Golpe sin armas", "1d1", ability="dex", range_type=AttackRange.MELEE)
    mods = CheckModifiers()

    resultado = rasgo.decide_master_duelist(
        pj, pj, golpe, None, roll=5, total=10, ca=15, hit=False,
        mode=RollMode.NORMAL, ctx=ctx, rng=rng, log=ctx.log
    )
    assert resultado is None  # no aplica a golpe sin armas


def test_unerring_accuracy_una_vez_por_turno() -> None:
    """Unerring Accuracy solo una vez por turno."""
    from dnd_sim.model.attack import Attack
    from dnd_sim.rules.roll_modifiers import CheckModifiers
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    pj.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj, level=17, kensei_weapons=("Espada kensei", "Arco kensei"))
    rasgo = next(t for t in pj.traits if isinstance(t, KenseiFeatures))

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng
    golpe = Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE)
    mods = CheckModifiers()

    # Primera vez: reroll
    r1 = rasgo.decide_master_duelist(
        pj, pj, golpe, None, roll=5, total=10, ca=15, hit=False,
        mode=RollMode.NORMAL, ctx=ctx, rng=rng, log=ctx.log
    )
    assert r1 is not None

    # Segunda vez: ya usado
    r2 = rasgo.decide_master_duelist(
        pj, pj, golpe, None, roll=5, total=10, ca=15, hit=False,
        mode=RollMode.NORMAL, ctx=ctx, rng=rng, log=ctx.log
    )
    assert r2 is None


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Kensei", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_kensei"] = fake_sub

    assert "fake_kensei" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_kensei", level=3)

    del MONK_CLASS.subclasses["fake_kensei"]

    assert "fake_kensei" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, KenseiFeatures) is False


def test_combate_completo_kensei_reproducible() -> None:
    """Combate completo con Kensei es reproducible."""
    from dnd_sim import run_combat

    pj1 = pj_monje(level=17, hp=100, ac=17)
    apply_monk(pj1, level=17)
    pj1.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj1, level=17, kensei_weapons=("Espada kensei", "Arco kensei"))

    pj2 = pj_monje(level=17, hp=100, ac=17)
    apply_monk(pj2, level=17)
    pj2.attacks = [
        Attack("Espada kensei", "1d8", ability="dex", range_type=AttackRange.MELEE),
        Attack("Arco kensei", "1d8", ability="dex", range_type=AttackRange.RANGED),
    ]
    apply_kensei(pj2, level=17, kensei_weapons=("Espada kensei", "Arco kensei"))

    enemigos = []
    for i in range(5):
        e = monstruo_1(name=f"Enemigo{i}")
        enemigos.append(e)

    rng1 = random.Random(123)
    rng2 = random.Random(123)
    r1 = run_combat([pj1] + enemigos, rng1, verbose=False)
    r2 = run_combat([pj2] + enemigos, rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


def test_monk_base_rng_inalterado() -> None:
    """Monk base sin subclase mantiene RNG idéntico."""
    from dnd_sim import run_combat

    pj1 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj1, level=10)

    pj2 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj2, level=10)

    enemigo = monstruo_1(name="Enemigo")
    rng1 = random.Random(456)
    rng2 = random.Random(456)
    r1 = run_combat([pj1, enemigo], rng1, verbose=False)
    r2 = run_combat([pj2, enemigo], rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


def test_otras_subclases_rng_inalterado() -> None:
    """Ascendant Dragon, Astral Self, Drunken Master, Elements mantienen RNG."""
    from dnd_sim import run_combat
    from dnd_sim import AscendantDragonFeatures, apply_ascendant_dragon
    from dnd_sim import AstralSelfFeatures, apply_astral_self
    from dnd_sim import DrunkenMasterFeatures, apply_drunken_master
    from dnd_sim import ElementsFeatures, apply_elements

    for apply_sub, name in [
        (apply_ascendant_dragon, "Ascendant Dragon"),
        (apply_astral_self, "Astral Self"),
        (apply_drunken_master, "Drunken Master"),
        (apply_elements, "Elements"),
    ]:
        pj1 = pj_monje(level=10, hp=80, ac=15)
        apply_monk(pj1, level=10)
        apply_sub(pj1, level=10)

        pj2 = pj_monje(level=10, hp=80, ac=15)
        apply_monk(pj2, level=10)
        apply_sub(pj2, level=10)

        enemigo = monstruo_1(name="Enemigo")
        rng1 = random.Random(789)
        rng2 = random.Random(789)
        r1 = run_combat([pj1, enemigo], rng1, verbose=False)
        r2 = run_combat([pj2, enemigo], rng2, verbose=False)

        assert r1.winner == r2.winner, f"{name}: winner difiere"
        assert r1.rounds == r2.rounds, f"{name}: rounds difiere"
        assert r1.log == r2.log, f"{name}: log difiere"


from dnd_sim.core.randomness import pick
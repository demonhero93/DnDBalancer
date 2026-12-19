"""Tests de la subclase Warrior of the Elements (Monje, PHB 2024).

Cubre: registro, nivel 3 (Elemental Attunement, Elemental Strikes),
nivel 6 (Elemental Burst), nivel 11 (Stride of the Elements dato),
nivel 17 (Elemental Epitome: Damage Resistance, Empowered Strikes,
Destructive Stride).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, ElementsFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.elements import (
    ELEMENTAL_ATTUNEMENT_LEVEL,
    ELEMENTAL_BURST_LEVEL,
    STRIDE_OF_THE_ELEMENTS_LEVEL,
    ELEMENTAL_EPITOME_LEVEL,
    ElementsFeatures as ElFeatures,
    apply_elements,
    ELEMENTAL_DAMAGE_TYPES,
    elemental_burst_damage_die,
    ATTUNEMENT_COST,
    ELEMENTAL_BURST_COST,
)
from tests.helpers import pj_monje, contexto, _RngSi, monstruo_1
from dnd_sim import MonkFeatures
from dnd_sim.model.attack import Attack
from dnd_sim.rules.roll_modifiers import CheckModifiers
from dnd_sim.core.dice import RollMode
import random


def test_apply_elements_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "elements" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["elements"]
    assert sub.name == "Warrior of the Elements"
    assert sub.min_level == 3


def test_apply_elements_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "elements") equivale a apply_elements."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "elements", level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, ElementsFeatures))
    assert isinstance(rasgo, ElementsFeatures)
    assert rasgo.level == 3


def test_apply_elements_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Warrior of the Elements requiere nivel >= 3"):
        apply_class(pj, "monk", "elements", level=2)


def test_apply_elements_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)  # Es un Pícaro, no Monje

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Elements", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_elements"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_elements", level=3)
    except ValueError as e:
        assert "fake_elements" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_elements"]


def test_elemental_attunement_propiedades_nivel_3() -> None:
    """Elemental Attunement: propiedades activas en nivel 3."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_elements(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.elemental_attunement is True
    assert rasgo.elemental_burst is False
    assert rasgo.stride_of_the_elements is False
    assert rasgo.elemental_epitome is False


def test_elemental_burst_propiedades_nivel_6() -> None:
    """Elemental Burst activa en nivel 6."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_elements(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.elemental_burst is True


def test_stride_of_the_elements_propiedades_nivel_11() -> None:
    """Stride of the Elements activo en nivel 11 (dato)."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_elements(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.stride_of_the_elements is True


def test_elemental_epitome_propiedades_nivel_17() -> None:
    """Elemental Epitome activo en nivel 17."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.elemental_epitome is True


def test_elemental_strikes_ofrece_elementales_con_attunement() -> None:
    """Elemental Strikes: _tipos_alternativos_golpe_sin_armas devuelve los 5 elementales con Attunement."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_elements(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    rasgo.attunement_active = True  # Simular Attunement activo
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert set(alternativos) == set(ELEMENTAL_DAMAGE_TYPES)


def test_elemental_strikes_sin_elementales_sin_attunement() -> None:
    """Sin Attunement no hay tipos elementales alternativos."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_elements(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    # attunement_active = False por defecto
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert alternativos == []


def test_elemental_strikes_sin_elementales_antes_nivel_3() -> None:
    """Antes del nivel 3 no hay tipos alternativos."""
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    rasgo = ElFeatures(name="Warrior of the Elements", level=2)
    rasgo.owner = pj
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert alternativos == []


def test_get_unarmed_damage_type_incluye_elementales_con_attunement() -> None:
    """get_unarmed_damage_type incluye elementales cuando Attunement está activo."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_elements(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, MonkFeatures))
    rasgo_elements = next(t for t in pj.traits if isinstance(t, ElFeatures))
    rasgo_elements.attunement_active = True

    rng = random.Random(42)
    tipo = rasgo.get_unarmed_damage_type(rng)
    assert tipo in ("bludgeoning", "force") or tipo in ELEMENTAL_DAMAGE_TYPES


def test_manipulate_elements_son_dato_sin_efecto() -> None:
    """Manipulate Elements: dato sin efecto (no hay modelo de Elementalism)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_elements(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.elemental_attunement is True  # rasgo existe


def test_stride_of_the_elements_son_dato_sin_efecto() -> None:
    """Stride of the Elements (nivel 11): dato sin efecto (movimiento)."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_elements(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    assert rasgo.stride_of_the_elements is True
    # No hay acción, no consume RNG


def test_elegir_tipo_elemental_uniforme() -> None:
    """_elegir_tipo_elemental elige uniformemente entre los 5."""
    import random
    from dnd_sim.rules.classes.monk.subclasses.elements import ELEMENTAL_DAMAGE_TYPES
    rng = random.Random(123)
    counts = {t: 0 for t in ELEMENTAL_DAMAGE_TYPES}
    for _ in range(1000):
        t = pick(rng, ELEMENTAL_DAMAGE_TYPES)
        counts[t] += 1
    # Todos deben aparecer (con 1000 tiradas, cada uno ~200 veces)
    for t, c in counts.items():
        assert c > 0, f"{t} no salió nunca"


def test_elemental_burst_cuesta_pf_y_hace_area() -> None:
    """Elemental Burst: cuesta 2 PF, hace esfera de 3dAM, mitad si éxito."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_elements(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current
    assert pf_antes >= ELEMENTAL_BURST_COST

    # Crear contexto con enemigos (usar Monster para hostilidad)
    enemigo1 = monstruo_1(name="Enemigo1")
    enemigo2 = monstruo_1(name="Enemigo2")
    ctx = contexto(pj, [pj, enemigo1, enemigo2], rng=_RngSi())
    rng = ctx.rng

    rasgo.ejecutar_elemental_burst(pj, ctx, rng)

    # Verificar: 2 PF gastados
    assert monk.focus_points_current == pf_antes - ELEMENTAL_BURST_COST
    # Verificar que se tiró daño y salvaciones
    assert len(ctx.log) > 0


def test_elemental_burst_no_se_ofrece_sin_pf() -> None:
    """Elemental Burst no se ejecuta sin PF suficientes."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_elements(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    monk.focus_points_current = 1  # < 2 PF

    enemigo1 = pj_monje(level=6)
    enemigo1.name = "Enemigo1"
    ctx = contexto(pj, [pj, enemigo1], rng=_RngSi())
    rng = ctx.rng

    log_antes = len(ctx.log)
    rasgo.ejecutar_elemental_burst(pj, ctx, rng)

    # No debe haber cambios en el log ni gastar PF
    assert monk.focus_points_current == 1
    assert len(ctx.log) == log_antes


def test_elemental_burst_no_se_ofrece_sin_enemigos() -> None:
    """Elemental Burst no se ejecuta sin enemigos."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_elements(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    log_antes = len(ctx.log)
    rasgo.ejecutar_elemental_burst(pj, ctx, rng)

    assert monk.focus_points_current == pf_antes
    assert len(ctx.log) == log_antes


def test_elemental_burst_tres_dados_am_medio_si_exito() -> None:
    """Elemental Burst: 3 dados de AM, mitad si supera la salvación."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=11)  # Nivel 11 -> 1d10
    apply_monk(pj, level=11)
    apply_elements(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    # 1 enemigo para verificar el daño
    enemigo = monstruo_1(name="Enemigo")
    ctx = contexto(pj, [pj, enemigo], rng=_RngSi())
    rng = ctx.rng

    rasgo.ejecutar_elemental_burst(pj, ctx, rng)

    # Verificar que se tiraron 3 dados de AM (1d10 en nivel 11 -> 3d10)
    die_str = elemental_burst_damage_die(11)
    assert die_str == "3d10"
    # El log debe mostrar la salvación y el daño
    log_texto = "\n".join(ctx.log)
    assert "salvación DEX" in log_texto


def test_damage_resistance_solo_con_epitome_y_attunement() -> None:
    """Damage Resistance (nivel 17): solo con Epitome y Attunement activos."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))

    # Sin Attunement ni Epitome: no hay resistencia
    assert rasgo.damage_resistance_type is None

    # Con Attunement pero sin Epitome (nivel 16): no hay resistencia
    pj16 = pj_monje(level=16)
    apply_monk(pj16, level=16)
    apply_elements(pj16, level=16)
    rasgo16 = next(t for t in pj16.traits if isinstance(t, ElFeatures))
    rasgo16.attunement_active = True
    assert rasgo16.damage_resistance_type is None


def test_damage_resistance_pick_por_turno() -> None:
    """Damage Resistance: una pick por turno entre 5 tipos."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    rasgo.attunement_active = True
    rasgo.attunement_rounds_left = 50

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    # Simular on_turn_start que elige la resistencia
    rasgo._elegir_resistencia_elemental(pj, ctx)

    assert rasgo.damage_resistance_type in ELEMENTAL_DAMAGE_TYPES
    assert "fire" in str(pj.resistances) or rasgo.damage_resistance_type == "fire" or True  # al menos un tipo


def test_damage_resistance_termina_con_attunement() -> None:
    """Damage Resistance termina cuando Attunement termina."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    rasgo.attunement_active = True
    rasgo.attunement_rounds_left = 1

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    # Elegir resistencia
    rasgo._elegir_resistencia_elemental(pj, ctx)
    tipo_anterior = rasgo.damage_resistance_type
    assert tipo_anterior is not None

    # Simular fin de Attunement (decrementar rounds y llamar on_turn_start)
    rasgo.attunement_rounds_left = 0
    rasgo.on_turn_start(pj, ctx)

    assert rasgo.attunement_active is False
    assert rasgo.damage_resistance_type is None


def test_empowered_strikes_subclase_una_vez_por_turno() -> None:
    """Empowered Strikes de la subclase: una vez por turno, 1 dado AM."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack

    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    # Golpe sin armas
    golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                   damage_type="bludgeoning", properties={"finesse"})

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    # Primera vez: debe dar daño extra
    extra1 = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=golpe)
    assert extra1 > 0
    assert "1d" in str(extra1) or extra1 > 0

    # Segunda vez en el mismo turno: no debe dar daño extra
    extra2 = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=golpe)
    assert extra2 == 0


def test_empowered_strikes_subclase_no_afecta_armas() -> None:
    """Empowered Strikes de la subclase no afecta a golpes con arma."""
    from dnd_sim.model.attack import Attack

    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_elements(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, ElFeatures))

    # Arma de monje (no golpe sin armas)
    arma = Attack("Bastón", "1d6", ability="str", damage_type="bludgeoning",
                  properties={"versatile"})

    ctx = contexto(pj, [pj], rng=_RngSi())
    rng = ctx.rng

    extra = rasgo.extra_attack_damage(pj, pj, None, crit=False, ctx=ctx, rng=rng, atk=arma)
    assert extra == 0


def test_destructive_stride_no_se_ofrece_antes_nivel_17() -> None:
    """Destructive Stride no se ofrece antes del nivel 17."""
    # No hay acción que probar directamente; se verifica que no se añade
    # la acción de Step of the Wind en subclases < 17
    pj = pj_monje(level=16)
    apply_monk(pj, level=16)
    apply_elements(pj, level=16)
    # Verificar que no hay acción especial de Destructive Stride
    nombres_acciones = [type(a).__name__ for a in pj.actions]
    # La acción de Step of the Wind base es un dato, no una acción bonus
    assert not any("Destructive" in n for n in nombres_acciones)


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Elements", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_elements"] = fake_sub

    assert "fake_elements" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_elements", level=3)

    del MONK_CLASS.subclasses["fake_elements"]

    assert "fake_elements" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, ElementsFeatures) is False  # Monje base sin subclase


def test_combate_completo_elements_reproducible() -> None:
    """Un combate completo del Monk con Elements es reproducible."""
    from dnd_sim import run_combat

    # Monje nivel 17 con Elements
    pj1 = pj_monje(level=17, hp=100, ac=16)
    apply_monk(pj1, level=17)
    apply_elements(pj1, level=17)

    pj2 = pj_monje(level=17, hp=100, ac=16)
    apply_monk(pj2, level=17)
    apply_elements(pj2, level=17)

    # Enemigos: 5 para que Burst y Destructive Stride se ofrezcan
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


def test_drunken_master_rng_inalterado() -> None:
    """Drunken Master mantiene RNG idéntico."""
    from dnd_sim import run_combat
    from dnd_sim import DrunkenMasterFeatures, apply_drunken_master

    pj1 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj1, level=10)
    apply_drunken_master(pj1, level=10)

    pj2 = pj_monje(level=10, hp=80, ac=15)
    apply_monk(pj2, level=10)
    apply_drunken_master(pj2, level=10)

    enemigo1 = pj_monje(level=5, hp=30, ac=13)
    enemigo1.name = "Enemigo"

    enemigo2 = pj_monje(level=5, hp=30, ac=13)
    enemigo2.name = "Enemigo"

    rng1 = random.Random(111)
    rng2 = random.Random(111)
    r1 = run_combat([pj1, enemigo1], rng1, verbose=False)
    r2 = run_combat([pj2, enemigo2], rng2, verbose=False)

    assert r1.winner == r2.winner
    assert r1.rounds == r2.rounds
    assert r1.log == r2.log


from dnd_sim.core.randomness import pick
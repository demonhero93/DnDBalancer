"""Tests de la subclase Way of the Astral Self (Monje).

Cubre: registro, nivel 3 (Arms), nivel 6 (Visage), nivel 11 (Body),
nivel 17 (Awakened).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, AstralSelfFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.astral_self import (
    ARMS_LEVEL,
    ASTRAL_DURATION_ROUNDS,
    AstralSelfFeatures as AsFeatures,
    apply_astral_self,
)
from tests.helpers import pj_monje, ctx_turno, contexto
from dnd_sim import MonkFeatures
from dnd_sim.model.attack import Attack
from dnd_sim.rules.roll_modifiers import CheckModifiers


def test_apply_astral_self_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "astral_self" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["astral_self"]
    assert sub.name == "Astral Self"
    assert sub.min_level == 3


def test_apply_astral_self_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "astral_self") equivale a apply_astral_self."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "astral_self", level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AstralSelfFeatures))
    assert isinstance(rasgo, AstralSelfFeatures)
    assert rasgo.level == 3


def test_apply_astral_self_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Astral Self requiere nivel >= 3"):
        apply_class(pj, "monk", "astral_self", level=2)


def test_apply_astral_self_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Astral", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_astral"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_astral", level=3)
    except ValueError as e:
        assert "fake_astral" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_astral"]


def test_arms_propiedades_nivel_3() -> None:
    """Arms of the Astral Self: propiedades activas en nivel 3."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_astral_self(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    assert rasgo.arms_of_the_astral_self is True
    assert rasgo.visage_of_the_astral_self is False
    assert rasgo.body_of_the_astral_self is False
    assert rasgo.awakened_astral_self is False


def test_visage_propiedades_nivel_6() -> None:
    """Visage activo en nivel 6 (dato antes del 11)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_astral_self(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    assert rasgo.visage_of_the_astral_self is True


def test_body_propiedades_nivel_11() -> None:
    """Body activo en nivel 11 (estado derivado)."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_astral_self(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    assert rasgo.body_of_the_astral_self is True
    # Body es derivado: solo True si arms y visage están activos
    assert rasgo.body_active is False


def test_awakened_propiedades_nivel_17() -> None:
    """Awakened activo en nivel 17."""
    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_astral_self(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    assert rasgo.awakened_astral_self is True


def test_activar_brazos_cuesta_pf_y_explota() -> None:
    """Arms: cuesta 1 PF, hace explosión de 2dAM fuerza a enemigos."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    pf_antes = monk.focus_points_current
    assert pf_antes >= 1

    # Crear contexto con enemigos
    enemigo1 = pj_monje(level=5)
    enemigo1.name = "Enemigo1"
    enemigo2 = pj_monje(level=5)
    enemigo2.name = "Enemigo2"
    ctx = contexto(pj, [pj, enemigo1, enemigo2], seed=42)
    rng = ctx.rng

    rasgo.activar_brazos(pj, ctx, rng)

    # Verificar: 1 PF gastado, brazos activos, 100 rondas
    assert monk.focus_points_current == pf_antes - 1
    assert rasgo.arms_active is True
    assert rasgo.arms_rounds_left == ASTRAL_DURATION_ROUNDS


def test_brazos_no_se_ofrecen_si_ya_activos() -> None:
    """Arms no se activa si ya están activos."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rasgo.arms_active = True
    pf_antes = monk.focus_points_current

    enemigo = pj_monje(level=5)
    enemigo.name = "Enemigo"
    ctx = contexto(pj, [pj, enemigo], seed=42)

    rasgo.activar_brazos(pj, ctx, ctx.rng)

    # No debe gastar PF ni cambiar nada
    assert monk.focus_points_current == pf_antes


def test_sabiduria_en_salvaciones_fuerza_con_brazos() -> None:
    """Arms: usa Sab en salvaciones de Fuerza si es mayor."""
    pj = pj_monje(level=5)
    # Forzar Sab > Fue
    pj.abilities = type('Abilities', (), {
        'mod': lambda self, a: 4 if a == "wis" else 2 if a == "str" else 0
    })()
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    rasgo.arms_active = True

    mods = CheckModifiers()
    rasgo.modify_save_modifiers(mods, pj, "str", ctx=None, rng=None)

    assert mods.ability == "wis"


def test_sabiduria_no_en_salvaciones_sin_brazos() -> None:
    """Sin Arms, no cambia el modificador de salvación."""
    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))

    mods = CheckModifiers()
    rasgo.modify_save_modifiers(mods, pj, "str", ctx=None, rng=None)

    # Sin brazos activos, no debe forzar Sab (ability_override es None)
    assert mods.ability_override is None


def test_golpes_con_brazos_usan_sab_y_fuerza() -> None:
    """Golpes sin armas con brazos: usan mayor de Fue/Des/Sab, daño Force."""
    from dnd_sim import MonkFeatures
    from dnd_sim.model.attack import Attack

    pj = pj_monje(level=5)
    # Sab > Des > Fue
    pj.abilities = type('Abilities', (), {
        'mod': lambda self, a: 4 if a == "wis" else 3 if a == "dex" else 2
    })()
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))
    rasgo.arms_active = True

    # Golpe sin armas
    golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                   damage_type="bludgeoning", properties={"finesse"})

    mods = CheckModifiers()
    rasgo.modify_attack_modifiers(mods, pj, pj, None, ctx=None, rng=None, atk=golpe)

    # Debe usar Sabiduría (el mayor)
    assert mods.ability_override == "wis"

    # Tipo de daño: override a force
    tipo = rasgo.get_unarmed_damage_type_override(None, pj)
    assert tipo == "force"

    # No ofrece tipos alternativos
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert alternativos == []


def test_golpes_con_arma_no_usan_brazos() -> None:
    """Golpes con armas no usan los brazos astrales."""
    from dnd_sim.model.attack import Attack

    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_astral_self(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    rasgo.arms_active = True

    # Arma de monje (no golpe sin armas)
    arma = Attack("Bastón", "1d6", ability="str", damage_type="bludgeoning",
                  properties={"versatile"})

    mods = CheckModifiers()
    rasgo.modify_attack_modifiers(mods, pj, pj, None, ctx=None, rng=None, atk=arma)

    # No debe forzar Sab (usa la ability del arma)
    assert mods.ability_override != "wis"


def test_visage_dato_antes_nivel_11() -> None:
    """Visage es dato antes del 11 (no se ofrece como acción)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_astral_self(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))
    assert rasgo.visage_of_the_astral_self is True
    # Visage existe pero no tiene efecto mecánico en combate


def test_body_derivado_solo_con_brazos_y_rostro() -> None:
    """Body solo está activo si ambos brazos y rostro lo están."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_astral_self(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AsFeatures))

    assert rasgo.body_of_the_astral_self is True
    assert rasgo.body_active is False  # brazos y rostro inactivos

    rasgo.arms_active = True
    assert rasgo.body_active is False  # solo brazos

    rasgo.visage_active = True
    assert rasgo.body_active is True  # ambos


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Astral", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_astral"] = fake_sub

    assert "fake_astral" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_astral", level=3)

    del MONK_CLASS.subclasses["fake_astral"]

    assert "fake_astral" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, AstralSelfFeatures) is False
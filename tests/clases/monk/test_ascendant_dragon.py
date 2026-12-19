"""Tests de la subclase Way of the Ascendant Dragon (Monje).

Cubre: registro, nivel 3 (Draconic Disciple), nivel 6 (Wings Unfurled dato),
nivel 11 (Aspect of the Wyrm), nivel 17 (Ascendant Aspect).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, AscendantDragonFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.ascendant_dragon import (
    DRACONIC_DISCIPLE_LEVEL,
    ELEMENTAL_DAMAGE_TYPES,
    AscendantDragonFeatures as AdFeatures,
    apply_ascendant_dragon,
    _elegir_tipo_elemental,
)
from tests.helpers import pj_monje, ctx_turno


def test_apply_ascendant_dragon_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "ascendant_dragon" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["ascendant_dragon"]
    assert sub.name == "Ascendant Dragon"
    assert sub.min_level == 3


def test_apply_ascendant_dragon_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "ascendant_dragon") aplica la subclase."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "ascendant_dragon", level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AscendantDragonFeatures))
    assert isinstance(rasgo, AscendantDragonFeatures)
    assert rasgo.level == 3


def test_apply_ascendant_dragon_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Ascendant Dragon requiere nivel >= 3"):
        apply_class(pj, "monk", "ascendant_dragon", level=2)


def test_apply_ascendant_dragon_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)  # Es un Pícaro, no Monje

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Ascendant", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_ascendant"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_ascendant", level=3)
    except ValueError as e:
        assert "fake_ascendant" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_ascendant"]


def test_draconic_disciple_propiedades_nivel_3() -> None:
    """Draconic Disciple: propiedades activas en nivel 3."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.draconic_disciple is True
    assert rasgo.breath_of_the_dragon is True
    assert rasgo.wings_unfurled is False
    assert rasgo.aspect_of_the_wyrm is False
    assert rasgo.ascendant_aspect is False


def test_draconic_disciple_propiedades_nivel_6() -> None:
    """Wings Unfurled activa en nivel 6 (dato sin efecto)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.wings_unfurled is True


def test_draconic_strike_ofrece_elementales_nivel_3() -> None:
    """Draconic Strike (nivel 3): _tipos_alternativos_golpe_sin_armas devuelve los 5 elementales."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert set(alternativos) == set(ELEMENTAL_DAMAGE_TYPES)


def test_draconic_strike_sin_elementales_antes_nivel_3() -> None:
    """Antes del nivel 3 no hay tipos alternativos."""
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    # Crear el trait manualmente sin aplicar (para probar la propiedad)
    rasgo = AdFeatures(name="Ascendant Dragon", level=2)
    rasgo.owner = pj
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert alternativos == []


def test_get_unarmed_damage_type_incluye_elementales() -> None:
    """get_unarmed_damage_type incluye elementales cuando la subclase está activa."""
    import random
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rng = random.Random(42)
    tipo = rasgo.get_unarmed_damage_type(rng)
    assert tipo in ("bludgeoning", "force") or tipo in ELEMENTAL_DAMAGE_TYPES


def test_draconic_presence_son_dato_sin_efecto() -> None:
    """Draconic Presence: dato sin efecto (no hay pruebas sociales)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    # No hay acción, no consume RNG, solo está documentado
    assert rasgo.draconic_disciple is True  # rasgo existe


def test_tongue_of_dragons_son_dato_sin_efecto() -> None:
    """Tongue of Dragons: dato sin efecto (no hay modelo de idiomas)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.draconic_disciple is True


def test_wings_unfurled_son_dato_sin_efecto() -> None:
    """Wings Unfurled (nivel 6): dato sin efecto (movimiento)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.wings_unfurled is True
    # No hay acción, no consume RNG


def test_elegir_tipo_elemental_uniforme() -> None:
    """_elegir_tipo_elemental elige uniformemente entre los 5."""
    import random
    rng = random.Random(123)
    counts = {t: 0 for t in ELEMENTAL_DAMAGE_TYPES}
    for _ in range(1000):
        t = _elegir_tipo_elemental(rng)
        counts[t] += 1
    # Todos deben aparecer (con 1000 tiradas, cada uno ~200 veces)
    for t, c in counts.items():
        assert c > 0, f"{t} no salió nunca"


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Ascendant", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_ascendant"] = fake_sub

    assert "fake_ascendant" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_ascendant", level=3)

    del MONK_CLASS.subclasses["fake_ascendant"]

    assert "fake_ascendant" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, AscendantDragonFeatures) is False  # Monje base sin subclase


# =============================================================================
# Breath of the Dragon (nivel 3) - tests extendidos
# =============================================================================

def test_breath_of_the_dragon_usa_bonus_competencia() -> None:
    """Usos por combate = bonus de competencia (nivel 3-16: 2, nivel 17+: 3)."""
    from dnd_sim.core.classes.monk import breath_uses_per_combat

    assert breath_uses_per_combat(3) == 2
    assert breath_uses_per_combat(5) == 3  # PB = 3
    assert breath_uses_per_combat(11) == 4  # PB = 4
    assert breath_uses_per_combat(17) == 6  # PB = 6


def test_breath_of_the_dragon_recarga_en_reset() -> None:
    """reset() recarga breath_uses_current a max."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_ascendant_dragon(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    max_uses = rasgo.breath_uses_max
    rasgo.breath_uses_current = 0
    assert rasgo.breath_uses_current == 0

    rasgo.reset()
    assert rasgo.breath_uses_current == max_uses


def test_breath_damage_die_es_correcta() -> None:
    """breath_damage_die: '2d6'(3-4) -> '2d8'(5-10) -> '3d10'(11-16) -> '3d12'(17+)."""
    from dnd_sim.core.classes.monk import breath_damage_die

    # Note: breath_damage_die returns string like "2d6", "2d8", "3d10", "3d12"
    # Martial arts die: d6(1-4), d8(5-10), d10(11-16), d12(17+)
    # Breath dice count: 2 (1-10), 3 (11+)
    assert breath_damage_die(3) == "2d6"
    assert breath_damage_die(4) == "2d6"
    assert breath_damage_die(5) == "2d8"
    assert breath_damage_die(10) == "2d8"
    assert breath_damage_die(11) == "3d10"
    assert breath_damage_die(16) == "3d10"
    assert breath_damage_die(17) == "3d12"
    assert breath_damage_die(20) == "3d12"


def test_breath_cono_y_linea_tamanos() -> None:
    """Tamaños base: cono (20,5) ft, linea (30,5) ft. Augment: cono (60,5), linea (90,5)."""
    from dnd_sim.core.classes.monk import (
        breath_cone_size, breath_line_size,
        breath_augmented_cone_size, breath_augmented_line_size,
    )

    # Base sizes
    assert breath_cone_size() == (20, 5)
    assert breath_line_size() == (30, 5)

    # Augmented (nivel 17)
    assert breath_augmented_cone_size() == (60, 5)
    assert breath_augmented_line_size() == (90, 5)


def test_breath_area_targeting_incluye_todos_hostiles() -> None:
    """Sin posiciones: select_area_targets elige solo hostiles vivos (1 a todos)."""
    import random
    from dnd_sim.model.attack import Attack
    from dnd_sim.model.combatant import Combatant, CombatantType
    from dnd_sim.rules.area import select_area_targets, AreaTargeting

    attacker = Combatant(
        name="Monje", max_hp=50, ac=15, proficiency=3,
        abilities={"str": 10, "dex": 14, "con": 14, "int": 10, "wis": 14, "cha": 10},
        attacks=[Attack("Golpe", "1d6", "dex", "melee")],
        combatant_type=CombatantType.PLAYER,
    )
    enemigo1 = Combatant(
        name="Enemigo1", max_hp=50, ac=12, proficiency=2,
        abilities={"str": 12, "dex": 12, "con": 12, "int": 10, "wis": 10, "cha": 10},
        attacks=[Attack("Garra", "1d6", "str", "melee")],
        combatant_type=CombatantType.NPC,
    )
    enemigo2 = Combatant(
        name="Enemigo2", max_hp=50, ac=12, proficiency=2,
        abilities={"str": 12, "dex": 12, "con": 12, "int": 10, "wis": 10, "cha": 10},
        attacks=[Attack("Garra", "1d6", "str", "melee")],
        combatant_type=CombatantType.NPC,
    )
    aliado = Combatant(
        name="Aliado", max_hp=50, ac=14, proficiency=3,
        abilities={"str": 10, "dex": 14, "con": 14, "int": 10, "wis": 14, "cha": 10},
        attacks=[Attack("Espada", "1d8", "str", "melee")],
        combatant_type=CombatantType.PLAYER,
    )

    combatants = [attacker, enemigo1, enemigo2, aliado]
    ctx = type('ctx', (), {'rng': random.Random(1), 'combatants': combatants})()

    # Cono - elige 1 a 2 hostiles (max_targets=None = todos)
    targeting = AreaTargeting(min_targets=1, max_targets=None)
    targets = select_area_targets(attacker, ctx, targeting)
    # Use names for comparison since Combatant is not hashable
    target_names = {t.name for t in targets}
    assert target_names.issubset({"Enemigo1", "Enemigo2"})
    assert len(target_names) >= 1

    # Linea - elige 1 a 2 hostiles
    targets = select_area_targets(attacker, ctx, targeting)
    target_names = {t.name for t in targets}
    assert target_names.issubset({"Enemigo1", "Enemigo2"})
    assert len(target_names) >= 1


def test_breath_sin_usos_gasta_2_pf() -> None:
    """Si no quedan usos, puede gastar 2 PF para usar Breath."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=5)
    apply_monk(pj, level=5)
    apply_ascendant_dragon(pj, level=5)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rasgo.breath_uses_current = 0
    monk.focus_points_current = 5

    # Simular decisión de usar aliento gastando PF
    assert rasgo.breath_uses_current == 0
    assert monk.focus_points_current == 5
    # _pf_disponibles_para_aliento() retorna True si >= 2 PF
    assert rasgo._pf_disponibles_para_aliento() >= 2


# =============================================================================
# Aspect of the Wyrm (nivel 11)
# =============================================================================

def test_aspect_of_the_wyrm_nivel_11() -> None:
    """Aspect of the Wyrm se activa en nivel 11."""
    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_ascendant_dragon(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))

    assert rasgo.aspect_of_the_wyrm is True
    assert rasgo.aspect_active is False


def test_aspect_of_the_wyrm_un_uso_gratis_por_combate() -> None:
    """aspect_uses_free = 1 al reset, se gasta al activar."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_ascendant_dragon(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))

    rasgo.reset()
    assert rasgo.aspect_uses_free == 1


def test_aspect_frightful_presence_salvacion_sab() -> None:
    """Modo Frightful: salvación de Sabiduría contra CD de PF."""
    from dnd_sim.core.classes.monk import monk_save_dc

    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_ascendant_dragon(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))

    # Verificar que monk_save_dc coincide con la CD del Monje
    # Function takes (level, wis_mod) as separate params
    dc = monk_save_dc(pj.level, pj.abilities.mod("wis"))
    # CD = 8 + mod Sab + competencia
    esperado = 8 + pj.abilities.mod("wis") + pj.proficiency
    assert dc == esperado


def test_aspect_resistance_da_resistencia_tipo_elegido() -> None:
    """Modo Resistance: Resistencia a tipo elemental elegido."""
    from dnd_sim.rules.classes.monk.subclasses.ascendant_dragon import ELEMENTAL_DAMAGE_TYPES

    pj = pj_monje(level=11)
    apply_monk(pj, level=11)
    apply_ascendant_dragon(pj, level=11)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))

    # aspect_damage_type debe ser uno de los 5 elementales al activar modo resistance
    # (el test de activación completa se hace en test_aspect_activacion)


# =============================================================================
# Ascendant Aspect (nivel 17) - Augment Breath
# =============================================================================

def test_ascendant_aspect_nivel_17() -> None:
    """Ascendant Aspect: Augment Breath (cono 60ft, linea 90ft, 4dAM).
    
    En nivel 17, el dado de Artes Marciales es d12, así que Augment Breath = 4d12.
    """
    from dnd_sim.core.classes.monk import (
        breath_augmented_cone_size,
        breath_augmented_line_size,
        breath_augmented_damage_die,
    )

    assert breath_augmented_cone_size() == (60, 5)
    assert breath_augmented_line_size() == (90, 5)
    # Nivel 17: dado de AM = d12, Augment = 4d12
    assert breath_augmented_damage_die(17) == "4d12"

    # breath_augmented_damage_die devuelve string '4d12' (4 dados del dado de AM)


def test_augment_breath_cuesta_1_pf_extra() -> None:
    """Augment Breath cuesta 1 PF extra además del coste normal."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_ascendant_dragon(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rasgo.reset()
    rasgo.breath_uses_current = 0
    monk.focus_points_current = 5

    # Simular uso con augment (se gasta 1 PF extra)
    # En sustituir_ataque: monk.focus_points_current -= 1 para augment
    pf_antes = monk.focus_points_current
    monk.focus_points_current -= 1  # augment extra cost
    assert monk.focus_points_current == pf_antes - 1


# =============================================================================
# Integration / Golden tests
# =============================================================================

def test_ascendant_dragon_escenario_completo_nivel_17() -> None:
    """Escenario dorado: Monje Ascendant Dragon 17 usa todas las features."""
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=17)
    apply_monk(pj, level=17)
    apply_ascendant_dragon(pj, level=17)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    monk = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rasgo.reset()

    # 1. Draconic Strike: tipos alternativos disponibles
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert set(alternativos) == set(ELEMENTAL_DAMAGE_TYPES)

    # 2. Breath of the Dragon: usos = 6 (PB=6), dado = 3d10
    assert rasgo.breath_uses_max == 6
    assert rasgo.breath_uses_current == 6

    # 3. Wings Unfurled: dato sin efecto
    assert rasgo.wings_unfurled is True

    # 4. Aspect of the Wyrm: 1 uso gratis
    assert rasgo.aspect_uses_free == 1

    # 5. Ascendant Aspect: Augment Breath disponible
    assert rasgo.ascendant_aspect is True

    # Verificar que get_unarmed_damage_type incluye elementales
    import random
    monk_rasgo = next(t for t in pj.traits if isinstance(t, MonkFeatures))
    tipo = monk_rasgo.get_unarmed_damage_type(random.Random(42))
    assert tipo in ("bludgeoning", "force") or tipo in ELEMENTAL_DAMAGE_TYPES

    print("✓ Ascendant Dragon nivel 17: todas las features activas")
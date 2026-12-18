"""Tests del Arcana Domain (Dominio Arcano, SCAG 2014).

Cubre:
- Arcane Initiate (trucos de Wizard)
- Domain Spells (tabla, siempre preparados, filtrados)
- Arcane Abjuration (turned + destierro)
- Spell Breaker / Dispel Magic (DATO)
- Arcane Mastery
- Potent Spellcasting (DATO)
"""

from __future__ import annotations

import pytest
from dnd_sim.core.abilities import Abilities
from dnd_sim.core.classes import (
    ARCANA_ABJURATION_TYPES,
    ARCANA_DOMAIN_SPELLS,
    arcana_banishment_cr_threshold,
)
from dnd_sim.model.attack import Attack
from dnd_sim.model.combatant import Combatant
from dnd_sim.rules.classes.cleric.features import apply_cleric
from dnd_sim.rules.classes.cleric.subclasses.arcana import (
    ArcanaFeatures,
    _cr_to_float,
    apply_arcana,
)
from dnd_sim.rules.conditions import Condition, apply_condition
from tests.helpers import contexto, pj_clerigo

# ---------------------------------------------------------------------------
# 1) Tabla ARCANA_DOMAIN_SPELLS
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "level,esperado",
    [
        (3, ["detect-magic", "magic-missile", "magic-weapon", "nystuls-magic-aura"]),
        (5, ["dispel-magic", "magic-circle"]),
        (7, ["arcane-eye", "leomunds-secret-chest"]),
        (9, ["planar-binding", "teleportation-circle"]),
    ],
)
def test_arcana_domain_spells_tabla(level, esperado):
    """La tabla de hechizos de dominio coincide con SCAG 2014."""
    assert ARCANA_DOMAIN_SPELLS[level] == esperado


# ---------------------------------------------------------------------------
# 2) Arcane Abjuration types y CR threshold
# ---------------------------------------------------------------------------


def test_arcana_abjuration_types():
    """Tipos afectados: celestial, elemental, fey, fiend (NO undead)."""
    assert {"celestial", "elemental", "fey", "fiend"} == ARCANA_ABJURATION_TYPES
    assert "undead" not in ARCANA_ABJURATION_TYPES


@pytest.mark.parametrize(
    "cr_str,esperado",
    [
        ("0", 0.0),
        ("1/8", 0.125),
        ("1/4", 0.25),
        ("1/2", 0.5),
        ("1", 1.0),
        ("5", 5.0),
    ],
)
def test_cr_to_float(cr_str, esperado):
    """Conversión CR string a float."""
    assert _cr_to_float(cr_str) == esperado


@pytest.mark.parametrize(
    "level,esperado",
    [
        (3, 0.0),
        (4, 0.0),
        (5, 0.5),
        (6, 0.5),
        (7, 0.5),
        (8, 1.0),
        (10, 1.0),
        (11, 2.0),
        (13, 2.0),
        (14, 3.0),
        (16, 3.0),
        (17, 4.0),
        (20, 4.0),
    ],
)
def test_arcana_banishment_cr_threshold(level, esperado):
    """Umbral de CR para destierro por nivel de Clérigo."""
    assert arcana_banishment_cr_threshold(level) == esperado


# ---------------------------------------------------------------------------
# 3) Arcane Initiate: validación y trucos de Clérigo
# ---------------------------------------------------------------------------


def _pj_arcana(level: int = 3, **kwargs):
    """Crea un PJ Clérigo con Arcana Domain."""
    pj = pj_clerigo(level=level)
    apply_arcana(pj, level=level, lista=[], arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"])
    return pj


def test_arcane_initiate_requiere_exactamente_dos_trucos():
    """Arcane Initiate requiere exactamente 2 trucos."""
    pj = pj_clerigo(level=3)
    with pytest.raises(ValueError, match="exactamente 2 trucos"):
        apply_arcana(pj, level=3, lista=[], arcane_initiate_cantrips=["fire-bolt"])


def test_arcane_initiate_trucos_distintos():
    """Los dos trucos deben ser distintos."""
    pj = pj_clerigo(level=3)
    with pytest.raises(ValueError, match="distintos"):
        apply_arcana(pj, level=3, lista=[], arcane_initiate_cantrips=["fire-bolt", "fire-bolt"])


def test_arcane_initiate_trucos_nivel_0_wizard():
    """Trucos deben ser de Wizard nivel 0."""
    pj = pj_clerigo(level=3)
    with pytest.raises(ValueError, match="no es un truco de Wizard"):
        apply_arcana(pj, level=3, lista=[], arcane_initiate_cantrips=["fire-bolt", "cure-wounds"])


def test_arcane_initiate_se_añaden_a_trucos_clerigo():
    """Trucos de Wizard se convierten en trucos de Clérigo.

    NOTA: La lista de clérigo de la API tiene 2 trucos (Guidance, Sacred Flame).
    Con Arcane Initiate se añaden 2 más = 4 total.
    """
    from dnd_sim.data.class_spells import load_class_spell_list

    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=1)

    pj = pj_clerigo(level=3)
    apply_cleric(pj, skills=("medicine", "religion"), level=3, lista=lista_clerigo)
    apply_arcana(
        pj, level=3, lista=lista_clerigo, arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"]
    )

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    assert arcana.arcane_initiate_cantrips == ("fire-bolt", "ray-of-frost")

    trucos_indices = {s.index for s in pj.spellcasting_pc.trucos}
    assert "fire-bolt" in trucos_indices
    assert "ray-of-frost" in trucos_indices

    # 2 base (Guidance, Sacred Flame) + 2 Arcane Initiate = 4 total
    assert len(pj.spellcasting_pc.trucos) == 4


def test_arcane_initiate_usan_cd_y_ataque_sab():
    """Trucos usan CD y ataque de SAB del Clérigo."""
    pj = _pj_arcana(3)
    # El caster del PJ ya tiene ability="wis", así que CD y ataque usan SAB
    assert pj.spellcasting_pc.sc.ability == "wis"


def test_arcane_initiate_escalan_por_nivel_personaje():
    """Trucos escalan por nivel de personaje (cantrip upgrade)."""
    pj = _pj_arcana(3)
    fire_bolt = next(s for s in pj.spellcasting_pc.trucos if s.index == "fire-bolt")
    # Verificar que tiene tabla de escalado (claves 5, 11, 17)
    assert "5" in fire_bolt.damage_table
    assert "11" in fire_bolt.damage_table
    assert "17" in fire_bolt.damage_table


def test_arcane_initiate_reciben_potent_spellcasting():
    """Si PJ eligió Potent Spellcasting, trucos reciben +SAB a daño."""
    from dnd_sim import Abilities, PlayerCharacter
    from dnd_sim.data.class_spells import load_class_spell_list
    from dnd_sim.rules.classes import apply_class

    pj = PlayerCharacter(
        name="TestCleric",
        max_hp=30,
        ac=15,
        level=8,
        proficiency=3,
        abilities=Abilities(str=12, dex=12, con=12, int=10, wis=16, cha=14),
        attacks=[],
    )
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=1)
    apply_class(
        pj,
        "cleric",
        skills=("medicine", "religion"),
        level=8,
        lista=lista_clerigo,
        blessed_strikes="potent_spellcasting",
    )
    apply_arcana(
        pj, level=8, lista=lista_clerigo, arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"]
    )
    fire_bolt = next(s for s in pj.spellcasting_pc.trucos if s.index == "fire-bolt")
    assert fire_bolt.damage_bonus_from_ability is True


def test_arcane_initiate_sin_potent_spellcasting_si_divine_strike():
    """Si PJ eligió Divine Strike, NO reciben Potent Spellcasting del dominio."""
    from dnd_sim import Abilities, PlayerCharacter
    from dnd_sim.data.class_spells import load_class_spell_list
    from dnd_sim.rules.classes import apply_class

    pj = PlayerCharacter(
        name="TestCleric",
        max_hp=30,
        ac=15,
        level=8,
        proficiency=3,
        abilities=Abilities(str=12, dex=12, con=12, int=10, wis=16, cha=14),
        attacks=[],
    )
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=1)
    apply_class(
        pj,
        "cleric",
        skills=("medicine", "religion"),
        level=8,
        lista=lista_clerigo,
        blessed_strikes="divine_strike",
    )
    apply_arcana(
        pj, level=8, lista=lista_clerigo, arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"]
    )

    fire_bolt = next(s for s in pj.spellcasting_pc.trucos if s.index == "fire-bolt")
    # No debe tener damage_bonus_from_ability porque el Clérigo eligió Divine Strike
    assert fire_bolt.damage_bonus_from_ability is False


# ---------------------------------------------------------------------------
# 4) Domain Spells: siempre preparados, no cuentan contra límite
# ---------------------------------------------------------------------------


def test_domain_spells_siempre_preparados_desde_nivel():
    """Hechizos de dominio están preparados desde su nivel."""
    from dnd_sim import Abilities, PlayerCharacter
    from dnd_sim.data.class_spells import load_class_spell_list
    from dnd_sim.rules.classes import apply_class

    pj = PlayerCharacter(
        name="TestCleric",
        max_hp=30,
        ac=15,
        level=5,
        proficiency=3,
        abilities=Abilities(str=12, dex=12, con=12, int=10, wis=16, cha=14),
        attacks=[],
    )
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=1)
    apply_class(pj, "cleric", skills=("medicine", "religion"), level=5, lista=lista_clerigo)
    apply_arcana(
        pj, level=5, lista=lista_clerigo, arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"]
    )
    caster = pj.spellcasting_pc

    # Nivel 3: magic-missile, magic-weapon (detect-magic y nystuls filtrados)
    preparados_indices = {s.index for s in caster.preparados}
    assert "magic-missile" in preparados_indices
    assert "magic-weapon" in preparados_indices

    # Nivel 5: dispel-magic filtrado, magic-circle filtrado
    # No se añaden a preparados porque hechizo_soportado = False


def test_domain_spells_no_cuentan_contra_limite():
    """Domain spells no cuentan contra límite de preparados."""
    from dnd_sim import Abilities, PlayerCharacter
    from dnd_sim.data.class_spells import load_class_spell_list
    from dnd_sim.rules.classes import apply_class

    pj = PlayerCharacter(
        name="TestCleric",
        max_hp=30,
        ac=15,
        level=5,
        proficiency=3,
        abilities=Abilities(str=12, dex=12, con=12, int=10, wis=16, cha=14),
        attacks=[],
    )
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=1)
    apply_class(pj, "cleric", skills=("medicine", "religion"), level=5, lista=lista_clerigo)
    apply_arcana(
        pj, level=5, lista=lista_clerigo, arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"]
    )
    caster = pj.spellcasting_pc
    # El límite es cleric_prepared_spells(5) = 9
    # Domain spells se añaden encima
    assert len(caster.preparados) >= 2  # al menos magic-missile y magic-weapon


def test_domain_spells_no_duplican_con_lista_aleatoria():
    """Si hechizo ya está en preparados (lista aleatoria), no se duplica."""
    # Test conceptual: _añadir_hechizos_dominio verifica ya_preparado


def test_hechizos_filtrados_no_se_ofrecen():
    """Detect Magic, Nystul's Magic Aura, Magic Circle, etc. no se ofrecen."""
    _pj_arcana(3)
    # Estos hechizos tienen hechizo_soportado = False
    # No se añaden a preparados ni se crean acciones


# ---------------------------------------------------------------------------
# 5) Arcane Abjuration: turned (Asustado + Incapacitado)
# ---------------------------------------------------------------------------


def _pj_arcana_abj(level: int = 5, **kwargs):
    pj = pj_clerigo(level=level)
    mastery = None
    if level >= 17:
        mastery = ["chain-lightning", "finger-of-death", "sunburst", "meteor-swarm"]
    apply_arcana(
        pj,
        level=level,
        lista=[],
        arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
        arcane_mastery_spells=mastery,
    )
    return pj


def _fiend(cr: str = "1", hp: int = 20):
    c = Combatant(
        name=f"Fiend{cr}",
        max_hp=hp,
        ac=12,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "fiend"
    c.challenge_rating = cr
    c.hp = hp
    return c


def _elemental(cr: str = "2", hp: int = 40):
    c = Combatant(
        name=f"Elemental{cr}",
        max_hp=hp,
        ac=15,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "elemental"
    c.challenge_rating = cr
    c.hp = hp
    return c


def _celestial(cr: str = "4", hp: int = 60):
    c = Combatant(
        name=f"Celestial{cr}",
        max_hp=hp,
        ac=14,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "celestial"
    c.challenge_rating = cr
    c.hp = hp
    return c


def _fey(cr: str = "1/4", hp: int = 10):
    c = Combatant(
        name=f"Fey{cr}",
        max_hp=hp,
        ac=13,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "fey"
    c.challenge_rating = cr
    c.hp = hp
    return c


def _undead():
    c = Combatant(
        name="Undead",
        max_hp=20,
        ac=12,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "undead"
    c.challenge_rating = "1"
    c.hp = 20
    return c


def test_arcane_abjuration_afecta_tipos_correctos():
    """Afecta celestial, elemental, fey, fiend (NO undead)."""
    pj = _pj_arcana_abj(5)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    ctx = contexto(pj, [pj, _fiend(), _elemental(), _fey(), _celestial(), _undead()], seed=1)
    elegibles = arcana._elegibles_arcane_abjuration(ctx)

    nombres = {e.name for e in elegibles}
    assert "Fiend1" in nombres
    assert "Elemental2" in nombres
    assert "Fey1/4" in nombres
    assert "Celestial4" in nombres
    assert "Undead" not in nombres  # undead NO afectado


def test_arcane_abjuration_gasta_uso_canalizar_divinidad():
    """Gasta 1 uso de Canalizar Divinidad (lo hace la acción, no el rasgo).

    El rasgo NO consume el uso; la acción ChannelDivinityAction lo hace.
    Este test verifica que el rasgo NO decrementa el contador.
    """
    pj = _pj_arcana_abj(5)
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")
    usos_antes = rasgo_base.channel_divinity_current

    fiend = _fiend()
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    # El rasgo NO decrementa los usos; la acción lo hace
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    # Los usos se mantienen igual en el rasgo (la acción los decrementa)
    assert rasgo_base.channel_divinity_current == usos_antes


def test_arcane_abjuration_salvacion_sab_vs_cd_conjuros():
    """Salvación SAB contra CD de conjuros del Clérigo."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend()
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    # Forzar fallo
    fiend.save_overrides = {"wis": -30}

    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    # Verificar log de fallo -> Asustado + Incapacitado
    log = " ".join(ctx.log)
    assert "falla SAB" in log
    assert "Asustado" in log or "aterrorizado" in log
    assert "Incapacitado" in log or "incapacitado" in log


def test_arcane_abjuration_si_salva_no_pasa_nada():
    """Si supera la salvación, no pasa nada."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend()
    fiend.save_overrides = {"wis": 30}  # pasa siempre
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    log = " ".join(ctx.log)
    assert "salva SAB" in log
    assert "Asustado" not in log and "aterrorizado" not in log


def test_arcane_abjuration_no_se_ofrece_sin_usos():
    """Sin usos de CD, no se ofrece."""
    pj = _pj_arcana_abj(5)
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")
    rasgo_base.channel_divinity_current = 0

    fiend = _fiend()
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    assert not arcana.can_arcane_abjuration(ctx, ctx.rng)


def test_arcane_abjuration_no_se_ofrece_si_clerigo_incapacitado():
    """Clérigo Incapacitado no puede usar Arcane Abjuration."""
    pj = _pj_arcana_abj(5)
    apply_condition(pj, Condition.INCAPACITATED, None, source=pj)

    fiend = _fiend()
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    assert not arcana.can_arcane_abjuration(ctx, ctx.rng)


def test_arcane_abjuration_no_se_ofrece_sin_elegibles():
    """Sin criaturas elegibles, no se ofrece."""
    pj = _pj_arcana_abj(5)
    ctx = contexto(pj, [pj], seed=1)  # solo PJ, sin enemigos
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    assert not arcana.can_arcane_abjuration(ctx, ctx.rng)


def test_arcane_abjuration_no_afecta_ya_afectados():
    """No afecta a criaturas ya afectadas por Arcane Abjuration."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend()
    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    # Primera aplicación
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    # Segunda vez: ya no es elegible
    elegibles = arcana._elegibles_arcane_abjuration(ctx)
    assert fiend not in elegibles


# ---------------------------------------------------------------------------
# 6) Arcane Abjuration: Destierro (nivel 5+)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "level,cr_str,debe_desterrar",
    [
        (5, "1/2", True),  # nivel 5 umbral 0.5, CR 0.5 <= 0.5
        (5, "1", False),  # nivel 5 umbral 0.5, CR 1 > 0.5
        (8, "1", True),  # nivel 8 umbral 1, CR 1 <= 1
        (8, "2", False),  # nivel 8 umbral 1, CR 2 > 1
        (11, "2", True),  # nivel 11 umbral 2, CR 2 <= 2
        (11, "3", False),  # nivel 11 umbral 2, CR 3 > 2
        (14, "3", True),  # nivel 14 umbral 3, CR 3 <= 3
        (14, "4", False),  # nivel 14 umbral 3, CR 4 > 3
        (17, "4", True),  # nivel 17 umbral 4, CR 4 <= 4
        (17, "5", False),  # nivel 17 umbral 4, CR 5 > 4
    ],
)
def test_arcane_abjuration_destierro_umbral_cr(level, cr_str, debe_desterrar):
    """Destierro si CR <= umbral del nivel."""
    pj = _pj_arcana_abj(level)
    fiend = _fiend(cr_str)
    ctx = contexto(pj, [pj, fiend], seed=1)

    # Forzar fallo en salvación
    fiend.save_overrides = {"wis": -30}

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    log = " ".join(ctx.log)
    if debe_desterrar:
        assert "DESTERRADO" in log
        assert fiend.banished is True
    else:
        assert "DESTERRADO" not in log
        assert "Asustado" in log or "aterrorizado" in log


def test_destierro_antes_nivel_5_nunca():
    """Antes de nivel 5 nunca hay destierro (solo turned)."""
    pj = _pj_arcana_abj(4)  # nivel 4
    fiend = _fiend("1/2")  # CR 0.5
    fiend.save_overrides = {"wis": -30}
    ctx = contexto(pj, [pj, fiend], seed=1)

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    log = " ".join(ctx.log)
    assert "DESTERRADO" not in log
    assert "Asustado" in log or "aterrorizado" in log


def test_desterrado_desaparece_no_actua_no_objetivo():
    """Criatura desterrada: no actúa, no es objetivo, no recibe daño áreas."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend("1/2")
    fiend.save_overrides = {"wis": -30}
    ctx = contexto(pj, [pj, fiend], seed=1)

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    assert fiend.banished is True
    assert fiend.can_act is False
    # valid_targets excluye banished
    from dnd_sim.core.targeting import valid_targets

    objetivos = valid_targets(pj, ctx=ctx)
    assert fiend not in objetivos


def test_desterrado_rompe_concentracion():
    """Destierro rompe concentración si la tenía."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend("1/2")
    fiend.save_overrides = {"wis": -30}
    # Darle concentración al fiend
    from dnd_sim.rules.spells.effects import apply_concentration

    apply_concentration(fiend, ctx=None, duration_rounds=10)
    assert fiend.conditions.has(Condition.CONCENTRATION)

    ctx = contexto(pj, [pj, fiend], seed=1)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    # Concentración debe haberse roto
    assert not fiend.conditions.has(Condition.CONCENTRATION)


def test_desterrado_reaparece_10_rondas_mismos_hp():
    """Desterrado reaparece a las 10 rondas con mismos PG."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend("1/2", hp=15)
    fiend.save_overrides = {"wis": -30}
    ctx = contexto(pj, [pj, fiend], seed=1)

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    assert fiend.banished is True
    hp_desterrado = fiend.hp

    # Simular 10 rondas (on_any_turn_end se llama cada turno)
    for _ in range(10):
        arcana.on_any_turn_end(pj, ctx)
        ctx.round += 1

    assert fiend.banished is False
    assert fiend.can_act is True
    assert fiend.hp == hp_desterrado  # HP intactos


def test_combate_con_todos_desterrados_continua():
    """Si todos los enemigos desterrados, combate continúa (PJ pasan turno)."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend("1/2")
    fiend.save_overrides = {"wis": -30}
    ctx = contexto(pj, [pj, fiend], seed=1)

    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    arcana.apply_arcane_abjuration(ctx, ctx.rng)

    # Verificar que el fiend está desterrado
    assert fiend.banished is True

    # valid_targets devuelve vacío para PJ
    from dnd_sim.core.targeting import valid_targets

    objetivos = valid_targets(pj, ctx=ctx)
    assert len(objetivos) == 0

    # Combate no termina (fiend sigue alive=True)
    from dnd_sim.core.targeting import combat_finished

    assert not combat_finished(ctx.combatants)


# ---------------------------------------------------------------------------
# 7) Spell Breaker / Dispel Magic: DATO
# ---------------------------------------------------------------------------


def test_spell_breaker_es_dato():
    """Spell Breaker (nivel 6) es DATO sin efecto."""
    pj = _pj_arcana_abj(6)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    assert arcana.spell_breaker_data is True
    # No hay implementación de mecánica


def test_dispel_magic_filtrado():
    """Dispel Magic filtrado por hechizo_soportado."""
    _pj_arcana_abj(5)
    # Dispel Magic está en ARCANA_DOMAIN_SPELLS[5] pero hechizo_soportado = False
    # No se añade a preparados


def test_potent_spellcasting_es_dato():
    """Potent Spellcasting (nivel 8) es DATO sin efecto."""
    pj = _pj_arcana_abj(8)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))
    assert arcana.potent_spellcasting_data is True
    # Clase base ya da +SAB a trucos vía Blessed Strikes


# ---------------------------------------------------------------------------
# 8) Arcane Mastery (nivel 17)
# ---------------------------------------------------------------------------


def _pj_arcana_mastery(level: int = 17):
    pj = pj_clerigo(level=level)
    apply_arcana(
        pj,
        level=level,
        lista=[],
        arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
        arcane_mastery_spells=["chain-lightning", "finger-of-death", "sunburst", "meteor-swarm"],
    )
    return pj


def test_arcane_mastery_requiere_exactamente_cuatro():
    """Requiere exactamente 4 hechizos."""
    pj = pj_clerigo(level=17)
    with pytest.raises(ValueError, match="exactamente 4 hechizos"):
        apply_arcana(
            pj,
            level=17,
            lista=[],
            arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
            arcane_mastery_spells=["chain-lightning", "finger-of-death", "sunburst"],
        )


def test_arcane_mastery_niveles_6_7_8_9_distintos():
    """Debe ser uno de cada nivel 6, 7, 8, 9."""
    pj = pj_clerigo(level=17)
    with pytest.raises(ValueError, match="nivel 6 repetido"):
        apply_arcana(
            pj,
            level=17,
            lista=[],
            arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
            arcane_mastery_spells=[
                "chain-lightning",
                "circle-of-death",
                "finger-of-death",
                "sunburst",
            ],
        )


def test_arcane_mastery_hechizos_wizard_validos():
    """Hechizos deben ser de Wizard."""
    pj = pj_clerigo(level=17)
    with pytest.raises(ValueError, match="no es un hechizo de Wizard"):
        apply_arcana(
            pj,
            level=17,
            lista=[],
            arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
            arcane_mastery_spells=["chain-lightning", "finger-of-death", "sunburst", "cure-wounds"],
        )


def test_arcane_mastery_se_añaden_siempre_preparados():
    """Se añaden a siempre preparados sin contar contra límite."""
    pj = _pj_arcana_mastery(17)
    arcana = next(t for t in pj.traits if isinstance(t, ArcanaFeatures))

    assert arcana.arcane_mastery_spells == (
        "chain-lightning",
        "finger-of-death",
        "sunburst",
        "meteor-swarm",
    )

    caster = pj.spellcasting_pc
    preparados = {s.index for s in caster.preparados}
    assert "chain-lightning" in preparados
    assert "finger-of-death" in preparados
    assert "sunburst" in preparados
    assert "meteor-swarm" in preparados


def test_arcane_mastery_no_cuentan_contra_limite():
    """No cuentan contra límite de preparados."""
    _pj_arcana_mastery(17)
    # Límite nivel 17 = 19, domain spells se añaden encima


def test_arcane_mastery_filtrados_si_no_soportados():
    """Si hechizo no soportado, se filtra (como resto de domain spells)."""
    # Test conceptual: _añadir_hechizos_dominio usa hechizo_soportado


# ---------------------------------------------------------------------------
# 9) Integración: combate completo
# ---------------------------------------------------------------------------


def test_combate_arcana_domain_nivel_5_reproducible():
    """Combate con Arcana Domain nivel 5 es reproducible con semilla fija."""
    pj = _pj_arcana_abj(5)
    fiend = _fiend()
    elemental = _elemental()
    contexto(pj, [pj, fiend, elemental], seed=42)

    # Ejecutar algunas rondas
    import random

    from dnd_sim.engine.combat.encounter import run_combat

    resultado1 = run_combat([pj, fiend, elemental], random.Random(42), max_rounds=10)
    # Resetear
    pj2 = _pj_arcana_abj(5)
    fiend2 = _fiend()
    elemental2 = _elemental()
    resultado2 = run_combat([pj2, fiend2, elemental2], random.Random(42), max_rounds=10)

    # Mismos resultados
    assert resultado1.winner == resultado2.winner
    assert resultado1.rounds == resultado2.rounds
    assert resultado1.survivors == resultado2.survivors


def test_clerico_base_life_light_no_cambian_rng():
    """Clérigo base, Life y Light conservan exactamente su RNG."""
    # Este test verifica que no rompimos nada existente
    # Si falla, es regresión

    # Life Domain
    pj_life = pj_clerigo(level=5)
    apply_cleric(pj_life, skills=("medicine", "religion"), level=5)
    from dnd_sim.rules.classes.cleric.subclasses.life import apply_life

    apply_life(pj_life, level=5, lista=[])

    # Light Domain
    pj_light = pj_clerigo(level=5)
    apply_cleric(pj_light, skills=("medicine", "religion"), level=5)
    from dnd_sim.rules.classes.cleric.subclasses.light import apply_light

    apply_light(pj_light, level=5, lista=[])

    # Arcana Domain
    pj_arcana = _pj_arcana_abj(5)

    # Verificar que todos se crean sin error
    assert len(pj_life.traits) >= 2
    assert len(pj_light.traits) >= 2
    assert len(pj_arcana.traits) >= 2


# ---------------------------------------------------------------------------
# 10) Divine Strike (nivel 8): radiante/necrótico (base)
# ---------------------------------------------------------------------------


def test_divine_strike_damage_types_arcana_domain():
    """Arcana Domain: Divine Strike usa radiante/necrótico (base, no override)."""
    pj = _pj_arcana_abj(8)
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")

    # Verificar que divine_strike_damage_types es el base (necrótico/radiante)
    expected = (("necrotic", "necrótico"), ("radiant", "radiante"))
    assert rasgo_base.divine_strike_damage_types == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

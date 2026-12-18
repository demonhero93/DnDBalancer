"""Tests de Circle of the Wildfire (TCE, adaptado PHB 2024 levels 3, 6, 10, 14)."""

from __future__ import annotations

import random

import pytest
from dnd_sim import Abilities, Attack, PlayerCharacter
from dnd_sim.model.actions import ActionType, CombatContext
from dnd_sim.model.combatant import Combatant
from dnd_sim.rules.classes.druid import DRUID_CLASS, apply_druid
from dnd_sim.rules.classes.druid.features import DruidFeatures
from dnd_sim.rules.classes.druid.subclasses import WildfireFeatures, apply_wildfire
from dnd_sim.rules.classes.druid.subclasses.actions import SummonWildfireSpiritAction


def _make_base(level: int) -> PlayerCharacter:
    """PJ con Druida base (sin subclase)."""
    pj = PlayerCharacter(
        name="Test Wildfire",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=10, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Bastón", "1d6", "wis", "melee")],
    )
    apply_druid(pj, skills=("medicine", "nature"), level=level)
    return pj


def _make_druid(level: int) -> PlayerCharacter:
    """PJ con Druida + Circle of the Wildfire (lista vacía: sin red)."""
    pj = _make_base(level)
    apply_wildfire(pj, level=level, lista=[])
    return pj


def _wf(pj) -> WildfireFeatures:
    return next(t for t in pj.traits if isinstance(t, WildfireFeatures))


def _base(pj) -> DruidFeatures:
    return next(t for t in pj.traits if type(t) is DruidFeatures)


def _ctx(pj, combatants=None, rng=None) -> CombatContext:
    return CombatContext(
        rng=rng or random.Random(42),
        actor=pj,
        combatants=[pj] if combatants is None else combatants,
        log=[],
    )


def _enemigo(hp: int = 0) -> Combatant:
    e = Combatant(
        name="Bandido",
        max_hp=10,
        ac=12,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
        combatant_type="NPC",  # enemigos: solo existen PLAYER y NPC
    )
    e.hp = hp
    if hp <= 0:
        e.dead = True
    return e


def _aliado_herido(hp: int = 5) -> Combatant:
    a = Combatant(
        name="Herido",
        max_hp=30,
        ac=12,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
        combatant_type="PLAYER",
    )
    a.hp = hp
    return a


# =============================================================================
# APPLY / REGISTRO / CIRCLE SPELLS
# =============================================================================


class TestApplyWildfire:
    def test_requiere_nivel_3(self):
        pj = _make_base(2)
        with pytest.raises(ValueError, match="apply_wildfire requiere nivel >= 3"):
            apply_wildfire(pj, lista=[])

    def test_requiere_druid_base(self):
        from dnd_sim import PlayerCharacter as PC

        pj = PC(
            name="NoDruid",
            max_hp=10,
            ac=10,
            level=5,
            abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
        )
        with pytest.raises(ValueError, match="requiere DruidFeatures base"):
            apply_wildfire(pj, lista=[])

    def test_registro_subclase(self):
        sd = DRUID_CLASS.subclasses["wildfire"]
        assert sd.name == "Circle of the Wildfire"
        assert sd.min_level == 3
        assert sd.apply is apply_wildfire

    def test_circle_spells_preparados_multi_lista(self):
        """Circle Spells entran en preparados (patrón land/light)."""
        from dnd_sim.rules.spells import Spell

        pj = _make_base(5)
        mock = [
            Spell(
                name="Burning Hands",
                index="burning-hands",
                level=1,
                school="evocation",
                kind="save",
                action_type=ActionType.ACTION,
            ),
            Spell(
                name="Cure Wounds",
                index="cure-wounds",
                level=1,
                school="evocation",
                kind="heal",
                action_type=ActionType.ACTION,
            ),
            Spell(
                name="Fire Bolt",
                index="fire-bolt",
                level=0,
                school="evocation",
                kind="attack",
                action_type=ActionType.ACTION,
            ),
        ]
        apply_wildfire(pj, level=5, lista=mock)

        prepared = {s.index for s in pj.spellcasting_pc.preparados}
        assert "burning-hands" in prepared
        assert "cure-wounds" in prepared
        # No está en la tabla de Circle Spells
        assert "fire-bolt" not in prepared

    def test_gates_por_nivel(self):
        assert _wf(_make_druid(5)).enhanced_bond is False
        assert _wf(_make_druid(6)).enhanced_bond is True
        assert _wf(_make_druid(9)).cauterizing_max == 0
        assert _wf(_make_druid(10)).cauterizing_max == 4  # PB nivel 10
        assert _wf(_make_druid(14)).blazing_revival_used is False


# =============================================================================
# SUMMON WILDFIRE SPIRIT
# =============================================================================


class TestSummonSpirit:
    def test_summon_gasta_wild_shape(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        base = _base(pj)
        antes = base.wild_shape_uses_current
        assert antes > 0

        assert wf.can_summon_spirit()
        assert wf.summon_spirit(ctx=_ctx(pj))
        assert base.wild_shape_uses_current == antes - 1

        sp = wf.wildfire_spirit
        assert sp is not None
        assert sp.max_hp == 20  # 5 + 5 × 3
        assert sp.hp == 20
        assert sp.ac == 13
        assert sp.creature_type == "elemental"
        assert sp.size == "small"
        assert wf.spirit_rounds_remaining == 600

    def test_summon_sin_usos(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        _base(pj).wild_shape_uses_current = 0
        assert not wf.can_summon_spirit()
        assert not wf.summon_spirit()

    def test_reinvocacion_reemplaza(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        primero = wf.wildfire_spirit
        _base(pj).wild_shape_uses_current += 1
        wf.summon_spirit()
        assert wf.wildfire_spirit is not primero
        assert wf.wildfire_spirit.alive

    def test_action_summon_usable(self):
        pj = _make_druid(3)
        accion = next(a for a in pj.actions if isinstance(a, SummonWildfireSpiritAction))
        ctx = _ctx(pj)
        assert accion.is_usable(pj, ctx)
        _base(pj).wild_shape_uses_current = 0
        assert not accion.is_usable(pj, ctx)

    def test_on_turn_end_dodge_y_duracion(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        wf.on_turn_end(pj, _ctx(pj))
        assert wf.wildfire_spirit.state.dodging is True
        assert wf.spirit_rounds_remaining == 599

    def test_on_turn_end_disipa_a_la_hora(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        wf.spirit_rounds_remaining = 1
        wf.on_turn_end(pj, _ctx(pj))
        assert wf.spirit_rounds_remaining == 0
        assert not wf.wildfire_spirit.alive

    def test_on_turn_end_ignora_a_otro_actor(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        wf.on_turn_end(object(), _ctx(pj))
        assert wf.spirit_rounds_remaining == 600


# =============================================================================
# MUERTE DEL DRUIDA / DEL ESPÍRITU
# =============================================================================


class TestMuerteYEspiritu:
    def test_muerte_druida_elimina_espiritu(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        ctx = _ctx(pj, [pj])
        wf.on_creature_death(pj, ctx=ctx, rng=ctx.rng)
        assert not wf.wildfire_spirit.alive

    def test_muerte_espiritu_limpia_referencia(self):
        pj = _make_druid(3)
        wf = _wf(pj)
        wf.summon_spirit()
        sp = wf.wildfire_spirit
        ctx = _ctx(pj, [pj, sp])
        wf.on_creature_death(sp, ctx=ctx, rng=ctx.rng)
        assert wf.wildfire_spirit is None


# =============================================================================
# CAUTERIZING FLAMES (nivel 10)
# =============================================================================


class TestCauterizingFlames:
    def test_usos_igual_pb(self):
        pj = _make_druid(10)
        wf = _wf(pj)
        assert wf.cauterizing_max == 4  # PB nivel 10
        assert wf.cauterizing_uses == 4

    def test_cura_aliado_herido(self):
        pj = _make_druid(10)
        wf = _wf(pj)
        aliado = _aliado_herido(hp=5)
        enemigo = _enemigo(hp=0)
        ctx = _ctx(pj, [pj, aliado, enemigo])
        hp_antes = aliado.hp

        wf.on_creature_death(enemigo, ctx=ctx, rng=ctx.rng)

        assert aliado.hp > hp_antes
        assert wf.cauterizing_uses == 3
        assert len(wf.cauterizing_flames) == 1

    def test_dana_enemigo_sin_aliados_heridos(self):
        pj = _make_druid(10)
        pj.hp = pj.max_hp  # druida sano: no hay aliados heridos
        wf = _wf(pj)
        enemigo_muerto = _enemigo(hp=0)
        enemigo_vivo = _enemigo(hp=10)
        ctx = _ctx(pj, [pj, enemigo_muerto, enemigo_vivo])
        hp_antes = enemigo_vivo.hp

        wf.on_creature_death(enemigo_muerto, ctx=ctx, rng=ctx.rng)

        assert enemigo_vivo.hp < hp_antes
        assert wf.cauterizing_uses == 3

    def test_sin_usos_no_hace_nada(self):
        pj = _make_druid(10)
        wf = _wf(pj)
        wf.cauterizing_uses = 0
        enemigo = _enemigo(hp=0)
        ctx = _ctx(pj, [pj, enemigo])
        aliado = _aliado_herido(hp=5)
        ctx.combatants.append(aliado)
        hp_antes = aliado.hp

        wf.on_creature_death(enemigo, ctx=ctx, rng=ctx.rng)

        assert aliado.hp == hp_antes
        assert len(wf.cauterizing_flames) == 0

    def test_no_nivel_10(self):
        pj = _make_druid(9)
        wf = _wf(pj)
        enemigo = _enemigo(hp=0)
        ctx = _ctx(pj, [pj, enemigo])
        wf.on_creature_death(enemigo, ctx=ctx, rng=ctx.rng)
        assert wf.cauterizing_uses == 0
        assert len(wf.cauterizing_flames) == 0


# =============================================================================
# BLAZING REVIVAL (nivel 14)
# =============================================================================


class TestBlazingRevival:
    def test_revive_mitad_pv(self):
        pj = _make_druid(14)
        wf = _wf(pj)
        wf.summon_spirit(ctx=_ctx(pj))
        ctx = _ctx(pj)

        res = wf.on_reduced_to_zero_hp(pj, 45, "fire", None, False, ctx, ctx.rng)

        assert res == 45 // 2  # mitad de max_hp
        assert wf.blazing_revival_used is True
        assert not wf.wildfire_spirit.alive

    def test_solo_una_vez(self):
        pj = _make_druid(14)
        wf = _wf(pj)
        wf.summon_spirit()
        ctx = _ctx(pj)
        assert wf.on_reduced_to_zero_hp(pj, 45, "fire", None, False, ctx, ctx.rng)
        assert wf.on_reduced_to_zero_hp(pj, 45, "fire", None, False, ctx, ctx.rng) is None

    def test_sin_espiritu_no_activa(self):
        pj = _make_druid(14)
        wf = _wf(pj)
        ctx = _ctx(pj)
        assert wf.on_reduced_to_zero_hp(pj, 45, "fire", None, False, ctx, ctx.rng) is None
        assert wf.blazing_revival_used is False

    def test_no_nivel_14(self):
        pj = _make_druid(13)
        wf = _wf(pj)
        wf.summon_spirit()
        ctx = _ctx(pj)
        assert wf.on_reduced_to_zero_hp(pj, 45, "fire", None, False, ctx, ctx.rng) is None
        assert wf.blazing_revival_used is False


# =============================================================================
# ENHANCED BOND (nivel 6)
# =============================================================================


class TestEnhancedBond:
    def test_flag_por_nivel(self):
        assert _wf(_make_druid(6)).enhanced_bond is True
        assert _wf(_make_druid(5)).enhanced_bond is False

    def _fuego(self):
        from dnd_sim.rules.spells import Spell

        return Spell(
            name="Scorching Ray",
            index="scorching-ray",
            level=2,
            school="evocation",
            kind="attack",
            damage="3d6",
            damage_type="fire",
            action_type=ActionType.ACTION,
        )

    def _cura(self):
        from dnd_sim.rules.spells import Spell

        return Spell(
            name="Cure Wounds",
            index="cure-wounds",
            level=1,
            school="evocation",
            kind="heal",
            heal="1d8",
            action_type=ActionType.ACTION,
        )

    def _frio(self):
        from dnd_sim.rules.spells import Spell

        return Spell(
            name="Ice Knife",
            index="ice-knife",
            level=1,
            school="evocation",
            kind="attack",
            damage="1d10",
            damage_type="cold",
            action_type=ActionType.ACTION,
        )

    def test_bonus_daño_fuego_con_espiritu(self):
        pj = _make_druid(6)
        wf = _wf(pj)
        wf.summon_spirit()
        rng = random.Random(42)
        for _ in range(20):
            b = wf.enhanced_bond_bonus(self._fuego(), rng)
            assert 1 <= b <= 8

    def test_bonus_curación_con_espiritu(self):
        pj = _make_druid(6)
        wf = _wf(pj)
        wf.summon_spirit()
        b = wf.enhanced_bond_bonus(self._cura(), random.Random(42))
        assert 1 <= b <= 8

    def test_sin_espiritu_cero(self):
        pj = _make_druid(6)
        wf = _wf(pj)
        assert wf.enhanced_bond_bonus(self._fuego(), random.Random(42)) == 0

    def test_hechizo_no_cubierto_cero(self):
        pj = _make_druid(6)
        wf = _wf(pj)
        wf.summon_spirit()
        assert wf.enhanced_bond_bonus(self._frio(), random.Random(42)) == 0


# =============================================================================
# LONG REST
# =============================================================================


class TestLongRestWildfire:
    def test_recarga_todo(self):
        pj = _make_druid(14)
        wf = _wf(pj)
        wf.cauterizing_uses = 0
        wf.blazing_revival_used = True

        wf.on_long_rest(pj, _ctx(pj), None)

        assert wf.cauterizing_uses == wf.cauterizing_max == 5  # PB nivel 14
        assert wf.blazing_revival_used is False

    def test_ignora_a_otro_actor(self):
        pj = _make_druid(14)
        wf = _wf(pj)
        wf.cauterizing_uses = 0

        wf.on_long_rest(object(), _ctx(pj), None)

        assert wf.cauterizing_uses == 0


def test_circle_spells_camino_multi_lista_real(monkeypatch):
    """Circle Spells sin lista=: carga druid + wizard + sorcerer + cleric (producción real)."""
    from dnd_sim.rules.spells import Spell

    def fake_load(clase, nivel_lanzador=None):
        # Devuelve solo hechizos de la tabla de Circle of the Wildfire (nivel 5)
        if clase == "druid":
            return [
                Spell(
                    name="Burning Hands",
                    index="burning-hands",
                    level=1,
                    school="evocation",
                    kind="save",
                    action_type=ActionType.ACTION,
                ),
                Spell(
                    name="Cure Wounds",
                    index="cure-wounds",
                    level=1,
                    school="evocation",
                    kind="heal",
                    action_type=ActionType.ACTION,
                ),
                Spell(
                    name="Flaming Sphere",
                    index="flaming-sphere",
                    level=2,
                    school="conjuration",
                    kind="attack",
                    action_type=ActionType.ACTION,
                ),
                Spell(
                    name="Scorching Ray",
                    index="scorching-ray",
                    level=2,
                    school="evocation",
                    kind="attack",
                    action_type=ActionType.ACTION,
                ),
                Spell(
                    name="Plant Growth",
                    index="plant-growth",
                    level=3,
                    school="transmutation",
                    kind="attack",
                    action_type=ActionType.ACTION,
                ),
                Spell(
                    name="Revivify",
                    index="revivify",
                    level=3,
                    school="evocation",
                    kind="heal",
                    action_type=ActionType.ACTION,
                ),
            ]
        # Otras clases devuelven vacío (no están en la tabla de wildfire)
        return []

    monkeypatch.setattr("dnd_sim.data.class_spells.load_class_spell_list", fake_load)

    pj = _make_base(5)
    apply_wildfire(pj, level=5)  # sin lista= -> camino multi-lista real

    prepared = {s.index for s in pj.spellcasting_pc.preparados}
    for idx in [
        "burning-hands",
        "cure-wounds",
        "flaming-sphere",
        "scorching-ray",
        "plant-growth",
        "revivify",
    ]:
        assert idx in prepared, f"{idx} no está en preparados (camino multi-lista)"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

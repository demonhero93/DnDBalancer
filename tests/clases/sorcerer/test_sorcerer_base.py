"""Tests para la clase base Sorcerer (Hechicero) - PHB 2024."""

from __future__ import annotations

import random

import pytest
from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer import (
    ABERRANT_MIND_PSIONIC_SPELLS,
    DIVINE_SOUL_AFFINITY_SPELLS,
    DRACONIC_FIRE_SPELLS,
    METAMAGIC_COSTS,
    METAMAGIC_KNOWN,
    SORCERER_FEATURES,
    SORCERER_SAVES,
    SORCERER_SKILLS,
    SORCERER_SPELLS,
    SORCERER_SUBCLASS_FEATURE_LEVELS,
    SORCERER_SUBCLASS_LEVEL,
    SORCERY_POINTS_BY_LEVEL,
    SPELL_SLOT_COST,
    WILD_MAGIC_SURGE_D100,
    WILD_MAGIC_SURGE_TABLE,
    SorcererFeatures,
    apply_sorcerer,
    max_creatable_slot_level,
    metamagic_known_count,
    slot_to_sorcery_points,
    sorcerer_cantrips_known,
    sorcerer_prepared_spells,
    sorcerous_restoration_points,
    sorcery_points_max,
)
from dnd_sim.rules.classes.sorcerer.actions import FontOfMagicAction, MetamagicAction
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


class TestSorcererBase:
    """Tests del rasgo base SorcererFeatures y apply_sorcerer."""

    def test_apply_sorcerer_equivalente_a_apply_class(self):
        """apply_sorcerer produce mismo resultado que apply_class('sorcerer')."""
        a = make_pj()
        b = make_pj()
        apply_sorcerer(a, level=5, skills=("arcana", "persuasion"))
        apply_class(b, "sorcerer", level=5, skills=("arcana", "persuasion"))
        assert _firmas(a) == _firmas(b)

    def test_apply_sorcerer_sin_subclase_registra_trait(self):
        """apply_sorcerer añade SorcererFeatures a pj.traits."""
        pj = make_pj()
        trait = apply_sorcerer(pj, level=1)
        assert isinstance(trait, SorcererFeatures)
        assert trait.name == "Hechicero"
        assert trait.level == 1
        assert any(isinstance(t, SorcererFeatures) for t in pj.traits)

    def test_apply_sorcerer_salvaciones_dex_cha(self):
        """Hechicero tiene competencia en salvaciones DEX y CHA."""
        pj = make_pj()
        apply_sorcerer(pj, level=1)
        assert "dex" in pj.save_proficiencies
        assert "cha" in pj.save_proficiencies

    def test_apply_sorcerer_habilidades_validadas(self):
        """Hechicero elige 2 habilidades de su lista válida."""
        pj = make_pj()
        apply_sorcerer(pj, level=1, skills=("arcana", "persuasion"))
        assert "arcana" in pj.skill_proficiencies
        assert "persuasion" in pj.skill_proficiencies

    def test_apply_sorcerer_habilidad_invalida_da_error(self):
        """Habilidad fuera de lista da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="no es una habilidad de la clase Hechicero"):
            apply_sorcerer(pj, level=1, skills=("athletics",))

    def test_apply_sorcerer_mas_de_dos_habilidades_da_error(self):
        """Más de 2 habilidades da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="Hechicero elige 2 habilidades"):
            apply_sorcerer(pj, level=1, skills=("arcana", "persuasion", "deception"))

    def test_apply_sorcerer_font_of_magic_action_nivel_2(self):
        """Nivel 2+ tiene acciones FontOfMagicAction y MetamagicAction."""
        pj = make_pj()
        apply_sorcerer(pj, level=2)
        assert any(isinstance(a, FontOfMagicAction) for a in pj.actions)
        assert any(isinstance(a, MetamagicAction) for a in pj.actions)

    def test_apply_sorcerer_spellcasting_full_cha_sorcerer_list(self):
        """Spellcasting: full, CHA, lista sorcerer."""
        pj = make_pj()
        apply_sorcerer(pj, level=1)
        caster = pj.spellcasting_pc
        assert caster is not None
        assert caster.ability == "cha"
        assert SORCERER_SPELLS.progresion == "full"
        assert SORCERER_SPELLS.caracteristica == "cha"
        assert SORCERER_SPELLS.lista_clase == "sorcerer"

    def test_apply_sorcerer_cantrips_preparados_por_nivel(self):
        """Trucos y preparados siguen tabla por nivel."""
        from dnd_sim.data.class_spells import load_class_spell_list

        lista = load_class_spell_list("sorcerer", cache_dir="cache/classes")
        for lvl in [1, 3, 5, 10, 15, 20]:
            pj = make_pj()
            apply_sorcerer(pj, level=lvl, lista=lista)
            caster = pj.spellcasting_pc
            assert len(caster.trucos) == sorcerer_cantrips_known(lvl)
            assert len(caster.preparados) == sorcerer_prepared_spells(lvl)


class TestSorcererSorceryPoints:
    """Tests de Puntos de Hechicería (Font of Magic)."""

    def test_sorcery_points_by_level_tabla(self):
        """Puntos máximos por nivel según tabla PHB 2024."""
        expected = {
            1: 0,
            2: 2,
            3: 3,
            4: 4,
            5: 5,
            6: 6,
            7: 7,
            8: 8,
            9: 9,
            10: 10,
            11: 11,
            12: 12,
            13: 13,
            14: 14,
            15: 15,
            16: 16,
            17: 17,
            18: 18,
            19: 19,
            20: 20,
        }
        for lvl, exp in expected.items():
            assert SORCERY_POINTS_BY_LEVEL[lvl] == exp
            assert sorcery_points_max(lvl) == exp

    def test_apply_sorcerer_inicializa_puntos(self):
        """apply_sorcerer inicializa puntos al máximo."""
        pj = make_pj()
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        assert trait.sorcery_points_max == 5
        assert trait.sorcery_points_current == 5

    def test_reset_recarga_puntos(self):
        """reset() recarga puntos al máximo."""
        pj = make_pj()
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        trait.sorcery_points_current = 0
        trait.reset()
        assert trait.sorcery_points_current == 5


class TestSorcererMetamagic:
    """Tests de Metamagic."""

    def test_metamagic_costs(self):
        """Costes de metamagia correctos."""
        assert METAMAGIC_COSTS["careful"] == 1
        assert METAMAGIC_COSTS["distant"] == 1
        assert METAMAGIC_COSTS["empowered"] == 1
        assert METAMAGIC_COSTS["extended"] == 1
        assert METAMAGIC_COSTS["heightened"] == 3
        assert METAMAGIC_COSTS["quickened"] == 2
        assert METAMAGIC_COSTS["subtle"] == 1
        assert METAMAGIC_COSTS["transmuted"] == 1
        assert METAMAGIC_COSTS["seeking"] == 1
        assert len(METAMAGIC_COSTS) == 10

    def test_metamagic_known_by_level(self):
        """Opciones conocidas por nivel."""
        for lvl, exp in [
            (1, 0),
            (2, 2),
            (3, 2),
            (9, 2),
            (10, 3),
            (16, 3),
            (17, 4),
            (20, 4),
        ]:
            assert METAMAGIC_KNOWN[lvl] == exp
            assert metamagic_known_count(lvl) == exp

    def test_apply_sorcerer_metamagic_seleccionada(self):
        """apply_sorcerer permite elegir metamagias específicas."""
        pj = make_pj()
        rng_fijo = random.Random(42)
        apply_sorcerer(pj, level=5, rng=rng_fijo, metamagic=("quickened", "subtle"))
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        assert "quickened" in trait.metamagic_known
        assert "subtle" in trait.metamagic_known
        assert len(trait.metamagic_known) == 2

    def test_metamagic_invalida_da_error(self):
        """Metamagia desconocida da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="Metamagia desconocida"):
            apply_sorcerer(pj, level=5, metamagic=("fake",))

    def test_metamagic_mas_de_permitido_da_error(self):
        """Más metamagias de las permitidas da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="Metamagic permite 2 opciones en nivel 5"):
            apply_sorcerer(pj, level=5, metamagic=("quickened", "subtle", "careful", "distant"))

    def test_can_apply_metamagic(self):
        """can_apply_metamagic verifica conocimiento."""
        pj = make_pj()
        apply_sorcerer(pj, level=5, metamagic=("quickened", "subtle"))
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        assert trait.can_apply_metamagic("quickened")
        assert trait.can_apply_metamagic("subtle")
        assert not trait.can_apply_metamagic("heightened")


class TestSorcererFontOfMagic:
    """Tests de Font of Magic (crear/converter slots)."""

    def test_spell_slot_cost(self):
        """Coste para crear slots."""
        assert SPELL_SLOT_COST[1] == 2
        assert SPELL_SLOT_COST[2] == 3
        assert SPELL_SLOT_COST[3] == 5
        assert SPELL_SLOT_COST[4] == 6
        assert SPELL_SLOT_COST[5] == 7

    def test_max_creatable_slot_level(self):
        """Máx nivel de slot creable = proficiency bonus."""
        from dnd_sim.core.shared import proficiency_bonus

        for lvl in range(1, 21):
            assert max_creatable_slot_level(lvl) == proficiency_bonus(lvl)

    def test_slot_to_sorcery_points(self):
        """Convertir slot a puntos = nivel del slot."""
        for lvl in range(1, 10):
            assert slot_to_sorcery_points(lvl) == lvl

    def test_create_spell_slot_gasta_puntos(self):
        """create_spell_slot gasta puntos y añade slot."""
        pj = make_pj()
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        # 5 pts disponibles, slot nivel 2 cuesta 3
        ok = trait.create_spell_slot(2)
        assert ok
        assert trait.sorcery_points_current == 2  # 5 - 3 = 2

    def test_create_spell_slot_falla_si_sin_puntos(self):
        """create_spell_slot falla si no hay puntos."""
        pj = make_pj()
        apply_sorcerer(pj, level=2)  # 2 pts
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        ok = trait.create_spell_slot(3)  # cuesta 5
        assert not ok

    def test_convert_slot_to_points(self):
        """convert_slot_to_points añade puntos."""
        pj = make_pj()
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        trait.sorcery_points_current = 0
        gained = trait.convert_slot_to_points(3)
        assert gained == 3
        assert trait.sorcery_points_current == 3


class TestSorcererSorcerousRestoration:
    """Tests de Sorcerous Restoration (nivel 20)."""

    def test_sorcerous_restoration_points(self):
        """Puntos recuperados = nivel // 2."""
        for lvl in [1, 10, 19, 20]:
            if lvl < 20:
                assert sorcerous_restoration_points(lvl) == 0
            else:
                assert sorcerous_restoration_points(lvl) == 10

    def test_apply_sorcerer_sorcerous_restoration_nivel_20(self):
        """Nivel 20 tiene sorcerous_restoration = True."""
        pj = make_pj()
        apply_sorcerer(pj, level=20)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        assert trait.sorcerous_restoration

    def test_on_short_rest_recupera_puntos_nivel_20(self):
        """on_short_rest recupera hasta nivel//2 puntos (una vez por long rest)."""
        pj = make_pj()
        apply_sorcerer(pj, level=20)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        trait.sorcery_points_current = 0
        trait.on_short_rest(pj)
        assert trait.sorcery_points_current == 10
        assert trait.sorcerous_restoration_used

    def test_on_long_rest_resetea_sorcerous_restoration(self):
        """on_long_rest resetea used flag."""
        pj = make_pj()
        apply_sorcerer(pj, level=20)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))
        trait.sorcerous_restoration_used = True
        trait.on_long_rest(pj)
        assert not trait.sorcerous_restoration_used


class TestSorcererCoreTables:
    """Tests de tablas core (exportadas en core/classes)."""

    def test_sorcerer_features_dict(self):
        """SORCERER_FEATURES tiene claves correctas."""
        assert 1 in SORCERER_FEATURES
        assert 2 in SORCERER_FEATURES
        assert 20 in SORCERER_FEATURES
        assert "Spellcasting" in SORCERER_FEATURES[1]
        assert "Font of Magic" in SORCERER_FEATURES[2]
        assert "Sorcerous Restoration" in SORCERER_FEATURES[20]

    def test_sorcerer_skills_saves(self):
        """Skills y saves correctos."""
        assert set(SORCERER_SKILLS) == {
            "arcana",
            "deception",
            "insight",
            "intimidation",
            "persuasion",
            "religion",
        }
        assert set(SORCERER_SAVES) == {"dex", "cha"}

    def test_sorcerer_subclass_levels(self):
        """Niveles de subclase correctos."""
        assert SORCERER_SUBCLASS_LEVEL == 3
        assert SORCERER_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


class TestSorcererOriginSpells:
    """Tests de hechizos de origen (siempre preparados)."""

    def test_draconic_fire_spells(self):
        """Draconic fire spells por nivel."""
        assert 1 in DRACONIC_FIRE_SPELLS
        assert 3 in DRACONIC_FIRE_SPELLS
        assert 5 in DRACONIC_FIRE_SPELLS

    def test_aberrant_mind_psionic_spells(self):
        """Aberrant Mind psionic spells (PHB 2024 p145)."""
        assert 3 in ABERRANT_MIND_PSIONIC_SPELLS
        assert 5 in ABERRANT_MIND_PSIONIC_SPELLS
        assert 7 in ABERRANT_MIND_PSIONIC_SPELLS
        assert 9 in ABERRANT_MIND_PSIONIC_SPELLS
        assert "detect-thoughts" in ABERRANT_MIND_PSIONIC_SPELLS[3]

    def test_divine_soul_affinity_spells(self):
        """Divine Soul affinity spells."""
        for affinity, spell in [
            ("good", "cure-wounds"),
            ("evil", "inflict-wounds"),
            ("law", "bless"),
            ("chaos", "bane"),
            ("neutrality", "protection-from-evil-and-good"),
        ]:
            assert DIVINE_SOUL_AFFINITY_SPELLS[affinity] == spell

    def test_wild_magic_surge_table_50_entries(self):
        """Wild Magic Surge table tiene 50 entradas."""
        assert len(WILD_MAGIC_SURGE_TABLE) == 50
        assert len(WILD_MAGIC_SURGE_D100) == 50
        # Verificar que cubre 1-50
        for i in range(1, 51):
            assert i in WILD_MAGIC_SURGE_D100


class TestSorcererCache:
    """Tests de cache (heredado de FullCaster/CasterFeatures)."""

    def test_spell_save_dc_cache(self):
        """spell_save_dc se cachea: 8 + CHA mod + proficiency."""
        pj = make_pj(level=5)
        pj.abilities.cha = 16  # +3
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))

        dc1 = trait.spell_save_dc
        dc2 = trait.spell_save_dc
        assert dc1 == dc2 == 14  # 8 + 3 + 3
        assert "_cached_spell_save_dc" in trait.__dict__

    def test_spell_attack_bonus_cache(self):
        """spell_attack_bonus se cachea: proficiency + CHA mod."""
        pj = make_pj(level=5)
        pj.abilities.cha = 16  # +3
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))

        atk1 = trait.spell_attack_bonus
        atk2 = trait.spell_attack_bonus
        assert atk1 == atk2 == 6  # prof 3 + CHA 3
        assert "_cached_spell_attack_bonus" in trait.__dict__

    def test_casting_mod_cache(self):
        """casting_mod se cachea (equivale a int_mod para wizard)."""
        pj = make_pj(level=5)
        pj.abilities.cha = 14  # +2
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))

        mod1 = trait.casting_mod
        mod2 = trait.casting_mod
        assert mod1 == mod2 == 2
        assert "_cached_casting_mod" in trait.__dict__
        assert trait.__dict__["_cached_casting_mod"] == 2

    def test_cache_invalidado_en_reset(self):
        """reset() invalida cache (nivel/CHA pueden cambiar) poniendo a None."""
        pj = make_pj(level=5)
        pj.abilities.cha = 16
        apply_sorcerer(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, SorcererFeatures))

        _ = trait.spell_save_dc
        assert "_cached_spell_save_dc" in trait.__dict__
        assert trait.__dict__["_cached_spell_save_dc"] is not None

        trait.reset()
        assert "_cached_spell_save_dc" in trait.__dict__
        assert trait.__dict__["_cached_spell_save_dc"] is None
        assert "_cached_spell_attack_bonus" in trait.__dict__
        assert trait.__dict__["_cached_spell_attack_bonus"] is None
        assert "_cached_casting_mod" in trait.__dict__
        assert trait.__dict__["_cached_casting_mod"] is None


class TestApplySorcererConLista:
    """Tests de apply_sorcerer con lista de hechizos cargada."""

    def test_apply_sorcerer_con_lista_carga_hechizos(self):
        """Con lista, carga trucos y preparados desde la API."""
        from dnd_sim.data.class_spells import load_class_spell_list

        lista = load_class_spell_list("sorcerer", cache_dir="cache/classes")
        pj = make_pj()
        apply_sorcerer(pj, level=5, lista=lista)

        caster = pj.spellcasting_pc
        assert len(caster.trucos) > 0
        assert len(caster.preparados) > 0
        assert len(pj.actions) > 1  # hechizos + font of magic + metamagic


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

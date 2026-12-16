"""Tests para la clase base Brujo (Warlock) - PHB 2024."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.core.classes import (
    warlock_cantrips_known,
    warlock_prepared_spells,
    warlock_slot_level,
    WARLOCK_SPELL_SLOTS,
    WARLOCK_FEATURES,
    WARLOCK_SKILLS,
    WARLOCK_SAVES,
    WARLOCK_SUBCLASS_LEVEL,
    WARLOCK_SUBCLASS_FEATURE_LEVELS,
    WARLOCK_SPELLS,
)
from dnd_sim.rules.classes.warlock import (
    WarlockFeatures,
    apply_warlock,
)
from dnd_sim.rules.classes.warlock.subclasses import (
    apply_archfey, apply_fiend, apply_great_old_one, apply_hexblade,
)
from tests.helpers import pj as make_pj


class TestWarlockBase:
    """Tests del rasgo base WarlockFeatures y apply_warlock."""

    def test_apply_warlock_registra_trait(self):
        """apply_warlock añade WarlockFeatures a pj.traits."""
        pj = make_pj()
        trait = apply_warlock(pj, level=1)
        assert isinstance(trait, WarlockFeatures)
        assert trait.name == "Brujo"
        assert trait.level == 1
        assert any(isinstance(t, WarlockFeatures) for t in pj.traits)

    def test_apply_warlock_salvaciones_wis_cha(self):
        """Brujo tiene competencia en salvaciones WIS y CHA."""
        pj = make_pj()
        apply_warlock(pj, level=1)
        assert "wis" in pj.save_proficiencies
        assert "cha" in pj.save_proficiencies

    def test_apply_warlock_habilidades_validadas(self):
        """Brujo elige 2 habilidades de su lista válida."""
        pj = make_pj()
        apply_warlock(pj, level=1, skills=("arcana", "deception"))
        assert pj.skill_proficiencies == {"arcana", "deception"}

    def test_apply_warlock_habilidad_invalida(self):
        """Habilidad no válida lanza ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="no es una habilidad de la clase Brujo"):
            apply_warlock(pj, level=1, skills=("athletics",))

    def test_apply_warlock_espacios_pact_magic(self):
        """Espacios de Pact Magic: pocos, mismo nivel, recuperan en descanso corto."""
        pj = make_pj(level=5)
        apply_warlock(pj, level=5)
        caster = pj.spellcasting_pc
        assert caster is not None
        # Nivel 5: 2 espacios de nivel 3
        assert caster.slots.maximos == (0, 0, 2, 0, 0, 0, 0, 0, 0)
        assert caster.slots.actuales == [0, 0, 2, 0, 0, 0, 0, 0, 0]

    def test_warlock_slot_level(self):
        """Nivel de slot de Pact Magic según nivel de brujo."""
        assert warlock_slot_level(1) == 1
        assert warlock_slot_level(4) == 1
        assert warlock_slot_level(5) == 2
        assert warlock_slot_level(8) == 2
        assert warlock_slot_level(9) == 3
        assert warlock_slot_level(10) == 3
        assert warlock_slot_level(11) == 4
        assert warlock_slot_level(14) == 4
        assert warlock_slot_level(15) == 5
        assert warlock_slot_level(20) == 5

    def test_warlock_spells_def(self):
        """WARLOCK_SPELLS es full caster, CHA, lista warlock."""
        assert WARLOCK_SPELLS.progresion == "full"
        assert WARLOCK_SPELLS.caracteristica == "cha"
        assert WARLOCK_SPELLS.lista_clase == "warlock"
        assert WARLOCK_SPELLS.min_level == 1

    def test_warlock_cantrips_known(self):
        """Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)."""
        assert warlock_cantrips_known(1) == 2
        assert warlock_cantrips_known(3) == 2
        assert warlock_cantrips_known(4) == 3
        assert warlock_cantrips_known(9) == 3
        assert warlock_cantrips_known(10) == 4
        assert warlock_cantrips_known(20) == 4

    def test_warlock_prepared_spells(self):
        """Hechizos conocidos por nivel."""
        assert warlock_prepared_spells(1) == 2
        assert warlock_prepared_spells(5) == 4
        assert warlock_prepared_spells(11) == 7
        assert warlock_prepared_spells(20) == 9


class TestWarlockSubclasses:
    """Tests de integración para las 4 subclases de Brujo."""

    @pytest.mark.parametrize("subclass", [
        "archfey", "fiend", "great_old_one", "hexblade",
    ])
    def test_apply_subclase_en_nivel_1(self, subclass):
        """Cada subclase se aplica en nivel >= 1."""
        pj = make_pj(level=1)
        trait = apply_class(pj, "warlock", subclass, level=1)
        assert trait is not None
        assert trait.level == 1

    @pytest.mark.parametrize("subclass", [
        "archfey", "fiend", "great_old_one", "hexblade",
    ])
    def test_subclase_registra_trait(self, subclass):
        """Cada subclase registra su trait en pj.traits."""
        pj = make_pj(level=5)
        trait = apply_class(pj, "warlock", subclass, level=5)
        assert any(isinstance(t, WarlockFeatures) for t in pj.traits)
        assert trait.owner is pj
        assert trait.level == 5

    def test_archfey_misty_escape(self):
        """Misty Escape disponible en nivel 6."""
        pj = make_pj(level=6)
        trait = apply_class(pj, "warlock", "archfey", level=6)
        from dnd_sim.rules.classes.warlock.subclasses.archfey import ArchfeyFeatures
        archfey = next(t for t in pj.traits if isinstance(t, ArchfeyFeatures))
        assert archfey.misty_escape_available()

    def test_fiend_dark_ones_blessing(self):
        """Dark One's Blessing otorga PG temporales al matar."""
        from tests.helpers import abilities
        pj = make_pj(level=1, abilities=abilities("fisico", cha=16))
        trait = apply_class(pj, "warlock", "fiend", level=1)
        from dnd_sim.rules.classes.warlock.subclasses.fiend import FiendFeatures
        fiend = next(t for t in pj.traits if isinstance(t, FiendFeatures))
        assert fiend.dark_ones_blessing_temp_hp() == 4  # +3 CHA + 1 nivel

    def test_hexblade_curse_disponible(self):
        """Hexblade's Curse disponible en nivel 1."""
        from tests.helpers import abilities
        pj = make_pj(level=1, abilities=abilities("fisico", cha=16))
        trait = apply_class(pj, "warlock", "hexblade", level=1)
        from dnd_sim.rules.classes.warlock.subclasses.hexblade import HexbladeFeatures
        hexblade = next(t for t in pj.traits if isinstance(t, HexbladeFeatures))
        assert hexblade.hexblades_curse_available()
        assert hexblade.hexblades_curse_damage_bonus() == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

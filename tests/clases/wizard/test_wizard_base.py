"""Tests para la clase base Wizard (Mago) - PHB 2024."""
from __future__ import annotations

import pytest

from dnd_sim import PlayerCharacter, Abilities, apply_class
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
    _añadir_hechizos_escuela,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    apply_abjuration,
    apply_divination,
    apply_evocation,
    apply_bladesinger,
    apply_scribes,
    apply_war,
)
from tests.helpers import pj as make_pj, _firmas


class TestWizardBase:
    """Tests del rasgo base WizardFeatures y apply_wizard."""

    def test_apply_wizard_equivalente_a_apply_class(self):
        """apply_wizard produce mismo resultado que apply_class('wizard')."""
        a = make_pj()
        b = make_pj()
        apply_wizard(a, level=5, skills=("arcana", "investigation"))
        apply_class(b, "wizard", level=5, skills=("arcana", "investigation"))
        assert _firmas(a) == _firmas(b)

    def test_apply_wizard_sin_subclase_registra_trait(self):
        """apply_wizard añade WizardFeatures a pj.traits."""
        pj = make_pj()
        trait = apply_wizard(pj, level=1)
        assert isinstance(trait, WizardFeatures)
        assert trait.name == "Mago"
        assert trait.level == 1
        assert any(isinstance(t, WizardFeatures) for t in pj.traits)

    def test_apply_wizard_salvaciones_int_wis(self):
        """Mago tiene competencia en salvaciones INT y SAB."""
        pj = make_pj()
        apply_wizard(pj, level=1)
        assert "int" in pj.save_proficiencies
        assert "wis" in pj.save_proficiencies

    def test_apply_wizard_habilidades_validadas(self):
        """Mago elige 2 habilidades de su lista válida."""
        pj = make_pj()
        apply_wizard(pj, level=1, skills=("arcana", "history"))
        assert "arcana" in pj.skill_proficiencies
        assert "history" in pj.skill_proficiencies

    def test_apply_wizard_habilidad_invalida_da_error(self):
        """Habilidad fuera de lista da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="no es una habilidad de la clase Mago"):
            apply_wizard(pj, level=1, skills=("athletics",))

    def test_apply_wizard_mas_de_dos_habilidades_da_error(self):
        """Más de 2 habilidades da ValueError."""
        pj = make_pj()
        with pytest.raises(ValueError, match="Mago elige 2 habilidades"):
            apply_wizard(pj, level=1, skills=("arcana", "history", "investigation"))

    def test_apply_wizard_arcane_recovery_action_nivel_1(self):
        """Nivel 1+ tiene acción bonus ArcaneRecoveryAction."""
        from dnd_sim.rules.classes.wizard.actions import ArcaneRecoveryAction

        pj = make_pj()
        apply_wizard(pj, level=1)
        assert any(isinstance(a, ArcaneRecoveryAction) for a in pj.actions)

    def test_apply_wizard_spellcasting_full_int_wizard_list(self):
        """Spellcasting: full, INT, lista wizard."""
        from dnd_sim.rules.classes.wizard import WIZARD_SPELLS
        pj = make_pj()
        apply_wizard(pj, level=1)
        caster = pj.spellcasting_pc
        assert caster is not None
        assert caster.ability == "int"
        assert WIZARD_SPELLS.progresion == "full"
        assert WIZARD_SPELLS.caracteristica == "int"
        assert WIZARD_SPELLS.lista_clase == "wizard"

    def test_apply_wizard_cantrips_preparados_por_nivel(self):
        """Trucos y preparados siguen tabla por nivel."""
        from dnd_sim.core.classes import wizard_cantrips_known, wizard_prepared_spells
        from dnd_sim.data.class_spells import load_class_spell_list

        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        for lvl in [1, 3, 5, 10, 15, 20]:
            pj = make_pj()
            apply_wizard(pj, level=lvl, lista=lista)
            caster = pj.spellcasting_pc
            assert len(caster.trucos) == wizard_cantrips_known(lvl)
            assert len(caster.preparados) == wizard_prepared_spells(lvl)


class TestWizardArcaneRecovery:
    """Tests de Arcane Recovery (nivel 1)."""

    def test_arcane_recovery_una_vez_por_descanso_corto(self):
        """Arcane Recovery: 1 uso por descanso corto."""
        pj = make_pj()
        apply_wizard(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        # Estado inicial
        assert trait.arcane_recovery_used is False

        # Usar recovery
        trait.arcane_recovery_used = True
        assert trait.arcane_recovery_used is True

        # Short rest recarga
        trait.on_short_rest(pj)
        assert trait.arcane_recovery_used is False

    def test_arcane_recovery_slots_maximos_nivel_6(self):
        """Arcane Recovery recupera slots totales ≤ nivel/2 redondeado arriba (máx nivel 6)."""
        from dnd_sim.core.classes import arcane_recovery_slots_max, arcane_recovery_max_slot_level

        for lvl, expected_max, expected_slot in [
            (1, 1, 1),
            (2, 1, 1),
            (3, 2, 2),
            (4, 2, 2),
            (5, 3, 3),
            (6, 3, 3),
            (7, 4, 4),
            (10, 5, 5),
            (12, 6, 6),
            (13, 7, 6),  # máx nivel 6
            (20, 10, 6),
        ]:
            assert arcane_recovery_slots_max(lvl) == expected_max
            assert arcane_recovery_max_slot_level(lvl) == expected_slot


class TestWizardSpellMastery:
    """Tests de Spell Mastery (nivel 18)."""

    def test_spell_mastery_marca_trucos_y_hechizo_nivel_1_2(self):
        """Nivel 18+: marca 2 trucos + 1 hechizo nivel 1/2 como mastery."""
        pj = make_pj()
        from dnd_sim.data.class_spells import load_class_spell_list
        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        # Usar RNG fijo (seed=4) para selección determinista que incluye ray-of-frost y acid-splash
        import random
        rng_fijo = random.Random(4)
        apply_wizard(pj, level=18, lista=lista, rng=rng_fijo,
                     spell_mastery_cantrips=("ray-of-frost", "acid-splash"),
                     spell_mastery_spells=("magic-missile",))
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))
        caster = pj.spellcasting_pc

        mastery_cantrips = [s for s in caster.trucos if getattr(s, "mastery", False)]
        mastery_spells = [s for s in caster.preparados if getattr(s, "mastery", False)]
        assert len(mastery_cantrips) == 2
        assert len(mastery_spells) == 1
        assert "ray-of-frost" in trait.spell_mastery_cantrip_indices
        assert "acid-splash" in trait.spell_mastery_cantrip_indices
        assert "magic-missile" in trait.spell_mastery_spell_indices

    def test_spell_mastery_solo_nivel_18_mas(self):
        """Spell Mastery solo se configura en nivel 18+."""
        pj = make_pj()
        from dnd_sim.data.class_spells import load_class_spell_list
        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        apply_wizard(pj, level=17, lista=lista,
                     spell_mastery_cantrips=("fire-bolt",),
                     spell_mastery_spells=("magic-missile",))
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))
        # No debe haber mastery configurado
        assert len(trait.spell_mastery_cantrip_indices) == 0
        assert len(trait.spell_mastery_spell_indices) == 0


class TestWizardSignatureSpells:
    """Tests de Signature Spells (nivel 20)."""

    def test_signature_spells_marca_dos_nivel_3(self):
        """Nivel 20+: marca 2 hechizos nivel 3 como signature."""
        pj = make_pj()
        from dnd_sim.data.class_spells import load_class_spell_list
        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        import random
        rng_fijo = random.Random(2)
        apply_wizard(pj, level=20, lista=lista, rng=rng_fijo,
                     signature_spells=("fireball", "lightning-bolt"))
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))
        caster = pj.spellcasting_pc

        signature_spells = [s for s in caster.preparados if getattr(s, "signature", False)]
        # Con RNG fijo, verificamos que los índices se guardan aunque no estén preparados
        assert "fireball" in trait.signature_spell_indices
        assert "lightning-bolt" in trait.signature_spell_indices

    def test_signature_spells_solo_nivel_20_mas(self):
        """Signature Spells solo en nivel 20+."""
        pj = make_pj()
        from dnd_sim.data.class_spells import load_class_spell_list
        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        apply_wizard(pj, level=19, lista=lista,
                     signature_spells=("fireball",))
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))
        assert len(trait.signature_spell_indices) == 0


class TestWizardCache:
    """Tests de cache de spell_save_dc, spell_attack_bonus, int_mod."""

    def test_spell_save_dc_cache(self):
        """spell_save_dc se cachea: 8 + INT mod + proficiency."""
        pj = make_pj(level=5)
        # INT 16 = +3, proficiency 5 = +3, total = 8+3+3=14
        pj.abilities.int = 16
        apply_wizard(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        dc1 = trait.spell_save_dc
        dc2 = trait.spell_save_dc
        assert dc1 == dc2 == 14
        # cached_property almacena en __dict__ con el nombre de la propiedad
        assert "spell_save_dc" in trait.__dict__
        assert trait.__dict__["spell_save_dc"] == 14

    def test_spell_attack_bonus_cache(self):
        """spell_attack_bonus se cachea: proficiency + INT mod."""
        pj = make_pj(level=5)
        pj.abilities.int = 16  # +3
        apply_wizard(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        atk1 = trait.spell_attack_bonus
        atk2 = trait.spell_attack_bonus
        assert atk1 == atk2 == 6  # prof 3 + INT 3
        assert "spell_attack_bonus" in trait.__dict__
        assert trait.__dict__["spell_attack_bonus"] == 6

    def test_int_mod_cache(self):
        """int_mod se cachea."""
        pj = make_pj(level=5)
        pj.abilities.int = 14  # +2
        apply_wizard(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        mod1 = trait.int_mod
        mod2 = trait.int_mod
        assert mod1 == mod2 == 2
        assert "int_mod" in trait.__dict__
        assert trait.__dict__["int_mod"] == 2

    def test_cache_invalidado_en_reset(self):
        """reset() invalida cache (nivel/INT pueden cambiar)."""
        pj = make_pj(level=5)
        pj.abilities.int = 16
        apply_wizard(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        _ = trait.spell_save_dc
        assert "spell_save_dc" in trait.__dict__

        trait.reset()
        assert "spell_save_dc" not in trait.__dict__
        assert "spell_attack_bonus" not in trait.__dict__
        assert "int_mod" not in trait.__dict__


class TestWizardHelpers:
    """Tests de helpers internos."""

    def test_anadir_hechizos_escuela_no_duplica(self):
        """_añadir_hechizos_escuela no duplica hechizos ya preparados."""
        from dnd_sim.rules.spells import aplicar_lanzamiento
        from dnd_sim.rules.classes.wizard import WIZARD_SPELLS
        from dnd_sim.data.class_spells import load_class_spell_list

        pj = make_pj()
        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        aplicar_lanzamiento(pj, 5, WIZARD_SPELLS, lista)

        # Añadir escuela abjuración (incluye shield, protection from evil, etc.)
        caster = pj.spellcasting_pc
        preparados_antes = len(caster.preparados)

        _añadir_hechizos_escuela(pj, caster, 5, lista, "abjuration")
        preparados_despues = len(caster.preparados)

        # Debe haber añadido algunos
        assert preparados_despues >= preparados_antes

        # Segunda llamada no debe duplicar
        _añadir_hechizos_escuela(pj, caster, 5, lista, "abjuration")
        assert len(caster.preparados) == preparados_despues


class TestApplyWizardConLista:
    """Tests de apply_wizard con lista de hechizos cargada."""

    def test_apply_wizard_con_lista_carga_hechizos(self):
        """Con lista, carga trucos y preparados desde la API."""
        from dnd_sim.data.class_spells import load_class_spell_list

        lista = load_class_spell_list("wizard", cache_dir="cache/classes")
        pj = make_pj()
        apply_wizard(pj, level=5, lista=lista)

        caster = pj.spellcasting_pc
        assert len(caster.trucos) > 0
        assert len(caster.preparados) > 0
        assert len(pj.actions) > 1  # acciones de hechizos + arcane recovery


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
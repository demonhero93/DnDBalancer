"""Tests del Forge Domain (Dominio de la Forja, XGE 2014)."""

from dnd_sim.rules.classes.cleric import apply_cleric
from dnd_sim.rules.classes.cleric.subclasses.forge import ForgeFeatures, apply_forge
from dnd_sim.model.combatant import PlayerCharacter
from dnd_sim.core.abilities import Abilities


def _pj_base(nivel: int = 3) -> PlayerCharacter:
    """Crea un PJ Clérigo nivel `nivel` con stats mínimos."""
    pj = PlayerCharacter(
        name="TestCleric",
        level=nivel,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=16, cha=10),
        max_hp=30,
        ac=15,
        proficiency=2,
        attacks=[],
    )
    return pj


# ---------------------------------------------------------------------------
# 1) Divine Strike (nivel 8): radiante/necrótico (base)
# ---------------------------------------------------------------------------

def test_divine_strike_damage_types_forge_domain():
    """Forge Domain: Divine Strike usa radiante/necrótico (base, no override)."""
    pj = _pj_base(nivel=8)
    apply_cleric(pj, level=8, lista=[])
    apply_forge(pj, level=8, lista=[])
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")

    # Verificar que divine_strike_damage_types es el base (necrótico/radiante)
    expected = (("necrotic", "necrótico"), ("radiant", "radiante"))
    assert rasgo_base.divine_strike_damage_types == expected
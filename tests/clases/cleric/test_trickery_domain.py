"""Tests del Trickery Domain (Dominio del Engaño, PHB 2024 / TCoE 2021).

Cubre:
- Blessing of the Trickster (dato sin efecto)
- Invoke Duplicity (Channel Divinity)
- Cloak of Shadows (Channel Divinity)
- Divine Strike (psíquico/radiante)
- Improved Duplicity (nivel 17)
- Domain spells (mirror image, blink - efecto de combate; resto filtrados)
"""
from __future__ import annotations

import pytest

from dnd_sim.rules.classes.cleric.subclasses.trickery import (
    TrickeryFeatures,
    apply_trickery,
)
from dnd_sim.rules.classes.cleric.features import apply_cleric
from dnd_sim.model.combatant import PlayerCharacter
from dnd_sim.core.abilities import Abilities
from dnd_sim.model.actions import CombatContext
from tests.helpers import pj_clerigo, ctx_simple, aliado
import random


# ---------------------------------------------------------------------------
# Helper: crea PJ Clérigo con Trickery Domain
# ---------------------------------------------------------------------------

def _pj_trickery(level: int = 3, **kwargs) -> PlayerCharacter:
    """Crea un PJ Clérigo con Trickery Domain."""
    pj = pj_clerigo(level=level, **kwargs)
    # Aplicar Trickery Domain (sin lista de hechizos para tests simples)
    apply_trickery(pj, level=level, lista=[])
    return pj


def _rasgo_trickery(pj: PlayerCharacter) -> TrickeryFeatures:
    """Extrae el rasgo TrickeryFeatures del PJ."""
    for t in pj.traits:
        if isinstance(t, TrickeryFeatures):
            return t
    raise ValueError("TrickeryFeatures no encontrado")


# ---------------------------------------------------------------------------
# 1) Blessing of the Trickster (nivel 1): dato sin efecto
# ---------------------------------------------------------------------------

def test_blessing_of_the_trickster_es_dato_sin_efecto():
    """Blessing of the Trickster es dato sin efecto (ventaja en Sigilo fuera de combate)."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)
    assert rasgo.blessing_of_the_trickster_data is True
    # No hay mecánica de combate asociada; solo flag de dato


def test_blessing_of_the_trickster_nivel_3_tiene_flag():
    """A nivel 3 el flag sigue activo."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)
    assert rasgo.blessing_of_the_trickster_data is True


# ---------------------------------------------------------------------------
# 2) Invoke Duplicity (nivel 2, Channel Divinity)
# ---------------------------------------------------------------------------

def test_invoke_duplicity_se_ofrece_nivel_3_con_cd():
    """Invoke Duplicity se ofrece en nivel 3+ con usos de Canalizar Divinidad."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    assert rasgo.can_invoke_duplicity(ctx, ctx.rng) is True


def test_invoke_duplicity_no_se_ofrece_sin_usos_cd():
    """Sin usos de Canalizar Divinidad no se ofrece."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    # Gastar todos los usos
    rasgo_base = next(t for t in pj.traits if t.__class__.__name__ == "ClericFeatures")
    rasgo_base.channel_divinity_current = 0

    ctx = ctx_simple([pj], round_=1, seed=42)
    assert rasgo.can_invoke_duplicity(ctx, ctx.rng) is False


def test_invoke_duplicity_no_se_ofrece_si_ya_activo():
    """Si ya hay duplicado activo, no se ofrece."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    # Ahora no debería ofrecerse
    assert rasgo.can_invoke_duplicity(ctx, ctx.rng) is False


def test_invoke_duplicity_activa_10_rondas_ventaja_hechizos():
    """Activate Invoke Duplicity: 10 rondas, concede Ventaja en ataques de hechizo."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    assert rasgo.invoke_duplicity_active is True
    assert rasgo.invoke_duplicity_rounds_left == 10
    assert rasgo.invoke_duplicity_count == 1  # 1 duplicado base


def test_invoke_duplicity_nivel_17_tiene_4_duplicados():
    """Improved Duplicity (nivel 17): 4 duplicados."""
    pj = _pj_trickery(17)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    assert rasgo.invoke_duplicity_count == 4


def test_invoke_duplicity_decrementa_en_on_any_turn_end():
    """Duración decrece en on_any_turn_end."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    # Simular final de turnos
    for _ in range(10):
        rasgo.on_any_turn_end(pj, ctx)

    assert rasgo.invoke_duplicity_active is False
    assert rasgo.invoke_duplicity_rounds_left == 0


def test_invoke_duplicity_grant_attack_modifiers_ventaja():
    """Invoke Duplicity añade fuentes de Ventaja en grant_attack_modifiers."""
    from types import SimpleNamespace
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    # Mock mods object
    mods = SimpleNamespace(advantage_sources=[], disadvantage_sources=[])

    # Enemigo
    enemigo = aliado(name="Enemigo")
    enemigo.combatant_type = "MONSTER"
    pj.is_hostile_to = lambda c: c.combatant_type == "MONSTER"

    # New signature: (mods, attacker, target, rango, ctx, rng, atk)
    # Create a mock spell attack
    class MockAttack:
        spell_attack = True
    mock_atk = MockAttack()

    rasgo.grant_attack_modifiers(mods, pj, enemigo, None, ctx, ctx.rng, mock_atk)

    # Debe añadir 1 fuente de Ventaja (1 duplicado base)
    assert "Invoke Duplicity" in mods.advantage_sources
    assert mods.advantage_sources.count("Invoke Duplicity") == 1


def test_invoke_duplicity_nivel_17_grant_attack_modifiers_4_ventajas():
    """Nivel 17: 4 fuentes de Ventaja."""
    from types import SimpleNamespace
    pj = _pj_trickery(17)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    mods = SimpleNamespace(advantage_sources=[], disadvantage_sources=[])
    enemigo = aliado(name="Enemigo")
    enemigo.combatant_type = "MONSTER"
    pj.is_hostile_to = lambda c: c.combatant_type == "MONSTER"

    # New signature: (mods, attacker, target, rango, ctx, rng, atk)
    class MockAttack:
        spell_attack = True
    mock_atk = MockAttack()

    rasgo.grant_attack_modifiers(mods, pj, enemigo, None, ctx, ctx.rng, mock_atk)

    assert mods.advantage_sources.count("Invoke Duplicity") == 4


# ---------------------------------------------------------------------------
# 3) Cloak of Shadows (nivel 6, Channel Divinity)
# ---------------------------------------------------------------------------

def test_cloak_of_shadows_se_ofrece_nivel_6_con_cd():
    """Cloak of Shadows se ofrece en nivel 6+ con usos de CD."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    assert rasgo.can_cloak_of_shadows(ctx, ctx.rng) is True


def test_cloak_of_shadows_no_se_ofrece_nivel_5():
    """Nivel 5 no se ofrece."""
    pj = _pj_trickery(5)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    assert rasgo.can_cloak_of_shadows(ctx, ctx.rng) is False


def test_cloak_of_shadows_aplica_invisible_2_rondas():
    """Activa Invisible 2 rondas con break_on_attack y ends_on_damage."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_cloak_of_shadows(ctx, ctx.rng)

    assert rasgo.cloak_of_shadows_active is True
    assert rasgo.cloak_of_shadows_rounds_left == 2

    # Verificar condición Invisible aplicada
    invisible_instances = [
        inst for inst in pj.conditions.instances
        if inst.condition.value == "invisible" and inst.source == "Cloak of Shadows"
    ]
    assert len(invisible_instances) == 1
    inst = invisible_instances[0]
    assert inst.break_on_attack is True
    assert inst.ends_on_damage is True
    assert inst.magical is True


def test_cloak_of_shadows_se_rompe_al_atacar():
    """Cloak of Shadows se rompe al atacar (break_on_attack)."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_cloak_of_shadows(ctx, ctx.rng)

    # Simular ataque del Clérigo -> break_on_attack quita la condición
    # El motor lo hace automáticamente; aquí verificamos que la flag se apaga
    # cuando se remueve la condición (en _terminar_cloak)
    # Como no tenemos el motor completo, verificamos la lógica de _terminar_cloak
    rasgo._terminar_cloak(ctx)

    assert rasgo.cloak_of_shadows_active is False
    assert rasgo.cloak_of_shadows_rounds_left == 0


def test_cloak_of_shadows_se_rompe_al_castear():
    """Cloak of Shadows se rompe al lanzar hechizo (after_spell_cast hook)."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_cloak_of_shadows(ctx, ctx.rng)

    # Simular after_spell_cast
    class FakeSpell:
        index = "cure-wounds"
        level = 1

    rasgo.after_spell_cast(pj, FakeSpell(), 1, ctx)

    assert rasgo.cloak_of_shadows_active is False


def test_cloak_of_shadows_dura_hasta_final_proximo_turno():
    """Dura 2 on_any_turn_end (turno actual + próximo)."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_cloak_of_shadows(ctx, ctx.rng)

    # Final turno 1
    rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.cloak_of_shadows_active is True
    assert rasgo.cloak_of_shadows_rounds_left == 1

    # Final turno 2
    rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.cloak_of_shadows_active is False
    assert rasgo.cloak_of_shadows_rounds_left == 0


# ---------------------------------------------------------------------------
# 4) Divine Strike (nivel 8): psíquico/radiante pick
# ---------------------------------------------------------------------------

def test_divine_strike_psiquico_radiante_pick():
    """Divine Strike en Trickery usa pick radiante/psíquico (no necrótico)."""
    pj = _pj_trickery(8)
    rasgo = _rasgo_trickery(pj)

    # Verificar que el método sobrescrito está en el rasgo base
    rasgo_base = next(t for t in pj.traits if t.__class__.__name__ == "ClericFeatures")
    # apply_divine_strike debe ser el de TrickeryFeatures
    import inspect
    source = inspect.getsource(rasgo_base.apply_divine_strike)
    assert "psychic" in source
    assert "radiant" in source
    assert "necrotic" not in source


# ---------------------------------------------------------------------------
# 5) Improved Duplicity (nivel 17): 4 duplicados
# ---------------------------------------------------------------------------

def test_improved_duplicity_nivel_17_cuatro_duplicados():
    """Nivel 17: invoke_duplicity_count = 4."""
    pj = _pj_trickery(17)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)

    assert rasgo.invoke_duplicity_count == 4


# ---------------------------------------------------------------------------
# 6) Domain spells: mirror image y blink tienen efecto; resto filtrados
# ---------------------------------------------------------------------------

def test_trickery_domain_spells_tabla_completa():
    """TRICKERY_DOMAIN_SPELLS tiene todas las entradas de la tabla PHB."""
    from dnd_sim.core.classes import TRICKERY_DOMAIN_SPELLS

    assert TRICKERY_DOMAIN_SPELLS[3] == [
        "charm-person", "disguise-self", "mirror-image", "pass-without-trace"
    ]
    assert TRICKERY_DOMAIN_SPELLS[5] == ["blink", "dispel-magic"]
    assert TRICKERY_DOMAIN_SPELLS[7] == ["dimension-door", "polymorph"]
    assert TRICKERY_DOMAIN_SPELLS[9] == ["dominate-person", "modify-memory"]


def test_trickery_domain_spells_tabla_indices_correctos():
    """TRICKERY_DOMAIN_SPELLS tiene los índices correctos."""
    from dnd_sim.core.classes import TRICKERY_DOMAIN_SPELLS

    # Verificar que la tabla tiene las claves correctas
    assert set(TRICKERY_DOMAIN_SPELLS.keys()) == {3, 5, 7, 9}
    # Verificar índices específicos
    assert "mirror-image" in TRICKERY_DOMAIN_SPELLS[3]
    assert "blink" in TRICKERY_DOMAIN_SPELLS[5]
    # Los demás son utilidad/sin posiciones
    assert "charm-person" in TRICKERY_DOMAIN_SPELLS[3]
    assert "disguise-self" in TRICKERY_DOMAIN_SPELLS[3]
    assert "pass-without-trace" in TRICKERY_DOMAIN_SPELLS[3]
    assert "dispel-magic" in TRICKERY_DOMAIN_SPELLS[5]
    assert "dimension-door" in TRICKERY_DOMAIN_SPELLS[7]
    assert "polymorph" in TRICKERY_DOMAIN_SPELLS[7]
    assert "dominate-person" in TRICKERY_DOMAIN_SPELLS[9]
    assert "modify-memory" in TRICKERY_DOMAIN_SPELLS[9]


def test_trickery_domain_parser_functions_existen():
    """Las funciones de parser para mirror image y blink existen."""
    from dnd_sim.data.spell_parser import _parse_trickery_domain_spells
    from dnd_sim import Spell
    from dnd_sim.model.actions import ActionType

    # Mirror Image
    spell1 = Spell(index="mirror-image", name="Mirror Image", level=2)
    spell1.action_type = ActionType.ACTION
    assert _parse_trickery_domain_spells(spell1, {}, "Mirror Image", 3, None) is True
    assert spell1.kind == "state"
    assert spell1.concentration is True

    # Blink
    spell2 = Spell(index="blink", name="Blink", level=3)
    spell2.action_type = ActionType.ACTION
    assert _parse_trickery_domain_spells(spell2, {}, "Blink", 5, None) is True
    assert spell2.kind == "state"
    assert spell2.concentration is True


# ---------------------------------------------------------------------------
# 7) Reset limpia estado
# ---------------------------------------------------------------------------

def test_reset_limpia_estado_completo():
    """reset() limpia todo el estado temporal."""
    pj = _pj_trickery(17)
    rasgo = _rasgo_trickery(pj)

    ctx = ctx_simple([pj], round_=1, seed=42)
    rasgo.apply_invoke_duplicity(ctx, ctx.rng)
    rasgo.apply_cloak_of_shadows(ctx, ctx.rng)

    rasgo.mirror_image_active = True
    rasgo.mirror_image_rounds_left = 5
    rasgo.blink_active = True
    rasgo.blink_rounds_left = 5
    rasgo.blink_ethereal = True

    rasgo.reset()

    assert rasgo.invoke_duplicity_active is False
    assert rasgo.invoke_duplicity_rounds_left == 0
    assert rasgo.cloak_of_shadows_active is False
    assert rasgo.cloak_of_shadows_rounds_left == 0
    assert rasgo.mirror_image_active is False
    assert rasgo.mirror_image_rounds_left == 0
    assert rasgo.blink_active is False
    assert rasgo.blink_rounds_left == 0
    assert rasgo.blink_ethereal is False


# ---------------------------------------------------------------------------
# 8) Channel Divinity options en actions.py
# ---------------------------------------------------------------------------

def test_channel_divinity_incluye_invoke_duplicity_y_cloak():
    """_opciones_elegibles incluye invoke_duplicity y cloak_of_shadows."""
    pj = _pj_trickery(6)
    rasgo = _rasgo_trickery(pj)

    from dnd_sim.rules.classes.cleric.actions import _opciones_elegibles

    ctx = ctx_simple([pj], round_=1, seed=42)
    opts = _opciones_elegibles(pj, ctx, ctx.rng)

    assert "invoke_duplicity" in opts
    assert "cloak_of_shadows" in opts


# ---------------------------------------------------------------------------
# 9) Mirror Image y Blink hooks (defensa_ante_ataque)
# ---------------------------------------------------------------------------

def test_mirror_image_75_miss_chance():
    """Mirror Image: 75% miss chance en ataques."""
    pj = _pj_trickery(3)
    rasgo = _rasgo_trickery(pj)

    # Activar mirror image manualmente
    rasgo.mirror_image_active = True
    rasgo.mirror_image_rounds_left = 10

    ctx = ctx_simple([pj], round_=1, seed=42)
    enemigo = aliado(name="Enemigo")
    enemigo.combatant_type = "MONSTER"
    pj.is_hostile_to = lambda c: c.combatant_type == "MONSTER"

    # Probar múltiples veces con RNG controlado
    from types import SimpleNamespace
    rng = random.Random(42)
    misses = 0
    for _ in range(100):
        ctx.rng = rng
        result = rasgo.defensa_ante_ataque(pj, enemigo, None, total=20, ca=15, ctx=ctx, rng=rng)
        if result and getattr(result, "resistencia", False):
            misses += 1

    # ~75% should miss
    assert 70 <= misses <= 80


def test_blink_50_miss_chance_mas_etereo():
    """Blink: 50% miss chance + etéreo."""
    pj = _pj_trickery(5)
    rasgo = _rasgo_trickery(pj)

    rasgo.blink_active = True
    rasgo.blink_rounds_left = 10

    ctx = ctx_simple([pj], round_=1, seed=42)
    enemigo = aliado(name="Enemigo")
    enemigo.combatant_type = "MONSTER"
    pj.is_hostile_to = lambda c: c.combatant_type == "MONSTER"

    from types import SimpleNamespace
    rng = random.Random(42)
    misses = 0

    # Sin etéreo: ~50% miss
    for _ in range(200):
        ctx.rng = rng
        result = rasgo.defensa_ante_ataque(pj, enemigo, None, total=20, ca=15, ctx=ctx, rng=rng)
        if result and getattr(result, "resistencia", False):
            misses += 1

    # Con 200 iteraciones, ~50% = 100, margen razonable
    assert 85 <= misses <= 115  # ~50% ± 15%

    # Con etéreo: 100% inmune
    rasgo.blink_ethereal = True
    result = rasgo.defensa_ante_ataque(pj, enemigo, None, total=20, ca=15, ctx=ctx, rng=rng)
    assert result and getattr(result, "resistencia", False)  # Inmune total


# ---------------------------------------------------------------------------
# 10) Errores de validación
# ---------------------------------------------------------------------------

def test_apply_trickery_requiere_nivel_3():
    """apply_trickery requiere nivel >= 3."""
    pj = pj_clerigo(level=2)
    with pytest.raises(ValueError, match="nivel >= 3"):
        apply_trickery(pj, level=2, lista=[])


def test_apply_trickery_requiere_cleric_base():
    """apply_trickery requiere Clérigo base aplicado."""
    from dnd_sim.model.combatant import PlayerCharacter
    pj = PlayerCharacter(name="Test", max_hp=30, ac=14, level=3, proficiency=2,
                         abilities=Abilities(str=10, dex=14, con=14, int=10, wis=16, cha=10))

    with pytest.raises(ValueError, match="Primero aplica la clase Clérigo"):
        apply_trickery(pj, level=3, lista=[])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
"""Tests del Peace Domain (Dominio de la Paz, TCoE 2021).

Cubre:
- Tabla PEACE_DOMAIN_SPELLS
- Implement of Peace (dato)
- Emboldening Bond (acción, vínculos, 1d4/turno)
- Balm of Peace (Canalizar Divinidad, reparto curación)
- Protective Bond (nivel 6: reacción redirige daño)
- Expansive Bond (nivel 17: rango 60ft + Resistencia)
- Potent Spellcasting (nivel 8: dato, conflictua con Divine Strike)
- Hechizos: Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity
"""

from __future__ import annotations

import pytest
from dnd_sim.core.abilities import Abilities
from dnd_sim.core.classes import PEACE_DOMAIN_SPELLS
from dnd_sim.model.attack import Attack
from dnd_sim.model.combatant import Combatant
from dnd_sim.rules.classes.cleric.subclasses.peace import (
    PeaceFeatures,
    apply_peace,
)
from dnd_sim.rules.conditions import Condition
from tests.helpers import contexto, pj_clerigo

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _pj_peace(level: int = 3, **kwargs):
    """Crea un PJ Clérigo con Peace Domain."""
    pj = pj_clerigo(level=level)
    apply_peace(pj, level=level, lista=[])
    return pj


def _monstruo_aliado(nombre: str, hp: int, max_hp: int):
    """Crea un aliado (mismo bando que PJ)."""
    c = Combatant(
        name=nombre,
        max_hp=max_hp,
        ac=12,
        abilities=Abilities(),
        attacks=[],
        combatant_type="PLAYER",
    )
    c.hp = hp
    c.hostile = False
    return c


def _enemigo(nombre: str = "Enemigo", hp: int = 50, ac: int = 12):
    """Crea un enemigo."""
    c = Combatant(
        name=nombre,
        max_hp=hp,
        ac=ac,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.hp = hp
    return c


def _get_peace_features(pj):
    """Obtiene el rasgo PeaceFeatures del PJ."""
    return next(t for t in pj.traits if isinstance(t, PeaceFeatures))


def _get_cleric_features(pj):
    """Obtiene el rasgo ClericFeatures del PJ."""
    return next(t for t in pj.traits if t.name == "Clérigo")


# ---------------------------------------------------------------------------
# 1) Tabla PEACE_DOMAIN_SPELLS
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "level,esperado",
    [
        (3, ["heroism", "sanctuary", "aid", "warding-bond"]),
        (5, ["beacon-of-hope", "warding-bond"]),
        (7, ["aura-of-purity", "greater-restoration"]),
        (9, ["greater-restoration"]),
    ],
)
def test_peace_domain_spells_tabla(level, esperado):
    """La tabla de hechizos de dominio coincide con TCoE 2021."""
    assert PEACE_DOMAIN_SPELLS[level] == esperado


# ---------------------------------------------------------------------------
# 2) Implement of Peace (dato, nivel 3)
# ---------------------------------------------------------------------------


def test_implement_of_peace_data_nivel_3():
    """Implement of Peace se registra como dato en nivel 3+."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    assert rasgo.implement_of_peace_data is True


def test_implement_of_peace_data_nivel_2_no():
    """Implement of Peace NO activo en nivel 2 (lanza ValueError)."""
    from dnd_sim.core.classes import CLERIC_SUBCLASS_LEVEL

    with pytest.raises(ValueError, match=f"Peace Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}"):
        _pj_peace(2)


# ---------------------------------------------------------------------------
# 3) Emboldening Bond (acción, nivel 3)
# ---------------------------------------------------------------------------


def test_emboldening_bond_sin_usos_cd_no_se_ofrece():
    """Sin usos de Canalizar Divinidad, Emboldening Bond no se ofrece."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 0
    aliado1 = _monstruo_aliado("Aliado1", 30, 30)
    aliado2 = _monstruo_aliado("Aliado2", 30, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    assert not rasgo.can_emboldening_bond(ctx, ctx.rng)


def test_emboldening_bond_sin_aliados_suficientes_no_se_ofrece():
    """Con menos de 2 aliados (solo el Clérigo), Emboldening Bond no se ofrece."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    # Solo el Clérigo, sin otros aliados
    ctx = contexto(pj, [pj, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    assert not rasgo.can_emboldening_bond(ctx, ctx.rng)


def test_emboldening_bond_forma_vinculos_hasta_pb_aliados():
    """Forma vínculos entre hasta PB aliados (nivel 3: PB=2 → 2 aliados total)."""
    pj = _pj_peace(3)  # PB = 2
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado1 = _monstruo_aliado("Aliado1", 30, 30)
    aliado2 = _monstruo_aliado("Aliado2", 30, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)

    # PB=2 en nivel 3 → máximo 2 aliados (incluido el Clérigo)
    # Con 3 candidatos (pj, aliado1, aliado2), solo se vinculan los primeros 2
    assert len(rasgo._emboldening_bonds) == 2
    assert rasgo._emboldening_bond_rounds_left == 100  # 10 minutos


def test_emboldening_bond_grant_attack_modifiers_1d4_una_vez_por_turno():
    """Emboldening Bond otorga 1d4 a ataques, una vez por turno por aliado."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    # Aplicar vínculo
    rasgo.apply_emboldening_bond(ctx, ctx.rng)

    # Mock mods object
    from types import SimpleNamespace

    mods = SimpleNamespace(attack_bonus_sources=[], dice_bonus=None)
    target = _enemigo()

    # Primera vez: debe añadir el bono (usar rng que siempre elige "si")
    class MockRng:
        def randrange(self, n):
            return n - 1  # siempre el último = "si"

        def randint(self, a, b):
            return b

    rng = MockRng()

    rasgo.grant_attack_modifiers_emboldening(mods, aliado, target, ctx, rng)
    assert "Emboldening Bond" in mods.attack_bonus_sources
    assert aliado.state.emboldening_bond_used_this_turn is True

    # Segunda vez en mismo turno: NO debe añadir
    mods2 = SimpleNamespace(attack_bonus_sources=[], dice_bonus=None)
    rasgo.grant_attack_modifiers_emboldening(mods2, aliado, target, ctx, rng)
    assert "Emboldening Bond" not in mods2.attack_bonus_sources


def test_emboldening_bond_grant_save_modifiers_1d4():
    """Emboldening Bond otorga 1d4 a salvaciones."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(save_bonus_sources=[], save_bonus=0)

    class MockRng:
        def randrange(self, n):
            return n - 1

        def randint(self, a, b):
            return b

    rng = MockRng()

    rasgo.grant_save_modifiers_emboldening(mods, aliado, "dex", None, ctx, rng)
    assert "Emboldening Bond" in mods.save_bonus_sources


def test_emboldening_bond_se_resetea_en_on_turn_start():
    """El flag 'una vez por turno' se reinicia al inicio del turno del aliado."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)
    aliado.state.emboldening_bond_used_this_turn = True

    # Simular inicio de turno del aliado
    rasgo.on_turn_start(aliado, ctx)

    assert aliado.state.emboldening_bond_used_this_turn is False


def test_emboldening_bond_dura_100_rondas():
    """Emboldening Bond dura 100 rondas (10 minutos)."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado1 = _monstruo_aliado("Aliado1", 30, 30)
    aliado2 = _monstruo_aliado("Aliado2", 30, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)
    # PB=2 → 2 aliados vinculados
    assert len(rasgo._emboldening_bonds) == 2
    assert rasgo._emboldening_bond_rounds_left == 100

    # Simular 100 turnos
    for _ in range(100):
        rasgo.on_any_turn_end(pj, ctx)

    assert rasgo._emboldening_bond_rounds_left == 0
    assert len(rasgo._emboldening_bonds) == 0


# ---------------------------------------------------------------------------
# 4) Balm of Peace (Canalizar Divinidad, nivel 3)
# ---------------------------------------------------------------------------


def test_balm_of_peace_sin_usos_cd_no_se_ofrece():
    """Sin usos de Canalizar Divinidad, Balm of Peace no se ofrece."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 0
    ctx = contexto(pj, [pj, _monstruo_aliado("Aliado", 30, 30), _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    assert not rasgo.can_balm_of_peace(ctx, ctx.rng)


def test_balm_of_peace_reparto_curacion_entre_aliados():
    """Balm of Peace reparte pool (2d6 + MOD + nivel) entre aliados vivos."""
    pj = _pj_peace(3)  # pool = 2d6 + MOD + 3
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 1
    aliado1 = _monstruo_aliado("Aliado1", 10, 30)
    aliado2 = _monstruo_aliado("Aliado2", 15, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    # Usar RNG controlado para pool predecible
    class MockRng:
        def randint(self, a, b):
            return 6  # 2d6 = 12

        def random(self):
            return 0.5

        def randrange(self, n):
            return 0

        def choice(self, seq):
            return seq[0]

    rng = MockRng()

    # pool = 12 + 3 (MOD SAB=3 para pj_clerigo) + 3 = 18
    # Reparto: 18 // 3 = 6 c/u
    # PJ está en max HP (30), no se cura más allá
    rasgo.apply_balm_of_peace(ctx, rng)

    assert aliado1.hp == 16  # 10 + 6
    assert aliado2.hp == 21  # 15 + 6
    assert pj.hp == 30  # PJ en max HP, no sube


def test_balm_of_peace_no_cura_mas_allá_de_max_hp():
    """Balm of Peace no cura más allá del máximo de PG."""
    pj = _pj_peace(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 1
    aliado = _monstruo_aliado("Aliado", 28, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    class MockRng:
        def randint(self, a, b):
            return 6

        def random(self):
            return 0.5

        def randrange(self, n):
            return 0

        def choice(self, seq):
            return seq[0]

    rng = MockRng()

    rasgo.apply_balm_of_peace(ctx, rng)
    assert aliado.hp == 30  # max_hp


# ---------------------------------------------------------------------------
# 5) Protective Bond (nivel 6)
# ---------------------------------------------------------------------------


def test_protective_bond_nivel_5_no_disponible():
    """Protective Bond no disponible en nivel 5."""
    pj = _pj_peace(5)
    rasgo = _get_peace_features(pj)
    assert rasgo.protective_bond_data is False


def test_protective_bond_nivel_6_disponible():
    """Protective Bond disponible en nivel 6+."""
    pj = _pj_peace(6)
    rasgo = _get_peace_features(pj)
    assert rasgo.protective_bond_data is True


def test_protective_bond_requiere_vinculo_activo():
    """Protective Bond solo funciona si hay vínculo Emboldening Bond activo."""
    pj = _pj_peace(6)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    # Sin vínculo activo
    assert not rasgo.can_protective_bond(aliado, _enemigo(), 10, ctx, ctx.rng)


def test_protective_bond_redirige_daño_a_clerigo():
    """Protective Bond redirige el daño al Clérigo (preferido)."""
    pj = _pj_peace(6)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    # Establecer vínculo
    rasgo.apply_emboldening_bond(ctx, ctx.rng)

    hp_pj_antes = pj.hp
    hp_aliado_antes = aliado.hp

    # Aliado recibe 10 daño, Clérigo lo redirige
    daño_original = 10
    daño_final = rasgo.apply_protective_bond(aliado, _enemigo(), daño_original, ctx, ctx.rng)

    # Daño original anulado (devuelve 0)
    assert daño_final == 0
    # Aliado no pierde PG
    assert aliado.hp == hp_aliado_antes
    # Clérigo recibe el daño
    assert pj.hp < hp_pj_antes
    # Reacción del Clérigo gastada
    assert pj.state.reaction_used is True


def test_protective_bond_usa_otro_vinculado_si_clerigo_sin_reaccion():
    """Si el Clérigo ya gastó reacción, usa otro aliado vinculado."""
    pj = _pj_peace(6)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado1 = _monstruo_aliado("Aliado1", 30, 30)
    aliado2 = _monstruo_aliado("Aliado2", 30, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)
    pj.state.reaction_used = True  # Clérigo sin reacción

    # Aliado1 recibe daño, Aliado2 debe recibirlo (es el único con reacción libre)
    hp_a1_antes = aliado1.hp
    hp_a2_antes = aliado2.hp

    daño_final = rasgo.apply_protective_bond(aliado1, _enemigo(), 10, ctx, ctx.rng)

    assert daño_final == 0
    assert aliado1.hp == hp_a1_antes
    assert aliado2.hp < hp_a2_antes
    assert aliado2.state.reaction_used is True


# ---------------------------------------------------------------------------
# 6) Expansive Bond (nivel 17)
# ---------------------------------------------------------------------------


def test_expansive_bond_nivel_16_no():
    """Expansive Bond NO activo en nivel 16."""
    pj = _pj_peace(16)
    rasgo = _get_peace_features(pj)
    assert rasgo.expansive_bond_data is False


def test_expansive_bond_nivel_17_da_resistencia():
    """Expansive Bond (nivel 17) da Resistencia al protector en Protective Bond."""
    pj = _pj_peace(17)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    rasgo.apply_emboldening_bond(ctx, ctx.rng)

    hp_pj_antes = pj.hp
    # Con Resistencia, daño 10 -> 5
    daño_final = rasgo.apply_protective_bond(aliado, _enemigo(), 10, ctx, ctx.rng)

    assert daño_final == 0
    assert pj.hp == hp_pj_antes - 5  # Resistencia = mitad


# ---------------------------------------------------------------------------
# 7) Potent Spellcasting (nivel 8, dato)
# ---------------------------------------------------------------------------


def test_potent_spellcasting_nivel_7_no():
    """Potent Spellcasting NO activo en nivel 7."""
    pj = _pj_peace(7)
    rasgo = _get_peace_features(pj)
    assert rasgo.potent_spellcasting_data is False


def test_potent_spellcasting_nivel_8_si():
    """Potent Spellcasting activo en nivel 8+."""
    pj = _pj_peace(8)
    rasgo = _get_peace_features(pj)
    assert rasgo.potent_spellcasting_data is True


# ---------------------------------------------------------------------------
# 8) Sanctuary (hechizo, bonus action)
# ---------------------------------------------------------------------------


def test_sanctuary_aplica_trait_al_objetivo():
    """Sanctuary aplica trait con ventaja en salvaciones y defensa ante ataques."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_sanctuary(aliado, ctx, ctx.rng)

    assert rasgo._sanctuary_target is aliado
    assert rasgo._sanctuary_rounds_left == 10
    assert aliado.has_sanctuary is True


def test_sanctuary_defensa_ante_ataque_save_sab_falla_ataque_falla():
    """Sanctuary: ataque contra protegido requiere save SAB; falla = ataque falla."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, aliado, enemigo], seed=1)

    rasgo.apply_sanctuary(aliado, ctx, ctx.rng)

    # Mock RNG que falla la save
    class MockRng:
        def randint(self, a, b):
            return 1  # save falla

        def randrange(self, n):
            return 0

    rng = MockRng()

    resultado = rasgo.defensa_ante_ataque_sanctuary(
        target=aliado, attacker=enemigo, rango=None, total=20, ca=12, ctx=ctx, rng=rng
    )

    assert resultado is not None
    assert getattr(resultado, "ataque_falla", False) is True


def test_sanctuary_defensa_ante_ataque_save_sab_pasa_ataque_normal():
    """Sanctuary: save SAB pasa = ataque procede normal."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, aliado, enemigo], seed=1)

    rasgo.apply_sanctuary(aliado, ctx, ctx.rng)

    class MockRng:
        def randint(self, a, b):
            return 20  # save pasa

        def randrange(self, n):
            return 0

    rng = MockRng()

    resultado = rasgo.defensa_ante_ataque_sanctuary(
        target=aliado, attacker=enemigo, rango=None, total=20, ca=12, ctx=ctx, rng=rng
    )

    assert resultado is None  # no intercepta


def test_sanctuary_no_afecta_ataques_de_aliados():
    """Sanctuary no intercepta ataques de aliados."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    otro_aliado = _monstruo_aliado("OtroAliado", 30, 30)
    otro_aliado.attacks = [Attack("Golpe", "1d6", "str", "melee")]
    ctx = contexto(pj, [pj, aliado, otro_aliado], seed=1)

    rasgo.apply_sanctuary(aliado, ctx, ctx.rng)

    resultado = rasgo.defensa_ante_ataque_sanctuary(
        target=aliado, attacker=otro_aliado, rango=None, total=20, ca=12, ctx=ctx, rng=ctx.rng
    )

    assert resultado is None


def test_sanctuary_grant_save_modifiers_ventaja():
    """Sanctuary da ventaja en salvaciones al objetivo."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_sanctuary(aliado, ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_sanctuary(mods, aliado, "dex", None, ctx)
    assert "Sanctuary" in mods.advantage_sources


# ---------------------------------------------------------------------------
# 9) Warding Bond (hechizo, action)
# ---------------------------------------------------------------------------


def test_warding_bond_aplica_trait():
    """Warding Bond aplica +1 CA, +1 salvaciones, Resistencia, daño reflejado."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_warding_bond(aliado, ctx, ctx.rng)

    assert rasgo._warding_bond_target is aliado
    assert rasgo._warding_bond_rounds_left == 600
    assert aliado.has_warding_bond is True


def test_warding_bond_grant_ac_modifiers_mas_1():
    """Warding Bond da +1 CA."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_warding_bond(aliado, ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(ac_bonus=0)
    rasgo.grant_ac_modifiers_warding_bond(mods, aliado, ctx)
    assert mods.ac_bonus == 1


def test_warding_bond_grant_save_modifiers_mas_1():
    """Warding Bond da +1 a salvaciones."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_warding_bond(aliado, ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(save_bonus=0, save_bonus_sources=[])
    rasgo.grant_save_modifiers_warding_bond(mods, aliado, "dex", None, ctx)
    assert mods.save_bonus == 1


def test_warding_bond_modify_incoming_damage_resistencia():
    """Warding Bond da Resistencia (mitad daño)."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_warding_bond(aliado, ctx, ctx.rng)

    daño = rasgo.modify_incoming_damage_warding_bond(10, "fire", aliado, _enemigo(), ctx)
    assert daño == 5  # mitad


def test_warding_bond_after_damage_taken_refleja_daño_al_clerigo():
    """Warding Bond: daño recibido por objetivo se refleja al Clérigo."""
    pj = _pj_peace(3)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_warding_bond(aliado, ctx, ctx.rng)

    hp_pj_antes = pj.hp
    # Simular que aliado recibió 10 daño (después de Resistencia = 5)
    rasgo.after_damage_taken_warding_bond(aliado, _enemigo(), 5, "fire", ctx, ctx.rng)

    # Clérigo recibe el mismo daño (5) sin Resistencia
    assert pj.hp == hp_pj_antes - 5


# ---------------------------------------------------------------------------
# 10) Beacon of Hope (hechizo, concentración)
# ---------------------------------------------------------------------------


def test_beacon_of_hope_activa_trait():
    """Beacon of Hope activa trait por 10 rondas."""
    pj = _pj_peace(5)
    rasgo = _get_peace_features(pj)
    ctx = contexto(pj, [pj, _monstruo_aliado("Aliado", 30, 30), _enemigo()], seed=1)

    rasgo.apply_beacon_of_hope(ctx, ctx.rng)

    assert rasgo._beacon_of_hope_active is True
    assert rasgo._beacon_of_hope_rounds_left == 10
    assert pj.beacon_of_hope_active is True


def test_beacon_of_hope_grant_save_modifiers_ventaja_sab_y_muerte():
    """Beacon of Hope da ventaja en salvaciones SAB y tiradas de muerte."""
    pj = _pj_peace(5)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_beacon_of_hope(ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_beacon(mods, aliado, "wis", None, ctx)
    assert "Beacon of Hope" in mods.advantage_sources

    mods2 = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_beacon(mods2, aliado, "con", "death_save", ctx)
    assert "Beacon of Hope" in mods2.advantage_sources

    # NO da ventaja en otras salvaciones
    mods3 = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_beacon(mods3, aliado, "dex", None, ctx)
    assert "Beacon of Hope" not in mods3.advantage_sources


def test_beacon_of_hope_solo_aliados_en_rango():
    """Beacon of Hope solo afecta a aliados (no enemigos)."""
    pj = _pj_peace(5)
    rasgo = _get_peace_features(pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    rasgo.apply_beacon_of_hope(ctx, ctx.rng)

    from types import SimpleNamespace

    mods = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_beacon(mods, enemigo, "wis", None, ctx)
    assert "Beacon of Hope" not in mods.advantage_sources


# ---------------------------------------------------------------------------
# 11) Aura of Purity (hechizo, concentración)
# ---------------------------------------------------------------------------


def test_aura_of_purity_activa_trait():
    """Aura of Purity activa trait por 10 rondas."""
    pj = _pj_peace(7)
    rasgo = _get_peace_features(pj)
    ctx = contexto(pj, [pj, _monstruo_aliado("Aliado", 30, 30), _enemigo()], seed=1)

    rasgo.apply_aura_of_purity(ctx, ctx.rng)

    assert rasgo._aura_of_purity_active is True
    assert rasgo._aura_of_purity_rounds_left == 10
    assert pj.aura_of_purity_active is True


def test_aura_of_purity_grant_save_modifiers_ventaja_vs_condiciones():
    """Aura of Purity da ventaja en salvaciones vs condiciones específicas."""
    pj = _pj_peace(7)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_aura_of_purity(ctx, ctx.rng)

    from types import SimpleNamespace

    for cond in ["poisoned", "paralyzed", "stunned", "unconscious", "charmed", "frightened"]:
        mods = SimpleNamespace(advantage_sources=[])
        rasgo.grant_save_modifiers_aura(mods, aliado, "wis", cond, ctx)
        assert "Aura of Purity" in mods.advantage_sources, f"Falta ventaja vs {cond}"

    # NO da ventaja en otras
    mods = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_aura(mods, aliado, "dex", "exhaustion", ctx)
    assert "Aura of Purity" not in mods.advantage_sources


def test_aura_of_purity_modify_incoming_damage_resistencia_veneno():
    """Aura of Purity da Resistencia a daño de veneno."""
    pj = _pj_peace(7)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_aura_of_purity(ctx, ctx.rng)

    daño = rasgo.modify_incoming_damage_aura(10, "poison", aliado, _enemigo(), ctx)
    assert daño == 5  # mitad

    # NO da Resistencia a otros tipos
    daño2 = rasgo.modify_incoming_damage_aura(10, "fire", aliado, _enemigo(), ctx)
    assert daño2 == 10


def test_aura_of_purity_blocks_condition_envenenado():
    """Aura of Purity da Inmunidad a Envenenado (Poisoned)."""
    pj = _pj_peace(7)
    rasgo = _get_peace_features(pj)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)

    rasgo.apply_aura_of_purity(ctx, ctx.rng)

    # El trait tiene blocks_condition
    for trait in aliado.traits:
        if hasattr(trait, "blocks_condition"):
            assert trait.blocks_condition(Condition.POISONED, ctx) is True


# ---------------------------------------------------------------------------
# 12) Integración: hooks encadenados en apply_peace
# ---------------------------------------------------------------------------


def test_apply_peace_encadena_hooks():
    """apply_peace encadena todos los hooks en ClericFeatures."""
    pj = _pj_peace(17)
    rasgo_base = _get_cleric_features(pj)
    _get_peace_features(pj)

    # Verificar que los hooks están encadenados
    assert rasgo_base.grant_attack_modifiers is not None
    assert rasgo_base.grant_save_modifiers is not None
    assert rasgo_base.defensa_ante_ataque is not None
    assert rasgo_base.grant_ac_modifiers is not None
    assert rasgo_base.modify_incoming_damage is not None
    assert rasgo_base.after_damage_taken is not None


# ---------------------------------------------------------------------------
# 13) Domain spells se añaden al caster
# ---------------------------------------------------------------------------


def test_peace_domain_spells_se_añaden_al_caster():
    """Los domain spells se añaden a preparados (no cuentan contra límite)."""
    from dnd_sim.rules.spells import Spell

    pj = pj_clerigo(level=3)

    # Crear lista mock con hechizos de Peace Domain (el parser los filtra como utility)
    mock_peace_spells = [
        Spell(name="Heroism", index="heroism", level=1, school="enchantment"),
        Spell(name="Sanctuary", index="sanctuary", level=1, school="abjuration"),
        Spell(name="Aid", index="aid", level=2, school="abjuration"),
        Spell(name="Warding Bond", index="warding-bond", level=2, school="abjuration"),
        Spell(name="Beacon of Hope", index="beacon-of-hope", level=3, school="abjuration"),
        Spell(name="Aura of Purity", index="aura-of-purity", level=4, school="abjuration"),
    ]
    # Simular que están en la lista de clase del clérigo
    lista_clerigo = mock_peace_spells
    apply_peace(pj, level=3, lista=lista_clerigo)

    # Verificar que heroism, sanctuary, aid, warding-bond están en preparados
    indices_preparados = {s.index for s in pj.spellcasting_pc.preparados}
    assert "heroism" in indices_preparados
    assert "sanctuary" in indices_preparados
    assert "aid" in indices_preparados
    assert "warding-bond" in indices_preparados


# ---------------------------------------------------------------------------
# 14) Reset limpia estado
# ---------------------------------------------------------------------------


def test_peace_reset_limpia_estado():
    """reset() limpia todo el estado del Peace Domain."""
    pj = _pj_peace(17)
    rasgo_base = _get_cleric_features(pj)
    rasgo_base.channel_divinity_current = 2
    aliado1 = _monstruo_aliado("Aliado1", 30, 30)
    aliado2 = _monstruo_aliado("Aliado2", 30, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = _get_peace_features(pj)

    # Aplicar todo
    rasgo.apply_emboldening_bond(ctx, ctx.rng)
    rasgo.apply_sanctuary(aliado1, ctx, ctx.rng)
    rasgo.apply_warding_bond(aliado2, ctx, ctx.rng)
    rasgo.apply_beacon_of_hope(ctx, ctx.rng)
    rasgo.apply_aura_of_purity(ctx, ctx.rng)

    # Reset
    rasgo.reset()

    assert len(rasgo._emboldening_bonds) == 0
    assert rasgo._emboldening_bond_rounds_left == 0
    assert rasgo._sanctuary_target is None
    assert rasgo._sanctuary_rounds_left == 0
    assert rasgo._warding_bond_target is None
    assert rasgo._warding_bond_rounds_left == 0
    assert rasgo._beacon_of_hope_active is False
    assert rasgo._beacon_of_hope_rounds_left == 0
    assert rasgo._aura_of_purity_active is False
    assert rasgo._aura_of_purity_rounds_left == 0


# ---------------------------------------------------------------------------
# 15) Divine Strike (nivel 8): radiante/necrótico (base)
# ---------------------------------------------------------------------------


def test_divine_strike_damage_types_peace_domain():
    """Peace Domain: Divine Strike usa radiante/necrótico (base, no override)."""
    pj = _pj_peace(8)
    rasgo_base = _get_cleric_features(pj)

    # Verificar que divine_strike_damage_types es el base (necrótico/radiante)
    expected = (("necrotic", "necrótico"), ("radiant", "radiante"))
    assert rasgo_base.divine_strike_damage_types == expected

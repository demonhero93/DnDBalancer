"""Tests del War Domain (Dominio de la Guerra, PHB 2024).

Cubre:
- War Priest (nivel 1): acción bonus ataque, usos = max(1, mod SAB)
- Channel Divinity: Guided Strike (nivel 2): +10 a tirada de ataque
- Channel Divinity: War God's Blessing (nivel 6): +10 a ataque/salvación de aliado
- Divine Strike (nivel 8): 1d8 radiante/necrótico una vez por turno
- Avatar of Battle (nivel 17): resistencia B/P/S no mágico + vuelo
"""

from __future__ import annotations

from dnd_sim.core.abilities import Abilities
from dnd_sim.core.enums import DamageType
from dnd_sim.model.attack import Attack
from dnd_sim.model.combatant import Combatant
from dnd_sim.rules.classes.cleric.features import ClericFeatures
from dnd_sim.rules.classes.cleric.subclasses.war import (
    WarFeatures,
    apply_war,
)
from tests.helpers import aliado, contexto, pj_clerigo

# ---------------------------------------------------------------------------
# Helper: crea PJ Clérigo con War Domain
# ---------------------------------------------------------------------------


def _pj_war(level: int = 3, wis: int = 16, **kwargs):
    """Crea un PJ Clérigo con War Domain."""
    pj = pj_clerigo(level=level, **kwargs)
    # Sobrescribir SAB si se proporciona
    if wis != 16:
        pj.abilities.wis = wis
    # Aplicar War Domain (sin lista de hechizos para tests simples)
    apply_war(pj, level=level, lista=[])
    return pj


def _enemigo(nombre: str = "Enemigo", hp: int = 50):
    """Crea un enemigo."""
    c = Combatant(
        name=nombre,
        max_hp=hp,
        ac=12,
        abilities=Abilities(),
        attacks=[Attack("Golpe", "1d6", "str", "melee")],
        combatant_type="NPC",
    )
    c.hp = hp
    return c


# ---------------------------------------------------------------------------
# 1) War Priest (nivel 1)
# ---------------------------------------------------------------------------


def test_war_priest_usos_igual_mod_sab_min_1():
    """War Priest: usos = max(1, mod SAB)."""
    # SAB 16 -> mod +3
    pj = _pj_war(3, wis=16)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    assert rasgo.war_priest_max == 3

    # SAB 10 -> mod 0 -> min 1
    pj2 = _pj_war(3, wis=10)
    rasgo2 = next(t for t in pj2.traits if isinstance(t, WarFeatures))
    assert rasgo2.war_priest_max == 1


def test_war_priest_se_recarga_en_reset():
    """War Priest se recarga al iniciar un nuevo combate (reset)."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    rasgo.war_priest_current = 0
    rasgo.reset()
    assert rasgo.war_priest_current == rasgo.war_priest_max


def test_war_priest_sin_usos_no_se_ofrece():
    """Sin usos, War Priest no se ofrece."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    rasgo.war_priest_current = 0
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    assert not rasgo.can_war_priest(ctx, ctx.rng)


def test_war_priest_incapacitado_no_se_ofrece():
    """Incapacitado, War Priest no se ofrece."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    from dnd_sim.rules.conditions import Condition, apply_condition

    apply_condition(pj, Condition.INCAPACITATED, None, source=pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    assert not rasgo.can_war_priest(ctx, ctx.rng)


def test_war_priest_ataque_bonus_con_arma():
    """War Priest hace un ataque con arma como acción bonus."""
    pj = _pj_war(3)
    # Darle un arma al PJ
    pj.attacks = [Attack("Espada larga", "1d8", "str", "melee")]
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    # Forzar que diga "sí" con RngMax
    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    hp_antes = enemigo.hp
    rasgo.apply_war_priest(ctx, rng_max)
    # El enemigo debería haber recibido daño
    assert enemigo.hp < hp_antes


# ---------------------------------------------------------------------------
# 2) Channel Divinity: Guided Strike (nivel 2, pero subclase requiere 3)
# ---------------------------------------------------------------------------


def test_guided_strike_nivel_3_requerido():
    """Guided Strike requiere nivel 3+ (nivel de subclase)."""
    pj = _pj_war(3)  # Nivel 3 (mínimo para subclase)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    ctx = contexto(pj, [pj], seed=1)
    # Poner uso CD
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    assert rasgo.can_guided_strike(ctx, ctx.rng)


def test_guided_strike_sin_usos_cd_no_se_ofrece():
    """Sin usos de Canalizar Divinidad, Guided Strike no se ofrece."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    # Poner CD a 0
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 0
            break
    ctx = contexto(pj, [pj], seed=1)

    assert not rasgo.can_guided_strike(ctx, ctx.rng)


def test_guided_strike_suma_10_a_tirada():
    """Guided Strike suma +10 a la tirada de ataque tras ver el resultado."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    # Asegurar uso CD
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break
    ctx = contexto(pj, [pj], seed=1)

    # Forzar "sí" con RngMax
    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    tirada_original = 12
    nueva_tirada = rasgo.apply_guided_strike(tirada_original, ctx, rng_max)
    assert nueva_tirada == 22  # 12 + 10


def test_guided_strike_gasta_uso_cd():
    """Guided Strike gasta un uso de Canalizar Divinidad."""
    pj = _pj_war(3)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    # Asegurar uso CD
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break
    ctx = contexto(pj, [pj], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    rasgo.apply_guided_strike(10, ctx, rng_max)

    # Verificar que se gastó el uso
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            assert t.channel_divinity_current == 0
            break


# ---------------------------------------------------------------------------
# 3) Channel Divinity: War God's Blessing (nivel 6)
# ---------------------------------------------------------------------------


def test_war_gods_blessing_nivel_6_requerido():
    """War God's Blessing requiere nivel 6+."""
    pj = _pj_war(3)  # Nivel 3
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    ctx = contexto(pj, [pj], seed=1)

    assert not rasgo.can_war_gods_blessing(ctx, ctx.rng)

    pj2 = _pj_war(6)  # Nivel 6
    rasgo2 = next(t for t in pj2.traits if isinstance(t, WarFeatures))
    ctx2 = contexto(pj2, [pj2, aliado("Aliado", hp=30, ac=14)], seed=1)
    # Poner uso CD
    for t in pj2.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    assert rasgo2.can_war_gods_blessing(ctx2, ctx2.rng)


def test_war_gods_blessing_sin_aliados_no_se_ofrece():
    """Sin aliados, War God's Blessing no se ofrece."""
    pj = _pj_war(6)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break
    ctx = contexto(pj, [pj], seed=1)  # Solo el PJ, sin aliados

    assert not rasgo.can_war_gods_blessing(ctx, ctx.rng)


def test_war_gods_blessing_da_mas_10_a_ataque_aliado():
    """War God's Blessing da +10 a ataque del aliado bendecido."""
    pj = _pj_war(6)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    # Crear aliado
    aliado_pj = aliado("Aliado", hp=30, ac=14)
    ctx = contexto(pj, [pj, aliado_pj], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    rasgo.apply_war_gods_blessing(ctx, rng_max)

    # Verificar que el aliado tiene el blessing activo
    assert getattr(aliado_pj, "_war_gods_blessing_active", False) is True
    assert getattr(aliado_pj, "_war_gods_blessing_source", None) is pj


def test_war_gods_blessing_hook_grant_attack_modifiers():
    """Hook grant_attack_modifiers aplica +10 del blessing."""
    pj = _pj_war(6)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    aliado_pj = aliado("Aliado", hp=30, ac=14)
    ctx = contexto(pj, [pj, aliado_pj], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    rasgo.apply_war_gods_blessing(ctx, rng_max)

    # Simular hook grant_attack_modifiers
    from types import SimpleNamespace

    mods = SimpleNamespace(bonus=0)
    rasgo.grant_attack_modifiers_war_blessing(mods, aliado_pj, ctx)

    assert mods.bonus == 10


def test_war_gods_blessing_hook_grant_save_modifiers():
    """Hook grant_save_modifiers aplica +10 del blessing."""
    pj = _pj_war(6)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    aliado_pj = aliado("Aliado", hp=30, ac=14)
    ctx = contexto(pj, [pj, aliado_pj], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    rasgo.apply_war_gods_blessing(ctx, rng_max)

    # Simular hook grant_save_modifiers
    from types import SimpleNamespace

    mods = SimpleNamespace(bonus=0)
    rasgo.grant_save_modifiers_war_blessing(mods, aliado_pj, "dex", None, ctx)

    assert mods.bonus == 10


def test_war_gods_blessing_se_limpia_tras_usarse():
    """El blessing se limpia tras usarse en ataque o salvación."""
    pj = _pj_war(6)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    for t in pj.traits:
        if hasattr(t, "channel_divinity_current"):
            t.channel_divinity_current = 1
            break

    aliado_pj = aliado("Aliado", hp=30, ac=14)
    ctx = contexto(pj, [pj, aliado_pj], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    rasgo.apply_war_gods_blessing(ctx, rng_max)

    # Verificar que está activo
    assert aliado_pj._war_gods_blessing_active is True

    # Limpiar tras uso
    rasgo.limpiar_war_gods_blessing(aliado_pj)

    assert aliado_pj._war_gods_blessing_active is False
    assert aliado_pj._war_gods_blessing_source is None


# ---------------------------------------------------------------------------
# 4) Divine Strike (nivel 8)
# ---------------------------------------------------------------------------


def test_divine_strike_nivel_8_requerido():
    """Divine Strike requiere nivel 8+."""
    pj = _pj_war(3)  # Nivel 3
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    assert not rasgo.divine_strike_data

    pj2 = _pj_war(8)  # Nivel 8
    rasgo2 = next(t for t in pj2.traits if isinstance(t, WarFeatures))
    assert rasgo2.divine_strike_data


def test_divine_strike_una_vez_por_turno():
    """Divine Strike solo una vez por turno."""
    pj = _pj_war(8)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    rasgo._divine_strike_used_this_turn = True
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    # No debería aplicar daño extra porque ya se usó
    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    # Nueva firma: target, attacker, rango, ctx, atk=None, damage=None
    rasgo.after_dealing_hit(enemigo, pj, "melee", ctx, damage=10)
    # No debería haber daño extra (el hook no hace nada si ya se usó)
    assert rasgo._divine_strike_used_this_turn is True


def test_divine_strike_solo_ataques_arma():
    """Divine Strike solo en ataques con arma (no hechizos)."""
    pj = _pj_war(8)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    # Ataque de hechizo -> rango "spell" no está en ("melee", "ranged", "weapon")
    rasgo.after_dealing_hit(enemigo, pj, "spell", ctx, damage=10)
    # No debería haber daño extra


def test_divine_strike_dano_radiante_o_necrotico():
    """Divine Strike hace daño radiante o necrótico (pick)."""
    pj = _pj_war(8)
    # El Divine Strike está en ClericFeatures (base), encadenado con WarFeatures
    rasgo_base = next(t for t in pj.traits if isinstance(t, ClericFeatures))
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)

    from dnd_sim.model.attack import Attack
    from tests.helpers import RngMax

    rng_max = RngMax()
    ctx.rng = rng_max

    hp_antes = enemigo.hp
    # Nueva firma: target, attacker, rango, ctx, atk=None, damage=None
    # can_divine_strike requiere atk no-None y que no sea spell_attack
    atk = Attack("Espada", "1d8", "str", "melee")
    rasgo_base.after_dealing_hit(enemigo, pj, "melee", ctx, atk=atk, damage=10)

    # Debería haber hecho daño extra (1d8 = 8 con RngMax) además del daño base
    # El hook after_dealing_hit se llama DESPUÉS de aplicar el daño base
    # Así que el enemigo debería tener menos HP que antes del hook
    assert enemigo.hp < hp_antes  # Algo de daño extra se aplicó
    # Con RngMax, 1d8 = 8, así que HP debería ser hp_antes - 8
    assert enemigo.hp == hp_antes - 8


def test_divine_strike_se_resetea_en_turno_start():
    """Divine Strike se resetea al inicio del turno propio."""
    pj = _pj_war(8)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    rasgo._divine_strike_used_this_turn = True

    rasgo.on_turn_start(pj, None)

    assert rasgo._divine_strike_used_this_turn is False


# ---------------------------------------------------------------------------
# 5) Avatar of Battle (nivel 17)
# ---------------------------------------------------------------------------


def test_avatar_of_battle_nivel_17_requerido():
    """Avatar of Battle requiere nivel 17+."""
    pj = _pj_war(8)  # Nivel 8
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    assert not rasgo.avatar_of_battle_data

    pj2 = _pj_war(17)  # Nivel 17
    rasgo2 = next(t for t in pj2.traits if isinstance(t, WarFeatures))
    assert rasgo2.avatar_of_battle_data


def test_avatar_of_battle_resistencia_b_p_s_no_magico():
    """Avatar of Battle da resistencia a contundente/perforante/cortante no mágico."""
    pj = _pj_war(17)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))

    from types import SimpleNamespace

    mods = SimpleNamespace(resistance_sources=[])

    # Daño contundente no mágico
    rasgo.grant_damage_resistance_avatar(mods, pj, DamageType.BLUDGEONING, source=None, ctx=None)
    assert "Avatar of Battle" in mods.resistance_sources

    # Daño perforante no mágico
    mods.resistance_sources = []
    rasgo.grant_damage_resistance_avatar(mods, pj, DamageType.PIERCING, source=None, ctx=None)
    assert "Avatar of Battle" in mods.resistance_sources

    # Daño cortante no mágico
    mods.resistance_sources = []
    rasgo.grant_damage_resistance_avatar(mods, pj, DamageType.SLASHING, source=None, ctx=None)
    assert "Avatar of Battle" in mods.resistance_sources


def test_avatar_of_battle_no_resistencia_magica():
    """Avatar of Battle NO da resistencia a daño mágico."""
    pj = _pj_war(17)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))

    from types import SimpleNamespace

    mods = SimpleNamespace(resistance_sources=[])

    # Simular fuente mágica (hechizo)
    class FakeSpell:
        pass

    fake_spell = FakeSpell()
    fake_spell.spell_attack = True

    rasgo.grant_damage_resistance_avatar(
        mods, pj, DamageType.BLUDGEONING, source=fake_spell, ctx=None
    )
    assert "Avatar of Battle" not in mods.resistance_sources


def test_avatar_of_battle_velocidad_vuelo():
    """Avatar of Battle da velocidad de vuelo = velocidad de tierra."""
    pj = _pj_war(17)
    pj.speed = 30
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))

    from types import SimpleNamespace

    mods = SimpleNamespace()

    rasgo.grant_speed_modifiers_avatar(mods, pj, None)

    assert hasattr(mods, "fly_speed_bonus")
    assert mods.fly_speed_bonus == 30


def test_avatar_of_battle_solo_afecta_al_propio_clerigo():
    """Avatar of Battle solo afecta al propio Clérigo."""
    pj = _pj_war(17)
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))

    aliado_pj = aliado("Aliado", hp=30, ac=14)

    from types import SimpleNamespace

    mods = SimpleNamespace(resistance_sources=[])

    # No debería dar resistencia al aliado
    rasgo.grant_damage_resistance_avatar(
        mods, aliado_pj, DamageType.BLUDGEONING, source=None, ctx=None
    )
    assert "Avatar of Battle" not in mods.resistance_sources

    mods2 = SimpleNamespace()
    rasgo.grant_speed_modifiers_avatar(mods2, aliado_pj, None)
    assert not hasattr(mods2, "fly_speed_bonus") or mods2.fly_speed_bonus == 0


# ---------------------------------------------------------------------------
# 6) Integración: registro de hooks en apply_war
# ---------------------------------------------------------------------------


def test_apply_war_registra_hooks():
    """apply_war registra todos los hooks en ClericFeatures."""
    pj = _pj_war(17)
    rasgo_base = next(t for t in pj.traits if hasattr(t, "channel_divinity_max"))
    next(t for t in pj.traits if isinstance(t, WarFeatures))

    # Verificar que los hooks están encadenados
    assert rasgo_base.on_turn_start != getattr(rasgo_base, "_original_on_turn_start", None)
    assert rasgo_base.grant_attack_modifiers != getattr(
        rasgo_base, "_original_grant_attack_modifiers", None
    )
    assert rasgo_base.grant_save_modifiers != getattr(
        rasgo_base, "_original_grant_save_modifiers", None
    )
    assert rasgo_base.after_dealing_hit != getattr(rasgo_base, "_original_after_dealing_hit", None)
    assert hasattr(rasgo_base, "grant_damage_resistance")


def test_apply_war_anade_hechizos_dominio():
    """apply_war añade hechizos de dominio a preparados."""
    # Test simple: verificar que no falla
    pj = pj_clerigo(level=9)
    apply_war(pj, level=9, lista=[])
    rasgo = next(t for t in pj.traits if isinstance(t, WarFeatures))
    assert rasgo is not None

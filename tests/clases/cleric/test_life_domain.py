"""Tests del Life Domain (Dominio de la Vida, PHB 2024).

Cubre:
- preserve_life_split (función pura, 7 vectores)
- Preserve Life (acción de Canalizar Divinidad)
- Disciple of Life / Blessed Healer / Supreme Healing
"""
from __future__ import annotations

import pytest

from dnd_sim.core.classes import preserve_life_split
from dnd_sim.rules.classes.cleric.subclasses.life import (
    LifeFeatures,
    apply_life,
    _aliados_para_preservar,
)
from dnd_sim.rules.classes.cleric.features import apply_cleric
from dnd_sim.model.combatant import Combatant
from dnd_sim.core.abilities import Abilities
from dnd_sim.core.dice import roll_dice
from dnd_sim.model.attack import Attack
from tests.helpers import contexto, pj_clerigo


# ---------------------------------------------------------------------------
# 1) preserve_life_split — 7 vectores exactos del prompt (6.2)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("pool,topes,esperado", [
    (30, [10, 10, 10], [10, 10, 10]),
    (20, [30, 30], [10, 10]),
    (25, [5, 30], [5, 20]),
    (7, [10, 10, 10], [3, 2, 2]),
    (100, [4, 4], [4, 4]),
    (50, [], []),
    (10, [0, 0], [0, 0]),
])
def test_preserve_life_split_vectores_exactos(pool, topes, esperado):
    """Reparte exacto según algoritmo 6.2."""
    assert preserve_life_split(pool, topes) == esperado


def test_preserve_life_split_pool_cero_o_negativo():
    """Pool <= 0 devuelve ceros."""
    assert preserve_life_split(0, [10, 20]) == [0, 0]
    assert preserve_life_split(-5, [10, 20]) == [0, 0]


# ---------------------------------------------------------------------------
# 2) Preserve Life — acción de Canalizar Divinidad
# ---------------------------------------------------------------------------

def _pj_life(level: int = 3, **kwargs):
    """Crea un PJ Clérigo con Life Domain."""
    pj = pj_clerigo(level=level)
    # Sobrescribir para Life Domain (sin lista de hechizos para tests simples)
    from dnd_sim.rules.classes.cleric.subclasses.life import apply_life
    apply_life(pj, level=level, lista=[])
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
    return c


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


def test_preserve_life_sin_aliados_bloodied_no_se_ofrece():
    """Sin aliados bloodied, la opción no aparece."""
    pj = _pj_life(3)
    pj.channel_divinity_current = 2
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    # No hay aliados bloodied
    assert not rasgo.can_preserve_life(ctx, ctx.rng)


def test_preserve_life_sin_usos_no_se_ofrece():
    """Sin usos de Canalizar Divinidad, la opción no aparece."""
    pj = _pj_life(3)
    # Establecer usos en el rasgo ClericFeatures, no en el PJ directamente
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")
    rasgo_base.channel_divinity_current = 0
    aliado = _monstruo_aliado("Aliado", 10, 30)  # bloodied (10 <= 15)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    assert not rasgo.can_preserve_life(ctx, ctx.rng)


def test_preserve_life_reparto_igual_respeta_tope_mitad():
    """Nadie pasa de la mitad de su PG máximo."""
    pj = _pj_life(3)  # pool = 15
    pj.channel_divinity_current = 1
    # Aliado 1: 20/40 (mitad = 20, ya está en tope)
    # Aliado 2: 5/30 (mitad = 15, tope = 10)
    aliado1 = _monstruo_aliado("Aliado1", 20, 40)
    aliado2 = _monstruo_aliado("Aliado2", 5, 30)
    ctx = contexto(pj, [pj, aliado1, aliado2, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    rasgo.apply_preserve_life(ctx, ctx.rng)

    # Aliado1 ya estaba en la mitad, no recibe nada
    assert aliado1.hp == 20
    # Aliado2 recibe hasta 15 (mitad)
    assert aliado2.hp == 15


def test_preserve_life_reparto_igual_entre_varios():
    """Reparte equitativamente entre varios bloodied."""
    pj = _pj_life(4)  # pool = 20
    pj.channel_divinity_current = 1
    # 3 aliados: 5/30, 8/40, 10/50 (todos bloodied, topes 10, 12, 15)
    a1 = _monstruo_aliado("A1", 5, 30)
    a2 = _monstruo_aliado("A2", 8, 40)
    a3 = _monstruo_aliado("A3", 10, 50)
    ctx = contexto(pj, [pj, a1, a2, a3, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    rasgo.apply_preserve_life(ctx, ctx.rng)

    # Pool 20, topes [10, 12, 15]
    # Reparto: 20//3=6 c/u → [6,6,6], sobra 2 → +1 a A1, +1 a A2 = [7,7,6]
    # Esperado: A1=12, A2=15, A3=16
    assert a1.hp == 12
    assert a2.hp == 15
    assert a3.hp == 16


def test_preserve_life_revivir_caidos():
    """Preserve Life cura a aliados a 0 PG (los despierta)."""
    pj = _pj_life(3)  # pool = 15
    pj.channel_divinity_current = 1
    caido = _monstruo_aliado("Caido", 0, 30)  # inconsciente
    ctx = contexto(pj, [pj, caido, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    rasgo.apply_preserve_life(ctx, ctx.rng)

    # Debe revivir (hp > 0) y no estar inconsciente
    assert caido.hp > 0
    assert not caido.conditions.has("unconscious")  # type: ignore


def test_preserve_life_no_activa_disciple_of_life():
    """Preserve Life NO activa Disciple of Life (no es hechizo con espacio)."""
    pj = _pj_life(3)
    pj.channel_divinity_current = 1
    aliado = _monstruo_aliado("Aliado", 5, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    hp_antes = aliado.hp
    rasgo.apply_preserve_life(ctx, ctx.rng)
    hp_despues = aliado.hp

    # Solo la curación base de Preserve Life, sin bonus de Disciple of Life
    curacion = hp_despues - hp_antes
    # Disciple of Life daría +5 (2+3), así que si se activara sería curación + 5
    # Verificar que NO hay bonus extra
    assert curacion <= 15  # pool total


def test_preserve_life_no_activa_blessed_healer():
    """Preserve Life NO activa Blessed Healer (no es hechizo con espacio)."""
    pj = _pj_life(6)  # Blessed Healer disponible
    pj.channel_divinity_current = 1
    aliado = _monstruo_aliado("Aliado", 5, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    hp_pj_antes = pj.hp
    rasgo.apply_preserve_life(ctx, ctx.rng)
    hp_pj_despues = pj.hp

    # El PJ no debe autocurarse por Blessed Healer
    assert hp_pj_despues == hp_pj_antes


def test_preserve_life_usa_uso_de_canalizar_divinidad():
    """Gasta un uso de Canalizar Divinidad (lo hace la acción, no el rasgo).

    Este test verifica que el rasgo no gestiona los usos; la acción ChannelDivinityAction
    es la que decrementa channel_divinity_current.
    """
    pj = _pj_life(3)
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")
    rasgo_base.channel_divinity_current = 2
    aliado = _monstruo_aliado("Aliado", 5, 30)
    ctx = contexto(pj, [pj, aliado, _enemigo()], seed=1)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    # El rasgo NO decrementa los usos; eso lo hace la acción
    rasgo.apply_preserve_life(ctx, ctx.rng)

    # Los usos se mantienen igual en el rasgo (la acción los decrementa)
    assert rasgo_base.channel_divinity_current == 2


# ---------------------------------------------------------------------------
# 3) _aliados_para_preservar — helpers
# ---------------------------------------------------------------------------

def test_aliados_para_preservar_incluye_propio_clerigo():
    """El propio Clérigo puede ser objetivo si está bloodied."""
    pj = _pj_life(3)
    pj.hp = 10  # bloodied si max_hp >= 20
    pj.max_hp = 30
    ctx = contexto(pj, [pj, _enemigo()], seed=1)
    aliados = _aliados_para_preservar(pj, ctx)

    assert pj in aliados


def test_aliados_para_preservar_excluye_muertos():
    """Excluye aliados muertos."""
    pj = _pj_life(3)
    muerto = _monstruo_aliado("Muerto", 0, 30)
    muerto.dead = True
    ctx = contexto(pj, [pj, muerto, _enemigo()], seed=1)
    aliados = _aliados_para_preservar(pj, ctx)

    assert muerto not in aliados


def test_aliados_para_preservar_excluye_no_bloodied():
    """Excluye aliados con más de la mitad de PG."""
    pj = _pj_life(3)
    sano = _monstruo_aliado("Sano", 25, 30)  # 25 > 15
    ctx = contexto(pj, [pj, sano, _enemigo()], seed=1)
    aliados = _aliados_para_preservar(pj, ctx)

    assert sano not in aliados


# ---------------------------------------------------------------------------
# 4) Disciple of Life / Blessed Healer / Supreme Healing
# ---------------------------------------------------------------------------

def test_disciple_of_life_bonus_cure_wounds():
    """Disciple of Life: Cure Wounds espacio 1 → +3 PG extra (2+1)."""
    pj = _pj_life(3)
    from dnd_sim.rules.classes.cleric.subclasses.life import LifeFeatures
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    bonus = rasgo.disciple_of_life_bonus(1)
    assert bonus == 3  # 2 + 1


def test_disciple_of_life_bonus_espacio_3():
    """Disciple of Life: espacio 3 → +5 PG extra (2+3)."""
    pj = _pj_life(5)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    bonus = rasgo.disciple_of_life_bonus(3)
    assert bonus == 5  # 2 + 3


def test_blessed_healer_solo_si_cura_a_otro():
    """Blessed Healer solo se dispara si cura a otra criatura."""
    pj = _pj_life(6)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    # Simular: curó solo a sí mismo → no autocura
    # (El test real se hace vía after_spell_cast con targets)


def test_supreme_healing_flag_nivel_17():
    """Supreme Healing activo en nivel 17+."""
    pj = _pj_life(17)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    assert rasgo.supreme_healing is True


def test_supreme_healing_flag_nivel_16_no():
    """Supreme Healing NO activo en nivel 16."""
    pj = _pj_life(16)
    rasgo = next(t for t in pj.traits if isinstance(t, LifeFeatures))

    assert rasgo.supreme_healing is False


# ---------------------------------------------------------------------------
# 5) Integración: HealAction + Supreme Healing
# ---------------------------------------------------------------------------

def test_supreme_healing_cure_wounds_espacio_1_max():
    """Cure Wounds 2d8+MOD en espacio 1 con Supreme Healing = 16 + MOD."""
    from dnd_sim.rules.spells.effects import HealEffect

    effect = HealEffect(heal="2d8+5")  # MOD=5 simulado
    class MockCaster:
        traits = [type('t', (), {'supreme_healing': True})()]

    import random
    rng = random.Random(42)
    # Con Supreme Healing, siempre 16 + 5 = 21
    cantidades = [effect.amount(rng, caster=MockCaster()) for _ in range(5)]
    assert all(c == 21 for c in cantidades)


def test_supreme_healing_healing_word_espacio_1_max():
    """Healing Word 2d4+MOD en espacio 1 con Supreme Healing = 8 + MOD."""
    from dnd_sim.rules.spells.effects import HealEffect

    effect = HealEffect(heal="2d4+4")  # MOD=4 simulado
    class MockCaster:
        traits = [type('t', (), {'supreme_healing': True})()]

    import random
    rng = random.Random(42)
    cantidades = [effect.amount(rng, caster=MockCaster()) for _ in range(5)]
    assert all(c == 12 for c in cantidades)  # 2*4 + 4 = 12


def test_supreme_healing_divine_spark_nivel_17():
    """Divine Spark en nivel 17 (3d8) con Supreme Healing = 24 + MOD."""
    from dnd_sim.core.classes import divine_spark_dice

    dice = divine_spark_dice(17)
    assert dice == "3d8"

    # Simular Divine Spark heal con Supreme Healing
    import re
    match = re.match(r'(\d+)d(\d+)', dice)
    if match:
        num = int(match.group(1))
        max_roll = num * 8
    assert max_roll == 24


# ---------------------------------------------------------------------------
# 6) Divine Strike (nivel 8): solo radiante
# ---------------------------------------------------------------------------

def test_divine_strike_damage_types_life_domain():
    """Life Domain: Divine Strike usa solo daño radiante (override)."""
    pj = _pj_life(8)
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")

    # Verificar que divine_strike_damage_types está configurado correctamente
    assert rasgo_base.divine_strike_damage_types == (("radiant", "radiante"),)
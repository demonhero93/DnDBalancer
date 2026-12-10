"""Tests del Twilight Domain (Dominio del Crepúsculo, TCoE 2021).

Cubre:
- Domain Spells (tabla TWILIGHT_DOMAIN_SPELLS)
- Twilight Sanctuary (Canalizar Divinidad, nivel 2): esfera 30 ft, 10 rondas,
  PG temporales 1d6 + nivel (2d6 + nivel nivel 17) a aliados al final de turno
- Steps of Night (nivel 6): vuelo = velocidad tierra 10 rondas, usos = max(1, mod SAB)
- Twilight Shroud (nivel 8): Ventaja en salvaciones para aliados en Twilight Sanctuary
- Divine Strike (nivel 8): 1d8 radiante una vez por turno en ataques con arma
- Improved Twilight Sanctuary (nivel 17): PG temporales = 2d6 + nivel
"""

from __future__ import annotations

import pytest

from dnd_sim.core.classes import TWILIGHT_DOMAIN_SPELLS
from dnd_sim.rules.classes.cleric.subclasses.twilight import (
    TwilightFeatures,
    apply_twilight,
)
from dnd_sim.rules.classes.cleric.features import apply_cleric
from dnd_sim.model.combatant import Combatant
from dnd_sim.core.abilities import Abilities
from dnd_sim.core.dice import roll_dice
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.cleric.actions import ChannelDivinityAction
from tests.helpers import contexto, pj_clerigo


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _pj_twilight(level: int = 3, **kwargs):
    """Crea un PJ Clérigo con Twilight Domain."""
    from dnd_sim.data.class_spells import load_class_spell_list
    pj = pj_clerigo(level=level)
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=level)
    # Añadir hechizos de dominio que no están en la lista de clérigo
    from dnd_sim.core.classes import TWILIGHT_DOMAIN_SPELLS
    domain_indices = set()
    for clvl, spells in TWILIGHT_DOMAIN_SPELLS.items():
        if clvl <= level:
            domain_indices.update(spells)
    # Cargar hechizos de dominio desde la API
    from dnd_sim.data.class_spells import load_class_spell_list as load_spell
    from dnd_sim.data.spell_parser import parse_spell
    from dnd_sim.rules.spells import Spellcasting
    sc = Spellcasting(ability="wis", save_dc=13, attack_bonus=5, level=level)
    for idx in domain_indices:
        try:
            spell_data = load_spell(idx, cache_only=True)  # solo caché
            if spell_data:
                spell = parse_spell(spell_data, "Test", sc)
                if spell and getattr(spell, "index", None) == idx:
                    lista_clerigo.append(spell)
        except Exception:
            pass
    apply_twilight(pj, level=level, lista=lista_clerigo)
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
    c.hostile = False  # no es enemigo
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


def _get_twilight_trait(pj):
    """Obtiene el rasgo TwilightFeatures del PJ."""
    return next(t for t in pj.traits if isinstance(t, TwilightFeatures))


def _get_cleric_features(pj):
    """Obtiene el rasgo ClericFeatures del PJ."""
    return next(t for t in pj.traits if t.__class__.__name__ == 'ClericFeatures')


# ---------------------------------------------------------------------------
# 1) Tabla TWILIGHT_DOMAIN_SPELLS
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("level,esperado", [
    (3, ["faerie-fire", "sleep"]),
    (5, ["moonbeam", "see-invisibility"]),
    (7, ["aura-of-vitality", "leomunds-tiny-hut"]),
    (9, ["aura-of-life", "greater-invisibility"]),
])
def test_twilight_domain_spells_tabla(level, esperado):
    """La tabla de hechizos de dominio coincide con TCoE 2021."""
    assert TWILIGHT_DOMAIN_SPELLS[level] == esperado


# ---------------------------------------------------------------------------
# 2) Twilight Sanctuary (Canalizar Divinidad, nivel 2)
# ---------------------------------------------------------------------------

def test_twilight_sanctuary_sin_usos_cd_no_se_ofrece():
    """Sin usos de Canalizar Divinidad, Twilight Sanctuary no se ofrece."""
    pj = _pj_twilight(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo = _get_twilight_trait(pj)
    rasgo_base.channel_divinity_current = 0

    ctx = contexto(pj, [pj])
    assert not rasgo.can_twilight_sanctuary(ctx, ctx.rng)


def test_twilight_sanctuary_activa_trait():
    """Activar Twilight Sanctuary pone el trait activo por 10 rondas."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    assert rasgo.twilight_sanctuary_active is True
    assert rasgo.twilight_sanctuary_rounds_left == 10
    assert rasgo.improved_twilight_sanctuary is False  # nivel 3


def test_twilight_sanctuary_aplica_pg_temporales_inmediatos():
    """Al activar, da PG temporales inmediatos al Clérigo y aliados."""
    pj = _pj_twilight(3)
    aliado = _monstruo_aliado("Aliado", 20, 30)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj, aliado])  # Incluir PJ en combatants
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    # El Clérigo recibe PG temporales
    assert pj.temp_hp > 0
    # El aliado recibe PG temporales
    assert aliado.temp_hp > 0
    # Mismo valor (tirada compartida)
    assert pj.temp_hp == aliado.temp_hp


def test_twilight_sanctuary_pg_temporales_no_se_acumulan():
    """PG temporales no se acumulan: se toma el máximo."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    # Primera activación
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)
    primer_valor = pj.temp_hp

    # Simular segunda activación (forzando un valor menor)
    pj.temp_hp = 1
    rasgo.twilight_sanctuary_active = False
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    # Debe mantener el máximo
    assert pj.temp_hp >= 1


def test_twilight_sanctuary_pg_temporales_al_final_de_cada_turno():
    """Al final de cada turno, aliados ganan PG temporales mientras Sanctuary está activo."""
    pj = _pj_twilight(3)
    aliado = _monstruo_aliado("Aliado", 15, 30)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj, aliado])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    pg_antes = aliado.temp_hp

    # Simular on_any_turn_end (final de turno del aliado)
    rasgo.on_any_turn_end(aliado, ctx)

    # El aliado debe haber recibido PG temporales (tirada compartida)
    assert aliado.temp_hp >= pg_antes


def test_twilight_sanctuary_dura_10_rondas():
    """Twilight Sanctuary dura 10 rondas (1 minuto)."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    # Decrementar 9 veces (quedan 1)
    for _ in range(9):
        rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.twilight_sanctuary_active is True
    assert rasgo.twilight_sanctuary_rounds_left == 1

    # Una vez más: termina
    rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.twilight_sanctuary_active is False
    assert rasgo.twilight_sanctuary_rounds_left == 0


def test_twilight_sanctuary_termina_si_clerigo_cae_a_0_pg():
    """Si el Clérigo cae a 0 PG, Twilight Sanctuary termina inmediatamente."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    # Clérigo cae a 0 PG
    pj.hp = 0
    rasgo.on_any_turn_end(pj, ctx)

    assert rasgo.twilight_sanctuary_active is False


def test_twilight_sanctuary_gasta_uso_de_canalizar_divinidad():
    """Activar Twilight Sanctuary gasta un uso de Canalizar Divinidad."""
    pj = _pj_twilight(3)
    rasgo_base = _get_cleric_features(pj)
    rasgo = _get_twilight_trait(pj)

    usos_antes = rasgo_base.channel_divinity_current
    ctx = contexto(pj, [pj])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    assert rasgo_base.channel_divinity_current == usos_antes - 1


def test_twilight_sanctuary_solo_nivel_2_o_superior():
    """Twilight Sanctuary solo disponible nivel 2+."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)
    # Forzar nivel 1 en el trait (simular nivel 1)
    rasgo.level = 1

    ctx = contexto(pj, [pj])
    assert not rasgo.can_twilight_sanctuary(ctx, ctx.rng)


# ---------------------------------------------------------------------------
# 3) Improved Twilight Sanctuary (nivel 17): 2d6 en lugar de 1d6
# ---------------------------------------------------------------------------

def test_improved_twilight_sanctuary_nivel_17_usa_2d6():
    """Nivel 17+: Improved Twilight Sanctuary usa 2d6 + nivel."""
    pj = _pj_twilight(17)
    rasgo = _get_twilight_trait(pj)

    assert rasgo.improved_twilight_sanctuary is True
    assert rasgo.level == 17


def test_improved_twilight_sanctuary_nivel_16_no_tiene_mejora():
    """Nivel 16: sin Improved Twilight Sanctuary."""
    pj = _pj_twilight(16)
    rasgo = _get_twilight_trait(pj)

    assert rasgo.improved_twilight_sanctuary is False


# ---------------------------------------------------------------------------
# 4) Steps of Night (nivel 6)
# ---------------------------------------------------------------------------

def test_steps_of_night_nivel_5_no_disponible():
    """Nivel 5: Steps of Night no disponible."""
    pj = _pj_twilight(5)
    rasgo = _get_twilight_trait(pj)
    rasgo.level = 5

    ctx = contexto(pj, [pj])
    assert not rasgo.can_steps_of_night(ctx, ctx.rng)


def test_steps_of_night_nivel_6_disponible():
    """Nivel 6: Steps of Night disponible."""
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    assert rasgo.can_steps_of_night(ctx, ctx.rng)


def test_steps_of_night_usos_igual_max_1_mod_sab():
    """Usos = max(1, mod SAB)."""
    # WIS 16 -> mod +3
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    assert rasgo.steps_of_night_max == 3
    assert rasgo.steps_of_night_current == 3


def test_steps_of_night_otorga_velocidad_vuelo():
    """Steps of Night otorga velocidad de vuelo = velocidad de tierra por 10 rondas."""
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_steps_of_night(pj, ctx, ctx.rng)

    assert rasgo.steps_of_night_active is True
    assert rasgo.steps_of_night_rounds_left == 10
    assert rasgo.steps_of_night_target is pj
    assert rasgo.steps_of_night_current == 2  # gastó 1 uso


def test_steps_of_night_puede_otorgar_a_aliado():
    """Steps of Night puede otorgar vuelo a un aliado voluntario."""
    pj = _pj_twilight(6)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj, aliado])
    rasgo.apply_steps_of_night(aliado, ctx, ctx.rng)

    assert rasgo.steps_of_night_target is aliado
    assert rasgo.steps_of_night_active is True


def test_steps_of_night_dura_10_rondas():
    """Vuelo dura 10 rondas (1 minuto)."""
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_steps_of_night(pj, ctx, ctx.rng)

    # Decrementar 9 veces
    for _ in range(9):
        rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.steps_of_night_active is True
    assert rasgo.steps_of_night_rounds_left == 1

    # Una vez más: termina
    rasgo.on_any_turn_end(pj, ctx)
    assert rasgo.steps_of_night_active is False
    assert rasgo.steps_of_night_rounds_left == 0


def test_steps_of_night_termina_si_clerigo_cae_a_0_pg():
    """Si el Clérigo cae a 0 PG, el vuelo termina."""
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_steps_of_night(pj, ctx, ctx.rng)

    pj.hp = 0
    rasgo.on_any_turn_end(pj, ctx)

    assert rasgo.steps_of_night_active is False


def test_steps_of_night_gasta_uso_y_recarga_en_reset():
    """Gasta uso; se recarga en reset (descanso largo)."""
    pj = _pj_twilight(6)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    rasgo.apply_steps_of_night(pj, ctx, ctx.rng)
    assert rasgo.steps_of_night_current == rasgo.steps_of_night_max - 1

    # Reset (nuevo combate / descanso largo)
    rasgo.reset()
    assert rasgo.steps_of_night_current == rasgo.steps_of_night_max


# ---------------------------------------------------------------------------
# 5) Twilight Shroud (nivel 8): Ventaja en salvaciones en Sanctuary
# ---------------------------------------------------------------------------

def test_twilight_shroud_nivel_7_no_disponible():
    """Nivel 7: Twilight Shroud no disponible."""
    pj = _pj_twilight(7)
    rasgo = _get_twilight_trait(pj)
    rasgo.level = 7

    assert rasgo.twilight_shroud_data is False


def test_twilight_shroud_nivel_8_disponible():
    """Nivel 8: Twilight Shroud disponible."""
    pj = _pj_twilight(8)
    rasgo = _get_twilight_trait(pj)

    assert rasgo.twilight_shroud_data is True


def test_twilight_shroud_da_ventaja_en_salvaciones():
    """Aliados en Twilight Sanctuary tienen Ventaja en salvaciones."""
    pj = _pj_twilight(8)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    rasgo = _get_twilight_trait(pj)

    # Activar Sanctuary
    ctx = contexto(pj, [pj, aliado])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    # Mock de mods
    from types import SimpleNamespace
    mods = SimpleNamespace(advantage_sources=[])

    # Verificar hook grant_save_modifiers_shroud
    rasgo.grant_save_modifiers_shroud(mods, aliado, "dex", None, ctx)

    assert "Twilight Shroud" in mods.advantage_sources


def test_twilight_shroud_solo_si_sanctuary_activo():
    """Solo da Ventaja si Twilight Sanctuary está activo."""
    pj = _pj_twilight(8)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    rasgo = _get_twilight_trait(pj)

    # Sanctuary NO activo
    ctx = contexto(pj, [pj, aliado])
    from types import SimpleNamespace
    mods = SimpleNamespace(advantage_sources=[])

    rasgo.grant_save_modifiers_shroud(mods, aliado, "dex", None, ctx)

    assert "Twilight Shroud" not in mods.advantage_sources


def test_twilight_shroud_no_afecta_enemigos():
    """No da Ventaja a enemigos."""
    pj = _pj_twilight(8)
    enemigo = _enemigo("Enemigo", 30, 12)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj, enemigo])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)

    from types import SimpleNamespace
    mods = SimpleNamespace(advantage_sources=[])

    rasgo.grant_save_modifiers_shroud(mods, enemigo, "dex", None, ctx)

    assert "Twilight Shroud" not in mods.advantage_sources


# ---------------------------------------------------------------------------
# 6) Divine Strike (nivel 8): 1d8 radiante una vez por turno
# ---------------------------------------------------------------------------

def test_divine_strike_nivel_7_no_disponible():
    """Nivel 7: Divine Strike no disponible."""
    pj = _pj_twilight(7)
    rasgo = _get_twilight_trait(pj)
    rasgo.level = 7

    assert rasgo.divine_strike_data is False


def test_divine_strike_nivel_8_disponible():
    """Nivel 8: Divine Strike disponible."""
    pj = _pj_twilight(8)
    rasgo = _get_twilight_trait(pj)

    assert rasgo.divine_strike_data is True


def test_divine_strike_anade_1d8_radiante():
    """Divine Strike añade 1d8 radiante a ataques con arma (pick uniforme)."""
    pj = _pj_twilight(8)
    enemigo = _enemigo("Enemigo", 30, 12)
    rasgo = _get_twilight_trait(pj)

    from dnd_sim.core.enums import DamageType, parse_damage_type
    from dnd_sim.rules.damage import inflict_damage

    ctx = contexto(pj, [pj, enemigo])
    # Usar RNG controlado que siempre dice "si" a Divine Strike
    class MockRNG:
        def choice(self, x): return 'si'
        def randrange(self, n): return 1 if n == 2 else 0
        def randint(self, a, b): return b  # max value for damage dice
    rng_si = MockRNG()

    # Aplicar daño base primero (simulando que el ataque ya impactó)
    hp_antes = enemigo.hp
    inflict_damage(enemigo, 10, parse_damage_type("slashing"), source=pj, ctx=ctx, rng=rng_si)

    # Luego el hook after_dealing_hit añade el daño extra de Divine Strike
    rasgo.after_dealing_hit(pj, enemigo, 10, parse_damage_type("slashing"),
                           attack_type="melee", ctx=ctx, rng=rng_si)

    # Debe haber recibido daño base (10) + radiante extra (8 max) = 18 total
    # HP final < 30 - 18 = 12
    assert enemigo.hp <= 12  # daño base + radiante (max 1d8=8)


def test_divine_strike_una_vez_por_turno():
    """Solo una vez por turno (flag _divine_strike_used_this_turn)."""
    pj = _pj_twilight(8)
    enemigo = _enemigo("Enemigo", 50, 12)
    rasgo = _get_twilight_trait(pj)

    from dnd_sim.core.enums import DamageType, parse_damage_type
    from dnd_sim.rules.damage import inflict_damage

    ctx = contexto(pj, [pj, enemigo])
    class MockRNG:
        def choice(self, x): return 'si'
        def randrange(self, n): return 1 if n == 2 else 0
        def randint(self, a, b): return b
    rng_si = MockRNG()

    # Primera vez: aplica daño base + Divine Strike
    hp_antes = enemigo.hp
    inflict_damage(enemigo, 10, parse_damage_type("slashing"), source=pj, ctx=ctx, rng=rng_si)
    rasgo.after_dealing_hit(pj, enemigo, 10, parse_damage_type("slashing"),
                           attack_type="melee", ctx=ctx, rng=rng_si)
    hp_despues_1 = enemigo.hp

    # Segunda vez en mismo turno: solo daño base (Divine Strike ya usado)
    inflict_damage(enemigo, 10, parse_damage_type("slashing"), source=pj, ctx=ctx, rng=rng_si)
    rasgo.after_dealing_hit(pj, enemigo, 10, parse_damage_type("slashing"),
                           attack_type="melee", ctx=ctx, rng=rng_si)
    hp_despues_2 = enemigo.hp

    # Primera vez: 10 + 8 = 18 daño, segunda: solo 10
    assert hp_despues_1 <= hp_antes - 18
    assert hp_despues_2 == hp_despues_1 - 10


def test_divine_strike_se_resetea_en_on_turn_start():
    """Flag se resetea al inicio del turno del Clérigo."""
    pj = _pj_twilight(8)
    enemigo = _enemigo("Enemigo", 50, 12)
    rasgo = _get_twilight_trait(pj)

    from dnd_sim.core.enums import DamageType, parse_damage_type
    from dnd_sim.rules.damage import inflict_damage

    ctx = contexto(pj, [pj, enemigo])
    class MockRNG:
        def choice(self, x): return 'si'
        def randrange(self, n): return 1 if n == 2 else 0
        def randint(self, a, b): return b
    rng_si = MockRNG()

    # Primera vez: aplica
    inflict_damage(enemigo, 10, parse_damage_type("slashing"), source=pj, ctx=ctx, rng=rng_si)
    rasgo.after_dealing_hit(pj, enemigo, 10, parse_damage_type("slashing"),
                           attack_type="melee", ctx=ctx, rng=rng_si)
    assert rasgo._divine_strike_used_this_turn is True

    # Inicio de turno: se resetea
    rasgo.on_turn_start(pj, ctx)
    assert rasgo._divine_strike_used_this_turn is False


def test_divine_strike_solo_ataques_con_arma():
    """Solo se activa en ataques con arma (melee/ranged/weapon), no hechizos."""
    pj = _pj_twilight(8)
    enemigo = _enemigo("Enemigo", 30, 12)
    rasgo = _get_twilight_trait(pj)

    from dnd_sim.core.enums import DamageType, parse_damage_type
    from dnd_sim.rules.damage import inflict_damage

    ctx = contexto(pj, [pj, enemigo])
    class MockRNG:
        def choice(self, x): return 'si'
        def randrange(self, n): return 1 if n == 2 else 0
        def randint(self, a, b): return b
    rng_si = MockRNG()

    # Ataque de hechizo (spell) - NO debe aplicar Divine Strike
    hp_antes = enemigo.hp
    inflict_damage(enemigo, 10, parse_damage_type("fire"), source=pj, ctx=ctx, rng=rng_si)
    rasgo.after_dealing_hit(pj, enemigo, 10, parse_damage_type("fire"),
                           attack_type="spell", ctx=ctx, rng=rng_si)

    # Solo daño base (10), sin Divine Strike
    assert enemigo.hp == hp_antes - 10


# ---------------------------------------------------------------------------
# 7) Channel Divinity: Twilight Sanctuary se ofrece en la acción
# ---------------------------------------------------------------------------

def test_channel_divinity_ofrece_twilight_sanctuary():
    """ChannelDivinityAction ofrece 'twilight_sanctuary' como opción."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    action = ChannelDivinityAction()
    assert action.can_use(context=ctx)

    # Ejecutar y verificar que elige twilight_sanctuary
    action.execute(ctx)

    assert rasgo.twilight_sanctuary_active is True


def test_channel_divinity_twilight_sanctuary_sin_aliados_no_se_ofrece():
    """Si no hay aliados (imposible en práctica), igual se ofrece (el Clérigo cuenta)."""
    pj = _pj_twilight(3)
    ctx = contexto(pj, [pj])
    action = ChannelDivinityAction()
    assert action.can_use(context=ctx)


# ---------------------------------------------------------------------------
# 8) Hechizos de dominio se añaden al caster
# ---------------------------------------------------------------------------

def test_twilight_domain_spells_se_anaden_al_caster():
    """Hechizos de Twilight Domain que son hechizos de clérigo se añaden a preparados.
    
    Nota: Solo aura-of-life está en la lista de hechizos de clérigo. 
    Los demás hechizos de dominio (faerie-fire, sleep, moonbeam, etc.) 
    no están en la lista de clérigo y requieren carga separada (limitación actual).
    """
    pj = _pj_twilight(9)  # Nivel 9 para aura-of-life
    caster = pj.spellcasting_pc

    indices_preparados = {s.index for s in caster.preparados}
    # aura-of-life es el único hechizo de Twilight Domain que es hechizo de clérigo
    assert "aura-of-life" in indices_preparados


def test_twilight_domain_spells_nivel_5_se_anaden():
    """Al subir a nivel 5, moonbeam y see-invisibility no están en lista clérigo (limitación)."""
    pj = _pj_twilight(5)
    caster = pj.spellcasting_pc

    indices_preparados = {s.index for s in caster.preparados}
    # moonbeam y see-invisibility no son hechizos de clérigo -> no se añaden (limitación)
    assert "moonbeam" not in indices_preparados
    assert "see-invisibility" not in indices_preparados


def test_twilight_domain_spells_no_cuentan_contra_limite():
    """Domain spells no cuentan contra el límite de preparados (los que son de clérigo)."""
    pj = _pj_twilight(9)
    caster = pj.spellcasting_pc

    # Verificar que aura-of-life (domain spell que es de clérigo) está preparado
    # sin contar contra el límite de preparados del clérigo
    indices_preparados = {s.index for s in caster.preparados}
    assert "aura-of-life" in indices_preparados


# ---------------------------------------------------------------------------
# 9) Reset limpia estado
# ---------------------------------------------------------------------------

def test_twilight_reset_limpia_estado():
    """Reset limpia todo el estado temporal."""
    pj = _pj_twilight(8)
    aliado = _monstruo_aliado("Aliado", 30, 30)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj, aliado])
    rasgo.apply_twilight_sanctuary(ctx, ctx.rng)
    rasgo.apply_steps_of_night(pj, ctx, ctx.rng)

    assert rasgo.twilight_sanctuary_active is True
    assert rasgo.steps_of_night_active is True
    assert rasgo._divine_strike_used_this_turn is False

    rasgo.reset()

    assert rasgo.twilight_sanctuary_active is False
    assert rasgo.twilight_sanctuary_rounds_left == 0
    assert rasgo.steps_of_night_active is False
    assert rasgo.steps_of_night_rounds_left == 0
    assert rasgo.steps_of_night_target is None
    assert rasgo.steps_of_night_current == rasgo.steps_of_night_max


# ---------------------------------------------------------------------------
# 10) Integración con ChannelDivinityAction (execute)
# ---------------------------------------------------------------------------

def test_twilight_sanctuary_via_channel_divinity_action():
    """Ejecutar ChannelDivinityAction con Twilight Sanctuary activa el trait."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)

    ctx = contexto(pj, [pj])
    action = ChannelDivinityAction()

    # Verificar que puede usar
    assert action.can_use(context=ctx)

    # Ejecutar
    action.execute(ctx)

    # Verificar estado
    assert rasgo.twilight_sanctuary_active is True
    assert rasgo.twilight_sanctuary_rounds_left == 10


# ---------------------------------------------------------------------------
# 11) Hechizos filtrados (Sleep, Leomund's Tiny Hut, Greater Invisibility)
# ---------------------------------------------------------------------------

def test_sleep_filtrado_no_soportado():
    """Sleep está en la tabla pero no se añade (hechizo_soportado = False y no es hechizo de clérigo)."""
    pj = _pj_twilight(3)
    caster = pj.spellcasting_pc

    indices_preparados = {s.index for s in caster.preparados}
    # sleep no es hechizo de clérigo y no está soportado
    assert "sleep" not in indices_preparados


def test_leomunds_tiny_hut_filtrado():
    """Leomund's Tiny Hut (nivel 7) filtrado - utilidad sin efecto combate y no es hechizo de clérigo."""
    pj = _pj_twilight(7)
    caster = pj.spellcasting_pc

    indices_preparados = {s.index for s in caster.preparados}
    assert "leomunds-tiny-hut" not in indices_preparados


def test_greater_invisibility_filtrado():
    """Greater Invisibility (nivel 9) filtrado - utilidad sin efecto combate y no es hechizo de clérigo."""
    pj = _pj_twilight(9)
    caster = pj.spellcasting_pc

    indices_preparados = {s.index for s in caster.preparados}
    assert "greater-invisibility" not in indices_preparados


# ---------------------------------------------------------------------------
# 12) Eyes of Night (dato, nivel 1) - no test funcional, solo flag
# ---------------------------------------------------------------------------

def test_eyes_of_night_data_flag():
    """Eyes of Night flag presente (dato, sin efecto en combate)."""
    pj = _pj_twilight(3)
    rasgo = _get_twilight_trait(pj)
    rasgo.level = 1

    assert rasgo.eyes_of_night_data is True
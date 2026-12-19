"""Hechizos: estructura, reglas y estados nuevos (concentración, hechizado).

Los hechizos salen de la API (fixtures reales); los únicos objetos definidos a
mano son los PJ de prueba.
"""
import json
import random
import warnings
from pathlib import Path

import pytest

from dnd_sim import Abilities, Monster
from dnd_sim.model.actions import (
    ActionType, AttackAction, CombatContext, SaveAction, TurnResources
)
from dnd_sim.rules.checks import ability_check
from dnd_sim.rules.area import AreaSaveAction
from dnd_sim.engine.combat import attack_roll, run_combat
from dnd_sim.rules.conditions import Condition, apply_condition
from dnd_sim.data.loader import load_monster
from dnd_sim.data.spell_parser import (
    build_spell_actions, parse_spell, parse_spellcasting,
)
from dnd_sim.rules.damage import DamageType
from dnd_sim.rules.roll_modifiers import AttackRange, attack_modifiers
from dnd_sim.rules.spells import (
    FULL_CASTER_SLOTS, HealAction, Spell, SpellAction, SpellAttackAction,
    SpellFixedDamageAction, Spellcasting, spell_action, trigger_reaction,
)
from dnd_sim.rules.usage import UsageKind, begin_turn

FIXTURES = Path(__file__).parents[2] / "fixtures"
SPELLS = FIXTURES / "spells"


# --- Utilidades ------------------------------------------------------------- #

def _spell_data(index: str) -> dict:
    return json.loads((SPELLS / f"{index}.json").read_text(encoding="utf-8"))


def _npc(name: str = "Lanzador", hp: int = 100) -> Monster:
    return Monster(name=name, max_hp=hp, ac=12, abilities=Abilities(), attacks=[])


from helpers import ctx_3 as _ctx, pj_guerrero100 as _pj


def _spellcasting(level: int = 18) -> Spellcasting:
    return Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=level)


# --- Estructura ------------------------------------------------------------ #

def test_el_lanzador_se_lee_de_los_actions():
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    sc = parse_spellcasting(data)
    assert sc is not None
    assert sc.ability == "int"
    assert sc.save_dc == 20
    assert sc.attack_bonus == 12      # bono de ataque = CD − 8
    assert sc.ability_mod == 5        # bono de ataque − competencia (7)
    assert sc.level == 17             # 2 × nivel de hechizo máx (9) − 1
    cantrips = [s for s in sc.spells if s["level"] == 0]
    assert {s["name"] for s in cantrips} == {"Mage Hand", "Prestidigitation"}


def test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado():
    data = json.loads((FIXTURES / "ogre.json").read_text(encoding="utf-8"))
    assert parse_spellcasting(data) is None


def test_un_cantrip_de_ataque_se_convierte_en_accion_de_ataque():
    raw = _spell_data("ray-of-frost")
    spell = parse_spell(raw, "Test", _spellcasting(level=1))
    assert spell.kind == "attack"
    assert spell.damage == "1d8"       # nivel 1 del lanzador
    assert spell.damage_type == "cold"
    assert spell.attack_type == "ranged"

    accion = spell_action(spell, _spellcasting(level=1))
    assert isinstance(accion, SpellAction)
    assert isinstance(accion.effect, AttackAction)
    assert accion.effect.attack.range_type is AttackRange.RANGED
    assert accion.effect.usage is None, "los cantrips se lanzan a voluntad"


def test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador():
    raw = _spell_data("ray-of-frost")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.damage == "4d8"       # nivel 17+


def test_un_cantrip_con_salvacion_usa_la_cd_del_lanzador():
    raw = _spell_data("vicious-mockery")
    spell = parse_spell(raw, "Test", _spellcasting(level=1))
    assert spell.kind == "save"
    assert spell.dc_ability == "wis"
    assert spell.dc_success == "none"

    accion = spell_action(spell, _spellcasting(level=1))
    assert isinstance(accion.effect, SaveAction)
    assert accion.effect.effect.dc == 20      # la CD del lanzador
    assert accion.effect.effect.ability == "wis"
    assert accion.effect.effect.damage == "1d6"   # PHB 2024: 1d6 Psíquico


def test_un_cantrip_con_varios_elementos_hace_un_ataque_por_elemento():
    raw = _spell_data("eldritch-blast")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.elements == 4
    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, SpellAttackAction)
    assert len(accion.effect.attacks) == 4


def test_los_elementos_se_eligen_al_azar():
    raw = _spell_data("eldritch-blast")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    accion = spell_action(spell, _spellcasting(level=18))
    lanzador = _npc()
    pjs = [_pj(f"PJ{i}") for i in range(3)]
    ctx = _ctx(lanzador, [lanzador] + pjs, rng=random.Random(4))
    ctx.combatants = [lanzador] + pjs
    accion.effect.execute(ctx)
    alcanzados = [p for p in pjs if p.hp < p.max_hp]
    assert len(alcanzados) >= 2


# --- Reglas de los hechizos ------------------------------------------------ #

def test_los_hechizos_de_un_minuto_o_mas_se_ignoran():
    raw = _spell_data("mending")
    with pytest.warns(UserWarning, match="1 minuto"):
        assert parse_spell(raw, "Test", _spellcasting()) is None


def test_los_hechizos_solo_de_movimiento_se_ignoran():
    raw = _spell_data("haste")
    with pytest.warns(UserWarning, match="movimiento"):
        assert parse_spell(raw, "Test", _spellcasting()) is None


def test_los_hechizos_de_utilidad_se_ignoran_pero_no_por_movimiento():
    raw = _spell_data("mage-hand")
    with pytest.warns(UserWarning, match="utilidad"):
        assert parse_spell(raw, "Test", _spellcasting()) is None


def test_la_curacion_solo_se_lanza_contra_un_aliado_herido():
    raw = _spell_data("cure-wounds")
    spell = parse_spell(raw, "Test", _spellcasting())
    assert spell.kind == "heal"
    accion = spell_action(spell, _spellcasting())
    assert isinstance(accion.effect, HealAction)

    lanzador = _npc()
    aliado = Monster(name="Aliado", max_hp=100, ac=12,
                     abilities=Abilities(), attacks=[])
    enemigo = _pj("Enemigo", hp=50)
    ctx = _ctx(lanzador, [lanzador, aliado, enemigo])

    assert not accion.can_use(ctx)
    aliado.hp = 40
    assert accion.can_use(ctx)

    accion.execute(ctx)
    assert aliado.hp > 40
    assert enemigo.hp == 50


def test_los_cantrips_no_gastan_usos_ni_slots():
    raw = _spell_data("fire-bolt")
    spell = parse_spell(raw, "Test", _spellcasting())
    accion = spell_action(spell, _spellcasting())
    assert accion.usage is None
    assert accion.effect.usage is None


# --- Concentración --------------------------------------------------------- #

def test_los_hechizos_con_concentracion_crean_el_estado():
    raw = _spell_data("guidance")
    spell = parse_spell(raw, "Test", _spellcasting())
    assert spell.concentration is True
    assert spell.kind == "state"
    assert spell.state.condition is Condition.GUIDED
    assert spell.state.target == "ally"

    lanzador = _npc()
    aliado = Monster(name="Aliado", max_hp=100, ac=12,
                     abilities=Abilities(), attacks=[])
    ctx = _ctx(lanzador, [lanzador, aliado])
    accion = spell_action(spell, _spellcasting())
    accion.execute(ctx)
    assert lanzador.conditions.has(Condition.CONCENTRATION)
    assert aliado.conditions.has(Condition.GUIDED)


def test_solo_se_mantiene_una_concentracion():
    from dnd_sim.rules.spells import apply_concentration
    lanzador = _npc()
    ctx = _ctx(lanzador, [lanzador])
    apply_concentration(lanzador, ctx, 10)
    assert lanzador.conditions.has(Condition.CONCENTRATION)
    apply_concentration(lanzador, ctx, 5)
    instancias = [i for i in lanzador.conditions.instances
                  if i.condition is Condition.CONCENTRATION]
    assert len(instancias) == 1
    assert instancias[0].remaining_rounds == 5


def test_el_hechizo_verdadero_es_un_ataque_real_con_dano_extra():
    raw = _spell_data("true-strike")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "attack"
    assert spell.attack_type == "melee"
    assert spell.damage == "1d8"           # arma genérica
    assert spell.damage_type == "radiant"
    assert spell.damage_bonus_from_ability is True
    assert [d.damage for d in spell.extra_damage] == ["3d6"]  # nivel 17+

    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, AttackAction)
    atk = accion.effect.attack
    assert atk.damage_bonus == 12          # MOD del lanzador
    assert [d.damage for d in atk.extra_damage] == ["3d6"]

    objetivo = _pj("Objetivo")
    modo = attack_modifiers(_npc(), objetivo, atk).mode
    assert modo.value == "normal"

    atacante = _npc("Atacante")
    victima = _pj("Victima")
    ctx = _ctx(atacante, [atacante, victima])
    atk.attack_bonus = 100              # impacto seguro
    attack_roll(atacante, victima, atk, ctx.rng, ctx.log, ctx=ctx)
    perdida = victima.max_hp - victima.hp
    assert 4 <= perdida <= 52           # 1d8 + 3d6 (dobles si crítico)
    assert "radiant" in "".join(str(linea) for linea in ctx.log)


def test_el_daño_extra_del_hechizo_verdadero_no_baja_de_cinco():
    raw = _spell_data("true-strike")
    spell = parse_spell(raw, "Test", _spellcasting(level=1))
    assert spell.extra_damage == []


def test_la_guia_suma_un_d4_a_una_prueba_y_no_se_consume():
    objetivo = _pj("Objetivo")
    ctx = _ctx(objetivo, [objetivo])
    apply_condition(objetivo, Condition.GUIDED, ctx)
    rng = random.Random(7)
    resultado = ability_check(objetivo, "dex", 10, rng)
    assert 1 <= resultado.bonus - 3 <= 4   # +3 (DES) + 1..4 (la guía)
    assert objetivo.conditions.has(Condition.GUIDED), "la guía no se consume"
    resultado2 = ability_check(objetivo, "dex", 10, rng)
    assert 1 <= resultado2.bonus - 3 <= 4
    assert objetivo.conditions.has(Condition.GUIDED)


# --- Hechizado: los objetivos se invierten --------------------------------- #

def test_el_hechizo_de_hechizar_deja_el_estado_hechizado():
    raw = _spell_data("charm-person")
    spell = parse_spell(raw, "Test", _spellcasting())
    assert spell.kind == "condition"
    assert spell.condition.condition is Condition.CHARMED
    assert spell.condition.save_ability == "wis"
    assert spell.condition.dc == 20        # la CD del lanzador

    accion = spell_action(spell, _spellcasting())
    objetivo = _pj("Objetivo")
    objetivo.save_overrides["wis"] = -30  # falla la salvación siempre
    lanzador = _npc()
    ctx = _ctx(lanzador, [lanzador, objetivo])
    accion.execute(ctx)
    assert objetivo.conditions.has(Condition.CHARMED)
    assert objetivo.charmed_by is lanzador


# --- Hechizos de nivel 1 --------------------------------------------------- #

def test_el_tiempo_de_casteo_marca_el_tipo_de_accion():
    from dnd_sim.model.actions import ActionType
    esperado = {
        "burning-hands": ActionType.ACTION,
        "healing-word": ActionType.BONUS_ACTION,
        "hellish-rebuke": ActionType.REACTION,
    }
    for indice, tipo in esperado.items():
        raw = _spell_data(indice)
        spell = parse_spell(raw, "Test", _spellcasting())
        assert spell is not None, indice
        assert spell.action_type is tipo, indice
        accion = spell_action(spell, _spellcasting())
        assert accion.action_type is tipo, indice


def test_los_rituales_se_ignoran():
    raw = _spell_data("detect-magic")
    assert raw.get("ritual") is True
    with pytest.warns(UserWarning, match="ritual"):
        assert parse_spell(raw, "Test", _spellcasting()) is None


def test_los_hechizos_de_movimiento_se_ignoran():
    for indice in ("longstrider", "jump", "feather-fall"):
        raw = _spell_data(indice)
        with pytest.warns(UserWarning, match="movimiento"):
            assert parse_spell(raw, "Test", _spellcasting()) is None


def test_los_hechizos_que_crean_objetos_sin_efecto_se_ignoran():
    for indice in ("create-or-destroy-water", "goodberry"):
        raw = _spell_data(indice)
        with pytest.warns(UserWarning, match="crea objetos"):
            assert parse_spell(raw, "Test", _spellcasting()) is None


def test_las_ilusiones_sin_estado_en_el_rival_se_ignoran():
    for indice in ("disguise-self", "silent-image"):
        raw = _spell_data(indice)
        with pytest.warns(UserWarning, match="ilusión"):
            assert parse_spell(raw, "Test", _spellcasting()) is None


def test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot():
    raw = _spell_data("burning-hands")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.damage == "3d6"
    assert spell.damage_type == "fire"
    assert spell.dc_ability == "dex"
    assert spell.area is True

    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, AreaSaveAction)
    assert accion.effect.effect.dc == 20      # la CD del lanzador
    assert accion.effect.effect.damage == "3d6"


def test_los_hechizos_con_uso_limitado_tienen_uso_propio(monkeypatch):
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    monkeypatch.setattr("dnd_sim.data.api_client.get_spell",
                        lambda index, **kw: _spell_data(index))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        lich = load_monster("lich-2024")
    por_nombre = {getattr(a, "name", ""): a for a in lich.actions}
    con_uso = [a for a in lich.actions
               if getattr(a, "usage", None) is not None]
    assert con_uso, "el lich debe cargar hechizos con uso limitado"
    assert len({id(a.usage) for a in con_uso}) == len(con_uso)
    por_dia = [a for a in con_uso
               if a.usage.kind is UsageKind.PER_DAY]
    assert {a.name for a in por_dia} >= {"Chain Lightning", "Finger of Death"}
    for accion in por_dia:
        assert accion.usage.uses_max >= 1
        assert accion.usage.uses_left == accion.usage.uses_max
    assert por_nombre["Fireball"].usage.kind is UsageKind.AT_WILL
    assert por_nombre["Fireball"].usage.available
    assert por_nombre["Lightning Bolt"].usage.kind is UsageKind.AT_WILL


def test_un_uso_gastado_no_afecta_a_los_otros_hechizos(monkeypatch):
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    monkeypatch.setattr("dnd_sim.data.api_client.get_spell",
                        lambda index, **kw: _spell_data(index))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        lich = load_monster("lich-2024")
    por_nombre = {getattr(a, "name", ""): a for a in lich.actions}
    primero = por_nombre["Chain Lightning"]
    segundo = por_nombre["Finger of Death"]
    assert primero.usage is not segundo.usage, "el uso debe ser propio"
    for _ in range(primero.usage.uses_max):
        primero.usage.spend()
    assert not primero.can_use()
    assert segundo.usage.available, "el uso gastado no afecta a otros hechizos"
    assert por_nombre["Fireball"].can_use()


def test_el_proyectil_magico_es_dano_automatico():
    raw = _spell_data("magic-missile")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "fixed"
    # 3 dardos base, cada uno 1d4+1 force
    assert spell.elements == 3
    assert spell.damage == "1d4+1"
    assert spell.damage_type == "force"
    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, SpellFixedDamageAction)
    assert accion.effect.elements == 3
    assert accion.effect.damage == "1d4+1"


def test_el_proyectil_magico_pasa_por_los_modificadores_de_dano():
    lanzador = _npc(name="Lanzador")
    inmune = _pj(name="Inmune")
    inmune.immunities = {DamageType.FORCE}
    resiste = _pj(name="Resistente")
    resiste.resistances = {DamageType.FORCE}
    control = _pj(name="Control")

    def lanzar(objetivo, semilla: int):
        ctx = _ctx(lanzador, [lanzador, objetivo], rng=random.Random(semilla))
        SpellFixedDamageAction(name="Proyectil Mágico", damage="10d4",
                               elements=1).execute(ctx)
        return ctx

    ctx_inmune = lanzar(inmune, 4)
    lanzar(control, 4)
    ctx_resiste = lanzar(resiste, 4)

    assert inmune.hp == inmune.max_hp, "el inmune al daño de fuerza no pierde PV"
    assert any("inmune" in l for l in ctx_inmune.log), ctx_inmune.log
    perdido = control.max_hp - control.hp
    assert perdido > 0
    assert resiste.max_hp - resiste.hp == perdido // 2
    assert any("resistencia" in l for l in ctx_resiste.log), ctx_resiste.log


def test_la_luz_de_hadas_senala_al_objetivo():
    raw = _spell_data("faerie-fire")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "condition"
    assert spell.condition.condition is Condition.MARKED

    atacante = _npc()
    objetivo = _pj("Objetivo")
    ctx = _ctx(atacante, [atacante, objetivo])
    from dnd_sim.model.attack import Attack
    ataque = Attack("Golpe", "1d6", ability="str", attack_bonus=5, damage_bonus=0)
    assert attack_modifiers(atacante, objetivo, ataque).mode.value == "normal"
    apply_condition(objetivo, Condition.MARKED, ctx)
    assert attack_modifiers(atacante, objetivo, ataque).mode.value == "advantage"


def test_el_hechizado_invierte_los_objetivos_de_ataque():
    from dnd_sim.core.targeting import valid_targets

    heroe = _pj("Guerrero")
    dragon = Monster(name="Dragón", max_hp=100, ac=15,
                     abilities=Abilities(), attacks=[])
    ctx = _ctx(heroe, [heroe, dragon])

    assert valid_targets(heroe, ctx=ctx) == [dragon]

    apply_condition(heroe, Condition.CHARMED, ctx, source=dragon)
    assert dragon not in valid_targets(heroe, ctx=ctx)


def test_el_hechizado_ataca_a_los_de_su_propio_bando():
    from dnd_sim.core.targeting import valid_targets

    heroe = _pj("Guerrero")
    mago = Monster(name="Mago", max_hp=100, ac=15, abilities=Abilities(), attacks=[])
    ctx = _ctx(heroe, [heroe, mago])
    apply_condition(heroe, Condition.CHARMED, ctx, source=mago)
    assert mago not in valid_targets(heroe, ctx=ctx)


# --- Integración con los monstruos ----------------------------------------- #

def test_el_lich_carga_sus_hechizos_utiles(monkeypatch):
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    monkeypatch.setattr("dnd_sim.data.api_client.get_spell",
                        lambda index, **kw: _spell_data(index))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        lich = load_monster("lich-2024")
    nombres = [getattr(a, "name", "") for a in lich.actions]
    assert "Fireball" in nombres
    assert "Lightning Bolt" in nombres
    assert "Finger of Death" in nombres
    assert "Mage Hand" not in nombres
    assert "Prestidigitation" not in nombres
    assert "Detect Magic" not in nombres


def test_el_ogre_no_carga_hechizos(monkeypatch):
    data = json.loads((FIXTURES / "ogre.json").read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda name: data)
    ogre = load_monster("ogre")
    assert not [a for a in ogre.actions if isinstance(a, SpellAction)]


def test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno():
    data = _monstruo_lanzador([("ray-of-frost", "Ray of Frost", 0)],
                              {0: {"type": "at will"}})
    acciones = build_spell_actions(data, "Test", get_spell=_desde_fixture)
    assert len(acciones) == 1
    assert acciones[0].usage is None, "los cantrips no llevan uso"
    lanzador = Monster(name="Lanzador", max_hp=100, ac=12,
                       abilities=Abilities(), attacks=[])
    lanzador.actions = acciones
    objetivo = _pj("Objetivo", hp=100000)
    res = run_combat([objetivo, lanzador], random.Random(3), verbose=True,
                     max_rounds=6)
    lanzamientos = [l for l in res.log if "con Ray of Frost" in l]
    assert len(lanzamientos) >= 2, "el hechizo debe lanzarse en cada turno"


# --- Hechizos de nivel superior (2+) --------------------------------------- #

HECHIZOS_TODOS_LOS_NIVELES = [
    ("ray-of-frost", "Ray of Frost", 0),
    ("magic-missile", "Magic Missile", 1),
    ("thunderwave", "Thunderwave", 1),
    ("scorching-ray", "Scorching Ray", 2),
    ("delayed-blast-fireball", "Delayed Blast Fireball", 7),
]


def _monstruo_lanzador(spells, usos_por_nivel=None, dc=20,
                       proficiency=6) -> dict:
    spells_json = []
    for indice, nombre, nivel in spells:
        entrada = {"name": nombre, "level": nivel,
                   "url": f"/api/2024/spells/{indice}"}
        tabla_usos = usos_por_nivel or {}
        uso = tabla_usos.get(str(nivel), tabla_usos.get(nivel))
        if uso:
            entrada["usage"] = uso
        spells_json.append(entrada)
    return {
        "name": "Lanzador",
        "proficiency_bonus": proficiency,
        "actions": [{
            "name": "Spellcasting",
            "spellcasting": {
                "ability": {"index": "int"},
                "dc": dc,
                "spells": spells_json,
            },
        }],
    }


def _desde_fixture(indice, **kwargs) -> dict:
    return _spell_data(indice)


def test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio():
    data = _monstruo_lanzador(HECHIZOS_TODOS_LOS_NIVELES, {
        "1": {"type": "per day", "times": 4},
        "2": {"type": "per day", "times": 3},
        "7": {"type": "per day", "times": 1},
    })
    acciones = build_spell_actions(data, "Test", get_spell=_desde_fixture)
    por_nombre = {a.name: a for a in acciones}
    assert set(por_nombre) == {"Ray of Frost", "Magic Missile", "Thunderwave",
                               "Scorching Ray", "Delayed Blast Fireball"}
    assert por_nombre["Ray of Frost"].usage is None
    assert por_nombre["Magic Missile"].usage is not \
        por_nombre["Thunderwave"].usage
    assert por_nombre["Magic Missile"].usage.uses_max == 4
    assert por_nombre["Thunderwave"].usage.uses_max == 4
    assert por_nombre["Scorching Ray"].usage.uses_max == 3
    assert por_nombre["Delayed Blast Fireball"].usage.uses_max == 1
    assert por_nombre["Delayed Blast Fireball"].usage.kind is UsageKind.PER_DAY
    data_at_will = _monstruo_lanzador(
        [("magic-missile", "Magic Missile", 1)],
        {"1": {"type": "at will"}})
    acciones_aw = build_spell_actions(data_at_will, "Test",
                                      get_spell=_desde_fixture)
    assert acciones_aw[0].usage.kind is UsageKind.AT_WILL
    assert acciones_aw[0].usage.available


def test_gastar_un_uso_no_afecta_a_los_otros_hechizos():
    data = _monstruo_lanzador(HECHIZOS_TODOS_LOS_NIVELES, {
        "1": {"type": "per day", "times": 4},
        "2": {"type": "per day", "times": 3},
        "7": {"type": "per day", "times": 1},
    })
    acciones = build_spell_actions(data, "Test", get_spell=_desde_fixture)
    por_nombre = {a.name: a for a in acciones}
    pool2 = por_nombre["Scorching Ray"].usage
    for _ in range(pool2.uses_max):
        pool2.spend()
    assert not por_nombre["Scorching Ray"].can_use()
    assert por_nombre["Magic Missile"].can_use()
    assert por_nombre["Thunderwave"].can_use()
    assert por_nombre["Delayed Blast Fireball"].can_use()
    assert por_nombre["Ray of Frost"].can_use()


def test_max_spell_level_limita_el_nivel_cargado():
    data = _monstruo_lanzador(HECHIZOS_TODOS_LOS_NIVELES)
    acciones = build_spell_actions(data, "Test", get_spell=_desde_fixture,
                                   max_spell_level=1)
    assert {a.name for a in acciones} == {"Ray of Frost", "Magic Missile",
                                          "Thunderwave"}


def test_un_ataque_de_hechizo_de_nivel_2_se_interpreta_desde_el_texto():
    raw = _spell_data("scorching-ray")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "attack"
    assert spell.level == 2
    assert spell.attack_type == "ranged"
    assert spell.damage == "2d6"       # por rayo, según el slot 2
    assert spell.elements == 3         # "spell attack for each ray"

    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, SpellAttackAction)
    assert len(accion.effect.attacks) == 3


def test_un_hechizo_de_nivel_7_carga_su_daño_de_slot():
    raw = _spell_data("delayed-blast-fireball")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "save"
    assert spell.level == 7
    assert spell.damage == "12d6"      # daño del slot 7 (no del lanzador)
    assert spell.area is True

    accion = spell_action(spell, _spellcasting(level=18))
    assert isinstance(accion.effect, AreaSaveAction)
    assert accion.effect.effect.dc == 20
    assert accion.effect.effect.damage == "12d6"


def test_un_hechizo_de_nivel_2_con_concentracion_y_salvacion_repetida():
    raw = _spell_data("hold-person")
    spell = parse_spell(raw, "Test", _spellcasting(level=18))
    assert spell.kind == "condition"
    assert spell.level == 2
    assert spell.concentration is True
    assert spell.condition.condition is Condition.PARALYZED
    assert spell.condition.save_ability == "wis"
    assert spell.condition.repeat_save is True

    accion = spell_action(spell, _spellcasting(level=18))
    assert accion.concentration is True
    assert accion.duration_rounds == 10       # "Concentration, 1 minute"


def test_el_upcast_reescala_el_dano_y_la_curacion():
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18,
                      ability_mod=6)
    mm = parse_spell(_spell_data("magic-missile"), "Test", sc)
    # 3 dardos base, 1d4+1 cada uno
    assert mm.elements == 3
    assert mm.damage == "1d4+1"
    base_action = spell_action(mm, sc)
    assert base_action.effect.damage == "1d4+1"
    assert base_action.effect.elements == 3
    subido = spell_action(mm, sc, slot_level=3)
    # slot 3 = 5 dardos (3 base + 2 extra), cada uno 1d4+1
    assert subido.effect.damage == "1d4+1"
    assert subido.effect.elements == 5
    assert subido.spell.level == 1

    cw = parse_spell(_spell_data("cure-wounds"), "Test", sc)
    assert cw.heal == "2d8+6"           # PHB 2024: 2d8 de base
    assert spell_action(cw, sc).effect.effect.heal == "2d8+6"
    cura3 = spell_action(cw, sc, slot_level=3)
    assert cura3.effect.effect.heal == "6d8+6"

    rayo = parse_spell(_spell_data("ray-of-frost"), "Test", sc)
    subido2 = spell_action(rayo, sc, slot_level=5)
    assert subido2.effect.attack.damage == rayo.damage


def test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo():
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    sc = parse_spellcasting(data)
    assert sc.attack_bonus == 12
    assert sc.ability_mod == 5         # 12 = +5 INT + 7 competencia (prof. 7)
    assert sc.heal_modifier == 5
    spell = parse_spell(_spell_data("cure-wounds"), "Test", sc)
    assert spell.kind == "heal"
    assert spell.heal == "2d8+5"       # no 2d8+12 (el bono incluye competencia)
    assert Spellcasting(attack_bonus=12).heal_modifier == 12


def test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo():
    data = json.loads((FIXTURES / "lich-2024.json").read_text(encoding="utf-8"))
    sc_api = parse_spellcasting(data)
    assert sc_api.slots == {}, "la API de 2024 no trae pools de slots"
    sc_local = Spellcasting()
    sc_local.initialize_slots(sc_api.level)      # nivel 17 estimado
    esperado = {0: None}
    esperado.update({indice: cantidad for indice, cantidad
                     in enumerate(FULL_CASTER_SLOTS[sc_api.level], start=1)
                     if cantidad > 0})
    assert sc_local.slots == esperado
    bajo = Spellcasting()
    bajo.initialize_slots(1)
    assert bajo.slots == {0: None, 1: 2}  # nivel 1: solo dos de nivel 1


def test_el_import_estrella_de_spells_no_falla():
    exec("from dnd_sim.rules.spells import *", {})   # no debe lanzar AttributeError


# --- Acción bonus y reacciones --------------------------------------------- #

def test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase():
    spell = Spell(name="Llamas", level=1, kind="fixed", damage="1d6",
                  damage_type="fire", action_type=ActionType.BONUS_ACTION)
    accion = spell_action(spell, Spellcasting())
    assert accion.action_type is ActionType.BONUS_ACTION
    assert accion.effect.action_type is ActionType.BONUS_ACTION
    assert accion.can_use(TurnResources(action_used=True))
    assert not accion.can_use(TurnResources(bonus_action_used=True))
    assert not accion.can_use(
        TurnResources(action_used=True, bonus_action_used=True))


def test_las_reacciones_se_disparan_al_recibir_dano_y_se_recargan():
    raw = _spell_data("hellish-rebuke")
    spell = parse_spell(raw, "Test", _spellcasting())
    assert spell.action_type is ActionType.REACTION
    accion = spell_action(spell, _spellcasting())
    assert accion.effect.action_type is ActionType.REACTION

    atacante = _pj("Atacante")
    defensor = _npc("Defensor", hp=100)
    defensor.actions = [accion]
    log: list = []
    ctx = CombatContext(rng=random.Random(9), actor=atacante,
                        combatants=[atacante, defensor], round=1,
                        log=log, verbose=True, resources=TurnResources(),
                        action_uses={})

    assert trigger_reaction(defensor, ctx) is True
    assert defensor.state.reaction_used is True
    assert any("reacciona con Hellish Rebuke" in linea for linea in log)
    assert ctx.action_uses.get("Hellish Rebuke") == 1
    assert trigger_reaction(defensor, ctx) is False
    begin_turn(defensor, ctx)
    assert defensor.state.reaction_used is False
    assert trigger_reaction(defensor, ctx) is True


def test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion():
    raw = _spell_data("hellish-rebuke")
    accion = spell_action(parse_spell(raw, "Test", _spellcasting()),
                          _spellcasting())
    atacante = _pj("Atacante")
    defensor = _npc("Defensor", hp=200)
    defensor.actions = [accion]
    log: list = []
    ctx = CombatContext(rng=random.Random(3), actor=atacante,
                        combatants=[atacante, defensor], round=1,
                        log=log, verbose=True, resources=TurnResources(),
                        action_uses={})
    from dnd_sim.model.attack import Attack

    atk = Attack("Espada", "1d8", ability="str", attack_bonus=12,
                 damage_bonus=0)
    attack_roll(atacante, defensor, atk, ctx.rng, log, ctx=ctx)
    assert defensor.state.reaction_used is True
    assert any("reacciona con Hellish Rebuke" in linea for linea in log)


def test_la_reaccion_gasta_su_uso_propio():
    data = _monstruo_lanzador([("hellish-rebuke", "Hellish Rebuke", 1)],
                              {"1": {"type": "per day", "times": 4}})
    acciones = build_spell_actions(data, "Test", get_spell=_desde_fixture)
    assert len(acciones) == 1
    accion = acciones[0]
    pool = accion.usage
    assert pool.uses_max == 4

    lanzador = _npc("Lanzador", hp=100)
    lanzador.actions = [accion]
    objetivo = _pj("Objetivo")
    ctx = CombatContext(rng=random.Random(5), actor=lanzador,
                        combatants=[lanzador, objetivo], round=1,
                        log=[], verbose=True, resources=TurnResources(),
                        action_uses={})
    assert trigger_reaction(lanzador, ctx) is True
    assert pool.uses_left == 3
    for _ in range(pool.uses_left):
        pool.spend()
    begin_turn(lanzador, ctx)
    assert trigger_reaction(lanzador, ctx) is False

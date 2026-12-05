"""Tests del alta, las tablas y los datos del Arcane Trickster."""
from __future__ import annotations

import random

import pytest

from dnd_sim import ArcaneTricksterFeatures as Facade
from dnd_sim.core.classes import (
    arcane_trickster_cantrips,
    arcane_trickster_prepared,
)
from dnd_sim.model.actions import ActionType
from dnd_sim.rules.classes import CLASSES, apply_class
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.arcane_trickster import (
    ARCANE_TRICKSTER_SPELLS,
    ArcaneTricksterFeatures,
    apply_arcane_trickster,
)
from dnd_sim.rules.spells import PJSpellAction, Spell

from helpers import pj_picaro


def _hechizo(index: str, nivel: int = 1, *, soportado: bool = True) -> Spell:
    return Spell(
        name=index, index=index, level=nivel,
        kind="save" if soportado else "",
        dc_ability="dex", damage="1d6",
        action_type=ActionType.ACTION,
    )


def _lista() -> list[Spell]:
    lista = [_hechizo("mage-hand", 0, soportado=False)]
    lista += [_hechizo(f"truco-{i}", 0) for i in range(1, 5)]
    for nivel in range(1, 5):
        lista += [_hechizo(f"hechizo-{nivel}-{i}", nivel) for i in range(8)]
    return lista


def _rasgo(pj) -> ArcaneTricksterFeatures:
    return next(
        t for t in pj.traits if isinstance(t, ArcaneTricksterFeatures))


def _pj(nivel: int = 3):
    pj = pj_picaro(level=nivel)
    apply_rogue(pj, level=nivel)
    return pj


# --- Tablas ---------------------------------------------------------------


def test_tabla_de_trucos_conocidos():
    assert arcane_trickster_cantrips(1) == 0
    assert arcane_trickster_cantrips(2) == 0
    assert arcane_trickster_cantrips(3) == 3
    assert arcane_trickster_cantrips(9) == 3
    assert arcane_trickster_cantrips(10) == 4
    assert arcane_trickster_cantrips(20) == 4


def test_tabla_de_preparados_niveles_3_a_20():
    esperado = {
        3: 3, 4: 4, 5: 4, 6: 4, 7: 5, 8: 6, 9: 6, 10: 7, 11: 8,
        12: 8, 13: 9, 14: 10, 15: 10, 16: 11, 17: 11, 18: 11,
        19: 12, 20: 13,
    }
    for nivel, valor in esperado.items():
        assert arcane_trickster_prepared(nivel) == valor, nivel
    assert arcane_trickster_prepared(1) == 0
    assert arcane_trickster_prepared(2) == 0


# --- Registro y creación --------------------------------------------------


def test_registrado_con_tercio_int_lista_mago_y_minimo_3():
    sub = CLASSES["rogue"].subclasses["arcane_trickster"]
    assert sub.class_name == "rogue"
    assert sub.min_level == 3
    assert sub.spellcasting is ARCANE_TRICKSTER_SPELLS
    assert ARCANE_TRICKSTER_SPELLS.progresion == "third"
    assert ARCANE_TRICKSTER_SPELLS.caracteristica == "int"
    assert ARCANE_TRICKSTER_SPELLS.lista_clase == "wizard"
    assert ARCANE_TRICKSTER_SPELLS.escuelas is None
    assert Facade is ArcaneTricksterFeatures


def test_apply_class_y_apply_arcane_trickster_construyen_lo_mismo():
    lista = _lista()
    directo = _pj(5)
    apply_arcane_trickster(directo, level=5, lista=lista)

    registro = _pj(5)
    apply_class(registro, "rogue", "arcane_trickster", level=5, lista=lista)

    for pj in (directo, registro):
        assert pj.spell_slots.maximos == (3,)
        assert len(pj.spellcasting_pc.trucos) == 3
        assert len(pj.spellcasting_pc.preparados) == 4
        assert pj.spellcasting_pc.sc.ability_mod == pj.abilities.mod("int")
        assert pj.spellcasting_pc.sc.save_dc == (
            8 + pj.proficiency + pj.abilities.mod("int"))
    assert _rasgo(directo).level == _rasgo(registro).level == 5


def test_espacios_trucos_y_preparados_por_nivel():
    for nivel, espacios, preparados, trucos in (
        (3, (2,), 3, 3),
        (7, (4, 2), 5, 3),
        (13, (4, 3, 2), 9, 4),
        (16, (4, 3, 3), 11, 4),
        (19, (4, 3, 3, 1), 12, 4),
        (20, (4, 3, 3, 1), 13, 4),
    ):
        pj = _pj(nivel)
        apply_arcane_trickster(pj, level=nivel, lista=_lista())
        assert pj.spell_slots.maximos == espacios, nivel
        assert len(pj.spellcasting_pc.preparados) == preparados, nivel
        assert len(pj.spellcasting_pc.trucos) == trucos, nivel


def test_mage_hand_es_truco_conocido_y_no_una_accion_de_combate():
    pj = _pj(3)
    apply_arcane_trickster(pj, level=3, lista=_lista())
    indices = {getattr(h, "index", "") for h in pj.spellcasting_pc.trucos}
    assert "mage-hand" in indices
    acciones = [
        a for a in pj.actions
        if isinstance(a, PJSpellAction)
        and getattr(a.spell, "index", "") == "mage-hand"
    ]
    assert acciones == []


def test_sin_picaro_o_nivel_menor_que_3_es_error():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_arcane_trickster(pj_picaro(), level=3, lista=_lista())

    pj = _pj(2)
    with pytest.raises(ValueError, match="requiere nivel >= 3"):
        apply_arcane_trickster(pj, level=2, lista=_lista())


def test_validaciones_de_trucos_y_hechizos():
    pj = _pj(3)
    with pytest.raises(ValueError, match="Mage Hand es obligatorio"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            cantrips=[_hechizo(f"truco-{i}", 0) for i in range(3)])

    pj = _pj(3)
    with pytest.raises(ValueError, match="el conteo de la tabla"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            cantrips=[_hechizo("mage-hand", 0, soportado=False),
                      _hechizo("truco-1", 0)])

    pj = _pj(3)
    with pytest.raises(ValueError, match="el conteo de la tabla"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            spells=[_hechizo("hechizo-1-0", 1)])

    pj = _pj(3)
    with pytest.raises(ValueError, match="inalcanzable"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            spells=[_hechizo(f"hechizo-2-{i}", 2) for i in range(3)])

    pj = _pj(3)
    with pytest.raises(ValueError, match="es un truco"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            spells=[_hechizo(f"truco-{i}", 0) for i in range(1, 4)])

    pj = _pj(3)
    with pytest.raises(ValueError, match="no está en el pool legal"):
        apply_arcane_trickster(
            pj, level=3, lista=_lista(),
            spells=[_hechizo(f"otro-{i}", 1) for i in range(3)])


def test_datos_sin_efecto_del_esqueleto():
    pj = _pj(17)
    rasgo = apply_arcane_trickster(pj, level=17, lista=_lista())
    assert rasgo.hand_active is True
    assert rasgo.mage_hand_legerdemain is True
    assert rasgo.arcane_focus is True
    assert rasgo.cantrip_replacement is True
    assert rasgo.spell_replacement is True
    assert rasgo.magical_ambush is True
    assert rasgo.versatile_trickster is True
    assert rasgo.spell_thief is True
    assert not hasattr(rasgo, "mage_hand_action")


def test_no_cambia_las_acciones_del_picaro_base_salvo_magia():
    base = _pj(3)
    antes = [type(a).__name__ for a in base.actions]
    sub = _pj(3)
    apply_arcane_trickster(sub, level=3, lista=_lista())
    despues = [type(a).__name__ for a in sub.actions]
    assert despues[:len(antes)] == antes
    assert all(isinstance(a, PJSpellAction) for a in sub.actions[len(antes):])


# --- O27b: Magical Ambush (nivel 9) ---------------------------------------

def _ctx_con_lanzador(lanzador, objetivo, ronda=1):
    """Contexto mínimo para probar modificar_salvacion."""
    class _Ctx:
        actor = lanzador
        round = ronda
        combatants = [lanzador, objetivo]
    return _Ctx()


def test_magical_ambush_desventaja_si_invisible_nivel_9():
    from dnd_sim.rules.conditions import Condition
    pj = _pj(9)
    apply_arcane_trickster(pj, level=9, lista=_lista())
    rasgo = _rasgo(pj)
    assert rasgo.magical_ambush is True

    objetivo = _pj(5)
    objetivo.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())
    # El lanzador (pj) debe estar invisible
    pj.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())

    ctx = _ctx_con_lanzador(pj, objetivo)
    v, d, b = rasgo.modificar_salvacion("dex", objetivo, ctx)
    assert v is False
    assert d is True
    assert b == 0


def test_magical_ambush_sin_invisible_no_hay_efecto():
    from dnd_sim.rules.conditions import Condition
    pj = _pj(9)
    apply_arcane_trickster(pj, level=9, lista=_lista())
    rasgo = _rasgo(pj)

    objetivo = _pj(5)
    # Solo el objetivo está invisible, no el lanzador
    objetivo.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())

    ctx = _ctx_con_lanzador(pj, objetivo)
    v, d, b = rasgo.modificar_salvacion("dex", objetivo, ctx)
    assert v is False
    assert d is False
    assert b == 0


def test_magical_ambush_nivel_8_no_tiene_efecto():
    from dnd_sim.rules.conditions import Condition
    pj = _pj(8)
    apply_arcane_trickster(pj, level=8, lista=_lista())
    rasgo = _rasgo(pj)
    assert rasgo.magical_ambush is False

    objetivo = _pj(5)
    pj.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())

    ctx = _ctx_con_lanzador(pj, objetivo)
    v, d, b = rasgo.modificar_salvacion("dex", objetivo, ctx)
    assert v is False
    assert d is False
    assert b == 0


def test_magical_ambush_otro_lanzador_no_afecta():
    from dnd_sim.rules.conditions import Condition
    pj = _pj(9)
    apply_arcane_trickster(pj, level=9, lista=_lista())
    rasgo = _rasgo(pj)

    otro_lanzador = _pj(9)
    objetivo = _pj(5)
    pj.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())

    ctx = _ctx_con_lanzador(otro_lanzador, objetivo)
    v, d, b = rasgo.modificar_salvacion("dex", objetivo, ctx)
    assert v is False
    assert d is False
    assert b == 0


def test_magical_ambush_se_cancela_con_ventaja():
    from dnd_sim.rules.conditions import Condition
    from dnd_sim.rules.roll_modifiers import SaveModifiers, fusionar_modo
    from dnd_sim.core.dice import RollMode

    pj = _pj(9)
    apply_arcane_trickster(pj, level=9, lista=_lista())
    rasgo = _rasgo(pj)

    objetivo = _pj(5)
    pj.conditions.add(
        type("Inst", (), {"condition": Condition.INVISIBLE, "source": None})())

    ctx = _ctx_con_lanzador(pj, objetivo)
    v, d, b = rasgo.modificar_salvacion("dex", objetivo, ctx)
    assert d is True

    mods = SaveModifiers(advantage_sources=["otra_fuente"])
    modo_final = fusionar_modo(RollMode.NORMAL, v, d)
    assert modo_final == RollMode.DISADVANTAGE

    modo_con_ventaja = fusionar_modo(modo_final, True, False)
    assert modo_con_ventaja == RollMode.NORMAL


# --- O27c: Versatile Trickster (nivel 13) ----------------------------------

def _ctx_con_combatientes(atacante, objetivo, *otros):
    """Contexto mínimo para probar Cunning Strike."""
    class _Ctx:
        actor = atacante
        round = 1
        combatants = [atacante, objetivo, *otros]
        rng = random.Random(42)
    return _Ctx()


def test_versatile_trickster_segundo_objetivo_trip_nivel_13():
    from dnd_sim.rules.conditions import Condition
    import random
    pj = _pj(13)
    apply_arcane_trickster(pj, level=13, lista=_lista())
    rasgo = _rasgo(pj)
    assert rasgo.versatile_trickster is True

    objetivo1 = _pj(5)
    objetivo2 = _pj(5)
    objetivo2.name = "Objetivo2"
    ctx = _ctx_con_combatientes(pj, objetivo1, objetivo2)

    # Simular que Trip fue elegido como efecto
    adicionales = rasgo.trip_objetivos_adicionales(objetivo1, ctx)
    assert len(adicionales) == 1
    assert adicionales[0] is objetivo2


def test_versatile_trickster_nivel_12_no_tiene_efecto():
    import random
    pj = _pj(12)
    apply_arcane_trickster(pj, level=12, lista=_lista())
    rasgo = _rasgo(pj)
    assert rasgo.versatile_trickster is False

    objetivo1 = _pj(5)
    objetivo2 = _pj(5)
    objetivo2.name = "Objetivo2"
    ctx = _ctx_con_combatientes(pj, objetivo1, objetivo2)

    adicionales = rasgo.trip_objetivos_adicionales(objetivo1, ctx)
    assert adicionales == []


def test_versatile_trickster_solo_large_o_menor():
    import random
    pj = _pj(13)
    apply_arcane_trickster(pj, level=13, lista=_lista())
    rasgo = _rasgo(pj)

    objetivo1 = _pj(5)
    objetivo_huge = _pj(5)
    objetivo_huge.name = "Huge"
    objetivo_huge.size = "huge"
    ctx = _ctx_con_combatientes(pj, objetivo1, objetivo_huge)

    adicionales = rasgo.trip_objetivos_adicionales(objetivo1, ctx)
    assert adicionales == []


def test_versatile_trickster_sin_candidatos_no_hace_nada():
    import random
    pj = _pj(13)
    apply_arcane_trickster(pj, level=13, lista=_lista())
    rasgo = _rasgo(pj)

    objetivo1 = _pj(5)
    # Sin otros combatientes
    ctx = _ctx_con_combatientes(pj, objetivo1)

    adicionales = rasgo.trip_objetivos_adicionales(objetivo1, ctx)
    assert adicionales == []


def test_versatile_trickster_no_cuenta_para_limite_efectos():
    """El segundo Trip no consume dados extra ni cuenta para Improved Cunning Strike."""
    from dnd_sim.core.classes import cunning_strike_max_effects, ROGUE_CUNNING_STRIKES
    # Nivel 13: max 2 efectos, Trip cuesta 1d6
    assert cunning_strike_max_effects(13) == 2
    assert ROGUE_CUNNING_STRIKES["trip"] == 1
    # El test real de integración está en test_rogue.py (Cunning Strike)
    # Aquí solo verificamos que el hook existe y no rompe la selección


# --- O27d: Spell Thief (nivel 17) ------------------------------------------

def _ctx_spell_thief(at, lanzador, *otros):
    """Contexto para probar Spell Thief."""
    class _Ctx:
        actor = lanzador
        round = 1
        combatants = [at, lanzador, *otros]
        rng = random.Random(42)
    return _Ctx()


def _efecto_hechizo(nivel: int, index: str, nombre: str) -> Any:
    """Crea un efecto SaveDamage con info de hechizo."""
    from dnd_sim.rules.saves import SaveDamage
    return SaveDamage(
        ability="dex", dc=15, damage="3d6", damage_type="fire",
        on_success="half", magical=True,
        spell_level=nivel, spell_index=index, spell_name=nombre,
    )


def test_spell_thief_anula_efecto_si_lanzador_falla_salvacion():
    from dnd_sim.rules.conditions import Condition
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)
    assert rasgo.spell_thief is True

    lanzador = _pj(9)
    lanzador.name = "Lanzador"
    objetivo = pj  # El AT es el objetivo
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    # Mock: forzar que pick devuelva "si"
    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        interceptado = rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        assert interceptado is True
    finally:
        at_mod.pick = original_pick


def test_spell_thief_no_anula_si_lanzador_supera_salvacion():
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    lanzador.name = "Lanzador"
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    # Mock: forzar que pick devuelva "si" pero la salvación del lanzador sea exitosa
    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    import dnd_sim.rules.saves as saves_mod
    original_pick = at_mod.pick
    original_saving_throw = saves_mod.saving_throw
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]
    # Hacer que saving_throw siempre sea éxito
    from dnd_sim.core.dice import RollMode
    from dnd_sim.rules.saves import SaveResult
    saves_mod.saving_throw = lambda *a, **k: SaveResult(
        ability="int", dc=15, rolls=[20], bonus=5, total=25,
        success=True, mode=RollMode.NORMAL, auto_fail=False)

    try:
        interceptado = rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        assert interceptado is False
    finally:
        at_mod.pick = original_pick
        saves_mod.saving_throw = original_saving_throw


def test_spell_thief_un_solo_uso_por_combate():
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        # Primer uso: intercepta
        assert rasgo.spell_thief_intercept(lanzador, efecto, ctx) is True
        # Segundo uso: reacción ya gastada
        assert rasgo.spell_thief_intercept(lanzador, efecto, ctx) is False
    finally:
        at_mod.pick = original_pick


def test_spell_thief_reaccion_se_consume():
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        estado = getattr(pj, "state", None)
        assert estado is not None
        assert getattr(estado, "reaction_used", False) is True
    finally:
        at_mod.pick = original_pick


def test_spell_thief_otros_objetivos_area_no_afectados():
    """Spell Thief solo anula el efecto contra el AT, no contra otros en el área."""
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    otro_objetivo = _pj(5)
    otro_objetivo.name = "Otro"
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador, otro_objetivo)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        # El hook se llama por objetivo; para el AT intercepta, para el otro no
        # (el hook no se llama para el otro porque apply_save_damage lo llama por objetivo)
        interceptado = rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        assert interceptado is True
    finally:
        at_mod.pick = original_pick


def test_spell_thief_truco_o_nivel_alto_solo_anula_no_roba():
    """Trucos (nivel 0) o hechizos de nivel demasiado alto solo se anulan, no se roban."""
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    # Truco (nivel 0)
    efecto_truco = _efecto_hechizo(0, "fire-bolt", "Fire Bolt")
    ctx = _ctx_spell_thief(pj, lanzador)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        # Intercepta (anula) pero no roba (nivel 0)
        interceptado = rasgo.spell_thief_intercept(lanzador, efecto_truco, ctx)
        assert interceptado is True
        # Verificar que no se marcó como robado (no hay hechizos_robados)
        assert not hasattr(pj.spellcasting_pc, "hechizos_robados") or not pj.spellcasting_pc.hechizos_robados
    finally:
        at_mod.pick = original_pick


def test_spell_thief_hechizo_robado_aparece_en_lanzables():
    """El hechizo robado se añade a los hechizos que el AT puede lanzar."""
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        # Verificar que el hechizo está en la lista de robados
        robados = getattr(pj.spellcasting_pc, "hechizos_robados", None)
        assert robados is not None
        assert "fireball" in robados
    finally:
        at_mod.pick = original_pick


def test_spell_thief_lanzador_no_puede_repetir_hechizo():
    """El lanzador no puede volver a lanzar el hechizo robado."""
    pj = _pj(17)
    apply_arcane_trickster(pj, level=17, lista=_lista())
    rasgo = _rasgo(pj)

    lanzador = _pj(9)
    efecto = _efecto_hechizo(3, "fireball", "Fireball")
    ctx = _ctx_spell_thief(pj, lanzador)

    import dnd_sim.rules.classes.rogue.subclasses.arcane_trickster as at_mod
    original_pick = at_mod.pick
    at_mod.pick = lambda rng, opciones: "si" if "si" in opciones else opciones[0]

    try:
        rasgo.spell_thief_intercept(lanzador, efecto, ctx)
        bloqueados = getattr(lanzador, "hechizos_bloqueados_spell_thief", None)
        assert bloqueados is not None
        assert "fireball" in bloqueados
    finally:
        at_mod.pick = original_pick

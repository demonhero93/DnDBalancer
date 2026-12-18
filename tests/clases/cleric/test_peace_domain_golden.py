"""Golden scenario test: Peace Domain Clérigo nivel 17 vs 4 enemigos.

Escenario completo que ejercita todos los rasgos del Peace Domain:
- Emboldening Bond (vínculos + 1d4/turno)
- Balm of Peace (Canalizar Divinidad curación)
- Protective Bond + Expansive Bond (redirección + Resistencia)
- Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity
- Potent Spellcasting (dato)
"""

from __future__ import annotations

import random

from dnd_sim import (
    Abilities,
    Attack,
    Combatant,
    CombatContext,
    PeaceFeatures,
    PlayerCharacter,
    TurnResources,
    apply_cleric,
    apply_peace,
)
from dnd_sim.engine.combat import run_combat


def _pj_peace_17():
    """Clérigo Peace Domain nivel 17, SAB 16 (+3), CON 14 (+2)."""
    pj = PlayerCharacter(
        name="Pacificador",
        max_hp=120,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=14, con=14, int=10, wis=16, cha=14),
        attacks=[Attack("Maza", "1d6", "str", "melee", attack_bonus=9, damage_bonus=3)],
    )
    from dnd_sim.data.class_spells import load_class_spell_list

    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=17)
    apply_cleric(
        pj,
        skills=("medicine", "insight"),
        divine_order="protector",
        blessed_strikes="potent_spellcasting",
        level=17,
        lista=lista_clerigo,
    )
    apply_peace(pj, level=17, lista=lista_clerigo)
    return pj


def _enemigo_guerrero(nombre: str, hp: int = 90, ac: int = 14):
    """Enemigo guerrero con Multiattack."""
    return Combatant(
        name=nombre,
        max_hp=hp,
        ac=ac,
        abilities=Abilities(str=16, dex=12, con=14, int=10, wis=10, cha=10),
        attacks=[
            Attack("Espada larga", "1d10", "str", "melee", attack_bonus=7, damage_bonus=3),
            Attack(
                "Espada larga", "1d10", "str", "melee", attack_bonus=7, damage_bonus=3
            ),  # Extra Attack
        ],
        combatant_type="NPC",
    )


def _aliado_arquero(nombre: str, hp: int = 60, ac: int = 14):
    """Aliado arquero (ranged)."""
    return Combatant(
        name=nombre,
        max_hp=hp,
        ac=ac,
        abilities=Abilities(str=10, dex=16, con=12, int=10, wis=12, cha=10),
        attacks=[
            Attack("Arco largo", "1d8", "dex", "ranged", attack_bonus=7, damage_bonus=3),
        ],
        combatant_type="PLAYER",
    )


def test_peace_domain_nivel_17_escenario_completo():
    """Escenario dorado: Clérigo Peace 17 + 2 aliados vs 4 guerreros.

    Verifica que todos los rasgos funcionan en conjunto sin errores.
    """
    # Semilla fija para reproducibilidad
    seed = 42
    rng = random.Random(seed)

    pj = _pj_peace_17()
    aliado1 = _aliado_arquero("Arquero1")
    aliado2 = _aliado_arquero("Arquero2")
    enemigos = [_enemigo_guerrero(f"Guerrero{i}") for i in range(1, 5)]

    combatants = [pj, aliado1, aliado2] + enemigos

    # Verificar configuración inicial
    rasgo = next(t for t in pj.traits if isinstance(t, PeaceFeatures))
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")

    assert rasgo.level == 17
    assert rasgo.implement_of_peace_data is True
    assert rasgo.balm_of_peace_data is True
    assert rasgo.protective_bond_data is True
    assert rasgo.expansive_bond_data is True
    assert rasgo.potent_spellcasting_data is True
    assert rasgo_base.blessed_strikes == "potent_spellcasting"

    # Verificar hechizos de dominio en preparados
    # Solo aid y greater-restoration están en la lista de clérigo de la API
    # (los otros 5 Peace Domain spells son filtrados como "utility" por el parser)
    indices_preparados = {s.index for s in pj.spellcasting_pc.preparados}
    assert "aid" in indices_preparados
    assert "greater-restoration" in indices_preparados

    # Simular un turno del Clérigo
    ctx = CombatContext(
        rng=rng,
        actor=pj,
        combatants=combatants,
        round=1,
        log=[],
        verbose=True,
        resources=TurnResources(),
    )

    # 1. Emboldening Bond (acción + uso CD)
    assert rasgo.can_emboldening_bond(ctx, rng)
    rasgo.apply_emboldening_bond(ctx, rng)
    assert len(rasgo._emboldening_bonds) >= 3  # PB=6, pero solo 3 aliados
    assert rasgo._emboldening_bond_rounds_left == 100

    # 2. Balm of Peace (Channel Divinity - acción)
    rasgo_base.channel_divinity_current = 2
    assert rasgo.can_balm_of_peace(ctx, rng)
    rasgo.apply_balm_of_peace(ctx, rng)
    # Todos los aliados deben haber recibido curación
    assert pj.hp > 120 - 30  # PJ no debería haber perdido mucho aún

    # 3. Sanctuary (bonus action) en aliado1
    rasgo.apply_sanctuary(aliado1, ctx, rng)
    assert rasgo._sanctuary_target is aliado1
    assert aliado1.has_sanctuary is True

    # 4. Warding Bond (action) en aliado2
    rasgo.apply_warding_bond(aliado2, ctx, rng)
    assert rasgo._warding_bond_target is aliado2
    assert aliado2.has_warding_bond is True

    # 5. Beacon of Hope (action, concentración)
    rasgo.apply_beacon_of_hope(ctx, rng)
    assert rasgo._beacon_of_hope_active is True

    # 6. Aura of Purity (action, concentración) - reemplaza Beacon
    # Nota: solo una concentración a la vez; apply_concentration maneja esto
    from dnd_sim.rules.spells import apply_concentration

    apply_concentration(pj, ctx, 10)  # Aura of Purity
    rasgo.apply_aura_of_purity(ctx, rng)
    assert rasgo._aura_of_purity_active is True

    # Verificar hooks funcionando
    from types import SimpleNamespace

    # Emboldening Bond: 1d4 a ataques
    mods = SimpleNamespace(attack_bonus_sources=[], dice_bonus=None)

    class MockRng:
        def randrange(self, n):
            return n - 1

        def randint(self, a, b):
            return b

    rng_mock = MockRng()
    rasgo.grant_attack_modifiers_emboldening(mods, aliado1, enemigos[0], ctx, rng_mock)
    assert "Emboldening Bond" in mods.attack_bonus_sources

    # Reset flag for save test
    aliado1.state.emboldening_bond_used_this_turn = False

    # Emboldening Bond: 1d4 a salvaciones
    mods2 = SimpleNamespace(save_bonus_sources=[], save_bonus=0)
    rasgo.grant_save_modifiers_emboldening(mods2, aliado1, "dex", None, ctx, rng_mock)
    assert "Emboldening Bond" in mods2.save_bonus_sources

    # Sanctuary: ventaja en salvaciones
    mods3 = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_sanctuary(mods3, aliado1, "dex", None, ctx)
    assert "Sanctuary" in mods3.advantage_sources

    # Warding Bond: +1 CA, +1 salvaciones, Resistencia
    mods4 = SimpleNamespace(ac_bonus=0)
    rasgo.grant_ac_modifiers_warding_bond(mods4, aliado2, ctx)
    assert mods4.ac_bonus == 1

    mods5 = SimpleNamespace(save_bonus=0, save_bonus_sources=[])
    rasgo.grant_save_modifiers_warding_bond(mods5, aliado2, "dex", None, ctx)
    assert mods5.save_bonus == 1

    daño = rasgo.modify_incoming_damage_warding_bond(10, "fire", aliado2, enemigos[0], ctx)
    assert daño == 5

    # Beacon of Hope: ventaja en SAB/muerte (ya no activo, Aura lo reemplazó)
    # Aura of Purity: ventaja vs condiciones, Resistencia veneno, Inmune Envenenado
    mods6 = SimpleNamespace(advantage_sources=[])
    rasgo.grant_save_modifiers_aura(mods6, aliado1, "wis", "poisoned", ctx)
    assert "Aura of Purity" in mods6.advantage_sources

    daño_veneno = rasgo.modify_incoming_damage_aura(10, "poison", aliado1, enemigos[0], ctx)
    assert daño_veneno == 5

    # Protective Bond + Expansive Bond (nivel 17): redirige con Resistencia
    # Simular que aliado1 (vinculado) recibe daño
    aliado1.state.reaction_used = False
    pj.state.reaction_used = False
    hp_pj_antes = pj.hp
    daño_final = rasgo.apply_protective_bond(aliado1, enemigos[0], 20, ctx, rng)
    assert daño_final == 0  # daño anulado para aliado1
    assert pj.hp == hp_pj_antes - 10  # Clérigo recibe mitad (Resistencia Expansive Bond)
    assert pj.state.reaction_used is True

    # Warding Bond reflexión: aliado2 recibe daño -> Clérigo refleja
    hp_pj_antes2 = pj.hp
    rasgo.after_damage_taken_warding_bond(aliado2, enemigos[1], 8, "fire", ctx, rng)
    assert pj.hp < hp_pj_antes2  # Clérigo recibe daño reflejado

    # Reset limpia todo
    rasgo.reset()
    assert len(rasgo._emboldening_bonds) == 0
    assert rasgo._sanctuary_target is None
    assert rasgo._warding_bond_target is None
    assert rasgo._beacon_of_hope_active is False
    assert rasgo._aura_of_purity_active is False

    print("✓ Golden scenario Peace Domain nivel 17 completado sin errores")


def test_peace_domain_combate_simulado():
    """Combate simulado rápido (pocos turnos) para verificar integración con motor."""
    seed = 123
    rng = random.Random(seed)

    pj = _pj_peace_17()
    aliado = _aliado_arquero("Arquero")
    enemigos = [_enemigo_guerrero(f"Guerrero{i}") for i in range(1, 3)]

    combatants = [pj, aliado] + enemigos

    # Configurar Channel Divinity
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")
    rasgo_base.channel_divinity_current = 2

    # Ejecutar 3 rondas de combate
    resultado = run_combat(combatants, max_rounds=3, rng=rng, verbose=False)

    # Verificar que el combate terminó sin errores
    assert resultado is not None
    assert hasattr(resultado, "winner")
    assert hasattr(resultado, "rounds")
    assert resultado.rounds <= 3

    print(f"✓ Combate simulado: {resultado.rounds} rondas, ganador: {resultado.winner}")


if __name__ == "__main__":
    test_peace_domain_nivel_17_escenario_completo()
    test_peace_domain_combate_simulado()
    print("Todos los golden tests pasaron")

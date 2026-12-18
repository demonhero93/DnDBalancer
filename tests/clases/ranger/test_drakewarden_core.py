"""Tests de cifras del Drakewarden (Fizban's Treasury of Dragons).

Valida que el drake se crea con las cifras correctas según tabla 4.4:
Nivel  PB  CA  PG  Bono mord  Daño base  Dados esencia  Tamaño  Aliento
3      +2  16  20  +5         1d6+2      0              Small   no
5      +3  17  30  +6         1d6+3      0              Small   no
7      +3  17  40  +6         1d6+3      1d6            Medium  no
11     +4  18  60  +7         1d6+4      1d6            Medium  8d6
15     +5  19  80  +8         1d6+5      2d6            Large   10d6
20     +6  20  105 +9         1d6+6      2d6            Large   10d6
"""

import pytest
from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass


def _make_ranger(level: int, wis: int = 14) -> PlayerCharacter:
    """Crea un Ranger base para testing."""
    return PlayerCharacter(
        name=f"Ranger {level}",
        max_hp=10 + level * 5,
        ac=14,
        level=level,
        abilities=Abilities(str=12, dex=14, con=13, int=10, wis=wis, cha=11),
        attacks=[
            Attack(
                name="Longbow",
                damage="1d8",
                ability="dex",
                proficient=True,
                attack_bonus=2,
                range_type=AttackRange.RANGED,
                damage_type="piercing",
            )
        ],
    )


class TestDrakewardenCifras:
    """Tests de cifras del Drake Companion según tabla 4.4."""

    @pytest.mark.parametrize(
        "level,wis,expected",
        [
            (
                3,
                14,
                {
                    "hp": 20,
                    "ac": 16,
                    "bite_bonus": 5,
                    "base_dmg": "1d6 + 2",
                    "essence": "0",
                    "size": "small",
                    "breath": "0",
                },
            ),
            (
                5,
                14,
                {
                    "hp": 30,
                    "ac": 17,
                    "bite_bonus": 6,
                    "base_dmg": "1d6 + 3",
                    "essence": "0",
                    "size": "small",
                    "breath": "0",
                },
            ),
            (
                7,
                14,
                {
                    "hp": 40,
                    "ac": 17,
                    "bite_bonus": 6,
                    "base_dmg": "1d6 + 3",
                    "essence": "1d6",
                    "size": "medium",
                    "breath": "0",
                },
            ),
            (
                11,
                14,
                {
                    "hp": 60,
                    "ac": 18,
                    "bite_bonus": 7,
                    "base_dmg": "1d6 + 4",
                    "essence": "1d6",
                    "size": "medium",
                    "breath": "8d6",
                },
            ),
            (
                15,
                14,
                {
                    "hp": 80,
                    "ac": 19,
                    "bite_bonus": 8,
                    "base_dmg": "1d6 + 5",
                    "essence": "2d6",
                    "size": "large",
                    "breath": "10d6",
                },
            ),
            (
                20,
                14,
                {
                    "hp": 105,
                    "ac": 20,
                    "bite_bonus": 9,
                    "base_dmg": "1d6 + 6",
                    "essence": "2d6",
                    "size": "large",
                    "breath": "10d6",
                },
            ),
        ],
    )
    def test_drake_cifras_tabla_4_4(self, level, wis, expected):
        """Valida todas las cifras de la tabla 4.4."""
        pj = _make_ranger(level, wis)
        apply_ranger(pj, level=level)

        # Aplicar subclase Drakewarden
        factory = get_ranger_subclass("drakewarden")
        assert factory is not None, "Subclase drakewarden no registrada"
        trait = factory(pj, level)

        assert trait.drake is not None, "Drake no invocado"
        drake = trait.drake

        # PG máximos
        assert drake.max_hp == expected["hp"], (
            f"Nivel {level}: HP {drake.max_hp} != {expected['hp']}"
        )
        assert drake.hp == expected["hp"]

        # CA
        assert drake.ac == expected["ac"], f"Nivel {level}: CA {drake.ac} != {expected['ac']}"

        # Bono de ataque Bite
        bite = next(a for a in drake.attacks if a.name == "Bite")
        assert bite.attack_bonus == expected["bite_bonus"], (
            f"Nivel {level}: Bite bonus {bite.attack_bonus} != {expected['bite_bonus']}"
        )

        # Daño base (sin dados extra de esencia en la cadena)
        # El daño completo incluye base + essence, pero verificamos componentes
        assert expected["base_dmg"] in bite.damage or bite.damage == expected["base_dmg"], (
            f"Nivel {level}: daño base"
        )

        # Dados extra de esencia
        assert drake.drake_essence_dice == expected["essence"], (
            f"Nivel {level}: essence dice {drake.drake_essence_dice} != {expected['essence']}"
        )

        # Tamaño
        assert drake.size == expected["size"], (
            f"Nivel {level}: tamaño {drake.size} != {expected['size']}"
        )

        # Dados de aliento
        from dnd_sim.core.classes.ranger import drake_companion_breath_dice

        assert drake_companion_breath_dice(level) == expected["breath"], f"Nivel {level}: aliento"

    def test_drake_inmunidad_esencia(self):
        """El drake tiene inmunidad al tipo de daño de su esencia."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5, drake_essence="cold")

        assert trait.drake is not None
        from dnd_sim.core.enums import DamageType

        assert DamageType.COLD in trait.drake.damage_immunities

    def test_drake_salvaciones(self):
        """El drake tiene salvaciones DES = +1+PB, SAB = +2+PB."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)

        assert trait.drake is not None
        assert "dex" in trait.drake.save_proficiencies
        assert "wis" in trait.drake.save_proficiencies

    def test_drake_velocidad_y_sentidos(self):
        """Velocidad 40 ft, Darkvision 60, PP 12."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)

        assert trait.drake is not None
        assert trait.drake.speed == 40
        assert trait.drake.darkvision == 60
        assert trait.drake.passive_perception == 12

    def test_drake_tipo_criatura_dragon(self):
        """El drake es tipo dragon."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)

        assert trait.drake is not None
        assert trait.drake.creature_type == "dragon"

    def test_invoca_drake_gratis_al_crear(self):
        """La invocación gratuita se hace al aplicar la subclase."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)

        assert trait.drake is not None
        assert trait._drake_summoned_free is True

    def test_esencia_por_defecto_fire(self):
        """Por defecto la esencia es fire."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)  # sin especificar essence

        assert trait.drake_essence == "fire"
        assert trait.drake is not None
        from dnd_sim.core.enums import DamageType

        assert DamageType.FIRE in trait.drake.damage_immunities

    def test_esencia_personalizada(self):
        """Se puede elegir esencia al crear."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5, drake_essence="lightning")

        assert trait.drake_essence == "lightning"
        from dnd_sim.core.enums import DamageType

        assert DamageType.LIGHTNING in trait.drake.damage_immunities

    def test_movilidad_dato_sin_efecto(self):
        """drake_mobility (swim/fly) es dato sin efecto en combate."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5, drake_mobility="swim")

        assert trait.drake_mobility == "swim"
        assert trait.drake.drake_mobility == "swim"

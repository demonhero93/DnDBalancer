Issue D6: Reemplazar derivación de semilla por hashlib.sha256 con semillas explícitas
====================================================================================

Problema
--------
En `tools/dorado.py`, la función `_escenarios_subclases()` genera 87 escenarios
dorados automáticos cuya semilla RNG se deriva de `hashlib.sha256(nombre)` (líneas
107-108). Esto hace que las semillas dependan de una función de hash criptográfico
en lugar de ser valores explícitos y revisables.

Aunque `hashlib.sha256` es determinista dentro de una misma versión de Python, no
es un identificador estable semánticamente: cambiar el nombre del escenario o
añadir un prefijo altera la semilla y por tanto todos los resultados dorados de
aquel escenario.

Además, el uso de `hash()` (built-in de Python) estaría prohibido porque su
resultado varía entre ejecuciones (PYTHONHASHSEED). Actualmente no hay `hash()`
en el código, pero el patrón de `hashlib.sha256` para generar semillas es
conceptualmente equivalente: una semilla "mágica" no documentada.

Fix propuesto (estable, sin hash)
---------------------------------
Reemplazar las 87 semillas derivadas de `hashlib.sha256` con semillas enteras
explícitas (estilo fecha, ya usado en los 24 escenarios existentes).

Cambios en `tools/dorado.py`:
1. Eliminar `import hashlib` (línea 17) si no se usa en otro lado.
2. Eliminar líneas 107-108 (derivación de semilla por hash).
3. Reemplazar con semillas explícitas para cada uno de los 87 escenarios
   auto-generados.

Ejemplo de cambio:
```python
# Antes:
digest = hashlib.sha256(nombre.encode("utf-8")).digest()
semilla = int.from_bytes(digest[:4], "big")

# Después:
semilla = 30010101  # valor explícito, único por escenario
```

Tests dorados que cambian
-------------------------
Los 87 escenarios auto-generados cambiarían sus resultados dorados porque
cambiaría la semilla RNG, alterando la secuencia de números aleatorios y por
tanto los resultados de combate.

Lista exacta de tests dorados que cambían:

subclase_barbarian_ancestral_guardian
subclase_barbarian_battlerager
subclase_barbarian_beast
subclase_barbarian_berserker
subclase_barbarian_giant
subclase_barbarian_storm_herald
subclase_barbarian_wild_heart
subclase_barbarian_wild_magic
subclase_barbarian_world_tree
subclase_barbarian_zealot
subclase_bard_creation
subclase_bard_dance
subclase_bard_eloquence
subclase_bard_glamour
subclase_bard_lore
subclase_bard_spirits
subclase_bard_swords
subclase_bard_valor
subclase_bard_whispers
subclase_cleric_grave
subclase_cleric_life
subclase_cleric_light
subclase_druid_dreams
subclase_druid_land
subclase_druid_moon
subclase_druid_sea
subclase_druid_shepherd
subclase_druid_spores
subclase_druid_stars
subclase_druid_wildfire
subclase_fighter_arcane_archer
subclase_fighter_battle_master
subclase_fighter_cavalier
subclase_fighter_champion
subclase_fighter_eldritch_knight
subclase_fighter_psi_warrior
subclase_fighter_rune_knight
subclase_fighter_samurai
subclase_monk_ascendant_dragon
subclase_monk_astral_self
subclase_paladin_ancients
subclase_paladin_conquest
subclase_paladin_crown
subclase_paladin_devotion
subclase_paladin_glory
subclase_paladin_redemption
subclase_paladin_vengeance
subclase_paladin_watchers
subclase_ranger_beast_master
subclase_ranger_drakewarden
subclase_ranger_horizon_walker
subclase_ranger_hunter
subclase_rogue_arcane_trickster
subclase_rogue_assassin
subclase_rogue_inquisitive
subclase_rogue_mastermind
subclase_rogue_phantom
subclase_rogue_scout
subclase_rogue_soulknife
subclase_rogue_swashbuckler
subclase_rogue_thief
subclase_sorcerer_aberrant_mind
subclase_sorcerer_clockwork_soul
subclase_sorcerer_divine_soul
subclase_sorcerer_draconic
subclase_sorcerer_shadow_magic
subclase_sorcerer_storm_sorcery
subclase_sorcerer_wild_magic
subclase_warlock_archfey
subclase_warlock_celestial
subclase_warlock_fathomless
subclase_warlock_fiend
subclase_warlock_genie
subclase_warlock_great_old_one
subclase_warlock_hexblade
subclase_warlock_undead
subclase_warlock_undying
subclase_wizard_abjuration
subclase_wizard_bladesinger
subclase_wizard_divination
subclase_wizard_enchantment
subclase_wizard_evocation
subclase_wizard_illusion
subclase_wizard_necromancy
subclase_wizard_scribes
subclase_wizard_transmutation
subclase_wizard_war

Total: 87 tests dorados.

Por qué cambian
---------------
Cada escenario dorado ejecuta 300 combates con su semilla asignada. Cambiar la
semilla altera el orden de consumo de RNG durante la construcción de personajes
(_RNG_CREACION para estilo de lucha, maestría de armas, etc.) y durante la
simulación (tiradas de ataque, daño, salvaciones, etc.). Por tanto, TODAS las
métricas doradas (win_rate, hp_left_avg, damage_dealt_avg, rounds_avg, etc.)
cambiarían para estos 87 escenarios.

Los 24 escenarios con semillas explícitas NO cambiarían.

Estado
------
ISSUE SOLO REDACTADO — fix no aplicado. Se debe probar en worktree temporal
antes de considerar su aplicación.

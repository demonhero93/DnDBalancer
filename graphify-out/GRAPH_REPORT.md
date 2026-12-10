# Graph Report - DnDBalancer  (2026-12-09)

## Corpus Check
- 450 files · ~597,554 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 8458 nodes · 29740 edges · 228 communities (173 shown, 55 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 3737 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8573609c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_checks_escapes.py
- pj_monje
- test_berserker.py
- Attack
- test_arcana_domain.py
- stats.py
- test_drunken_master.py
- ActionUsage
- ElementsFeatures
- check_modifiers
- apply_monk
- test_spells.py
- test_utility.py
- test_legendary.py
- test_world_tree.py
- _ctx
- GraveFeatures
- _mon
- test_samurai.py
- apply_class
- AttackRange
- RngMax
- cleric.py
- apply_barbarian
- CombatContext
- Warrior of Shadow (PHB 2024)
- test_attach.py
- test_cavalier.py
- traits/__init__.py
- spell_parser.py
- fighter.py
- apply_rogue
- MercyFeatures
- ArcaneArcherFeatures
- Any
- puntos.py
- test_wild_heart.py
- BeastFeatures
- json
- SaveDamage
- roll_modifiers.py
- _revienta
- apply_scout
- test_arcane_trickster.py
- test_superior_invisibility.py
- TelekineticMasterAction
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_assassin_primera_ronda.py
- condition_parser.py
- test_magic_resistance.py
- test_light_domain.py
- dorado_datos.py
- test_rune_knight.py
- test_beast.py
- test_extra_damage.py
- MastermindFeatures
- attack_roll
- test_parry.py
- test_races.py
- test_death.py
- AscendantDragonFeatures
- Warrior of the Elements (PHB 2024)
- PhantomFeatures
- run_combat
- Warrior of Mercy (PHB 2024)
- BarbarianFeatures
- test_thief_reflexes.py
- test_wild_magic.py
- Any
- test_skills.py
- pytest
- test_battle_master.py
- KenseiFeatures
- apply_fighter
- test_life_domain.py
- test_inquisitive_fighting.py
- test_giant.py
- ActionType
- test_soulknife_veil.py
- dnd_sim/__init__.py
- ArcaneTricksterFeatures
- apply_condition
- helpers/__init__.py
- test_backgrounds.py
- PsiBulwarkAction
- consumir_marcas
- RollMode
- test_phantom_deaths_friend.py
- ThiefFeatures
- encounter.py
- party_builders.py
- _ataque_carga
- _de
- stub_salvacion
- Abilities
- test_psi_warrior.py
- ForgeFeatures
- SoulknifeFeatures
- multiattack_parser.py
- .alive
- test_mastery.py
- _log_line
- _fighter
- Way of the Long Death (Sword Coast Adventurer's Guide)
- AttackModifiers
- test_cunning_strike.py
- load_monster
- DnD Sim
- loader.py
- cleric/actions.py
- test_phantom_tokens.py
- test_hechizos_pj.py
- ctx_fighter
- ._aplicar_rend_mind
- Condition
- psionic_dice_count
- _efecto_hechizo
- Monster
- Life Domain (Dominio de la Vida, PHB 2024)
- test_phantom_ghost_walk.py
- verificar.py
- test_scout_sudden_strike.py
- third_caster.py
- pathlib
- test_undead_fortitude.py
- test_ancestral_guardian.py
- Thief (Pícaro, PHB 2024)
- legendary.py
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- LightFeatures
- rogue/__init__.py
- .spell_thief_intercept
- test_pack_tactics.py
- AstralSelfFeatures
- test_arquitectura.py
- apply_swashbuckler
- test_azer.py
- test_scout_ambush_master.py
- Regeneration
- attack_modifiers
- Combatant
- test_swashbuckler_panache.py
- apply_soulknife
- Arcane Trickster (Pícaro, PHB 2024)
- Warrior of the Open Hand (PHB 2024)
- apply_mastermind
- capas.py
- test_reckless.py
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- .test_vampiric_touch_dano_y_cura_mitad
- AttackAction
- _rasgo
- Any
- _con_estilo
- TestMonkTablaRasgos
- _especial
- _hooks
- _trait
- medir.py
- normalize_ability
- test_tactical_mind_sin_usos_no_actua_y_no_consume_rng
- test_condition_immunities.py
- _cavalier
- MultiattackAction
- test_swashbuckler_rakish.py
- Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)
- .dano_de_asesino
- AGENTS.md — DnDBalancer / dnd_sim
- DamageRecorder
- _es_radiante
- dorado.py
- test_lair.py
- test_touch_of_the_long_death_mitad_si_supera_salvacion
- Arcana Domain (Dominio Arcano, SCAG 2014)
- _RngSiFalla
- tactics.py
- spells/__init__.py
- Arquitectura de `dnd_sim`
- _RngSinLlamadas
- __dir__
- TODO.md
- _tiene_reflejos_de_ladron
- test_fighter.py
- Psi Warrior (PHB 2024)
- __getattr__
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- test_proficiency.py
- MonkFeatures
- pick
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- TestMonkDatosSinEfecto
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- Receta para añadir una subclase del Cleric (Dominio)
- TestMonkSalvacionesYHabilidades
- SunSoulFeatures
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 433 edges
2. `Attack` - 383 edges
3. `Condition` - 373 edges
4. `pick()` - 360 edges
5. `pj_monje()` - 314 edges
6. `apply_monk()` - 308 edges
7. `Monster` - 306 edges
8. `apply_condition()` - 285 edges
9. `AttackRange` - 279 edges
10. `contexto()` - 277 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  docs/AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  docs/ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Augment Breath` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Explosive Fury` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Usos` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (228 total, 55 thin omitted)

### Community 0 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (70): has_escape_text(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check() (+62 more)

### Community 1 - "pj_monje"
Cohesion: 0.04
Nodes (36): apply_shadow(), ShadowFeatures, CloakOfShadowsAction, ImprovedShadowStepAction, ShadowStepAction, DUDAS DE REGLA, test_apply_shadow_equivale_a_apply_class(), test_apply_shadow_nivel_insuficiente() (+28 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (43): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+35 more)

### Community 3 - "Attack"
Cohesion: 0.03
Nodes (58): Attack, apply_open_hand(), OpenHandFeatures, test_feinting_encola_la_ventaja_y_el_dado_si_impacta(), test_relentless_el_dado_es_siempre_d8(), test_relentless_tira_d8_sin_gastar_y_solo_una_vez_por_turno(), test_damage_resistance_termina_con_attunement(), test_elemental_burst_cuesta_pf_y_hace_area() (+50 more)

### Community 4 - "test_arcana_domain.py"
Cohesion: 0.03
Nodes (49): apply_arcana(), ArcanaFeatures, _cr_to_float(), _celestial(), _elemental(), _fey(), _fiend(), _pj_arcana() (+41 more)

### Community 5 - "stats.py"
Cohesion: 0.06
Nodes (28): build_parser(), _colorize_log_line(), handle_list_commands(), _print_classes_list(), _print_subclasses_list(), setup_colors(), colorize(), LogColor (+20 more)

### Community 6 - "test_drunken_master.py"
Cohesion: 0.04
Nodes (28): DrunkenMasterFeatures, CheckModifiers, test_apply_drunken_master_equivale_a_apply_class(), test_apply_drunken_master_nivel_insuficiente(), test_apply_drunken_master_registro(), test_bonus_proficiencies_nivel_3(), test_drunkards_luck_cancela_desventaja_ataque(), test_drunkards_luck_cancela_desventaja_prueba() (+20 more)

### Community 7 - "ActionUsage"
Cohesion: 0.09
Nodes (24): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 8 - "ElementsFeatures"
Cohesion: 0.06
Nodes (11): ElementsFeatures, test_damage_resistance_pick_por_turno(), test_damage_resistance_solo_con_epitome_y_attunement(), test_elemental_attunement_propiedades_nivel_3(), test_elemental_burst_propiedades_nivel_6(), test_elemental_epitome_propiedades_nivel_17(), test_elemental_strikes_ofrece_elementales_con_attunement(), test_elemental_strikes_sin_elementales_antes_nivel_3() (+3 more)

### Community 9 - "check_modifiers"
Cohesion: 0.10
Nodes (22): check_modifiers(), _condiciones(), Archivos modificados, Commits, Existentes, `get_flurry_variant` (nivel 17 Drunken Master), Nivel 11 — Drunkard's Luck, Nivel 17 — Intoxicated Frenzy (+14 more)

### Community 10 - "apply_monk"
Cohesion: 0.05
Nodes (18): FlurryOfBlowsAction, PatientDefenseAction, apply_monk(), crear_pj(), TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor, TestMonkEmpoweredStrikes, TestMonkEvasion (+10 more)

### Community 11 - "test_spells.py"
Cohesion: 0.09
Nodes (61): build_spell_actions(), parse_spell(), parse_spellcasting(), SpellFixedDamageAction, spell_action(), Soportados (con efecto en combate), pj_guerrero100(), _spell_data() (+53 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (28): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), ctx_basico() (+20 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (57): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+49 more)

### Community 14 - "test_world_tree.py"
Cohesion: 0.08
Nodes (18): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+10 more)

### Community 15 - "_ctx"
Cohesion: 0.09
Nodes (50): ek_third_caster_prepared(), third_caster_cantrips(), _sustituir_ataque_por_hechizo(), _ek(), _orco(), _RngEspia, _RngQueExplota, _spell() (+42 more)

### Community 16 - "GraveFeatures"
Cohesion: 0.04
Nodes (20): _añadir_spare_the_dying(), _cr_to_float(), _encadenar_hooks(), after_hit_encadenado(), after_roll_encadenado(), defensa_encadenada(), GraveFeatures, SpareTheDyingAction (+12 more)

### Community 17 - "_mon"
Cohesion: 0.06
Nodes (42): apply_storm_herald(), StormAuraAction, StormHeraldFeatures, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald() (+34 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "apply_class"
Cohesion: 0.03
Nodes (50): apply_class(), normalize_class_name(), _params_de(), SubclassDef, test_apply_ascendant_dragon_clase_incorrecta(), fake_apply(), test_apply_ascendant_dragon_equivale_a_apply_class(), test_apply_ascendant_dragon_nivel_insuficiente() (+42 more)

### Community 20 - "AttackRange"
Cohesion: 0.06
Nodes (66): AttackRange, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma(), _guarda_con() (+58 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "cleric.py"
Cohesion: 0.06
Nodes (19): arcana_banishment_cr_threshold(), channel_divinity_uses(), _clamp(), cleric_cantrips_known(), cleric_prepared_spells(), _cr_to_float(), divine_spark_dice(), divine_strike_dice() (+11 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (50): rage_uses(), apply_barbarian(), RageAction, SaveModifiers, PREGUNTAS ABIERTAS, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+42 more)

### Community 24 - "CombatContext"
Cohesion: 0.04
Nodes (20): spell_save_dc(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _log(), AidAction, AuraOfLifeAction, on_turn_start() (+12 more)

### Community 25 - "Warrior of Shadow (PHB 2024)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, Existentes, Nivel 11 — Improved Shadow Step, Nivel 17 — Cloak of Shadows, Nivel 3 — Shadow Arts, Nivel 6 — Shadow Step (+6 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.11
Nodes (36): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+28 more)

### Community 28 - "traits/__init__.py"
Cohesion: 0.10
Nodes (5): DamageTransfer, _empuna_arma_melee(), TurnResistance, _ve_al_atacante(), MartialAdvantage

### Community 29 - "spell_parser.py"
Cohesion: 0.04
Nodes (52): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+44 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (24): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), giants_might_die_sides() (+16 more)

### Community 31 - "apply_rogue"
Cohesion: 0.07
Nodes (73): apply_rogue(), apply_thief(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+65 more)

### Community 32 - "MercyFeatures"
Cohesion: 0.04
Nodes (25): apply_mercy(), MercyFeatures, HandOfHealingAction, test_apply_mercy_equivale_a_apply_class(), test_combate_completo_reproducible_nivel_11(), crear_pj(), crear_pj(), test_combate_completo_reproducible_nivel_6() (+17 more)

### Community 33 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 34 - "Any"
Cohesion: 0.08
Nodes (4): AspectOfTheWyrmAction, _contexto(), _elegir_tipo_elemental(), Implementación

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.07
Nodes (41): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, _mods(), _pick_fijo(), espia() (+33 more)

### Community 37 - "BeastFeatures"
Cohesion: 0.10
Nodes (3): BeastFeatures, CallTheHuntBonus, _habilitar_armas_naturales()

### Community 38 - "json"
Cohesion: 0.12
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "SaveDamage"
Cohesion: 0.05
Nodes (47): _check_fields(), _construir(), _error(), SaveAction, AreaSaveAction, _log_target(), AreaTargeting, select_area_targets() (+39 more)

### Community 40 - "roll_modifiers.py"
Cohesion: 0.03
Nodes (50): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+42 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "apply_scout"
Cohesion: 0.05
Nodes (27): superior_mobility_bonus(), apply_scout(), ScoutFeatures, SuddenStrikeAction, Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado (+19 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.25
Nodes (23): apply_arcane_trickster(), _ctx_con_combatientes(), _ctx_con_lanzador(), _hechizo(), _lista(), _pj(), _rasgo(), test_apply_class_y_apply_arcane_trickster_construyen_lo_mismo() (+15 more)

### Community 44 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (27): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+19 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 48 - "condition_parser.py"
Cohesion: 0.09
Nodes (13): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (33): save_modifiers(), ctx_quieto(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+25 more)

### Community 50 - "test_light_domain.py"
Cohesion: 0.02
Nodes (38): _enemigo(), _get_cleric_features(), _monstruo_aliado(), _pj_light(), test_burning_hands_coste_slot_y_daño(), test_corona_of_light_activacion_y_duracion(), test_corona_of_light_desventaja_salvaciones_hechizo_fuego_radiante(), test_corona_of_light_desventaja_salvaciones_radiance() (+30 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (117): giants_might_uses(), rune_uses(), runes_known_count(), runic_shield_uses(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm() (+109 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (60): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+52 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 59 - "attack_roll"
Cohesion: 0.06
Nodes (48): heroic_rally_amount(), attack_roll(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+40 more)

### Community 60 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 62 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 63 - "AscendantDragonFeatures"
Cohesion: 0.07
Nodes (9): AscendantDragonFeatures, Registro, test_draconic_disciple_propiedades_nivel_3(), test_draconic_disciple_propiedades_nivel_6(), test_draconic_presence_son_dato_sin_efecto(), test_draconic_strike_ofrece_elementales_nivel_3(), test_draconic_strike_sin_elementales_antes_nivel_3(), test_tongue_of_dragons_son_dato_sin_efecto() (+1 more)

### Community 64 - "Warrior of the Elements (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Damage Resistance (EFECTO), Decisiones de simulación, Destructive Stride (EFECTO), DUDAS DE REGLA, Empowered Strikes (de la subclase) (EFECTO), Existentes (+12 more)

### Community 66 - "run_combat"
Cohesion: 0.03
Nodes (68): run_combat(), apply_ascendant_dragon(), apply_astral_self(), apply_drunken_master(), apply_elements(), apply_kensei(), apply_long_death(), LongDeathFeatures (+60 more)

### Community 67 - "Warrior of Mercy (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Hand of Harm — EFECTO, Hand of Harm — EFECTO, Hand of Healing — EFECTO (+12 more)

### Community 68 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.26
Nodes (13): _luchar(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak(), test_el_segundo_turno_solo_ocurre_en_la_ronda_1() (+5 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (36): SaveResult, _con_cola(), _con_efecto(), espia(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+28 more)

### Community 71 - "Any"
Cohesion: 0.11
Nodes (5): _contexto(), RadiantSunBoltBonusAction, SearingArcStrikeAction, SearingSunburstAction, SunShieldReaction

### Community 72 - "test_skills.py"
Cohesion: 0.07
Nodes (20): parse_escape(), _skills_for(), skill_bonus(), _prueba(), _sal(), ctx_skills(), pj(), test_el_escape_de_la_telaraña_se_parsea_del_texto() (+12 more)

### Community 73 - "pytest"
Cohesion: 0.14
Nodes (14): test_apply_exige_clase_barbaro(), _registrar_subclase_falsa(), test_subclase_desconocida_se_rechaza_con_la_lista(), test_subclase_falsa_se_aplica_desde_nivel_3(), test_subclase_falsa_se_rechaza_por_debajo_de_nivel_3(), test_apply_class_battlerager_equivalente_a_los_apply_suelto(), test_apply_class_normaliza_el_nombre(), test_apply_class_reenvia_kwargs_a_la_clase() (+6 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (109): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda(), _conoce_sweeping() (+101 more)

### Community 75 - "KenseiFeatures"
Cohesion: 0.06
Nodes (14): _inferir_armas_kensei(), KenseiFeatures, _validar_armas_kensei(), Archivos modificados, "Armas de Monje adicionales" (Kensei Weapons, O32b), Commits, DUDAS DE REGLA, Existentes (+6 more)

### Community 76 - "apply_fighter"
Cohesion: 0.02
Nodes (66): fighting_spirit_temp_hp(), fighting_spirit_uses(), maneuvers_known_count(), apply_fighter(), FighterFeatures, apply_battle_master(), apply_cavalier(), CavalierFeatures (+58 more)

### Community 77 - "test_life_domain.py"
Cohesion: 0.05
Nodes (30): preserve_life_split(), _aliados_para_preservar(), apply_life(), _encadenar_after_spell_cast(), LifeFeatures, HealEffect, Archivos principales, _enemigo() (+22 more)

### Community 78 - "test_inquisitive_fighting.py"
Cohesion: 0.07
Nodes (37): apply_inquisitive(), InsightfulFightingAction, Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos (+29 more)

### Community 79 - "test_giant.py"
Cohesion: 0.07
Nodes (21): _clamp(), extra_attacks_for(), rage_damage(), apply_giant(), GiantFeatures, MightyImpelAction, test_rage_damage_tabla_phb(), _giant() (+13 more)

### Community 80 - "ActionType"
Cohesion: 0.04
Nodes (39): roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), _clean() (+31 more)

### Community 81 - "test_soulknife_veil.py"
Cohesion: 0.24
Nodes (14): PsychicVeilAction, Psychic Veil (13), _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 82 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (23): Attach, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, BerserkerFeatures (+15 more)

### Community 84 - "apply_condition"
Cohesion: 0.07
Nodes (60): apply_condition(), end_turn(), _label(), resolve_attack_range(), test_furia_via_accion_purga_hechizado(), test_mindless_purga_al_entrar_en_furia(), test_mindless_purga_todas_las_instancias_de_aterrorizado(), test_mighty_impel_lanza_al_agarrado() (+52 more)

### Community 85 - "helpers/__init__.py"
Cohesion: 0.10
Nodes (30): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+22 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 88 - "consumir_marcas"
Cohesion: 0.20
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 89 - "RollMode"
Cohesion: 0.11
Nodes (39): D20Result, RollMode, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), _spy(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+31 more)

### Community 90 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 92 - "encounter.py"
Cohesion: 0.12
Nodes (12): combat_finished(), living_teams(), resolve_roll_mode(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra() (+4 more)

### Community 93 - "party_builders.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 94 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 95 - "_de"
Cohesion: 0.03
Nodes (21): _living_enemies(), ExtendRageAction, _rasgo(), _armas_melee_de(), _objetivos_impel(), _es_aliado(), _furia_de(), _contexto() (+13 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.07
Nodes (54): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+46 more)

### Community 97 - "Abilities"
Cohesion: 0.07
Nodes (36): Abilities, PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _campeon_aliado(), _gargoyle(), _gladiador(), _imp(), load_monster() (+28 more)

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (16): _guardado(), _psi(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+8 more)

### Community 99 - "ForgeFeatures"
Cohesion: 0.09
Nodes (13): apply_forge(), _encadenar_on_turn_start(), ForgeFeatures, Archivos principales, Datos sin efecto (DATO), Decisiones de simulación, DUDAS DE REGLA, Escenario dorado: `subclase_cleric_forge_17` (+5 more)

### Community 100 - "SoulknifeFeatures"
Cohesion: 0.14
Nodes (14): SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira() (+6 more)

### Community 101 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (11): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+3 more)

### Community 102 - ".alive"
Cohesion: 0.03
Nodes (23): _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _oportunidad_contra_bando(), _resolver_defensas(), _aliados_en_aura(), _cd() (+15 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.15
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+17 more)

### Community 104 - "_log_line"
Cohesion: 0.03
Nodes (23): _objetivo_enganche(), valid_targets(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores() (+15 more)

### Community 105 - "_fighter"
Cohesion: 0.16
Nodes (18): _action_surge(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), test_action_surge_no_existe_en_nivel_1() (+10 more)

### Community 106 - "Way of the Long Death (Sword Coast Adventurer's Guide)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Mastery of Death, Nivel 17 — Touch of the Long Death, Nivel 3 — Touch of Death (+7 more)

### Community 107 - "AttackModifiers"
Cohesion: 0.16
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 108 - "test_cunning_strike.py"
Cohesion: 0.20
Nodes (14): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+6 more)

### Community 109 - "load_monster"
Cohesion: 0.06
Nodes (42): _armor_class_value(), load_monster(), CombatantType, apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number() (+34 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.04
Nodes (44): is_area_action(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre() (+36 more)

### Community 112 - "cleric/actions.py"
Cohesion: 0.10
Nodes (22): _arcane_abjuration(), ChannelDivinityAction, _corona_of_light(), _divine_spark_heal(), DivineInterventionAction, _ejecutar_efecto(), _hay_aliado_herido(), _hay_enemigo() (+14 more)

### Community 113 - "test_phantom_tokens.py"
Cohesion: 0.05
Nodes (42): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), tokens_of_the_departed_max() (+34 more)

### Community 114 - "test_hechizos_pj.py"
Cohesion: 0.06
Nodes (61): spell_slots_for(), SpellSlots, ClassDef, register_class(), construir_acciones(), preparar_hechizos(), _legal(), _muestrear() (+53 more)

### Community 115 - "ctx_fighter"
Cohesion: 0.17
Nodes (15): second_wind_uses(), _save_fallada(), _saving_nueva(), _second_wind(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar() (+7 more)

### Community 117 - "Condition"
Cohesion: 0.11
Nodes (41): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+33 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "_efecto_hechizo"
Cohesion: 0.17
Nodes (10): _ctx_spell_thief(), _efecto_hechizo(), test_spell_thief_anula_efecto_si_lanzador_falla_salvacion(), test_spell_thief_hechizo_robado_aparece_en_lanzables(), test_spell_thief_lanzador_no_puede_repetir_hechizo(), test_spell_thief_no_anula_si_lanzador_supera_salvacion(), test_spell_thief_otros_objetivos_area_no_afectados(), test_spell_thief_reaccion_se_consume() (+2 more)

### Community 120 - "Monster"
Cohesion: 0.04
Nodes (98): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), 9. Trampas de tests, 8. Trampas de tests (+90 more)

### Community 121 - "Life Domain (Dominio de la Vida, PHB 2024)"
Cohesion: 0.25
Nodes (7): Datos sin efecto, Decisiones de simulación, DUDAS DE REGLA, Escenario dorado: `subclase_cleric_life_17`, Hechizos de dominio, Life Domain (Dominio de la Vida, PHB 2024), Rasgos por nivel

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 124 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 125 - "third_caster.py"
Cohesion: 0.11
Nodes (10): at_third_caster_cantrips(), at_third_caster_prepared(), ek_third_caster_cantrips(), _get_SpellcastingDef(), make_third_caster_def(), third_caster_prepared(), _validar_hechizos(), _validar_trucos() (+2 more)

### Community 126 - "pathlib"
Cohesion: 0.29
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 129 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 130 - "legendary.py"
Cohesion: 0.13
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), registrar_resistencia_legendaria() (+1 more)

### Community 131 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.11
Nodes (17): a) Frightful Presence, Ascendant Aspect (17), Aspect of the Wyrm (11), Augment Breath, b) Resistance, Blindsight, Draconic Disciple (3), Draconic Presence (+9 more)

### Community 132 - "LightFeatures"
Cohesion: 0.03
Nodes (21): ClericFeatures, _rasgo(), apply_light(), _añadir_hechizos_dominio(), _encadenar_hooks(), LightFeatures, apply_order(), _encadenar_after_dealing_hit() (+13 more)

### Community 133 - "rogue/__init__.py"
Cohesion: 0.04
Nodes (19): d20(), apply_assassin(), AssassinFeatures, InquisitiveFeatures, Eye for Weakness (17), _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng() (+11 more)

### Community 134 - ".spell_thief_intercept"
Cohesion: 0.21
Nodes (5): _bloquear_hechizo_lanzador(), _condicion_incapacitado(), _max_slot_level(), _robar_hechizo(), _trucos_iniciales()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "AstralSelfFeatures"
Cohesion: 0.05
Nodes (14): AstralSelfFeatures, Registro, test_activar_brazos_cuesta_pf_y_explota(), test_arms_propiedades_nivel_3(), test_awakened_propiedades_nivel_17(), test_body_derivado_solo_con_brazos_y_rostro(), test_body_propiedades_nivel_11(), test_brazos_no_se_ofrecen_si_ya_activos() (+6 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "apply_swashbuckler"
Cohesion: 0.06
Nodes (26): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado (+18 more)

### Community 140 - "test_azer.py"
Cohesion: 0.21
Nodes (16): HeatedBody, _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 141 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 143 - "attack_modifiers"
Cohesion: 0.07
Nodes (35): _avisar_ganchos_de_turno(), attack_modifiers(), _instancias(), _mods_atacante(), _mods_objetivo(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante() (+27 more)

### Community 144 - "Combatant"
Cohesion: 0.04
Nodes (18): Combatant, apply_cleric(), apply_grave(), _lista_con_blight(), _lista_con_death_ward(), _lista_con_ray(), _pj_base(), TestGraveDomainBlight (+10 more)

### Community 145 - "test_swashbuckler_panache.py"
Cohesion: 0.16
Nodes (23): PanacheAction, _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler(), test_panache_empate_falla_por_la_cd_del_otro_mas_uno(), test_panache_es_una_accion_principal_al_nivel_9() (+15 more)

### Community 146 - "apply_soulknife"
Cohesion: 0.06
Nodes (47): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado (+39 more)

### Community 147 - "Arcane Trickster (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), Archivos principales, DUDAS DE REGLA, Limitaciones conocidas, Mage Hand Legerdemain (3) — dato sin efecto, Magical Ambush (9), Rasgos por nivel (+3 more)

### Community 148 - "Warrior of the Open Hand (PHB 2024)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Fleet Step, Nivel 17 — Quivering Palm, Nivel 6 — Wholeness of Body (+6 more)

### Community 149 - "apply_mastermind"
Cohesion: 0.08
Nodes (39): normalize_tool(), apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3), Master of Tactics (3) (+31 more)

### Community 150 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 151 - "test_reckless.py"
Cohesion: 0.30
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.17
Nodes (11): Activación, Arms of the Astral Self (3), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Resumen de rasgos, Tests (+3 more)

### Community 153 - ".test_vampiric_touch_dano_y_cura_mitad"
Cohesion: 0.20
Nodes (6): _lista_con_vampiric(), randrange(), TestGraveDomainVampiricTouch, randint(), randrange(), randint()

### Community 154 - "AttackAction"
Cohesion: 0.21
Nodes (16): AttackAction, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+8 more)

### Community 155 - "_rasgo"
Cohesion: 0.03
Nodes (15): _contexto(), MartialArtsBonusAction, _rasgo(), AwakenedAstralSelfAction, _contexto(), VisageBodyAction, _contexto(), SharpenTheBladeAction (+7 more)

### Community 156 - "Any"
Cohesion: 0.18
Nodes (5): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action()

### Community 157 - "_con_estilo"
Cohesion: 0.22
Nodes (16): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+8 more)

### Community 159 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 160 - "_hooks"
Cohesion: 0.31
Nodes (4): _avisar_muerte(), _hooks(), _mark_dead_if_down(), _salvar_a_cero()

### Community 161 - "_trait"
Cohesion: 0.12
Nodes (25): _mods(), _objetivo(), test_apply_class_reenvía_el_estilo_de_combate(), test_archery_no_aplica_a_otro_estilo(), test_archery_suma_dos_a_la_tirada_a_distancia(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo() (+17 more)

### Community 162 - "medir.py"
Cohesion: 0.39
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 164 - "test_tactical_mind_sin_usos_no_actua_y_no_consume_rng"
Cohesion: 0.29
Nodes (6): ability_mod(), _check_fallada(), test_tactical_mind_no_gasta_el_uso_si_aun_asi_falla(), test_tactical_mind_sin_ctx_no_actua(), test_tactical_mind_sin_usos_no_actua_y_no_consume_rng(), test_tactical_mind_suma_d10_y_gasta_un_uso_si_la_tirada_final_pasa()

### Community 165 - "test_condition_immunities.py"
Cohesion: 0.18
Nodes (13): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+5 more)

### Community 166 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 167 - "MultiattackAction"
Cohesion: 0.17
Nodes (15): MultiattackAction, Eldritch Knight (PHB 2024), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+7 more)

### Community 168 - "test_swashbuckler_rakish.py"
Cohesion: 0.10
Nodes (35): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota(), _monstruo(), _preparar() (+27 more)

### Community 169 - "Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (10): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nuevos, Resumen, Tests (+2 more)

### Community 171 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 174 - "dorado.py"
Cohesion: 0.10
Nodes (11): calcular(), _combatiente_subclase(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia(), generar() (+3 more)

### Community 175 - "test_lair.py"
Cohesion: 0.07
Nodes (35): load_lair(), _build_legendary(), lair_phase(), LairAction, LegendaryState, _presupuesto(), ctx_combat_quieto(), pj_lair() (+27 more)

### Community 177 - "Arcana Domain (Dominio Arcano, SCAG 2014)"
Cohesion: 0.25
Nodes (7): Arcana Domain (Dominio Arcano, SCAG 2014), Datos sin efecto (DATO), DUDAS DE REGLA, Escenario dorado: `subclase_cleric_arcana_17`, Filtrados (sin efecto de combate modelable), Hechizos de dominio, Rasgos por nivel

### Community 179 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 180 - "spells/__init__.py"
Cohesion: 0.03
Nodes (47): SpellcastingDef, load_class_spell_list(), _en_60_pies(), _elegir_habilidades(), _validar_habilidades(), _añadir_hechizos_dominio(), _validar_arcane_initiate(), _validar_arcane_mastery() (+39 more)

### Community 181 - "Arquitectura de `dnd_sim`"
Cohesion: 0.25
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 184 - "TODO.md"
Cohesion: 0.40
Nodes (4): DUDAS DE REGLA, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN, SIGUIENTE

### Community 186 - "test_fighter.py"
Cohesion: 0.09
Nodes (16): _pj_con_armas(), _RngBajo, test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_estilo_de_combate_invalido_da_value_error(), test_estilo_defense_sube_la_ca_en_uno() (+8 more)

### Community 187 - "Psi Warrior (PHB 2024)"
Cohesion: 0.22
Nodes (3): CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 193 - "test_proficiency.py"
Cohesion: 0.09
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 194 - "MonkFeatures"
Cohesion: 0.03
Nodes (32): breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_damage_dice(), breath_damage_die(), breath_line_size(), breath_uses_per_combat() (+24 more)

### Community 195 - "pick"
Cohesion: 0.03
Nodes (41): sneak_attack_dice(), pick(), _en_5_pies(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), _permite_stealth_attack(), _resolver_stealth_attack() (+33 more)

### Community 207 - "Receta para añadir una subclase del Cleric (Dominio)"
Cohesion: 0.07
Nodes (23): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Enganches disponibles en ClericFeatures, 6. Pasos tipo, 7. Verificación escalonada, 8. Cierre (checklist), Receta para añadir una subclase del Cleric (Dominio) (+15 more)

### Community 218 - "SunSoulFeatures"
Cohesion: 0.04
Nodes (26): apply_sun_soul(), SunSoulFeatures, test_combate_completo_reproducible_nivel_17(), crear_pj(), test_combate_completo_reproducible_nivel_3(), crear_pj(), test_combate_completo_reproducible_nivel_6(), crear_pj() (+18 more)

## Knowledge Gaps
- **55 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_checks_escapes.py`, `pj_monje`, `test_berserker.py`, `test_arcana_domain.py`, `stats.py`, `test_drunken_master.py`, `apply_monk`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_world_tree.py`, `_ctx`, `_mon`, `test_samurai.py`, `apply_class`, `AttackRange`, `apply_barbarian`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `apply_rogue`, `test_wild_heart.py`, `SaveDamage`, `roll_modifiers.py`, `test_superior_invisibility.py`, `test_magic_resistance.py`, `test_light_domain.py`, `test_rune_knight.py`, `test_beast.py`, `test_extra_damage.py`, `attack_roll`, `test_parry.py`, `test_death.py`, `run_combat`, `test_battle_master.py`, `apply_fighter`, `test_life_domain.py`, `test_giant.py`, `ActionType`, `dnd_sim/__init__.py`, `apply_condition`, `helpers/__init__.py`, `consumir_marcas`, `RollMode`, `party_builders.py`, `_ataque_carga`, `stub_salvacion`, `Abilities`, `test_psi_warrior.py`, `multiattack_parser.py`, `.alive`, `test_mastery.py`, `_log_line`, `_fighter`, `AttackModifiers`, `load_monster`, `loader.py`, `test_hechizos_pj.py`, `Condition`, `psionic_dice_count`, `Monster`, `test_ancestral_guardian.py`, `test_pack_tactics.py`, `AstralSelfFeatures`, `test_azer.py`, `attack_modifiers`, `Combatant`, `test_swashbuckler_panache.py`, `apply_soulknife`, `test_reckless.py`, `AttackAction`, `_rasgo`, `_trait`, `test_swashbuckler_rakish.py`, `dorado.py`, `test_lair.py`, `spells/__init__.py`, `test_fighter.py`, `test_proficiency.py`, `pick`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `SunSoulFeatures`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 421 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 421 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_checks_escapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.056654456654456654 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `test_checks_escapes.py`, `pj_monje`, `legendary.py`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `test_arcana_domain.py`, `LightFeatures`, `.spell_thief_intercept`, `Thief (Pícaro, PHB 2024)`, `ElementsFeatures`, `check_modifiers`, `apply_monk`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `apply_swashbuckler`, `test_world_tree.py`, `GraveFeatures`, `test_swashbuckler_panache.py`, `apply_soulknife`, `_mon`, `Warrior of the Open Hand (PHB 2024)`, `apply_mastermind`, `CombatContext`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `Warrior of Shadow (PHB 2024)`, `_rasgo`, `MercyFeatures`, `ArcaneArcherFeatures`, `Any`, `BeastFeatures`, `SaveDamage`, `roll_modifiers.py`, `MultiattackAction`, `.dano_de_asesino`, `AGENTS.md — DnDBalancer / dnd_sim`, `Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)`, `TelekineticMasterAction`, `test_lair.py`, `tactics.py`, `spells/__init__.py`, `Arquitectura de `dnd_sim``, `MastermindFeatures`, `Psi Warrior (PHB 2024)`, `Warrior of the Elements (PHB 2024)`, `PhantomFeatures`, `MonkFeatures`, `Warrior of Mercy (PHB 2024)`, `run_combat`, `test_wild_magic.py`, `Any`, `KenseiFeatures`, `apply_fighter`, `test_inquisitive_fighting.py`, `ActionType`, `test_soulknife_veil.py`, `dnd_sim/__init__.py`, `apply_condition`, `PsiBulwarkAction`, `ThiefFeatures`, `encounter.py`, `_de`, `ForgeFeatures`, `.alive`, `test_mastery.py`, `_log_line`, `Way of the Long Death (Sword Coast Adventurer's Guide)`, `cleric/actions.py`, `._aplicar_rend_mind`, `Monster`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `pj_monje` be split into smaller, more focused modules?**
  _Cohesion score 0.04443309499489275 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_checks_escapes.py`, `pj_monje`, `test_berserker.py`, `Attack`, `test_arcana_domain.py`, `check_modifiers`, `apply_monk`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_world_tree.py`, `_ctx`, `GraveFeatures`, `_mon`, `test_samurai.py`, `RngMax`, `CombatContext`, `test_attach.py`, `test_cavalier.py`, `traits/__init__.py`, `spell_parser.py`, `apply_rogue`, `MercyFeatures`, `ArcaneArcherFeatures`, `test_wild_heart.py`, `roll_modifiers.py`, `test_arcane_trickster.py`, `test_superior_invisibility.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `condition_parser.py`, `test_magic_resistance.py`, `test_light_domain.py`, `test_rune_knight.py`, `test_beast.py`, `attack_roll`, `test_parry.py`, `AscendantDragonFeatures`, `PhantomFeatures`, `run_combat`, `BarbarianFeatures`, `test_skills.py`, `test_battle_master.py`, `apply_fighter`, `test_life_domain.py`, `test_inquisitive_fighting.py`, `test_giant.py`, `ActionType`, `test_soulknife_veil.py`, `dnd_sim/__init__.py`, `ArcaneTricksterFeatures`, `apply_condition`, `PsiBulwarkAction`, `consumir_marcas`, `ThiefFeatures`, `_ataque_carga`, `_de`, `stub_salvacion`, `Abilities`, `test_psi_warrior.py`, `SoulknifeFeatures`, `.alive`, `test_mastery.py`, `_log_line`, `test_cunning_strike.py`, `loader.py`, `cleric/actions.py`, `test_hechizos_pj.py`, `psionic_dice_count`, `Monster`, `test_phantom_ghost_walk.py`, `LightFeatures`, `rogue/__init__.py`, `.spell_thief_intercept`, `test_pack_tactics.py`, `apply_swashbuckler`, `attack_modifiers`, `Combatant`, `test_swashbuckler_panache.py`, `AttackAction`, `Any`, `test_condition_immunities.py`, `test_lair.py`, `spells/__init__.py`, `MonkFeatures`, `pick`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
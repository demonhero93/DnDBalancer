# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 351 files · ~308,910 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5819 nodes · 21980 edges · 198 communities (147 shown, 51 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3290 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2fd67c71`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- pick
- AttackRange
- ctx_5
- RuneKnightFeatures
- rogue/features.py
- test_ancestral_guardian.py
- apply_assassin
- apply_soulknife
- InquisitiveFeatures
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- condition_parser.py
- apply_barbarian
- _pj
- load_monster
- test_attach.py
- test_cavalier.py
- AttackAction
- spell_parser.py
- fighter.py
- pj_picaro
- _ataque_carga
- _fighter
- apply_condition
- puntos.py
- _mon
- apply_damage_modifiers
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- rogue/__init__.py
- WildMagicFeatures
- test_parry.py
- TelekineticMasterAction
- test_swashbuckler_rakish.py
- apply_class
- test_sustituir_ataque.py
- test_magic_resistance.py
- test_condition_immunities.py
- dorado_datos.py
- helpers/__init__.py
- _ctx
- test_extra_damage.py
- roll_modifiers.py
- test_champion.py
- attack_roll
- test_races.py
- UsageKind
- load_class_spell_list
- MasterOfTacticsAction
- test_rune_knight.py
- Any
- ctx_runas
- GiantsMightAction
- test_death.py
- test_wild_magic.py
- SaveDamage
- apply_fighter
- apply_rune_knight
- test_battle_master.py
- SwashbucklerFeatures
- test_giant.py
- apply_battle_master
- BeastFeatures
- test_multiattack.py
- random
- PhantomFeatures
- test_enlarge.py
- verificar.py
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- GiantFeatures
- Attack
- test_phantom_ghost_walk.py
- run_combat
- _trait
- attack_modifiers
- Abilities
- dnd_sim/__init__.py
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- ActionType
- test_mastery.py
- _marcado
- caster.py
- inflict_damage
- argparse
- test_phantom_tokens.py
- .ataque_de_oportunidad
- DnD Sim
- skill_check
- test_assassin_death_strike.py
- test_inquisitive_eye_for_weakness.py
- test_azer.py
- test_martial_advantage.py
- attack_damage.py
- Condition
- psionic_dice_count
- save_modifiers
- Monster
- ScoutFeatures
- test_assassin_primera_ronda.py
- pathlib
- test_hechizos_pj.py
- CombatContext
- AssassinFeatures
- test_superior_invisibility.py
- ctx_fighter
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- MultiattackAction
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- psionic_die_sides
- CombatState
- test_pack_tactics.py
- TODO — DnDBalancer / dnd_sim
- test_arquitectura.py
- test_assassin_envenom.py
- test_world_tree.py
- apply_phantom
- apply_cavalier
- ConditionTracker
- test_traits.py
- SoulknifeFeatures
- capas.py
- traits/__init__.py
- test_soulknife_veil.py
- _de
- .spend
- ._elegir_aliados_de_caza
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- estado.py
- Any
- _parchea_ataque
- SpellcastingDef
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _save_fallada
- _mode_tag
- test_second_wind_cura_d10_mas_nivel_de_guerrero
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- ARCHITECTURE.md
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- __dir__
- .alive
- __getattr__
- _RngBajo
- test_sin_subclase_el_dano_no_consulta_ataques_especiales
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 289 edges
4. `Condition` - 287 edges
5. `Attack` - 277 edges
6. `apply_condition()` - 230 edges
7. `attack_roll()` - 229 edges
8. `AttackRange` - 220 edges
9. `pj_picaro()` - 216 edges
10. `apply_rogue()` - 208 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Tokens of the Departed (9)` --references--> `pick()`  [INFERRED]
  docs/clases/phantom.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (198 total, 51 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.08
Nodes (20): skill_bonus(), ctx_skills(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_escape_de_telaraña_usa_atletismo() (+12 more)

### Community 1 - "pick"
Cohesion: 0.02
Nodes (21): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, BattleMasterRallyAction, _aliados(), _aliados_elegibles() (+13 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (47): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "ctx_5"
Cohesion: 0.15
Nodes (27): EscapeCheck, begin_turn(), ctx_5(), _espada_fija(), pj_regeneracion(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), test_consumes_action_gasta_la_accion_del_turno(), test_dos_instancias_consumes_action_solo_intenta_la_primera() (+19 more)

### Community 5 - "rogue/features.py"
Cohesion: 0.03
Nodes (36): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+28 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.08
Nodes (31): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+23 more)

### Community 7 - "apply_assassin"
Cohesion: 0.06
Nodes (50): normalize_tool(), apply_assassin(), apply_inquisitive(), apply_mastermind(), Alta, Alta, Master of Intrigue (3), _assassin() (+42 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.08
Nodes (37): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+29 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (36): _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+28 more)

### Community 11 - "test_spells.py"
Cohesion: 0.08
Nodes (69): build_spell_actions(), parse_spell(), parse_spellcasting(), TurnResources, spell_action(), Spellcasting, pj_guerrero100(), _spell_data() (+61 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (26): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), ctx_basico(), _mon() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (57): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+49 more)

### Community 14 - "SpellSlots"
Cohesion: 0.26
Nodes (17): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+9 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (52): eldritch_knight_prepared(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+44 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (28): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+20 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.07
Nodes (48): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), Samurai (XGE), _capturador(), _contador_pick(), _enemigo(), _samurai() (+40 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (75): ZealousPresenceAction, SaveResult, test_el_nivel_3_no_recibe_rasgos_superiores(), _accion(), _decision(), espia(), _espiar_divine(), _fallos() (+67 more)

### Community 21 - "RngMax"
Cohesion: 0.07
Nodes (42): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue, _dano() (+34 more)

### Community 22 - "condition_parser.py"
Cohesion: 0.09
Nodes (13): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+5 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.04
Nodes (67): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), SaveModifiers (+59 more)

### Community 24 - "_pj"
Cohesion: 0.07
Nodes (53): ability_check_bonus(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+45 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (23): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+15 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.13
Nodes (32): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10() (+24 more)

### Community 28 - "AttackAction"
Cohesion: 0.06
Nodes (20): _check_fields(), _construir(), _error(), load_lair(), AttackAction, SaveAction, AreaSaveAction, ConditionAction (+12 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (31): has_escape_text(), parse_escape(), _skills_for(), _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta() (+23 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (23): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+15 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (66): superior_mobility_bonus(), apply_rogue(), apply_scout(), CheckModifiers, test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _con_assassin() (+58 more)

### Community 32 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 33 - "_fighter"
Cohesion: 0.15
Nodes (19): _action_surge(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), test_action_surge_no_existe_en_nivel_1() (+11 more)

### Community 34 - "apply_condition"
Cohesion: 0.08
Nodes (57): apply_condition(), end_turn(), _label(), resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo() (+49 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.13
Nodes (34): _mon(), _mods(), _pick_fijo(), espia(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia() (+26 more)

### Community 37 - "apply_damage_modifiers"
Cohesion: 0.06
Nodes (12): parse_damage_type(), _objetivo_enganche(), valid_targets(), CombatantType, ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos() (+4 more)

### Community 38 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.07
Nodes (19): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _efectos_tras_tirada(), _efectos_de_impacto() (+11 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "rogue/__init__.py"
Cohesion: 0.07
Nodes (16): MastermindFeatures, apply_thief(), ThiefFeatures, _nombres_acciones(), _rasgo(), test_apply_class_thief_equivale_a_apply_thief(), test_fast_hands_es_dato_sin_efecto(), test_second_story_work_es_dato_sin_efecto() (+8 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (33): swashbuckler_initiative_bonus(), apply_swashbuckler(), _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura(), test_a_solas_sin_otras_criaturas_no_consume_rng() (+25 more)

### Community 47 - "apply_class"
Cohesion: 0.11
Nodes (22): apply_class(), ClassDef, _params_de(), register_class(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_subclase_de_rogue_inexistente_da_value_error(), test_apply_class_soulknife_anade_velo_psiquico() (+14 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_condition_immunities.py"
Cohesion: 0.16
Nodes (14): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+6 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.20
Nodes (21): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+13 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (61): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+53 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (13): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+5 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (49): heroic_rally_amount(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+41 more)

### Community 60 - "attack_roll"
Cohesion: 0.10
Nodes (22): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+14 more)

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 62 - "UsageKind"
Cohesion: 0.17
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MasterOfTacticsAction"
Cohesion: 0.09
Nodes (9): MasterOfTacticsAction, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos (+1 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (35): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+27 more)

### Community 66 - "Any"
Cohesion: 0.20
Nodes (5): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _presupuesto()

### Community 67 - "ctx_runas"
Cohesion: 0.10
Nodes (26): RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+18 more)

### Community 68 - "GiantsMightAction"
Cohesion: 0.16
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 69 - "test_death.py"
Cohesion: 0.15
Nodes (17): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (25): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+17 more)

### Community 71 - "SaveDamage"
Cohesion: 0.21
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+15 more)

### Community 72 - "apply_fighter"
Cohesion: 0.08
Nodes (33): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+25 more)

### Community 73 - "apply_rune_knight"
Cohesion: 0.09
Nodes (23): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+15 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (95): roll_initiative(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+87 more)

### Community 75 - "SwashbucklerFeatures"
Cohesion: 0.09
Nodes (9): Paquetes con fachada, CombatResult, _resultado(), _run_combat(), _extract(), first_target_policy(), random_policy(), SwashbucklerFeatures (+1 more)

### Community 76 - "test_giant.py"
Cohesion: 0.09
Nodes (22): apply_giant(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+14 more)

### Community 77 - "apply_battle_master"
Cohesion: 0.09
Nodes (19): maneuvers_known_count(), apply_battle_master(), _completa(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master(), _spy(), test_kwarg_con_las_maniobras_de_reaccion_de_sesion_2_es_valido() (+11 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 82 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 83 - "verificar.py"
Cohesion: 0.32
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.10
Nodes (36): ability_check(), attempt_escapes(), pj_guerrero500(), _ataque(), _data(), _duelo(), _load(), _tasa_de_impacto() (+28 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.08
Nodes (33): PanacheAction, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3) (+25 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.15
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 89 - "Attack"
Cohesion: 0.09
Nodes (47): D20Result, RollMode, Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado() (+39 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "run_combat"
Cohesion: 0.09
Nodes (23): run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 92 - "_trait"
Cohesion: 0.19
Nodes (23): _check_fallada(), _con_estilo(), _enemigo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+15 more)

### Community 93 - "attack_modifiers"
Cohesion: 0.15
Nodes (29): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+21 more)

### Community 94 - "Abilities"
Cohesion: 0.08
Nodes (37): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+29 more)

### Community 95 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (40): ability_mod(), _invoke_policy(), Attach, BarbarianFeatures, ExtendRageAction, RageAction, _rasgo(), apply_battlerager() (+32 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.08
Nodes (45): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+37 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (21): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_guarded_mind_con_pick_no_no_purga_ni_gasta() (+13 more)

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (51): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de() (+43 more)

### Community 100 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (30): d20(), roll_d20(), roll_dice(), DamageType, log_line(), proficiency_bonus(), ActionType, AttackEntry (+22 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 105 - "caster.py"
Cohesion: 0.20
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 106 - "inflict_damage"
Cohesion: 0.07
Nodes (20): _as_condition(), _contar(), _queda_accion(), remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks() (+12 more)

### Community 107 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 108 - "test_phantom_tokens.py"
Cohesion: 0.23
Nodes (13): tokens_of_the_departed_max(), _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket() (+5 more)

### Community 109 - ".ataque_de_oportunidad"
Cohesion: 0.18
Nodes (6): _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _oportunidad_contra_bando(), Cavalier (XGE)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "skill_check"
Cohesion: 0.18
Nodes (8): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), _check_fijo(), _fake()

### Community 112 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "attack_damage.py"
Cohesion: 0.11
Nodes (14): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+6 more)

### Community 117 - "Condition"
Cohesion: 0.15
Nodes (26): _condicion_bloqueada(), Condition, pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar() (+18 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "save_modifiers"
Cohesion: 0.21
Nodes (11): save_modifiers(), _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion() (+3 more)

### Community 120 - "Monster"
Cohesion: 0.04
Nodes (95): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+87 more)

### Community 121 - "ScoutFeatures"
Cohesion: 0.08
Nodes (3): ScoutFeatures, SuddenStrikeAction, Sudden Strike (17)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.30
Nodes (13): _golpe_forzado(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng(), test_assassinate_no_da_ventaja_fuera_de_la_ronda_1() (+5 more)

### Community 123 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 125 - "CombatContext"
Cohesion: 0.06
Nodes (14): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), HealAction, _romper_invisibilidad_al_lanzar() (+6 more)

### Community 127 - "test_superior_invisibility.py"
Cohesion: 0.27
Nodes (10): remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 128 - "ctx_fighter"
Cohesion: 0.27
Nodes (14): _mods(), _objetivo(), _second_wind(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13(), test_ataques_estudiados_no_actua_si_el_atacante_no_es_el_dueno() (+6 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.15
Nodes (12): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+4 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 139 - "test_world_tree.py"
Cohesion: 0.08
Nodes (30): _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo() (+22 more)

### Community 140 - "apply_phantom"
Cohesion: 0.09
Nodes (26): wails_from_the_grave_uses(), apply_phantom(), _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17() (+18 more)

### Community 141 - "apply_cavalier"
Cohesion: 0.15
Nodes (13): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+5 more)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (29): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 144 - "SoulknifeFeatures"
Cohesion: 0.09
Nodes (15): _es_hoja_psiquica(), SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3() (+7 more)

### Community 145 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 146 - "traits/__init__.py"
Cohesion: 0.04
Nodes (19): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+11 more)

### Community 147 - "test_soulknife_veil.py"
Cohesion: 0.24
Nodes (14): PsychicVeilAction, Psychic Veil (13), _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 148 - "_de"
Cohesion: 0.04
Nodes (15): _armas_melee_de(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), _contexto(), _de() (+7 more)

### Community 149 - ".spend"
Cohesion: 0.24
Nodes (4): test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 152 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 153 - "estado.py"
Cohesion: 0.43
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 154 - "Any"
Cohesion: 0.38
Nodes (3): modificar_prueba(), modificar_salvacion(), _modificar_tirada()

### Community 155 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 156 - "SpellcastingDef"
Cohesion: 0.14
Nodes (8): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: cómo añadir una clase lanzadora, Hechizos de PJ: pendientes reales

### Community 158 - "_save_fallada"
Cohesion: 0.33
Nodes (6): _save_fallada(), _saving_nueva(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar()

### Community 159 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 160 - "test_second_wind_cura_d10_mas_nivel_de_guerrero"
Cohesion: 0.50
Nodes (3): second_wind_uses(), test_second_wind_cura_d10_mas_nivel_de_guerrero(), test_second_wind_usos_por_nivel_son_2_3_y_4()

### Community 162 - "ARCHITECTURE.md"
Cohesion: 0.04
Nodes (34): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Eldritch Knight (PHB 2024) (+26 more)

### Community 166 - ".alive"
Cohesion: 0.06
Nodes (12): _EstadoCombate, _luchar(), _pasada(), _procesar_turnos_extra(), _turno(), Combatant, _objetivos_impel(), _aliados_heridos() (+4 more)

## Knowledge Gaps
- **51 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_skills.py`, `test_relentless.py`, `AttackRange`, `ctx_5`, `test_ancestral_guardian.py`, `apply_assassin`, `test_pack_tactics.py`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `apply_cavalier`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_spells.py`, `test_samurai.py`, `test_traits.py`, `test_zealot.py`, `apply_barbarian`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `AttackAction`, `pj_picaro`, `_fighter`, `apply_condition`, `_mon`, `_revienta`, `test_parry.py`, `TelekineticMasterAction`, `apply_class`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `test_condition_immunities.py`, `_ctx`, `test_extra_damage.py`, `roll_modifiers.py`, `test_champion.py`, `attack_roll`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_sin_subclase_el_dano_no_consulta_ataques_especiales`, `GiantsMightAction`, `test_wild_magic.py`, `test_death.py`, `apply_fighter`, `apply_rune_knight`, `test_battle_master.py`, `SaveDamage`, `test_giant.py`, `apply_battle_master`, `test_multiattack.py`, `random`, `test_enlarge.py`, `test_checks_escapes.py`, `test_backgrounds.py`, `PsiBulwarkAction`, `Attack`, `_trait`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `test_azer.py`, `test_martial_advantage.py`, `Condition`, `save_modifiers`, `Monster`, `test_superior_invisibility.py`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07586206896551724 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `ActionType` to `test_relentless.py`, `pick`, `RuneKnightFeatures`, `rogue/features.py`, `test_ancestral_guardian.py`, `InquisitiveFeatures`, `test_traits.py`, `SoulknifeFeatures`, `traits/__init__.py`, `StormHeraldFeatures`, `_de`, `._elegir_aliados_de_caza`, `Any`, `apply_damage_modifiers`, `.on_rage_start`, `rogue/__init__.py`, `WildMagicFeatures`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `.on_rage_end`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `.on_creature_death`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.reset`, `.modify_incoming_damage`, `SwashbucklerFeatures`, `BeastFeatures`, `PhantomFeatures`, `GiantFeatures`, `.reduce_damage_to_allies`, `dnd_sim/__init__.py`, `WildHeartFeatures`, `loader.py`, `test_sustituir_ataque.py`, `ScoutFeatures`, `test_condition_immunities.py`, `AssassinFeatures`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.023682200152788387 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_skills.py`, `pick`, `AttackRange`, `ctx_5`, `RuneKnightFeatures`, `rogue/features.py`, `InquisitiveFeatures`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_samurai.py`, `StormHeraldFeatures`, `RngMax`, `condition_parser.py`, `_pj`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `_ataque_carga`, `apply_condition`, `_mon`, `apply_damage_modifiers`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `test_condition_immunities.py`, `helpers/__init__.py`, `_ctx`, `roll_modifiers.py`, `test_champion.py`, `UsageKind`, `test_rune_knight.py`, `ctx_runas`, `apply_rune_knight`, `test_battle_master.py`, `SwashbucklerFeatures`, `test_giant.py`, `PhantomFeatures`, `test_enlarge.py`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `attack_modifiers`, `Abilities`, `dnd_sim/__init__.py`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `loader.py`, `ActionType`, `test_mastery.py`, `_marcado`, `inflict_damage`, `skill_check`, `test_assassin_death_strike.py`, `attack_damage.py`, `psionic_dice_count`, `save_modifiers`, `Monster`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `CombatContext`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `test_assassin_envenom.py`, `test_world_tree.py`, `ConditionTracker`, `test_traits.py`, `SoulknifeFeatures`, `traits/__init__.py`, `test_soulknife_veil.py`, `.alive`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
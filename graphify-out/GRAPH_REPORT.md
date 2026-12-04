# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 349 files · ~308,054 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5790 nodes · 21879 edges · 153 communities (136 shown, 17 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3285 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ec62493d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- FighterFeatures
- test_berserker.py
- begin_turn
- RuneKnightFeatures
- pick
- test_ancestral_guardian.py
- pytest
- test_soulknife_homing.py
- apply_inquisitive
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- condition_parser.py
- _ctx
- test_swashbuckler_master_duelist.py
- load_monster
- test_attach.py
- test_cavalier.py
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- _ataque_carga
- test_fighter.py
- test_conditions.py
- pathlib
- _mon
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- attack_roll
- _revienta
- TurnResources
- wild_magic.py
- test_parry.py
- test_psi_warrior.py
- test_swashbuckler_rakish.py
- apply_class
- test_sustituir_ataque.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- helpers/__init__.py
- test_beast.py
- test_extra_damage.py
- roll_modifiers.py
- test_champion.py
- _escudo_partida
- test_races.py
- UsageKind
- load_class_spell_list
- MasterOfTacticsAction
- test_rune_knight.py
- saving_throw
- ctx_runas
- GiantsMightAction
- test_death.py
- test_magical.py
- _invocada
- apply_fighter
- apply_rune_knight
- AttackRange
- encounter.py
- test_giant.py
- Spellcasting
- BeastFeatures
- test_multiattack.py
- random
- _nube_partida
- re
- apply_condition
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- GiantFeatures
- Attack
- test_phantom_ghost_walk.py
- run_combat
- _con_estilo
- test_scout_ambush_master.py
- Abilities
- dnd_sim/__init__.py
- stub_salvacion
- WildHeartFeatures
- PsiWarriorFeatures
- loader.py
- dorado.py
- test_undead_fortitude.py
- inflict_damage
- test_mastery.py
- consumir_marcas
- apply_eldritch_knight
- .proteccion_psionica
- build_spell_actions
- multiattack_parser.py
- ExtendRageAction
- DnD Sim
- runic_shield_uses
- _accion_ataque
- test_inquisitive_eye_for_weakness.py
- test_azer.py
- test_martial_advantage.py
- hooks
- Condition
- psionic_dice_count
- _RngSiFalla
- Monster
- rules/classes/__init__.py
- test_assassin_primera_ronda.py
- preparar_hechizos
- ActionType
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- MultiattackAction
- ZealotFeatures
- apply_psi_warrior
- Combatant
- .on_turn_start
- test_mastermind_misdirection.py
- test_arquitectura.py
- _pj
- apply_phantom
- apply_cavalier
- BerserkerFeatures
- RollMode
- test_soulknife_knack.py
- Trait
- test_soulknife_veil.py
- _de
- _especial
- SpellcastingDef
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ARCHITECTURE.md
- RogueFeatures
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- .alive
- _RngBajo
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
9. `pj_picaro()` - 205 edges
10. `apply_rogue()` - 198 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Homing Strikes (9)` --references--> `pick()`  [INFERRED]
  docs/clases/soulknife.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (153 total, 17 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.04
Nodes (42): parse_escape(), _skills_for(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), skill_bonus() (+34 more)

### Community 1 - "FighterFeatures"
Cohesion: 0.04
Nodes (15): sample(), asignar_maestrias(), _orden_tamano(), _en_5_pies(), FighterFeatures, BattleMasterRallyAction, FeintingAttackAction, CavalierFeatures (+7 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (42): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+34 more)

### Community 3 - "begin_turn"
Cohesion: 0.23
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+7 more)

### Community 4 - "RuneKnightFeatures"
Cohesion: 0.07
Nodes (6): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), RuneKnightFeatures, Rune Knight (TCE), test_sin_subclase_la_cloud_rune_no_consulta_rng()

### Community 5 - "pick"
Cohesion: 0.04
Nodes (18): sneak_attack_dice(), pick(), _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _dano_ojo_debilidad(), _es_arma_apta() (+10 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "pytest"
Cohesion: 0.09
Nodes (29): normalize_tool(), apply_assassin(), apply_mastermind(), Master of Intrigue (3), _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+21 more)

### Community 8 - "test_soulknife_homing.py"
Cohesion: 0.12
Nodes (25): hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre() (+17 more)

### Community 9 - "apply_inquisitive"
Cohesion: 0.07
Nodes (10): apply_inquisitive(), InquisitiveFeatures, _nombres_acciones(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro(), test_inquisitive_exige_nivel_3(), test_inquisitive_no_cambia_las_acciones_del_assassin() (+2 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (32): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+24 more)

### Community 11 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (23): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+15 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (57): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+49 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (37): SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _def_mago_falso() (+29 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (28): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+20 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (78): WarriorHealAction, SaveResult, test_fuego_amigo_sigue_protegido(), _accion(), _decision(), espia(), _espiar_divine(), _fallos() (+70 more)

### Community 21 - "RngMax"
Cohesion: 0.07
Nodes (42): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue, _dano() (+34 more)

### Community 22 - "condition_parser.py"
Cohesion: 0.09
Nodes (14): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), _save_condition_effects() (+6 more)

### Community 23 - "_ctx"
Cohesion: 0.05
Nodes (66): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), SaveModifiers (+58 more)

### Community 24 - "test_swashbuckler_master_duelist.py"
Cohesion: 0.24
Nodes (16): _atk(), _decidir(), _preparar(), test_master_duelist_gasta_el_uso_aunque_vuelva_a_fallar(), test_master_duelist_la_ventaja_se_cancela_con_desventaja(), _d20(), test_master_duelist_no_existe_antes_del_nivel_17(), test_master_duelist_no_se_ofrece_si_el_ataque_ya_impacto() (+8 more)

### Community 25 - "load_monster"
Cohesion: 0.10
Nodes (21): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+13 more)

### Community 26 - "test_attach.py"
Cohesion: 0.10
Nodes (32): parse_attach_effects(), Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach() (+24 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.12
Nodes (37): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+29 more)

### Community 28 - "SaveDamage"
Cohesion: 0.09
Nodes (32): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, AreaTargeting, select_area_targets() (+24 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.07
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "pj_picaro"
Cohesion: 0.07
Nodes (68): apply_rogue(), apply_scout(), apply_swashbuckler(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba() (+60 more)

### Community 32 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 33 - "test_fighter.py"
Cohesion: 0.08
Nodes (59): second_wind_uses(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+51 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.11
Nodes (39): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+31 more)

### Community 35 - "pathlib"
Cohesion: 0.06
Nodes (31): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+23 more)

### Community 36 - "_mon"
Cohesion: 0.07
Nodes (60): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+52 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "attack_roll"
Cohesion: 0.07
Nodes (22): attack_roll(), _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+14 more)

### Community 41 - "_revienta"
Cohesion: 0.14
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 42 - "TurnResources"
Cohesion: 0.11
Nodes (23): TurnResources, _accion_feinting(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas() (+15 more)

### Community 43 - "wild_magic.py"
Cohesion: 0.08
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (21): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+13 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.10
Nodes (38): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _accion(), _preparar() (+30 more)

### Community 47 - "apply_class"
Cohesion: 0.07
Nodes (34): apply_class(), _params_de(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_requiere_nivel_3(), _trait(), test_apply_class_equivalente_a_apply_battle_master() (+26 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.27
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (31): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+23 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.21
Nodes (20): test_golpe_de_suerte_se_integra_en_la_tirada_de_ataque(), _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano() (+12 more)

### Community 53 - "test_beast.py"
Cohesion: 0.09
Nodes (59): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (11): _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada(), _mods_atacante() (+3 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (42): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+34 more)

### Community 60 - "_escudo_partida"
Cohesion: 0.12
Nodes (17): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+9 more)

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 62 - "UsageKind"
Cohesion: 0.17
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.15
Nodes (7): load_class_spell_list(), Hechizos de PJ (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MasterOfTacticsAction"
Cohesion: 0.16
Nodes (5): MasterOfTacticsAction, aliados_capaces(), _condicion_posicional(), Master of Tactics (3), 4. Convenciones del simulador

### Community 65 - "test_rune_knight.py"
Cohesion: 0.10
Nodes (30): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+22 more)

### Community 66 - "saving_throw"
Cohesion: 0.04
Nodes (31): _apply_condition_riders(), _log_target(), _es_hoja_psiquica(), RepeatSave, _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos() (+23 more)

### Community 67 - "ctx_runas"
Cohesion: 0.13
Nodes (15): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto(), test_sin_rasgos_que_definan_la_consulta_no_consume_rng() (+7 more)

### Community 68 - "GiantsMightAction"
Cohesion: 0.15
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "test_magical.py"
Cohesion: 0.15
Nodes (17): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico() (+9 more)

### Community 71 - "_invocada"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (30): apply_fighter(), apply_samurai(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+22 more)

### Community 73 - "apply_rune_knight"
Cohesion: 0.12
Nodes (12): runes_known_count(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+4 more)

### Community 74 - "AttackRange"
Cohesion: 0.05
Nodes (95): maneuvers_known_count(), AttackRange, apply_battle_master(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa() (+87 more)

### Community 75 - "encounter.py"
Cohesion: 0.07
Nodes (25): d20(), roll_d20(), combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy() (+17 more)

### Community 76 - "test_giant.py"
Cohesion: 0.09
Nodes (26): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+18 more)

### Community 77 - "Spellcasting"
Cohesion: 0.17
Nodes (11): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+3 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 82 - "_nube_partida"
Cohesion: 0.20
Nodes (12): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+4 more)

### Community 83 - "re"
Cohesion: 0.11
Nodes (17): doblar_dados(), has_condition_text(), _warn_unmodelled_conditions(), _apply_enlarged_damage(), test_doblar_dados_duplica_los_dados_y_no_el_bonus(), _collected_tests(), _line_count(), main() (+9 more)

### Community 84 - "apply_condition"
Cohesion: 0.05
Nodes (83): has_escape_text(), ability_check(), apply_condition(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), end_turn() (+75 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.06
Nodes (36): PanacheAction, SwashbucklerFeatures, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado (+28 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+8 more)

### Community 89 - "Attack"
Cohesion: 0.08
Nodes (36): D20Result, Attack, umbral_critico(), _build_pj(), test_retaliation_elige_entre_las_armas_dinamicas(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+28 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "run_combat"
Cohesion: 0.09
Nodes (25): run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+17 more)

### Community 92 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (33): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+25 more)

### Community 95 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (20): ability_mod(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_storm_herald() (+12 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.06
Nodes (67): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+59 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (45): parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision() (+37 more)

### Community 100 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "inflict_damage"
Cohesion: 0.04
Nodes (26): __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), _clean() (+18 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.13
Nodes (27): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+19 more)

### Community 104 - "consumir_marcas"
Cohesion: 0.19
Nodes (18): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+10 more)

### Community 105 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 106 - ".proteccion_psionica"
Cohesion: 0.13
Nodes (7): _avisar_muerte(), _hooks(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero()

### Community 107 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 108 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "hooks"
Cohesion: 0.08
Nodes (22): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+14 more)

### Community 117 - "Condition"
Cohesion: 0.05
Nodes (62): Condition, test_furia_via_accion_purga_hechizado(), test_mindless_purga_al_entrar_en_furia(), test_mindless_purga_todas_las_instancias_de_aterrorizado(), _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado() (+54 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.23
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (80): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+72 more)

### Community 121 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (24): ClassDef, normalize_class_name(), register_class(), AssassinFeatures, InsightfulFightingAction, MastermindFeatures, PhantomFeatures, ScoutFeatures (+16 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 124 - "preparar_hechizos"
Cohesion: 0.15
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 125 - "ActionType"
Cohesion: 0.04
Nodes (30): _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque() (+22 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "MultiattackAction"
Cohesion: 0.23
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 132 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 133 - "apply_psi_warrior"
Cohesion: 0.17
Nodes (6): psionic_die_sides(), apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 134 - "Combatant"
Cohesion: 0.08
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 136 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_pj"
Cohesion: 0.04
Nodes (77): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+69 more)

### Community 140 - "apply_phantom"
Cohesion: 0.05
Nodes (43): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), superior_mobility_bonus() (+35 more)

### Community 141 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 143 - "RollMode"
Cohesion: 0.06
Nodes (49): RollMode, _resolve_mods(), attack_modifiers(), check_modifiers(), test_fire_rune_las_salvaciones_de_fin_de_turno(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades() (+41 more)

### Community 144 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 146 - "Trait"
Cohesion: 0.02
Nodes (21): CallTheHuntBonus, EldritchKnightFeatures, SamuraiFeatures, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry (+13 more)

### Community 147 - "test_soulknife_veil.py"
Cohesion: 0.24
Nodes (14): PsychicVeilAction, Psychic Veil (13), _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 148 - "_de"
Cohesion: 0.05
Nodes (12): _contexto(), _de(), ActionSurgeAction, SecondWindAction, _rasgo(), _aliados(), _armas_de(), CunningHideAction (+4 more)

### Community 155 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 156 - "SpellcastingDef"
Cohesion: 0.07
Nodes (21): spell_slots_for(), SpellcastingDef, SubclassDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+13 more)

### Community 160 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (8): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17), Samurai (XGE)

### Community 162 - "RogueFeatures"
Cohesion: 0.05
Nodes (25): RogueFeatures, Alta, Alta, Alta, Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado (+17 more)

### Community 166 - ".alive"
Cohesion: 0.10
Nodes (5): _objetivos_impel(), _armas_melee_de(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), hay_utilitaria_accion()

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_skills.py`, `FighterFeatures`, `test_berserker.py`, `RuneKnightFeatures`, `pick`, `Combatant`, `apply_inquisitive`, `test_lair.py`, `_pj`, `test_utility.py`, `test_legendary.py`, `BerserkerFeatures`, `RollMode`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `Trait`, `StormHeraldFeatures`, `_de`, `test_soulknife_veil.py`, `condition_parser.py`, `test_samurai.py`, `RngMax`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `_ataque_carga`, `RogueFeatures`, `test_conditions.py`, `_mon`, `ArcaneArcherFeatures`, `.alive`, `test_parry.py`, `test_psi_warrior.py`, `test_magic_resistance.py`, `BarbarianFeatures`, `helpers/__init__.py`, `test_beast.py`, `test_spells.py`, `roll_modifiers.py`, `test_champion.py`, `UsageKind`, `test_rune_knight.py`, `saving_throw`, `AttackRange`, `test_giant.py`, `Spellcasting`, `re`, `apply_condition`, `test_swashbuckler_panache.py`, `test_phantom_ghost_walk.py`, `Abilities`, `dnd_sim/__init__.py`, `stub_salvacion`, `WildHeartFeatures`, `PsiWarriorFeatures`, `loader.py`, `inflict_damage`, `test_mastery.py`, `consumir_marcas`, `hooks`, `psionic_dice_count`, `Monster`, `rules/classes/__init__.py`, `test_assassin_primera_ronda.py`, `ActionType`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.040674603174603176 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_skills.py`, `test_relentless.py`, `test_berserker.py`, `begin_turn`, `RuneKnightFeatures`, `apply_psi_warrior`, `test_ancestral_guardian.py`, `apply_inquisitive`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `apply_cavalier`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `RollMode`, `test_samurai.py`, `test_zealot.py`, `condition_parser.py`, `_ctx`, `test_attach.py`, `test_cavalier.py`, `SaveDamage`, `pj_picaro`, `test_fighter.py`, `test_conditions.py`, `_mon`, `_revienta`, `TurnResources`, `test_parry.py`, `test_psi_warrior.py`, `test_swashbuckler_rakish.py`, `apply_class`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `test_beast.py`, `test_extra_damage.py`, `test_champion.py`, `_escudo_partida`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `GiantsMightAction`, `test_death.py`, `test_magical.py`, `_invocada`, `apply_fighter`, `apply_rune_knight`, `AttackRange`, `encounter.py`, `test_giant.py`, `Spellcasting`, `test_multiattack.py`, `random`, `_nube_partida`, `apply_condition`, `test_backgrounds.py`, `PsiBulwarkAction`, `Attack`, `run_combat`, `_con_estilo`, `Abilities`, `test_undead_fortitude.py`, `apply_eldritch_knight`, `build_spell_actions`, `test_azer.py`, `test_martial_advantage.py`, `Condition`, `Monster`, `rules/classes/__init__.py`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `FighterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.03859649122807018 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `test_relentless.py`, `FighterFeatures`, `ZealotFeatures`, `pick`, `test_ancestral_guardian.py`, `RuneKnightFeatures`, `apply_inquisitive`, `BerserkerFeatures`, `RollMode`, `StormHeraldFeatures`, `test_attach.py`, `RogueFeatures`, `ArcaneArcherFeatures`, `wild_magic.py`, `test_sustituir_ataque.py`, `BarbarianFeatures`, `encounter.py`, `BeastFeatures`, `apply_condition`, `test_swashbuckler_panache.py`, `GiantFeatures`, `dnd_sim/__init__.py`, `WildHeartFeatures`, `PsiWarriorFeatures`, `loader.py`, `inflict_damage`, `hooks`, `rules/classes/__init__.py`, `ActionType`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
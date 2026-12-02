# Graph Report - DnDBalancer  (2026-12-02)

## Corpus Check
- 334 files · ~293,843 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5491 nodes · 20742 edges · 178 communities (134 shown, 44 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3161 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eb252a7b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- combatant.py
- test_berserker.py
- condition_parser.py
- ArcaneArcherFeatures
- pick
- test_ancestral_guardian.py
- RogueFeatures
- ZealotFeatures
- test_spells.py
- test_lair.py
- RuneKnightFeatures
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- _hechizo
- test_samurai.py
- rogue/__init__.py
- test_zealot.py
- RngMax
- Combatant
- apply_barbarian
- legendary_phase
- load_monster
- test_attach.py
- test_cavalier.py
- IntimidatingPresenceAction
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- main.py
- test_conditions.py
- puntos.py
- test_enlarge.py
- test_mastermind_tactics.py
- apply_inquisitive
- test_scout_sudden_strike.py
- test_mastery.py
- psionic_dice_count
- warnings
- encounter.py
- attack_roll
- TelekineticMasterAction
- apply_phantom
- helpers/__init__.py
- test_magic_resistance.py
- _ataque_carga
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- test_rune_knight.py
- SaveDamage
- LegendaryState
- test_multiattack.py
- test_death.py
- inflict_damage
- apply_cavalier
- ConditionAction
- contexto
- test_battle_master.py
- argparse
- test_assassin_primera_ronda.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- Trait
- PsiBulwarkAction
- loader.py
- test_backgrounds.py
- _marcado
- apply_condition
- test_pack_tactics.py
- AttackAction
- run_combat
- _pj
- test_phantom_ghost_walk.py
- _parchea_ataque
- Rune Knight (TCE)
- test_scout_ambush_master.py
- Abilities
- wild_magic.py
- test_assassin_death_strike.py
- traits/__init__.py
- dnd_sim/__init__.py
- legendary_parser.py
- test_psi_warrior.py
- test_undead_fortitude.py
- saving_throw
- _con_estilo
- SpellSlots
- roll_initiative
- Attack
- attack_damage.py
- _bajo_golpe
- rage_damage
- DnD Sim
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- random
- WildHeartFeatures
- fighter/__init__.py
- test_martial_advantage.py
- AttackRange
- check_modifiers
- test_sustituir_ataque.py
- _ejecuta
- Monster
- ActionUsage
- multiattack_parser.py
- _ctx
- PJSpellAction
- verificar.py
- Receta para añadir una subclase del Rogue
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- ActionType
- estado.py
- Psi Warrior (PHB 2024)
- capas.py
- pj
- apply_fighter
- test_arquitectura.py
- Any
- apply_class
- SpellcastingDef
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- normalize_ability
- test_traits.py
- _RngBajo
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dorado.py
- .alive
- heroic_rally_amount
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_sustitucion_hace_un_solo_par_de_picks
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 274 edges
4. `Condition` - 273 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 204 edges
9. `pick()` - 176 edges
10. `apply_fighter()` - 167 edges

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

## Communities (178 total, 44 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (10): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Wails from the Grave (3) (+2 more)

### Community 1 - "combatant.py"
Cohesion: 0.05
Nodes (7): ability_mod(), DamageType, parse_damage_type(), GhostWalkAction, PhantomFeatures, Ghost Walk (13), test_invalid_damage_type_raises()

### Community 2 - "test_berserker.py"
Cohesion: 0.11
Nodes (32): _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+24 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 4 - "ArcaneArcherFeatures"
Cohesion: 0.12
Nodes (3): ArcaneArcherFeatures, _CtxConRng, _otros_enemigos()

### Community 5 - "pick"
Cohesion: 0.05
Nodes (13): pick(), Attach, _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+5 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (11): sneak_attack_dice(), CunningHideAction, SteadyAimAction, _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), _rasgo(), RogueFeatures (+3 more)

### Community 8 - "ZealotFeatures"
Cohesion: 0.08
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (50): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), _npc() (+42 more)

### Community 10 - "test_lair.py"
Cohesion: 0.13
Nodes (18): pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido(), test_guarida_pasa_magical_a_las_salvaciones() (+10 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (26): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (36): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+28 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (17): preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto() (+9 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (56): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco() (+48 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.20
Nodes (9): DUDAS DE REGLA, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE, TODO — DnDBalancer / dnd_sim (+1 more)

### Community 17 - "_hechizo"
Cohesion: 0.34
Nodes (16): construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "rogue/__init__.py"
Cohesion: 0.12
Nodes (11): ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, _registrar_subclase_falsa(), test_subclase_falsa_se_aplica_desde_nivel_3(), test_subclase_falsa_se_rechaza_por_debajo_de_nivel_3() (+3 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (74): _log_target(), WarriorHealAction, _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, _accion(), _decision() (+66 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "Combatant"
Cohesion: 0.11
Nodes (9): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+1 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (46): apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7(), test_apply_habilidad_fuera_de_lista_lanza_error() (+38 more)

### Community 24 - "legendary_phase"
Cohesion: 0.24
Nodes (22): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_no_actua_si_el_combate_ya_terminado() (+14 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (34): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+26 more)

### Community 26 - "test_attach.py"
Cohesion: 0.18
Nodes (28): desenganchar(), enganchador_de(), intentar_desenganche(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.13
Nodes (32): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10() (+24 more)

### Community 28 - "IntimidatingPresenceAction"
Cohesion: 0.16
Nodes (14): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14() (+6 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.05
Nodes (38): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+30 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+22 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (71): normalize_tool(), apply_rogue(), apply_mastermind(), apply_scout(), CheckModifiers, Master of Intrigue (3), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+63 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.12
Nodes (38): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+30 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_enlarge.py"
Cohesion: 0.22
Nodes (9): Spellcasting, _datos(), _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_solo_el_duergar_con_enlarge_declara_variante(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 37 - "test_mastermind_tactics.py"
Cohesion: 0.31
Nodes (14): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+6 more)

### Community 38 - "apply_inquisitive"
Cohesion: 0.04
Nodes (26): apply_inquisitive(), InquisitiveFeatures, Alta, DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3) (+18 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "psionic_dice_count"
Cohesion: 0.14
Nodes (19): psionic_dice_count(), _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero() (+11 more)

### Community 42 - "warnings"
Cohesion: 0.11
Nodes (11): _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError (+3 more)

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (18): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+10 more)

### Community 44 - "attack_roll"
Cohesion: 0.22
Nodes (22): attack_roll(), remove_invisibility_on_action(), pj_parry(), test_tag_del_motor_sin_magical_usa_el_sufijo(), _arquero_parry(), _ataque(), _datos(), _fijar_d20() (+14 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 47 - "apply_phantom"
Cohesion: 0.05
Nodes (43): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses() (+35 more)

### Community 48 - "helpers/__init__.py"
Cohesion: 0.10
Nodes (24): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+16 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (19): save_modifiers(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan(), test_el_aliento_del_dragon_no_es_magico() (+11 more)

### Community 50 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.17
Nodes (20): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota() (+12 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (88): AttackModifiers, _mods_objetivo(), _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+80 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.07
Nodes (23): _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), ctx_skills(), _SoloMod (+15 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (43): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+35 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "json"
Cohesion: 0.05
Nodes (36): Race, _cache_path(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+28 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.22
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (115): rune_uses(), runes_known_count(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), modificar_prueba(), _accion_storm(), _escudo_partida() (+107 more)

### Community 66 - "SaveDamage"
Cohesion: 0.23
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "LegendaryState"
Cohesion: 0.13
Nodes (16): _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub (+8 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - "inflict_damage"
Cohesion: 0.09
Nodes (23): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down(), _liberar_turno_extra() (+15 more)

### Community 71 - "apply_cavalier"
Cohesion: 0.12
Nodes (14): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+6 more)

### Community 72 - "ConditionAction"
Cohesion: 0.11
Nodes (11): _apply_condition_riders(), ConditionAction, RepeatSave, ctx_quieto(), test_la_resistencia_funciona_en_todas_las_rutas(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_condition_action_de_hechizo_pasa_magical(), spy() (+3 more)

### Community 73 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.06
Nodes (57): maneuvers_known_count(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda(), _completa() (+49 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "test_assassin_primera_ronda.py"
Cohesion: 0.10
Nodes (19): apply_assassin(), AssassinFeatures, test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _golpe_forzado(), _politica_simple(), _preparar() (+11 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.07
Nodes (25): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos() (+17 more)

### Community 79 - "Trait"
Cohesion: 0.04
Nodes (22): __dir__(), __getattr__(), sample(), _clean(), normalize_skill(), skill_ability(), AttackEntry, CombatAction (+14 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.25
Nodes (10): _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito(), test_el_bulwark_no_actua_por_debajo_del_nivel_quince(), test_el_bulwark_no_es_elegible_si_ya_activo() (+2 more)

### Community 81 - "loader.py"
Cohesion: 0.07
Nodes (24): doblar_dados(), parse_attach_effects(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _extract_multiattack_alternatives(), _norm_name(), _parse_attack_actions() (+16 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (17): Background, get_background(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "apply_condition"
Cohesion: 0.04
Nodes (106): has_escape_text(), parse_escape(), _skills_for(), ability_check(), apply_condition(), _as_condition(), attempt_escapes(), _condicion_bloqueada() (+98 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "AttackAction"
Cohesion: 0.11
Nodes (9): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AttackAction, SaveAction, CombatantType (+1 more)

### Community 88 - "run_combat"
Cohesion: 0.22
Nodes (11): run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga() (+3 more)

### Community 89 - "_pj"
Cohesion: 0.03
Nodes (160): ability_check_bonus(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+152 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 92 - "Rune Knight (TCE)"
Cohesion: 0.13
Nodes (7): CombatState, _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _notify_damage_taken(), Rune Knight (TCE), test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (32): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+24 more)

### Community 95 - "wild_magic.py"
Cohesion: 0.08
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.10
Nodes (38): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+30 more)

### Community 97 - "traits/__init__.py"
Cohesion: 0.04
Nodes (19): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+11 more)

### Community 98 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (32): BarbarianFeatures, ExtendRageAction, _rasgo(), AncestralGuardianFeatures, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction (+24 more)

### Community 99 - "legendary_parser.py"
Cohesion: 0.10
Nodes (14): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+6 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (17): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia() (+9 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "saving_throw"
Cohesion: 0.03
Nodes (39): roll_dice(), log_line(), proficiency_bonus(), _objetivo_enganche(), valid_targets(), _cd(), _dado_mar(), _enemigos_en_aura() (+31 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 105 - "roll_initiative"
Cohesion: 0.25
Nodes (8): d20(), roll_d20(), roll_initiative(), Champion (PHB 2024), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (35): D20Result, RollMode, Attack, test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_crushing_throw_solo_en_arrojadiza_con_fue() (+27 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.11
Nodes (13): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _efectos_de_impacto(), _reaccion_si_procede() (+5 more)

### Community 108 - "_bajo_golpe"
Cohesion: 0.21
Nodes (18): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 109 - "rage_damage"
Cohesion: 0.19
Nodes (8): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 112 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 113 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 114 - "fighter/__init__.py"
Cohesion: 0.10
Nodes (5): ActionSurgeAction, SecondWindAction, _rasgo(), apply_champion(), ChampionFeatures

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "AttackRange"
Cohesion: 0.09
Nodes (47): AttackRange, _accion_feinting(), _atacado(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _parry(), _ripostea_directa() (+39 more)

### Community 117 - "check_modifiers"
Cohesion: 0.10
Nodes (14): check_modifiers(), _condiciones(), evaluar_d20(), _hooks(), _instancias(), _modificar_tirada(), _mods_rasgos(), umbral_critico() (+6 more)

### Community 118 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 119 - "_ejecuta"
Cohesion: 0.23
Nodes (12): _ejecuta(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez(), test_goading_attack_marca_al_objetivo_si_falla_la_salvacion(), test_goading_attack_no_marca_si_pasa_la_salvacion(), test_menacing_attack_asusta_si_falla_la_salvacion_de_sabiduria(), test_menacing_attack_no_asusta_si_pasa_la_salvacion() (+4 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (88): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+80 more)

### Community 121 - "ActionUsage"
Cohesion: 0.09
Nodes (11): SamuraiFeatures, ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.22
Nodes (4): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "_ctx"
Cohesion: 0.07
Nodes (63): Condition, attack_modifiers(), _mods_atacante(), test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _ctx(), pj_con_espada(), _accion() (+55 more)

### Community 125 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 127 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.22
Nodes (8): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.15
Nodes (17): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), _accion(), _pixie() (+9 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "ActionType"
Cohesion: 0.05
Nodes (30): ActionType, actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), TurnResources (+22 more)

### Community 132 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 133 - "Psi Warrior (PHB 2024)"
Cohesion: 0.29
Nodes (5): bulwark_targets(), psionic_die_sides(), Psi Warrior (PHB 2024), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 134 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 135 - "pj"
Cohesion: 0.24
Nodes (10): _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 136 - "apply_fighter"
Cohesion: 0.06
Nodes (79): second_wind_uses(), apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas() (+71 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "apply_class"
Cohesion: 0.08
Nodes (36): apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_registra_world_tree(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+28 more)

### Community 140 - "SpellcastingDef"
Cohesion: 0.15
Nodes (7): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 143 - "test_traits.py"
Cohesion: 0.11
Nodes (27): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 147 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 148 - ".alive"
Cohesion: 0.05
Nodes (9): _armas_melee_de(), _aliados_en_aura(), _en_aura(), StormHeraldFeatures, _aliados_heridos(), _en_10_pies(), _es_aliado(), _armas_melee_de() (+1 more)

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `_ctx` to `combatant.py`, `test_berserker.py`, `condition_parser.py`, `ArcaneArcherFeatures`, `pick`, `ActionType`, `RogueFeatures`, `test_superior_invisibility.py`, `test_spells.py`, `Any`, `RuneKnightFeatures`, `test_utility.py`, `test_lair.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `_hechizo`, `test_samurai.py`, `test_traits.py`, `.alive`, `RngMax`, `Combatant`, `test_attach.py`, `test_cavalier.py`, `IntimidatingPresenceAction`, `spell_parser.py`, `pj_picaro`, `test_conditions.py`, `test_enlarge.py`, `apply_inquisitive`, `test_mastery.py`, `psionic_dice_count`, `warnings`, `attack_roll`, `TelekineticMasterAction`, `helpers/__init__.py`, `test_magic_resistance.py`, `_ataque_carga`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `LegendaryState`, `inflict_damage`, `ConditionAction`, `contexto`, `test_battle_master.py`, `test_assassin_primera_ronda.py`, `combat/attack.py`, `Trait`, `loader.py`, `_marcado`, `apply_condition`, `test_pack_tactics.py`, `AttackAction`, `_pj`, `test_phantom_ghost_walk.py`, `Abilities`, `test_assassin_death_strike.py`, `traits/__init__.py`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `saving_throw`, `_bajo_golpe`, `WildHeartFeatures`, `check_modifiers`, `_ejecuta`, `Monster`, `ActionUsage`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_superior_invisibility.py`, `test_berserker.py`, `ActionType`, `test_ancestral_guardian.py`, `pj`, `apply_fighter`, `test_spells.py`, `test_lair.py`, `apply_class`, `test_utility.py`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `test_zealot.py`, `apply_barbarian`, `legendary_phase`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `IntimidatingPresenceAction`, `pj_picaro`, `test_conditions.py`, `test_enlarge.py`, `apply_inquisitive`, `psionic_dice_count`, `encounter.py`, `attack_roll`, `TelekineticMasterAction`, `test_magic_resistance.py`, `test_mastermind_misdirection.py`, `test_beast.py`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `json`, `test_rune_knight.py`, `SaveDamage`, `test_multiattack.py`, `test_death.py`, `inflict_damage`, `apply_cavalier`, `ConditionAction`, `test_battle_master.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `apply_condition`, `test_pack_tactics.py`, `Abilities`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `_con_estilo`, `Attack`, `_bajo_golpe`, `rage_damage`, `random`, `test_martial_advantage.py`, `AttackRange`, `check_modifiers`, `test_sustituir_ataque.py`, `Monster`, `_ctx`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `combatant.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04658197217180883 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `test_superior_invisibility.py`, `combatant.py`, `ArcaneArcherFeatures`, `pick`, `RogueFeatures`, `ZealotFeatures`, `RuneKnightFeatures`, `test_traits.py`, `.alive`, `.on_rage_start`, `.on_rage_end`, `.reduce_damage_to_allies`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `BeastFeatures`, `.after_failed_save`, `.grant_save_modifiers`, `.after_failed_check`, `.blocks_condition`, `.modify_check_modifiers`, `apply_inquisitive`, `.on_any_turn_start`, `.on_any_turn_end`, `.on_turn_end`, `warnings`, `.on_creature_death`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.on_reduced_to_zero_hp`, `.survives_at_zero_hp`, `.on_turn_start`, `MastermindFeatures`, `test_assassin_primera_ronda.py`, `combat/attack.py`, `apply_condition`, `Rune Knight (TCE)`, `wild_magic.py`, `traits/__init__.py`, `dnd_sim/__init__.py`, `saving_throw`, `WildHeartFeatures`, `fighter/__init__.py`, `test_sustituir_ataque.py`, `ActionUsage`, `Any`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
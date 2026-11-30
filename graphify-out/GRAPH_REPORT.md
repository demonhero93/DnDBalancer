# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 316 files · ~276,727 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5131 nodes · 19550 edges · 160 communities (142 shown, 18 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3050 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3320a24e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- apply_inquisitive
- spell_parser.py
- AttackRange
- test_storm_herald.py
- _pj
- _mon
- test_ancestral_guardian.py
- _de
- hooks
- test_spells.py
- pick
- roll_modifiers.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- psionic_dice_count
- test_inquisitive_fighting.py
- test_condition_immunities.py
- apply_barbarian
- test_conditions.py
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- .alive
- fighter.py
- GiantsMightAction
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- loader.py
- legendary_parser.py
- inflict_damage
- aplicar_lanzamiento
- test_mastery.py
- _revienta
- condition_parser.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- roll_dice
- rogue.py
- _ataque_carga
- test_magic_resistance.py
- apply_condition
- dorado_datos.py
- test_cavalier.py
- test_beast.py
- _commanda
- apply_rogue
- test_champion.py
- pathlib
- load_class_spell_list
- test_loader_actions.py
- test_sustituir_ataque.py
- contexto
- test_rune_knight.py
- test_area.py
- test_lair.py
- MultiattackAction
- saving_throw
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- test_martial_advantage.py
- test_assassin_envenom.py
- storm_herald.py
- TurnResources
- combat/attack.py
- ActionType
- PsiBulwarkAction
- _parchea_ataque
- test_backgrounds.py
- _marcado
- test_checks_escapes.py
- test_skills.py
- RollMode
- spells/__init__.py
- Condition
- ZealotFeatures
- apply_eldritch_knight
- capas.py
- json
- ArcaneArcherFeatures
- Abilities
- .can_act
- test_devious_strikes.py
- dnd_sim/__init__.py
- BarbarianFeatures
- multiattack_parser.py
- test_psi_warrior.py
- random
- Combatant
- _con_estilo
- apply_cavalier
- valid_targets
- Attack
- test_zealot.py
- legendary_phase
- test_pack_tactics.py
- DnD Sim
- Spellcasting
- _escudo_partida
- test_enlarge.py
- test_world_tree.py
- simulate
- test_battle_master.py
- _contexto
- runic_shield_uses
- test_assassin_primera_ronda.py
- Monster
- ActionUsage
- SpellcastingDef
- _ctx
- test_undead_fortitude.py
- test_traits.py
- _invocada
- SaveDamage
- roll_d20
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- normalize_ability
- rage_damage
- AreaSaveAction
- Trait
- _trait
- test_arquitectura.py
- apply_rune_knight
- apply_class
- test_cloud_rune_guards_sin_rng
- build_spell_actions
- verificar.py
- run_combat
- CombatState
- test_assassin_death_strike.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- GiantFeatures
- WorldTreeFeatures
- test_inquisitive_eye_for_weakness.py
- helpers/__init__.py
- superiority_dice_count
- _RngBajo
- ctx_recursos
- argparse
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 260 edges
5. `Monster` - 256 edges
6. `apply_condition()` - 219 edges
7. `attack_roll()` - 215 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 158 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (160 total, 18 thin omitted)

### Community 0 - "apply_inquisitive"
Cohesion: 0.08
Nodes (12): _marca_permite_sneak(), apply_inquisitive(), InsightfulFightingAction, _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro() (+4 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (37): AttackRange, _armas_melee_de(), BerserkerFeatures, _golpe_sin_armas(), _es_arma_apta(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados() (+29 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (42): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+34 more)

### Community 4 - "_pj"
Cohesion: 0.06
Nodes (59): ability_check_bonus(), apply_beast(), apply_wild_magic(), test_apply_beast_sin_clase_da_value_error(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla() (+51 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (37): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (23): AncestralGuardianFeatures, _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+15 more)

### Community 7 - "_de"
Cohesion: 0.04
Nodes (16): normalize_tool(), _de(), RogueFeatures, apply_assassin(), AssassinFeatures, InquisitiveFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+8 more)

### Community 8 - "hooks"
Cohesion: 0.07
Nodes (22): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino() (+14 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (39): parse_spell(), spell_action(), apply_concentration(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+31 more)

### Community 10 - "pick"
Cohesion: 0.04
Nodes (16): pick(), _objetivos_impel(), _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _armas_melee_de(), CavalierFeatures (+8 more)

### Community 11 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (20): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _modificar_tirada(), _mods_atacante(), _mods_fijos() (+12 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (22): ConditionInstance, ConditionTracker, ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (35): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+27 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (22): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo(), _lista() (+14 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (39): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 22 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (14): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (60): apply_barbarian(), RageAction, apply_berserker(), IntimidatingPresenceAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+52 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (37): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+29 more)

### Community 25 - "load_monster"
Cohesion: 0.07
Nodes (36): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+28 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - ".alive"
Cohesion: 0.11
Nodes (9): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _contexto_de(), _romper_invisibilidad_al_lanzar(), _contexto_de_reaccion() (+1 more)

### Community 30 - "fighter.py"
Cohesion: 0.08
Nodes (21): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+13 more)

### Community 31 - "GiantsMightAction"
Cohesion: 0.17
Nodes (11): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+3 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 34 - "test_giant.py"
Cohesion: 0.11
Nodes (21): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+13 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "loader.py"
Cohesion: 0.06
Nodes (31): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _apply_enlarged_damage(), _damage_type() (+23 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.07
Nodes (20): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+12 more)

### Community 38 - "inflict_damage"
Cohesion: 0.08
Nodes (14): DamageType, parse_damage_type(), _absorber_pv_temporales(), apply_damage_modifiers(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down() (+6 more)

### Community 39 - "aplicar_lanzamiento"
Cohesion: 0.24
Nodes (11): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (27): al_acertar(), al_fallar(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma(), _atacante() (+19 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (12): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+4 more)

### Community 43 - "encounter.py"
Cohesion: 0.08
Nodes (20): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+12 more)

### Community 44 - "test_parry.py"
Cohesion: 0.16
Nodes (28): parse_traits(), pj_parry(), test_una_descripcion_no_interpretable_no_aporta_daño(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia() (+20 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "roll_dice"
Cohesion: 0.05
Nodes (10): Paquetes con fachada, roll_dice(), proficiency_bonus(), ActionSurgeAction, SecondWindAction, _en_5_pies(), _es_aliado(), FighterFeatures (+2 more)

### Community 47 - "rogue.py"
Cohesion: 0.08
Nodes (15): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), unerring_eye_uses() (+7 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "apply_condition"
Cohesion: 0.10
Nodes (20): _apply_condition_riders(), apply_condition(), end_turn(), RepeatSave, test_can_act_y_can_react(), test_condicion_fuera_del_enum_lanza_value_error(), test_dos_combates_seguidos_empiezan_sin_condiciones(), test_dos_instancias_de_la_misma_condicion_de_fuentes_distintas() (+12 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (86): WeaponAttackAction, FormOfTheBeast, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo() (+78 more)

### Community 54 - "_commanda"
Cohesion: 0.16
Nodes (18): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+10 more)

### Community 57 - "apply_rogue"
Cohesion: 0.10
Nodes (47): apply_rogue(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+39 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (37): apply_champion(), _champion(), _fighter(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+29 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "load_class_spell_list"
Cohesion: 0.08
Nodes (6): load_class_spell_list(), _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 64 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.10
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+24 more)

### Community 66 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+25 more)

### Community 68 - "MultiattackAction"
Cohesion: 0.20
Nodes (14): MultiattackAction, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 69 - "saving_throw"
Cohesion: 0.05
Nodes (28): _log_target(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), legendary_resistance(), _presupuesto() (+20 more)

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (30): apply_fighter(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+22 more)

### Community 72 - "ctx_runas"
Cohesion: 0.13
Nodes (14): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+6 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "storm_herald.py"
Cohesion: 0.08
Nodes (10): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+2 more)

### Community 77 - "TurnResources"
Cohesion: 0.26
Nodes (9): TurnResources, _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+1 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.08
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte() (+9 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (26): __dir__(), __getattr__(), log_line(), sample(), ActionType, AttackEntry, CombatAction, _en_5_pies() (+18 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (57): begin_turn(), ctx_5(), _espada_fija(), pj_guerrero500(), pj_regeneracion(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), _ataque(), _check_fijo() (+49 more)

### Community 85 - "test_skills.py"
Cohesion: 0.06
Nodes (27): _clean(), normalize_skill(), skill_ability(), parse_escape(), _skills_for(), skill_bonus(), _validar_habilidades(), ctx_skills() (+19 more)

### Community 86 - "RollMode"
Cohesion: 0.10
Nodes (21): RollMode, ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check() (+13 more)

### Community 87 - "spells/__init__.py"
Cohesion: 0.11
Nodes (23): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles() (+15 more)

### Community 88 - "Condition"
Cohesion: 0.07
Nodes (15): has_escape_text(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), Condition, _contar(), _dano_de_envenom(), _label() (+7 more)

### Community 89 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 90 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 93 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 94 - "Abilities"
Cohesion: 0.13
Nodes (25): Abilities, PlayerCharacter, _build_pj(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_owlbear_multiattack_exact_counts(), test_sin_condiciones_el_dano_no_cambia(), _guerrero_y_ogro(), _target() (+17 more)

### Community 95 - ".can_act"
Cohesion: 0.11
Nodes (3): WildMagicFeatures, _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 96 - "test_devious_strikes.py"
Cohesion: 0.11
Nodes (27): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+19 more)

### Community 97 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (16): ability_mod(), DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+8 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.14
Nodes (5): BarbarianFeatures, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (22): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+14 more)

### Community 101 - "random"
Cohesion: 0.26
Nodes (19): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+11 more)

### Community 102 - "Combatant"
Cohesion: 0.09
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+2 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 105 - "valid_targets"
Cohesion: 0.09
Nodes (14): _objetivo_enganche(), valid_targets(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores() (+6 more)

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (48): D20Result, attack_roll(), Attack, _nuevo_ataque(), test_cola_baja_la_tasa_efectiva(), simular(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+40 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (68): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), espia(), _espiar_divine(), _fallos() (+60 more)

### Community 108 - "legendary_phase"
Cohesion: 0.24
Nodes (22): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_no_actua_si_el_combate_ya_terminado() (+14 more)

### Community 109 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.11
Nodes (12): parse_spellcasting(), _accion_ataque(), _accion_condicion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio() (+4 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.15
Nodes (15): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+7 more)

### Community 113 - "test_enlarge.py"
Cohesion: 0.23
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+8 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (31): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+23 more)

### Community 115 - "simulate"
Cohesion: 0.17
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes() (+1 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.04
Nodes (108): maneuvers_known_count(), superiority_die_sides(), roll_initiative(), FeintingAttackAction, apply_battle_master(), consumir_marcas(), _accion_feinting(), _atacado() (+100 more)

### Community 117 - "_contexto"
Cohesion: 0.16
Nodes (3): _contexto(), BattleMasterRallyAction, _rasgo()

### Community 119 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+74 more)

### Community 121 - "ActionUsage"
Cohesion: 0.12
Nodes (16): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 122 - "SpellcastingDef"
Cohesion: 0.14
Nodes (8): spell_slots_for(), SpellcastingDef, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 123 - "_ctx"
Cohesion: 0.12
Nodes (40): _ctx(), pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+32 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "test_traits.py"
Cohesion: 0.09
Nodes (31): attack_modifiers(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+23 more)

### Community 126 - "_invocada"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 127 - "SaveDamage"
Cohesion: 0.19
Nodes (7): _check_fields(), _construir(), _error(), build_save_action(), SaveAction, SaveDamage, _accion_salvacion()

### Community 128 - "roll_d20"
Cohesion: 0.14
Nodes (5): heroic_rally_amount(), d20(), roll_d20(), Champion (PHB 2024), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero()

### Community 129 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "normalize_ability"
Cohesion: 0.20
Nodes (3): normalize_ability(), _parse_proficiencies(), CombatantType

### Community 133 - "rage_damage"
Cohesion: 0.15
Nodes (10): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb() (+2 more)

### Community 135 - "Trait"
Cohesion: 0.04
Nodes (4): Attach, CallTheHuntBonus, ChampionFeatures, Trait

### Community 136 - "_trait"
Cohesion: 0.12
Nodes (39): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+31 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "apply_rune_knight"
Cohesion: 0.12
Nodes (12): runes_known_count(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+4 more)

### Community 139 - "apply_class"
Cohesion: 0.05
Nodes (40): ExtendRageAction, apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, SpikedArmorAction, NaturalWeapon, apply_class(), ClassDef (+32 more)

### Community 140 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.18
Nodes (13): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+5 more)

### Community 141 - "build_spell_actions"
Cohesion: 0.20
Nodes (14): build_spell_actions(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), test_el_hechizado_ataca_a_los_de_su_propio_bando(), test_el_hechizado_invierte_los_objetivos_de_ataque(), test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar() (+6 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "run_combat"
Cohesion: 0.20
Nodes (12): run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+4 more)

### Community 145 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 147 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 149 - "WorldTreeFeatures"
Cohesion: 0.19
Nodes (4): _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 150 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 151 - "helpers/__init__.py"
Cohesion: 0.23
Nodes (9): barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+1 more)

### Community 171 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `apply_inquisitive`, `test_relentless.py`, `AttackRange`, `test_storm_herald.py`, `rage_damage`, `test_ancestral_guardian.py`, `_mon`, `_trait`, `AreaSaveAction`, `apply_rune_knight`, `apply_class`, `roll_modifiers.py`, `test_cloud_rune_guards_sin_rng`, `test_legendary.py`, `test_eldritch_knight.py`, `test_utility.py`, `run_combat`, `test_samurai.py`, `test_races.py`, `build_spell_actions`, `test_condition_immunities.py`, `apply_barbarian`, `test_conditions.py`, `test_attach.py`, `RngExplota`, `test_death.py`, `GiantsMightAction`, `test_giant.py`, `_revienta`, `encounter.py`, `test_parry.py`, `TelekineticMasterAction`, `test_spells.py`, `test_magic_resistance.py`, `apply_condition`, `test_cavalier.py`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `test_sustituir_ataque.py`, `test_rune_knight.py`, `test_area.py`, `test_lair.py`, `MultiattackAction`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `test_martial_advantage.py`, `TurnResources`, `combat/attack.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `test_skills.py`, `RollMode`, `apply_eldritch_knight`, `test_psi_warrior.py`, `random`, `_con_estilo`, `apply_cavalier`, `Attack`, `test_zealot.py`, `legendary_phase`, `test_pack_tactics.py`, `Spellcasting`, `_escudo_partida`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `_ctx`, `test_undead_fortitude.py`, `test_traits.py`, `_invocada`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `apply_inquisitive` be split into smaller, more focused modules?**
  _Cohesion score 0.08067226890756303 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `spell_parser.py`, `AttackRange`, `test_storm_herald.py`, `normalize_ability`, `_mon`, `_de`, `hooks`, `test_spells.py`, `pick`, `roll_modifiers.py`, `test_utility.py`, `test_cloud_rune_guards_sin_rng`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `RuneKnightFeatures`, `test_samurai.py`, `test_assassin_death_strike.py`, `psionic_dice_count`, `WorldTreeFeatures`, `test_inquisitive_fighting.py`, `apply_barbarian`, `test_condition_immunities.py`, `test_conditions.py`, `test_attach.py`, `test_giant.py`, `loader.py`, `legendary_parser.py`, `inflict_damage`, `test_mastery.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `roll_dice`, `_ataque_carga`, `test_magic_resistance.py`, `apply_condition`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `contexto`, `test_rune_knight.py`, `test_lair.py`, `saving_throw`, `WildHeartFeatures`, `build_spell_actions`, `ctx_runas`, `test_assassin_envenom.py`, `storm_herald.py`, `TurnResources`, `ActionType`, `PsiBulwarkAction`, `_marcado`, `test_checks_escapes.py`, `test_skills.py`, `RollMode`, `spells/__init__.py`, `ArcaneArcherFeatures`, `Abilities`, `test_devious_strikes.py`, `dnd_sim/__init__.py`, `BarbarianFeatures`, `test_psi_warrior.py`, `Combatant`, `Attack`, `test_pack_tactics.py`, `Spellcasting`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `test_assassin_primera_ronda.py`, `Monster`, `_ctx`, `test_traits.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08115942028985507 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `_pj`, `rage_damage`, `test_ancestral_guardian.py`, `_mon`, `hooks`, `_trait`, `test_storm_herald.py`, `apply_class`, `roll_modifiers.py`, `test_cloud_rune_guards_sin_rng`, `test_legendary.py`, `test_eldritch_knight.py`, `test_utility.py`, `test_hechizos_pj.py`, `test_samurai.py`, `psionic_dice_count`, `apply_barbarian`, `helpers/__init__.py`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `AreaSaveAction`, `loader.py`, `legendary_parser.py`, `inflict_damage`, `aplicar_lanzamiento`, `test_mastery.py`, `_revienta`, `test_parry.py`, `test_spells.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_cavalier.py`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `test_rune_knight.py`, `apply_fighter`, `test_extra_damage.py`, `TurnResources`, `combat/attack.py`, `ActionType`, `_parchea_ataque`, `_marcado`, `test_checks_escapes.py`, `Abilities`, `dnd_sim/__init__.py`, `multiattack_parser.py`, `test_psi_warrior.py`, `random`, `Combatant`, `test_pack_tactics.py`, `Spellcasting`, `_escudo_partida`, `test_enlarge.py`, `test_world_tree.py`, `simulate`, `test_battle_master.py`, `Monster`, `_ctx`, `test_traits.py`, `SaveDamage`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
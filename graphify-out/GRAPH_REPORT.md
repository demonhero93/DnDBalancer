# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 327 files · ~287,716 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5344 nodes · 20282 edges · 185 communities (136 shown, 49 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3129 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3fb713cf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- _condicion_con_salvacion
- AttackRange
- normalize_ability
- test_wild_magic.py
- apply_battle_master
- test_ancestral_guardian.py
- Any
- test_proficiency.py
- test_spells.py
- _de
- dnd_sim/__init__.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- SpellSlots
- test_samurai.py
- test_races.py
- ZealotFeatures
- test_phantom_wails.py
- Combatant
- _pj
- TurnResources
- test_loader.py
- test_attach.py
- RngExplota
- test_death.py
- CombatAction
- fighter.py
- pj_picaro
- BeastFeatures
- main.py
- loader.py
- puntos.py
- parse_usage
- attack_modifiers
- rules/classes/__init__.py
- _mon
- test_mastery.py
- _parchea_campo
- condition_parser.py
- run_combat
- test_parry.py
- TelekineticMasterAction
- attack_damage.py
- test_phantom_tokens.py
- MastermindFeatures
- test_magic_resistance.py
- hooks
- dorado_datos.py
- helpers/__init__.py
- test_beast.py
- GiantFeatures
- random
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- load_class_spell_list
- MasterOfTacticsAction
- Condition
- test_area.py
- test_lair.py
- test_multiattack.py
- apply_eldritch_knight
- inflict_damage
- apply_fighter
- GiantsMightAction
- test_extra_damage.py
- load_monster
- apply_mastermind
- test_assassin_primera_ronda.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- pick
- PsiBulwarkAction
- .alive
- test_backgrounds.py
- _marcado
- _ctx
- test_pack_tactics.py
- _ataque_carga
- test_cavalier.py
- StormHeraldFeatures
- test_world_tree.py
- apply_cavalier
- capas.py
- CombatState
- warnings
- PlayerCharacter
- .can_act
- test_assassin_death_strike.py
- BattleMasterFeatures
- BarbarianFeatures
- legendary_parser.py
- test_psi_warrior.py
- test_relentless.py
- saving_throw
- _con_estilo
- roll_modifiers.py
- PsiWarriorFeatures
- Attack
- test_zealot.py
- psionic_dice_count
- test_superior_invisibility.py
- DnD Sim
- test_enlarge.py
- _revienta
- WildHeartFeatures
- _parchea_ataque
- test_martial_advantage.py
- test_battle_master.py
- _resolver_dano_y_efectos
- AncestralGuardianFeatures
- WarriorHealAction
- Monster
- ActionUsage
- multiattack_parser.py
- test_invisibility.py
- runic_shield_uses
- rage_damage
- ctx_runas
- test_assassin_iniciativa.py
- SaveResult
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- AGENTS.md — DnDBalancer / dnd_sim
- utility.py
- Spellcasting
- test_devious_strikes.py
- ConditionTracker
- test_arquitectura.py
- test_fighter.py
- attack_roll
- apply_class
- aplicar_lanzamiento
- extra_attacks_for
- verificar.py
- RollMode
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- estado.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- .on_turn_start
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- __dir__
- test_divine_fury_no_se_paga_en_fallo_de_ataque
- _RngBajo
- fighting_spirit_uses
- psionic_die_sides
- argparse
- CallTheHuntBonus
- test_ganchos_de_turno_ajeno_no_se_llaman_para_combatientes_muertos
- _default_targeting
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 270 edges
4. `Monster` - 266 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 219 edges
8. `AttackRange` - 204 edges
9. `pick()` - 172 edges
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
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (185 total, 49 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (6): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 1 - "_condicion_con_salvacion"
Cohesion: 0.33
Nodes (3): _condicion_con_salvacion(), _condiciones_de_frase(), _frases()

### Community 2 - "AttackRange"
Cohesion: 0.12
Nodes (34): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "normalize_ability"
Cohesion: 0.13
Nodes (8): normalize_ability(), has_escape_text(), parse_escape(), _skills_for(), _parse_proficiencies(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (26): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+18 more)

### Community 5 - "apply_battle_master"
Cohesion: 0.07
Nodes (28): maneuvers_known_count(), superiority_dice_count(), apply_battle_master(), _bm(), _completa(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master() (+20 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.15
Nodes (27): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia() (+19 more)

### Community 7 - "Any"
Cohesion: 0.04
Nodes (13): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything) (+5 more)

### Community 8 - "test_proficiency.py"
Cohesion: 0.07
Nodes (24): ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo() (+16 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (42): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+34 more)

### Community 10 - "_de"
Cohesion: 0.03
Nodes (30): ExtendRageAction, RageAction, _rasgo(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast (+22 more)

### Community 11 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (30): Paquetes con fachada, ability_mod(), _extract(), first_target_policy(), random_policy(), Attach, FighterFeatures, CavalierFeatures (+22 more)

### Community 12 - "test_utility.py"
Cohesion: 0.16
Nodes (20): ConditionInstance, ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores(), test_atacante_agarrado_tiene_desventaja_salvo_contra_su_agarrador() (+12 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (57): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+49 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (23): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+15 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.17
Nodes (11): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+3 more)

### Community 17 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "ZealotFeatures"
Cohesion: 0.09
Nodes (10): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, test_apply_anade_trait_y_dos_acciones_bonus(), test_apply_class_por_clave_aplica_zealot(), test_apply_requiere_clase_barbara() (+2 more)

### Community 21 - "test_phantom_wails.py"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "Combatant"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 23 - "_pj"
Cohesion: 0.04
Nodes (90): apply_barbarian(), apply_berserker(), apply_giant(), SaveModifiers, test_apply_anade_trait_con_nivel(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+82 more)

### Community 24 - "TurnResources"
Cohesion: 0.12
Nodes (22): TurnResources, _accion_feinting(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion() (+14 more)

### Community 25 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (17): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 29 - "CombatAction"
Cohesion: 0.03
Nodes (48): _check_fields(), _construir(), _error(), _avisar(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+40 more)

### Community 30 - "fighter.py"
Cohesion: 0.07
Nodes (25): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+17 more)

### Community 31 - "pj_picaro"
Cohesion: 0.10
Nodes (58): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+50 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "loader.py"
Cohesion: 0.14
Nodes (11): parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_regular_attack(), _save_riders(), damage_dice_of() (+3 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "parse_usage"
Cohesion: 0.14
Nodes (12): _resistencia_legendaria(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso(), _entradas() (+4 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.32
Nodes (14): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+6 more)

### Community 38 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (22): SubclassDef, RogueFeatures, apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction, PhantomFeatures (+14 more)

### Community 39 - "_mon"
Cohesion: 0.05
Nodes (78): apply_wild_heart(), _fijar_fallo_reaccion(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+70 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_parchea_campo"
Cohesion: 0.19
Nodes (14): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_se_activa_si_el_pick_dice_no() (+6 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "run_combat"
Cohesion: 0.15
Nodes (14): CombatResult, _resultado(), run_combat(), _run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+6 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "attack_damage.py"
Cohesion: 0.17
Nodes (8): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma()

### Community 47 - "test_phantom_tokens.py"
Cohesion: 0.05
Nodes (41): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), tokens_of_the_departed_max() (+33 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (28): save_modifiers(), ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+20 more)

### Community 50 - "hooks"
Cohesion: 0.15
Nodes (10): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_sin_subclase_no_hay_hooks_de_furia(), test_el_motor_reconoce_el_hook_grant_attack_modifiers() (+2 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.17
Nodes (17): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+9 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (87): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+79 more)

### Community 57 - "random"
Cohesion: 0.05
Nodes (52): skill_bonus(), skill_check(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+44 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (48): apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+40 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MasterOfTacticsAction"
Cohesion: 0.11
Nodes (12): MasterOfTacticsAction, aliados_capaces(), _condicion_posicional(), Master of Tactics (3), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador (+4 more)

### Community 65 - "Condition"
Cohesion: 0.11
Nodes (25): Condition, _fuego(), _pick(), _parchea_fuego(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+17 more)

### Community 66 - "test_area.py"
Cohesion: 0.24
Nodes (21): AreaTargeting, select_area_targets(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), fake_saving_throw() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+25 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 70 - "inflict_damage"
Cohesion: 0.03
Nodes (27): DamageType, parse_damage_type(), valid_targets(), _dano_extra_de_arma(), WeaponAttackAction, ExtraDamage, CombatantType, _habilitar_armas_naturales() (+19 more)

### Community 71 - "apply_fighter"
Cohesion: 0.07
Nodes (34): apply_fighter(), apply_arcane_archer(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_opciones_explicitas_valido() (+26 more)

### Community 72 - "GiantsMightAction"
Cohesion: 0.16
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "load_monster"
Cohesion: 0.08
Nodes (33): load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa(), test_una_condicion_desconocida_de_la_api_avisa(), _cache_data() (+25 more)

### Community 75 - "apply_mastermind"
Cohesion: 0.20
Nodes (15): apply_mastermind(), Master of Intrigue (3), _nombres_acciones(), test_insightful_manipulator_es_dato_sin_efecto(), test_master_of_intrigue_es_dato_sin_efecto(), test_mastermind_activa_los_rasgos_por_nivel(), test_mastermind_anade_las_herramientas_de_master_of_intrigue(), test_mastermind_exige_la_clase_picaro() (+7 more)

### Community 76 - "test_assassin_primera_ronda.py"
Cohesion: 0.13
Nodes (20): assassinate_extra_damage(), _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno(), _golpe_forzado(), _politica_simple(), _preparar() (+12 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+9 more)

### Community 79 - "pick"
Cohesion: 0.03
Nodes (40): __getattr__(), roll_d20(), roll_dice(), log_line(), proficiency_bonus(), pick(), sample(), _clean() (+32 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.19
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - ".alive"
Cohesion: 0.05
Nodes (10): _objetivo_enganche(), _ya_cegado_por(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, _armas_melee_de(), _empuna_arma_melee() (+2 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 84 - "_ctx"
Cohesion: 0.04
Nodes (143): Abilities, ability_check(), apply_condition(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), end_turn() (+135 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 87 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 88 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 89 - "test_world_tree.py"
Cohesion: 0.08
Nodes (29): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo() (+21 more)

### Community 90 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 93 - "warnings"
Cohesion: 0.20
Nodes (4): _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _warn()

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (31): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+23 more)

### Community 95 - ".can_act"
Cohesion: 0.10
Nodes (7): apply_wild_magic(), _cd(), _en_30_pies(), _enemigos(), WildMagicFeatures, WildSurgeAction, test_apply_anade_trait_y_accion()

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.10
Nodes (38): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+30 more)

### Community 97 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "legendary_parser.py"
Cohesion: 0.08
Nodes (16): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+8 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.13
Nodes (16): _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+8 more)

### Community 101 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 102 - "saving_throw"
Cohesion: 0.06
Nodes (25): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+17 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (15): _resolve_mods(), check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _modificar_tirada(), _mods_atacante() (+7 more)

### Community 105 - "PsiWarriorFeatures"
Cohesion: 0.18
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (39): D20Result, Attack, test_alma_bestial_flag_magical_existe(), fijar(), espia(), test_los_nuevos_campos_de_attack_no_cambian_las_fichas_existentes(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo() (+31 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.17
Nodes (22): _decision(), _forma(), _presencia(), test_forma_divina_concede_las_tres_resistencias(), test_forma_no_quita_resistencias_de_otro_origen(), test_forma_revocada_al_terminar_la_furia(), test_forma_una_vez_por_combate(), test_presencia_con_cobertura_uno_no_consume_rng() (+14 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.16
Nodes (22): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+14 more)

### Community 109 - "test_superior_invisibility.py"
Cohesion: 0.18
Nodes (15): parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado() (+7 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_enlarge.py"
Cohesion: 0.16
Nodes (22): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice() (+14 more)

### Community 112 - "_revienta"
Cohesion: 0.08
Nodes (18): _accion_storm(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_cero_rng_en_invocacion_y_consultas(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_fire_rune_no_consulta_rng() (+10 more)

### Community 114 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.07
Nodes (72): roll_initiative(), consumir_marcas(), _atacado(), _atacado_dos_enemigos(), _conoce_sweeping(), _d20_fijo(), _decide(), _ejecuta() (+64 more)

### Community 117 - "_resolver_dano_y_efectos"
Cohesion: 0.16
Nodes (8): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _mode_tag(), _reducir_dano_recibido(), test_sin_subclase_el_motor_no_consulta_la_reduccion_de_dano()

### Community 119 - "WarriorHealAction"
Cohesion: 0.23
Nodes (14): WarriorHealAction, _accion(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores(), test_warrior_curacion_gasta_un_dado_y_suma_pv(), test_warrior_curacion_no_supera_el_maximo(), test_warrior_de_los_dioses_reserva_por_nivel(), test_warrior_ejecucion_determinista_con_misma_semilla() (+6 more)

### Community 120 - "Monster"
Cohesion: 0.07
Nodes (68): Monster, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+60 more)

### Community 121 - "ActionUsage"
Cohesion: 0.09
Nodes (17): _uso_de_entrada(), ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+9 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.12
Nodes (8): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "test_invisibility.py"
Cohesion: 0.11
Nodes (39): pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+31 more)

### Community 125 - "rage_damage"
Cohesion: 0.21
Nodes (12): rage_damage(), test_rage_damage_tabla_phb(), _fallos(), _guarda_con(), stub(), test_fanatical_decision_negativa_no_repiten(), test_fanatical_el_resultado_nuevo_sustituye_al_original(), test_fanatical_no_se_ofrece_en_auto_fallo() (+4 more)

### Community 126 - "ctx_runas"
Cohesion: 0.08
Nodes (30): RuneInvokeAction, modificar_prueba(), _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+22 more)

### Community 127 - "test_assassin_iniciativa.py"
Cohesion: 0.25
Nodes (6): d20(), Champion (PHB 2024), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 128 - "SaveResult"
Cohesion: 0.20
Nodes (12): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, falla(), test_after_failed_save_sin_zealot_devuelve_el_mismo_resultado(), test_revivificacion_no_roba_el_gasto_de_furia_inaguantable() (+4 more)

### Community 129 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "utility.py"
Cohesion: 0.08
Nodes (15): _invoke_policy(), _pasada(), _en_accion_de_ataque(), _living_enemies(), MultiattackAction, _sustituir_ataque_por_hechizo(), _agarrando(), ataque_utilitario() (+7 more)

### Community 132 - "Spellcasting"
Cohesion: 0.15
Nodes (14): build_spell_actions(), _parse_condicion_spell(), parse_spellcasting(), Spellcasting, _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos() (+6 more)

### Community 133 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 135 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 136 - "test_fighter.py"
Cohesion: 0.09
Nodes (58): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno() (+50 more)

### Community 138 - "attack_roll"
Cohesion: 0.09
Nodes (38): rune_uses(), runes_known_count(), attack_roll(), apply_rune_knight(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _parchea_nube() (+30 more)

### Community 139 - "apply_class"
Cohesion: 0.07
Nodes (33): normalize_tool(), apply_ancestral_guardian(), apply_class(), normalize_class_name(), _params_de(), register_class(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), _assassin() (+25 more)

### Community 140 - "aplicar_lanzamiento"
Cohesion: 0.11
Nodes (10): SpellcastingDef, ClassDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+2 more)

### Community 141 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "RollMode"
Cohesion: 0.10
Nodes (29): RollMode, _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba (+21 more)

### Community 145 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 151 - "test_divine_fury_no_se_paga_en_fallo_de_ataque"
Cohesion: 0.25
Nodes (5): espia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_no_se_paga_en_fallo_de_ataque(), test_forma_se_vuelve_a_ofrecer_si_dice_que_no()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `SaveResult`, `AttackRange`, `utility.py`, `test_wild_magic.py`, `apply_battle_master`, `test_ancestral_guardian.py`, `Spellcasting`, `test_fighter.py`, `test_proficiency.py`, `attack_roll`, `apply_class`, `dnd_sim/__init__.py`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_spells.py`, `RollMode`, `test_samurai.py`, `test_races.py`, `ZealotFeatures`, `test_divine_fury_no_se_paga_en_fallo_de_ataque`, `TurnResources`, `test_attach.py`, `RngExplota`, `test_death.py`, `CombatAction`, `pj_picaro`, `rules/classes/__init__.py`, `_mon`, `_parchea_campo`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `hooks`, `test_ganchos_de_turno_ajeno_no_se_llaman_para_combatientes_muertos`, `test_beast.py`, `random`, `test_champion.py`, `Condition`, `test_area.py`, `test_lair.py`, `test_multiattack.py`, `apply_eldritch_knight`, `apply_fighter`, `GiantsMightAction`, `test_extra_damage.py`, `load_monster`, `PsiBulwarkAction`, `test_backgrounds.py`, `_ctx`, `test_pack_tactics.py`, `test_cavalier.py`, `test_world_tree.py`, `apply_cavalier`, `.can_act`, `test_psi_warrior.py`, `test_relentless.py`, `_con_estilo`, `roll_modifiers.py`, `Attack`, `test_zealot.py`, `psionic_dice_count`, `test_superior_invisibility.py`, `test_enlarge.py`, `_revienta`, `test_martial_advantage.py`, `test_battle_master.py`, `_resolver_dano_y_efectos`, `WarriorHealAction`, `Monster`, `test_invisibility.py`, `rage_damage`, `ctx_runas`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `_condicion_con_salvacion`, `AttackRange`, `utility.py`, `Spellcasting`, `apply_battle_master`, `ConditionTracker`, `test_devious_strikes.py`, `test_proficiency.py`, `test_spells.py`, `_de`, `dnd_sim/__init__.py`, `attack_roll`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `SpellSlots`, `test_samurai.py`, `RollMode`, `test_phantom_wails.py`, `Combatant`, `_pj`, `test_attach.py`, `CombatAction`, `pj_picaro`, `loader.py`, `attack_modifiers`, `rules/classes/__init__.py`, `_mon`, `test_mastery.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `attack_damage.py`, `test_magic_resistance.py`, `test_beast.py`, `random`, `test_champion.py`, `test_loader_actions.py`, `test_lair.py`, `inflict_damage`, `test_assassin_primera_ronda.py`, `pick`, `PsiBulwarkAction`, `.alive`, `_marcado`, `_ctx`, `test_pack_tactics.py`, `_ataque_carga`, `test_cavalier.py`, `StormHeraldFeatures`, `test_world_tree.py`, `warnings`, `PlayerCharacter`, `test_assassin_death_strike.py`, `BattleMasterFeatures`, `BarbarianFeatures`, `test_psi_warrior.py`, `roll_modifiers.py`, `PsiWarriorFeatures`, `psionic_dice_count`, `test_superior_invisibility.py`, `test_enlarge.py`, `_revienta`, `WildHeartFeatures`, `test_battle_master.py`, `Monster`, `test_invisibility.py`, `ctx_runas`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.12439024390243902 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `ARCHITECTURE.md`, `AGENTS.md — DnDBalancer / dnd_sim`, `utility.py`, `test_wild_magic.py`, `apply_battle_master`, `Any`, `_de`, `dnd_sim/__init__.py`, `aplicar_lanzamiento`, `test_legendary.py`, `TODO — DnDBalancer / dnd_sim`, `test_samurai.py`, `ZealotFeatures`, `Combatant`, `CombatAction`, `BeastFeatures`, `rules/classes/__init__.py`, `test_mastery.py`, `GiantFeatures`, `test_champion.py`, `MasterOfTacticsAction`, `test_area.py`, `test_lair.py`, `inflict_damage`, `apply_fighter`, `apply_mastermind`, `combat/attack.py`, `PsiBulwarkAction`, `.alive`, `_ctx`, `StormHeraldFeatures`, `test_world_tree.py`, `apply_cavalier`, `.can_act`, `BattleMasterFeatures`, `saving_throw`, `roll_modifiers.py`, `PsiWarriorFeatures`, `WildHeartFeatures`, `test_assassin_iniciativa.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
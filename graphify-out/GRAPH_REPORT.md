# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 280 files · ~264,385 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4929 nodes · 18232 edges · 162 communities (121 shown, 41 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1699 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f724307e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- test_relentless.py
- AttackRange
- save_modifiers
- test_wild_magic.py
- pj_1
- test_legendary.py
- pathlib
- test_battle_master.py
- test_spells.py
- legendary_phase
- _invocada
- test_utility.py
- Monster
- ZealotFeatures
- test_eldritch_knight.py
- _parchea_campo
- dnd_sim/__init__.py
- test_samurai.py
- test_races.py
- roll_d20
- combat/attack.py
- ActionUsage
- apply_barbarian
- _de
- pick
- test_attach.py
- BattleMasterFeatures
- test_ancestral_guardian.py
- valid_targets
- fighter.py
- test_martial_advantage.py
- legendary_parser.py
- _build_party
- LegendaryState
- puntos.py
- pj_3
- simulate
- _trait
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- parse_escape
- saving_throw
- WildMagicFeatures
- TelekineticMasterAction
- Condition
- apply_class
- _revienta
- encounter.py
- test_checks_escapes.py
- normalize_ability
- test_loader_actions.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- medir.py
- combat/__init__.py
- _con_estilo
- Regeneration
- test_lair.py
- test_rune_knight.py
- Any
- test_backgrounds.py
- attack_roll
- apply_fighter
- Any
- _trait
- psionic_dice_count
- abilities_2
- _ctx_recursos
- PJSpellAction
- begin_turn
- _mode_tag
- test_enlarge.py
- test_death.py
- PsiBulwarkAction
- spells/__init__.py
- DamageRecorder
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_area.py
- test_superior_invisibility.py
- legendary.py
- test_hechizos_pj.py
- json
- _escudo_partida
- test_pack_tactics.py
- loader.py
- apply_condition
- __dir__
- test_magical.py
- test_storm_herald.py
- test_parry.py
- rage_damage
- test_undead_fortitude.py
- HealEffect
- load_monster
- test_sustituir_ataque.py
- apply_rune_knight
- _RngMax
- condition_parser.py
- load_class_spell_list
- Attack
- test_zealot.py
- mapa.py
- _estado
- test_traits.py
- test_arquitectura.py
- estado.py
- test_azer.py
- dorado.py
- test_multiattack.py
- TurnResources
- multiattack_parser.py
- Combatant
- ARCHITECTURE.md
- roll_modifiers.py
- test_cavalier.py
- capas.py
- test_psi_warrior.py
- spell_parser.py
- AGENTS.md — DnDBalancer / dnd_sim
- ConditionTracker
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- SpellStateAction
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- AreaSaveAction
- inflict_damage
- _RngNo
- run_combat
- README.md
- _nube_partida

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 221 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 168 edges
9. `Abilities` - 157 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `SIGUIENTE` --references--> `parse_spell()`  [INFERRED]
  TODO.md → dnd_sim/data/spell_parser.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (162 total, 41 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.11
Nodes (28): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+20 more)

### Community 1 - "test_relentless.py"
Cohesion: 0.14
Nodes (18): parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+10 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (49): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista(), _presencia_ctx() (+41 more)

### Community 3 - "save_modifiers"
Cohesion: 0.24
Nodes (9): save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (33): SaveResult, _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), stub(), test_al_entrar_en_furia_tira_en_la_tabla() (+25 more)

### Community 5 - "pj_1"
Cohesion: 0.09
Nodes (70): _furia(), _giant(), _siempre_falla(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+62 more)

### Community 6 - "test_legendary.py"
Cohesion: 0.10
Nodes (26): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_el_ala_que_mezcla_movimiento_avisa() (+18 more)

### Community 7 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 8 - "test_battle_master.py"
Cohesion: 0.04
Nodes (119): roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+111 more)

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (45): parse_spell(), SpellFixedDamageAction, spell_action(), test_el_hechizo_enlarge_es_un_estado_self(), _npc(), _pj(), _spell_data(), _spellcasting() (+37 more)

### Community 10 - "legendary_phase"
Cohesion: 0.12
Nodes (29): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_convierte_fallos_automaticos() (+21 more)

### Community 11 - "_invocada"
Cohesion: 0.15
Nodes (11): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+3 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (28): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx(), _mon() (+20 more)

### Community 13 - "Monster"
Cohesion: 0.06
Nodes (83): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, _arco(), _arquero(), _ctx_curving(), _curving() (+75 more)

### Community 14 - "ZealotFeatures"
Cohesion: 0.09
Nodes (7): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, test_apply_class_por_clave_aplica_zealot(), test_clave_de_registro_zealot_en_barbarian(), _trait()

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (57): eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), Eldritch Knight (PHB 2024), _ek(), _lista() (+49 more)

### Community 16 - "_parchea_campo"
Cohesion: 0.15
Nodes (14): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_se_activa_si_el_pick_dice_no() (+6 more)

### Community 17 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (50): Attach, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, CallTheHuntBonus, FormOfTheBeast, NaturalWeapon (+42 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "roll_d20"
Cohesion: 0.18
Nodes (3): d20(), roll_d20(), Champion (PHB 2024)

### Community 21 - "combat/attack.py"
Cohesion: 0.05
Nodes (32): Paquetes con fachada, _agrandado(), _apply_condition_riders(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+24 more)

### Community 22 - "ActionUsage"
Cohesion: 0.13
Nodes (11): RageAction, ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.12
Nodes (37): apply_barbarian(), _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+29 more)

### Community 24 - "_de"
Cohesion: 0.04
Nodes (12): ExtendRageAction, _rasgo(), _objetivos_impel(), _furia_de(), _contexto(), _de(), ActionSurgeAction, SecondWindAction (+4 more)

### Community 25 - "pick"
Cohesion: 0.03
Nodes (20): pick(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), _aliados_heridos() (+12 more)

### Community 26 - "test_attach.py"
Cohesion: 0.13
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos(), _enganche() (+20 more)

### Community 27 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 28 - "test_ancestral_guardian.py"
Cohesion: 0.09
Nodes (29): AncestralGuardianFeatures, apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado() (+21 more)

### Community 29 - "valid_targets"
Cohesion: 0.09
Nodes (6): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "legendary_parser.py"
Cohesion: 0.06
Nodes (21): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+13 more)

### Community 33 - "_build_party"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "LegendaryState"
Cohesion: 0.12
Nodes (14): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _enemigo(), _Stub, test_dos_acciones_uniformes(), test_no_actua_si_el_combate_cae_en_medio() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "pj_3"
Cohesion: 0.07
Nodes (29): apply_samurai(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_sin_subclase_no_hay_acciones_de_telekinetic_master(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _ctx(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+21 more)

### Community 37 - "simulate"
Cohesion: 0.16
Nodes (10): _percentil(), print_report(), simulate(), build_parser(), main(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), _duelo() (+2 more)

### Community 38 - "_trait"
Cohesion: 0.14
Nodes (11): SaveModifiers, test_brutal_strike_renuncia_a_la_ventaja_y_paga_1d10(), test_brutal_strike_sin_fue_no_aplica(), test_danger_sense_da_ventaja_en_salvaciones_de_des(), test_danger_sense_no_funciona_incapacitado(), test_furia_bonus_de_dano_solo_con_fue(), test_furia_persistente_termina_con_unconscious(), test_furia_ventaja_en_pruebas_y_salvaciones_de_fue() (+3 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (24): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.09
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), _arma() (+21 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.09
Nodes (3): BarbarianFeatures, _armas_melee_de(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "parse_escape"
Cohesion: 0.18
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 43 - "saving_throw"
Cohesion: 0.04
Nodes (32): ability_mod(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), ActionType (+24 more)

### Community 44 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.14
Nodes (13): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+5 more)

### Community 46 - "Condition"
Cohesion: 0.18
Nodes (27): Condition, attack_modifiers(), ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar() (+19 more)

### Community 47 - "apply_class"
Cohesion: 0.08
Nodes (27): apply_class(), _params_de(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_registra_world_tree(), test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_apply_class_equivalente_a_apply_battle_master() (+19 more)

### Community 48 - "_revienta"
Cohesion: 0.18
Nodes (9): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+1 more)

### Community 49 - "encounter.py"
Cohesion: 0.12
Nodes (15): combat_finished(), living_teams(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno() (+7 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (50): attempt_escapes(), _contar(), EscapeCheck, effective_ac(), resolve_attack_range(), test_el_bulwark_se_ignora_con_dueno_incapacitado_y_se_reanuda(), _ataque(), _check_fijo() (+42 more)

### Community 52 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (68): WeaponAttackAction, BeastFeatures, _habilitar_armas_naturales(), _abilities(), _barb(), _beast(), _ctx(), _en_furia() (+60 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.10
Nodes (15): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (57): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto() (+49 more)

### Community 60 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "combat/__init__.py"
Cohesion: 0.20
Nodes (12): _tag_modificadores(), _guerrero_y_ogro(), _target(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros(), test_invalid_damage_type_raises() (+4 more)

### Community 62 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 63 - "Regeneration"
Cohesion: 0.14
Nodes (4): _mark_dead_if_down(), _es_radiante(), _guardar_salvacion(), Regeneration

### Community 64 - "test_lair.py"
Cohesion: 0.11
Nodes (18): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_guarida_pasa_magical_a_las_salvaciones() (+10 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (35): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+27 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 68 - "attack_roll"
Cohesion: 0.20
Nodes (19): _actualizar_distancia(), attack_roll(), _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj() (+11 more)

### Community 69 - "apply_fighter"
Cohesion: 0.10
Nodes (36): apply_fighter(), maestria_de(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+28 more)

### Community 70 - "Any"
Cohesion: 0.12
Nodes (3): _con_beneficio(), _en_5_pies(), _hostil()

### Community 71 - "_trait"
Cohesion: 0.12
Nodes (38): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+30 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.14
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+12 more)

### Community 73 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 74 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 75 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 76 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 77 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 78 - "test_enlarge.py"
Cohesion: 0.14
Nodes (23): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+15 more)

### Community 79 - "test_death.py"
Cohesion: 0.15
Nodes (16): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+8 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (13): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+5 more)

### Community 81 - "spells/__init__.py"
Cohesion: 0.06
Nodes (20): spell_slots_for(), SpellcastingDef, SpellAttackAction, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, dado_por_nivel(), duracion_en_rondas() (+12 more)

### Community 84 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+14 more)

### Community 85 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 86 - "legendary.py"
Cohesion: 0.14
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+1 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (49): SpellSlots, construir_acciones(), preparar_hechizos(), _muestrear(), _caster(), _def_a5(), _def_mago_falso(), _enemigo() (+41 more)

### Community 88 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 89 - "_escudo_partida"
Cohesion: 0.14
Nodes (14): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+6 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "loader.py"
Cohesion: 0.09
Nodes (13): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _norm_name(), _parse_attack_actions(), build_condition_action(), build_save_action() (+5 more)

### Community 92 - "apply_condition"
Cohesion: 0.07
Nodes (61): Abilities, apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), ctx_5(), _ataque() (+53 more)

### Community 94 - "test_magical.py"
Cohesion: 0.11
Nodes (21): apply_beast(), _cache_data(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+13 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.09
Nodes (34): _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _furia(), _herald(), test_apply_anade_trait_y_accion() (+26 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 97 - "rage_damage"
Cohesion: 0.21
Nodes (7): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb()

### Community 98 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 100 - "load_monster"
Cohesion: 0.08
Nodes (22): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+14 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.19
Nodes (8): _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "apply_rune_knight"
Cohesion: 0.10
Nodes (18): giants_might_uses(), GiantsMightAction, apply_rune_knight(), _giant_pj(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+10 more)

### Community 104 - "condition_parser.py"
Cohesion: 0.16
Nodes (6): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with()

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.05
Nodes (53): Carpetas, D20Result, RollMode, Attack, PlayerCharacter, test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido() (+45 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (70): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _aliado(), _ctx(), _decision(), espia() (+62 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "_estado"
Cohesion: 0.50
Nodes (3): _estado(), test_el_estado_legendario_rellena_gasta_y_reinicia(), test_use_probability_medio_se_usa_about_50_por_ciento()

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (28): _avisar_ganchos_de_turno(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 114 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "TurnResources"
Cohesion: 0.07
Nodes (16): CombatContext, _log(), TurnResources, HealAction, SpellAction, apply_concentration(), _contexto_de_reaccion(), trigger_reaction() (+8 more)

### Community 121 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 122 - "Combatant"
Cohesion: 0.20
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 124 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (7): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Arcane Archer (XGE)

### Community 125 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (41): _clean(), normalize_skill(), skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check() (+33 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (80): _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier(), _defiende(), _especial() (+72 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "test_psi_warrior.py"
Cohesion: 0.18
Nodes (10): apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa() (+2 more)

### Community 129 - "spell_parser.py"
Cohesion: 0.06
Nodes (24): _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+16 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 137 - "SpellStateAction"
Cohesion: 0.08
Nodes (7): actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), _romper_invisibilidad_al_lanzar(), SpellStateAction, StateEffect, _tiene_estado()

### Community 139 - "AreaSaveAction"
Cohesion: 0.09
Nodes (11): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, ConditionAction, ConditionEffect (+3 more)

### Community 141 - "inflict_damage"
Cohesion: 0.07
Nodes (15): CombatState, _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _notify_damage_dealt() (+7 more)

### Community 150 - "run_combat"
Cohesion: 0.23
Nodes (12): run_combat(), _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+4 more)

### Community 248 - "_nube_partida"
Cohesion: 0.11
Nodes (13): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+5 more)

## Knowledge Gaps
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `spell_parser.py`, `AttackRange`, `save_modifiers`, `test_psi_warrior.py`, `ConditionTracker`, `pj_1`, `test_legendary.py`, `test_battle_master.py`, `test_spells.py`, `SpellStateAction`, `test_utility.py`, `inflict_damage`, `Monster`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `test_samurai.py`, `combat/attack.py`, `_de`, `pick`, `test_attach.py`, `BattleMasterFeatures`, `valid_targets`, `legendary_parser.py`, `LegendaryState`, `pj_3`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `saving_throw`, `TelekineticMasterAction`, `_revienta`, `test_checks_escapes.py`, `normalize_ability`, `test_loader_actions.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `combat/__init__.py`, `test_lair.py`, `test_rune_knight.py`, `psionic_dice_count`, `test_enlarge.py`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `loader.py`, `apply_condition`, `test_storm_herald.py`, `test_parry.py`, `condition_parser.py`, `Attack`, `test_traits.py`, `TurnResources`, `Combatant`, `roll_modifiers.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10569105691056911 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `test_relentless.py`, `SpellStateAction`, `ZealotFeatures`, `combat/attack.py`, `pick`, `BattleMasterFeatures`, `test_ancestral_guardian.py`, `valid_targets`, `.on_rage_start`, `legendary_parser.py`, `BarbarianFeatures`, `saving_throw`, `WildMagicFeatures`, `test_beast.py`, `test_condition_immunities.py`, `Regeneration`, `.on_rage_end`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.survives_at_zero_hp`, `Any`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.on_reduced_to_zero_hp`, `test_traits.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_relentless.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `test_psi_warrior.py`, `AttackRange`, `test_relentless.py`, `test_wild_magic.py`, `pj_1`, `test_legendary.py`, `test_battle_master.py`, `test_spells.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `AreaSaveAction`, `legendary_phase`, `Monster`, `test_utility.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `test_samurai.py`, `combat/attack.py`, `apply_barbarian`, `test_attach.py`, `test_ancestral_guardian.py`, `legendary_parser.py`, `_build_party`, `pj_3`, `simulate`, `_trait`, `test_magic_resistance.py`, `test_mastery.py`, `saving_throw`, `Condition`, `apply_class`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `combat/__init__.py`, `_con_estilo`, `test_rune_knight.py`, `attack_roll`, `apply_fighter`, `psionic_dice_count`, `abilities_2`, `begin_turn`, `test_enlarge.py`, `test_death.py`, `spells/__init__.py`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `_escudo_partida`, `test_pack_tactics.py`, `loader.py`, `apply_condition`, `test_magical.py`, `test_storm_herald.py`, `test_parry.py`, `test_undead_fortitude.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_traits.py`, `test_azer.py`, `_nube_partida`, `multiattack_parser.py`, `Combatant`, `test_cavalier.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
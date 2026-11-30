# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 314 files · ~275,572 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5105 nodes · 18664 edges · 148 communities (126 shown, 22 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2253 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `893a9b5b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- InquisitiveFeatures
- spell_parser.py
- AttackRange
- _mon
- test_wild_magic.py
- Condition
- test_ancestral_guardian.py
- RogueFeatures
- hooks
- test_spells.py
- pick
- _escudo_partida
- test_utility.py
- test_legendary.py
- spells/__init__.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- psionic_dice_count
- test_inquisitive_fighting.py
- apply_champion
- apply_barbarian
- test_conditions.py
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- GiantsMightAction
- BeastFeatures
- main.py
- barbarian/__init__.py
- puntos.py
- test_proficiency.py
- roll_d20
- .alive
- RuneInvokeAction
- test_mastery.py
- _parchea_campo
- condition_parser.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- test_assassin_primera_ronda.py
- _ataque_carga
- test_magic_resistance.py
- apply_condition
- dorado_datos.py
- test_cavalier.py
- test_beast.py
- WorldTreeFeatures
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- test_sustituir_ataque.py
- WildMagicFeatures
- test_rune_knight.py
- SaveDamage
- test_lair.py
- AncestralGuardianFeatures
- saving_throw
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- test_martial_advantage.py
- test_assassin_envenom.py
- apply_class
- Abilities
- GiantFeatures
- model/actions.py
- test_psi_warrior.py
- _parchea_ataque
- api_client.py
- _marcado
- parse_escape
- roll_modifiers.py
- loader.py
- test_hechizos_pj.py
- Spellcasting
- ZealotFeatures
- EldritchKnightFeatures
- capas.py
- json
- inflict_damage
- .is_hostile_to
- ActionType
- test_devious_strikes.py
- roll_initiative
- CunningHideAction
- multiattack_parser.py
- _guardado
- random
- PlayerCharacter
- _con_estilo
- apply_cavalier
- wild_magic.py
- Attack
- test_zealot.py
- BattleragerFeatures
- _tormenta
- DnD Sim
- begin_turn
- combat/attack.py
- test_enlarge.py
- test_world_tree.py
- Any
- test_battle_master.py
- estado.py
- runic_shield_uses
- pytest
- Monster
- run_combat
- StateEffect
- _ctx
- test_undead_fortitude.py
- RollMode
- apply_rune_knight
- AreaSaveAction
- helpers/__init__.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_assassin_death_strike.py
- _habilitar_armas_naturales
- LegendaryAction
- dnd_sim/__init__.py
- _trait
- test_arquitectura.py
- _de
- _RngBajo
- verificar.py
- CombatState
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- apply_assassin
- ctx_recursos
- argparse
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 268 edges
3. `Attack` - 260 edges
4. `Monster` - 252 edges
5. `apply_condition()` - 219 edges
6. `attack_roll()` - 215 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 158 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (148 total, 22 thin omitted)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (47): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "_mon"
Cohesion: 0.07
Nodes (47): apply_storm_herald(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia() (+39 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (30): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+22 more)

### Community 5 - "Condition"
Cohesion: 0.10
Nodes (37): apply_wild_heart(), Condition, _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.08
Nodes (5): sneak_attack_dice(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, test_sneak_attack_dados_por_nivel()

### Community 8 - "hooks"
Cohesion: 0.06
Nodes (27): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma() (+19 more)

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (54): build_spell_actions(), parse_spell(), spell_action(), pj_guerrero100(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico() (+46 more)

### Community 10 - "pick"
Cohesion: 0.06
Nodes (10): pick(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+2 more)

### Community 11 - "_escudo_partida"
Cohesion: 0.12
Nodes (17): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+9 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (26): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), test_giant_stature_amplia_el_limite_de_agarrar(), ctx_basico() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (57): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+49 more)

### Community 14 - "spells/__init__.py"
Cohesion: 0.08
Nodes (16): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, hechizo_soportado(), _legal() (+8 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (55): eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), Eldritch Knight (PHB 2024), _ek(), _lista(), _orco() (+47 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.20
Nodes (9): DUDAS DE REGLA, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE, TODO — DnDBalancer / dnd_sim (+1 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (21): Race, parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "psionic_dice_count"
Cohesion: 0.15
Nodes (22): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+14 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 22 - "apply_champion"
Cohesion: 0.14
Nodes (6): apply_champion(), ChampionFeatures, test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), _trait()

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (45): apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7(), test_apply_habilidad_fuera_de_lista_lanza_error() (+37 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (36): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+28 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (31): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+23 more)

### Community 26 - "test_attach.py"
Cohesion: 0.16
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "CombatContext"
Cohesion: 0.07
Nodes (15): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellFixedDamageAction, SpellStateAction, _accion_condicion() (+7 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+22 more)

### Community 31 - "GiantsMightAction"
Cohesion: 0.15
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "barbarian/__init__.py"
Cohesion: 0.10
Nodes (14): SpikedArmorAction, FormOfTheBeast, apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_proficiency.py"
Cohesion: 0.11
Nodes (9): test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda(), test_to_hit_sin_competencia() (+1 more)

### Community 37 - "roll_d20"
Cohesion: 0.09
Nodes (5): d20(), roll_d20(), _en_5_pies(), _es_aliado(), Champion (PHB 2024)

### Community 38 - ".alive"
Cohesion: 0.13
Nodes (4): _armas_melee_de(), CavalierFeatures, _avisar_ataque_especial_marca(), Cavalier (XGE)

### Community 39 - "RuneInvokeAction"
Cohesion: 0.16
Nodes (14): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+6 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "_parchea_campo"
Cohesion: 0.19
Nodes (14): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_se_activa_si_el_pick_dice_no() (+6 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.08
Nodes (16): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+8 more)

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (17): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+9 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (16): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+8 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.09
Nodes (28): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), unerring_eye_uses() (+20 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.07
Nodes (35): _apply_condition_riders(), ConditionAction, end_turn(), RepeatSave, ctx_quieto(), test_la_condicion_de_un_rider_no_se_aplica_si_el_objetivo_es_inmune(), test_dos_instancias_de_la_misma_condicion_de_fuentes_distintas(), test_repeat_save_con_exito_elimina_la_condicion_al_final_del_turno() (+27 more)

### Community 50 - "apply_condition"
Cohesion: 0.07
Nodes (68): apply_condition(), EscapeCheck, ctx_5(), pj_guerrero500(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats() (+60 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (87): WeaponAttackAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+79 more)

### Community 54 - "WorldTreeFeatures"
Cohesion: 0.14
Nodes (7): rage_damage(), _cd_ataque(), WorldTreeFeatures, test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 57 - "apply_rogue"
Cohesion: 0.11
Nodes (48): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (41): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+33 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "test_sustituir_ataque.py"
Cohesion: 0.27
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.11
Nodes (27): _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+19 more)

### Community 66 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.06
Nodes (38): load_lair(), _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair() (+30 more)

### Community 69 - "saving_throw"
Cohesion: 0.04
Nodes (30): _log_target(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+22 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (33): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+25 more)

### Community 72 - "ctx_runas"
Cohesion: 0.12
Nodes (17): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+9 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "apply_class"
Cohesion: 0.06
Nodes (34): ExtendRageAction, apply_battlerager(), _nuevo_ataque(), apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class() (+26 more)

### Community 77 - "Abilities"
Cohesion: 0.08
Nodes (29): Abilities, parse_traits(), _as_condition(), _condicion_bloqueada(), remove_invisibility_on_action(), abilities(), test_la_politica_no_se_invoca_para_un_incapacitado(), test_sin_condiciones_el_dano_no_cambia() (+21 more)

### Community 79 - "model/actions.py"
Cohesion: 0.04
Nodes (30): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), AttackAction (+22 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (31): bulwark_targets(), psionic_die_sides(), apply_psi_warrior(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark() (+23 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 82 - "api_client.py"
Cohesion: 0.07
Nodes (23): Background, _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError (+15 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 85 - "roll_modifiers.py"
Cohesion: 0.03
Nodes (47): _clean(), normalize_skill(), skill_ability(), get_race(), get_trait(), load_race(), _skill_name(), _trait_skills() (+39 more)

### Community 86 - "loader.py"
Cohesion: 0.04
Nodes (43): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas() (+35 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (51): SpellSlots, construir_acciones(), preparar_hechizos(), _muestrear(), pj_lanzador(), _caster(), _def_a5(), _def_mago_falso() (+43 more)

### Community 88 - "Spellcasting"
Cohesion: 0.08
Nodes (11): _fetch_class_spells(), load_class_spell_list(), parse_spellcasting(), _accion_ataque(), Spellcasting, test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get() (+3 more)

### Community 89 - "ZealotFeatures"
Cohesion: 0.08
Nodes (9): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de(), test_apply_anade_trait_y_dos_acciones_bonus() (+1 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "json"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.04
Nodes (19): parse_damage_type(), NaturalWeapon, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), _dano_de_envenom(), _label(), remove_conditions_ended_by_damage() (+11 more)

### Community 94 - ".is_hostile_to"
Cohesion: 0.11
Nodes (7): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _objetivos_impel(), _aliados_heridos(), _en_10_pies(), Rune Knight (TCE)

### Community 95 - "ActionType"
Cohesion: 0.04
Nodes (21): _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), CombatantType, desenganchar() (+13 more)

### Community 96 - "test_devious_strikes.py"
Cohesion: 0.11
Nodes (27): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+19 more)

### Community 97 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 98 - "CunningHideAction"
Cohesion: 0.20
Nodes (4): CunningHideAction, SteadyAimAction, Cómo añadir una subclase, Rogue / Pícaro (PHB 2024)

### Community 99 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 100 - "_guardado"
Cohesion: 0.20
Nodes (7): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 102 - "PlayerCharacter"
Cohesion: 0.05
Nodes (37): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _acumular_resultados() (+29 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 105 - "wild_magic.py"
Cohesion: 0.11
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (36): D20Result, attack_roll(), Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo() (+28 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (60): WarriorHealAction, SaveResult, _accion(), _decision(), espia(), _fallos(), _forma(), _guarda_con() (+52 more)

### Community 109 - "_tormenta"
Cohesion: 0.22
Nodes (8): _accion_storm(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_storm_guards_sin_rng_no_consultan_pick(), test_storm_integra_con_attack_modifiers_del_motor(), test_storm_no_es_elegible_sin_usos_o_sin_runa_conocida(), test_storm_sin_invocar_o_sin_runa_no_consulta_pick(), _tormenta()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "begin_turn"
Cohesion: 0.23
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+7 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.09
Nodes (16): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte() (+8 more)

### Community 113 - "test_enlarge.py"
Cohesion: 0.19
Nodes (20): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+12 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.08
Nodes (25): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+17 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (105): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+97 more)

### Community 117 - "estado.py"
Cohesion: 0.43
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 119 - "pytest"
Cohesion: 0.18
Nodes (12): apply_inquisitive(), _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro(), test_inquisitive_exige_nivel_3(), test_inquisitive_no_cambia_las_acciones_del_assassin() (+4 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (87): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+79 more)

### Community 121 - "run_combat"
Cohesion: 0.11
Nodes (27): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+19 more)

### Community 123 - "_ctx"
Cohesion: 0.13
Nodes (39): _ctx(), pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+31 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "RollMode"
Cohesion: 0.08
Nodes (40): RollMode, attack_modifiers(), pj_guerrero_sin_arma(), test_sin_invisible_no_hay_desventaja(), _datos(), _lobo(), _mods_con_estado(), _mordisco() (+32 more)

### Community 126 - "apply_rune_knight"
Cohesion: 0.08
Nodes (24): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+16 more)

### Community 127 - "AreaSaveAction"
Cohesion: 0.17
Nodes (5): _check_fields(), _construir(), _error(), SaveAction, AreaSaveAction

### Community 128 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (23): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+15 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.17
Nodes (15): _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), _datos(), _jabali() (+7 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 133 - "_habilitar_armas_naturales"
Cohesion: 0.20
Nodes (7): _clamp(), extra_attacks_for(), rage_uses(), _habilitar_armas_naturales(), test_apply_sin_level_usa_nivel_1(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 135 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (26): ability_mod(), Attach, CallTheHuntBonus, BerserkerFeatures, ArcaneArcherFeatures, SamuraiFeatures, Trait, DamageTransfer (+18 more)

### Community 136 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2() (+32 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_de"
Cohesion: 0.12
Nodes (5): _rasgo(), _contexto(), _de(), _rasgo(), _rasgo()

### Community 142 - "verificar.py"
Cohesion: 0.32
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 152 - "apply_assassin"
Cohesion: 0.07
Nodes (20): normalize_tool(), apply_assassin(), AssassinFeatures, InsightfulFightingAction, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+12 more)

### Community 171 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `InquisitiveFeatures`, `spell_parser.py`, `AttackRange`, `_mon`, `test_assassin_death_strike.py`, `helpers/__init__.py`, `dnd_sim/__init__.py`, `hooks`, `RogueFeatures`, `pick`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `RuneKnightFeatures`, `test_samurai.py`, `psionic_dice_count`, `test_inquisitive_fighting.py`, `test_conditions.py`, `test_attach.py`, `CombatContext`, `barbarian/__init__.py`, `.alive`, `test_mastery.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `test_assassin_primera_ronda.py`, `_ataque_carga`, `test_magic_resistance.py`, `apply_condition`, `test_cavalier.py`, `test_beast.py`, `WorldTreeFeatures`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `test_lair.py`, `saving_throw`, `WildHeartFeatures`, `ctx_runas`, `test_assassin_envenom.py`, `Abilities`, `model/actions.py`, `test_psi_warrior.py`, `_marcado`, `roll_modifiers.py`, `loader.py`, `test_hechizos_pj.py`, `inflict_damage`, `.is_hostile_to`, `ActionType`, `test_devious_strikes.py`, `CunningHideAction`, `_guardado`, `PlayerCharacter`, `Attack`, `_tormenta`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `_ctx`, `RollMode`, `apply_rune_knight`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `InquisitiveFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.08994708994708994 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `helpers/__init__.py`, `AttackRange`, `_mon`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `Condition`, `test_ancestral_guardian.py`, `dnd_sim/__init__.py`, `hooks`, `_trait`, `test_spells.py`, `_escudo_partida`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_samurai.py`, `psionic_dice_count`, `apply_barbarian`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_death.py`, `CombatContext`, `main.py`, `barbarian/__init__.py`, `test_proficiency.py`, `test_mastery.py`, `test_parry.py`, `_ataque_carga`, `test_magic_resistance.py`, `apply_condition`, `test_cavalier.py`, `test_beast.py`, `WorldTreeFeatures`, `apply_rogue`, `test_champion.py`, `test_rune_knight.py`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `apply_class`, `Abilities`, `model/actions.py`, `test_psi_warrior.py`, `_parchea_ataque`, `_marcado`, `loader.py`, `test_hechizos_pj.py`, `Spellcasting`, `inflict_damage`, `ActionType`, `multiattack_parser.py`, `random`, `PlayerCharacter`, `begin_turn`, `combat/attack.py`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `_ctx`, `RollMode`, `apply_rune_knight`, `AreaSaveAction`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 180 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 180 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `helpers/__init__.py`, `test_relentless.py`, `_mon`, `test_assassin_death_strike.py`, `dnd_sim/__init__.py`, `_trait`, `hooks`, `test_spells.py`, `_escudo_partida`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_samurai.py`, `psionic_dice_count`, `test_inquisitive_fighting.py`, `test_conditions.py`, `load_monster`, `test_attach.py`, `RngExplota`, `test_death.py`, `GiantsMightAction`, `test_proficiency.py`, `RuneInvokeAction`, `test_mastery.py`, `_parchea_campo`, `test_parry.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `_ataque_carga`, `test_magic_resistance.py`, `apply_condition`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_sustituir_ataque.py`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `ctx_runas`, `test_martial_advantage.py`, `test_assassin_envenom.py`, `Abilities`, `test_psi_warrior.py`, `_parchea_ataque`, `_marcado`, `loader.py`, `test_hechizos_pj.py`, `ActionType`, `test_devious_strikes.py`, `roll_initiative`, `PlayerCharacter`, `Attack`, `_tormenta`, `test_enlarge.py`, `test_battle_master.py`, `_ctx`, `test_undead_fortitude.py`, `RollMode`, `apply_rune_knight`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
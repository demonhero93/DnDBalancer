# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~269,881 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5010 nodes · 18499 edges · 140 communities (127 shown, 13 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1734 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6424bc87`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- spell_parser.py
- test_berserker.py
- test_turn_resistance.py
- test_wild_magic.py
- helpers/__init__.py
- Any
- legendary_parser.py
- SaveDamage
- test_spells.py
- parse_usage
- _ctx
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- TurnResources
- Any
- test_samurai.py
- PlayerCharacter
- _parchea_campo
- combat/attack.py
- ActionUsage
- apply_barbarian
- BarbarianFeatures
- .alive
- roll_modifiers.py
- CheckModifiers
- test_death.py
- psionic_dice_count
- fighter.py
- _hechizo
- condition_parser.py
- main.py
- test_giant.py
- puntos.py
- run_combat
- test_loader_actions.py
- _registrar_mago_falso
- test_magic_resistance.py
- test_mastery.py
- StormHeraldFeatures
- _revienta
- inflict_damage
- ability_check
- test_psi_warrior.py
- _de
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- test_relentless.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- argparse
- ARCHITECTURE.md
- test_arquitectura.py
- Spellcasting
- test_lair.py
- Condition
- _invocada
- abilities_2
- test_world_tree.py
- estado.py
- WildHeartFeatures
- apply_fighter
- SpellSlots
- test_extra_damage.py
- test_undead_fortitude.py
- spells/__init__.py
- Abilities
- _construir
- test_enlarge.py
- BattleragerFeatures
- PsiBulwarkAction
- classes/base.py
- test_backgrounds.py
- dnd_sim/__init__.py
- test_area.py
- Regeneration
- pj_3
- test_hechizos_pj.py
- json
- _pj
- test_pack_tactics.py
- begin_turn
- apply_condition
- attack_roll
- warnings
- pj_1
- test_parry.py
- extra_attacks_for
- consumir_marcas
- SpellcastingDef
- test_superior_invisibility.py
- test_sustituir_ataque.py
- multiattack_parser.py
- _duelo
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- Combatant
- pick
- _load
- test_traits.py
- normalize_skill
- attack_modifiers
- apply_class
- test_azer.py
- normalize_ability
- dorado.py
- test_multiattack.py
- _parse_monster_attacks
- Monster
- capas.py
- NaturalWeapon
- fighter_extra_attacks_for
- weapon_mastery_count
- __dir__
- test_cavalier.py
- pathlib
- ArcaneArcherFeatures
- __getattr__
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_fighter.py
- valid_targets
- _trait
- load_monster
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 289 edges
2. `Condition` - 253 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 206 edges
5. `AttackRange` - 202 edges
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
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (140 total, 13 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.21
Nodes (18): AttackRange, _mon(), espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick() (+10 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.05
Nodes (72): AncestralGuardianFeatures, apply_ancestral_guardian(), apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _aliado(), _ataque_fijo(), _ctx() (+64 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (32): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+24 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "Any"
Cohesion: 0.18
Nodes (5): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action()

### Community 7 - "legendary_parser.py"
Cohesion: 0.09
Nodes (14): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+6 more)

### Community 8 - "SaveDamage"
Cohesion: 0.10
Nodes (13): _log_target(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _inflict_for_save(), _mode_tag(), _outcome_tag(), _reaccion_si_procede() (+5 more)

### Community 9 - "test_spells.py"
Cohesion: 0.08
Nodes (53): build_spell_actions(), parse_spell(), SaveAction, spell_action(), apply_concentration(), _ctx(), _desde_fixture(), _monstruo_lanzador() (+45 more)

### Community 10 - "parse_usage"
Cohesion: 0.11
Nodes (15): _resistencia_legendaria(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso() (+7 more)

### Community 11 - "_ctx"
Cohesion: 0.07
Nodes (25): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+17 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (30): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx() (+22 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.07
Nodes (60): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+52 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (116): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_fijo(), _bm() (+108 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (59): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), Eldritch Knight (PHB 2024), _ek() (+51 more)

### Community 16 - "TurnResources"
Cohesion: 0.10
Nodes (12): CombatContext, _log(), TurnResources, AreaSaveAction, _contexto_de_reaccion(), _breath(), _FixedRandom, test_begin_turn_no_tira_nada_si_estan_cargadas() (+4 more)

### Community 17 - "Any"
Cohesion: 0.12
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), legendary_resistance(), _presupuesto(), _con_resistencia_legendaria()

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (32): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+24 more)

### Community 19 - "PlayerCharacter"
Cohesion: 0.10
Nodes (23): Race, load_race(), parse_race(), PlayerCharacter, _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+15 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.06
Nodes (28): _actualizar_distancia(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+20 more)

### Community 22 - "ActionUsage"
Cohesion: 0.16
Nodes (9): ActionUsage, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito(), test_recharge_mientras_esta_cargada_no_consume_rng(), test_recharge_recarga_con_5_o_mas_y_falla_con_4() (+1 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.10
Nodes (45): apply_barbarian(), _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+37 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.08
Nodes (4): BarbarianFeatures, GiantFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - ".alive"
Cohesion: 0.03
Nodes (15): _aliados_en_aura(), _en_aura(), WildMagicFeatures, _aliados_heridos(), _cd_ataque(), _en_10_pies(), _es_aliado_vivo(), _es_aliado() (+7 more)

### Community 26 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (43): parse_attach_effects(), Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _condiciones() (+35 more)

### Community 27 - "CheckModifiers"
Cohesion: 0.29
Nodes (3): CheckModifiers, SaveModifiers, test_indomitable_might_usa_el_valor_de_fue()

### Community 28 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (32): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighting_spirit_temp_hp(), fighting_spirit_uses() (+24 more)

### Community 31 - "_hechizo"
Cohesion: 0.28
Nodes (16): construir_acciones(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 32 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "test_giant.py"
Cohesion: 0.10
Nodes (31): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+23 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.17
Nodes (13): CombatResult, run_combat(), _summarize_damage(), _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_copias_de_un_monstruo_tienen_estado_independiente() (+5 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 38 - "_registrar_mago_falso"
Cohesion: 0.21
Nodes (10): _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy() (+2 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (23): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+15 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (7): apply_storm_herald(), _cd(), _dado_mar(), _enemigos_en_aura(), _escalado(), StormAuraAction, StormHeraldFeatures

### Community 42 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 43 - "inflict_damage"
Cohesion: 0.06
Nodes (21): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _flores(), _infusion(), _pendiente(), _retribucion() (+13 more)

### Community 44 - "ability_check"
Cohesion: 0.11
Nodes (15): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+7 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (23): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+15 more)

### Community 46 - "_de"
Cohesion: 0.04
Nodes (17): ExtendRageAction, RageAction, _rasgo(), _armas_melee_de(), BerserkerFeatures, _objetivos_impel(), _en_60_pies(), _es_aliado() (+9 more)

### Community 47 - "loader.py"
Cohesion: 0.16
Nodes (9): _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), build_save_effect(), damage_dice_of(), damage_options(), damage_type_of() (+1 more)

### Community 48 - "_con_estilo"
Cohesion: 0.14
Nodes (18): _aliado(), _con_estilo(), _enemigo(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+10 more)

### Community 49 - "test_skills.py"
Cohesion: 0.07
Nodes (27): has_escape_text(), parse_escape(), _skills_for(), check_modifiers(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_los_flags_de_prueba_son_por_caracteristica(), _ctx(), _pj() (+19 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.10
Nodes (37): attempt_escapes(), EscapeCheck, _check_fijo(), _fake(), _ctx(), _data(), _load(), _pj() (+29 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_relentless.py"
Cohesion: 0.14
Nodes (18): parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+10 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (70): WeaponAttackAction, apply_beast(), BeastFeatures, FormOfTheBeast, _habilitar_armas_naturales(), _abilities(), _barb(), _beast() (+62 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.08
Nodes (17): ConditionAction, ConditionEffect, _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+9 more)

### Community 57 - "random"
Cohesion: 0.10
Nodes (51): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (52): test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), _champion(), _fighter() (+44 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Arcane Archer (XGE) (+2 more)

### Community 62 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 63 - "Spellcasting"
Cohesion: 0.14
Nodes (7): Paquetes con fachada, parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 64 - "test_lair.py"
Cohesion: 0.10
Nodes (18): _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), lairs_dir() (+10 more)

### Community 65 - "Condition"
Cohesion: 0.07
Nodes (36): Condition, _fuego(), _parchea_fuego(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+28 more)

### Community 66 - "_invocada"
Cohesion: 0.13
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion() (+7 more)

### Community 67 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.10
Nodes (31): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_class_registra_world_tree(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+23 more)

### Community 69 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.10
Nodes (9): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+1 more)

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (31): apply_fighter(), _objetivo(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo(), test_archery_permite_acertar_donde_sin_el_bonus_se_fallaria() (+23 more)

### Community 72 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 75 - "spells/__init__.py"
Cohesion: 0.13
Nodes (8): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, hechizo_soportado(), _legal(), Hechizos de PJ (PHB 2024), test_los_hechizos_de_bonus_action_y_reaccion_no_entran_en_el_pool()

### Community 76 - "Abilities"
Cohesion: 0.09
Nodes (25): Abilities, _tag_modificadores(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), test_sin_condiciones_el_dano_no_cambia() (+17 more)

### Community 77 - "_construir"
Cohesion: 0.24
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 78 - "test_enlarge.py"
Cohesion: 0.15
Nodes (22): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data(), _spy_roll_dice() (+14 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.14
Nodes (18): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+10 more)

### Community 81 - "classes/base.py"
Cohesion: 0.19
Nodes (6): ClassDef, normalize_class_name(), _params_de(), register_class(), test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 83 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (27): ability_mod(), d20(), roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus() (+19 more)

### Community 84 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+14 more)

### Community 85 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 86 - "pj_3"
Cohesion: 0.11
Nodes (21): apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+13 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.19
Nodes (16): preparar_hechizos(), _muestrear(), _def_a5(), _lista(), _lista_a6(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto() (+8 more)

### Community 88 - "json"
Cohesion: 0.10
Nodes (13): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+5 more)

### Community 89 - "_pj"
Cohesion: 0.18
Nodes (14): _dragon(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida(), test_reproducibilidad_con_guarida() (+6 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.13
Nodes (27): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+19 more)

### Community 91 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 92 - "apply_condition"
Cohesion: 0.08
Nodes (51): _apply_condition_riders(), apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), test_la_resistencia_funciona_en_todas_las_rutas() (+43 more)

### Community 93 - "attack_roll"
Cohesion: 0.09
Nodes (28): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige() (+20 more)

### Community 94 - "warnings"
Cohesion: 0.15
Nodes (6): parse_range_type(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _warn(), test_el_tipo_de_ataque_coincide_con_el_texto()

### Community 95 - "pj_1"
Cohesion: 0.12
Nodes (33): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido(), test_apply_requiere_clase_barbara() (+25 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "consumir_marcas"
Cohesion: 0.13
Nodes (22): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador(), _marca_con() (+14 more)

### Community 99 - "SpellcastingDef"
Cohesion: 0.08
Nodes (18): spell_slots_for(), SpellcastingDef, SubclassDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+10 more)

### Community 100 - "test_superior_invisibility.py"
Cohesion: 0.35
Nodes (10): pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.16
Nodes (10): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 102 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 103 - "_duelo"
Cohesion: 0.25
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (32): D20Result, RollMode, Attack, fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+24 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (73): rage_damage(), apply_world_tree(), WorldTreeFeatures, apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction (+65 more)

### Community 108 - "Combatant"
Cohesion: 0.08
Nodes (11): CombatState, _armor_class_value(), Combatant, test_la_marca_de_enfeebling_mitiga_por_ronda(), _load_fixture(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_owlbear_multiattack() (+3 more)

### Community 109 - "pick"
Cohesion: 0.03
Nodes (22): pick(), _armas_propias(), _en_5_pies(), FighterFeatures, BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+14 more)

### Community 110 - "_load"
Cohesion: 0.21
Nodes (10): _data(), _dragon_sintetico(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024(), test_la_accion_de_condicion_del_dragon_es_un_condition_action() (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (29): _avisar_ganchos_de_turno(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 112 - "normalize_skill"
Cohesion: 0.22
Nodes (4): _clean(), normalize_skill(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 113 - "attack_modifiers"
Cohesion: 0.16
Nodes (28): attack_modifiers(), SpellFixedDamageAction, ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+20 more)

### Community 114 - "apply_class"
Cohesion: 0.11
Nodes (22): apply_class(), test_apply_class_registra_los_tres_entornos(), test_arcane_archer_requiere_nivel_3(), test_registro_de_subclase_requiere_nivel_3(), test_apply_class_equivalente_a_apply_champion(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate() (+14 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "normalize_ability"
Cohesion: 0.20
Nodes (3): normalize_ability(), _parse_proficiencies(), CombatantType

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (89): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, _arco(), _arquero(), _ctx_curving(), _curving() (+81 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (70): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+62 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.03
Nodes (19): CallTheHuntBonus, hooks(), Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance (+11 more)

### Community 133 - "test_fighter.py"
Cohesion: 0.12
Nodes (19): _action_surge(), _ctx_recursos(), _pj_con_armas(), _RngBajo, _save_fallada(), _saving_nueva(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso() (+11 more)

### Community 137 - "valid_targets"
Cohesion: 0.05
Nodes (22): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+14 more)

### Community 138 - "_trait"
Cohesion: 0.11
Nodes (33): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _mods(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2() (+25 more)

### Community 141 - "load_monster"
Cohesion: 0.08
Nodes (31): load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_load_monster_maps_ogre(), test_monster_without_valid_attacks_raises(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas() (+23 more)

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `ArcaneArcherFeatures`, `spell_parser.py`, `test_berserker.py`, `Trait`, `helpers/__init__.py`, `Any`, `test_spells.py`, `valid_targets`, `_ctx`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `combat/attack.py`, `BarbarianFeatures`, `.alive`, `roll_modifiers.py`, `psionic_dice_count`, `_hechizo`, `condition_parser.py`, `test_giant.py`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `StormHeraldFeatures`, `_revienta`, `ability_check`, `test_psi_warrior.py`, `_de`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `test_lair.py`, `test_world_tree.py`, `WildHeartFeatures`, `Abilities`, `test_enlarge.py`, `PsiBulwarkAction`, `dnd_sim/__init__.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `apply_condition`, `attack_roll`, `warnings`, `pj_1`, `test_parry.py`, `consumir_marcas`, `test_superior_invisibility.py`, `Attack`, `test_zealot.py`, `Combatant`, `pick`, `test_traits.py`, `attack_modifiers`, `normalize_ability`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `AttackRange`, `test_berserker.py`, `test_wild_magic.py`, `helpers/__init__.py`, `test_fighter.py`, `test_spells.py`, `test_utility.py`, `load_monster`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_legendary.py`, `test_samurai.py`, `_parchea_campo`, `roll_modifiers.py`, `test_death.py`, `psionic_dice_count`, `_hechizo`, `test_giant.py`, `test_magic_resistance.py`, `test_mastery.py`, `_revienta`, `test_psi_warrior.py`, `loader.py`, `test_checks_escapes.py`, `test_relentless.py`, `test_beast.py`, `test_condition_immunities.py`, `random`, `test_champion.py`, `ARCHITECTURE.md`, `test_lair.py`, `Condition`, `_invocada`, `abilities_2`, `test_world_tree.py`, `apply_fighter`, `test_undead_fortitude.py`, `Abilities`, `test_enlarge.py`, `PsiBulwarkAction`, `dnd_sim/__init__.py`, `test_area.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `apply_condition`, `attack_roll`, `pj_1`, `test_parry.py`, `consumir_marcas`, `test_superior_invisibility.py`, `test_sustituir_ataque.py`, `_duelo`, `Attack`, `test_zealot.py`, `Combatant`, `_load`, `test_traits.py`, `attack_modifiers`, `test_azer.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051209341117598 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_berserker.py`, `test_wild_magic.py`, `helpers/__init__.py`, `test_fighter.py`, `legendary_parser.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_spells.py`, `parse_usage`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `load_monster`, `test_samurai.py`, `combat/attack.py`, `apply_barbarian`, `roll_modifiers.py`, `test_death.py`, `psionic_dice_count`, `main.py`, `test_giant.py`, `_registrar_mago_falso`, `test_magic_resistance.py`, `test_mastery.py`, `_revienta`, `test_psi_warrior.py`, `loader.py`, `_con_estilo`, `test_checks_escapes.py`, `test_relentless.py`, `test_beast.py`, `random`, `test_champion.py`, `Condition`, `abilities_2`, `test_world_tree.py`, `apply_fighter`, `test_extra_damage.py`, `test_undead_fortitude.py`, `Abilities`, `_construir`, `test_enlarge.py`, `dnd_sim/__init__.py`, `pj_3`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `begin_turn`, `apply_condition`, `attack_roll`, `warnings`, `pj_1`, `test_parry.py`, `consumir_marcas`, `test_superior_invisibility.py`, `test_sustituir_ataque.py`, `multiattack_parser.py`, `_duelo`, `test_zealot.py`, `Combatant`, `test_traits.py`, `attack_modifiers`, `apply_class`, `test_azer.py`, `_parse_monster_attacks`, `Monster`, `NaturalWeapon`, `test_cavalier.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
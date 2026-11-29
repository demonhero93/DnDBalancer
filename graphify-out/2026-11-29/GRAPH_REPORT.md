# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 306 files · ~268,968 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4959 nodes · 18124 edges · 175 communities (131 shown, 44 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2221 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68d9a407`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- dnd_sim/__init__.py
- spell_parser.py
- test_berserker.py
- test_storm_herald.py
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- SpellFixedDamageAction
- rogue.py
- test_spells.py
- BattleMasterFeatures
- test_proficiency.py
- test_utility.py
- test_legendary.py
- _mon
- test_eldritch_knight.py
- GiantsMightAction
- apply_rune_knight
- test_samurai.py
- test_races.py
- _revienta
- test_assassin_iniciativa.py
- ctx_turno
- apply_barbarian
- apply_condition
- pj
- test_attach.py
- RngExplota
- inflict_damage
- saving_throw
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- PJSpellAction
- load_monster
- test_mastery.py
- SaveResult
- condition_parser.py
- pick
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- Spellcasting
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- test_beast.py
- _commanda
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- _marcado
- test_relentless.py
- Condition
- SaveDamage
- test_lair.py
- _contexto
- Combatant
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- _ctx
- _parchea_ataque
- apply_class
- test_sneak_attack.py
- test_pack_tactics.py
- ActionType
- PsiBulwarkAction
- IntimidatingPresenceAction
- test_backgrounds.py
- runic_shield_uses
- contexto
- test_skills.py
- loader.py
- test_hechizos_pj.py
- json
- RuneInvokeAction
- test_psi_warrior.py
- AttackRange
- dorado.py
- CombatState
- run_combat
- Any
- test_cunning_strike.py
- rules/classes/__init__.py
- wild_magic.py
- TODO — DnDBalancer / dnd_sim
- aplicar_lanzamiento
- AtaqueSustituido
- AttackModifiers
- StormHeraldFeatures
- AncestralGuardianFeatures
- load_class_spell_list
- Attack
- test_zealot.py
- BattleragerFeatures
- psionic_dice_count
- DnD Sim
- test_traits.py
- combat/attack.py
- DamageTransfer
- test_world_tree.py
- Any
- test_battle_master.py
- test_devious_strikes.py
- test_multiattack.py
- _con_estilo
- Monster
- RogueFeatures
- BerserkerFeatures
- test_enlarge.py
- test_undead_fortitude.py
- normalize_skill
- test_cavalier.py
- test_magical.py
- test_martial_advantage.py
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- build_spell_actions
- helpers/__init__.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- extra_attacks_for
- _RngBajo
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- SpellAction
- apply_concentration
- verificar.py
- capas.py
- ctx_recursos
- _de
- argparse
- _escudo_partida
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- AreaSaveAction
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 262 edges
3. `Attack` - 260 edges
4. `Monster` - 243 edges
5. `attack_roll()` - 211 edges
6. `apply_condition()` - 206 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 154 edges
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
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (175 total, 44 thin omitted)

### Community 0 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (30): Paquetes con fachada, ability_mod(), _extract(), first_target_policy(), random_policy(), Attach, FighterFeatures, ArcaneArcherFeatures (+22 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.07
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.11
Nodes (33): _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+25 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.10
Nodes (29): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido(), test_apply_requiere_clase_barbara() (+21 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.06
Nodes (33): apply_wild_magic(), WildMagicFeatures, WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+25 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (35): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+27 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.20
Nodes (20): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia(), test_desventaja_salvo_contra_el_marcador() (+12 more)

### Community 7 - "SpellFixedDamageAction"
Cohesion: 0.17
Nodes (6): HealAction, SpellFixedDamageAction, _accion_sin_tirada(), HealEffect, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar()

### Community 8 - "rogue.py"
Cohesion: 0.13
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.18
Nodes (38): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+30 more)

### Community 10 - "BattleMasterFeatures"
Cohesion: 0.07
Nodes (8): _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 11 - "test_proficiency.py"
Cohesion: 0.10
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (26): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), test_giant_stature_amplia_el_limite_de_agarrar(), ctx_basico() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "_mon"
Cohesion: 0.11
Nodes (27): rage_damage(), test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), _mon(), test_la_misma_semilla_elige_las_mismas_opciones(), test_retribucion_dania_al_atacante_con_el_dano_de_furia(), _decision() (+19 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.08
Nodes (53): eldritch_knight_prepared(), apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota (+45 more)

### Community 16 - "GiantsMightAction"
Cohesion: 0.17
Nodes (11): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+3 more)

### Community 17 - "apply_rune_knight"
Cohesion: 0.09
Nodes (23): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+15 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (42): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+34 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "test_assassin_iniciativa.py"
Cohesion: 0.39
Nodes (5): d20(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 22 - "ctx_turno"
Cohesion: 0.15
Nodes (26): _espiar_attack_roll(), spy(), _monstruo(), _pj_con_cola(), _pj_con_garras(), _pj_fiereza(), test_cola_baja_la_tasa_efectiva(), simular() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (47): apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7(), test_apply_habilidad_fuera_de_lista_lanza_error() (+39 more)

### Community 24 - "apply_condition"
Cohesion: 0.07
Nodes (67): apply_condition(), ConditionAction, RepeatSave, resolve_attack_range(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+59 more)

### Community 25 - "pj"
Cohesion: 0.22
Nodes (10): _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "inflict_damage"
Cohesion: 0.11
Nodes (21): _absorber_pv_temporales(), _hooks(), inflict_damage(), _notify_damage_dealt(), _notify_damage_taken(), _salvar_a_cero(), pj_death(), _BonusQueAnota (+13 more)

### Community 29 - "saving_throw"
Cohesion: 0.04
Nodes (33): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), _condicion_bloqueada(), end_turn() (+25 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.07
Nodes (17): apply_giant(), GiantFeatures, MightyImpelAction, _objetivos_impel(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+9 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.09
Nodes (25): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+17 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (19): parse_condition_effects(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+11 more)

### Community 39 - "load_monster"
Cohesion: 0.10
Nodes (21): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+13 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "SaveResult"
Cohesion: 0.10
Nodes (26): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, _fijar_salvacion(), espia(), test_el_aura_del_mar_tira_salvacion_de_des_con_mitad() (+18 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.08
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+7 more)

### Community 43 - "pick"
Cohesion: 0.03
Nodes (16): pick(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _es_aliado_vivo(), _en_5_pies(), _es_aliado(), _armas_melee_de() (+8 more)

### Community 44 - "test_parry.py"
Cohesion: 0.27
Nodes (20): _espada_fija(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "Spellcasting"
Cohesion: 0.11
Nodes (13): parse_spellcasting(), _accion_ataque(), _accion_condicion(), _accion_salvacion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (24): apply_beast(), test_apply_beast_sin_clase_da_value_error(), ctx_quieto(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_un_pj_beast_nivel_5_no_supera_la_resistencia(), test_un_pj_beast_nivel_6_dana_completo_al_ghost(), _objetivo() (+16 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (52): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), EscapeCheck, begin_turn() (+44 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.15
Nodes (33): _beast(), _en_furia(), _forma(), test_al_terminar_la_furia_quita_forma_y_arma(), test_alma_bestial_flag_magical_existe(), test_antes_del_nivel_3_no_hay_forma(), test_aplica_crea_armas_y_accion_de_atacar(), test_ataque_natural_recibe_brutal_strike_como_cualquier_arma() (+25 more)

### Community 54 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), _spy(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+12 more)

### Community 57 - "apply_rogue"
Cohesion: 0.12
Nodes (30): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (38): umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+30 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 64 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 65 - "Condition"
Cohesion: 0.11
Nodes (28): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+20 more)

### Community 66 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (36): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+28 more)

### Community 68 - "_contexto"
Cohesion: 0.07
Nodes (11): _contexto(), ActionSurgeAction, SecondWindAction, _rasgo(), CunningHideAction, SteadyAimAction, _rasgo(), aliados_capaces() (+3 more)

### Community 69 - "Combatant"
Cohesion: 0.03
Nodes (46): normalize_ability(), DamageType, parse_damage_type(), combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno() (+38 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (27): apply_fighter(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+19 more)

### Community 72 - "ctx_runas"
Cohesion: 0.12
Nodes (15): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+7 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "_ctx"
Cohesion: 0.08
Nodes (38): _entradas(), parse_traits(), test_giant_might_da_ventaja_solo_en_fuerza(), test_un_rasgo_espia_de_prueba_confirma_la_consulta(), test_ventaja_y_desventaja_se_anulan_en_la_consulta_de_prueba(), _ctx(), pj_regeneracion(), test_el_hechizado_ataca_a_los_de_su_propio_bando() (+30 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "apply_class"
Cohesion: 0.10
Nodes (28): apply_ancestral_guardian(), apply_class(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+20 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.35
Nodes (12): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+4 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (25): __dir__(), __getattr__(), roll_d20(), roll_dice(), log_line(), proficiency_bonus(), sample(), ActionType (+17 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 81 - "IntimidatingPresenceAction"
Cohesion: 0.16
Nodes (14): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14() (+6 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 84 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 85 - "test_skills.py"
Cohesion: 0.07
Nodes (18): parse_escape(), _skills_for(), skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_caracteristica_asociada() (+10 more)

### Community 86 - "loader.py"
Cohesion: 0.05
Nodes (35): doblar_dados(), parse_attach_effects(), parse_range_type(), _resistencia_legendaria(), _apply_enlarged_damage(), _build_traits(), _damage_type(), _extra_damage() (+27 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (25): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+17 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "RuneInvokeAction"
Cohesion: 0.17
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+7 more)

### Community 90 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+11 more)

### Community 91 - "AttackRange"
Cohesion: 0.15
Nodes (30): AttackRange, apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, _accion_puas(), _ataque(), _barrer(), _bj() (+22 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 94 - "run_combat"
Cohesion: 0.09
Nodes (28): Abilities, run_combat(), _summarize_damage(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil() (+20 more)

### Community 95 - "Any"
Cohesion: 0.10
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.18
Nodes (16): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+8 more)

### Community 97 - "rules/classes/__init__.py"
Cohesion: 0.09
Nodes (11): SpellcastingDef, FormOfTheBeast, NaturalWeapon, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef (+3 more)

### Community 98 - "wild_magic.py"
Cohesion: 0.11
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "aplicar_lanzamiento"
Cohesion: 0.16
Nodes (14): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso() (+6 more)

### Community 101 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 102 - "AttackModifiers"
Cohesion: 0.14
Nodes (9): AttackModifiers, _mods_objetivo(), test_sin_subclase_la_storm_rune_no_consulta_pick(), test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_guards_sin_rng_no_consultan_pick(), test_storm_sin_invocar_o_sin_runa_no_consulta_pick(), _tormenta() (+1 more)

### Community 103 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (8): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction, StormHeraldFeatures

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (53): D20Result, RollMode, attack_roll(), _efectos_tras_tirada(), _mode_tag(), _preparar_tirada(), Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla() (+45 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (49): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, _accion(), _decision(), espia(), _forma() (+41 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.06
Nodes (40): attack_modifiers(), check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos() (+32 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.05
Nodes (36): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+28 more)

### Community 113 - "DamageTransfer"
Cohesion: 0.17
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 114 - "test_world_tree.py"
Cohesion: 0.08
Nodes (18): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+10 more)

### Community 115 - "Any"
Cohesion: 0.09
Nodes (4): _ctx_con_rng(), _CtxConRng, CurvingShotAction, _otros_enemigos()

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (100): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+92 more)

### Community 117 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): TurnResources, Monster, apply_arcane_archer(), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+76 more)

### Community 123 - "test_enlarge.py"
Cohesion: 0.08
Nodes (55): abilities(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+47 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "normalize_skill"
Cohesion: 0.19
Nodes (5): _clean(), normalize_skill(), skill_ability(), _elegir_expertise(), _validar_habilidades()

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 127 - "test_magical.py"
Cohesion: 0.25
Nodes (10): AttackAction, SaveAction, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo() (+2 more)

### Community 128 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 129 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 132 - "helpers/__init__.py"
Cohesion: 0.29
Nodes (8): barbaro(), ctx_skills(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar(), _hacha()

### Community 134 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_reenvía_el_estilo_de_combate() (+32 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 148 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 152 - "_de"
Cohesion: 0.14
Nodes (11): normalize_tool(), _de(), apply_assassin(), AssassinFeatures, _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_equivale_a_apply_class() (+3 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 177 - "_escudo_partida"
Cohesion: 0.14
Nodes (16): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+8 more)

### Community 190 - "AreaSaveAction"
Cohesion: 0.19
Nodes (4): _check_fields(), _construir(), _error(), AreaSaveAction

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `dnd_sim/__init__.py`, `spell_parser.py`, `test_berserker.py`, `test_storm_herald.py`, `test_wild_heart.py`, `.has`, `test_spells.py`, `BattleMasterFeatures`, `test_utility.py`, `apply_concentration`, `_mon`, `test_eldritch_knight.py`, `test_legendary.py`, `apply_rune_knight`, `test_samurai.py`, `apply_condition`, `test_attach.py`, `saving_throw`, `SpellSlots`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `condition_parser.py`, `pick`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_ataque_carga`, `Spellcasting`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `test_lair.py`, `_contexto`, `Combatant`, `WildHeartFeatures`, `ctx_runas`, `_ctx`, `test_sneak_attack.py`, `test_pack_tactics.py`, `ActionType`, `PsiBulwarkAction`, `IntimidatingPresenceAction`, `contexto`, `test_skills.py`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `run_combat`, `test_cunning_strike.py`, `AttackModifiers`, `StormHeraldFeatures`, `Attack`, `psionic_dice_count`, `test_traits.py`, `combat/attack.py`, `DamageTransfer`, `test_world_tree.py`, `test_battle_master.py`, `test_devious_strikes.py`, `Monster`, `RogueFeatures`, `BerserkerFeatures`, `test_enlarge.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `dnd_sim/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.025126646403242147 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `dnd_sim/__init__.py`, `spell_parser.py`, `test_berserker.py`, `test_storm_herald.py`, `helpers/__init__.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_spells.py`, `_trait`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_proficiency.py`, `test_legendary.py`, `_mon`, `test_eldritch_knight.py`, `test_utility.py`, `apply_rune_knight`, `test_samurai.py`, `_revienta`, `ctx_turno`, `apply_barbarian`, `apply_condition`, `test_attach.py`, `inflict_damage`, `main.py`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `test_parry.py`, `_ataque_carga`, `Spellcasting`, `_escudo_partida`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `AreaSaveAction`, `_marcado`, `Condition`, `Combatant`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `_ctx`, `_parchea_ataque`, `test_pack_tactics.py`, `ActionType`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `AttackRange`, `run_combat`, `rules/classes/__init__.py`, `aplicar_lanzamiento`, `AtaqueSustituido`, `AttackModifiers`, `psionic_dice_count`, `test_traits.py`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `test_enlarge.py`, `test_cavalier.py`, `test_magical.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0726764500349406 - nodes in this community are weakly interconnected._
- **Why does `_ctx()` connect `_ctx` to `test_martial_advantage.py`, `test_berserker.py`, `test_storm_herald.py`, `test_wild_magic.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_el_gancho_after_failed_check_desde_ability_check_con_ctx`, `SpellFixedDamageAction`, `test_spells.py`, `_trait`, `test_utility.py`, `apply_concentration`, `_mon`, `test_eldritch_knight.py`, `GiantsMightAction`, `apply_rune_knight`, `test_samurai.py`, `ctx_turno`, `apply_barbarian`, `apply_condition`, `test_attach.py`, `inflict_damage`, `SpellSlots`, `test_giant.py`, `test_mastery.py`, `SaveResult`, `test_parry.py`, `Spellcasting`, `_escudo_partida`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `test_relentless.py`, `SaveDamage`, `test_lair.py`, `Combatant`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `test_sneak_attack.py`, `test_pack_tactics.py`, `contexto`, `RuneInvokeAction`, `AttackRange`, `run_combat`, `Attack`, `test_zealot.py`, `test_traits.py`, `test_world_tree.py`, `_con_estilo`, `test_enlarge.py`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 330 files · ~290,703 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5402 nodes · 20458 edges · 184 communities (143 shown, 41 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3147 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `421e1e8a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- Condition
- AttackRange
- condition_parser.py
- test_wild_magic.py
- pick
- test_ancestral_guardian.py
- RogueFeatures
- test_battlerager.py
- test_spells.py
- _de
- RuneKnightFeatures
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- classes/base.py
- SpellSlots
- test_samurai.py
- test_races.py
- test_zealot.py
- RngMax
- Combatant
- _pj
- begin_turn
- load_monster
- helpers/__init__.py
- RngExplota
- test_death.py
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- Detalle por flag
- apply_condition
- puntos.py
- _trait
- test_mastermind_tactics.py
- InquisitiveFeatures
- _mon
- test_mastery.py
- _revienta
- loader.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- attack_bonuses.py
- apply_phantom
- barbarian/__init__.py
- test_magic_resistance.py
- test_condition_immunities.py
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- PhantomFeatures
- test_skills.py
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- MultiattackAction
- MastermindFeatures
- test_rune_knight.py
- SaveDamage
- run_combat
- test_multiattack.py
- apply_eldritch_knight
- inflict_damage
- apply_fighter
- normalize_skill
- LegendaryState
- TurnResources
- apply_mastermind
- test_assassin_primera_ronda.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- dnd_sim/__init__.py
- PsiBulwarkAction
- test_inquisitive_fighting.py
- test_backgrounds.py
- _marcado
- test_checks_escapes.py
- attack_modifiers
- AttackAction
- hooks
- StormHeraldFeatures
- test_world_tree.py
- test_phantom_ghost_walk.py
- test_cloud_rune_guards_sin_rng
- Psi Warrior (PHB 2024)
- _ataque_carga
- Abilities
- Any
- test_devious_strikes.py
- traits/__init__.py
- BarbarianFeatures
- parse_legendary
- psionic_dice_count
- test_undead_fortitude.py
- registrar_resistencia
- _con_estilo
- test_sustituir_ataque.py
- PsiWarriorFeatures
- Attack
- attack_damage.py
- test_psi_warrior.py
- test_relentless.py
- DnD Sim
- test_enlarge.py
- random
- WildHeartFeatures
- rage_damage
- test_martial_advantage.py
- test_battle_master.py
- Any
- _parchea_ataque
- test_cavalier.py
- Monster
- ActionUsage
- multiattack_parser.py
- _ctx
- test_assassin_death_strike.py
- Receta para añadir una subclase del Rogue
- ctx_runas
- apply_assassin
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- build_spell_actions
- Any
- race_parser.py
- RuneInvokeAction
- test_fighter.py
- _escudo_partida
- apply_class
- caster.py
- apply_inquisitive
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_traits.py
- _cavalier
- load_race
- tactics.py
- dorado.py
- .alive
- _mode_tag
- test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngBajo
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- maneuvers_known_count
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 273 edges
4. `Monster` - 270 edges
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

## Communities (184 total, 41 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.05
Nodes (26): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+18 more)

### Community 1 - "Condition"
Cohesion: 0.10
Nodes (37): apply_wild_heart(), Condition, _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.08
Nodes (14): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+6 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.07
Nodes (33): apply_wild_magic(), WildMagicFeatures, WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+25 more)

### Community 5 - "pick"
Cohesion: 0.04
Nodes (13): pick(), CallTheHuntBonus, _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, evaluar_d20(), Battle Master (PHB 2024) (+5 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (10): sneak_attack_dice(), CunningHideAction, SteadyAimAction, _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), _rasgo(), RogueFeatures (+2 more)

### Community 8 - "test_battlerager.py"
Cohesion: 0.09
Nodes (34): AttackModifiers, _mods_objetivo(), _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+26 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (41): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+33 more)

### Community 10 - "_de"
Cohesion: 0.03
Nodes (24): ExtendRageAction, _rasgo(), _armas_melee_de(), BerserkerFeatures, _objetivos_impel(), _con_beneficio(), _en_5_pies(), apply_zealot() (+16 more)

### Community 12 - "test_utility.py"
Cohesion: 0.10
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (22): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+14 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (37): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+29 more)

### Community 16 - "classes/base.py"
Cohesion: 0.08
Nodes (21): ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente() (+13 more)

### Community 17 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.18
Nodes (16): Race, parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error(), test_apply_race_no_duplica_competencias_existentes() (+8 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.06
Nodes (63): WarriorHealAction, SaveResult, _accion(), _decision(), espia(), _fallos(), _forma(), _guarda_con() (+55 more)

### Community 21 - "RngMax"
Cohesion: 0.17
Nodes (17): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+9 more)

### Community 22 - "Combatant"
Cohesion: 0.13
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 23 - "_pj"
Cohesion: 0.06
Nodes (70): apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+62 more)

### Community 24 - "begin_turn"
Cohesion: 0.22
Nodes (14): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+6 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (32): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+24 more)

### Community 26 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (59): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), DamageRecorder, abilities(), barbaro() (+51 more)

### Community 27 - "RngExplota"
Cohesion: 0.16
Nodes (22): _bajo_ataque(), _defiende(), test_bonus_proficiency_sin_candidatas_no_cambia_nada(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+14 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.05
Nodes (34): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+26 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighting_spirit_temp_hp(), giants_might_die_sides() (+21 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (60): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+52 more)

### Community 33 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "apply_condition"
Cohesion: 0.09
Nodes (57): apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), _ataque(), _data() (+49 more)

### Community 35 - "puntos.py"
Cohesion: 0.09
Nodes (20): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir() (+12 more)

### Community 36 - "_trait"
Cohesion: 0.11
Nodes (32): _objetivo(), _save_fallada(), _saving_nueva(), test_apply_class_reenvía_el_estilo_de_combate(), test_archery_no_aplica_a_otro_estilo(), test_archery_suma_dos_a_la_tirada_a_distancia(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo() (+24 more)

### Community 37 - "test_mastermind_tactics.py"
Cohesion: 0.34
Nodes (13): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+5 more)

### Community 38 - "InquisitiveFeatures"
Cohesion: 0.07
Nodes (3): InquisitiveFeatures, InsightfulFightingAction, Insightful Fighting (3)

### Community 39 - "_mon"
Cohesion: 0.07
Nodes (47): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+39 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "loader.py"
Cohesion: 0.04
Nodes (45): doblar_dados(), parse_attach_effects(), _escape_condition_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _con_nombre_limpio() (+37 more)

### Community 43 - "encounter.py"
Cohesion: 0.12
Nodes (14): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+6 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "attack_bonuses.py"
Cohesion: 0.17
Nodes (8): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma()

### Community 47 - "apply_phantom"
Cohesion: 0.05
Nodes (40): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), tokens_of_the_departed_max() (+32 more)

### Community 48 - "barbarian/__init__.py"
Cohesion: 0.05
Nodes (26): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, apply_giant(), GiantFeatures, MightyImpelAction, StormAuraAction, _giant() (+18 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (34): _condiciones(), save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data() (+26 more)

### Community 50 - "test_condition_immunities.py"
Cohesion: 0.14
Nodes (15): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (62): WeaponAttackAction, FormOfTheBeast, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+54 more)

### Community 54 - "PhantomFeatures"
Cohesion: 0.08
Nodes (3): GhostWalkAction, PhantomFeatures, Ghost Walk (13)

### Community 57 - "test_skills.py"
Cohesion: 0.05
Nodes (33): has_escape_text(), parse_escape(), _skills_for(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+25 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (38): umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+30 more)

### Community 60 - "pathlib"
Cohesion: 0.08
Nodes (23): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+15 more)

### Community 61 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.09
Nodes (9): load_class_spell_list(), MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista() (+1 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (41): apply_rune_knight(), _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20(), _piedra(), _rune() (+33 more)

### Community 66 - "SaveDamage"
Cohesion: 0.17
Nodes (24): AreaSaveAction, AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), test_la_resistencia_funciona_en_todas_las_rutas() (+16 more)

### Community 67 - "run_combat"
Cohesion: 0.14
Nodes (20): run_combat(), ctx_combat_quieto(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy() (+12 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 70 - "inflict_damage"
Cohesion: 0.04
Nodes (28): Paquetes con fachada, DamageType, parse_damage_type(), _objetivo_enganche(), valid_targets(), NaturalWeapon, ArcaneArcherFeatures, _ctx_con_rng() (+20 more)

### Community 71 - "apply_fighter"
Cohesion: 0.05
Nodes (39): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), apply_arcane_archer(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato() (+31 more)

### Community 72 - "normalize_skill"
Cohesion: 0.12
Nodes (6): _clean(), normalize_skill(), _elegir_expertise(), _validar_habilidades(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 73 - "LegendaryState"
Cohesion: 0.15
Nodes (13): lair_phase(), LairAction, LegendaryState, _enemigo(), _Stub, test_dos_acciones_uniformes(), test_no_actua_si_el_combate_cae_en_medio(), test_no_actua_si_el_dueno_cae_o_no_puede_actuar() (+5 more)

### Community 74 - "TurnResources"
Cohesion: 0.13
Nodes (20): TurnResources, _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), _spy(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion() (+12 more)

### Community 75 - "apply_mastermind"
Cohesion: 0.14
Nodes (19): normalize_tool(), apply_mastermind(), Alta, Master of Intrigue (3), test_apply_assassin_anade_las_herramientas_con_competencia(), _nombres_acciones(), test_apply_class_equivale_a_apply_mastermind(), test_insightful_manipulator_es_dato_sin_efecto() (+11 more)

### Community 76 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.11
Nodes (14): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte() (+6 more)

### Community 79 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (22): ability_mod(), roll_d20(), roll_dice(), log_line(), proficiency_bonus(), sample(), skill_ability(), ActionType (+14 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 81 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (45): ability_check(), attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _data(), _duelo() (+37 more)

### Community 85 - "attack_modifiers"
Cohesion: 0.24
Nodes (13): attack_modifiers(), _mods_fijos(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 86 - "AttackAction"
Cohesion: 0.15
Nodes (10): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AttackAction, SaveAction, test_esquema_invalido() (+2 more)

### Community 87 - "hooks"
Cohesion: 0.14
Nodes (10): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_el_motor_reconoce_el_hook_grant_attack_modifiers() (+2 more)

### Community 88 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 89 - "test_world_tree.py"
Cohesion: 0.07
Nodes (32): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+24 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.16
Nodes (14): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+6 more)

### Community 92 - "Psi Warrior (PHB 2024)"
Cohesion: 0.25
Nodes (5): psionic_die_sides(), CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 93 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.07
Nodes (39): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), print_report(), simulate() (+31 more)

### Community 95 - "Any"
Cohesion: 0.07
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 96 - "test_devious_strikes.py"
Cohesion: 0.09
Nodes (38): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+30 more)

### Community 97 - "traits/__init__.py"
Cohesion: 0.04
Nodes (19): MasterOfTacticsAction, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+11 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "parse_legendary"
Cohesion: 0.13
Nodes (8): _coincide_nombre(), _coste_y_nombre(), _motivo_omision(), parse_legendary(), _por_referencia(), _warn(), LegendaryAction, _legendaria()

### Community 100 - "psionic_dice_count"
Cohesion: 0.11
Nodes (14): psionic_dice_count(), _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+6 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "registrar_resistencia"
Cohesion: 0.06
Nodes (22): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+14 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "test_sustituir_ataque.py"
Cohesion: 0.19
Nodes (8): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 105 - "PsiWarriorFeatures"
Cohesion: 0.22
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 106 - "Attack"
Cohesion: 0.10
Nodes (47): D20Result, RollMode, attack_roll(), Attack, _nuevo_ataque(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+39 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.18
Nodes (8): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _mode_tag(), _reducir_dano_recibido()

### Community 108 - "test_psi_warrior.py"
Cohesion: 0.22
Nodes (19): _ataca(), _bajo_golpe(), _parchea_golpe(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+11 more)

### Community 109 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_enlarge.py"
Cohesion: 0.21
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _spell_data(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+8 more)

### Community 112 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 114 - "rage_damage"
Cohesion: 0.14
Nodes (11): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb() (+3 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (95): roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _conoce_sweeping(), _d20_fijo() (+87 more)

### Community 117 - "Any"
Cohesion: 0.15
Nodes (8): _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada(), _mods_atacante(), _mods_rasgos(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto()

### Community 118 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 119 - "test_cavalier.py"
Cohesion: 0.18
Nodes (11): _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+3 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (70): Monster, CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving(), _disparo() (+62 more)

### Community 121 - "ActionUsage"
Cohesion: 0.08
Nodes (26): _uso_de_entrada(), ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player() (+18 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.22
Nodes (4): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "_ctx"
Cohesion: 0.11
Nodes (44): _ctx(), pj_con_espada(), _ogro(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_estado_caduca_tras_10_rondas(), test_los_ataques_de_hechizo_no_reciben_el_1d4(), test_un_arma_gana_1d4_si_el_lanzador_fue_agrandado_por_el_hechizo(), _accion() (+36 more)

### Community 124 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 125 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 126 - "ctx_runas"
Cohesion: 0.10
Nodes (25): GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+17 more)

### Community 127 - "apply_assassin"
Cohesion: 0.08
Nodes (18): d20(), apply_assassin(), AssassinFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _con_assassin() (+10 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.26
Nodes (11): SpellFixedDamageAction, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.08
Nodes (11): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction (+3 more)

### Community 132 - "build_spell_actions"
Cohesion: 0.18
Nodes (12): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_reaccion_gasta_su_uso_propio() (+4 more)

### Community 133 - "Any"
Cohesion: 0.17
Nodes (6): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action(), test_remove_invisibility_on_action_respeta_el_flag()

### Community 134 - "race_parser.py"
Cohesion: 0.20
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 135 - "RuneInvokeAction"
Cohesion: 0.36
Nodes (5): RuneInvokeAction, test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_rune_invoke_no_elegible_sin_accion_sin_usos_y_sin_runas(), test_una_invocacion_por_runa_aunque_en_nivel_15_haya_dos_usos()

### Community 136 - "test_fighter.py"
Cohesion: 0.12
Nodes (30): second_wind_uses(), _action_surge(), _check_fallada(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado() (+22 more)

### Community 138 - "_escudo_partida"
Cohesion: 0.10
Nodes (19): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+11 more)

### Community 139 - "apply_class"
Cohesion: 0.08
Nodes (33): apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_registra_wild_heart(), test_arcane_archer_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master(), test_registro_de_subclase_requiere_nivel_3(), _trait(), test_apply_class_equivalente_a_apply_cavalier() (+25 more)

### Community 140 - "caster.py"
Cohesion: 0.13
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 141 - "apply_inquisitive"
Cohesion: 0.09
Nodes (22): apply_inquisitive(), check_modifiers(), Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9) (+14 more)

### Community 142 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.29
Nodes (8): _def_mago_falso(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios(), test_sin_hechizos_la_pasada_extra_de_oleada_no_cambia_nada()

### Community 143 - "test_traits.py"
Cohesion: 0.11
Nodes (26): BloodFrenzy, pj_guerrero_sin_arma(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo() (+18 more)

### Community 144 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 145 - "load_race"
Cohesion: 0.33
Nodes (5): load_race(), test_load_race_descarga_la_raza_y_sus_rasgos(), _rasgo(), _raza(), test_load_race_propaga_el_error_de_la_api()

### Community 146 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - ".alive"
Cohesion: 0.03
Nodes (19): _aliados_heridos(), _cd_ataque(), _en_10_pies(), _es_aliado_vivo(), _en_5_pies(), _es_aliado(), FighterFeatures, apply_cavalier() (+11 more)

### Community 149 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 150 - "test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden"
Cohesion: 0.33
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

## Knowledge Gaps
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `Condition`, `AttackRange`, `test_superior_invisibility.py`, `test_wild_magic.py`, `build_spell_actions`, `test_ancestral_guardian.py`, `Any`, `test_battlerager.py`, `test_fighter.py`, `_de`, `apply_class`, `_escudo_partida`, `apply_inquisitive`, `test_legendary.py`, `test_eldritch_knight.py`, `_cavalier`, `test_utility.py`, `test_samurai.py`, `test_races.py`, `test_zealot.py`, `test_traits.py`, `test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden`, `begin_turn`, `helpers/__init__.py`, `RngExplota`, `test_death.py`, `pj_picaro`, `apply_condition`, `_trait`, `_mon`, `_revienta`, `test_parry.py`, `TelekineticMasterAction`, `test_spells.py`, `barbarian/__init__.py`, `test_magic_resistance.py`, `test_condition_immunities.py`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_rune_knight.py`, `SaveDamage`, `run_combat`, `test_multiattack.py`, `apply_eldritch_knight`, `apply_fighter`, `TurnResources`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `attack_modifiers`, `hooks`, `test_world_tree.py`, `test_cloud_rune_guards_sin_rng`, `psionic_dice_count`, `test_undead_fortitude.py`, `_con_estilo`, `test_sustituir_ataque.py`, `Attack`, `test_psi_warrior.py`, `test_relentless.py`, `test_enlarge.py`, `random`, `rage_damage`, `test_martial_advantage.py`, `test_battle_master.py`, `test_cavalier.py`, `Monster`, `_ctx`, `ctx_runas`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.047474747474747475 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_superior_invisibility.py`, `AttackRange`, `condition_parser.py`, `CombatContext`, `pick`, `Any`, `RogueFeatures`, `test_battlerager.py`, `test_spells.py`, `_de`, `RuneKnightFeatures`, `test_utility.py`, `apply_inquisitive`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `SpellSlots`, `test_samurai.py`, `test_traits.py`, `.alive`, `Combatant`, `begin_turn`, `helpers/__init__.py`, `spell_parser.py`, `pj_picaro`, `apply_condition`, `InquisitiveFeatures`, `_mon`, `test_mastery.py`, `loader.py`, `test_parry.py`, `TelekineticMasterAction`, `attack_bonuses.py`, `barbarian/__init__.py`, `test_magic_resistance.py`, `test_condition_immunities.py`, `test_beast.py`, `PhantomFeatures`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `run_combat`, `inflict_damage`, `LegendaryState`, `test_assassin_primera_ronda.py`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `test_inquisitive_fighting.py`, `_marcado`, `test_checks_escapes.py`, `attack_modifiers`, `StormHeraldFeatures`, `test_world_tree.py`, `test_phantom_ghost_walk.py`, `test_cloud_rune_guards_sin_rng`, `_ataque_carga`, `Abilities`, `test_devious_strikes.py`, `traits/__init__.py`, `BarbarianFeatures`, `psionic_dice_count`, `PsiWarriorFeatures`, `Attack`, `test_psi_warrior.py`, `test_enlarge.py`, `WildHeartFeatures`, `test_battle_master.py`, `Any`, `test_cavalier.py`, `Monster`, `_ctx`, `test_assassin_death_strike.py`, `ctx_runas`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `Condition` be split into smaller, more focused modules?**
  _Cohesion score 0.09595959595959595 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `ARCHITECTURE.md`, `AGENTS.md — DnDBalancer / dnd_sim`, `CombatContext`, `test_wild_magic.py`, `RogueFeatures`, `_de`, `RuneKnightFeatures`, `caster.py`, `test_legendary.py`, `test_utility.py`, `classes/base.py`, `tactics.py`, `test_samurai.py`, `.alive`, `BeastFeatures`, `apply_condition`, `InquisitiveFeatures`, `test_mastery.py`, `encounter.py`, `barbarian/__init__.py`, `test_condition_immunities.py`, `PhantomFeatures`, `MultiattackAction`, `SaveDamage`, `inflict_damage`, `apply_fighter`, `LegendaryState`, `apply_mastermind`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `test_checks_escapes.py`, `StormHeraldFeatures`, `test_world_tree.py`, `Psi Warrior (PHB 2024)`, `Any`, `traits/__init__.py`, `registrar_resistencia`, `PsiWarriorFeatures`, `WildHeartFeatures`, `test_battle_master.py`, `apply_assassin`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
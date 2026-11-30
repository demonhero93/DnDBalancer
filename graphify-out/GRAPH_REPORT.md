# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 320 files · ~280,196 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5185 nodes · 19712 edges · 178 communities (128 shown, 50 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3075 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `43e659c6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- spell_parser.py
- test_berserker.py
- pick
- test_wild_magic.py
- test_wild_heart.py
- helpers/__init__.py
- RogueFeatures
- inflict_damage
- test_spells.py
- ChampionFeatures
- roll_modifiers.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- .alive
- RollMode
- test_races.py
- _atacado
- test_inquisitive_fighting.py
- _mon
- _ctx
- apply_condition
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatAction
- fighter.py
- test_mastermind.py
- BeastFeatures
- main.py
- _pj
- puntos.py
- ExtraDamage
- legendary_parser.py
- apply_assassin
- aplicar_lanzamiento
- test_mastery.py
- test_psi_warrior.py
- condition_parser.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- ZealotFeatures
- rogue.py
- begin_turn
- test_magic_resistance.py
- test_cavalier.py
- dorado_datos.py
- test_devious_strikes.py
- test_beast.py
- BattleragerFeatures
- pj_picaro
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- MultiattackAction
- SaveResult
- Condition
- SaveDamage
- test_lair.py
- test_multiattack.py
- apply_eldritch_knight
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- test_magical.py
- test_assassin_envenom.py
- ConditionTracker
- AreaSaveAction
- combat/attack.py
- ActionType
- PsiBulwarkAction
- _RngFalla
- test_backgrounds.py
- consumir_marcas
- test_checks_escapes.py
- ability_check
- _ataque_carga
- _parchea_ataque
- BerserkerFeatures
- _de
- AtaqueSustituido
- capas.py
- test_assassin_primera_ronda.py
- Any
- Abilities
- WildMagicFeatures
- test_assassin_death_strike.py
- dnd_sim/__init__.py
- BarbarianFeatures
- loader.py
- apply_psi_warrior
- test_superior_invisibility.py
- apply_save_damage
- _con_estilo
- CunningHideAction
- test_undead_fortitude.py
- D20Result
- test_zealot.py
- Any
- test_sneak_attack.py
- DnD Sim
- Spellcasting
- attack_roll
- test_enlarge.py
- Attack
- test_martial_advantage.py
- test_battle_master.py
- Monster
- ActionUsage
- attack_modifiers
- GiantFeatures
- _invocada
- AGENTS.md — DnDBalancer / dnd_sim
- al_acertar
- build_spell_actions
- _fighter
- roll_initiative
- apply_rune_knight
- apply_class
- _habilitar_armas_naturales
- verificar.py
- run_combat
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- apply_inquisitive
- _RngBajo
- .on_turn_start
- test_divine_fury_no_se_paga_en_fallo_de_ataque
- _cavalier
- furia_de
- CombatState
- TurnResources
- _firmas
- _RngSiFalla
- _RngSinLlamadas
- _RngNo
- argparse
- apply_concentration
- _mode_tag
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 260 edges
5. `Monster` - 257 edges
6. `apply_condition()` - 219 edges
7. `attack_roll()` - 215 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 161 edges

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

## Communities (178 total, 50 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.06
Nodes (18): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+10 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "pick"
Cohesion: 0.05
Nodes (12): pick(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+4 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (25): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+17 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (34): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+26 more)

### Community 6 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (48): AncestralGuardianFeatures, _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia() (+40 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (6): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, Alta, Eye for Weakness (17)

### Community 8 - "inflict_damage"
Cohesion: 0.03
Nodes (31): DamageType, parse_damage_type(), proficiency_bonus(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos() (+23 more)

### Community 9 - "test_spells.py"
Cohesion: 0.17
Nodes (40): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+32 more)

### Community 10 - "ChampionFeatures"
Cohesion: 0.06
Nodes (6): ActionSurgeAction, SecondWindAction, _en_5_pies(), _rasgo(), ChampionFeatures, Champion (PHB 2024)

### Community 11 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (13): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), modificar_salvacion(), _modificar_tirada(), _mods_atacante() (+5 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), ctx_basico(), _mon() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.06
Nodes (68): SaveAction, _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_phase() (+60 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.07
Nodes (52): spell_slots_for(), SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, hechizo_soportado(), preparar_hechizos(), _legal() (+44 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (42): eldritch_knight_prepared(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick() (+34 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.12
Nodes (12): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales (+4 more)

### Community 17 - ".alive"
Cohesion: 0.03
Nodes (19): _objetivos_impel(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures (+11 more)

### Community 18 - "RollMode"
Cohesion: 0.07
Nodes (55): RollMode, apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+47 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "_atacado"
Cohesion: 0.08
Nodes (48): _accion_feinting(), _atacado(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _parry(), _ripostea_directa(), _RngIdx (+40 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 22 - "_mon"
Cohesion: 0.09
Nodes (37): test_la_misma_semilla_elige_el_mismo_elemental(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _mon(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_el_aura_del_desierto_escala_con_el_nivel() (+29 more)

### Community 23 - "_ctx"
Cohesion: 0.05
Nodes (67): rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+59 more)

### Community 24 - "apply_condition"
Cohesion: 0.07
Nodes (70): apply_condition(), resolve_attack_range(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+62 more)

### Community 25 - "load_monster"
Cohesion: 0.07
Nodes (32): _armor_class_value(), load_monster(), test_integracion_grupo_de_tres_pjs(), test_integracion_un_pj_beast_contra_monstruo(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+24 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "CombatAction"
Cohesion: 0.06
Nodes (22): valid_targets(), actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), ConditionAction (+14 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "test_mastermind.py"
Cohesion: 0.09
Nodes (16): normalize_tool(), apply_mastermind(), MastermindFeatures, _nombres_acciones(), test_insightful_manipulator_es_dato_sin_efecto(), test_master_of_intrigue_es_dato_sin_efecto(), test_mastermind_activa_los_rasgos_por_nivel(), test_mastermind_anade_las_herramientas_de_master_of_intrigue() (+8 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "_pj"
Cohesion: 0.04
Nodes (70): ability_check_bonus(), apply_giant(), MightyImpelAction, check_modifiers(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+62 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.07
Nodes (20): is_area_action(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+12 more)

### Community 38 - "apply_assassin"
Cohesion: 0.05
Nodes (20): apply_assassin(), AssassinFeatures, InquisitiveFeatures, _proteccion_psionica(), _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+12 more)

### Community 39 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (13): SpellcastingDef, aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply() (+5 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.28
Nodes (17): ctx_mastery(), _arma(), _atacante(), _hab(), _objetivo(), test_el_motor_invoca_topple_al_acertar(), test_graze_aplica_el_modificador_de_caracteristica_al_fallar(), test_graze_sin_modificador_positivo_no_hace_dano() (+9 more)

### Community 41 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (49): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+41 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.06
Nodes (24): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+16 more)

### Community 43 - "encounter.py"
Cohesion: 0.08
Nodes (19): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+11 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "ZealotFeatures"
Cohesion: 0.11
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 47 - "rogue.py"
Cohesion: 0.09
Nodes (16): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+8 more)

### Community 48 - "begin_turn"
Cohesion: 0.19
Nodes (16): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+8 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_cavalier.py"
Cohesion: 0.11
Nodes (20): apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+12 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (84): WeaponAttackAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+76 more)

### Community 57 - "pj_picaro"
Cohesion: 0.11
Nodes (48): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (47): apply_champion(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+39 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.16
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.26
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.10
Nodes (7): load_class_spell_list(), MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "SaveResult"
Cohesion: 0.20
Nodes (12): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, stub(), test_revivificacion_no_roba_el_gasto_de_furia_inaguantable(), falla() (+4 more)

### Community 65 - "Condition"
Cohesion: 0.09
Nodes (35): Condition, _fuego(), _pick(), _parchea_fuego(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+27 more)

### Community 66 - "SaveDamage"
Cohesion: 0.20
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _accion_salvacion(), ctx_combat(), pj_area(), _area_action() (+15 more)

### Community 67 - "test_lair.py"
Cohesion: 0.12
Nodes (16): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), lairs_dir(), _Stub (+8 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.12
Nodes (11): apply_eldritch_knight(), EldritchKnightFeatures, _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador() (+3 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (41): apply_fighter(), _pj_con_armas(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+33 more)

### Community 72 - "ctx_runas"
Cohesion: 0.08
Nodes (30): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+22 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_magical.py"
Cohesion: 0.12
Nodes (22): apply_beast(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+14 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 77 - "AreaSaveAction"
Cohesion: 0.12
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AreaSaveAction, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 78 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+9 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (25): __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), log_line(), sample(), ActionType (+17 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+9 more)

### Community 81 - "_RngFalla"
Cohesion: 0.16
Nodes (18): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "consumir_marcas"
Cohesion: 0.19
Nodes (18): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+10 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (44): EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake(), _data(), _duelo(), _load() (+36 more)

### Community 85 - "ability_check"
Cohesion: 0.06
Nodes (25): _clean(), normalize_skill(), skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+17 more)

### Community 86 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 87 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 90 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 93 - "Any"
Cohesion: 0.11
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (32): Abilities, _tag_modificadores(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate() (+24 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _sombra() (+3 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (28): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+20 more)

### Community 97 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (38): Paquetes con fachada, ability_mod(), _avisar_ganchos_de_turno(), Attach, desenganchar(), intentar_desenganche(), CallTheHuntBonus, FighterFeatures (+30 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (4): BarbarianFeatures, abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "loader.py"
Cohesion: 0.06
Nodes (29): doblar_dados(), parse_attach_effects(), parse_range_type(), _resistencia_legendaria(), _apply_enlarged_damage(), _build_traits(), _extract_multiattack_alternatives(), _norm_name() (+21 more)

### Community 100 - "apply_psi_warrior"
Cohesion: 0.10
Nodes (10): psionic_die_sides(), apply_psi_warrior(), _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+2 more)

### Community 101 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (27): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+19 more)

### Community 102 - "apply_save_damage"
Cohesion: 0.10
Nodes (13): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion() (+5 more)

### Community 103 - "_con_estilo"
Cohesion: 0.24
Nodes (15): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_rng_no_actúa() (+7 more)

### Community 104 - "CunningHideAction"
Cohesion: 0.19
Nodes (5): CunningHideAction, SteadyAimAction, _rasgo(), Cómo añadir una subclase, Rogue / Pícaro (PHB 2024)

### Community 105 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 106 - "D20Result"
Cohesion: 0.12
Nodes (22): D20Result, test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20(), test_el_motor_decide_y_gasta_el_dado_en_el_ataque(), test_parry_no_actua_cuando_el_battle_master_es_el_atacante(), test_parry_no_se_consulta_si_el_ataque_falla() (+14 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.09
Nodes (49): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), _fallos(), _forma(), _guarda_con() (+41 more)

### Community 109 - "test_sneak_attack.py"
Cohesion: 0.35
Nodes (12): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.19
Nodes (9): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 112 - "attack_roll"
Cohesion: 0.13
Nodes (23): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+15 more)

### Community 113 - "test_enlarge.py"
Cohesion: 0.23
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+8 more)

### Community 114 - "Attack"
Cohesion: 0.06
Nodes (43): rage_damage(), AttackRange, Attack, apply_world_tree(), test_alma_bestial_flag_magical_existe(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+35 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (51): maneuvers_known_count(), _reducir_dano_recibido(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+43 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (77): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+69 more)

### Community 121 - "ActionUsage"
Cohesion: 0.10
Nodes (23): ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 123 - "attack_modifiers"
Cohesion: 0.08
Nodes (50): attack_modifiers(), pj_con_espada(), pj_guerrero_sin_arma(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+42 more)

### Community 126 - "_invocada"
Cohesion: 0.15
Nodes (16): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+8 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "al_acertar"
Cohesion: 0.30
Nodes (7): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), test_sin_maestria_no_se_consume_rng_ni_se_resuelve()

### Community 132 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 136 - "_fighter"
Cohesion: 0.10
Nodes (39): second_wind_uses(), _action_surge(), _check_fallada(), _fighter(), _mods(), _objetivo(), _save_fallada(), _saving_nueva() (+31 more)

### Community 137 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 138 - "apply_rune_knight"
Cohesion: 0.08
Nodes (17): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+9 more)

### Community 139 - "apply_class"
Cohesion: 0.05
Nodes (45): apply_ancestral_guardian(), apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_storm_herald(), StormAuraAction (+37 more)

### Community 140 - "_habilitar_armas_naturales"
Cohesion: 0.29
Nodes (4): _clamp(), extra_attacks_for(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "run_combat"
Cohesion: 0.15
Nodes (18): run_combat(), pj_lair(), _dragon(), _orden_con(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida() (+10 more)

### Community 147 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 150 - "apply_inquisitive"
Cohesion: 0.13
Nodes (20): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+12 more)

### Community 162 - "test_divine_fury_no_se_paga_en_fallo_de_ataque"
Cohesion: 0.25
Nodes (5): espia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_no_se_paga_en_fallo_de_ataque(), test_forma_se_vuelve_a_ofrecer_si_dice_que_no()

### Community 163 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 164 - "furia_de"
Cohesion: 0.40
Nodes (6): barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar()

### Community 168 - "_firmas"
Cohesion: 0.40
Nodes (5): test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_apply_class_battlerager_equivalente_a_los_apply_suelto(), test_apply_class_sin_subclase_equivalente_a_apply_barbarian(), _firmas()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_berserker.py`, `test_wild_magic.py`, `test_wild_heart.py`, `helpers/__init__.py`, `build_spell_actions`, `_fighter`, `roll_initiative`, `apply_rune_knight`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `run_combat`, `roll_modifiers.py`, `RollMode`, `test_races.py`, `_atacado`, `_mon`, `_ctx`, `apply_inquisitive`, `load_monster`, `apply_condition`, `RngExplota`, `test_death.py`, `test_attach.py`, `test_divine_fury_no_se_paga_en_fallo_de_ataque`, `_cavalier`, `_firmas`, `test_psi_warrior.py`, `encounter.py`, `test_parry.py`, `TelekineticMasterAction`, `begin_turn`, `test_magic_resistance.py`, `test_cavalier.py`, `test_beast.py`, `pj_picaro`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `test_multiattack.py`, `apply_eldritch_knight`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `test_magical.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `AtaqueSustituido`, `dnd_sim/__init__.py`, `apply_psi_warrior`, `test_superior_invisibility.py`, `_con_estilo`, `test_undead_fortitude.py`, `test_zealot.py`, `Spellcasting`, `attack_roll`, `test_enlarge.py`, `Attack`, `test_martial_advantage.py`, `test_battle_master.py`, `Monster`, `attack_modifiers`, `_invocada`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.06031746031746032 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `spell_parser.py`, `test_berserker.py`, `pick`, `al_acertar`, `test_wild_heart.py`, `RogueFeatures`, `inflict_damage`, `test_spells.py`, `roll_modifiers.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `.alive`, `RollMode`, `test_inquisitive_fighting.py`, `_mon`, `_ctx`, `apply_condition`, `test_attach.py`, `_pj`, `apply_assassin`, `test_mastery.py`, `test_psi_warrior.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `apply_concentration`, `test_magic_resistance.py`, `test_cavalier.py`, `test_devious_strikes.py`, `test_beast.py`, `pj_picaro`, `test_champion.py`, `test_loader_actions.py`, `test_lair.py`, `WildHeartFeatures`, `ctx_runas`, `test_assassin_envenom.py`, `ConditionTracker`, `ActionType`, `PsiBulwarkAction`, `_RngFalla`, `consumir_marcas`, `test_checks_escapes.py`, `ability_check`, `_ataque_carga`, `BerserkerFeatures`, `test_assassin_primera_ronda.py`, `Abilities`, `test_assassin_death_strike.py`, `dnd_sim/__init__.py`, `BarbarianFeatures`, `loader.py`, `apply_psi_warrior`, `test_superior_invisibility.py`, `CunningHideAction`, `test_sneak_attack.py`, `Spellcasting`, `attack_roll`, `test_enlarge.py`, `Attack`, `test_battle_master.py`, `Monster`, `attack_modifiers`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08019323671497584 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `ARCHITECTURE.md`, `build_spell_actions`, `helpers/__init__.py`, `inflict_damage`, `roll_initiative`, `_fighter`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `run_combat`, `RollMode`, `dorado.py`, `_atacado`, `test_inquisitive_fighting.py`, `_mon`, `apply_inquisitive`, `apply_condition`, `load_monster`, `_ctx`, `RngExplota`, `test_death.py`, `test_attach.py`, `_pj`, `test_mastery.py`, `test_psi_warrior.py`, `._anadir_acciones_de_rasgos`, `TelekineticMasterAction`, `test_parry.py`, `test_magic_resistance.py`, `test_cavalier.py`, `test_devious_strikes.py`, `test_beast.py`, `pj_picaro`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `ctx_runas`, `test_magical.py`, `test_assassin_envenom.py`, `PsiBulwarkAction`, `_RngFalla`, `consumir_marcas`, `test_checks_escapes.py`, `_ataque_carga`, `_parchea_ataque`, `AtaqueSustituido`, `test_assassin_primera_ronda.py`, `Abilities`, `test_assassin_death_strike.py`, `dnd_sim/__init__.py`, `loader.py`, `test_superior_invisibility.py`, `test_undead_fortitude.py`, `test_sneak_attack.py`, `attack_roll`, `test_enlarge.py`, `test_martial_advantage.py`, `test_battle_master.py`, `attack_modifiers`, `_invocada`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 348 files · ~306,251 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5777 nodes · 21852 edges · 185 communities (143 shown, 42 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3271 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0712be92`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- AttackRange
- begin_turn
- RuneKnightFeatures
- BattleMasterFeatures
- test_ancestral_guardian.py
- rogue/features.py
- apply_soulknife
- apply_inquisitive
- test_lair.py
- SwashbucklerFeatures
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- test_inquisitive_fighting.py
- main.py
- test_samurai.py
- test_wild_magic.py
- test_zealot.py
- RngMax
- test_phantom_tokens.py
- _pj
- test_swashbuckler_master_duelist.py
- load_monster
- test_attach.py
- test_cavalier.py
- test_area.py
- test_spells.py
- fighter.py
- pj_picaro
- _ataque_carga
- _trait
- test_conditions.py
- puntos.py
- test_wild_heart.py
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- _mon
- Any
- test_parry.py
- TelekineticMasterAction
- test_swashbuckler_rakish.py
- apply_class
- test_sustituir_ataque.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- attack_modifiers
- test_beast.py
- test_extra_damage.py
- roll_modifiers.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- test_rune_knight.py
- saving_throw
- ctx_runas
- attempt_escapes
- test_death.py
- argparse
- roll_initiative
- apply_fighter
- test_assassin_death_strike.py
- test_battle_master.py
- valid_targets
- test_giant.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- BeastFeatures
- run_combat
- random
- CheckResult
- capas.py
- verificar.py
- _ctx
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- test_soulknife_homing.py
- Attack
- test_phantom_ghost_walk.py
- ActionUsage
- _con_estilo
- test_scout_ambush_master.py
- Abilities
- barbarian/__init__.py
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- pick
- test_mastery.py
- _marcado
- apply_eldritch_knight
- _hooks
- eldritch_knight_prepared
- parse_escape
- DnD Sim
- AttachOnHitEffect
- DamageRecorder
- test_inquisitive_eye_for_weakness.py
- test_azer.py
- test_martial_advantage.py
- hooks
- Condition
- psionic_dice_count
- __dir__
- Monster
- rules/classes/__init__.py
- test_assassin_primera_ronda.py
- __getattr__
- preparar_hechizos
- dnd_sim/__init__.py
- test_pack_tactics.py
- test_phantom_deaths_friend.py
- inflict_damage
- AGENTS.md — DnDBalancer / dnd_sim
- MultiattackAction
- ZealotFeatures
- psionic_die_sides
- Combatant
- test_assassin_iniciativa.py
- test_mastermind_misdirection.py
- test_arquitectura.py
- test_world_tree.py
- apply_phantom
- apply_cavalier
- BerserkerFeatures
- test_traits.py
- SoulknifeFeatures
- traits/__init__.py
- test_soulknife_veil.py
- _de
- test_superior_invisibility.py
- combatant.py
- aplicar_lanzamiento
- _especial
- TODO — DnDBalancer / dnd_sim
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- ARCHITECTURE.md
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- .alive
- ctx_recursos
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
- `Tokens of the Departed (9)` --references--> `pick()`  [INFERRED]
  docs/clases/phantom.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (185 total, 42 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.08
Nodes (19): skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), ctx_skills(), _SoloMod, test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono() (+11 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "begin_turn"
Cohesion: 0.27
Nodes (13): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.10
Nodes (4): _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), _trait()

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "rogue/features.py"
Cohesion: 0.04
Nodes (22): normalize_tool(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, apply_assassin(), AssassinFeatures, _ve_al_atacante() (+14 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.11
Nodes (25): apply_soulknife(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre() (+17 more)

### Community 9 - "apply_inquisitive"
Cohesion: 0.10
Nodes (10): apply_inquisitive(), _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro(), test_inquisitive_exige_nivel_3(), test_inquisitive_no_cambia_las_acciones_del_assassin() (+2 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (34): lair_phase(), LairAction, LegendaryState, _presupuesto(), MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (24): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), ctx_basico(), _mon() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+48 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (24): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), _registrar_mago_falso(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles() (+16 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (39): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 16 - "test_inquisitive_fighting.py"
Cohesion: 0.21
Nodes (16): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja(), test_la_marca_no_anula_la_desventaja() (+8 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (25): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+17 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.06
Nodes (46): fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, _capturador(), _contador_pick(), _enemigo(), _samurai(), _si() (+38 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (33): SaveResult, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+25 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.07
Nodes (57): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), espia(), _fallos(), _forma() (+49 more)

### Community 21 - "RngMax"
Cohesion: 0.17
Nodes (17): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+9 more)

### Community 22 - "test_phantom_tokens.py"
Cohesion: 0.26
Nodes (12): _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket(), test_tokens_puede_rechazar_el_trinket_sin_gastar_la_reaccion() (+4 more)

### Community 23 - "_pj"
Cohesion: 0.05
Nodes (79): ability_check_bonus(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+71 more)

### Community 24 - "test_swashbuckler_master_duelist.py"
Cohesion: 0.24
Nodes (16): _atk(), _decidir(), _preparar(), test_master_duelist_gasta_el_uso_aunque_vuelva_a_fallar(), test_master_duelist_la_ventaja_se_cancela_con_desventaja(), _d20(), test_master_duelist_no_existe_antes_del_nivel_17(), test_master_duelist_no_se_ofrece_si_el_ataque_ya_impacto() (+8 more)

### Community 25 - "load_monster"
Cohesion: 0.07
Nodes (34): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+26 more)

### Community 26 - "test_attach.py"
Cohesion: 0.18
Nodes (28): desenganchar(), enganchador_de(), intentar_desenganche(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.12
Nodes (38): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+30 more)

### Community 28 - "test_area.py"
Cohesion: 0.20
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 29 - "test_spells.py"
Cohesion: 0.05
Nodes (92): Paquetes con fachada, _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel() (+84 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (84): apply_rogue(), _validar_habilidades(), apply_swashbuckler(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba() (+76 more)

### Community 32 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 33 - "_trait"
Cohesion: 0.13
Nodes (38): _check_fallada(), _fighter(), _mods(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+30 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.11
Nodes (39): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+31 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (34): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia() (+26 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.13
Nodes (11): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells() (+3 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.07
Nodes (21): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+13 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "_mon"
Cohesion: 0.08
Nodes (43): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+35 more)

### Community 43 - "Any"
Cohesion: 0.14
Nodes (8): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _retribucion(), _sombra()

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.23
Nodes (13): _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura(), test_a_solas_sin_otras_criaturas_no_consume_rng(), test_con_aliado_capaz_no_se_evalua_rakish(), test_con_ventaja_no_se_evalua_rakish(), test_rakish_activa_sneak_a_solas_en_el_ataque() (+5 more)

### Community 47 - "apply_class"
Cohesion: 0.09
Nodes (27): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_class_equivalente_a_apply_battle_master(), test_apply_class_equivalente_a_apply_cavalier(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3() (+19 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.18
Nodes (9): _prueba(), _sal(), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (30): save_modifiers(), ctx_quieto(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_condition_action_de_hechizo_pasa_magical() (+22 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (85): FormOfTheBeast, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+77 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (18): check_modifiers(), _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), modificar_prueba(), _modificar_tirada() (+10 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (39): heroic_rally_amount(), apply_champion(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+31 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.29
Nodes (13): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+5 more)

### Community 63 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.22
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 64 - "MastermindFeatures"
Cohesion: 0.05
Nodes (20): MastermindFeatures, MasterOfTacticsAction, aliados_capaces(), _condicion_posicional(), DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3) (+12 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.04
Nodes (86): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _accion_storm(), _escudo_partida(), _fuego(), _invocada() (+78 more)

### Community 66 - "saving_throw"
Cohesion: 0.04
Nodes (30): _apply_condition_riders(), _log_target(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado() (+22 more)

### Community 67 - "ctx_runas"
Cohesion: 0.07
Nodes (28): giants_might_uses(), GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+20 more)

### Community 68 - "attempt_escapes"
Cohesion: 0.21
Nodes (6): _as_condition(), attempt_escapes(), _contar(), _label(), _queda_accion(), remove_conditions_ended_by_damage()

### Community 69 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 71 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 72 - "apply_fighter"
Cohesion: 0.08
Nodes (33): apply_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+25 more)

### Community 73 - "test_assassin_death_strike.py"
Cohesion: 0.30
Nodes (12): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+4 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (111): maneuvers_known_count(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+103 more)

### Community 75 - "valid_targets"
Cohesion: 0.06
Nodes (27): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar() (+19 more)

### Community 76 - "test_giant.py"
Cohesion: 0.08
Nodes (22): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+14 more)

### Community 77 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 79 - "run_combat"
Cohesion: 0.14
Nodes (25): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+17 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "CheckResult"
Cohesion: 0.18
Nodes (7): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), _check_fijo(), _fake()

### Community 82 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 83 - "verificar.py"
Cohesion: 0.40
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 84 - "_ctx"
Cohesion: 0.06
Nodes (81): ability_check(), apply_condition(), EscapeCheck, _ctx(), ctx_5(), pj_guerrero500(), _ghoul(), _InmuneMientrasActivo (+73 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.16
Nodes (23): PanacheAction, _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler(), test_panache_empate_falla_por_la_cd_del_otro_mas_uno(), test_panache_es_una_accion_principal_al_nivel_9() (+15 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 88 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 89 - "Attack"
Cohesion: 0.08
Nodes (49): D20Result, RollMode, attack_roll(), Attack, _nuevo_ataque(), Psychic Blades (3), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+41 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionUsage"
Cohesion: 0.13
Nodes (15): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_media_de_turnos_hasta_recargar() (+7 more)

### Community 92 - "_con_estilo"
Cohesion: 0.22
Nodes (16): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+8 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.08
Nodes (36): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+28 more)

### Community 95 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (13): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, NaturalWeapon, apply_storm_herald(), StormAuraAction, apply_wild_magic(), WildMagicFeatures (+5 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.07
Nodes (55): _save(), _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno() (+47 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "loader.py"
Cohesion: 0.02
Nodes (73): normalize_ability(), doblar_dados(), is_area_action(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds() (+65 more)

### Community 100 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "pick"
Cohesion: 0.03
Nodes (29): roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), pick(), sample() (+21 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), _log(), maestria_de(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 104 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 105 - "apply_eldritch_knight"
Cohesion: 0.36
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 106 - "_hooks"
Cohesion: 0.31
Nodes (4): _avisar_muerte(), _hooks(), _mark_dead_if_down(), _salvar_a_cero()

### Community 107 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 109 - "parse_escape"
Cohesion: 0.29
Nodes (5): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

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
Nodes (20): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino() (+12 more)

### Community 117 - "Condition"
Cohesion: 0.09
Nodes (42): _condicion_bloqueada(), Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+34 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (81): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+73 more)

### Community 121 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (23): SubclassDef, ChampionFeatures, EldritchKnightFeatures, InquisitiveFeatures, InsightfulFightingAction, PhantomFeatures, apply_scout(), ScoutFeatures (+15 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 124 - "preparar_hechizos"
Cohesion: 0.16
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 125 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (33): _check_fields(), _construir(), _error(), load_lair(), ActionType, actor_is_alive(), CombatContext, _log() (+25 more)

### Community 127 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "inflict_damage"
Cohesion: 0.12
Nodes (20): _absorber_pv_temporales(), inflict_damage(), _notify_damage_dealt(), _notify_damage_taken(), test_inflict_damage_absorbe_antes_que_los_pv(), test_inflict_damage_temporales_de_reposo(), test_temporales_no_dejan_a_cero(), test_sin_subclase_el_dano_no_consulta_ataques_especiales() (+12 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "MultiattackAction"
Cohesion: 0.12
Nodes (7): _en_accion_de_ataque(), _living_enemies(), MultiattackAction, _sustituir_ataque_por_hechizo(), WeaponAttackAction, _habilitar_armas_naturales(), Eldritch Knight (PHB 2024)

### Community 132 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 134 - "Combatant"
Cohesion: 0.09
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _avisar_ganchos_de_turno() (+2 more)

### Community 135 - "test_assassin_iniciativa.py"
Cohesion: 0.14
Nodes (6): d20(), Champion (PHB 2024), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 136 - "test_mastermind_misdirection.py"
Cohesion: 0.12
Nodes (28): apply_mastermind(), Master of Intrigue (3), _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick() (+20 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "test_world_tree.py"
Cohesion: 0.07
Nodes (33): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+25 more)

### Community 140 - "apply_phantom"
Cohesion: 0.04
Nodes (40): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+32 more)

### Community 141 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 142 - "BerserkerFeatures"
Cohesion: 0.09
Nodes (11): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), _armas_melee_de(), BerserkerFeatures, test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb() (+3 more)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (30): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+22 more)

### Community 144 - "SoulknifeFeatures"
Cohesion: 0.09
Nodes (15): _es_hoja_psiquica(), SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3() (+7 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.04
Nodes (13): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, MartialAdvantage, PackTactics, SuperiorInvisibility (+5 more)

### Community 147 - "test_soulknife_veil.py"
Cohesion: 0.11
Nodes (25): PsychicVeilAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3) (+17 more)

### Community 148 - "_de"
Cohesion: 0.08
Nodes (9): _contexto(), _de(), _orden_tamano(), SecondWindAction, _rasgo(), CunningHideAction, SteadyAimAction, _rasgo() (+1 more)

### Community 150 - "test_superior_invisibility.py"
Cohesion: 0.12
Nodes (18): _declara_uso(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), _accion() (+10 more)

### Community 151 - "combatant.py"
Cohesion: 0.06
Nodes (9): ability_mod(), _clean(), normalize_skill(), skill_ability(), CombatantType, ConditionTracker, _liberar_turno_extra(), _mitigacion_de_otros() (+1 more)

### Community 154 - "aplicar_lanzamiento"
Cohesion: 0.09
Nodes (20): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6() (+12 more)

### Community 155 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 156 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.13
Nodes (11): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+3 more)

### Community 160 - "ARCHITECTURE.md"
Cohesion: 0.07
Nodes (12): CombatState, Psi Warrior (PHB 2024), Samurai (XGE), Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything) (+4 more)

### Community 162 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.20
Nodes (9): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Wails from the Grave (3) (+1 more)

### Community 166 - ".alive"
Cohesion: 0.06
Nodes (9): _objetivos_impel(), _aliados_heridos(), _en_10_pies(), _armas_melee_de(), CavalierFeatures, _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), romper_panache() (+1 more)

### Community 173 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

## Knowledge Gaps
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_skills.py`, `AttackRange`, `RuneKnightFeatures`, `BattleMasterFeatures`, `Combatant`, `rogue/features.py`, `test_lair.py`, `test_world_tree.py`, `SwashbucklerFeatures`, `test_utility.py`, `BerserkerFeatures`, `test_eldritch_knight.py`, `SoulknifeFeatures`, `test_inquisitive_fighting.py`, `test_samurai.py`, `test_soulknife_veil.py`, `_de`, `traits/__init__.py`, `test_legendary.py`, `combatant.py`, `test_superior_invisibility.py`, `test_attach.py`, `test_cavalier.py`, `test_spells.py`, `pj_picaro`, `_ataque_carga`, `test_conditions.py`, `test_wild_heart.py`, `ArcaneArcherFeatures`, `.alive`, `_mon`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `BarbarianFeatures`, `attack_modifiers`, `test_beast.py`, `roll_modifiers.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `saving_throw`, `ctx_runas`, `attempt_escapes`, `test_hechizos_pj.py`, `test_assassin_death_strike.py`, `test_battle_master.py`, `test_giant.py`, `test_traits.py`, `CheckResult`, `_ctx`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `Abilities`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `loader.py`, `pick`, `test_mastery.py`, `_marcado`, `AttachOnHitEffect`, `hooks`, `psionic_dice_count`, `Monster`, `rules/classes/__init__.py`, `test_assassin_primera_ronda.py`, `dnd_sim/__init__.py`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07956989247311828 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_skills.py`, `inflict_damage`, `AttackRange`, `begin_turn`, `test_ancestral_guardian.py`, `apply_inquisitive`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `apply_cavalier`, `BerserkerFeatures`, `test_eldritch_knight.py`, `test_legendary.py`, `test_traits.py`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `test_superior_invisibility.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `test_area.py`, `test_spells.py`, `pj_picaro`, `_trait`, `test_conditions.py`, `test_wild_heart.py`, `_revienta`, `_mon`, `test_parry.py`, `TelekineticMasterAction`, `apply_class`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `test_beast.py`, `test_extra_damage.py`, `roll_modifiers.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `roll_initiative`, `apply_fighter`, `test_battle_master.py`, `valid_targets`, `test_giant.py`, `run_combat`, `random`, `_ctx`, `test_backgrounds.py`, `PsiBulwarkAction`, `Attack`, `_con_estilo`, `barbarian/__init__.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `apply_eldritch_knight`, `test_azer.py`, `test_martial_advantage.py`, `Condition`, `Monster`, `dnd_sim/__init__.py`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.07885304659498207 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `pick` to `ZealotFeatures`, `BattleMasterFeatures`, `test_ancestral_guardian.py`, `RuneKnightFeatures`, `rogue/features.py`, `.on_rage_end`, `test_world_tree.py`, `SwashbucklerFeatures`, `BerserkerFeatures`, `test_traits.py`, `SoulknifeFeatures`, `.reduce_damage_to_allies`, `test_samurai.py`, `traits/__init__.py`, `.extra_attack_damage`, `test_superior_invisibility.py`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `test_spells.py`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `ArcaneArcherFeatures`, `.alive`, `.after_failed_check`, `.blocks_condition`, `.modify_check_modifiers`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.on_turn_start`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `.on_creature_death`, `.extra_actions`, `BarbarianFeatures`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.reset`, `.modify_incoming_damage`, `test_sustituir_ataque.py`, `MastermindFeatures`, `saving_throw`, `test_giant.py`, `BeastFeatures`, `_ctx`, `barbarian/__init__.py`, `WildHeartFeatures`, `loader.py`, `Any`, `rules/classes/__init__.py`, `dnd_sim/__init__.py`, `.on_rage_start`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
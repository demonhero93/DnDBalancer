# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 346 files · ~303,713 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5713 nodes · 21579 edges · 192 communities (146 shown, 46 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3241 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3f704354`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- begin_turn
- AttackRange
- test_condition_immunities.py
- dnd_sim/__init__.py
- BattleMasterFeatures
- test_ancestral_guardian.py
- RogueFeatures
- apply_soulknife
- test_spells.py
- test_lair.py
- apply_rune_knight
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- test_wild_magic.py
- test_zealot.py
- RngMax
- apply_phantom
- _pj
- test_magical.py
- load_monster
- test_attach.py
- test_cavalier.py
- test_area.py
- spell_parser.py
- fighter.py
- pj_picaro
- apply_cavalier
- _trait
- apply_condition
- puntos.py
- _mon
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- test_storm_herald.py
- _commanda
- test_parry.py
- TelekineticMasterAction
- apply_swashbuckler
- apply_class
- test_sustituir_ataque.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- test_swashbuckler_rakish.py
- _ctx
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- UsageKind
- MultiattackAction
- MastermindFeatures
- test_rune_knight.py
- StormHeraldFeatures
- ctx_runas
- legendary.py
- test_death.py
- WorldTreeFeatures
- attack_modifiers
- apply_fighter
- attack_roll
- test_battle_master.py
- argparse
- helpers/__init__.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- BeastFeatures
- test_multiattack.py
- random
- normalize_skill
- test_cunning_strike.py
- GiantFeatures
- test_checks_escapes.py
- InquisitiveFeatures
- Any
- PsiBulwarkAction
- test_soulknife_homing.py
- Attack
- test_phantom_ghost_walk.py
- run_combat
- _con_estilo
- test_scout_ambush_master.py
- Abilities
- WildMagicFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- inflict_damage
- test_mastery.py
- _marcado
- test_soulknife_knack.py
- al_acertar
- apply_eldritch_knight
- test_enlarge.py
- RuneInvokeAction
- DnD Sim
- roll_modifiers.py
- BattleragerFeatures
- apply_inquisitive
- test_azer.py
- test_martial_advantage.py
- Combatant
- Condition
- psionic_dice_count
- verificar.py
- Monster
- rules/classes/__init__.py
- test_assassin_primera_ronda.py
- Regeneration
- test_hechizos_pj.py
- Spellcasting
- test_assassin_envenom.py
- test_pack_tactics.py
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- ActionType
- resolve_attack_range
- psionic_die_sides
- test_assassin_death_strike.py
- .on_turn_start
- apply_mastermind
- test_arquitectura.py
- CombatState
- test_world_tree.py
- test_phantom_tokens.py
- test_devious_strikes.py
- test_traits.py
- test_soulknife_veil.py
- Receta para añadir una subclase del Rogue
- DamageTransfer
- Soulknife (Pícaro, PHB 2024)
- pick
- parse_escape
- TurnResources
- ConditionTracker
- build_spell_actions
- estado.py
- aplicar_lanzamiento
- Arquitectura de `dnd_sim`
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _RngSiFalla
- Scout (Pícaro, Xanathar's Guide to Everything)
- _RngSinLlamadas
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- _RngNo
- capas.py
- ClassDef
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 285 edges
4. `Condition` - 284 edges
5. `Attack` - 272 edges
6. `attack_roll()` - 228 edges
7. `apply_condition()` - 228 edges
8. `AttackRange` - 220 edges
9. `pj_picaro()` - 199 edges
10. `apply_rogue()` - 193 edges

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

## Communities (192 total, 46 thin omitted)

### Community 1 - "begin_turn"
Cohesion: 0.25
Nodes (14): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (16): _auto_condition_effects(), ConditionEffect, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 4 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (31): d20(), roll_d20(), skill_ability(), Attach, desenganchar(), intentar_desenganche(), _ya_cegado_por(), _en_5_pies() (+23 more)

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.06
Nodes (9): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, aliados_capaces(), _condicion_posicional(), Rend Mind (17) (+1 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.11
Nodes (25): apply_soulknife(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre() (+17 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (44): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+36 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (36): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+28 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.07
Nodes (25): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego() (+17 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (25): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+48 more)

### Community 14 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.12
Nodes (31): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+23 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (33): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+25 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (72): FormOfTheBeast, NaturalWeapon, apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures (+64 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "apply_phantom"
Cohesion: 0.06
Nodes (17): wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), GhostWalkAction, Ghost Walk (13), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto() (+9 more)

### Community 23 - "_pj"
Cohesion: 0.05
Nodes (80): ability_check_bonus(), apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+72 more)

### Community 24 - "test_magical.py"
Cohesion: 0.16
Nodes (16): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_las_variantes_de_materiales_siguen_con_aviso() (+8 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (22): _armor_class_value(), load_monster(), test_integracion_grupo_de_tres_pjs(), test_integracion_un_pj_beast_contra_monstruo(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+14 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.09
Nodes (52): _accion_marca(), _bajo_ataque(), _cargar_main(), _defiende(), _especial(), _parchea_ataque(), _parchea_warding(), _pick_sin_decision() (+44 more)

### Community 28 - "test_area.py"
Cohesion: 0.26
Nodes (20): AreaTargeting, select_area_targets(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), test_cada_pj_es_elegido_aproximadamente_el_62_5_por_ciento() (+12 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (28): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+20 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (65): apply_rogue(), CheckModifiers, _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+57 more)

### Community 32 - "apply_cavalier"
Cohesion: 0.08
Nodes (24): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _ataque_carga(), _carga(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3() (+16 more)

### Community 33 - "_trait"
Cohesion: 0.12
Nodes (44): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno() (+36 more)

### Community 34 - "apply_condition"
Cohesion: 0.08
Nodes (55): apply_condition(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+47 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.09
Nodes (46): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+38 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+9 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "test_storm_herald.py"
Cohesion: 0.10
Nodes (27): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+19 more)

### Community 43 - "_commanda"
Cohesion: 0.16
Nodes (18): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+10 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "apply_swashbuckler"
Cohesion: 0.10
Nodes (17): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones(), test_rakish_audacity_no_existe_antes_del_nivel_3(), _rasgo(), test_apply_class_swashbuckler_equivale_a_apply_swashbuckler(), test_bono_de_iniciativa_rakish_audacity() (+9 more)

### Community 47 - "apply_class"
Cohesion: 0.08
Nodes (27): apply_class(), normalize_class_name(), _params_de(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_registra_world_tree(), test_arcane_archer_requiere_nivel_3() (+19 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (37): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota() (+29 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (58): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+50 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.06
Nodes (26): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra() (+18 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (47): apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error() (+39 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_races.py"
Cohesion: 0.06
Nodes (37): Background, Race, load_background(), parse_background(), load_race(), parse_race(), _spells_from_description(), test_apply_background_añade_las_competencias() (+29 more)

### Community 62 - "UsageKind"
Cohesion: 0.17
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.21
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (45): modificar_prueba(), modificar_salvacion(), _modificar_tirada(), _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20() (+37 more)

### Community 66 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 67 - "ctx_runas"
Cohesion: 0.09
Nodes (27): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 68 - "legendary.py"
Cohesion: 0.15
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto()

### Community 69 - "test_death.py"
Cohesion: 0.16
Nodes (16): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+8 more)

### Community 70 - "WorldTreeFeatures"
Cohesion: 0.23
Nodes (3): _aliados_heridos(), _en_10_pies(), WorldTreeFeatures

### Community 71 - "attack_modifiers"
Cohesion: 0.32
Nodes (14): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+6 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (37): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+29 more)

### Community 73 - "attack_roll"
Cohesion: 0.10
Nodes (22): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_fire_rune_guards_sin_rng_y_pick_no(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+14 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (94): roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _conoce_sweeping() (+86 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (30): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+22 more)

### Community 77 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "normalize_skill"
Cohesion: 0.07
Nodes (6): _clean(), normalize_skill(), _skill_name(), _trait_skills(), _validar_habilidades(), _es_hoja_psiquica()

### Community 82 - "test_cunning_strike.py"
Cohesion: 0.20
Nodes (14): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+6 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.13
Nodes (36): ability_check(), EscapeCheck, ctx_5(), pj_guerrero500(), _data(), _load(), test_con_dos_caracteristicas_se_elige_una_al_azar(), test_con_una_sola_caracteristica_no_consume_rng() (+28 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.19
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 88 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 89 - "Attack"
Cohesion: 0.09
Nodes (39): maneuvers_known_count(), D20Result, RollMode, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling() (+31 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "run_combat"
Cohesion: 0.08
Nodes (24): run_combat(), _summarize_damage(), ActionUsage, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 92 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (33): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+25 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (10): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), WildMagicFeatures, test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb() (+2 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.28
Nodes (18): _golpe(), _instancia(), _opciones(), _preparar(), test_los_hooks_ordenan_cunning_strike_antes_que_rend_mind(), test_rend_mind_gasta_el_recurso_aunque_la_salvacion_lo_evite(), test_rend_mind_gasta_el_uso_gratuito_y_aturde(), test_rend_mind_gasta_tres_dados_si_no_queda_uso() (+10 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "loader.py"
Cohesion: 0.03
Nodes (63): ability_mod(), normalize_ability(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects() (+55 more)

### Community 100 - "dorado.py"
Cohesion: 0.14
Nodes (11): load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "inflict_damage"
Cohesion: 0.03
Nodes (60): normalize_tool(), __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus() (+52 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.27
Nodes (18): ctx_mastery(), _arma(), _atacante(), _hab(), _objetivo(), test_el_motor_invoca_topple_al_acertar(), test_graze_aplica_el_modificador_de_caracteristica_al_fallar(), test_graze_sin_modificador_positivo_no_hace_dano() (+10 more)

### Community 104 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 105 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 106 - "al_acertar"
Cohesion: 0.21
Nodes (8): _efectos_tras_tirada(), _trigger_after_attack_roll(), al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria()

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.11
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 108 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 109 - "RuneInvokeAction"
Cohesion: 0.36
Nodes (5): RuneInvokeAction, test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_rune_invoke_no_elegible_sin_accion_sin_usos_y_sin_runas(), test_una_invocacion_por_runa_aunque_en_nivel_15_haya_dos_usos()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (22): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+14 more)

### Community 113 - "apply_inquisitive"
Cohesion: 0.13
Nodes (21): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+13 more)

### Community 114 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "Combatant"
Cohesion: 0.03
Nodes (34): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino() (+26 more)

### Community 117 - "Condition"
Cohesion: 0.16
Nodes (26): _parse_condition_immunities(), Condition, pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar() (+18 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+74 more)

### Community 121 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (28): apply_assassin(), AssassinFeatures, PhantomFeatures, apply_scout(), ScoutFeatures, SoulknifeFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+20 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.13
Nodes (21): CombatResult, _EstadoCombate, _luchar(), _procesar_turnos_extra(), _resultado(), _run_combat(), _turno(), _golpe_forzado() (+13 more)

### Community 123 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (25): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _lista() (+17 more)

### Community 125 - "Spellcasting"
Cohesion: 0.14
Nodes (11): parse_spellcasting(), _accion_ataque(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+3 more)

### Community 126 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 127 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.09
Nodes (23): _declara_uso(), _entradas(), parse_traits(), _prueba(), _sal(), pj(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd() (+15 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "ActionType"
Cohesion: 0.03
Nodes (53): _objetivo_enganche(), valid_targets(), _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), build_save_action() (+45 more)

### Community 132 - "resolve_attack_range"
Cohesion: 0.31
Nodes (9): resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia() (+1 more)

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 134 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 136 - "apply_mastermind"
Cohesion: 0.12
Nodes (23): apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything) (+15 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "test_world_tree.py"
Cohesion: 0.08
Nodes (30): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo() (+22 more)

### Community 140 - "test_phantom_tokens.py"
Cohesion: 0.07
Nodes (29): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses() (+21 more)

### Community 142 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 144 - "test_soulknife_veil.py"
Cohesion: 0.24
Nodes (13): PsychicVeilAction, _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse(), test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible() (+5 more)

### Community 145 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.22
Nodes (8): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 147 - "Soulknife (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3), Psychic Blades (3) (+3 more)

### Community 148 - "pick"
Cohesion: 0.03
Nodes (29): pick(), _extract(), first_target_policy(), random_policy(), _armas_melee_de(), BerserkerFeatures, StormAuraAction, _furia_de() (+21 more)

### Community 149 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 150 - "TurnResources"
Cohesion: 0.20
Nodes (12): TurnResources, test_cola_baja_la_tasa_efectiva(), simular(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse() (+4 more)

### Community 152 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 153 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 154 - "aplicar_lanzamiento"
Cohesion: 0.07
Nodes (21): SpellcastingDef, SubclassDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+13 more)

### Community 155 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 160 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 162 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 176 - "ClassDef"
Cohesion: 0.16
Nodes (15): ClassDef, register_class(), test_subclase_de_otra_clase_da_value_error(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso() (+7 more)

## Knowledge Gaps
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `begin_turn`, `AttackRange`, `ActionType`, `test_condition_immunities.py`, `resolve_attack_range`, `test_ancestral_guardian.py`, `test_relentless.py`, `test_spells.py`, `test_lair.py`, `test_world_tree.py`, `apply_rune_knight`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `TurnResources`, `test_magical.py`, `load_monster`, `build_spell_actions`, `test_cavalier.py`, `test_area.py`, `test_attach.py`, `pj_picaro`, `apply_cavalier`, `_trait`, `apply_condition`, `_mon`, `_revienta`, `test_storm_herald.py`, `_commanda`, `test_parry.py`, `TelekineticMasterAction`, `apply_class`, `ClassDef`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `test_swashbuckler_rakish.py`, `_ctx`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `helpers/__init__.py`, `test_multiattack.py`, `random`, `test_checks_escapes.py`, `PsiBulwarkAction`, `Attack`, `_con_estilo`, `WildMagicFeatures`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `apply_eldritch_knight`, `test_enlarge.py`, `roll_modifiers.py`, `apply_inquisitive`, `test_azer.py`, `test_martial_advantage.py`, `Condition`, `Monster`, `Spellcasting`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.08090957165520889 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `AttackRange`, `test_condition_immunities.py`, `dnd_sim/__init__.py`, `BattleMasterFeatures`, `ActionType`, `RogueFeatures`, `test_assassin_death_strike.py`, `test_spells.py`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `apply_rune_knight`, `test_devious_strikes.py`, `test_eldritch_knight.py`, `test_soulknife_veil.py`, `test_legendary.py`, `test_samurai.py`, `SpellSlots`, `pick`, `RngMax`, `TurnResources`, `ConditionTracker`, `test_traits.py`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `apply_cavalier`, `apply_condition`, `_mon`, `ArcaneArcherFeatures`, `test_storm_herald.py`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `BarbarianFeatures`, `_ctx`, `test_skills.py`, `test_champion.py`, `UsageKind`, `test_rune_knight.py`, `StormHeraldFeatures`, `ctx_runas`, `WorldTreeFeatures`, `attack_modifiers`, `attack_roll`, `test_battle_master.py`, `helpers/__init__.py`, `test_cunning_strike.py`, `GiantFeatures`, `test_checks_escapes.py`, `InquisitiveFeatures`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `Abilities`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `loader.py`, `inflict_damage`, `test_mastery.py`, `_marcado`, `al_acertar`, `test_enlarge.py`, `roll_modifiers.py`, `Combatant`, `psionic_dice_count`, `Monster`, `rules/classes/__init__.py`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `Spellcasting`, `test_assassin_envenom.py`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_condition_immunities.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12648221343873517 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `AGENTS.md — DnDBalancer / dnd_sim`, `ActionType`, `dnd_sim/__init__.py`, `BattleMasterFeatures`, `resolve_attack_range`, `RogueFeatures`, `apply_mastermind`, `apply_soulknife`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `test_legendary.py`, `test_samurai.py`, `Soulknife (Pícaro, PHB 2024)`, `test_zealot.py`, `test_wild_magic.py`, `apply_phantom`, `aplicar_lanzamiento`, `Arquitectura de `dnd_sim``, `test_area.py`, `apply_cavalier`, `Phantom (Pícaro, Tasha's Cauldron of Everything)`, `ArcaneArcherFeatures`, `TelekineticMasterAction`, `apply_swashbuckler`, `test_champion.py`, `MultiattackAction`, `MastermindFeatures`, `StormHeraldFeatures`, `legendary.py`, `WorldTreeFeatures`, `apply_fighter`, `test_battle_master.py`, `BeastFeatures`, `normalize_skill`, `GiantFeatures`, `PsiBulwarkAction`, `WildMagicFeatures`, `WildHeartFeatures`, `inflict_damage`, `al_acertar`, `roll_modifiers.py`, `Combatant`, `Monster`, `rules/classes/__init__.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 352 files · ~310,052 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5850 nodes · 22119 edges · 195 communities (146 shown, 49 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3296 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `14860403`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- BattleMasterFeatures
- AttackRange
- apply_condition
- .alive
- registrar_resistencia
- test_ancestral_guardian.py
- _contexto
- apply_soulknife
- rogue/subclasses/__init__.py
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- condition_parser.py
- _pj
- spell_action
- load_monster
- test_attach.py
- test_cavalier.py
- ConditionAction
- spell_parser.py
- fighter.py
- pj_picaro
- _ataque_carga
- _fighter
- test_conditions.py
- puntos.py
- _mon
- valid_targets
- json
- test_scout_sudden_strike.py
- roll_modifiers.py
- _revienta
- ThiefFeatures
- .can_act
- test_parry.py
- TelekineticMasterAction
- test_swashbuckler_rakish.py
- apply_class
- AtaqueSustituido
- test_magic_resistance.py
- _es_aliado
- dorado_datos.py
- helpers/__init__.py
- _ctx
- test_extra_damage.py
- RollMode
- test_champion.py
- attack_roll
- test_races.py
- test_loader_actions.py
- MultiattackAction
- apply_mastermind
- test_rune_knight.py
- apply_champion
- ctx_runas
- TurnResources
- test_death.py
- test_wild_magic.py
- SaveDamage
- apply_fighter
- apply_rune_knight
- test_battle_master.py
- encounter.py
- test_inquisitive_fighting.py
- test_thief_supreme_sneak.py
- BeastFeatures
- run_combat
- random
- apply_phantom
- test_enlarge.py
- verificar.py
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- GiantFeatures
- Attack
- test_phantom_ghost_walk.py
- ActionUsage
- _trait
- test_mastermind_tactics.py
- Abilities
- BarbarianFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- dnd_sim/__init__.py
- test_mastery.py
- consumir_marcas
- aplicar_lanzamiento
- inflict_damage
- argparse
- RngExplota
- test_magical.py
- DnD Sim
- skill_check
- test_swashbuckler_master_duelist.py
- test_inquisitive_eye_for_weakness.py
- apply_eldritch_knight
- test_martial_advantage.py
- _invocada
- Condition
- psionic_dice_count
- save_modifiers
- Monster
- .permite_sneak_extra
- test_assassin_primera_ronda.py
- pathlib
- test_hechizos_pj.py
- pick
- _de
- _commanda
- AncestralGuardianFeatures
- combat/__init__.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_scout_ambush_master.py
- rage_damage
- psionic_die_sides
- .enfeeble_mitiga
- test_pack_tactics.py
- TODO — DnDBalancer / dnd_sim
- test_arquitectura.py
- build_spell_actions
- test_world_tree.py
- test_phantom_deaths_friend.py
- apply_cavalier
- roll_initiative
- attack_modifiers
- Puntos de extensión de dnd_sim
- Swashbuckler (Pícaro, Xanathar's Guide to Everything)
- traits/__init__.py
- test_soulknife_veil.py
- ZealotFeatures
- multiattack_parser.py
- CallTheHuntBonus
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- Scout (Pícaro, Xanathar's Guide to Everything)
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- _especial
- Arquitectura de `dnd_sim`
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _save_fallada
- AttachOnHitEffect
- _RngSiFalla
- _RngSinLlamadas
- _skill_name
- __dir__
- WorldTreeFeatures
- __getattr__
- _RngBajo
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 294 edges
4. `Condition` - 290 edges
5. `Attack` - 277 edges
6. `apply_condition()` - 234 edges
7. `attack_roll()` - 229 edges
8. `pj_picaro()` - 221 edges
9. `AttackRange` - 220 edges
10. `apply_rogue()` - 213 edges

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

## Communities (195 total, 49 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.07
Nodes (20): parse_escape(), _skills_for(), skill_bonus(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada() (+12 more)

### Community 1 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "apply_condition"
Cohesion: 0.07
Nodes (50): _apply_condition_riders(), apply_condition(), end_turn(), RepeatSave, begin_turn(), ctx_5(), _espada_fija(), pj_regeneracion() (+42 more)

### Community 4 - ".alive"
Cohesion: 0.05
Nodes (10): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _oportunidad_contra_bando(), _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction, RuneKnightFeatures (+2 more)

### Community 5 - "registrar_resistencia"
Cohesion: 0.04
Nodes (32): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+24 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.19
Nodes (22): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+14 more)

### Community 7 - "_contexto"
Cohesion: 0.09
Nodes (7): _contexto(), ActionSurgeAction, _rasgo(), FeintingAttackAction, CunningHideAction, _rasgo(), SuddenStrikeAction

### Community 8 - "apply_soulknife"
Cohesion: 0.07
Nodes (36): apply_soulknife(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9) (+28 more)

### Community 9 - "rogue/subclasses/__init__.py"
Cohesion: 0.06
Nodes (13): apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction, test_la_accion_solo_es_elegible_con_un_enemigo_valido(), _nombres_acciones(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_eye_for_weakness_solo_desde_nivel_17(), test_inquisitive_activa_los_rasgos_por_nivel() (+5 more)

### Community 10 - "test_lair.py"
Cohesion: 0.04
Nodes (47): combat_finished(), _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno(), _accion_utilizable(), _acciones_asequibles(), _contar_accion() (+39 more)

### Community 11 - "test_spells.py"
Cohesion: 0.15
Nodes (41): parse_spell(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador() (+33 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (20): ConditionInstance, ConditionTracker, ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores() (+12 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "SpellSlots"
Cohesion: 0.10
Nodes (29): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _def_mago_falso(), _enemigo(), _guerrero(), _oleada() (+21 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (8): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction, StormHeraldFeatures

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (76): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _accion(), _decision(), espia(), _espiar_divine() (+68 more)

### Community 21 - "RngMax"
Cohesion: 0.17
Nodes (17): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+9 more)

### Community 22 - "condition_parser.py"
Cohesion: 0.07
Nodes (12): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+4 more)

### Community 23 - "_pj"
Cohesion: 0.04
Nodes (100): ability_check_bonus(), apply_barbarian(), apply_beast(), apply_giant(), MightyImpelAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+92 more)

### Community 24 - "spell_action"
Cohesion: 0.10
Nodes (19): parse_spellcasting(), _accion_ataque(), _accion_condicion(), _accion_salvacion(), spell_action(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self() (+11 more)

### Community 25 - "load_monster"
Cohesion: 0.10
Nodes (22): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+14 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.10
Nodes (38): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+30 more)

### Community 28 - "ConditionAction"
Cohesion: 0.15
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), ConditionAction, ConditionEffect, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (25): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+17 more)

### Community 31 - "pj_picaro"
Cohesion: 0.05
Nodes (94): superior_mobility_bonus(), apply_rogue(), apply_scout(), apply_thief(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20() (+86 more)

### Community 32 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 33 - "_fighter"
Cohesion: 0.08
Nodes (26): second_wind_uses(), _action_surge(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto() (+18 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.10
Nodes (41): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+33 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.05
Nodes (71): apply_storm_herald(), apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+63 more)

### Community 37 - "valid_targets"
Cohesion: 0.08
Nodes (6): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "roll_modifiers.py"
Cohesion: 0.03
Nodes (60): Paquetes con fachada, parse_damage_type(), _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+52 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 43 - ".can_act"
Cohesion: 0.06
Nodes (11): _armas_melee_de(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _flores(), _infusion(), _retribucion() (+3 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.11
Nodes (29): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+21 more)

### Community 47 - "apply_class"
Cohesion: 0.02
Nodes (55): swashbuckler_initiative_bonus(), apply_ancestral_guardian(), apply_battlerager(), SpikedArmorAction, NaturalWeapon, apply_class(), ClassDef, normalize_class_name() (+47 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (22): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+14 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (62): FormOfTheBeast, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+54 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "RollMode"
Cohesion: 0.18
Nodes (11): RollMode, _resolve_mods(), check_modifiers(), CheckModifiers, test_primal_knowledge_no_activa_sin_furia(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes() (+3 more)

### Community 59 - "test_champion.py"
Cohesion: 0.09
Nodes (35): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+27 more)

### Community 60 - "attack_roll"
Cohesion: 0.10
Nodes (31): runic_shield_uses(), attack_roll(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida() (+23 more)

### Community 61 - "test_races.py"
Cohesion: 0.12
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.09
Nodes (7): load_class_spell_list(), MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "apply_mastermind"
Cohesion: 0.05
Nodes (30): normalize_tool(), _add(), apply_mastermind(), MastermindFeatures, MasterOfTacticsAction, Alta, DUDAS DE REGLA, Escenario dorado (+22 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): _accion_storm(), _fuego(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+35 more)

### Community 66 - "apply_champion"
Cohesion: 0.10
Nodes (10): champion_crit_threshold(), heroic_rally_amount(), apply_champion(), ChampionFeatures, test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_el_rango_critico_de_champion_es_20_19_o_18_segun_el_nivel(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero() (+2 more)

### Community 67 - "ctx_runas"
Cohesion: 0.10
Nodes (25): GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+17 more)

### Community 68 - "TurnResources"
Cohesion: 0.19
Nodes (16): TurnResources, _arco(), _curving(), test_curving_can_use_requiere_bonus_libre(), test_curving_can_use_si_con_la_decision_si(), test_curving_decision_no_no_re_tira(), test_curving_execute_sin_otro_enemigo_no_llama_nada(), test_curving_re_tira_contra_otro_enemigo() (+8 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+24 more)

### Community 71 - "SaveDamage"
Cohesion: 0.13
Nodes (26): build_save_action(), SaveAction, AreaSaveAction, AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat() (+18 more)

### Community 72 - "apply_fighter"
Cohesion: 0.08
Nodes (32): SecondWindAction, apply_fighter(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 73 - "apply_rune_knight"
Cohesion: 0.07
Nodes (24): giants_might_uses(), rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+16 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (88): maneuvers_known_count(), apply_battle_master(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _conoce_sweeping() (+80 more)

### Community 75 - "encounter.py"
Cohesion: 0.07
Nodes (19): living_teams(), CombatResult, _invoke_policy(), _pasada(), _resultado(), _run_combat(), _extract(), first_target_policy() (+11 more)

### Community 76 - "test_inquisitive_fighting.py"
Cohesion: 0.21
Nodes (16): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja(), test_la_marca_no_anula_la_desventaja() (+8 more)

### Community 77 - "test_thief_supreme_sneak.py"
Cohesion: 0.28
Nodes (17): _capturar(), _contiene(), _opciones(), _preparar(), test_cobertura_solo_se_tira_si_se_eligio_stealth(), test_con_cobertura_conserva_la_misma_instancia(), test_la_invisibilidad_de_psychic_veil_no_cuenta_como_esconderse(), test_otra_subclase_no_ve_la_opcion_stealth() (+9 more)

### Community 79 - "run_combat"
Cohesion: 0.23
Nodes (17): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+9 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "apply_phantom"
Cohesion: 0.06
Nodes (17): tokens_of_the_departed_max(), wails_from_the_grave_dice(), apply_phantom(), GhostWalkAction, Ghost Walk (13), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto() (+9 more)

### Community 82 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 83 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (40): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), pj_guerrero500(), _ataque(), _check_fijo() (+32 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.16
Nodes (23): PanacheAction, _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler(), test_panache_empate_falla_por_la_cd_del_otro_mas_uno(), test_panache_es_una_accion_principal_al_nivel_9() (+15 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.15
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 89 - "Attack"
Cohesion: 0.09
Nodes (31): D20Result, Attack, _nuevo_ataque(), test_alma_bestial_flag_magical_existe(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+23 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionUsage"
Cohesion: 0.06
Nodes (26): BerserkerFeatures, ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player() (+18 more)

### Community 92 - "_trait"
Cohesion: 0.16
Nodes (33): _check_fallada(), _con_estilo(), _enemigo(), _mods(), _objetivo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno() (+25 more)

### Community 93 - "test_mastermind_tactics.py"
Cohesion: 0.31
Nodes (14): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.07
Nodes (38): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+30 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.07
Nodes (55): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+47 more)

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (47): _escape_condition_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de() (+39 more)

### Community 100 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (35): ability_mod(), d20(), roll_d20(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample() (+27 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.15
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+17 more)

### Community 104 - "consumir_marcas"
Cohesion: 0.19
Nodes (18): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+10 more)

### Community 105 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 106 - "inflict_damage"
Cohesion: 0.08
Nodes (18): CombatState, _objetivos_impel(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _is_petrified() (+10 more)

### Community 107 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 108 - "RngExplota"
Cohesion: 0.13
Nodes (26): hoja_psiquica(), test_sin_marca_el_sneak_del_picaro_base_no_consume_rng(), _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9() (+18 more)

### Community 109 - "test_magical.py"
Cohesion: 0.12
Nodes (16): _prueba(), _sal(), pj(), _cache_data(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_el_log_del_ataque_dice_dano_no_magico(), test_inflict_damage_registra_la_bandera_magical() (+8 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "skill_check"
Cohesion: 0.11
Nodes (17): skill_check(), DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9) (+9 more)

### Community 112 - "test_swashbuckler_master_duelist.py"
Cohesion: 0.24
Nodes (16): _atk(), _decidir(), _preparar(), test_master_duelist_gasta_el_uso_aunque_vuelva_a_fallar(), test_master_duelist_la_ventaja_se_cancela_con_desventaja(), _d20(), test_master_duelist_no_existe_antes_del_nivel_17(), test_master_duelist_no_se_ofrece_si_el_ataque_ya_impacto() (+8 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "_invocada"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 117 - "Condition"
Cohesion: 0.18
Nodes (24): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+16 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "save_modifiers"
Cohesion: 0.23
Nodes (10): _condiciones(), save_modifiers(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (70): Monster, apply_arcane_archer(), CurvingShotAction, _arquero(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer() (+62 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 123 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (30): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+22 more)

### Community 125 - "pick"
Cohesion: 0.04
Nodes (33): pick(), ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+25 more)

### Community 126 - "_de"
Cohesion: 0.07
Nodes (13): BattleragerFeatures, _de(), apply_assassin(), AssassinFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+5 more)

### Community 127 - "_commanda"
Cohesion: 0.20
Nodes (16): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+8 more)

### Community 129 - "combat/__init__.py"
Cohesion: 0.09
Nodes (28): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+20 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 132 - "rage_damage"
Cohesion: 0.18
Nodes (9): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia() (+1 more)

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.15
Nodes (12): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+4 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 139 - "test_world_tree.py"
Cohesion: 0.07
Nodes (31): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+23 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 141 - "apply_cavalier"
Cohesion: 0.15
Nodes (13): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+5 more)

### Community 142 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 143 - "attack_modifiers"
Cohesion: 0.12
Nodes (25): attack_modifiers(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo() (+17 more)

### Community 144 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (21): RogueFeatures, _es_hoja_psiquica(), SoulknifeFeatures, Alta, Alta, Alta, Alta, Puntos de extensión de dnd_sim (+13 more)

### Community 145 - "Swashbuckler (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3), Panache (9), Rakish Audacity (3), Rasgos (+1 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.04
Nodes (18): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+10 more)

### Community 147 - "test_soulknife_veil.py"
Cohesion: 0.22
Nodes (14): PsychicVeilAction, Psychic Veil (13), _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 148 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 149 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada()

### Community 152 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.25
Nodes (7): Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 153 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.22
Nodes (8): Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9), Survivalist (3)

### Community 154 - "test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor"
Cohesion: 0.25
Nodes (4): test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor(), test_la_iniciativa_tira_dos_d20_y_toma_el_mayor_solo_para_el_champion(), test_los_dados_del_critico_se_doblan_con_el_rango_ampliado(), espia()

### Community 155 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 156 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 158 - "_save_fallada"
Cohesion: 0.33
Nodes (6): _save_fallada(), _saving_nueva(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar()

### Community 166 - "WorldTreeFeatures"
Cohesion: 0.17
Nodes (4): _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures

## Knowledge Gaps
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_skills.py`, `combat/__init__.py`, `AttackRange`, `apply_condition`, `rage_damage`, `test_ancestral_guardian.py`, `test_pack_tactics.py`, `rogue/subclasses/__init__.py`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `apply_cavalier`, `roll_initiative`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_legendary.py`, `test_samurai.py`, `test_spells.py`, `test_zealot.py`, `attack_modifiers`, `spell_action`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `test_cavalier.py`, `test_attach.py`, `pj_picaro`, `_fighter`, `test_conditions.py`, `_mon`, `roll_modifiers.py`, `_revienta`, `test_parry.py`, `TelekineticMasterAction`, `apply_class`, `AtaqueSustituido`, `test_magic_resistance.py`, `_ctx`, `test_extra_damage.py`, `build_spell_actions`, `RollMode`, `test_champion.py`, `attack_roll`, `test_races.py`, `test_rune_knight.py`, `apply_champion`, `ctx_runas`, `test_death.py`, `test_wild_magic.py`, `SaveDamage`, `apply_fighter`, `apply_rune_knight`, `test_battle_master.py`, `encounter.py`, `run_combat`, `random`, `test_enlarge.py`, `test_checks_escapes.py`, `test_backgrounds.py`, `PsiBulwarkAction`, `Attack`, `_trait`, `Abilities`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `test_magical.py`, `skill_check`, `apply_eldritch_knight`, `test_martial_advantage.py`, `_invocada`, `Condition`, `save_modifiers`, `Monster`, `_commanda`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07459677419354839 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_skills.py`, `BattleMasterFeatures`, `AttackRange`, `apply_condition`, `.alive`, `_contexto`, `rogue/subclasses/__init__.py`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_samurai.py`, `StormHeraldFeatures`, `condition_parser.py`, `_pj`, `spell_action`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `_ataque_carga`, `test_conditions.py`, `_mon`, `valid_targets`, `roll_modifiers.py`, `ThiefFeatures`, `test_parry.py`, `TelekineticMasterAction`, `apply_class`, `test_magic_resistance.py`, `helpers/__init__.py`, `_ctx`, `RollMode`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `ctx_runas`, `apply_rune_knight`, `test_battle_master.py`, `encounter.py`, `test_inquisitive_fighting.py`, `test_thief_supreme_sneak.py`, `test_enlarge.py`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `ActionUsage`, `Abilities`, `BarbarianFeatures`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `loader.py`, `dnd_sim/__init__.py`, `test_mastery.py`, `consumir_marcas`, `inflict_damage`, `skill_check`, `psionic_dice_count`, `save_modifiers`, `Monster`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `pick`, `combat/__init__.py`, `test_pack_tactics.py`, `test_world_tree.py`, `attack_modifiers`, `Puntos de extensión de dnd_sim`, `traits/__init__.py`, `test_soulknife_veil.py`, `AttachOnHitEffect`, `WorldTreeFeatures`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.09176788124156546 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `AncestralGuardianFeatures`, `combat/__init__.py`, `BattleMasterFeatures`, `apply_condition`, `.alive`, `rogue/subclasses/__init__.py`, `attack_modifiers`, `Puntos de extensión de dnd_sim`, `traits/__init__.py`, `StormHeraldFeatures`, `ZealotFeatures`, `CallTheHuntBonus`, `Any`, `RollMode`, `valid_targets`, `WorldTreeFeatures`, `roll_modifiers.py`, `.on_rage_start`, `ThiefFeatures`, `.can_act`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `apply_class`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_attack_modifiers`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `.on_creature_death`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `apply_mastermind`, `.defensa_ante_ataque`, `apply_champion`, `.modify_incoming_damage`, `.reset`, `encounter.py`, `BeastFeatures`, `GiantFeatures`, `.on_rage_end`, `ActionUsage`, `.reduce_damage_to_allies`, `BarbarianFeatures`, `WildHeartFeatures`, `loader.py`, `AtaqueSustituido`, `pick`, `_de`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 342 files · ~300,311 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5644 nodes · 21339 edges · 167 communities (150 shown, 17 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3217 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `20115153`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- ctx_5
- AttackRange
- condition_parser.py
- RuneKnightFeatures
- pick
- test_ancestral_guardian.py
- RogueFeatures
- apply_soulknife
- test_spells.py
- run_combat
- apply_rune_knight
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- _pj
- test_zealot.py
- RngMax
- Arquitectura de `dnd_sim`
- apply_barbarian
- test_magical.py
- test_loader.py
- test_attach.py
- RngExplota
- SaveResult
- spell_parser.py
- fighter.py
- pj_picaro
- StormHeraldFeatures
- .alive
- test_conditions.py
- puntos.py
- _mon
- ArcaneArcherFeatures
- api_client.py
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- multiattack_parser.py
- encounter.py
- test_parry.py
- test_psi_warrior.py
- dnd_sim/__init__.py
- apply_phantom
- test_sustituir_ataque.py
- load_monster
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- random
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- load_class_spell_list
- rogue/__init__.py
- Condition
- Any
- GiantsMightAction
- scout.py
- test_death.py
- test_world_tree.py
- test_mastermind_tactics.py
- apply_fighter
- _escudo_partida
- test_battle_master.py
- json
- ctx_runas
- apply_inquisitive
- BeastFeatures
- test_multiattack.py
- PsiBulwarkAction
- checks.py
- test_backgrounds.py
- LegendaryState
- test_checks_escapes.py
- _ataque_carga
- legendary_parser.py
- test_enlarge.py
- Any
- Attack
- test_phantom_ghost_walk.py
- TurnResources
- _con_estilo
- test_scout_ambush_master.py
- PlayerCharacter
- wild_magic.py
- stub_salvacion
- WildHeartFeatures
- apply_class
- loader.py
- _guardado
- test_undead_fortitude.py
- inflict_damage
- test_mastery.py
- consumir_marcas
- SoulknifeFeatures
- apply_cavalier
- apply_eldritch_knight
- psionic_dice_count
- pj
- DnD Sim
- Scout (Pícaro, Xanathar's Guide to Everything)
- _parchea_ataque
- test_rune_knight.py
- _commanda
- test_martial_advantage.py
- roll_modifiers.py
- test_invisibility.py
- MultiattackAction
- Spellcasting
- Monster
- ActionType
- test_assassin_primera_ronda.py
- warnings
- test_hechizos_pj.py
- BerserkerFeatures
- .is_hostile_to
- attack_modifiers
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- check_modifiers
- psionic_die_sides
- GiantFeatures
- WildMagicFeatures
- test_assassin_envenom.py
- test_arquitectura.py
- PsiWarriorFeatures
- rules/classes/__init__.py
- trait_parser.py
- helpers/__init__.py
- test_traits.py
- test_soulknife_veil.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- _hooks
- _parse_monster_attacks
- _de
- eldritch_knight_prepared
- _ctx
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- Any
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- Combatant
- _mods_fijos
- apply_concentration
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- capas.py
- build_spell_actions
- aplicar_lanzamiento
- pytest
- Receta para añadir una subclase del Rogue
- _RngBajo
- test_cavalier.py
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 284 edges
4. `Monster` - 282 edges
5. `Attack` - 268 edges
6. `apply_condition()` - 228 edges
7. `attack_roll()` - 227 edges
8. `AttackRange` - 210 edges
9. `pick()` - 183 edges
10. `pj_picaro()` - 182 edges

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

## Communities (167 total, 17 thin omitted)

### Community 0 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 1 - "ctx_5"
Cohesion: 0.12
Nodes (30): begin_turn(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+22 more)

### Community 2 - "AttackRange"
Cohesion: 0.13
Nodes (31): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+23 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.09
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+6 more)

### Community 4 - "RuneKnightFeatures"
Cohesion: 0.06
Nodes (3): apply_champion(), ChampionFeatures, RuneKnightFeatures

### Community 5 - "pick"
Cohesion: 0.04
Nodes (20): pick(), _cd_ataque(), _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, CunningHideAction (+12 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (26): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+18 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (13): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, Alta, DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17) (+5 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.08
Nodes (37): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+29 more)

### Community 9 - "test_spells.py"
Cohesion: 0.18
Nodes (38): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+30 more)

### Community 10 - "run_combat"
Cohesion: 0.09
Nodes (30): load_lair(), run_combat(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy() (+22 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.09
Nodes (23): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+15 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (26): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "SpellSlots"
Cohesion: 0.15
Nodes (20): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.13
Nodes (28): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+20 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "_pj"
Cohesion: 0.07
Nodes (52): ability_check_bonus(), apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+44 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (71): apply_zealot(), ZealousPresenceAction, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma() (+63 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (27): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+19 more)

### Community 22 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (62): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, apply_beast(), SaveModifiers (+54 more)

### Community 24 - "test_magical.py"
Cohesion: 0.30
Nodes (9): SaveAction, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo(), test_un_cantrip_de_ataque_construye_un_ataque_magico() (+1 more)

### Community 25 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "SaveResult"
Cohesion: 0.08
Nodes (34): sample(), _check_fields(), _construir(), _error(), AttackAction, _log_target(), AreaTargeting, select_area_targets() (+26 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (34): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+26 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (64): apply_rogue(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito() (+56 more)

### Community 32 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 33 - ".alive"
Cohesion: 0.07
Nodes (10): _aliados_heridos(), _en_10_pies(), _armas_melee_de(), CavalierFeatures, _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), Cavalier (XGE), _trait() (+2 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.12
Nodes (37): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+29 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.06
Nodes (70): apply_storm_herald(), apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+62 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "api_client.py"
Cohesion: 0.13
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.10
Nodes (15): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte(), _oportunidad_contra_bando() (+7 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 43 - "encounter.py"
Cohesion: 0.09
Nodes (19): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+11 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (24): apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor() (+16 more)

### Community 46 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (24): parse_attach_effects(), Attach, AttachOnHitEffect, CallTheHuntBonus, EldritchKnightFeatures, SamuraiFeatures, StateEffect, Trait (+16 more)

### Community 47 - "apply_phantom"
Cohesion: 0.05
Nodes (46): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+38 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.27
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "load_monster"
Cohesion: 0.09
Nodes (31): load_monster(), save_modifiers(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_una_condicion_desconocida_de_la_api_avisa(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_resistencia_a_bps_del_ghost_aplica_tambien_al_dano_magico(), test_un_monstruo_sin_magic_weapons_no_marca_nada(), _objetivo() (+23 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (13): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.11
Nodes (59): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "random"
Cohesion: 0.06
Nodes (43): parse_escape(), _skills_for(), _avisar_fallo_prueba(), _finish_check(), _guia(), skill_bonus(), skill_check(), _decide() (+35 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (36): _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+28 more)

### Community 60 - "pathlib"
Cohesion: 0.12
Nodes (18): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+10 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "rogue/__init__.py"
Cohesion: 0.02
Nodes (18): AssassinFeatures, InquisitiveFeatures, MastermindFeatures, PhantomFeatures, apply_scout(), ScoutFeatures, _nombres_acciones(), test_scout_activa_los_rasgos_por_nivel() (+10 more)

### Community 65 - "Condition"
Cohesion: 0.11
Nodes (25): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+17 more)

### Community 66 - "Any"
Cohesion: 0.14
Nodes (7): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto()

### Community 67 - "GiantsMightAction"
Cohesion: 0.13
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 68 - "scout.py"
Cohesion: 0.12
Nodes (7): actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), WeaponAttackAction, _habilitar_armas_naturales(), SuddenStrikeAction, Sudden Strike (17)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "test_world_tree.py"
Cohesion: 0.06
Nodes (38): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+30 more)

### Community 71 - "test_mastermind_tactics.py"
Cohesion: 0.34
Nodes (13): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+5 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (74): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas(), _save_fallada() (+66 more)

### Community 73 - "_escudo_partida"
Cohesion: 0.12
Nodes (17): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+9 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (96): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+88 more)

### Community 75 - "json"
Cohesion: 0.10
Nodes (17): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+9 more)

### Community 76 - "ctx_runas"
Cohesion: 0.13
Nodes (16): modificar_prueba(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados() (+8 more)

### Community 77 - "apply_inquisitive"
Cohesion: 0.10
Nodes (29): apply_inquisitive(), Alta, _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido() (+21 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 81 - "checks.py"
Cohesion: 0.05
Nodes (16): ability_mod(), normalize_ability(), d20(), roll_d20(), _clean(), normalize_skill(), skill_ability(), _add() (+8 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.15
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "LegendaryState"
Cohesion: 0.14
Nodes (16): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+8 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (48): ability_check(), CheckResult, attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake() (+40 more)

### Community 85 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 86 - "legendary_parser.py"
Cohesion: 0.09
Nodes (15): parse_condition_effects(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+7 more)

### Community 87 - "test_enlarge.py"
Cohesion: 0.22
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+9 more)

### Community 88 - "Any"
Cohesion: 0.11
Nodes (10): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_objetivo(), _mods_rasgos() (+2 more)

### Community 89 - "Attack"
Cohesion: 0.08
Nodes (48): D20Result, RollMode, attack_roll(), _mode_tag(), Attack, _nuevo_ataque(), test_alma_bestial_flag_magical_existe(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+40 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "TurnResources"
Cohesion: 0.14
Nodes (9): TurnResources, _contexto_de_reaccion(), trigger_reaction(), _breath(), _FixedRandom, test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_per_day_dos_usos_y_luego_can_use_falso() (+1 more)

### Community 92 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (29): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+21 more)

### Community 95 - "wild_magic.py"
Cohesion: 0.11
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.09
Nodes (47): salva(), _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17() (+39 more)

### Community 98 - "apply_class"
Cohesion: 0.08
Nodes (32): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart() (+24 more)

### Community 99 - "loader.py"
Cohesion: 0.11
Nodes (20): _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_regular_attack(), _parse_save_action() (+12 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "inflict_damage"
Cohesion: 0.04
Nodes (38): roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), _objetivo_enganche(), valid_targets(), _as_condition() (+30 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "consumir_marcas"
Cohesion: 0.20
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 105 - "SoulknifeFeatures"
Cohesion: 0.09
Nodes (15): _es_hoja_psiquica(), SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3() (+7 more)

### Community 106 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.20
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 108 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "pj"
Cohesion: 0.18
Nodes (14): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+6 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 112 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 113 - "test_rune_knight.py"
Cohesion: 0.18
Nodes (12): _accion_storm(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_guards_sin_rng_no_consultan_pick() (+4 more)

### Community 114 - "_commanda"
Cohesion: 0.15
Nodes (19): test_decision_no_no_gasta_uso(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+11 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "roll_modifiers.py"
Cohesion: 0.06
Nodes (24): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+16 more)

### Community 117 - "test_invisibility.py"
Cohesion: 0.11
Nodes (38): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+30 more)

### Community 118 - "MultiattackAction"
Cohesion: 0.15
Nodes (5): MultiattackAction, _sustituir_ataque_por_hechizo(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 119 - "Spellcasting"
Cohesion: 0.16
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (88): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+80 more)

### Community 121 - "ActionType"
Cohesion: 0.03
Nodes (33): __dir__(), __getattr__(), ActionType, AttackEntry, CombatAction, RageAction, _en_5_pies(), _en_60_pies() (+25 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 123 - "warnings"
Cohesion: 0.15
Nodes (6): parse_range_type(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _warn(), test_el_tipo_de_ataque_coincide_con_el_texto()

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (26): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+18 more)

### Community 126 - ".is_hostile_to"
Cohesion: 0.19
Nodes (4): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), Rune Knight (TCE)

### Community 127 - "attack_modifiers"
Cohesion: 0.27
Nodes (13): attack_modifiers(), test_picaro_base_no_tiene_la_ventaja_de_help(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (26): parse_traits(), remove_invisibility_on_action(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+18 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.07
Nodes (16): CombatContext, _log(), AreaSaveAction, HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction, SpellFixedDamageAction (+8 more)

### Community 132 - "check_modifiers"
Cohesion: 0.22
Nodes (7): _resolve_mods(), check_modifiers(), CheckModifiers, test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9()

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 136 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (39): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_berserker(), IntimidatingPresenceAction, apply_giant() (+31 more)

### Community 140 - "trait_parser.py"
Cohesion: 0.25
Nodes (3): _declara_uso(), _entradas(), _usage()

### Community 142 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (18): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+10 more)

### Community 143 - "test_traits.py"
Cohesion: 0.11
Nodes (25): pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo() (+17 more)

### Community 144 - "test_soulknife_veil.py"
Cohesion: 0.25
Nodes (14): PsychicVeilAction, _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 146 - "_hooks"
Cohesion: 0.31
Nodes (4): _avisar_muerte(), _hooks(), _mark_dead_if_down(), _salvar_a_cero()

### Community 147 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 148 - "_de"
Cohesion: 0.05
Nodes (11): StormAuraAction, _con_beneficio(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), _contexto(), _de() (+3 more)

### Community 149 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 150 - "_ctx"
Cohesion: 0.08
Nodes (40): Abilities, apply_condition(), _condicion_bloqueada(), _contar(), end_turn(), _label(), test_furia_via_accion_purga_hechizado(), test_mindless_purga_al_entrar_en_furia() (+32 more)

### Community 153 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.29
Nodes (6): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 154 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.21
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 155 - "Combatant"
Cohesion: 0.09
Nodes (4): CombatState, Combatant, test_la_marca_de_enfeebling_mitiga_por_ronda(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 157 - "apply_concentration"
Cohesion: 0.33
Nodes (3): apply_concentration(), _tiene_estado(), test_solo_se_mantiene_una_concentracion()

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 175 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 176 - "aplicar_lanzamiento"
Cohesion: 0.08
Nodes (18): SpellcastingDef, SubclassDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+10 more)

### Community 178 - "pytest"
Cohesion: 0.07
Nodes (33): normalize_tool(), apply_assassin(), apply_mastermind(), Master of Intrigue (3), _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+25 more)

### Community 179 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 185 - "test_cavalier.py"
Cohesion: 0.18
Nodes (11): _cargar_main(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+3 more)

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `ctx_5`, `AttackRange`, `CombatContext`, `check_modifiers`, `test_superior_invisibility.py`, `test_ancestral_guardian.py`, `test_spells.py`, `run_combat`, `rules/classes/__init__.py`, `apply_rune_knight`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `test_zealot.py`, `_ctx`, `apply_barbarian`, `test_attach.py`, `RngExplota`, `SaveResult`, `pj_picaro`, `test_conditions.py`, `_mon`, `_revienta`, `encounter.py`, `test_parry.py`, `test_psi_warrior.py`, `build_spell_actions`, `test_sustituir_ataque.py`, `load_monster`, `test_beast.py`, `test_extra_damage.py`, `random`, `test_cavalier.py`, `test_champion.py`, `test_races.py`, `Condition`, `GiantsMightAction`, `test_death.py`, `test_world_tree.py`, `apply_fighter`, `_escudo_partida`, `test_battle_master.py`, `ctx_runas`, `apply_inquisitive`, `test_multiattack.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `LegendaryState`, `test_checks_escapes.py`, `test_enlarge.py`, `Any`, `Attack`, `_con_estilo`, `apply_class`, `test_undead_fortitude.py`, `apply_cavalier`, `apply_eldritch_knight`, `pj`, `test_rune_knight.py`, `_commanda`, `test_martial_advantage.py`, `test_invisibility.py`, `Spellcasting`, `Monster`, `attack_modifiers`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ctx_5` be split into smaller, more focused modules?**
  _Cohesion score 0.1166429587482219 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `ctx_5`, `AttackRange`, `condition_parser.py`, `RuneKnightFeatures`, `pick`, `RogueFeatures`, `test_spells.py`, `run_combat`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_samurai.py`, `test_attach.py`, `spell_parser.py`, `pj_picaro`, `StormHeraldFeatures`, `.alive`, `test_conditions.py`, `_mon`, `ArcaneArcherFeatures`, `test_parry.py`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `load_monster`, `BarbarianFeatures`, `test_beast.py`, `random`, `test_champion.py`, `test_loader_actions.py`, `rogue/__init__.py`, `test_world_tree.py`, `test_battle_master.py`, `ctx_runas`, `apply_inquisitive`, `PsiBulwarkAction`, `checks.py`, `LegendaryState`, `test_checks_escapes.py`, `_ataque_carga`, `legendary_parser.py`, `test_enlarge.py`, `Any`, `Attack`, `test_phantom_ghost_walk.py`, `PlayerCharacter`, `stub_salvacion`, `WildHeartFeatures`, `loader.py`, `_guardado`, `inflict_damage`, `test_mastery.py`, `consumir_marcas`, `SoulknifeFeatures`, `psionic_dice_count`, `test_rune_knight.py`, `roll_modifiers.py`, `test_invisibility.py`, `Spellcasting`, `Monster`, `ActionType`, `test_assassin_primera_ronda.py`, `warnings`, `test_hechizos_pj.py`, `BerserkerFeatures`, `attack_modifiers`, `test_superior_invisibility.py`, `check_modifiers`, `GiantFeatures`, `test_assassin_envenom.py`, `PsiWarriorFeatures`, `rules/classes/__init__.py`, `helpers/__init__.py`, `test_traits.py`, `test_soulknife_veil.py`, `_ctx`, `Combatant`, `apply_concentration`, `test_cavalier.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.13229018492176386 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `ctx_5`, `apply_soulknife`, `test_spells.py`, `run_combat`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_samurai.py`, `_pj`, `RngMax`, `Arquitectura de `dnd_sim``, `test_magical.py`, `test_attach.py`, `RngExplota`, `SaveResult`, `pj_picaro`, `test_conditions.py`, `_mon`, `test_scout_sudden_strike.py`, `_revienta`, `test_parry.py`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `apply_phantom`, `test_sustituir_ataque.py`, `load_monster`, `test_mastermind_misdirection.py`, `test_beast.py`, `test_champion.py`, `Condition`, `test_death.py`, `test_mastermind_tactics.py`, `apply_fighter`, `_escudo_partida`, `test_battle_master.py`, `apply_inquisitive`, `PsiBulwarkAction`, `LegendaryState`, `test_checks_escapes.py`, `_ataque_carga`, `test_enlarge.py`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `PlayerCharacter`, `stub_salvacion`, `loader.py`, `test_undead_fortitude.py`, `inflict_damage`, `test_mastery.py`, `consumir_marcas`, `psionic_dice_count`, `pj`, `_parchea_ataque`, `test_rune_knight.py`, `_commanda`, `test_martial_advantage.py`, `roll_modifiers.py`, `test_invisibility.py`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `attack_modifiers`, `test_phantom_deaths_friend.py`, `test_superior_invisibility.py`, `check_modifiers`, `test_assassin_envenom.py`, `helpers/__init__.py`, `test_traits.py`, `test_soulknife_veil.py`, `_ctx`, `Combatant`, `build_spell_actions`, `Receta para añadir una subclase del Rogue`, `test_cavalier.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 340 files · ~298,743 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5598 nodes · 21140 edges · 187 communities (139 shown, 48 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3201 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1d1eb6e1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- test_storm_herald.py
- AttackRange
- SaveDamage
- .alive
- BattleMasterFeatures
- test_ancestral_guardian.py
- Any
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
- Combatant
- _pj
- test_enlarge.py
- load_monster
- test_attach.py
- test_cavalier.py
- test_area.py
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- FighterFeatures
- test_conditions.py
- puntos.py
- _mon
- pick
- BerserkerFeatures
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- warnings
- encounter.py
- test_parry.py
- test_psi_warrior.py
- traits/__init__.py
- test_assassin_primera_ronda.py
- AtaqueSustituido
- test_magic_resistance.py
- Any
- dorado_datos.py
- helpers/__init__.py
- test_beast.py
- test_extra_damage.py
- random
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- Condition
- Any
- ctx_runas
- run_combat
- test_death.py
- test_world_tree.py
- attack_modifiers
- test_fighter.py
- _escudo_partida
- test_battle_master.py
- argparse
- rules/classes/__init__.py
- test_inquisitive_eye_for_weakness.py
- parse_usage
- test_multiattack.py
- PsiBulwarkAction
- dnd_sim/__init__.py
- test_backgrounds.py
- _duelo
- apply_condition
- _ataque_carga
- loader.py
- fighter/__init__.py
- GiantsMightAction
- Attack
- test_phantom_ghost_walk.py
- Any
- SoulknifeFeatures
- test_scout_ambush_master.py
- Abilities
- Any
- test_assassin_death_strike.py
- WildHeartFeatures
- apply_class
- legendary_parser.py
- _guardado
- test_undead_fortitude.py
- ActionType
- _con_estilo
- _marcado
- test_soulknife_knack.py
- apply_cavalier
- apply_eldritch_knight
- _bajo_golpe
- _invocada
- DnD Sim
- SuddenStrikeAction
- _parchea_ataque
- test_soulknife_homing.py
- AttachOnHitEffect
- test_sneak_attack.py
- hooks
- _ctx
- BattleragerFeatures
- Monster
- ActionUsage
- aplicar_lanzamiento
- test_phantom_tokens.py
- test_hechizos_pj.py
- verificar.py
- re
- roll_initiative
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- BarbarianFeatures
- psionic_dice_count
- GiantFeatures
- _tormenta
- apply_fighter
- test_arquitectura.py
- test_giant.py
- .execute
- test_traits.py
- test_superior_invisibility.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- json
- _de
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ConditionTracker
- capas.py
- .on_turn_start
- build_spell_actions
- TODO — DnDBalancer / dnd_sim
- estado.py
- test_assassin_iniciativa.py
- Receta para añadir una subclase del Rogue
- Any
- _RngBajo
- __dir__
- __getattr__
- test_sin_subclase_el_dano_no_consulta_ataques_especiales
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 278 edges
4. `Condition` - 273 edges
5. `Attack` - 266 edges
6. `attack_roll()` - 227 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 210 edges
9. `pick()` - 182 edges
10. `pj_picaro()` - 177 edges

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

## Communities (187 total, 48 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.07
Nodes (16): GhostWalkAction, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17), Alta (+8 more)

### Community 1 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (34): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+26 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "SaveDamage"
Cohesion: 0.05
Nodes (25): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), _save_condition_effects(), _sentence_with() (+17 more)

### Community 4 - ".alive"
Cohesion: 0.03
Nodes (14): _objetivos_impel(), WildMagicFeatures, _aliados_heridos(), _en_10_pies(), _armas_melee_de(), CavalierFeatures, RuneKnightFeatures, _avisar_ataque_especial_marca() (+6 more)

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.11
Nodes (5): _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), _trait()

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "Any"
Cohesion: 0.05
Nodes (11): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3) (+3 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.11
Nodes (25): apply_soulknife(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre() (+17 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (44): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+36 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (34): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.08
Nodes (25): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego() (+17 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (22): ConditionInstance, debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "SpellSlots"
Cohesion: 0.15
Nodes (22): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+14 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (40): MultiattackAction, modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick() (+32 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.13
Nodes (31): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+23 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (33): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+25 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.06
Nodes (67): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion(), _decision() (+59 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "Combatant"
Cohesion: 0.09
Nodes (11): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+3 more)

### Community 23 - "_pj"
Cohesion: 0.05
Nodes (73): ability_check_bonus(), apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+65 more)

### Community 24 - "test_enlarge.py"
Cohesion: 0.10
Nodes (25): parse_spellcasting(), _accion_ataque(), Spellcasting, _accion(), _ataque(), _datos(), _duergar(), _ogro() (+17 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (31): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+23 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.13
Nodes (32): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10() (+24 more)

### Community 28 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "pj_picaro"
Cohesion: 0.05
Nodes (78): normalize_tool(), apply_rogue(), apply_assassin(), apply_mastermind(), apply_scout(), CheckModifiers, Master of Intrigue (3), _assassin() (+70 more)

### Community 32 - "BeastFeatures"
Cohesion: 0.05
Nodes (9): BeastFeatures, CallTheHuntBonus, _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado() (+1 more)

### Community 33 - "FighterFeatures"
Cohesion: 0.09
Nodes (4): SecondWindAction, _en_5_pies(), FighterFeatures, _rasgo()

### Community 34 - "test_conditions.py"
Cohesion: 0.14
Nodes (23): _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_enum_no_contiene_condiciones_excluidas(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica() (+15 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.08
Nodes (48): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+40 more)

### Community 37 - "pick"
Cohesion: 0.03
Nodes (39): Paquetes con fachada, roll_dice(), DamageType, parse_damage_type(), pick(), _objetivo_enganche(), valid_targets(), _dano_extra_de_arma() (+31 more)

### Community 38 - "BerserkerFeatures"
Cohesion: 0.09
Nodes (12): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), _armas_melee_de(), BerserkerFeatures, test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb() (+4 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.05
Nodes (45): _actualizar_distancia(), _bonus_defensivo(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+37 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "warnings"
Cohesion: 0.11
Nodes (9): _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack() (+1 more)

### Community 43 - "encounter.py"
Cohesion: 0.11
Nodes (15): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+7 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (19): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+11 more)

### Community 46 - "traits/__init__.py"
Cohesion: 0.05
Nodes (18): CunningHideAction, SteadyAimAction, aliados_capaces(), BloodFrenzy, _condicion_posicional(), MartialAdvantage, PackTactics, _es_radiante() (+10 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.05
Nodes (47): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+39 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (32): save_modifiers(), ctx_quieto(), test_inmovilizado_da_desventaja_solo_en_des(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _objetivo(), _spell_data(), _spellcasting(), _tasa() (+24 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (21): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+13 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (60): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+52 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "random"
Cohesion: 0.07
Nodes (40): parse_escape(), _skills_for(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+32 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (41): apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+33 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_races.py"
Cohesion: 0.06
Nodes (32): Race, _cache_path(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+24 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "Condition"
Cohesion: 0.12
Nodes (26): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+18 more)

### Community 66 - "Any"
Cohesion: 0.14
Nodes (7): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto()

### Community 67 - "ctx_runas"
Cohesion: 0.12
Nodes (16): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+8 more)

### Community 68 - "run_combat"
Cohesion: 0.23
Nodes (10): run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+2 more)

### Community 69 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - "test_world_tree.py"
Cohesion: 0.07
Nodes (32): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+24 more)

### Community 71 - "attack_modifiers"
Cohesion: 0.15
Nodes (33): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+25 more)

### Community 72 - "test_fighter.py"
Cohesion: 0.08
Nodes (66): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas(), _save_fallada(), _saving_nueva(), _second_wind() (+58 more)

### Community 73 - "_escudo_partida"
Cohesion: 0.14
Nodes (16): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+8 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (106): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+98 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (13): ChampionFeatures, EldritchKnightFeatures, RogueFeatures, AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction, PhantomFeatures (+5 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "parse_usage"
Cohesion: 0.16
Nodes (11): _resistencia_legendaria(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso(), _usage() (+3 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.19
Nodes (13): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+5 more)

### Community 81 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (30): ability_mod(), normalize_ability(), CombatState, proficiency_bonus(), _clean(), normalize_skill(), skill_ability(), _parse_proficiencies() (+22 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (17): Background, get_background(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "_duelo"
Cohesion: 0.21
Nodes (18): resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo(), test_dos_ventajas_y_una_desventaja_se_anulan(), test_los_indicadores_estaticos_siguen_funcionando_y_se_combinan() (+10 more)

### Community 84 - "apply_condition"
Cohesion: 0.04
Nodes (100): has_escape_text(), intentar_desenganche(), ability_check(), apply_condition(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar() (+92 more)

### Community 85 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 86 - "loader.py"
Cohesion: 0.15
Nodes (10): parse_range_type(), _build_legendary(), _damage_type(), _extra_damage(), _norm_name(), _parse_regular_attack(), _save_riders(), damage_dice_of() (+2 more)

### Community 87 - "fighter/__init__.py"
Cohesion: 0.11
Nodes (13): SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, _def_mago_falso(), _registrar_mago_falso() (+5 more)

### Community 88 - "GiantsMightAction"
Cohesion: 0.16
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 89 - "Attack"
Cohesion: 0.07
Nodes (53): D20Result, RollMode, attack_roll(), _renunciar_ventaja(), _mode_tag(), _preparar_tirada(), Attack, fijar() (+45 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "Any"
Cohesion: 0.13
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.07
Nodes (34): Abilities, _tag_modificadores(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate() (+26 more)

### Community 95 - "Any"
Cohesion: 0.13
Nodes (9): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _infusion(), _pendiente(), _retribucion() (+1 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.07
Nodes (51): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+43 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.16
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 98 - "apply_class"
Cohesion: 0.13
Nodes (22): apply_class(), test_apply_class_equivalente_a_apply_battle_master(), test_registro_de_subclase_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_subclase_de_rogue_inexistente_da_value_error(), _registrar_subclase_falsa() (+14 more)

### Community 99 - "legendary_parser.py"
Cohesion: 0.09
Nodes (16): parse_condition_effects(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+8 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (32): roll_d20(), log_line(), sample(), ActionType, AttackEntry, CombatAction, _en_5_pies(), _flores() (+24 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 105 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 106 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 108 - "_bajo_golpe"
Cohesion: 0.25
Nodes (17): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 109 - "_invocada"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "SuddenStrikeAction"
Cohesion: 0.08
Nodes (12): SuddenStrikeAction, _mods_fijos(), Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything) (+4 more)

### Community 112 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 113 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 114 - "AttachOnHitEffect"
Cohesion: 0.15
Nodes (5): parse_attach_effects(), _build_traits(), Attach, AttachOnHitEffect, _ya_cegado_por()

### Community 115 - "test_sneak_attack.py"
Cohesion: 0.11
Nodes (35): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+27 more)

### Community 116 - "hooks"
Cohesion: 0.09
Nodes (18): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_rasgo(), daño_base_arma() (+10 more)

### Community 117 - "_ctx"
Cohesion: 0.12
Nodes (40): _ctx(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+32 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (87): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo() (+79 more)

### Community 121 - "ActionUsage"
Cohesion: 0.11
Nodes (16): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente() (+8 more)

### Community 122 - "aplicar_lanzamiento"
Cohesion: 0.21
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 123 - "test_phantom_tokens.py"
Cohesion: 0.24
Nodes (12): _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket(), test_tokens_puede_rechazar_el_trinket_sin_gastar_la_reaccion() (+4 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.09
Nodes (31): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _guerrero() (+23 more)

### Community 125 - "verificar.py"
Cohesion: 0.40
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 126 - "re"
Cohesion: 0.14
Nodes (7): doblar_dados(), has_condition_text(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 127 - "roll_initiative"
Cohesion: 0.22
Nodes (11): roll_initiative(), Champion (PHB 2024), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.04
Nodes (25): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), remove_invisibility_on_action(), HealAction, _romper_invisibilidad_al_lanzar() (+17 more)

### Community 133 - "psionic_dice_count"
Cohesion: 0.12
Nodes (12): psionic_dice_count(), psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia() (+4 more)

### Community 135 - "_tormenta"
Cohesion: 0.18
Nodes (10): _accion_storm(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_guards_sin_rng_no_consultan_pick(), test_storm_integra_con_attack_modifiers_del_motor(), test_storm_no_es_elegible_sin_usos_o_sin_runa_conocida() (+2 more)

### Community 136 - "apply_fighter"
Cohesion: 0.06
Nodes (23): apply_fighter(), apply_samurai(), SamuraiFeatures, test_sin_subclase_no_se_registra_la_accion_rally(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+15 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "test_giant.py"
Cohesion: 0.10
Nodes (23): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+15 more)

### Community 143 - "test_traits.py"
Cohesion: 0.05
Nodes (40): _avisar_ganchos_de_turno(), check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_objetivo() (+32 more)

### Community 144 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 147 - "json"
Cohesion: 0.13
Nodes (13): _fetch_class_spells(), load_class_spell_list(), 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes() (+5 more)

### Community 148 - "_de"
Cohesion: 0.09
Nodes (6): _contexto(), _de(), ActionSurgeAction, FeintingAttackAction, _aliados(), _rasgo()

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 175 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 176 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.20
Nodes (9): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE, TODO — DnDBalancer / dnd_sim (+1 more)

### Community 177 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 178 - "test_assassin_iniciativa.py"
Cohesion: 0.39
Nodes (5): d20(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 179 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

## Knowledge Gaps
- **48 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_storm_herald.py`, `AttackRange`, `SaveDamage`, `test_relentless.py`, `psionic_dice_count`, `test_ancestral_guardian.py`, `_tormenta`, `apply_fighter`, `test_spells.py`, `test_lair.py`, `test_giant.py`, `apply_rune_knight`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `test_superior_invisibility.py`, `test_enlarge.py`, `test_attach.py`, `test_cavalier.py`, `test_area.py`, `pj_picaro`, `test_conditions.py`, `_mon`, `BerserkerFeatures`, `_revienta`, `test_parry.py`, `test_psi_warrior.py`, `build_spell_actions`, `AtaqueSustituido`, `test_magic_resistance.py`, `test_beast.py`, `test_extra_damage.py`, `random`, `test_sin_subclase_el_dano_no_consulta_ataques_especiales`, `test_champion.py`, `test_races.py`, `Condition`, `ctx_runas`, `test_death.py`, `test_world_tree.py`, `test_fighter.py`, `_escudo_partida`, `test_battle_master.py`, `rules/classes/__init__.py`, `test_multiattack.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `_duelo`, `apply_condition`, `GiantsMightAction`, `Attack`, `Abilities`, `apply_class`, `test_undead_fortitude.py`, `_con_estilo`, `apply_cavalier`, `apply_eldritch_knight`, `_invocada`, `test_sneak_attack.py`, `_ctx`, `Monster`, `roll_initiative`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_storm_herald.py`, `AttackRange`, `SaveDamage`, `BarbarianFeatures`, `.alive`, `BattleMasterFeatures`, `CombatContext`, `apply_fighter`, `_tormenta`, `test_lair.py`, `test_giant.py`, `apply_rune_knight`, `test_legendary.py`, `test_utility.py`, `test_traits.py`, `test_eldritch_knight.py`, `SpellSlots`, `test_samurai.py`, `test_superior_invisibility.py`, `RngMax`, `Combatant`, `test_enlarge.py`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `ConditionTracker`, `pj_picaro`, `BeastFeatures`, `test_conditions.py`, `_mon`, `pick`, `BerserkerFeatures`, `combat/attack.py`, `warnings`, `test_parry.py`, `test_psi_warrior.py`, `traits/__init__.py`, `test_assassin_primera_ronda.py`, `test_spells.py`, `test_magic_resistance.py`, `test_beast.py`, `random`, `test_champion.py`, `test_loader_actions.py`, `ctx_runas`, `test_world_tree.py`, `attack_modifiers`, `test_battle_master.py`, `rules/classes/__init__.py`, `dnd_sim/__init__.py`, `apply_condition`, `_ataque_carga`, `loader.py`, `Attack`, `test_phantom_ghost_walk.py`, `Abilities`, `test_assassin_death_strike.py`, `WildHeartFeatures`, `legendary_parser.py`, `_guardado`, `ActionType`, `_marcado`, `_bajo_golpe`, `AttachOnHitEffect`, `test_sneak_attack.py`, `hooks`, `_ctx`, `Monster`, `test_hechizos_pj.py`, `re`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_storm_herald.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08232118758434548 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_phantom_deaths_friend.py`, `test_storm_herald.py`, `test_relentless.py`, `_tormenta`, `apply_fighter`, `apply_soulknife`, `test_lair.py`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `test_superior_invisibility.py`, `RngMax`, `Combatant`, `_pj`, `test_enlarge.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `test_area.py`, `test_conditions.py`, `_mon`, `test_scout_sudden_strike.py`, `combat/attack.py`, `_revienta`, `test_parry.py`, `test_psi_warrior.py`, `test_spells.py`, `test_assassin_primera_ronda.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `build_spell_actions`, `Receta para añadir una subclase del Rogue`, `helpers/__init__.py`, `test_beast.py`, `test_sin_subclase_el_dano_no_consulta_ataques_especiales`, `test_champion.py`, `Condition`, `ctx_runas`, `test_death.py`, `attack_modifiers`, `test_fighter.py`, `_escudo_partida`, `test_battle_master.py`, `test_inquisitive_eye_for_weakness.py`, `PsiBulwarkAction`, `dnd_sim/__init__.py`, `_duelo`, `apply_condition`, `_ataque_carga`, `loader.py`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `Abilities`, `test_assassin_death_strike.py`, `test_undead_fortitude.py`, `_marcado`, `_bajo_golpe`, `_invocada`, `_parchea_ataque`, `test_soulknife_homing.py`, `test_sneak_attack.py`, `_ctx`, `test_phantom_tokens.py`, `test_hechizos_pj.py`, `roll_initiative`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
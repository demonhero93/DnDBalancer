# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 337 files · ~296,289 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5534 nodes · 20877 edges · 150 communities (129 shown, 21 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3177 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0e6ccebc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- apply_condition
- test_berserker.py
- condition_parser.py
- inflict_damage
- Puntos de extensión de dnd_sim
- test_ancestral_guardian.py
- RogueFeatures
- ZealotFeatures
- test_spells.py
- test_lair.py
- RuneKnightFeatures
- Condition
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- test_battlerager.py
- StormHeraldFeatures
- test_samurai.py
- _escudo_partida
- AttackRange
- RngMax
- Combatant
- apply_barbarian
- ctx_runas
- load_monster
- test_attach.py
- test_cavalier.py
- skill_check
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- _invocada
- test_conditions.py
- puntos.py
- test_wild_heart.py
- begin_turn
- Any
- test_scout_sudden_strike.py
- test_mastery.py
- _revienta
- trait_parser.py
- run_combat
- test_parry.py
- TelekineticMasterAction
- Trait
- test_phantom_tokens.py
- AtaqueSustituido
- test_magic_resistance.py
- dnd_sim/__init__.py
- dorado_datos.py
- test_mastermind_misdirection.py
- _ctx
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- load_class_spell_list
- MastermindFeatures
- test_rune_knight.py
- test_area.py
- saving_throw
- test_multiattack.py
- test_death.py
- test_sneak_attack.py
- _mon
- _trait
- attack_modifiers
- test_battle_master.py
- argparse
- BattleragerFeatures
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- normalize_skill
- PsiBulwarkAction
- loader.py
- test_backgrounds.py
- rules/classes/__init__.py
- test_checks_escapes.py
- test_pack_tactics.py
- AttackAction
- test_assassin_envenom.py
- json
- test_world_tree.py
- test_phantom_ghost_walk.py
- apply_rune_knight
- CombatState
- test_scout_ambush_master.py
- Abilities
- WildMagicFeatures
- test_assassin_death_strike.py
- Paquetes con fachada
- classes/base.py
- legendary_parser.py
- test_psi_warrior.py
- test_undead_fortitude.py
- ActionType
- _con_estilo
- test_relentless.py
- psionic_die_sides
- Attack
- attack_damage.py
- psionic_dice_count
- test_wild_magic.py
- DnD Sim
- ConditionAction
- random
- WildHeartFeatures
- FighterFeatures
- test_martial_advantage.py
- hooks
- check_modifiers
- fighter/__init__.py
- helpers/__init__.py
- Monster
- ActionUsage
- multiattack_parser.py
- test_enlarge.py
- PJSpellAction
- verificar.py
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- test_phantom_deaths_friend.py
- TurnResources
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- apply_psi_warrior
- capas.py
- apply_fighter
- test_arquitectura.py
- _pj
- .ataque_de_oportunidad
- test_traits.py
- _RngBajo
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dorado.py
- pick
- runic_shield_uses
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ctx_recursos
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 274 edges
4. `Condition` - 273 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 204 edges
9. `pick()` - 176 edges
10. `pj_picaro()` - 168 edges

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

## Communities (150 total, 21 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.10
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 1 - "apply_condition"
Cohesion: 0.09
Nodes (35): apply_condition(), _as_condition(), _condicion_bloqueada(), _contar(), end_turn(), _label(), ctx_5(), _ghoul() (+27 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 4 - "inflict_damage"
Cohesion: 0.04
Nodes (25): DamageType, parse_damage_type(), _objetivo_enganche(), valid_targets(), _dano_extra_de_arma(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng (+17 more)

### Community 5 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (10): CallTheHuntBonus, _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, ChampionFeatures, EldritchKnightFeatures (+2 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (26): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+18 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (9): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, SuddenStrikeAction, RepeatSave, _eludir_ventaja(), Eye for Weakness (17) (+1 more)

### Community 8 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 9 - "test_spells.py"
Cohesion: 0.10
Nodes (62): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+54 more)

### Community 10 - "test_lair.py"
Cohesion: 0.06
Nodes (37): _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+29 more)

### Community 12 - "Condition"
Cohesion: 0.05
Nodes (66): Condition, ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion() (+58 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.06
Nodes (59): spell_slots_for(), SpellcastingDef, SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, preparar_hechizos() (+51 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.05
Nodes (65): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), _condiciones(), _hooks(), _instancias() (+57 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.13
Nodes (31): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+23 more)

### Community 17 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 18 - "test_samurai.py"
Cohesion: 0.06
Nodes (49): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, _capturador(), _contador_pick(), _enemigo(), _samurai() (+41 more)

### Community 19 - "_escudo_partida"
Cohesion: 0.11
Nodes (18): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+10 more)

### Community 20 - "AttackRange"
Cohesion: 0.06
Nodes (76): AttackRange, WarriorHealAction, SaveResult, falla(), espia(), _accion(), _decision(), espia() (+68 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (57): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, SaveModifiers, _resultado() (+49 more)

### Community 24 - "ctx_runas"
Cohesion: 0.07
Nodes (30): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+22 more)

### Community 25 - "load_monster"
Cohesion: 0.07
Nodes (33): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+25 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (84): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque() (+76 more)

### Community 28 - "skill_check"
Cohesion: 0.14
Nodes (12): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), test_la_ventaja_de_atletismo_se_anula_con_desventaja(), _check_fijo() (+4 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.05
Nodes (36): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+28 more)

### Community 30 - "fighter.py"
Cohesion: 0.07
Nodes (22): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), giants_might_die_sides() (+14 more)

### Community 31 - "pj_picaro"
Cohesion: 0.05
Nodes (85): apply_rogue(), apply_phantom(), apply_scout(), apply_soulknife(), CheckModifiers, test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+77 more)

### Community 33 - "_invocada"
Cohesion: 0.16
Nodes (13): RuneInvokeAction, modificar_prueba(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+5 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.11
Nodes (40): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+32 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (36): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+28 more)

### Community 37 - "begin_turn"
Cohesion: 0.25
Nodes (14): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 38 - "Any"
Cohesion: 0.10
Nodes (8): Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "trait_parser.py"
Cohesion: 0.25
Nodes (3): _declara_uso(), _entradas(), _usage()

### Community 43 - "run_combat"
Cohesion: 0.07
Nodes (26): d20(), roll_d20(), combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar() (+18 more)

### Community 44 - "test_parry.py"
Cohesion: 0.16
Nodes (28): parse_traits(), pj_parry(), test_una_descripcion_no_interpretable_no_aporta_daño(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia() (+20 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "Trait"
Cohesion: 0.02
Nodes (20): Attach, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+12 more)

### Community 47 - "test_phantom_tokens.py"
Cohesion: 0.05
Nodes (37): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+29 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.23
Nodes (8): AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (30): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+22 more)

### Community 50 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (19): ability_mod(), BarbarianFeatures, RageAction, _rasgo(), FormOfTheBeast, NaturalWeapon, GiantFeatures, MightyImpelAction (+11 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (13): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+5 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (59): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.06
Nodes (24): has_escape_text(), parse_escape(), _skills_for(), ability_check_bonus(), skill_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), ctx_skills() (+16 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (43): heroic_rally_amount(), apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+35 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_race(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (34): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+26 more)

### Community 66 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 67 - "saving_throw"
Cohesion: 0.05
Nodes (30): _apply_condition_riders(), _log_target(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), legendary_resistance() (+22 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "test_sneak_attack.py"
Cohesion: 0.35
Nodes (12): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+4 more)

### Community 71 - "_mon"
Cohesion: 0.12
Nodes (31): _fijar_fallo_reaccion(), _fijar_salvacion(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido(), test_apply_requiere_clase_barbara(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados() (+23 more)

### Community 72 - "_trait"
Cohesion: 0.13
Nodes (38): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+30 more)

### Community 73 - "attack_modifiers"
Cohesion: 0.15
Nodes (33): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+25 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (113): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+105 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+9 more)

### Community 79 - "normalize_skill"
Cohesion: 0.19
Nodes (5): _clean(), normalize_skill(), skill_ability(), _elegir_expertise(), _validar_habilidades()

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.14
Nodes (19): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+11 more)

### Community 81 - "loader.py"
Cohesion: 0.08
Nodes (24): normalize_ability(), parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+16 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "rules/classes/__init__.py"
Cohesion: 0.02
Nodes (42): normalize_tool(), SubclassDef, apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, apply_mastermind(), PhantomFeatures (+34 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (44): ability_check(), attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _data(), _duelo(), _load() (+36 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "AttackAction"
Cohesion: 0.12
Nodes (10): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AttackAction, SaveAction, CombatantType (+2 more)

### Community 87 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 88 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), get_trait(), MonsterNotFoundError, NetworkError (+1 more)

### Community 89 - "test_world_tree.py"
Cohesion: 0.08
Nodes (29): _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+21 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "apply_rune_knight"
Cohesion: 0.11
Nodes (20): rune_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_cloud_rune_con_pick_no_no_redirige() (+12 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.05
Nodes (55): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+47 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (9): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _pendiente(), _retribucion(), _sombra(), _teletransporte() (+1 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.08
Nodes (40): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+32 more)

### Community 97 - "Paquetes con fachada"
Cohesion: 0.18
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Paquetes con fachada (+2 more)

### Community 98 - "classes/base.py"
Cohesion: 0.22
Nodes (6): ClassDef, normalize_class_name(), _params_de(), register_class(), test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 99 - "legendary_parser.py"
Cohesion: 0.07
Nodes (19): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+11 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (14): _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+6 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (19): roll_dice(), log_line(), proficiency_bonus(), sample(), ActionType, AttackEntry, CombatAction, WeaponAttackAction (+11 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 105 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (52): D20Result, RollMode, attack_roll(), Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo() (+44 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.12
Nodes (12): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit() (+4 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (30): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+22 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 112 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 114 - "FighterFeatures"
Cohesion: 0.08
Nodes (5): ActionSurgeAction, _en_5_pies(), _es_aliado(), FighterFeatures, _rasgo()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "hooks"
Cohesion: 0.11
Nodes (13): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma() (+5 more)

### Community 117 - "check_modifiers"
Cohesion: 0.25
Nodes (7): check_modifiers(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos()

### Community 119 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (22): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+14 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (77): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+69 more)

### Community 121 - "ActionUsage"
Cohesion: 0.10
Nodes (23): ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 123 - "test_enlarge.py"
Cohesion: 0.24
Nodes (15): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+7 more)

### Community 124 - "PJSpellAction"
Cohesion: 0.11
Nodes (12): PJSpellAction, hechizo_soportado(), _legal(), DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, Pícaro: pendientes reales (+4 more)

### Community 125 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "TurnResources"
Cohesion: 0.16
Nodes (14): TurnResources, remove_invisibility_on_action(), test_feinting_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_rally_es_elegible_con_bonus_libre_y_decision_aleatoria(), _RngNo, _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad() (+6 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.08
Nodes (14): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction, SpellFixedDamageAction, SpellStateAction (+6 more)

### Community 133 - "apply_psi_warrior"
Cohesion: 0.16
Nodes (5): apply_psi_warrior(), PsiWarriorFeatures, test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 134 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 136 - "apply_fighter"
Cohesion: 0.08
Nodes (35): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+27 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_pj"
Cohesion: 0.05
Nodes (67): apply_giant(), apply_class(), test_apply_class_nivel_2_da_value_error(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+59 more)

### Community 141 - ".ataque_de_oportunidad"
Cohesion: 0.14
Nodes (11): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+3 more)

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 147 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 148 - "pick"
Cohesion: 0.03
Nodes (27): pick(), actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), _armas_melee_de(), BerserkerFeatures, _con_beneficio(), _aliados_heridos() (+19 more)

### Community 154 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `apply_condition`, `test_berserker.py`, `CombatContext`, `TurnResources`, `apply_psi_warrior`, `test_ancestral_guardian.py`, `apply_fighter`, `test_spells.py`, `test_lair.py`, `Condition`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `_escudo_partida`, `AttackRange`, `apply_barbarian`, `ctx_runas`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `skill_check`, `pj_picaro`, `_invocada`, `test_conditions.py`, `test_wild_heart.py`, `begin_turn`, `_revienta`, `run_combat`, `test_parry.py`, `TelekineticMasterAction`, `AtaqueSustituido`, `test_magic_resistance.py`, `_ctx`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `test_area.py`, `test_multiattack.py`, `test_death.py`, `_mon`, `_trait`, `test_battle_master.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `rules/classes/__init__.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `test_world_tree.py`, `apply_rune_knight`, `classes/base.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `_con_estilo`, `test_relentless.py`, `Attack`, `test_wild_magic.py`, `ConditionAction`, `random`, `test_martial_advantage.py`, `check_modifiers`, `Monster`, `test_enlarge.py`, `test_call_the_hunt_ordern_de_rng_forma_luego_aliados`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `apply_condition`, `inflict_damage`, `Puntos de extensión de dnd_sim`, `test_ancestral_guardian.py`, `apply_psi_warrior`, `ZealotFeatures`, `RogueFeatures`, `RuneKnightFeatures`, `test_traits.py`, `StormHeraldFeatures`, `test_samurai.py`, `pick`, `BeastFeatures`, `trait_parser.py`, `test_parry.py`, `AtaqueSustituido`, `dnd_sim/__init__.py`, `MastermindFeatures`, `BattleragerFeatures`, `rules/classes/__init__.py`, `WildMagicFeatures`, `Paquetes con fachada`, `ActionType`, `WildHeartFeatures`, `FighterFeatures`, `hooks`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `apply_condition` be split into smaller, more focused modules?**
  _Cohesion score 0.09191919191919191 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `apply_condition`, `test_berserker.py`, `condition_parser.py`, `inflict_damage`, `Puntos de extensión de dnd_sim`, `apply_psi_warrior`, `RogueFeatures`, `CombatContext`, `test_spells.py`, `test_lair.py`, `RuneKnightFeatures`, `_pj`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `TurnResources`, `StormHeraldFeatures`, `test_samurai.py`, `test_traits.py`, `pick`, `RngMax`, `Combatant`, `ctx_runas`, `test_attach.py`, `test_cavalier.py`, `skill_check`, `spell_parser.py`, `pj_picaro`, `test_conditions.py`, `test_wild_heart.py`, `test_mastery.py`, `test_parry.py`, `TelekineticMasterAction`, `Trait`, `test_magic_resistance.py`, `dnd_sim/__init__.py`, `_ctx`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `saving_throw`, `test_sneak_attack.py`, `_mon`, `attack_modifiers`, `test_battle_master.py`, `PsiBulwarkAction`, `loader.py`, `rules/classes/__init__.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `AttackAction`, `test_assassin_envenom.py`, `test_world_tree.py`, `test_phantom_ghost_walk.py`, `apply_rune_knight`, `Abilities`, `test_assassin_death_strike.py`, `legendary_parser.py`, `test_psi_warrior.py`, `ActionType`, `Attack`, `psionic_dice_count`, `WildHeartFeatures`, `hooks`, `check_modifiers`, `helpers/__init__.py`, `Monster`, `test_enlarge.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
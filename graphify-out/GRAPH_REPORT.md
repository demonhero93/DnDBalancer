# Graph Report - DnDBalancer  (2026-12-02)

## Corpus Check
- 333 files · ~292,780 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5461 nodes · 20645 edges · 153 communities (134 shown, 19 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3155 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `47a4bb67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- _mon
- AttackRange
- condition_parser.py
- ArcaneArcherFeatures
- BattleMasterFeatures
- test_ancestral_guardian.py
- Any
- test_battlerager.py
- test_spells.py
- ActionSurgeAction
- RuneKnightFeatures
- test_utility.py
- test_legendary.py
- preparar_hechizos
- test_eldritch_knight.py
- PJSpellAction
- test_hechizos_pj.py
- test_samurai.py
- test_races.py
- test_zealot.py
- RngMax
- Combatant
- apply_barbarian
- begin_turn
- load_monster
- test_attach.py
- test_cavalier.py
- test_scout.py
- spell_parser.py
- fighter.py
- helpers/__init__.py
- BeastFeatures
- Detalle por flag
- apply_condition
- puntos.py
- Spellcasting
- attack_modifiers
- rules/classes/__init__.py
- test_magical.py
- test_mastery.py
- _revienta
- loader.py
- encounter.py
- attack_roll
- TelekineticMasterAction
- hooks
- apply_phantom
- test_giant.py
- test_magic_resistance.py
- test_condition_immunities.py
- dorado_datos.py
- test_mastermind_misdirection.py
- _ctx
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- test_rune_knight.py
- SaveDamage
- test_lair.py
- test_multiattack.py
- apply_eldritch_knight
- inflict_damage
- apply_fighter
- apply_beast
- test_azer.py
- _commanda
- argparse
- test_assassin_primera_ronda.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- dnd_sim/__init__.py
- test_psi_warrior.py
- _parse_regular_attack
- test_backgrounds.py
- consumir_marcas
- test_checks_escapes.py
- RollMode
- lair_loader.py
- AncestralGuardianFeatures
- StormHeraldFeatures
- _pj
- test_phantom_ghost_walk.py
- test_cloud_rune_guards_sin_rng
- CombatState
- test_scout_ambush_master.py
- run_combat
- WildMagicFeatures
- test_assassin_death_strike.py
- Trait
- BarbarianFeatures
- legendary_parser.py
- psionic_dice_count
- test_undead_fortitude.py
- Any
- _con_estilo
- SpellSlots
- apply_psi_warrior
- Attack
- attack_damage.py
- _bajo_golpe
- test_relentless.py
- DnD Sim
- test_enlarge.py
- random
- WildHeartFeatures
- apply_champion
- test_martial_advantage.py
- test_battle_master.py
- roll_modifiers.py
- SamuraiFeatures
- WorldTreeFeatures
- Monster
- ActionUsage
- GiantFeatures
- Condition
- _load
- verificar.py
- ctx_runas
- ConditionTracker
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- ActionType
- build_spell_actions
- Any
- capas.py
- RuneInvokeAction
- test_fighter.py
- test_arquitectura.py
- giants_might_uses
- apply_class
- caster.py
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- normalize_ability
- test_traits.py
- DamageRecorder
- CallTheHuntBonus
- dorado.py
- pick
- apply_save_damage
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 273 edges
4. `Monster` - 272 edges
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

## Communities (153 total, 19 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 1 - "_mon"
Cohesion: 0.05
Nodes (71): apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+63 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.10
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+6 more)

### Community 4 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _trait()

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.08
Nodes (7): _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.19
Nodes (22): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+14 more)

### Community 7 - "Any"
Cohesion: 0.07
Nodes (6): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), Eye for Weakness (17), test_sneak_attack_dados_por_nivel()

### Community 8 - "test_battlerager.py"
Cohesion: 0.15
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (41): parse_spell(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador() (+33 more)

### Community 10 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (22): ConditionInstance, _agarrando(), ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "preparar_hechizos"
Cohesion: 0.15
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (39): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 17 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (30): construir_acciones(), pj_lanzador(), _caster(), _def_mago_falso(), _enemigo(), _get_spell_fixture(), _guerrero(), _hechizo() (+22 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.07
Nodes (46): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+38 more)

### Community 19 - "test_races.py"
Cohesion: 0.12
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (81): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _furia_de() (+73 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 22 - "Combatant"
Cohesion: 0.13
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (59): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, CheckModifiers, SaveModifiers (+51 more)

### Community 24 - "begin_turn"
Cohesion: 0.18
Nodes (16): begin_turn(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+8 more)

### Community 25 - "load_monster"
Cohesion: 0.13
Nodes (16): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+8 more)

### Community 26 - "test_attach.py"
Cohesion: 0.13
Nodes (31): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), _espada_fija(), pj_attach() (+23 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (75): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+67 more)

### Community 28 - "test_scout.py"
Cohesion: 0.10
Nodes (15): superior_mobility_bonus(), apply_scout(), _nombres_acciones(), test_apply_class_equivale_a_apply_scout(), test_scout_activa_los_rasgos_por_nivel(), test_scout_exige_la_clase_picaro(), test_scout_exige_nivel_3(), test_scout_no_cambia_las_acciones_del_picaro_base_a_nivel_5() (+7 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+21 more)

### Community 31 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (75): apply_rogue(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito() (+67 more)

### Community 33 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "apply_condition"
Cohesion: 0.09
Nodes (52): Abilities, _apply_condition_riders(), apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), abilities() (+44 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "Spellcasting"
Cohesion: 0.11
Nodes (14): parse_spellcasting(), _accion_ataque(), _accion_condicion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio() (+6 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.32
Nodes (14): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+6 more)

### Community 38 - "rules/classes/__init__.py"
Cohesion: 0.02
Nodes (33): normalize_tool(), Attach, SubclassDef, EldritchKnightFeatures, RogueFeatures, apply_assassin(), AssassinFeatures, apply_inquisitive() (+25 more)

### Community 39 - "test_magical.py"
Cohesion: 0.14
Nodes (19): spell_action(), _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost() (+11 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "loader.py"
Cohesion: 0.05
Nodes (28): parse_range_type(), _resistencia_legendaria(), _apply_enlarged_damage(), _build_traits(), _extract_multiattack_alternatives(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+20 more)

### Community 43 - "encounter.py"
Cohesion: 0.05
Nodes (24): combat_finished(), living_teams(), _objetivo_enganche(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar() (+16 more)

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (19): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (16): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+8 more)

### Community 46 - "hooks"
Cohesion: 0.16
Nodes (9): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma() (+1 more)

### Community 47 - "apply_phantom"
Cohesion: 0.09
Nodes (28): tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto(), test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia() (+20 more)

### Community 48 - "test_giant.py"
Cohesion: 0.09
Nodes (25): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+17 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (24): save_modifiers(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan(), test_el_aliento_del_dragon_no_es_magico() (+16 more)

### Community 50 - "test_condition_immunities.py"
Cohesion: 0.16
Nodes (13): ConditionAction, test_la_resistencia_funciona_en_todas_las_rutas(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+5 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (61): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+53 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.29
Nodes (16): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+8 more)

### Community 57 - "test_skills.py"
Cohesion: 0.05
Nodes (36): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+28 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (44): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+36 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 64 - "MastermindFeatures"
Cohesion: 0.07
Nodes (10): MastermindFeatures, MasterOfTacticsAction, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13) (+2 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (68): runes_known_count(), apply_rune_knight(), _accion_storm(), _escudo_partida(), _fuego(), _invocada(), _parchea_escudo(), _parchea_fuego() (+60 more)

### Community 66 - "SaveDamage"
Cohesion: 0.16
Nodes (25): AreaSaveAction, AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _accion_salvacion(), ctx_combat(), pj_area() (+17 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (34): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+26 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 70 - "inflict_damage"
Cohesion: 0.07
Nodes (27): _absorber_pv_temporales(), _avisar_muerte(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica() (+19 more)

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (20): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_permite_acertar_donde_sin_el_bonus_se_fallaria() (+12 more)

### Community 72 - "apply_beast"
Cohesion: 0.13
Nodes (14): apply_beast(), test_apply_beast_sin_clase_da_value_error(), ctx_quieto(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_un_pj_beast_nivel_5_no_supera_la_resistencia(), test_un_pj_beast_nivel_6_dana_completo_al_ghost(), test_condition_action_de_hechizo_pasa_magical() (+6 more)

### Community 73 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 74 - "_commanda"
Cohesion: 0.16
Nodes (18): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+10 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "test_assassin_primera_ronda.py"
Cohesion: 0.08
Nodes (29): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses() (+21 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte() (+9 more)

### Community 79 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (41): ability_mod(), d20(), roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus() (+33 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (20): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error() (+12 more)

### Community 81 - "_parse_regular_attack"
Cohesion: 0.17
Nodes (8): parse_attach_effects(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), damage_dice_of(), damage_options(), ExtraDamage

### Community 82 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "consumir_marcas"
Cohesion: 0.20
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (46): ability_check(), CheckResult, attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake() (+38 more)

### Community 85 - "RollMode"
Cohesion: 0.17
Nodes (18): RollMode, check_modifiers(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), _datos() (+10 more)

### Community 86 - "lair_loader.py"
Cohesion: 0.17
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), SaveAction, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 88 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 89 - "_pj"
Cohesion: 0.04
Nodes (86): ability_check_bonus(), apply_wild_magic(), apply_world_tree(), test_apply_class_nivel_2_da_value_error(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla() (+78 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.18
Nodes (13): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+5 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "run_combat"
Cohesion: 0.06
Nodes (39): run_combat(), _summarize_damage(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), print_report() (+31 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.07
Nodes (50): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+42 more)

### Community 97 - "Trait"
Cohesion: 0.03
Nodes (15): Paquetes con fachada, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+7 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "legendary_parser.py"
Cohesion: 0.09
Nodes (16): parse_condition_effects(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+8 more)

### Community 100 - "psionic_dice_count"
Cohesion: 0.12
Nodes (15): psionic_dice_count(), _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+7 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 102 - "Any"
Cohesion: 0.14
Nodes (7): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto()

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "SpellSlots"
Cohesion: 0.22
Nodes (5): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 105 - "apply_psi_warrior"
Cohesion: 0.16
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (37): D20Result, Attack, _nuevo_ataque(), test_alma_bestial_flag_magical_existe(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo() (+29 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.11
Nodes (12): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_attack_roll() (+4 more)

### Community 108 - "_bajo_golpe"
Cohesion: 0.25
Nodes (17): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 109 - "test_relentless.py"
Cohesion: 0.21
Nodes (10): Relentless, _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless() (+2 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 112 - "random"
Cohesion: 0.16
Nodes (22): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+14 more)

### Community 114 - "apply_champion"
Cohesion: 0.18
Nodes (3): apply_champion(), ChampionFeatures, Champion (PHB 2024)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (98): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _completa() (+90 more)

### Community 117 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (13): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), modificar_prueba(), _modificar_tirada(), _mods_atacante() (+5 more)

### Community 119 - "WorldTreeFeatures"
Cohesion: 0.19
Nodes (4): _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (80): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+72 more)

### Community 121 - "ActionUsage"
Cohesion: 0.10
Nodes (23): ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 123 - "Condition"
Cohesion: 0.16
Nodes (25): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 124 - "_load"
Cohesion: 0.21
Nodes (13): _data(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024(), test_el_lobo_derriba_en_cada_impacto_sin_salvacion() (+5 more)

### Community 125 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 126 - "ctx_runas"
Cohesion: 0.08
Nodes (29): GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+21 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.17
Nodes (16): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), _accion(), _pixie() (+8 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "ActionType"
Cohesion: 0.04
Nodes (27): valid_targets(), ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+19 more)

### Community 132 - "build_spell_actions"
Cohesion: 0.22
Nodes (11): load_class_spell_list(), build_spell_actions(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio() (+3 more)

### Community 133 - "Any"
Cohesion: 0.22
Nodes (4): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion()

### Community 134 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 135 - "RuneInvokeAction"
Cohesion: 0.27
Nodes (7): RuneInvokeAction, test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_rune_invoke_no_elegible_sin_accion_sin_usos_y_sin_runas(), test_una_invocacion_por_runa_aunque_en_nivel_15_haya_dos_usos()

### Community 136 - "test_fighter.py"
Cohesion: 0.07
Nodes (60): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _RngBajo, _save_fallada(), _saving_nueva(), _second_wind() (+52 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "giants_might_uses"
Cohesion: 0.20
Nodes (4): giants_might_uses(), runic_shield_uses(), test_tabla_giants_might_uses_es_el_bonificador_de_competencia(), test_tabla_runic_shield_uses_es_el_bonificador_de_competencia()

### Community 139 - "apply_class"
Cohesion: 0.04
Nodes (46): apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_class(), ClassDef (+38 more)

### Community 140 - "caster.py"
Cohesion: 0.12
Nodes (11): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales() (+3 more)

### Community 141 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (29): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 147 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 148 - "pick"
Cohesion: 0.03
Nodes (26): pick(), _armas_melee_de(), BerserkerFeatures, _objetivos_impel(), _con_beneficio(), _contexto(), _de(), _es_aliado_vivo() (+18 more)

### Community 149 - "apply_save_damage"
Cohesion: 0.14
Nodes (11): _log_target(), apply_save_damage(), _as_combat_context(), _evasion_de(), _inflict_for_save(), _mode_tag(), _outcome_tag(), _reaccion_si_procede() (+3 more)

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `_mon`, `AttackRange`, `test_superior_invisibility.py`, `build_spell_actions`, `test_ancestral_guardian.py`, `test_battlerager.py`, `test_fighter.py`, `test_spells.py`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `test_races.py`, `test_zealot.py`, `apply_barbarian`, `begin_turn`, `test_attach.py`, `test_cavalier.py`, `helpers/__init__.py`, `apply_condition`, `Spellcasting`, `rules/classes/__init__.py`, `test_magical.py`, `_revienta`, `encounter.py`, `attack_roll`, `TelekineticMasterAction`, `test_giant.py`, `test_magic_resistance.py`, `test_condition_immunities.py`, `_ctx`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `test_multiattack.py`, `apply_eldritch_knight`, `inflict_damage`, `apply_fighter`, `apply_beast`, `test_azer.py`, `_commanda`, `test_psi_warrior.py`, `test_backgrounds.py`, `test_checks_escapes.py`, `RollMode`, `test_cloud_rune_guards_sin_rng`, `psionic_dice_count`, `test_undead_fortitude.py`, `_con_estilo`, `apply_psi_warrior`, `Attack`, `test_relentless.py`, `test_enlarge.py`, `random`, `test_martial_advantage.py`, `test_battle_master.py`, `roll_modifiers.py`, `Monster`, `Condition`, `_load`, `ctx_runas`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `_mon`, `AttackRange`, `condition_parser.py`, `ArcaneArcherFeatures`, `BattleMasterFeatures`, `Any`, `ActionType`, `test_superior_invisibility.py`, `test_spells.py`, `RuneKnightFeatures`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_hechizos_pj.py`, `test_samurai.py`, `pick`, `RngMax`, `Combatant`, `begin_turn`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `helpers/__init__.py`, `apply_condition`, `Spellcasting`, `attack_modifiers`, `rules/classes/__init__.py`, `test_mastery.py`, `loader.py`, `attack_roll`, `TelekineticMasterAction`, `hooks`, `test_giant.py`, `test_magic_resistance.py`, `test_condition_immunities.py`, `_ctx`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `test_lair.py`, `apply_beast`, `test_assassin_primera_ronda.py`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `consumir_marcas`, `test_checks_escapes.py`, `RollMode`, `StormHeraldFeatures`, `_pj`, `test_phantom_ghost_walk.py`, `test_cloud_rune_guards_sin_rng`, `run_combat`, `test_assassin_death_strike.py`, `Trait`, `BarbarianFeatures`, `legendary_parser.py`, `psionic_dice_count`, `apply_psi_warrior`, `Attack`, `_bajo_golpe`, `test_enlarge.py`, `WildHeartFeatures`, `test_battle_master.py`, `roll_modifiers.py`, `SamuraiFeatures`, `WorldTreeFeatures`, `Monster`, `ctx_runas`, `ConditionTracker`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `_mon` be split into smaller, more focused modules?**
  _Cohesion score 0.054746835443037975 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `test_superior_invisibility.py`, `ArcaneArcherFeatures`, `BattleMasterFeatures`, `apply_class`, `RuneKnightFeatures`, `test_traits.py`, `CallTheHuntBonus`, `pick`, `test_zealot.py`, `BeastFeatures`, `rules/classes/__init__.py`, `loader.py`, `encounter.py`, `test_condition_immunities.py`, `MastermindFeatures`, `combat/attack.py`, `dnd_sim/__init__.py`, `AncestralGuardianFeatures`, `StormHeraldFeatures`, `WildMagicFeatures`, `BarbarianFeatures`, `apply_psi_warrior`, `test_relentless.py`, `random`, `WildHeartFeatures`, `apply_champion`, `SamuraiFeatures`, `WorldTreeFeatures`, `GiantFeatures`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 282 files · ~265,070 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4940 nodes · 18264 edges · 167 communities (122 shown, 45 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1699 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6ff0c2f5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- _atacado
- test_berserker.py
- saving_throw
- test_wild_magic.py
- _mon
- test_legendary.py
- _o3_migrate.py
- test_battle_master.py
- parse_spell
- legendary_phase
- _invocada
- test_utility.py
- Monster
- ZealotFeatures
- test_eldritch_knight.py
- apply_battle_master
- dnd_sim/__init__.py
- _samurai
- test_races.py
- rules/classes/__init__.py
- attack_roll
- ActionUsage
- apply_barbarian
- _de
- RuneKnightFeatures
- test_attach.py
- BattleMasterFeatures
- AncestralGuardianFeatures
- pick
- fighter.py
- SpellSlots
- loader.py
- _build_party
- pj_1
- puntos.py
- pj_3
- Combatant
- BeastFeatures
- test_condition_action_de_hechizo_pasa_magical
- test_mastery.py
- BarbarianFeatures
- StormHeraldFeatures
- ActionType
- .alive
- TelekineticMasterAction
- pj_2
- apply_class
- AttackModifiers
- _duelo
- apply_condition
- _carga
- BattleragerFeatures
- test_beast.py
- ctx_5
- test_battlerager.py
- test_champion.py
- medir.py
- apply_arcane_archer
- _con_estilo
- Regeneration
- test_lair.py
- Condition
- Puntos de extensión de dnd_sim
- test_backgrounds.py
- test_extra_damage.py
- apply_fighter
- WildHeartFeatures
- test_fighter.py
- test_psi_warrior.py
- abilities_2
- _marcado
- PJSpellAction
- begin_turn
- test_samurai.py
- _pj
- encounter.py
- PsiBulwarkAction
- Spellcasting
- DamageRecorder
- intentar_desenganche
- test_area.py
- _pixie
- Any
- test_hechizos_pj.py
- api_client.py
- GiantFeatures
- test_pack_tactics.py
- BerserkerFeatures
- test_conditions.py
- DamageTransfer
- test_no_vale_para_ataques_de_reaccion_ni_con_hechizos
- test_storm_herald.py
- test_parry.py
- extra_attacks_for
- apply_eldritch_knight
- SamuraiFeatures
- Abilities
- test_sustituir_ataque.py
- _especial
- _RngMax
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- argparse
- attempt_escapes
- RollMode
- test_arquitectura.py
- Any
- estado.py
- ctx_3
- eldritch_knight_prepared
- dorado.py
- test_multiattack.py
- daño_base_arma
- test_spells.py
- _revienta
- test_traits.py
- _condicion_posicional
- ARCHITECTURE.md
- skill_check
- test_cavalier.py
- capas.py
- _atacante
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- CombatState
- test_cache_avoids_second_network
- test_el_hook_de_pruebas_alimenta_check_modifiers
- test_la_resistencia_funciona_en_todas_las_rutas
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- spell_parser.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- AttackAction
- inflict_damage
- README.md
- _nube_partida

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 221 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 168 edges
9. `Abilities` - 157 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `SIGUIENTE` --references--> `parse_spell()`  [INFERRED]
  TODO.md → dnd_sim/data/spell_parser.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (167 total, 45 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.08
Nodes (35): AttackRange, NaturalWeapon, apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia() (+27 more)

### Community 1 - "_atacado"
Cohesion: 0.09
Nodes (34): _atacado(), _ejecuta(), _mods(), _parry(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume() (+26 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.06
Nodes (71): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado() (+63 more)

### Community 3 - "saving_throw"
Cohesion: 0.07
Nodes (31): save_modifiers(), _con_resistencia_legendaria(), saving_throw(), _sal(), test_la_resistencia_convierte_fallos_automaticos(), test_resistance_probability_cero_nunca_convierte(), test_resistance_probability_medio_convierte_about_50_por_ciento(), test_resistance_probability_uno_no_consume_rng() (+23 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (37): apply_wild_magic(), _sombra(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), _salvacion() (+29 more)

### Community 5 - "_mon"
Cohesion: 0.11
Nodes (50): parse_damage_type(), _mon(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+42 more)

### Community 6 - "test_legendary.py"
Cohesion: 0.11
Nodes (23): _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero() (+15 more)

### Community 7 - "_o3_migrate.py"
Cohesion: 0.33
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 8 - "test_battle_master.py"
Cohesion: 0.06
Nodes (63): roll_initiative(), _accion_feinting(), _accion_rally(), _commanda(), _conoce_sweeping(), _d20_fijo(), _decide(), _ExplotaSiUsaRng (+55 more)

### Community 9 - "parse_spell"
Cohesion: 0.09
Nodes (37): _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), parse_spell(), _slot_table(), _tabla_cantrip(), _tipo_de_dano(), spell_action() (+29 more)

### Community 10 - "legendary_phase"
Cohesion: 0.12
Nodes (29): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), test_la_fase_ocurre_despues_del_end_turn() (+21 more)

### Community 11 - "_invocada"
Cohesion: 0.12
Nodes (14): RuneInvokeAction, modificar_prueba(), _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+6 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (29): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx(), _mon() (+21 more)

### Community 13 - "Monster"
Cohesion: 0.07
Nodes (68): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+60 more)

### Community 14 - "ZealotFeatures"
Cohesion: 0.11
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (39): _sustituir_ataque_por_hechizo(), modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick() (+31 more)

### Community 16 - "apply_battle_master"
Cohesion: 0.08
Nodes (31): maneuvers_known_count(), apply_battle_master(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _pj(), test_apply_battle_master_exige_la_clase_fighter() (+23 more)

### Community 17 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (32): ability_mod(), normalize_ability(), normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), _extract() (+24 more)

### Community 18 - "_samurai"
Cohesion: 0.24
Nodes (17): _ctx(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion(), test_el_dano_adicional_remata_a_un_pendiente(), test_el_dano_desde_pv_positivos_libera_el_flag_obsoleto() (+9 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_race(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (12): DamageType, FighterFeatures, CavalierFeatures, apply_champion(), ChampionFeatures, EldritchKnightFeatures, apply_psi_warrior(), Champion (PHB 2024) (+4 more)

### Community 21 - "attack_roll"
Cohesion: 0.08
Nodes (23): _actualizar_distancia(), attack_roll(), _bando_del(), _bonus_de_rasgos(), _bonus_defensivo(), _dano_extra_de_rasgo(), _decidir_maniobra(), _defensa_del_bando() (+15 more)

### Community 22 - "ActionUsage"
Cohesion: 0.07
Nodes (28): _uso_de_entrada(), ActionUsage, UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+20 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "_de"
Cohesion: 0.09
Nodes (8): _furia_de(), _contexto(), _de(), ActionSurgeAction, _rasgo(), BattleMasterRallyAction, FeintingAttackAction, _aliados()

### Community 26 - "test_attach.py"
Cohesion: 0.23
Nodes (19): _atacar(), _cloaker(), _datos(), _enganche(), _pj(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega(), test_damage_transfer_no_aplica_sin_enganche(), test_damage_transfer_reparte_el_daño_mitad_y_mitad() (+11 more)

### Community 27 - "BattleMasterFeatures"
Cohesion: 0.10
Nodes (4): _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 29 - "pick"
Cohesion: 0.09
Nodes (5): pick(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+22 more)

### Community 31 - "SpellSlots"
Cohesion: 0.13
Nodes (23): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles() (+15 more)

### Community 32 - "loader.py"
Cohesion: 0.03
Nodes (64): is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+56 more)

### Community 33 - "_build_party"
Cohesion: 0.10
Nodes (20): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+12 more)

### Community 34 - "pj_1"
Cohesion: 0.12
Nodes (29): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+21 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "pj_3"
Cohesion: 0.06
Nodes (42): giants_might_uses(), GiantsMightAction, apply_rune_knight(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _ctx(), _EspiaPrueba, _EspiaSalvacion (+34 more)

### Community 37 - "Combatant"
Cohesion: 0.07
Nodes (31): Carpetas, _tag_modificadores(), _percentil(), print_report(), simulate(), Combatant, apply_damage_modifiers(), _is_petrified() (+23 more)

### Community 39 - "test_condition_action_de_hechizo_pasa_magical"
Cohesion: 0.18
Nodes (9): _pj(), _spell_data(), _spellcasting(), test_condition_action_de_hechizo_pasa_magical(), spy(), test_end_turn_usa_el_magical_de_la_instancia(), test_fiereza_infecciosa_de_la_beast_no_activa_la_ventaja(), test_los_riders_de_ataque_pasan_magical() (+1 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.09
Nodes (30): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), maestria_de(), _nombre(), resolver_maestria() (+22 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "StormHeraldFeatures"
Cohesion: 0.11
Nodes (5): _aliados_en_aura(), _cd(), _dado_mar(), _escalado(), StormHeraldFeatures

### Community 43 - "ActionType"
Cohesion: 0.03
Nodes (41): __dir__(), __getattr__(), roll_dice(), log_line(), proficiency_bonus(), _objetivo_enganche(), valid_targets(), ActionType (+33 more)

### Community 44 - ".alive"
Cohesion: 0.05
Nodes (11): _cd(), _en_30_pies(), _enemigos(), WildMagicFeatures, _aliados_heridos(), _cd_ataque(), _en_10_pies(), _armas_melee_de() (+3 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "pj_2"
Cohesion: 0.09
Nodes (23): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+15 more)

### Community 47 - "apply_class"
Cohesion: 0.10
Nodes (22): apply_ancestral_guardian(), apply_class(), normalize_class_name(), _params_de(), test_apply_class_registra_world_tree(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_class_equivalente_a_apply_champion(), _trait() (+14 more)

### Community 48 - "AttackModifiers"
Cohesion: 0.19
Nodes (18): AttackModifiers, _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben() (+10 more)

### Community 49 - "_duelo"
Cohesion: 0.13
Nodes (19): resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo(), test_dos_ventajas_y_una_desventaja_se_anulan(), test_las_condiciones_incapacitantes_fallan_fue_y_des_sin_tirar_dados() (+11 more)

### Community 50 - "apply_condition"
Cohesion: 0.07
Nodes (51): ability_check(), CheckResult, apply_condition(), EscapeCheck, _prueba(), _ataque(), _check_fijo(), _fake() (+43 more)

### Community 51 - "_carga"
Cohesion: 0.15
Nodes (15): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+7 more)

### Community 52 - "BattleragerFeatures"
Cohesion: 0.12
Nodes (5): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, test_apply_exige_clase_barbaro()

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): apply_beast(), _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "ctx_5"
Cohesion: 0.10
Nodes (18): ConditionEffect, ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+10 more)

### Community 57 - "test_battlerager.py"
Cohesion: 0.24
Nodes (29): _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx(), _monstruo() (+21 more)

### Community 59 - "test_champion.py"
Cohesion: 0.09
Nodes (34): _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura(), test_defense_como_primero_no_duplica_la_ca(), test_defy_death_es_dato_sin_efecto() (+26 more)

### Community 60 - "medir.py"
Cohesion: 0.25
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "apply_arcane_archer"
Cohesion: 0.14
Nodes (16): apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_arcane_archer_requiere_nivel_3() (+8 more)

### Community 62 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 63 - "Regeneration"
Cohesion: 0.17
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 64 - "test_lair.py"
Cohesion: 0.07
Nodes (34): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo(), lairs_dir() (+26 more)

### Community 65 - "Condition"
Cohesion: 0.05
Nodes (57): runic_shield_uses(), Condition, _escudo_partida(), _fuego(), _parchea_escudo(), _parchea_fuego(), _d20(), _piedra() (+49 more)

### Community 66 - "Puntos de extensión de dnd_sim"
Cohesion: 0.09
Nodes (7): _procesar_turnos_extra(), _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente(), _mark_dead_if_down(), Samurai (XGE), Puntos de extensión de dnd_sim

### Community 67 - "test_backgrounds.py"
Cohesion: 0.16
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 68 - "test_extra_damage.py"
Cohesion: 0.23
Nodes (17): _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 69 - "apply_fighter"
Cohesion: 0.09
Nodes (34): apply_fighter(), _objetivo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+26 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara()

### Community 71 - "test_fighter.py"
Cohesion: 0.09
Nodes (47): _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _RngBajo, _save_fallada(), _saving_nueva() (+39 more)

### Community 72 - "test_psi_warrior.py"
Cohesion: 0.07
Nodes (49): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+41 more)

### Community 73 - "abilities_2"
Cohesion: 0.11
Nodes (30): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+22 more)

### Community 74 - "_marcado"
Cohesion: 0.17
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 75 - "PJSpellAction"
Cohesion: 0.11
Nodes (14): SubclassDef, PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok] (+6 more)

### Community 76 - "begin_turn"
Cohesion: 0.23
Nodes (13): begin_turn(), _ctx(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 77 - "test_samurai.py"
Cohesion: 0.14
Nodes (11): apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab(), test_el_idioma_alternativo_del_bonus_proficiency_es_dato_sin_efecto() (+3 more)

### Community 78 - "_pj"
Cohesion: 0.16
Nodes (16): _accion(), _ataque(), _duergar(), _ogro(), _pj(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+8 more)

### Community 79 - "encounter.py"
Cohesion: 0.09
Nodes (23): combat_finished(), living_teams(), CombatResult, _run_combat(), _nuevo_ctx(), _turno(), _pasada(), _summarize_damage() (+15 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.12
Nodes (21): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark() (+13 more)

### Community 81 - "Spellcasting"
Cohesion: 0.11
Nodes (12): Paquetes con fachada, parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+4 more)

### Community 83 - "intentar_desenganche"
Cohesion: 0.13
Nodes (10): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _ctx(), test_el_desenganche_es_una_prueba_de_fuerza_cd_16_que_gasta_la_accion(), test_el_reparto_no_dania_a_un_receptor_inmune(), test_el_reparto_respeta_la_resistencia_del_receptor() (+2 more)

### Community 84 - "test_area.py"
Cohesion: 0.15
Nodes (24): sample(), AreaTargeting, select_area_targets(), _default_targeting(), _muestrear(), _area_action(), _ctx(), _npc() (+16 more)

### Community 85 - "_pixie"
Cohesion: 0.39
Nodes (7): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible()

### Community 86 - "Any"
Cohesion: 0.17
Nodes (6): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), _presupuesto()

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.06
Nodes (41): spell_slots_for(), SpellcastingDef, ClassDef, register_class(), aplicar_lanzamiento(), PCSpellcasting, hechizo_soportado(), preparar_hechizos() (+33 more)

### Community 88 - "api_client.py"
Cohesion: 0.14
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), get_trait(), MonsterNotFoundError, NetworkError (+1 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.07
Nodes (40): _apply_condition_riders(), end_turn(), _label(), RepeatSave, _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load() (+32 more)

### Community 93 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 94 - "test_no_vale_para_ataques_de_reaccion_ni_con_hechizos"
Cohesion: 0.20
Nodes (8): _capturador(), _contador_pick(), _ctx_ataque(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_en_nivel_catorce_no_actua(), test_no_vale_para_ataques_de_reaccion_ni_con_hechizos(), test_rapid_strike_se_usa_una_vez_por_turno_y_el_flag_se_reinicia(), test_sin_ventaja_neta_no_es_elegible_y_no_consume_rng()

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (37): apply_storm_herald(), StormAuraAction, _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _furia() (+29 more)

### Community 96 - "test_parry.py"
Cohesion: 0.25
Nodes (21): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+13 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 100 - "Abilities"
Cohesion: 0.04
Nodes (92): Abilities, doblar_dados(), _armor_class_value(), load_monster(), parse_traits(), _invoke_policy(), run_combat(), CombatContext (+84 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.18
Nodes (9): AtaqueSustituido, _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 102 - "_especial"
Cohesion: 0.26
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.10
Nodes (29): D20Result, Attack, fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+21 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (67): rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, stub(), stub(), _accion() (+59 more)

### Community 109 - "argparse"
Cohesion: 0.39
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "attempt_escapes"
Cohesion: 0.22
Nodes (5): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _queda_accion()

### Community 111 - "RollMode"
Cohesion: 0.14
Nodes (21): RollMode, resolve_roll_mode(), attack_modifiers(), _pj(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_siendo_invisible_da_ventaja(), test_dos_invisibles_se_atacan_con_normalidad(), test_lanzar_un_hechizo_de_dano_rompe_la_invisibilidad() (+13 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "Any"
Cohesion: 0.22
Nodes (6): _condiciones(), evaluar_d20(), _instancias(), umbral_critico(), test_el_umbral_del_rasgo_es_19_o_18_y_20_para_hechizos(), test_sin_subclase_el_umbral_de_critico_es_20_sin_rng()

### Community 114 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 115 - "ctx_3"
Cohesion: 0.12
Nodes (31): ctx_3(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_deja_de_ser_invisible(), test_ejecutar_invisibility_aplica_el_estado(), test_el_duergar_carga_su_invisibility_como_accion_de_estado() (+23 more)

### Community 116 - "eldritch_knight_prepared"
Cohesion: 0.20
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 117 - "dorado.py"
Cohesion: 0.16
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.10
Nodes (16): _en_accion_de_ataque(), _living_enemies(), MultiattackAction, _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack() (+8 more)

### Community 119 - "daño_base_arma"
Cohesion: 0.22
Nodes (5): _agrandado(), _bonus_de_tamano(), _dados_de_ataque(), daño_base_arma(), Arcane Archer (XGE)

### Community 120 - "test_spells.py"
Cohesion: 0.14
Nodes (19): _ctx(), _npc(), _pj(), test_el_hechizado_ataca_a_los_de_su_propio_bando(), test_el_hechizado_invierte_los_objetivos_de_ataque(), test_el_hechizo_de_hechizar_deja_el_estado_hechizado(), test_el_hechizo_verdadero_es_un_ataque_real_con_dano_extra(), test_el_lich_carga_sus_hechizos_utiles() (+11 more)

### Community 121 - "_revienta"
Cohesion: 0.20
Nodes (6): test_no_es_elegible_sin_nivel_sin_uso_sin_reaccion_sin_contexto(), _crear(), test_no_se_activa_si_la_accion_adicional_ya_gasto(), _revienta(), test_sin_la_subclase_los_ataques_no_consumen_rng_de_samurai(), test_sin_la_subclase_no_hay_ni_rasgo_ni_rng()

### Community 122 - "test_traits.py"
Cohesion: 0.09
Nodes (16): _avisar_ganchos_de_turno(), fusionar_modo(), _hooks(), hooks(), BloodFrenzy, _datos(), _sahuagin(), test_blood_frenzy_actua_durante_el_combate_completo() (+8 more)

### Community 124 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (8): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 125 - "skill_check"
Cohesion: 0.16
Nodes (9): _avisar_fallo_prueba(), _finish_check(), _guia(), _resolve_mods(), skill_check(), test_atletismo_recibe_ventaja_para_el_champion(), test_la_ventaja_de_atletismo_se_anula_con_desventaja(), test_las_demas_habilidades_no_reciben_ventaja_del_champion() (+1 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.11
Nodes (34): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), _RngExplota, test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli() (+26 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "_atacante"
Cohesion: 0.29
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

### Community 129 - "build_spell_actions"
Cohesion: 0.17
Nodes (10): _avisar(), build_spell_actions(), _extender_tabla(), _sumar_dados(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_max_spell_level_limita_el_nivel_cargado() (+2 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 137 - "spell_parser.py"
Cohesion: 0.04
Nodes (27): d20(), roll_d20(), has_escape_text(), parse_escape(), _skills_for(), _condicion_con_salvacion(), _condiciones_de_frase(), _frases() (+19 more)

### Community 139 - "AttackAction"
Cohesion: 0.10
Nodes (12): _check_fields(), _construir(), _error(), load_lair(), AttackAction, SaveAction, AreaSaveAction, _log_target() (+4 more)

### Community 141 - "inflict_damage"
Cohesion: 0.10
Nodes (19): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _notify_damage_dealt(), _notify_damage_taken(), _proteccion_psionica() (+11 more)

### Community 248 - "_nube_partida"
Cohesion: 0.10
Nodes (14): rune_uses(), runes_known_count(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+6 more)

## Knowledge Gaps
- **45 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `AttackRange`, `_atacado`, `test_berserker.py`, `saving_throw`, `_mon`, `test_legendary.py`, `test_battle_master.py`, `spell_parser.py`, `parse_spell`, `test_utility.py`, `Monster`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `_samurai`, `rules/classes/__init__.py`, `attack_roll`, `RuneKnightFeatures`, `test_attach.py`, `BattleMasterFeatures`, `pick`, `SpellSlots`, `loader.py`, `pj_1`, `pj_3`, `Combatant`, `test_condition_action_de_hechizo_pasa_magical`, `test_mastery.py`, `BarbarianFeatures`, `StormHeraldFeatures`, `ActionType`, `TelekineticMasterAction`, `apply_condition`, `_carga`, `test_beast.py`, `ctx_5`, `test_champion.py`, `test_lair.py`, `Puntos de extensión de dnd_sim`, `WildHeartFeatures`, `test_psi_warrior.py`, `_marcado`, `begin_turn`, `test_samurai.py`, `_pj`, `PsiBulwarkAction`, `Spellcasting`, `intentar_desenganche`, `_pixie`, `test_hechizos_pj.py`, `GiantFeatures`, `test_pack_tactics.py`, `BerserkerFeatures`, `test_conditions.py`, `DamageTransfer`, `test_storm_herald.py`, `test_parry.py`, `SamuraiFeatures`, `Abilities`, `Attack`, `attempt_escapes`, `RollMode`, `ctx_3`, `daño_base_arma`, `test_spells.py`, `_revienta`, `test_traits.py`, `skill_check`, `test_cavalier.py`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.08045977011494253 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `ActionType` to `AttackRange`, `saving_throw`, `test_el_hook_de_pruebas_alimenta_check_modifiers`, `ZealotFeatures`, `dnd_sim/__init__.py`, `rules/classes/__init__.py`, `RuneKnightFeatures`, `BattleMasterFeatures`, `AncestralGuardianFeatures`, `pick`, `.on_rage_start`, `loader.py`, `BeastFeatures`, `BarbarianFeatures`, `StormHeraldFeatures`, `.alive`, `BattleragerFeatures`, `ctx_5`, `Regeneration`, `Puntos de extensión de dnd_sim`, `.on_rage_end`, `WildHeartFeatures`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `Spellcasting`, `.modify_attack_modifiers`, `.modify_save_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `GiantFeatures`, `BerserkerFeatures`, `DamageTransfer`, `SamuraiFeatures`, `Abilities`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.survives_at_zero_hp`, `Any`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.on_reduced_to_zero_hp`, `test_traits.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `_atacado` be split into smaller, more focused modules?**
  _Cohesion score 0.08859357696567 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `_atacado`, `test_berserker.py`, `_atacante`, `test_wild_magic.py`, `_mon`, `test_legendary.py`, `test_la_resistencia_funciona_en_todas_las_rutas`, `test_battle_master.py`, `spell_parser.py`, `parse_spell`, `AttackAction`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `Monster`, `legendary_phase`, `test_eldritch_knight.py`, `apply_battle_master`, `dnd_sim/__init__.py`, `test_utility.py`, `rules/classes/__init__.py`, `attack_roll`, `apply_barbarian`, `test_attach.py`, `loader.py`, `_build_party`, `pj_1`, `pj_3`, `Combatant`, `test_condition_action_de_hechizo_pasa_magical`, `test_mastery.py`, `ActionType`, `pj_2`, `apply_class`, `AttackModifiers`, `_duelo`, `apply_condition`, `_carga`, `BattleragerFeatures`, `test_beast.py`, `test_battlerager.py`, `test_champion.py`, `apply_arcane_archer`, `_con_estilo`, `Condition`, `test_extra_damage.py`, `apply_fighter`, `test_fighter.py`, `test_psi_warrior.py`, `abilities_2`, `_marcado`, `test_samurai.py`, `_pj`, `encounter.py`, `_pixie`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `test_conditions.py`, `test_spells.py`, `test_no_vale_para_ataques_de_reaccion_ni_con_hechizos`, `test_storm_herald.py`, `test_parry.py`, `apply_eldritch_knight`, `Abilities`, `test_sustituir_ataque.py`, `test_zealot.py`, `RollMode`, `Any`, `ctx_3`, `daño_base_arma`, `_nube_partida`, `test_traits.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
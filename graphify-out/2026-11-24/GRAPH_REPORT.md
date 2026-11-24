# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 281 files · ~264,060 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5064 nodes · 18396 edges · 178 communities (135 shown, 43 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1699 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5cdc6a8e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- inflict_damage
- test_berserker.py
- roll_modifiers.py
- test_wild_magic.py
- test_wild_heart.py
- abilities_4
- pathlib
- BeastFeatures
- parse_spell
- saving_throw
- _invocada
- test_utility.py
- Monster
- StormHeraldFeatures
- test_eldritch_knight.py
- pj_1
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- .on_turn_start
- combat/attack.py
- ActionUsage
- apply_barbarian
- _de
- pick
- test_attach.py
- Any
- roll_d20
- ArcaneArcherFeatures
- fighter.py
- test_martial_advantage.py
- _parchea_campo
- main.py
- LegendaryState
- puntos.py
- Samurai (XGE)
- pj_3
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- parse_escape
- Trait
- apply_save_damage
- TelekineticMasterAction
- Condition
- apply_class
- _revienta
- run_combat
- apply_condition
- FighterFeatures
- test_loader_actions.py
- test_beast.py
- ctx_5
- TurnResources
- test_champion.py
- conditions.py
- apply_damage_modifiers
- _con_estilo
- Puntos de extensión de dnd_sim
- test_lair.py
- test_rune_knight.py
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- WildHeartFeatures
- _trait
- psionic_dice_count
- abilities_2
- WildMagicFeatures
- TODO — DnDBalancer / dnd_sim
- begin_turn
- SpellSlots
- test_enlarge.py
- test_death.py
- test_psi_warrior.py
- aplicar_lanzamiento
- spell_action
- medir.py
- test_area.py
- pj_7
- opencode.json
- test_hechizos_pj.py
- json
- end_turn
- RollMode
- loader.py
- test_conditions.py
- permission
- test_magical.py
- test_storm_herald.py
- test_parry.py
- extra_attacks_for
- test_undead_fortitude.py
- DamageTransfer
- PlayerCharacter
- test_sustituir_ataque.py
- _ctx
- Abilities
- parse_spellcasting
- load_class_spell_list
- Attack
- test_zealot.py
- mapa.py
- ClassDef
- test_traits.py
- test_arquitectura.py
- AttackRange
- estado.py
- test_azer.py
- _condicion_posicional
- dorado.py
- test_multiattack.py
- mcp
- AttachOnHitEffect
- ConditionEffect
- _default_targeting
- Combatant
- test_skills.py
- test_cavalier.py
- capas.py
- apply_psi_warrior
- test_spells.py
- AGENTS.md — DnDBalancer / dnd_sim
- CheckResult
- Psi Warrior (PHB 2024)
- test_los_hechizos_con_uso_limitado_tienen_uso_propio
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- ActionType
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- dnd_sim/__init__.py
- agent
- _load_fixture
- github
- context7
- sequential-thinking
- deepwiki
- figma
- grep
- openai-docs
- shadcn
- README.md
- parse_traits
- _nube_partida
- _ctx_recursos
- _RngMax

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
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (178 total, 43 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.11
Nodes (23): _aliado(), _elige_candidato(), espia(), _furia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+15 more)

### Community 1 - "inflict_damage"
Cohesion: 0.12
Nodes (18): _absorber_pv_temporales(), _hooks(), inflict_damage(), _mitigacion_de_otros(), _notify_damage_dealt(), _notify_damage_taken(), _salvar_a_cero(), _datos() (+10 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.05
Nodes (72): AncestralGuardianFeatures, apply_ancestral_guardian(), apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _aliado(), _ataque_fijo(), _ctx() (+64 more)

### Community 3 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (17): _avisar_fallo_prueba(), _resolve_mods(), check_modifiers(), _condiciones(), fusionar_modo(), _hooks(), _instancias(), modificar_prueba() (+9 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (36): _sombra(), _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+28 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.12
Nodes (37): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+29 more)

### Community 6 - "abilities_4"
Cohesion: 0.09
Nodes (22): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_rune_knight_integra_en_run_combat_con_semilla_fija(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+14 more)

### Community 7 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 9 - "parse_spell"
Cohesion: 0.09
Nodes (31): _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), parse_spell(), _slot_table(), _tabla_cantrip(), _tipo_de_dano(), _spell_data() (+23 more)

### Community 10 - "saving_throw"
Cohesion: 0.07
Nodes (61): legendary_phase(), saving_throw(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+53 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+4 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (30): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx() (+22 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+74 more)

### Community 14 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (55): eldritch_knight_prepared(), _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _pj() (+47 more)

### Community 16 - "pj_1"
Cohesion: 0.13
Nodes (27): apply_giant(), _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+19 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.07
Nodes (25): _actualizar_distancia(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+17 more)

### Community 22 - "ActionUsage"
Cohesion: 0.10
Nodes (17): RageAction, ActionUsage, UsageKind, test_usage_parser_cada_tipo(), _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+9 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "_de"
Cohesion: 0.04
Nodes (18): StormAuraAction, apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de() (+10 more)

### Community 25 - "pick"
Cohesion: 0.06
Nodes (14): pick(), _bando_del(), _defensa_del_bando(), _oportunidad_contra_bando(), _redirigir_del_bando(), _aliados_heridos(), _cd_ataque(), _en_10_pies() (+6 more)

### Community 26 - "test_attach.py"
Cohesion: 0.17
Nodes (26): enganchador_de(), _atacar(), _cloaker(), _ctx(), _datos(), _enganche(), _pj(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 28 - "roll_d20"
Cohesion: 0.10
Nodes (7): d20(), roll_d20(), _repetir_d20_del_bando(), _modificar_tirada(), Champion (PHB 2024), Eldritch Knight (PHB 2024), Rune Knight (TCE)

### Community 29 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+23 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "LegendaryState"
Cohesion: 0.13
Nodes (14): LairAction, LegendaryState, MAPA de dnd_sim, test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "Samurai (XGE)"
Cohesion: 0.09
Nodes (4): _liberar_turno_extra(), _mark_dead_if_down(), _proteccion_psionica(), Samurai (XGE)

### Community 37 - "pj_3"
Cohesion: 0.10
Nodes (23): apply_rune_knight(), apply_samurai(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+15 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (25): _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+17 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.04
Nodes (14): BarbarianFeatures, ExtendRageAction, _rasgo(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, GiantFeatures (+6 more)

### Community 42 - "parse_escape"
Cohesion: 0.18
Nodes (7): parse_escape(), _skills_for(), _data(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_el_fixture_de_la_constriccion_tiene_escape_y_avisa_de_grappled(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 43 - "Trait"
Cohesion: 0.04
Nodes (26): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), sample(), FormOfTheBeast, _bolstering() (+18 more)

### Community 44 - "apply_save_damage"
Cohesion: 0.10
Nodes (13): _log_target(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria(), _inflict_for_save(), _mode_tag(), _outcome_tag() (+5 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.10
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "Condition"
Cohesion: 0.20
Nodes (25): Condition, ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 47 - "apply_class"
Cohesion: 0.11
Nodes (20): apply_class(), normalize_class_name(), _params_de(), test_apply_class_registra_los_tres_entornos(), test_arcane_archer_requiere_nivel_3(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_class_reenvía_el_estilo_de_combate(), test_subclase_de_fighter_inexistente_da_value_error() (+12 more)

### Community 48 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 49 - "run_combat"
Cohesion: 0.12
Nodes (17): combat_finished(), living_teams(), CombatResult, _invoke_policy(), run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+9 more)

### Community 50 - "apply_condition"
Cohesion: 0.10
Nodes (42): ability_check(), apply_condition(), EscapeCheck, resolve_attack_range(), _ataque(), _ctx(), _duelo(), _load() (+34 more)

### Community 52 - "test_loader_actions.py"
Cohesion: 0.18
Nodes (13): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "ctx_5"
Cohesion: 0.11
Nodes (17): ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+9 more)

### Community 57 - "TurnResources"
Cohesion: 0.07
Nodes (67): TurnResources, DamageRecorder, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer() (+59 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (53): apply_cavalier(), apply_champion(), evaluar_d20(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+45 more)

### Community 60 - "conditions.py"
Cohesion: 0.07
Nodes (10): _armas_melee_de(), BerserkerFeatures, _as_condition(), attempt_escapes(), _contar(), _label(), _queda_accion(), remove_condition() (+2 more)

### Community 61 - "apply_damage_modifiers"
Cohesion: 0.08
Nodes (26): _percentil(), simulate(), apply_damage_modifiers(), _is_petrified(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro() (+18 more)

### Community 62 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 63 - "Puntos de extensión de dnd_sim"
Cohesion: 0.06
Nodes (13): Attach, CallTheHuntBonus, HeatedBody, Parry, TurnResistance, MartialAdvantage, PackTactics, _es_radiante() (+5 more)

### Community 64 - "test_lair.py"
Cohesion: 0.09
Nodes (22): load_lair(), _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido() (+14 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+24 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.03
Nodes (126): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+118 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.11
Nodes (33): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+25 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "_trait"
Cohesion: 0.10
Nodes (40): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+32 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 73 - "abilities_2"
Cohesion: 0.17
Nodes (21): ability_check_bonus(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+13 more)

### Community 74 - "WildMagicFeatures"
Cohesion: 0.13
Nodes (4): _cd(), _en_30_pies(), _enemigos(), WildMagicFeatures

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.14
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificación, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 76 - "begin_turn"
Cohesion: 0.18
Nodes (16): desenganchar(), intentar_desenganche(), begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion() (+8 more)

### Community 77 - "SpellSlots"
Cohesion: 0.14
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.16
Nodes (20): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice() (+12 more)

### Community 79 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+10 more)

### Community 81 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (10): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 82 - "spell_action"
Cohesion: 0.12
Nodes (16): Paquetes con fachada, dado_por_nivel(), duracion_en_rondas(), spell_action(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+8 more)

### Community 83 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 84 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado(), fake_saving_throw() (+13 more)

### Community 85 - "pj_7"
Cohesion: 0.33
Nodes (9): pj_7(), _accion(), _pixie(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "end_turn"
Cohesion: 0.15
Nodes (14): end_turn(), RepeatSave, _pj(), test_can_act_y_can_react(), test_condicion_fuera_del_enum_lanza_value_error(), test_dos_instancias_de_la_misma_condicion_de_fuentes_distintas(), test_repeat_save_con_exito_elimina_la_condicion_al_final_del_turno(), test_repeat_save_con_fallo_la_condicion_sigue_y_la_duracion_baja() (+6 more)

### Community 90 - "RollMode"
Cohesion: 0.18
Nodes (16): RollMode, test_fire_rune_las_salvaciones_de_fin_de_turno(), _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj() (+8 more)

### Community 91 - "loader.py"
Cohesion: 0.02
Nodes (63): is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+55 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.08
Nodes (37): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+29 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.14
Nodes (16): apply_beast(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+8 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.09
Nodes (33): _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _furia(), _herald(), test_apply_anade_trait_y_accion() (+25 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 99 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 100 - "PlayerCharacter"
Cohesion: 0.10
Nodes (20): _armor_class_value(), load_monster(), PlayerCharacter, _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+12 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (12): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion (+4 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (28): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+20 more)

### Community 103 - "Abilities"
Cohesion: 0.17
Nodes (8): Abilities, test_dos_combates_seguidos_empiezan_sin_condiciones(), test_inmovilizado_da_desventaja_solo_en_des(), test_la_politica_no_se_invoca_para_un_incapacitado(), test_las_condiciones_incapacitantes_no_fallan_automaticamente_la_con(), test_petrificado_tiene_resistencia_a_todo(), test_sin_condiciones_el_dano_no_cambia(), test_sin_autoexito_ni_autofallo_en_pruebas()

### Community 104 - "parse_spellcasting"
Cohesion: 0.20
Nodes (5): parse_spellcasting(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (48): D20Result, attack_roll(), Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+40 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (59): rage_damage(), WarriorHealAction, SaveResult, stub(), stub(), _accion(), _aliado(), _ctx() (+51 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "ClassDef"
Cohesion: 0.24
Nodes (7): ClassDef, register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente(), Hechizos de PJ: cómo añadir una clase lanzadora

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (33): _avisar_ganchos_de_turno(), attack_modifiers(), BloodFrenzy, _atacante(), _ataque_melee(), _ctx(), _datos(), _pj() (+25 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "AttackRange"
Cohesion: 0.14
Nodes (36): AttackRange, test_la_furia_base_no_suma_en_ataques_arrojadizos(), _mon(), test_la_misma_semilla_elige_las_mismas_opciones(), _decision(), _salvacion(), test_topple_derriba_si_falla_la_salvacion_de_con(), test_topple_no_derriba_si_supera_la_salvacion() (+28 more)

### Community 114 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 121 - "ConditionEffect"
Cohesion: 0.33
Nodes (3): ConditionEffect, test_en_un_combate_la_condicion_con_escape_se_libera_en_el_turno_del_pj(), test_una_condicion_sin_salvacion_ni_escape_lanza_value_error()

### Community 124 - "Combatant"
Cohesion: 0.12
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 125 - "test_skills.py"
Cohesion: 0.07
Nodes (26): _clean(), normalize_skill(), skill_ability(), _finish_check(), _guia(), skill_bonus(), skill_check(), _ctx() (+18 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (74): cavalier_mark_uses(), warding_maneuver_uses(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+66 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (9): apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa(), test_telekinetic_movement_y_psi_powered_leap_son_dato_sin_efecto() (+1 more)

### Community 129 - "test_spells.py"
Cohesion: 0.12
Nodes (22): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), _npc(), _pj(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_hechizado_ataca_a_los_de_su_propio_bando(), test_el_hechizado_invierte_los_objetivos_de_ataque() (+14 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "CheckResult"
Cohesion: 0.50
Nodes (3): CheckResult, _check_fijo(), _fake()

### Community 132 - "Psi Warrior (PHB 2024)"
Cohesion: 0.25
Nodes (5): psionic_die_sides(), CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 137 - "ActionType"
Cohesion: 0.05
Nodes (22): valid_targets(), ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+14 more)

### Community 141 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (20): ability_mod(), normalize_ability(), parse_damage_type(), proficiency_bonus(), _objetivo_enganche(), WeaponAttackAction, CombatantType, _habilitar_armas_naturales() (+12 more)

### Community 147 - "agent"
Cohesion: 0.18
Nodes (11): agent, build, compaction, plan, summary, title, mode, temperature (+3 more)

### Community 150 - "_load_fixture"
Cohesion: 0.21
Nodes (11): _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado(), test_random_policy_no_elige_una_accion_agotada() (+3 more)

### Community 161 - "github"
Cohesion: 0.25
Nodes (8): enabled, headers, timeout, type, url, Authorization, X-MCP-Toolsets, github

### Community 176 - "context7"
Cohesion: 0.29
Nodes (7): enabled, headers, timeout, type, url, CONTEXT7_API_KEY, context7

### Community 177 - "sequential-thinking"
Cohesion: 0.29
Nodes (7): DISABLE_THOUGHT_LOGGING, sequential-thinking, command, enabled, environment, timeout, type

### Community 199 - "deepwiki"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, deepwiki

### Community 200 - "figma"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, figma

### Community 201 - "grep"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, grep

### Community 202 - "openai-docs"
Cohesion: 0.40
Nodes (5): openai-docs, enabled, timeout, type, url

### Community 203 - "shadcn"
Cohesion: 0.40
Nodes (5): shadcn, command, enabled, timeout, type

### Community 246 - "parse_traits"
Cohesion: 0.15
Nodes (9): _declara_uso(), _entradas(), parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_el_rasgo_se_parsea_desde_el_srd(), test_parse_traits_ignora_entradas_malformadas() (+1 more)

### Community 248 - "_nube_partida"
Cohesion: 0.12
Nodes (14): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+6 more)

### Community 253 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

## Knowledge Gaps
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `test_spells.py`, `test_berserker.py`, `roll_modifiers.py`, `test_wild_heart.py`, `parse_spell`, `ActionType`, `saving_throw`, `test_utility.py`, `dnd_sim/__init__.py`, `StormHeraldFeatures`, `Monster`, `pj_1`, `RuneKnightFeatures`, `test_eldritch_knight.py`, `test_samurai.py`, `combat/attack.py`, `test_attach.py`, `ArcaneArcherFeatures`, `LegendaryState`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `Trait`, `TelekineticMasterAction`, `_revienta`, `apply_condition`, `test_loader_actions.py`, `test_beast.py`, `ctx_5`, `test_champion.py`, `conditions.py`, `apply_damage_modifiers`, `test_lair.py`, `test_rune_knight.py`, `test_battle_master.py`, `WildHeartFeatures`, `psionic_dice_count`, `begin_turn`, `SpellSlots`, `test_enlarge.py`, `test_psi_warrior.py`, `spell_action`, `pj_7`, `test_hechizos_pj.py`, `RollMode`, `loader.py`, `test_conditions.py`, `test_storm_herald.py`, `_nube_partida`, `test_parry.py`, `DamageTransfer`, `_ctx`, `Attack`, `test_traits.py`, `AttackRange`, `AttachOnHitEffect`, `Combatant`, `test_skills.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1140819964349376 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `test_spells.py`, `test_berserker.py`, `inflict_damage`, `test_wild_magic.py`, `test_wild_heart.py`, `abilities_4`, `ActionType`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `saving_throw`, `test_utility.py`, `dnd_sim/__init__.py`, `Monster`, `test_eldritch_knight.py`, `pj_1`, `test_samurai.py`, `combat/attack.py`, `apply_barbarian`, `test_attach.py`, `main.py`, `pj_3`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `Trait`, `Condition`, `apply_class`, `_revienta`, `apply_condition`, `test_beast.py`, `TurnResources`, `test_champion.py`, `apply_damage_modifiers`, `_con_estilo`, `test_rune_knight.py`, `test_battle_master.py`, `apply_fighter`, `psionic_dice_count`, `abilities_2`, `begin_turn`, `test_enlarge.py`, `test_death.py`, `test_psi_warrior.py`, `spell_action`, `pj_7`, `test_hechizos_pj.py`, `RollMode`, `loader.py`, `test_conditions.py`, `test_magical.py`, `test_storm_herald.py`, `test_parry.py`, `test_undead_fortitude.py`, `PlayerCharacter`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_traits.py`, `AttackRange`, `test_azer.py`, `_nube_partida`, `ConditionEffect`, `Combatant`, `test_cavalier.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `inflict_damage` be split into smaller, more focused modules?**
  _Cohesion score 0.1225071225071225 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `test_berserker.py`, `BeastFeatures`, `dnd_sim/__init__.py`, `StormHeraldFeatures`, `RuneKnightFeatures`, `combat/attack.py`, `_de`, `.on_rage_start`, `ArcaneArcherFeatures`, `roll_d20`, `BarbarianFeatures`, `FighterFeatures`, `ctx_5`, `conditions.py`, `Puntos de extensión de dnd_sim`, `.on_rage_end`, `WildHeartFeatures`, `.reduce_damage_to_allies`, `WildMagicFeatures`, `begin_turn`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `spell_action`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `loader.py`, `DamageTransfer`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.survives_at_zero_hp`, `Any`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.on_reduced_to_zero_hp`, `parse_traits`, `test_traits.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
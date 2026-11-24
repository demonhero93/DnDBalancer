# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 280 files · ~263,590 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4928 nodes · 18231 edges · 172 communities (132 shown, 40 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1699 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5cdc6a8e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- test_relentless.py
- test_berserker.py
- test_turn_resistance.py
- test_wild_magic.py
- helpers/__init__.py
- pj_3
- pathlib
- _atacado
- spell_action
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- storm_herald.py
- test_eldritch_knight.py
- test_giant.py
- dnd_sim/__init__.py
- test_samurai.py
- test_races.py
- apply_champion
- combat/attack.py
- ActionUsage
- apply_barbarian
- _de
- .alive
- test_attach.py
- pick
- test_ancestral_guardian.py
- Any
- fighter.py
- test_martial_advantage.py
- legendary_parser.py
- main.py
- LegendaryState
- puntos.py
- apply_samurai
- pj_2
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- parse_escape
- ActionType
- saving_throw
- abilities_4
- Condition
- rules/classes/__init__.py
- _guardado
- run_combat
- test_checks_escapes.py
- roll_d20
- test_loader_actions.py
- test_beast.py
- test_condition_immunities.py
- TurnResources
- test_champion.py
- BerserkerFeatures
- Abilities
- _con_estilo
- Regeneration
- test_lair.py
- test_rune_knight.py
- test_battle_master.py
- normalize_skill
- attack_roll
- apply_fighter
- WildHeartFeatures
- test_fighter.py
- test_psi_warrior.py
- abilities_2
- random
- TODO — DnDBalancer / dnd_sim
- test_regeneration.py
- _ctx
- test_enlarge.py
- test_death.py
- PsiBulwarkAction
- aplicar_lanzamiento
- Spellcasting
- _carga
- test_area.py
- test_superior_invisibility.py
- legendary.py
- test_hechizos_pj.py
- json
- _escudo_partida
- test_pack_tactics.py
- loader.py
- apply_condition
- parse_spell
- test_magical.py
- pj_1
- test_parry.py
- extra_attacks_for
- test_undead_fortitude.py
- apply_arcane_archer
- load_monster
- test_sustituir_ataque.py
- _ctx
- consumir_marcas
- condition_parser.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- mapa.py
- ClassDef
- RollMode
- test_arquitectura.py
- AttackRange
- estado.py
- test_azer.py
- AncestralGuardianFeatures
- dorado.py
- test_multiattack.py
- _especial
- _pj
- multiattack_parser.py
- SpellSlots
- _default_targeting
- Combatant
- test_skills.py
- test_cavalier.py
- capas.py
- apply_psi_warrior
- test_spells.py
- AGENTS.md — DnDBalancer / dnd_sim
- _ejecuta
- _load
- ConditionTracker
- ActionSurgeAction
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- CombatContext
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- load_lair
- Any
- inflict_damage
- _RngNo
- test_usage.py
- README.md
- warnings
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
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (172 total, 40 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (33): apply_world_tree(), _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia() (+25 more)

### Community 1 - "test_relentless.py"
Cohesion: 0.14
Nodes (18): parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+10 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.10
Nodes (49): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista(), _presencia_ctx() (+41 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.31
Nodes (6): _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.10
Nodes (33): _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_backlash_no_se_usa_sin_reaccion_disponible() (+25 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (33): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+25 more)

### Community 6 - "pj_3"
Cohesion: 0.08
Nodes (26): apply_rune_knight(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_guards_sin_rng() (+18 more)

### Community 7 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 8 - "_atacado"
Cohesion: 0.06
Nodes (53): roll_initiative(), _accion_feinting(), _atacado(), _conoce_sweeping(), _d20_fijo(), _decide(), _ExplotaSiUsaRng, _parry() (+45 more)

### Community 9 - "spell_action"
Cohesion: 0.13
Nodes (23): spell_action(), _spell_data(), _spellcasting(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador(), test_el_lich_carga_sus_hechizos_utiles(), test_el_proyectil_magico_es_dano_automatico(), test_el_tiempo_de_casteo_marca_el_tipo_de_accion() (+15 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (62): ConditionEffect, legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+54 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+4 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (26): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx(), _mon() (+18 more)

### Community 13 - "Monster"
Cohesion: 0.07
Nodes (71): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+63 more)

### Community 14 - "storm_herald.py"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (53): eldritch_knight_prepared(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _pj(), _RngEspia, _RngQueExplota (+45 more)

### Community 16 - "test_giant.py"
Cohesion: 0.06
Nodes (28): apply_giant(), GiantFeatures, MightyImpelAction, StormAuraAction, apply_wild_magic(), WildSurgeAction, _furia(), _giant() (+20 more)

### Community 17 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (24): Attach, CallTheHuntBonus, ArcaneArcherFeatures, EldritchKnightFeatures, PsiWarriorFeatures, RuneKnightFeatures, Trait, DamageTransfer (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "apply_champion"
Cohesion: 0.11
Nodes (8): heroic_rally_amount(), apply_champion(), ChampionFeatures, test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), _trait()

### Community 21 - "combat/attack.py"
Cohesion: 0.05
Nodes (31): _agrandado(), _apply_condition_riders(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+23 more)

### Community 22 - "ActionUsage"
Cohesion: 0.15
Nodes (11): ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "_de"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de()

### Community 25 - ".alive"
Cohesion: 0.04
Nodes (12): _objetivo_enganche(), _objetivos_impel(), _hostil(), WildMagicFeatures, _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "pick"
Cohesion: 0.07
Nodes (10): pick(), _extract(), first_target_policy(), _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+2 more)

### Community 28 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 29 - "Any"
Cohesion: 0.11
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+19 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "legendary_parser.py"
Cohesion: 0.10
Nodes (13): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+5 more)

### Community 33 - "main.py"
Cohesion: 0.08
Nodes (26): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+18 more)

### Community 34 - "LegendaryState"
Cohesion: 0.12
Nodes (16): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), _ctx(), _enemigo(), _Stub (+8 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "apply_samurai"
Cohesion: 0.07
Nodes (14): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, Samurai (XGE), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva() (+6 more)

### Community 37 - "pj_2"
Cohesion: 0.09
Nodes (22): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+14 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (20): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "parse_escape"
Cohesion: 0.25
Nodes (5): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 43 - "ActionType"
Cohesion: 0.04
Nodes (17): __dir__(), __getattr__(), roll_dice(), log_line(), sample(), ActionType, AttackEntry, CombatAction (+9 more)

### Community 44 - "saving_throw"
Cohesion: 0.05
Nodes (30): _log_target(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+22 more)

### Community 45 - "abilities_4"
Cohesion: 0.12
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_las_distancias_de_30_ft_son_dato_sin_efecto() (+7 more)

### Community 46 - "Condition"
Cohesion: 0.13
Nodes (31): Condition, test_stone_rune_ya_hechizado_no_repite_la_invocacion(), test_storm_guards_sin_rng_no_consultan_pick(), ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos() (+23 more)

### Community 47 - "rules/classes/__init__.py"
Cohesion: 0.17
Nodes (4): normalize_class_name(), _params_de(), SubclassDef, CavalierFeatures

### Community 48 - "_guardado"
Cohesion: 0.20
Nodes (6): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 49 - "run_combat"
Cohesion: 0.12
Nodes (16): combat_finished(), living_teams(), CombatResult, _invoke_policy(), run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+8 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (47): ability_check(), attempt_escapes(), _contar(), EscapeCheck, begin_turn(), _ataque(), _ctx(), _data() (+39 more)

### Community 51 - "roll_d20"
Cohesion: 0.08
Nodes (4): d20(), roll_d20(), _en_5_pies(), Champion (PHB 2024)

### Community 52 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.05
Nodes (76): apply_beast(), BeastFeatures, FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia() (+68 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (14): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 57 - "TurnResources"
Cohesion: 0.09
Nodes (36): TurnResources, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas() (+28 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (40): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+32 more)

### Community 61 - "Abilities"
Cohesion: 0.09
Nodes (30): Abilities, _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), test_owlbear_multiattack_exact_counts(), _duelo() (+22 more)

### Community 62 - "_con_estilo"
Cohesion: 0.14
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+11 more)

### Community 63 - "Regeneration"
Cohesion: 0.16
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 64 - "test_lair.py"
Cohesion: 0.10
Nodes (19): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_fixture_sintetica_carga(), test_guarida_pasa_magical_a_las_salvaciones() (+11 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (35): _accion_storm(), _EspiaSalvacion, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+27 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.07
Nodes (55): maneuvers_known_count(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda(), _completa() (+47 more)

### Community 67 - "normalize_skill"
Cohesion: 0.08
Nodes (8): normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), has_escape_text(), _skill_name(), _trait_skills()

### Community 68 - "attack_roll"
Cohesion: 0.20
Nodes (19): _actualizar_distancia(), attack_roll(), _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj() (+11 more)

### Community 69 - "apply_fighter"
Cohesion: 0.08
Nodes (39): apply_class(), apply_fighter(), test_registro_de_subclase_cavalier_requiere_nivel_3(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+31 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.12
Nodes (7): apply_wild_heart(), _con_beneficio(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara()

### Community 71 - "test_fighter.py"
Cohesion: 0.09
Nodes (52): _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _mods(), _objetivo(), _RngMax (+44 more)

### Community 72 - "test_psi_warrior.py"
Cohesion: 0.08
Nodes (45): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _parchea_campo(), _parchea_golpe(), _psi(), _recibe() (+37 more)

### Community 73 - "abilities_2"
Cohesion: 0.09
Nodes (35): Background, load_background(), parse_background(), ability_check_bonus(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+27 more)

### Community 74 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.14
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificación, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 76 - "test_regeneration.py"
Cohesion: 0.30
Nodes (13): _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 77 - "_ctx"
Cohesion: 0.22
Nodes (17): construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir(), test_la_concentracion_se_pierde_al_quedar_incapacitado() (+9 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.10
Nodes (27): doblar_dados(), check_modifiers(), _condiciones(), _hooks(), _instancias(), save_modifiers(), test_esquivar_da_desventaja_ataques_y_ventaja_en_destreza(), _accion() (+19 more)

### Community 79 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.09
Nodes (23): bulwark_targets(), psionic_die_sides(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), remove_condition(), effective_ac() (+15 more)

### Community 81 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (10): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 82 - "Spellcasting"
Cohesion: 0.10
Nodes (13): Paquetes con fachada, parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+5 more)

### Community 83 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 84 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado(), fake_saving_throw() (+13 more)

### Community 85 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 86 - "legendary.py"
Cohesion: 0.14
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), LegendaryAction (+1 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (13): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+5 more)

### Community 89 - "_escudo_partida"
Cohesion: 0.14
Nodes (14): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+6 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "loader.py"
Cohesion: 0.05
Nodes (20): ability_mod(), normalize_ability(), parse_attach_effects(), _check_fields(), _construir(), _error(), _damage_type(), _norm_name() (+12 more)

### Community 92 - "apply_condition"
Cohesion: 0.09
Nodes (49): apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), _ataque(), _duelo() (+41 more)

### Community 93 - "parse_spell"
Cohesion: 0.12
Nodes (11): _avisar(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla(), parse_spell(), _slot_table(), _sumar_dados() (+3 more)

### Community 94 - "test_magical.py"
Cohesion: 0.13
Nodes (14): _cache_data(), _spell_data(), _spellcasting(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_las_variantes_de_materiales_siguen_con_aviso() (+6 more)

### Community 95 - "pj_1"
Cohesion: 0.12
Nodes (34): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+26 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 99 - "apply_arcane_archer"
Cohesion: 0.16
Nodes (15): apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_arcane_archer_requiere_nivel_3() (+7 more)

### Community 100 - "load_monster"
Cohesion: 0.10
Nodes (19): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+11 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.18
Nodes (9): AtaqueSustituido, _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 102 - "_ctx"
Cohesion: 0.10
Nodes (20): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+12 more)

### Community 103 - "consumir_marcas"
Cohesion: 0.19
Nodes (14): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador(), _marcado() (+6 more)

### Community 104 - "condition_parser.py"
Cohesion: 0.16
Nodes (6): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with()

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (27): D20Result, Attack, fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+19 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (65): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla() (+57 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "ClassDef"
Cohesion: 0.24
Nodes (7): ClassDef, register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente(), Hechizos de PJ: cómo añadir una clase lanzadora

### Community 111 - "RollMode"
Cohesion: 0.07
Nodes (34): RollMode, _avisar_ganchos_de_turno(), attack_modifiers(), test_la_ventaja_de_atletismo_se_anula_con_desventaja(), test_fire_rune_las_salvaciones_de_fin_de_turno(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), _atacante(), _ataque_melee() (+26 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "AttackRange"
Cohesion: 0.16
Nodes (29): AttackRange, test_crushing_throw_no_se_paga_si_el_ataque_falla(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_la_misma_semilla_elige_el_mismo_elemental(), _mon(), test_la_misma_semilla_elige_las_mismas_opciones(), test_retribucion_no_dania_sin_furia() (+21 more)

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

### Community 119 - "_especial"
Cohesion: 0.19
Nodes (12): CavalierMarkAttackAction, _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+4 more)

### Community 120 - "_pj"
Cohesion: 0.18
Nodes (12): _npc(), _pj(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_hechizo_de_hechizar_deja_el_estado_hechizado(), test_el_hechizo_verdadero_es_un_ataque_real_con_dano_extra(), test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), test_la_curacion_solo_se_lanza_contra_un_aliado_herido(), test_la_luz_de_hadas_senala_al_objetivo() (+4 more)

### Community 121 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 122 - "SpellSlots"
Cohesion: 0.23
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 124 - "Combatant"
Cohesion: 0.08
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 125 - "test_skills.py"
Cohesion: 0.07
Nodes (29): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), modificar_prueba() (+21 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.09
Nodes (43): _bajo_ataque(), _cargar_main(), _defiende(), _marca_con(), _parchea_ataque(), _parchea_warding(), _RngExplota, _RngSi (+35 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "apply_psi_warrior"
Cohesion: 0.25
Nodes (5): apply_psi_warrior(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 129 - "test_spells.py"
Cohesion: 0.17
Nodes (10): build_spell_actions(), _uso_de_entrada(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_los_hechizos_con_uso_limitado_tienen_uso_propio(), test_max_spell_level_limita_el_nivel_cargado() (+2 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "_ejecuta"
Cohesion: 0.21
Nodes (12): _ejecuta(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez(), test_goading_attack_marca_al_objetivo_si_falla_la_salvacion(), test_goading_attack_no_marca_si_pasa_la_salvacion(), test_menacing_attack_asusta_si_falla_la_salvacion_de_sabiduria(), test_menacing_attack_no_asusta_si_pasa_la_salvacion() (+4 more)

### Community 132 - "_load"
Cohesion: 0.21
Nodes (10): _data(), _dragon_sintetico(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024(), test_la_accion_de_condicion_del_dragon_es_un_condition_action() (+2 more)

### Community 137 - "CombatContext"
Cohesion: 0.04
Nodes (29): valid_targets(), _condicion_con_salvacion(), _condiciones_de_frase(), _frases(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies() (+21 more)

### Community 139 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 141 - "inflict_damage"
Cohesion: 0.04
Nodes (25): CombatState, DamageType, parse_damage_type(), proficiency_bonus(), AttackAction, WeaponAttackAction, ExtraDamage, CombatantType (+17 more)

### Community 150 - "test_usage.py"
Cohesion: 0.12
Nodes (16): _load_fixture(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 246 - "warnings"
Cohesion: 0.12
Nodes (10): _resistencia_legendaria(), _parse_condition_immunities(), _declara_uso(), _entradas(), _usage(), parse_usage(), UnknownUsageError, _warn() (+2 more)

### Community 248 - "_nube_partida"
Cohesion: 0.11
Nodes (13): rune_uses(), runes_known_count(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+5 more)

## Knowledge Gaps
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `test_spells.py`, `test_berserker.py`, `_ejecuta`, `ConditionTracker`, `helpers/__init__.py`, `pj_3`, `CombatContext`, `test_legendary.py`, `spell_action`, `Any`, `inflict_damage`, `storm_herald.py`, `test_utility.py`, `test_giant.py`, `dnd_sim/__init__.py`, `Monster`, `test_eldritch_knight.py`, `test_samurai.py`, `combat/attack.py`, `.alive`, `test_attach.py`, `pick`, `LegendaryState`, `apply_samurai`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `ActionType`, `saving_throw`, `abilities_4`, `rules/classes/__init__.py`, `_guardado`, `test_checks_escapes.py`, `test_loader_actions.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `Abilities`, `test_lair.py`, `test_rune_knight.py`, `test_battle_master.py`, `WildHeartFeatures`, `test_psi_warrior.py`, `_ctx`, `test_enlarge.py`, `PsiBulwarkAction`, `Spellcasting`, `_carga`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `loader.py`, `apply_condition`, `parse_spell`, `pj_1`, `test_parry.py`, `consumir_marcas`, `condition_parser.py`, `RollMode`, `AttackRange`, `warnings`, `_pj`, `Combatant`, `test_skills.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09620721554116558 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `test_relentless.py`, `inflict_damage`, `storm_herald.py`, `test_giant.py`, `apply_champion`, `combat/attack.py`, `.alive`, `pick`, `.on_rage_start`, `.survives_at_zero_hp`, `apply_samurai`, `.on_reduced_to_zero_hp`, `BarbarianFeatures`, `ActionType`, `saving_throw`, `rules/classes/__init__.py`, `test_beast.py`, `test_condition_immunities.py`, `TurnResources`, `BerserkerFeatures`, `Regeneration`, `.on_rage_end`, `WildHeartFeatures`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `Spellcasting`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `test_zealot.py`, `Any`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.after_damage_taken`, `.after_being_hit`, `AncestralGuardianFeatures`, `.after_dealing_hit`, `warnings`, `RollMode`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_relentless.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13852813852813853 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `test_spells.py`, `test_berserker.py`, `_ejecuta`, `test_wild_magic.py`, `helpers/__init__.py`, `pj_3`, `test_relentless.py`, `_atacado`, `CombatContext`, `spell_action`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_legendary.py`, `inflict_damage`, `Monster`, `test_eldritch_knight.py`, `test_giant.py`, `dnd_sim/__init__.py`, `test_samurai.py`, `test_utility.py`, `combat/attack.py`, `apply_barbarian`, `test_attach.py`, `test_ancestral_guardian.py`, `legendary_parser.py`, `main.py`, `pj_2`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `ActionType`, `Condition`, `test_checks_escapes.py`, `test_beast.py`, `TurnResources`, `test_champion.py`, `Abilities`, `_con_estilo`, `test_rune_knight.py`, `test_battle_master.py`, `attack_roll`, `apply_fighter`, `test_fighter.py`, `test_psi_warrior.py`, `abilities_2`, `random`, `test_regeneration.py`, `test_enlarge.py`, `test_death.py`, `_carga`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `_escudo_partida`, `test_pack_tactics.py`, `loader.py`, `apply_condition`, `_pj`, `test_magical.py`, `pj_1`, `test_parry.py`, `test_undead_fortitude.py`, `apply_arcane_archer`, `test_sustituir_ataque.py`, `test_zealot.py`, `RollMode`, `AttackRange`, `test_azer.py`, `_nube_partida`, `multiattack_parser.py`, `Combatant`, `test_cavalier.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
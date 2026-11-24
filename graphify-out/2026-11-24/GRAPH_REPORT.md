# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~268,725 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4973 nodes · 18394 edges · 161 communities (126 shown, 35 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1710 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cfc02f14`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- spell_parser.py
- pj_5
- save_modifiers
- test_wild_magic.py
- helpers/__init__.py
- _escudo_partida
- test_ancestral_guardian.py
- test_battle_master.py
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- test_arcane_archer.py
- _atacado
- test_eldritch_knight.py
- test_magical.py
- encounter.py
- test_samurai.py
- test_races.py
- GiantFeatures
- inflict_damage
- ActionUsage
- apply_barbarian
- BarbarianFeatures
- pick
- test_attach.py
- rules/classes/__init__.py
- AncestralGuardianFeatures
- psionic_dice_count
- fighter.py
- _hechizo
- loader.py
- main.py
- AttackRange
- puntos.py
- _ctx
- PlayerCharacter
- aplicar_lanzamiento
- test_magic_resistance.py
- test_mastery.py
- apply_condition
- test_psi_warrior.py
- Trait
- wild_magic.py
- TelekineticMasterAction
- parse_traits
- pj_2
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- run_combat
- test_beast.py
- test_condition_immunities.py
- TurnResources
- test_champion.py
- argparse
- test_martial_advantage.py
- test_undead_fortitude.py
- traits/__init__.py
- LegendaryState
- test_rune_knight.py
- apply_psi_warrior
- abilities_2
- conditions.py
- FighterFeatures
- WildHeartFeatures
- Attack
- _parchea_campo
- random
- BeastFeatures
- TODO — DnDBalancer / dnd_sim
- begin_turn
- test_relentless.py
- test_enlarge.py
- test_death.py
- PsiBulwarkAction
- Spellcasting
- test_backgrounds.py
- saving_throw
- test_area.py
- SpellcastingDef
- pj_3
- test_hechizos_pj.py
- json
- _carga
- test_pack_tactics.py
- test_berserker.py
- Abilities
- abilities_4
- SpellSlots
- pj_1
- test_parry.py
- extra_attacks_for
- classes/base.py
- PJSpellAction
- load_monster
- test_sustituir_ataque.py
- ActionSurgeAction
- apply_eldritch_knight
- verificar.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- attack_roll
- test_zealot.py
- dnd_sim/__init__.py
- Puntos de extensión de dnd_sim
- _RngBajo
- test_traits.py
- Arquitectura de `dnd_sim`
- Condition
- test_superior_invisibility.py
- test_azer.py
- roll_initiative
- dorado.py
- test_multiattack.py
- SamuraiFeatures
- Monster
- capas.py
- eldritch_knight_prepared
- estado.py
- ability_check
- test_cavalier.py
- pathlib
- parse_escape
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- ActionType
- _trait
- load_lair
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 282 edges
2. `Condition` - 245 edges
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
- `SIGUIENTE` --references--> `_parse_attack_actions()`  [INFERRED]
  TODO.md → dnd_sim/data/loader.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (161 total, 35 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (31): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara() (+23 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+19 more)

### Community 2 - "pj_5"
Cohesion: 0.14
Nodes (32): _berserker(), _ctx(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+24 more)

### Community 3 - "save_modifiers"
Cohesion: 0.24
Nodes (9): save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (36): test_la_furia_base_no_suma_en_ataques_arrojadizos(), _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+28 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (38): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+30 more)

### Community 6 - "_escudo_partida"
Cohesion: 0.10
Nodes (15): runes_known_count(), runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), _runas_sin_fuego(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 7 - "test_ancestral_guardian.py"
Cohesion: 0.16
Nodes (20): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+12 more)

### Community 8 - "test_battle_master.py"
Cohesion: 0.06
Nodes (60): maneuvers_known_count(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda(), _completa() (+52 more)

### Community 9 - "test_spells.py"
Cohesion: 0.10
Nodes (44): parse_spell(), spell_action(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion() (+36 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.05
Nodes (67): _check_fields(), _construir(), _error(), ConditionAction, ConditionEffect, legendary_phase(), _contexto(), _data() (+59 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (13): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+5 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (25): ConditionInstance, debe_usar_utilitaria(), _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+17 more)

### Community 13 - "test_arcane_archer.py"
Cohesion: 0.06
Nodes (52): apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _pj(), _RngExplota (+44 more)

### Community 14 - "_atacado"
Cohesion: 0.06
Nodes (51): _accion_feinting(), _atacado(), _conoce_sweeping(), _decide(), _ejecuta(), _parry(), _RngIdx, test_disarming_attack_no_altera_el_combate_mas_que_el_dano() (+43 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "test_magical.py"
Cohesion: 0.10
Nodes (20): apply_beast(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+12 more)

### Community 17 - "encounter.py"
Cohesion: 0.07
Nodes (22): d20(), roll_d20(), combat_finished(), living_teams(), _objetivo_enganche(), _avisar_ganchos_de_turno(), _invoke_policy(), _run_combat() (+14 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 21 - "inflict_damage"
Cohesion: 0.03
Nodes (46): parse_damage_type(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+38 more)

### Community 22 - "ActionUsage"
Cohesion: 0.05
Nodes (41): is_area_action(), ActionUsage, UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action() (+33 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (47): apply_barbarian(), SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+39 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - "pick"
Cohesion: 0.02
Nodes (28): pick(), _rasgo(), _armas_melee_de(), BerserkerFeatures, _aliados_heridos(), apply_world_tree(), _en_10_pies(), WorldTreeFeatures (+20 more)

### Community 26 - "test_attach.py"
Cohesion: 0.13
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos(), _enganche() (+20 more)

### Community 27 - "rules/classes/__init__.py"
Cohesion: 0.06
Nodes (11): heroic_rally_amount(), CavalierFeatures, apply_champion(), ChampionFeatures, EldritchKnightFeatures, Champion (PHB 2024), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+3 more)

### Community 28 - "AncestralGuardianFeatures"
Cohesion: 0.14
Nodes (5): AncestralGuardianFeatures, apply_ancestral_guardian(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_ancestral_equivalente_a_los_apply_suelto()

### Community 29 - "psionic_dice_count"
Cohesion: 0.17
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "_hechizo"
Cohesion: 0.25
Nodes (17): construir_acciones(), PCSpellcasting, _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+9 more)

### Community 32 - "loader.py"
Cohesion: 0.03
Nodes (54): normalize_ability(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+46 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "AttackRange"
Cohesion: 0.09
Nodes (45): AttackRange, apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+37 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_ctx"
Cohesion: 0.07
Nodes (26): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+18 more)

### Community 37 - "PlayerCharacter"
Cohesion: 0.11
Nodes (22): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+14 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.20
Nodes (12): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+4 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (19): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+11 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "apply_condition"
Cohesion: 0.15
Nodes (20): apply_condition(), _label(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo(), test_dos_ventajas_y_una_desventaja_se_anulan() (+12 more)

### Community 42 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (15): _guardado(), _psi(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+7 more)

### Community 43 - "Trait"
Cohesion: 0.05
Nodes (13): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), Attach, desenganchar() (+5 more)

### Community 44 - "wild_magic.py"
Cohesion: 0.07
Nodes (14): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+6 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "parse_traits"
Cohesion: 0.15
Nodes (9): _declara_uso(), _entradas(), parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_el_rasgo_se_parsea_desde_el_srd(), test_parse_traits_ignora_entradas_malformadas() (+1 more)

### Community 47 - "pj_2"
Cohesion: 0.12
Nodes (20): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+12 more)

### Community 48 - "_con_estilo"
Cohesion: 0.14
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+11 more)

### Community 49 - "test_skills.py"
Cohesion: 0.11
Nodes (19): skill_bonus(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+11 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): EscapeCheck, resolve_attack_range(), _ataque(), _check_fijo(), _fake(), _ctx(), _data(), _duelo() (+39 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "run_combat"
Cohesion: 0.11
Nodes (18): CombatResult, run_combat(), _summarize_damage(), _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos() (+10 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (14): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 57 - "TurnResources"
Cohesion: 0.06
Nodes (54): TurnResources, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, DamageRecorder, AttackModifiers, _abilities() (+46 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (42): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+34 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 62 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 63 - "traits/__init__.py"
Cohesion: 0.04
Nodes (18): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+10 more)

### Community 64 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (40): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+32 more)

### Community 66 - "apply_psi_warrior"
Cohesion: 0.11
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 67 - "abilities_2"
Cohesion: 0.14
Nodes (22): ability_check_bonus(), test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+14 more)

### Community 68 - "conditions.py"
Cohesion: 0.11
Nodes (8): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_condition(), remove_invisibility_on_action(), SuperiorInvisibility

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "Attack"
Cohesion: 0.07
Nodes (50): Attack, apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+42 more)

### Community 72 - "_parchea_campo"
Cohesion: 0.13
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 73 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.14
Nodes (13): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 76 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 77 - "test_relentless.py"
Cohesion: 0.27
Nodes (12): ctx_2(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate() (+4 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.13
Nodes (24): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "Spellcasting"
Cohesion: 0.13
Nodes (12): parse_spellcasting(), Spellcasting, _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico(), test_el_lanzador_se_lee_de_los_actions() (+4 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 83 - "saving_throw"
Cohesion: 0.03
Nodes (37): _apply_condition_riders(), _log_target(), _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+29 more)

### Community 84 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+14 more)

### Community 85 - "SpellcastingDef"
Cohesion: 0.15
Nodes (7): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 86 - "pj_3"
Cohesion: 0.08
Nodes (28): fighting_spirit_uses(), rune_uses(), apply_rune_knight(), apply_samurai(), Samurai (XGE), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+20 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (18): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+10 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "_carga"
Cohesion: 0.19
Nodes (12): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+4 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "test_berserker.py"
Cohesion: 0.14
Nodes (17): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_furia_via_accion_purga_hechizado() (+9 more)

### Community 92 - "Abilities"
Cohesion: 0.09
Nodes (39): Abilities, end_turn(), ctx_5(), _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), _pj() (+31 more)

### Community 93 - "abilities_4"
Cohesion: 0.16
Nodes (12): _nube_partida(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe(), test_cloud_rune_guards_sin_rng(), test_cloud_rune_recalcula_la_ca_contra_el_nuevo_objetivo() (+4 more)

### Community 94 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 95 - "pj_1"
Cohesion: 0.10
Nodes (38): apply_class(), test_apply_class_registra_giant(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion() (+30 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (18): _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), _pj(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "classes/base.py"
Cohesion: 0.19
Nodes (6): ClassDef, normalize_class_name(), _params_de(), register_class(), test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 99 - "PJSpellAction"
Cohesion: 0.27
Nodes (3): estadisticas_lanzador(), PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 100 - "load_monster"
Cohesion: 0.07
Nodes (25): _armor_class_value(), load_monster(), _parse_condition_immunities(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+17 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 103 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "attack_roll"
Cohesion: 0.10
Nodes (34): D20Result, RollMode, _actualizar_distancia(), attack_roll(), _renunciar_ventaja(), fijar(), espia(), espia() (+26 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (67): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla() (+59 more)

### Community 108 - "dnd_sim/__init__.py"
Cohesion: 0.06
Nodes (12): ability_mod(), normalize_tool(), CombatState, _clean(), normalize_skill(), skill_ability(), _add(), _skill_name() (+4 more)

### Community 109 - "Puntos de extensión de dnd_sim"
Cohesion: 0.11
Nodes (6): _decidir_maniobra(), _reaccionar_al_fallo(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), Puntos de extensión de dnd_sim

### Community 110 - "_RngBajo"
Cohesion: 0.13
Nodes (4): _RngBajo, _RngMax, test_roll_dice_con_piso_cuenta_los_dados_bajos_como_el_piso(), test_tactical_master_nivel_9_elige_entre_original_push_sap_slow()

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (28): _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 112 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 113 - "Condition"
Cohesion: 0.15
Nodes (27): Condition, attack_modifiers(), ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar() (+19 more)

### Community 114 - "test_superior_invisibility.py"
Cohesion: 0.35
Nodes (10): pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "roll_initiative"
Cohesion: 0.27
Nodes (9): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+1 more)

### Community 117 - "dorado.py"
Cohesion: 0.14
Nodes (11): load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (53): Monster, consumir_marcas(), _disparo(), test_arcane_shot_se_aplica_una_sola_vez_por_turno(), test_banishing_arrow_falla_la_salvacion_y_deja_incapacitado(), test_banishing_arrow_salvacion_exitosa_no_aplica_condicion(), test_beguiling_arrow_hechiza_y_termina_si_el_aliado_ataca(), test_beguiling_sin_aliados_no_tira_salvacion() (+45 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "eldritch_knight_prepared"
Cohesion: 0.20
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 123 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 125 - "ability_check"
Cohesion: 0.11
Nodes (14): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), check_modifiers() (+6 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.07
Nodes (54): _accion_marca(), _bajo_ataque(), _cargar_main(), _defiende(), _especial(), _marca_con(), _parchea_ataque(), _parchea_warding() (+46 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "parse_escape"
Cohesion: 0.25
Nodes (5): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 129 - "build_spell_actions"
Cohesion: 0.29
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 137 - "ActionType"
Cohesion: 0.04
Nodes (30): sample(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque() (+22 more)

### Community 138 - "_trait"
Cohesion: 0.10
Nodes (42): second_wind_uses(), _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _mods(), _save_fallada() (+34 more)

### Community 139 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

## Knowledge Gaps
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `spell_parser.py`, `pj_5`, `save_modifiers`, `helpers/__init__.py`, `test_battle_master.py`, `ActionType`, `test_legendary.py`, `test_spells.py`, `test_utility.py`, `test_arcane_archer.py`, `_atacado`, `test_eldritch_knight.py`, `encounter.py`, `test_samurai.py`, `GiantFeatures`, `inflict_damage`, `ActionUsage`, `BarbarianFeatures`, `pick`, `test_attach.py`, `rules/classes/__init__.py`, `psionic_dice_count`, `_hechizo`, `loader.py`, `AttackRange`, `_ctx`, `PlayerCharacter`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `test_psi_warrior.py`, `Trait`, `TelekineticMasterAction`, `test_skills.py`, `test_checks_escapes.py`, `run_combat`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `traits/__init__.py`, `LegendaryState`, `test_rune_knight.py`, `apply_psi_warrior`, `conditions.py`, `WildHeartFeatures`, `test_enlarge.py`, `PsiBulwarkAction`, `saving_throw`, `test_hechizos_pj.py`, `_carga`, `test_pack_tactics.py`, `test_berserker.py`, `Abilities`, `abilities_4`, `pj_1`, `test_parry.py`, `load_monster`, `attack_roll`, `dnd_sim/__init__.py`, `Puntos de extensión de dnd_sim`, `test_traits.py`, `test_superior_invisibility.py`, `SamuraiFeatures`, `Monster`, `ability_check`, `test_cavalier.py`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `Attack` (e.g. with `_parse_attack_actions()` and `_parse_multiattack()`) actually correct?**
  _`Attack` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10359408033826638 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `pj_5`, `test_wild_magic.py`, `helpers/__init__.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_ancestral_guardian.py`, `test_battle_master.py`, `ActionType`, `test_legendary.py`, `test_spells.py`, `_escudo_partida`, `test_arcane_archer.py`, `_atacado`, `test_eldritch_knight.py`, `test_utility.py`, `test_magical.py`, `test_samurai.py`, `inflict_damage`, `apply_barbarian`, `test_attach.py`, `psionic_dice_count`, `loader.py`, `main.py`, `AttackRange`, `PlayerCharacter`, `aplicar_lanzamiento`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `test_psi_warrior.py`, `Trait`, `pj_2`, `_con_estilo`, `test_checks_escapes.py`, `test_beast.py`, `TurnResources`, `test_champion.py`, `test_undead_fortitude.py`, `test_rune_knight.py`, `abilities_2`, `_parchea_campo`, `random`, `begin_turn`, `test_relentless.py`, `test_enlarge.py`, `test_death.py`, `pj_3`, `test_hechizos_pj.py`, `_carga`, `test_pack_tactics.py`, `test_berserker.py`, `Abilities`, `abilities_4`, `pj_1`, `test_parry.py`, `test_sustituir_ataque.py`, `apply_eldritch_knight`, `attack_roll`, `test_zealot.py`, `dnd_sim/__init__.py`, `test_traits.py`, `Condition`, `test_superior_invisibility.py`, `test_azer.py`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07770582793709528 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_world_tree.py`, `build_spell_actions`, `pj_5`, `test_wild_magic.py`, `helpers/__init__.py`, `_escudo_partida`, `test_ancestral_guardian.py`, `test_battle_master.py`, `test_spells.py`, `_trait`, `_invocada`, `test_legendary.py`, `test_arcane_archer.py`, `_atacado`, `test_eldritch_knight.py`, `test_utility.py`, `test_magical.py`, `test_samurai.py`, `inflict_damage`, `test_attach.py`, `psionic_dice_count`, `_hechizo`, `loader.py`, `AttackRange`, `PlayerCharacter`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `test_psi_warrior.py`, `TelekineticMasterAction`, `test_checks_escapes.py`, `run_combat`, `test_beast.py`, `test_condition_immunities.py`, `TurnResources`, `test_champion.py`, `test_martial_advantage.py`, `test_undead_fortitude.py`, `LegendaryState`, `test_rune_knight.py`, `abilities_2`, `Attack`, `_parchea_campo`, `test_relentless.py`, `test_enlarge.py`, `test_death.py`, `PsiBulwarkAction`, `test_area.py`, `pj_3`, `test_hechizos_pj.py`, `_carga`, `test_pack_tactics.py`, `test_berserker.py`, `Abilities`, `abilities_4`, `pj_1`, `test_parry.py`, `load_monster`, `test_sustituir_ataque.py`, `attack_roll`, `test_zealot.py`, `dnd_sim/__init__.py`, `test_traits.py`, `Arquitectura de `dnd_sim``, `Condition`, `test_superior_invisibility.py`, `test_azer.py`, `roll_initiative`, `test_cavalier.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
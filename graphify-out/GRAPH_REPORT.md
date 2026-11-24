# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~270,118 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5019 nodes · 18527 edges · 155 communities (116 shown, 39 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1739 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b6738356`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BattleMasterFeatures
- spell_parser.py
- AttackRange
- save_modifiers
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- legendary_parser.py
- BeastFeatures
- test_spells.py
- ZealotFeatures
- _ctx
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- _nube_partida
- AncestralGuardianFeatures
- test_samurai.py
- helpers/__init__.py
- psionic_dice_count
- combat/attack.py
- _ctx
- apply_barbarian
- BarbarianFeatures
- WildMagicFeatures
- test_attach.py
- build_spell_actions
- test_death.py
- test_psi_warrior.py
- fighter.py
- SpellSlots
- condition_parser.py
- main.py
- test_giant.py
- puntos.py
- run_combat
- UsageKind
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- barbarian/__init__.py
- GiantFeatures
- inflict_damage
- ability_check
- TelekineticMasterAction
- _de
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionInstance
- test_beast.py
- ctx_5
- TurnResources
- test_champion.py
- argparse
- ARCHITECTURE.md
- BerserkerFeatures
- Spellcasting
- test_lair.py
- test_rune_knight.py
- AttackAction
- apply_psi_warrior
- pj_1
- estado.py
- WildHeartFeatures
- apply_fighter
- .spend
- test_extra_damage.py
- test_undead_fortitude.py
- aplicar_lanzamiento
- PlayerCharacter
- AreaSaveAction
- test_enlarge.py
- BattleragerFeatures
- PsiBulwarkAction
- ClassDef
- test_backgrounds.py
- ActionType
- test_area.py
- runic_shield_uses
- pj_3
- test_hechizos_pj.py
- json
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_regeneration.py
- apply_condition
- attack_roll
- CallTheHuntBonus
- test_storm_herald.py
- test_parry.py
- extra_attacks_for
- _RngFalla
- hechizo_soportado
- test_superior_invisibility.py
- test_sustituir_ataque.py
- multiattack_parser.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- load_monster
- pick
- test_traits.py
- normalize_skill
- Condition
- apply_class
- test_azer.py
- dnd_sim/__init__.py
- dorado.py
- test_multiattack.py
- Monster
- capas.py
- test_cavalier.py
- pathlib
- ArcaneArcherFeatures
- AGENTS.md — DnDBalancer / dnd_sim
- traits/__init__.py
- test_fighter.py
- CombatContext
- _trait
- test_magical.py
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 289 edges
2. `Condition` - 253 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 206 edges
5. `AttackRange` - 202 edges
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
- `SIGUIENTE` --references--> `simulate()`  [INFERRED]
  TODO.md → dnd_sim/engine/stats.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (155 total, 39 thin omitted)

### Community 0 - "BattleMasterFeatures"
Cohesion: 0.07
Nodes (9): _en_60_pies(), _armas_propias(), _cobertura(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+1 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (50): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista() (+42 more)

### Community 3 - "save_modifiers"
Cohesion: 0.20
Nodes (11): save_modifiers(), test_inmovilizado_da_desventaja_solo_en_des(), test_sin_efecto_magico_o_sin_rasgo_no_anade_ventaja(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion() (+3 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (33): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla() (+25 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (45): apply_wild_heart(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), test_la_misma_semilla_elige_el_mismo_elemental(), _mon(), test_el_aura_no_funciona_fuera_de_la_furia(), _aliado(), _furia(), _mods() (+37 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.13
Nodes (29): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+21 more)

### Community 7 - "legendary_parser.py"
Cohesion: 0.09
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.13
Nodes (34): parse_spell(), spell_action(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador() (+26 more)

### Community 10 - "ZealotFeatures"
Cohesion: 0.10
Nodes (4): _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 11 - "_ctx"
Cohesion: 0.08
Nodes (26): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+18 more)

### Community 12 - "test_utility.py"
Cohesion: 0.18
Nodes (23): debe_usar_utilitaria(), _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción() (+15 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.06
Nodes (62): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+54 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (109): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+101 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (55): eldritch_knight_prepared(), MultiattackAction, apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _pj() (+47 more)

### Community 16 - "_nube_partida"
Cohesion: 0.11
Nodes (16): rune_uses(), runes_known_count(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+8 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (32): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+24 more)

### Community 19 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (40): Race, test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+32 more)

### Community 20 - "psionic_dice_count"
Cohesion: 0.08
Nodes (25): psionic_dice_count(), _amiga(), _guardado(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres() (+17 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.04
Nodes (40): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+32 more)

### Community 22 - "_ctx"
Cohesion: 0.17
Nodes (10): _ctx(), _pj(), test_el_hechizado_ataca_a_los_de_su_propio_bando(), test_el_hechizado_invierte_los_objetivos_de_ataque(), test_el_hechizo_de_hechizar_deja_el_estado_hechizado(), test_el_hechizo_verdadero_es_un_ataque_real_con_dano_extra(), test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar() (+2 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (8): _bolstering(), _espiritu(), _flores(), _infusion(), _pendiente(), _retribucion(), _teletransporte(), WildMagicFeatures

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "build_spell_actions"
Cohesion: 0.23
Nodes (9): build_spell_actions(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio() (+1 more)

### Community 28 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (24): _ataca(), _bajo_golpe(), _parchea_golpe(), _psi(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+16 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (33): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+25 more)

### Community 31 - "SpellSlots"
Cohesion: 0.28
Nodes (16): SpellSlots, construir_acciones(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 32 - "condition_parser.py"
Cohesion: 0.08
Nodes (14): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+6 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "test_giant.py"
Cohesion: 0.12
Nodes (21): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+13 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.07
Nodes (27): CombatResult, run_combat(), _summarize_damage(), _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+19 more)

### Community 37 - "UsageKind"
Cohesion: 0.07
Nodes (26): is_area_action(), _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage() (+18 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (23): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+15 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "barbarian/__init__.py"
Cohesion: 0.11
Nodes (8): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, apply_beast(), FormOfTheBeast, _habilitar_armas_naturales(), NaturalWeapon, StormAuraAction

### Community 43 - "inflict_damage"
Cohesion: 0.02
Nodes (51): roll_dice(), parse_damage_type(), _apply_condition_riders(), SaveAction, _log_target(), _aliados_en_aura(), _cd(), _dado_mar() (+43 more)

### Community 44 - "ability_check"
Cohesion: 0.15
Nodes (11): ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check() (+3 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_de"
Cohesion: 0.14
Nodes (3): _contexto(), _de(), ActionSurgeAction

### Community 47 - "loader.py"
Cohesion: 0.07
Nodes (28): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_unmodelled_conditions(), _por_datos(), _apply_enlarged_damage(), _damage_type() (+20 more)

### Community 48 - "_con_estilo"
Cohesion: 0.14
Nodes (20): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+12 more)

### Community 49 - "test_skills.py"
Cohesion: 0.07
Nodes (28): skill_ability(), has_escape_text(), parse_escape(), _skills_for(), skill_bonus(), check_modifiers(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_los_flags_de_prueba_son_por_caracteristica() (+20 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (48): attempt_escapes(), _contar(), EscapeCheck, _queda_accion(), begin_turn(), _ataque(), _check_fijo(), _fake() (+40 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "ctx_5"
Cohesion: 0.12
Nodes (16): ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 57 - "TurnResources"
Cohesion: 0.06
Nodes (76): TurnResources, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj() (+68 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (60): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+52 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 63 - "Spellcasting"
Cohesion: 0.15
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo() (+2 more)

### Community 64 - "test_lair.py"
Cohesion: 0.07
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo() (+25 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (46): RuneInvokeAction, _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+38 more)

### Community 66 - "AttackAction"
Cohesion: 0.22
Nodes (3): AttackAction, _accion_ataque(), _accion_condicion()

### Community 67 - "apply_psi_warrior"
Cohesion: 0.25
Nodes (5): apply_psi_warrior(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 68 - "pj_1"
Cohesion: 0.11
Nodes (36): apply_world_tree(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion() (+28 more)

### Community 69 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (37): apply_fighter(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+29 more)

### Community 72 - ".spend"
Cohesion: 0.20
Nodes (4): test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 75 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (6): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 76 - "PlayerCharacter"
Cohesion: 0.09
Nodes (25): _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano() (+17 more)

### Community 77 - "AreaSaveAction"
Cohesion: 0.24
Nodes (5): _check_fields(), _construir(), _error(), AreaSaveAction, _accion_salvacion()

### Community 78 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+10 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.14
Nodes (19): bulwark_targets(), psionic_die_sides(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+11 more)

### Community 81 - "ClassDef"
Cohesion: 0.24
Nodes (7): ClassDef, register_class(), test_subclase_de_otra_clase_da_value_error(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 83 - "ActionType"
Cohesion: 0.04
Nodes (21): __dir__(), __getattr__(), DamageType, log_line(), sample(), ActionType, AttackEntry, CombatAction (+13 more)

### Community 84 - "test_area.py"
Cohesion: 0.21
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 86 - "pj_3"
Cohesion: 0.09
Nodes (23): apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+15 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (21): spell_slots_for(), preparar_hechizos(), _muestrear(), _def_a5(), _lista(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+13 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 91 - "test_regeneration.py"
Cohesion: 0.30
Nodes (13): _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 92 - "apply_condition"
Cohesion: 0.06
Nodes (60): Abilities, apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), _ataque(), _data() (+52 more)

### Community 93 - "attack_roll"
Cohesion: 0.09
Nodes (36): D20Result, RollMode, attack_roll(), fijar(), espia(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico() (+28 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.10
Nodes (29): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), espia(), _furia(), _herald(), test_apply_anade_trait_y_accion() (+21 more)

### Community 96 - "test_parry.py"
Cohesion: 0.11
Nodes (39): _entradas(), parse_traits(), ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia() (+31 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "_RngFalla"
Cohesion: 0.13
Nodes (19): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+11 more)

### Community 99 - "hechizo_soportado"
Cohesion: 0.12
Nodes (14): SubclassDef, hechizo_soportado(), _legal(), test_los_hechizos_de_bonus_action_y_reaccion_no_entran_en_el_pool(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora (+6 more)

### Community 100 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.12
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion (+5 more)

### Community 102 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (17): Attack, test_el_motor_decide_y_gasta_el_dado_en_el_ataque(), test_parry_no_actua_cuando_el_battle_master_es_el_atacante(), test_parry_no_se_consulta_si_el_ataque_falla(), test_parry_se_aplica_en_el_motor_justo_antes_del_daño(), test_precision_actua_en_el_motor_tras_un_fallo(), test_relentless_el_dado_es_siempre_d8(), test_relentless_no_consulta_pick_por_debajo_del_nivel_15() (+9 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (83): rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), falla() (+75 more)

### Community 108 - "load_monster"
Cohesion: 0.10
Nodes (20): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+12 more)

### Community 109 - "pick"
Cohesion: 0.02
Nodes (23): pick(), _armas_melee_de(), _aliados_heridos(), WorldTreeFeatures, _es_aliado_vivo(), _en_5_pies(), _es_aliado(), FighterFeatures (+15 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (28): _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 112 - "normalize_skill"
Cohesion: 0.09
Nodes (9): normalize_tool(), _clean(), normalize_skill(), _add(), load_race(), parse_race(), _skill_name(), _spells_from_description() (+1 more)

### Community 113 - "Condition"
Cohesion: 0.11
Nodes (33): Condition, attack_modifiers(), _condiciones(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+25 more)

### Community 114 - "apply_class"
Cohesion: 0.14
Nodes (12): apply_class(), normalize_class_name(), test_apply_class_registra_giant(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+4 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (14): ability_mod(), CombatState, d20(), roll_d20(), proficiency_bonus(), WeaponAttackAction, CombatantType, Attach (+6 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+76 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (75): consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier(), _defiende() (+67 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "traits/__init__.py"
Cohesion: 0.04
Nodes (20): StateEffect, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+12 more)

### Community 133 - "test_fighter.py"
Cohesion: 0.10
Nodes (15): maestria_de(), _action_surge(), _ctx_recursos(), _pj_con_armas(), _RngBajo, test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado() (+7 more)

### Community 137 - "CombatContext"
Cohesion: 0.04
Nodes (38): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno(), _invoke_policy(), _run_combat(), _nuevo_ctx() (+30 more)

### Community 138 - "_trait"
Cohesion: 0.13
Nodes (37): _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+29 more)

### Community 141 - "test_magical.py"
Cohesion: 0.09
Nodes (23): _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+15 more)

## Knowledge Gaps
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `ArcaneArcherFeatures`, `spell_parser.py`, `AttackRange`, `BattleMasterFeatures`, `save_modifiers`, `traits/__init__.py`, `_mon`, `CombatContext`, `test_spells.py`, `_ctx`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `_nube_partida`, `test_samurai.py`, `psionic_dice_count`, `combat/attack.py`, `_ctx`, `BarbarianFeatures`, `test_attach.py`, `test_psi_warrior.py`, `SpellSlots`, `condition_parser.py`, `test_giant.py`, `UsageKind`, `test_magic_resistance.py`, `test_mastery.py`, `GiantFeatures`, `inflict_damage`, `ability_check`, `TelekineticMasterAction`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionInstance`, `test_beast.py`, `ctx_5`, `TurnResources`, `test_champion.py`, `BerserkerFeatures`, `Spellcasting`, `test_lair.py`, `test_rune_knight.py`, `pj_1`, `WildHeartFeatures`, `PlayerCharacter`, `test_enlarge.py`, `PsiBulwarkAction`, `ActionType`, `test_hechizos_pj.py`, `apply_condition`, `test_storm_herald.py`, `test_parry.py`, `_RngFalla`, `test_superior_invisibility.py`, `pick`, `test_traits.py`, `normalize_skill`, `dnd_sim/__init__.py`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.07180851063829788 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_wild_magic.py`, `_mon`, `test_ancestral_guardian.py`, `legendary_parser.py`, `test_fighter.py`, `test_spells.py`, `_trait`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `_nube_partida`, `test_magical.py`, `test_samurai.py`, `helpers/__init__.py`, `combat/attack.py`, `_ctx`, `apply_barbarian`, `test_attach.py`, `test_death.py`, `test_psi_warrior.py`, `main.py`, `test_giant.py`, `UsageKind`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `barbarian/__init__.py`, `inflict_damage`, `loader.py`, `_con_estilo`, `test_checks_escapes.py`, `test_beast.py`, `TurnResources`, `test_champion.py`, `test_rune_knight.py`, `AttackAction`, `pj_1`, `apply_fighter`, `test_extra_damage.py`, `test_undead_fortitude.py`, `PlayerCharacter`, `AreaSaveAction`, `test_enlarge.py`, `ActionType`, `pj_3`, `test_hechizos_pj.py`, `test_regeneration.py`, `apply_condition`, `attack_roll`, `test_storm_herald.py`, `test_parry.py`, `_RngFalla`, `test_superior_invisibility.py`, `test_sustituir_ataque.py`, `multiattack_parser.py`, `test_zealot.py`, `test_traits.py`, `Condition`, `test_azer.py`, `dnd_sim/__init__.py`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `AttackRange`, `save_modifiers`, `test_wild_magic.py`, `_mon`, `test_ancestral_guardian.py`, `test_fighter.py`, `test_spells.py`, `_trait`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `_nube_partida`, `test_magical.py`, `test_samurai.py`, `helpers/__init__.py`, `psionic_dice_count`, `combat/attack.py`, `_ctx`, `test_attach.py`, `build_spell_actions`, `test_death.py`, `test_psi_warrior.py`, `SpellSlots`, `test_giant.py`, `test_magic_resistance.py`, `test_mastery.py`, `TelekineticMasterAction`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `ctx_5`, `TurnResources`, `test_champion.py`, `ARCHITECTURE.md`, `test_lair.py`, `test_rune_knight.py`, `pj_1`, `apply_fighter`, `test_undead_fortitude.py`, `PlayerCharacter`, `test_enlarge.py`, `PsiBulwarkAction`, `test_area.py`, `test_hechizos_pj.py`, `apply_condition`, `attack_roll`, `test_storm_herald.py`, `test_parry.py`, `_RngFalla`, `test_superior_invisibility.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `load_monster`, `test_traits.py`, `Condition`, `test_azer.py`, `dnd_sim/__init__.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
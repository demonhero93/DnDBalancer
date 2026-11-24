# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~270,691 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5041 nodes · 18572 edges · 144 communities (123 shown, 21 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1750 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eaa412e8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BattleMasterFeatures
- spell_parser.py
- AttackRange
- Abilities
- pj_1
- _mon
- test_ancestral_guardian.py
- pick
- test_martial_advantage.py
- test_spells.py
- spell_action
- abilities_2
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- _ctx
- AncestralGuardianFeatures
- test_samurai.py
- test_races.py
- _parchea_campo
- combat/attack.py
- apply_battle_master
- apply_barbarian
- inflict_damage
- dnd_sim/__init__.py
- test_attach.py
- hooks
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- helpers/__init__.py
- puntos.py
- ActionUsage
- test_loader_actions.py
- _registrar_mago_falso
- test_magic_resistance.py
- test_mastery.py
- test_damage.py
- condition_parser.py
- parse_damage_type
- normalize_skill
- TelekineticMasterAction
- BarbarianFeatures
- loader.py
- _trait
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionTracker
- test_beast.py
- apply_condition
- roll_modifiers.py
- test_champion.py
- argparse
- Arquitectura de `dnd_sim`
- BerserkerFeatures
- pj_3
- test_lair.py
- Condition
- legendary_parser.py
- warnings
- test_world_tree.py
- _invocada
- WildHeartFeatures
- apply_fighter
- test_enlarge.py
- test_extra_damage.py
- test_parry.py
- test_pack_tactics.py
- Combatant
- _resolver_defensas
- random
- al_acertar
- PsiBulwarkAction
- barbarian/__init__.py
- test_backgrounds.py
- ActionType
- test_area.py
- utility.py
- Regeneration
- test_hechizos_pj.py
- json
- multiattack_parser.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- PlayerCharacter
- dorado.py
- attack_roll
- fighting_spirit_temp_hp
- test_storm_herald.py
- eldritch_knight_prepared
- extra_attacks_for
- ActionSurgeAction
- TODO — DnDBalancer / dnd_sim
- Puntos de extensión de dnd_sim
- test_sustituir_ataque.py
- GiantsMightAction
- test_azer.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- load_monster
- apply_eldritch_knight
- test_traits.py
- test_psi_warrior.py
- attack_modifiers
- apply_class
- SpellStateAction
- _duelo
- ARCHITECTURE.md
- run_combat
- MultiattackAction
- Monster
- capas.py
- _RngSi
- stealth.py
- parse_spellcasting
- _RngExplota
- test_cavalier.py
- pathlib
- saving_throw
- _parse_monster_attacks
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- fighter_extra_attacks_for
- CombatState
- fighting_spirit_uses
- combatant.py
- _ctx
- _RngSiFalla
- _fighter
- _RngNo
- _RngSinLlamadas
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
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
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (144 total, 21 thin omitted)

### Community 0 - "BattleMasterFeatures"
Cohesion: 0.08
Nodes (7): _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 1 - "spell_parser.py"
Cohesion: 0.07
Nodes (27): _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (50): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista() (+42 more)

### Community 3 - "Abilities"
Cohesion: 0.07
Nodes (56): Abilities, resolve_attack_range(), ctx_5(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras() (+48 more)

### Community 4 - "pj_1"
Cohesion: 0.11
Nodes (37): test_apply_class_registra_wild_heart(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla() (+29 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (47): apply_wild_heart(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _mon(), test_el_aura_no_funciona_fuera_de_la_furia() (+39 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.15
Nodes (26): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+18 more)

### Community 7 - "pick"
Cohesion: 0.03
Nodes (18): pick(), _pasada(), actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), _aliados_heridos(), _cd_ataque(), _en_10_pies() (+10 more)

### Community 8 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 9 - "test_spells.py"
Cohesion: 0.10
Nodes (43): parse_spell(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "spell_action"
Cohesion: 0.08
Nodes (24): Paquetes con fachada, _parse_condicion_spell(), _parse_curacion(), _parse_estado_spell(), SpellAttackAction, _accion_ataque(), _accion_condicion(), _accion_salvacion() (+16 more)

### Community 11 - "abilities_2"
Cohesion: 0.20
Nodes (19): test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency(), test_monstruo_no_tiene_level() (+11 more)

### Community 12 - "test_utility.py"
Cohesion: 0.17
Nodes (24): ConditionInstance, debe_usar_utilitaria(), _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.06
Nodes (62): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+54 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (97): roll_initiative(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _commanda(), _conoce_sweeping(), _d20_fijo() (+89 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "_ctx"
Cohesion: 0.11
Nodes (15): _ctx(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.07
Nodes (22): _actualizar_distancia(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+14 more)

### Community 22 - "apply_battle_master"
Cohesion: 0.08
Nodes (30): maneuvers_known_count(), apply_battle_master(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _pj(), test_apply_battle_master_exige_la_clase_fighter() (+22 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "inflict_damage"
Cohesion: 0.09
Nodes (12): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros() (+4 more)

### Community 25 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (34): d20(), roll_d20(), CombatResult, _EstadoCombate, _luchar(), _procesar_turnos_extra(), _resultado(), _run_combat() (+26 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "hooks"
Cohesion: 0.12
Nodes (9): hooks(), aliados_capaces(), BloodFrenzy, _condicion_posicional(), MartialAdvantage, PackTactics, test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan(), test_hooks_con_un_nombre_fuera_del_catalogo_lanza_error() (+1 more)

### Community 28 - "test_death.py"
Cohesion: 0.13
Nodes (17): combat_finished(), living_teams(), _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (25): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), giants_might_die_sides(), indomitable_uses() (+17 more)

### Community 31 - "SpellSlots"
Cohesion: 0.09
Nodes (24): SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), _caster() (+16 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (19): _furia(), _giant(), _siempre_falla(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+11 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.08
Nodes (25): ActionUsage, UsageKind, MAPA de dnd_sim, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+17 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 38 - "_registrar_mago_falso"
Cohesion: 0.19
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.07
Nodes (32): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+24 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.27
Nodes (18): _arma(), _atacante(), _ctx(), _hab(), _objetivo(), test_el_motor_invoca_topple_al_acertar(), test_graze_aplica_el_modificador_de_caracteristica_al_fallar(), test_graze_sin_modificador_positivo_no_hace_dano() (+10 more)

### Community 41 - "test_damage.py"
Cohesion: 0.14
Nodes (16): _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros() (+8 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "parse_damage_type"
Cohesion: 0.08
Nodes (10): parse_damage_type(), _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado() (+2 more)

### Community 44 - "normalize_skill"
Cohesion: 0.13
Nodes (6): _clean(), normalize_skill(), skill_ability(), test_caracteristica_asociada(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.03
Nodes (21): BarbarianFeatures, _rasgo(), _armas_melee_de(), apply_giant(), GiantFeatures, MightyImpelAction, _objetivos_impel(), apply_world_tree() (+13 more)

### Community 47 - "loader.py"
Cohesion: 0.09
Nodes (20): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+12 more)

### Community 48 - "_trait"
Cohesion: 0.26
Nodes (21): _aliado(), _con_estilo(), _enemigo(), _mods(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13() (+13 more)

### Community 49 - "test_skills.py"
Cohesion: 0.07
Nodes (31): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), check_modifiers() (+23 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (45): has_escape_text(), parse_escape(), _skills_for(), ability_check(), ability_check_bonus(), attempt_escapes(), EscapeCheck, begin_turn() (+37 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "apply_condition"
Cohesion: 0.06
Nodes (25): apply_condition(), _as_condition(), _condicion_bloqueada(), ConditionAction, _contar(), end_turn(), _label(), _queda_accion() (+17 more)

### Community 57 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (38): AttackModifiers, _condiciones(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo(), _mods_rasgos() (+30 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (56): heroic_rally_amount(), evaluar_d20(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto(), test_registro_de_subclase_cavalier_requiere_nivel_3() (+48 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 63 - "pj_3"
Cohesion: 0.17
Nodes (14): apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion(), test_pasivo_de_veneno_solo_si_conoces_hill() (+6 more)

### Community 64 - "test_lair.py"
Cohesion: 0.07
Nodes (32): load_lair(), lair_phase(), LairAction, LegendaryState, _ctx(), _dragon(), _enemigo(), lairs_dir() (+24 more)

### Community 65 - "Condition"
Cohesion: 0.09
Nodes (29): Condition, _fuego(), _parchea_fuego(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca(), test_fire_rune_el_objetivo_muerto_limpia_la_marca() (+21 more)

### Community 66 - "legendary_parser.py"
Cohesion: 0.11
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 67 - "warnings"
Cohesion: 0.11
Nodes (11): _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError (+3 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.11
Nodes (29): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo() (+21 more)

### Community 69 - "_invocada"
Cohesion: 0.11
Nodes (16): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion() (+8 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (38): apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+30 more)

### Community 72 - "test_enlarge.py"
Cohesion: 0.17
Nodes (19): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+11 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_parry.py"
Cohesion: 0.06
Nodes (62): _entradas(), parse_traits(), remove_invisibility_on_action(), ctx_2(), pj_7(), _arquero_parry(), _ataque(), _datos() (+54 more)

### Community 75 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 76 - "Combatant"
Cohesion: 0.08
Nodes (12): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), Combatant, _duelo() (+4 more)

### Community 77 - "_resolver_defensas"
Cohesion: 0.14
Nodes (9): _bando_del(), _bonus_defensivo(), _decidir_maniobra(), _defensa_del_bando(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando(), _resolver_defensas() (+1 more)

### Community 78 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 79 - "al_acertar"
Cohesion: 0.18
Nodes (9): _efectos_tras_tirada(), _reaccionar_al_fallo(), _trigger_after_attack_roll(), al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre() (+1 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.11
Nodes (19): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark() (+11 more)

### Community 81 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (16): SpellcastingDef, ExtendRageAction, FormOfTheBeast, NaturalWeapon, ClassDef, normalize_class_name(), register_class(), SubclassDef (+8 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "ActionType"
Cohesion: 0.04
Nodes (16): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), ActionType (+8 more)

### Community 84 - "test_area.py"
Cohesion: 0.15
Nodes (23): AreaSaveAction, AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj() (+15 more)

### Community 85 - "utility.py"
Cohesion: 0.19
Nodes (7): _orden_tamano(), _agarrando(), ataque_utilitario(), _condiciones(), DodgeAction, hay_utilitaria_accion(), _orden_tamano()

### Community 86 - "Regeneration"
Cohesion: 0.17
Nodes (3): _es_radiante(), Regeneration, UndeadFortitude

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (25): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+17 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 91 - "PlayerCharacter"
Cohesion: 0.11
Nodes (22): CombatContext, _log(), TurnResources, PlayerCharacter, _contexto_de_reaccion(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_monstruo_con_hechizos_conserva_sus_resultados_con_semilla_fija() (+14 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "attack_roll"
Cohesion: 0.08
Nodes (31): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+23 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (38): SaveResult, _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _furia(), _herald() (+30 more)

### Community 96 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión, TODO — DnDBalancer / dnd_sim, TODOs en código (marcados `# TODO`)

### Community 100 - "Puntos de extensión de dnd_sim"
Cohesion: 0.09
Nodes (8): Attach, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, Relentless, Puntos de extensión de dnd_sim

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.18
Nodes (9): AtaqueSustituido, _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 102 - "GiantsMightAction"
Cohesion: 0.13
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), _runas_sin_fuego(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 103 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.14
Nodes (29): D20Result, RollMode, Attack, test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+21 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.04
Nodes (74): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _accion(), _aliado() (+66 more)

### Community 108 - "load_monster"
Cohesion: 0.05
Nodes (40): _armor_class_value(), load_monster(), _parse_proficiencies(), apply_beast(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number() (+32 more)

### Community 110 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (29): _avisar_ganchos_de_turno(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 112 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (18): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia() (+10 more)

### Community 113 - "attack_modifiers"
Cohesion: 0.15
Nodes (29): attack_modifiers(), SpellFixedDamageAction, ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+21 more)

### Community 114 - "apply_class"
Cohesion: 0.09
Nodes (24): _invoke_policy(), apply_ancestral_guardian(), apply_class(), _params_de(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_registra_world_tree(), test_apply_class_equivalente_a_apply_cavalier() (+16 more)

### Community 115 - "SpellStateAction"
Cohesion: 0.20
Nodes (3): SpellStateAction, apply_concentration(), _tiene_estado()

### Community 116 - "_duelo"
Cohesion: 0.25
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 118 - "run_combat"
Cohesion: 0.18
Nodes (15): run_combat(), _summarize_damage(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+7 more)

### Community 119 - "MultiattackAction"
Cohesion: 0.22
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (86): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+78 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "_RngSi"
Cohesion: 0.24
Nodes (6): _check_fallada(), _RngSi, test_tactical_mind_no_gasta_el_uso_si_aun_asi_falla(), test_tactical_mind_sin_ctx_no_actua(), test_tactical_mind_sin_usos_no_actua_y_no_consume_rng(), test_tactical_mind_suma_d10_y_gasta_un_uso_si_la_tirada_final_pasa()

### Community 124 - "parse_spellcasting"
Cohesion: 0.22
Nodes (4): parse_spellcasting(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 125 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (83): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+75 more)

### Community 127 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 128 - "saving_throw"
Cohesion: 0.04
Nodes (36): _objetivo_enganche(), valid_targets(), SaveAction, _log_target(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, apply_damage_modifiers() (+28 more)

### Community 129 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 133 - "fighter_extra_attacks_for"
Cohesion: 0.27
Nodes (4): fighter_extra_attacks_for(), weapon_mastery_count(), test_los_golpes_del_guerrero_suben_en_5_11_y_20(), test_maestria_con_armas_cuenta_segun_el_nivel()

### Community 137 - "combatant.py"
Cohesion: 0.07
Nodes (10): ability_mod(), normalize_ability(), normalize_tool(), _check_fields(), _construir(), _error(), AttackAction, WeaponAttackAction (+2 more)

### Community 138 - "_ctx"
Cohesion: 0.10
Nodes (18): second_wind_uses(), _ctx(), _RngBajo, _RngMax, _save_fallada(), _saving_nueva(), _second_wind(), test_indomitable_no_actua_bajo_el_nivel_9() (+10 more)

### Community 154 - "_fighter"
Cohesion: 0.13
Nodes (17): _action_surge(), _ctx_recursos(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+9 more)

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `saving_throw`, `spell_parser.py`, `AttackRange`, `BattleMasterFeatures`, `Abilities`, `_mon`, `pick`, `combatant.py`, `spell_action`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `_ctx`, `test_samurai.py`, `_parchea_campo`, `combat/attack.py`, `inflict_damage`, `dnd_sim/__init__.py`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `helpers/__init__.py`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `condition_parser.py`, `parse_damage_type`, `TelekineticMasterAction`, `BarbarianFeatures`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionTracker`, `test_beast.py`, `apply_condition`, `roll_modifiers.py`, `test_champion.py`, `BerserkerFeatures`, `test_lair.py`, `warnings`, `test_world_tree.py`, `WildHeartFeatures`, `test_enlarge.py`, `test_parry.py`, `test_pack_tactics.py`, `Combatant`, `al_acertar`, `PsiBulwarkAction`, `barbarian/__init__.py`, `ActionType`, `utility.py`, `test_hechizos_pj.py`, `attack_roll`, `test_storm_herald.py`, `Attack`, `test_traits.py`, `test_psi_warrior.py`, `attack_modifiers`, `SpellStateAction`, `Monster`, `stealth.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.0824524312896406 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `_parse_monster_attacks`, `AttackRange`, `Abilities`, `pj_1`, `_mon`, `test_ancestral_guardian.py`, `combatant.py`, `spell_action`, `abilities_2`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_spells.py`, `test_samurai.py`, `_parchea_campo`, `combat/attack.py`, `apply_battle_master`, `apply_barbarian`, `dnd_sim/__init__.py`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `main.py`, `helpers/__init__.py`, `_registrar_mago_falso`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `roll_modifiers.py`, `test_champion.py`, `pj_3`, `Condition`, `legendary_parser.py`, `warnings`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `test_extra_damage.py`, `test_parry.py`, `test_pack_tactics.py`, `Combatant`, `_resolver_defensas`, `random`, `al_acertar`, `barbarian/__init__.py`, `ActionType`, `test_hechizos_pj.py`, `multiattack_parser.py`, `PlayerCharacter`, `attack_roll`, `test_storm_herald.py`, `test_sustituir_ataque.py`, `test_azer.py`, `test_zealot.py`, `load_monster`, `apply_eldritch_knight`, `test_traits.py`, `test_psi_warrior.py`, `attack_modifiers`, `apply_class`, `_duelo`, `Monster`, `_RngExplota`, `test_cavalier.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07293868921775898 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `spell_parser.py`, `AttackRange`, `Abilities`, `pj_1`, `_mon`, `test_ancestral_guardian.py`, `test_martial_advantage.py`, `combatant.py`, `test_spells.py`, `abilities_2`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `_parchea_campo`, `apply_battle_master`, `dnd_sim/__init__.py`, `_fighter`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `SpellSlots`, `helpers/__init__.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `TelekineticMasterAction`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `apply_condition`, `roll_modifiers.py`, `test_champion.py`, `Arquitectura de `dnd_sim``, `test_lair.py`, `Condition`, `test_world_tree.py`, `_invocada`, `apply_fighter`, `test_enlarge.py`, `test_parry.py`, `test_pack_tactics.py`, `Combatant`, `PsiBulwarkAction`, `test_area.py`, `test_hechizos_pj.py`, `PlayerCharacter`, `attack_roll`, `test_storm_herald.py`, `test_sustituir_ataque.py`, `test_azer.py`, `Attack`, `test_zealot.py`, `load_monster`, `test_traits.py`, `test_psi_warrior.py`, `attack_modifiers`, `_duelo`, `test_cavalier.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~270,534 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5031 nodes · 18555 edges · 142 communities (120 shown, 22 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1744 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `de76e3a8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- test_berserker.py
- Abilities
- pj_1
- helpers/__init__.py
- test_ancestral_guardian.py
- pick
- test_pack_tactics.py
- test_spells.py
- barbarian/__init__.py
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
- LegendaryState
- apply_barbarian
- BarbarianFeatures
- wild_magic.py
- test_attach.py
- hooks
- test_death.py
- psionic_dice_count
- fighter.py
- _hechizo
- BeastFeatures
- _build_party
- AttackRange
- puntos.py
- TurnResources
- test_loader_actions.py
- ClassDef
- test_magic_resistance.py
- test_mastery.py
- test_damage.py
- GiantFeatures
- StormHeraldFeatures
- normalize_skill
- TelekineticMasterAction
- _de
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionInstance
- test_beast.py
- test_condition_immunities.py
- test_battlerager.py
- test_champion.py
- argparse
- ARCHITECTURE.md
- BerserkerFeatures
- pj_3
- test_lair.py
- test_rune_knight.py
- IntimidatingPresenceAction
- run_combat
- test_world_tree.py
- estado.py
- WildHeartFeatures
- apply_fighter
- SpellSlots
- test_extra_damage.py
- test_parry.py
- pj_2
- load_monster
- _revienta
- random
- aplicar_lanzamiento
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- saving_throw
- test_area.py
- _nube_partida
- roll_modifiers.py
- test_hechizos_pj.py
- json
- consumir_marcas
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- PlayerCharacter
- apply_condition
- _escudo_partida
- SamuraiFeatures
- test_storm_herald.py
- _carga
- _habilitar_armas_naturales
- _RngFalla
- PJSpellAction
- DamageTransfer
- test_sustituir_ataque.py
- GiantsMightAction
- test_azer.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- test_loader.py
- apply_champion
- SaveDamage
- test_traits.py
- test_psi_warrior.py
- Condition
- apply_class
- BattleragerFeatures
- SaveResult
- daño_base_arma
- test_multiattack.py
- _especial
- Monster
- capas.py
- test_turn_resistance.py
- stealth.py
- DamageRecorder
- _golpe_sin_armas
- test_cavalier.py
- pathlib
- inflict_damage
- _nuevo_ataque
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- dnd_sim/__init__.py
- _trait
- _RngSiFalla
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _RngBajo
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
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (142 total, 22 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (10): _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, EldritchKnightFeatures, _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente() (+2 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.05
Nodes (36): has_escape_text(), parse_escape(), _skills_for(), _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta() (+28 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.15
Nodes (34): _berserker(), _ctx(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "Abilities"
Cohesion: 0.09
Nodes (41): Abilities, end_turn(), RepeatSave, ctx_5(), _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load() (+33 more)

### Community 4 - "pj_1"
Cohesion: 0.12
Nodes (30): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+22 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (38): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+30 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 7 - "pick"
Cohesion: 0.03
Nodes (15): pick(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _es_aliado_vivo(), _en_5_pies(), _es_aliado(), FighterFeatures (+7 more)

### Community 8 - "test_pack_tactics.py"
Cohesion: 0.13
Nodes (27): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+19 more)

### Community 9 - "test_spells.py"
Cohesion: 0.06
Nodes (67): Paquetes con fachada, build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, test_el_hechizo_enlarge_es_un_estado_self(), _spell_data() (+59 more)

### Community 10 - "barbarian/__init__.py"
Cohesion: 0.08
Nodes (15): apply_storm_herald(), StormAuraAction, apply_world_tree(), WorldTreeFeatures, apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures (+7 more)

### Community 11 - "abilities_2"
Cohesion: 0.16
Nodes (22): ability_check_bonus(), test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+14 more)

### Community 12 - "test_utility.py"
Cohesion: 0.15
Nodes (26): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _ctx(), _mon(), _pj(), _siempre_falla() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.07
Nodes (59): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), _pj() (+51 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (110): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+102 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (58): eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024), _ek() (+50 more)

### Community 16 - "_ctx"
Cohesion: 0.07
Nodes (25): RuneInvokeAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+17 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.08
Nodes (23): _actualizar_distancia(), _bando_del(), _bonus_defensivo(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada() (+15 more)

### Community 22 - "LegendaryState"
Cohesion: 0.12
Nodes (14): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _enemigo(), _Stub, test_dos_acciones_uniformes(), test_no_actua_si_el_combate_cae_en_medio() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (47): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+39 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - "wild_magic.py"
Cohesion: 0.08
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.10
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 27 - "hooks"
Cohesion: 0.18
Nodes (5): _apply_condition_riders(), _efectos_de_impacto(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks()

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (16): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+8 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "_hechizo"
Cohesion: 0.28
Nodes (16): construir_acciones(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 33 - "_build_party"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "AttackRange"
Cohesion: 0.10
Nodes (27): rage_damage(), AttackRange, apply_giant(), MightyImpelAction, test_rage_damage_tabla_phb(), _furia(), _giant(), test_apply_anade_trait_y_accion() (+19 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "TurnResources"
Cohesion: 0.10
Nodes (16): TurnResources, ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.11
Nodes (17): is_area_action(), AttackAction, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+9 more)

### Community 38 - "ClassDef"
Cohesion: 0.15
Nodes (14): ClassDef, register_class(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply() (+6 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (24): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.18
Nodes (24): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+16 more)

### Community 41 - "test_damage.py"
Cohesion: 0.14
Nodes (15): _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage(), test_immunity_zero(), test_invalid_damage_type_raises() (+7 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "normalize_skill"
Cohesion: 0.07
Nodes (10): ability_mod(), normalize_ability(), normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), _parse_proficiencies() (+2 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_de"
Cohesion: 0.05
Nodes (12): _armas_melee_de(), _es_aliado(), _furia_de(), _contexto(), _de(), _orden_tamano(), _rasgo(), _otros_enemigos() (+4 more)

### Community 47 - "loader.py"
Cohesion: 0.03
Nodes (62): parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+54 more)

### Community 48 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 49 - "test_skills.py"
Cohesion: 0.06
Nodes (31): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), check_modifiers() (+23 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (48): ability_check(), attempt_escapes(), EscapeCheck, _prueba(), _ataque(), _ctx(), _data(), _duelo() (+40 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.18
Nodes (15): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+7 more)

### Community 52 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (87): WeaponAttackAction, apply_beast(), FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia() (+79 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.10
Nodes (15): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 57 - "test_battlerager.py"
Cohesion: 0.19
Nodes (32): apply_battlerager(), SpikedArmorAction, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj() (+24 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (34): _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura(), test_defense_como_primero_no_duplica_la_ca(), test_defy_death_es_dato_sin_efecto() (+26 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 63 - "pj_3"
Cohesion: 0.09
Nodes (23): apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_guards_sin_rng(), test_karg_runas_invalido_da_error() (+15 more)

### Community 64 - "test_lair.py"
Cohesion: 0.10
Nodes (19): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+11 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+35 more)

### Community 66 - "IntimidatingPresenceAction"
Cohesion: 0.17
Nodes (13): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14(), test_presencia_sin_rng_no_paga() (+5 more)

### Community 67 - "run_combat"
Cohesion: 0.14
Nodes (16): run_combat(), _summarize_damage(), _load_fixture(), test_reproducibilidad_con_guarida(), combate(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+8 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.11
Nodes (30): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_class_registra_world_tree(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+22 more)

### Community 69 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.14
Nodes (4): _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_class_registra_wild_heart()

### Community 71 - "apply_fighter"
Cohesion: 0.12
Nodes (33): apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+25 more)

### Community 72 - "SpellSlots"
Cohesion: 0.17
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.23
Nodes (17): _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 74 - "test_parry.py"
Cohesion: 0.06
Nodes (61): _declara_uso(), _entradas(), parse_traits(), ctx_2(), pj_7(), _arquero_parry(), _ataque(), _datos() (+53 more)

### Community 75 - "pj_2"
Cohesion: 0.10
Nodes (21): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+13 more)

### Community 76 - "load_monster"
Cohesion: 0.08
Nodes (23): load_monster(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), print_report(), simulate() (+15 more)

### Community 77 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 78 - "random"
Cohesion: 0.20
Nodes (18): AttackModifiers, _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben() (+10 more)

### Community 79 - "aplicar_lanzamiento"
Cohesion: 0.12
Nodes (11): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales() (+3 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.13
Nodes (6): normalize_class_name(), _params_de(), SubclassDef, ActionSurgeAction, SecondWindAction, Fighter: cómo añadir una subclase

### Community 82 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 83 - "saving_throw"
Cohesion: 0.04
Nodes (26): __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), log_line(), proficiency_bonus(), sample() (+18 more)

### Community 84 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 85 - "_nube_partida"
Cohesion: 0.12
Nodes (12): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+4 more)

### Community 86 - "roll_modifiers.py"
Cohesion: 0.12
Nodes (10): _condiciones(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo(), _mods_rasgos() (+2 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (18): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+10 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "consumir_marcas"
Cohesion: 0.17
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 91 - "PlayerCharacter"
Cohesion: 0.21
Nodes (16): PlayerCharacter, begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+8 more)

### Community 92 - "apply_condition"
Cohesion: 0.13
Nodes (21): apply_condition(), _label(), resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo() (+13 more)

### Community 93 - "_escudo_partida"
Cohesion: 0.20
Nodes (10): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos(), test_runic_shield_sin_usos_no_consulta_rng() (+2 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (46): test_giant_stature_amplia_el_limite_de_agarrar(), test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia() (+38 more)

### Community 96 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 97 - "_habilitar_armas_naturales"
Cohesion: 0.22
Nodes (6): _clamp(), extra_attacks_for(), rage_uses(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "_RngFalla"
Cohesion: 0.14
Nodes (18): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+10 more)

### Community 99 - "PJSpellAction"
Cohesion: 0.13
Nodes (11): PJSpellAction, DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión (+3 more)

### Community 100 - "DamageTransfer"
Cohesion: 0.15
Nodes (5): DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.17
Nodes (9): _sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 102 - "GiantsMightAction"
Cohesion: 0.14
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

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
Cohesion: 0.09
Nodes (45): D20Result, RollMode, attack_roll(), Attack, AtaqueSustituido, Arcane Archer (XGE), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling() (+37 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (69): _mon(), _accion(), _aliado(), _ctx(), _decision(), espia(), _espiar_divine(), _fallos() (+61 more)

### Community 108 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 109 - "apply_champion"
Cohesion: 0.11
Nodes (9): heroic_rally_amount(), apply_champion(), ChampionFeatures, Champion (PHB 2024), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), test_remarkable_athlete_no_concede_competencia_en_atletismo() (+1 more)

### Community 110 - "SaveDamage"
Cohesion: 0.19
Nodes (7): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, SaveDamage

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (29): _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 112 - "test_psi_warrior.py"
Cohesion: 0.18
Nodes (10): apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior() (+2 more)

### Community 113 - "Condition"
Cohesion: 0.09
Nodes (48): doblar_dados(), Condition, attack_modifiers(), ctx_3(), _accion(), _ataque(), _datos(), _duergar() (+40 more)

### Community 114 - "apply_class"
Cohesion: 0.15
Nodes (17): apply_class(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_subclase_de_fighter_inexistente_da_value_error(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto(), test_apply_class_normaliza_el_nombre() (+9 more)

### Community 116 - "SaveResult"
Cohesion: 0.17
Nodes (13): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, _siempre_falla(), stub(), stub() (+5 more)

### Community 117 - "daño_base_arma"
Cohesion: 0.17
Nodes (6): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), daño_base_arma(), _piso_dados_rasgos()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_especial"
Cohesion: 0.26
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (83): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+75 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 126 - "test_cavalier.py"
Cohesion: 0.11
Nodes (34): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), _RngExplota, test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli() (+26 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "inflict_damage"
Cohesion: 0.05
Nodes (20): DamageType, parse_damage_type(), NaturalWeapon, ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _absorber_pv_temporales(), apply_damage_modifiers() (+12 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.03
Nodes (13): Trait, aliados_capaces(), BloodFrenzy, _condicion_posicional(), MartialAdvantage, PackTactics, _es_radiante(), _guardar_salvacion() (+5 more)

### Community 137 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (54): CombatState, combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno(), CombatResult, _invoke_policy() (+46 more)

### Community 138 - "_trait"
Cohesion: 0.10
Nodes (44): second_wind_uses(), _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _save_fallada(), _saving_nueva() (+36 more)

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `inflict_damage`, `spell_parser.py`, `Puntos de extensión de dnd_sim`, `test_berserker.py`, `Abilities`, `helpers/__init__.py`, `pick`, `test_pack_tactics.py`, `dnd_sim/__init__.py`, `barbarian/__init__.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `_ctx`, `test_samurai.py`, `combat/attack.py`, `LegendaryState`, `BarbarianFeatures`, `test_attach.py`, `psionic_dice_count`, `_hechizo`, `AttackRange`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `GiantFeatures`, `StormHeraldFeatures`, `normalize_skill`, `TelekineticMasterAction`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionInstance`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `pj_3`, `test_lair.py`, `test_rune_knight.py`, `IntimidatingPresenceAction`, `test_world_tree.py`, `WildHeartFeatures`, `test_parry.py`, `_revienta`, `PsiBulwarkAction`, `saving_throw`, `roll_modifiers.py`, `test_hechizos_pj.py`, `consumir_marcas`, `apply_condition`, `SamuraiFeatures`, `test_storm_herald.py`, `_carga`, `_RngFalla`, `DamageTransfer`, `Attack`, `test_traits.py`, `test_psi_warrior.py`, `daño_base_arma`, `Monster`, `stealth.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.05427547363031234 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `inflict_damage`, `Puntos de extensión de dnd_sim`, `AGENTS.md — DnDBalancer / dnd_sim`, `spell_parser.py`, `Trait`, `pj_1`, `dnd_sim/__init__.py`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `combat/attack.py`, `LegendaryState`, `wild_magic.py`, `BeastFeatures`, `test_mastery.py`, `GiantFeatures`, `StormHeraldFeatures`, `_de`, `test_checks_escapes.py`, `ARCHITECTURE.md`, `pj_3`, `run_combat`, `test_world_tree.py`, `WildHeartFeatures`, `apply_fighter`, `pj_2`, `aplicar_lanzamiento`, `PsiBulwarkAction`, `saving_throw`, `test_area.py`, `roll_modifiers.py`, `apply_condition`, `SamuraiFeatures`, `PJSpellAction`, `apply_champion`, `Monster`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04673807205452775 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `inflict_damage`, `spell_parser.py`, `_nuevo_ataque`, `test_berserker.py`, `pj_1`, `helpers/__init__.py`, `test_ancestral_guardian.py`, `Abilities`, `test_pack_tactics.py`, `dnd_sim/__init__.py`, `test_spells.py`, `abilities_2`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `combat/attack.py`, `apply_barbarian`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `_build_party`, `AttackRange`, `test_loader_actions.py`, `ClassDef`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `loader.py`, `_con_estilo`, `test_checks_escapes.py`, `test_beast.py`, `test_battlerager.py`, `test_champion.py`, `pj_3`, `test_rune_knight.py`, `test_world_tree.py`, `apply_fighter`, `test_extra_damage.py`, `test_parry.py`, `pj_2`, `load_monster`, `_revienta`, `random`, `saving_throw`, `_nube_partida`, `roll_modifiers.py`, `test_hechizos_pj.py`, `consumir_marcas`, `PlayerCharacter`, `apply_condition`, `_escudo_partida`, `test_storm_herald.py`, `_carga`, `_RngFalla`, `test_sustituir_ataque.py`, `test_azer.py`, `test_zealot.py`, `SaveDamage`, `test_traits.py`, `test_psi_warrior.py`, `Condition`, `apply_class`, `daño_base_arma`, `Monster`, `_golpe_sin_armas`, `test_cavalier.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
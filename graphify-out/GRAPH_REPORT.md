# Graph Report - DnDBalancer  (2026-11-26)

## Corpus Check
- 289 files · ~258,421 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4716 nodes · 16793 edges · 151 communities (128 shown, 23 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1752 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e1aed4ba`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- test_berserker.py
- _load
- test_wild_magic.py
- AttackRange
- test_ancestral_guardian.py
- ActionType
- test_martial_advantage.py
- test_spells.py
- parse_damage_type
- test_proficiency.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- wild_magic.py
- test_samurai.py
- test_races.py
- _revienta
- Combatant
- attack_damage.py
- apply_barbarian
- apply_condition
- .alive
- test_attach.py
- hooks
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- test_loader_actions.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- Abilities
- condition_parser.py
- storm_herald.py
- normalize_ability
- test_psi_warrior.py
- BarbarianFeatures
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionInstance
- test_beast.py
- test_condition_immunities.py
- _revienta
- test_champion.py
- argparse
- test_arquitectura.py
- BerserkerFeatures
- apply_rune_knight
- test_lair.py
- test_rune_knight.py
- legendary_parser.py
- LegendaryState
- test_world_tree.py
- RuneInvokeAction
- WildHeartFeatures
- apply_fighter
- test_enlarge.py
- helpers/__init__.py
- test_superior_invisibility.py
- RollMode
- simulate
- GiantFeatures
- random
- FighterFeatures
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- pick
- AttackAction
- encounter.py
- warnings
- test_hechizos_pj.py
- json
- multiattack_parser.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- begin_turn
- dorado.py
- spell_action
- SamuraiFeatures
- test_storm_herald.py
- run_combat
- test_cloud_rune_guards_sin_rng
- _de
- SpellcastingDef
- caster.py
- test_sustituir_ataque.py
- parse_traits
- pj_con_espada
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- test_magical.py
- DamageTransfer
- apply_eldritch_knight
- test_traits.py
- _guardado
- Condition
- apply_class
- intentar_desenganche
- .ataque_de_oportunidad
- Samurai (XGE)
- test_multiattack.py
- RuneKnightFeatures
- Monster
- capas.py
- load_monster
- Any
- test_undead_fortitude.py
- BattleragerFeatures
- test_cavalier.py
- pathlib
- valid_targets
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- inflict_damage
- damage_mitigation.py
- Psi Warrior (PHB 2024)
- Any
- roll_modifiers.py
- dnd_sim/__init__.py
- _trait
- estado.py
- saving_throw
- modificar_salvacion
- Arquitectura de `dnd_sim`
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- RngMax
- __dir__
- __getattr__
- ctx_recursos
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 259 edges
2. `Condition` - 253 edges
3. `Monster` - 231 edges
4. `attack_roll()` - 207 edges
5. `AttackRange` - 202 edges
6. `apply_condition()` - 191 edges
7. `apply_fighter()` - 168 edges
8. `RollMode` - 146 edges
9. `pick()` - 143 edges
10. `inflict_damage()` - 118 edges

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

## Communities (151 total, 23 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.10
Nodes (4): _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), Puntos de extensión de dnd_sim

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "_load"
Cohesion: 0.18
Nodes (15): _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024() (+7 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (28): _con_cola(), _con_efecto(), espia(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto(), test_controlled_surge_elige_uno_de_los_dos_efectos() (+20 more)

### Community 5 - "AttackRange"
Cohesion: 0.08
Nodes (57): AttackRange, test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _mon(), _mods(), _pick_fijo(), espia() (+49 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "ActionType"
Cohesion: 0.04
Nodes (29): ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), RageAction, ActionSurgeAction (+21 more)

### Community 8 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (12): aliado_monstruo(), pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste() (+4 more)

### Community 9 - "test_spells.py"
Cohesion: 0.14
Nodes (43): parse_spell(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador() (+35 more)

### Community 10 - "parse_damage_type"
Cohesion: 0.05
Nodes (13): parse_damage_type(), Parry, TurnResistance, aliados_capaces(), _condicion_posicional(), MartialAdvantage, PackTactics, SuperiorInvisibility (+5 more)

### Community 11 - "test_proficiency.py"
Cohesion: 0.10
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), test_giant_stature_amplia_el_limite_de_agarrar(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.07
Nodes (64): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), legendary_phase(), LegendaryAction, _presupuesto() (+56 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (117): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+109 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (56): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), _ek(), _lista(), _orco() (+48 more)

### Community 16 - "ctx_runas"
Cohesion: 0.11
Nodes (24): GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+16 more)

### Community 17 - "wild_magic.py"
Cohesion: 0.10
Nodes (14): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+6 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "Combatant"
Cohesion: 0.08
Nodes (19): _actualizar_distancia(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+11 more)

### Community 22 - "attack_damage.py"
Cohesion: 0.11
Nodes (13): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+5 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (57): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), CheckModifiers, SaveModifiers, _resultado() (+49 more)

### Community 24 - "apply_condition"
Cohesion: 0.10
Nodes (45): apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), test_el_bando_pj_tambien_puede_ser_inmune(), test_sin_el_rasgo_la_condicion_no_bloquea() (+37 more)

### Community 25 - ".alive"
Cohesion: 0.07
Nodes (5): WildMagicFeatures, _aliados_heridos(), _en_10_pies(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 26 - "test_attach.py"
Cohesion: 0.23
Nodes (25): ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega(), test_damage_transfer_no_aplica_sin_enganche() (+17 more)

### Community 27 - "hooks"
Cohesion: 0.12
Nodes (9): _apply_condition_riders(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), BloodFrenzy, test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan(), test_hooks_con_un_nombre_fuera_del_catalogo_lanza_error() (+1 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (25): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), giants_might_die_sides(), giants_might_uses() (+17 more)

### Community 31 - "SpellSlots"
Cohesion: 0.15
Nodes (20): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 33 - "main.py"
Cohesion: 0.10
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 34 - "test_giant.py"
Cohesion: 0.12
Nodes (12): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_la_misma_semilla_elige_el_mismo_elemental() (+4 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.11
Nodes (16): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente() (+8 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.21
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (20): _prueba(), _sal(), pj(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), spy() (+12 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "Abilities"
Cohesion: 0.17
Nodes (22): Abilities, PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_owlbear_multiattack_exact_counts(), _duelo(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier() (+14 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 43 - "storm_herald.py"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (23): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+15 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (6): BarbarianFeatures, ExtendRageAction, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "loader.py"
Cohesion: 0.11
Nodes (17): parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack() (+9 more)

### Community 48 - "_con_estilo"
Cohesion: 0.18
Nodes (21): _check_fallada(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+13 more)

### Community 49 - "test_skills.py"
Cohesion: 0.06
Nodes (22): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (49): ability_check(), CheckResult, attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake() (+41 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "ConditionInstance"
Cohesion: 0.20
Nodes (4): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab()

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (83): FormOfTheBeast, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+75 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.22
Nodes (12): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas(), test_la_condicion_de_un_rider_no_se_aplica_si_el_objetivo_es_inmune() (+4 more)

### Community 57 - "_revienta"
Cohesion: 0.09
Nodes (20): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+12 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (43): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+35 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 63 - "apply_rune_knight"
Cohesion: 0.14
Nodes (10): DamageType, apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+2 more)

### Community 64 - "test_lair.py"
Cohesion: 0.12
Nodes (19): load_lair(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido() (+11 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (33): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+25 more)

### Community 66 - "legendary_parser.py"
Cohesion: 0.10
Nodes (13): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+5 more)

### Community 67 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.06
Nodes (21): SpikedArmorAction, NaturalWeapon, apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree() (+13 more)

### Community 69 - "RuneInvokeAction"
Cohesion: 0.18
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.12
Nodes (7): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara()

### Community 71 - "apply_fighter"
Cohesion: 0.07
Nodes (36): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), maestria_de(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+28 more)

### Community 72 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 73 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (29): barbaro(), contexto(), ctx_dano(), ctx_quieto(), ctx_semilla(), ctx_skills(), furia(), furia_con_entorno() (+21 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 75 - "RollMode"
Cohesion: 0.21
Nodes (18): RollMode, attack_modifiers(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_siendo_invisible_da_ventaja(), test_dos_invisibles_se_atacan_con_normalidad(), test_sin_invisible_no_hay_desventaja(), test_ventaja_y_desventaja_de_invisible_y_derribado_se_cancelan(), _datos() (+10 more)

### Community 76 - "simulate"
Cohesion: 0.16
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano() (+1 more)

### Community 78 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.07
Nodes (9): heroic_rally_amount(), SecondWindAction, CavalierFeatures, apply_champion(), ChampionFeatures, apply_psi_warrior(), PsiWarriorFeatures, Champion (PHB 2024) (+1 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (17): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "pick"
Cohesion: 0.05
Nodes (15): roll_dice(), log_line(), proficiency_bonus(), pick(), AttackEntry, _log(), _en_5_pies(), _armas_propias() (+7 more)

### Community 84 - "AttackAction"
Cohesion: 0.09
Nodes (32): sample(), _check_fields(), _construir(), _error(), AttackAction, SaveAction, AreaSaveAction, AreaTargeting (+24 more)

### Community 85 - "encounter.py"
Cohesion: 0.09
Nodes (18): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+10 more)

### Community 86 - "warnings"
Cohesion: 0.12
Nodes (10): _resistencia_legendaria(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn() (+2 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.16
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.12
Nodes (8): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 91 - "begin_turn"
Cohesion: 0.25
Nodes (14): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "spell_action"
Cohesion: 0.13
Nodes (16): parse_spellcasting(), spell_action(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _spell_data() (+8 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (33): apply_storm_herald(), StormAuraAction, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+25 more)

### Community 96 - "run_combat"
Cohesion: 0.15
Nodes (11): run_combat(), _summarize_damage(), DamageRecorder, _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga() (+3 more)

### Community 97 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.16
Nodes (14): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+6 more)

### Community 98 - "_de"
Cohesion: 0.12
Nodes (6): _contexto(), _de(), _rasgo(), _aliados(), _armas_de(), _telekinetic_master_vigente()

### Community 99 - "SpellcastingDef"
Cohesion: 0.08
Nodes (19): spell_slots_for(), SpellcastingDef, SubclassDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+11 more)

### Community 100 - "caster.py"
Cohesion: 0.20
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.19
Nodes (8): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "parse_traits"
Cohesion: 0.12
Nodes (11): _build_traits(), _entradas(), parse_traits(), Attach, test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion() (+3 more)

### Community 103 - "pj_con_espada"
Cohesion: 0.23
Nodes (17): HeatedBody, pj_con_espada(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia() (+9 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (54): D20Result, attack_roll(), Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo() (+46 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (71): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion(), _decision() (+63 more)

### Community 108 - "test_magical.py"
Cohesion: 0.12
Nodes (19): apply_beast(), apply_damage_modifiers(), _is_petrified(), test_apply_beast_sin_clase_da_value_error(), test_petrificado_tiene_resistencia_a_todo(), test_sin_condiciones_el_dano_no_cambia(), _cache_data(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+11 more)

### Community 109 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 111 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 112 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 113 - "Condition"
Cohesion: 0.19
Nodes (18): Condition, _accion(), _ataque(), _datos(), _duergar(), test_atacar_deja_de_ser_invisible(), test_ejecutar_invisibility_aplica_el_estado(), test_el_duergar_carga_su_invisibility_como_accion_de_estado() (+10 more)

### Community 114 - "apply_class"
Cohesion: 0.08
Nodes (33): apply_battlerager(), _nuevo_ataque(), apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_exige_clase_barbaro() (+25 more)

### Community 115 - "intentar_desenganche"
Cohesion: 0.21
Nodes (5): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por()

### Community 117 - "Samurai (XGE)"
Cohesion: 0.12
Nodes (5): fighting_spirit_temp_hp(), fighting_spirit_uses(), Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel(), test_tabla_fighting_spirit_uses_por_nivel()

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+76 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "load_monster"
Cohesion: 0.12
Nodes (18): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+10 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (92): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+84 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "valid_targets"
Cohesion: 0.08
Nodes (7): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), _aliados_elegibles()

### Community 129 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "inflict_damage"
Cohesion: 0.11
Nodes (20): _absorber_pv_temporales(), _hooks(), inflict_damage(), _mark_dead_if_down(), _notify_damage_dealt(), _notify_damage_taken(), _salvar_a_cero(), test_inflict_damage_absorbe_antes_que_los_pv() (+12 more)

### Community 133 - "damage_mitigation.py"
Cohesion: 0.28
Nodes (3): _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica()

### Community 134 - "Psi Warrior (PHB 2024)"
Cohesion: 0.25
Nodes (5): psionic_die_sides(), CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 135 - "Any"
Cohesion: 0.29
Nodes (3): _as_condition(), _condicion_bloqueada(), _contar()

### Community 136 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (22): Paquetes con fachada, check_modifiers(), _condiciones(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos() (+14 more)

### Community 137 - "dnd_sim/__init__.py"
Cohesion: 0.08
Nodes (9): ability_mod(), _clean(), normalize_skill(), skill_ability(), _skill_name(), _trait_skills(), WeaponAttackAction, CombatantType (+1 more)

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (37): second_wind_uses(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2() (+29 more)

### Community 139 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 140 - "saving_throw"
Cohesion: 0.06
Nodes (24): d20(), roll_d20(), _log_target(), _cd_ataque(), _contar_resistencia(), legendary_resistance(), registrar_resistencia_legendaria(), apply_save_damage() (+16 more)

### Community 141 - "modificar_salvacion"
Cohesion: 0.25
Nodes (4): modificar_prueba(), modificar_salvacion(), _modificar_tirada(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto()

### Community 142 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 154 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `valid_targets`, `spell_parser.py`, `test_berserker.py`, `Puntos de extensión de dnd_sim`, `AttackRange`, `Any`, `roll_modifiers.py`, `dnd_sim/__init__.py`, `ActionType`, `parse_damage_type`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `ctx_runas`, `test_spells.py`, `test_samurai.py`, `Combatant`, `attack_damage.py`, `apply_condition`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `test_giant.py`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `Abilities`, `condition_parser.py`, `storm_herald.py`, `test_psi_warrior.py`, `BarbarianFeatures`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionInstance`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `test_lair.py`, `test_rune_knight.py`, `LegendaryState`, `test_world_tree.py`, `WildHeartFeatures`, `test_enlarge.py`, `helpers/__init__.py`, `test_superior_invisibility.py`, `RollMode`, `GiantFeatures`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `pick`, `warnings`, `test_hechizos_pj.py`, `spell_action`, `SamuraiFeatures`, `test_storm_herald.py`, `test_cloud_rune_guards_sin_rng`, `Attack`, `test_magical.py`, `DamageTransfer`, `test_traits.py`, `_guardado`, `intentar_desenganche`, `RuneKnightFeatures`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.09815078236130868 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_berserker.py`, `AttackRange`, `test_ancestral_guardian.py`, `ActionType`, `roll_modifiers.py`, `dnd_sim/__init__.py`, `_trait`, `test_proficiency.py`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_spells.py`, `test_samurai.py`, `_revienta`, `Combatant`, `attack_damage.py`, `apply_barbarian`, `apply_condition`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `main.py`, `test_giant.py`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `Abilities`, `test_psi_warrior.py`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `_revienta`, `test_champion.py`, `apply_rune_knight`, `test_rune_knight.py`, `legendary_parser.py`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `helpers/__init__.py`, `test_superior_invisibility.py`, `RollMode`, `simulate`, `random`, `pick`, `AttackAction`, `test_hechizos_pj.py`, `multiattack_parser.py`, `begin_turn`, `test_storm_herald.py`, `test_cloud_rune_guards_sin_rng`, `test_sustituir_ataque.py`, `parse_traits`, `pj_con_espada`, `test_magical.py`, `test_traits.py`, `apply_class`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `valid_targets`, `Puntos de extensión de dnd_sim`, `test_ancestral_guardian.py`, `roll_modifiers.py`, `dnd_sim/__init__.py`, `parse_damage_type`, `wild_magic.py`, `.alive`, `hooks`, `fighter.py`, `BeastFeatures`, `storm_herald.py`, `BarbarianFeatures`, `test_condition_immunities.py`, `BerserkerFeatures`, `test_world_tree.py`, `WildHeartFeatures`, `GiantFeatures`, `FighterFeatures`, `rules/classes/__init__.py`, `pick`, `warnings`, `SamuraiFeatures`, `test_sustituir_ataque.py`, `parse_traits`, `pj_con_espada`, `test_zealot.py`, `DamageTransfer`, `apply_eldritch_knight`, `test_traits.py`, `RuneKnightFeatures`, `BattleragerFeatures`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
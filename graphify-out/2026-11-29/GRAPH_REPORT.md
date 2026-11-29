# Graph Report - DnDBalancer  (2026-11-29)

## Corpus Check
- 310 files · ~271,994 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5025 nodes · 18403 edges · 179 communities (135 shown, 44 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2229 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `86c3a7dc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- dnd_sim/__init__.py
- spell_parser.py
- test_berserker.py
- test_storm_herald.py
- test_wild_magic.py
- AttackRange
- test_ancestral_guardian.py
- sample
- rogue.py
- test_spells.py
- BattleMasterFeatures
- test_battlerager.py
- test_utility.py
- test_legendary.py
- preparar_hechizos
- ctx_4
- PJSpellAction
- apply_rune_knight
- test_samurai.py
- test_races.py
- _revienta
- wild_magic.py
- .on_turn_start
- apply_barbarian
- test_conditions.py
- test_magical.py
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- test_lair.py
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- run_combat
- legendary_parser.py
- ctx_turno
- load_monster
- test_mastery.py
- test_enlarge.py
- condition_parser.py
- legendary_phase
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- test_assassin_primera_ronda.py
- _ataque_carga
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- test_cavalier.py
- test_beast.py
- load_class_spell_list
- apply_rogue
- test_champion.py
- pathlib
- Arquitectura de `dnd_sim`
- test_loader_actions.py
- AtaqueSustituido
- _ctx
- Condition
- SaveDamage
- LegendaryState
- ConditionInstance
- pick
- WildHeartFeatures
- _trait
- ctx_runas
- test_extra_damage.py
- warnings
- test_assassin_envenom.py
- apply_class
- test_superior_invisibility.py
- test_pack_tactics.py
- ActionType
- test_psi_warrior.py
- _parchea_ataque
- test_backgrounds.py
- _marcado
- contexto
- random
- loader.py
- test_hechizos_pj.py
- json
- pj
- _guardado
- MultiattackAction
- dorado.py
- inflict_damage
- simulate
- _de
- test_cunning_strike.py
- apply_battle_master
- ARCHITECTURE.md
- multiattack_parser.py
- test_eldritch_knight.py
- GiantsMightAction
- test_cloud_rune_guards_sin_rng
- DamageTransfer
- apply_cavalier
- saving_throw
- Attack
- test_zealot.py
- BattleragerFeatures
- psionic_dice_count
- DnD Sim
- test_traits.py
- combat/attack.py
- ActionSurgeAction
- test_world_tree.py
- Any
- test_battle_master.py
- save_modifiers
- test_multiattack.py
- _con_estilo
- Monster
- ActionUsage
- _tormenta
- attack_modifiers
- test_undead_fortitude.py
- roll_modifiers.py
- apply_fighter
- AttackAction
- test_martial_advantage.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando
- helpers/__init__.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- normalize_ability
- runic_shield_uses
- TurnResources
- ctx_recursos
- _invoke_policy
- NaturalWeapon
- verificar.py
- capas.py
- rules/classes/__init__.py
- SpellFixedDamageAction
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- FormOfTheBeast
- argparse
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- _mods_objetivo
- _escudo_partida
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 265 edges
3. `Attack` - 260 edges
4. `Monster` - 249 edges
5. `apply_condition()` - 216 edges
6. `attack_roll()` - 215 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 154 edges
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
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (179 total, 44 thin omitted)

### Community 0 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (34): Paquetes con fachada, ability_mod(), CombatResult, _resultado(), _run_combat(), _extract(), first_target_policy(), random_policy() (+26 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.05
Nodes (37): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+29 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.05
Nodes (49): RageAction, apply_berserker(), _armas_melee_de(), BerserkerFeatures, _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista() (+41 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (33): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+25 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (31): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+23 more)

### Community 5 - "AttackRange"
Cohesion: 0.10
Nodes (47): AttackRange, test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _mon(), _mods(), _pick_fijo(), espia() (+39 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "sample"
Cohesion: 0.07
Nodes (7): sneak_attack_dice(), sample(), asignar_maestrias(), _es_arma_apta(), maestria_de(), Cómo añadir una subclase, Rogue / Pícaro (PHB 2024)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), test_dano_extra_de_assassinate_es_el_nivel(), test_cunning_strike_maximo_de_efectos_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (52): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), _npc() (+44 more)

### Community 10 - "BattleMasterFeatures"
Cohesion: 0.08
Nodes (7): _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 11 - "test_battlerager.py"
Cohesion: 0.15
Nodes (30): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+22 more)

### Community 12 - "test_utility.py"
Cohesion: 0.16
Nodes (21): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+13 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.12
Nodes (28): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+20 more)

### Community 14 - "preparar_hechizos"
Cohesion: 0.15
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 15 - "ctx_4"
Cohesion: 0.27
Nodes (25): _ek(), _orco(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_el_truco_sustituido_usa_la_cd_y_el_escalado_del_pj(), test_eldritch_strike_en_nivel_9_no_actua(), test_eldritch_strike_marca_al_objetivo_al_impactar_con_arma(), test_eldritch_strike_no_marca_con_ataques_de_hechizo(), test_eldritch_strike_no_marca_si_la_tirada_falla() (+17 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.12
Nodes (12): SubclassDef, PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, Pícaro: pendientes reales (+4 more)

### Community 17 - "apply_rune_knight"
Cohesion: 0.12
Nodes (12): runes_known_count(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+4 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (21): Race, parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "wild_magic.py"
Cohesion: 0.11
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.04
Nodes (64): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, apply_beast(), _habilitar_armas_naturales() (+56 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (36): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+28 more)

### Community 25 - "test_magical.py"
Cohesion: 0.16
Nodes (16): SaveAction, _cache_data(), _spell_data(), _spellcasting(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico() (+8 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (17): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 29 - "CombatContext"
Cohesion: 0.10
Nodes (10): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellStateAction (+2 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (33): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+25 more)

### Community 31 - "test_lair.py"
Cohesion: 0.12
Nodes (18): load_lair(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido() (+10 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 34 - "test_giant.py"
Cohesion: 0.08
Nodes (19): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_giant_stature_amplia_el_limite_de_agarrar() (+11 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.13
Nodes (15): run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+7 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.12
Nodes (10): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+2 more)

### Community 38 - "ctx_turno"
Cohesion: 0.15
Nodes (25): WeaponAttackAction, _espiar_attack_roll(), spy(), _monstruo(), _pj_con_cola(), _pj_con_garras(), _pj_fiereza(), test_cola_no_gasta_si_ni_con_8_compensa() (+17 more)

### Community 39 - "load_monster"
Cohesion: 0.06
Nodes (51): Abilities, _armor_class_value(), load_monster(), PlayerCharacter, _build_pj(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), _ogre_data() (+43 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "test_enlarge.py"
Cohesion: 0.17
Nodes (21): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+13 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+6 more)

### Community 43 - "legendary_phase"
Cohesion: 0.18
Nodes (27): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_funciona_en_todas_las_rutas() (+19 more)

### Community 44 - "test_parry.py"
Cohesion: 0.27
Nodes (20): _espada_fija(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (5): BarbarianFeatures, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.15
Nodes (18): _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1() (+10 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.15
Nodes (19): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+11 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (44): has_escape_text(), parse_escape(), _skills_for(), ability_check(), attempt_escapes(), pj_guerrero500(), _ataque(), _check_fijo() (+36 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.17
Nodes (31): _beast(), _en_furia(), _forma(), test_al_terminar_la_furia_quita_forma_y_arma(), test_antes_del_nivel_3_no_hay_forma(), test_aplica_crea_armas_y_accion_de_atacar(), test_ataque_natural_recibe_brutal_strike_como_cualquier_arma(), test_brutal_strike_da_el_d10_en_arma_natural() (+23 more)

### Community 54 - "load_class_spell_list"
Cohesion: 0.16
Nodes (7): load_class_spell_list(), Hechizos de PJ (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 57 - "apply_rogue"
Cohesion: 0.10
Nodes (45): apply_rogue(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba() (+37 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (39): apply_champion(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+31 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "Arquitectura de `dnd_sim`"
Cohesion: 0.14
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 64 - "_ctx"
Cohesion: 0.08
Nodes (56): apply_condition(), ConditionAction, end_turn(), EscapeCheck, _label(), begin_turn(), test_giant_might_da_ventaja_solo_en_fuerza(), test_un_rasgo_espia_de_prueba_confirma_la_consulta() (+48 more)

### Community 65 - "Condition"
Cohesion: 0.12
Nodes (25): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+17 more)

### Community 66 - "SaveDamage"
Cohesion: 0.19
Nodes (24): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _accion_salvacion(), ctx_combat(), pj_area(), _area_action() (+16 more)

### Community 67 - "LegendaryState"
Cohesion: 0.11
Nodes (18): _contexto_de(), lair_phase(), LairAction, LegendaryState, _presupuesto(), MAPA de dnd_sim, ctx_combat_quieto(), _enemigo() (+10 more)

### Community 68 - "ConditionInstance"
Cohesion: 0.18
Nodes (5): ConditionInstance, ConditionTracker, test_atacante_agarrado_tiene_desventaja_salvo_contra_su_agarrador(), test_quien_ya_agarra_no_agarra_de_nuevo_y_empuja(), test_implicaciones_de_las_condiciones()

### Community 69 - "pick"
Cohesion: 0.03
Nodes (22): pick(), _pasada(), _objetivos_impel(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+14 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara()

### Community 71 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_reenvía_el_estilo_de_combate() (+32 more)

### Community 72 - "ctx_runas"
Cohesion: 0.12
Nodes (15): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+7 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "warnings"
Cohesion: 0.10
Nodes (12): _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _entradas(), _usage(), parse_usage() (+4 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "apply_class"
Cohesion: 0.08
Nodes (35): apply_class(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_giant(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3(), test_registro_de_subclase_requiere_nivel_3() (+27 more)

### Community 77 - "test_superior_invisibility.py"
Cohesion: 0.09
Nodes (22): parse_traits(), _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd() (+14 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (22): __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), _objetivo_enganche() (+14 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (26): bulwark_targets(), apply_psi_warrior(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error() (+18 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (17): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 85 - "random"
Cohesion: 0.05
Nodes (38): ability_check_bonus(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones() (+30 more)

### Community 86 - "loader.py"
Cohesion: 0.08
Nodes (24): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions() (+16 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.07
Nodes (46): spell_slots_for(), SpellcastingDef, SpellSlots, ClassDef, normalize_class_name(), register_class(), aplicar_lanzamiento(), construir_acciones() (+38 more)

### Community 88 - "json"
Cohesion: 0.10
Nodes (13): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+5 more)

### Community 89 - "pj"
Cohesion: 0.17
Nodes (14): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+6 more)

### Community 90 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 91 - "MultiattackAction"
Cohesion: 0.16
Nodes (4): MultiattackAction, _RngEspia, test_improved_war_magic_consume_dos_ataques_y_gasta_un_espacio(), test_war_magic_sustituye_un_ataque_por_un_truco_y_consume_ese_ataque()

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.07
Nodes (18): CombatState, remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down() (+10 more)

### Community 94 - "simulate"
Cohesion: 0.14
Nodes (12): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias() (+4 more)

### Community 95 - "_de"
Cohesion: 0.08
Nodes (6): _en_60_pies(), _es_aliado(), _reserva_dados(), _contexto(), _de(), _rasgo()

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.17
Nodes (15): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+7 more)

### Community 97 - "apply_battle_master"
Cohesion: 0.12
Nodes (14): maneuvers_known_count(), apply_battle_master(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master(), test_kwarg_con_las_maniobras_de_reaccion_de_sesion_2_es_valido(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_maniobras_explicitas_valido() (+6 more)

### Community 98 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (4): _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), _RngQueExplota, test_sin_la_subclase_el_punto_de_consulta_no_consume_rng()

### Community 99 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 100 - "test_eldritch_knight.py"
Cohesion: 0.15
Nodes (16): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+8 more)

### Community 101 - "GiantsMightAction"
Cohesion: 0.17
Nodes (11): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+3 more)

### Community 102 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.18
Nodes (13): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+5 more)

### Community 103 - "DamageTransfer"
Cohesion: 0.17
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 104 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 105 - "saving_throw"
Cohesion: 0.04
Nodes (28): _log_target(), ZealotFeatures, _furia_de(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia() (+20 more)

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (52): D20Result, RollMode, attack_roll(), Attack, test_alma_bestial_flag_magical_existe(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+44 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (63): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), espia(), _fallos(), _forma() (+55 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.19
Nodes (19): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+11 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.03
Nodes (45): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+37 more)

### Community 113 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (26): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+18 more)

### Community 115 - "Any"
Cohesion: 0.10
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (102): roll_initiative(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+94 more)

### Community 117 - "save_modifiers"
Cohesion: 0.26
Nodes (10): save_modifiers(), test_esquivar_da_desventaja_ataques_y_ventaja_en_destreza(), test_sin_efecto_magico_o_sin_rasgo_no_anade_ventaja(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (81): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+73 more)

### Community 121 - "ActionUsage"
Cohesion: 0.16
Nodes (11): ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 122 - "_tormenta"
Cohesion: 0.18
Nodes (10): _accion_storm(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_guards_sin_rng_no_consultan_pick(), test_storm_integra_con_attack_modifiers_del_motor(), test_storm_no_es_elegible_sin_usos_o_sin_runa_conocida() (+2 more)

### Community 123 - "attack_modifiers"
Cohesion: 0.11
Nodes (39): attack_modifiers(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+31 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 125 - "roll_modifiers.py"
Cohesion: 0.04
Nodes (29): d20(), roll_d20(), _clean(), normalize_skill(), skill_ability(), CombatantType, _avisar_fallo_prueba(), CheckResult (+21 more)

### Community 126 - "apply_fighter"
Cohesion: 0.09
Nodes (29): apply_fighter(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+21 more)

### Community 127 - "AttackAction"
Cohesion: 0.14
Nodes (7): _check_fields(), _construir(), _error(), _build_legendary(), AttackAction, AreaSaveAction, test_el_coste_por_defecto_es_uno_y_el_nombre_queda_limpio()

### Community 128 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando"
Cohesion: 0.20
Nodes (6): test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy(), test_eldritch_strike_aparece_en_el_log_del_combate(), test_la_oleada_de_accion_del_ek_no_lanza_hechizos(), test_un_ek_lanza_un_truco_sin_gastar_espacio_en_combate()

### Community 132 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (29): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+21 more)

### Community 137 - "TurnResources"
Cohesion: 0.47
Nodes (3): TurnResources, test_cola_baja_la_tasa_efectiva(), simular()

### Community 138 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 152 - "rules/classes/__init__.py"
Cohesion: 0.09
Nodes (10): CunningHideAction, SteadyAimAction, apply_assassin(), AssassinFeatures, test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _con_assassin() (+2 more)

### Community 170 - "SpellFixedDamageAction"
Cohesion: 0.67
Nodes (3): SpellFixedDamageAction, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 177 - "_escudo_partida"
Cohesion: 0.14
Nodes (16): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+8 more)

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `dnd_sim/__init__.py`, `spell_parser.py`, `test_berserker.py`, `test_storm_herald.py`, `test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando`, `AttackRange`, `helpers/__init__.py`, `test_spells.py`, `BattleMasterFeatures`, `test_utility.py`, `test_legendary.py`, `test_samurai.py`, `rules/classes/__init__.py`, `test_conditions.py`, `test_attach.py`, `CombatContext`, `test_lair.py`, `test_giant.py`, `load_monster`, `test_mastery.py`, `test_enlarge.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_mods_objetivo`, `_ataque_carga`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_ctx`, `LegendaryState`, `ConditionInstance`, `pick`, `WildHeartFeatures`, `ctx_runas`, `warnings`, `test_assassin_envenom.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `ActionType`, `test_psi_warrior.py`, `_marcado`, `contexto`, `random`, `loader.py`, `test_hechizos_pj.py`, `_guardado`, `inflict_damage`, `test_cunning_strike.py`, `test_eldritch_knight.py`, `test_cloud_rune_guards_sin_rng`, `DamageTransfer`, `saving_throw`, `Attack`, `psionic_dice_count`, `test_traits.py`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `save_modifiers`, `Monster`, `_tormenta`, `attack_modifiers`, `roll_modifiers.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `dnd_sim/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02249793217535153 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `dnd_sim/__init__.py`, `spell_parser.py`, `test_berserker.py`, `test_storm_herald.py`, `helpers/__init__.py`, `AttackRange`, `test_ancestral_guardian.py`, `TurnResources`, `test_spells.py`, `test_battlerager.py`, `test_utility.py`, `NaturalWeapon`, `test_legendary.py`, `ctx_4`, `test_samurai.py`, `_revienta`, `apply_barbarian`, `test_conditions.py`, `test_magical.py`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `ctx_turno`, `load_monster`, `test_mastery.py`, `test_enlarge.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_parry.py`, `legendary_phase`, `_ataque_carga`, `_escudo_partida`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `AtaqueSustituido`, `Condition`, `ConditionInstance`, `_trait`, `test_extra_damage.py`, `warnings`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `ActionType`, `test_psi_warrior.py`, `_parchea_ataque`, `_marcado`, `random`, `loader.py`, `test_hechizos_pj.py`, `simulate`, `multiattack_parser.py`, `test_eldritch_knight.py`, `test_cloud_rune_guards_sin_rng`, `psionic_dice_count`, `test_traits.py`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `save_modifiers`, `Monster`, `attack_modifiers`, `apply_fighter`, `AttackAction`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04841772151898734 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `test_berserker.py`, `test_ancestral_guardian.py`, `Any`, `BattleMasterFeatures`, `.on_rage_start`, `.on_rage_end`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `wild_magic.py`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `rules/classes/__init__.py`, `.after_failed_save`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.modify_save_modifiers`, `.on_turn_end`, `.on_any_turn_start`, `BeastFeatures`, `.on_reduced_to_zero_hp`, `test_giant.py`, `.defensive_ac_bonus`, `.extra_actions`, `.defensa_ante_ataque`, `.grant_attack_modifiers`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.modify_incoming_damage`, `.survives_at_zero_hp`, `BarbarianFeatures`, `AtaqueSustituido`, `_ctx`, `pick`, `WildHeartFeatures`, `warnings`, `test_superior_invisibility.py`, `ActionType`, `DamageTransfer`, `saving_throw`, `BattleragerFeatures`, `.on_turn_start`, `combat/attack.py`, `test_traits.py`, `roll_modifiers.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
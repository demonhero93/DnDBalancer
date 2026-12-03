# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 338 files · ~297,003 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5558 nodes · 20979 edges · 175 communities (131 shown, 44 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3190 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fc0484c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- test_condition_immunities.py
- test_berserker.py
- condition_parser.py
- .alive
- pick
- test_ancestral_guardian.py
- RogueFeatures
- test_soulknife_blades.py
- test_spells.py
- test_lair.py
- RuneKnightFeatures
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- _escudo_partida
- test_zealot.py
- RngMax
- Combatant
- apply_barbarian
- ctx_runas
- MultiattackAction
- test_attach.py
- test_cavalier.py
- PhantomFeatures
- spell_parser.py
- fighter.py
- pj_picaro
- test_area.py
- DamageType
- apply_condition
- puntos.py
- _mon
- PLAN OPTIMIZACIÓN
- roll_modifiers.py
- test_scout_sudden_strike.py
- test_mastery.py
- _revienta
- parse_usage
- encounter.py
- attack_roll
- TelekineticMasterAction
- traits/__init__.py
- apply_phantom
- test_sustituir_ataque.py
- load_monster
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- Condition
- preparar_hechizos
- _mode_tag
- run_combat
- test_death.py
- WorldTreeFeatures
- attack_modifiers
- test_fighter.py
- contexto
- test_battle_master.py
- argparse
- dnd_sim/__init__.py
- apply_inquisitive
- combat/attack.py
- _revienta
- PsiBulwarkAction
- loader.py
- test_backgrounds.py
- apply_assassin
- test_checks_escapes.py
- test_pack_tactics.py
- lair_loader.py
- GiantFeatures
- json
- Attack
- test_phantom_ghost_walk.py
- test_cloud_rune_guards_sin_rng
- CombatState
- test_scout_ambush_master.py
- PlayerCharacter
- test_wild_magic.py
- test_devious_strikes.py
- test_assassin_death_strike.py
- apply_class
- legendary_parser.py
- _guardado
- test_undead_fortitude.py
- inflict_damage
- _con_estilo
- helpers/__init__.py
- SoulknifeFeatures
- test_magical.py
- _resolver_dano_y_efectos
- test_psi_warrior.py
- attack_effects.py
- DnD Sim
- Any
- random
- _bando_del
- Any
- test_martial_advantage.py
- hooks
- _ctx
- test_assassin_primera_ronda.py
- Monster
- ActionUsage
- warnings
- test_enlarge.py
- PJSpellAction
- verificar.py
- .on_turn_start
- .__post_init__
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- TurnResources
- _parse_monster_attacks
- psionic_dice_count
- DamageRecorder
- SpellFixedDamageAction
- apply_fighter
- test_arquitectura.py
- _pj
- ARCHITECTURE.md
- test_traits.py
- _RngBajo
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dorado.py
- _de
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 276 edges
4. `Condition` - 273 edges
5. `Attack` - 264 edges
6. `attack_roll()` - 226 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 208 edges
9. `pick()` - 180 edges
10. `pj_picaro()` - 172 edges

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

## Communities (175 total, 44 thin omitted)

### Community 0 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 1 - "test_condition_immunities.py"
Cohesion: 0.16
Nodes (14): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.11
Nodes (33): _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+25 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 4 - ".alive"
Cohesion: 0.03
Nodes (27): _objetivo_enganche(), valid_targets(), actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), AreaSaveAction, _aliados_en_aura(), _cd() (+19 more)

### Community 5 - "pick"
Cohesion: 0.04
Nodes (17): pick(), Attach, CallTheHuntBonus, _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+9 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.09
Nodes (29): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+21 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.03
Nodes (9): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, InquisitiveFeatures, SuddenStrikeAction, _evasion_de(), Eye for Weakness (17) (+1 more)

### Community 8 - "test_soulknife_blades.py"
Cohesion: 0.10
Nodes (26): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+18 more)

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (55): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+47 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (31): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+23 more)

### Community 12 - "test_utility.py"
Cohesion: 0.07
Nodes (30): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), DodgeAction, hay_utilitaria_accion() (+22 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.06
Nodes (51): spell_slots_for(), SpellcastingDef, SpellSlots, ClassDef, normalize_class_name(), register_class(), aplicar_lanzamiento(), construir_acciones() (+43 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (51): eldritch_knight_prepared(), _sustituir_ataque_por_hechizo(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+43 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "_escudo_partida"
Cohesion: 0.15
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.06
Nodes (71): SaveResult, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma(), _guarda_con() (+63 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "Combatant"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (59): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+51 more)

### Community 24 - "ctx_runas"
Cohesion: 0.09
Nodes (27): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 25 - "MultiattackAction"
Cohesion: 0.10
Nodes (14): _armor_class_value(), MultiattackAction, Eldritch Knight (PHB 2024), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+6 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (87): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+79 more)

### Community 28 - "PhantomFeatures"
Cohesion: 0.08
Nodes (3): GhostWalkAction, PhantomFeatures, Ghost Walk (13)

### Community 29 - "spell_parser.py"
Cohesion: 0.05
Nodes (37): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+29 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+23 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (54): apply_rogue(), apply_scout(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+46 more)

### Community 32 - "test_area.py"
Cohesion: 0.08
Nodes (24): sample(), AreaTargeting, select_area_targets(), BeastFeatures, _default_targeting(), _muestrear(), ctx_combat(), pj_area() (+16 more)

### Community 33 - "DamageType"
Cohesion: 0.09
Nodes (22): DamageType, RuneInvokeAction, apply_rune_knight(), _invocada(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+14 more)

### Community 34 - "apply_condition"
Cohesion: 0.08
Nodes (60): Abilities, apply_condition(), end_turn(), resolve_attack_range(), test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _ataque(), _data() (+52 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.06
Nodes (66): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido() (+58 more)

### Community 37 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.09
Nodes (13): _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero() (+5 more)

### Community 38 - "roll_modifiers.py"
Cohesion: 0.11
Nodes (11): _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada(), _mods_atacante() (+3 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "parse_usage"
Cohesion: 0.11
Nodes (14): _resistencia_legendaria(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_save_action(), _parse_state_action(), build_condition_action(), _declara_uso() (+6 more)

### Community 43 - "encounter.py"
Cohesion: 0.06
Nodes (25): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+17 more)

### Community 44 - "attack_roll"
Cohesion: 0.24
Nodes (22): attack_roll(), test_cola_baja_la_tasa_efectiva(), simular(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20() (+14 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.16
Nodes (14): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+6 more)

### Community 46 - "traits/__init__.py"
Cohesion: 0.04
Nodes (17): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), _condicion_posicional() (+9 more)

### Community 47 - "apply_phantom"
Cohesion: 0.04
Nodes (48): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+40 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "load_monster"
Cohesion: 0.08
Nodes (39): load_monster(), save_modifiers(), ctx_quieto(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa(), test_una_condicion_desconocida_de_la_api_avisa(), test_un_monstruo_con_hechizos_conserva_sus_resultados_con_semilla_fija() (+31 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.05
Nodes (20): BarbarianFeatures, ExtendRageAction, RageAction, _rasgo(), apply_berserker(), _armas_melee_de(), BerserkerFeatures, IntimidatingPresenceAction (+12 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (13): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.11
Nodes (59): WeaponAttackAction, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "test_skills.py"
Cohesion: 0.04
Nodes (39): _clean(), normalize_skill(), skill_ability(), has_escape_text(), parse_escape(), _skills_for(), ability_check_bonus(), _avisar_fallo_prueba() (+31 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (48): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+40 more)

### Community 60 - "pathlib"
Cohesion: 0.11
Nodes (16): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+8 more)

### Community 61 - "test_races.py"
Cohesion: 0.10
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "Condition"
Cohesion: 0.10
Nodes (34): Condition, _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+26 more)

### Community 66 - "preparar_hechizos"
Cohesion: 0.14
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto() (+9 more)

### Community 67 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 68 - "run_combat"
Cohesion: 0.13
Nodes (24): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+16 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "WorldTreeFeatures"
Cohesion: 0.15
Nodes (6): _aliados_heridos(), apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, test_apply_anade_trait_sin_accion_propia()

### Community 71 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 72 - "test_fighter.py"
Cohesion: 0.09
Nodes (59): ability_mod(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+51 more)

### Community 73 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (115): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+107 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (37): AncestralGuardianFeatures, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, apply_beast(), FormOfTheBeast, _habilitar_armas_naturales() (+29 more)

### Community 77 - "apply_inquisitive"
Cohesion: 0.14
Nodes (20): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+12 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.12
Nodes (13): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte(), _oportunidad_contra_bando(), _preparar_tirada() (+5 more)

### Community 79 - "_revienta"
Cohesion: 0.11
Nodes (10): test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_cero_rng_en_invocacion_y_consultas(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_cloud_rune_no_consulta_rng(), test_sin_subclase_la_fire_rune_no_consulta_rng(), test_sin_subclase_la_stone_rune_no_consulta_rng(), test_sin_subclase_la_storm_rune_no_consulta_pick() (+2 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.19
Nodes (13): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+5 more)

### Community 81 - "loader.py"
Cohesion: 0.09
Nodes (16): normalize_ability(), parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _parse_condition_attack(), _parse_proficiencies(), _parse_regular_attack() (+8 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "apply_assassin"
Cohesion: 0.07
Nodes (37): normalize_tool(), apply_assassin(), apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3) (+29 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (62): ability_check(), attempt_escapes(), EscapeCheck, begin_turn(), ctx_5(), _espada_fija(), pj_guerrero500(), pj_regeneracion() (+54 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "lair_loader.py"
Cohesion: 0.17
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), SaveAction, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "Attack"
Cohesion: 0.05
Nodes (72): D20Result, RollMode, AttackRange, Attack, test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+64 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.15
Nodes (15): rune_uses(), runes_known_count(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+7 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (27): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+19 more)

### Community 95 - "test_wild_magic.py"
Cohesion: 0.06
Nodes (16): apply_wild_magic(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _pendiente(), _retribucion(), _teletransporte() (+8 more)

### Community 96 - "test_devious_strikes.py"
Cohesion: 0.09
Nodes (38): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+30 more)

### Community 97 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 98 - "apply_class"
Cohesion: 0.09
Nodes (29): apply_class(), _params_de(), test_apply_exige_clase_barbaro(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3(), test_registro_de_subclase_requiere_nivel_3() (+21 more)

### Community 99 - "legendary_parser.py"
Cohesion: 0.11
Nodes (12): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+4 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "inflict_damage"
Cohesion: 0.04
Nodes (38): roll_dice(), parse_damage_type(), log_line(), proficiency_bonus(), _dano_extra_de_arma(), _apply_condition_riders(), ActionType, AttackAction (+30 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "helpers/__init__.py"
Cohesion: 0.17
Nodes (12): _prueba(), _sal(), barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar() (+4 more)

### Community 106 - "test_magical.py"
Cohesion: 0.11
Nodes (22): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost() (+14 more)

### Community 107 - "_resolver_dano_y_efectos"
Cohesion: 0.21
Nodes (6): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _mode_tag()

### Community 108 - "test_psi_warrior.py"
Cohesion: 0.21
Nodes (20): _ataca(), _bajo_golpe(), _parchea_golpe(), test_apply_class_equivalente_a_apply_psi_warrior(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+12 more)

### Community 109 - "attack_effects.py"
Cohesion: 0.27
Nodes (4): _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Any"
Cohesion: 0.18
Nodes (5): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action()

### Community 112 - "random"
Cohesion: 0.17
Nodes (24): d20(), roll_d20(), roll_initiative(), Champion (PHB 2024), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos() (+16 more)

### Community 113 - "_bando_del"
Cohesion: 0.33
Nodes (3): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando()

### Community 114 - "Any"
Cohesion: 0.06
Nodes (5): _con_beneficio(), _en_5_pies(), _hostil(), _cobertura(), _en_5_pies()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "hooks"
Cohesion: 0.14
Nodes (11): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+3 more)

### Community 117 - "_ctx"
Cohesion: 0.12
Nodes (40): _ctx(), pj_con_espada(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+32 more)

### Community 119 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (79): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+71 more)

### Community 121 - "ActionUsage"
Cohesion: 0.15
Nodes (10): ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito(), test_recharge_mientras_esta_cargada_no_consume_rng() (+2 more)

### Community 122 - "warnings"
Cohesion: 0.10
Nodes (10): _build_traits(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 123 - "test_enlarge.py"
Cohesion: 0.09
Nodes (29): check_modifiers(), Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13) (+21 more)

### Community 124 - "PJSpellAction"
Cohesion: 0.14
Nodes (10): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 125 - "verificar.py"
Cohesion: 0.40
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (27): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+19 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "TurnResources"
Cohesion: 0.08
Nodes (13): CombatContext, _log(), TurnResources, HealAction, SpellAction, apply_concentration(), _tiene_estado(), _contexto_de_reaccion() (+5 more)

### Community 132 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 133 - "psionic_dice_count"
Cohesion: 0.12
Nodes (12): psionic_dice_count(), psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia() (+4 more)

### Community 135 - "SpellFixedDamageAction"
Cohesion: 0.67
Nodes (3): SpellFixedDamageAction, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar()

### Community 136 - "apply_fighter"
Cohesion: 0.08
Nodes (23): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas() (+15 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_pj"
Cohesion: 0.05
Nodes (51): test_apply_beast_sin_clase_da_value_error(), test_apply_class_nivel_2_da_value_error(), _giant(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+43 more)

### Community 141 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (12): Cavalier (XGE), Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3) (+4 more)

### Community 143 - "test_traits.py"
Cohesion: 0.08
Nodes (32): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+24 more)

### Community 147 - "dorado.py"
Cohesion: 0.09
Nodes (19): load_class_spell_list(), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests (+11 more)

### Community 148 - "_de"
Cohesion: 0.04
Nodes (14): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), _contexto(), _de(), ActionSurgeAction (+6 more)

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_condition_immunities.py`, `test_berserker.py`, `test_superior_invisibility.py`, `.alive`, `psionic_dice_count`, `test_ancestral_guardian.py`, `SpellFixedDamageAction`, `apply_fighter`, `test_spells.py`, `test_lair.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `_escudo_partida`, `test_zealot.py`, `apply_barbarian`, `ctx_runas`, `test_attach.py`, `test_cavalier.py`, `pj_picaro`, `test_area.py`, `DamageType`, `apply_condition`, `_mon`, `_revienta`, `attack_roll`, `test_sustituir_ataque.py`, `load_monster`, `BarbarianFeatures`, `test_beast.py`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `Condition`, `run_combat`, `test_death.py`, `WorldTreeFeatures`, `test_fighter.py`, `test_battle_master.py`, `dnd_sim/__init__.py`, `apply_inquisitive`, `_revienta`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `Attack`, `test_cloud_rune_guards_sin_rng`, `test_wild_magic.py`, `apply_class`, `test_undead_fortitude.py`, `_con_estilo`, `test_magical.py`, `test_psi_warrior.py`, `random`, `test_martial_advantage.py`, `_ctx`, `Monster`, `test_enlarge.py`?**
  _High betweenness centrality (0.093) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10661268556005399 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_condition_immunities.py`, `test_berserker.py`, `condition_parser.py`, `.alive`, `pick`, `TurnResources`, `RogueFeatures`, `test_superior_invisibility.py`, `test_spells.py`, `test_lair.py`, `RuneKnightFeatures`, `test_utility.py`, `_pj`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `test_traits.py`, `test_samurai.py`, `RngMax`, `Combatant`, `ctx_runas`, `test_attach.py`, `test_cavalier.py`, `PhantomFeatures`, `spell_parser.py`, `pj_picaro`, `apply_condition`, `_mon`, `PLAN OPTIMIZACIÓN`, `roll_modifiers.py`, `test_mastery.py`, `attack_roll`, `TelekineticMasterAction`, `traits/__init__.py`, `load_monster`, `BarbarianFeatures`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `WorldTreeFeatures`, `attack_modifiers`, `contexto`, `test_battle_master.py`, `dnd_sim/__init__.py`, `loader.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `GiantFeatures`, `Attack`, `test_phantom_ghost_walk.py`, `test_cloud_rune_guards_sin_rng`, `PlayerCharacter`, `test_devious_strikes.py`, `test_assassin_death_strike.py`, `_guardado`, `inflict_damage`, `test_psi_warrior.py`, `Any`, `hooks`, `_ctx`, `test_assassin_primera_ronda.py`, `Monster`, `warnings`, `test_enlarge.py`, `.__post_init__`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `condition_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10606060606060606 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `inflict_damage` to `test_superior_invisibility.py`, `test_condition_immunities.py`, `.alive`, `pick`, `RogueFeatures`, `.on_rage_start`, `RuneKnightFeatures`, `.on_rage_end`, `.reduce_damage_to_allies`, `test_traits.py`, `_de`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `.after_failed_save`, `PhantomFeatures`, `.modify_check_modifiers`, `.after_failed_check`, `test_area.py`, `.blocks_condition`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.on_turn_start`, `.on_reduced_to_zero_hp`, `.on_creature_death`, `.extra_actions`, `.defensive_ac_bonus`, `parse_usage`, `.defensa_ante_ataque`, `.grant_attack_modifiers`, `.modify_incoming_damage`, `.reset`, `traits/__init__.py`, `test_sustituir_ataque.py`, `BarbarianFeatures`, `.survives_at_zero_hp`, `MastermindFeatures`, `WorldTreeFeatures`, `dnd_sim/__init__.py`, `GiantFeatures`, `test_wild_magic.py`, `SoulknifeFeatures`, `hooks`, `Any`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
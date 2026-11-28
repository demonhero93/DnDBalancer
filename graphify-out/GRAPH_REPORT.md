# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 303 files · ~267,554 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4933 nodes · 18002 edges · 164 communities (145 shown, 19 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2219 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `148ba862`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Trait
- spell_parser.py
- test_berserker.py
- test_proficiency.py
- AttackRange
- test_wild_heart.py
- test_ancestral_guardian.py
- ActionType
- rogue.py
- test_spells.py
- pick
- test_skills.py
- test_utility.py
- test_legendary.py
- _commanda
- test_eldritch_knight.py
- _de
- ctx_5
- test_samurai.py
- test_races.py
- _revienta
- attack_roll
- combat/attack.py
- apply_barbarian
- apply_condition
- RuneInvokeAction
- test_attach.py
- RngExplota
- test_death.py
- helpers/__init__.py
- fighter.py
- _hechizo
- BeastFeatures
- Detalle por flag
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- aplicar_lanzamiento
- load_monster
- test_mastery.py
- Abilities
- condition_parser.py
- RuneKnightFeatures
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- test_devious_strikes.py
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- _ctx
- BerserkerFeatures
- apply_rogue
- test_champion.py
- pathlib
- test_arquitectura.py
- test_loader_actions.py
- _marcado
- WorldTreeFeatures
- test_rune_knight.py
- test_area.py
- test_lair.py
- _contexto
- _pasada
- WildHeartFeatures
- apply_fighter
- Spellcasting
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_class
- test_sneak_attack.py
- attack_modifiers
- conditions.py
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_martial_advantage.py
- dnd_sim/__init__.py
- loader.py
- test_hechizos_pj.py
- json
- multiattack_parser.py
- test_psi_warrior.py
- test_battlerager.py
- dorado.py
- inflict_damage
- run_combat
- test_storm_herald.py
- test_cunning_strike.py
- barbarian/__init__.py
- wild_magic.py
- TODO — DnDBalancer / dnd_sim
- build_spell_actions
- test_sustituir_ataque.py
- roll_modifiers.py
- StormHeraldFeatures
- Combatant
- load_class_spell_list
- Attack
- test_zealot.py
- ArcaneArcherFeatures
- psionic_dice_count
- DnD Sim
- test_traits.py
- _preparar_tirada
- Condition
- test_world_tree.py
- saving_throw
- test_battle_master.py
- Regeneration
- test_multiattack.py
- _con_estilo
- Monster
- RogueFeatures
- test_loader.py
- test_enlarge.py
- test_undead_fortitude.py
- SpellSlots
- test_cavalier.py
- contexto
- warnings
- _cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- BattleragerFeatures
- GiantFeatures
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- CombatState
- pj_con_espada
- ConditionInstance
- apply_rune_knight
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- debe_usar_utilitaria
- Any
- verificar.py
- capas.py
- check_modifiers
- estado.py
- eldritch_knight_prepared
- _parse_monster_attacks
- ctx_recursos
- _save_fallada
- _atacante
- normalize_ability
- _eludir_ventaja
- test_elemental_cleaver_sube_a_2d6_en_el_nivel_14
- FormOfTheBeast
- .alive
- argparse
- _RngFalla
- test_cloud_rune_guards_sin_rng
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- AttackAction
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 262 edges
3. `Attack` - 260 edges
4. `Monster` - 243 edges
5. `attack_roll()` - 211 edges
6. `apply_condition()` - 206 edges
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
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (164 total, 19 thin omitted)

### Community 0 - "Trait"
Cohesion: 0.03
Nodes (15): Trait, DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+7 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "test_proficiency.py"
Cohesion: 0.06
Nodes (4): proficiency_bonus(), _en_5_pies(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles()

### Community 4 - "AttackRange"
Cohesion: 0.06
Nodes (58): AttackRange, apply_wild_magic(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), _mon(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_raging_storm_del_desierto_usa_la_reaccion_y_mata_con_mitad() (+50 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (35): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+27 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "ActionType"
Cohesion: 0.05
Nodes (25): ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), MultiattackAction (+17 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "pick"
Cohesion: 0.06
Nodes (10): pick(), sample(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+2 more)

### Community 11 - "test_skills.py"
Cohesion: 0.05
Nodes (29): parse_escape(), _skills_for(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+21 more)

### Community 12 - "test_utility.py"
Cohesion: 0.23
Nodes (18): ataque_utilitario(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores(), test_atacante_agarrado_tiene_desventaja_salvo_contra_su_agarrador() (+10 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), _spy(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+12 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.10
Nodes (47): _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+39 more)

### Community 16 - "_de"
Cohesion: 0.09
Nodes (28): giants_might_uses(), _de(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+20 more)

### Community 17 - "ctx_5"
Cohesion: 0.10
Nodes (32): ConditionAction, begin_turn(), ctx_5(), _espada_fija(), pj_regeneracion(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+24 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "attack_roll"
Cohesion: 0.17
Nodes (12): attack_roll(), _fuego(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca(), test_fire_rune_el_objetivo_muerto_limpia_la_marca(), test_fire_rune_guards_sin_rng_y_pick_no(), test_fire_rune_las_salvaciones_de_fin_de_turno() (+4 more)

### Community 22 - "combat/attack.py"
Cohesion: 0.07
Nodes (23): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+15 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (52): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), ExtendRageAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+44 more)

### Community 24 - "apply_condition"
Cohesion: 0.06
Nodes (60): _apply_condition_riders(), AreaSaveAction, apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), test_la_fase_ocurre_despues_del_end_turn() (+52 more)

### Community 25 - "RuneInvokeAction"
Cohesion: 0.16
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+7 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.18
Nodes (15): living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+7 more)

### Community 29 - "helpers/__init__.py"
Cohesion: 0.23
Nodes (9): barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+1 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "_hechizo"
Cohesion: 0.34
Nodes (16): construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 33 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "test_giant.py"
Cohesion: 0.11
Nodes (13): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_giant_stature_amplia_el_limite_de_agarrar() (+5 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.09
Nodes (25): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+17 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.09
Nodes (13): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+5 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.21
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 39 - "load_monster"
Cohesion: 0.10
Nodes (30): load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+22 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "Abilities"
Cohesion: 0.13
Nodes (27): Abilities, PlayerCharacter, apply_damage_modifiers(), _build_pj(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), test_owlbear_multiattack_exact_counts(), test_sin_condiciones_el_dano_no_cambia() (+19 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (6): BarbarianFeatures, RageAction, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (30): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+22 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): has_escape_text(), ability_check(), attempt_escapes(), EscapeCheck, Cavalier (XGE), pj_guerrero500(), _ataque(), _check_fijo() (+39 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.31
Nodes (17): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+9 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (64): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+56 more)

### Community 57 - "apply_rogue"
Cohesion: 0.13
Nodes (30): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (50): champion_crit_threshold(), heroic_rally_amount(), apply_champion(), ChampionFeatures, Champion (PHB 2024), _champion(), _fighter(), _parchea_d20() (+42 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 64 - "WorldTreeFeatures"
Cohesion: 0.20
Nodes (3): _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): _escudo_partida(), _parchea_escudo(), _pick(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+35 more)

### Community 66 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (36): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+28 more)

### Community 68 - "_contexto"
Cohesion: 0.07
Nodes (13): StormAuraAction, asignar_maestrias(), _contexto(), _orden_tamano(), ActionSurgeAction, SecondWindAction, _rasgo(), CunningHideAction (+5 more)

### Community 69 - "_pasada"
Cohesion: 0.11
Nodes (11): combat_finished(), _objetivo_enganche(), _avisar_ganchos_de_turno(), _EstadoCombate, _luchar(), _pasada(), _procesar_turnos_extra(), _turno() (+3 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (31): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+23 more)

### Community 72 - "Spellcasting"
Cohesion: 0.10
Nodes (15): Paquetes con fachada, parse_spellcasting(), _accion_ataque(), _accion_condicion(), _accion_salvacion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self() (+7 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.16
Nodes (17): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), _accion(), _pixie() (+9 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "apply_class"
Cohesion: 0.08
Nodes (30): apply_battlerager(), _nuevo_ataque(), apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic() (+22 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.26
Nodes (13): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+5 more)

### Community 78 - "attack_modifiers"
Cohesion: 0.24
Nodes (13): resolve_roll_mode(), attack_modifiers(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 79 - "conditions.py"
Cohesion: 0.05
Nodes (13): __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), log_line(), _invoke_policy(), _en_5_pies() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.12
Nodes (19): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+11 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.07
Nodes (9): DamageType, CavalierFeatures, EldritchKnightFeatures, apply_psi_warrior(), PsiWarriorFeatures, SamuraiFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia() (+1 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (10): _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy() (+2 more)

### Community 84 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 85 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (19): ability_mod(), normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), _skill_name(), _trait_skills() (+11 more)

### Community 86 - "loader.py"
Cohesion: 0.10
Nodes (19): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+11 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+16 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 90 - "test_psi_warrior.py"
Cohesion: 0.13
Nodes (16): _guardado(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado() (+8 more)

### Community 91 - "test_battlerager.py"
Cohesion: 0.16
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.08
Nodes (22): remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down(), _liberar_turno_extra() (+14 more)

### Community 94 - "run_combat"
Cohesion: 0.08
Nodes (19): CombatResult, _resultado(), run_combat(), _run_combat(), _summarize_damage(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones() (+11 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (35): apply_storm_herald(), SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+27 more)

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.22
Nodes (15): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+7 more)

### Community 97 - "barbarian/__init__.py"
Cohesion: 0.11
Nodes (10): SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente() (+2 more)

### Community 98 - "wild_magic.py"
Cohesion: 0.11
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.21
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (14): cobertura_bulwark_activa(), evaluar_d20(), fusionar_modo(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada() (+6 more)

### Community 103 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (6): _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 104 - "Combatant"
Cohesion: 0.06
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (35): D20Result, RollMode, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+27 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.04
Nodes (63): rage_damage(), apply_zealot(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _furia_de() (+55 more)

### Community 108 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 109 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.15
Nodes (21): pj_guerrero_sin_arma(), _ataque_melee(), _datos(), _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo(), test_blood_frenzy_aparece_en_el_log_del_ataque() (+13 more)

### Community 112 - "_preparar_tirada"
Cohesion: 0.12
Nodes (10): _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte(), _oportunidad_contra_bando() (+2 more)

### Community 113 - "Condition"
Cohesion: 0.16
Nodes (22): Condition, _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+14 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.09
Nodes (16): apply_world_tree(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_cura_al_propio_barbaro() (+8 more)

### Community 115 - "saving_throw"
Cohesion: 0.04
Nodes (30): parse_damage_type(), valid_targets(), _log_target(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia() (+22 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (81): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+73 more)

### Community 117 - "Regeneration"
Cohesion: 0.11
Nodes (5): _es_radiante(), _guardar_salvacion(), Regeneration, Relentless, UndeadFortitude

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (83): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+75 more)

### Community 122 - "test_loader.py"
Cohesion: 0.16
Nodes (11): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+3 more)

### Community 123 - "test_enlarge.py"
Cohesion: 0.22
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+9 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 125 - "SpellSlots"
Cohesion: 0.17
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 126 - "test_cavalier.py"
Cohesion: 0.11
Nodes (20): apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+12 more)

### Community 127 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 128 - "warnings"
Cohesion: 0.10
Nodes (12): _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _entradas(), _usage(), parse_usage() (+4 more)

### Community 129 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 135 - "pj_con_espada"
Cohesion: 0.21
Nodes (18): HeatedBody, pj_con_espada(), test_sin_invisible_no_hay_desventaja(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo() (+10 more)

### Community 136 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 137 - "apply_rune_knight"
Cohesion: 0.18
Nodes (7): apply_rune_knight(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion(), test_pasivos_y_bonus_proficiencies_congelados_sin_efecto(), test_rune_invoke_registrada_solo_para_runas_frost_y_hill()

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (38): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2(), test_apply_class_reenvía_el_estilo_de_combate() (+30 more)

### Community 140 - "debe_usar_utilitaria"
Cohesion: 0.20
Nodes (6): _agarrando(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), test_p_medio_usa_utilitaria_a_la_frecuencia_configurada(), test_p_uno_siempre_decide_sin_consumir_rng()

### Community 141 - "Any"
Cohesion: 0.22
Nodes (4): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 144 - "check_modifiers"
Cohesion: 0.22
Nodes (5): check_modifiers(), _condiciones(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), _RasgoDePrueba, test_el_hook_de_pruebas_alimenta_check_modifiers()

### Community 145 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 146 - "eldritch_knight_prepared"
Cohesion: 0.25
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 147 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 148 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 149 - "_save_fallada"
Cohesion: 0.40
Nodes (5): _save_fallada(), _saving_nueva(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar()

### Community 150 - "_atacante"
Cohesion: 0.33
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

### Community 154 - "test_elemental_cleaver_sube_a_2d6_en_el_nivel_14"
Cohesion: 0.50
Nodes (3): test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo()

### Community 172 - ".alive"
Cohesion: 0.07
Nodes (4): _aliados_en_aura(), WildMagicFeatures, _aliados_heridos(), _armas_melee_de()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 174 - "_RngFalla"
Cohesion: 0.14
Nodes (20): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+12 more)

### Community 177 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.12
Nodes (14): rune_uses(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+6 more)

### Community 190 - "AttackAction"
Cohesion: 0.22
Nodes (6): _check_fields(), _construir(), _error(), AttackAction, SaveAction, SpikedArmorAction

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `Trait`, `spell_parser.py`, `test_berserker.py`, `AttackRange`, `test_wild_heart.py`, `ActionType`, `test_spells.py`, `pick`, `test_skills.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `_de`, `ctx_5`, `test_samurai.py`, `attack_roll`, `combat/attack.py`, `apply_condition`, `test_attach.py`, `_hechizo`, `test_giant.py`, `test_mastery.py`, `Abilities`, `condition_parser.py`, `RuneKnightFeatures`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_ataque_carga`, `test_devious_strikes.py`, `test_magic_resistance.py`, `test_checks_escapes.py`, `_ctx`, `BerserkerFeatures`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `WorldTreeFeatures`, `test_rune_knight.py`, `test_lair.py`, `_contexto`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `attack_modifiers`, `conditions.py`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `dnd_sim/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `inflict_damage`, `test_storm_herald.py`, `test_cunning_strike.py`, `roll_modifiers.py`, `StormHeraldFeatures`, `Combatant`, `Attack`, `ArcaneArcherFeatures`, `psionic_dice_count`, `test_traits.py`, `test_world_tree.py`, `saving_throw`, `test_battle_master.py`, `Monster`, `RogueFeatures`, `test_enlarge.py`, `test_cavalier.py`, `contexto`, `warnings`, `GiantFeatures`, `ConditionInstance`, `debe_usar_utilitaria`, `Any`, `check_modifiers`, `_RngFalla`, `test_cloud_rune_guards_sin_rng`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `Trait` be split into smaller, more focused modules?**
  _Cohesion score 0.027522935779816515 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `warnings`, `test_berserker.py`, `test_proficiency.py`, `AttackRange`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `ActionType`, `pj_con_espada`, `test_spells.py`, `_trait`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_utility.py`, `test_legendary.py`, `_commanda`, `test_eldritch_knight.py`, `ctx_5`, `test_samurai.py`, `_parse_monster_attacks`, `_revienta`, `attack_roll`, `combat/attack.py`, `apply_barbarian`, `apply_condition`, `_atacante`, `test_elemental_cleaver_sube_a_2d6_en_el_nivel_14`, `test_attach.py`, `test_death.py`, `helpers/__init__.py`, `test_giant.py`, `legendary_parser.py`, `load_monster`, `test_mastery.py`, `Abilities`, `test_parry.py`, `_RngFalla`, `_ataque_carga`, `test_cloud_rune_guards_sin_rng`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `_ctx`, `apply_rogue`, `test_champion.py`, `AttackAction`, `_marcado`, `test_rune_knight.py`, `apply_fighter`, `Spellcasting`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `apply_class`, `attack_modifiers`, `conditions.py`, `rules/classes/__init__.py`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `dnd_sim/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `multiattack_parser.py`, `test_psi_warrior.py`, `test_battlerager.py`, `run_combat`, `test_storm_herald.py`, `roll_modifiers.py`, `Combatant`, `psionic_dice_count`, `test_traits.py`, `_preparar_tirada`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `test_enlarge.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_proficiency.py`, `AttackRange`, `pj_con_espada`, `test_spells.py`, `_trait`, `test_utility.py`, `test_legendary.py`, `_commanda`, `test_eldritch_knight.py`, `_de`, `ctx_5`, `test_samurai.py`, `_revienta`, `attack_roll`, `combat/attack.py`, `_atacante`, `apply_condition`, `RuneInvokeAction`, `test_attach.py`, `RngExplota`, `test_death.py`, `helpers/__init__.py`, `_hechizo`, `load_monster`, `test_mastery.py`, `Abilities`, `test_parry.py`, `TelekineticMasterAction`, `_RngFalla`, `_ataque_carga`, `test_devious_strikes.py`, `test_cloud_rune_guards_sin_rng`, `test_magic_resistance.py`, `test_checks_escapes.py`, `_ctx`, `apply_rogue`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `test_area.py`, `test_lair.py`, `apply_fighter`, `test_superior_invisibility.py`, `_parchea_ataque`, `test_sneak_attack.py`, `PsiBulwarkAction`, `test_martial_advantage.py`, `dnd_sim/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `test_battlerager.py`, `inflict_damage`, `test_storm_herald.py`, `test_cunning_strike.py`, `build_spell_actions`, `test_sustituir_ataque.py`, `Combatant`, `Attack`, `psionic_dice_count`, `test_traits.py`, `Condition`, `test_battle_master.py`, `test_enlarge.py`, `test_undead_fortitude.py`, `test_cavalier.py`, `contexto`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 305 files · ~268,599 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4951 nodes · 18090 edges · 144 communities (129 shown, 15 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2222 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e17b119c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Trait
- spell_parser.py
- AttackRange
- Any
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- ActionType
- Rogue / Pícaro (PHB 2024)
- test_spells.py
- pick
- ability_check
- test_utility.py
- test_legendary.py
- begin_turn
- test_eldritch_knight.py
- apply_rune_knight
- test_condition_immunities.py
- test_samurai.py
- test_races.py
- _revienta
- apply_champion
- attack_bonuses.py
- apply_barbarian
- test_conditions.py
- save_modifiers
- test_attach.py
- RngExplota
- test_death.py
- hooks
- fighter.py
- test_hechizos_pj.py
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- run_combat
- legendary_parser.py
- aplicar_lanzamiento
- load_monster
- test_mastery.py
- PlayerCharacter
- condition_parser.py
- RuneKnightFeatures
- test_parry.py
- test_psi_warrior.py
- BarbarianFeatures
- _ataque_carga
- parse_escape
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- _ctx
- roll_initiative
- apply_rogue
- test_champion.py
- pathlib
- test_arquitectura.py
- test_loader_actions.py
- _marcado
- test_relentless.py
- test_rune_knight.py
- test_area.py
- test_lair.py
- _de
- encounter.py
- WildHeartFeatures
- apply_fighter
- attack_damage.py
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_class
- test_sneak_attack.py
- RollMode
- dnd_sim/__init__.py
- PsiBulwarkAction
- test_backgrounds.py
- runic_shield_uses
- tactics.py
- test_skills.py
- loader.py
- preparar_hechizos
- json
- multiattack_parser.py
- _guardado
- test_battlerager.py
- dorado.py
- inflict_damage
- simulate
- SaveResult
- helpers/__init__.py
- rules/classes/__init__.py
- WildMagicFeatures
- TODO — DnDBalancer / dnd_sim
- test_sustituir_ataque.py
- roll_modifiers.py
- .alive
- Combatant
- load_class_spell_list
- Attack
- test_zealot.py
- psionic_dice_count
- DnD Sim
- test_traits.py
- combat/attack.py
- Condition
- test_world_tree.py
- valid_targets
- test_battle_master.py
- Regeneration
- AttackAction
- _con_estilo
- Monster
- RogueFeatures
- __dir__
- test_enlarge.py
- test_undead_fortitude.py
- __getattr__
- test_cavalier.py
- _cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ConditionTracker
- _trait
- apply_condition
- verificar.py
- capas.py
- apply_eldritch_knight
- _fighter
- PLAN OPTIMIZACIÓN
- argparse
- _atacado
- attack_roll
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- CombatContext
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
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (144 total, 15 thin omitted)

### Community 0 - "Trait"
Cohesion: 0.03
Nodes (14): Attach, CallTheHuntBonus, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance (+6 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.06
Nodes (50): AttackRange, RageAction, FormOfTheBeast, NaturalWeapon, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker() (+42 more)

### Community 3 - "Any"
Cohesion: 0.11
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+1 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (30): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+22 more)

### Community 5 - "_mon"
Cohesion: 0.06
Nodes (69): apply_storm_herald(), apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+61 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "ActionType"
Cohesion: 0.07
Nodes (19): ActionType, CombatAction, SaveAction, TurnResources, HealAction, SpellAction, SpellAttackAction, SpellFixedDamageAction (+11 more)

### Community 8 - "Rogue / Pícaro (PHB 2024)"
Cohesion: 0.13
Nodes (13): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), Cómo añadir una subclase, Rogue / Pícaro (PHB 2024) (+5 more)

### Community 9 - "test_spells.py"
Cohesion: 0.10
Nodes (57): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, pj_guerrero100(), _spell_data(), _spellcasting() (+49 more)

### Community 10 - "pick"
Cohesion: 0.03
Nodes (18): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, BattleMasterRallyAction, FeintingAttackAction, _aliados() (+10 more)

### Community 11 - "ability_check"
Cohesion: 0.06
Nodes (32): ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check() (+24 more)

### Community 12 - "test_utility.py"
Cohesion: 0.17
Nodes (21): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+13 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "begin_turn"
Cohesion: 0.20
Nodes (15): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+7 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (38): MultiattackAction, _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "apply_rune_knight"
Cohesion: 0.06
Nodes (32): giants_might_uses(), runes_known_count(), GiantsMightAction, apply_rune_knight(), _EspiaSalvacion, _giant_pj(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+24 more)

### Community 17 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (15): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.06
Nodes (44): apply_samurai(), SamuraiFeatures, _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "apply_champion"
Cohesion: 0.16
Nodes (5): d20(), roll_d20(), apply_champion(), ChampionFeatures, Champion (PHB 2024)

### Community 22 - "attack_bonuses.py"
Cohesion: 0.16
Nodes (8): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma()

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (60): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, _habilitar_armas_naturales(), SaveModifiers (+52 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (36): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+28 more)

### Community 25 - "save_modifiers"
Cohesion: 0.23
Nodes (11): save_modifiers(), _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion() (+3 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "hooks"
Cohesion: 0.23
Nodes (5): _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks()

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (34): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _def_mago_falso(), _enemigo(), _guerrero(), _hechizo() (+26 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.08
Nodes (22): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+14 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.09
Nodes (26): run_combat(), ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+18 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (17): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+9 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.10
Nodes (11): spell_slots_for(), aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales() (+3 more)

### Community 39 - "load_monster"
Cohesion: 0.05
Nodes (44): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+36 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "PlayerCharacter"
Cohesion: 0.16
Nodes (17): PlayerCharacter, _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage(), test_immunity_zero() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (17): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+9 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (25): apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre() (+17 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 48 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (45): attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake(), _data(), _duelo() (+37 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (65): WeaponAttackAction, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+57 more)

### Community 54 - "roll_initiative"
Cohesion: 0.27
Nodes (9): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+1 more)

### Community 57 - "apply_rogue"
Cohesion: 0.10
Nodes (50): normalize_tool(), apply_rogue(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba() (+42 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (44): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+36 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (46): RuneInvokeAction, _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+38 more)

### Community 66 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (34): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 68 - "_de"
Cohesion: 0.04
Nodes (14): _rasgo(), _armas_melee_de(), BerserkerFeatures, GiantFeatures, _objetivos_impel(), StormAuraAction, _contexto(), _de() (+6 more)

### Community 69 - "encounter.py"
Cohesion: 0.10
Nodes (17): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+9 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (24): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas(), _RngBajo, test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+16 more)

### Community 72 - "attack_damage.py"
Cohesion: 0.17
Nodes (8): Paquetes con fachada, _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _efectos_de_impacto(), _mode_tag(), _reducir_dano_recibido()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.09
Nodes (23): _build_traits(), _declara_uso(), _entradas(), parse_traits(), _usage(), remove_invisibility_on_action(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd() (+15 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 76 - "apply_class"
Cohesion: 0.10
Nodes (27): apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3(), test_registro_de_subclase_requiere_nivel_3() (+19 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.17
Nodes (23): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+15 more)

### Community 78 - "RollMode"
Cohesion: 0.21
Nodes (18): RollMode, attack_modifiers(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_siendo_invisible_da_ventaja(), test_dos_invisibles_se_atacan_con_normalidad(), test_sin_invisible_no_hay_desventaja(), test_ventaja_y_desventaja_de_invisible_y_derribado_se_cancelan(), _datos() (+10 more)

### Community 79 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (28): ability_mod(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), _apply_condition_riders() (+20 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 84 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 85 - "test_skills.py"
Cohesion: 0.07
Nodes (14): _clean(), normalize_skill(), skill_ability(), skill_bonus(), _elegir_expertise(), _validar_habilidades(), ctx_skills(), _SoloMod (+6 more)

### Community 86 - "loader.py"
Cohesion: 0.08
Nodes (22): parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack() (+14 more)

### Community 87 - "preparar_hechizos"
Cohesion: 0.15
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.12
Nodes (8): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 90 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 91 - "test_battlerager.py"
Cohesion: 0.08
Nodes (29): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer() (+21 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.08
Nodes (14): CombatState, _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros() (+6 more)

### Community 94 - "simulate"
Cohesion: 0.16
Nodes (10): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), _duelo() (+2 more)

### Community 95 - "SaveResult"
Cohesion: 0.07
Nodes (11): _log_target(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), _cobertura(), _mode_tag() (+3 more)

### Community 96 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (34): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+26 more)

### Community 97 - "rules/classes/__init__.py"
Cohesion: 0.08
Nodes (12): SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, EldritchKnightFeatures, CunningHideAction (+4 more)

### Community 98 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (9): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _sombra() (+1 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.17
Nodes (11): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+3 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (13): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada() (+5 more)

### Community 103 - ".alive"
Cohesion: 0.05
Nodes (12): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures, _aliados_heridos() (+4 more)

### Community 104 - "Combatant"
Cohesion: 0.11
Nodes (9): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+1 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.13
Nodes (8): load_class_spell_list(), _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (39): D20Result, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado() (+31 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (70): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), espia(), _espiar_divine(), _fallos() (+62 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.20
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.09
Nodes (29): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.11
Nodes (13): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte() (+5 more)

### Community 113 - "Condition"
Cohesion: 0.18
Nodes (19): Condition, test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_deja_de_ser_invisible(), test_ejecutar_invisibility_aplica_el_estado() (+11 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (27): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+19 more)

### Community 115 - "valid_targets"
Cohesion: 0.06
Nodes (16): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), apply_save_damage(), _as_combat_context() (+8 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (69): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado_dos_enemigos(), _bm(), _commanda(), _completa() (+61 more)

### Community 117 - "Regeneration"
Cohesion: 0.11
Nodes (5): _es_radiante(), _guardar_salvacion(), Regeneration, Relentless, UndeadFortitude

### Community 118 - "AttackAction"
Cohesion: 0.29
Nodes (14): AttackAction, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 119 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+74 more)

### Community 121 - "RogueFeatures"
Cohesion: 0.08
Nodes (3): _es_arma_apta(), RogueFeatures, CheckModifiers

### Community 123 - "test_enlarge.py"
Cohesion: 0.10
Nodes (39): doblar_dados(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data() (+31 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.12
Nodes (19): apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+11 more)

### Community 129 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 138 - "_trait"
Cohesion: 0.11
Nodes (34): _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_apply_class_reenvía_el_estilo_de_combate(), test_archery_no_aplica_a_otro_estilo(), test_archery_suma_dos_a_la_tirada_a_distancia(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno() (+26 more)

### Community 141 - "apply_condition"
Cohesion: 0.09
Nodes (29): Abilities, apply_condition(), _condicion_bloqueada(), _contar(), end_turn(), _label(), _queda_accion(), ctx_5() (+21 more)

### Community 142 - "verificar.py"
Cohesion: 0.40
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 146 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 148 - "_fighter"
Cohesion: 0.12
Nodes (22): _action_surge(), _check_fallada(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+14 more)

### Community 152 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.20
Nodes (8): apply_assassin(), AssassinFeatures, _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_equivale_a_apply_class(), test_apply_assassin_sin_clase_picaro_da_value_error(), test_el_rogue_sin_subclase_no_activa_el_kit(), PLAN OPTIMIZACIÓN

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 174 - "_atacado"
Cohesion: 0.09
Nodes (40): consumir_marcas(), _atacado(), _decide(), _ejecuta(), _mods(), _RngIdx, test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume() (+32 more)

### Community 177 - "attack_roll"
Cohesion: 0.07
Nodes (34): rune_uses(), attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige() (+26 more)

### Community 190 - "CombatContext"
Cohesion: 0.08
Nodes (10): _check_fields(), _construir(), _error(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+2 more)

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `Trait`, `spell_parser.py`, `AttackRange`, `_mon`, `ActionType`, `ConditionTracker`, `test_spells.py`, `pick`, `ability_check`, `test_utility.py`, `apply_condition`, `test_legendary.py`, `test_eldritch_knight.py`, `apply_rune_knight`, `test_condition_immunities.py`, `test_samurai.py`, `attack_bonuses.py`, `test_conditions.py`, `save_modifiers`, `test_attach.py`, `test_hechizos_pj.py`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `PlayerCharacter`, `condition_parser.py`, `RuneKnightFeatures`, `test_parry.py`, `test_psi_warrior.py`, `BarbarianFeatures`, `_atacado`, `_ataque_carga`, `attack_roll`, `test_magic_resistance.py`, `test_checks_escapes.py`, `_ctx`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `test_rune_knight.py`, `test_lair.py`, `_de`, `WildHeartFeatures`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `RollMode`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `test_skills.py`, `loader.py`, `_guardado`, `helpers/__init__.py`, `rules/classes/__init__.py`, `roll_modifiers.py`, `.alive`, `Combatant`, `psionic_dice_count`, `test_traits.py`, `test_world_tree.py`, `valid_targets`, `test_battle_master.py`, `Monster`, `RogueFeatures`, `test_enlarge.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `Trait` be split into smaller, more focused modules?**
  _Cohesion score 0.027522935779816515 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `Trait`, `AGENTS.md — DnDBalancer / dnd_sim`, `test_wild_magic.py`, `ActionType`, `Rogue / Pícaro (PHB 2024)`, `test_utility.py`, `test_legendary.py`, `test_condition_immunities.py`, `test_samurai.py`, `apply_champion`, `test_conditions.py`, `BeastFeatures`, `aplicar_lanzamiento`, `test_mastery.py`, `RuneKnightFeatures`, `test_checks_escapes.py`, `CombatContext`, `test_area.py`, `test_lair.py`, `_de`, `encounter.py`, `WildHeartFeatures`, `apply_fighter`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `tactics.py`, `inflict_damage`, `SaveResult`, `rules/classes/__init__.py`, `WildMagicFeatures`, `TODO — DnDBalancer / dnd_sim`, `roll_modifiers.py`, `.alive`, `Combatant`, `load_class_spell_list`, `test_world_tree.py`, `valid_targets`, `test_battle_master.py`, `Monster`, `RogueFeatures`, `test_cavalier.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08019323671497584 - nodes in this community are weakly interconnected._
- **Why does `_ctx()` connect `_ctx` to `AttackRange`, `test_wild_magic.py`, `_mon`, `test_ancestral_guardian.py`, `test_el_gancho_after_failed_check_desde_ability_check_con_ctx`, `ActionType`, `test_spells.py`, `_trait`, `ability_check`, `test_utility.py`, `apply_condition`, `begin_turn`, `test_eldritch_knight.py`, `apply_rune_knight`, `test_condition_immunities.py`, `test_samurai.py`, `_fighter`, `apply_barbarian`, `test_conditions.py`, `PLAN OPTIMIZACIÓN`, `test_attach.py`, `test_death.py`, `test_hechizos_pj.py`, `test_giant.py`, `load_monster`, `test_mastery.py`, `test_parry.py`, `attack_roll`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `apply_rogue`, `test_relentless.py`, `test_rune_knight.py`, `test_area.py`, `test_lair.py`, `test_extra_damage.py`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `RollMode`, `dnd_sim/__init__.py`, `test_skills.py`, `test_battlerager.py`, `Attack`, `test_zealot.py`, `test_traits.py`, `Condition`, `test_world_tree.py`, `_con_estilo`, `test_enlarge.py`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
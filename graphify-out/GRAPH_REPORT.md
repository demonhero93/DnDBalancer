# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 343 files · ~301,900 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5657 nodes · 21365 edges · 185 communities (142 shown, 43 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3230 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3c548561`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- begin_turn
- test_berserker.py
- test_condition_immunities.py
- RuneKnightFeatures
- pick
- test_ancestral_guardian.py
- RogueFeatures
- test_soulknife_homing.py
- test_spells.py
- test_lair.py
- apply_rune_knight
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- test_wild_magic.py
- test_zealot.py
- RngMax
- AttackRange
- apply_barbarian
- test_magical.py
- load_monster
- test_attach.py
- RngExplota
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- StormHeraldFeatures
- _trait
- apply_condition
- puntos.py
- test_wild_heart.py
- Any
- json
- test_scout_sudden_strike.py
- combat/attack.py
- psionic_dice_count
- hooks
- encounter.py
- test_parry.py
- test_psi_warrior.py
- Regeneration
- apply_phantom
- test_sustituir_ataque.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- helpers/__init__.py
- test_beast.py
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- load_class_spell_list
- MastermindFeatures
- test_rune_knight.py
- saving_throw
- ctx_runas
- ActionType
- test_death.py
- test_world_tree.py
- attack_modifiers
- apply_fighter
- attack_roll
- test_battle_master.py
- argparse
- contexto
- apply_inquisitive
- BeastFeatures
- test_multiattack.py
- random
- normalize_skill
- test_backgrounds.py
- run_combat
- test_checks_escapes.py
- _ataque_carga
- legendary_parser.py
- BattleragerFeatures
- _eludir_ventaja
- Attack
- test_phantom_ghost_walk.py
- TurnResources
- _con_estilo
- test_scout_ambush_master.py
- Abilities
- roll_dice
- stub_salvacion
- WildHeartFeatures
- apply_class
- loader.py
- dorado.py
- test_undead_fortitude.py
- roll_modifiers.py
- test_mastery.py
- _marcado
- rules/classes/__init__.py
- _cavalier
- apply_eldritch_knight
- _invocada
- DnD Sim
- pj
- _parchea_ataque
- test_inquisitive_eye_for_weakness.py
- _commanda
- test_martial_advantage.py
- attack_damage.py
- _ctx
- MultiattackAction
- verificar.py
- Monster
- dnd_sim/__init__.py
- test_assassin_primera_ronda.py
- roll_initiative
- test_hechizos_pj.py
- BerserkerFeatures
- consumir_marcas
- test_pack_tactics.py
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- check_modifiers
- psionic_die_sides
- estado.py
- rogue/subclasses/__init__.py
- test_arquitectura.py
- CombatState
- _pj
- ctx_recursos
- .extra_attack_damage
- test_devious_strikes.py
- test_traits.py
- test_soulknife_veil.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- inflict_damage
- FormOfTheBeast
- _de
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- test_superior_invisibility.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- aplicar_lanzamiento
- .alive
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- capas.py
- PJSpellAction
- Receta para añadir una subclase del Rogue
- test_cavalier.py
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 284 edges
4. `Monster` - 282 edges
5. `Attack` - 269 edges
6. `attack_roll()` - 228 edges
7. `apply_condition()` - 228 edges
8. `AttackRange` - 210 edges
9. `pick()` - 188 edges
10. `pj_picaro()` - 182 edges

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

## Communities (185 total, 43 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.06
Nodes (24): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Alta (+16 more)

### Community 1 - "begin_turn"
Cohesion: 0.19
Nodes (15): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+7 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (16): ConditionAction, ConditionEffect, test_la_resistencia_funciona_en_todas_las_rutas(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 5 - "pick"
Cohesion: 0.03
Nodes (20): pick(), _armas_propias(), _es_aliado(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+12 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (19): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, Alta, Alta, Alta (+11 more)

### Community 8 - "test_soulknife_homing.py"
Cohesion: 0.12
Nodes (25): hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre() (+17 more)

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (53): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), _npc() (+45 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+25 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.09
Nodes (17): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+9 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "SpellSlots"
Cohesion: 0.14
Nodes (24): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), pj_lanzador(), _caster(), _enemigo() (+16 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.16
Nodes (27): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+19 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (42): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+34 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (27): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+19 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (72): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, test_rage_damage_tabla_phb() (+64 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "AttackRange"
Cohesion: 0.06
Nodes (65): AttackRange, test_crushing_throw_no_se_paga_si_el_ataque_falla(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_la_misma_semilla_elige_el_mismo_elemental() (+57 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (50): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+42 more)

### Community 24 - "test_magical.py"
Cohesion: 0.13
Nodes (18): SaveAction, _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical() (+10 more)

### Community 25 - "load_monster"
Cohesion: 0.13
Nodes (17): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+9 more)

### Community 26 - "test_attach.py"
Cohesion: 0.16
Nodes (27): enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche() (+19 more)

### Community 27 - "RngExplota"
Cohesion: 0.19
Nodes (20): _bajo_ataque(), _defiende(), test_bonus_proficiency_sin_candidatas_no_cambia_nada(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+12 more)

### Community 28 - "SaveDamage"
Cohesion: 0.14
Nodes (27): _check_fields(), _construir(), _error(), AreaSaveAction, AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage (+19 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.05
Nodes (44): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+36 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+22 more)

### Community 31 - "pj_picaro"
Cohesion: 0.05
Nodes (83): normalize_tool(), superior_mobility_bonus(), apply_rogue(), apply_mastermind(), apply_scout(), CheckModifiers, Master of Intrigue (3), _assassin() (+75 more)

### Community 32 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 33 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2() (+32 more)

### Community 34 - "apply_condition"
Cohesion: 0.07
Nodes (61): apply_condition(), end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), test_el_bando_pj_tambien_puede_ser_inmune(), test_sin_el_rasgo_la_condicion_no_bloquea() (+53 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (35): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+27 more)

### Community 37 - "Any"
Cohesion: 0.11
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.08
Nodes (20): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando() (+12 more)

### Community 41 - "psionic_dice_count"
Cohesion: 0.10
Nodes (37): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _parchea_campo(), _parchea_golpe(), _recibe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+29 more)

### Community 42 - "hooks"
Cohesion: 0.15
Nodes (10): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_sin_subclase_no_hay_hooks_de_furia() (+2 more)

### Community 43 - "encounter.py"
Cohesion: 0.09
Nodes (17): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+9 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.05
Nodes (53): bulwark_targets(), apply_psi_warrior(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, PsiWarriorFeatures, _telekinetic_master_vigente(), TelekineticMasterAction (+45 more)

### Community 46 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 47 - "apply_phantom"
Cohesion: 0.04
Nodes (44): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses() (+36 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (24): save_modifiers(), ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy() (+16 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.07
Nodes (6): BarbarianFeatures, ExtendRageAction, _rasgo(), GiantFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.17
Nodes (18): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+10 more)

### Community 53 - "test_beast.py"
Cohesion: 0.11
Nodes (59): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.06
Nodes (25): has_escape_text(), parse_escape(), _skills_for(), skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto() (+17 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (50): evaluar_d20(), _instancias(), _mods_atacante(), _mods_objetivo(), umbral_critico(), _champion(), _fighter(), _parchea_d20() (+42 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.26
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (34): _accion_storm(), _fuego(), _pick(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+26 more)

### Community 66 - "saving_throw"
Cohesion: 0.04
Nodes (31): parse_damage_type(), _log_target(), apply_damage_modifiers(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia() (+23 more)

### Community 67 - "ctx_runas"
Cohesion: 0.08
Nodes (28): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+20 more)

### Community 68 - "ActionType"
Cohesion: 0.05
Nodes (21): _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, _en_accion_de_ataque(), _living_enemies() (+13 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "test_world_tree.py"
Cohesion: 0.07
Nodes (24): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+16 more)

### Community 71 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (38): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas(), _RngBajo (+30 more)

### Community 73 - "attack_roll"
Cohesion: 0.10
Nodes (29): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+21 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (89): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa() (+81 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 77 - "apply_inquisitive"
Cohesion: 0.05
Nodes (20): apply_inquisitive(), InquisitiveFeatures, Alta, DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3) (+12 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "normalize_skill"
Cohesion: 0.14
Nodes (5): _clean(), normalize_skill(), _add(), _elegir_expertise(), _validar_habilidades()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "run_combat"
Cohesion: 0.22
Nodes (12): run_combat(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+4 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (51): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), attempt_escapes(), EscapeCheck (+43 more)

### Community 85 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 86 - "legendary_parser.py"
Cohesion: 0.04
Nodes (37): is_area_action(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+29 more)

### Community 87 - "BattleragerFeatures"
Cohesion: 0.15
Nodes (4): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), test_apply_exige_clase_barbaro()

### Community 89 - "Attack"
Cohesion: 0.13
Nodes (30): D20Result, RollMode, Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+22 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "TurnResources"
Cohesion: 0.09
Nodes (17): TurnResources, _contexto_de_reaccion(), trigger_reaction(), UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+9 more)

### Community 92 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.08
Nodes (38): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+30 more)

### Community 95 - "roll_dice"
Cohesion: 0.05
Nodes (20): roll_dice(), log_line(), desenganchar(), intentar_desenganche(), CallTheHuntBonus, apply_wild_magic(), _bolstering(), _cd() (+12 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.09
Nodes (45): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+37 more)

### Community 98 - "apply_class"
Cohesion: 0.10
Nodes (23): apply_class(), normalize_class_name(), _params_de(), SubclassDef, test_registro_de_subclase_requiere_nivel_3(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3() (+15 more)

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (31): normalize_ability(), doblar_dados(), parse_attach_effects(), _apply_enlarged_damage(), _build_legendary(), _build_traits(), _damage_type(), _extra_damage() (+23 more)

### Community 100 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "roll_modifiers.py"
Cohesion: 0.06
Nodes (10): DamageType, sample(), NaturalWeapon, _en_5_pies(), asignar_maestrias(), _cobertura(), _es_aliado_vivo(), _orden_tamano() (+2 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 105 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (31): InsightfulFightingAction, ScoutFeatures, apply_soulknife(), _es_hoja_psiquica(), SoulknifeFeatures, _mods_fijos(), _preparar(), _resultado() (+23 more)

### Community 106 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.11
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 109 - "_invocada"
Cohesion: 0.16
Nodes (13): RuneInvokeAction, modificar_prueba(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+5 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "pj"
Cohesion: 0.22
Nodes (10): _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 112 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "_commanda"
Cohesion: 0.16
Nodes (18): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+10 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "attack_damage.py"
Cohesion: 0.12
Nodes (13): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+5 more)

### Community 117 - "_ctx"
Cohesion: 0.09
Nodes (57): Condition, _ctx(), pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _duergar(), _ogro() (+49 more)

### Community 118 - "MultiattackAction"
Cohesion: 0.21
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 119 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+74 more)

### Community 121 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (27): Paquetes con fachada, ability_mod(), __dir__(), __getattr__(), d20(), roll_d20(), proficiency_bonus(), skill_ability() (+19 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 123 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (27): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _lista() (+19 more)

### Community 126 - "consumir_marcas"
Cohesion: 0.33
Nodes (7): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador()

### Community 127 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.11
Nodes (8): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAttackAction, SpellStateAction, apply_concentration(), _tiene_estado()

### Community 132 - "check_modifiers"
Cohesion: 0.16
Nodes (9): check_modifiers(), _condiciones(), _hooks(), _mods_rasgos(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9() (+1 more)

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 136 - "rogue/subclasses/__init__.py"
Cohesion: 0.11
Nodes (15): apply_assassin(), AssassinFeatures, _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito() (+7 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_pj"
Cohesion: 0.06
Nodes (45): ability_check_bonus(), apply_beast(), apply_giant(), MightyImpelAction, test_apply_beast_sin_clase_da_value_error(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant() (+37 more)

### Community 140 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 142 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (29): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 144 - "test_soulknife_veil.py"
Cohesion: 0.21
Nodes (15): PsychicVeilAction, Psychic Veil (13), _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13() (+7 more)

### Community 146 - "inflict_damage"
Cohesion: 0.06
Nodes (19): remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down() (+11 more)

### Community 148 - "_de"
Cohesion: 0.06
Nodes (11): _con_beneficio(), _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de(), ActionSurgeAction, _rasgo() (+3 more)

### Community 150 - "test_superior_invisibility.py"
Cohesion: 0.18
Nodes (12): _condicion_bloqueada(), _contar(), remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse() (+4 more)

### Community 153 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (7): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17)

### Community 154 - "aplicar_lanzamiento"
Cohesion: 0.11
Nodes (18): SpellcastingDef, ClassDef, register_class(), aplicar_lanzamiento(), test_subclase_de_otra_clase_da_value_error(), _def_mago_falso(), _guerrero(), _lista_a6() (+10 more)

### Community 155 - ".alive"
Cohesion: 0.08
Nodes (5): Combatant, _objetivos_impel(), _aliados_heridos(), _en_10_pies(), _modificar_tirada()

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 176 - "PJSpellAction"
Cohesion: 0.13
Nodes (12): PJSpellAction, DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales (+4 more)

### Community 179 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 185 - "test_cavalier.py"
Cohesion: 0.14
Nodes (15): _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_sin_subclase_el_dano_no_consulta_ataques_especiales() (+7 more)

## Knowledge Gaps
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `begin_turn`, `test_berserker.py`, `test_condition_immunities.py`, `check_modifiers`, `test_relentless.py`, `test_ancestral_guardian.py`, `test_spells.py`, `test_lair.py`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_traits.py`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `test_call_the_hunt_ordern_de_rng_forma_luego_aliados`, `AttackRange`, `apply_barbarian`, `test_magical.py`, `test_superior_invisibility.py`, `aplicar_lanzamiento`, `RngExplota`, `SaveDamage`, `spell_parser.py`, `test_attach.py`, `pj_picaro`, `_trait`, `apply_condition`, `test_wild_heart.py`, `combat/attack.py`, `psionic_dice_count`, `hooks`, `encounter.py`, `test_parry.py`, `test_psi_warrior.py`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `test_beast.py`, `test_extra_damage.py`, `test_cavalier.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `test_world_tree.py`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `apply_inquisitive`, `test_multiattack.py`, `random`, `test_backgrounds.py`, `run_combat`, `test_checks_escapes.py`, `BattleragerFeatures`, `Attack`, `_con_estilo`, `apply_class`, `test_undead_fortitude.py`, `_cavalier`, `apply_eldritch_knight`, `_invocada`, `pj`, `_commanda`, `test_martial_advantage.py`, `_ctx`, `Monster`, `roll_initiative`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05555555555555555 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `_ctx` to `begin_turn`, `test_berserker.py`, `CombatContext`, `RuneKnightFeatures`, `pick`, `check_modifiers`, `RogueFeatures`, `rogue/subclasses/__init__.py`, `test_condition_immunities.py`, `test_lair.py`, `_pj`, `test_utility.py`, `test_legendary.py`, `test_devious_strikes.py`, `test_eldritch_knight.py`, `test_soulknife_veil.py`, `SpellSlots`, `inflict_damage`, `test_samurai.py`, `_de`, `RngMax`, `test_superior_invisibility.py`, `AttackRange`, `test_traits.py`, `test_attach.py`, `.alive`, `spell_parser.py`, `pj_picaro`, `StormHeraldFeatures`, `apply_condition`, `test_wild_heart.py`, `psionic_dice_count`, `test_parry.py`, `test_psi_warrior.py`, `test_spells.py`, `apply_phantom`, `test_magic_resistance.py`, `BarbarianFeatures`, `test_beast.py`, `test_cavalier.py`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `saving_throw`, `ctx_runas`, `ActionType`, `test_world_tree.py`, `attack_modifiers`, `attack_roll`, `test_battle_master.py`, `contexto`, `apply_inquisitive`, `test_checks_escapes.py`, `_ataque_carga`, `legendary_parser.py`, `Attack`, `test_phantom_ghost_walk.py`, `Abilities`, `roll_dice`, `stub_salvacion`, `WildHeartFeatures`, `loader.py`, `roll_modifiers.py`, `test_mastery.py`, `_marcado`, `rules/classes/__init__.py`, `attack_damage.py`, `Monster`, `dnd_sim/__init__.py`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `BerserkerFeatures`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07213114754098361 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `ARCHITECTURE.md`, `test_condition_immunities.py`, `test_soulknife_homing.py`, `test_spells.py`, `test_lair.py`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_samurai.py`, `RngMax`, `AttackRange`, `test_magical.py`, `load_monster`, `test_attach.py`, `RngExplota`, `SaveDamage`, `spell_parser.py`, `pj_picaro`, `_trait`, `apply_condition`, `test_scout_sudden_strike.py`, `combat/attack.py`, `psionic_dice_count`, `test_parry.py`, `test_psi_warrior.py`, `apply_phantom`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `helpers/__init__.py`, `test_beast.py`, `test_champion.py`, `test_rune_knight.py`, `ctx_runas`, `ActionType`, `test_death.py`, `attack_modifiers`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `contexto`, `test_checks_escapes.py`, `_ataque_carga`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `Abilities`, `stub_salvacion`, `loader.py`, `test_undead_fortitude.py`, `test_mastery.py`, `_marcado`, `_invocada`, `_parchea_ataque`, `test_inquisitive_eye_for_weakness.py`, `_commanda`, `test_martial_advantage.py`, `attack_damage.py`, `_ctx`, `dnd_sim/__init__.py`, `test_assassin_primera_ronda.py`, `roll_initiative`, `test_hechizos_pj.py`, `consumir_marcas`, `test_phantom_deaths_friend.py`, `test_relentless.py`, `check_modifiers`, `rogue/subclasses/__init__.py`, `_pj`, `test_devious_strikes.py`, `test_traits.py`, `test_soulknife_veil.py`, `test_superior_invisibility.py`, `.alive`, `Receta para añadir una subclase del Rogue`, `test_cavalier.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
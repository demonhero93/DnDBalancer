# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 326 files · ~286,708 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5322 nodes · 20202 edges · 184 communities (135 shown, 49 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3126 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b75e438c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- spell_parser.py
- AttackRange
- test_checks_escapes.py
- test_wild_magic.py
- test_giant.py
- test_ancestral_guardian.py
- RogueFeatures
- _pj
- test_spells.py
- _de
- .alive
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- SpellcastingDef
- SpellSlots
- test_samurai.py
- test_races.py
- LegendaryState
- test_phantom_wails.py
- BattleragerFeatures
- apply_barbarian
- TurnResources
- load_monster
- test_attach.py
- test_cavalier.py
- test_death.py
- valid_targets
- fighter.py
- pj_picaro
- BeastFeatures
- Detalle por flag
- check_modifiers
- puntos.py
- Any
- attack_modifiers
- rules/classes/__init__.py
- _mon
- test_mastery.py
- _revienta
- condition_parser.py
- encounter.py
- test_parry.py
- test_psi_warrior.py
- legendary_phase
- test_phantom.py
- Any
- test_magic_resistance.py
- test_azer.py
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- GiantFeatures
- test_skills.py
- test_champion.py
- pathlib
- json
- UsageKind
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- test_rune_knight.py
- test_area.py
- test_lair.py
- test_multiattack.py
- eldritch_knight_prepared
- inflict_damage
- apply_fighter
- GiantsMightAction
- test_extra_damage.py
- test_el_proyectil_magico_dana_completo_al_ghost
- apply_eldritch_knight
- test_assassin_primera_ronda.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- ActionType
- PsiBulwarkAction
- traits/__init__.py
- test_backgrounds.py
- _marcado
- _ctx
- test_pack_tactics.py
- _ataque_carga
- test_sin_subclase_el_dano_no_consulta_ataques_especiales
- StormHeraldFeatures
- test_world_tree.py
- AtaqueSustituido
- capas.py
- CurvingShotAction
- warnings
- run_combat
- WildMagicFeatures
- test_assassin_death_strike.py
- pick
- BarbarianFeatures
- loader.py
- _guardado
- test_relentless.py
- dnd_sim/__init__.py
- _trait
- roll_modifiers.py
- test_undead_fortitude.py
- Attack
- test_zealot.py
- psionic_dice_count
- test_superior_invisibility.py
- DnD Sim
- test_enlarge.py
- _escudo_partida
- WildHeartFeatures
- ConditionAction
- test_martial_advantage.py
- test_battle_master.py
- ctx_runas
- random
- Any
- Monster
- test_usage.py
- multiattack_parser.py
- Condition
- runic_shield_uses
- test_regeneration.py
- _invocada
- roll_initiative
- contexto
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- AGENTS.md — DnDBalancer / dnd_sim
- MultiattackAction
- build_spell_actions
- helpers/__init__.py
- tactics.py
- apply_rune_knight
- _fighter
- test_cloud_rune_guards_sin_rng
- apply_class
- aplicar_lanzamiento
- ctx_recursos
- verificar.py
- test_traits.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- save_modifiers
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- __dir__
- __getattr__
- argparse
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 270 edges
4. `Monster` - 264 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 219 edges
8. `AttackRange` - 204 edges
9. `pick()` - 171 edges
10. `apply_fighter()` - 167 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (184 total, 49 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (11): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _capa() (+3 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (49): has_escape_text(), ability_check(), attempt_escapes(), _contar(), EscapeCheck, begin_turn(), pj_guerrero500(), _ataque() (+41 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+24 more)

### Community 5 - "test_giant.py"
Cohesion: 0.10
Nodes (22): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+14 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.19
Nodes (22): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+14 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.08
Nodes (4): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures

### Community 8 - "_pj"
Cohesion: 0.07
Nodes (48): _fijar_fallo_reaccion(), _fijar_salvacion(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido(), test_apply_requiere_clase_barbara(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados() (+40 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "_de"
Cohesion: 0.03
Nodes (26): ExtendRageAction, _rasgo(), _armas_melee_de(), BerserkerFeatures, _en_60_pies(), _es_aliado(), _furia_de(), _cobertura() (+18 more)

### Community 11 - ".alive"
Cohesion: 0.04
Nodes (12): _objetivo_enganche(), _aliados_heridos(), _en_10_pies(), WorldTreeFeatures, _es_aliado_vivo(), _es_aliado(), _armas_melee_de(), CavalierFeatures (+4 more)

### Community 12 - "test_utility.py"
Cohesion: 0.10
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (33): _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_ala_que_mezcla_movimiento_avisa() (+25 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (35): construir_acciones(), preparar_hechizos(), _muestrear(), pj_lanzador(), _caster(), _def_a5(), _enemigo(), _get_spell_fixture() (+27 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "SpellcastingDef"
Cohesion: 0.07
Nodes (20): spell_slots_for(), SpellcastingDef, hechizo_soportado(), _legal(), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+12 more)

### Community 17 - "SpellSlots"
Cohesion: 0.22
Nodes (5): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 21 - "test_phantom_wails.py"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (63): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), apply_beast(), CheckModifiers, SaveModifiers (+55 more)

### Community 24 - "TurnResources"
Cohesion: 0.16
Nodes (18): TurnResources, _arco(), _curving(), test_curving_can_use_requiere_bonus_libre(), test_curving_can_use_si_con_la_decision_si(), test_curving_decision_no_no_re_tira(), test_curving_execute_sin_otro_enemigo_no_llama_nada(), test_curving_marca_el_fallo_con_arco_magico() (+10 more)

### Community 25 - "load_monster"
Cohesion: 0.10
Nodes (20): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+12 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.06
Nodes (66): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), test_ataque_cuerpo_a_cuerpo_cero_rng(), test_piercing_sin_elegibles_no_gasta_uso(), test_seeking_sin_elegibles_no_gasta_uso(), test_sustitucion_sin_elegibles_no_actua_para_piercing(), test_sustitucion_sin_usos_o_melee_cero_rng() (+58 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "valid_targets"
Cohesion: 0.04
Nodes (29): valid_targets(), _check_fields(), _construir(), _error(), actor_is_alive(), AttackAction, CombatContext, _en_accion_de_ataque() (+21 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "pj_picaro"
Cohesion: 0.07
Nodes (66): normalize_tool(), apply_rogue(), apply_mastermind(), Master of Intrigue (3), _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_equivale_a_apply_class() (+58 more)

### Community 33 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "check_modifiers"
Cohesion: 0.29
Nodes (6): check_modifiers(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos()

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "Any"
Cohesion: 0.10
Nodes (9): Alta, DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9) (+1 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.32
Nodes (14): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+6 more)

### Community 38 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (25): SpikedArmorAction, NaturalWeapon, ClassDef, normalize_class_name(), register_class(), SubclassDef, apply_assassin(), AssassinFeatures (+17 more)

### Community 39 - "_mon"
Cohesion: 0.08
Nodes (49): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+41 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.08
Nodes (15): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+7 more)

### Community 43 - "encounter.py"
Cohesion: 0.11
Nodes (15): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+7 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (27): apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error() (+19 more)

### Community 46 - "legendary_phase"
Cohesion: 0.23
Nodes (23): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_funciona_en_todas_las_rutas() (+15 more)

### Community 47 - "test_phantom.py"
Cohesion: 0.06
Nodes (32): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+24 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (21): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+13 more)

### Community 50 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (14): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (86): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+78 more)

### Community 57 - "test_skills.py"
Cohesion: 0.05
Nodes (36): _clean(), normalize_skill(), skill_ability(), parse_escape(), _skills_for(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult (+28 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (46): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+38 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.13
Nodes (11): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells() (+3 more)

### Community 62 - "UsageKind"
Cohesion: 0.17
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 64 - "MastermindFeatures"
Cohesion: 0.06
Nodes (14): MastermindFeatures, MasterOfTacticsAction, aliados_capaces(), _condicion_posicional(), Master of Tactics (3), Misdirection (13), 1. Entorno, 2. Reglas de trabajo (+6 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.10
Nodes (28): _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca(), test_fire_rune_el_objetivo_muerto_limpia_la_marca() (+20 more)

### Community 66 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.12
Nodes (19): load_lair(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido() (+11 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 70 - "inflict_damage"
Cohesion: 0.04
Nodes (29): parse_damage_type(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, remove_conditions_ended_by_damage(), _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_ataque_especial_marca() (+21 more)

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (30): apply_fighter(), _pj_con_armas(), _RngBajo, test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+22 more)

### Community 72 - "GiantsMightAction"
Cohesion: 0.15
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_el_proyectil_magico_dana_completo_al_ghost"
Cohesion: 0.60
Nodes (5): _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico()

### Community 75 - "apply_eldritch_knight"
Cohesion: 0.20
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 76 - "test_assassin_primera_ronda.py"
Cohesion: 0.34
Nodes (12): _golpe_forzado(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng(), test_assassinate_no_da_ventaja_fuera_de_la_ronda_1() (+4 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.04
Nodes (40): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+32 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (26): roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), ActionType, AttackEntry, CombatAction (+18 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), psionic_die_sides(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+9 more)

### Community 81 - "traits/__init__.py"
Cohesion: 0.05
Nodes (13): DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), MartialAdvantage, PackTactics, SuperiorInvisibility (+5 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "_ctx"
Cohesion: 0.07
Nodes (71): end_turn(), RepeatSave, resolve_attack_range(), _ctx(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+63 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 88 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 89 - "test_world_tree.py"
Cohesion: 0.07
Nodes (32): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+24 more)

### Community 90 - "AtaqueSustituido"
Cohesion: 0.21
Nodes (9): AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "CurvingShotAction"
Cohesion: 0.21
Nodes (3): CurvingShotAction, test_la_marca_de_enfeebling_mitiga_por_ronda(), test_sin_subclase_no_se_ejecuta_codigo_de_arcane_archer()

### Community 93 - "warnings"
Cohesion: 0.09
Nodes (11): _warn_excluded_conditions(), _coste_y_nombre(), _motivo_omision(), parse_legendary(), _resistencia_legendaria(), _warn(), _build_legendary(), _parse_condition_immunities() (+3 more)

### Community 94 - "run_combat"
Cohesion: 0.07
Nodes (41): Carpetas, Abilities, run_combat(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil() (+33 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.06
Nodes (14): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+6 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.10
Nodes (38): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+30 more)

### Community 97 - "pick"
Cohesion: 0.04
Nodes (10): pick(), Attach, _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, PsiWarriorFeatures, Battle Master (PHB 2024) (+2 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.08
Nodes (4): BarbarianFeatures, AncestralGuardianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "loader.py"
Cohesion: 0.07
Nodes (32): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _nombres_candidatas(), _por_datos() (+24 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_relentless.py"
Cohesion: 0.09
Nodes (22): _build_traits(), _declara_uso(), _entradas(), parse_traits(), _usage(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad() (+14 more)

### Community 102 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (26): ability_mod(), CombatState, roll_d20(), _log_target(), FormOfTheBeast, _cd_ataque(), _contar_resistencia(), legendary_resistance() (+18 more)

### Community 103 - "_trait"
Cohesion: 0.18
Nodes (23): _check_fallada(), _con_estilo(), _enemigo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+15 more)

### Community 104 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (11): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+3 more)

### Community 105 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (37): D20Result, RollMode, attack_roll(), Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+29 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (69): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla(), espia() (+61 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_superior_invisibility.py"
Cohesion: 0.38
Nodes (8): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_un_combate_completo_puede_volverse_invisible()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_enlarge.py"
Cohesion: 0.09
Nodes (19): Paquetes con fachada, doblar_dados(), parse_spellcasting(), _accion_ataque(), _accion_condicion(), _accion_salvacion(), Spellcasting, _datos() (+11 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.11
Nodes (18): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+10 more)

### Community 113 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.04
Nodes (115): maneuvers_known_count(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+107 more)

### Community 117 - "ctx_runas"
Cohesion: 0.12
Nodes (16): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+8 more)

### Community 118 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 119 - "Any"
Cohesion: 0.13
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), LegendaryAction, _presupuesto(), _legendaria()

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (58): Monster, apply_arcane_archer(), _arquero(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato() (+50 more)

### Community 121 - "test_usage.py"
Cohesion: 0.10
Nodes (21): _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+13 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "Condition"
Cohesion: 0.08
Nodes (47): _apply_condition_riders(), apply_condition(), _as_condition(), _condicion_bloqueada(), Condition, _label(), remove_invisibility_on_action(), pj_con_espada() (+39 more)

### Community 125 - "test_regeneration.py"
Cohesion: 0.24
Nodes (13): _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 126 - "_invocada"
Cohesion: 0.12
Nodes (19): RuneInvokeAction, modificar_prueba(), _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal() (+11 more)

### Community 127 - "roll_initiative"
Cohesion: 0.44
Nodes (6): d20(), roll_initiative(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 128 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 129 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "MultiattackAction"
Cohesion: 0.15
Nodes (5): MultiattackAction, _sustituir_ataque_por_hechizo(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 132 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 133 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (20): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+12 more)

### Community 134 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 135 - "apply_rune_knight"
Cohesion: 0.12
Nodes (12): runes_known_count(), apply_rune_knight(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+4 more)

### Community 136 - "_fighter"
Cohesion: 0.11
Nodes (33): second_wind_uses(), _fighter(), _mods(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+25 more)

### Community 138 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.16
Nodes (14): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+6 more)

### Community 139 - "apply_class"
Cohesion: 0.07
Nodes (33): apply_ancestral_guardian(), apply_battlerager(), _nuevo_ataque(), apply_class(), _params_de(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_equivalente_a_apply_arcane_archer() (+25 more)

### Community 140 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (15): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada() (+7 more)

### Community 141 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "test_traits.py"
Cohesion: 0.08
Nodes (31): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+23 more)

### Community 145 - "save_modifiers"
Cohesion: 0.29
Nodes (8): save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `AttackRange`, `test_checks_escapes.py`, `test_wild_magic.py`, `test_giant.py`, `test_ancestral_guardian.py`, `apply_rune_knight`, `_fighter`, `test_spells.py`, `test_cloud_rune_guards_sin_rng`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `save_modifiers`, `test_samurai.py`, `test_races.py`, `apply_barbarian`, `load_monster`, `build_spell_actions`, `test_cavalier.py`, `test_death.py`, `test_attach.py`, `pj_picaro`, `check_modifiers`, `rules/classes/__init__.py`, `_mon`, `_revienta`, `test_parry.py`, `test_psi_warrior.py`, `legendary_phase`, `test_magic_resistance.py`, `test_azer.py`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_rune_knight.py`, `test_area.py`, `test_lair.py`, `test_multiattack.py`, `apply_fighter`, `GiantsMightAction`, `test_extra_damage.py`, `apply_eldritch_knight`, `PsiBulwarkAction`, `test_backgrounds.py`, `_ctx`, `test_pack_tactics.py`, `test_sin_subclase_el_dano_no_consulta_ataques_especiales`, `test_world_tree.py`, `AtaqueSustituido`, `CurvingShotAction`, `run_combat`, `test_relentless.py`, `_trait`, `roll_modifiers.py`, `test_undead_fortitude.py`, `Attack`, `test_zealot.py`, `test_superior_invisibility.py`, `test_enlarge.py`, `_escudo_partida`, `ConditionAction`, `test_martial_advantage.py`, `test_battle_master.py`, `ctx_runas`, `random`, `Monster`, `Condition`, `test_regeneration.py`, `_invocada`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.07936507936507936 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `contexto`, `spell_parser.py`, `AttackRange`, `test_checks_escapes.py`, `test_giant.py`, `helpers/__init__.py`, `RogueFeatures`, `_pj`, `test_spells.py`, `_de`, `.alive`, `test_utility.py`, `test_cloud_rune_guards_sin_rng`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `save_modifiers`, `test_samurai.py`, `test_traits.py`, `LegendaryState`, `test_phantom_wails.py`, `test_attach.py`, `test_cavalier.py`, `valid_targets`, `pj_picaro`, `check_modifiers`, `attack_modifiers`, `rules/classes/__init__.py`, `_mon`, `test_mastery.py`, `condition_parser.py`, `test_parry.py`, `test_psi_warrior.py`, `test_magic_resistance.py`, `test_beast.py`, `GiantFeatures`, `test_skills.py`, `test_champion.py`, `UsageKind`, `test_rune_knight.py`, `test_lair.py`, `inflict_damage`, `test_assassin_primera_ronda.py`, `combat/attack.py`, `ActionType`, `PsiBulwarkAction`, `traits/__init__.py`, `_marcado`, `_ctx`, `test_pack_tactics.py`, `_ataque_carga`, `StormHeraldFeatures`, `test_world_tree.py`, `warnings`, `run_combat`, `test_assassin_death_strike.py`, `pick`, `BarbarianFeatures`, `loader.py`, `_guardado`, `dnd_sim/__init__.py`, `roll_modifiers.py`, `Attack`, `psionic_dice_count`, `test_superior_invisibility.py`, `test_enlarge.py`, `WildHeartFeatures`, `ConditionAction`, `test_battle_master.py`, `ctx_runas`, `Monster`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `ARCHITECTURE.md`, `Mastermind (Pícaro, Xanathar's Guide to Everything)`, `AGENTS.md — DnDBalancer / dnd_sim`, `test_checks_escapes.py`, `MultiattackAction`, `test_wild_magic.py`, `tactics.py`, `RogueFeatures`, `_de`, `.alive`, `aplicar_lanzamiento`, `test_utility.py`, `SpellcastingDef`, `test_samurai.py`, `LegendaryState`, `test_cavalier.py`, `valid_targets`, `pj_picaro`, `BeastFeatures`, `Any`, `rules/classes/__init__.py`, `test_mastery.py`, `encounter.py`, `legendary_phase`, `Any`, `GiantFeatures`, `MastermindFeatures`, `test_area.py`, `inflict_damage`, `apply_fighter`, `ActionType`, `PsiBulwarkAction`, `_ctx`, `StormHeraldFeatures`, `test_world_tree.py`, `WildMagicFeatures`, `dnd_sim/__init__.py`, `roll_modifiers.py`, `test_zealot.py`, `WildHeartFeatures`, `ConditionAction`, `test_battle_master.py`, `Monster`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
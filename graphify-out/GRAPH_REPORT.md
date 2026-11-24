# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~268,758 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4959 nodes · 18316 edges · 136 communities (112 shown, 24 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1700 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a55501aa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- spell_parser.py
- test_berserker.py
- save_modifiers
- pj_1
- helpers/__init__.py
- _estado
- run_combat
- test_battle_master.py
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- Any
- test_eldritch_knight.py
- test_magical.py
- Combatant
- test_samurai.py
- test_races.py
- barbarian/__init__.py
- saving_throw
- ActionUsage
- apply_barbarian
- _de
- pick
- test_attach.py
- Trait
- AncestralGuardianFeatures
- psionic_dice_count
- fighter.py
- SpellSlots
- loader.py
- main.py
- test_giant.py
- puntos.py
- GiantsMightAction
- PlayerCharacter
- aplicar_lanzamiento
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- test_psi_warrior.py
- dnd_sim/__init__.py
- WildMagicFeatures
- TelekineticMasterAction
- test_loader_actions.py
- apply_class
- AttackRange
- condition_parser.py
- test_checks_escapes.py
- dorado_datos.py
- BattleragerFeatures
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- argparse
- test_martial_advantage.py
- test_undead_fortitude.py
- Regeneration
- legendary.py
- test_rune_knight.py
- PsiWarriorFeatures
- normalize_skill
- test_extra_damage.py
- multiattack_parser.py
- WildHeartFeatures
- apply_fighter
- _parchea_campo
- abilities_2
- parse_traits
- TODO — DnDBalancer / dnd_sim
- begin_turn
- test_relentless.py
- test_enlarge.py
- test_death.py
- PsiBulwarkAction
- Spellcasting
- encounter.py
- Any
- test_area.py
- test_superior_invisibility.py
- TurnResources
- test_hechizos_pj.py
- json
- GiantFeatures
- test_pack_tactics.py
- BerserkerFeatures
- apply_condition
- .on_turn_start
- debe_usar_utilitaria
- _mon
- attack_roll
- extra_attacks_for
- apply_eldritch_knight
- PJSpellAction
- load_monster
- test_sustituir_ataque.py
- _mode_tag
- _RngMax
- re
- load_class_spell_list
- Attack
- test_zealot.py
- ConditionInstance
- _cobertura
- _RngBajo
- test_traits.py
- Arquitectura de `dnd_sim`
- Condition
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_azer.py
- eldritch_knight_prepared
- dorado.py
- test_multiattack.py
- StateEffect
- __dir__
- roll_modifiers.py
- __getattr__
- roll_d20
- test_skills.py
- test_cavalier.py
- pathlib
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- ConditionAction
- inflict_damage
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 221 edges
5. `AttackRange` - 201 edges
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
- `SIGUIENTE` --references--> `parse_spell()`  [INFERRED]
  TODO.md → dnd_sim/data/spell_parser.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (136 total, 24 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (32): apply_world_tree(), _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia() (+24 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (16): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+8 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.06
Nodes (71): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado() (+63 more)

### Community 3 - "save_modifiers"
Cohesion: 0.24
Nodes (9): save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 4 - "pj_1"
Cohesion: 0.11
Nodes (41): test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_el_aura_del_desierto_hace_dano_de_fuego_al_activarse(), test_el_aura_se_reactiva_con_la_accion_adicional(), test_la_accion_de_aura_no_esta_disponible_sin_enemigos(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), _con_cola(), _con_efecto(), espia() (+33 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "_estado"
Cohesion: 0.50
Nodes (3): _estado(), test_el_estado_legendario_rellena_gasta_y_reinicia(), test_use_probability_medio_se_usa_about_50_por_ciento()

### Community 7 - "run_combat"
Cohesion: 0.13
Nodes (17): run_combat(), _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones() (+9 more)

### Community 8 - "test_battle_master.py"
Cohesion: 0.04
Nodes (120): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+112 more)

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (43): parse_spell(), spell_action(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion() (+35 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.08
Nodes (56): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _load(), _pj(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+48 more)

### Community 11 - "_invocada"
Cohesion: 0.12
Nodes (16): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset() (+8 more)

### Community 12 - "test_utility.py"
Cohesion: 0.22
Nodes (21): ataque_utilitario(), _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción() (+13 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (88): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+80 more)

### Community 14 - "Any"
Cohesion: 0.13
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (39): _sustituir_ataque_por_hechizo(), modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick() (+31 more)

### Community 16 - "test_magical.py"
Cohesion: 0.10
Nodes (21): _tag_modificadores(), SaveAction, _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+13 more)

### Community 17 - "Combatant"
Cohesion: 0.06
Nodes (8): normalize_ability(), normalize_tool(), CombatState, Combatant, CombatantType, ConditionTracker, test_la_marca_de_enfeebling_mitiga_por_ronda(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 18 - "test_samurai.py"
Cohesion: 0.07
Nodes (45): apply_samurai(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "barbarian/__init__.py"
Cohesion: 0.07
Nodes (16): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_wild_magic(), WildSurgeAction, ClassDef (+8 more)

### Community 21 - "saving_throw"
Cohesion: 0.02
Nodes (47): parse_damage_type(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+39 more)

### Community 22 - "ActionUsage"
Cohesion: 0.08
Nodes (26): ActionUsage, UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "_de"
Cohesion: 0.12
Nodes (6): StormAuraAction, _contexto(), _de(), ActionSurgeAction, _rasgo(), _aliados()

### Community 25 - "pick"
Cohesion: 0.03
Nodes (25): pick(), _objetivo_enganche(), _bando_del(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando(), _aliados_en_aura(), _en_aura() (+17 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (29): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _atacar(), _cloaker(), _ctx(), _datos() (+21 more)

### Community 27 - "Trait"
Cohesion: 0.02
Nodes (26): Attach, CallTheHuntBonus, _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, EldritchKnightFeatures (+18 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.16
Nodes (19): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+11 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (34): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+26 more)

### Community 31 - "SpellSlots"
Cohesion: 0.13
Nodes (21): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+13 more)

### Community 32 - "loader.py"
Cohesion: 0.05
Nodes (30): is_area_action(), parse_condition_effects(), parse_range_type(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas() (+22 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "test_giant.py"
Cohesion: 0.10
Nodes (26): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+18 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "GiantsMightAction"
Cohesion: 0.17
Nodes (11): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+3 more)

### Community 37 - "PlayerCharacter"
Cohesion: 0.09
Nodes (25): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+17 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.11
Nodes (17): SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada() (+9 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (23): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+15 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (17): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia() (+9 more)

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (19): ability_mod(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), valid_targets(), ActionType (+11 more)

### Community 44 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (16): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+8 more)

### Community 46 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 47 - "apply_class"
Cohesion: 0.14
Nodes (18): apply_ancestral_guardian(), apply_class(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_world_tree(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_ancestral_equivalente_a_los_apply_suelto() (+10 more)

### Community 48 - "AttackRange"
Cohesion: 0.19
Nodes (16): AttackRange, espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick(), test_divine_fury_funciona_a_distancia() (+8 more)

### Community 49 - "condition_parser.py"
Cohesion: 0.10
Nodes (7): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), _sentence_with(), has_escape_text(), _skills_for()

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (51): parse_escape(), attempt_escapes(), _contar(), EscapeCheck, _queda_accion(), _ataque(), _check_fijo(), _fake() (+43 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (67): apply_beast(), BeastFeatures, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll() (+59 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.11
Nodes (15): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (59): apply_cavalier(), apply_champion(), evaluar_d20(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+51 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 62 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 63 - "Regeneration"
Cohesion: 0.16
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 64 - "legendary.py"
Cohesion: 0.07
Nodes (25): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), lair_phase(), LairAction (+17 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (93): rune_uses(), apply_rune_knight(), test_sin_subclase_no_hay_acciones_de_telekinetic_master(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _ctx(), _escudo_partida(), _EspiaPrueba, _EspiaSalvacion (+85 more)

### Community 67 - "normalize_skill"
Cohesion: 0.09
Nodes (19): Background, _clean(), normalize_skill(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes() (+11 more)

### Community 68 - "test_extra_damage.py"
Cohesion: 0.23
Nodes (17): _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 69 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara()

### Community 71 - "apply_fighter"
Cohesion: 0.05
Nodes (100): apply_fighter(), maestria_de(), _action_surge(), _aliado(), _check_fallada(), _con_estilo(), _ctx(), _ctx_recursos() (+92 more)

### Community 72 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 73 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 74 - "parse_traits"
Cohesion: 0.15
Nodes (10): _entradas(), parse_traits(), _arquero_parry(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), test_el_rasgo_se_parsea_desde_el_srd() (+2 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.17
Nodes (11): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN, Rutina sugerida al abrir sesión (+3 more)

### Community 76 - "begin_turn"
Cohesion: 0.30
Nodes (14): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 77 - "test_relentless.py"
Cohesion: 0.27
Nodes (10): _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless() (+2 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.16
Nodes (20): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice() (+12 more)

### Community 79 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "Spellcasting"
Cohesion: 0.13
Nodes (9): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 82 - "encounter.py"
Cohesion: 0.09
Nodes (16): combat_finished(), living_teams(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno() (+8 more)

### Community 84 - "test_area.py"
Cohesion: 0.21
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 85 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 86 - "TurnResources"
Cohesion: 0.24
Nodes (4): TurnResources, _contexto_de_reaccion(), trigger_reaction(), _ctx()

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+16 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 92 - "apply_condition"
Cohesion: 0.06
Nodes (64): Abilities, apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), RepeatSave, resolve_attack_range() (+56 more)

### Community 94 - "debe_usar_utilitaria"
Cohesion: 0.22
Nodes (5): _agarrando(), _condiciones(), debe_usar_utilitaria(), test_p_medio_usa_utilitaria_a_la_frecuencia_configurada(), test_p_uno_siempre_decide_sin_consumir_rng()

### Community 95 - "_mon"
Cohesion: 0.11
Nodes (30): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+22 more)

### Community 96 - "attack_roll"
Cohesion: 0.23
Nodes (21): _actualizar_distancia(), attack_roll(), ctx_2(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+13 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 100 - "load_monster"
Cohesion: 0.07
Nodes (24): _armor_class_value(), load_monster(), _parse_condition_immunities(), _parse_damage_modifiers(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number() (+16 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 104 - "re"
Cohesion: 0.14
Nodes (14): parse_attach_effects(), _coincide_nombre(), _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok() (+6 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (33): D20Result, RollMode, Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), _spy() (+25 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (73): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, test_crushing_throw_solo_en_arrojadiza_con_fue() (+65 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (29): _avisar_ganchos_de_turno(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 112 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 113 - "Condition"
Cohesion: 0.17
Nodes (28): Condition, attack_modifiers(), _instancias(), ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos() (+20 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "eldritch_knight_prepared"
Cohesion: 0.20
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 124 - "roll_d20"
Cohesion: 0.13
Nodes (3): d20(), roll_d20(), Champion (PHB 2024)

### Community 125 - "test_skills.py"
Cohesion: 0.07
Nodes (31): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+23 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.04
Nodes (84): cavalier_mark_uses(), warding_maneuver_uses(), CavalierMarkAttackAction, consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+76 more)

### Community 127 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 129 - "build_spell_actions"
Cohesion: 0.29
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 137 - "CombatContext"
Cohesion: 0.05
Nodes (19): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), AreaSaveAction, HealAction, _romper_invisibilidad_al_lanzar() (+11 more)

### Community 139 - "ConditionAction"
Cohesion: 0.12
Nodes (9): _check_fields(), _construir(), _error(), load_lair(), ConditionAction, ConditionEffect, test_esquema_invalido(), test_targeting_fuera_de_rango() (+1 more)

### Community 141 - "inflict_damage"
Cohesion: 0.07
Nodes (16): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros() (+8 more)

## Knowledge Gaps
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `spell_parser.py`, `test_berserker.py`, `save_modifiers`, `helpers/__init__.py`, `run_combat`, `test_battle_master.py`, `test_spells.py`, `CombatContext`, `test_legendary.py`, `test_utility.py`, `inflict_damage`, `Monster`, `test_eldritch_knight.py`, `Combatant`, `test_samurai.py`, `saving_throw`, `pick`, `test_attach.py`, `Trait`, `psionic_dice_count`, `SpellSlots`, `loader.py`, `test_giant.py`, `PlayerCharacter`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `TelekineticMasterAction`, `test_loader_actions.py`, `condition_parser.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `legendary.py`, `test_rune_knight.py`, `PsiWarriorFeatures`, `WildHeartFeatures`, `_parchea_campo`, `test_enlarge.py`, `PsiBulwarkAction`, `Spellcasting`, `Any`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `GiantFeatures`, `test_pack_tactics.py`, `BerserkerFeatures`, `apply_condition`, `debe_usar_utilitaria`, `_mon`, `attack_roll`, `load_monster`, `Attack`, `test_traits.py`, `.has`, `roll_modifiers.py`, `test_skills.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09951690821256039 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `spell_parser.py`, `inflict_damage`, `barbarian/__init__.py`, `saving_throw`, `pick`, `AncestralGuardianFeatures`, `loader.py`, `BarbarianFeatures`, `dnd_sim/__init__.py`, `WildMagicFeatures`, `BattleragerFeatures`, `test_beast.py`, `test_condition_immunities.py`, `Regeneration`, `PsiWarriorFeatures`, `WildHeartFeatures`, `parse_traits`, `GiantFeatures`, `BerserkerFeatures`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_traits.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07575757575757576 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_world_tree.py`, `build_spell_actions`, `test_berserker.py`, `pj_1`, `helpers/__init__.py`, `run_combat`, `test_battle_master.py`, `test_spells.py`, `test_legendary.py`, `_invocada`, `test_utility.py`, `test_eldritch_knight.py`, `test_magical.py`, `Combatant`, `test_samurai.py`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `loader.py`, `test_giant.py`, `PlayerCharacter`, `test_magic_resistance.py`, `test_mastery.py`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `TelekineticMasterAction`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `random`, `test_champion.py`, `test_martial_advantage.py`, `test_undead_fortitude.py`, `legendary.py`, `test_rune_knight.py`, `apply_fighter`, `_parchea_campo`, `abilities_2`, `parse_traits`, `test_relentless.py`, `test_enlarge.py`, `test_death.py`, `PsiBulwarkAction`, `test_area.py`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `apply_condition`, `_mon`, `attack_roll`, `load_monster`, `test_sustituir_ataque.py`, `Attack`, `test_zealot.py`, `test_traits.py`, `Arquitectura de `dnd_sim``, `Condition`, `test_azer.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
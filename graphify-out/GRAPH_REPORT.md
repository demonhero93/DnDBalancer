# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~269,159 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4996 nodes · 18452 edges · 131 communities (116 shown, 15 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1722 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `93602b79`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pj_1
- parse_spell
- AttackRange
- test_turn_resistance.py
- test_wild_magic.py
- test_wild_heart.py
- apply_condition
- test_ancestral_guardian.py
- test_beast.py
- test_spells.py
- legendary_phase
- _ctx
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- test_magical.py
- legendary.py
- test_samurai.py
- test_races.py
- _parchea_campo
- combat/attack.py
- ActionUsage
- test_barbarian.py
- BarbarianFeatures
- RuneKnightFeatures
- test_attach.py
- fighter/features.py
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- loader.py
- main.py
- apply_barbarian
- puntos.py
- simulate
- test_loader_actions.py
- test_hechizos_pj.py
- test_magic_resistance.py
- test_mastery.py
- parse_escape
- test_psi_warrior.py
- inflict_damage
- test_undead_fortitude.py
- TelekineticMasterAction
- _de
- dice.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionInstance
- _pj
- test_condition_immunities.py
- random
- test_champion.py
- argparse
- test_martial_advantage.py
- test_arquitectura.py
- roll_modifiers.py
- load_monster
- test_rune_knight.py
- Cavalier (XGE)
- abilities_2
- .alive
- estado.py
- WildHeartFeatures
- apply_fighter
- CombatState
- test_extra_damage.py
- BeastFeatures
- SpellcastingDef
- PlayerCharacter
- AreaSaveAction
- test_enlarge.py
- _estado
- PsiBulwarkAction
- Spellcasting
- test_backgrounds.py
- saving_throw
- test_area.py
- pj_3
- preparar_hechizos
- json
- test_pack_tactics.py
- test_conditions.py
- attack_roll
- _mon
- test_parry.py
- extra_attacks_for
- classes/base.py
- aplicar_lanzamiento
- test_sustituir_ataque.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- Combatant
- pick
- _RngBajo
- test_traits.py
- Paquetes con fachada
- Condition
- apply_class
- test_azer.py
- dorado.py
- test_multiattack.py
- Monster
- capas.py
- GiantsMightAction
- Puntos de extensión de dnd_sim
- test_cavalier.py
- pathlib
- ArcaneArcherFeatures
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- WildMagicFeatures
- test_el_proyectil_magico_dana_completo_al_ghost
- dnd_sim/__init__.py
- test_fighter.py
- run_combat
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 286 edges
2. `Condition` - 251 edges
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
- `SIGUIENTE` --references--> `parse_condition_effects()`  [INFERRED]
  TODO.md → dnd_sim/data/condition_parser.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (131 total, 15 thin omitted)

### Community 0 - "pj_1"
Cohesion: 0.07
Nodes (57): apply_world_tree(), WorldTreeFeatures, test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), test_la_misma_semilla_elige_el_mismo_elemental(), _aliado(), _decision() (+49 more)

### Community 1 - "parse_spell"
Cohesion: 0.08
Nodes (28): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+20 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (49): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista(), _presencia_ctx() (+41 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.11
Nodes (27): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+19 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.13
Nodes (36): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+28 more)

### Community 6 - "apply_condition"
Cohesion: 0.10
Nodes (30): Abilities, _apply_condition_riders(), apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), RepeatSave (+22 more)

### Community 7 - "test_ancestral_guardian.py"
Cohesion: 0.08
Nodes (34): AncestralGuardianFeatures, apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado() (+26 more)

### Community 8 - "test_beast.py"
Cohesion: 0.13
Nodes (27): WeaponAttackAction, _espiar_attack_roll(), spy(), _monstruo(), _pj_con_cola(), _pj_con_garras(), _pj_fiereza(), test_alma_bestial_flag_magical_existe() (+19 more)

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (46): TurnResources, spell_action(), ctx_3(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting() (+38 more)

### Community 10 - "legendary_phase"
Cohesion: 0.13
Nodes (28): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_convierte_fallos_automaticos() (+20 more)

### Community 11 - "_ctx"
Cohesion: 0.07
Nodes (27): RuneInvokeAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (28): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), _ctx(), _mon() (+20 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (25): _data(), _dragon_con_ala_legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_el_ala_que_mezcla_movimiento_avisa(), test_el_cantrip_del_lich_se_omite_con_aviso(), test_el_cli_tiene_las_opciones_legendarias() (+17 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (100): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+92 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (57): eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), Eldritch Knight (PHB 2024), _ek(), _lista() (+49 more)

### Community 16 - "test_magical.py"
Cohesion: 0.08
Nodes (23): apply_beast(), FormOfTheBeast, _habilitar_armas_naturales(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+15 more)

### Community 17 - "legendary.py"
Cohesion: 0.12
Nodes (11): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), LegendaryAction (+3 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (32): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+24 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_race(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.07
Nodes (22): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo(), daño_base_arma() (+14 more)

### Community 22 - "ActionUsage"
Cohesion: 0.07
Nodes (13): _armas_melee_de(), BerserkerFeatures, remove_condition(), ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga() (+5 more)

### Community 23 - "test_barbarian.py"
Cohesion: 0.08
Nodes (47): CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+39 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, RageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 26 - "test_attach.py"
Cohesion: 0.13
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos(), _enganche() (+20 more)

### Community 27 - "fighter/features.py"
Cohesion: 0.03
Nodes (18): __dir__(), __getattr__(), ActionSurgeAction, SecondWindAction, _en_5_pies(), _es_aliado(), FighterFeatures, _rasgo() (+10 more)

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (16): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+8 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (37): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+29 more)

### Community 31 - "SpellSlots"
Cohesion: 0.15
Nodes (19): SpellSlots, construir_acciones(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error() (+11 more)

### Community 32 - "loader.py"
Cohesion: 0.03
Nodes (62): normalize_ability(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects() (+54 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "apply_barbarian"
Cohesion: 0.07
Nodes (28): apply_barbarian(), apply_giant(), GiantFeatures, MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion() (+20 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "simulate"
Cohesion: 0.19
Nodes (8): _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), test_reproducibilidad_con_leyendas_y_resistencia(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano()

### Community 37 - "test_loader_actions.py"
Cohesion: 0.13
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 38 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (16): spell_slots_for(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+8 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (24): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "parse_escape"
Cohesion: 0.18
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 42 - "test_psi_warrior.py"
Cohesion: 0.13
Nodes (14): _guardado(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+6 more)

### Community 43 - "inflict_damage"
Cohesion: 0.05
Nodes (18): DamageType, parse_damage_type(), NaturalWeapon, _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage() (+10 more)

### Community 44 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_de"
Cohesion: 0.05
Nodes (16): apply_storm_herald(), StormAuraAction, _con_beneficio(), _en_5_pies(), apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados() (+8 more)

### Community 47 - "dice.py"
Cohesion: 0.21
Nodes (5): d20(), roll_d20(), _extract(), first_target_policy(), random_policy()

### Community 48 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 49 - "test_skills.py"
Cohesion: 0.06
Nodes (35): _clean(), normalize_skill(), skill_ability(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+27 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (50): ability_check(), attempt_escapes(), _contar(), EscapeCheck, resolve_attack_range(), begin_turn(), _prueba(), _ataque() (+42 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 53 - "_pj"
Cohesion: 0.16
Nodes (38): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _forma(), _pj(), test_al_terminar_la_furia_quita_forma_y_arma() (+30 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.09
Nodes (15): ConditionAction, ConditionEffect, _ghoul(), _InmuneMientrasActivo, _pj(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 57 - "random"
Cohesion: 0.07
Nodes (51): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (59): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), evaluar_d20(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+51 more)

### Community 60 - "argparse"
Cohesion: 0.16
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 62 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 63 - "roll_modifiers.py"
Cohesion: 0.17
Nodes (5): _condiciones(), _hooks(), _instancias(), modificar_prueba(), _modificar_tirada()

### Community 64 - "load_monster"
Cohesion: 0.06
Nodes (37): load_lair(), _build_legendary(), load_monster(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _dragon() (+29 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+24 more)

### Community 66 - "Cavalier (XGE)"
Cohesion: 0.20
Nodes (6): _bando_del(), _defensa_del_bando(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando(), Cavalier (XGE)

### Community 67 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 68 - ".alive"
Cohesion: 0.10
Nodes (4): _objetivos_impel(), _aliados_heridos(), _en_10_pies(), cobertura_bulwark_activa()

### Community 69 - "estado.py"
Cohesion: 0.43
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _hostil(), WildHeartFeatures, test_apply_class_registra_wild_heart()

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (34): second_wind_uses(), apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+26 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 75 - "SpellcastingDef"
Cohesion: 0.11
Nodes (13): SpellcastingDef, CombatResult, SubclassDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora (+5 more)

### Community 76 - "PlayerCharacter"
Cohesion: 0.11
Nodes (29): PlayerCharacter, _guerrero_y_ogro(), _target(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros(), test_invalid_damage_type_raises() (+21 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.13
Nodes (24): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "_estado"
Cohesion: 0.50
Nodes (3): _estado(), test_el_estado_legendario_rellena_gasta_y_reinicia(), test_use_probability_medio_se_usa_about_50_por_ciento()

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 81 - "Spellcasting"
Cohesion: 0.14
Nodes (8): parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_el_upcast_reescala_el_dano_y_la_curacion(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.10
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 83 - "saving_throw"
Cohesion: 0.04
Nodes (38): roll_dice(), log_line(), _log_target(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+30 more)

### Community 84 - "test_area.py"
Cohesion: 0.16
Nodes (25): _check_fields(), _construir(), _error(), AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx() (+17 more)

### Community 86 - "pj_3"
Cohesion: 0.09
Nodes (26): rune_uses(), apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error() (+18 more)

### Community 87 - "preparar_hechizos"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.08
Nodes (21): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), get_trait(), MonsterNotFoundError, NetworkError (+13 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.08
Nodes (37): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+29 more)

### Community 93 - "attack_roll"
Cohesion: 0.08
Nodes (32): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige() (+24 more)

### Community 95 - "_mon"
Cohesion: 0.11
Nodes (32): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+24 more)

### Community 96 - "test_parry.py"
Cohesion: 0.08
Nodes (49): _entradas(), parse_traits(), remove_invisibility_on_action(), ctx_2(), pj_7(), _arquero_parry(), _ataque(), _datos() (+41 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "classes/base.py"
Cohesion: 0.22
Nodes (5): ClassDef, normalize_class_name(), _params_de(), register_class(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 99 - "aplicar_lanzamiento"
Cohesion: 0.20
Nodes (6): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), Fighter: pendientes reales

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 104 - "verificar.py"
Cohesion: 0.36
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.06
Nodes (58): D20Result, RollMode, Attack, fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado() (+50 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (64): rage_damage(), WarriorHealAction, SaveResult, test_crushing_throw_solo_en_arrojadiza_con_fue(), falla(), espia(), stub(), stub() (+56 more)

### Community 109 - "pick"
Cohesion: 0.05
Nodes (10): pick(), sample(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (32): _avisar_ganchos_de_turno(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion (+24 more)

### Community 112 - "Paquetes con fachada"
Cohesion: 0.12
Nodes (8): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Paquetes con fachada, Reglas de dependencia

### Community 113 - "Condition"
Cohesion: 0.18
Nodes (25): Condition, attack_modifiers(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 114 - "apply_class"
Cohesion: 0.09
Nodes (25): apply_class(), test_registro_de_subclase_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_registro_de_subclase_cavalier_requiere_nivel_3(), _trait(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate() (+17 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (85): Monster, apply_arcane_archer(), _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _pj() (+77 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 123 - "GiantsMightAction"
Cohesion: 0.13
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 124 - "Puntos de extensión de dnd_sim"
Cohesion: 0.06
Nodes (10): CallTheHuntBonus, _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente(), _es_radiante(), _guardar_salvacion(), Regeneration, Relentless (+2 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (80): consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier(), _defiende() (+72 more)

### Community 127 - "pathlib"
Cohesion: 0.38
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (5): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, CurvingShotAction, _otros_enemigos()

### Community 129 - "build_spell_actions"
Cohesion: 0.29
Nodes (7): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.03
Nodes (13): StateEffect, Trait, DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, aliados_capaces(), BloodFrenzy (+5 more)

### Community 136 - "test_el_proyectil_magico_dana_completo_al_ghost"
Cohesion: 0.47
Nodes (5): _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico()

### Community 137 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (34): ability_mod(), proficiency_bonus(), _objetivo_enganche(), valid_targets(), _pasada(), ActionType, actor_is_alive(), AttackAction (+26 more)

### Community 138 - "test_fighter.py"
Cohesion: 0.12
Nodes (44): _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _save_fallada(), _saving_nueva(), _second_wind() (+36 more)

### Community 141 - "run_combat"
Cohesion: 0.07
Nodes (28): combat_finished(), living_teams(), _invoke_policy(), run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno() (+20 more)

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `pj_1`, `parse_spell`, `AttackRange`, `ArcaneArcherFeatures`, `Trait`, `test_wild_heart.py`, `apply_condition`, `test_beast.py`, `dnd_sim/__init__.py`, `test_spells.py`, `_ctx`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `_parchea_campo`, `combat/attack.py`, `ActionUsage`, `BarbarianFeatures`, `RuneKnightFeatures`, `test_attach.py`, `fighter/features.py`, `psionic_dice_count`, `SpellSlots`, `loader.py`, `apply_barbarian`, `test_loader_actions.py`, `test_hechizos_pj.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_psi_warrior.py`, `inflict_damage`, `TelekineticMasterAction`, `_de`, `test_skills.py`, `test_checks_escapes.py`, `ConditionInstance`, `test_condition_immunities.py`, `test_champion.py`, `roll_modifiers.py`, `load_monster`, `test_rune_knight.py`, `.alive`, `WildHeartFeatures`, `PlayerCharacter`, `test_enlarge.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `saving_throw`, `test_pack_tactics.py`, `test_conditions.py`, `attack_roll`, `_mon`, `test_parry.py`, `Attack`, `Combatant`, `pick`, `test_traits.py`, `Monster`, `Puntos de extensión de dnd_sim`, `test_cavalier.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `pj_1` be split into smaller, more focused modules?**
  _Cohesion score 0.07142857142857142 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `pj_1`, `build_spell_actions`, `AttackRange`, `test_wild_magic.py`, `test_wild_heart.py`, `apply_condition`, `test_ancestral_guardian.py`, `test_beast.py`, `dnd_sim/__init__.py`, `test_fighter.py`, `_ctx`, `test_utility.py`, `run_combat`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_legendary.py`, `test_magical.py`, `test_samurai.py`, `_parchea_campo`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `SpellSlots`, `loader.py`, `apply_barbarian`, `test_hechizos_pj.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `TelekineticMasterAction`, `test_spells.py`, `test_checks_escapes.py`, `test_condition_immunities.py`, `random`, `test_champion.py`, `test_martial_advantage.py`, `load_monster`, `test_rune_knight.py`, `abilities_2`, `apply_fighter`, `PlayerCharacter`, `test_enlarge.py`, `PsiBulwarkAction`, `test_area.py`, `test_pack_tactics.py`, `test_conditions.py`, `attack_roll`, `_mon`, `test_parry.py`, `test_sustituir_ataque.py`, `Attack`, `test_zealot.py`, `Combatant`, `test_traits.py`, `Paquetes con fachada`, `Condition`, `test_azer.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 175 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 175 INFERRED edges - model-reasoned connections that need verification._
- **Should `parse_spell` be split into smaller, more focused modules?**
  _Cohesion score 0.08418367346938775 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `pj_1`, `AttackRange`, `test_wild_magic.py`, `test_wild_heart.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_ancestral_guardian.py`, `test_beast.py`, `dnd_sim/__init__.py`, `test_spells.py`, `test_fighter.py`, `legendary_phase`, `run_combat`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_legendary.py`, `test_utility.py`, `test_samurai.py`, `test_magical.py`, `_parchea_campo`, `combat/attack.py`, `ActionUsage`, `test_barbarian.py`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `apply_condition`, `loader.py`, `main.py`, `apply_barbarian`, `simulate`, `test_hechizos_pj.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_psi_warrior.py`, `inflict_damage`, `test_undead_fortitude.py`, `_con_estilo`, `test_checks_escapes.py`, `_pj`, `random`, `test_champion.py`, `load_monster`, `test_rune_knight.py`, `abilities_2`, `apply_fighter`, `test_extra_damage.py`, `PlayerCharacter`, `AreaSaveAction`, `test_enlarge.py`, `test_area.py`, `pj_3`, `test_pack_tactics.py`, `test_conditions.py`, `attack_roll`, `_mon`, `test_parry.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `Combatant`, `test_traits.py`, `Condition`, `apply_class`, `test_azer.py`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
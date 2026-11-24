# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~270,329 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5027 nodes · 18544 edges · 161 communities (118 shown, 43 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1743 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `64c35b3b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pick
- spell_parser.py
- test_berserker.py
- apply_condition
- test_wild_magic.py
- helpers/__init__.py
- test_ancestral_guardian.py
- .alive
- test_martial_advantage.py
- test_spells.py
- barbarian/__init__.py
- abilities_2
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- legendary_phase
- AncestralGuardianFeatures
- attack_roll
- test_races.py
- _parchea_campo
- combat/attack.py
- LegendaryState
- apply_barbarian
- BarbarianFeatures
- WildMagicFeatures
- test_attach.py
- Combatant
- _npc
- psionic_dice_count
- fighter.py
- SpellSlots
- condition_parser.py
- main.py
- AttackRange
- puntos.py
- ActionUsage
- test_loader_actions.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- apply_damage_modifiers
- GiantFeatures
- StormHeraldFeatures
- ability_check
- TelekineticMasterAction
- _de
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionTracker
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- argparse
- test_arquitectura.py
- BerserkerFeatures
- Spellcasting
- test_lair.py
- test_rune_knight.py
- IntimidatingPresenceAction
- run_combat
- test_world_tree.py
- estado.py
- WildHeartFeatures
- apply_fighter
- .spend
- test_extra_damage.py
- load_monster
- aplicar_lanzamiento
- simulate
- test_psi_warrior.py
- inflict_damage
- SpellcastingDef
- PsiBulwarkAction
- classes/base.py
- test_backgrounds.py
- ActionType
- test_area.py
- RuneKnightFeatures
- Regeneration
- test_hechizos_pj.py
- api_client.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- PlayerCharacter
- test_conditions.py
- _escudo_partida
- Samurai (XGE)
- _mon
- test_parry.py
- extra_attacks_for
- consumir_marcas
- TODO — DnDBalancer / dnd_sim
- DamageTransfer
- test_sustituir_ataque.py
- Any
- verificar.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- saving_throw
- test_loader.py
- rules/classes/__init__.py
- test_traits.py
- ARCHITECTURE.md
- Condition
- apply_class
- intentar_desenganche
- dnd_sim/__init__.py
- _atacante
- test_multiattack.py
- Monster
- capas.py
- test_cavalier.py
- pathlib
- ArcaneArcherFeatures
- AGENTS.md — DnDBalancer / dnd_sim
- test_azer.py
- _ctx_recursos
- TurnResources
- _trait
- test_magical.py
- _RngSiFalla
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _RngBajo
- _RngNo
- _RngSinLlamadas
- .extra_attack_damage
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
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `SIGUIENTE` --references--> `inflict_damage()`  [INFERRED]
  TODO.md → dnd_sim/rules/damage.py

## Import Cycles
- None detected.

## Communities (161 total, 43 thin omitted)

### Community 0 - "pick"
Cohesion: 0.05
Nodes (12): pick(), _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, PsiWarriorFeatures (+4 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.14
Nodes (36): _golpe_sin_armas(), _berserker(), _ctx(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones() (+28 more)

### Community 3 - "apply_condition"
Cohesion: 0.12
Nodes (29): Abilities, apply_condition(), end_turn(), _label(), RepeatSave, ctx_5(), _pj(), test_can_act_y_can_react() (+21 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (36): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla() (+28 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (36): parse_damage_type(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_class_registra_wild_heart(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+28 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 7 - ".alive"
Cohesion: 0.07
Nodes (9): _preparar_tirada(), _renunciar_ventaja(), _aliados_heridos(), _en_10_pies(), _es_aliado_vivo(), _es_aliado(), _armas_melee_de(), CavalierFeatures (+1 more)

### Community 8 - "test_martial_advantage.py"
Cohesion: 0.12
Nodes (27): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+19 more)

### Community 9 - "test_spells.py"
Cohesion: 0.08
Nodes (52): build_spell_actions(), parse_spell(), spell_action(), apply_concentration(), _desde_fixture(), _monstruo_lanzador(), _npc(), _pj() (+44 more)

### Community 10 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (11): NaturalWeapon, StormAuraAction, apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures (+3 more)

### Community 11 - "abilities_2"
Cohesion: 0.14
Nodes (23): ability_check_bonus(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), _d20_fijo(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia() (+15 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (29): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), _ctx() (+21 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.08
Nodes (33): _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_el_ala_que_mezcla_movimiento_avisa() (+25 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (119): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+111 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (54): eldritch_knight_prepared(), apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _pj(), _RngEspia (+46 more)

### Community 16 - "legendary_phase"
Cohesion: 0.14
Nodes (25): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_convierte_fallos_automaticos() (+17 more)

### Community 18 - "attack_roll"
Cohesion: 0.10
Nodes (35): attack_roll(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+27 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.07
Nodes (29): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _apply_condition_riders(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+21 more)

### Community 22 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (49): apply_barbarian(), ExtendRageAction, CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia() (+41 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - "WildMagicFeatures"
Cohesion: 0.13
Nodes (6): _cd(), _en_30_pies(), _enemigos(), _sombra(), WildMagicFeatures, test_apply_class_registra_wild_magic()

### Community 26 - "test_attach.py"
Cohesion: 0.18
Nodes (25): _atacar(), _cloaker(), _ctx(), _datos(), _enganche(), _pj(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega(), test_damage_transfer_no_aplica_sin_enganche() (+17 more)

### Community 27 - "Combatant"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 28 - "_npc"
Cohesion: 0.15
Nodes (10): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_daño_no_deja_los_pv_por_debajo_de_cero(), test_el_daño_que_supera_la_vida_lo_marca_muerto_al_instante() (+2 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (26): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+18 more)

### Community 31 - "SpellSlots"
Cohesion: 0.23
Nodes (18): SpellSlots, construir_acciones(), _caster(), _enemigo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+10 more)

### Community 32 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "AttackRange"
Cohesion: 0.10
Nodes (45): AttackRange, apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant() (+37 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.13
Nodes (12): ActionUsage, UsageKind, _FixedRandom, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos() (+4 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (24): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.17
Nodes (24): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+16 more)

### Community 41 - "apply_damage_modifiers"
Cohesion: 0.15
Nodes (17): _tag_modificadores(), apply_damage_modifiers(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero() (+9 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "ability_check"
Cohesion: 0.10
Nodes (16): _clean(), normalize_skill(), skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+8 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_de"
Cohesion: 0.10
Nodes (7): _contexto(), _de(), _rasgo(), _otros_enemigos(), FeintingAttackAction, _armas_de(), _telekinetic_master_vigente()

### Community 47 - "loader.py"
Cohesion: 0.03
Nodes (63): normalize_ability(), parse_attach_effects(), parse_range_type(), _check_fields(), _construir(), _error(), load_lair(), _coincide_nombre() (+55 more)

### Community 48 - "_con_estilo"
Cohesion: 0.16
Nodes (18): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+10 more)

### Community 49 - "test_skills.py"
Cohesion: 0.08
Nodes (23): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad() (+15 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): attempt_escapes(), EscapeCheck, _ataque(), _check_fijo(), _fake(), _ctx(), _data(), _duelo() (+39 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.18
Nodes (15): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+7 more)

### Community 53 - "test_beast.py"
Cohesion: 0.05
Nodes (71): WeaponAttackAction, apply_beast(), BeastFeatures, CallTheHuntBonus, FormOfTheBeast, _habilitar_armas_naturales(), _abilities(), _barb() (+63 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.09
Nodes (16): ConditionAction, _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 57 - "random"
Cohesion: 0.07
Nodes (52): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque() (+44 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (53): evaluar_d20(), umbral_critico(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), _champion(), _fighter(), _parchea_d20(), _rally() (+45 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 63 - "Spellcasting"
Cohesion: 0.18
Nodes (6): parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 64 - "test_lair.py"
Cohesion: 0.10
Nodes (20): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+12 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (105): giants_might_uses(), rune_uses(), runes_known_count(), RollMode, GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm() (+97 more)

### Community 66 - "IntimidatingPresenceAction"
Cohesion: 0.16
Nodes (13): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14(), test_presencia_sin_rng_no_paga() (+5 more)

### Community 67 - "run_combat"
Cohesion: 0.16
Nodes (14): run_combat(), _summarize_damage(), _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga() (+6 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.09
Nodes (35): apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion() (+27 more)

### Community 69 - "estado.py"
Cohesion: 0.43
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara()

### Community 71 - "apply_fighter"
Cohesion: 0.11
Nodes (35): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+27 more)

### Community 72 - ".spend"
Cohesion: 0.28
Nodes (3): test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "load_monster"
Cohesion: 0.06
Nodes (50): load_monster(), _entradas(), parse_traits(), remove_invisibility_on_action(), ctx_2(), pj_7(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_el_ogre_no_carga_hechizos() (+42 more)

### Community 75 - "aplicar_lanzamiento"
Cohesion: 0.21
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 76 - "simulate"
Cohesion: 0.10
Nodes (15): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias() (+7 more)

### Community 77 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (12): _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+4 more)

### Community 78 - "inflict_damage"
Cohesion: 0.15
Nodes (10): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _notify_damage_dealt(), _notify_damage_taken(), _proteccion_psionica() (+2 more)

### Community 79 - "SpellcastingDef"
Cohesion: 0.15
Nodes (7): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.12
Nodes (20): bulwark_targets(), CombatState, _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), _bulwark() (+12 more)

### Community 81 - "classes/base.py"
Cohesion: 0.17
Nodes (7): ClassDef, normalize_class_name(), _params_de(), register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (15): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "ActionType"
Cohesion: 0.04
Nodes (29): __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), log_line(), proficiency_bonus(), ActionType (+21 more)

### Community 84 - "test_area.py"
Cohesion: 0.15
Nodes (25): sample(), AreaTargeting, select_area_targets(), _furia_de(), _default_targeting(), _muestrear(), _area_action(), _ctx() (+17 more)

### Community 85 - "RuneKnightFeatures"
Cohesion: 0.08
Nodes (4): giants_might_die_sides(), RuneKnightFeatures, Rune Knight (TCE), test_tabla_giants_might_die_sides_por_nivel()

### Community 86 - "Regeneration"
Cohesion: 0.17
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.16
Nodes (18): hechizo_soportado(), preparar_hechizos(), _legal(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+10 more)

### Community 88 - "api_client.py"
Cohesion: 0.12
Nodes (11): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells() (+3 more)

### Community 91 - "PlayerCharacter"
Cohesion: 0.21
Nodes (17): PlayerCharacter, begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+9 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.08
Nodes (35): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+27 more)

### Community 93 - "_escudo_partida"
Cohesion: 0.13
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 94 - "Samurai (XGE)"
Cohesion: 0.15
Nodes (7): fighting_spirit_temp_hp(), fighting_spirit_uses(), _procesar_turnos_extra(), _mark_dead_if_down(), Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel(), test_tabla_fighting_spirit_uses_por_nivel()

### Community 95 - "_mon"
Cohesion: 0.10
Nodes (34): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+26 more)

### Community 96 - "test_parry.py"
Cohesion: 0.24
Nodes (20): _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+12 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "consumir_marcas"
Cohesion: 0.33
Nodes (7): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador()

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.15
Nodes (12): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+4 more)

### Community 100 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.15
Nodes (11): _sustituir_ataque(), AtaqueSustituido, test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota (+3 more)

### Community 102 - "Any"
Cohesion: 0.17
Nodes (6): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), _presupuesto()

### Community 104 - "verificar.py"
Cohesion: 0.32
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "Attack"
Cohesion: 0.10
Nodes (29): D20Result, Attack, fijar(), espia(), espia(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+21 more)

### Community 107 - "saving_throw"
Cohesion: 0.06
Nodes (66): rage_damage(), _con_resistencia_legendaria(), SaveResult, saving_throw(), falla(), espia(), stub(), stub() (+58 more)

### Community 108 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 109 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (21): DamageType, _en_5_pies(), FighterFeatures, apply_champion(), ChampionFeatures, EldritchKnightFeatures, apply_psi_warrior(), apply_samurai() (+13 more)

### Community 111 - "test_traits.py"
Cohesion: 0.05
Nodes (48): _avisar_ganchos_de_turno(), attack_modifiers(), check_modifiers(), cobertura_bulwark_activa(), _condiciones(), _hooks(), _instancias(), _mods_atacante() (+40 more)

### Community 113 - "Condition"
Cohesion: 0.09
Nodes (50): doblar_dados(), Condition, _is_petrified(), ctx_3(), _accion(), _ataque(), _datos(), _duergar() (+42 more)

### Community 114 - "apply_class"
Cohesion: 0.14
Nodes (18): apply_class(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_subclase_de_fighter_inexistente_da_value_error(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), _trait(), test_apply_class_ancestral_equivalente_a_los_apply_suelto() (+10 more)

### Community 115 - "intentar_desenganche"
Cohesion: 0.24
Nodes (4): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por()

### Community 116 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (35): ability_mod(), normalize_tool(), combat_finished(), living_teams(), _objetivo_enganche(), resolve_roll_mode(), CombatResult, _invoke_policy() (+27 more)

### Community 117 - "_atacante"
Cohesion: 0.29
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

### Community 118 - "test_multiattack.py"
Cohesion: 0.15
Nodes (14): MultiattackAction, _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (86): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+78 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 126 - "test_cavalier.py"
Cohesion: 0.04
Nodes (90): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+82 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "test_azer.py"
Cohesion: 0.06
Nodes (26): HeatedBody, Parry, TurnResistance, aliados_capaces(), _condicion_posicional(), MartialAdvantage, PackTactics, SuperiorInvisibility (+18 more)

### Community 133 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 137 - "TurnResources"
Cohesion: 0.04
Nodes (29): valid_targets(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), TurnResources (+21 more)

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (38): _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+30 more)

### Community 141 - "test_magical.py"
Cohesion: 0.11
Nodes (20): _cache_data(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_proyectil_magico_dana_completo_al_ghost() (+12 more)

## Knowledge Gaps
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `ArcaneArcherFeatures`, `spell_parser.py`, `pick`, `apply_condition`, `test_azer.py`, `test_berserker.py`, `helpers/__init__.py`, `.alive`, `test_martial_advantage.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `attack_roll`, `_parchea_campo`, `combat/attack.py`, `LegendaryState`, `BarbarianFeatures`, `test_attach.py`, `Combatant`, `psionic_dice_count`, `SpellSlots`, `condition_parser.py`, `AttackRange`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `apply_damage_modifiers`, `GiantFeatures`, `StormHeraldFeatures`, `ability_check`, `TelekineticMasterAction`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionTracker`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `test_lair.py`, `test_rune_knight.py`, `IntimidatingPresenceAction`, `test_world_tree.py`, `WildHeartFeatures`, `load_monster`, `test_psi_warrior.py`, `PsiBulwarkAction`, `ActionType`, `RuneKnightFeatures`, `test_hechizos_pj.py`, `test_conditions.py`, `_mon`, `test_parry.py`, `DamageTransfer`, `Attack`, `rules/classes/__init__.py`, `test_traits.py`, `intentar_desenganche`, `dnd_sim/__init__.py`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.04750512645249488 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_berserker.py`, `apply_condition`, `test_wild_magic.py`, `helpers/__init__.py`, `test_ancestral_guardian.py`, `test_azer.py`, `test_martial_advantage.py`, `test_spells.py`, `_trait`, `abilities_2`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_magical.py`, `attack_roll`, `_parchea_campo`, `LegendaryState`, `test_attach.py`, `Combatant`, `_npc`, `psionic_dice_count`, `SpellSlots`, `AttackRange`, `test_magic_resistance.py`, `test_mastery.py`, `apply_damage_modifiers`, `TelekineticMasterAction`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `random`, `test_champion.py`, `test_lair.py`, `test_rune_knight.py`, `test_world_tree.py`, `apply_fighter`, `load_monster`, `test_psi_warrior.py`, `PsiBulwarkAction`, `test_area.py`, `test_hechizos_pj.py`, `test_conditions.py`, `_escudo_partida`, `_mon`, `test_parry.py`, `consumir_marcas`, `test_sustituir_ataque.py`, `Attack`, `saving_throw`, `rules/classes/__init__.py`, `test_traits.py`, `Condition`, `dnd_sim/__init__.py`, `_atacante`, `test_cavalier.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `ActionType` to `ArcaneArcherFeatures`, `pick`, `.after_failed_save`, `test_azer.py`, `.modify_check_modifiers`, `.after_failed_check`, `.alive`, `.blocks_condition`, `.on_turn_start`, `barbarian/__init__.py`, `.on_turn_end`, `.on_any_turn_start`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `.extra_actions`, `AncestralGuardianFeatures`, `.defensive_ac_bonus`, `.defensa_ante_ataque`, `.grant_attack_modifiers`, `combat/attack.py`, `.after_being_hit`, `.after_damage_taken`, `BarbarianFeatures`, `WildMagicFeatures`, `.after_dealing_hit`, `.modify_incoming_damage`, `GiantFeatures`, `StormHeraldFeatures`, `loader.py`, `test_beast.py`, `test_condition_immunities.py`, `random`, `BerserkerFeatures`, `test_world_tree.py`, `WildHeartFeatures`, `load_monster`, `RuneKnightFeatures`, `Regeneration`, `Any`, `DamageTransfer`, `test_sustituir_ataque.py`, `.on_rage_start`, `rules/classes/__init__.py`, `.on_rage_end`, `test_traits.py`, `dnd_sim/__init__.py`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `.grant_save_modifiers`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
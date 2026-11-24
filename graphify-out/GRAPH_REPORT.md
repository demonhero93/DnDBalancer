# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 288 files · ~271,162 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5053 nodes · 18618 edges · 153 communities (127 shown, 26 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1763 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `282d169b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- test_berserker.py
- test_conditions.py
- test_wild_magic.py
- helpers/__init__.py
- test_ancestral_guardian.py
- pick
- test_martial_advantage.py
- test_spells.py
- _atacado
- abilities_2
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- RollMode
- AncestralGuardianFeatures
- test_samurai.py
- test_races.py
- _parchea_campo
- combat/attack.py
- attack_damage.py
- apply_barbarian
- apply_condition
- WildMagicFeatures
- test_attach.py
- hooks
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- pj_1
- puntos.py
- run_combat
- test_loader_actions.py
- classes/base.py
- test_magic_resistance.py
- test_mastery.py
- PlayerCharacter
- condition_parser.py
- StormHeraldFeatures
- Combatant
- test_psi_warrior.py
- BarbarianFeatures
- loader.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionTracker
- test_beast.py
- Abilities
- test_battlerager.py
- Attack
- argparse
- test_arquitectura.py
- BerserkerFeatures
- pj_3
- test_lair.py
- attack_roll
- legendary_parser.py
- pj_2
- test_world_tree.py
- ability_check
- WildHeartFeatures
- apply_fighter
- test_enlarge.py
- test_extra_damage.py
- test_superior_invisibility.py
- test_pack_tactics.py
- simulate
- barbarian/__init__.py
- random
- FighterFeatures
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- inflict_damage
- test_area.py
- encounter.py
- test_parry.py
- test_hechizos_pj.py
- json
- warnings
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- begin_turn
- dorado.py
- consumir_marcas
- SamuraiFeatures
- _mon
- eldritch_knight_prepared
- extra_attacks_for
- _de
- aplicar_lanzamiento
- _carga
- test_sustituir_ataque.py
- _bajo_ataque
- test_azer.py
- verificar.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- D20Result
- test_zealot.py
- load_monster
- AttackRange
- apply_eldritch_knight
- test_traits.py
- _revienta
- Condition
- apply_class
- IntimidatingPresenceAction
- apply_arcane_archer
- ARCHITECTURE.md
- test_multiattack.py
- Monster
- capas.py
- test_loader.py
- Any
- test_undead_fortitude.py
- BattleragerFeatures
- test_cavalier.py
- pathlib
- valid_targets
- AreaSaveAction
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- test_relentless.py
- .on_turn_start
- Psi Warrior (PHB 2024)
- attempt_escapes
- roll_modifiers.py
- dnd_sim/__init__.py
- _trait
- ConditionAction
- _mode_tag
- TurnResources
- _RngMax
- action_surge_uses
- indomitable_uses
- __dir__
- __getattr__
- _nuevo_ataque
- _ctx_recursos
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 290 edges
2. `Condition` - 253 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 207 edges
5. `AttackRange` - 202 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 168 edges
9. `Abilities` - 157 edges
10. `RollMode` - 148 edges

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

## Communities (153 total, 26 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (12): _armas_propias(), BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _es_radiante(), _guardar_salvacion(), Regeneration (+4 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.15
Nodes (34): _berserker(), _ctx(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "test_conditions.py"
Cohesion: 0.10
Nodes (30): end_turn(), RepeatSave, _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), _pj(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente() (+22 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (38): test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_el_aura_del_desierto_hace_dano_de_fuego_al_activarse(), test_el_aura_se_reactiva_con_la_accion_adicional(), test_la_accion_de_aura_no_esta_disponible_sin_enemigos(), _con_cola(), _con_efecto(), espia(), _furia() (+30 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 7 - "pick"
Cohesion: 0.04
Nodes (32): pick(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies() (+24 more)

### Community 8 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 9 - "test_spells.py"
Cohesion: 0.06
Nodes (65): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, apply_concentration(), test_el_hechizo_enlarge_es_un_estado_self(), _spell_data() (+57 more)

### Community 10 - "_atacado"
Cohesion: 0.08
Nodes (43): _accion_feinting(), _atacado(), _decide(), _ejecuta(), _mods(), _RngIdx, test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume() (+35 more)

### Community 11 - "abilities_2"
Cohesion: 0.17
Nodes (21): test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+13 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (27): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _ctx(), _mon(), _pj() (+19 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.07
Nodes (61): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+53 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.05
Nodes (83): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+75 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "RollMode"
Cohesion: 0.06
Nodes (31): giants_might_uses(), RollMode, _mode_tag(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj() (+23 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.11
Nodes (14): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+6 more)

### Community 22 - "attack_damage.py"
Cohesion: 0.11
Nodes (14): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_extra_de_arma() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "apply_condition"
Cohesion: 0.12
Nodes (20): apply_condition(), resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo(), test_dos_ventajas_y_una_desventaja_se_anulan() (+12 more)

### Community 25 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (9): _cd(), _en_30_pies(), _enemigos(), _flores(), _infusion(), _retribucion(), _sombra(), _teletransporte() (+1 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "hooks"
Cohesion: 0.19
Nodes (7): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan()

### Community 28 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (25): arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighting_spirit_temp_hp(), fighting_spirit_uses(), giants_might_die_sides() (+17 more)

### Community 31 - "SpellSlots"
Cohesion: 0.15
Nodes (19): SpellSlots, construir_acciones(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+11 more)

### Community 33 - "main.py"
Cohesion: 0.10
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 34 - "pj_1"
Cohesion: 0.13
Nodes (27): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+19 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.09
Nodes (25): run_combat(), UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+17 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.13
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 38 - "classes/base.py"
Cohesion: 0.17
Nodes (8): ClassDef, normalize_class_name(), _params_de(), register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (29): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy() (+21 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "PlayerCharacter"
Cohesion: 0.11
Nodes (20): PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage() (+12 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (13): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+5 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (8): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction, StormHeraldFeatures

### Community 44 - "Combatant"
Cohesion: 0.09
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (22): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto() (+14 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "loader.py"
Cohesion: 0.08
Nodes (24): parse_attach_effects(), parse_condition_effects(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+16 more)

### Community 48 - "_con_estilo"
Cohesion: 0.14
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+11 more)

### Community 49 - "test_skills.py"
Cohesion: 0.07
Nodes (29): skill_ability(), parse_escape(), _skills_for(), skill_bonus(), check_modifiers(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _ctx(), _pj() (+21 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (46): EscapeCheck, _ataque(), _check_fijo(), _fake(), _ctx(), _data(), _duelo(), _load() (+38 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "Abilities"
Cohesion: 0.10
Nodes (23): Abilities, ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+15 more)

### Community 57 - "test_battlerager.py"
Cohesion: 0.18
Nodes (33): apply_battlerager(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer() (+25 more)

### Community 59 - "Attack"
Cohesion: 0.07
Nodes (45): Attack, umbral_critico(), test_relentless_el_dado_es_siempre_d8(), test_relentless_tira_d8_sin_gastar_y_solo_una_vez_por_turno(), _champion(), _fighter(), _parchea_d20(), _rally() (+37 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 62 - "BerserkerFeatures"
Cohesion: 0.14
Nodes (4): _armas_melee_de(), BerserkerFeatures, _golpe_sin_armas(), test_golpe_sin_armas_unidad()

### Community 63 - "pj_3"
Cohesion: 0.11
Nodes (18): apply_rune_knight(), _invocada(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_guards_sin_rng(), test_karg_runas_invalido_da_error(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+10 more)

### Community 64 - "test_lair.py"
Cohesion: 0.06
Nodes (37): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo() (+29 more)

### Community 65 - "attack_roll"
Cohesion: 0.05
Nodes (64): rune_uses(), attack_roll(), _accion_storm(), _escudo_partida(), _fuego(), _nube_partida(), _parchea_escudo(), _pick() (+56 more)

### Community 66 - "legendary_parser.py"
Cohesion: 0.08
Nodes (17): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+9 more)

### Community 67 - "pj_2"
Cohesion: 0.08
Nodes (25): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+17 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.11
Nodes (30): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_class_registra_world_tree(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+22 more)

### Community 69 - "ability_check"
Cohesion: 0.10
Nodes (20): roll_d20(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+12 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara()

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (40): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+32 more)

### Community 72 - "test_enlarge.py"
Cohesion: 0.14
Nodes (23): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+15 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.13
Nodes (20): _entradas(), parse_traits(), remove_invisibility_on_action(), pj_7(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+12 more)

### Community 75 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 76 - "simulate"
Cohesion: 0.17
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes() (+1 more)

### Community 77 - "barbarian/__init__.py"
Cohesion: 0.10
Nodes (9): GiantFeatures, apply_wild_magic(), WildSurgeAction, apply_world_tree(), WorldTreeFeatures, test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_apply_anade_trait_sin_accion_propia() (+1 more)

### Community 78 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.05
Nodes (12): DamageType, apply_champion(), ChampionFeatures, EldritchKnightFeatures, apply_psi_warrior(), PsiWarriorFeatures, RuneKnightFeatures, Champion (PHB 2024) (+4 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 83 - "inflict_damage"
Cohesion: 0.04
Nodes (40): Paquetes con fachada, roll_dice(), parse_damage_type(), log_line(), proficiency_bonus(), sample(), _en_5_pies(), _bolstering() (+32 more)

### Community 84 - "test_area.py"
Cohesion: 0.19
Nodes (24): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _accion_salvacion(), _area_action(), _ctx(), _npc() (+16 more)

### Community 85 - "encounter.py"
Cohesion: 0.09
Nodes (18): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+10 more)

### Community 86 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (35): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _def_mago_falso(), _get_spell_fixture() (+27 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "warnings"
Cohesion: 0.08
Nodes (12): _warn_excluded_conditions(), _warn_unmodelled_conditions(), _build_traits(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives() (+4 more)

### Community 91 - "begin_turn"
Cohesion: 0.30
Nodes (14): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 92 - "dorado.py"
Cohesion: 0.14
Nodes (11): load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 93 - "consumir_marcas"
Cohesion: 0.16
Nodes (18): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+10 more)

### Community 95 - "_mon"
Cohesion: 0.11
Nodes (31): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+23 more)

### Community 96 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "_de"
Cohesion: 0.04
Nodes (18): _objetivos_impel(), _furia_de(), _contexto(), _de(), _es_aliado_vivo(), ActionSurgeAction, SecondWindAction, _es_aliado() (+10 more)

### Community 99 - "aplicar_lanzamiento"
Cohesion: 0.08
Nodes (19): SpellcastingDef, SubclassDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+11 more)

### Community 100 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (12): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion (+4 more)

### Community 102 - "_bajo_ataque"
Cohesion: 0.17
Nodes (18): _bajo_ataque(), _defiende(), _RngExplota, test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_vigilant_defender_no_tiene_reacción_especial_por_debajo_del_nivel_18() (+10 more)

### Community 103 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 106 - "D20Result"
Cohesion: 0.11
Nodes (23): D20Result, fijar(), espia(), espia(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20() (+15 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (70): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla() (+62 more)

### Community 108 - "load_monster"
Cohesion: 0.09
Nodes (25): load_monster(), apply_beast(), test_una_condicion_desconocida_de_la_api_avisa(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad() (+17 more)

### Community 109 - "AttackRange"
Cohesion: 0.19
Nodes (16): AttackRange, espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick(), test_divine_fury_funciona_a_distancia() (+8 more)

### Community 110 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (31): BloodFrenzy, _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion (+23 more)

### Community 112 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 113 - "Condition"
Cohesion: 0.10
Nodes (35): Condition, attack_modifiers(), _condiciones(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+27 more)

### Community 114 - "apply_class"
Cohesion: 0.12
Nodes (19): apply_class(), test_apply_class_equivalente_a_apply_champion(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_subclase_de_fighter_inexistente_da_value_error(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), _trait() (+11 more)

### Community 115 - "IntimidatingPresenceAction"
Cohesion: 0.17
Nodes (13): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14(), test_presencia_sin_rng_no_paga() (+5 more)

### Community 116 - "apply_arcane_archer"
Cohesion: 0.14
Nodes (16): apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_arcane_archer_requiere_nivel_3() (+8 more)

### Community 117 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.07
Nodes (68): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+60 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.12
Nodes (27): _accion_marca(), _cargar_main(), _especial(), _parchea_ataque(), _parchea_warding(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla() (+19 more)

### Community 127 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 128 - "valid_targets"
Cohesion: 0.06
Nodes (12): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia() (+4 more)

### Community 129 - "AreaSaveAction"
Cohesion: 0.20
Nodes (4): _check_fields(), _construir(), _error(), AreaSaveAction

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.03
Nodes (15): Attach, CallTheHuntBonus, StateEffect, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry (+7 more)

### Community 132 - "test_relentless.py"
Cohesion: 0.27
Nodes (10): _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless() (+2 more)

### Community 133 - ".on_turn_start"
Cohesion: 0.20
Nodes (3): _aliados_heridos(), _cd_ataque(), _en_10_pies()

### Community 134 - "Psi Warrior (PHB 2024)"
Cohesion: 0.40
Nodes (3): CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 135 - "attempt_escapes"
Cohesion: 0.24
Nodes (5): attempt_escapes(), _condicion_bloqueada(), _contar(), _label(), _queda_accion()

### Community 137 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (13): ability_mod(), normalize_tool(), d20(), _clean(), normalize_skill(), _add(), has_escape_text(), _skill_name() (+5 more)

### Community 138 - "_trait"
Cohesion: 0.11
Nodes (35): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _mods(), _save_fallada(), _saving_nueva(), _second_wind() (+27 more)

### Community 140 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 154 - "_ctx_recursos"
Cohesion: 0.21
Nodes (9): _action_surge(), _ctx_recursos(), _RngBajo, test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+1 more)

## Knowledge Gaps
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `valid_targets`, `spell_parser.py`, `Puntos de extensión de dnd_sim`, `Trait`, `test_berserker.py`, `helpers/__init__.py`, `test_conditions.py`, `attempt_escapes`, `roll_modifiers.py`, `dnd_sim/__init__.py`, `test_spells.py`, `_atacado`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `RollMode`, `ConditionAction`, `test_samurai.py`, `attack_damage.py`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `pj_1`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `PlayerCharacter`, `condition_parser.py`, `StormHeraldFeatures`, `Combatant`, `test_psi_warrior.py`, `BarbarianFeatures`, `loader.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionTracker`, `test_beast.py`, `Abilities`, `Attack`, `BerserkerFeatures`, `pj_3`, `test_lair.py`, `attack_roll`, `test_world_tree.py`, `ability_check`, `WildHeartFeatures`, `test_enlarge.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `barbarian/__init__.py`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `inflict_damage`, `test_parry.py`, `test_hechizos_pj.py`, `warnings`, `consumir_marcas`, `SamuraiFeatures`, `_mon`, `_de`, `_carga`, `test_traits.py`, `_revienta`, `IntimidatingPresenceAction`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.050203527815468114 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AreaSaveAction`, `test_berserker.py`, `test_conditions.py`, `test_wild_magic.py`, `helpers/__init__.py`, `test_ancestral_guardian.py`, `pick`, `test_relentless.py`, `dnd_sim/__init__.py`, `_atacado`, `abilities_2`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `RollMode`, `test_spells.py`, `test_samurai.py`, `combat/attack.py`, `attack_damage.py`, `apply_barbarian`, `_nuevo_ataque`, `apply_condition`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `main.py`, `pj_1`, `test_magic_resistance.py`, `test_mastery.py`, `PlayerCharacter`, `Combatant`, `test_psi_warrior.py`, `loader.py`, `_con_estilo`, `test_checks_escapes.py`, `test_beast.py`, `test_battlerager.py`, `BerserkerFeatures`, `pj_3`, `attack_roll`, `legendary_parser.py`, `pj_2`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `test_extra_damage.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `simulate`, `random`, `rules/classes/__init__.py`, `inflict_damage`, `test_parry.py`, `test_hechizos_pj.py`, `warnings`, `begin_turn`, `consumir_marcas`, `_mon`, `_carga`, `test_sustituir_ataque.py`, `test_azer.py`, `D20Result`, `test_zealot.py`, `load_monster`, `AttackRange`, `apply_eldritch_knight`, `test_traits.py`, `_revienta`, `Condition`, `apply_class`, `apply_arcane_archer`, `Monster`, `test_undead_fortitude.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08019323671497584 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_berserker.py`, `test_conditions.py`, `test_wild_magic.py`, `helpers/__init__.py`, `test_ancestral_guardian.py`, `test_relentless.py`, `test_martial_advantage.py`, `dnd_sim/__init__.py`, `_atacado`, `_trait`, `abilities_2`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `RollMode`, `test_utility.py`, `test_samurai.py`, `ConditionAction`, `_parchea_campo`, `attack_damage.py`, `apply_condition`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `SpellSlots`, `pj_1`, `test_magic_resistance.py`, `test_mastery.py`, `PlayerCharacter`, `Combatant`, `test_psi_warrior.py`, `test_spells.py`, `loader.py`, `test_checks_escapes.py`, `test_beast.py`, `Abilities`, `test_battlerager.py`, `Attack`, `pj_3`, `test_lair.py`, `attack_roll`, `pj_2`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `PsiBulwarkAction`, `test_area.py`, `test_parry.py`, `test_hechizos_pj.py`, `consumir_marcas`, `_mon`, `_carga`, `test_sustituir_ataque.py`, `_bajo_ataque`, `test_azer.py`, `test_zealot.py`, `load_monster`, `test_traits.py`, `_revienta`, `Condition`, `apply_arcane_archer`, `ARCHITECTURE.md`, `test_undead_fortitude.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
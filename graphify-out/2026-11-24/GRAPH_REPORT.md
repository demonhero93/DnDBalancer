# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~268,842 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4983 nodes · 18413 edges · 165 communities (133 shown, 32 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1714 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1d1a69c2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- spell_parser.py
- test_berserker.py
- test_turn_resistance.py
- test_wild_magic.py
- helpers/__init__.py
- _escudo_partida
- test_ancestral_guardian.py
- apply_battle_master
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- apply_arcane_archer
- test_battle_master.py
- test_eldritch_knight.py
- test_magical.py
- valid_targets
- test_samurai.py
- test_races.py
- .execute
- combat/attack.py
- ActionUsage
- apply_barbarian
- BarbarianFeatures
- RuneKnightFeatures
- test_attach.py
- rules/classes/__init__.py
- AncestralGuardianFeatures
- test_psi_warrior.py
- fighter.py
- SpellSlots
- loader.py
- main.py
- pj_1
- puntos.py
- pj_3
- PlayerCharacter
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- saving_throw
- _guardado
- conditions.py
- wild_magic.py
- TelekineticMasterAction
- _de
- pj_2
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- combat/__init__.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- medir.py
- test_martial_advantage.py
- model/actions.py
- roll_modifiers.py
- test_lair.py
- Condition
- PsiWarriorFeatures
- abilities_2
- .alive
- FighterFeatures
- WildHeartFeatures
- apply_fighter
- inflict_damage
- test_extra_damage.py
- BeastFeatures
- TODO — DnDBalancer / dnd_sim
- begin_turn
- _RngFalla
- test_enlarge.py
- test_cavalier.py
- PsiBulwarkAction
- Spellcasting
- test_backgrounds.py
- storm_herald.py
- test_area.py
- SpellcastingDef
- test_rune_knight.py
- test_hechizos_pj.py
- json
- _carga
- test_pack_tactics.py
- IntimidatingPresenceAction
- apply_condition
- attack_roll
- .spend
- _mon
- test_parry.py
- rage_uses
- classes/base.py
- caster.py
- load_monster
- test_sustituir_ataque.py
- ActionSurgeAction
- apply_eldritch_knight
- verificar.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- dnd_sim/__init__.py
- pick
- _RngBajo
- test_traits.py
- ARCHITECTURE.md
- test_invisibility.py
- apply_class
- test_azer.py
- roll_initiative
- dorado.py
- run_combat
- apply_samurai
- Monster
- capas.py
- eldritch_knight_prepared
- GiantsMightAction
- Regeneration
- ability_check
- _bajo_ataque
- pathlib
- Any
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- _furia
- WildMagicFeatures
- MultiattackAction
- TurnResources
- ActionType
- _trait
- multiattack_parser.py
- BerserkerFeatures
- _load_fixture
- apply_psi_warrior
- Puntos de extensión de dnd_sim
- CheckModifiers
- _marca_con
- _duelo
- ._elegir_aliados_de_caza
- mapa.py
- _ctx_recursos
- _atacante
- modificar_salvacion
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _golpe_sin_armas
- _RasgoDePrueba
- _RasgoDeSalvacion
- test_el_tipo_de_efecto_kind_llega_a_los_rasgos
- __dir__
- __getattr__
- _condiciones
- _instancias
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 286 edges
2. `Condition` - 245 edges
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
- `SIGUIENTE` --references--> `load_monster()`  [INFERRED]
  TODO.md → dnd_sim/data/loader.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (165 total, 32 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.07
Nodes (36): AttackRange, GiantFeatures, apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia() (+28 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.07
Nodes (28): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+20 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.16
Nodes (33): _berserker(), _ctx(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+25 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (42): apply_wild_magic(), WildSurgeAction, test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_el_aura_del_desierto_hace_dano_de_fuego_al_activarse(), test_el_aura_se_reactiva_con_la_accion_adicional(), test_la_accion_de_aura_no_esta_disponible_sin_enemigos(), _con_cola(), _con_efecto() (+34 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (39): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+31 more)

### Community 6 - "_escudo_partida"
Cohesion: 0.13
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 7 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 8 - "apply_battle_master"
Cohesion: 0.08
Nodes (31): maneuvers_known_count(), apply_battle_master(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _pj(), test_apply_battle_master_exige_la_clase_fighter() (+23 more)

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (46): parse_spell(), spell_action(), apply_concentration(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting() (+38 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.08
Nodes (58): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), _pj() (+50 more)

### Community 11 - "_invocada"
Cohesion: 0.12
Nodes (13): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+5 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (25): ConditionInstance, ConditionTracker, _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+17 more)

### Community 13 - "apply_arcane_archer"
Cohesion: 0.12
Nodes (18): apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_arcane_archer_requiere_nivel_3() (+10 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.06
Nodes (68): _accion_feinting(), _accion_rally(), _atacado(), _commanda(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _parry() (+60 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.16
Nodes (32): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), test_el_truco_sustituido_usa_la_cd_y_el_escalado_del_pj(), test_eldritch_strike_en_nivel_9_no_actua() (+24 more)

### Community 16 - "test_magical.py"
Cohesion: 0.10
Nodes (20): apply_beast(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+12 more)

### Community 17 - "valid_targets"
Cohesion: 0.05
Nodes (30): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno(), CombatResult, _invoke_policy(), _run_combat() (+22 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (35): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+27 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.06
Nodes (32): roll_dice(), parse_damage_type(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+24 more)

### Community 22 - "ActionUsage"
Cohesion: 0.10
Nodes (17): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente() (+9 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.11
Nodes (43): apply_barbarian(), _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+35 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (29): Attach, AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos() (+21 more)

### Community 27 - "rules/classes/__init__.py"
Cohesion: 0.07
Nodes (10): heroic_rally_amount(), CavalierFeatures, apply_champion(), ChampionFeatures, EldritchKnightFeatures, Champion (PHB 2024), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+2 more)

### Community 29 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (41): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _parchea_campo(), _parchea_golpe(), _recibe(), _salvacion() (+33 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (28): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+20 more)

### Community 31 - "SpellSlots"
Cohesion: 0.22
Nodes (18): SpellSlots, construir_acciones(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+10 more)

### Community 32 - "loader.py"
Cohesion: 0.04
Nodes (50): is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+42 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (20): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA), `--party` (+12 more)

### Community 34 - "pj_1"
Cohesion: 0.13
Nodes (27): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+19 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "pj_3"
Cohesion: 0.13
Nodes (17): _ctx(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados() (+9 more)

### Community 37 - "PlayerCharacter"
Cohesion: 0.06
Nodes (39): Flujo de `main()`, _percentil(), print_report(), simulate(), PlayerCharacter, _area_action(), _data(), _load() (+31 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.07
Nodes (28): ConditionAction, ConditionEffect, RepeatSave, save_modifiers(), test_la_resistencia_funciona_en_todas_las_rutas(), test_la_condicion_de_un_rider_no_se_aplica_si_el_objetivo_es_inmune(), _objetivo(), _pj() (+20 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "saving_throw"
Cohesion: 0.05
Nodes (19): has_escape_text(), _apply_condition_riders(), _cd_ataque(), _en_10_pies(), ArcaneArcherFeatures, legendary_resistance(), registrar_resistencia_legendaria(), cobertura_bulwark_activa() (+11 more)

### Community 42 - "_guardado"
Cohesion: 0.22
Nodes (5): _guardado(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 43 - "conditions.py"
Cohesion: 0.05
Nodes (13): DamageType, log_line(), proficiency_bonus(), sample(), desenganchar(), intentar_desenganche(), _armas_propias(), _cobertura() (+5 more)

### Community 44 - "wild_magic.py"
Cohesion: 0.12
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.10
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "_de"
Cohesion: 0.08
Nodes (6): _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de(), FeintingAttackAction

### Community 47 - "pj_2"
Cohesion: 0.09
Nodes (25): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+17 more)

### Community 48 - "_con_estilo"
Cohesion: 0.16
Nodes (18): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+10 more)

### Community 49 - "test_skills.py"
Cohesion: 0.08
Nodes (24): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_attempt_escapes_tira_la_habilidad() (+16 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (40): attempt_escapes(), _contar(), EscapeCheck, _queda_accion(), _check_fijo(), _fake(), _ctx(), _data() (+32 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.09
Nodes (70): _clamp(), extra_attacks_for(), WeaponAttackAction, _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), _abilities(), _barb(), _beast() (+62 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (12): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+4 more)

### Community 57 - "random"
Cohesion: 0.07
Nodes (52): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque() (+44 more)

### Community 59 - "test_champion.py"
Cohesion: 0.09
Nodes (30): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _rally(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura(), test_defense_como_primero_no_duplica_la_ca() (+22 more)

### Community 60 - "medir.py"
Cohesion: 0.39
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 62 - "model/actions.py"
Cohesion: 0.11
Nodes (8): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), _romper_invisibilidad_al_lanzar(), ataque_utilitario()

### Community 63 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (12): _hooks(), DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+4 more)

### Community 64 - "test_lair.py"
Cohesion: 0.07
Nodes (33): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo(), lairs_dir() (+25 more)

### Community 65 - "Condition"
Cohesion: 0.09
Nodes (27): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+19 more)

### Community 67 - "abilities_2"
Cohesion: 0.17
Nodes (21): test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+13 more)

### Community 68 - ".alive"
Cohesion: 0.11
Nodes (5): _aliados_heridos(), _armas_melee_de(), _avisar_ataque_especial_marca(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.11
Nodes (34): apply_fighter(), _pj_con_armas(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+26 more)

### Community 72 - "inflict_damage"
Cohesion: 0.12
Nodes (12): _absorber_pv_temporales(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros(), _notify_damage_dealt() (+4 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.13
Nodes (13): SubclassDef, test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok] (+5 more)

### Community 76 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 77 - "_RngFalla"
Cohesion: 0.13
Nodes (20): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+12 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.13
Nodes (24): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "test_cavalier.py"
Cohesion: 0.17
Nodes (20): _accion_marca(), _cargar_main(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero() (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 81 - "Spellcasting"
Cohesion: 0.16
Nodes (6): Paquetes con fachada, parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (15): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "storm_herald.py"
Cohesion: 0.09
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 84 - "test_area.py"
Cohesion: 0.09
Nodes (33): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, _log_target(), AreaTargeting (+25 more)

### Community 85 - "SpellcastingDef"
Cohesion: 0.15
Nodes (7): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 86 - "test_rune_knight.py"
Cohesion: 0.11
Nodes (21): rune_uses(), apply_rune_knight(), _accion_storm(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+13 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (18): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+10 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "_carga"
Cohesion: 0.15
Nodes (15): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+7 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "IntimidatingPresenceAction"
Cohesion: 0.17
Nodes (14): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14() (+6 more)

### Community 92 - "apply_condition"
Cohesion: 0.06
Nodes (64): Abilities, apply_condition(), _as_condition(), end_turn(), _label(), resolve_attack_range(), ctx_5(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+56 more)

### Community 93 - "attack_roll"
Cohesion: 0.12
Nodes (17): _actualizar_distancia(), attack_roll(), _nube_partida(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+9 more)

### Community 94 - ".spend"
Cohesion: 0.28
Nodes (3): test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 95 - "_mon"
Cohesion: 0.11
Nodes (30): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+22 more)

### Community 96 - "test_parry.py"
Cohesion: 0.06
Nodes (64): _declara_uso(), _entradas(), parse_traits(), _usage(), remove_invisibility_on_action(), ctx_2(), pj_7(), _arquero_parry() (+56 more)

### Community 98 - "classes/base.py"
Cohesion: 0.17
Nodes (7): ClassDef, normalize_class_name(), _params_de(), register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 99 - "caster.py"
Cohesion: 0.20
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 100 - "load_monster"
Cohesion: 0.10
Nodes (20): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+12 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.15
Nodes (11): _sustituir_ataque(), AtaqueSustituido, test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota (+3 more)

### Community 102 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 103 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "Attack"
Cohesion: 0.15
Nodes (27): D20Result, RollMode, Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+19 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (69): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla() (+61 more)

### Community 108 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (18): ability_mod(), normalize_ability(), CombatState, d20(), roll_d20(), _clean(), normalize_skill(), _parse_proficiencies() (+10 more)

### Community 109 - "pick"
Cohesion: 0.08
Nodes (8): pick(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), Samurai (XGE)

### Community 111 - "test_traits.py"
Cohesion: 0.13
Nodes (23): attack_modifiers(), _ataque_melee(), _ctx(), _datos(), _pj(), _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo() (+15 more)

### Community 112 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 113 - "test_invisibility.py"
Cohesion: 0.21
Nodes (24): ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+16 more)

### Community 114 - "apply_class"
Cohesion: 0.14
Nodes (17): apply_class(), test_apply_class_registra_wild_heart(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_subclase_de_fighter_inexistente_da_value_error(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto() (+9 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "roll_initiative"
Cohesion: 0.16
Nodes (12): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+4 more)

### Community 117 - "dorado.py"
Cohesion: 0.14
Nodes (11): load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 118 - "run_combat"
Cohesion: 0.16
Nodes (16): run_combat(), _summarize_damage(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+8 more)

### Community 119 - "apply_samurai"
Cohesion: 0.09
Nodes (11): apply_samurai(), SamuraiFeatures, test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab() (+3 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (80): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+72 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "eldritch_knight_prepared"
Cohesion: 0.20
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 123 - "GiantsMightAction"
Cohesion: 0.12
Nodes (14): giants_might_uses(), runes_known_count(), GiantsMightAction, Rune Knight (TCE), _giant_pj(), _runas_sin_fuego(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+6 more)

### Community 124 - "Regeneration"
Cohesion: 0.11
Nodes (5): _es_radiante(), _guardar_salvacion(), Regeneration, Relentless, UndeadFortitude

### Community 125 - "ability_check"
Cohesion: 0.10
Nodes (17): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+9 more)

### Community 126 - "_bajo_ataque"
Cohesion: 0.12
Nodes (24): _bajo_ataque(), _defiende(), _parchea_warding(), _RngExplota, test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+16 more)

### Community 127 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 129 - "build_spell_actions"
Cohesion: 0.29
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.04
Nodes (5): Trait, BloodFrenzy, test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan(), test_hooks_con_un_nombre_fuera_del_catalogo_lanza_error(), test_hooks_solo_devuelve_los_que_sobrescriben_el_hook()

### Community 133 - "_furia"
Cohesion: 0.14
Nodes (16): espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick(), test_divine_fury_funciona_a_distancia(), test_divine_fury_no_paga_en_reacciones() (+8 more)

### Community 135 - "MultiattackAction"
Cohesion: 0.13
Nodes (6): MultiattackAction, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), policy(), test_eldritch_strike_aparece_en_el_log_del_combate(), test_la_oleada_de_accion_del_ek_no_lanza_hechizos(), test_un_ek_lanza_un_truco_sin_gastar_espacio_en_combate()

### Community 136 - "TurnResources"
Cohesion: 0.16
Nodes (8): TurnResources, _contexto_de_reaccion(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase()

### Community 137 - "ActionType"
Cohesion: 0.07
Nodes (25): ActionType, CombatAction, HealAction, SpellAction, SpellAttackAction, SpellFixedDamageAction, SpellStateAction, HealEffect (+17 more)

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (38): _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+30 more)

### Community 139 - "multiattack_parser.py"
Cohesion: 0.18
Nodes (6): _extract_multiattack_alternatives(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 141 - "_load_fixture"
Cohesion: 0.21
Nodes (10): _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado(), test_reproducibilidad_con_recarga_y_area() (+2 more)

### Community 142 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (9): psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa() (+1 more)

### Community 144 - "CheckModifiers"
Cohesion: 0.20
Nodes (5): CheckModifiers, SaveModifiers, test_danger_sense_da_ventaja_en_salvaciones_de_des(), test_danger_sense_no_funciona_incapacitado(), test_indomitable_might_usa_el_valor_de_fue()

### Community 145 - "_marca_con"
Cohesion: 0.24
Nodes (8): _marca_con(), _RngSi, test_no_marca_con_ataque_a_distancia(), test_no_marca_si_el_ataque_falla(), test_no_se_arma_si_el_marcado_dana_al_cavalier(), test_remarcar_sustituye_a_la_anterior(), test_reset_de_combate_limpia_la_marca_de_cavalier(), test_sin_usos_no_hay_rng()

### Community 146 - "_duelo"
Cohesion: 0.27
Nodes (7): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 148 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 149 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 150 - "_atacante"
Cohesion: 0.29
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `AttackRange`, `spell_parser.py`, `test_berserker.py`, `helpers/__init__.py`, `MultiattackAction`, `test_spells.py`, `test_legendary.py`, `BerserkerFeatures`, `test_utility.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `valid_targets`, `test_samurai.py`, `.execute`, `combat/attack.py`, `BarbarianFeatures`, `RuneKnightFeatures`, `test_attach.py`, `rules/classes/__init__.py`, `test_psi_warrior.py`, `SpellSlots`, `loader.py`, `pj_1`, `pj_3`, `PlayerCharacter`, `test_magic_resistance.py`, `test_mastery.py`, `saving_throw`, `_guardado`, `conditions.py`, `TelekineticMasterAction`, `test_skills.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `model/actions.py`, `roll_modifiers.py`, `test_lair.py`, `PsiWarriorFeatures`, `WildHeartFeatures`, `inflict_damage`, `_RngFalla`, `test_enlarge.py`, `test_cavalier.py`, `PsiBulwarkAction`, `storm_herald.py`, `test_rune_knight.py`, `test_hechizos_pj.py`, `_carga`, `test_pack_tactics.py`, `IntimidatingPresenceAction`, `apply_condition`, `attack_roll`, `_mon`, `test_parry.py`, `Attack`, `dnd_sim/__init__.py`, `pick`, `test_traits.py`, `test_invisibility.py`, `apply_samurai`, `Monster`, `ability_check`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.07219662058371736 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_berserker.py`, `test_wild_magic.py`, `helpers/__init__.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_ancestral_guardian.py`, `apply_battle_master`, `ActionType`, `test_spells.py`, `_escudo_partida`, `test_legendary.py`, `apply_arcane_archer`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_utility.py`, `_marca_con`, `test_samurai.py`, `test_magical.py`, `_duelo`, `combat/attack.py`, `_atacante`, `apply_barbarian`, `test_attach.py`, `_golpe_sin_armas`, `test_psi_warrior.py`, `loader.py`, `main.py`, `pj_1`, `pj_3`, `PlayerCharacter`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `conditions.py`, `pj_2`, `_con_estilo`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `model/actions.py`, `abilities_2`, `apply_fighter`, `test_extra_damage.py`, `begin_turn`, `_RngFalla`, `test_enlarge.py`, `test_cavalier.py`, `test_area.py`, `test_rune_knight.py`, `test_hechizos_pj.py`, `_carga`, `test_pack_tactics.py`, `apply_condition`, `attack_roll`, `_mon`, `test_parry.py`, `test_sustituir_ataque.py`, `apply_eldritch_knight`, `test_zealot.py`, `dnd_sim/__init__.py`, `test_traits.py`, `test_invisibility.py`, `apply_class`, `test_azer.py`, `apply_samurai`, `Monster`, `_bajo_ataque`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07058823529411765 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `AttackRange`, `WildMagicFeatures`, `BerserkerFeatures`, `Puntos de extensión de dnd_sim`, `._elegir_aliados_de_caza`, `BarbarianFeatures`, `RuneKnightFeatures`, `test_attach.py`, `rules/classes/__init__.py`, `AncestralGuardianFeatures`, `_RasgoDePrueba`, `_RasgoDeSalvacion`, `saving_throw`, `conditions.py`, `wild_magic.py`, `test_condition_immunities.py`, `random`, `roll_modifiers.py`, `PsiWarriorFeatures`, `FighterFeatures`, `WildHeartFeatures`, `BeastFeatures`, `Spellcasting`, `storm_herald.py`, `test_parry.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `dnd_sim/__init__.py`, `pick`, `test_traits.py`, `apply_samurai`, `GiantsMightAction`, `Regeneration`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
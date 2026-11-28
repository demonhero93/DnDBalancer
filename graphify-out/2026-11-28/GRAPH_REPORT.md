# Graph Report - DnDBalancer  (2026-11-27)

## Corpus Check
- 298 files · ~262,344 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4843 nodes · 17650 edges · 167 communities (124 shown, 43 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2196 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6eddc11a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pick
- spell_parser.py
- AttackRange
- test_proficiency.py
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- dnd_sim/__init__.py
- rogue.py
- test_spells.py
- barbarian/__init__.py
- test_skills.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- GiantFeatures
- test_samurai.py
- test_races.py
- test_psi_warrior.py
- CavalierFeatures
- combat/attack.py
- apply_barbarian
- _ctx
- parse_traits
- test_attach.py
- RngExplota
- test_death.py
- helpers/__init__.py
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- aplicar_lanzamiento
- TurnResources
- test_mastery.py
- Abilities
- condition_parser.py
- valid_targets
- test_parry.py
- TelekineticMasterAction
- abilities
- _ataque_carga
- _con_estilo
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- test_beast.py
- roll_modifiers.py
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- _marcado
- .repetir_d20
- Condition
- test_area.py
- test_lair.py
- test_world_tree.py
- test_enlarge.py
- WildHeartFeatures
- apply_fighter
- Spellcasting
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_battle_master
- test_sneak_attack.py
- test_pack_tactics.py
- Trait
- PsiBulwarkAction
- .on_turn_start
- test_backgrounds.py
- traits/__init__.py
- test_martial_advantage.py
- encounter.py
- loader.py
- test_hechizos_pj.py
- json
- warnings
- _RngSi
- .alive
- dorado.py
- _commanda
- ConditionInstance
- test_storm_herald.py
- Any
- normalize_skill
- _de
- SpellcastingDef
- build_spell_actions
- test_sustituir_ataque.py
- BerserkerFeatures
- test_regeneration.py
- background_parser.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- apply_eldritch_knight
- save_modifiers
- DnD Sim
- test_traits.py
- apply_psi_warrior
- test_invisibility.py
- apply_class
- race_parser.py
- consumir_marcas
- test_relentless.py
- run_combat
- RuneKnightFeatures
- Monster
- RogueFeatures
- load_monster
- test_cunning_action.py
- test_undead_fortitude.py
- ctx_recursos
- test_cavalier.py
- load_race
- ArcaneArcherFeatures
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- inflict_damage
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- CurvingShotAction
- conditions.py
- second_wind_uses
- normalize_ability
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- saving_throw
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Attack` - 260 edges
3. `Condition` - 257 edges
4. `Monster` - 233 edges
5. `attack_roll()` - 209 edges
6. `AttackRange` - 204 edges
7. `apply_condition()` - 197 edges
8. `apply_fighter()` - 167 edges
9. `RollMode` - 146 edges
10. `pick()` - 146 edges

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

## Communities (167 total, 43 thin omitted)

### Community 0 - "pick"
Cohesion: 0.04
Nodes (13): pick(), Attach, _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+5 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "test_proficiency.py"
Cohesion: 0.07
Nodes (17): ability_check_bonus(), _EspiaPrueba, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_un_rasgo_espia_de_prueba_confirma_la_consulta(), test_ventaja_y_desventaja_se_anulan_en_la_consulta_de_prueba(), test_ability_check_bonus_delega_en_check_bonus() (+9 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (31): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+23 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (37): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (36): ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+28 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (41): parse_spell(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador() (+33 more)

### Community 10 - "barbarian/__init__.py"
Cohesion: 0.08
Nodes (8): apply_zealot(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, test_apply_anade_trait_y_dos_acciones_bonus(), test_apply_requiere_clase_barbara()

### Community 11 - "test_skills.py"
Cohesion: 0.05
Nodes (27): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+19 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (25): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.07
Nodes (65): roll_initiative(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _conoce_sweeping(), _d20_fijo(), _decide() (+57 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (40): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick() (+32 more)

### Community 16 - "ctx_runas"
Cohesion: 0.10
Nodes (22): GiantsMightAction, RuneInvokeAction, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel() (+14 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.18
Nodes (16): Race, parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error(), test_apply_race_no_duplica_competencias_existentes() (+8 more)

### Community 20 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (49): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+41 more)

### Community 21 - "CavalierFeatures"
Cohesion: 0.14
Nodes (4): _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction, Cavalier (XGE)

### Community 22 - "combat/attack.py"
Cohesion: 0.04
Nodes (40): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos() (+32 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (54): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+46 more)

### Community 24 - "_ctx"
Cohesion: 0.08
Nodes (74): apply_condition(), resolve_attack_range(), test_giant_stature_amplia_el_limite_de_agarrar(), test_giant_might_da_ventaja_solo_en_fuerza(), _ctx(), ctx_5(), _ghoul(), _InmuneMientrasActivo (+66 more)

### Community 25 - "parse_traits"
Cohesion: 0.08
Nodes (20): _resistencia_legendaria(), _build_traits(), _parse_condition_action(), build_condition_action(), _declara_uso(), _entradas(), parse_traits(), _usage() (+12 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "helpers/__init__.py"
Cohesion: 0.20
Nodes (11): test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de() (+3 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (41): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), eldritch_knight_prepared() (+33 more)

### Community 31 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 33 - "main.py"
Cohesion: 0.10
Nodes (21): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA), `--party` (+13 more)

### Community 34 - "test_giant.py"
Cohesion: 0.11
Nodes (15): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+7 more)

### Community 35 - "puntos.py"
Cohesion: 0.09
Nodes (17): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver(), _assigned_names(), _call_name(), CallCollector (+9 more)

### Community 36 - "ActionUsage"
Cohesion: 0.09
Nodes (24): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.10
Nodes (13): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+5 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.12
Nodes (15): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso() (+7 more)

### Community 39 - "TurnResources"
Cohesion: 0.13
Nodes (19): TurnResources, apply_beast(), spell_action(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _spell_data(), _spellcasting(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+11 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "Abilities"
Cohesion: 0.06
Nodes (47): Carpetas, Flujo de `main()`, Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil() (+39 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 43 - "valid_targets"
Cohesion: 0.05
Nodes (20): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar() (+12 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "abilities"
Cohesion: 0.10
Nodes (4): ExtendRageAction, _rasgo(), abilities(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (21): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_condition_action_de_hechizo_pasa_magical(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+13 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (45): ability_check(), EscapeCheck, begin_turn(), test_sin_subclase_cero_rng_en_invocacion_y_consultas(), pj_guerrero500(), _ataque(), _check_fijo(), _data() (+37 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (84): FormOfTheBeast, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+76 more)

### Community 54 - "roll_modifiers.py"
Cohesion: 0.12
Nodes (10): check_modifiers(), _condiciones(), fusionar_modo(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+2 more)

### Community 57 - "apply_rogue"
Cohesion: 0.16
Nodes (22): apply_rogue(), test_cunning_action_hide_aparece_desde_nivel_2(), test_steady_aim_aparece_desde_nivel_3(), test_steady_aim_caduca_al_empezar_el_turno_propio(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_apply_rogue_acepta_las_habilidades_de_la_lista(), test_apply_rogue_anade_el_rasgo_picaro(), test_apply_rogue_anade_herramientas_de_ladron() (+14 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (40): apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+32 more)

### Community 60 - "pathlib"
Cohesion: 0.08
Nodes (26): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+18 more)

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.09
Nodes (11): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _capa() (+3 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 65 - "Condition"
Cohesion: 0.04
Nodes (80): runes_known_count(), apply_rune_knight(), Condition, _accion_storm(), _escudo_partida(), _fuego(), _invocada(), _nube_partida() (+72 more)

### Community 66 - "test_area.py"
Cohesion: 0.08
Nodes (33): _check_fields(), _construir(), _error(), SaveAction, AreaSaveAction, _log_target(), AreaTargeting, select_area_targets() (+25 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (35): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+27 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.06
Nodes (29): apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia() (+21 more)

### Community 69 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (30): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+22 more)

### Community 72 - "Spellcasting"
Cohesion: 0.17
Nodes (11): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_el_upcast_reescala_el_dano_y_la_curacion() (+3 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.21
Nodes (17): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+9 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.38
Nodes (8): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_un_combate_completo_puede_volverse_invisible()

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "apply_battle_master"
Cohesion: 0.10
Nodes (18): apply_battle_master(), _atacado_fijo(), _completa(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master(), _spy(), test_kwarg_con_las_maniobras_de_reaccion_de_sesion_2_es_valido() (+10 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.27
Nodes (13): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+5 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "Trait"
Cohesion: 0.04
Nodes (25): __dir__(), __getattr__(), roll_dice(), proficiency_bonus(), sample(), AttackEntry, BarbarianFeatures, apply_battlerager() (+17 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.14
Nodes (18): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "traits/__init__.py"
Cohesion: 0.04
Nodes (15): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), _condicion_posicional() (+7 more)

### Community 84 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 85 - "encounter.py"
Cohesion: 0.07
Nodes (18): d20(), roll_d20(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+10 more)

### Community 86 - "loader.py"
Cohesion: 0.10
Nodes (18): parse_attach_effects(), parse_range_type(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_attack() (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (28): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _lista() (+20 more)

### Community 88 - "json"
Cohesion: 0.12
Nodes (11): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+3 more)

### Community 89 - "warnings"
Cohesion: 0.10
Nodes (10): _warn_excluded_conditions(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 90 - "_RngSi"
Cohesion: 0.12
Nodes (13): AtaqueSustituido, Arcane Archer (XGE), test_daño_de_arcane_shot_es_2d6_antes_del_18(), _dado(), test_daño_de_arcane_shot_es_4d6_desde_el_18(), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_piercing_gasta_el_uso_al_sustituir(), test_piercing_los_dados_extra_se_tiran_una_sola_vez() (+5 more)

### Community 91 - ".alive"
Cohesion: 0.08
Nodes (4): WildMagicFeatures, _aliados_heridos(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "_commanda"
Cohesion: 0.15
Nodes (19): test_decision_no_no_gasta_uso(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+11 more)

### Community 94 - "ConditionInstance"
Cohesion: 0.20
Nodes (4): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab()

### Community 95 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (41): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido() (+33 more)

### Community 97 - "normalize_skill"
Cohesion: 0.14
Nodes (6): _clean(), normalize_skill(), skill_ability(), _elegir_expertise(), _validar_habilidades(), test_caracteristica_asociada()

### Community 98 - "_de"
Cohesion: 0.09
Nodes (3): _contexto(), _de(), _rasgo()

### Community 99 - "SpellcastingDef"
Cohesion: 0.10
Nodes (13): SpellcastingDef, SubclassDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok] (+5 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 103 - "test_regeneration.py"
Cohesion: 0.26
Nodes (12): pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion(), test_el_troll_muere_en_su_turno_si_no_puede_regenerarse() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (50): D20Result, RollMode, attack_roll(), Attack, test_cola_baja_la_tasa_efectiva(), simular(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+42 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (63): _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma(), _guarda_con(), stub() (+55 more)

### Community 108 - "apply_eldritch_knight"
Cohesion: 0.24
Nodes (10): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19() (+2 more)

### Community 109 - "save_modifiers"
Cohesion: 0.29
Nodes (9): save_modifiers(), test_el_rasgo_anade_la_fuente_resistencia_magica(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.09
Nodes (32): _avisar_ganchos_de_turno(), attack_modifiers(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba (+24 more)

### Community 112 - "apply_psi_warrior"
Cohesion: 0.13
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 113 - "test_invisibility.py"
Cohesion: 0.11
Nodes (38): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+30 more)

### Community 114 - "apply_class"
Cohesion: 0.08
Nodes (29): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos() (+21 more)

### Community 115 - "race_parser.py"
Cohesion: 0.25
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 116 - "consumir_marcas"
Cohesion: 0.14
Nodes (19): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+11 more)

### Community 117 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 118 - "run_combat"
Cohesion: 0.20
Nodes (16): resolve_roll_mode(), run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (69): Monster, apply_arcane_archer(), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter() (+61 more)

### Community 121 - "RogueFeatures"
Cohesion: 0.13
Nodes (3): _es_arma_apta(), RogueFeatures, CheckModifiers

### Community 122 - "load_monster"
Cohesion: 0.14
Nodes (14): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+6 more)

### Community 123 - "test_cunning_action.py"
Cohesion: 0.42
Nodes (8): _accion(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_encola_ventaja_y_la_consume_en_el_ataque(), test_steady_aim_no_se_ofrece_si_ya_hay_ventaja_encolada(), contexto(), ctx_semilla()

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 127 - "load_race"
Cohesion: 0.33
Nodes (5): load_race(), test_load_race_descarga_la_raza_y_sus_rasgos(), _rasgo(), _raza(), test_load_race_propaga_el_error_de_la_api()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 129 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "inflict_damage"
Cohesion: 0.06
Nodes (14): ability_mod(), DamageType, parse_damage_type(), CombatantType, _absorber_pv_temporales(), _hooks(), inflict_damage(), _mark_dead_if_down() (+6 more)

### Community 134 - "CurvingShotAction"
Cohesion: 0.20
Nodes (4): CombatState, CurvingShotAction, test_la_marca_de_enfeebling_mitiga_por_ronda(), test_sin_subclase_no_se_ejecuta_codigo_de_arcane_archer()

### Community 135 - "conditions.py"
Cohesion: 0.15
Nodes (10): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _default_targeting(), end_turn(), _label(), _queda_accion() (+2 more)

### Community 138 - "_trait"
Cohesion: 0.10
Nodes (41): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_reenvía_el_estilo_de_combate() (+33 more)

### Community 140 - "saving_throw"
Cohesion: 0.06
Nodes (28): log_line(), _apply_condition_riders(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores() (+20 more)

## Knowledge Gaps
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `ArcaneArcherFeatures`, `spell_parser.py`, `AttackRange`, `pick`, `inflict_damage`, `_mon`, `dnd_sim/__init__.py`, `conditions.py`, `test_spells.py`, `test_skills.py`, `saving_throw`, `test_utility.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `ctx_runas`, `GiantFeatures`, `test_samurai.py`, `test_legendary.py`, `test_psi_warrior.py`, `CavalierFeatures`, `combat/attack.py`, `_ctx`, `test_attach.py`, `SpellSlots`, `test_giant.py`, `test_mastery.py`, `Abilities`, `condition_parser.py`, `valid_targets`, `test_parry.py`, `TelekineticMasterAction`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `roll_modifiers.py`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `test_lair.py`, `test_world_tree.py`, `test_enlarge.py`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `test_pack_tactics.py`, `Trait`, `PsiBulwarkAction`, `traits/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `warnings`, `ConditionInstance`, `test_storm_herald.py`, `BerserkerFeatures`, `background_parser.py`, `Attack`, `save_modifiers`, `test_traits.py`, `apply_psi_warrior`, `test_invisibility.py`, `consumir_marcas`, `RuneKnightFeatures`, `Monster`, `test_cunning_action.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.0408981555733761 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_proficiency.py`, `inflict_damage`, `_mon`, `test_ancestral_guardian.py`, `dnd_sim/__init__.py`, `test_spells.py`, `_trait`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `test_psi_warrior.py`, `combat/attack.py`, `apply_barbarian`, `_ctx`, `parse_traits`, `test_attach.py`, `test_death.py`, `helpers/__init__.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `aplicar_lanzamiento`, `TurnResources`, `test_mastery.py`, `Abilities`, `test_parry.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `_marcado`, `Condition`, `test_area.py`, `test_world_tree.py`, `test_enlarge.py`, `apply_fighter`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `test_pack_tactics.py`, `Trait`, `loader.py`, `test_hechizos_pj.py`, `warnings`, `_RngSi`, `_commanda`, `test_storm_herald.py`, `test_traits.py`, `test_invisibility.py`, `consumir_marcas`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08019323671497584 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_proficiency.py`, `inflict_damage`, `_mon`, `CurvingShotAction`, `dnd_sim/__init__.py`, `test_spells.py`, `_trait`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_samurai.py`, `test_psi_warrior.py`, `combat/attack.py`, `_ctx`, `parse_traits`, `test_attach.py`, `RngExplota`, `test_death.py`, `helpers/__init__.py`, `SpellSlots`, `TurnResources`, `test_mastery.py`, `Abilities`, `test_parry.py`, `TelekineticMasterAction`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `_marcado`, `Condition`, `test_area.py`, `test_lair.py`, `test_enlarge.py`, `apply_fighter`, `test_superior_invisibility.py`, `_parchea_ataque`, `apply_battle_master`, `test_sneak_attack.py`, `PsiBulwarkAction`, `test_martial_advantage.py`, `loader.py`, `test_hechizos_pj.py`, `_RngSi`, `_commanda`, `test_storm_herald.py`, `build_spell_actions`, `test_sustituir_ataque.py`, `Attack`, `test_traits.py`, `test_invisibility.py`, `consumir_marcas`, `test_relentless.py`, `load_monster`, `test_undead_fortitude.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
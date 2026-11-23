# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 357 files · ~300,140 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5580 nodes · 18877 edges · 245 communities (183 shown, 62 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1717 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5b597360`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- inflict_damage
- AttackRange
- roll_modifiers.py
- test_wild_magic.py
- _mon
- abilities_4
- pathlib
- _de
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- StormHeraldFeatures
- test_eldritch_knight.py
- test_giant.py
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- apply_class
- combat/attack.py
- run_combat
- apply_barbarian
- Any
- .alive
- test_attach.py
- Puntos de extensión de dnd_sim
- Combatant
- saving_throw
- fighter.py
- test_martial_advantage.py
- _parchea_campo
- main.py
- test_lair.py
- puntos.py
- pj_3
- dnd_sim/__init__.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- parse_escape
- pick
- legendary_phase
- TelekineticMasterAction
- Condition
- rules/classes/__init__.py
- test_psi_warrior.py
- test_death.py
- test_checks_escapes.py
- consumir_marcas
- test_loader_actions.py
- test_beast.py
- apply_condition
- random
- test_champion.py
- BerserkerFeatures
- test_damage.py
- compilerOptions
- traits/__init__.py
- PlayerCharacter
- attack_roll
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- WildHeartFeatures
- test_fighter.py
- psionic_dice_count
- abilities_2
- WildMagicFeatures
- TODO — DnDBalancer / dnd_sim
- AGENTS.md
- SpellSlots
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- Regeneration
- test_undead_fortitude.py
- medir.py
- _trait
- test_superior_invisibility.py
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- test_pack_tactics.py
- loader.py
- test_conditions.py
- permission
- BeastFeatures
- pj_1
- test_parry.py
- extra_attacks_for
- _pj_lanzador
- ConditionInstance
- load_monster
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- DamageTransfer
- load_class_spell_list
- Attack
- test_zealot.py
- mapa.py
- test_ancestral_guardian.py
- test_traits.py
- test_arquitectura.py
- GiantFeatures
- _duelo
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- combat/__init__.py
- mcp
- ClassDef
- package.json
- estado.py
- aplicar_lanzamiento
- .repetir_d20
- test_skills.py
- test_cavalier.py
- capas.py
- apply_psi_warrior
- _RngExplota
- AGENTS.md — DnDBalancer / dnd_sim
- ._telekinetic_thrust
- CombatState
- wild_magic.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- TurnResources
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Deep-research specialist
- Design System Implementation
- action_surge_uses
- indomitable_uses
- ry-sec-review
- weapon_mastery_count
- Serena Memory Sync
- agent
- FSD Frontend Architecture
- Abilities
- _contar
- @opencode-ai/plugin
- Design Validation
- Figma To Code
- Serena Code Workflow
- Dependency Compatibility Policy
- Instruction Docs Sync
- OWASP Top 10 Implementation Guidance
- ry-start
- github
- ry-flow-hooks.ts
- ry-system-context.ts
- Architecture Boundaries
- cmux-orchestrator
- cmux-worker
- LSP Routing
- Quality-First Engineering
- ry-design
- Flow Architecture Review
- Flow Consistency Review
- Flow Integration Review
- Flow Quality Review
- Flow Security Review
- Flow Verification Review
- context7
- sequential-thinking
- ry-tools.ts
- Flow Post-Task Sync
- LSP Health Check
- ry-deploy
- ry-init
- ry-repair
- ry-review
- Serena LSP Integration
- Verification Quality Gates
- ry-command-audit.ts
- ry-env-protection.ts
- ry-permission-events.ts
- Implementation Discipline
- LSP Setup
- Project Instructions Policy
- ry-newp
- ry-rules-review
- Tech Research
- Web Research
- deepwiki
- figma
- grep
- openai-docs
- shadcn
- ry-bootstrap.ts
- Browser Debug
- Browser Tool Routing
- Browser Validation
- Playwright CLI Validation
- Visual Diff Review
- Webwright Task Compatibility Workflow
- ry-deploy.md
- ry-start.md
- ry-sync.md
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 222 edges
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
- `0. Contexto` --references--> `pick()`  [INFERRED]
  docs/PROMPT_OPTIMIZACION_OPENCODE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `SIGUIENTE` --references--> `parse_spell()`  [INFERRED]
  TODO.md → dnd_sim/data/spell_parser.py

## Import Cycles
- None detected.

## Communities (245 total, 62 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.09
Nodes (35): apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion() (+27 more)

### Community 1 - "inflict_damage"
Cohesion: 0.07
Nodes (25): apply_beast(), _habilitar_armas_naturales(), _absorber_pv_temporales(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mitigacion_de_otros() (+17 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (50): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista() (+42 more)

### Community 3 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (17): check_modifiers(), CheckModifiers, _condiciones(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), _modificar_tirada() (+9 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (35): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+27 more)

### Community 5 - "_mon"
Cohesion: 0.09
Nodes (59): apply_wild_heart(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), _mon(), _aliado(), _furia(), _mods() (+51 more)

### Community 6 - "abilities_4"
Cohesion: 0.05
Nodes (31): _parchea_fuego(), _d20(), _piedra(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_rune_knight_integra_en_run_combat_con_semilla_fija(), test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_cero_rng_en_invocacion_y_consultas() (+23 more)

### Community 7 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 8 - "_de"
Cohesion: 0.13
Nodes (3): _contexto(), _de(), _rasgo()

### Community 9 - "test_spells.py"
Cohesion: 0.03
Nodes (91): Paquetes con fachada, _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+83 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.08
Nodes (37): _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_el_ala_que_mezcla_movimiento_avisa() (+29 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (14): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion() (+6 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (28): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), _ctx(), _mon() (+20 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (89): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _ctx_curving() (+81 more)

### Community 14 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (58): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), Eldritch Knight (PHB 2024), _ek(), _lista() (+50 more)

### Community 16 - "test_giant.py"
Cohesion: 0.11
Nodes (24): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "apply_class"
Cohesion: 0.10
Nodes (21): apply_class(), normalize_class_name(), _params_de(), test_apply_class_registra_los_tres_entornos(), test_apply_class_equivalente_a_apply_champion(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_subclase_de_fighter_inexistente_da_value_error() (+13 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.06
Nodes (25): _actualizar_distancia(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+17 more)

### Community 22 - "run_combat"
Cohesion: 0.10
Nodes (19): run_combat(), _summarize_damage(), _load_fixture(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado() (+11 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+40 more)

### Community 24 - "Any"
Cohesion: 0.13
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 25 - ".alive"
Cohesion: 0.07
Nodes (11): _bando_del(), _defensa_del_bando(), _oportunidad_contra_bando(), _objetivos_impel(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _armas_melee_de() (+3 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "Puntos de extensión de dnd_sim"
Cohesion: 0.10
Nodes (5): _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), 6.2 Cómo se traduce una habilidad a código (convenciones vigentes), Puntos de extensión de dnd_sim

### Community 28 - "Combatant"
Cohesion: 0.06
Nodes (11): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+3 more)

### Community 29 - "saving_throw"
Cohesion: 0.04
Nodes (31): _objetivo_enganche(), valid_targets(), _log_target(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), apply_damage_modifiers() (+23 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighting_spirit_temp_hp(), fighting_spirit_uses(), giants_might_die_sides() (+21 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.17
Nodes (13): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_se_activa_si_el_pick_dice_no() (+5 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "test_lair.py"
Cohesion: 0.07
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo() (+25 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "pj_3"
Cohesion: 0.10
Nodes (13): apply_samurai(), SamuraiFeatures, test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab() (+5 more)

### Community 37 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (20): ability_mod(), normalize_ability(), normalize_tool(), DamageType, parse_damage_type(), proficiency_bonus(), _clean(), normalize_skill() (+12 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (22): ConditionAction, RepeatSave, _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+14 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "parse_escape"
Cohesion: 0.18
Nodes (5): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_el_fixture_de_la_constriccion_tiene_escape_y_avisa_de_grappled()

### Community 43 - "pick"
Cohesion: 0.04
Nodes (42): __dir__(), __getattr__(), roll_dice(), log_line(), pick(), sample(), _invoke_policy(), _pasada() (+34 more)

### Community 44 - "legendary_phase"
Cohesion: 0.17
Nodes (22): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_no_actua_si_el_combate_ya_terminado() (+14 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.10
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "Condition"
Cohesion: 0.18
Nodes (27): Condition, attack_modifiers(), ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar() (+19 more)

### Community 47 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (17): d20(), roll_d20(), ExtendRageAction, SpikedArmorAction, FormOfTheBeast, ActionSurgeAction, _en_5_pies(), _es_aliado() (+9 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (18): _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+10 more)

### Community 49 - "test_death.py"
Cohesion: 0.12
Nodes (21): combat_finished(), living_teams(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno(), _BonusQueAnota, _npc() (+13 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (40): ability_check(), attempt_escapes(), EscapeCheck, _prueba(), test_la_guia_suma_un_d4_a_una_prueba_y_no_se_consume(), _check_fijo(), _ctx(), _data() (+32 more)

### Community 51 - "consumir_marcas"
Cohesion: 0.13
Nodes (22): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador(), _marca_con() (+14 more)

### Community 52 - "test_loader_actions.py"
Cohesion: 0.18
Nodes (13): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "apply_condition"
Cohesion: 0.08
Nodes (36): apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), ctx_5(), _ghoul(), _InmuneMientrasActivo (+28 more)

### Community 57 - "random"
Cohesion: 0.08
Nodes (51): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (49): umbral_critico(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+41 more)

### Community 61 - "test_damage.py"
Cohesion: 0.10
Nodes (20): _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+12 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "traits/__init__.py"
Cohesion: 0.06
Nodes (10): HeatedBody, Parry, TurnResistance, aliados_capaces(), _condicion_posicional(), MartialAdvantage, PackTactics, SuperiorInvisibility (+2 more)

### Community 64 - "PlayerCharacter"
Cohesion: 0.16
Nodes (14): PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_attack_roll_log_modifier(), test_un_monstruo_con_hechizos_conserva_sus_resultados_con_semilla_fija(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+6 more)

### Community 65 - "attack_roll"
Cohesion: 0.07
Nodes (44): attack_roll(), apply_rune_knight(), _escudo_partida(), _fuego(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube() (+36 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.04
Nodes (117): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_fijo(), _bm() (+109 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.10
Nodes (30): fighter_extra_attacks_for(), apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+22 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.14
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "test_fighter.py"
Cohesion: 0.09
Nodes (43): second_wind_uses(), _action_surge(), _ctx(), _ctx_recursos(), _fighter(), _objetivo(), _RngMax, _save_fallada() (+35 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.15
Nodes (19): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+11 more)

### Community 73 - "abilities_2"
Cohesion: 0.15
Nodes (23): ability_check_bonus(), test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+15 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.12
Nodes (12): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN (+4 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "SpellSlots"
Cohesion: 0.19
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_sobrecarga_elige_entre_los_espacios_disponibles_con_pick(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 78 - "test_enlarge.py"
Cohesion: 0.16
Nodes (20): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice() (+12 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.12
Nodes (21): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark() (+13 more)

### Community 81 - "Regeneration"
Cohesion: 0.17
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 82 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 83 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 84 - "_trait"
Cohesion: 0.20
Nodes (22): _aliado(), _check_fallada(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+14 more)

### Community 85 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "loader.py"
Cohesion: 0.03
Nodes (54): is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+46 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.08
Nodes (37): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+29 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 95 - "pj_1"
Cohesion: 0.11
Nodes (35): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido() (+27 more)

### Community 96 - "test_parry.py"
Cohesion: 0.13
Nodes (30): _declara_uso(), _entradas(), parse_traits(), ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20() (+22 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "_pj_lanzador"
Cohesion: 0.26
Nodes (14): construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir(), test_la_concentracion_se_pierde_al_quedar_incapacitado() (+6 more)

### Community 99 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 100 - "load_monster"
Cohesion: 0.06
Nodes (29): _armor_class_value(), load_monster(), _parse_condition_immunities(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+21 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.16
Nodes (10): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (27): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+19 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "DamageTransfer"
Cohesion: 0.23
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.13
Nodes (28): D20Result, RollMode, Attack, test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+20 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (71): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, falla() (+63 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "test_ancestral_guardian.py"
Cohesion: 0.09
Nodes (26): AncestralGuardianFeatures, apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado() (+18 more)

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (33): _avisar_ganchos_de_turno(), BloodFrenzy, _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba (+25 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 114 - "_duelo"
Cohesion: 0.25
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "dorado.py"
Cohesion: 0.33
Nodes (6): calcular(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

### Community 118 - "combat/__init__.py"
Cohesion: 0.19
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 120 - "ClassDef"
Cohesion: 0.28
Nodes (6): ClassDef, register_class(), _registrar_mago_falso(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 123 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (10): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 125 - "test_skills.py"
Cohesion: 0.07
Nodes (29): skill_ability(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check() (+21 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (76): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+68 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "apply_psi_warrior"
Cohesion: 0.25
Nodes (5): apply_psi_warrior(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 129 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 133 - "wild_magic.py"
Cohesion: 0.11
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 137 - "TurnResources"
Cohesion: 0.06
Nodes (20): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), TurnResources, HealAction, _romper_invisibilidad_al_lanzar() (+12 more)

### Community 139 - "Deep-research specialist"
Cohesion: 0.15
Nodes (12): Anti-patterns, Deep-research specialist, Identity, Language, Output format, Phase 1 - MCP-first (Context7 → DeepWiki → Grep), Phase 2 - Web validation (only if MCP gaps remain), Phase 3 - Cross-validation (+4 more)

### Community 140 - "Design System Implementation"
Cohesion: 0.15
Nodes (12): Anti-patterns, Design System Implementation, Figma Variable Mapping, Format Standards (May 2026), Output, Preferred FSD Placement, Purpose, Quality Rules (+4 more)

### Community 143 - "ry-sec-review"
Cohesion: 0.15
Nodes (12): Anti-patterns, Finding Format, Inputs To Establish, Output, OWASP Review Coverage, Purpose, Review Style, Review Workflow (+4 more)

### Community 146 - "Serena Memory Sync"
Cohesion: 0.17
Nodes (11): Memory Body Template, Memory Structure, Output, Purpose, Quality Rules, Serena Memory Sync, Stored Locations, Sync Workflow (+3 more)

### Community 147 - "agent"
Cohesion: 0.18
Nodes (11): agent, build, compaction, plan, summary, title, mode, temperature (+3 more)

### Community 149 - "FSD Frontend Architecture"
Cohesion: 0.18
Nodes (10): Anti-patterns, Design Placement, Figma And Generated Code, FSD Frontend Architecture, Import Rule, Layers, Output, Public API Rule (+2 more)

### Community 150 - "Abilities"
Cohesion: 0.18
Nodes (19): Abilities, begin_turn(), test_las_condiciones_incapacitantes_fallan_fue_y_des_sin_tirar_dados(), test_sin_condiciones_el_dano_no_cambia(), test_un_petrificado_resiste_y_el_log_lo_dice(), _ctx(), _datos(), _pj() (+11 more)

### Community 152 - "@opencode-ai/plugin"
Cohesion: 0.20
Nodes (4): RyShellStrategy(), log(), HINTS, @opencode-ai/plugin

### Community 153 - "Design Validation"
Cohesion: 0.20
Nodes (9): Anti-patterns, Browser Evidence, Design Validation, Done Criteria, Output, Purpose, Required Checks, Validation Workflow (+1 more)

### Community 154 - "Figma To Code"
Cohesion: 0.20
Nodes (9): Anti-patterns, Asset Rule, Figma To Code, Output, Pixel-Perfect Requirements, Purpose, Source Of Truth, When To Use (+1 more)

### Community 155 - "Serena Code Workflow"
Cohesion: 0.20
Nodes (9): Anti-patterns, Indexing And Project Discovery, Output, Purpose, Quality Rules, Serena Code Workflow, Tool Priority (edit), Tool Priority (read) (+1 more)

### Community 157 - "Dependency Compatibility Policy"
Cohesion: 0.22
Nodes (8): Anti-patterns, Compatibility Checks, Dependency Compatibility Policy, May 2026 Supply Chain Standards, Package Manager Defaults (May 2026), Purpose, Rejection Criteria, Selection Rules

### Community 158 - "Instruction Docs Sync"
Cohesion: 0.22
Nodes (8): Freshness Rules, Instruction Docs Sync, Output, Purpose, Required Files, Source Of Truth, Validation Checklist, Workflow

### Community 159 - "OWASP Top 10 Implementation Guidance"
Cohesion: 0.22
Nodes (8): Anti-patterns, Behavior, Implementation Checklist, Output, OWASP Top 10 2025 Map, OWASP Top 10 Implementation Guidance, Purpose, When To Use

### Community 160 - "ry-start"
Cohesion: 0.22
Nodes (8): Automatic Helper Routing, Context Sufficiency, Deploy Intent Routing, Non-Negotiables, Purpose, Reviewer Opt-In, ry-start, Workflow

### Community 161 - "github"
Cohesion: 0.25
Nodes (8): enabled, headers, timeout, type, url, Authorization, X-MCP-Toolsets, github

### Community 162 - "ry-flow-hooks.ts"
Cohesion: 0.32
Nodes (5): CC_REGEX, getBashCommand(), getBashOutput(), RyFlowHooks(), log()

### Community 163 - "ry-system-context.ts"
Cohesion: 0.39
Nodes (7): BranchHeadCache, cacheByDirectory, getBranchAndHead(), readGitOutput(), RySystemContext(), log(), sanitizeRuntimeStamp()

### Community 164 - "Architecture Boundaries"
Cohesion: 0.25
Nodes (7): ADR Triggers, Anti-patterns, Architecture Boundaries, Backend (VSA + Hexagonal + Modular Monolith), Default Architecture (May 2026), Frontend And Client UI (FSD), Purpose

### Community 165 - "cmux-orchestrator"
Cohesion: 0.25
Nodes (7): Authority, cmux-orchestrator, Current Implementation Status, Forbidden Delegation Patterns, Head Duties, Native Adapter Notes, Worker Wake-Up Shape

### Community 166 - "cmux-worker"
Cohesion: 0.25
Nodes (7): cmux-worker, Current Implementation Status, Forbidden Actions, Native Adapter Notes, Required Runtime Identity, Task Authority, Worker Duties

### Community 167 - "LSP Routing"
Cohesion: 0.25
Nodes (7): Anti-patterns, Default Decisions, LSP Routing, Purpose, Routing Rules, Runtime Safety, When To Use

### Community 168 - "Quality-First Engineering"
Cohesion: 0.25
Nodes (7): Anti-patterns, Conventional Commits, Core Rules, Hard Bans, Purpose, Quality-First Engineering, Scope Policy

### Community 169 - "ry-design"
Cohesion: 0.25
Nodes (7): Anti-patterns, Output, Purpose, Rules, ry-design, When To Use, Workflow

### Community 170 - "Flow Architecture Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Architecture Review, Identity, Output Format, Review Focus, Workflow

### Community 171 - "Flow Consistency Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Consistency Review, Identity, Output Format, Review Focus, Workflow

### Community 172 - "Flow Integration Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Integration Review, Identity, Output Format, Review Focus, Workflow

### Community 173 - "Flow Quality Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Quality Review, Identity, Output Format, Review Focus, Workflow

### Community 174 - "Flow Security Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Security Review, Identity, Output Format, Review Focus, Workflow

### Community 175 - "Flow Verification Review"
Cohesion: 0.29
Nodes (6): Anti-patterns, Flow Verification Review, Identity, Output Format, Review Focus, Workflow

### Community 176 - "context7"
Cohesion: 0.29
Nodes (7): enabled, headers, timeout, type, url, CONTEXT7_API_KEY, context7

### Community 177 - "sequential-thinking"
Cohesion: 0.29
Nodes (7): DISABLE_THOUGHT_LOGGING, sequential-thinking, command, enabled, environment, timeout, type

### Community 178 - "ry-tools.ts"
Cohesion: 0.33
Nodes (4): buildTools(), RyTools(), ScriptResult, TOOL_BUDGETS

### Community 179 - "Flow Post-Task Sync"
Cohesion: 0.29
Nodes (6): Flow Post-Task Sync, Loop Guard, Output, Purpose, Repository Context, Workflow

### Community 180 - "LSP Health Check"
Cohesion: 0.29
Nodes (6): Anti-patterns, Default LSP Availability, LSP Health Check, Output, Purpose, Workflow

### Community 181 - "ry-deploy"
Cohesion: 0.29
Nodes (6): Deploy Contract Reference, No Fake Success, Output, Purpose, ry-deploy, Workflow

### Community 182 - "ry-init"
Cohesion: 0.29
Nodes (6): Output, Purpose, Role Declaration (Orchestrator), ry-init, Scope Rules, Workflow

### Community 183 - "ry-repair"
Cohesion: 0.29
Nodes (6): Mode Selection, Non-Negotiables, Output, Purpose, ry-repair, Workflow

### Community 184 - "ry-review"
Cohesion: 0.29
Nodes (6): Output, Purpose, Review Target Parsing, Reviewer Tracks, ry-review, Workflow

### Community 185 - "Serena LSP Integration"
Cohesion: 0.29
Nodes (6): Anti-patterns, Configuration Policy, Purpose, Serena LSP Integration, Serena Tool Priority, Workflow

### Community 186 - "Verification Quality Gates"
Cohesion: 0.29
Nodes (6): Anti-patterns, Gate Selection, May 2026 Tooling Defaults, No Fake Green, Purpose, Verification Quality Gates

### Community 187 - "ry-command-audit.ts"
Cohesion: 0.53
Nodes (5): ADR-0009, ensureDir(), parentDir(), RyCommandAudit(), sanitizeArgs()

### Community 188 - "ry-env-protection.ts"
Cohesion: 0.40
Nodes (4): ALLOWED_ENV_EXTENSIONS, BLOCKED_PATTERNS, isSensitivePath(), RyEnvProtection()

### Community 189 - "ry-permission-events.ts"
Cohesion: 0.47
Nodes (5): PermissionEvent, RyPermissionEvents(), log(), short(), text()

### Community 190 - "Implementation Discipline"
Cohesion: 0.33
Nodes (5): Anti-patterns, Implementation Discipline, Purpose, Reuse And Abstraction, Workflow

### Community 191 - "LSP Setup"
Cohesion: 0.33
Nodes (5): Anti-patterns, Install Profile Reference, LSP Setup, Purpose, Rules

### Community 192 - "Project Instructions Policy"
Cohesion: 0.33
Nodes (5): Agent-Only Files And tracked context, Anti-patterns, Project Instructions Policy, Purpose, Rules

### Community 193 - "ry-newp"
Cohesion: 0.33
Nodes (5): Output, Purpose, ry-newp, Serena Memory Seeds, Workflow

### Community 194 - "ry-rules-review"
Cohesion: 0.33
Nodes (5): Anti-patterns, Finding Format, Purpose, ry-rules-review, Workflow

### Community 195 - "Tech Research"
Cohesion: 0.33
Nodes (5): Anti-patterns, Output Style, Tech Research, When to Use, Workflow

### Community 196 - "Web Research"
Cohesion: 0.33
Nodes (5): Anti-patterns, Output Style, Web Research, When to Use, Workflow

### Community 199 - "deepwiki"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, deepwiki

### Community 200 - "figma"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, figma

### Community 201 - "grep"
Cohesion: 0.40
Nodes (5): enabled, timeout, type, url, grep

### Community 202 - "openai-docs"
Cohesion: 0.40
Nodes (5): openai-docs, enabled, timeout, type, url

### Community 203 - "shadcn"
Cohesion: 0.40
Nodes (5): shadcn, command, enabled, timeout, type

### Community 204 - "ry-bootstrap.ts"
Cohesion: 0.50
Nodes (4): readMcpNames(), RyBootstrap(), log(), STATIC_REVIEWERS

### Community 205 - "Browser Debug"
Cohesion: 0.50
Nodes (3): Browser Debug, Mandatory CloakBrowser Boundary, Workflow

### Community 206 - "Browser Tool Routing"
Cohesion: 0.50
Nodes (3): Browser Tool Routing, Mandatory CloakBrowser Boundary, Routing

### Community 207 - "Browser Validation"
Cohesion: 0.50
Nodes (3): Browser Validation, Mandatory CloakBrowser Boundary, Workflow

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2066 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `_RngExplota`, `AttackRange`, `inflict_damage`, `test_wild_magic.py`, `_mon`, `abilities_4`, `test_spells.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_legendary.py`, `test_utility.py`, `Monster`, `test_eldritch_knight.py`, `test_giant.py`, `test_samurai.py`, `apply_class`, `combat/attack.py`, `Abilities`, `apply_barbarian`, `test_attach.py`, `Combatant`, `main.py`, `pj_3`, `dnd_sim/__init__.py`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_magic_resistance.py`, `test_mastery.py`, `pick`, `Condition`, `test_psi_warrior.py`, `test_death.py`, `test_checks_escapes.py`, `consumir_marcas`, `test_beast.py`, `random`, `test_champion.py`, `test_damage.py`, `PlayerCharacter`, `attack_roll`, `test_battle_master.py`, `apply_fighter`, `test_fighter.py`, `psionic_dice_count`, `abilities_2`, `test_enlarge.py`, `test_undead_fortitude.py`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `test_extra_damage.py`, `test_pack_tactics.py`, `loader.py`, `test_conditions.py`, `pj_1`, `test_parry.py`, `load_monster`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_ancestral_guardian.py`, `test_traits.py`, `_duelo`, `test_azer.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09061224489795919 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `pick` to `test_world_tree.py`, `wild_magic.py`, `test_spells.py`, `DamageTransfer`, `StormHeraldFeatures`, `RuneKnightFeatures`, `Puntos de extensión de dnd_sim`, `.on_rage_start`, `saving_throw`, `fighter.py`, `.survives_at_zero_hp`, `pj_3`, `dnd_sim/__init__.py`, `.on_reduced_to_zero_hp`, `BarbarianFeatures`, `rules/classes/__init__.py`, `apply_condition`, `random`, `BerserkerFeatures`, `traits/__init__.py`, `.on_rage_end`, `WildHeartFeatures`, `.reduce_damage_to_allies`, `WildMagicFeatures`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `Regeneration`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `loader.py`, `BeastFeatures`, `test_parry.py`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `test_zealot.py`, `Any`, `.extra_actions`, `test_ancestral_guardian.py`, `.defensive_ac_bonus`, `.defensa_ante_ataque`, `GiantFeatures`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.grant_attack_modifiers`, `.modify_incoming_damage`, `test_traits.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `inflict_damage` be split into smaller, more focused modules?**
  _Cohesion score 0.06648936170212766 - nodes in this community are weakly interconnected._
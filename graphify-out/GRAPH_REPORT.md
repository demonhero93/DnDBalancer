# Graph Report - DnDBalancer  (2026-11-22)

## Corpus Check
- 338 files · ~296,283 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 3, .lock 1, .ini 1)

## Summary
- 5591 nodes · 18681 edges · 244 communities (182 shown, 62 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 1371 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5f5189ef`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- test_loader_actions.py
- AttackRange
- _atacado
- test_wild_magic.py
- test_wild_heart.py
- test_rune_knight.py
- legendary_phase
- test_psi_warrior.py
- test_spells.py
- test_legendary.py
- test_giant.py
- test_utility.py
- _arquero
- loader.py
- test_eldritch_knight.py
- _ejecuta
- apply_battle_master
- test_samurai.py
- test_races.py
- apply_class
- attack_roll
- ActionUsage
- apply_barbarian
- test_parry.py
- _de
- test_attach.py
- _invocada
- Monster
- psionic_dice_count
- roll_modifiers.py
- test_pack_tactics.py
- _parchea_campo
- test_lair.py
- PJSpellAction
- traits/__init__.py
- test_arcane_archer.py
- test_skills.py
- SpellSlots
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- ActionType
- capas.py
- TelekineticMasterAction
- Condition
- BattleMasterFeatures
- _pj
- _build_party
- test_checks_escapes.py
- Any
- test_area.py
- test_beast.py
- test_condition_immunities.py
- TurnResources
- test_champion.py
- ArcaneArcherFeatures
- PlayerCharacter
- compilerOptions
- StormHeraldFeatures
- test_battle_master.py
- _ExplotaSiUsaRng
- test_backgrounds.py
- lsp
- apply_fighter
- apply_cavalier
- _trait
- _bajo_golpe
- multiattack_parser.py
- test_death.py
- ConditionTracker
- AGENTS.md
- _ctx_recursos
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- run_combat
- pathlib
- test_proficiency.py
- _con_estilo
- consumir_marcas
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- simulate
- normalize_ability
- CombatContext
- permission
- load_monster
- test_storm_herald.py
- test_relentless.py
- _carga
- FeintingAttackAction
- TODO — DnDBalancer / dnd_sim
- dnd_sim/__init__.py
- test_sustituir_ataque.py
- Rune Knight (TCE)
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- inflict_damage
- load_class_spell_list
- Attack
- test_zealot.py
- _escudo_partida
- apply_rune_knight
- roll_initiative
- RollMode
- test_loader.py
- Any
- _RngSi
- CombatState
- flow-memory-sync - fact-only Serena memory synchronization
- MultiattackAction
- test_multiattack.py
- mcp
- superiority_dice_count
- package.json
- test_superior_invisibility.py
- aplicar_lanzamiento
- _especial
- test_piercing_k_uniforme_y_atacante_nunca_es_objetivo
- test_cavalier.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- save_modifiers
- pick
- AGENTS.md — DnDBalancer / dnd_sim
- Combatant
- _clamp
- _golpe_sin_armas
- _contexto_de_reaccion
- spell_parser.py
- Deep-research specialist
- Design System Implementation
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ry-sec-review
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- Serena Memory Sync
- agent
- test_sustitucion_hace_un_solo_par_de_picks
- FSD Frontend Architecture
- medir.py
- @opencode-ai/plugin
- Design Validation
- Figma To Code
- Serena Code Workflow
- dorado.py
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
- test_el_patron_de_texto_libre_esta_validado_contra_los_fixtures
- test_la_resistencia_funciona_en_todas_las_rutas

## God Nodes (most connected - your core abstractions)
1. `Attack` - 289 edges
2. `Monster` - 246 edges
3. `Condition` - 244 edges
4. `attack_roll()` - 235 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `Abilities` - 178 edges
8. `apply_fighter()` - 169 edges
9. `PlayerCharacter` - 156 edges
10. `pick()` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `0. Contexto` --references--> `pick()`  [INFERRED]
  docs/PROMPT_OPTIMIZACION_OPENCODE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `PENDIENTES CONOCIDOS` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (244 total, 62 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.12
Nodes (38): _abilities(), _aliado(), _barbaro(), _ctx(), _decision(), _elige_candidato(), espia(), _furia() (+30 more)

### Community 1 - "test_loader_actions.py"
Cohesion: 0.09
Nodes (20): _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn(), _area_action(), _data(), _load() (+12 more)

### Community 2 - "AttackRange"
Cohesion: 0.11
Nodes (50): AttackRange, RageAction, apply_berserker(), IntimidatingPresenceAction, _abilities(), _barbaro(), _berserker(), _ctx() (+42 more)

### Community 3 - "_atacado"
Cohesion: 0.11
Nodes (21): _accion_feinting(), _atacado(), _parry(), _RngNo, _RngSi, test_feinting_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_feinting_sin_datos_es_inelegible_sin_rng(), test_goading_attack_no_marca_si_pasa_la_salvacion() (+13 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.07
Nodes (67): apply_wild_magic(), WildSurgeAction, _abilities(), _aliado(), _ataque_fijo(), _barbaro(), _ctx(), _danio_al_aliado() (+59 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.09
Nodes (44): apply_wild_heart(), _en_5_pies(), WildHeartFeatures, _abilities(), _aliado(), _barbaro(), _ctx(), _furia() (+36 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (34): _accion_storm(), _fuego(), _pick(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+26 more)

### Community 7 - "legendary_phase"
Cohesion: 0.13
Nodes (28): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_convierte_fallos_automaticos() (+20 more)

### Community 8 - "test_psi_warrior.py"
Cohesion: 0.13
Nodes (18): apply_psi_warrior(), _abilities(), _firmas(), _pj(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error() (+10 more)

### Community 9 - "test_spells.py"
Cohesion: 0.06
Nodes (60): build_spell_actions(), parse_spell(), parse_spellcasting(), SpellFixedDamageAction, spell_action(), Spellcasting, _ctx(), _desde_fixture() (+52 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.11
Nodes (27): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+19 more)

### Community 11 - "test_giant.py"
Cohesion: 0.13
Nodes (33): apply_giant(), MightyImpelAction, _abilities(), _barbaro(), _ctx(), _furia(), _giant(), _mon() (+25 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (30): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), DodgeAction, hay_utilitaria_accion(), _orden_tamano() (+22 more)

### Community 13 - "_arquero"
Cohesion: 0.10
Nodes (31): _arco(), _arquero(), _ctx_curving(), _curving(), _RngExplota, _RngNo, test_accion_curving_se_anade_desde_el_nivel_7(), test_arcane_shot_crea_usos_por_nivel() (+23 more)

### Community 14 - "loader.py"
Cohesion: 0.04
Nodes (35): is_area_action(), parse_attach_effects(), parse_range_type(), _check_fields(), _construir(), _error(), load_lair(), _coincide_nombre() (+27 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (56): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), modificar_salvacion(), _ctx(), _ek(), _lista(), _orco() (+48 more)

### Community 16 - "_ejecuta"
Cohesion: 0.14
Nodes (18): _ejecuta(), _mods(), _RngFalla, test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+10 more)

### Community 17 - "apply_battle_master"
Cohesion: 0.08
Nodes (36): maneuvers_known_count(), apply_battle_master(), _abilities(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _pj() (+28 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (48): fighting_spirit_uses(), apply_samurai(), _abilities(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo() (+40 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (26): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _abilities(), _fiendish_legacy() (+18 more)

### Community 20 - "apply_class"
Cohesion: 0.16
Nodes (18): apply_class(), ClassDef, normalize_class_name(), register_class(), _abilities(), _firmas(), _pj(), test_apply_class_ancestral_equivalente_a_los_apply_suelto() (+10 more)

### Community 21 - "attack_roll"
Cohesion: 0.07
Nodes (28): Cavalier (XGE), _actualizar_distancia(), _agrandado(), _apply_condition_riders(), attack_roll(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano() (+20 more)

### Community 22 - "ActionUsage"
Cohesion: 0.08
Nodes (26): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _load_fixture(), _player() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (53): extra_attacks_for(), rage_uses(), apply_barbarian(), CheckModifiers, SaveModifiers, _abilities(), _ctx(), _pj() (+45 more)

### Community 24 - "test_parry.py"
Cohesion: 0.07
Nodes (55): _entradas(), parse_traits(), _aliado(), _ctx(), _datos(), _espada(), _hobgoblin(), _pj() (+47 more)

### Community 25 - "_de"
Cohesion: 0.04
Nodes (13): _contexto(), _armas_melee_de(), BerserkerFeatures, GiantFeatures, _objetivos_impel(), _con_beneficio(), _en_60_pies(), _es_aliado() (+5 more)

### Community 26 - "test_attach.py"
Cohesion: 0.13
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos(), _enganche() (+20 more)

### Community 27 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+4 more)

### Community 28 - "Monster"
Cohesion: 0.14
Nodes (25): Monster, _abilities(), _disparo(), _RngFalla, test_banishing_arrow_falla_la_salvacion_y_deja_incapacitado(), test_banishing_arrow_salvacion_exitosa_no_aplica_condicion(), test_beguiling_arrow_hechiza_y_termina_si_el_aliado_ataca(), test_beguiling_sin_aliados_no_tira_salvacion() (+17 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.12
Nodes (13): psionic_dice_count(), _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+5 more)

### Community 30 - "roll_modifiers.py"
Cohesion: 0.07
Nodes (22): _clean(), normalize_skill(), skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+14 more)

### Community 31 - "test_pack_tactics.py"
Cohesion: 0.23
Nodes (14): _aliado(), _ctx(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.18
Nodes (12): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+4 more)

### Community 33 - "test_lair.py"
Cohesion: 0.06
Nodes (34): LairAction, LegendaryState, _ctx(), _dragon(), _enemigo(), lairs_dir(), _orden_con(), _pj() (+26 more)

### Community 35 - "traits/__init__.py"
Cohesion: 0.04
Nodes (17): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+9 more)

### Community 36 - "test_arcane_archer.py"
Cohesion: 0.11
Nodes (22): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), CurvingShotAction, _firmas(), _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer() (+14 more)

### Community 37 - "test_skills.py"
Cohesion: 0.08
Nodes (27): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _abilities(), _ctx(), _load_fixture(), _pj() (+19 more)

### Community 38 - "SpellSlots"
Cohesion: 0.13
Nodes (24): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _ctx(), _enemigo(), _pj_lanzador(), _registrar_mago_falso() (+16 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (27): ConditionAction, RepeatSave, _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa() (+19 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, _rasgo(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.07
Nodes (60): Abilities, apply_condition(), end_turn(), _label(), resolve_attack_range(), _ataque(), _ctx(), _data() (+52 more)

### Community 43 - "ActionType"
Cohesion: 0.05
Nodes (19): rage_damage(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), _objetivo_enganche(), valid_targets() (+11 more)

### Community 44 - "capas.py"
Cohesion: 0.14
Nodes (9): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver(), generar(), main(), _nombres_publicos() (+1 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (15): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+7 more)

### Community 46 - "Condition"
Cohesion: 0.18
Nodes (28): Condition, attack_modifiers(), test_esquivar_da_desventaja_ataques_y_ventaja_en_destreza(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _ctx(), _datos() (+20 more)

### Community 47 - "BattleMasterFeatures"
Cohesion: 0.10
Nodes (6): Battle Master (PHB 2024), _aliados_elegibles(), _armas_melee_propias(), _armas_propias(), BattleMasterFeatures, 6.2 Cómo se traduce una habilidad a código (convenciones vigentes)

### Community 48 - "_pj"
Cohesion: 0.08
Nodes (29): _abilities(), _ctx(), _EspiaPrueba, _EspiaSalvacion, _pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+21 more)

### Community 49 - "_build_party"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): attempt_escapes(), EscapeCheck, begin_turn(), _ataque(), _check_fijo(), _fake(), _ctx(), _data() (+39 more)

### Community 51 - "Any"
Cohesion: 0.07
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 52 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (70): WeaponAttackAction, apply_beast(), BeastFeatures, CallTheHuntBonus, _habilitar_armas_naturales(), _abilities(), _barb(), _beast() (+62 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.11
Nodes (17): _ctx(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+9 more)

### Community 57 - "TurnResources"
Cohesion: 0.07
Nodes (67): TurnResources, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj() (+59 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (57): champion_crit_threshold(), heroic_rally_amount(), evaluar_d20(), umbral_critico(), _abilities(), _champion(), _fighter(), _firmas() (+49 more)

### Community 60 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 61 - "PlayerCharacter"
Cohesion: 0.08
Nodes (34): _tag_modificadores(), PlayerCharacter, _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage() (+26 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 64 - "StormHeraldFeatures"
Cohesion: 0.11
Nodes (4): _dado_mar(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 65 - "test_battle_master.py"
Cohesion: 0.11
Nodes (25): superiority_die_sides(), _accion_rally(), _commanda(), _firmas(), _sustituye(), test_apply_class_equivalente_a_apply_battle_master(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_con_relentless_no_gasta_dado() (+17 more)

### Community 66 - "_ExplotaSiUsaRng"
Cohesion: 0.10
Nodes (26): _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _ripostea_directa(), _RngIdx, test_el_ataque_de_reaccion_no_activa_maniobras_de_sesion_1(), test_el_uso_no_se_gasta_si_no_se_ejecuta(), test_en_un_fallo_sin_precision_cero_rng() (+18 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (19): Background, normalize_tool(), _add(), load_background(), parse_background(), _abilities(), _pj(), test_apply_background_añade_las_competencias() (+11 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.09
Nodes (37): apply_fighter(), maestria_de(), _abilities(), _firmas(), _pj(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate() (+29 more)

### Community 70 - "apply_cavalier"
Cohesion: 0.10
Nodes (19): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), _firmas(), _pj(), test_apply_cavalier_exige_la_clase_fighter() (+11 more)

### Community 71 - "_trait"
Cohesion: 0.14
Nodes (36): _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+28 more)

### Community 72 - "_bajo_golpe"
Cohesion: 0.18
Nodes (18): _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 73 - "multiattack_parser.py"
Cohesion: 0.18
Nodes (5): _extract_multiattack_alternatives(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 74 - "test_death.py"
Cohesion: 0.16
Nodes (16): _BonusQueAnota, _ctx(), _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+8 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "_ctx_recursos"
Cohesion: 0.21
Nodes (9): _action_surge(), _ctx_recursos(), _RngBajo, test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+1 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.14
Nodes (25): doblar_dados(), _accion(), _ataque(), _ctx(), _datos(), _duergar(), _ogro(), _pj() (+17 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (19): Psi Warrior (PHB 2024), bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+11 more)

### Community 81 - "run_combat"
Cohesion: 0.16
Nodes (11): combat_finished(), living_teams(), CombatResult, run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno() (+3 more)

### Community 82 - "pathlib"
Cohesion: 0.19
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 83 - "test_proficiency.py"
Cohesion: 0.15
Nodes (21): ability_check_bonus(), _abilities(), _pj(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+13 more)

### Community 84 - "_con_estilo"
Cohesion: 0.14
Nodes (20): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+12 more)

### Community 85 - "consumir_marcas"
Cohesion: 0.18
Nodes (19): consumir_marcas(), _abilities(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada() (+11 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+16 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 90 - "simulate"
Cohesion: 0.14
Nodes (12): _percentil(), print_report(), simulate(), build_parser(), main(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), test_reproducibilidad_con_leyendas_y_resistencia() (+4 more)

### Community 92 - "CombatContext"
Cohesion: 0.07
Nodes (13): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction, SpellStateAction, dado_por_nivel() (+5 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "load_monster"
Cohesion: 0.10
Nodes (24): load_monster(), _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad() (+16 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.13
Nodes (37): _abilities(), _aliado(), _barbaro(), _ctx(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald() (+29 more)

### Community 96 - "test_relentless.py"
Cohesion: 0.17
Nodes (13): Relentless, _ctx(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos() (+5 more)

### Community 97 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.17
Nodes (10): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificación, Hechizos de PJ: pendientes reales, PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (31): Champion (PHB 2024), ability_mod(), fighting_spirit_temp_hp(), d20(), roll_d20(), _extract(), first_target_policy(), random_policy() (+23 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (14): Arcane Archer (XGE), _sustituir_ataque(), AtaqueSustituido, test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _abilities(), _blanco(), _pj(), _RasgoQueSustituye (+6 more)

### Community 102 - "Rune Knight (TCE)"
Cohesion: 0.11
Nodes (16): Rune Knight (TCE), giants_might_die_sides(), giants_might_uses(), runes_known_count(), GiantsMightAction, _giant_pj(), _runas_sin_fuego(), test_giant_might_da_ventaja_solo_en_fuerza() (+8 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "inflict_damage"
Cohesion: 0.03
Nodes (40): parse_damage_type(), _log_target(), _sombra(), _cd_ataque(), _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_ataque_especial_marca(), _hooks() (+32 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.13
Nodes (24): D20Result, Attack, espia(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20(), test_el_motor_decide_y_gasta_el_dado_en_el_ataque() (+16 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (88): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, falla(), espia(), stub(), stub() (+80 more)

### Community 108 - "_escudo_partida"
Cohesion: 0.12
Nodes (14): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+6 more)

### Community 109 - "apply_rune_knight"
Cohesion: 0.10
Nodes (20): rune_uses(), apply_rune_knight(), _nube_partida(), _parchea_nube(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+12 more)

### Community 110 - "roll_initiative"
Cohesion: 0.25
Nodes (7): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa()

### Community 111 - "RollMode"
Cohesion: 0.07
Nodes (32): RollMode, _avisar_ganchos_de_turno(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba (+24 more)

### Community 112 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 113 - "Any"
Cohesion: 0.22
Nodes (4): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion()

### Community 114 - "_RngSi"
Cohesion: 0.12
Nodes (11): _RngSi, test_arcane_shot_se_aplica_una_sola_vez_por_turno(), test_arcane_shot_se_gasta_un_uso_al_aplicar(), test_daño_de_arcane_shot_es_2d6_antes_del_18(), _dado(), test_daño_de_arcane_shot_es_4d6_desde_el_18(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_piercing_gasta_el_uso_al_sustituir() (+3 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "test_superior_invisibility.py"
Cohesion: 0.30
Nodes (12): remove_invisibility_on_action(), _accion(), _ctx(), _pixie(), _pj(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse() (+4 more)

### Community 123 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (14): Hechizos de PJ (PHB 2024), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, _def_mago_falso(), _guerrero(), _lista_a6(), _oleada() (+6 more)

### Community 124 - "_especial"
Cohesion: 0.26
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.10
Nodes (39): cavalier_mark_extra_damage(), _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), _RngExplota, test_daño_extra_del_ataque_especial_es_el_nivel_entre_dos() (+31 more)

### Community 128 - "save_modifiers"
Cohesion: 0.24
Nodes (9): save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 129 - "pick"
Cohesion: 0.03
Nodes (21): Samurai (XGE), pick(), _invoke_policy(), _pasada(), actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), _sustituir_ataque_por_hechizo() (+13 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "Combatant"
Cohesion: 0.11
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Eldritch Knight (PHB 2024), Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 132 - "_clamp"
Cohesion: 0.12
Nodes (11): action_surge_uses(), _clamp(), fighter_extra_attacks_for(), indomitable_uses(), second_wind_uses(), weapon_mastery_count(), test_action_surge_usos_por_nivel_son_1_y_2(), test_indomitable_usos_por_nivel_son_1_2_y_3() (+3 more)

### Community 137 - "spell_parser.py"
Cohesion: 0.05
Nodes (24): Paquetes con fachada, _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with(), _avisar() (+16 more)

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

### Community 150 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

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

### Community 156 - "dorado.py"
Cohesion: 0.33
Nodes (6): calcular(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2062 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `AttackRange`, `Combatant`, `test_wild_magic.py`, `_golpe_sin_armas`, `test_wild_heart.py`, `_atacado`, `test_psi_warrior.py`, `test_spells.py`, `test_rune_knight.py`, `test_giant.py`, `test_legendary.py`, `_arquero`, `loader.py`, `test_eldritch_knight.py`, `_ejecuta`, `apply_battle_master`, `test_samurai.py`, `test_utility.py`, `test_sustitucion_hace_un_solo_par_de_picks`, `attack_roll`, `apply_class`, `apply_barbarian`, `test_parry.py`, `test_attach.py`, `Monster`, `test_pack_tactics.py`, `test_arcane_archer.py`, `legendary_phase`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `ActionType`, `Condition`, `_pj`, `_build_party`, `test_checks_escapes.py`, `test_beast.py`, `TurnResources`, `test_champion.py`, `PlayerCharacter`, `test_battle_master.py`, `_ExplotaSiUsaRng`, `apply_fighter`, `apply_cavalier`, `_trait`, `_bajo_golpe`, `test_death.py`, `test_enlarge.py`, `test_proficiency.py`, `_con_estilo`, `consumir_marcas`, `test_hechizos_pj.py`, `test_extra_damage.py`, `simulate`, `load_monster`, `test_storm_herald.py`, `test_relentless.py`, `_carga`, `dnd_sim/__init__.py`, `test_sustituir_ataque.py`, `inflict_damage`, `test_zealot.py`, `_escudo_partida`, `apply_rune_knight`, `RollMode`, `_RngSi`, `test_la_resistencia_funciona_en_todas_las_rutas`, `test_superior_invisibility.py`, `aplicar_lanzamiento`, `test_cavalier.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11843137254901961 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `save_modifiers`, `pick`, `AttackRange`, `Combatant`, `test_world_tree.py`, `test_wild_heart.py`, `test_rune_knight.py`, `test_loader_actions.py`, `test_psi_warrior.py`, `spell_parser.py`, `test_spells.py`, `test_giant.py`, `test_utility.py`, `test_legendary.py`, `loader.py`, `test_eldritch_knight.py`, `_ejecuta`, `apply_battle_master`, `test_samurai.py`, `attack_roll`, `test_parry.py`, `_de`, `test_attach.py`, `Monster`, `psionic_dice_count`, `roll_modifiers.py`, `test_pack_tactics.py`, `test_lair.py`, `traits/__init__.py`, `test_arcane_archer.py`, `test_skills.py`, `SpellSlots`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `apply_condition`, `ActionType`, `TelekineticMasterAction`, `BattleMasterFeatures`, `_pj`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `ArcaneArcherFeatures`, `PlayerCharacter`, `StormHeraldFeatures`, `test_battle_master.py`, `_bajo_golpe`, `ConditionTracker`, `test_enlarge.py`, `PsiBulwarkAction`, `consumir_marcas`, `test_hechizos_pj.py`, `normalize_ability`, `CombatContext`, `test_storm_herald.py`, `_carga`, `dnd_sim/__init__.py`, `inflict_damage`, `apply_rune_knight`, `RollMode`, `Any`, `test_superior_invisibility.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `Monster` (e.g. with `Carpetas` and `_duergar()`) actually correct?**
  _`Monster` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_loader_actions.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09102564102564102 - nodes in this community are weakly interconnected._
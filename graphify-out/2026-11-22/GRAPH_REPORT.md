# Graph Report - DnDBalancer  (2026-11-22)

## Corpus Check
- 335 files · ~292,898 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 3, .lock 1, .ini 1)

## Summary
- 5573 nodes · 18654 edges · 230 communities (193 shown, 37 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 1366 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5bffe73b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- intentar_desenganche
- AttackRange
- GiantFeatures
- test_wild_magic.py
- test_wild_heart.py
- test_rune_knight.py
- legendary_phase
- RuneKnightFeatures
- test_spells.py
- test_legendary.py
- test_giant.py
- test_utility.py
- _arquero
- load_monster
- test_eldritch_knight.py
- _load_fixture
- apply_battle_master
- test_samurai.py
- test_races.py
- apply_class
- attack_roll
- ActionUsage
- apply_barbarian
- test_parry.py
- ZealotFeatures
- test_attach.py
- test_ancestral_guardian.py
- Monster
- BeastFeatures
- roll_modifiers.py
- _clamp
- ActionSurgeAction
- test_lair.py
- spells/__init__.py
- Regeneration
- test_arcane_archer.py
- test_skills.py
- _hechizo
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- dnd_sim/__init__.py
- capas.py
- _de
- Condition
- BattleMasterFeatures
- _ctx
- main.py
- test_checks_escapes.py
- Any
- test_area.py
- test_beast.py
- test_condition_immunities.py
- TurnResources
- test_champion.py
- ArcaneArcherFeatures
- begin_turn
- compilerOptions
- StormHeraldFeatures
- test_battle_master.py
- _atacado
- test_backgrounds.py
- lsp
- apply_fighter
- apply_cavalier
- _fighter
- test_psi_warrior.py
- PlayerCharacter
- test_death.py
- ConditionTracker
- _nube_partida
- fighter/__init__.py
- test_enlarge.py
- Customize OpenCode Configuration
- apply_psi_warrior
- run_combat
- test_arquitectura.py
- test_proficiency.py
- _trait
- consumir_marcas
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- simulate
- Any
- ActionType
- permission
- apply_damage_modifiers
- test_storm_herald.py
- inflict_damage
- _carga
- test_azer.py
- hechizo_soportado
- barbarian/__init__.py
- test_sustituir_ataque.py
- GiantsMightAction
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- saves.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- _escudo_partida
- _pj
- roll_initiative
- test_traits.py
- test_loader.py
- SamuraiFeatures
- AtaqueSustituido
- CombatState
- flow-memory-sync - fact-only Serena memory synchronization
- test_undead_fortitude.py
- test_multiattack.py
- mcp
- SpellSlots
- package.json
- test_superior_invisibility.py
- _registrar_mago_falso
- _especial
- BerserkerFeatures
- test_cavalier.py
- DamageTransfer
- saving_throw
- .alive
- AGENTS.md
- Combatant
- test_fighter.py
- normalize_skill
- LegendaryState
- _RngExplota
- champion_crit_threshold
- SaveDamage
- SpellcastingDef
- Deep-research specialist
- Design System Implementation
- maestria_de
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ry-sec-review
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- Serena Memory Sync
- agent
- test_sustitucion_hace_un_solo_par_de_picks
- FSD Frontend Architecture
- medir.py
- _condicion_posicional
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
- DamageRecorder
- Relentless
- deepwiki
- figma
- grep
- openai-docs
- shadcn
- ry-bootstrap.ts
- Browser Debug
- Browser Tool Routing
- Browser Validation
- _estado
- cavalier_mark_extra_damage
- fighting_spirit_uses
- Playwright CLI Validation
- Visual Diff Review
- Webwright Task Compatibility Workflow
- ry-deploy.md
- ry-start.md
- ry-sync.md
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 289 edges
2. `Monster` - 246 edges
3. `Condition` - 244 edges
4. `attack_roll()` - 235 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `Abilities` - 178 edges
8. `apply_fighter()` - 168 edges
9. `PlayerCharacter` - 156 edges
10. `RollMode` - 145 edges

## Surprising Connections (you probably didn't know these)
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `0. Contexto` --references--> `pick()`  [INFERRED]
  docs/PROMPT_OPTIMIZACION_OPENCODE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/classes.py
- `Samurai (XGE)` --references--> `fighting_spirit_uses()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/classes.py

## Import Cycles
- None detected.

## Communities (230 total, 37 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.12
Nodes (38): _abilities(), _aliado(), _barbaro(), _ctx(), _decision(), _elige_candidato(), espia(), _furia() (+30 more)

### Community 1 - "intentar_desenganche"
Cohesion: 0.24
Nodes (4): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por()

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (52): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _abilities(), _barbaro(), _berserker() (+44 more)

### Community 3 - "GiantFeatures"
Cohesion: 0.15
Nodes (3): GiantFeatures, _objetivos_impel(), _orden_de()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.11
Nodes (41): apply_wild_magic(), WildSurgeAction, _abilities(), _barbaro(), _con_cola(), _con_efecto(), espia(), _ctx() (+33 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.08
Nodes (47): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, _abilities(), _aliado(), _barbaro() (+39 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+24 more)

### Community 7 - "legendary_phase"
Cohesion: 0.12
Nodes (29): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), test_la_fase_ocurre_despues_del_end_turn() (+21 more)

### Community 9 - "test_spells.py"
Cohesion: 0.04
Nodes (83): Paquetes con fachada, _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+75 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.13
Nodes (20): _data(), _dragon_con_ala_legendaria(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_ala_que_mezcla_movimiento_avisa() (+12 more)

### Community 11 - "test_giant.py"
Cohesion: 0.14
Nodes (31): apply_giant(), MightyImpelAction, _abilities(), _barbaro(), _ctx(), _furia(), _giant(), _mon() (+23 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (29): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _abilities(), _ctx() (+21 more)

### Community 13 - "_arquero"
Cohesion: 0.09
Nodes (33): _arco(), _arquero(), _ctx_curving(), _curving(), _RngExplota, _RngNo, test_accion_curving_se_anade_desde_el_nivel_7(), test_arcane_shot_crea_usos_por_nivel() (+25 more)

### Community 14 - "load_monster"
Cohesion: 0.03
Nodes (55): normalize_ability(), doblar_dados(), is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text() (+47 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (55): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _ctx(), _ek(), _lista(), _orco(), _pj() (+47 more)

### Community 16 - "_load_fixture"
Cohesion: 0.26
Nodes (9): _eventos(), _load_fixture(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado(), test_random_policy_no_elige_una_accion_agotada() (+1 more)

### Community 17 - "apply_battle_master"
Cohesion: 0.07
Nodes (37): maneuvers_known_count(), BattleMasterRallyAction, apply_battle_master(), _abilities(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa() (+29 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (31): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+23 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (26): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _abilities(), _fiendish_legacy() (+18 more)

### Community 20 - "apply_class"
Cohesion: 0.25
Nodes (14): apply_class(), _abilities(), _firmas(), _pj(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto(), test_apply_class_normaliza_el_nombre(), test_apply_class_reenvia_kwargs_a_la_clase() (+6 more)

### Community 21 - "attack_roll"
Cohesion: 0.07
Nodes (27): Cavalier (XGE), _actualizar_distancia(), _agrandado(), attack_roll(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+19 more)

### Community 22 - "ActionUsage"
Cohesion: 0.07
Nodes (30): ActionUsage, UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+22 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (60): rage_uses(), apply_barbarian(), CheckModifiers, SaveModifiers, _abilities(), _ctx(), _pj(), _resultado() (+52 more)

### Community 24 - "test_parry.py"
Cohesion: 0.09
Nodes (42): _declara_uso(), _entradas(), parse_traits(), _aliado(), _ctx(), _datos(), _espada(), _hobgoblin() (+34 more)

### Community 25 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 26 - "test_attach.py"
Cohesion: 0.17
Nodes (26): AttachOnHitEffect, _atacar(), _cloaker(), _ctx(), _datos(), _enganche(), _pj(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (28): AncestralGuardianFeatures, apply_ancestral_guardian(), _abilities(), _aliado(), _ataque_fijo(), _barbaro(), _ctx(), _danio_al_aliado() (+20 more)

### Community 28 - "Monster"
Cohesion: 0.13
Nodes (25): Monster, _abilities(), _disparo(), _RngFalla, test_banishing_arrow_falla_la_salvacion_y_deja_incapacitado(), test_banishing_arrow_salvacion_exitosa_no_aplica_condicion(), test_beguiling_arrow_hechiza_y_termina_si_el_aliado_ataca(), test_beguiling_sin_aliados_no_tira_salvacion() (+17 more)

### Community 30 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (18): skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+10 more)

### Community 31 - "_clamp"
Cohesion: 0.10
Nodes (15): Rune Knight (TCE), _clamp(), giants_might_die_sides(), giants_might_uses(), rune_uses(), runes_known_count(), runic_shield_uses(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+7 more)

### Community 32 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 33 - "test_lair.py"
Cohesion: 0.10
Nodes (20): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+12 more)

### Community 34 - "spells/__init__.py"
Cohesion: 0.09
Nodes (11): Hechizos de PJ (PHB 2024), load_class_spell_list(), aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, chequeo_concentracion_al_danio(), HealEffect (+3 more)

### Community 35 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 36 - "test_arcane_archer.py"
Cohesion: 0.11
Nodes (22): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), CurvingShotAction, _firmas(), _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer() (+14 more)

### Community 37 - "test_skills.py"
Cohesion: 0.08
Nodes (26): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _abilities(), _load_fixture(), _pj(), _SoloMod (+18 more)

### Community 38 - "_hechizo"
Cohesion: 0.32
Nodes (16): construir_acciones(), _caster(), _ctx(), _enemigo(), _hechizo(), _pj_lanzador(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (26): save_modifiers(), _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+18 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.06
Nodes (67): Abilities, _apply_condition_riders(), apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), RepeatSave (+59 more)

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (31): extra_attacks_for(), rage_damage(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), pick() (+23 more)

### Community 44 - "capas.py"
Cohesion: 0.21
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 45 - "_de"
Cohesion: 0.07
Nodes (20): _contexto(), _aliados(), _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _de(), _master() (+12 more)

### Community 46 - "Condition"
Cohesion: 0.20
Nodes (25): Condition, _accion(), _ataque(), _ctx(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 47 - "BattleMasterFeatures"
Cohesion: 0.10
Nodes (5): Battle Master (PHB 2024), _armas_melee_propias(), _armas_propias(), BattleMasterFeatures, 6.2 Cómo se traduce una habilidad a código (convenciones vigentes)

### Community 48 - "_ctx"
Cohesion: 0.08
Nodes (24): RuneInvokeAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+16 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (45): EscapeCheck, _ataque(), _check_fijo(), _fake(), _ctx(), _data(), _duelo(), _load() (+37 more)

### Community 51 - "Any"
Cohesion: 0.12
Nodes (5): _cd(), _en_30_pies(), _enemigos(), _sombra(), WildMagicFeatures

### Community 52 - "test_area.py"
Cohesion: 0.20
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+14 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (16): _ctx(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 57 - "TurnResources"
Cohesion: 0.10
Nodes (51): TurnResources, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (53): apply_champion(), evaluar_d20(), umbral_critico(), _abilities(), _champion(), _fighter(), _firmas(), _parchea_d20() (+45 more)

### Community 60 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 61 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 64 - "StormHeraldFeatures"
Cohesion: 0.11
Nodes (5): _cd(), _dado_mar(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 65 - "test_battle_master.py"
Cohesion: 0.07
Nodes (46): superiority_dice_count(), superiority_die_sides(), _accion_feinting(), _accion_rally(), _commanda(), _ExplotaSiUsaRng, _parry(), _ripostea_directa() (+38 more)

### Community 66 - "_atacado"
Cohesion: 0.08
Nodes (42): _atacado(), _conoce_sweeping(), _decide(), _ejecuta(), _mods(), _RngFalla, _RngIdx, test_disarming_attack_no_altera_el_combate_mas_que_el_dano() (+34 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (19): Background, normalize_tool(), _add(), load_background(), parse_background(), _abilities(), _pj(), test_apply_background_añade_las_competencias() (+11 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.10
Nodes (34): apply_fighter(), _abilities(), _objetivo(), _pj(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+26 more)

### Community 70 - "apply_cavalier"
Cohesion: 0.10
Nodes (20): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), _firmas(), _pj(), test_apply_cavalier_exige_la_clase_fighter() (+12 more)

### Community 71 - "_fighter"
Cohesion: 0.12
Nodes (20): _action_surge(), _ctx_recursos(), _fighter(), _save_fallada(), _saving_nueva(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado() (+12 more)

### Community 72 - "test_psi_warrior.py"
Cohesion: 0.08
Nodes (46): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _recibe() (+38 more)

### Community 73 - "PlayerCharacter"
Cohesion: 0.14
Nodes (16): PlayerCharacter, apply_samurai(), _abilities(), _pj(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva() (+8 more)

### Community 74 - "test_death.py"
Cohesion: 0.16
Nodes (16): _BonusQueAnota, _ctx(), _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+8 more)

### Community 76 - "_nube_partida"
Cohesion: 0.21
Nodes (9): _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe(), test_cloud_rune_recalcula_la_ca_contra_el_nuevo_objetivo() (+1 more)

### Community 77 - "fighter/__init__.py"
Cohesion: 0.13
Nodes (6): ClassDef, normalize_class_name(), _params_de(), register_class(), ChampionFeatures, test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 78 - "test_enlarge.py"
Cohesion: 0.15
Nodes (24): _accion(), _ataque(), _ctx(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "apply_psi_warrior"
Cohesion: 0.05
Nodes (37): Psi Warrior (PHB 2024), bulwark_targets(), psionic_die_sides(), apply_psi_warrior(), _elegibles_bulwark(), PsiBulwarkAction, PsiWarriorFeatures, remove_condition() (+29 more)

### Community 81 - "run_combat"
Cohesion: 0.12
Nodes (17): combat_finished(), living_teams(), CombatResult, _invoke_policy(), run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+9 more)

### Community 82 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 83 - "test_proficiency.py"
Cohesion: 0.15
Nodes (21): ability_check_bonus(), _abilities(), _pj(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+13 more)

### Community 84 - "_trait"
Cohesion: 0.15
Nodes (30): _aliado(), _check_fallada(), _con_estilo(), _ctx(), _enemigo(), _mods(), _RngSi, test_ataques_estudiados_caduca_al_final_del_siguiente_turno() (+22 more)

### Community 85 - "consumir_marcas"
Cohesion: 0.17
Nodes (20): consumir_marcas(), _abilities(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada() (+12 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.16
Nodes (16): preparar_hechizos(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto(), test_las_escuelas_restringidas_filtran_el_pool() (+8 more)

### Community 88 - "json"
Cohesion: 0.13
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.23
Nodes (17): _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 90 - "simulate"
Cohesion: 0.16
Nodes (8): _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), test_immune_target_takes_zero_damage(), test_regression_guerrero_vs_ogro(), test_regression_guerrero_vs_owlbear()

### Community 92 - "ActionType"
Cohesion: 0.04
Nodes (31): Eldritch Knight (PHB 2024), _objetivo_enganche(), valid_targets(), _tag_modificadores(), ActionType, actor_is_alive(), AttackAction, CombatAction (+23 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "apply_damage_modifiers"
Cohesion: 0.16
Nodes (17): apply_damage_modifiers(), _is_petrified(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero() (+9 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.12
Nodes (40): apply_storm_herald(), _abilities(), _aliado(), _barbaro(), _ctx(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion() (+32 more)

### Community 96 - "inflict_damage"
Cohesion: 0.11
Nodes (21): _absorber_pv_temporales(), _hooks(), inflict_damage(), _mark_dead_if_down(), _mitigacion_de_otros(), _notify_damage_dealt(), _notify_damage_taken(), _salvar_a_cero() (+13 more)

### Community 97 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 98 - "test_azer.py"
Cohesion: 0.26
Nodes (17): _ataque_melee(), _ataque_ranged(), _azer(), _ctx(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia() (+9 more)

### Community 99 - "hechizo_soportado"
Cohesion: 0.12
Nodes (13): SubclassDef, hechizo_soportado(), _legal(), test_los_hechizos_de_bonus_action_y_reaccion_no_entran_en_el_pool(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora (+5 more)

### Community 100 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (14): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, apply_beast(), FormOfTheBeast, NaturalWeapon, StormAuraAction, apply_world_tree() (+6 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.17
Nodes (10): _sustituir_ataque(), _abilities(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 102 - "GiantsMightAction"
Cohesion: 0.16
Nodes (10): GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+2 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "saves.py"
Cohesion: 0.06
Nodes (24): ability_mod(), _log_target(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de() (+16 more)

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (28): D20Result, RollMode, Attack, _nuevo_ataque(), fijar(), espia(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido() (+20 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (80): SaveResult, stub(), stub(), _abilities(), _accion(), _aliado(), _barbaro(), _ctx() (+72 more)

### Community 108 - "_escudo_partida"
Cohesion: 0.20
Nodes (10): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos(), test_runic_shield_sin_usos_no_consulta_rng() (+2 more)

### Community 109 - "_pj"
Cohesion: 0.09
Nodes (26): apply_rune_knight(), _abilities(), _pj(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_guards_sin_rng() (+18 more)

### Community 110 - "roll_initiative"
Cohesion: 0.16
Nodes (12): Champion (PHB 2024), d20(), roll_d20(), roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng() (+4 more)

### Community 111 - "test_traits.py"
Cohesion: 0.05
Nodes (48): _avisar_ganchos_de_turno(), attack_modifiers(), BloodFrenzy, _aliado(), _ctx(), _datos(), _lobo(), _mods_con_estado() (+40 more)

### Community 112 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 113 - "SamuraiFeatures"
Cohesion: 0.15
Nodes (3): fighting_spirit_temp_hp(), SamuraiFeatures, test_tabla_fighting_spirit_temp_hp_por_nivel()

### Community 114 - "AtaqueSustituido"
Cohesion: 0.12
Nodes (12): AtaqueSustituido, _RngSi, test_arcane_shot_se_aplica_una_sola_vez_por_turno(), test_arcane_shot_se_gasta_un_uso_al_aplicar(), test_daño_de_arcane_shot_es_2d6_antes_del_18(), _dado(), test_daño_de_arcane_shot_es_4d6_desde_el_18(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar() (+4 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "test_undead_fortitude.py"
Cohesion: 0.20
Nodes (15): _ctx(), _datos(), _pj(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido() (+7 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 120 - "SpellSlots"
Cohesion: 0.22
Nodes (5): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "test_superior_invisibility.py"
Cohesion: 0.30
Nodes (12): remove_invisibility_on_action(), _accion(), _ctx(), _pixie(), _pj(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse() (+4 more)

### Community 123 - "_registrar_mago_falso"
Cohesion: 0.19
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 124 - "_especial"
Cohesion: 0.26
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.11
Nodes (34): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), _RngExplota, test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli() (+26 more)

### Community 127 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 128 - "saving_throw"
Cohesion: 0.11
Nodes (17): saving_throw(), _sal(), test_la_resistencia_convierte_fallos_automaticos(), test_resistance_probability_cero_nunca_convierte(), test_resistance_probability_medio_convierte_about_50_por_ciento(), test_resistance_probability_uno_no_consume_rng(), test_sin_usos_el_fallo_sigue_siendo_fallo(), test_un_exito_natural_no_gasta_la_resistencia() (+9 more)

### Community 129 - ".alive"
Cohesion: 0.06
Nodes (10): _aliados_en_aura(), _en_aura(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _es_aliado(), _armas_melee_de(), CavalierFeatures (+2 more)

### Community 130 - "AGENTS.md"
Cohesion: 0.15
Nodes (11): Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy, Security And Permissions (+3 more)

### Community 131 - "Combatant"
Cohesion: 0.08
Nodes (12): Arcane Archer (XGE), Arquitectura de `dnd_sim`, Carpetas, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Samurai (XGE) (+4 more)

### Community 132 - "test_fighter.py"
Cohesion: 0.07
Nodes (20): action_surge_uses(), fighter_extra_attacks_for(), indomitable_uses(), second_wind_uses(), weapon_mastery_count(), _firmas(), _RngBajo, _second_wind() (+12 more)

### Community 133 - "normalize_skill"
Cohesion: 0.18
Nodes (4): _clean(), normalize_skill(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 134 - "LegendaryState"
Cohesion: 0.15
Nodes (13): LairAction, LegendaryState, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes(), test_no_actua_si_el_combate_cae_en_medio(), test_no_actua_si_el_dueno_cae_o_no_puede_actuar() (+5 more)

### Community 135 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 136 - "champion_crit_threshold"
Cohesion: 0.15
Nodes (4): champion_crit_threshold(), heroic_rally_amount(), test_el_rango_critico_de_champion_es_20_19_o_18_segun_el_nivel(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero()

### Community 137 - "SaveDamage"
Cohesion: 0.12
Nodes (10): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, ConditionAction, ConditionEffect (+2 more)

### Community 138 - "SpellcastingDef"
Cohesion: 0.15
Nodes (7): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: pendientes reales

### Community 139 - "Deep-research specialist"
Cohesion: 0.15
Nodes (12): Anti-patterns, Deep-research specialist, Identity, Language, Output format, Phase 1 - MCP-first (Context7 → DeepWiki → Grep), Phase 2 - Web validation (only if MCP gaps remain), Phase 3 - Cross-validation (+4 more)

### Community 140 - "Design System Implementation"
Cohesion: 0.15
Nodes (12): Anti-patterns, Design System Implementation, Figma Variable Mapping, Format Standards (May 2026), Output, Preferred FSD Placement, Purpose, Quality Rules (+4 more)

### Community 141 - "maestria_de"
Cohesion: 0.40
Nodes (4): maestria_de(), _pj_con_armas(), test_maestria_asignada_cuenta_3_4_5_6_segun_el_nivel(), test_maestria_no_eligida_no_recibe_clave()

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
Cohesion: 0.33
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 151 - "_condicion_posicional"
Cohesion: 0.27
Nodes (3): aliados_capaces(), _condicion_posicional(), MartialAdvantage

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

### Community 208 - "_estado"
Cohesion: 0.50
Nodes (3): _estado(), test_el_estado_legendario_rellena_gasta_y_reinicia(), test_use_probability_medio_se_usa_about_50_por_ciento()

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2053 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **37 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `AttackRange`, `Combatant`, `test_wild_magic.py`, `test_wild_heart.py`, `test_fighter.py`, `_RngExplota`, `test_rune_knight.py`, `SaveDamage`, `test_spells.py`, `test_giant.py`, `test_legendary.py`, `_arquero`, `load_monster`, `test_eldritch_knight.py`, `maestria_de`, `apply_battle_master`, `test_samurai.py`, `test_utility.py`, `test_sustitucion_hace_un_solo_par_de_picks`, `attack_roll`, `apply_class`, `apply_barbarian`, `test_parry.py`, `test_attach.py`, `test_ancestral_guardian.py`, `Monster`, `test_arcane_archer.py`, `legendary_phase`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `dnd_sim/__init__.py`, `Condition`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `TurnResources`, `test_champion.py`, `begin_turn`, `test_battle_master.py`, `_atacado`, `apply_fighter`, `apply_cavalier`, `_fighter`, `test_psi_warrior.py`, `PlayerCharacter`, `test_death.py`, `_nube_partida`, `test_enlarge.py`, `apply_psi_warrior`, `test_proficiency.py`, `consumir_marcas`, `test_hechizos_pj.py`, `test_extra_damage.py`, `simulate`, `ActionType`, `apply_damage_modifiers`, `test_storm_herald.py`, `inflict_damage`, `_carga`, `test_azer.py`, `barbarian/__init__.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `_escudo_partida`, `_pj`, `test_traits.py`, `AtaqueSustituido`, `test_undead_fortitude.py`, `test_superior_invisibility.py`, `_registrar_mago_falso`, `test_cavalier.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11843137254901961 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `intentar_desenganche`, `AttackRange`, `Combatant`, `GiantFeatures`, `test_wild_heart.py`, `.alive`, `test_rune_knight.py`, `RuneKnightFeatures`, `test_spells.py`, `LegendaryState`, `test_giant.py`, `test_utility.py`, `test_legendary.py`, `load_monster`, `test_eldritch_knight.py`, `test_samurai.py`, `attack_roll`, `ActionUsage`, `test_parry.py`, `test_attach.py`, `Monster`, `roll_modifiers.py`, `test_lair.py`, `spells/__init__.py`, `test_arcane_archer.py`, `test_skills.py`, `_hechizo`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `apply_condition`, `dnd_sim/__init__.py`, `_de`, `BattleMasterFeatures`, `_ctx`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `ArcaneArcherFeatures`, `StormHeraldFeatures`, `test_battle_master.py`, `_atacado`, `test_psi_warrior.py`, `ConditionTracker`, `test_enlarge.py`, `apply_psi_warrior`, `consumir_marcas`, `test_hechizos_pj.py`, `ActionType`, `apply_damage_modifiers`, `test_storm_herald.py`, `_carga`, `barbarian/__init__.py`, `Attack`, `_pj`, `test_traits.py`, `SamuraiFeatures`, `test_superior_invisibility.py`, `BerserkerFeatures`, `test_cavalier.py`, `DamageTransfer`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `Monster` (e.g. with `Carpetas` and `_duergar()`) actually correct?**
  _`Monster` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.09606625258799172 - nodes in this community are weakly interconnected._
# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 357 files · ~303,858 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5585 nodes · 18891 edges · 259 communities (199 shown, 60 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1717 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2c59d80c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- inflict_damage
- test_berserker.py
- save_modifiers
- pj_1
- helpers/__init__.py
- pj_3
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
- apply_champion
- combat/attack.py
- ActionUsage
- apply_barbarian
- ZealotFeatures
- .alive
- test_attach.py
- BattleMasterFeatures
- Samurai (XGE)
- ArcaneArcherFeatures
- fighter.py
- test_martial_advantage.py
- _parchea_campo
- main.py
- LegendaryState
- puntos.py
- SamuraiFeatures
- combatant.py
- aplicar_lanzamiento
- test_magic_resistance.py
- test_mastery.py
- Any
- parse_escape
- pick
- saving_throw
- TelekineticMasterAction
- Condition
- apply_class
- test_psi_warrior.py
- encounter.py
- test_checks_escapes.py
- _atacado
- test_loader_actions.py
- test_beast.py
- _pj
- test_battlerager.py
- test_champion.py
- BerserkerFeatures
- PlayerCharacter
- compilerOptions
- traits/__init__.py
- run_combat
- test_rune_knight.py
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- WildHeartFeatures
- _trait
- psionic_dice_count
- abilities_2
- WildMagicFeatures
- SpellcastingDef
- AGENTS.md
- SpellSlots
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- Regeneration
- spell_parser.py
- medir.py
- test_area.py
- test_superior_invisibility.py
- opencode.json
- test_hechizos_pj.py
- json
- attack_roll
- test_pack_tactics.py
- loader.py
- Abilities
- permission
- test_magical.py
- _mon
- test_parry.py
- extra_attacks_for
- legendary_parser.py
- ConditionTracker
- load_monster
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- warnings
- MultiattackAction
- Attack
- test_zealot.py
- mapa.py
- _duelo
- test_traits.py
- Arquitectura de `dnd_sim`
- AttackRange
- random
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- apply_eldritch_knight
- package.json
- BattleMasterRallyAction
- condition_parser.py
- .is_hostile_to
- test_skills.py
- test_cavalier.py
- capas.py
- apply_psi_warrior
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- apply_condition
- Psi Warrior (PHB 2024)
- BarbarianFeatures
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dnd_sim/__init__.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Deep-research specialist
- Design System Implementation
- legendary.py
- multiattack_parser.py
- ry-sec-review
- Puntos de extensión de dnd_sim
- AttackModifiers
- Serena Memory Sync
- agent
- AreaSaveAction
- FSD Frontend Architecture
- _load_fixture
- remove_condition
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
- eldritch_knight_prepared
- parse_traits
- ActionSurgeAction
- _nube_partida
- _avisar_ganchos_de_turno
- .on_turn_start
- RollMode
- _ghoul
- _ctx_recursos
- _atacante
- load_lair
- DamageRecorder
- _RngMax
- test_el_hook_de_salvaciones_alimenta_save_modifiers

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

## Communities (259 total, 60 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (32): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree() (+24 more)

### Community 1 - "inflict_damage"
Cohesion: 0.06
Nodes (45): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros(), _notify_damage_dealt(), _notify_damage_taken() (+37 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.05
Nodes (73): RageAction, AncestralGuardianFeatures, apply_ancestral_guardian(), apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _aliado(), _ataque_fijo() (+65 more)

### Community 3 - "save_modifiers"
Cohesion: 0.17
Nodes (11): _condiciones(), _hooks(), save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion() (+3 more)

### Community 4 - "pj_1"
Cohesion: 0.11
Nodes (38): test_la_furia_base_no_suma_en_ataques_arrojadizos(), _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+30 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "pj_3"
Cohesion: 0.10
Nodes (21): apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_guards_sin_rng(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+13 more)

### Community 7 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 8 - "_de"
Cohesion: 0.09
Nodes (4): _objetivos_impel(), _contexto(), _de(), FeintingAttackAction

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (40): parse_spell(), spell_action(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+32 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.06
Nodes (63): legendary_phase(), LegendaryAction, _presupuesto(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+55 more)

### Community 11 - "_invocada"
Cohesion: 0.12
Nodes (15): RuneInvokeAction, modificar_prueba(), _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset() (+7 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (27): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _ctx(), _mon(), _pj() (+19 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (90): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+82 more)

### Community 14 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (35): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+27 more)

### Community 16 - "test_giant.py"
Cohesion: 0.10
Nodes (27): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+19 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (42): apply_samurai(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+34 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "apply_champion"
Cohesion: 0.11
Nodes (9): heroic_rally_amount(), apply_champion(), ChampionFeatures, Champion (PHB 2024), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), test_remarkable_athlete_no_concede_competencia_en_atletismo() (+1 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.05
Nodes (28): Paquetes con fachada, DamageType, parse_damage_type(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+20 more)

### Community 22 - "ActionUsage"
Cohesion: 0.10
Nodes (17): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente() (+9 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (49): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+41 more)

### Community 24 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 25 - ".alive"
Cohesion: 0.10
Nodes (6): _armas_melee_de(), CavalierMarkAttackAction, _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), _modificar_tirada(), hay_utilitaria_accion()

### Community 26 - "test_attach.py"
Cohesion: 0.10
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 28 - "Samurai (XGE)"
Cohesion: 0.12
Nodes (4): fighting_spirit_temp_hp(), Arcane Archer (XGE), Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel()

### Community 29 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_uses() (+22 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 37 - "combatant.py"
Cohesion: 0.08
Nodes (7): ability_mod(), normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), CombatantType

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (14): aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso(), _apply() (+6 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.15
Nodes (18): ConditionEffect, _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+10 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 42 - "parse_escape"
Cohesion: 0.22
Nodes (4): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto()

### Community 43 - "pick"
Cohesion: 0.04
Nodes (23): __dir__(), __getattr__(), d20(), roll_dice(), log_line(), proficiency_bonus(), pick(), sample() (+15 more)

### Community 44 - "saving_throw"
Cohesion: 0.08
Nodes (20): roll_d20(), _log_target(), legendary_resistance(), fusionar_modo(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "Condition"
Cohesion: 0.15
Nodes (30): Condition, ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+22 more)

### Community 47 - "apply_class"
Cohesion: 0.06
Nodes (22): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), FighterFeatures, CavalierFeatures, test_apply_class_equivalente_a_apply_cavalier() (+14 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (13): _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+5 more)

### Community 49 - "encounter.py"
Cohesion: 0.07
Nodes (29): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+21 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (33): ability_check(), effective_ac(), resolve_attack_range(), _prueba(), _ataque(), _data(), _duelo(), _load() (+25 more)

### Community 51 - "_atacado"
Cohesion: 0.07
Nodes (40): consumir_marcas(), _accion_feinting(), _atacado(), _ejecuta(), _mods(), _parry(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume() (+32 more)

### Community 52 - "test_loader_actions.py"
Cohesion: 0.14
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (67): BeastFeatures, CallTheHuntBonus, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll() (+59 more)

### Community 54 - "_pj"
Cohesion: 0.20
Nodes (7): _InmuneMientrasActivo, _pj(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas(), test_sin_el_rasgo_la_condicion_no_bloquea(), test_un_rasgo_bloquea_la_condicion_mientras_activo()

### Community 57 - "test_battlerager.py"
Cohesion: 0.13
Nodes (34): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, _abilities(), _accion_puas(), _ataque(), _barb() (+26 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (53): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), skill_check(), apply_cavalier(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter() (+45 more)

### Community 61 - "PlayerCharacter"
Cohesion: 0.09
Nodes (25): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+17 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "traits/__init__.py"
Cohesion: 0.05
Nodes (16): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, aliados_capaces(), BloodFrenzy, _condicion_posicional() (+8 more)

### Community 64 - "run_combat"
Cohesion: 0.09
Nodes (21): run_combat(), _summarize_damage(), _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy() (+13 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (38): _escudo_partida(), _fuego(), _parchea_escudo(), _parchea_fuego(), _d20(), _piedra(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+30 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.05
Nodes (86): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+78 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.16
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.08
Nodes (40): indomitable_uses(), apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+32 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.12
Nodes (8): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara()

### Community 71 - "_trait"
Cohesion: 0.08
Nodes (55): second_wind_uses(), _aliado(), _check_fallada(), _con_estilo(), _ctx(), _enemigo(), _fighter(), _mods() (+47 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.17
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 73 - "abilities_2"
Cohesion: 0.18
Nodes (20): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 75 - "SpellcastingDef"
Cohesion: 0.08
Nodes (16): SpellcastingDef, SubclassDef, PJSpellAction, test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales (+8 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "SpellSlots"
Cohesion: 0.14
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+12 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.10
Nodes (26): doblar_dados(), Spellcasting, _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj() (+18 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+7 more)

### Community 82 - "spell_parser.py"
Cohesion: 0.06
Nodes (18): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla(), _frases() (+10 more)

### Community 83 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 84 - "test_area.py"
Cohesion: 0.20
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+15 more)

### Community 85 - "test_superior_invisibility.py"
Cohesion: 0.35
Nodes (10): pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (26): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+18 more)

### Community 88 - "json"
Cohesion: 0.17
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 89 - "attack_roll"
Cohesion: 0.18
Nodes (19): _actualizar_distancia(), attack_roll(), _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj() (+11 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "loader.py"
Cohesion: 0.08
Nodes (13): normalize_ability(), parse_attach_effects(), parse_range_type(), _damage_type(), _norm_name(), _parse_attack_actions(), build_condition_action(), build_save_action() (+5 more)

### Community 92 - "Abilities"
Cohesion: 0.08
Nodes (42): Abilities, end_turn(), RepeatSave, ctx_5(), _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load() (+34 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.11
Nodes (19): apply_beast(), FormOfTheBeast, _ctx(), _pj(), _spell_data(), _spellcasting(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+11 more)

### Community 95 - "_mon"
Cohesion: 0.10
Nodes (34): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), espia(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+26 more)

### Community 96 - "test_parry.py"
Cohesion: 0.31
Nodes (19): ctx_2(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "legendary_parser.py"
Cohesion: 0.12
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+3 more)

### Community 100 - "load_monster"
Cohesion: 0.08
Nodes (24): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+16 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.16
Nodes (10): _sustituir_ataque(), AtaqueSustituido, _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (28): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+20 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.15
Nodes (12): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 7. Plan, registro y pendientes (+4 more)

### Community 104 - "warnings"
Cohesion: 0.12
Nodes (10): _resistencia_legendaria(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn() (+2 more)

### Community 105 - "MultiattackAction"
Cohesion: 0.10
Nodes (8): load_class_spell_list(), MultiattackAction, Eldritch Knight (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (28): D20Result, Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), _spy(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+20 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (67): rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, falla(), stub(), stub() (+59 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "_duelo"
Cohesion: 0.15
Nodes (17): _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo(), test_dos_ventajas_y_una_desventaja_se_anulan(), test_los_indicadores_estaticos_siguen_funcionando_y_se_combinan(), test_melee_or_ranged_consume_rng_siempre() (+9 more)

### Community 111 - "test_traits.py"
Cohesion: 0.20
Nodes (17): attack_modifiers(), _instancias(), _ataque_melee(), _datos(), _pj(), _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo() (+9 more)

### Community 112 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 113 - "AttackRange"
Cohesion: 0.22
Nodes (17): AttackRange, espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick(), test_divine_fury_funciona_a_distancia() (+9 more)

### Community 114 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 120 - "apply_eldritch_knight"
Cohesion: 0.16
Nodes (14): _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+6 more)

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "BattleMasterRallyAction"
Cohesion: 0.12
Nodes (9): _reaccionar_al_fallo(), BattleMasterRallyAction, _armas_melee_propias(), Battle Master (PHB 2024), 6.1 Orden de fuentes (para en la primera que baste), 6.2 Cómo se traduce una habilidad a código (convenciones vigentes), 6.3 Simplificaciones fijas del simulador, 6.4 Ya implementado y congelado: no investigar (+1 more)

### Community 123 - "condition_parser.py"
Cohesion: 0.16
Nodes (6): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with()

### Community 124 - ".is_hostile_to"
Cohesion: 0.15
Nodes (4): _bando_del(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando()

### Community 125 - "test_skills.py"
Cohesion: 0.09
Nodes (22): _resolve_mods(), skill_bonus(), check_modifiers(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+14 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (83): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+75 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 129 - "build_spell_actions"
Cohesion: 0.18
Nodes (11): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "apply_condition"
Cohesion: 0.11
Nodes (23): apply_condition(), attempt_escapes(), EscapeCheck, _label(), begin_turn(), Cavalier (XGE), _check_fijo(), _fake() (+15 more)

### Community 132 - "Psi Warrior (PHB 2024)"
Cohesion: 0.25
Nodes (5): psionic_die_sides(), CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 133 - "BarbarianFeatures"
Cohesion: 0.05
Nodes (20): BarbarianFeatures, NaturalWeapon, GiantFeatures, apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos() (+12 more)

### Community 137 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (33): valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies() (+25 more)

### Community 139 - "Deep-research specialist"
Cohesion: 0.15
Nodes (12): Anti-patterns, Deep-research specialist, Identity, Language, Output format, Phase 1 - MCP-first (Context7 → DeepWiki → Grep), Phase 2 - Web validation (only if MCP gaps remain), Phase 3 - Cross-validation (+4 more)

### Community 140 - "Design System Implementation"
Cohesion: 0.15
Nodes (12): Anti-patterns, Design System Implementation, Figma Variable Mapping, Format Standards (May 2026), Output, Preferred FSD Placement, Purpose, Quality Rules (+4 more)

### Community 141 - "legendary.py"
Cohesion: 0.18
Nodes (7): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), registrar_resistencia_legendaria()

### Community 142 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 143 - "ry-sec-review"
Cohesion: 0.15
Nodes (12): Anti-patterns, Finding Format, Inputs To Establish, Output, OWASP Review Coverage, Purpose, Review Style, Review Workflow (+4 more)

### Community 145 - "AttackModifiers"
Cohesion: 0.17
Nodes (7): AttackModifiers, test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_guards_sin_rng_no_consultan_pick(), test_storm_integra_con_attack_modifiers_del_motor(), test_storm_sin_invocar_o_sin_runa_no_consulta_pick(), _tormenta()

### Community 146 - "Serena Memory Sync"
Cohesion: 0.17
Nodes (11): Memory Body Template, Memory Structure, Output, Purpose, Quality Rules, Serena Memory Sync, Stored Locations, Sync Workflow (+3 more)

### Community 147 - "agent"
Cohesion: 0.18
Nodes (11): agent, build, compaction, plan, summary, title, mode, temperature (+3 more)

### Community 148 - "AreaSaveAction"
Cohesion: 0.20
Nodes (4): _check_fields(), _construir(), _error(), AreaSaveAction

### Community 149 - "FSD Frontend Architecture"
Cohesion: 0.18
Nodes (10): Anti-patterns, Design Placement, Figma And Generated Code, FSD Frontend Architecture, Import Rule, Layers, Output, Public API Rule (+2 more)

### Community 150 - "_load_fixture"
Cohesion: 0.21
Nodes (10): _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado(), test_reproducibilidad_con_recarga_y_area() (+2 more)

### Community 151 - "remove_condition"
Cohesion: 0.18
Nodes (6): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_condition(), test_el_bulwark_se_ignora_con_dueno_incapacitado_y_se_reanuda()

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

### Community 245 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 246 - "parse_traits"
Cohesion: 0.15
Nodes (10): _entradas(), parse_traits(), _arquero_parry(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), test_el_rasgo_se_parsea_desde_el_srd() (+2 more)

### Community 247 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 248 - "_nube_partida"
Cohesion: 0.21
Nodes (9): _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe(), test_cloud_rune_recalcula_la_ca_contra_el_nuevo_objetivo() (+1 more)

### Community 249 - "_avisar_ganchos_de_turno"
Cohesion: 0.18
Nodes (6): _avisar_ganchos_de_turno(), _ctx(), test_ganchos_de_turno_ajeno_estan_en_el_catalogo_y_sin_override_no_llaman(), test_ganchos_de_turno_ajeno_no_se_llaman_para_combatientes_muertos(), test_on_turn_start_se_dispara_al_inicio_del_turno(), test_on_turn_start_tambien_se_dispara_estando_incapacitado()

### Community 250 - ".on_turn_start"
Cohesion: 0.20
Nodes (3): _aliados_heridos(), _cd_ataque(), _en_10_pies()

### Community 251 - "RollMode"
Cohesion: 0.18
Nodes (4): RollMode, _RasgoDePrueba, test_el_hook_de_pruebas_alimenta_check_modifiers(), test_el_tipo_de_efecto_kind_llega_a_los_rasgos()

### Community 252 - "_ghoul"
Cohesion: 0.18
Nodes (6): _ghoul(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_las_condiciones_no_modeladas_no_avisan_en_el_cargador(), test_una_condicion_no_inmune_se_aplica_con_normalidad()

### Community 253 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 254 - "_atacante"
Cohesion: 0.29
Nodes (3): _atacante(), test_ganchos_de_turno_ajeno_reciben_al_combatiente_que_actua(), test_ganchos_de_turno_ajeno_se_llaman_una_vez_por_turno_en_orden()

### Community 255 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2068 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **60 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `inflict_damage`, `test_berserker.py`, `pj_1`, `BarbarianFeatures`, `helpers/__init__.py`, `pj_3`, `dnd_sim/__init__.py`, `test_spells.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_legendary.py`, `Monster`, `multiattack_parser.py`, `test_eldritch_knight.py`, `test_giant.py`, `test_utility.py`, `test_samurai.py`, `AreaSaveAction`, `combat/attack.py`, `apply_barbarian`, `test_attach.py`, `_parchea_campo`, `main.py`, `combatant.py`, `aplicar_lanzamiento`, `test_magic_resistance.py`, `test_mastery.py`, `pick`, `Condition`, `apply_class`, `test_psi_warrior.py`, `encounter.py`, `test_checks_escapes.py`, `_atacado`, `test_beast.py`, `test_battlerager.py`, `test_champion.py`, `PlayerCharacter`, `test_rune_knight.py`, `test_battle_master.py`, `apply_fighter`, `_trait`, `psionic_dice_count`, `abilities_2`, `test_enlarge.py`, `test_superior_invisibility.py`, `test_hechizos_pj.py`, `attack_roll`, `test_pack_tactics.py`, `loader.py`, `Abilities`, `test_magical.py`, `_mon`, `_nube_partida`, `test_parry.py`, `legendary_parser.py`, `load_monster`, `test_sustituir_ataque.py`, `test_zealot.py`, `_duelo`, `test_traits.py`, `AttackRange`, `random`, `test_azer.py`, `parse_traits`, `_atacante`, `apply_eldritch_knight`, `test_cavalier.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `pick` to `apply_psi_warrior`, `test_berserker.py`, `test_el_hook_de_salvaciones_alimenta_save_modifiers`, `BarbarianFeatures`, `dnd_sim/__init__.py`, `StormHeraldFeatures`, `Puntos de extensión de dnd_sim`, `RuneKnightFeatures`, `apply_champion`, `combat/attack.py`, `ZealotFeatures`, `test_attach.py`, `BattleMasterFeatures`, `.on_rage_start`, `ArcaneArcherFeatures`, `fighter.py`, `.survives_at_zero_hp`, `SamuraiFeatures`, `apply_class`, `test_beast.py`, `_pj`, `test_battlerager.py`, `BerserkerFeatures`, `traits/__init__.py`, `.on_rage_end`, `WildHeartFeatures`, `.reduce_damage_to_allies`, `WildMagicFeatures`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `Regeneration`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_check_modifiers`, `test_sustituir_ataque.py`, `.after_failed_check`, `.blocks_condition`, `warnings`, `.on_turn_end`, `.on_any_turn_start`, `.on_turn_start`, `Any`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.on_reduced_to_zero_hp`, `parse_traits`, `test_traits.py`, `_avisar_ganchos_de_turno`, `RollMode`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `inflict_damage` be split into smaller, more focused modules?**
  _Cohesion score 0.06293706293706294 - nodes in this community are weakly interconnected._
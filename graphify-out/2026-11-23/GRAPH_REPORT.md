# Graph Report - DnDBalancer  (2026-11-22)

## Corpus Check
- 347 files · ~296,580 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 3, .lock 1, .ini 1)

## Summary
- 5601 nodes · 18691 edges · 260 communities (198 shown, 62 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 1371 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5b179722`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- UsageKind
- AttackRange
- ZealotFeatures
- test_wild_magic.py
- test_wild_heart.py
- test_rune_knight.py
- _contexto
- test_psi_warrior.py
- test_spells.py
- test_legendary.py
- test_giant.py
- test_utility.py
- _arquero
- loader.py
- test_eldritch_knight.py
- _ejecuta
- test_battle_master.py
- test_samurai.py
- test_races.py
- apply_class
- combat/attack.py
- test_usage.py
- apply_barbarian
- test_parry.py
- _de
- test_attach.py
- _invocada
- Monster
- BeastFeatures
- ability_check
- test_pack_tactics.py
- _parchea_campo
- test_lair.py
- LegendaryState
- traits/__init__.py
- test_arcane_archer.py
- test_skills.py
- _hechizo
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- dnd_sim/__init__.py
- dorado.py
- TelekineticMasterAction
- Condition
- pick
- _abilities
- main.py
- test_checks_escapes.py
- Any
- test_area.py
- test_beast.py
- test_condition_immunities.py
- test_battlerager.py
- test_champion.py
- inflict_damage
- PlayerCharacter
- compilerOptions
- random
- _nube_partida
- _atacado
- test_backgrounds.py
- lsp
- apply_fighter
- test_cavalier.py
- _trait
- psionic_dice_count
- multiattack_parser.py
- test_death.py
- ConditionInstance
- AGENTS.md
- _RngBajo
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- run_combat
- ARCHITECTURE.md
- test_proficiency.py
- _con_estilo
- _abilities
- opencode.json
- test_hechizos_pj.py
- json
- attack_roll
- _pj
- legendary_parser.py
- CombatContext
- permission
- test_magical.py
- test_storm_herald.py
- test_relentless.py
- _carga
- combat/__init__.py
- TODO — DnDBalancer / dnd_sim
- test_ancestral_guardian.py
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- saving_throw
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- _escudo_partida
- _pj
- roll_initiative
- attack_modifiers
- load_monster
- Any
- _RngSi
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- warnings
- test_multiattack.py
- mcp
- superiority_dice_count
- package.json
- TurnResources
- aplicar_lanzamiento
- _especial
- test_piercing_k_uniforme_y_atacante_nunca_es_objetivo
- _bajo_ataque
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Abilities
- .alive
- AGENTS.md — DnDBalancer / dnd_sim
- ability_check_bonus
- _clamp
- BattleragerFeatures
- test_undead_fortitude.py
- parse_spell
- Deep-research specialist
- Design System Implementation
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ry-sec-review
- condition_parser.py
- WarriorHealAction
- Serena Memory Sync
- agent
- test_sustitucion_hace_un_solo_par_de_picks
- FSD Frontend Architecture
- begin_turn
- @opencode-ai/plugin
- Design Validation
- Figma To Code
- Serena Code Workflow
- _load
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
- SpellSlots
- AreaSaveAction
- Spellcasting
- _registrar_mago_falso
- GiantFeatures
- build_spell_actions
- normalize_skill
- SaveResult
- classes/__init__.py
- Spell
- _RngExplota
- BerserkerFeatures
- _abilities
- test_caracteristica_asociada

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
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (260 total, 62 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (40): apply_world_tree(), WorldTreeFeatures, _abilities(), _aliado(), _barbaro(), _ctx(), _decision(), _elige_candidato() (+32 more)

### Community 1 - "UsageKind"
Cohesion: 0.12
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (51): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _abilities(), _barbaro(), _berserker(), _ctx() (+43 more)

### Community 3 - "ZealotFeatures"
Cohesion: 0.08
Nodes (11): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, test_apply_anade_trait_y_dos_acciones_bonus(), test_apply_class_por_clave_aplica_zealot() (+3 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.12
Nodes (40): apply_wild_magic(), _abilities(), _barbaro(), _con_cola(), _con_efecto(), espia(), _ctx(), _furia() (+32 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.09
Nodes (45): apply_wild_heart(), _en_5_pies(), WildHeartFeatures, _abilities(), _aliado(), _barbaro(), _ctx(), _furia() (+37 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (30): _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+22 more)

### Community 7 - "_contexto"
Cohesion: 0.08
Nodes (4): ActionSurgeAction, _contexto(), _en_5_pies(), _rasgo()

### Community 8 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (24): psionic_die_sides(), apply_psi_warrior(), _firmas(), _guardado(), _pj(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error() (+16 more)

### Community 9 - "test_spells.py"
Cohesion: 0.08
Nodes (45): SaveAction, spell_action(), apply_concentration(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting() (+37 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.06
Nodes (62): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+54 more)

### Community 11 - "test_giant.py"
Cohesion: 0.14
Nodes (31): apply_giant(), MightyImpelAction, _abilities(), _barbaro(), _ctx(), _furia(), _giant(), _mon() (+23 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (29): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), _abilities(), _ctx() (+21 more)

### Community 13 - "_arquero"
Cohesion: 0.10
Nodes (30): _arco(), _arquero(), _ctx_curving(), _curving(), _RngExplota, _RngNo, test_arcane_shot_crea_usos_por_nivel(), test_arcane_shot_se_reinicia_en_on_turn_start() (+22 more)

### Community 14 - "loader.py"
Cohesion: 0.08
Nodes (13): parse_attach_effects(), _por_datos(), _damage_type(), _norm_name(), _parse_condition_immunities(), _parse_damage_modifiers(), build_condition_action(), build_save_action() (+5 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (56): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, apply_eldritch_knight(), _ctx(), _ek(), _lista(), _orco() (+48 more)

### Community 16 - "_ejecuta"
Cohesion: 0.15
Nodes (16): _ejecuta(), _mods(), _RngFalla, test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+8 more)

### Community 17 - "test_battle_master.py"
Cohesion: 0.06
Nodes (57): maneuvers_known_count(), superiority_die_sides(), apply_battle_master(), _abilities(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+49 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.07
Nodes (49): fighting_spirit_uses(), apply_samurai(), _abilities(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo() (+41 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (26): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _abilities(), _fiendish_legacy() (+18 more)

### Community 20 - "apply_class"
Cohesion: 0.15
Nodes (19): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), _abilities(), _firmas(), _pj() (+11 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.03
Nodes (50): Paquetes con fachada, giants_might_die_sides(), CombatState, _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+42 more)

### Community 22 - "test_usage.py"
Cohesion: 0.11
Nodes (14): _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (51): rage_uses(), apply_barbarian(), SaveModifiers, _abilities(), _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia() (+43 more)

### Community 24 - "test_parry.py"
Cohesion: 0.27
Nodes (20): _arquero_parry(), _ataque(), _ctx(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 25 - "_de"
Cohesion: 0.05
Nodes (15): _contexto(), _armas_melee_de(), _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+7 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 27 - "_invocada"
Cohesion: 0.12
Nodes (14): RuneInvokeAction, _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+6 more)

### Community 28 - "Monster"
Cohesion: 0.15
Nodes (24): Monster, _abilities(), _disparo(), _RngFalla, test_banishing_arrow_falla_la_salvacion_y_deja_incapacitado(), test_banishing_arrow_salvacion_exitosa_no_aplica_condicion(), test_beguiling_arrow_hechiza_y_termina_si_el_aliado_ataca(), test_beguiling_sin_aliados_no_tira_salvacion() (+16 more)

### Community 30 - "ability_check"
Cohesion: 0.14
Nodes (13): skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+5 more)

### Community 31 - "test_pack_tactics.py"
Cohesion: 0.23
Nodes (14): _aliado(), _ctx(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.13
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 33 - "test_lair.py"
Cohesion: 0.10
Nodes (19): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+11 more)

### Community 34 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 35 - "traits/__init__.py"
Cohesion: 0.04
Nodes (18): _mark_dead_if_down(), StateEffect, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+10 more)

### Community 36 - "test_arcane_archer.py"
Cohesion: 0.10
Nodes (24): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), CurvingShotAction, _firmas(), _pj(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter() (+16 more)

### Community 37 - "test_skills.py"
Cohesion: 0.13
Nodes (22): _abilities(), _ctx(), _load_fixture(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_attempt_escapes_tira_la_habilidad(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+14 more)

### Community 38 - "_hechizo"
Cohesion: 0.30
Nodes (17): construir_acciones(), _caster(), _ctx(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+9 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.07
Nodes (31): _apply_condition_riders(), ConditionEffect, end_turn(), _label(), RepeatSave, save_modifiers(), _ctx(), _objetivo() (+23 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), _arma() (+21 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.09
Nodes (6): BarbarianFeatures, ExtendRageAction, RageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.10
Nodes (44): apply_condition(), resolve_attack_range(), _ataque(), _ctx(), _duelo(), _ghoul_con_multiataque_de_garras(), _pj(), _tasa_de_impacto() (+36 more)

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (30): ability_mod(), extra_attacks_for(), rage_damage(), DamageType, log_line(), proficiency_bonus(), sample(), ActionType (+22 more)

### Community 44 - "dorado.py"
Cohesion: 0.08
Nodes (19): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver(), calcular(), _combatientes(), comparar() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.14
Nodes (13): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+5 more)

### Community 46 - "Condition"
Cohesion: 0.19
Nodes (26): Condition, test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _ctx(), _datos(), _duergar(), _pj() (+18 more)

### Community 47 - "pick"
Cohesion: 0.05
Nodes (13): fighting_spirit_temp_hp(), pick(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), _armas_propias() (+5 more)

### Community 48 - "_abilities"
Cohesion: 0.11
Nodes (13): _abilities(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_rune_knight_integra_en_run_combat_con_semilla_fija(), test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_cero_rng_en_invocacion_y_consultas(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_cloud_rune_no_consulta_rng() (+5 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): has_escape_text(), parse_escape(), _skills_for(), EscapeCheck, _ataque(), _check_fijo(), _ctx(), _data() (+39 more)

### Community 51 - "Any"
Cohesion: 0.07
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 52 - "test_area.py"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+14 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.11
Nodes (16): ConditionAction, _ctx(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+8 more)

### Community 57 - "test_battlerager.py"
Cohesion: 0.23
Nodes (30): _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx(), _monstruo() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (56): champion_crit_threshold(), heroic_rally_amount(), apply_champion(), umbral_critico(), _abilities(), _champion(), _fighter(), _firmas() (+48 more)

### Community 60 - "inflict_damage"
Cohesion: 0.04
Nodes (16): roll_dice(), parse_damage_type(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, RuneKnightFeatures, _absorber_pv_temporales(), apply_damage_modifiers() (+8 more)

### Community 61 - "PlayerCharacter"
Cohesion: 0.09
Nodes (23): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+15 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 64 - "random"
Cohesion: 0.18
Nodes (19): AttackModifiers, _abilities(), _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos() (+11 more)

### Community 65 - "_nube_partida"
Cohesion: 0.10
Nodes (14): rune_uses(), runes_known_count(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+6 more)

### Community 66 - "_atacado"
Cohesion: 0.07
Nodes (48): _accion_feinting(), _atacado(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _parry(), _ripostea_directa(), _RngIdx (+40 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (19): Background, normalize_tool(), _add(), load_background(), parse_background(), _abilities(), _pj(), test_apply_background_añade_las_competencias() (+11 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.09
Nodes (36): weapon_mastery_count(), apply_fighter(), maestria_de(), _abilities(), _firmas(), _pj(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter() (+28 more)

### Community 70 - "test_cavalier.py"
Cohesion: 0.11
Nodes (24): cavalier_mark_extra_damage(), cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cargar_main(), _cavalier(), _firmas(), _pj() (+16 more)

### Community 71 - "_trait"
Cohesion: 0.10
Nodes (45): _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva() (+37 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.16
Nodes (19): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+11 more)

### Community 73 - "multiattack_parser.py"
Cohesion: 0.18
Nodes (5): _extract_multiattack_alternatives(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 74 - "test_death.py"
Cohesion: 0.16
Nodes (16): _BonusQueAnota, _ctx(), _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+8 more)

### Community 75 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.14
Nodes (25): doblar_dados(), _accion(), _ataque(), _ctx(), _datos(), _duergar(), _ogro(), _pj() (+17 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 81 - "run_combat"
Cohesion: 0.13
Nodes (15): CombatResult, run_combat(), _summarize_damage(), _eventos(), _load_fixture(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado() (+7 more)

### Community 82 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 83 - "test_proficiency.py"
Cohesion: 0.20
Nodes (19): _abilities(), _pj(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+11 more)

### Community 84 - "_con_estilo"
Cohesion: 0.21
Nodes (17): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+9 more)

### Community 85 - "_abilities"
Cohesion: 0.16
Nodes (20): _abilities(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+12 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (23): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+15 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (13): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+5 more)

### Community 89 - "attack_roll"
Cohesion: 0.14
Nodes (20): _actualizar_distancia(), attack_roll(), DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict() (+12 more)

### Community 90 - "_pj"
Cohesion: 0.22
Nodes (19): espia(), _espiar_divine(), _furia(), _mon(), _pj(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick() (+11 more)

### Community 91 - "legendary_parser.py"
Cohesion: 0.08
Nodes (12): normalize_ability(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas() (+4 more)

### Community 92 - "CombatContext"
Cohesion: 0.05
Nodes (31): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+23 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.09
Nodes (25): apply_beast(), _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad() (+17 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.12
Nodes (39): _abilities(), _aliado(), _barbaro(), _ctx(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia() (+31 more)

### Community 96 - "test_relentless.py"
Cohesion: 0.27
Nodes (12): _ctx(), _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate() (+4 more)

### Community 97 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 98 - "combat/__init__.py"
Cohesion: 0.22
Nodes (14): _aliado(), _ctx(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (28): AncestralGuardianFeatures, apply_ancestral_guardian(), _abilities(), _aliado(), _ataque_fijo(), _barbaro(), _ctx(), _danio_al_aliado() (+20 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _abilities(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "_ctx"
Cohesion: 0.14
Nodes (14): giants_might_uses(), GiantsMightAction, _ctx(), _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma() (+6 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "saving_throw"
Cohesion: 0.03
Nodes (35): d20(), roll_d20(), _log_target(), _cd_ataque(), _en_10_pies(), ChampionFeatures, legendary_resistance(), check_modifiers() (+27 more)

### Community 105 - "test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red"
Cohesion: 0.20
Nodes (3): _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red()

### Community 106 - "Attack"
Cohesion: 0.14
Nodes (28): D20Result, RollMode, Attack, fijar(), espia(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), _spy() (+20 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.11
Nodes (35): _abilities(), _aliado(), _barbaro(), _decision(), _fallos(), _forma(), _guarda_con(), _presencia() (+27 more)

### Community 108 - "_escudo_partida"
Cohesion: 0.15
Nodes (13): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+5 more)

### Community 109 - "_pj"
Cohesion: 0.08
Nodes (26): apply_rune_knight(), _EspiaPrueba, _EspiaSalvacion, _pj(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+18 more)

### Community 110 - "roll_initiative"
Cohesion: 0.20
Nodes (9): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+1 more)

### Community 111 - "attack_modifiers"
Cohesion: 0.13
Nodes (15): attack_modifiers(), _ataque_melee(), _ctx(), _pj(), _sahuagin_con_rasgo(), test_blood_frenzy_aparece_en_el_log_del_ataque(), test_blood_frenzy_da_ventaja_contra_un_objetivo_herido(), test_blood_frenzy_no_aplica_a_criaturas_sin_el_rasgo() (+7 more)

### Community 112 - "load_monster"
Cohesion: 0.13
Nodes (15): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+7 more)

### Community 114 - "_RngSi"
Cohesion: 0.12
Nodes (11): _RngSi, test_arcane_shot_se_aplica_una_sola_vez_por_turno(), test_arcane_shot_se_gasta_un_uso_al_aplicar(), test_daño_de_arcane_shot_es_2d6_antes_del_18(), _dado(), test_daño_de_arcane_shot_es_4d6_desde_el_18(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_piercing_gasta_el_uso_al_sustituir() (+3 more)

### Community 115 - "test_azer.py"
Cohesion: 0.26
Nodes (17): _ataque_melee(), _ataque_ranged(), _azer(), _ctx(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia() (+9 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "warnings"
Cohesion: 0.16
Nodes (7): _resistencia_legendaria(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn(), test_usage_parser_tipo_desconocido_avisa()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "TurnResources"
Cohesion: 0.15
Nodes (19): _entradas(), parse_traits(), TurnResources, test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), _accion(), _ctx() (+11 more)

### Community 123 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Fighter: pendientes reales

### Community 124 - "_especial"
Cohesion: 0.26
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 126 - "_bajo_ataque"
Cohesion: 0.10
Nodes (30): _bajo_ataque(), _defiende(), _parchea_ataque(), _parchea_warding(), _RngExplota, test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_contraataca_al_que_ataca_a_un_aliado(), test_hold_the_line_exige_nivel_10() (+22 more)

### Community 128 - "Abilities"
Cohesion: 0.13
Nodes (13): Abilities, test_sin_condiciones_el_dano_no_cambia(), test_un_petrificado_resiste_y_el_log_lo_dice(), test_sin_autoexito_ni_autofallo_en_pruebas(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella() (+5 more)

### Community 129 - ".alive"
Cohesion: 0.05
Nodes (15): _objetivos_impel(), _hostil(), _aliados_heridos(), _es_aliado(), _otros_enemigos(), _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction (+7 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 132 - "_clamp"
Cohesion: 0.15
Nodes (9): action_surge_uses(), _clamp(), fighter_extra_attacks_for(), indomitable_uses(), second_wind_uses(), test_action_surge_usos_por_nivel_son_1_y_2(), test_indomitable_usos_por_nivel_son_1_2_y_3(), test_los_golpes_del_guerrero_suben_en_5_11_y_20() (+1 more)

### Community 133 - "BattleragerFeatures"
Cohesion: 0.15
Nodes (3): apply_battlerager(), BattleragerFeatures, _nuevo_ataque()

### Community 134 - "test_undead_fortitude.py"
Cohesion: 0.20
Nodes (15): _ctx(), _datos(), _pj(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido() (+7 more)

### Community 137 - "parse_spell"
Cohesion: 0.09
Nodes (16): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla(), _frases() (+8 more)

### Community 139 - "Deep-research specialist"
Cohesion: 0.15
Nodes (12): Anti-patterns, Deep-research specialist, Identity, Language, Output format, Phase 1 - MCP-first (Context7 → DeepWiki → Grep), Phase 2 - Web validation (only if MCP gaps remain), Phase 3 - Cross-validation (+4 more)

### Community 140 - "Design System Implementation"
Cohesion: 0.15
Nodes (12): Anti-patterns, Design System Implementation, Figma Variable Mapping, Format Standards (May 2026), Output, Preferred FSD Placement, Purpose, Quality Rules (+4 more)

### Community 143 - "ry-sec-review"
Cohesion: 0.15
Nodes (12): Anti-patterns, Finding Format, Inputs To Establish, Output, OWASP Review Coverage, Purpose, Review Style, Review Workflow (+4 more)

### Community 144 - "condition_parser.py"
Cohesion: 0.15
Nodes (7): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with(), PLAN OPTIMIZACIÓN

### Community 145 - "WarriorHealAction"
Cohesion: 0.25
Nodes (15): WarriorHealAction, _accion(), _ctx(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores(), test_warrior_curacion_gasta_un_dado_y_suma_pv(), test_warrior_curacion_no_supera_el_maximo(), test_warrior_de_los_dioses_reserva_por_nivel() (+7 more)

### Community 146 - "Serena Memory Sync"
Cohesion: 0.17
Nodes (11): Memory Body Template, Memory Structure, Output, Purpose, Quality Rules, Serena Memory Sync, Stored Locations, Sync Workflow (+3 more)

### Community 147 - "agent"
Cohesion: 0.18
Nodes (11): agent, build, compaction, plan, summary, title, mode, temperature (+3 more)

### Community 149 - "FSD Frontend Architecture"
Cohesion: 0.18
Nodes (10): Anti-patterns, Design Placement, Figma And Generated Code, FSD Frontend Architecture, Import Rule, Layers, Output, Public API Rule (+2 more)

### Community 150 - "begin_turn"
Cohesion: 0.30
Nodes (14): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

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

### Community 156 - "_load"
Cohesion: 0.15
Nodes (12): _data(), _dragon_sintetico(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024(), test_el_lobo_derriba_en_cada_impacto_sin_salvacion() (+4 more)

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

### Community 242 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 243 - "AreaSaveAction"
Cohesion: 0.18
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), AreaSaveAction, test_targeting_fuera_de_rango()

### Community 244 - "Spellcasting"
Cohesion: 0.16
Nodes (7): parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_el_upcast_reescala_el_dano_y_la_curacion(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_curacion_usa_el_modificador_de_caracteristica_no_el_bono_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 245 - "_registrar_mago_falso"
Cohesion: 0.21
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 247 - "build_spell_actions"
Cohesion: 0.29
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 248 - "normalize_skill"
Cohesion: 0.22
Nodes (4): _clean(), normalize_skill(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 249 - "SaveResult"
Cohesion: 0.29
Nodes (10): SaveResult, stub(), stub(), stub(), test_after_failed_save_sin_zealot_devuelve_el_mismo_resultado(), test_revivificacion_no_roba_el_gasto_de_furia_inaguantable(), falla(), salva() (+2 more)

### Community 251 - "Spell"
Cohesion: 0.29
Nodes (3): _uso_de_entrada(), Spell, test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase()

### Community 252 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 254 - "_abilities"
Cohesion: 0.50
Nodes (3): _abilities(), test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng(), test_telekinetic_master_integra_en_run_combat_con_semilla_fija()

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2062 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `AttackRange`, `test_wild_magic.py`, `test_wild_heart.py`, `test_rune_knight.py`, `test_psi_warrior.py`, `test_spells.py`, `test_legendary.py`, `test_giant.py`, `test_utility.py`, `_arquero`, `loader.py`, `test_eldritch_knight.py`, `_ejecuta`, `test_battle_master.py`, `test_samurai.py`, `apply_class`, `combat/attack.py`, `apply_barbarian`, `test_parry.py`, `test_attach.py`, `Monster`, `test_pack_tactics.py`, `test_arcane_archer.py`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `dnd_sim/__init__.py`, `Condition`, `_abilities`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `test_battlerager.py`, `test_champion.py`, `PlayerCharacter`, `random`, `_nube_partida`, `_atacado`, `apply_fighter`, `test_cavalier.py`, `_trait`, `psionic_dice_count`, `test_death.py`, `test_enlarge.py`, `run_combat`, `test_proficiency.py`, `_abilities`, `test_hechizos_pj.py`, `attack_roll`, `_pj`, `legendary_parser.py`, `test_magical.py`, `test_storm_herald.py`, `test_relentless.py`, `_carga`, `test_ancestral_guardian.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `_escudo_partida`, `_pj`, `attack_modifiers`, `load_monster`, `_RngSi`, `test_azer.py`, `TurnResources`, `_bajo_ataque`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `Abilities`, `BattleragerFeatures`, `test_undead_fortitude.py`, `test_sustitucion_hace_un_solo_par_de_picks`, `begin_turn`, `AreaSaveAction`, `_registrar_mago_falso`, `classes/__init__.py`, `_RngExplota`, `_abilities`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10213032581453634 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `.alive`, `AttackRange`, `UsageKind`, `Abilities`, `test_wild_heart.py`, `test_rune_knight.py`, `test_psi_warrior.py`, `parse_spell`, `test_spells.py`, `test_giant.py`, `test_utility.py`, `test_legendary.py`, `loader.py`, `test_eldritch_knight.py`, `condition_parser.py`, `test_battle_master.py`, `_ejecuta`, `test_samurai.py`, `combat/attack.py`, `test_parry.py`, `_de`, `test_attach.py`, `Monster`, `ability_check`, `test_pack_tactics.py`, `test_lair.py`, `LegendaryState`, `traits/__init__.py`, `test_arcane_archer.py`, `test_skills.py`, `_hechizo`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `apply_condition`, `dnd_sim/__init__.py`, `TelekineticMasterAction`, `pick`, `_abilities`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `inflict_damage`, `PlayerCharacter`, `_atacado`, `test_cavalier.py`, `psionic_dice_count`, `ConditionInstance`, `test_enlarge.py`, `PsiBulwarkAction`, `_abilities`, `test_hechizos_pj.py`, `test_storm_herald.py`, `_carga`, `saving_throw`, `Attack`, `_pj`, `attack_modifiers`, `Any`, `TurnResources`, `BerserkerFeatures`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `Monster` (e.g. with `Carpetas` and `_duergar()`) actually correct?**
  _`Monster` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `UsageKind` be split into smaller, more focused modules?**
  _Cohesion score 0.12258064516129032 - nodes in this community are weakly interconnected._
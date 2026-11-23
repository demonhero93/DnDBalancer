# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 351 files · ~297,644 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5528 nodes · 18822 edges · 251 communities (190 shown, 61 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1491 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ad21544d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- UsageKind
- test_berserker.py
- WildHeartFeatures
- pj_1
- helpers/__init__.py
- test_rune_knight.py
- pathlib
- psionic_dice_count
- test_spells.py
- test_legendary.py
- test_giant.py
- Condition
- Monster
- load_monster
- test_eldritch_knight.py
- IntimidatingPresenceAction
- _commanda
- test_samurai.py
- test_races.py
- apply_class
- combat/attack.py
- .spend
- apply_barbarian
- test_parry.py
- _de
- test_attach.py
- _invocada
- ._tirar_dado
- BeastFeatures
- TurnResources
- test_pack_tactics.py
- _parchea_campo
- test_lair.py
- LegendaryState
- traits/__init__.py
- apply_arcane_archer
- test_skills.py
- SpellSlots
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- dnd_sim/__init__.py
- capas.py
- TelekineticMasterAction
- RollMode
- BattleMasterFeatures
- abilities_4
- main.py
- test_checks_escapes.py
- inflict_damage
- test_area.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- ArcaneArcherFeatures
- Abilities
- compilerOptions
- AncestralGuardianFeatures
- _nube_partida
- test_battle_master.py
- normalize_skill
- lsp
- apply_fighter
- pj_2
- test_fighter.py
- _bajo_golpe
- multiattack_parser.py
- test_death.py
- attack_roll
- AGENTS.md
- _RngBajo
- test_enlarge.py
- Customize OpenCode Configuration
- test_psi_warrior.py
- run_combat
- ARCHITECTURE.md
- abilities_2
- _con_estilo
- _marcado
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- eldritch_knight_prepared
- legendary_parser.py
- combatant.py
- permission
- test_magical.py
- test_storm_herald.py
- test_relentless.py
- _carga
- test_martial_advantage.py
- SpellcastingDef
- test_ancestral_guardian.py
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- classes/__init__.py
- load_class_spell_list
- Attack
- test_zealot.py
- _escudo_partida
- pj_3
- apply_eldritch_knight
- test_traits.py
- test_arquitectura.py
- _ctx
- race_parser.py
- ctx_3
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- medir.py
- package.json
- test_superior_invisibility.py
- parse_escape
- normalize_ability
- test_cavalier.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- save_modifiers
- pick
- AGENTS.md — DnDBalancer / dnd_sim
- MultiattackAction
- _clamp
- _aliados_elegibles
- test_undead_fortitude.py
- ActionType
- Deep-research specialist
- Design System Implementation
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ry-sec-review
- condition_parser.py
- _RngMax
- Serena Memory Sync
- agent
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- FSD Frontend Architecture
- test_regeneration.py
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
- _elementos_por_nivel
- ry-deploy.md
- ry-start.md
- ry-sync.md
- README.md
- _golpe_sin_armas
- SaveDamage
- spell_action
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- barbarian/__init__.py
- _dados_hasta
- _slot_table
- SaveResult
- _tabla_cantrip

## God Nodes (most connected - your core abstractions)
1. `Attack` - 278 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 235 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 169 edges
9. `Abilities` - 157 edges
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

## Communities (251 total, 61 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.12
Nodes (28): AttackRange, _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+20 more)

### Community 1 - "UsageKind"
Cohesion: 0.12
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.16
Nodes (33): _berserker(), _ctx(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+25 more)

### Community 3 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (9): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+1 more)

### Community 4 - "pj_1"
Cohesion: 0.12
Nodes (34): _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+26 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (36): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+28 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (31): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+23 more)

### Community 7 - "pathlib"
Cohesion: 0.18
Nodes (10): build_registry(), hits_for(), read(), scan(), transform_file(), write(), generar(), main() (+2 more)

### Community 8 - "psionic_dice_count"
Cohesion: 0.11
Nodes (14): psionic_dice_count(), _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+6 more)

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (45): parse_spell(), _tipo_de_dano(), _desde_fixture(), _monstruo_lanzador(), _npc(), _pj(), _spell_data(), _spellcasting() (+37 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (60): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+52 more)

### Community 11 - "test_giant.py"
Cohesion: 0.09
Nodes (32): apply_giant(), _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+24 more)

### Community 12 - "Condition"
Cohesion: 0.06
Nodes (44): has_escape_text(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), Condition, ConditionInstance, ConditionTracker, _contar() (+36 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+74 more)

### Community 14 - "load_monster"
Cohesion: 0.06
Nodes (23): parse_attach_effects(), _armor_class_value(), _damage_type(), load_monster(), _norm_name(), _parse_condition_immunities(), _parse_damage_modifiers(), build_condition_action() (+15 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (37): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+29 more)

### Community 16 - "IntimidatingPresenceAction"
Cohesion: 0.16
Nodes (14): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14() (+6 more)

### Community 17 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+12 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): fighting_spirit_temp_hp(), _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (21): Race, load_race(), parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "apply_class"
Cohesion: 0.12
Nodes (20): apply_class(), test_apply_class_registra_world_tree(), test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_subclase_de_fighter_inexistente_da_value_error(), test_apply_class_equivalente_a_apply_psi_warrior() (+12 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.05
Nodes (31): Paquetes con fachada, _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+23 more)

### Community 22 - ".spend"
Cohesion: 0.11
Nodes (9): _FixedRandom, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito(), test_recharge_mientras_esta_cargada_no_consume_rng(), test_recharge_recarga_con_5_o_mas_y_falla_con_4() (+1 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (51): rage_uses(), apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia() (+43 more)

### Community 24 - "test_parry.py"
Cohesion: 0.29
Nodes (19): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), _pj(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 25 - "_de"
Cohesion: 0.04
Nodes (16): _contexto(), _armas_melee_de(), BerserkerFeatures, MightyImpelAction, _objetivos_impel(), StormAuraAction, _en_60_pies(), _es_aliado() (+8 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 27 - "_invocada"
Cohesion: 0.13
Nodes (13): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+5 more)

### Community 28 - "._tirar_dado"
Cohesion: 0.15
Nodes (5): _reaccionar_al_fallo(), _reducir_dano_recibido(), _armas_melee_propias(), Battle Master (PHB 2024), 6.2 Cómo se traduce una habilidad a código (convenciones vigentes)

### Community 30 - "TurnResources"
Cohesion: 0.17
Nodes (9): CombatContext, _log(), TurnResources, _contexto_de_reaccion(), _breath(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_per_day_dos_usos_y_luego_can_use_falso() (+1 more)

### Community 31 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.16
Nodes (13): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+5 more)

### Community 33 - "test_lair.py"
Cohesion: 0.10
Nodes (21): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+13 more)

### Community 34 - "LegendaryState"
Cohesion: 0.11
Nodes (17): lair_phase(), LairAction, LegendaryState, _presupuesto(), MAPA de dnd_sim, test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), _ctx(), _enemigo() (+9 more)

### Community 35 - "traits/__init__.py"
Cohesion: 0.04
Nodes (18): _mark_dead_if_down(), DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+10 more)

### Community 36 - "apply_arcane_archer"
Cohesion: 0.12
Nodes (18): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato() (+10 more)

### Community 37 - "test_skills.py"
Cohesion: 0.07
Nodes (32): skill_ability(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check() (+24 more)

### Community 38 - "SpellSlots"
Cohesion: 0.11
Nodes (26): SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _caster(), _enemigo() (+18 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (21): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+13 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), _arma() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.09
Nodes (45): apply_condition(), resolve_attack_range(), ctx_5(), _ghoul(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_una_condicion_no_inmune_se_aplica_con_normalidad(), _ataque() (+37 more)

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (26): ability_mod(), extra_attacks_for(), rage_damage(), superiority_dice_count(), d20(), roll_d20(), roll_dice(), DamageType (+18 more)

### Community 44 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (11): TelekineticMasterAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito(), test_las_distancias_de_30_ft_son_dato_sin_efecto(), test_sin_uso_gratuito_la_activacion_de_telekinetic_master_gasta_un_dado() (+3 more)

### Community 46 - "RollMode"
Cohesion: 0.16
Nodes (24): RollMode, _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+16 more)

### Community 48 - "abilities_4"
Cohesion: 0.12
Nodes (12): test_telekinetic_master_integra_en_run_combat_con_semilla_fija(), test_cloud_rune_guards_sin_rng(), test_fire_rune_guards_sin_rng_y_pick_no(), _revienta(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_cloud_rune_no_consulta_rng(), test_sin_subclase_la_fire_rune_no_consulta_rng(), test_sin_subclase_la_stone_rune_no_consulta_rng() (+4 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (21): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+13 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (46): ability_check(), begin_turn(), _ataque(), _check_fijo(), _ctx(), _data(), _duelo(), _load() (+38 more)

### Community 51 - "inflict_damage"
Cohesion: 0.03
Nodes (43): _apply_condition_riders(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures (+35 more)

### Community 52 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.14
Nodes (10): _InmuneMientrasActivo, _pj(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas(), test_las_condiciones_no_modeladas_no_avisan_en_el_cargador(), test_sin_el_rasgo_la_condicion_no_bloquea() (+2 more)

### Community 57 - "random"
Cohesion: 0.07
Nodes (52): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque() (+44 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (38): champion_crit_threshold(), heroic_rally_amount(), apply_champion(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error() (+30 more)

### Community 60 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 61 - "Abilities"
Cohesion: 0.09
Nodes (28): Abilities, _percentil(), simulate(), PlayerCharacter, test_owlbear_multiattack_exact_counts(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano() (+20 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 65 - "_nube_partida"
Cohesion: 0.10
Nodes (14): rune_uses(), runes_known_count(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+6 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.04
Nodes (108): maneuvers_known_count(), superiority_die_sides(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+100 more)

### Community 67 - "normalize_skill"
Cohesion: 0.09
Nodes (19): Background, _clean(), normalize_skill(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes() (+11 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.11
Nodes (29): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+21 more)

### Community 70 - "pj_2"
Cohesion: 0.11
Nodes (21): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+13 more)

### Community 71 - "test_fighter.py"
Cohesion: 0.10
Nodes (50): second_wind_uses(), _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _objetivo(), _save_fallada() (+42 more)

### Community 72 - "_bajo_golpe"
Cohesion: 0.18
Nodes (18): _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 73 - "multiattack_parser.py"
Cohesion: 0.18
Nodes (5): _extract_multiattack_alternatives(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 74 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 75 - "attack_roll"
Cohesion: 0.17
Nodes (9): _actualizar_distancia(), attack_roll(), _mode_tag(), _parchea_warding(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste(), test_warding_no_se_acumula_con_la_resistencia_previa(), test_warding_protege_al_aliado_del_cavalier() (+1 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.16
Nodes (20): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice() (+12 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (18): bulwark_targets(), psionic_die_sides(), PsiBulwarkAction, _bulwark(), _psi(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+10 more)

### Community 81 - "run_combat"
Cohesion: 0.17
Nodes (13): CombatResult, run_combat(), _summarize_damage(), _load_fixture(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_copias_de_un_monstruo_tienen_estado_independiente() (+5 more)

### Community 82 - "ARCHITECTURE.md"
Cohesion: 0.14
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 83 - "abilities_2"
Cohesion: 0.13
Nodes (22): ability_check_bonus(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia() (+14 more)

### Community 84 - "_con_estilo"
Cohesion: 0.16
Nodes (18): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+10 more)

### Community 85 - "_marcado"
Cohesion: 0.24
Nodes (12): _marca_con(), _marcado(), _RngSi, test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan(), test_marca_al_impactar_con_ataque_cuerpo_a_cuerpo(), test_no_marca_con_ataque_a_distancia(), test_no_marca_si_el_ataque_falla() (+4 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (26): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+18 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 90 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 91 - "legendary_parser.py"
Cohesion: 0.08
Nodes (18): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+10 more)

### Community 92 - "combatant.py"
Cohesion: 0.05
Nodes (26): normalize_tool(), CombatState, combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _invoke_policy(), _run_combat() (+18 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.10
Nodes (20): apply_beast(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+12 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.10
Nodes (30): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+22 more)

### Community 96 - "test_relentless.py"
Cohesion: 0.10
Nodes (21): _declara_uso(), _entradas(), parse_traits(), _usage(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali() (+13 more)

### Community 97 - "_carga"
Cohesion: 0.16
Nodes (14): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+6 more)

### Community 98 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 99 - "SpellcastingDef"
Cohesion: 0.13
Nodes (10): SpellcastingDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.12
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion (+5 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (27): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "classes/__init__.py"
Cohesion: 0.05
Nodes (12): _renunciar_ventaja(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, ChampionFeatures, EldritchKnightFeatures (+4 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (35): D20Result, Attack, _build_party(), espia(), test_los_nuevos_campos_de_attack_no_cambian_las_fichas_existentes(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+27 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.07
Nodes (65): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _mon(), _accion(), _aliado(), _ctx(), _decision() (+57 more)

### Community 108 - "_escudo_partida"
Cohesion: 0.13
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 109 - "pj_3"
Cohesion: 0.07
Nodes (32): fighting_spirit_uses(), apply_rune_knight(), apply_samurai(), Samurai (XGE), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_sin_subclase_no_hay_acciones_de_telekinetic_master() (+24 more)

### Community 110 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (30): _avisar_ganchos_de_turno(), attack_modifiers(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba (+22 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "_ctx"
Cohesion: 0.18
Nodes (8): SpellFixedDamageAction, _ctx(), test_el_hechizado_ataca_a_los_de_su_propio_bando(), test_el_hechizado_invierte_los_objetivos_de_ataque(), test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar(), test_la_guia_suma_un_d4_a_una_prueba_y_no_se_consume(), test_solo_se_mantiene_una_concentracion()

### Community 114 - "race_parser.py"
Cohesion: 0.20
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 115 - "ctx_3"
Cohesion: 0.26
Nodes (17): ctx_3(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia() (+9 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "dorado.py"
Cohesion: 0.33
Nodes (6): calcular(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 120 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "test_superior_invisibility.py"
Cohesion: 0.35
Nodes (10): pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 124 - "parse_escape"
Cohesion: 0.25
Nodes (5): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 126 - "test_cavalier.py"
Cohesion: 0.09
Nodes (41): cavalier_mark_extra_damage(), _accion_marca(), _bajo_ataque(), _cargar_main(), _defiende(), _especial(), _parchea_ataque(), _pick_sin_decision() (+33 more)

### Community 128 - "save_modifiers"
Cohesion: 0.20
Nodes (10): _condiciones(), save_modifiers(), _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 129 - "pick"
Cohesion: 0.02
Nodes (28): giants_might_die_sides(), pick(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _contexto(), _en_5_pies(), _es_aliado() (+20 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 132 - "_clamp"
Cohesion: 0.18
Nodes (7): action_surge_uses(), _clamp(), fighter_extra_attacks_for(), indomitable_uses(), weapon_mastery_count(), test_los_golpes_del_guerrero_suben_en_5_11_y_20(), test_maestria_con_armas_cuenta_segun_el_nivel()

### Community 134 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 137 - "ActionType"
Cohesion: 0.04
Nodes (27): _condicion_con_salvacion(), _condiciones_de_frase(), _frases(), ActionType, actor_is_alive(), CombatAction, _en_accion_de_ataque(), _living_enemies() (+19 more)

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

### Community 146 - "Serena Memory Sync"
Cohesion: 0.17
Nodes (11): Memory Body Template, Memory Structure, Output, Purpose, Quality Rules, Serena Memory Sync, Stored Locations, Sync Workflow (+3 more)

### Community 147 - "agent"
Cohesion: 0.18
Nodes (11): agent, build, compaction, plan, summary, title, mode, temperature (+3 more)

### Community 149 - "FSD Frontend Architecture"
Cohesion: 0.18
Nodes (10): Anti-patterns, Design Placement, Figma And Generated Code, FSD Frontend Architecture, Import Rule, Layers, Output, Public API Rule (+2 more)

### Community 150 - "test_regeneration.py"
Cohesion: 0.30
Nodes (13): _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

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
Cohesion: 0.13
Nodes (13): _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024() (+5 more)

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

### Community 243 - "SaveDamage"
Cohesion: 0.09
Nodes (13): _check_fields(), _construir(), _error(), load_lair(), build_save_action(), SaveAction, AreaSaveAction, ConditionAction (+5 more)

### Community 244 - "spell_action"
Cohesion: 0.07
Nodes (23): _avisar(), build_spell_actions(), _extender_tabla(), parse_spellcasting(), _sumar_dados(), _uso_de_entrada(), Spell, spell_action() (+15 more)

### Community 245 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (8): _def_mago_falso(), _guerrero(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios(), test_sin_hechizos_la_pasada_extra_de_oleada_no_cambia_nada()

### Community 246 - "barbarian/__init__.py"
Cohesion: 0.10
Nodes (6): NaturalWeapon, GiantFeatures, apply_world_tree(), WorldTreeFeatures, test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara()

### Community 249 - "SaveResult"
Cohesion: 0.11
Nodes (24): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, falla(), espia(), stub() (+16 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2050 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **61 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `AttackRange`, `test_berserker.py`, `pj_1`, `helpers/__init__.py`, `test_rune_knight.py`, `test_undead_fortitude.py`, `psionic_dice_count`, `ActionType`, `test_legendary.py`, `test_giant.py`, `Condition`, `Monster`, `load_monster`, `test_eldritch_knight.py`, `test_spells.py`, `_commanda`, `test_samurai.py`, `apply_class`, `combat/attack.py`, `test_regeneration.py`, `apply_barbarian`, `test_parry.py`, `test_attach.py`, `test_pack_tactics.py`, `apply_arcane_archer`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `dnd_sim/__init__.py`, `RollMode`, `abilities_4`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `Abilities`, `_nube_partida`, `test_battle_master.py`, `apply_fighter`, `pj_2`, `test_fighter.py`, `_bajo_golpe`, `test_death.py`, `attack_roll`, `test_enlarge.py`, `test_psi_warrior.py`, `abilities_2`, `_marcado`, `test_hechizos_pj.py`, `test_extra_damage.py`, `legendary_parser.py`, `combatant.py`, `test_magical.py`, `test_storm_herald.py`, `test_relentless.py`, `_carga`, `test_ancestral_guardian.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `_escudo_partida`, `pj_3`, `apply_eldritch_knight`, `test_traits.py`, `_golpe_sin_armas`, `SaveDamage`, `spell_action`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `barbarian/__init__.py`, `ctx_3`, `test_superior_invisibility.py`, `test_cavalier.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.11846689895470383 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `save_modifiers`, `pick`, `test_berserker.py`, `WildHeartFeatures`, `AttackRange`, `helpers/__init__.py`, `test_rune_knight.py`, `UsageKind`, `psionic_dice_count`, `ActionType`, `test_spells.py`, `test_giant.py`, `test_legendary.py`, `Monster`, `load_monster`, `test_eldritch_knight.py`, `condition_parser.py`, `IntimidatingPresenceAction`, `test_samurai.py`, `combat/attack.py`, `test_parry.py`, `_de`, `test_attach.py`, `test_pack_tactics.py`, `test_lair.py`, `LegendaryState`, `traits/__init__.py`, `test_skills.py`, `SpellSlots`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `apply_condition`, `dnd_sim/__init__.py`, `RollMode`, `BattleMasterFeatures`, `abilities_4`, `test_checks_escapes.py`, `inflict_damage`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `ArcaneArcherFeatures`, `Abilities`, `test_battle_master.py`, `_bajo_golpe`, `test_enlarge.py`, `test_psi_warrior.py`, `test_hechizos_pj.py`, `combatant.py`, `test_storm_herald.py`, `_carga`, `_ctx`, `classes/__init__.py`, `Attack`, `test_traits.py`, `_ctx`, `SaveDamage`, `spell_action`, `barbarian/__init__.py`, `test_superior_invisibility.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `UsageKind` be split into smaller, more focused modules?**
  _Cohesion score 0.12258064516129032 - nodes in this community are weakly interconnected._
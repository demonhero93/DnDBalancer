# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 356 files · ~299,923 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5571 nodes · 18858 edges · 216 communities (188 shown, 28 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1717 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `82e61208`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pj_1
- inflict_damage
- AttackRange
- roll_modifiers.py
- test_wild_magic.py
- _mon
- test_rune_knight.py
- pathlib
- _de
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- .activar_aura
- ctx_4
- helpers/__init__.py
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- apply_class
- combat/attack.py
- run_combat
- apply_barbarian
- ZealotFeatures
- .alive
- test_attach.py
- test_magical.py
- roll_d20
- ArcaneArcherFeatures
- fighter.py
- test_martial_advantage.py
- _parchea_campo
- _pj
- test_lair.py
- puntos.py
- pj_3
- ActionType
- _registrar_mago_falso
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- condition_parser.py
- saving_throw
- eldritch_knight_prepared
- TelekineticMasterAction
- Condition
- pick
- test_psi_warrior.py
- test_death.py
- test_checks_escapes.py
- build_spell_actions
- test_area.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- IntimidatingPresenceAction
- Abilities
- compilerOptions
- Puntos de extensión de dnd_sim
- apply_battle_master
- attack_roll
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- wild_heart.py
- _trait
- psionic_dice_count
- abilities_2
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- AGENTS.md
- encounter.py
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- test_turn_resistance.py
- StormHeraldFeatures
- medir.py
- _con_estilo
- ChampionFeatures
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- test_pack_tactics.py
- UsageKind
- apply_condition
- permission
- BeastFeatures
- test_storm_herald.py
- test_parry.py
- extra_attacks_for
- SpellSlots
- normalize_skill
- load_monster
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- AncestralGuardianFeatures
- load_class_spell_list
- Attack
- test_zealot.py
- Trait
- mapa.py
- test_ancestral_guardian.py
- test_traits.py
- Arquitectura de `dnd_sim`
- GiantFeatures
- ActionSurgeAction
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- test_el_proyectil_magico_dana_completo_al_ghost
- package.json
- multiattack_parser.py
- aplicar_lanzamiento
- EldritchKnightFeatures
- test_skills.py
- test_cavalier.py
- capas.py
- test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando
- MultiattackAction
- AGENTS.md — DnDBalancer / dnd_sim
- attempt_escapes
- runes_known_count
- dnd_sim/__init__.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_fighter.py
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- CombatContext
- Deep-research specialist
- Design System Implementation
- ry-sec-review
- _RngMax
- Serena Memory Sync
- agent
- FSD Frontend Architecture
- begin_turn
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
- spell_parser.py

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

## Communities (216 total, 28 thin omitted)

### Community 0 - "pj_1"
Cohesion: 0.10
Nodes (39): test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), _aliado(), _decision(), _elige_candidato() (+31 more)

### Community 1 - "inflict_damage"
Cohesion: 0.09
Nodes (15): DamageType, parse_damage_type(), _parse_damage_modifiers(), _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage() (+7 more)

### Community 2 - "AttackRange"
Cohesion: 0.13
Nodes (40): AttackRange, _golpe_sin_armas(), _berserker(), _ctx(), _furia_lista(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados() (+32 more)

### Community 3 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (19): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+11 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.10
Nodes (28): _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+20 more)

### Community 5 - "_mon"
Cohesion: 0.13
Nodes (45): test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _mon(), test_el_aura_no_funciona_fuera_de_la_furia(), _aliado(), _furia(), _mods(), _pick_fijo() (+37 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+24 more)

### Community 7 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 8 - "_de"
Cohesion: 0.16
Nodes (4): ExtendRageAction, _rasgo(), _contexto(), _de()

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (46): parse_spell(), dado_por_nivel(), spell_action(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting() (+38 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (58): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), _pj(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+50 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+4 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (31): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano() (+23 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (85): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+77 more)

### Community 14 - ".activar_aura"
Cohesion: 0.15
Nodes (6): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado()

### Community 15 - "ctx_4"
Cohesion: 0.16
Nodes (27): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_el_truco_sustituido_usa_la_cd_y_el_escalado_del_pj(), test_eldritch_strike_en_nivel_9_no_actua(), test_eldritch_strike_marca_al_objetivo_al_impactar_con_arma() (+19 more)

### Community 16 - "helpers/__init__.py"
Cohesion: 0.10
Nodes (23): _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+15 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (21): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "apply_class"
Cohesion: 0.12
Nodes (18): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto() (+10 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.05
Nodes (31): _agrandado(), _apply_condition_riders(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+23 more)

### Community 22 - "run_combat"
Cohesion: 0.07
Nodes (27): CombatResult, run_combat(), _summarize_damage(), _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+19 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "ZealotFeatures"
Cohesion: 0.08
Nodes (9): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _furia_de() (+1 more)

### Community 25 - ".alive"
Cohesion: 0.04
Nodes (16): _armas_melee_de(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _retribucion() (+8 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "test_magical.py"
Cohesion: 0.10
Nodes (20): apply_beast(), _cache_data(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico() (+12 more)

### Community 28 - "roll_d20"
Cohesion: 0.10
Nodes (6): d20(), roll_d20(), WeaponAttackAction, _habilitar_armas_naturales(), Champion (PHB 2024), Eldritch Knight (PHB 2024)

### Community 29 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.12
Nodes (18): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+10 more)

### Community 33 - "_pj"
Cohesion: 0.18
Nodes (14): _dragon(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida(), test_reproducibilidad_con_guarida() (+6 more)

### Community 34 - "test_lair.py"
Cohesion: 0.09
Nodes (20): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), lairs_dir() (+12 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "pj_3"
Cohesion: 0.07
Nodes (29): fighting_spirit_uses(), rune_uses(), runic_shield_uses(), apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+21 more)

### Community 37 - "ActionType"
Cohesion: 0.04
Nodes (26): normalize_ability(), normalize_tool(), CombatState, parse_attach_effects(), _check_fields(), _construir(), _error(), _damage_type() (+18 more)

### Community 38 - "_registrar_mago_falso"
Cohesion: 0.19
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (21): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy() (+13 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (10): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), _sentence_with(), has_escape_text(), parse_escape() (+2 more)

### Community 43 - "saving_throw"
Cohesion: 0.04
Nodes (29): __dir__(), __getattr__(), roll_dice(), log_line(), proficiency_bonus(), AttackEntry, _infusion(), _pendiente() (+21 more)

### Community 44 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (16): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+8 more)

### Community 46 - "Condition"
Cohesion: 0.17
Nodes (27): Condition, _is_petrified(), attack_modifiers(), ctx_3(), _accion(), _ataque(), _datos(), _duergar() (+19 more)

### Community 47 - "pick"
Cohesion: 0.03
Nodes (16): pick(), sample(), _armas_propias(), _en_5_pies(), FighterFeatures, BattleMasterRallyAction, FeintingAttackAction, _aliados() (+8 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (22): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+14 more)

### Community 49 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (45): EscapeCheck, _ataque(), _check_fijo(), _fake(), _ctx(), _data(), _duelo(), _load() (+37 more)

### Community 51 - "build_spell_actions"
Cohesion: 0.18
Nodes (11): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado() (+3 more)

### Community 52 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+14 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.09
Nodes (17): ConditionEffect, _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+9 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (60): apply_cavalier(), apply_champion(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto() (+52 more)

### Community 60 - "IntimidatingPresenceAction"
Cohesion: 0.10
Nodes (11): RageAction, apply_berserker(), BerserkerFeatures, IntimidatingPresenceAction, _presencia_ctx(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_sin_usos_no_esta_disponible(), test_presencia_uso_adicional_gasta_un_uso_de_furia() (+3 more)

### Community 61 - "Abilities"
Cohesion: 0.06
Nodes (46): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+38 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (17): Attach, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+9 more)

### Community 64 - "apply_battle_master"
Cohesion: 0.08
Nodes (31): maneuvers_known_count(), apply_battle_master(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _pj(), test_apply_battle_master_exige_la_clase_fighter() (+23 more)

### Community 65 - "attack_roll"
Cohesion: 0.07
Nodes (32): _actualizar_distancia(), attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige() (+24 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.05
Nodes (95): roll_initiative(), TurnResources, consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _commanda(), _conoce_sweeping() (+87 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.08
Nodes (34): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+26 more)

### Community 70 - "wild_heart.py"
Cohesion: 0.11
Nodes (6): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, _cobertura()

### Community 71 - "_trait"
Cohesion: 0.15
Nodes (32): _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno() (+24 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 73 - "abilities_2"
Cohesion: 0.19
Nodes (20): test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency(), test_monstruo_no_tiene_level() (+12 more)

### Community 74 - "test_eldritch_knight.py"
Cohesion: 0.20
Nodes (13): apply_eldritch_knight(), modificar_salvacion(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19() (+5 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.12
Nodes (12): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN (+4 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "encounter.py"
Cohesion: 0.07
Nodes (22): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra(), _turno() (+14 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.10
Nodes (26): doblar_dados(), Spellcasting, _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj() (+18 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 83 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 84 - "_con_estilo"
Cohesion: 0.14
Nodes (20): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+12 more)

### Community 85 - "ChampionFeatures"
Cohesion: 0.16
Nodes (3): heroic_rally_amount(), ChampionFeatures, test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero()

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "UsageKind"
Cohesion: 0.05
Nodes (37): is_area_action(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas() (+29 more)

### Community 92 - "apply_condition"
Cohesion: 0.06
Nodes (61): apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), RepeatSave, resolve_attack_range(), ctx_5(), _ataque() (+53 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.10
Nodes (28): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+20 more)

### Community 96 - "test_parry.py"
Cohesion: 0.06
Nodes (63): _declara_uso(), _entradas(), parse_traits(), _usage(), ctx_2(), pj_7(), _arquero_parry(), _ataque() (+55 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "SpellSlots"
Cohesion: 0.13
Nodes (21): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+13 more)

### Community 99 - "normalize_skill"
Cohesion: 0.15
Nodes (4): _clean(), normalize_skill(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 100 - "load_monster"
Cohesion: 0.09
Nodes (22): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+14 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (25): giants_might_uses(), GiantsMightAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+17 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (33): D20Result, RollMode, Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+25 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (76): rage_damage(), SaveResult, falla(), espia(), _salvacion(), stub(), stub(), _accion() (+68 more)

### Community 108 - "Trait"
Cohesion: 0.05
Nodes (3): Trait, BloodFrenzy, test_hooks_solo_devuelve_los_que_sobrescriben_el_hook()

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "test_ancestral_guardian.py"
Cohesion: 0.13
Nodes (29): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+21 more)

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (30): _atacante(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+22 more)

### Community 112 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 114 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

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

### Community 120 - "test_el_proyectil_magico_dana_completo_al_ghost"
Cohesion: 0.47
Nodes (5): _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (10): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 125 - "test_skills.py"
Cohesion: 0.10
Nodes (20): check_modifiers(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+12 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.04
Nodes (84): cavalier_mark_uses(), warding_maneuver_uses(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+76 more)

### Community 127 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 128 - "test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando"
Cohesion: 0.20
Nodes (6): test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy(), test_eldritch_strike_aparece_en_el_log_del_combate(), test_la_oleada_de_accion_del_ek_no_lanza_hechizos(), test_un_ek_lanza_un_truco_sin_gastar_espacio_en_combate()

### Community 129 - "MultiattackAction"
Cohesion: 0.25
Nodes (3): MultiattackAction, test_improved_war_magic_consume_dos_ataques_y_gasta_un_espacio(), test_war_magic_sustituye_un_ataque_por_un_truco_y_consume_ese_ataque()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "attempt_escapes"
Cohesion: 0.33
Nodes (3): attempt_escapes(), _contar(), _queda_accion()

### Community 132 - "runes_known_count"
Cohesion: 0.40
Nodes (3): runes_known_count(), _runas_sin_fuego(), test_tabla_runes_known_count_por_nivel()

### Community 133 - "dnd_sim/__init__.py"
Cohesion: 0.06
Nodes (16): resolve_roll_mode(), apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon (+8 more)

### Community 135 - "test_fighter.py"
Cohesion: 0.11
Nodes (16): ability_mod(), _action_surge(), _check_fallada(), _ctx_recursos(), _RngBajo, test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado() (+8 more)

### Community 137 - "CombatContext"
Cohesion: 0.05
Nodes (25): _objetivo_enganche(), valid_targets(), actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+17 more)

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

### Community 244 - "spell_parser.py"
Cohesion: 0.06
Nodes (18): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+10 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2065 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `pj_1`, `inflict_damage`, `AttackRange`, `test_wild_magic.py`, `dnd_sim/__init__.py`, `_mon`, `test_fighter.py`, `test_rune_knight.py`, `CombatContext`, `test_spells.py`, `test_legendary.py`, `test_utility.py`, `Monster`, `ctx_4`, `helpers/__init__.py`, `test_samurai.py`, `apply_class`, `combat/attack.py`, `begin_turn`, `apply_barbarian`, `test_attach.py`, `test_magical.py`, `_parchea_campo`, `pj_3`, `ActionType`, `_registrar_mago_falso`, `test_magic_resistance.py`, `test_mastery.py`, `saving_throw`, `Condition`, `test_psi_warrior.py`, `test_death.py`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `Abilities`, `apply_battle_master`, `attack_roll`, `test_battle_master.py`, `apply_fighter`, `_trait`, `psionic_dice_count`, `abilities_2`, `test_eldritch_knight.py`, `test_enlarge.py`, `_con_estilo`, `test_hechizos_pj.py`, `test_extra_damage.py`, `test_pack_tactics.py`, `UsageKind`, `apply_condition`, `test_storm_herald.py`, `test_parry.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_ancestral_guardian.py`, `test_traits.py`, `test_azer.py`, `multiattack_parser.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pj_1` be split into smaller, more focused modules?**
  _Cohesion score 0.10030165912518854 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `dnd_sim/__init__.py`, `RuneKnightFeatures`, `combat/attack.py`, `ZealotFeatures`, `.alive`, `ArcaneArcherFeatures`, `BarbarianFeatures`, `saving_throw`, `pick`, `test_condition_immunities.py`, `IntimidatingPresenceAction`, `Puntos de extensión de dnd_sim`, `wild_heart.py`, `StormHeraldFeatures`, `ChampionFeatures`, `BeastFeatures`, `test_parry.py`, `test_sustituir_ataque.py`, `AncestralGuardianFeatures`, `test_traits.py`, `GiantFeatures`, `spell_parser.py`, `EldritchKnightFeatures`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `inflict_damage` be split into smaller, more focused modules?**
  _Cohesion score 0.08771929824561403 - nodes in this community are weakly interconnected._
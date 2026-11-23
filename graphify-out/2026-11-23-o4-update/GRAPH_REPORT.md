# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 352 files · ~297,606 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5529 nodes · 18815 edges · 216 communities (179 shown, 37 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1553 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e5300b78`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- UsageKind
- AttackRange
- wild_heart.py
- pj_1
- helpers/__init__.py
- test_rune_knight.py
- pathlib
- roll_d20
- test_spells.py
- test_legendary.py
- test_giant.py
- test_utility.py
- Monster
- load_monster
- test_eldritch_knight.py
- dnd_sim/__init__.py
- inflict_damage
- _samurai
- test_races.py
- apply_class
- combat/attack.py
- test_usage.py
- apply_barbarian
- SpellSlots
- _de
- test_attach.py
- _invocada
- BattleragerFeatures
- classes/base.py
- conditions.py
- test_pack_tactics.py
- DamageTransfer
- test_lair.py
- LegendaryState
- traits/__init__.py
- SamuraiFeatures
- test_skills.py
- _pj_lanzador
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- model/actions.py
- capas.py
- TelekineticMasterAction
- test_invisibility.py
- BattleMasterFeatures
- resolve_attack_range
- main.py
- test_checks_escapes.py
- .activar_aura
- test_area.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- valid_targets
- PlayerCharacter
- compilerOptions
- Trait
- AncestralGuardianFeatures
- _nube_partida
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- BerserkerFeatures
- _trait
- test_psi_warrior.py
- StormHeraldFeatures
- test_death.py
- CheckModifiers
- AGENTS.md
- _RngBajo
- Condition
- Customize OpenCode Configuration
- apply_psi_warrior
- run_combat
- ARCHITECTURE.md
- abilities_2
- _con_estilo
- Spellcasting
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- ActionSurgeAction
- legendary_parser.py
- encounter.py
- permission
- TurnResources
- _mon
- test_parry.py
- superiority_dice_count
- test_martial_advantage.py
- SpellcastingDef
- test_ancestral_guardian.py
- test_sustituir_ataque.py
- pj_3
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- fighter/__init__.py
- load_class_spell_list
- Attack
- test_zealot.py
- cavalier_mark_extra_damage
- test_samurai.py
- extra_attacks_for
- RollMode
- test_arquitectura.py
- _RasgoDePrueba
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- medir.py
- package.json
- PJSpellAction
- normalize_ability
- test_cavalier.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- roll_modifiers.py
- pick
- AGENTS.md — DnDBalancer / dnd_sim
- test_fighter.py
- CombatContext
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
- AttackAction
- spell_parser.py
- aplicar_lanzamiento
- giant.py
- saving_throw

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

## Communities (216 total, 37 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (31): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree() (+23 more)

### Community 1 - "UsageKind"
Cohesion: 0.08
Nodes (21): is_area_action(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, UsageKind, _area_action(), _data() (+13 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (49): AttackRange, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista(), _presencia_ctx() (+41 more)

### Community 3 - "wild_heart.py"
Cohesion: 0.12
Nodes (5): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, _cobertura()

### Community 4 - "pj_1"
Cohesion: 0.11
Nodes (33): test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), _con_cola(), _con_efecto(), espia() (+25 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (35): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+27 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (58): runic_shield_uses(), _accion_storm(), _escudo_partida(), _fuego(), _parchea_escudo(), _pick(), _parchea_fuego(), _piedra() (+50 more)

### Community 7 - "pathlib"
Cohesion: 0.18
Nodes (10): build_registry(), hits_for(), read(), scan(), transform_file(), write(), generar(), main() (+2 more)

### Community 8 - "roll_d20"
Cohesion: 0.08
Nodes (5): d20(), roll_d20(), _en_5_pies(), _es_aliado(), Champion (PHB 2024)

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (42): parse_spell(), spell_action(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion() (+34 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.08
Nodes (57): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), _pj(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+49 more)

### Community 11 - "test_giant.py"
Cohesion: 0.12
Nodes (22): _furia(), _giant(), _siempre_falla(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+14 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (31): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano() (+23 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (88): arcane_shot_options_known(), arcane_shot_uses(), Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving() (+80 more)

### Community 14 - "load_monster"
Cohesion: 0.04
Nodes (33): doblar_dados(), parse_attach_effects(), _armor_class_value(), _damage_type(), _extract_multiattack_alternatives(), load_monster(), _norm_name(), _parse_condition_immunities() (+25 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (56): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, apply_eldritch_knight(), _ek(), _lista(), _orco(), _pj() (+48 more)

### Community 16 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (30): ActionType, CombatAction, ExtendRageAction, RageAction, apply_ancestral_guardian(), apply_battlerager(), _nuevo_ataque(), SpikedArmorAction (+22 more)

### Community 17 - "inflict_damage"
Cohesion: 0.10
Nodes (12): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros(), _notify_damage_dealt() (+4 more)

### Community 18 - "_samurai"
Cohesion: 0.12
Nodes (30): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+22 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "apply_class"
Cohesion: 0.13
Nodes (18): apply_class(), test_apply_class_registra_los_tres_entornos(), test_apply_class_por_clave_aplica_zealot(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_class_equivalente_a_apply_champion(), _trait(), test_apply_class_reenvía_el_estilo_de_combate(), test_subclase_de_fighter_inexistente_da_value_error() (+10 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.03
Nodes (36): Paquetes con fachada, CombatState, DamageType, parse_damage_type(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano() (+28 more)

### Community 22 - "test_usage.py"
Cohesion: 0.11
Nodes (14): _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.10
Nodes (45): rage_uses(), apply_barbarian(), _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+37 more)

### Community 24 - "SpellSlots"
Cohesion: 0.19
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_sobrecarga_elige_entre_los_espacios_disponibles_con_pick(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 25 - "_de"
Cohesion: 0.05
Nodes (12): _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de(), _es_aliado_vivo(), _orden_tamano(), BattleMasterRallyAction (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.10
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 27 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+4 more)

### Community 29 - "classes/base.py"
Cohesion: 0.19
Nodes (6): ClassDef, normalize_class_name(), _params_de(), register_class(), test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 30 - "conditions.py"
Cohesion: 0.08
Nodes (14): actor_is_alive(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _label(), _queda_accion(), remove_condition() (+6 more)

### Community 31 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 32 - "DamageTransfer"
Cohesion: 0.21
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 33 - "test_lair.py"
Cohesion: 0.10
Nodes (18): _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+10 more)

### Community 34 - "LegendaryState"
Cohesion: 0.12
Nodes (17): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), _ctx(), _enemigo(), _Stub (+9 more)

### Community 35 - "traits/__init__.py"
Cohesion: 0.05
Nodes (12): HeatedBody, Parry, TurnResistance, aliados_capaces(), _condicion_posicional(), MartialAdvantage, PackTactics, SuperiorInvisibility (+4 more)

### Community 37 - "test_skills.py"
Cohesion: 0.06
Nodes (30): _clean(), normalize_skill(), skill_ability(), has_escape_text(), parse_escape(), _skills_for(), skill_bonus(), skill_check() (+22 more)

### Community 38 - "_pj_lanzador"
Cohesion: 0.26
Nodes (14): construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir(), test_la_concentracion_se_pierde_al_quedar_incapacitado() (+6 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (31): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy() (+23 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.11
Nodes (44): Abilities, apply_condition(), end_turn(), ctx_5(), _ataque(), _duelo(), _pj(), _tasa_de_impacto() (+36 more)

### Community 43 - "model/actions.py"
Cohesion: 0.05
Nodes (14): roll_dice(), log_line(), proficiency_bonus(), sample(), _bolstering(), _espiritu(), _flores(), _infusion() (+6 more)

### Community 44 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "test_invisibility.py"
Cohesion: 0.21
Nodes (24): ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+16 more)

### Community 47 - "BattleMasterFeatures"
Cohesion: 0.10
Nodes (6): _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 48 - "resolve_attack_range"
Cohesion: 0.22
Nodes (9): resolve_attack_range(), _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia() (+1 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (46): ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), EscapeCheck (+38 more)

### Community 51 - ".activar_aura"
Cohesion: 0.14
Nodes (6): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado()

### Community 52 - "test_area.py"
Cohesion: 0.21
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+15 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (69): WeaponAttackAction, BeastFeatures, CallTheHuntBonus, _habilitar_armas_naturales(), _abilities(), _barb(), _beast(), _ctx() (+61 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (14): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (59): champion_crit_threshold(), heroic_rally_amount(), apply_cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+51 more)

### Community 60 - "valid_targets"
Cohesion: 0.09
Nodes (6): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 61 - "PlayerCharacter"
Cohesion: 0.09
Nodes (23): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), test_reproducibilidad_con_condiciones(), test_simulacion_con_ghoul_informa_de_turnos_perdidos() (+15 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "Trait"
Cohesion: 0.05
Nodes (3): Trait, BloodFrenzy, test_hooks_solo_devuelve_los_que_sobrescriben_el_hook()

### Community 65 - "_nube_partida"
Cohesion: 0.09
Nodes (15): giants_might_uses(), rune_uses(), runes_known_count(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+7 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.03
Nodes (126): maneuvers_known_count(), superiority_die_sides(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+118 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (15): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.10
Nodes (31): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+23 more)

### Community 71 - "_trait"
Cohesion: 0.13
Nodes (36): ability_mod(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+28 more)

### Community 72 - "test_psi_warrior.py"
Cohesion: 0.07
Nodes (49): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+41 more)

### Community 74 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 75 - "CheckModifiers"
Cohesion: 0.20
Nodes (5): CheckModifiers, SaveModifiers, test_danger_sense_da_ventaja_en_salvaciones_de_des(), test_danger_sense_no_funciona_incapacitado(), test_indomitable_might_usa_el_valor_de_fue()

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 78 - "Condition"
Cohesion: 0.13
Nodes (25): Condition, check_modifiers(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+17 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "apply_psi_warrior"
Cohesion: 0.07
Nodes (27): bulwark_targets(), psionic_die_sides(), apply_psi_warrior(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, PsiWarriorFeatures, _telekinetic_master_vigente() (+19 more)

### Community 81 - "run_combat"
Cohesion: 0.16
Nodes (15): run_combat(), _summarize_damage(), _load_fixture(), test_reproducibilidad_con_guarida(), combate(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+7 more)

### Community 82 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (8): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 83 - "abilities_2"
Cohesion: 0.17
Nodes (21): test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+13 more)

### Community 84 - "_con_estilo"
Cohesion: 0.14
Nodes (20): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+12 more)

### Community 85 - "Spellcasting"
Cohesion: 0.22
Nodes (3): Spellcasting, test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase()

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

### Community 91 - "legendary_parser.py"
Cohesion: 0.07
Nodes (21): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+13 more)

### Community 92 - "encounter.py"
Cohesion: 0.07
Nodes (23): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+15 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "TurnResources"
Cohesion: 0.09
Nodes (23): TurnResources, apply_beast(), _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+15 more)

### Community 95 - "_mon"
Cohesion: 0.11
Nodes (33): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), espia(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+25 more)

### Community 96 - "test_parry.py"
Cohesion: 0.07
Nodes (60): _entradas(), parse_traits(), ctx_2(), pj_7(), _arquero_parry(), _ataque(), _datos(), _fijar_d20() (+52 more)

### Community 98 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 99 - "SpellcastingDef"
Cohesion: 0.09
Nodes (18): spell_slots_for(), SpellcastingDef, SubclassDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+10 more)

### Community 100 - "test_ancestral_guardian.py"
Cohesion: 0.12
Nodes (33): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+25 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "pj_3"
Cohesion: 0.06
Nodes (36): apply_rune_knight(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _ctx(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), _rune() (+28 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "fighter/__init__.py"
Cohesion: 0.09
Nodes (5): apply_champion(), ChampionFeatures, EldritchKnightFeatures, test_apply_champion_sin_clase_guerrero_da_value_error(), test_remarkable_athlete_no_concede_competencia_en_atletismo()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (41): D20Result, _actualizar_distancia(), attack_roll(), Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido() (+33 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (78): rage_damage(), SaveResult, falla(), stub(), stub(), _accion(), _aliado(), _ctx() (+70 more)

### Community 109 - "test_samurai.py"
Cohesion: 0.09
Nodes (17): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete() (+9 more)

### Community 111 - "RollMode"
Cohesion: 0.09
Nodes (29): RollMode, attack_modifiers(), _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.24
Nodes (5): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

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

### Community 120 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (83): cavalier_mark_uses(), warding_maneuver_uses(), consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+75 more)

### Community 128 - "roll_modifiers.py"
Cohesion: 0.13
Nodes (7): _condiciones(), fusionar_modo(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion(), umbral_critico()

### Community 129 - "pick"
Cohesion: 0.03
Nodes (22): giants_might_die_sides(), pick(), _en_accion_de_ataque(), _living_enemies(), _sustituir_ataque_por_hechizo(), _armas_melee_de(), _cd(), _en_30_pies() (+14 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 132 - "test_fighter.py"
Cohesion: 0.12
Nodes (18): action_surge_uses(), _clamp(), fighter_extra_attacks_for(), indomitable_uses(), second_wind_uses(), weapon_mastery_count(), _action_surge(), _ctx_recursos() (+10 more)

### Community 137 - "CombatContext"
Cohesion: 0.08
Nodes (13): CombatContext, _log(), HealAction, SpellAction, SpellAttackAction, SpellFixedDamageAction, SpellStateAction, dado_por_nivel() (+5 more)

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

### Community 243 - "AttackAction"
Cohesion: 0.09
Nodes (12): _check_fields(), _construir(), _error(), load_lair(), AttackAction, SaveAction, AreaSaveAction, ConditionAction (+4 more)

### Community 244 - "spell_parser.py"
Cohesion: 0.06
Nodes (25): _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+17 more)

### Community 245 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (15): aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso() (+7 more)

### Community 249 - "saving_throw"
Cohesion: 0.06
Nodes (18): _apply_condition_riders(), _log_target(), RepeatSave, apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria(), _inflict_for_save() (+10 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2051 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **37 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `roll_modifiers.py`, `pick`, `AttackRange`, `wild_heart.py`, `test_world_tree.py`, `helpers/__init__.py`, `test_rune_knight.py`, `UsageKind`, `test_spells.py`, `test_legendary.py`, `test_giant.py`, `test_utility.py`, `Monster`, `load_monster`, `test_eldritch_knight.py`, `condition_parser.py`, `dnd_sim/__init__.py`, `inflict_damage`, `_samurai`, `combat/attack.py`, `test_attach.py`, `conditions.py`, `test_pack_tactics.py`, `DamageTransfer`, `test_lair.py`, `LegendaryState`, `traits/__init__.py`, `SamuraiFeatures`, `test_skills.py`, `_pj_lanzador`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `apply_condition`, `model/actions.py`, `TelekineticMasterAction`, `test_invisibility.py`, `BattleMasterFeatures`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `valid_targets`, `PlayerCharacter`, `test_battle_master.py`, `BerserkerFeatures`, `test_psi_warrior.py`, `StormHeraldFeatures`, `apply_psi_warrior`, `test_hechizos_pj.py`, `_mon`, `test_parry.py`, `test_ancestral_guardian.py`, `pj_3`, `Attack`, `test_samurai.py`, `RollMode`, `AttackAction`, `spell_parser.py`, `giant.py`, `normalize_ability`, `test_cavalier.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1014799154334038 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `AttackRange`, `pj_1`, `helpers/__init__.py`, `test_fighter.py`, `test_rune_knight.py`, `CombatContext`, `test_spells.py`, `test_giant.py`, `test_legendary.py`, `Monster`, `load_monster`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `test_utility.py`, `_samurai`, `apply_class`, `combat/attack.py`, `begin_turn`, `apply_barbarian`, `test_attach.py`, `test_pack_tactics.py`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `model/actions.py`, `test_invisibility.py`, `resolve_attack_range`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `PlayerCharacter`, `_nube_partida`, `test_battle_master.py`, `apply_fighter`, `_trait`, `test_psi_warrior.py`, `test_death.py`, `Condition`, `abilities_2`, `_con_estilo`, `test_hechizos_pj.py`, `test_extra_damage.py`, `legendary_parser.py`, `TurnResources`, `_mon`, `test_parry.py`, `test_ancestral_guardian.py`, `test_sustituir_ataque.py`, `pj_3`, `test_zealot.py`, `test_samurai.py`, `RollMode`, `AttackAction`, `test_azer.py`, `aplicar_lanzamiento`, `test_cavalier.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `UsageKind` be split into smaller, more focused modules?**
  _Cohesion score 0.08350951374207188 - nodes in this community are weakly interconnected._
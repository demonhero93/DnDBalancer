# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 354 files · ~298,056 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5545 nodes · 18756 edges · 238 communities (182 shown, 56 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1662 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `30e93aa4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- test_loader_actions.py
- AttackRange
- saving_throw
- test_wild_magic.py
- helpers/__init__.py
- test_rune_knight.py
- pathlib
- _de
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- .activar_aura
- test_eldritch_knight.py
- BattleragerFeatures
- .alive
- test_samurai.py
- test_races.py
- apply_class
- inflict_damage
- ActionUsage
- apply_barbarian
- Any
- wild_magic.py
- test_attach.py
- GiantsMightAction
- Samurai (XGE)
- ArcaneArcherFeatures
- fighter.py
- test_martial_advantage.py
- _parchea_campo
- run_combat
- test_lair.py
- ZealotFeatures
- apply_rune_knight
- normalize_ability
- _registrar_mago_falso
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- condition_parser.py
- dnd_sim/__init__.py
- eldritch_knight_prepared
- TelekineticMasterAction
- Condition
- pick
- test_psi_warrior.py
- main.py
- test_checks_escapes.py
- build_spell_actions
- test_area.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- BerserkerFeatures
- Abilities
- compilerOptions
- traits/__init__.py
- apply_battle_master
- attack_roll
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- WildHeartFeatures
- _trait
- psionic_dice_count
- abilities_2
- apply_eldritch_knight
- _revienta
- AGENTS.md
- encounter.py
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- test_turn_resistance.py
- StormHeraldFeatures
- medir.py
- _con_estilo
- fighter/__init__.py
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- ConditionInstance
- loader.py
- apply_condition
- permission
- test_magical.py
- pj_1
- test_parry.py
- extra_attacks_for
- SpellSlots
- PsiWarriorFeatures
- load_monster
- test_sustituir_ataque.py
- pj_3
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- parse_traits
- load_class_spell_list
- Attack
- test_zealot.py
- mapa.py
- test_ancestral_guardian.py
- test_traits.py
- Arquitectura de `dnd_sim`
- MightyImpelAction
- test_undead_fortitude.py
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- TurnResources
- package.json
- multiattack_parser.py
- caster.py
- _FixedRandom
- test_skills.py
- test_cavalier.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- _nombres_candidatas
- _default_targeting
- AGENTS.md — DnDBalancer / dnd_sim
- parse_escape
- barbarian/__init__.py
- _RngBajo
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
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py

## Import Cycles
- None detected.

## Communities (238 total, 56 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (31): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+23 more)

### Community 1 - "test_loader_actions.py"
Cohesion: 0.18
Nodes (13): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+5 more)

### Community 2 - "AttackRange"
Cohesion: 0.10
Nodes (50): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista() (+42 more)

### Community 3 - "saving_throw"
Cohesion: 0.06
Nodes (24): _log_target(), legendary_resistance(), cobertura_bulwark_activa(), fusionar_modo(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion() (+16 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (39): SaveResult, _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), stub(), test_al_entrar_en_furia_tira_en_la_tabla() (+31 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+24 more)

### Community 7 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 8 - "_de"
Cohesion: 0.14
Nodes (5): apply_storm_herald(), StormAuraAction, _contexto(), _de(), _armas_melee_de()

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (40): parse_spell(), spell_action(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+32 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (61): legendary_phase(), LegendaryAction, _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+53 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+4 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (27): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), _ctx(), _mon(), _pj() (+19 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (84): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+76 more)

### Community 14 - ".activar_aura"
Cohesion: 0.14
Nodes (6): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado()

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (37): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+29 more)

### Community 17 - ".alive"
Cohesion: 0.04
Nodes (15): _bando_del(), _defensa_del_bando(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando(), _armas_melee_de(), _objetivos_impel(), _aliados_heridos() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "apply_class"
Cohesion: 0.07
Nodes (31): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_apply_class_registra_wild_magic(), test_apply_class_registra_world_tree() (+23 more)

### Community 21 - "inflict_damage"
Cohesion: 0.03
Nodes (56): Paquetes con fachada, CombatState, DamageType, parse_damage_type(), proficiency_bonus(), _agrandado(), _apply_condition_riders(), _bonus_de_rasgos() (+48 more)

### Community 22 - "ActionUsage"
Cohesion: 0.10
Nodes (24): ActionUsage, UsageKind, MAPA de dnd_sim, _load_fixture(), _breath(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "Any"
Cohesion: 0.12
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 25 - "wild_magic.py"
Cohesion: 0.06
Nodes (15): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+7 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker() (+23 more)

### Community 27 - "GiantsMightAction"
Cohesion: 0.16
Nodes (11): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada() (+3 more)

### Community 28 - "Samurai (XGE)"
Cohesion: 0.12
Nodes (6): fighting_spirit_temp_hp(), fighting_spirit_uses(), _procesar_turnos_extra(), Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel(), test_tabla_fighting_spirit_uses_por_nivel()

### Community 29 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), giants_might_die_sides(), indomitable_uses() (+19 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.27
Nodes (13): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+5 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 33 - "run_combat"
Cohesion: 0.16
Nodes (16): run_combat(), _summarize_damage(), _dragon(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones() (+8 more)

### Community 34 - "test_lair.py"
Cohesion: 0.06
Nodes (29): _check_fields(), _construir(), _error(), load_lair(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos() (+21 more)

### Community 35 - "ZealotFeatures"
Cohesion: 0.13
Nodes (7): rage_damage(), _reserva_dados(), ZealotFeatures, test_rage_damage_tabla_phb(), test_apply_class_por_clave_aplica_zealot(), test_clave_de_registro_zealot_en_barbarian(), _trait()

### Community 36 - "apply_rune_knight"
Cohesion: 0.15
Nodes (10): apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion(), test_pasivo_de_veneno_solo_si_conoces_hill() (+2 more)

### Community 38 - "_registrar_mago_falso"
Cohesion: 0.19
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (24): ConditionEffect, save_modifiers(), _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "condition_parser.py"
Cohesion: 0.14
Nodes (5): _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), _sentence_with()

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (30): ability_mod(), __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), log_line(), sample() (+22 more)

### Community 44 - "eldritch_knight_prepared"
Cohesion: 0.15
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "Condition"
Cohesion: 0.15
Nodes (30): Condition, ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+22 more)

### Community 47 - "pick"
Cohesion: 0.04
Nodes (13): pick(), _armas_propias(), _en_5_pies(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+5 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (13): psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia() (+5 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (48): ability_check(), EscapeCheck, _prueba(), _ataque(), _check_fijo(), _fake(), _ctx(), _data() (+40 more)

### Community 51 - "build_spell_actions"
Cohesion: 0.18
Nodes (11): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado() (+3 more)

### Community 52 - "test_area.py"
Cohesion: 0.24
Nodes (20): AreaTargeting, select_area_targets(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado(), test_cada_pj_es_elegido_aproximadamente_el_62_5_por_ciento() (+12 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (65): _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy(), _forma() (+57 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.12
Nodes (14): _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+6 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (60): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), umbral_critico(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+52 more)

### Community 61 - "Abilities"
Cohesion: 0.08
Nodes (32): Abilities, _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano() (+24 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "traits/__init__.py"
Cohesion: 0.04
Nodes (17): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+9 more)

### Community 64 - "apply_battle_master"
Cohesion: 0.08
Nodes (31): maneuvers_known_count(), apply_battle_master(), _atacado_fijo(), _bm(), _completa(), _pj(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3() (+23 more)

### Community 65 - "attack_roll"
Cohesion: 0.10
Nodes (22): _actualizar_distancia(), attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), _runas_sin_fuego() (+14 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.05
Nodes (94): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _commanda(), _conoce_sweeping(), _d20_fijo(), _decide() (+86 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.09
Nodes (40): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+32 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.12
Nodes (5): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "_trait"
Cohesion: 0.08
Nodes (48): second_wind_uses(), _action_surge(), _check_fallada(), _ctx(), _ctx_recursos(), _fighter(), _objetivo(), _save_fallada() (+40 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.18
Nodes (19): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto() (+11 more)

### Community 73 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 74 - "apply_eldritch_knight"
Cohesion: 0.27
Nodes (10): apply_eldritch_knight(), _lista(), _pj(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error() (+2 more)

### Community 75 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "encounter.py"
Cohesion: 0.07
Nodes (30): combat_finished(), living_teams(), _objetivo_enganche(), _avisar_ganchos_de_turno(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx() (+22 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.10
Nodes (26): doblar_dados(), Spellcasting, _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj() (+18 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 81 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 83 - "medir.py"
Cohesion: 0.36
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

### Community 84 - "_con_estilo"
Cohesion: 0.16
Nodes (18): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+10 more)

### Community 85 - "fighter/__init__.py"
Cohesion: 0.04
Nodes (20): heroic_rally_amount(), _renunciar_ventaja(), CavalierFeatures, apply_champion(), ChampionFeatures, EldritchKnightFeatures, apply_samurai(), SamuraiFeatures (+12 more)

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista() (+16 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "test_extra_damage.py"
Cohesion: 0.15
Nodes (19): ExtraDamage, DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj() (+11 more)

### Community 90 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 91 - "loader.py"
Cohesion: 0.05
Nodes (31): is_area_action(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre() (+23 more)

### Community 92 - "apply_condition"
Cohesion: 0.07
Nodes (56): apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), resolve_attack_range(), ctx_5(), _ataque() (+48 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.06
Nodes (21): SaveAction, apply_beast(), BeastFeatures, CallTheHuntBonus, FormOfTheBeast, _habilitar_armas_naturales(), _ctx(), _pj() (+13 more)

### Community 95 - "pj_1"
Cohesion: 0.06
Nodes (58): _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+50 more)

### Community 96 - "test_parry.py"
Cohesion: 0.27
Nodes (20): ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), _pj() (+12 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "SpellSlots"
Cohesion: 0.13
Nodes (21): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+13 more)

### Community 100 - "load_monster"
Cohesion: 0.06
Nodes (31): _armor_class_value(), load_monster(), _parse_condition_immunities(), _parse_damage_modifiers(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number() (+23 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.11
Nodes (14): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+6 more)

### Community 102 - "pj_3"
Cohesion: 0.08
Nodes (29): _ctx(), _EspiaPrueba, _EspiaSalvacion, test_cloud_rune_guards_sin_rng(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+21 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "parse_traits"
Cohesion: 0.13
Nodes (12): _declara_uso(), _entradas(), parse_traits(), _usage(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion() (+4 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (31): D20Result, RollMode, Attack, fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+23 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (71): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _mon(), _accion(), _aliado(), _ctx(), _decision() (+63 more)

### Community 109 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 110 - "test_ancestral_guardian.py"
Cohesion: 0.08
Nodes (33): AncestralGuardianFeatures, apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado() (+25 more)

### Community 111 - "test_traits.py"
Cohesion: 0.06
Nodes (43): attack_modifiers(), _condiciones(), _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj() (+35 more)

### Community 112 - "Arquitectura de `dnd_sim`"
Cohesion: 0.12
Nodes (13): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+5 more)

### Community 113 - "MightyImpelAction"
Cohesion: 0.17
Nodes (3): apply_giant(), GiantFeatures, MightyImpelAction

### Community 114 - "test_undead_fortitude.py"
Cohesion: 0.19
Nodes (14): pj_7(), test_remove_invisibility_on_action_respeta_el_flag(), _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido() (+6 more)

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

### Community 120 - "TurnResources"
Cohesion: 0.33
Nodes (3): TurnResources, test_el_proyectil_magico_dana_completo_al_ghost(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (7): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 123 - "caster.py"
Cohesion: 0.14
Nodes (6): SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 125 - "test_skills.py"
Cohesion: 0.06
Nodes (33): _clean(), normalize_skill(), skill_ability(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+25 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.05
Nodes (83): CavalierMarkAttackAction, consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+75 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 132 - "parse_escape"
Cohesion: 0.22
Nodes (5): has_escape_text(), parse_escape(), _skills_for(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 133 - "barbarian/__init__.py"
Cohesion: 0.10
Nodes (10): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, NaturalWeapon, apply_wild_magic(), WildSurgeAction, apply_world_tree(), WorldTreeFeatures (+2 more)

### Community 137 - "CombatContext"
Cohesion: 0.05
Nodes (26): valid_targets(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), AreaSaveAction (+18 more)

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
Cohesion: 0.07
Nodes (16): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla(), _frases() (+8 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2061 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **56 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `AttackRange`, `test_wild_magic.py`, `barbarian/__init__.py`, `helpers/__init__.py`, `test_rune_knight.py`, `test_spells.py`, `test_legendary.py`, `CombatContext`, `test_utility.py`, `Monster`, `test_eldritch_knight.py`, `test_samurai.py`, `apply_class`, `inflict_damage`, `begin_turn`, `apply_barbarian`, `test_attach.py`, `test_lair.py`, `_registrar_mago_falso`, `test_magic_resistance.py`, `test_mastery.py`, `dnd_sim/__init__.py`, `Condition`, `test_psi_warrior.py`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `Abilities`, `apply_battle_master`, `attack_roll`, `test_battle_master.py`, `apply_fighter`, `psionic_dice_count`, `abilities_2`, `apply_eldritch_knight`, `_revienta`, `encounter.py`, `test_enlarge.py`, `_con_estilo`, `fighter/__init__.py`, `test_hechizos_pj.py`, `test_extra_damage.py`, `loader.py`, `apply_condition`, `test_magical.py`, `pj_1`, `test_parry.py`, `load_monster`, `test_sustituir_ataque.py`, `pj_3`, `test_zealot.py`, `test_ancestral_guardian.py`, `test_traits.py`, `test_undead_fortitude.py`, `test_azer.py`, `multiattack_parser.py`, `test_cavalier.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10465116279069768 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `.on_rage_start`, `barbarian/__init__.py`, `.on_rage_end`, `.reduce_damage_to_allies`, `CombatContext`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `BattleragerFeatures`, `.alive`, `.grant_save_modifiers`, `.after_failed_save`, `inflict_damage`, `.modify_check_modifiers`, `wild_magic.py`, `test_attach.py`, `.after_failed_check`, `ArcaneArcherFeatures`, `fighter.py`, `ZealotFeatures`, `BarbarianFeatures`, `pick`, `test_condition_immunities.py`, `BerserkerFeatures`, `traits/__init__.py`, `.blocks_condition`, `WildHeartFeatures`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `StormHeraldFeatures`, `.survives_at_zero_hp`, `fighter/__init__.py`, `.on_reduced_to_zero_hp`, `.extra_actions`, `.defensive_ac_bonus`, `test_magical.py`, `PsiWarriorFeatures`, `test_sustituir_ataque.py`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `parse_traits`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `Any`, `.modify_incoming_damage`, `test_ancestral_guardian.py`, `test_traits.py`, `MightyImpelAction`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.09995477159656264 - nodes in this community are weakly interconnected._
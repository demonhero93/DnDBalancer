# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 360 files · ~298,377 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5535 nodes · 18832 edges · 225 communities (186 shown, 39 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1556 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52d5fa49`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- test_loader_actions.py
- test_berserker.py
- saving_throw
- test_wild_magic.py
- mon_1
- test_rune_knight.py
- pathlib
- _de
- test_spells.py
- test_legendary.py
- helpers/__init__.py
- test_utility.py
- Monster
- StormHeraldFeatures
- test_eldritch_knight.py
- BattleragerFeatures
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- apply_class
- combat/attack.py
- ActionUsage
- apply_barbarian
- ZealotFeatures
- wild_magic.py
- test_attach.py
- _clamp
- SamuraiFeatures
- apply_arcane_archer
- _nube_partida
- test_martial_advantage.py
- _parchea_campo
- _pj
- test_lair.py
- _marca_con
- pj_3
- test_skills.py
- Spellcasting
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- apply_condition
- ActionType
- _carga
- TelekineticMasterAction
- Condition
- pick
- test_psi_warrior.py
- main.py
- test_checks_escapes.py
- TurnResources
- test_area.py
- test_beast.py
- ctx_5
- test_battlerager.py
- test_champion.py
- inflict_damage
- PlayerCharacter
- compilerOptions
- Trait
- apply_battle_master
- _escudo_partida
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- WildHeartFeatures
- _trait
- psionic_dice_count
- abilities_2
- _especial
- _revienta
- AGENTS.md
- test_death.py
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- AttackRange
- Psi Warrior (PHB 2024)
- random
- _con_estilo
- fighter/__init__.py
- opencode.json
- test_hechizos_pj.py
- json
- attack_roll
- ConditionTracker
- loader.py
- Abilities
- permission
- test_magical.py
- pj_1
- test_parry.py
- test_pack_tactics.py
- Combatant
- PsiWarriorFeatures
- load_monster
- test_sustituir_ataque.py
- _ctx
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- trait_parser.py
- load_class_spell_list
- Attack
- test_zealot.py
- test_cavalier.py
- run_combat
- AncestralGuardianFeatures
- test_traits.py
- test_arquitectura.py
- GiantFeatures
- test_undead_fortitude.py
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- _ctx_recursos
- package.json
- multiattack_parser.py
- PJSpellAction
- test_superior_invisibility.py
- dnd_sim/__init__.py
- _bajo_ataque
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Cavalier (XGE)
- .alive
- AGENTS.md — DnDBalancer / dnd_sim
- _duelo
- parse_escape
- .on_turn_start
- CavalierFeatures
- _RngBajo
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- CombatContext
- Deep-research specialist
- Design System Implementation
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- ry-sec-review
- LegendaryAction
- _RngMax
- Serena Memory Sync
- agent
- test_el_coste_por_defecto_es_uno_y_el_nombre_queda_limpio
- FSD Frontend Architecture
- begin_turn
- test_el_patron_de_texto_libre_esta_validado_contra_los_fixtures
- @opencode-ai/plugin
- Design Validation
- Figma To Code
- Serena Code Workflow
- test_resistance_probability_medio_convierte_about_50_por_ciento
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
- test_el_cli_tiene_las_opciones_legendarias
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
- AreaSaveAction
- spell_parser.py

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 223 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 169 edges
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

## Communities (225 total, 39 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.09
Nodes (34): apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion() (+26 more)

### Community 1 - "test_loader_actions.py"
Cohesion: 0.17
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.05
Nodes (74): RageAction, apply_ancestral_guardian(), apply_berserker(), _armas_melee_de(), BerserkerFeatures, _golpe_sin_armas(), IntimidatingPresenceAction, _aliado() (+66 more)

### Community 3 - "saving_throw"
Cohesion: 0.05
Nodes (35): _apply_condition_riders(), _log_target(), _cd_ataque(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia() (+27 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.10
Nodes (28): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+20 more)

### Community 5 - "mon_1"
Cohesion: 0.13
Nodes (38): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+30 more)

### Community 6 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+35 more)

### Community 7 - "pathlib"
Cohesion: 0.11
Nodes (15): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+7 more)

### Community 8 - "_de"
Cohesion: 0.04
Nodes (16): _en_5_pies(), _furia_de(), _cobertura(), _contexto(), _de(), _es_aliado_vivo(), _orden_tamano(), ActionSurgeAction (+8 more)

### Community 9 - "test_spells.py"
Cohesion: 0.08
Nodes (48): parse_spell(), AttackAction, SpellFixedDamageAction, spell_action(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), _npc(), _pj(), _spell_data() (+40 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.08
Nodes (55): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), _pj(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 11 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (42): rage_damage(), apply_giant(), MightyImpelAction, _furia(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+34 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (27): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _ctx(), _mon(), _pj() (+19 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (91): Monster, consumir_marcas(), _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota (+83 more)

### Community 14 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (59): eldritch_knight_cantrips(), eldritch_knight_prepared(), _en_accion_de_ataque(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), Eldritch Knight (PHB 2024), _ek() (+51 more)

### Community 16 - "BattleragerFeatures"
Cohesion: 0.12
Nodes (5): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, test_apply_exige_clase_barbaro()

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "apply_class"
Cohesion: 0.06
Nodes (36): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_registro_de_subclase_requiere_nivel_3(), test_apply_class_equivalente_a_apply_champion() (+28 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.08
Nodes (21): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo(), daño_base_arma(), _decidir_maniobra() (+13 more)

### Community 22 - "ActionUsage"
Cohesion: 0.07
Nodes (28): ActionUsage, UsageKind, MAPA de dnd_sim, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+20 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (52): extra_attacks_for(), rage_uses(), apply_barbarian(), ExtendRageAction, SaveModifiers, _ctx(), _pj(), _resultado() (+44 more)

### Community 24 - "ZealotFeatures"
Cohesion: 0.10
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 25 - "wild_magic.py"
Cohesion: 0.12
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx(), _datos() (+21 more)

### Community 27 - "_clamp"
Cohesion: 0.07
Nodes (22): _clamp(), giants_might_die_sides(), giants_might_uses(), runes_known_count(), runic_shield_uses(), GiantsMightAction, Rune Knight (TCE), _giant_pj() (+14 more)

### Community 28 - "SamuraiFeatures"
Cohesion: 0.10
Nodes (6): fighting_spirit_temp_hp(), fighting_spirit_uses(), SamuraiFeatures, Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel(), test_tabla_fighting_spirit_uses_por_nivel()

### Community 29 - "apply_arcane_archer"
Cohesion: 0.06
Nodes (22): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, CurvingShotAction, _pj() (+14 more)

### Community 30 - "_nube_partida"
Cohesion: 0.16
Nodes (13): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+5 more)

### Community 31 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 33 - "_pj"
Cohesion: 0.20
Nodes (12): _dragon(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida(), test_sin_fichero_no_actua_ni_loguea() (+4 more)

### Community 34 - "test_lair.py"
Cohesion: 0.12
Nodes (18): lair_phase(), LairAction, _ctx(), _enemigo(), lairs_dir(), _Stub, test_dos_acciones_uniformes(), test_fixture_sintetica_carga() (+10 more)

### Community 35 - "_marca_con"
Cohesion: 0.24
Nodes (8): _marca_con(), _RngSi, test_no_marca_con_ataque_a_distancia(), test_no_marca_si_el_ataque_falla(), test_no_se_arma_si_el_marcado_dana_al_cavalier(), test_remarcar_sustituye_a_la_anterior(), test_reset_de_combate_limpia_la_marca_de_cavalier(), test_sin_usos_no_hay_rng()

### Community 36 - "pj_3"
Cohesion: 0.11
Nodes (22): apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+14 more)

### Community 37 - "test_skills.py"
Cohesion: 0.09
Nodes (20): ability_check_bonus(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+12 more)

### Community 38 - "Spellcasting"
Cohesion: 0.13
Nodes (9): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (24): ConditionEffect, LegendaryState, _ctx(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "apply_condition"
Cohesion: 0.12
Nodes (22): apply_condition(), _as_condition(), _condicion_bloqueada(), _ataque(), _duelo(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja(), test_critico_automatico_contra_paralizado_a_cuerpo_a_cuerpo() (+14 more)

### Community 43 - "ActionType"
Cohesion: 0.05
Nodes (18): roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), _objetivo_enganche(), valid_targets() (+10 more)

### Community 44 - "_carga"
Cohesion: 0.15
Nodes (15): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+7 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "Condition"
Cohesion: 0.18
Nodes (26): Condition, ctx_3(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+18 more)

### Community 47 - "pick"
Cohesion: 0.06
Nodes (12): pick(), actor_is_alive(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+4 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (12): psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar() (+4 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (38): ability_check(), EscapeCheck, _prueba(), _check_fijo(), _fake(), _ctx(), _data(), _load() (+30 more)

### Community 51 - "TurnResources"
Cohesion: 0.15
Nodes (11): build_spell_actions(), TurnResources, _contexto_de_reaccion(), trigger_reaction(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio() (+3 more)

### Community 52 - "test_area.py"
Cohesion: 0.20
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+15 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (70): WeaponAttackAction, apply_beast(), BeastFeatures, CallTheHuntBonus, _habilitar_armas_naturales(), _abilities(), _barb(), _beast() (+62 more)

### Community 54 - "ctx_5"
Cohesion: 0.12
Nodes (16): ConditionAction, ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+8 more)

### Community 57 - "test_battlerager.py"
Cohesion: 0.22
Nodes (30): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (50): champion_crit_threshold(), heroic_rally_amount(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+42 more)

### Community 60 - "inflict_damage"
Cohesion: 0.06
Nodes (15): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros() (+7 more)

### Community 61 - "PlayerCharacter"
Cohesion: 0.10
Nodes (22): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+14 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "Trait"
Cohesion: 0.02
Nodes (18): Attach, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+10 more)

### Community 64 - "apply_battle_master"
Cohesion: 0.07
Nodes (32): maneuvers_known_count(), superiority_dice_count(), superiority_die_sides(), apply_battle_master(), _atacado_fijo(), _bm(), _completa(), _pj() (+24 more)

### Community 65 - "_escudo_partida"
Cohesion: 0.18
Nodes (11): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos(), test_runic_shield_sin_reentrada_solo_una_repeticion_por_ataque() (+3 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.05
Nodes (86): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _commanda(), _conoce_sweeping(), _d20_fijo(), _decide() (+78 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.18
Nodes (13): Background, load_background(), parse_background(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_load_background_descarga_solo_el_pedido(), _fake(), test_load_background_propaga_el_error_de_la_api() (+5 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.09
Nodes (36): action_surge_uses(), fighter_extra_attacks_for(), indomitable_uses(), weapon_mastery_count(), apply_fighter(), _pj_con_armas(), test_action_surge_usos_por_nivel_son_1_y_2(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+28 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "_trait"
Cohesion: 0.12
Nodes (39): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+31 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.14
Nodes (21): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+13 more)

### Community 73 - "abilities_2"
Cohesion: 0.17
Nodes (21): test_apply_background_añade_las_competencias(), test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito() (+13 more)

### Community 74 - "_especial"
Cohesion: 0.17
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 75 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 77 - "test_death.py"
Cohesion: 0.16
Nodes (15): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.16
Nodes (20): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice() (+12 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 81 - "AttackRange"
Cohesion: 0.22
Nodes (17): AttackRange, _mon(), espia(), _espiar_divine(), _furia(), test_determinismo_misma_semilla_mismos_resultados(), corrida(), test_divine_fury_elige_radiante_con_pick() (+9 more)

### Community 82 - "Psi Warrior (PHB 2024)"
Cohesion: 0.11
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, CombatState (+2 more)

### Community 83 - "random"
Cohesion: 0.28
Nodes (17): _ctx(), _decide(), _pj(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+9 more)

### Community 84 - "_con_estilo"
Cohesion: 0.15
Nodes (19): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngExplota, _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada() (+11 more)

### Community 85 - "fighter/__init__.py"
Cohesion: 0.09
Nodes (4): apply_champion(), ChampionFeatures, EldritchKnightFeatures, test_sin_la_subclase_rune_knight_no_se_consume_rng()

### Community 86 - "opencode.json"
Cohesion: 0.11
Nodes (18): autoupdate, compaction, auto, preserve_recent_tokens, prune, reserved, tail_turns, default_agent (+10 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.05
Nodes (61): spell_slots_for(), SpellcastingDef, SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, hechizo_soportado() (+53 more)

### Community 88 - "json"
Cohesion: 0.08
Nodes (22): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+14 more)

### Community 89 - "attack_roll"
Cohesion: 0.20
Nodes (19): _actualizar_distancia(), attack_roll(), _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj() (+11 more)

### Community 91 - "loader.py"
Cohesion: 0.04
Nodes (35): normalize_ability(), is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), parse_condition_effects(), parse_range_type() (+27 more)

### Community 92 - "Abilities"
Cohesion: 0.08
Nodes (39): Abilities, end_turn(), RepeatSave, _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), _pj() (+31 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "test_magical.py"
Cohesion: 0.13
Nodes (17): _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+9 more)

### Community 95 - "pj_1"
Cohesion: 0.12
Nodes (31): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+23 more)

### Community 96 - "test_parry.py"
Cohesion: 0.11
Nodes (39): _entradas(), parse_traits(), ctx_2(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia() (+31 more)

### Community 97 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 98 - "Combatant"
Cohesion: 0.15
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 99 - "PsiWarriorFeatures"
Cohesion: 0.18
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 100 - "load_monster"
Cohesion: 0.12
Nodes (11): load_monster(), test_una_condicion_desconocida_de_la_api_avisa(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_resistencia_a_bps_del_ghost_aplica_tambien_al_dano_magico(), test_un_monstruo_sin_magic_weapons_no_marca_nada(), test_un_monstruo_con_hechizos_conserva_sus_resultados_con_semilla_fija(), test_el_aliento_del_dragon_no_es_magico(), test_el_loader_fija_magic_resistance() (+3 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye (+5 more)

### Community 102 - "_ctx"
Cohesion: 0.07
Nodes (25): RuneInvokeAction, _ctx(), _EspiaPrueba, _EspiaSalvacion, _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+17 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 104 - "trait_parser.py"
Cohesion: 0.18
Nodes (6): _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn(), test_usage_parser_tipo_desconocido_avisa()

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.13
Nodes (31): D20Result, RollMode, Attack, espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+23 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (68): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _siempre_falla(), falla(), espia(), stub() (+60 more)

### Community 108 - "test_cavalier.py"
Cohesion: 0.12
Nodes (24): cavalier_mark_extra_damage(), cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cargar_main(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3() (+16 more)

### Community 109 - "run_combat"
Cohesion: 0.11
Nodes (17): combat_finished(), living_teams(), CombatResult, _invoke_policy(), run_combat(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+9 more)

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (34): _avisar_ganchos_de_turno(), attack_modifiers(), BloodFrenzy, _atacante(), _ataque_melee(), _ctx(), _datos(), _pj() (+26 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 114 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "flow-memory-sync - fact-only Serena memory synchronization"
Cohesion: 0.12
Nodes (15): Anti-hallucination contract, Anti-hallucination guards (verbatim, do not paraphrase in memories), flow-memory-sync - fact-only Serena memory synchronization, Forbidden actions, Identity, Notes on this repository, Required workflow, Scope (+7 more)

### Community 117 - "dorado.py"
Cohesion: 0.18
Nodes (10): calcular(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia(), _funciones(), _lineas_fichero() (+2 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.22
Nodes (13): _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "mcp"
Cohesion: 0.12
Nodes (16): command, enabled, timeout, type, command, enabled, timeout, type (+8 more)

### Community 120 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 121 - "package.json"
Cohesion: 0.13
Nodes (14): author, email, name, url, dependencies, @opencode-ai/plugin, @opencode-ai/sdk, description (+6 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 124 - "test_superior_invisibility.py"
Cohesion: 0.29
Nodes (11): remove_invisibility_on_action(), pj_7(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 125 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (38): ability_mod(), normalize_tool(), d20(), roll_d20(), _clean(), normalize_skill(), skill_ability(), _add() (+30 more)

### Community 126 - "_bajo_ataque"
Cohesion: 0.12
Nodes (24): _bajo_ataque(), _defiende(), _parchea_warding(), _RngExplota, test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+16 more)

### Community 128 - "Cavalier (XGE)"
Cohesion: 0.20
Nodes (6): _bando_del(), _defensa_del_bando(), _oportunidad_contra_bando(), _redirigir_del_bando(), _repetir_d20_del_bando(), Cavalier (XGE)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 131 - "_duelo"
Cohesion: 0.25
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 132 - "parse_escape"
Cohesion: 0.20
Nodes (6): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_el_fixture_de_la_constriccion_tiene_escape_y_avisa_de_grappled(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 137 - "CombatContext"
Cohesion: 0.11
Nodes (7): CombatContext, _living_enemies(), _log(), HealAction, SpellAction, SpellStateAction, apply_concentration()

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

### Community 243 - "AreaSaveAction"
Cohesion: 0.12
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), SaveAction, AreaSaveAction, test_esquema_invalido(), test_la_resistencia_funciona_en_todas_las_rutas()

### Community 244 - "spell_parser.py"
Cohesion: 0.06
Nodes (20): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+12 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2055 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `test_berserker.py`, `_duelo`, `test_wild_magic.py`, `mon_1`, `test_rune_knight.py`, `test_spells.py`, `test_legendary.py`, `helpers/__init__.py`, `test_utility.py`, `Monster`, `test_eldritch_knight.py`, `BattleragerFeatures`, `test_samurai.py`, `apply_class`, `combat/attack.py`, `test_el_coste_por_defecto_es_uno_y_el_nombre_queda_limpio`, `apply_barbarian`, `begin_turn`, `test_attach.py`, `apply_arcane_archer`, `_nube_partida`, `_marca_con`, `pj_3`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `ActionType`, `_carga`, `Condition`, `test_psi_warrior.py`, `main.py`, `test_checks_escapes.py`, `test_beast.py`, `test_battlerager.py`, `test_champion.py`, `PlayerCharacter`, `apply_battle_master`, `_escudo_partida`, `test_battle_master.py`, `apply_fighter`, `_trait`, `psionic_dice_count`, `abilities_2`, `_especial`, `_revienta`, `test_death.py`, `test_enlarge.py`, `AttackRange`, `random`, `_con_estilo`, `test_hechizos_pj.py`, `attack_roll`, `loader.py`, `Abilities`, `test_magical.py`, `pj_1`, `test_parry.py`, `test_pack_tactics.py`, `Combatant`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_cavalier.py`, `test_traits.py`, `test_undead_fortitude.py`, `AreaSaveAction`, `spell_parser.py`, `test_azer.py`, `multiattack_parser.py`, `test_superior_invisibility.py`, `dnd_sim/__init__.py`, `_bajo_ataque`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08979591836734693 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_world_tree.py`, `test_berserker.py`, `_duelo`, `test_wild_magic.py`, `mon_1`, `test_rune_knight.py`, `test_spells.py`, `test_legendary.py`, `helpers/__init__.py`, `test_utility.py`, `._anadir_acciones_de_rasgos`, `test_eldritch_knight.py`, `test_samurai.py`, `test_attach.py`, `test_resistance_probability_medio_convierte_about_50_por_ciento`, `_nube_partida`, `test_martial_advantage.py`, `_parchea_campo`, `test_lair.py`, `_marca_con`, `pj_3`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `ActionType`, `_carga`, `TelekineticMasterAction`, `Condition`, `test_psi_warrior.py`, `test_checks_escapes.py`, `TurnResources`, `test_area.py`, `test_beast.py`, `ctx_5`, `test_battlerager.py`, `test_champion.py`, `PlayerCharacter`, `apply_battle_master`, `_escudo_partida`, `test_battle_master.py`, `apply_fighter`, `psionic_dice_count`, `abilities_2`, `_especial`, `_revienta`, `test_death.py`, `test_enlarge.py`, `PsiBulwarkAction`, `AttackRange`, `Psi Warrior (PHB 2024)`, `test_hechizos_pj.py`, `loader.py`, `Abilities`, `test_magical.py`, `pj_1`, `test_parry.py`, `test_pack_tactics.py`, `Combatant`, `load_monster`, `test_sustituir_ataque.py`, `_ctx`, `Attack`, `test_zealot.py`, `test_cavalier.py`, `test_traits.py`, `test_undead_fortitude.py`, `test_azer.py`, `test_superior_invisibility.py`, `dnd_sim/__init__.py`, `_bajo_ataque`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051209341117598 - nodes in this community are weakly interconnected._
# Graph Report - DnDBalancer  (2026-11-23)

## Corpus Check
- 365 files · ~297,407 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .lock 1, .ini 1)

## Summary
- 5531 nodes · 18822 edges · 220 communities (182 shown, 38 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1555 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `56b13999`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- test_loader_actions.py
- test_berserker.py
- valid_targets
- test_wild_magic.py
- helpers/__init__.py
- Condition
- pathlib
- FighterFeatures
- test_spells.py
- test_legendary.py
- pj_1
- test_utility.py
- Monster
- test_loader.py
- test_eldritch_knight.py
- _de
- RuneKnightFeatures
- RollMode
- test_races.py
- apply_class
- combat/attack.py
- ActionUsage
- apply_barbarian
- ability_check
- ZealotFeatures
- test_attach.py
- test_rune_knight.py
- Any
- apply_arcane_archer
- attempt_escapes
- test_pack_tactics.py
- _parchea_campo
- run_combat
- LegendaryState
- consumir_marcas
- SamuraiFeatures
- test_skills.py
- SpellSlots
- test_magic_resistance.py
- test_mastery.py
- BarbarianFeatures
- Abilities
- dnd_sim/__init__.py
- _carga
- TelekineticMasterAction
- test_invisibility.py
- pick
- test_psi_warrior.py
- main.py
- apply_condition
- TurnResources
- test_area.py
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- inflict_damage
- PlayerCharacter
- compilerOptions
- Trait
- AncestralGuardianFeatures
- attack_roll
- test_battle_master.py
- test_backgrounds.py
- lsp
- apply_fighter
- BerserkerFeatures
- _trait
- psionic_dice_count
- IntimidatingPresenceAction
- _especial
- _revienta
- AGENTS.md
- _RngBajo
- test_enlarge.py
- Customize OpenCode Configuration
- PsiBulwarkAction
- _summarize_damage
- Combatant
- GiantsMightAction
- _con_estilo
- roll_initiative
- opencode.json
- test_hechizos_pj.py
- json
- test_extra_damage.py
- ConditionInstance
- loader.py
- legendary.py
- permission
- load_monster
- _mon
- test_parry.py
- abilities_4
- CombatState
- aplicar_lanzamiento
- test_ancestral_guardian.py
- test_sustituir_ataque.py
- pj_3
- Optimizar DnDBalancer: legibilidad, modularidad y menos tokens
- EldritchKnightFeatures
- load_class_spell_list
- Attack
- test_zealot.py
- test_cavalier.py
- Samurai (XGE)
- parse_escape
- test_traits.py
- test_arquitectura.py
- _RngExplota
- test_azer.py
- flow-memory-sync - fact-only Serena memory synchronization
- dorado.py
- test_multiattack.py
- mcp
- _ctx_recursos
- package.json
- PJSpellAction
- _golpe_sin_armas
- normalize_skill
- _bajo_ataque
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- roll_modifiers.py
- .alive
- AGENTS.md — DnDBalancer / dnd_sim
- _RngNo
- _clamp
- _apply_condition_riders
- CombatContext
- Deep-research specialist
- Design System Implementation
- ry-sec-review
- TODO — DnDBalancer / dnd_sim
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
- _construir
- spell_action
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- GiantFeatures
- saving_throw

## God Nodes (most connected - your core abstractions)
1. `Attack` - 279 edges
2. `Condition` - 244 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 224 edges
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
- `SIGUIENTE` --references--> `attack_roll()`  [INFERRED]
  TODO.md → dnd_sim/engine/combat/attack.py

## Import Cycles
- None detected.

## Communities (220 total, 38 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.10
Nodes (34): AttackRange, apply_world_tree(), WorldTreeFeatures, _aliado(), _decision(), _elige_candidato(), espia(), _furia() (+26 more)

### Community 1 - "test_loader_actions.py"
Cohesion: 0.11
Nodes (18): parse_usage(), UnknownUsageError, _warn(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action() (+10 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.16
Nodes (33): _berserker(), _ctx(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+25 more)

### Community 3 - "valid_targets"
Cohesion: 0.06
Nodes (23): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _invoke_policy(), _run_combat(), _nuevo_ctx(), _turno() (+15 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.11
Nodes (27): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+19 more)

### Community 5 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (34): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia(), test_bear_no_concede_los_tipos_excluidos_ni_los_fisicos() (+26 more)

### Community 6 - "Condition"
Cohesion: 0.09
Nodes (27): Condition, test_la_ventaja_de_atletismo_se_anula_con_desventaja(), _fuego(), _parchea_fuego(), _piedra(), test_cloud_rune_guards_sin_rng(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+19 more)

### Community 7 - "pathlib"
Cohesion: 0.11
Nodes (15): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+7 more)

### Community 8 - "FighterFeatures"
Cohesion: 0.06
Nodes (9): d20(), roll_d20(), ActionSurgeAction, SecondWindAction, _en_5_pies(), _es_aliado(), FighterFeatures, _rasgo() (+1 more)

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (45): parse_spell(), parse_spellcasting(), _ctx(), _npc(), _pj(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion() (+37 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (60): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), _pj() (+52 more)

### Community 11 - "pj_1"
Cohesion: 0.12
Nodes (29): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+21 more)

### Community 12 - "test_utility.py"
Cohesion: 0.20
Nodes (22): _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores() (+14 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (88): Monster, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo(), _RngExplota, test_accion_curving_se_anade_desde_el_nivel_7() (+80 more)

### Community 14 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+4 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (55): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _pj(), _RngEspia (+47 more)

### Community 16 - "_de"
Cohesion: 0.05
Nodes (17): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_storm_herald(), StormAuraAction, apply_wild_heart() (+9 more)

### Community 18 - "RollMode"
Cohesion: 0.11
Nodes (34): RollMode, _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "apply_class"
Cohesion: 0.11
Nodes (21): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto() (+13 more)

### Community 21 - "combat/attack.py"
Cohesion: 0.06
Nodes (29): _actualizar_distancia(), _agrandado(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _dano_extra_de_rasgo() (+21 more)

### Community 22 - "ActionUsage"
Cohesion: 0.08
Nodes (25): AreaSaveAction, ActionUsage, UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player() (+17 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (51): rage_uses(), apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia() (+43 more)

### Community 24 - "ability_check"
Cohesion: 0.13
Nodes (14): skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+6 more)

### Community 25 - "ZealotFeatures"
Cohesion: 0.09
Nodes (7): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), test_apply_class_por_clave_aplica_zealot(), test_clave_de_registro_zealot_en_barbarian()

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): giants_might_die_sides(), giants_might_uses(), rune_uses(), runes_known_count(), runic_shield_uses(), RuneInvokeAction, apply_rune_knight(), Rune Knight (TCE) (+35 more)

### Community 28 - "Any"
Cohesion: 0.09
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 29 - "apply_arcane_archer"
Cohesion: 0.11
Nodes (19): arcane_shot_options_known(), arcane_shot_uses(), apply_arcane_archer(), CurvingShotAction, _pj(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia() (+11 more)

### Community 30 - "attempt_escapes"
Cohesion: 0.20
Nodes (6): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _label(), _queda_accion()

### Community 31 - "test_pack_tactics.py"
Cohesion: 0.13
Nodes (27): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+19 more)

### Community 32 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 33 - "run_combat"
Cohesion: 0.12
Nodes (19): run_combat(), _dragon(), lairs_dir(), _orden_con(), _pj(), _spy_turnos(), spy(), test_fixture_sintetica_carga() (+11 more)

### Community 34 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 35 - "consumir_marcas"
Cohesion: 0.16
Nodes (18): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+10 more)

### Community 37 - "test_skills.py"
Cohesion: 0.07
Nodes (40): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+32 more)

### Community 38 - "SpellSlots"
Cohesion: 0.14
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (19): _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+11 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 42 - "Abilities"
Cohesion: 0.06
Nodes (60): Abilities, end_turn(), RepeatSave, ctx_5(), _ataque(), _data(), _dragon_sintetico(), _duelo() (+52 more)

### Community 43 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (19): extra_attacks_for(), rage_damage(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), _extract() (+11 more)

### Community 44 - "_carga"
Cohesion: 0.15
Nodes (15): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+7 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_invisibility.py"
Cohesion: 0.16
Nodes (27): SpellFixedDamageAction, ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja() (+19 more)

### Community 47 - "pick"
Cohesion: 0.04
Nodes (16): pick(), ExtendRageAction, _rasgo(), _armas_propias(), _contexto(), _es_aliado_vivo(), BattleMasterRallyAction, FeintingAttackAction (+8 more)

### Community 48 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (13): psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia() (+5 more)

### Community 49 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 50 - "apply_condition"
Cohesion: 0.08
Nodes (45): apply_condition(), EscapeCheck, test_un_petrificado_resiste_y_el_log_lo_dice(), _ataque(), _check_fijo(), _ctx(), _data(), _duelo() (+37 more)

### Community 51 - "TurnResources"
Cohesion: 0.15
Nodes (11): build_spell_actions(), TurnResources, _contexto_de_reaccion(), trigger_reaction(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio() (+3 more)

### Community 52 - "test_area.py"
Cohesion: 0.20
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+14 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (67): BeastFeatures, CallTheHuntBonus, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll() (+59 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.07
Nodes (19): ConditionAction, ConditionEffect, _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+11 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (46): champion_crit_threshold(), heroic_rally_amount(), apply_champion(), ChampionFeatures, test_registro_de_subclase_cavalier_requiere_nivel_3(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), _champion(), _fighter() (+38 more)

### Community 60 - "inflict_damage"
Cohesion: 0.04
Nodes (34): parse_damage_type(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_ataque_especial_marca() (+26 more)

### Community 61 - "PlayerCharacter"
Cohesion: 0.11
Nodes (20): _percentil(), simulate(), PlayerCharacter, _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano(), _guerrero_y_ogro(), _target() (+12 more)

### Community 62 - "compilerOptions"
Cohesion: 0.07
Nodes (28): compilerOptions, allowSyntheticDefaultImports, alwaysStrict, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, lib, module (+20 more)

### Community 63 - "Trait"
Cohesion: 0.02
Nodes (18): Attach, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+10 more)

### Community 65 - "attack_roll"
Cohesion: 0.09
Nodes (26): attack_roll(), test_parry_no_se_consulta_si_el_ataque_falla(), _revienta(), test_riposte_no_dispara_tras_un_acierto_enemigo(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick() (+18 more)

### Community 66 - "test_battle_master.py"
Cohesion: 0.04
Nodes (109): maneuvers_known_count(), superiority_dice_count(), superiority_die_sides(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+101 more)

### Community 67 - "test_backgrounds.py"
Cohesion: 0.16
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 68 - "lsp"
Cohesion: 0.08
Nodes (25): command, extensions, lsp, docker, marksman, qmlls, ruff, taplo (+17 more)

### Community 69 - "apply_fighter"
Cohesion: 0.10
Nodes (34): apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+26 more)

### Community 71 - "_trait"
Cohesion: 0.10
Nodes (40): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+32 more)

### Community 72 - "psionic_dice_count"
Cohesion: 0.15
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 73 - "IntimidatingPresenceAction"
Cohesion: 0.17
Nodes (14): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14() (+6 more)

### Community 74 - "_especial"
Cohesion: 0.17
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 75 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 76 - "AGENTS.md"
Cohesion: 0.15
Nodes (12): AGENTS.md, Browser And Orchestration Boundary, CI runner selection, Domain Boundaries, MCP And Provider Inventory, OpenCode Conventions, Project Purpose, Release And Tracked Context Policy (+4 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.13
Nodes (24): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "Customize OpenCode Configuration"
Cohesion: 0.10
Nodes (20): Adding a new agent, Adding a new MCP server, agent section, Authoritative References, Changing the default model, command section, Common operations, Customize OpenCode Configuration (+12 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 82 - "Combatant"
Cohesion: 0.08
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 83 - "GiantsMightAction"
Cohesion: 0.21
Nodes (8): GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme(), test_giant_might_no_es_elegible_sin_usos_ni_con_la_accion_gastada(), test_giant_might_se_activa_una_vez_y_gasta_un_uso(), test_la_velocidad_y_el_alcance_son_dato_sin_efecto()

### Community 84 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+8 more)

### Community 85 - "roll_initiative"
Cohesion: 0.22
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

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

### Community 90 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 91 - "loader.py"
Cohesion: 0.03
Nodes (37): is_area_action(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+29 more)

### Community 92 - "legendary.py"
Cohesion: 0.14
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), LegendaryAction, _presupuesto() (+1 more)

### Community 93 - "permission"
Cohesion: 0.29
Nodes (18): permission, permission, bash, doom_loop, edit, external_directory, glob, grep (+10 more)

### Community 94 - "load_monster"
Cohesion: 0.07
Nodes (22): load_monster(), _norm_name(), ExtraDamage, apply_beast(), test_copias_de_un_monstruo_tienen_estado_independiente(), _ctx(), _pj(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+14 more)

### Community 95 - "_mon"
Cohesion: 0.09
Nodes (42): test_la_furia_base_no_suma_en_ataques_arrojadizos(), _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+34 more)

### Community 96 - "test_parry.py"
Cohesion: 0.06
Nodes (63): _declara_uso(), _entradas(), parse_traits(), _usage(), remove_invisibility_on_action(), ctx_2(), pj_7(), _arquero_parry() (+55 more)

### Community 97 - "abilities_4"
Cohesion: 0.15
Nodes (8): test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_rune_knight_integra_en_run_combat_con_semilla_fija(), test_sin_subclase_la_fire_rune_no_consulta_rng(), test_sin_subclase_la_stone_rune_no_consulta_rng(), test_sin_subclase_la_storm_rune_no_consulta_pick(), test_sin_subclase_runic_shield_no_consulta_rng(), abilities_4()

### Community 99 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (11): spell_slots_for(), SpellcastingDef, CombatResult, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales() (+3 more)

### Community 100 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (23): apply_ancestral_guardian(), _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel() (+15 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.12
Nodes (13): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion (+5 more)

### Community 102 - "pj_3"
Cohesion: 0.08
Nodes (28): apply_samurai(), _ctx(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+20 more)

### Community 103 - "Optimizar DnDBalancer: legibilidad, modularidad y menos tokens"
Cohesion: 0.12
Nodes (16): 0. Contexto, 10. Arranque, 1. Objetivo y criterios de éxito, 2. Invariantes (no negociables), 3. Reglas del proyecto (compactas), 4. Disciplina de contexto (ahorro de tokens), 5. Red de seguridad: comparación dorada (paso O0), 6.1 Orden de fuentes (para en la primera que baste) (+8 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (31): D20Result, Attack, _nuevo_ataque(), fijar(), espia(), espia(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+23 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (80): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, falla(), espia(), stub(), stub() (+72 more)

### Community 108 - "test_cavalier.py"
Cohesion: 0.09
Nodes (25): cavalier_mark_extra_damage(), cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _cavalier(), _parchea_warding() (+17 more)

### Community 109 - "Samurai (XGE)"
Cohesion: 0.20
Nodes (6): fighting_spirit_temp_hp(), fighting_spirit_uses(), _procesar_turnos_extra(), Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel(), test_tabla_fighting_spirit_uses_por_nivel()

### Community 110 - "parse_escape"
Cohesion: 0.25
Nodes (5): parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 111 - "test_traits.py"
Cohesion: 0.07
Nodes (33): _avisar_ganchos_de_turno(), attack_modifiers(), BloodFrenzy, _atacante(), _ataque_melee(), _ctx(), _datos(), _pj() (+25 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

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

### Community 125 - "normalize_skill"
Cohesion: 0.09
Nodes (7): normalize_tool(), _clean(), normalize_skill(), _add(), _skill_name(), _trait_skills(), CombatantType

### Community 126 - "_bajo_ataque"
Cohesion: 0.14
Nodes (21): _bajo_ataque(), _defiende(), _RngExplota, test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+13 more)

### Community 128 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (19): check_modifiers(), _condiciones(), evaluar_d20(), _hooks(), _instancias(), modificar_salvacion(), resolve_attack_range(), save_modifiers() (+11 more)

### Community 129 - ".alive"
Cohesion: 0.05
Nodes (7): WildMagicFeatures, _aliados_heridos(), _en_10_pies(), _armas_melee_de(), CavalierFeatures, cobertura_bulwark_activa(), _modificar_tirada()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificación al cerrar cada paso

### Community 132 - "_clamp"
Cohesion: 0.15
Nodes (9): action_surge_uses(), _clamp(), fighter_extra_attacks_for(), indomitable_uses(), weapon_mastery_count(), test_action_surge_usos_por_nivel_son_1_y_2(), test_indomitable_usos_por_nivel_son_1_2_y_3(), test_los_golpes_del_guerrero_suben_en_5_11_y_20() (+1 more)

### Community 137 - "CombatContext"
Cohesion: 0.13
Nodes (6): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellStateAction, apply_concentration()

### Community 139 - "Deep-research specialist"
Cohesion: 0.15
Nodes (12): Anti-patterns, Deep-research specialist, Identity, Language, Output format, Phase 1 - MCP-first (Context7 → DeepWiki → Grep), Phase 2 - Web validation (only if MCP gaps remain), Phase 3 - Cross-validation (+4 more)

### Community 140 - "Design System Implementation"
Cohesion: 0.15
Nodes (12): Anti-patterns, Design System Implementation, Figma Variable Mapping, Format Standards (May 2026), Output, Preferred FSD Placement, Purpose, Quality Rules (+4 more)

### Community 143 - "ry-sec-review"
Cohesion: 0.15
Nodes (12): Anti-patterns, Finding Format, Inputs To Establish, Output, OWASP Review Coverage, Purpose, Review Style, Review Workflow (+4 more)

### Community 144 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.17
Nodes (11): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificación, Hechizos de PJ: cómo añadir una clase lanzadora, PENDIENTES CONOCIDOS, PLAN OPTIMIZACIÓN, Rutina sugerida al abrir sesión (+3 more)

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

### Community 243 - "_construir"
Cohesion: 0.24
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 244 - "spell_action"
Cohesion: 0.04
Nodes (38): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+30 more)

### Community 245 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.27
Nodes (9): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+1 more)

### Community 249 - "saving_throw"
Cohesion: 0.04
Nodes (29): ability_mod(), normalize_ability(), _log_target(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+21 more)

## Knowledge Gaps
- **2 isolated node(s):** `@opencode-ai/sdk`, `ADR-0009`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2052 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `AttackRange`, `.alive`, `roll_modifiers.py`, `valid_targets`, `test_berserker.py`, `helpers/__init__.py`, `test_loader_actions.py`, `test_spells.py`, `CombatContext`, `pj_1`, `test_legendary.py`, `Monster`, `test_utility.py`, `test_eldritch_knight.py`, `_de`, `RuneKnightFeatures`, `RollMode`, `combat/attack.py`, `ability_check`, `test_attach.py`, `test_rune_knight.py`, `attempt_escapes`, `test_pack_tactics.py`, `run_combat`, `LegendaryState`, `consumir_marcas`, `SamuraiFeatures`, `test_skills.py`, `SpellSlots`, `test_magic_resistance.py`, `test_mastery.py`, `BarbarianFeatures`, `Abilities`, `dnd_sim/__init__.py`, `_carga`, `TelekineticMasterAction`, `test_invisibility.py`, `pick`, `test_psi_warrior.py`, `apply_condition`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `inflict_damage`, `PlayerCharacter`, `Trait`, `test_battle_master.py`, `BerserkerFeatures`, `psionic_dice_count`, `IntimidatingPresenceAction`, `_revienta`, `test_enlarge.py`, `PsiBulwarkAction`, `Combatant`, `test_hechizos_pj.py`, `ConditionInstance`, `loader.py`, `_mon`, `test_parry.py`, `pj_3`, `Attack`, `test_cavalier.py`, `test_traits.py`, `spell_action`, `GiantFeatures`, `saving_throw`, `normalize_skill`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `Attack` (e.g. with `attack_roll()` and `daño_base_arma()`) actually correct?**
  _`Attack` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `@opencode-ai/sdk`, `ADR-0009` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.09714285714285714 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `roll_modifiers.py`, `test_berserker.py`, `test_wild_magic.py`, `helpers/__init__.py`, `Condition`, `test_spells.py`, `test_legendary.py`, `pj_1`, `test_utility.py`, `Monster`, `test_eldritch_knight.py`, `_de`, `RollMode`, `apply_class`, `combat/attack.py`, `begin_turn`, `apply_barbarian`, `test_attach.py`, `test_rune_knight.py`, `apply_arcane_archer`, `test_pack_tactics.py`, `consumir_marcas`, `test_skills.py`, `test_magic_resistance.py`, `test_mastery.py`, `Abilities`, `dnd_sim/__init__.py`, `_carga`, `test_invisibility.py`, `test_psi_warrior.py`, `main.py`, `apply_condition`, `test_beast.py`, `random`, `test_champion.py`, `inflict_damage`, `PlayerCharacter`, `attack_roll`, `test_battle_master.py`, `apply_fighter`, `_trait`, `psionic_dice_count`, `_especial`, `_revienta`, `test_enlarge.py`, `Combatant`, `test_hechizos_pj.py`, `test_extra_damage.py`, `loader.py`, `load_monster`, `_mon`, `test_parry.py`, `abilities_4`, `test_ancestral_guardian.py`, `test_sustituir_ataque.py`, `pj_3`, `test_zealot.py`, `test_cavalier.py`, `test_traits.py`, `_RngExplota`, `_construir`, `spell_action`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_azer.py`, `_golpe_sin_armas`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_loader_actions.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11174242424242424 - nodes in this community are weakly interconnected._
# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 328 files · ~288,738 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5375 nodes · 20387 edges · 147 communities (130 shown, 17 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3134 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f327a05a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- test_wild_heart.py
- AttackRange
- normalize_ability
- test_wild_magic.py
- ArcaneArcherFeatures
- test_ancestral_guardian.py
- RogueFeatures
- test_battlerager.py
- test_spells.py
- _de
- pick
- test_utility.py
- test_legendary.py
- preparar_hechizos
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- test_hechizos_pj.py
- test_samurai.py
- test_races.py
- test_zealot.py
- test_phantom_wails.py
- Combatant
- apply_barbarian
- Abilities
- load_monster
- test_attach.py
- test_cavalier.py
- test_death.py
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- Detalle por flag
- test_conditions.py
- puntos.py
- parse_usage
- attack_modifiers
- apply_assassin
- _mon
- test_mastery.py
- _revienta
- loader.py
- encounter.py
- attack_roll
- TelekineticMasterAction
- hooks
- test_phantom_tokens.py
- test_giant.py
- test_magic_resistance.py
- apply_condition
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- GiantFeatures
- test_skills.py
- random
- pathlib
- json
- test_loader_actions.py
- load_class_spell_list
- MasterOfTacticsAction
- Condition
- test_area.py
- run_combat
- MultiattackAction
- apply_eldritch_knight
- inflict_damage
- _pj
- combatant.py
- test_extra_damage.py
- test_magical.py
- pytest
- helpers/__init__.py
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- Trait
- PsiBulwarkAction
- DamageTransfer
- test_backgrounds.py
- consumir_marcas
- test_checks_escapes.py
- test_pack_tactics.py
- ConditionAction
- AttackAction
- dnd_sim/__init__.py
- test_world_tree.py
- test_phantom_ghost_walk.py
- test_cloud_rune_guards_sin_rng
- CombatState
- SpellSlots
- PlayerCharacter
- wild_magic.py
- test_assassin_death_strike.py
- Puntos de extensión de dnd_sim
- BarbarianFeatures
- legendary_parser.py
- test_psi_warrior.py
- test_undead_fortitude.py
- saving_throw
- BattleragerFeatures
- test_sustituir_ataque.py
- PsiWarriorFeatures
- Attack
- Spellcasting
- psionic_dice_count
- test_superior_invisibility.py
- DnD Sim
- test_enlarge.py
- EldritchKnightFeatures
- WildHeartFeatures
- espia
- test_martial_advantage.py
- test_battle_master.py
- aliados_capaces
- AncestralGuardianFeatures
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- Monster
- ActionUsage
- multiattack_parser.py
- _ctx
- giants_might_uses
- Receta para añadir una subclase del Rogue
- test_rune_knight.py
- test_assassin_iniciativa.py
- Arquitectura de `dnd_sim`
- BerserkerFeatures
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- build_spell_actions
- test_devious_strikes.py
- ConditionTracker
- test_arquitectura.py
- test_fighter.py
- _escudo_partida
- apply_class
- spells/__init__.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- ExtendRageAction
- test_traits.py
- dorado.py
- apply_champion
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 273 edges
4. `Monster` - 268 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 204 edges
9. `pick()` - 172 edges
10. `apply_fighter()` - 167 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (147 total, 17 thin omitted)

### Community 1 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (38): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+30 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (33): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+25 more)

### Community 5 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (5): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), _trait()

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.08
Nodes (6): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, Alta, Alta

### Community 8 - "test_battlerager.py"
Cohesion: 0.15
Nodes (28): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+20 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "_de"
Cohesion: 0.05
Nodes (14): _rasgo(), _armas_melee_de(), _contexto(), _de(), ActionSurgeAction, _rasgo(), BattleMasterRallyAction, FeintingAttackAction (+6 more)

### Community 11 - "pick"
Cohesion: 0.03
Nodes (11): pick(), _aliados_heridos(), _en_10_pies(), _armas_melee_de(), CavalierFeatures, RuneKnightFeatures, PhantomFeatures, _modificar_tirada() (+3 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (28): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), ctx_basico() (+20 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "preparar_hechizos"
Cohesion: 0.14
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.13
Nodes (13): spell_slots_for(), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, Hechizos de PJ: pendientes reales (+5 more)

### Community 17 - "test_hechizos_pj.py"
Cohesion: 0.16
Nodes (28): construir_acciones(), pj_lanzador(), _caster(), _def_mago_falso(), _enemigo(), _guerrero(), _hechizo(), _lista_a6() (+20 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (70): apply_zealot(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _furia_de(), SaveResult (+62 more)

### Community 21 - "test_phantom_wails.py"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 22 - "Combatant"
Cohesion: 0.10
Nodes (3): Combatant, evaluar_d20(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (56): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+48 more)

### Community 24 - "Abilities"
Cohesion: 0.14
Nodes (25): Abilities, begin_turn(), ctx_5(), _espada_fija(), pj_regeneracion(), test_dos_combates_seguidos_empiezan_sin_condiciones(), test_inmovilizado_da_desventaja_solo_en_des(), test_la_politica_no_se_invoca_para_un_incapacitado() (+17 more)

### Community 25 - "load_monster"
Cohesion: 0.12
Nodes (18): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+10 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (31): parse_attach_effects(), AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach() (+23 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (77): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+69 more)

### Community 28 - "test_death.py"
Cohesion: 0.16
Nodes (17): SpellFixedDamageAction, pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+9 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.07
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (34): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+26 more)

### Community 31 - "pj_picaro"
Cohesion: 0.09
Nodes (60): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+52 more)

### Community 32 - "BeastFeatures"
Cohesion: 0.11
Nodes (4): apply_beast(), BeastFeatures, _habilitar_armas_naturales(), test_apply_beast_sin_clase_da_value_error()

### Community 33 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.10
Nodes (41): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+33 more)

### Community 35 - "puntos.py"
Cohesion: 0.09
Nodes (20): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir() (+12 more)

### Community 36 - "parse_usage"
Cohesion: 0.12
Nodes (12): _resistencia_legendaria(), _norm_name(), _parse_save_action(), _parse_state_action(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError (+4 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 38 - "apply_assassin"
Cohesion: 0.03
Nodes (19): apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, MastermindFeatures, Eye for Weakness (17), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng() (+11 more)

### Community 39 - "_mon"
Cohesion: 0.07
Nodes (46): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+38 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "loader.py"
Cohesion: 0.06
Nodes (31): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+23 more)

### Community 43 - "encounter.py"
Cohesion: 0.11
Nodes (15): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+7 more)

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (20): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "hooks"
Cohesion: 0.07
Nodes (23): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+15 more)

### Community 47 - "test_phantom_tokens.py"
Cohesion: 0.05
Nodes (45): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+37 more)

### Community 48 - "test_giant.py"
Cohesion: 0.11
Nodes (21): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+13 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.05
Nodes (41): _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo(), _mods_rasgos() (+33 more)

### Community 50 - "apply_condition"
Cohesion: 0.08
Nodes (25): _apply_condition_riders(), apply_condition(), _as_condition(), _condicion_bloqueada(), _contar(), end_turn(), RepeatSave, _ghoul() (+17 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.17
Nodes (20): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota() (+12 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (60): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+52 more)

### Community 57 - "test_skills.py"
Cohesion: 0.07
Nodes (20): has_escape_text(), parse_escape(), _skills_for(), skill_bonus(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_attempt_escapes_tira_la_habilidad() (+12 more)

### Community 59 - "random"
Cohesion: 0.06
Nodes (55): _avisar_fallo_prueba(), _finish_check(), _guia(), _resolve_mods(), skill_check(), umbral_critico(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng() (+47 more)

### Community 60 - "pathlib"
Cohesion: 0.08
Nodes (23): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+15 more)

### Community 61 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "Condition"
Cohesion: 0.08
Nodes (31): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+23 more)

### Community 66 - "test_area.py"
Cohesion: 0.23
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "run_combat"
Cohesion: 0.08
Nodes (33): run_combat(), _summarize_damage(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon() (+25 more)

### Community 68 - "MultiattackAction"
Cohesion: 0.27
Nodes (14): MultiattackAction, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 70 - "inflict_damage"
Cohesion: 0.09
Nodes (15): remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down() (+7 more)

### Community 71 - "_pj"
Cohesion: 0.03
Nodes (100): ability_check_bonus(), apply_fighter(), apply_arcane_archer(), apply_battle_master(), apply_rune_knight(), apply_samurai(), check_modifiers(), test_la_misma_semilla_curra_lo_mismo() (+92 more)

### Community 72 - "combatant.py"
Cohesion: 0.10
Nodes (6): ability_mod(), _clean(), normalize_skill(), skill_ability(), CombatantType, _validar_habilidades()

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_magical.py"
Cohesion: 0.13
Nodes (19): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical() (+11 more)

### Community 75 - "pytest"
Cohesion: 0.12
Nodes (25): normalize_tool(), apply_mastermind(), Master of Intrigue (3), _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_equivale_a_apply_class(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error() (+17 more)

### Community 76 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (22): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+14 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.08
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+9 more)

### Community 79 - "Trait"
Cohesion: 0.04
Nodes (21): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), _en_60_pies() (+13 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (16): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "DamageTransfer"
Cohesion: 0.19
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "consumir_marcas"
Cohesion: 0.15
Nodes (21): consumir_marcas(), _mods(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), _marca_con(), _marcado(), _mods() (+13 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (46): ability_check(), attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _data(), _duelo() (+38 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "ConditionAction"
Cohesion: 0.12
Nodes (10): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), ConditionAction, ConditionEffect, test_esquema_invalido() (+2 more)

### Community 87 - "AttackAction"
Cohesion: 0.14
Nodes (7): AttackAction, SpellAttackAction, _accion_ataque(), _accion_condicion(), _accion_salvacion(), _accion_sin_tirada(), HealEffect

### Community 88 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (23): _objetivo_enganche(), valid_targets(), ActionType, AttackEntry, CombatAction, _aliados_en_aura(), apply_storm_herald(), _cd() (+15 more)

### Community 89 - "test_world_tree.py"
Cohesion: 0.17
Nodes (8): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_pasa_de_los_pv_maximos()

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.18
Nodes (12): rune_uses(), _nube_partida(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe(), test_cloud_rune_guards_sin_rng() (+4 more)

### Community 93 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 94 - "PlayerCharacter"
Cohesion: 0.08
Nodes (31): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), print_report(), simulate(), PlayerCharacter (+23 more)

### Community 95 - "wild_magic.py"
Cohesion: 0.08
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.10
Nodes (38): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+30 more)

### Community 97 - "Puntos de extensión de dnd_sim"
Cohesion: 0.04
Nodes (19): Attach, CallTheHuntBonus, _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Parry (+11 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "legendary_parser.py"
Cohesion: 0.07
Nodes (19): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+11 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (18): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+10 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 102 - "saving_throw"
Cohesion: 0.04
Nodes (34): assassinate_extra_damage(), roll_d20(), parse_damage_type(), _log_target(), _cd_ataque(), apply_damage_modifiers(), _accion_utilizable(), _acciones_asequibles() (+26 more)

### Community 104 - "test_sustituir_ataque.py"
Cohesion: 0.21
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 105 - "PsiWarriorFeatures"
Cohesion: 0.22
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 106 - "Attack"
Cohesion: 0.06
Nodes (48): D20Result, RollMode, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_los_nuevos_campos_de_attack_no_cambian_las_fichas_existentes(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling() (+40 more)

### Community 107 - "Spellcasting"
Cohesion: 0.19
Nodes (9): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_superior_invisibility.py"
Cohesion: 0.09
Nodes (28): _entradas(), parse_traits(), remove_invisibility_on_action(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali() (+20 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 113 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 114 - "espia"
Cohesion: 0.22
Nodes (5): espia(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_no_cura_al_propio_barbaro(), test_life_giving_sin_candidatos_no_consume_rng(), test_life_giving_solo_aliados_heridos()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (99): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+91 more)

### Community 117 - "aliados_capaces"
Cohesion: 0.39
Nodes (3): aliados_capaces(), _condicion_posicional(), 4. Convenciones del simulador

### Community 119 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (77): TurnResources, Monster, CurvingShotAction, AtaqueSustituido, _arco(), _arquero(), _curving(), _disparo() (+69 more)

### Community 121 - "ActionUsage"
Cohesion: 0.08
Nodes (26): _uso_de_entrada(), ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player() (+18 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada()

### Community 123 - "_ctx"
Cohesion: 0.10
Nodes (46): HeatedBody, test_life_giving_solo_con_furia_activa(), test_topple_no_exige_furia_activa(), test_vitality_surge_no_se_activa_por_debajo_del_nivel_3(), _wild(), test_divine_fury_no_paga_sin_furia(), test_hooks_nuevos_sin_subclase_no_despachan_ni_consumen_rng(), _ctx() (+38 more)

### Community 125 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 126 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (45): RuneInvokeAction, _accion_storm(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), _invocada(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+37 more)

### Community 127 - "test_assassin_iniciativa.py"
Cohesion: 0.39
Nodes (5): d20(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 128 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.08
Nodes (11): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo(), HealAction, _romper_invisibilidad_al_lanzar() (+3 more)

### Community 132 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 133 - "test_devious_strikes.py"
Cohesion: 0.18
Nodes (14): CheckResult, _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica() (+6 more)

### Community 135 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 136 - "test_fighter.py"
Cohesion: 0.05
Nodes (87): second_wind_uses(), _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo() (+79 more)

### Community 138 - "_escudo_partida"
Cohesion: 0.15
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 139 - "apply_class"
Cohesion: 0.06
Nodes (32): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_class(), ClassDef, normalize_class_name() (+24 more)

### Community 140 - "spells/__init__.py"
Cohesion: 0.11
Nodes (9): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Fighter: pendientes reales (+1 more)

### Community 141 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.29
Nodes (6): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 143 - "test_traits.py"
Cohesion: 0.08
Nodes (31): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+23 more)

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - "apply_champion"
Cohesion: 0.07
Nodes (3): apply_champion(), ChampionFeatures, Champion (PHB 2024)

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `BerserkerFeatures`, `AttackRange`, `CombatContext`, `test_wild_heart.py`, `ArcaneArcherFeatures`, `ConditionTracker`, `RogueFeatures`, `test_devious_strikes.py`, `test_spells.py`, `pick`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_hechizos_pj.py`, `test_samurai.py`, `test_phantom_wails.py`, `Combatant`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `test_conditions.py`, `attack_modifiers`, `apply_assassin`, `_mon`, `test_mastery.py`, `loader.py`, `attack_roll`, `TelekineticMasterAction`, `hooks`, `test_giant.py`, `test_magic_resistance.py`, `apply_condition`, `test_beast.py`, `GiantFeatures`, `test_skills.py`, `random`, `test_loader_actions.py`, `run_combat`, `inflict_damage`, `_pj`, `combatant.py`, `helpers/__init__.py`, `Trait`, `PsiBulwarkAction`, `DamageTransfer`, `consumir_marcas`, `test_checks_escapes.py`, `test_pack_tactics.py`, `ConditionAction`, `dnd_sim/__init__.py`, `test_world_tree.py`, `test_phantom_ghost_walk.py`, `test_cloud_rune_guards_sin_rng`, `PlayerCharacter`, `test_assassin_death_strike.py`, `Puntos de extensión de dnd_sim`, `BarbarianFeatures`, `test_psi_warrior.py`, `saving_throw`, `PsiWarriorFeatures`, `Attack`, `Spellcasting`, `psionic_dice_count`, `test_superior_invisibility.py`, `test_enlarge.py`, `WildHeartFeatures`, `test_battle_master.py`, `Monster`, `_ctx`, `test_rune_knight.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_wild_heart.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09523809523809523 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_wild_heart.py`, `AttackRange`, `test_wild_magic.py`, `build_spell_actions`, `test_ancestral_guardian.py`, `test_battlerager.py`, `test_fighter.py`, `_escudo_partida`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `test_races.py`, `test_zealot.py`, `apply_barbarian`, `Abilities`, `test_attach.py`, `test_cavalier.py`, `test_death.py`, `pj_picaro`, `BeastFeatures`, `test_conditions.py`, `apply_assassin`, `_mon`, `_revienta`, `attack_roll`, `TelekineticMasterAction`, `test_giant.py`, `test_magic_resistance.py`, `apply_condition`, `test_mastermind_misdirection.py`, `test_beast.py`, `test_skills.py`, `random`, `Condition`, `test_area.py`, `run_combat`, `MultiattackAction`, `apply_eldritch_knight`, `test_extra_damage.py`, `test_magical.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `ConditionAction`, `test_world_tree.py`, `test_cloud_rune_guards_sin_rng`, `legendary_parser.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `test_sustituir_ataque.py`, `Attack`, `Spellcasting`, `test_superior_invisibility.py`, `test_enlarge.py`, `espia`, `test_martial_advantage.py`, `test_battle_master.py`, `Monster`, `_ctx`, `test_rune_knight.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.07688492063492064 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `Arquitectura de `dnd_sim``, `ARCHITECTURE.md`, `AGENTS.md — DnDBalancer / dnd_sim`, `CombatContext`, `test_wild_magic.py`, `ArcaneArcherFeatures`, `RogueFeatures`, `_de`, `spells/__init__.py`, `test_legendary.py`, `test_utility.py`, `TODO — DnDBalancer / dnd_sim`, `test_zealot.py`, `apply_champion`, `Combatant`, `test_cavalier.py`, `BeastFeatures`, `test_conditions.py`, `apply_assassin`, `_mon`, `test_mastery.py`, `encounter.py`, `test_phantom_tokens.py`, `GiantFeatures`, `MasterOfTacticsAction`, `test_area.py`, `run_combat`, `_pj`, `pytest`, `combat/attack.py`, `Trait`, `PsiBulwarkAction`, `DamageTransfer`, `test_checks_escapes.py`, `ConditionAction`, `dnd_sim/__init__.py`, `test_world_tree.py`, `wild_magic.py`, `Puntos de extensión de dnd_sim`, `saving_throw`, `PsiWarriorFeatures`, `EldritchKnightFeatures`, `WildHeartFeatures`, `aliados_capaces`, `Mastermind (Pícaro, Xanathar's Guide to Everything)`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 339 files · ~297,880 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5578 nodes · 21055 edges · 168 communities (127 shown, 41 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3196 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8d9e0e03`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- _pj
- test_berserker.py
- loader.py
- pick
- BattleMasterFeatures
- test_ancestral_guardian.py
- saving_throw
- test_soulknife_blades.py
- test_spells.py
- test_lair.py
- runic_shield_uses
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- main.py
- test_samurai.py
- test_wild_magic.py
- test_zealot.py
- RngMax
- Combatant
- apply_barbarian
- Spellcasting
- load_monster
- test_attach.py
- test_cavalier.py
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- Any
- _ctx
- puntos.py
- _mon
- inflict_damage
- roll_modifiers.py
- test_scout_sudden_strike.py
- test_mastery.py
- _revienta
- apply_scout
- encounter.py
- attack_roll
- test_psi_warrior.py
- dnd_sim/__init__.py
- apply_phantom
- AtaqueSustituido
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- load_class_spell_list
- MastermindFeatures
- test_rune_knight.py
- legendary.py
- begin_turn
- run_combat
- test_death.py
- test_world_tree.py
- test_mastermind_tactics.py
- _trait
- test_azer.py
- test_battle_master.py
- argparse
- rules/classes/__init__.py
- apply_inquisitive
- combat/attack.py
- test_multiattack.py
- PsiBulwarkAction
- normalize_ability
- test_backgrounds.py
- apply_mastermind
- test_checks_escapes.py
- attack_modifiers
- AttackAction
- aplicar_lanzamiento
- json
- Attack
- test_phantom_ghost_walk.py
- Any
- skill_check
- test_scout_ambush_master.py
- Abilities
- WildMagicFeatures
- helpers/__init__.py
- WildHeartFeatures
- apply_class
- legendary_parser.py
- _guardado
- test_undead_fortitude.py
- ActionType
- _con_estilo
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- SoulknifeFeatures
- MasterOfTacticsAction
- attack_damage.py
- _bajo_golpe
- attack_effects.py
- DnD Sim
- Scout (Pícaro, Xanathar's Guide to Everything)
- random
- _resolver_defensas
- Any
- test_martial_advantage.py
- hooks
- Condition
- test_assassin_primera_ronda.py
- Monster
- ActionUsage
- ctx_recursos
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- caster.py
- verificar.py
- SuddenStrikeAction
- test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- psionic_dice_count
- apply_fighter
- test_arquitectura.py
- test_giant.py
- ARCHITECTURE.md
- test_traits.py
- resolver_maestria
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dorado.py
- _de
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 276 edges
4. `Condition` - 273 edges
5. `Attack` - 264 edges
6. `attack_roll()` - 226 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 208 edges
9. `pick()` - 181 edges
10. `pj_picaro()` - 175 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Tokens of the Departed (9)` --references--> `pick()`  [INFERRED]
  docs/clases/phantom.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (168 total, 41 thin omitted)

### Community 0 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.25
Nodes (7): Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 1 - "_pj"
Cohesion: 0.07
Nodes (53): ability_check_bonus(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+45 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (46): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+38 more)

### Community 3 - "loader.py"
Cohesion: 0.04
Nodes (44): parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+36 more)

### Community 4 - "pick"
Cohesion: 0.03
Nodes (21): pick(), _sustituir_ataque_por_hechizo(), _objetivos_impel(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+13 more)

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.07
Nodes (8): _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "saving_throw"
Cohesion: 0.04
Nodes (26): parse_damage_type(), _log_target(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), apply_damage_modifiers(), legendary_resistance(), registrar_resistencia_legendaria() (+18 more)

### Community 8 - "test_soulknife_blades.py"
Cohesion: 0.10
Nodes (26): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+18 more)

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (50): parse_spell(), spell_action(), apply_concentration(), pj_guerrero100(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico() (+42 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (33): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+25 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (21): ConditionInstance, ConditionTracker, ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+13 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.09
Nodes (41): SpellSlots, construir_acciones(), PCSpellcasting, preparar_hechizos(), _muestrear(), pj_lanzador(), _caster(), _def_a5() (+33 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (55): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, modificar_salvacion(), _ek(), _lista(), _orco(), _RngEspia (+47 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (34): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic() (+26 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (80): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion(), _decision() (+72 more)

### Community 21 - "RngMax"
Cohesion: 0.07
Nodes (42): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue, _dano() (+34 more)

### Community 22 - "Combatant"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (63): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), SaveModifiers (+55 more)

### Community 24 - "Spellcasting"
Cohesion: 0.10
Nodes (19): build_spell_actions(), parse_spellcasting(), _accion_ataque(), _accion_condicion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+11 more)

### Community 25 - "load_monster"
Cohesion: 0.06
Nodes (35): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+27 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (28): AttachOnHitEffect, enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (89): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+81 more)

### Community 28 - "SaveDamage"
Cohesion: 0.20
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _accion_salvacion(), ctx_combat(), pj_area(), _area_action() (+15 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.07
Nodes (28): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+20 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (63): apply_rogue(), CheckModifiers, _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+55 more)

### Community 33 - "Any"
Cohesion: 0.11
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 34 - "_ctx"
Cohesion: 0.07
Nodes (75): apply_condition(), end_turn(), resolve_attack_range(), test_mighty_impel_lanza_al_agarrado(), test_mighty_impel_no_disponible_sin_furia_sin_agarrado_o_en_grande(), _ctx(), ctx_5(), _ghoul() (+67 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.12
Nodes (37): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 37 - "inflict_damage"
Cohesion: 0.06
Nodes (24): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _dano_de_envenom(), _label(), _queda_accion(), remove_conditions_ended_by_damage() (+16 more)

### Community 38 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (15): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), modificar_prueba(), _modificar_tirada(), _mods_atacante() (+7 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (27): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), ctx_mastery(), _arma(), _atacante() (+19 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "apply_scout"
Cohesion: 0.16
Nodes (15): superior_mobility_bonus(), apply_scout(), _nombres_acciones(), test_apply_class_equivale_a_apply_scout(), test_scout_activa_los_rasgos_por_nivel(), test_scout_exige_la_clase_picaro(), test_scout_exige_nivel_3(), test_scout_no_cambia_las_acciones_del_picaro_base_a_nivel_5() (+7 more)

### Community 43 - "encounter.py"
Cohesion: 0.07
Nodes (19): d20(), roll_d20(), _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra(), _turno() (+11 more)

### Community 44 - "attack_roll"
Cohesion: 0.14
Nodes (32): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+24 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (22): TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor() (+14 more)

### Community 46 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (34): ability_mod(), Attach, CallTheHuntBonus, FighterFeatures, ArcaneArcherFeatures, apply_cavalier(), CavalierFeatures, apply_champion() (+26 more)

### Community 47 - "apply_phantom"
Cohesion: 0.05
Nodes (44): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+36 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.23
Nodes (8): AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (31): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+23 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (13): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (88): TurnResources, WeaponAttackAction, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+80 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.10
Nodes (14): skill_bonus(), ctx_skills(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_las_competencias_de_habilidad_se_normalizan(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error() (+6 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (47): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+39 more)

### Community 60 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.26
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (106): giants_might_uses(), rune_uses(), runes_known_count(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), AttackModifiers, _accion_storm() (+98 more)

### Community 66 - "legendary.py"
Cohesion: 0.14
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), LegendaryAction, _presupuesto() (+1 more)

### Community 67 - "begin_turn"
Cohesion: 0.23
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+7 more)

### Community 68 - "run_combat"
Cohesion: 0.11
Nodes (19): CombatResult, _resultado(), run_combat(), _run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom (+11 more)

### Community 69 - "test_death.py"
Cohesion: 0.16
Nodes (16): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+8 more)

### Community 70 - "test_world_tree.py"
Cohesion: 0.04
Nodes (29): apply_battlerager(), BattleragerFeatures, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, BerserkerFeatures, apply_world_tree(), WorldTreeFeatures (+21 more)

### Community 71 - "test_mastermind_tactics.py"
Cohesion: 0.34
Nodes (13): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+5 more)

### Community 72 - "_trait"
Cohesion: 0.13
Nodes (38): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+30 more)

### Community 73 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (118): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+110 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "rules/classes/__init__.py"
Cohesion: 0.02
Nodes (17): CunningHideAction, SteadyAimAction, _rasgo(), RogueFeatures, apply_assassin(), AssassinFeatures, InquisitiveFeatures, PhantomFeatures (+9 more)

### Community 77 - "apply_inquisitive"
Cohesion: 0.14
Nodes (20): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+12 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.13
Nodes (11): _actualizar_distancia(), _decidir_maniobra(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte(), _oportunidad_contra_bando(), _preparar_tirada(), _reaccionar_al_fallo() (+3 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "normalize_ability"
Cohesion: 0.20
Nodes (3): normalize_ability(), _parse_proficiencies(), CombatantType

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "apply_mastermind"
Cohesion: 0.12
Nodes (24): normalize_tool(), apply_mastermind(), Master of Intrigue (3), _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_equivale_a_apply_class(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error() (+16 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (56): has_escape_text(), parse_escape(), _skills_for(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+48 more)

### Community 85 - "attack_modifiers"
Cohesion: 0.30
Nodes (12): attack_modifiers(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo() (+4 more)

### Community 86 - "AttackAction"
Cohesion: 0.10
Nodes (11): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AttackAction, AreaSaveAction, ConditionAction (+3 more)

### Community 87 - "aplicar_lanzamiento"
Cohesion: 0.24
Nodes (11): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 88 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 89 - "Attack"
Cohesion: 0.07
Nodes (50): D20Result, RollMode, AttackRange, Attack, _nuevo_ataque(), test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+42 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 92 - "skill_check"
Cohesion: 0.18
Nodes (5): skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_skill_check_sin_competencia_usa_solo_el_mod(), test_skill_check_usa_el_bono_completo()

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Abilities"
Cohesion: 0.08
Nodes (34): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+26 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 96 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (52): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+44 more)

### Community 98 - "apply_class"
Cohesion: 0.07
Nodes (36): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart() (+28 more)

### Community 99 - "legendary_parser.py"
Cohesion: 0.07
Nodes (19): is_area_action(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+11 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (26): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), _clean() (+18 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (8): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17)

### Community 105 - "SoulknifeFeatures"
Cohesion: 0.11
Nodes (14): SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira() (+6 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.18
Nodes (8): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _mode_tag(), _reducir_dano_recibido()

### Community 108 - "_bajo_golpe"
Cohesion: 0.25
Nodes (17): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 109 - "attack_effects.py"
Cohesion: 0.23
Nodes (5): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.22
Nodes (8): Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9), Survivalist (3)

### Community 112 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 113 - "_resolver_defensas"
Cohesion: 0.23
Nodes (5): _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _resolver_defensas()

### Community 114 - "Any"
Cohesion: 0.23
Nodes (3): _con_beneficio(), _en_5_pies(), _hostil()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "hooks"
Cohesion: 0.16
Nodes (10): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+2 more)

### Community 117 - "Condition"
Cohesion: 0.09
Nodes (45): doblar_dados(), Condition, _mods_objetivo(), pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos() (+37 more)

### Community 119 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (78): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+70 more)

### Community 121 - "ActionUsage"
Cohesion: 0.16
Nodes (11): ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 122 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 123 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.29
Nodes (6): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 124 - "caster.py"
Cohesion: 0.06
Nodes (24): spell_slots_for(), SpellcastingDef, estadisticas_lanzador(), PJSpellAction, hechizo_soportado(), _legal(), Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error() (+16 more)

### Community 125 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (27): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+19 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.07
Nodes (14): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellFixedDamageAction (+6 more)

### Community 133 - "psionic_dice_count"
Cohesion: 0.20
Nodes (5): psionic_dice_count(), psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 136 - "apply_fighter"
Cohesion: 0.08
Nodes (32): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), _RngBajo, test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "test_giant.py"
Cohesion: 0.06
Nodes (25): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+17 more)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (29): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+21 more)

### Community 145 - "resolver_maestria"
Cohesion: 0.29
Nodes (3): resolver_maestria(), test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master()

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - "_de"
Cohesion: 0.03
Nodes (24): CombatState, _armas_melee_de(), apply_storm_herald(), StormAuraAction, _en_60_pies(), _es_aliado(), _furia_de(), _contexto() (+16 more)

## Knowledge Gaps
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_superior_invisibility.py`, `test_berserker.py`, `test_ancestral_guardian.py`, `apply_fighter`, `test_spells.py`, `test_lair.py`, `test_giant.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `apply_barbarian`, `Spellcasting`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `SaveDamage`, `pj_picaro`, `_ctx`, `_mon`, `roll_modifiers.py`, `_revienta`, `encounter.py`, `attack_roll`, `test_psi_warrior.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `test_beast.py`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `begin_turn`, `run_combat`, `test_death.py`, `test_world_tree.py`, `_trait`, `test_azer.py`, `test_battle_master.py`, `apply_inquisitive`, `test_multiattack.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `attack_modifiers`, `AttackAction`, `Attack`, `skill_check`, `apply_class`, `test_undead_fortitude.py`, `_con_estilo`, `random`, `test_martial_advantage.py`, `Condition`, `Monster`, `test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `_pj` be split into smaller, more focused modules?**
  _Cohesion score 0.06779661016949153 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `_pj`, `test_berserker.py`, `loader.py`, `pick`, `BattleMasterFeatures`, `test_superior_invisibility.py`, `saving_throw`, `test_spells.py`, `test_lair.py`, `test_giant.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `_de`, `RngMax`, `Combatant`, `Spellcasting`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `_ctx`, `_mon`, `inflict_damage`, `roll_modifiers.py`, `test_mastery.py`, `encounter.py`, `attack_roll`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `test_magic_resistance.py`, `BarbarianFeatures`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `test_world_tree.py`, `test_battle_master.py`, `rules/classes/__init__.py`, `PsiBulwarkAction`, `normalize_ability`, `test_checks_escapes.py`, `attack_modifiers`, `Attack`, `test_phantom_ghost_walk.py`, `Abilities`, `helpers/__init__.py`, `WildHeartFeatures`, `_guardado`, `ActionType`, `_bajo_golpe`, `hooks`, `test_assassin_primera_ronda.py`, `Monster`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06980433632998413 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_phantom_deaths_friend.py`, `_pj`, `test_superior_invisibility.py`, `loader.py`, `apply_fighter`, `test_soulknife_blades.py`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `RngMax`, `Combatant`, `apply_barbarian`, `Spellcasting`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `SaveDamage`, `pj_picaro`, `_ctx`, `_mon`, `roll_modifiers.py`, `test_scout_sudden_strike.py`, `test_mastery.py`, `_revienta`, `attack_roll`, `test_psi_warrior.py`, `dnd_sim/__init__.py`, `apply_phantom`, `AtaqueSustituido`, `test_magic_resistance.py`, `test_mastermind_misdirection.py`, `test_beast.py`, `test_champion.py`, `test_rune_knight.py`, `test_death.py`, `test_mastermind_tactics.py`, `_trait`, `test_azer.py`, `test_battle_master.py`, `apply_inquisitive`, `PsiBulwarkAction`, `test_checks_escapes.py`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `Abilities`, `helpers/__init__.py`, `test_undead_fortitude.py`, `ActionType`, `_bajo_golpe`, `test_martial_advantage.py`, `Condition`, `test_assassin_primera_ronda.py`, `test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
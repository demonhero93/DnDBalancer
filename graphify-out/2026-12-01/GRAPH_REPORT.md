# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 321 files · ~281,631 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5219 nodes · 19838 edges · 159 communities (136 shown, 23 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3079 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b47e6873`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Combatant
- spell_parser.py
- AttackRange
- pick
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- Any
- dnd_sim/__init__.py
- test_spells.py
- FighterFeatures
- Any
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- RuneKnightFeatures
- _samurai
- test_races.py
- _atacado
- test_inquisitive_fighting.py
- barbarian/__init__.py
- _pj
- test_conditions.py
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatAction
- fighter.py
- pj_picaro
- BeastFeatures
- main.py
- test_skills.py
- puntos.py
- inflict_damage
- attack_modifiers
- RogueFeatures
- caster.py
- test_mastery.py
- _revienta
- condition_parser.py
- encounter.py
- helpers/__init__.py
- TelekineticMasterAction
- ZealotFeatures
- test_assassin_primera_ronda.py
- .alive
- test_magic_resistance.py
- test_cavalier.py
- dorado_datos.py
- test_devious_strikes.py
- test_beast.py
- BattleragerFeatures
- contexto
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- load_class_spell_list
- MastermindFeatures
- Condition
- SaveDamage
- test_lair.py
- test_multiattack.py
- EldritchKnightFeatures
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- test_magical.py
- test_assassin_envenom.py
- ConditionTracker
- AreaSaveAction
- combat/attack.py
- ActionType
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- _marcado
- _ctx
- ability_check
- _ataque_carga
- _parchea_ataque
- BerserkerFeatures
- _de
- AtaqueSustituido
- capas.py
- test_proficiency.py
- legendary.py
- Abilities
- wild_magic.py
- test_assassin_death_strike.py
- Puntos de extensión de dnd_sim
- BarbarianFeatures
- loader.py
- test_psi_warrior.py
- test_superior_invisibility.py
- saving_throw
- _con_estilo
- CunningHideAction
- test_undead_fortitude.py
- Attack
- test_zealot.py
- psionic_dice_count
- test_samurai.py
- DnD Sim
- Spellcasting
- _escudo_partida
- run_combat
- test_world_tree.py
- test_martial_advantage.py
- test_battle_master.py
- simulate
- random
- AncestralGuardianFeatures
- Monster
- ActionUsage
- multiattack_parser.py
- test_enlarge.py
- save_modifiers
- GiantFeatures
- _invocada
- normalize_skill
- test_relentless.py
- test_arquitectura.py
- AGENTS.md — DnDBalancer / dnd_sim
- check_modifiers
- build_spell_actions
- _tormenta
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- Trait
- _trait
- ctx_recursos
- apply_rune_knight
- apply_class
- roll_d20
- load_lair
- verificar.py
- RollMode
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- __dir__
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- __getattr__
- test_inquisitive_eye_for_weakness.py
- Champion (PHB 2024)
- _cavalier
- _RngSiFalla
- _RngSinLlamadas
- _RngNo
- argparse
- attack_damage.py
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 260 edges
5. `Monster` - 260 edges
6. `apply_condition()` - 219 edges
7. `attack_roll()` - 215 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 163 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (159 total, 23 thin omitted)

### Community 0 - "Combatant"
Cohesion: 0.08
Nodes (8): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant

### Community 1 - "spell_parser.py"
Cohesion: 0.05
Nodes (32): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+24 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "pick"
Cohesion: 0.05
Nodes (12): pick(), _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+4 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.10
Nodes (28): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+20 more)

### Community 5 - "_mon"
Cohesion: 0.06
Nodes (70): apply_storm_herald(), apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+62 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "Any"
Cohesion: 0.05
Nodes (12): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything) (+4 more)

### Community 8 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (13): ability_mod(), DamageType, parse_damage_type(), proficiency_bonus(), AttackAction, WeaponAttackAction, CombatantType, _habilitar_armas_naturales() (+5 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (41): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+33 more)

### Community 10 - "FighterFeatures"
Cohesion: 0.08
Nodes (6): ActionSurgeAction, SecondWindAction, _en_5_pies(), _es_aliado(), FighterFeatures, _rasgo()

### Community 11 - "Any"
Cohesion: 0.12
Nodes (6): CombatState, _instancias(), _modificar_tirada(), _mods_atacante(), Rune Knight (TCE), test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 12 - "test_utility.py"
Cohesion: 0.18
Nodes (18): ConditionInstance, ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores(), test_atacante_agarrado_tiene_desventaja_salvo_contra_su_agarrador() (+10 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (44): SpellSlots, construir_acciones(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), pj_lanzador(), _caster() (+36 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (52): eldritch_knight_prepared(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+44 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 18 - "_samurai"
Cohesion: 0.12
Nodes (30): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+22 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_race(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "_atacado"
Cohesion: 0.09
Nodes (39): _accion_feinting(), _atacado(), _ejecuta(), _mods(), _parry(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco() (+31 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.17
Nodes (19): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+11 more)

### Community 22 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (15): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, NaturalWeapon, StormAuraAction, apply_wild_magic(), WildMagicFeatures, WildSurgeAction (+7 more)

### Community 23 - "_pj"
Cohesion: 0.04
Nodes (89): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), ExtendRageAction, apply_beast(), apply_giant(), MightyImpelAction (+81 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (37): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+29 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (25): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+17 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "CombatAction"
Cohesion: 0.05
Nodes (28): _objetivo_enganche(), valid_targets(), actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+20 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+23 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (52): normalize_tool(), apply_rogue(), apply_mastermind(), CheckModifiers, _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20() (+44 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_skills.py"
Cohesion: 0.09
Nodes (16): skill_ability(), skill_bonus(), ctx_skills(), _SoloMod, test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_las_competencias_de_habilidad_se_normalizan() (+8 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "inflict_damage"
Cohesion: 0.09
Nodes (14): remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros() (+6 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.13
Nodes (27): attack_modifiers(), _eludir_ventaja(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz() (+19 more)

### Community 38 - "RogueFeatures"
Cohesion: 0.05
Nodes (26): RogueFeatures, apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, Alta, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+18 more)

### Community 39 - "caster.py"
Cohesion: 0.07
Nodes (22): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), _def_mago_falso() (+14 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.17
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+17 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (14): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+6 more)

### Community 43 - "encounter.py"
Cohesion: 0.08
Nodes (20): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+12 more)

### Community 44 - "helpers/__init__.py"
Cohesion: 0.21
Nodes (21): _espada_fija(), _hacha(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia() (+13 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (18): psionic_die_sides(), TelekineticMasterAction, TelekineticMasterAttackAction, Psi Warrior (PHB 2024), _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+10 more)

### Community 46 - "ZealotFeatures"
Cohesion: 0.07
Nodes (10): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _furia_de() (+2 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.10
Nodes (26): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), unerring_eye_uses(), _golpe_forzado() (+18 more)

### Community 48 - ".alive"
Cohesion: 0.10
Nodes (4): _aliados_heridos(), _armas_melee_de(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_cavalier.py"
Cohesion: 0.12
Nodes (18): apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+10 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (87): FormOfTheBeast, AttackModifiers, _mods_fijos(), _mods_objetivo(), _accion_puas(), _ataque(), _barrer(), _bj() (+79 more)

### Community 57 - "contexto"
Cohesion: 0.16
Nodes (27): _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3(), test_steady_aim_caduca_al_empezar_el_turno_propio(), test_steady_aim_encola_ventaja_y_la_consume_en_el_ataque() (+19 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (36): apply_champion(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+28 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), get_trait(), MonsterNotFoundError, NetworkError (+1 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "Condition"
Cohesion: 0.09
Nodes (31): Condition, _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+23 more)

### Community 66 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.09
Nodes (28): lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo(), lairs_dir() (+20 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (32): apply_fighter(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 72 - "ctx_runas"
Cohesion: 0.11
Nodes (21): giants_might_uses(), GiantsMightAction, modificar_salvacion(), _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_giant_might_da_ventaja_solo_en_fuerza() (+13 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 74 - "test_magical.py"
Cohesion: 0.22
Nodes (12): SaveAction, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo() (+4 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 77 - "AreaSaveAction"
Cohesion: 0.13
Nodes (7): _check_fields(), _construir(), _error(), AreaSaveAction, ConditionAction, RepeatSave, test_la_resistencia_funciona_en_todas_las_rutas()

### Community 78 - "combat/attack.py"
Cohesion: 0.08
Nodes (19): _actualizar_distancia(), _bonus_defensivo(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+11 more)

### Community 79 - "ActionType"
Cohesion: 0.05
Nodes (13): roll_dice(), log_line(), sample(), ActionType, AttackEntry, _en_5_pies(), asignar_maestrias(), _cobertura() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.11
Nodes (11): ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, CavalierFeatures, ChampionFeatures, test_subclase_de_otra_clase_da_value_error() (+3 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "_ctx"
Cohesion: 0.04
Nodes (111): has_escape_text(), parse_escape(), _skills_for(), apply_condition(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar() (+103 more)

### Community 85 - "ability_check"
Cohesion: 0.17
Nodes (11): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), fusionar_modo() (+3 more)

### Community 86 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 87 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 89 - "_de"
Cohesion: 0.15
Nodes (3): _contexto(), _de(), _rasgo()

### Community 90 - "AtaqueSustituido"
Cohesion: 0.19
Nodes (9): AtaqueSustituido, Arcane Archer (XGE), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "test_proficiency.py"
Cohesion: 0.09
Nodes (19): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+11 more)

### Community 93 - "legendary.py"
Cohesion: 0.12
Nodes (11): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), LegendaryAction (+3 more)

### Community 94 - "Abilities"
Cohesion: 0.15
Nodes (24): Abilities, PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_owlbear_multiattack_exact_counts(), test_sin_condiciones_el_dano_no_cambia(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier() (+16 more)

### Community 95 - "wild_magic.py"
Cohesion: 0.10
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (28): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+20 more)

### Community 97 - "Puntos de extensión de dnd_sim"
Cohesion: 0.03
Nodes (22): Attach, CallTheHuntBonus, _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente(), DamageTransfer, _empuna_arma_melee(), HeatedBody (+14 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (49): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio() (+41 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+11 more)

### Community 101 - "test_superior_invisibility.py"
Cohesion: 0.14
Nodes (18): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), _accion() (+10 more)

### Community 102 - "saving_throw"
Cohesion: 0.04
Nodes (29): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), _log_target(), _aliados_en_aura(), _cd() (+21 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "CunningHideAction"
Cohesion: 0.14
Nodes (6): expertise_count(), CunningHideAction, SteadyAimAction, _elegir_expertise(), Cómo añadir una subclase, Rogue / Pícaro (PHB 2024)

### Community 105 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (46): D20Result, attack_roll(), Attack, test_cola_baja_la_tasa_efectiva(), simular(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+38 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (75): rage_damage(), SaveResult, test_rage_damage_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia(), _accion(), _decision(), espia(), _espiar_divine() (+67 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_samurai.py"
Cohesion: 0.13
Nodes (13): apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab(), test_el_idioma_alternativo_del_bonus_proficiency_es_dato_sin_efecto() (+5 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.19
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.13
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 113 - "run_combat"
Cohesion: 0.14
Nodes (13): run_combat(), _summarize_damage(), DamageRecorder, test_reproducibilidad_con_guarida(), combate(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+5 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (34): _decision(), _elige_candidato(), espia(), test_apply_class_registra_world_tree(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_cura_al_propio_barbaro() (+26 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (85): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+77 more)

### Community 117 - "simulate"
Cohesion: 0.17
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes() (+1 more)

### Community 118 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (79): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo() (+71 more)

### Community 121 - "ActionUsage"
Cohesion: 0.12
Nodes (16): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "test_enlarge.py"
Cohesion: 0.08
Nodes (54): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+46 more)

### Community 124 - "save_modifiers"
Cohesion: 0.21
Nodes (10): _hooks(), _mods_rasgos(), save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 126 - "_invocada"
Cohesion: 0.17
Nodes (13): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+5 more)

### Community 127 - "normalize_skill"
Cohesion: 0.16
Nodes (5): _clean(), normalize_skill(), _validar_habilidades(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error()

### Community 128 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 129 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "check_modifiers"
Cohesion: 0.29
Nodes (6): check_modifiers(), _condiciones(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9()

### Community 132 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 133 - "_tormenta"
Cohesion: 0.22
Nodes (9): _accion_storm(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_storm_con_pick_no_no_gasta_la_reaccion(), test_storm_concede_ventaja_a_aliados_y_desventaja_a_enemigos(), test_storm_integra_con_attack_modifiers_del_motor(), test_storm_no_es_elegible_sin_usos_o_sin_runa_conocida(), test_storm_sin_invocar_o_sin_runa_no_consulta_pick() (+1 more)

### Community 134 - "test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor"
Cohesion: 0.29
Nodes (3): test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor(), test_la_iniciativa_tira_dos_d20_y_toma_el_mayor_solo_para_el_champion(), espia()

### Community 135 - "Trait"
Cohesion: 0.04
Nodes (11): Paquetes con fachada, evaluar_d20(), hooks(), Trait, BloodFrenzy, test_sin_subclase_no_hay_hooks_de_furia(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), test_el_hook_after_failed_save_esta_registrado() (+3 more)

### Community 136 - "_trait"
Cohesion: 0.12
Nodes (39): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+31 more)

### Community 137 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 138 - "apply_rune_knight"
Cohesion: 0.09
Nodes (24): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+16 more)

### Community 139 - "apply_class"
Cohesion: 0.09
Nodes (30): apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+22 more)

### Community 141 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "RollMode"
Cohesion: 0.14
Nodes (24): RollMode, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+16 more)

### Community 147 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 150 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 163 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 175 - "attack_damage.py"
Cohesion: 0.11
Nodes (14): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino(), _dano_extra_de_arma() (+6 more)

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_relentless.py`, `AttackRange`, `check_modifiers`, `test_wild_magic.py`, `_mon`, `test_ancestral_guardian.py`, `Trait`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `_trait`, `apply_rune_knight`, `apply_class`, `_tormenta`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_spells.py`, `RollMode`, `_samurai`, `test_races.py`, `barbarian/__init__.py`, `test_conditions.py`, `build_spell_actions`, `test_attach.py`, `RngExplota`, `test_death.py`, `pj_picaro`, `test_skills.py`, `_cavalier`, `attack_modifiers`, `RogueFeatures`, `_revienta`, `encounter.py`, `helpers/__init__.py`, `TelekineticMasterAction`, `ZealotFeatures`, `test_magic_resistance.py`, `test_cavalier.py`, `test_beast.py`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `test_multiattack.py`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `AreaSaveAction`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `test_backgrounds.py`, `_ctx`, `AtaqueSustituido`, `test_proficiency.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `_con_estilo`, `test_undead_fortitude.py`, `Attack`, `test_zealot.py`, `test_samurai.py`, `Spellcasting`, `_escudo_partida`, `run_combat`, `test_world_tree.py`, `test_martial_advantage.py`, `test_battle_master.py`, `random`, `Monster`, `test_enlarge.py`, `save_modifiers`, `_invocada`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `Combatant` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `Combatant`, `spell_parser.py`, `AttackRange`, `pick`, `check_modifiers`, `_mon`, `dnd_sim/__init__.py`, `test_spells.py`, `apply_rune_knight`, `Any`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `RollMode`, `RuneKnightFeatures`, `_samurai`, `_atacado`, `test_inquisitive_fighting.py`, `barbarian/__init__.py`, `_pj`, `test_conditions.py`, `test_attach.py`, `CombatAction`, `pj_picaro`, `test_skills.py`, `inflict_damage`, `attack_modifiers`, `RogueFeatures`, `test_mastery.py`, `condition_parser.py`, `helpers/__init__.py`, `TelekineticMasterAction`, `attack_damage.py`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `test_cavalier.py`, `test_devious_strikes.py`, `test_beast.py`, `contexto`, `test_champion.py`, `test_loader_actions.py`, `test_lair.py`, `WildHeartFeatures`, `test_assassin_envenom.py`, `ConditionTracker`, `ActionType`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `_marcado`, `_ctx`, `ability_check`, `_ataque_carga`, `BerserkerFeatures`, `Abilities`, `test_assassin_death_strike.py`, `Puntos de extensión de dnd_sim`, `BarbarianFeatures`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `saving_throw`, `CunningHideAction`, `Attack`, `psionic_dice_count`, `test_samurai.py`, `Spellcasting`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `test_enlarge.py`, `save_modifiers`, `GiantFeatures`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05487269534679543 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `Combatant`, `test_relentless.py`, `check_modifiers`, `build_spell_actions`, `_mon`, `_tormenta`, `dnd_sim/__init__.py`, `_trait`, `apply_rune_knight`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `RollMode`, `_samurai`, `dorado.py`, `_atacado`, `test_inquisitive_fighting.py`, `test_inquisitive_eye_for_weakness.py`, `_pj`, `test_conditions.py`, `load_monster`, `test_attach.py`, `RngExplota`, `test_death.py`, `pj_picaro`, `attack_modifiers`, `test_mastery.py`, `_revienta`, `helpers/__init__.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `attack_damage.py`, `test_magic_resistance.py`, `test_cavalier.py`, `test_devious_strikes.py`, `test_beast.py`, `contexto`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `ctx_runas`, `test_magical.py`, `test_assassin_envenom.py`, `PsiBulwarkAction`, `_marcado`, `_ctx`, `_ataque_carga`, `_parchea_ataque`, `AtaqueSustituido`, `test_proficiency.py`, `Abilities`, `test_assassin_death_strike.py`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `test_undead_fortitude.py`, `Attack`, `psionic_dice_count`, `test_samurai.py`, `_escudo_partida`, `test_martial_advantage.py`, `test_battle_master.py`, `test_enlarge.py`, `_invocada`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
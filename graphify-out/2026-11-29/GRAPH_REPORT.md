# Graph Report - DnDBalancer  (2026-11-29)

## Corpus Check
- 307 files · ~270,139 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4984 nodes · 18221 edges · 168 communities (124 shown, 44 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2226 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `61398da5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- traits/__init__.py
- spell_parser.py
- AttackRange
- _mon
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- .alive
- rogue.py
- test_spells.py
- pick
- apply_samurai
- Condition
- test_legendary.py
- save_builder.py
- test_eldritch_knight.py
- GiantsMightAction
- apply_rune_knight
- test_samurai.py
- test_races.py
- _revienta
- roll_initiative
- fighter/__init__.py
- apply_barbarian
- _ctx
- Regeneration
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- test_assassin_primera_ronda.py
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- begin_turn
- load_monster
- test_mastery.py
- test_enlarge.py
- condition_parser.py
- RuneKnightFeatures
- test_parry.py
- TelekineticMasterAction
- Any
- _ataque_carga
- ActionType
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- GiantFeatures
- test_beast.py
- _commanda
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- _marcado
- test_condition_immunities.py
- test_rune_knight.py
- SaveDamage
- test_lair.py
- ActionSurgeAction
- combatant.py
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_class
- WorldTreeFeatures
- test_pack_tactics.py
- saving_throw
- PsiBulwarkAction
- barbarian/__init__.py
- test_backgrounds.py
- ctx_fighter
- contexto
- random
- loader.py
- test_hechizos_pj.py
- json
- RuneInvokeAction
- test_psi_warrior.py
- CunningHideAction
- dorado.py
- inflict_damage
- PlayerCharacter
- Any
- test_cunning_strike.py
- Trait
- WildMagicFeatures
- multiattack_parser.py
- EldritchKnightFeatures
- AttachOnHitEffect
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- StormHeraldFeatures
- second_wind_uses
- .enfeeble_mitiga
- Attack
- test_zealot.py
- BattleragerFeatures
- psionic_dice_count
- DnD Sim
- RollMode
- combat/attack.py
- test_ganchos_de_turno_ajeno_no_se_llaman_para_combatientes_muertos
- test_world_tree.py
- ArcaneArcherFeatures
- test_battle_master.py
- test_devious_strikes.py
- run_combat
- _con_estilo
- Monster
- _de
- attack_modifiers
- test_undead_fortitude.py
- dnd_sim/__init__.py
- test_cavalier.py
- AttackAction
- test_martial_advantage.py
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- helpers/__init__.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngBajo
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- verificar.py
- capas.py
- ctx_recursos
- RogueFeatures
- argparse
- attack_roll
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 263 edges
3. `Attack` - 260 edges
4. `Monster` - 245 edges
5. `attack_roll()` - 213 edges
6. `apply_condition()` - 212 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 154 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (168 total, 44 thin omitted)

### Community 0 - "traits/__init__.py"
Cohesion: 0.05
Nodes (12): StateEffect, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+4 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.13
Nodes (32): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+24 more)

### Community 3 - "_mon"
Cohesion: 0.07
Nodes (46): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+38 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (33): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+25 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (37): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - ".alive"
Cohesion: 0.08
Nodes (10): _oportunidad_contra_bando(), _pasada(), _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction, _avisar_ataque_especial_marca(), DodgeAction, hay_utilitaria_accion() (+2 more)

### Community 8 - "rogue.py"
Cohesion: 0.12
Nodes (13): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_dano_extra_de_assassinate_es_el_nivel() (+5 more)

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (56): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+48 more)

### Community 10 - "pick"
Cohesion: 0.04
Nodes (14): pick(), CallTheHuntBonus, _reserva_dados(), ZealotFeatures, _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias() (+6 more)

### Community 11 - "apply_samurai"
Cohesion: 0.07
Nodes (15): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, Samurai (XGE), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva() (+7 more)

### Community 12 - "Condition"
Cohesion: 0.08
Nodes (30): _as_condition(), _condicion_bloqueada(), Condition, ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones() (+22 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "save_builder.py"
Cohesion: 0.12
Nodes (13): parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), build_condition_action(), build_save_effect() (+5 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.07
Nodes (57): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), Eldritch Knight (PHB 2024), _ek(), _lista() (+49 more)

### Community 16 - "GiantsMightAction"
Cohesion: 0.12
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 17 - "apply_rune_knight"
Cohesion: 0.10
Nodes (22): rune_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+14 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "roll_initiative"
Cohesion: 0.27
Nodes (9): d20(), roll_initiative(), Champion (PHB 2024), test_sin_champion_la_iniciativa_consume_un_d20_por_combatiente(), test_tireless_spirit_no_recupera_usos_al_tirar_iniciativa(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin() (+1 more)

### Community 22 - "fighter/__init__.py"
Cohesion: 0.10
Nodes (8): heroic_rally_amount(), apply_champion(), ChampionFeatures, test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), _trait()

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (56): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), _habilitar_armas_naturales(), SaveModifiers, _resultado() (+48 more)

### Community 24 - "_ctx"
Cohesion: 0.07
Nodes (66): Abilities, apply_condition(), end_turn(), RepeatSave, resolve_attack_range(), test_mindless_purga_al_entrar_en_furia(), test_mindless_purga_todas_las_instancias_de_aterrorizado(), _ctx() (+58 more)

### Community 25 - "Regeneration"
Cohesion: 0.10
Nodes (5): _es_radiante(), _guardar_salvacion(), Regeneration, Relentless, UndeadFortitude

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "CombatContext"
Cohesion: 0.08
Nodes (11): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), remove_invisibility_on_action(), _romper_invisibilidad_al_lanzar(), apply_concentration() (+3 more)

### Community 30 - "fighter.py"
Cohesion: 0.07
Nodes (22): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), giants_might_die_sides(), indomitable_uses() (+14 more)

### Community 31 - "test_assassin_primera_ronda.py"
Cohesion: 0.17
Nodes (17): _EstadoCombate, _procesar_turnos_extra(), _turno(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo() (+9 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.09
Nodes (18): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+10 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.11
Nodes (16): BerserkerFeatures, ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.07
Nodes (16): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+8 more)

### Community 38 - "begin_turn"
Cohesion: 0.15
Nodes (18): begin_turn(), abilities(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion() (+10 more)

### Community 39 - "load_monster"
Cohesion: 0.07
Nodes (36): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+28 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "test_enlarge.py"
Cohesion: 0.18
Nodes (19): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+11 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 43 - "RuneKnightFeatures"
Cohesion: 0.07
Nodes (5): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), RuneKnightFeatures, Rune Knight (TCE)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 47 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 48 - "ActionType"
Cohesion: 0.06
Nodes (24): ActionType, CombatAction, AreaSaveAction, ConditionAction, HealAction, SpellAction, SpellAttackAction, SpellFixedDamageAction (+16 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (23): LegendaryState, MAPA de dnd_sim, ctx_quieto(), test_resistance_probability_medio_convierte_about_50_por_ciento(), _objetivo(), _spell_data(), _spellcasting(), _tasa() (+15 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (51): has_escape_text(), parse_escape(), _skills_for(), EscapeCheck, ctx_5(), pj_guerrero500(), _ataque(), _check_fijo() (+43 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (85): WeaponAttackAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+77 more)

### Community 54 - "_commanda"
Cohesion: 0.14
Nodes (20): test_decision_no_no_gasta_uso(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion() (+12 more)

### Community 57 - "apply_rogue"
Cohesion: 0.11
Nodes (42): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+34 more)

### Community 59 - "test_champion.py"
Cohesion: 0.09
Nodes (38): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+30 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - "test_condition_immunities.py"
Cohesion: 0.18
Nodes (13): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+5 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+24 more)

### Community 66 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (31): load_lair(), LairAction, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo(), lairs_dir(), _orden_con() (+23 more)

### Community 68 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 69 - "combatant.py"
Cohesion: 0.05
Nodes (23): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), CombatResult, _invoke_policy(), _luchar(), _resultado() (+15 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (32): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+24 more)

### Community 72 - "ctx_runas"
Cohesion: 0.15
Nodes (15): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto() (+7 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.21
Nodes (17): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+9 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada(), _accion() (+11 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 76 - "apply_class"
Cohesion: 0.06
Nodes (45): apply_battlerager(), apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_apply_exige_clase_barbaro() (+37 more)

### Community 77 - "WorldTreeFeatures"
Cohesion: 0.17
Nodes (4): _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "saving_throw"
Cohesion: 0.03
Nodes (46): roll_dice(), DamageType, parse_damage_type(), log_line(), sample(), _apply_condition_riders(), _efectos_de_impacto(), _log_target() (+38 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (18): bulwark_targets(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 81 - "barbarian/__init__.py"
Cohesion: 0.09
Nodes (18): RageAction, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_berserker(), IntimidatingPresenceAction, StormAuraAction, _presencia_ctx() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "ctx_fighter"
Cohesion: 0.20
Nodes (14): _save_fallada(), _saving_nueva(), _second_wind(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+6 more)

### Community 84 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 85 - "random"
Cohesion: 0.05
Nodes (46): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+38 more)

### Community 86 - "loader.py"
Cohesion: 0.10
Nodes (17): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_monster_attacks(), _parse_multiattack() (+9 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.05
Nodes (61): spell_slots_for(), SpellcastingDef, SpellSlots, construir_acciones(), preparar_hechizos(), _legal(), _muestrear(), pj_lanzador() (+53 more)

### Community 88 - "json"
Cohesion: 0.13
Nodes (11): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells() (+3 more)

### Community 89 - "RuneInvokeAction"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 90 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (21): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_con_pick_no_no_purga_ni_gasta() (+13 more)

### Community 91 - "CunningHideAction"
Cohesion: 0.22
Nodes (3): CunningHideAction, SteadyAimAction, _rasgo()

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.11
Nodes (12): CombatState, _absorber_pv_temporales(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica() (+4 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (29): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+21 more)

### Community 95 - "Any"
Cohesion: 0.14
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.18
Nodes (16): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+8 more)

### Community 97 - "Trait"
Cohesion: 0.05
Nodes (8): __dir__(), __getattr__(), proficiency_bonus(), AttackEntry, _en_5_pies(), _es_aliado(), FighterFeatures, Trait

### Community 99 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 103 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 106 - "Attack"
Cohesion: 0.05
Nodes (43): D20Result, Attack, _nuevo_ataque(), test_alma_bestial_flag_magical_existe(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_piercing_sin_elegibles_no_gasta_uso(), test_seeking_sin_elegibles_no_gasta_uso() (+35 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (66): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _accion(), _decision(), espia(), _fallos() (+58 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "RollMode"
Cohesion: 0.05
Nodes (48): RollMode, _avisar_ganchos_de_turno(), check_modifiers(), cobertura_bulwark_activa(), _condiciones(), _eludir_ventaja(), evaluar_d20(), fusionar_modo() (+40 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.05
Nodes (34): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos() (+26 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.08
Nodes (25): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+17 more)

### Community 115 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 116 - "test_battle_master.py"
Cohesion: 0.04
Nodes (98): maneuvers_known_count(), BattleMasterRallyAction, FeintingAttackAction, apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+90 more)

### Community 117 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 118 - "run_combat"
Cohesion: 0.10
Nodes (28): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+20 more)

### Community 119 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (83): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+75 more)

### Community 122 - "_de"
Cohesion: 0.11
Nodes (4): _armas_melee_de(), _contexto(), _de(), _otros_enemigos()

### Community 123 - "attack_modifiers"
Cohesion: 0.10
Nodes (40): attack_modifiers(), _mods_objetivo(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+32 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (27): ability_mod(), normalize_ability(), roll_d20(), _clean(), normalize_skill(), skill_ability(), _parse_proficiencies(), Attach (+19 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 127 - "AttackAction"
Cohesion: 0.19
Nodes (10): _check_fields(), _construir(), _error(), AttackAction, SaveAction, _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost() (+2 more)

### Community 128 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 129 - "apply_cavalier"
Cohesion: 0.16
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+4 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "helpers/__init__.py"
Cohesion: 0.23
Nodes (9): barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+1 more)

### Community 138 - "_trait"
Cohesion: 0.14
Nodes (29): _check_fallada(), _fighter(), _objetivo(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2(), test_apply_class_reenvía_el_estilo_de_combate(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo() (+21 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 148 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 152 - "RogueFeatures"
Cohesion: 0.06
Nodes (14): normalize_tool(), _es_arma_apta(), RogueFeatures, apply_assassin(), AssassinFeatures, _assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_anade_las_herramientas_con_competencia() (+6 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 177 - "attack_roll"
Cohesion: 0.11
Nodes (21): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+13 more)

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `traits/__init__.py`, `spell_parser.py`, `AttackRange`, `_mon`, `test_wild_heart.py`, `.alive`, `test_spells.py`, `pick`, `apply_samurai`, `test_legendary.py`, `test_eldritch_knight.py`, `apply_rune_knight`, `test_samurai.py`, `RogueFeatures`, `_ctx`, `test_attach.py`, `CombatContext`, `test_assassin_primera_ronda.py`, `test_giant.py`, `ActionUsage`, `legendary_parser.py`, `begin_turn`, `test_mastery.py`, `test_enlarge.py`, `condition_parser.py`, `RuneKnightFeatures`, `test_parry.py`, `TelekineticMasterAction`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `GiantFeatures`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `test_condition_immunities.py`, `test_rune_knight.py`, `test_lair.py`, `combatant.py`, `WildHeartFeatures`, `ctx_runas`, `test_superior_invisibility.py`, `WorldTreeFeatures`, `test_pack_tactics.py`, `saving_throw`, `PsiBulwarkAction`, `barbarian/__init__.py`, `contexto`, `random`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `CunningHideAction`, `inflict_damage`, `PlayerCharacter`, `test_cunning_strike.py`, `Trait`, `AttachOnHitEffect`, `StormHeraldFeatures`, `psionic_dice_count`, `RollMode`, `combat/attack.py`, `test_world_tree.py`, `ArcaneArcherFeatures`, `test_battle_master.py`, `test_devious_strikes.py`, `Monster`, `attack_modifiers`, `dnd_sim/__init__.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `traits/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054901960784313725 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `apply_cavalier`, `AttackRange`, `_mon`, `helpers/__init__.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_spells.py`, `_trait`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `apply_samurai`, `test_legendary.py`, `save_builder.py`, `test_eldritch_knight.py`, `Condition`, `apply_rune_knight`, `test_samurai.py`, `_revienta`, `apply_barbarian`, `_ctx`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `begin_turn`, `load_monster`, `test_mastery.py`, `test_enlarge.py`, `test_parry.py`, `_ataque_carga`, `ActionType`, `attack_roll`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `combatant.py`, `apply_fighter`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `test_pack_tactics.py`, `saving_throw`, `barbarian/__init__.py`, `random`, `loader.py`, `test_hechizos_pj.py`, `test_psi_warrior.py`, `PlayerCharacter`, `Trait`, `psionic_dice_count`, `RollMode`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `run_combat`, `Monster`, `attack_modifiers`, `dnd_sim/__init__.py`, `test_cavalier.py`, `AttackAction`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `_ctx()` connect `_ctx` to `test_martial_advantage.py`, `AttackRange`, `_mon`, `test_wild_magic.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_el_gancho_after_failed_check_desde_ability_check_con_ctx`, `test_spells.py`, `_trait`, `Condition`, `test_eldritch_knight.py`, `GiantsMightAction`, `apply_rune_knight`, `test_samurai.py`, `apply_barbarian`, `RogueFeatures`, `test_attach.py`, `test_death.py`, `test_giant.py`, `begin_turn`, `load_monster`, `test_mastery.py`, `test_enlarge.py`, `test_parry.py`, `ActionType`, `attack_roll`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `apply_rogue`, `test_condition_immunities.py`, `SaveDamage`, `test_lair.py`, `ctx_runas`, `test_extra_damage.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `ctx_fighter`, `contexto`, `random`, `test_hechizos_pj.py`, `RuneInvokeAction`, `test_zealot.py`, `RollMode`, `test_ganchos_de_turno_ajeno_no_se_llaman_para_combatientes_muertos`, `test_world_tree.py`, `_con_estilo`, `Monster`, `attack_modifiers`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
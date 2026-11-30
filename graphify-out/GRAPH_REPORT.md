# Graph Report - DnDBalancer  (2026-11-29)

## Corpus Check
- 313 files · ~274,069 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5064 nodes · 18521 edges · 156 communities (131 shown, 25 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2243 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f276957c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DamageTransfer
- spell_parser.py
- test_berserker.py
- test_storm_herald.py
- test_wild_magic.py
- AttackRange
- test_ancestral_guardian.py
- rogue/features.py
- roll_modifiers.py
- test_spells.py
- valid_targets
- attack_roll
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- test_psi_warrior.py
- test_loader.py
- rules/classes/__init__.py
- apply_barbarian
- test_conditions.py
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- run_combat
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- test_proficiency.py
- FighterFeatures
- .alive
- Abilities
- test_mastery.py
- ability_check
- condition_parser.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- Any
- test_assassin_primera_ronda.py
- _ataque_carga
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- test_cavalier.py
- test_beast.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- test_sustituir_ataque.py
- _ctx
- test_rune_knight.py
- SaveDamage
- LegendaryState
- ConditionTracker
- BarbarianFeatures
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- loader.py
- test_assassin_envenom.py
- apply_class
- test_superior_invisibility.py
- attack_modifiers
- inflict_damage
- PsiBulwarkAction
- _parchea_ataque
- test_backgrounds.py
- _marcado
- aplicar_lanzamiento
- test_skills.py
- legendary_parser.py
- SpellSlots
- json
- ZealotFeatures
- _ejecuta
- MultiattackAction
- dorado.py
- ArcaneArcherFeatures
- .is_hostile_to
- pick
- test_cunning_strike.py
- test_azer.py
- legendary.py
- multiattack_parser.py
- _lista
- random
- Combatant
- _con_estilo
- apply_cavalier
- WildMagicFeatures
- Attack
- test_zealot.py
- BattleragerFeatures
- apply_psi_warrior
- DnD Sim
- test_regeneration.py
- combat/attack.py
- spells/__init__.py
- test_world_tree.py
- conditions.py
- test_battle_master.py
- test_turn_resistance.py
- test_multiattack.py
- test_inquisitive.py
- Monster
- ActionUsage
- furia_de
- Condition
- test_undead_fortitude.py
- test_traits.py
- apply_rune_knight
- lair_loader.py
- helpers/__init__.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- TurnResources
- test_assassin_death_strike.py
- rage_damage
- SamuraiFeatures
- dnd_sim/__init__.py
- ctx_fighter
- test_arquitectura.py
- .execute
- ActionSurgeAction
- normalize_ability
- _RngBajo
- verificar.py
- roll_d20
- CombatState
- DamageRecorder
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngSiFalla
- attach_parser.py
- ExtraDamage
- apply_assassin
- AttackAction
- _fighter
- argparse
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 265 edges
3. `Attack` - 260 edges
4. `Monster` - 249 edges
5. `apply_condition()` - 216 edges
6. `attack_roll()` - 215 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 155 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_die_sides()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (156 total, 25 thin omitted)

### Community 0 - "DamageTransfer"
Cohesion: 0.23
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.11
Nodes (31): _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+23 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.09
Nodes (29): _fijar_fallo_reaccion(), falla(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido(), test_apply_requiere_clase_barbara(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados() (+21 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (30): _con_cola(), _con_efecto(), espia(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+22 more)

### Community 5 - "AttackRange"
Cohesion: 0.07
Nodes (62): AttackRange, apply_wild_heart(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _mon(), _mods(), _pick_fijo() (+54 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "rogue/features.py"
Cohesion: 0.04
Nodes (17): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), sneak_attack_dice(), stroke_of_luck_uses(), unerring_eye_uses(), CunningHideAction (+9 more)

### Community 8 - "roll_modifiers.py"
Cohesion: 0.08
Nodes (13): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), daño_base_arma(), _apply_condition_riders(), _efectos_de_impacto() (+5 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (42): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+34 more)

### Community 10 - "valid_targets"
Cohesion: 0.06
Nodes (10): _objetivo_enganche(), valid_targets(), _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _armas_de(), _telekinetic_master_vigente() (+2 more)

### Community 11 - "attack_roll"
Cohesion: 0.13
Nodes (19): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+11 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (28): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), DodgeAction, hay_utilitaria_accion(), _orden_tamano() (+20 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (60): _contexto_de(), legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado() (+52 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (25): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _lista() (+17 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.11
Nodes (14): ClassDef, register_class(), PJSpellAction, Hechizos de PJ (PHB 2024), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente(), DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion (+6 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (48): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+40 more)

### Community 21 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+4 more)

### Community 22 - "rules/classes/__init__.py"
Cohesion: 0.08
Nodes (6): SecondWindAction, apply_champion(), ChampionFeatures, apply_eldritch_knight(), EldritchKnightFeatures, Champion (PHB 2024)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (59): apply_barbarian(), RageAction, apply_berserker(), IntimidatingPresenceAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+51 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.11
Nodes (36): ConditionAction, resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load() (+28 more)

### Community 25 - "load_monster"
Cohesion: 0.07
Nodes (33): load_monster(), _tag_modificadores(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa() (+25 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "CombatContext"
Cohesion: 0.11
Nodes (7): CombatContext, _log(), HealAction, SpellAction, SpellStateAction, apply_concentration(), _tiene_estado()

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (36): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+28 more)

### Community 31 - "run_combat"
Cohesion: 0.14
Nodes (17): run_combat(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido() (+9 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.08
Nodes (17): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+9 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_proficiency.py"
Cohesion: 0.09
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 38 - ".alive"
Cohesion: 0.10
Nodes (6): _armas_melee_de(), _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction, _avisar_ataque_especial_marca(), Cavalier (XGE)

### Community 39 - "Abilities"
Cohesion: 0.15
Nodes (23): Abilities, PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), test_sin_condiciones_el_dano_no_cambia(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier() (+15 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.12
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+20 more)

### Community 41 - "ability_check"
Cohesion: 0.18
Nodes (10): ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), fusionar_modo() (+2 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (15): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+7 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (21): save_modifiers(), ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+13 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (48): has_escape_text(), parse_escape(), _skills_for(), EscapeCheck, begin_turn(), pj_guerrero500(), _ataque(), _check_fijo() (+40 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.18
Nodes (12): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+4 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (87): WeaponAttackAction, SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo() (+79 more)

### Community 57 - "apply_rogue"
Cohesion: 0.10
Nodes (51): rogue_weapon_mastery_count(), apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (43): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+35 more)

### Community 60 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "test_sustituir_ataque.py"
Cohesion: 0.17
Nodes (10): test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 64 - "_ctx"
Cohesion: 0.10
Nodes (43): apply_condition(), test_furia_via_accion_purga_hechizado(), test_mindless_purga_al_entrar_en_furia(), test_mindless_purga_todas_las_instancias_de_aterrorizado(), test_cloud_rune_guards_sin_rng(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), _ctx(), ctx_5() (+35 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (44): RuneInvokeAction, _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+36 more)

### Community 66 - "SaveDamage"
Cohesion: 0.20
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "LegendaryState"
Cohesion: 0.14
Nodes (16): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+8 more)

### Community 69 - "BarbarianFeatures"
Cohesion: 0.06
Nodes (13): BarbarianFeatures, FormOfTheBeast, NaturalWeapon, _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura() (+5 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (46): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _objetivo() (+38 more)

### Community 72 - "ctx_runas"
Cohesion: 0.09
Nodes (25): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+17 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 74 - "loader.py"
Cohesion: 0.09
Nodes (19): parse_legendary(), _resistencia_legendaria(), _warn(), _build_legendary(), _build_traits(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+11 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "apply_class"
Cohesion: 0.06
Nodes (40): apply_battlerager(), _nuevo_ataque(), apply_class(), normalize_class_name(), _params_de(), SubclassDef, test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error() (+32 more)

### Community 77 - "test_superior_invisibility.py"
Cohesion: 0.38
Nodes (8): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_un_combate_completo_puede_volverse_invisible()

### Community 78 - "attack_modifiers"
Cohesion: 0.11
Nodes (20): attack_modifiers(), check_modifiers(), _condiciones(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+12 more)

### Community 79 - "inflict_damage"
Cohesion: 0.04
Nodes (38): Paquetes con fachada, __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus() (+30 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 84 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (14): SpellcastingDef, aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply() (+6 more)

### Community 85 - "test_skills.py"
Cohesion: 0.06
Nodes (16): _clean(), normalize_skill(), skill_ability(), skill_bonus(), _validar_habilidades(), ctx_skills(), _SoloMod, test_caracteristica_asociada() (+8 more)

### Community 86 - "legendary_parser.py"
Cohesion: 0.08
Nodes (21): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), _por_datos() (+13 more)

### Community 87 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 88 - "json"
Cohesion: 0.12
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+4 more)

### Community 89 - "ZealotFeatures"
Cohesion: 0.08
Nodes (9): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de(), test_apply_anade_trait_y_dos_acciones_bonus() (+1 more)

### Community 90 - "_ejecuta"
Cohesion: 0.14
Nodes (18): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+10 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 94 - ".is_hostile_to"
Cohesion: 0.13
Nodes (5): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _objetivos_impel(), Rune Knight (TCE)

### Community 95 - "pick"
Cohesion: 0.04
Nodes (22): pick(), sample(), ActionType, actor_is_alive(), AttackEntry, CombatAction, _en_accion_de_ataque(), _living_enemies() (+14 more)

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.17
Nodes (15): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+7 more)

### Community 97 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 98 - "legendary.py"
Cohesion: 0.16
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), legendary_resistance(), _presupuesto(), registrar_resistencia_legendaria()

### Community 99 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 100 - "_lista"
Cohesion: 0.14
Nodes (13): eldritch_knight_prepared(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador() (+5 more)

### Community 101 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 102 - "Combatant"
Cohesion: 0.09
Nodes (19): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, _acumular_resultados() (+11 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 105 - "WildMagicFeatures"
Cohesion: 0.06
Nodes (15): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+7 more)

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (41): maneuvers_known_count(), D20Result, RollMode, Attack, test_los_nuevos_campos_de_attack_no_cambian_las_fichas_existentes(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), _completa() (+33 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (65): WarriorHealAction, SaveResult, _fijar_salvacion(), espia(), test_el_aura_del_mar_tira_salvacion_de_des_con_mitad(), _accion(), _decision(), espia() (+57 more)

### Community 109 - "apply_psi_warrior"
Cohesion: 0.19
Nodes (3): apply_psi_warrior(), PsiWarriorFeatures, test_apply_psi_warrior_sin_clase_guerrero_da_value_error()

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_regeneration.py"
Cohesion: 0.24
Nodes (13): abilities(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.09
Nodes (16): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte() (+8 more)

### Community 113 - "spells/__init__.py"
Cohesion: 0.12
Nodes (11): parse_spellcasting(), estadisticas_lanzador(), PCSpellcasting, Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio() (+3 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (19): _aliados_heridos(), apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia() (+11 more)

### Community 115 - "conditions.py"
Cohesion: 0.10
Nodes (11): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _dano_de_envenom(), end_turn(), _label(), _queda_accion() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (95): roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+87 more)

### Community 117 - "test_turn_resistance.py"
Cohesion: 0.36
Nodes (7): _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "test_inquisitive.py"
Cohesion: 0.16
Nodes (11): eye_for_weakness_dice(), apply_inquisitive(), _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_eye_for_weakness_solo_desde_nivel_17(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro() (+3 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+74 more)

### Community 121 - "ActionUsage"
Cohesion: 0.09
Nodes (24): _uso_de_entrada(), ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 122 - "furia_de"
Cohesion: 0.40
Nodes (6): barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar()

### Community 123 - "Condition"
Cohesion: 0.11
Nodes (41): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+33 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "test_traits.py"
Cohesion: 0.10
Nodes (27): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 126 - "apply_rune_knight"
Cohesion: 0.07
Nodes (26): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego() (+18 more)

### Community 127 - "lair_loader.py"
Cohesion: 0.29
Nodes (5): _check_fields(), _construir(), _error(), load_lair(), test_targeting_fuera_de_rango()

### Community 128 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (27): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+19 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.13
Nodes (19): _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "TurnResources"
Cohesion: 0.16
Nodes (12): build_spell_actions(), TurnResources, _contexto_de_reaccion(), trigger_reaction(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio() (+4 more)

### Community 132 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (26): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+18 more)

### Community 133 - "rage_damage"
Cohesion: 0.15
Nodes (10): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb() (+2 more)

### Community 135 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (26): ability_mod(), CombatantType, Attach, CallTheHuntBonus, BerserkerFeatures, SaveDamageOutcome, hooks(), Trait (+18 more)

### Community 136 - "ctx_fighter"
Cohesion: 0.20
Nodes (14): _save_fallada(), _saving_nueva(), _second_wind(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+6 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - ".execute"
Cohesion: 0.25
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 142 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 152 - "apply_assassin"
Cohesion: 0.06
Nodes (19): normalize_tool(), apply_assassin(), AssassinFeatures, InquisitiveFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+11 more)

### Community 170 - "AttackAction"
Cohesion: 0.08
Nodes (17): AttackAction, SaveAction, AreaSaveAction, SpellAttackAction, SpellFixedDamageAction, _accion_ataque(), _accion_condicion(), _accion_salvacion() (+9 more)

### Community 171 - "_fighter"
Cohesion: 0.12
Nodes (22): _action_surge(), _check_fallada(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+14 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Trait` connect `dnd_sim/__init__.py` to `DamageTransfer`, `test_relentless.py`, `test_ancestral_guardian.py`, `SamuraiFeatures`, `rogue/features.py`, `valid_targets`, `RuneKnightFeatures`, `rules/classes/__init__.py`, `apply_assassin`, `BeastFeatures`, `test_giant.py`, `FighterFeatures`, `.alive`, `test_sustituir_ataque.py`, `_ctx`, `BarbarianFeatures`, `WildHeartFeatures`, `loader.py`, `inflict_damage`, `ZealotFeatures`, `ArcaneArcherFeatures`, `.is_hostile_to`, `pick`, `WildMagicFeatures`, `BattleragerFeatures`, `apply_psi_warrior`, `test_world_tree.py`, `test_traits.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0782608695652174 - nodes in this community are weakly interconnected._
- **Why does `AttackRange` connect `AttackRange` to `helpers/__init__.py`, `test_berserker.py`, `test_storm_herald.py`, `test_wild_magic.py`, `rage_damage`, `dnd_sim/__init__.py`, `rogue/features.py`, `roll_modifiers.py`, `valid_targets`, `attack_roll`, `test_utility.py`, `test_samurai.py`, `test_conditions.py`, `RngExplota`, `BeastFeatures`, `main.py`, `test_giant.py`, `FighterFeatures`, `.alive`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `test_champion.py`, `test_sustituir_ataque.py`, `_ctx`, `test_rune_knight.py`, `BarbarianFeatures`, `WildHeartFeatures`, `apply_fighter`, `ctx_runas`, `attack_modifiers`, `inflict_damage`, `_marcado`, `legendary_parser.py`, `_ejecuta`, `ArcaneArcherFeatures`, `pick`, `Attack`, `test_zealot.py`, `BattleragerFeatures`, `test_world_tree.py`, `test_battle_master.py`, `Monster`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10810810810810811 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `helpers/__init__.py`, `test_berserker.py`, `test_storm_herald.py`, `AttackRange`, `test_ancestral_guardian.py`, `dnd_sim/__init__.py`, `roll_modifiers.py`, `rage_damage`, `test_spells.py`, `attack_roll`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_samurai.py`, `test_psi_warrior.py`, `apply_barbarian`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `test_proficiency.py`, `Abilities`, `test_mastery.py`, `AttackAction`, `_fighter`, `test_parry.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `_ctx`, `test_rune_knight.py`, `BarbarianFeatures`, `apply_fighter`, `test_extra_damage.py`, `loader.py`, `apply_class`, `test_superior_invisibility.py`, `attack_modifiers`, `inflict_damage`, `_parchea_ataque`, `_marcado`, `aplicar_lanzamiento`, `legendary_parser.py`, `_ejecuta`, `pick`, `test_azer.py`, `multiattack_parser.py`, `random`, `Combatant`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `Condition`, `test_traits.py`, `apply_rune_knight`, `lair_loader.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
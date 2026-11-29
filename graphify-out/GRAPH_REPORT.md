# Graph Report - DnDBalancer  (2026-11-29)

## Corpus Check
- 309 files · ~271,232 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5009 nodes · 18326 edges · 166 communities (122 shown, 44 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2227 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e51b1c50`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- dnd_sim/__init__.py
- spell_parser.py
- test_berserker.py
- test_storm_herald.py
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- CavalierMarkAttackAction
- test_assassin_primera_ronda.py
- test_spells.py
- BattleMasterFeatures
- test_battlerager.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- SpellcastingDef
- apply_rune_knight
- test_samurai.py
- test_races.py
- _revienta
- Any
- champion_crit_threshold
- apply_barbarian
- test_conditions.py
- Spellcasting
- test_attach.py
- test_cavalier.py
- test_death.py
- pj_con_espada
- fighter.py
- _ctx
- BeastFeatures
- main.py
- barbarian/__init__.py
- puntos.py
- run_combat
- legendary_parser.py
- Abilities
- load_monster
- test_mastery.py
- test_enlarge.py
- condition_parser.py
- RuneKnightFeatures
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- AncestralGuardianFeatures
- aplicar_lanzamiento
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- GiantFeatures
- test_beast.py
- load_class_spell_list
- apply_rogue
- test_champion.py
- pathlib
- ARCHITECTURE.md
- test_loader_actions.py
- AtaqueSustituido
- apply_condition
- test_rune_knight.py
- test_area.py
- test_lair.py
- ConditionInstance
- pick
- WildHeartFeatures
- test_fighter.py
- ctx_runas
- test_extra_damage.py
- test_relentless.py
- test_assassin_envenom.py
- apply_class
- test_superior_invisibility.py
- test_pack_tactics.py
- ActionType
- PsiBulwarkAction
- parse_escape
- test_backgrounds.py
- build_spell_actions
- contexto
- random
- loader.py
- SpellSlots
- json
- RuneInvokeAction
- test_psi_warrior.py
- MultiattackAction
- dorado.py
- combatant.py
- PlayerCharacter
- _de
- test_devious_strikes.py
- Any
- WildMagicFeatures
- multiattack_parser.py
- apply_eldritch_knight
- consumir_marcas
- estado.py
- StormHeraldFeatures
- _accion_ataque
- _mode_tag
- Attack
- test_zealot.py
- _mods_atacante
- psionic_dice_count
- DnD Sim
- test_traits.py
- inflict_damage
- __dir__
- test_world_tree.py
- Any
- AttackRange
- __getattr__
- test_multiattack.py
- _con_estilo
- Monster
- BerserkerFeatures
- Condition
- test_undead_fortitude.py
- roll_modifiers.py
- apply_fighter
- SaveDamage
- test_sneak_attack.py
- AGENTS.md — DnDBalancer / dnd_sim
- helpers/__init__.py
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngBajo
- _fighter
- verificar.py
- capas.py
- apply_assassin
- argparse
- attack_roll
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 264 edges
3. `Attack` - 260 edges
4. `Monster` - 247 edges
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

## Communities (166 total, 44 thin omitted)

### Community 0 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (39): normalize_tool(), sneak_attack_dice(), _add(), Attach, CallTheHuntBonus, SecondWindAction, FighterFeatures, ArcaneArcherFeatures (+31 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (46): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+38 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (34): apply_storm_herald(), StormAuraAction, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+26 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+24 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (36): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+28 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.18
Nodes (22): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+14 more)

### Community 8 - "test_assassin_primera_ronda.py"
Cohesion: 0.11
Nodes (25): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), _golpe_forzado(), _politica_simple() (+17 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "BattleMasterFeatures"
Cohesion: 0.08
Nodes (7): _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 11 - "test_battlerager.py"
Cohesion: 0.16
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), ctx_basico(), _mon() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.14
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (37): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+29 more)

### Community 16 - "SpellcastingDef"
Cohesion: 0.09
Nodes (15): spell_slots_for(), SpellcastingDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA, Grafo y verificacion (+7 more)

### Community 17 - "apply_rune_knight"
Cohesion: 0.09
Nodes (15): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_karg_runas_invalido_da_error() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "Any"
Cohesion: 0.11
Nodes (10): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _retribucion() (+2 more)

### Community 22 - "champion_crit_threshold"
Cohesion: 0.15
Nodes (4): champion_crit_threshold(), heroic_rally_amount(), test_el_rango_critico_de_champion_es_20_19_o_18_segun_el_nivel(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero()

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (53): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), _habilitar_armas_naturales(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+45 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.13
Nodes (35): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+27 more)

### Community 25 - "Spellcasting"
Cohesion: 0.13
Nodes (16): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _spell_data(), _spellcasting() (+8 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (88): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+80 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "pj_con_espada"
Cohesion: 0.26
Nodes (16): pj_con_espada(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+23 more)

### Community 31 - "_ctx"
Cohesion: 0.28
Nodes (15): WarriorHealAction, _accion(), test_divine_fury_no_paga_sin_furia(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores(), test_warrior_curacion_gasta_un_dado_y_suma_pv(), test_warrior_curacion_no_supera_el_maximo(), test_warrior_ejecucion_determinista_con_misma_semilla() (+7 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 34 - "barbarian/__init__.py"
Cohesion: 0.06
Nodes (18): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, NaturalWeapon, apply_giant(), MightyImpelAction, _giant() (+10 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.09
Nodes (26): run_combat(), _summarize_damage(), UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+18 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (18): parse_condition_effects(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision() (+10 more)

### Community 38 - "Abilities"
Cohesion: 0.13
Nodes (27): Abilities, begin_turn(), ctx_5(), _espada_fija(), pj_regeneracion(), test_dos_combates_seguidos_empiezan_sin_condiciones(), test_inmovilizado_da_desventaja_solo_en_des(), test_la_politica_no_se_invoca_para_un_incapacitado() (+19 more)

### Community 39 - "load_monster"
Cohesion: 0.06
Nodes (39): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+31 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (13): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+5 more)

### Community 43 - "RuneKnightFeatures"
Cohesion: 0.07
Nodes (7): DamageType, _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), RuneKnightFeatures, _notify_damage_taken(), Rune Knight (TCE)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (6): BarbarianFeatures, ExtendRageAction, _rasgo(), abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 48 - "aplicar_lanzamiento"
Cohesion: 0.12
Nodes (15): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso() (+7 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (32): FormOfTheBeast, save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data() (+24 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (46): ability_check(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake(), _data(), _duelo() (+38 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (60): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+52 more)

### Community 54 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 57 - "apply_rogue"
Cohesion: 0.11
Nodes (36): apply_rogue(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error(), _accion() (+28 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (45): apply_champion(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+37 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.26
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 63 - "AtaqueSustituido"
Cohesion: 0.21
Nodes (8): AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 64 - "apply_condition"
Cohesion: 0.10
Nodes (25): apply_condition(), ConditionAction, end_turn(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+17 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (35): _accion_storm(), _fuego(), _pick(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+27 more)

### Community 66 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (36): lair_phase(), LairAction, LegendaryState, _presupuesto(), MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+28 more)

### Community 68 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 69 - "pick"
Cohesion: 0.03
Nodes (44): pick(), combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), CombatResult, _EstadoCombate, _invoke_policy() (+36 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "test_fighter.py"
Cohesion: 0.11
Nodes (41): _mods(), _objetivo(), _pj_con_armas(), _save_fallada(), _saving_nueva(), _second_wind(), test_apply_class_reenvía_el_estilo_de_combate(), test_archery_no_aplica_a_otro_estilo() (+33 more)

### Community 72 - "ctx_runas"
Cohesion: 0.09
Nodes (28): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+20 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_relentless.py"
Cohesion: 0.09
Nodes (22): _build_traits(), _declara_uso(), _entradas(), parse_traits(), _usage(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad() (+14 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "apply_class"
Cohesion: 0.06
Nodes (40): apply_ancestral_guardian(), apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, CunningHideAction (+32 more)

### Community 77 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "ActionType"
Cohesion: 0.03
Nodes (40): log_line(), proficiency_bonus(), sample(), _apply_condition_riders(), ActionType, AttackAction, AttackEntry, CombatAction (+32 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 81 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 84 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 85 - "random"
Cohesion: 0.05
Nodes (39): ability_check_bonus(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones() (+31 more)

### Community 86 - "loader.py"
Cohesion: 0.09
Nodes (22): parse_attach_effects(), parse_range_type(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+14 more)

### Community 87 - "SpellSlots"
Cohesion: 0.16
Nodes (22): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+14 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "RuneInvokeAction"
Cohesion: 0.18
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 90 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (18): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+10 more)

### Community 91 - "MultiattackAction"
Cohesion: 0.22
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "combatant.py"
Cohesion: 0.12
Nodes (4): ability_mod(), CombatState, CombatantType, test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (28): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+20 more)

### Community 95 - "_de"
Cohesion: 0.07
Nodes (8): _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de(), ActionSurgeAction, _rasgo(), _rasgo()

### Community 96 - "test_devious_strikes.py"
Cohesion: 0.10
Nodes (28): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+20 more)

### Community 99 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 100 - "apply_eldritch_knight"
Cohesion: 0.11
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 101 - "consumir_marcas"
Cohesion: 0.33
Nodes (7): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador()

### Community 102 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 103 - "StormHeraldFeatures"
Cohesion: 0.11
Nodes (5): _aliados_en_aura(), _cd(), _en_aura(), _enemigos_en_aura(), StormHeraldFeatures

### Community 105 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (39): D20Result, RollMode, Attack, _build_pj(), test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+31 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (66): rage_damage(), apply_zealot(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, SaveResult, test_rage_damage_tabla_phb(), _decision() (+58 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.10
Nodes (27): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 112 - "inflict_damage"
Cohesion: 0.02
Nodes (60): Paquetes con fachada, roll_dice(), parse_damage_type(), _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+52 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (27): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+19 more)

### Community 115 - "Any"
Cohesion: 0.16
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 116 - "AttackRange"
Cohesion: 0.04
Nodes (115): maneuvers_known_count(), AttackRange, roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+107 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "_con_estilo"
Cohesion: 0.22
Nodes (16): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (69): TurnResources, Monster, CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+61 more)

### Community 123 - "Condition"
Cohesion: 0.13
Nodes (27): Condition, attack_modifiers(), _mods_objetivo(), test_el_enum_no_contiene_condiciones_excluidas(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos() (+19 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "roll_modifiers.py"
Cohesion: 0.04
Nodes (33): d20(), roll_d20(), _clean(), normalize_skill(), skill_ability(), _skill_name(), _trait_skills(), _avisar_fallo_prueba() (+25 more)

### Community 126 - "apply_fighter"
Cohesion: 0.06
Nodes (33): apply_fighter(), apply_arcane_archer(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_opciones_explicitas_valido() (+25 more)

### Community 127 - "SaveDamage"
Cohesion: 0.10
Nodes (12): is_area_action(), _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), build_save_action(), SaveAction (+4 more)

### Community 128 - "test_sneak_attack.py"
Cohesion: 0.17
Nodes (23): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+15 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "helpers/__init__.py"
Cohesion: 0.23
Nodes (9): barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+1 more)

### Community 138 - "_fighter"
Cohesion: 0.11
Nodes (22): _action_surge(), _check_fallada(), _fighter(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos() (+14 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 152 - "apply_assassin"
Cohesion: 0.10
Nodes (11): apply_assassin(), AssassinFeatures, _assassin(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_equivale_a_apply_class() (+3 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 177 - "attack_roll"
Cohesion: 0.09
Nodes (30): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+22 more)

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `dnd_sim/__init__.py`, `spell_parser.py`, `test_berserker.py`, `test_storm_herald.py`, `test_sneak_attack.py`, `_mon`, `test_assassin_primera_ronda.py`, `test_spells.py`, `BattleMasterFeatures`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_samurai.py`, `test_conditions.py`, `Spellcasting`, `test_attach.py`, `test_cavalier.py`, `barbarian/__init__.py`, `legendary_parser.py`, `Abilities`, `test_mastery.py`, `test_enlarge.py`, `condition_parser.py`, `RuneKnightFeatures`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `test_magic_resistance.py`, `attack_roll`, `test_checks_escapes.py`, `GiantFeatures`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `apply_condition`, `test_rune_knight.py`, `test_lair.py`, `ConditionInstance`, `pick`, `WildHeartFeatures`, `ctx_runas`, `test_assassin_envenom.py`, `apply_class`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `ActionType`, `PsiBulwarkAction`, `contexto`, `random`, `loader.py`, `SpellSlots`, `test_psi_warrior.py`, `combatant.py`, `PlayerCharacter`, `test_devious_strikes.py`, `StormHeraldFeatures`, `Attack`, `_mods_atacante`, `psionic_dice_count`, `test_traits.py`, `inflict_damage`, `test_world_tree.py`, `AttackRange`, `Monster`, `BerserkerFeatures`, `roll_modifiers.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `dnd_sim/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.018293369357199146 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `dnd_sim/__init__.py`, `test_berserker.py`, `test_storm_herald.py`, `helpers/__init__.py`, `_mon`, `test_ancestral_guardian.py`, `test_spells.py`, `_fighter`, `test_battlerager.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_samurai.py`, `_revienta`, `apply_barbarian`, `test_conditions.py`, `test_attach.py`, `test_cavalier.py`, `test_death.py`, `pj_con_espada`, `main.py`, `barbarian/__init__.py`, `legendary_parser.py`, `Abilities`, `load_monster`, `test_mastery.py`, `test_enlarge.py`, `RuneKnightFeatures`, `test_parry.py`, `aplicar_lanzamiento`, `attack_roll`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_rune_knight.py`, `pick`, `test_fighter.py`, `test_extra_damage.py`, `test_relentless.py`, `test_superior_invisibility.py`, `test_pack_tactics.py`, `ActionType`, `random`, `loader.py`, `test_psi_warrior.py`, `combatant.py`, `PlayerCharacter`, `multiattack_parser.py`, `_accion_ataque`, `psionic_dice_count`, `test_traits.py`, `inflict_damage`, `test_world_tree.py`, `AttackRange`, `Monster`, `apply_fighter`, `SaveDamage`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `dnd_sim/__init__.py` to `Any`, `BattleMasterFeatures`, `.on_rage_start`, `.on_rage_end`, `.reduce_damage_to_allies`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `.modify_attack_modifiers`, `.grant_save_modifiers`, `apply_assassin`, `.after_failed_save`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `BeastFeatures`, `.on_reduced_to_zero_hp`, `barbarian/__init__.py`, `.defensive_ac_bonus`, `.extra_actions`, `.defensa_ante_ataque`, `.grant_attack_modifiers`, `.after_damage_taken`, `.after_being_hit`, `.after_dealing_hit`, `.modify_incoming_damage`, `RuneKnightFeatures`, `.survives_at_zero_hp`, `BarbarianFeatures`, `AncestralGuardianFeatures`, `GiantFeatures`, `AtaqueSustituido`, `apply_condition`, `WildHeartFeatures`, `test_relentless.py`, `ActionType`, `WildMagicFeatures`, `StormHeraldFeatures`, `test_zealot.py`, `test_traits.py`, `inflict_damage`, `test_world_tree.py`, `BerserkerFeatures`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
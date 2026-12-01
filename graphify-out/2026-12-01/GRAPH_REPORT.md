# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 322 files · ~282,686 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5239 nodes · 19932 edges · 165 communities (129 shown, 36 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3088 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a1aa5fdb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- spell_parser.py
- AttackRange
- BattleMasterFeatures
- test_wild_magic.py
- _pj
- test_ancestral_guardian.py
- Any
- test_battlerager.py
- test_spells.py
- ActionSurgeAction
- Rune Knight (TCE)
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- SpellSlots
- _samurai
- test_races.py
- consumir_marcas
- test_inquisitive_fighting.py
- barbarian/__init__.py
- apply_barbarian
- TurnResources
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatAction
- fighter.py
- apply_rogue
- BeastFeatures
- main.py
- test_skills.py
- puntos.py
- PLAN OPTIMIZACIÓN
- attack_modifiers
- rules/classes/__init__.py
- caster.py
- test_mastery.py
- _revienta
- condition_parser.py
- combatant.py
- attack_roll
- TelekineticMasterAction
- ZealotFeatures
- test_assassin_primera_ronda.py
- _de
- test_magic_resistance.py
- apply_cavalier
- dorado_datos.py
- test_mastermind_misdirection.py
- _ctx
- test_enlarge.py
- apply_mastermind
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- MultiattackAction
- MastermindFeatures
- Condition
- SaveDamage
- test_lair.py
- run_combat
- apply_eldritch_knight
- RollMode
- apply_fighter
- test_rune_knight.py
- test_extra_damage.py
- test_magical.py
- test_assassin_envenom.py
- ConditionTracker
- AreaSaveAction
- combat/attack.py
- ActionType
- PsiBulwarkAction
- Regeneration
- test_backgrounds.py
- _marcado
- apply_condition
- _resolver_dano_y_efectos
- _ataque_carga
- test_cavalier.py
- attack_effects.py
- CunningHideAction
- test_sustituir_ataque.py
- capas.py
- Combatant
- parse_legendary
- Abilities
- DamageTransfer
- helpers/__init__.py
- dnd_sim/__init__.py
- BarbarianFeatures
- loader.py
- test_psi_warrior.py
- test_superior_invisibility.py
- pick
- _con_estilo
- _revienta
- test_undead_fortitude.py
- Attack
- test_zealot.py
- psionic_dice_count
- test_samurai.py
- DnD Sim
- Spellcasting
- _escudo_partida
- _condicion_posicional
- _mode_tag
- test_martial_advantage.py
- test_battle_master.py
- random
- test_arcane_archer.py
- ActionUsage
- multiattack_parser.py
- test_invisibility.py
- normalize_skill
- test_arquitectura.py
- AGENTS.md — DnDBalancer / dnd_sim
- build_spell_actions
- _trait
- test_cloud_rune_guards_sin_rng
- apply_class
- test_assassin_iniciativa.py
- verificar.py
- test_traits.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- test_inquisitive_eye_for_weakness.py
- argparse
- hooks
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 262 edges
5. `Monster` - 262 edges
6. `attack_roll()` - 222 edges
7. `apply_condition()` - 219 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 164 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (165 total, 36 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "BattleMasterFeatures"
Cohesion: 0.08
Nodes (7): _armas_propias(), BattleMasterRallyAction, FeintingAttackAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (37): SaveResult, falla(), espia(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_requiere_clase_barbara() (+29 more)

### Community 5 - "_pj"
Cohesion: 0.03
Nodes (146): ability_check_bonus(), apply_giant(), MightyImpelAction, apply_wild_heart(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+138 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.06
Nodes (29): AncestralGuardianFeatures, apply_ancestral_guardian(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, _ataque_fijo(), _danio_al_aliado() (+21 more)

### Community 7 - "Any"
Cohesion: 0.04
Nodes (28): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+20 more)

### Community 8 - "test_battlerager.py"
Cohesion: 0.15
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (42): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+34 more)

### Community 10 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 11 - "Rune Knight (TCE)"
Cohesion: 0.17
Nodes (6): CombatState, _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), Rune Knight (TCE), test_la_marca_de_enfeebling_mitiga_por_ronda()

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (32): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _def_mago_falso(), _get_spell_fixture(), _hechizo() (+24 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 17 - "SpellSlots"
Cohesion: 0.15
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 18 - "_samurai"
Cohesion: 0.15
Nodes (25): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+17 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "consumir_marcas"
Cohesion: 0.14
Nodes (19): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+11 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 22 - "barbarian/__init__.py"
Cohesion: 0.05
Nodes (12): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_storm_herald(), StormAuraAction (+4 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (59): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), SaveModifiers, _resultado() (+51 more)

### Community 24 - "TurnResources"
Cohesion: 0.15
Nodes (20): TurnResources, test_cola_baja_la_tasa_efectiva(), simular(), _arco(), _curving(), test_curving_can_use_requiere_bonus_libre(), test_curving_can_use_si_con_la_decision_si(), test_curving_decision_no_no_re_tira() (+12 more)

### Community 25 - "load_monster"
Cohesion: 0.12
Nodes (18): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+10 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "CombatAction"
Cohesion: 0.05
Nodes (26): actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), SaveAction (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "apply_rogue"
Cohesion: 0.09
Nodes (61): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+53 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_skills.py"
Cohesion: 0.04
Nodes (36): parse_escape(), _skills_for(), skill_check(), check_modifiers(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), _EspiaPrueba, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), _d20_fijo() (+28 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.16
Nodes (7): _hooks(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero(), lairs_dir(), PLAN OPTIMIZACIÓN

### Community 37 - "attack_modifiers"
Cohesion: 0.11
Nodes (23): attack_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+15 more)

### Community 38 - "rules/classes/__init__.py"
Cohesion: 0.04
Nodes (25): ClassDef, normalize_class_name(), register_class(), SubclassDef, RogueFeatures, apply_assassin(), AssassinFeatures, apply_inquisitive() (+17 more)

### Community 39 - "caster.py"
Cohesion: 0.13
Nodes (10): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (14): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+6 more)

### Community 43 - "combatant.py"
Cohesion: 0.04
Nodes (31): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy() (+23 more)

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (19): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.11
Nodes (20): psionic_die_sides(), TelekineticMasterAction, TelekineticMasterAttackAction, remove_condition(), Psi Warrior (PHB 2024), _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor() (+12 more)

### Community 46 - "ZealotFeatures"
Cohesion: 0.09
Nodes (8): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de(), test_apply_anade_trait_y_dos_acciones_bonus()

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 48 - "_de"
Cohesion: 0.04
Nodes (16): _armas_melee_de(), BerserkerFeatures, _aliados_heridos(), apply_world_tree(), _en_10_pies(), WorldTreeFeatures, _contexto(), _de() (+8 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (30): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+22 more)

### Community 50 - "apply_cavalier"
Cohesion: 0.12
Nodes (14): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+6 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.18
Nodes (18): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota(), _monstruo(), _preparar() (+10 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (63): WeaponAttackAction, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+55 more)

### Community 54 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 57 - "apply_mastermind"
Cohesion: 0.19
Nodes (15): normalize_tool(), apply_mastermind(), _nombres_acciones(), test_insightful_manipulator_es_dato_sin_efecto(), test_master_of_intrigue_es_dato_sin_efecto(), test_mastermind_activa_los_rasgos_por_nivel(), test_mastermind_anade_las_herramientas_de_master_of_intrigue(), test_mastermind_exige_la_clase_picaro() (+7 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (46): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+38 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.09
Nodes (8): load_class_spell_list(), MultiattackAction, _sustituir_ataque_por_hechizo(), _modificar_tirada(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "Condition"
Cohesion: 0.12
Nodes (23): Condition, _fuego(), _parchea_fuego(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca(), test_fire_rune_el_objetivo_muerto_limpia_la_marca() (+15 more)

### Community 66 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (35): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+27 more)

### Community 68 - "run_combat"
Cohesion: 0.26
Nodes (15): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+7 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 70 - "RollMode"
Cohesion: 0.31
Nodes (12): RollMode, _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo() (+4 more)

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (35): apply_fighter(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+27 more)

### Community 72 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (57): giants_might_uses(), runes_known_count(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm(), _EspiaSalvacion, _giant_pj() (+49 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_magical.py"
Cohesion: 0.16
Nodes (16): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico() (+8 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 77 - "AreaSaveAction"
Cohesion: 0.17
Nodes (6): _check_fields(), _construir(), _error(), AreaSaveAction, RepeatSave, test_la_resistencia_funciona_en_todas_las_rutas()

### Community 78 - "combat/attack.py"
Cohesion: 0.12
Nodes (13): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte(), _oportunidad_contra_bando(), _preparar_tirada() (+5 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (16): __dir__(), __getattr__(), DamageType, log_line(), sample(), ActionType, AttackEntry, asignar_maestrias() (+8 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.12
Nodes (17): bulwark_targets(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+9 more)

### Community 81 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 84 - "apply_condition"
Cohesion: 0.03
Nodes (147): has_escape_text(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), apply_condition() (+139 more)

### Community 85 - "_resolver_dano_y_efectos"
Cohesion: 0.21
Nodes (6): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _mode_tag()

### Community 86 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 87 - "test_cavalier.py"
Cohesion: 0.12
Nodes (29): _accion_marca(), _cargar_main(), _especial(), _parchea_ataque(), _parchea_warding(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla() (+21 more)

### Community 88 - "attack_effects.py"
Cohesion: 0.23
Nodes (5): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit()

### Community 89 - "CunningHideAction"
Cohesion: 0.22
Nodes (3): CunningHideAction, SteadyAimAction, _rasgo()

### Community 90 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "Combatant"
Cohesion: 0.12
Nodes (3): Combatant, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo()

### Community 93 - "parse_legendary"
Cohesion: 0.14
Nodes (8): _coste_y_nombre(), _motivo_omision(), parse_legendary(), _warn(), _build_legendary(), LegendaryAction, _legendaria(), test_el_coste_por_defecto_es_uno_y_el_nombre_queda_limpio()

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (33): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+25 more)

### Community 96 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (43): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+35 more)

### Community 97 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (27): ability_mod(), roll_d20(), proficiency_bonus(), Attach, _en_5_pies(), FighterFeatures, ArcaneArcherFeatures, CavalierFeatures (+19 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.06
Nodes (8): rage_damage(), BarbarianFeatures, ExtendRageAction, _rasgo(), GiantFeatures, _objetivos_impel(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (43): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de() (+35 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (18): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia() (+10 more)

### Community 101 - "test_superior_invisibility.py"
Cohesion: 0.11
Nodes (26): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+18 more)

### Community 102 - "pick"
Cohesion: 0.02
Nodes (49): roll_dice(), parse_damage_type(), pick(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura() (+41 more)

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "_revienta"
Cohesion: 0.20
Nodes (6): test_no_es_elegible_sin_nivel_sin_uso_sin_reaccion_sin_contexto(), _crear(), test_no_se_activa_si_la_accion_adicional_ya_gasto(), _revienta(), test_sin_la_subclase_los_ataques_no_consumen_rng_de_samurai(), test_sin_la_subclase_no_hay_ni_rasgo_ni_rng()

### Community 105 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.06
Nodes (48): D20Result, Attack, Monster, test_curving_no_marca_acierto_melee_sin_magia_o_antes_del_7(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_piercing_respeta_la_resistencia_al_perforante(), test_piercing_sin_elegibles_no_gasta_uso() (+40 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (64): WarriorHealAction, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma(), _guarda_con() (+56 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_samurai.py"
Cohesion: 0.13
Nodes (14): fighting_spirit_uses(), apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab() (+6 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.15
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.08
Nodes (22): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+14 more)

### Community 113 - "_condicion_posicional"
Cohesion: 0.33
Nodes (3): aliados_capaces(), _condicion_posicional(), 4. Convenciones del simulador

### Community 114 - "_mode_tag"
Cohesion: 0.40
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.05
Nodes (93): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda() (+85 more)

### Community 118 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 120 - "test_arcane_archer.py"
Cohesion: 0.06
Nodes (60): apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arquero(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter() (+52 more)

### Community 121 - "ActionUsage"
Cohesion: 0.09
Nodes (25): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+17 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "test_invisibility.py"
Cohesion: 0.11
Nodes (38): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+30 more)

### Community 127 - "normalize_skill"
Cohesion: 0.16
Nodes (5): _clean(), normalize_skill(), skill_ability(), skill_bonus(), _validar_habilidades()

### Community 129 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 136 - "_trait"
Cohesion: 0.10
Nodes (46): second_wind_uses(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+38 more)

### Community 138 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.15
Nodes (12): rune_uses(), _nube_partida(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe(), test_cloud_rune_guards_sin_rng() (+4 more)

### Community 139 - "apply_class"
Cohesion: 0.07
Nodes (37): apply_class(), _params_de(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+29 more)

### Community 140 - "test_assassin_iniciativa.py"
Cohesion: 0.39
Nodes (5): d20(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "test_traits.py"
Cohesion: 0.11
Nodes (24): pj_guerrero_sin_arma(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo() (+16 more)

### Community 147 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 150 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 175 - "hooks"
Cohesion: 0.14
Nodes (11): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+3 more)

## Knowledge Gaps
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `AttackRange`, `test_wild_magic.py`, `build_spell_actions`, `test_ancestral_guardian.py`, `test_battlerager.py`, `_trait`, `test_cloud_rune_guards_sin_rng`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `test_traits.py`, `_samurai`, `test_races.py`, `barbarian/__init__.py`, `apply_barbarian`, `TurnResources`, `test_attach.py`, `RngExplota`, `test_death.py`, `apply_rogue`, `test_skills.py`, `rules/classes/__init__.py`, `_revienta`, `combatant.py`, `attack_roll`, `TelekineticMasterAction`, `ZealotFeatures`, `_de`, `test_magic_resistance.py`, `apply_cavalier`, `test_mastermind_misdirection.py`, `_ctx`, `test_enlarge.py`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `run_combat`, `apply_eldritch_knight`, `RollMode`, `apply_fighter`, `test_rune_knight.py`, `test_extra_damage.py`, `test_magical.py`, `AreaSaveAction`, `PsiBulwarkAction`, `test_backgrounds.py`, `apply_condition`, `test_cavalier.py`, `test_sustituir_ataque.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `_con_estilo`, `_revienta`, `test_undead_fortitude.py`, `Attack`, `test_zealot.py`, `test_samurai.py`, `Spellcasting`, `_escudo_partida`, `test_martial_advantage.py`, `test_battle_master.py`, `random`, `test_arcane_archer.py`, `test_invisibility.py`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Attack` to `ARCHITECTURE.md`, `build_spell_actions`, `_pj`, `test_battlerager.py`, `_trait`, `test_cloud_rune_guards_sin_rng`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_traits.py`, `SpellSlots`, `_samurai`, `dorado.py`, `consumir_marcas`, `test_inquisitive_fighting.py`, `test_inquisitive_eye_for_weakness.py`, `TurnResources`, `load_monster`, `test_attach.py`, `RngExplota`, `test_death.py`, `apply_rogue`, `test_skills.py`, `attack_modifiers`, `test_mastery.py`, `_revienta`, `combatant.py`, `attack_roll`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `test_mastermind_misdirection.py`, `_ctx`, `test_enlarge.py`, `test_champion.py`, `Condition`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `test_rune_knight.py`, `test_magical.py`, `test_assassin_envenom.py`, `PsiBulwarkAction`, `_marcado`, `apply_condition`, `_ataque_carga`, `test_cavalier.py`, `test_sustituir_ataque.py`, `Combatant`, `Abilities`, `helpers/__init__.py`, `dnd_sim/__init__.py`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `test_undead_fortitude.py`, `psionic_dice_count`, `test_samurai.py`, `_escudo_partida`, `test_martial_advantage.py`, `test_battle_master.py`, `test_arcane_archer.py`, `test_invisibility.py`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `spell_parser.py`, `AttackRange`, `BattleMasterFeatures`, `_pj`, `test_ancestral_guardian.py`, `test_spells.py`, `test_cloud_rune_guards_sin_rng`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_traits.py`, `SpellSlots`, `_samurai`, `consumir_marcas`, `test_inquisitive_fighting.py`, `test_attach.py`, `CombatAction`, `apply_rogue`, `test_skills.py`, `attack_modifiers`, `rules/classes/__init__.py`, `test_mastery.py`, `condition_parser.py`, `combatant.py`, `attack_roll`, `TelekineticMasterAction`, `hooks`, `_de`, `test_magic_resistance.py`, `test_assassin_primera_ronda.py`, `_ctx`, `test_enlarge.py`, `test_champion.py`, `test_loader_actions.py`, `test_lair.py`, `RollMode`, `test_rune_knight.py`, `test_assassin_envenom.py`, `ConditionTracker`, `ActionType`, `_marcado`, `apply_condition`, `_ataque_carga`, `test_cavalier.py`, `CunningHideAction`, `Combatant`, `Abilities`, `helpers/__init__.py`, `dnd_sim/__init__.py`, `BarbarianFeatures`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `pick`, `_revienta`, `Attack`, `psionic_dice_count`, `test_samurai.py`, `Spellcasting`, `_escudo_partida`, `test_battle_master.py`, `test_arcane_archer.py`, `test_invisibility.py`, `normalize_skill`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
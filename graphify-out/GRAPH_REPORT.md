# Graph Report - DnDBalancer  (2026-11-29)

## Corpus Check
- 311 files · ~272,758 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5027 nodes · 18416 edges · 154 communities (133 shown, 21 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2239 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `de9e82f5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- dnd_sim/__init__.py
- spell_parser.py
- AttackRange
- test_storm_herald.py
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- rogue/features.py
- rogue.py
- test_spells.py
- Puntos de extensión de dnd_sim
- test_battlerager.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- _ctx
- TODO — DnDBalancer / dnd_sim
- RuneKnightFeatures
- test_samurai.py
- test_races.py
- _revienta
- load_monster
- .on_turn_start
- apply_barbarian
- test_conditions.py
- test_magical.py
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- pj_lair
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- run_combat
- parse_legendary
- .alive
- Abilities
- test_mastery.py
- test_enlarge.py
- condition_parser.py
- encounter.py
- test_parry.py
- test_psi_warrior.py
- BarbarianFeatures
- test_assassin_primera_ronda.py
- _ataque_carga
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- test_cavalier.py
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
- SaveDamage
- test_lair.py
- ConditionInstance
- StormHeraldFeatures
- WildHeartFeatures
- test_fighter.py
- ctx_runas
- test_extra_damage.py
- warnings
- test_assassin_envenom.py
- apply_class
- Condition
- attack_modifiers
- pick
- PsiBulwarkAction
- _parchea_ataque
- test_backgrounds.py
- _marcado
- caster.py
- random
- loader.py
- _hechizo
- json
- ZealotFeatures
- _RngFalla
- MultiattackAction
- dorado.py
- inflict_damage
- .is_hostile_to
- _de
- test_cunning_strike.py
- combat/__init__.py
- WildMagicFeatures
- multiattack_parser.py
- apply_eldritch_knight
- _commanda
- SpellSlots
- AncestralGuardianFeatures
- _cavalier
- saving_throw
- Attack
- test_zealot.py
- BattleragerFeatures
- psionic_dice_count
- DnD Sim
- test_regeneration.py
- combat/attack.py
- Spellcasting
- test_world_tree.py
- BerserkerFeatures
- test_battle_master.py
- save_modifiers
- test_multiattack.py
- parse_escape
- Monster
- test_usage.py
- helpers/__init__.py
- test_invisibility.py
- test_undead_fortitude.py
- roll_modifiers.py
- apply_fighter
- lair_loader.py
- test_sneak_attack.py
- UsageKind
- AGENTS.md — DnDBalancer / dnd_sim
- build_spell_actions
- test_assassin_death_strike.py
- roll_initiative
- Any
- Trait
- _rasgo
- TurnResources
- trigger_reaction
- classes/base.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- _RngBajo
- verificar.py
- capas.py
- .enfeeble_mitiga
- apply_assassin
- casting.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- FormOfTheBeast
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
- `Excepción única admitida` --references--> `Combatant`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/model/combatant.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (154 total, 21 thin omitted)

### Community 0 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (16): ability_mod(), DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), _condicion_posicional() (+8 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (48): AttackRange, RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx() (+40 more)

### Community 3 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (34): apply_storm_herald(), StormAuraAction, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+26 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+24 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (37): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.21
Nodes (20): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia(), test_desventaja_salvo_contra_el_marcador() (+12 more)

### Community 7 - "rogue/features.py"
Cohesion: 0.04
Nodes (15): sneak_attack_dice(), _clean(), normalize_skill(), asignar_maestrias(), CunningHideAction, SteadyAimAction, _elegir_expertise(), _es_arma_apta() (+7 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), test_dano_extra_de_assassinate_es_el_nivel(), test_cunning_strike_maximo_de_efectos_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.17
Nodes (39): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+31 more)

### Community 10 - "Puntos de extensión de dnd_sim"
Cohesion: 0.04
Nodes (11): _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, EldritchKnightFeatures, PsiWarriorFeatures (+3 more)

### Community 11 - "test_battlerager.py"
Cohesion: 0.15
Nodes (27): AttackModifiers, _mods_objetivo(), _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+19 more)

### Community 12 - "test_utility.py"
Cohesion: 0.17
Nodes (21): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+13 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+16 more)

### Community 15 - "_ctx"
Cohesion: 0.15
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.14
Nodes (13): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.05
Nodes (47): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, _capturador(), _contador_pick(), _enemigo(), _samurai() (+39 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "load_monster"
Cohesion: 0.09
Nodes (25): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+17 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.04
Nodes (64): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, apply_beast(), _habilitar_armas_naturales() (+56 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.11
Nodes (39): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+31 more)

### Community 25 - "test_magical.py"
Cohesion: 0.30
Nodes (9): AttackAction, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo(), test_un_cantrip_de_ataque_construye_un_ataque_magico() (+1 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.13
Nodes (17): living_teams(), _objetivo_enganche(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 29 - "CombatContext"
Cohesion: 0.09
Nodes (9): CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), SpellAction, SpellStateAction, apply_concentration(), _tiene_estado() (+1 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (32): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), giants_might_die_sides() (+24 more)

### Community 31 - "pj_lair"
Cohesion: 0.23
Nodes (14): pj_lair(), _dragon(), _orden_con(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida(), test_reproducibilidad_con_guarida() (+6 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.07
Nodes (17): apply_giant(), GiantFeatures, MightyImpelAction, _objetivos_impel(), _giant(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+9 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "run_combat"
Cohesion: 0.13
Nodes (15): run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+7 more)

### Community 37 - "parse_legendary"
Cohesion: 0.20
Nodes (5): _coste_y_nombre(), _motivo_omision(), parse_legendary(), _warn(), _build_legendary()

### Community 38 - ".alive"
Cohesion: 0.11
Nodes (7): _oportunidad_contra_bando(), _pasada(), _armas_melee_de(), CavalierFeatures, _avisar_ataque_especial_marca(), hay_utilitaria_accion(), Cavalier (XGE)

### Community 39 - "Abilities"
Cohesion: 0.07
Nodes (40): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+32 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "test_enlarge.py"
Cohesion: 0.22
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.07
Nodes (16): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+8 more)

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (11): d20(), roll_d20(), CombatResult, _resultado(), _run_combat(), _extract(), first_target_policy(), random_policy() (+3 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.07
Nodes (35): psionic_die_sides(), apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _guardado(), _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior() (+27 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (4): BarbarianFeatures, abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.16
Nodes (19): combat_finished(), _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno(), _golpe_forzado(), _politica_simple(), _preparar() (+11 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (51): ability_check(), EscapeCheck, begin_turn(), ctx_5(), pj_guerrero500(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), _ataque() (+43 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.12
Nodes (19): apply_cavalier(), CavalierMarkAttackAction, _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+11 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (59): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+51 more)

### Community 54 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 57 - "apply_rogue"
Cohesion: 0.11
Nodes (49): apply_rogue(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+41 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (46): apply_champion(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+38 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "ARCHITECTURE.md"
Cohesion: 0.08
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 64 - "apply_condition"
Cohesion: 0.11
Nodes (23): apply_condition(), ConditionAction, end_turn(), test_la_resistencia_funciona_en_todas_las_rutas(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats() (+15 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (61): _accion_storm(), _escudo_partida(), _fuego(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_fuego(), _d20() (+53 more)

### Community 66 - "SaveDamage"
Cohesion: 0.19
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+15 more)

### Community 67 - "test_lair.py"
Cohesion: 0.10
Nodes (19): _contexto_de(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), lairs_dir() (+11 more)

### Community 68 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 69 - "StormHeraldFeatures"
Cohesion: 0.14
Nodes (3): _aliados_en_aura(), _en_aura(), StormHeraldFeatures

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "test_fighter.py"
Cohesion: 0.07
Nodes (82): _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo(), _pj_con_armas() (+74 more)

### Community 72 - "ctx_runas"
Cohesion: 0.07
Nodes (39): giants_might_uses(), GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba() (+31 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "warnings"
Cohesion: 0.11
Nodes (12): _resistencia_legendaria(), _norm_name(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_state_action(), _declara_uso(), _usage(), parse_usage() (+4 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "apply_class"
Cohesion: 0.08
Nodes (33): apply_ancestral_guardian(), apply_battlerager(), _nuevo_ataque(), apply_class(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error() (+25 more)

### Community 77 - "Condition"
Cohesion: 0.24
Nodes (11): Condition, test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 78 - "attack_modifiers"
Cohesion: 0.30
Nodes (12): attack_modifiers(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo() (+4 more)

### Community 79 - "pick"
Cohesion: 0.04
Nodes (18): __dir__(), __getattr__(), DamageType, proficiency_bonus(), pick(), sample(), ActionType, AttackEntry (+10 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 84 - "caster.py"
Cohesion: 0.12
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 85 - "random"
Cohesion: 0.05
Nodes (39): ability_check_bonus(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones() (+31 more)

### Community 86 - "loader.py"
Cohesion: 0.06
Nodes (30): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _nombres_candidatas() (+22 more)

### Community 87 - "_hechizo"
Cohesion: 0.29
Nodes (17): construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+9 more)

### Community 88 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 89 - "ZealotFeatures"
Cohesion: 0.11
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 90 - "_RngFalla"
Cohesion: 0.14
Nodes (20): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+12 more)

### Community 91 - "MultiattackAction"
Cohesion: 0.25
Nodes (3): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.03
Nodes (38): Paquetes con fachada, CombatState, roll_dice(), parse_damage_type(), valid_targets(), _dano_extra_de_arma(), actor_is_alive(), CombatantType (+30 more)

### Community 94 - ".is_hostile_to"
Cohesion: 0.13
Nodes (4): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _aliados_heridos()

### Community 95 - "_de"
Cohesion: 0.13
Nodes (5): _rasgo(), _contexto(), _de(), ActionSurgeAction, _rasgo()

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.17
Nodes (15): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+7 more)

### Community 97 - "combat/__init__.py"
Cohesion: 0.20
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 99 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 100 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 101 - "_commanda"
Cohesion: 0.20
Nodes (16): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+8 more)

### Community 102 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 104 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 105 - "saving_throw"
Cohesion: 0.03
Nodes (50): log_line(), _apply_condition_riders(), _log_target(), _cd(), _dado_mar(), _enemigos_en_aura(), _escalado(), _bolstering() (+42 more)

### Community 106 - "Attack"
Cohesion: 0.11
Nodes (40): D20Result, RollMode, attack_roll(), Attack, test_cola_baja_la_tasa_efectiva(), simular(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+32 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (74): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _accion(), _decision(), espia(), _espiar_divine() (+66 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_regeneration.py"
Cohesion: 0.24
Nodes (13): _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 112 - "combat/attack.py"
Cohesion: 0.05
Nodes (37): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+29 more)

### Community 113 - "Spellcasting"
Cohesion: 0.18
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.05
Nodes (30): SpikedArmorAction, NaturalWeapon, apply_world_tree(), _en_10_pies(), WorldTreeFeatures, _decision(), _elige_candidato(), espia() (+22 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (71): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa() (+63 more)

### Community 117 - "save_modifiers"
Cohesion: 0.33
Nodes (8): save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 119 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (70): Monster, CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_arcane_shot_crea_usos_por_nivel() (+62 more)

### Community 121 - "test_usage.py"
Cohesion: 0.13
Nodes (13): _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga() (+5 more)

### Community 122 - "helpers/__init__.py"
Cohesion: 0.25
Nodes (8): barbaro(), ctx_semilla(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar(), _hacha()

### Community 123 - "test_invisibility.py"
Cohesion: 0.18
Nodes (23): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+15 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 125 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (41): skill_ability(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus(), skill_check() (+33 more)

### Community 126 - "apply_fighter"
Cohesion: 0.06
Nodes (37): apply_fighter(), apply_arcane_archer(), apply_rune_knight(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error() (+29 more)

### Community 127 - "lair_loader.py"
Cohesion: 0.29
Nodes (5): _check_fields(), _construir(), _error(), load_lair(), test_targeting_fuera_de_rango()

### Community 128 - "test_sneak_attack.py"
Cohesion: 0.15
Nodes (26): _prueba(), _sal(), _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja() (+18 more)

### Community 129 - "UsageKind"
Cohesion: 0.11
Nodes (20): _build_traits(), _entradas(), parse_traits(), UsageKind, test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos() (+12 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 132 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (26): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+18 more)

### Community 133 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 135 - "Trait"
Cohesion: 0.04
Nodes (5): Attach, CallTheHuntBonus, Trait, BloodFrenzy, test_hooks_solo_devuelve_los_que_sobrescriben_el_hook()

### Community 137 - "TurnResources"
Cohesion: 0.15
Nodes (8): TurnResources, test_feinting_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_precision_con_relevelless_no_gasta_el_dado(), test_rally_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_relentless_el_dado_es_siempre_d8(), test_relentless_tira_d8_sin_gastar_y_solo_una_vez_por_turno(), _RngNo, _RngSi

### Community 139 - "classes/base.py"
Cohesion: 0.15
Nodes (11): _invoke_policy(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_subclase_de_otra_clase_da_value_error(), _def_mago_falso(), _registrar_mago_falso() (+3 more)

### Community 140 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.47
Nodes (5): _guerrero(), _oleada(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_sin_hechizos_la_pasada_extra_de_oleada_no_cambia_nada()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 152 - "apply_assassin"
Cohesion: 0.09
Nodes (16): normalize_tool(), apply_assassin(), AssassinFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _con_assassin() (+8 more)

### Community 170 - "casting.py"
Cohesion: 0.08
Nodes (12): SaveAction, AreaSaveAction, HealAction, SpellAttackAction, SpellFixedDamageAction, _accion_ataque(), _accion_condicion(), _accion_salvacion() (+4 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `dnd_sim/__init__.py`, `spell_parser.py`, `AttackRange`, `test_storm_herald.py`, `test_assassin_death_strike.py`, `_mon`, `test_sneak_attack.py`, `rogue/features.py`, `test_spells.py`, `Puntos de extensión de dnd_sim`, `test_battlerager.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `_ctx`, `RuneKnightFeatures`, `test_samurai.py`, `test_conditions.py`, `test_attach.py`, `CombatContext`, `test_giant.py`, `.alive`, `Abilities`, `test_mastery.py`, `test_enlarge.py`, `condition_parser.py`, `test_parry.py`, `test_psi_warrior.py`, `BarbarianFeatures`, `test_assassin_primera_ronda.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `apply_condition`, `test_rune_knight.py`, `test_lair.py`, `ConditionInstance`, `StormHeraldFeatures`, `WildHeartFeatures`, `ctx_runas`, `warnings`, `test_assassin_envenom.py`, `attack_modifiers`, `pick`, `PsiBulwarkAction`, `_marcado`, `random`, `loader.py`, `_hechizo`, `_RngFalla`, `inflict_damage`, `test_cunning_strike.py`, `saving_throw`, `Attack`, `psionic_dice_count`, `combat/attack.py`, `Spellcasting`, `test_world_tree.py`, `BerserkerFeatures`, `test_battle_master.py`, `save_modifiers`, `Monster`, `test_invisibility.py`, `roll_modifiers.py`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `dnd_sim/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04182194616977226 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `dnd_sim/__init__.py`, `UsageKind`, `AttackRange`, `test_storm_herald.py`, `_mon`, `test_ancestral_guardian.py`, `TurnResources`, `test_spells.py`, `test_battlerager.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `_ctx`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_samurai.py`, `_revienta`, `apply_barbarian`, `test_conditions.py`, `test_magical.py`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `run_combat`, `parse_legendary`, `Abilities`, `test_mastery.py`, `test_enlarge.py`, `casting.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_parry.py`, `test_psi_warrior.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `AtaqueSustituido`, `apply_condition`, `test_rune_knight.py`, `test_fighter.py`, `test_extra_damage.py`, `apply_class`, `Condition`, `attack_modifiers`, `pick`, `_parchea_ataque`, `_marcado`, `random`, `loader.py`, `_RngFalla`, `inflict_damage`, `combat/__init__.py`, `multiattack_parser.py`, `_commanda`, `psionic_dice_count`, `test_regeneration.py`, `combat/attack.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `helpers/__init__.py`, `test_invisibility.py`, `roll_modifiers.py`, `apply_fighter`, `lair_loader.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0797872340425532 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `dnd_sim/__init__.py`, `test_sneak_attack.py`, `UsageKind`, `test_storm_herald.py`, `test_assassin_death_strike.py`, `_mon`, `roll_initiative`, `build_spell_actions`, `test_spells.py`, `test_battlerager.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `_ctx`, `._anadir_acciones_de_rasgos`, `test_samurai.py`, `_revienta`, `load_monster`, `test_conditions.py`, `test_magical.py`, `test_attach.py`, `RngExplota`, `test_death.py`, `run_combat`, `Abilities`, `test_mastery.py`, `test_enlarge.py`, `test_parry.py`, `test_psi_warrior.py`, `test_assassin_primera_ronda.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `ARCHITECTURE.md`, `AtaqueSustituido`, `apply_condition`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `test_fighter.py`, `ctx_runas`, `test_assassin_envenom.py`, `Condition`, `PsiBulwarkAction`, `_parchea_ataque`, `_marcado`, `random`, `loader.py`, `_hechizo`, `_RngFalla`, `inflict_damage`, `test_cunning_strike.py`, `combat/__init__.py`, `_commanda`, `Attack`, `psionic_dice_count`, `combat/attack.py`, `test_battle_master.py`, `helpers/__init__.py`, `test_invisibility.py`, `test_undead_fortitude.py`, `roll_modifiers.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
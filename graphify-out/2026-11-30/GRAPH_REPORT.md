# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 315 files · ~276,034 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5114 nodes · 19490 edges · 150 communities (132 shown, 18 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3047 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a856ccf5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- InquisitiveFeatures
- spell_parser.py
- AttackRange
- _mon
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- rogue/features.py
- combat/attack.py
- test_spells.py
- BattleMasterFeatures
- roll_modifiers.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- pick
- test_samurai.py
- test_races.py
- _bajo_golpe
- test_inquisitive_fighting.py
- test_condition_immunities.py
- apply_barbarian
- test_conditions.py
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- TurnResources
- fighter.py
- ctx_runas
- BarbarianFeatures
- main.py
- test_giant.py
- puntos.py
- parse_usage
- legendary_parser.py
- inflict_damage
- aplicar_lanzamiento
- test_mastery.py
- _revienta
- condition_parser.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- _RngFalla
- test_assassin_primera_ronda.py
- _ataque_carga
- test_magic_resistance.py
- _ctx
- dorado_datos.py
- test_cavalier.py
- test_beast.py
- _commanda
- apply_rogue
- test_champion.py
- pathlib
- Champion (PHB 2024)
- test_loader_actions.py
- test_sustituir_ataque.py
- contexto
- attack_roll
- SaveDamage
- test_lair.py
- AttackAction
- registrar_resistencia
- Any
- apply_fighter
- RollMode
- test_extra_damage.py
- helpers/__init__.py
- test_assassin_envenom.py
- pytest
- Abilities
- apply_arcane_archer
- dnd_sim/__init__.py
- test_psi_warrior.py
- _parchea_ataque
- test_backgrounds.py
- _marcado
- test_checks_escapes.py
- test_skills.py
- loader.py
- SpellSlots
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- ZealotFeatures
- apply_eldritch_knight
- capas.py
- json
- ArcaneArcherFeatures
- test_devious_strikes.py
- Any
- test_assassin_death_strike.py
- Regeneration
- MultiattackAction
- warnings
- psionic_dice_count
- random
- Combatant
- _con_estilo
- apply_cavalier
- WildMagicFeatures
- Attack
- test_zealot.py
- offense.py
- test_pack_tactics.py
- DnD Sim
- DamageTransfer
- apply_psi_warrior
- test_enlarge.py
- _pj
- barbarian/__init__.py
- test_battle_master.py
- estado.py
- runic_shield_uses
- race_parser.py
- Monster
- run_combat
- _parse_monster_attacks
- Condition
- test_undead_fortitude.py
- test_traits.py
- tactics.py
- lair_loader.py
- mapa.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- normalize_ability
- rage_damage
- AreaSaveAction
- Trait
- _trait
- test_arquitectura.py
- _de
- __dir__
- verificar.py
- __getattr__
- CombatState
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ctx_recursos
- medir.py
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 260 edges
5. `Monster` - 254 edges
6. `apply_condition()` - 219 edges
7. `attack_roll()` - 215 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 158 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (150 total, 18 thin omitted)

### Community 1 - "spell_parser.py"
Cohesion: 0.05
Nodes (39): Paquetes con fachada, _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+31 more)

### Community 2 - "AttackRange"
Cohesion: 0.12
Nodes (34): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "_mon"
Cohesion: 0.09
Nodes (41): _fijar_fallo_reaccion(), _fijar_salvacion(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_el_aura_del_desierto_escala_con_el_nivel() (+33 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+24 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.08
Nodes (37): apply_wild_heart(), WildHeartFeatures, _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.21
Nodes (20): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia(), test_desventaja_salvo_contra_el_marcador() (+12 more)

### Community 7 - "rogue/features.py"
Cohesion: 0.03
Nodes (25): normalize_tool(), sneak_attack_dice(), asignar_maestrias(), CunningHideAction, SteadyAimAction, _es_arma_apta(), _marca_permite_sneak(), _rasgo() (+17 more)

### Community 8 - "combat/attack.py"
Cohesion: 0.05
Nodes (35): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+27 more)

### Community 9 - "test_spells.py"
Cohesion: 0.12
Nodes (52): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), pj_guerrero100(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _desde_fixture(), _monstruo_lanzador() (+44 more)

### Community 10 - "BattleMasterFeatures"
Cohesion: 0.07
Nodes (9): _armas_propias(), _orden_tamano(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _orden_tamano() (+1 more)

### Community 11 - "roll_modifiers.py"
Cohesion: 0.07
Nodes (21): check_modifiers(), cobertura_bulwark_activa(), _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), modificar_salvacion() (+13 more)

### Community 12 - "test_utility.py"
Cohesion: 0.10
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.05
Nodes (75): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), legendary_phase(), pj_legendary() (+67 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (27): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), Hechizos de PJ (PHB 2024), _def_a5(), _get_spell_fixture() (+19 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _sustituir_ataque_por_hechizo(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.11
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: pendientes reales, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 17 - "pick"
Cohesion: 0.03
Nodes (21): pick(), _objetivo_enganche(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _aliados_en_aura(), _cd(), _dado_mar() (+13 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.14
Nodes (21): Race, load_race(), parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "_bajo_golpe"
Cohesion: 0.25
Nodes (17): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.10
Nodes (28): apply_inquisitive(), _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas() (+20 more)

### Community 22 - "test_condition_immunities.py"
Cohesion: 0.11
Nodes (14): _apply_condition_riders(), ConditionAction, ConditionEffect, RepeatSave, test_la_resistencia_funciona_en_todas_las_rutas(), _ghoul(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (54): rage_uses(), apply_barbarian(), ExtendRageAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+46 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.12
Nodes (37): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+29 more)

### Community 25 - "load_monster"
Cohesion: 0.05
Nodes (57): _armor_class_value(), load_monster(), PlayerCharacter, apply_damage_modifiers(), _is_petrified(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _ogre_data(), test_armor_class_as_list() (+49 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (17): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 29 - "TurnResources"
Cohesion: 0.06
Nodes (19): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), TurnResources, remove_invisibility_on_action(), HealAction (+11 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (30): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+22 more)

### Community 31 - "ctx_runas"
Cohesion: 0.10
Nodes (26): giants_might_uses(), GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _giant_pj(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba() (+18 more)

### Community 32 - "BarbarianFeatures"
Cohesion: 0.06
Nodes (4): BarbarianFeatures, BeastFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.06
Nodes (27): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+19 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "parse_usage"
Cohesion: 0.11
Nodes (14): _resistencia_legendaria(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso() (+6 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.11
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 38 - "inflict_damage"
Cohesion: 0.07
Nodes (14): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _mark_dead_if_down() (+6 more)

### Community 39 - "aplicar_lanzamiento"
Cohesion: 0.14
Nodes (14): SpellcastingDef, aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply() (+6 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (30): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), maestria_de(), _nombre(), resolver_maestria() (+22 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (13): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+5 more)

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (21): d20(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _resultado() (+13 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_RngFalla"
Cohesion: 0.15
Nodes (19): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+11 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.09
Nodes (26): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), unerring_eye_uses() (+18 more)

### Community 48 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (22): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan(), test_el_aliento_del_dragon_no_es_magico() (+14 more)

### Community 50 - "_ctx"
Cohesion: 0.07
Nodes (62): apply_condition(), end_turn(), EscapeCheck, _label(), begin_turn(), test_giant_stature_amplia_el_limite_de_agarrar(), _ctx(), ctx_5() (+54 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.21
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_cavalier.py"
Cohesion: 0.18
Nodes (12): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+4 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (90): WeaponAttackAction, apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, _accion_puas(), _ataque(), _barrer(), _bj() (+82 more)

### Community 54 - "_commanda"
Cohesion: 0.15
Nodes (19): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+11 more)

### Community 57 - "apply_rogue"
Cohesion: 0.10
Nodes (44): apply_rogue(), _validar_habilidades(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+36 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (43): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_atletismo_recibe_ventaja_para_el_champion() (+35 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "Champion (PHB 2024)"
Cohesion: 0.12
Nodes (3): _procesar_turnos_extra(), Champion (PHB 2024), Samurai (XGE)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 64 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 65 - "attack_roll"
Cohesion: 0.04
Nodes (86): rune_uses(), runes_known_count(), attack_roll(), apply_rune_knight(), AttackModifiers, _accion_storm(), _escudo_partida(), _fuego() (+78 more)

### Community 66 - "SaveDamage"
Cohesion: 0.21
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+15 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (34): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 68 - "AttackAction"
Cohesion: 0.25
Nodes (14): AttackAction, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 69 - "registrar_resistencia"
Cohesion: 0.10
Nodes (14): _log_target(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _evasion_de(), _inflict_for_save(), _mode_tag(), _outcome_tag() (+6 more)

### Community 71 - "apply_fighter"
Cohesion: 0.07
Nodes (39): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas(), _RngBajo, test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+31 more)

### Community 72 - "RollMode"
Cohesion: 0.12
Nodes (22): roll_d20(), RollMode, save_modifiers(), _con_resistencia_legendaria(), _resolve_mode_str(), saving_throw(), _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+14 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "helpers/__init__.py"
Cohesion: 0.19
Nodes (15): abilities(), ctx_semilla(), _espada_fija(), pj_guerrero_sin_armas(), pj_regeneracion(), _datos(), _espada(), _hobgoblin() (+7 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "pytest"
Cohesion: 0.23
Nodes (7): test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), test_inquisitive_exige_la_clase_picaro(), test_inquisitive_exige_nivel_3(), _registrar_subclase_falsa(), test_subclase_desconocida_se_rechaza_con_la_lista(), test_subclase_falsa_se_aplica_desde_nivel_3(), test_subclase_falsa_se_rechaza_por_debajo_de_nivel_3()

### Community 77 - "Abilities"
Cohesion: 0.12
Nodes (22): Abilities, parse_traits(), test_la_politica_no_se_invoca_para_un_incapacitado(), test_sin_condiciones_el_dano_no_cambia(), test_un_petrificado_resiste_y_el_log_lo_dice(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad() (+14 more)

### Community 78 - "apply_arcane_archer"
Cohesion: 0.11
Nodes (14): apply_arcane_archer(), CurvingShotAction, test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_opciones_explicitas_valido() (+6 more)

### Community 79 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (20): ability_mod(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), valid_targets() (+12 more)

### Community 80 - "test_psi_warrior.py"
Cohesion: 0.20
Nodes (13): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+5 more)

### Community 81 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (41): has_escape_text(), parse_escape(), _skills_for(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _queda_accion() (+33 more)

### Community 85 - "test_skills.py"
Cohesion: 0.05
Nodes (34): _clean(), normalize_skill(), skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check() (+26 more)

### Community 86 - "loader.py"
Cohesion: 0.10
Nodes (15): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), build_condition_action() (+7 more)

### Community 87 - "SpellSlots"
Cohesion: 0.13
Nodes (23): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles() (+15 more)

### Community 89 - "ZealotFeatures"
Cohesion: 0.11
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 90 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 93 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 94 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 95 - "Any"
Cohesion: 0.13
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto(), registrar_resistencia_legendaria()

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (28): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+20 more)

### Community 97 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 98 - "MultiattackAction"
Cohesion: 0.16
Nodes (5): load_class_spell_list(), MultiattackAction, Eldritch Knight (PHB 2024), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 99 - "warnings"
Cohesion: 0.11
Nodes (9): _build_traits(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+1 more)

### Community 100 - "psionic_dice_count"
Cohesion: 0.11
Nodes (14): psionic_dice_count(), _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+6 more)

### Community 101 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 102 - "Combatant"
Cohesion: 0.09
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+2 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 105 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.10
Nodes (33): D20Result, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido() (+25 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (64): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, falla(), espia(), _accion(), _decision() (+56 more)

### Community 108 - "offense.py"
Cohesion: 0.22
Nodes (3): aliados_capaces(), _condicion_posicional(), MartialAdvantage

### Community 109 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "DamageTransfer"
Cohesion: 0.26
Nodes (3): DamageTransfer, _empuna_arma_melee(), _ve_al_atacante()

### Community 112 - "apply_psi_warrior"
Cohesion: 0.18
Nodes (8): psionic_die_sides(), apply_psi_warrior(), Psi Warrior (PHB 2024), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 113 - "test_enlarge.py"
Cohesion: 0.24
Nodes (15): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_carga_su_enlarge_como_accion_de_estado(), test_el_estado_caduca_tras_10_rondas() (+7 more)

### Community 114 - "_pj"
Cohesion: 0.04
Nodes (77): apply_ancestral_guardian(), apply_world_tree(), WorldTreeFeatures, apply_class(), _params_de(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_nivel_2_da_value_error() (+69 more)

### Community 115 - "barbarian/__init__.py"
Cohesion: 0.08
Nodes (21): RageAction, apply_beast(), FormOfTheBeast, NaturalWeapon, apply_berserker(), BerserkerFeatures, IntimidatingPresenceAction, test_apply_beast_sin_clase_da_value_error() (+13 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (80): maneuvers_known_count(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa() (+72 more)

### Community 117 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 119 - "race_parser.py"
Cohesion: 0.20
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 120 - "Monster"
Cohesion: 0.07
Nodes (67): Monster, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+59 more)

### Community 121 - "run_combat"
Cohesion: 0.08
Nodes (26): _uso_de_entrada(), run_combat(), _summarize_damage(), ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom (+18 more)

### Community 122 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 123 - "Condition"
Cohesion: 0.11
Nodes (38): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+30 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "test_traits.py"
Cohesion: 0.11
Nodes (28): attack_modifiers(), BloodFrenzy, pj_guerrero_sin_arma(), test_esquivar_da_desventaja_ataques_y_ventaja_en_destreza(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba (+20 more)

### Community 126 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 127 - "lair_loader.py"
Cohesion: 0.43
Nodes (3): _check_fields(), _construir(), _error()

### Community 128 - "mapa.py"
Cohesion: 0.43
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 129 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 133 - "rage_damage"
Cohesion: 0.16
Nodes (9): _clamp(), extra_attacks_for(), rage_damage(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos() (+1 more)

### Community 135 - "Trait"
Cohesion: 0.02
Nodes (24): Attach, AncestralGuardianFeatures, CallTheHuntBonus, ClassDef, normalize_class_name(), register_class(), SubclassDef, FighterFeatures (+16 more)

### Community 136 - "_trait"
Cohesion: 0.13
Nodes (37): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2() (+29 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_de"
Cohesion: 0.04
Nodes (14): _rasgo(), BattleragerFeatures, _armas_melee_de(), _objetivos_impel(), apply_storm_herald(), StormAuraAction, _furia_de(), _contexto() (+6 more)

### Community 142 - "verificar.py"
Cohesion: 0.40
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 171 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 173 - "medir.py"
Cohesion: 0.39
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `spell_parser.py`, `AttackRange`, `_mon`, `test_wild_magic.py`, `rage_damage`, `test_ancestral_guardian.py`, `test_wild_heart.py`, `_trait`, `Trait`, `test_spells.py`, `roll_modifiers.py`, `test_utility.py`, `test_legendary.py`, `test_relentless.py`, `test_eldritch_knight.py`, `test_samurai.py`, `test_races.py`, `test_inquisitive_fighting.py`, `test_condition_immunities.py`, `apply_barbarian`, `test_conditions.py`, `load_monster`, `test_attach.py`, `RngExplota`, `test_death.py`, `TurnResources`, `ctx_runas`, `test_giant.py`, `_revienta`, `encounter.py`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `_ctx`, `test_cavalier.py`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `test_sustituir_ataque.py`, `attack_roll`, `SaveDamage`, `test_lair.py`, `AttackAction`, `apply_fighter`, `RollMode`, `test_extra_damage.py`, `helpers/__init__.py`, `Abilities`, `apply_arcane_archer`, `test_psi_warrior.py`, `test_backgrounds.py`, `test_checks_escapes.py`, `test_skills.py`, `apply_eldritch_knight`, `psionic_dice_count`, `random`, `_con_estilo`, `apply_cavalier`, `Attack`, `test_zealot.py`, `test_pack_tactics.py`, `apply_psi_warrior`, `test_enlarge.py`, `barbarian/__init__.py`, `test_battle_master.py`, `Monster`, `Condition`, `test_undead_fortitude.py`, `test_traits.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `InquisitiveFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.08866995073891626 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `InquisitiveFeatures`, `spell_parser.py`, `AttackRange`, `_mon`, `test_wild_heart.py`, `Trait`, `combat/attack.py`, `rogue/features.py`, `BattleMasterFeatures`, `_de`, `test_utility.py`, `roll_modifiers.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `pick`, `test_samurai.py`, `_bajo_golpe`, `test_inquisitive_fighting.py`, `test_condition_immunities.py`, `test_conditions.py`, `load_monster`, `test_attach.py`, `TurnResources`, `BarbarianFeatures`, `test_giant.py`, `inflict_damage`, `test_mastery.py`, `condition_parser.py`, `test_parry.py`, `TelekineticMasterAction`, `_RngFalla`, `test_assassin_primera_ronda.py`, `_ataque_carga`, `test_magic_resistance.py`, `_ctx`, `test_spells.py`, `test_cavalier.py`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `contexto`, `attack_roll`, `test_lair.py`, `AttackAction`, `registrar_resistencia`, `RollMode`, `test_assassin_envenom.py`, `Abilities`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `_marcado`, `test_checks_escapes.py`, `test_skills.py`, `loader.py`, `SpellSlots`, `ArcaneArcherFeatures`, `test_devious_strikes.py`, `test_assassin_death_strike.py`, `warnings`, `psionic_dice_count`, `Combatant`, `Attack`, `test_pack_tactics.py`, `DamageTransfer`, `test_enlarge.py`, `_pj`, `barbarian/__init__.py`, `test_battle_master.py`, `Monster`, `test_traits.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05213089802130898 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `spell_parser.py`, `AttackRange`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `_mon`, `rage_damage`, `test_ancestral_guardian.py`, `test_wild_heart.py`, `combat/attack.py`, `test_spells.py`, `roll_modifiers.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_samurai.py`, `_bajo_golpe`, `test_condition_immunities.py`, `apply_barbarian`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_death.py`, `main.py`, `test_giant.py`, `parse_usage`, `legendary_parser.py`, `aplicar_lanzamiento`, `test_mastery.py`, `_revienta`, `test_parry.py`, `_RngFalla`, `_ataque_carga`, `test_magic_resistance.py`, `test_cavalier.py`, `test_beast.py`, `_commanda`, `apply_rogue`, `test_champion.py`, `attack_roll`, `apply_fighter`, `test_extra_damage.py`, `helpers/__init__.py`, `Abilities`, `apply_arcane_archer`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `_parchea_ataque`, `_marcado`, `test_checks_escapes.py`, `loader.py`, `warnings`, `random`, `Combatant`, `test_pack_tactics.py`, `test_enlarge.py`, `_pj`, `barbarian/__init__.py`, `test_battle_master.py`, `Monster`, `_parse_monster_attacks`, `Condition`, `test_traits.py`, `lair_loader.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
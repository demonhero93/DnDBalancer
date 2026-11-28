# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 301 files · ~266,215 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4921 nodes · 17961 edges · 172 communities (130 shown, 42 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2206 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fad4bc78`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- test_berserker.py
- test_proficiency.py
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- CombatContext
- rogue.py
- test_spells.py
- ZealotFeatures
- test_skills.py
- test_utility.py
- test_legendary.py
- apply_battle_master
- test_eldritch_knight.py
- ctx_runas
- apply_condition
- RollMode
- test_races.py
- _revienta
- attack_roll
- combat/attack.py
- apply_barbarian
- _ctx
- RuneInvokeAction
- test_attach.py
- RngExplota
- test_death.py
- helpers/__init__.py
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- caster.py
- TurnResources
- test_mastery.py
- PlayerCharacter
- condition_parser.py
- pick
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- test_devious_strikes.py
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- test_beast.py
- BerserkerFeatures
- apply_rogue
- test_champion.py
- pathlib
- test_arquitectura.py
- test_loader_actions.py
- _marcado
- WorldTreeFeatures
- test_rune_knight.py
- test_area.py
- test_lair.py
- _de
- encounter.py
- WildHeartFeatures
- apply_fighter
- Spellcasting
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_class
- test_sneak_attack.py
- test_pack_tactics.py
- saving_throw
- PsiBulwarkAction
- test_backgrounds.py
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- test_martial_advantage.py
- extra_attacks_for
- loader.py
- test_hechizos_pj.py
- json
- multiattack_parser.py
- psionic_dice_count
- .execute
- dorado.py
- inflict_damage
- run_combat
- AttackRange
- test_cunning_strike.py
- rules/classes/__init__.py
- dnd_sim/__init__.py
- TODO — DnDBalancer / dnd_sim
- build_spell_actions
- test_sustituir_ataque.py
- MultiattackAction
- apply_beast
- Combatant
- load_class_spell_list
- Attack
- test_zealot.py
- SaveModifiers
- test_psi_warrior.py
- DnD Sim
- test_traits.py
- apply_psi_warrior
- Condition
- test_world_tree.py
- Any
- test_battle_master.py
- test_relentless.py
- test_multiattack.py
- ExtendRageAction
- Monster
- RogueFeatures
- load_monster
- test_undead_fortitude.py
- test_cavalier.py
- contexto
- warnings
- _cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- CombatState
- test_azer.py
- test_fighter.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- verificar.py
- capas.py
- ARCHITECTURE.md
- WildMagicFeatures
- argparse
- _RngFalla
- apply_rune_knight
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- ChampionFeatures
- _construir
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 262 edges
3. `Attack` - 260 edges
4. `Monster` - 243 edges
5. `attack_roll()` - 211 edges
6. `apply_condition()` - 206 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 153 edges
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
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (172 total, 42 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.03
Nodes (24): Attach, _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, DamageTransfer, _empuna_arma_melee(), Parry (+16 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "test_proficiency.py"
Cohesion: 0.09
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (28): _con_cola(), _con_efecto(), espia(), test_apply_class_registra_wild_magic(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto(), test_controlled_surge_elige_uno_de_los_dos_efectos() (+20 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (37): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+29 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "CombatContext"
Cohesion: 0.07
Nodes (17): CombatContext, _log(), AreaSaveAction, HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction, SpellFixedDamageAction (+9 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.17
Nodes (39): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+31 more)

### Community 10 - "ZealotFeatures"
Cohesion: 0.10
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 11 - "test_skills.py"
Cohesion: 0.07
Nodes (17): _clean(), normalize_skill(), skill_ability(), skill_bonus(), skill_check(), _validar_habilidades(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), ctx_skills() (+9 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (21): ConditionInstance, ConditionTracker, ataque_utilitario(), debe_usar_utilitaria(), test_giant_stature_amplia_el_limite_de_agarrar(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+13 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "apply_battle_master"
Cohesion: 0.08
Nodes (24): maneuvers_known_count(), apply_battle_master(), _bm(), _completa(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), _spy() (+16 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.10
Nodes (46): apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+38 more)

### Community 16 - "ctx_runas"
Cohesion: 0.09
Nodes (24): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+16 more)

### Community 17 - "apply_condition"
Cohesion: 0.06
Nodes (34): _apply_condition_riders(), apply_condition(), _as_condition(), _condicion_bloqueada(), ConditionAction, _contar(), end_turn(), _label() (+26 more)

### Community 18 - "RollMode"
Cohesion: 0.06
Nodes (46): RollMode, apply_samurai(), SamuraiFeatures, _capturador(), _contador_pick(), _enemigo(), _samurai(), _si() (+38 more)

### Community 19 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 21 - "attack_roll"
Cohesion: 0.11
Nodes (22): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+14 more)

### Community 22 - "combat/attack.py"
Cohesion: 0.05
Nodes (34): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+26 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.08
Nodes (43): apply_barbarian(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7(), test_apply_habilidad_fuera_de_lista_lanza_error(), test_apply_salvaciones_y_habilidades() (+35 more)

### Community 24 - "_ctx"
Cohesion: 0.08
Nodes (58): Abilities, resolve_attack_range(), test_giant_might_da_ventaja_solo_en_fuerza(), test_sin_subclase_cero_rng_en_invocacion_y_consultas(), test_un_rasgo_espia_de_prueba_confirma_la_consulta(), test_ventaja_y_desventaja_se_anulan_en_la_consulta_de_prueba(), _ctx(), _ataque() (+50 more)

### Community 25 - "RuneInvokeAction"
Cohesion: 0.16
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+7 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.16
Nodes (16): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+8 more)

### Community 29 - "helpers/__init__.py"
Cohesion: 0.22
Nodes (10): barbaro(), ctx_semilla(), _espada_fija(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+2 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (41): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), eldritch_knight_prepared() (+33 more)

### Community 31 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.07
Nodes (10): apply_giant(), GiantFeatures, MightyImpelAction, _objetivos_impel(), _giant(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+2 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.13
Nodes (15): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_media_de_turnos_hasta_recargar() (+7 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.11
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 38 - "caster.py"
Cohesion: 0.12
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 39 - "TurnResources"
Cohesion: 0.16
Nodes (12): SaveAction, TurnResources, _contexto_de_reaccion(), _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso() (+4 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "PlayerCharacter"
Cohesion: 0.09
Nodes (29): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+21 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (17): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+9 more)

### Community 43 - "pick"
Cohesion: 0.02
Nodes (23): pick(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures (+15 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (4): BarbarianFeatures, abilities(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.05
Nodes (73): has_escape_text(), parse_escape(), _skills_for(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+65 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (85): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+77 more)

### Community 57 - "apply_rogue"
Cohesion: 0.12
Nodes (30): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (38): apply_champion(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_atletismo_recibe_ventaja_para_el_champion() (+30 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - "WorldTreeFeatures"
Cohesion: 0.19
Nodes (3): _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (31): _fuego(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+23 more)

### Community 66 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (33): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+25 more)

### Community 68 - "_de"
Cohesion: 0.04
Nodes (16): _rasgo(), BattleragerFeatures, apply_storm_herald(), StormAuraAction, _furia_de(), _contexto(), _de(), ActionSurgeAction (+8 more)

### Community 69 - "encounter.py"
Cohesion: 0.12
Nodes (10): _invoke_policy(), _pasada(), _extract(), first_target_policy(), random_policy(), _agarrando(), _condiciones(), DodgeAction (+2 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.07
Nodes (27): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+19 more)

### Community 72 - "Spellcasting"
Cohesion: 0.14
Nodes (11): _parse_curacion(), parse_spellcasting(), _accion_ataque(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio() (+3 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.16
Nodes (16): _entradas(), parse_traits(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad() (+8 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "apply_class"
Cohesion: 0.09
Nodes (30): apply_battlerager(), _nuevo_ataque(), apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_giant(), test_arcane_archer_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master() (+22 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.35
Nodes (12): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+4 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "saving_throw"
Cohesion: 0.03
Nodes (33): Paquetes con fachada, __dir__(), __getattr__(), d20(), roll_d20(), roll_dice(), DamageType, proficiency_bonus() (+25 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (17): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (10): _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy() (+2 more)

### Community 84 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 85 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 86 - "loader.py"
Cohesion: 0.10
Nodes (15): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), build_condition_action() (+7 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (26): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+18 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.12
Nodes (8): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 90 - "psionic_dice_count"
Cohesion: 0.11
Nodes (14): psionic_dice_count(), _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+6 more)

### Community 91 - ".execute"
Cohesion: 0.25
Nodes (4): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome()

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "inflict_damage"
Cohesion: 0.05
Nodes (18): parse_damage_type(), _ctx_con_rng(), _CtxConRng, _otros_enemigos(), remove_conditions_ended_by_damage(), _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks() (+10 more)

### Community 94 - "run_combat"
Cohesion: 0.20
Nodes (12): run_combat(), _summarize_damage(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado() (+4 more)

### Community 95 - "AttackRange"
Cohesion: 0.06
Nodes (65): rage_damage(), AttackRange, test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_la_misma_semilla_elige_el_mismo_elemental(), test_nivel_3_no_recibe_elemental_cleaver_ni_mighty_impel() (+57 more)

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.18
Nodes (16): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+8 more)

### Community 97 - "rules/classes/__init__.py"
Cohesion: 0.12
Nodes (9): FormOfTheBeast, NaturalWeapon, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_una_clase_sin_lanzamiento_no_cambia_al_combatiente() (+1 more)

### Community 98 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (35): ability_mod(), log_line(), sample(), _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), AttackAction (+27 more)

### Community 99 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.11
Nodes (17): _sustituir_ataque(), _prueba(), _sal(), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+9 more)

### Community 103 - "apply_beast"
Cohesion: 0.29
Nodes (6): apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_un_pj_beast_nivel_5_no_supera_la_resistencia(), test_un_pj_beast_nivel_6_dana_completo_al_ghost()

### Community 104 - "Combatant"
Cohesion: 0.08
Nodes (13): resolve_roll_mode(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _luchar(), _procesar_turnos_extra(), _resultado(), _run_combat() (+5 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.08
Nodes (40): D20Result, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado() (+32 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (66): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _fijar_salvacion(), espia(), test_el_aura_del_mar_tira_salvacion_de_des_con_mitad(), test_el_dado_del_mar_sube_con_el_nivel() (+58 more)

### Community 108 - "SaveModifiers"
Cohesion: 0.29
Nodes (4): SaveModifiers, test_danger_sense_da_ventaja_en_salvaciones_de_des(), test_danger_sense_no_funciona_incapacitado(), test_indomitable_might_usa_el_valor_de_fue()

### Community 109 - "test_psi_warrior.py"
Cohesion: 0.22
Nodes (19): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+11 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.06
Nodes (41): attack_modifiers(), check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos() (+33 more)

### Community 112 - "apply_psi_warrior"
Cohesion: 0.40
Nodes (3): apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia()

### Community 113 - "Condition"
Cohesion: 0.10
Nodes (42): doblar_dados(), Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+34 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.09
Nodes (17): apply_world_tree(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+9 more)

### Community 115 - "Any"
Cohesion: 0.12
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto()

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (75): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _commanda(), _conoce_sweeping(), _d20_fijo() (+67 more)

### Community 117 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (85): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+77 more)

### Community 122 - "load_monster"
Cohesion: 0.09
Nodes (25): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+17 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.13
Nodes (17): apply_cavalier(), _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada(), test_born_to_the_saddle_es_dato_sin_efecto() (+9 more)

### Community 127 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 128 - "warnings"
Cohesion: 0.09
Nodes (16): _resistencia_legendaria(), _build_traits(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_condition_immunities(), _parse_damage_modifiers() (+8 more)

### Community 129 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 135 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 138 - "test_fighter.py"
Cohesion: 0.09
Nodes (66): _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo(), _RngSi (+58 more)

### Community 142 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 169 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (8): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 172 - "WildMagicFeatures"
Cohesion: 0.11
Nodes (8): apply_wild_magic(), _cd(), _en_30_pies(), _enemigos(), _sombra(), WildMagicFeatures, test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 174 - "_RngFalla"
Cohesion: 0.15
Nodes (19): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+11 more)

### Community 177 - "apply_rune_knight"
Cohesion: 0.07
Nodes (25): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego() (+17 more)

### Community 190 - "_construir"
Cohesion: 0.24
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

## Knowledge Gaps
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `warnings`, `spell_parser.py`, `test_berserker.py`, `Puntos de extensión de dnd_sim`, `test_wild_heart.py`, `CombatContext`, `test_spells.py`, `test_skills.py`, `test_utility.py`, `test_legendary.py`, `apply_battle_master`, `test_eldritch_knight.py`, `ctx_runas`, `apply_condition`, `RollMode`, `combat/attack.py`, `_ctx`, `test_attach.py`, `SpellSlots`, `test_giant.py`, `test_mastery.py`, `PlayerCharacter`, `condition_parser.py`, `pick`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_RngFalla`, `_ataque_carga`, `apply_rune_knight`, `test_checks_escapes.py`, `test_devious_strikes.py`, `test_magic_resistance.py`, `test_beast.py`, `BerserkerFeatures`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `WorldTreeFeatures`, `test_rune_knight.py`, `test_lair.py`, `_de`, `encounter.py`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `test_pack_tactics.py`, `saving_throw`, `PsiBulwarkAction`, `loader.py`, `test_hechizos_pj.py`, `psionic_dice_count`, `inflict_damage`, `AttackRange`, `test_cunning_strike.py`, `dnd_sim/__init__.py`, `Combatant`, `test_psi_warrior.py`, `test_traits.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `RogueFeatures`, `test_cavalier.py`, `contexto`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.028857381150959132 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `warnings`, `test_berserker.py`, `test_proficiency.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `CombatContext`, `test_azer.py`, `test_spells.py`, `test_fighter.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_utility.py`, `test_legendary.py`, `apply_battle_master`, `test_eldritch_knight.py`, `apply_condition`, `RollMode`, `attack_roll`, `combat/attack.py`, `apply_barbarian`, `_ctx`, `test_attach.py`, `test_death.py`, `helpers/__init__.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `TurnResources`, `test_mastery.py`, `PlayerCharacter`, `test_parry.py`, `_RngFalla`, `_ataque_carga`, `apply_rune_knight`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `apply_rogue`, `test_champion.py`, `_construir`, `_marcado`, `test_rune_knight.py`, `apply_fighter`, `Spellcasting`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `apply_class`, `test_pack_tactics.py`, `saving_throw`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `loader.py`, `test_hechizos_pj.py`, `multiattack_parser.py`, `AttackRange`, `rules/classes/__init__.py`, `dnd_sim/__init__.py`, `Combatant`, `test_psi_warrior.py`, `test_traits.py`, `Condition`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `load_monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08080808080808081 - nodes in this community are weakly interconnected._
- **Why does `_ctx()` connect `_ctx` to `test_berserker.py`, `test_wild_magic.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_el_gancho_after_failed_check_desde_ability_check_con_ctx`, `CombatContext`, `test_spells.py`, `test_fighter.py`, `test_azer.py`, `test_utility.py`, `test_eldritch_knight.py`, `ctx_runas`, `apply_condition`, `RollMode`, `attack_roll`, `apply_barbarian`, `RuneInvokeAction`, `test_attach.py`, `test_death.py`, `SpellSlots`, `test_mastery.py`, `test_parry.py`, `apply_rune_knight`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `test_area.py`, `test_lair.py`, `Spellcasting`, `test_extra_damage.py`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `test_pack_tactics.py`, `test_martial_advantage.py`, `AttackRange`, `apply_beast`, `Combatant`, `Attack`, `test_zealot.py`, `test_traits.py`, `Condition`, `test_world_tree.py`, `test_relentless.py`, `load_monster`, `test_undead_fortitude.py`, `contexto`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
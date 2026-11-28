# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 300 files · ~264,553 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4894 nodes · 17876 edges · 200 communities (143 shown, 57 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2203 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `47e97da2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- AttackRange
- test_proficiency.py
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- pick
- rogue.py
- test_spells.py
- ZealotFeatures
- test_skills.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- ctx_5
- _samurai
- test_races.py
- _parchea_campo
- attack_roll
- attack_damage.py
- apply_barbarian
- apply_condition
- parse_traits
- test_attach.py
- RngExplota
- test_death.py
- furia_de
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- aplicar_lanzamiento
- load_monster
- test_mastery.py
- simulate
- condition_parser.py
- StormHeraldFeatures
- test_parry.py
- test_psi_warrior.py
- BarbarianFeatures
- _ataque_carga
- test_battlerager.py
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- _ctx
- roll_modifiers.py
- apply_rogue
- test_champion.py
- pathlib
- test_arquitectura.py
- test_loader_actions.py
- _marcado
- combat/attack.py
- test_rune_knight.py
- SaveDamage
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
- dnd_sim/__init__.py
- PsiBulwarkAction
- apply_eldritch_knight
- test_backgrounds.py
- traits/__init__.py
- helpers/__init__.py
- .alive
- loader.py
- test_hechizos_pj.py
- json
- multiattack_parser.py
- _revienta
- saving_throw
- dorado.py
- ArcaneArcherFeatures
- run_combat
- _mon
- test_cunning_strike.py
- rules/classes/__init__.py
- rogue/features.py
- PJSpellAction
- build_spell_actions
- test_sustituir_ataque.py
- _con_estilo
- begin_turn
- Attack
- load_class_spell_list
- D20Result
- test_zealot.py
- test_samurai.py
- psionic_dice_count
- DnD Sim
- RollMode
- Any
- Condition
- test_world_tree.py
- Any
- _atacado
- inflict_damage
- test_multiattack.py
- RuneKnightFeatures
- Monster
- RogueFeatures
- test_loader.py
- Any
- test_undead_fortitude.py
- _champion
- test_cavalier.py
- contexto
- parse_usage
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- CavalierFeatures
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- TurnResources
- test_azer.py
- ctx_turno
- normalize_ability
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- SamuraiFeatures
- intentar_desenganche
- verificar.py
- capas.py
- roll_initiative
- hooks
- WildMagicFeatures
- argparse
- _ejecuta
- Rune Knight (TCE)
- _RngSiFalla
- runic_shield_uses
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- PLAN OPTIMIZACIÓN
- _revienta
- __dir__
- ActionSurgeAction
- .on_turn_start
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- consumir_marcas
- _parchea_d20
- ctx_recursos
- load_lair
- _RngSinLlamadas
- _eludir_ventaja
- test_ventaja_y_desventaja_de_iniciativa_se_anulan
- _queda_accion
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 261 edges
3. `Attack` - 260 edges
4. `Monster` - 239 edges
5. `attack_roll()` - 209 edges
6. `apply_condition()` - 206 edges
7. `AttackRange` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 149 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (200 total, 57 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.04
Nodes (14): CallTheHuntBonus, _armas_propias(), _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, PsiWarriorFeatures, _es_radiante() (+6 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.08
Nodes (46): AttackRange, apply_berserker(), _golpe_sin_armas(), _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "test_proficiency.py"
Cohesion: 0.10
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (30): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+22 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (36): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+28 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "pick"
Cohesion: 0.04
Nodes (34): pick(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque() (+26 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "ZealotFeatures"
Cohesion: 0.08
Nodes (7): RageAction, _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de()

### Community 11 - "test_skills.py"
Cohesion: 0.05
Nodes (24): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), _guia(), _resolve_mods(), skill_bonus(), skill_check() (+16 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (20): ConditionInstance, ConditionTracker, ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores() (+12 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.06
Nodes (51): maneuvers_known_count(), BattleMasterRallyAction, FeintingAttackAction, apply_battle_master(), test_decision_no_no_gasta_uso(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo() (+43 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "ctx_runas"
Cohesion: 0.08
Nodes (29): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+21 more)

### Community 17 - "ctx_5"
Cohesion: 0.23
Nodes (15): ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 18 - "_samurai"
Cohesion: 0.15
Nodes (25): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+17 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.17
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 21 - "attack_roll"
Cohesion: 0.09
Nodes (30): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+22 more)

### Community 22 - "attack_damage.py"
Cohesion: 0.10
Nodes (16): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+8 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (54): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+46 more)

### Community 24 - "apply_condition"
Cohesion: 0.07
Nodes (58): apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), resolve_attack_range(), _ataque(), _data() (+50 more)

### Community 25 - "parse_traits"
Cohesion: 0.14
Nodes (11): _build_traits(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+3 more)

### Community 26 - "test_attach.py"
Cohesion: 0.23
Nodes (25): ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega(), test_damage_transfer_no_aplica_sin_enganche() (+17 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "furia_de"
Cohesion: 0.40
Nodes (6): barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar()

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (28): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+20 more)

### Community 31 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (25): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+17 more)

### Community 34 - "test_giant.py"
Cohesion: 0.07
Nodes (20): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+12 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.10
Nodes (17): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+9 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (17): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+9 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.12
Nodes (15): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _oleada(), _registrar_mago_falso() (+7 more)

### Community 39 - "load_monster"
Cohesion: 0.10
Nodes (30): load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa(), _cache_data(), _spell_data() (+22 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.15
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+17 more)

### Community 41 - "simulate"
Cohesion: 0.16
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano() (+1 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (26): apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre() (+18 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 48 - "test_battlerager.py"
Cohesion: 0.15
Nodes (25): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+17 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (22): FormOfTheBeast, save_modifiers(), ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+14 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (47): ability_check(), attempt_escapes(), _contar(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake() (+39 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (59): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+51 more)

### Community 54 - "roll_modifiers.py"
Cohesion: 0.18
Nodes (4): fusionar_modo(), modificar_prueba(), modificar_salvacion(), _modificar_tirada()

### Community 57 - "apply_rogue"
Cohesion: 0.13
Nodes (29): apply_rogue(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+21 more)

### Community 59 - "test_champion.py"
Cohesion: 0.17
Nodes (15): apply_champion(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura(), test_heroic_rally_cura_si_esta_bloodied_con_al_menos_1_pg(), test_heroic_rally_no_cura_si_tiene_0_pg(), test_heroic_rally_recorta_la_curacion_a_los_pg_maximos() (+7 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - "combat/attack.py"
Cohesion: 0.10
Nodes (15): _actualizar_distancia(), _bonus_defensivo(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+7 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (59): rune_uses(), runes_known_count(), RuneInvokeAction, apply_rune_knight(), _accion_storm(), _fuego(), _invocada(), _parchea_fuego() (+51 more)

### Community 66 - "SaveDamage"
Cohesion: 0.09
Nodes (29): _check_fields(), _construir(), _error(), AreaSaveAction, AreaTargeting, select_area_targets(), IntimidatingPresenceAction, _default_targeting() (+21 more)

### Community 67 - "test_lair.py"
Cohesion: 0.13
Nodes (27): lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo(), _orden_con() (+19 more)

### Community 68 - "_de"
Cohesion: 0.06
Nodes (7): BattleragerFeatures, _armas_melee_de(), BerserkerFeatures, StormAuraAction, _contexto(), _de(), _rasgo()

### Community 69 - "encounter.py"
Cohesion: 0.07
Nodes (20): combat_finished(), living_teams(), _objetivo_enganche(), _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+12 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (32): apply_fighter(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+24 more)

### Community 72 - "Spellcasting"
Cohesion: 0.14
Nodes (12): Paquetes con fachada, parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+4 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.27
Nodes (10): remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 76 - "apply_class"
Cohesion: 0.11
Nodes (25): apply_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), test_apply_class_por_clave_aplica_zealot(), test_arcane_archer_requiere_nivel_3() (+17 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.35
Nodes (12): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+4 more)

### Community 78 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 79 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (29): ability_mod(), normalize_tool(), __getattr__(), d20(), roll_d20(), roll_dice(), DamageType, parse_damage_type() (+21 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (20): bulwark_targets(), psionic_die_sides(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+12 more)

### Community 81 - "apply_eldritch_knight"
Cohesion: 0.11
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "traits/__init__.py"
Cohesion: 0.06
Nodes (13): DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy, _condicion_posicional() (+5 more)

### Community 84 - "helpers/__init__.py"
Cohesion: 0.18
Nodes (14): abilities(), ctx_semilla(), _hacha(), pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio() (+6 more)

### Community 85 - ".alive"
Cohesion: 0.11
Nodes (3): _objetivos_impel(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 86 - "loader.py"
Cohesion: 0.11
Nodes (14): doblar_dados(), parse_attach_effects(), parse_range_type(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _norm_name(), _parse_monster_attacks() (+6 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+16 more)

### Community 88 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 90 - "_revienta"
Cohesion: 0.16
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 91 - "saving_throw"
Cohesion: 0.05
Nodes (31): _apply_condition_riders(), _log_target(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores() (+23 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 94 - "run_combat"
Cohesion: 0.13
Nodes (17): CombatResult, _resultado(), run_combat(), _run_combat(), _summarize_damage(), test_reproducibilidad_con_guarida(), combate(), _eventos() (+9 more)

### Community 95 - "_mon"
Cohesion: 0.08
Nodes (43): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion() (+35 more)

### Community 96 - "test_cunning_strike.py"
Cohesion: 0.18
Nodes (16): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+8 more)

### Community 97 - "rules/classes/__init__.py"
Cohesion: 0.17
Nodes (7): ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 98 - "rogue/features.py"
Cohesion: 0.04
Nodes (15): sample(), asignar_maestrias(), _es_aliado_vivo(), _orden_tamano(), _en_5_pies(), _es_aliado(), FighterFeatures, ChampionFeatures (+7 more)

### Community 99 - "PJSpellAction"
Cohesion: 0.14
Nodes (10): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.12
Nodes (16): _prueba(), _sal(), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+8 more)

### Community 102 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 103 - "begin_turn"
Cohesion: 0.19
Nodes (16): begin_turn(), _espada_fija(), pj_regeneracion(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+8 more)

### Community 104 - "Attack"
Cohesion: 0.08
Nodes (37): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Abilities (+29 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "D20Result"
Cohesion: 0.09
Nodes (27): D20Result, AtaqueSustituido, Arcane Archer (XGE), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+19 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.08
Nodes (46): _decision(), espia(), _fallos(), _forma(), _guarda_con(), stub(), _presencia(), test_after_failed_save_sin_zealot_devuelve_el_mismo_resultado() (+38 more)

### Community 108 - "test_samurai.py"
Cohesion: 0.16
Nodes (11): apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab(), test_el_idioma_alternativo_del_bonus_proficiency_es_dato_sin_efecto() (+3 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.20
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "RollMode"
Cohesion: 0.09
Nodes (31): RollMode, resolve_roll_mode(), _avisar_ganchos_de_turno(), check_modifiers(), _condiciones(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee() (+23 more)

### Community 113 - "Condition"
Cohesion: 0.10
Nodes (43): Condition, attack_modifiers(), _mods_objetivo(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar() (+35 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.05
Nodes (31): apply_battlerager(), SpikedArmorAction, NaturalWeapon, _aliados_heridos(), apply_world_tree(), _en_10_pies(), WorldTreeFeatures, _decision() (+23 more)

### Community 115 - "Any"
Cohesion: 0.13
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto(), registrar_resistencia_legendaria()

### Community 116 - "_atacado"
Cohesion: 0.09
Nodes (44): _accion_feinting(), _atacado(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _parry(), _ripostea_directa(), _RngIdx (+36 more)

### Community 117 - "inflict_damage"
Cohesion: 0.15
Nodes (16): _absorber_pv_temporales(), inflict_damage(), _mark_dead_if_down(), _notify_damage_dealt(), _notify_damage_taken(), test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), test_inflict_damage_registra_la_bandera_magical(), _datos() (+8 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (68): Monster, apply_arcane_archer(), _arquero(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia() (+60 more)

### Community 122 - "test_loader.py"
Cohesion: 0.16
Nodes (11): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+3 more)

### Community 123 - "Any"
Cohesion: 0.15
Nodes (9): evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_rasgos(), umbral_critico(), test_el_umbral_del_rasgo_es_19_o_18_y_20_para_hechizos() (+1 more)

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "_champion"
Cohesion: 0.15
Nodes (16): _champion(), _fighter(), test_atletismo_recibe_ventaja_para_el_champion(), test_defense_como_primero_no_duplica_la_ca(), test_el_segundo_estilo_difiere_del_primero_y_esta_en_el_pool(), test_kwarg_estilo_inventado_da_value_error(), test_kwarg_explicito_de_estilo_adicional_valido(), test_kwarg_que_repite_el_primero_da_value_error() (+8 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 127 - "contexto"
Cohesion: 0.29
Nodes (18): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+10 more)

### Community 128 - "parse_usage"
Cohesion: 0.13
Nodes (12): _resistencia_legendaria(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso(), _usage() (+4 more)

### Community 129 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 134 - "TurnResources"
Cohesion: 0.12
Nodes (17): CombatState, TurnResources, CurvingShotAction, _arco(), _curving(), test_curving_can_use_requiere_bonus_libre(), test_curving_can_use_si_con_la_decision_si(), test_curving_decision_no_no_re_tira() (+9 more)

### Community 135 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 136 - "ctx_turno"
Cohesion: 0.21
Nodes (18): apply_zealot(), WarriorHealAction, _accion(), test_apply_anade_trait_y_dos_acciones_bonus(), test_apply_requiere_clase_barbara(), test_divine_fury_no_paga_sin_furia(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores() (+10 more)

### Community 138 - "_trait"
Cohesion: 0.11
Nodes (41): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+33 more)

### Community 141 - "intentar_desenganche"
Cohesion: 0.19
Nodes (5): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por()

### Community 142 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 170 - "roll_initiative"
Cohesion: 0.24
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 171 - "hooks"
Cohesion: 0.14
Nodes (9): _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_sin_subclase_no_hay_hooks_de_furia(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), test_el_hook_after_failed_save_esta_registrado() (+1 more)

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 174 - "_ejecuta"
Cohesion: 0.23
Nodes (12): _ejecuta(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez(), test_goading_attack_marca_al_objetivo_si_falla_la_salvacion(), test_goading_attack_no_marca_si_pasa_la_salvacion(), test_menacing_attack_asusta_si_falla_la_salvacion_de_sabiduria(), test_menacing_attack_no_asusta_si_pasa_la_salvacion() (+4 more)

### Community 180 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.16
Nodes (7): _hooks(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero(), lairs_dir(), PLAN OPTIMIZACIÓN

### Community 181 - "_revienta"
Cohesion: 0.20
Nodes (6): test_no_es_elegible_sin_nivel_sin_uso_sin_reaccion_sin_contexto(), _crear(), test_no_se_activa_si_la_accion_adicional_ya_gasto(), _revienta(), test_sin_la_subclase_los_ataques_no_consumen_rng_de_samurai(), test_sin_la_subclase_no_hay_ni_rasgo_ni_rng()

### Community 183 - "ActionSurgeAction"
Cohesion: 0.22
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 186 - "test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor"
Cohesion: 0.25
Nodes (4): test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor(), test_la_iniciativa_tira_dos_d20_y_toma_el_mayor_solo_para_el_champion(), test_los_dados_del_critico_se_doblan_con_el_rango_ampliado(), espia()

### Community 187 - "consumir_marcas"
Cohesion: 0.38
Nodes (5): consumir_marcas(), _mods(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada()

### Community 188 - "_parchea_d20"
Cohesion: 0.29
Nodes (7): _parchea_d20(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_el_critico_con_19_impacta_aunque_no_alcance_la_ca(), test_el_rango_ampliado_a_18_solo_funciona_desde_el_nivel_15(), test_el_un_natural_sigue_fallen_do_para_un_champion(), test_un_no_champion_con_19_falla_contra_la_misma_ca(), test_warding_no_convierte_en_fallo_un_critico_por_rango_ampliado()

### Community 189 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 190 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

## Knowledge Gaps
- **57 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `Puntos de extensión de dnd_sim`, `spell_parser.py`, `AttackRange`, `CavalierFeatures`, `test_wild_heart.py`, `pick`, `test_spells.py`, `test_skills.py`, `SamuraiFeatures`, `intentar_desenganche`, `test_utility.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `ctx_runas`, `_samurai`, `test_legendary.py`, `ctx_5`, `attack_roll`, `attack_damage.py`, `apply_condition`, `test_attach.py`, `SpellSlots`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `condition_parser.py`, `StormHeraldFeatures`, `test_parry.py`, `test_psi_warrior.py`, `BarbarianFeatures`, `_ejecuta`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `_ctx`, `roll_modifiers.py`, `_revienta`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `_marcado`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `_de`, `encounter.py`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `test_pack_tactics.py`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `traits/__init__.py`, `.alive`, `loader.py`, `test_hechizos_pj.py`, `_revienta`, `ArcaneArcherFeatures`, `_mon`, `test_cunning_strike.py`, `rogue/features.py`, `begin_turn`, `Attack`, `D20Result`, `test_samurai.py`, `psionic_dice_count`, `RollMode`, `test_world_tree.py`, `RuneKnightFeatures`, `Monster`, `RogueFeatures`, `Any`, `_champion`, `test_cavalier.py`, `contexto`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.039873417721518985 - nodes in this community are weakly interconnected._
- **Why does `AttackRange` connect `AttackRange` to `Puntos de extensión de dnd_sim`, `CavalierFeatures`, `test_wild_heart.py`, `test_wild_magic.py`, `TurnResources`, `ctx_turno`, `test_utility.py`, `test_battle_master.py`, `ctx_runas`, `attack_roll`, `attack_damage.py`, `apply_barbarian`, `apply_condition`, `RngExplota`, `BeastFeatures`, `main.py`, `test_giant.py`, `BarbarianFeatures`, `_ejecuta`, `test_battlerager.py`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `roll_modifiers.py`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `_de`, `encounter.py`, `WildHeartFeatures`, `apply_fighter`, `dnd_sim/__init__.py`, `helpers/__init__.py`, `loader.py`, `ArcaneArcherFeatures`, `_mon`, `rogue/features.py`, `test_sustituir_ataque.py`, `Attack`, `D20Result`, `test_zealot.py`, `test_samurai.py`, `Condition`, `test_world_tree.py`, `_atacado`, `Monster`, `RogueFeatures`, `_champion`, `test_cavalier.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 179 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 179 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_proficiency.py`, `TurnResources`, `test_azer.py`, `test_spells.py`, `_trait`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `ctx_runas`, `ctx_5`, `_samurai`, `_parchea_campo`, `attack_roll`, `attack_damage.py`, `apply_condition`, `parse_traits`, `test_attach.py`, `RngExplota`, `test_death.py`, `SpellSlots`, `load_monster`, `test_mastery.py`, `roll_initiative`, `test_parry.py`, `test_psi_warrior.py`, `_ataque_carga`, `test_battlerager.py`, `test_magic_resistance.py`, `test_checks_escapes.py`, `_ctx`, `apply_rogue`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `consumir_marcas`, `test_champion.py`, `_parchea_d20`, `_marcado`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `test_superior_invisibility.py`, `_parchea_ataque`, `test_sneak_attack.py`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `helpers/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `_revienta`, `_mon`, `test_cunning_strike.py`, `build_spell_actions`, `test_sustituir_ataque.py`, `begin_turn`, `Attack`, `D20Result`, `test_samurai.py`, `psionic_dice_count`, `RollMode`, `Condition`, `_atacado`, `inflict_damage`, `test_undead_fortitude.py`, `_champion`, `test_cavalier.py`, `contexto`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
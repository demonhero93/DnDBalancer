# Graph Report - DnDBalancer  (2026-11-28)

## Corpus Check
- 299 files · ~263,498 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4870 nodes · 17787 edges · 186 communities (134 shown, 52 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2198 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b9c6eaf6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pick
- spell_parser.py
- test_berserker.py
- test_proficiency.py
- test_wild_magic.py
- test_wild_heart.py
- test_ancestral_guardian.py
- Combatant
- rogue.py
- test_spells.py
- _de
- test_skills.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- apply_condition
- test_samurai.py
- test_races.py
- _revienta
- attack_roll
- combat/attack.py
- apply_barbarian
- test_conditions.py
- parse_traits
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
- aplicar_lanzamiento
- test_magical.py
- test_mastery.py
- simulate
- condition_parser.py
- saving_throw
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- test_battlerager.py
- test_magic_resistance.py
- test_checks_escapes.py
- dorado_datos.py
- random
- test_beast.py
- roll_modifiers.py
- apply_rogue
- Attack
- pathlib
- Arquitectura de `dnd_sim`
- test_loader_actions.py
- _marcado
- .is_hostile_to
- test_rune_knight.py
- test_area.py
- test_lair.py
- dnd_sim/__init__.py
- test_enlarge.py
- WildHeartFeatures
- apply_fighter
- Spellcasting
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- apply_rune_knight
- test_sneak_attack.py
- RollMode
- ActionType
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- traits/__init__.py
- test_martial_advantage.py
- legendary_phase
- loader.py
- preparar_hechizos
- json
- multiattack_parser.py
- test_psi_warrior.py
- inflict_damage
- dorado.py
- test_hechizos_pj.py
- ConditionTracker
- AttackRange
- checks.py
- normalize_skill
- rogue/__init__.py
- PJSpellAction
- build_spell_actions
- AtaqueSustituido
- BerserkerFeatures
- begin_turn
- PlayerCharacter
- load_class_spell_list
- D20Result
- test_zealot.py
- pj
- psionic_dice_count
- DnD Sim
- test_traits.py
- PsiWarriorFeatures
- Condition
- apply_class
- race_parser.py
- _atacado
- test_relentless.py
- run_combat
- Any
- Monster
- RogueFeatures
- load_monster
- test_cunning_action.py
- test_undead_fortitude.py
- mastery.py
- test_cavalier.py
- contexto
- warnings
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- pj_lanzador
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- CombatState
- test_azer.py
- _ctx
- normalize_ability
- test_fighter.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- SamuraiFeatures
- RuneKnightFeatures
- verificar.py
- capas.py
- roll_initiative
- _efectos_de_impacto
- estado.py
- argparse
- medir.py
- TurnResources
- _RngSiFalla
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- PLAN OPTIMIZACIÓN
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Attack` - 260 edges
3. `Condition` - 260 edges
4. `Monster` - 235 edges
5. `attack_roll()` - 209 edges
6. `AttackRange` - 204 edges
7. `apply_condition()` - 204 edges
8. `apply_fighter()` - 167 edges
9. `pick()` - 148 edges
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

## Communities (186 total, 52 thin omitted)

### Community 0 - "pick"
Cohesion: 0.04
Nodes (14): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, BattleMasterRallyAction, _aliados(), _aliados_elegibles() (+6 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "test_proficiency.py"
Cohesion: 0.11
Nodes (9): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda(), test_to_hit_sin_competencia() (+1 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (29): _con_cola(), _con_efecto(), espia(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto(), test_controlled_surge_elige_uno_de_los_dos_efectos() (+21 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (34): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+26 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "Combatant"
Cohesion: 0.04
Nodes (37): combat_finished(), living_teams(), _objetivo_enganche(), valid_targets(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy() (+29 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "_de"
Cohesion: 0.05
Nodes (17): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, _furia_de(), _contexto() (+9 more)

### Community 11 - "test_skills.py"
Cohesion: 0.08
Nodes (15): has_escape_text(), parse_escape(), _skills_for(), skill_bonus(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad() (+7 more)

### Community 12 - "test_utility.py"
Cohesion: 0.12
Nodes (26): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), ctx_basico() (+18 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (28): LegendaryAction, _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+20 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.05
Nodes (76): apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda(), _completa() (+68 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (42): _ek(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador() (+34 more)

### Community 16 - "ctx_runas"
Cohesion: 0.11
Nodes (22): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+14 more)

### Community 17 - "apply_condition"
Cohesion: 0.09
Nodes (38): Abilities, apply_condition(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+30 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.14
Nodes (21): Race, load_race(), parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - "attack_roll"
Cohesion: 0.11
Nodes (21): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+13 more)

### Community 22 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+9 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (56): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+48 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.13
Nodes (34): _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+26 more)

### Community 25 - "parse_traits"
Cohesion: 0.11
Nodes (13): _build_traits(), _declara_uso(), _entradas(), parse_traits(), _usage(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad() (+5 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "helpers/__init__.py"
Cohesion: 0.25
Nodes (9): barbaro(), ctx_semilla(), _espada(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+1 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (37): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), eldritch_knight_prepared() (+29 more)

### Community 31 - "SpellSlots"
Cohesion: 0.21
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_sobrecarga_elige_entre_los_espacios_disponibles_con_pick(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (25): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+17 more)

### Community 34 - "test_giant.py"
Cohesion: 0.13
Nodes (13): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_giant_stature_amplia_el_limite_de_agarrar() (+5 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.09
Nodes (24): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+16 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.11
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (13): SpellcastingDef, ClassDef, register_class(), aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), test_subclase_de_otra_clase_da_value_error(), _def_mago_falso() (+5 more)

### Community 39 - "test_magical.py"
Cohesion: 0.11
Nodes (24): apply_beast(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.16
Nodes (22): consumir_marcas(), ctx_mastery(), _arma(), _atacante(), _hab(), _objetivo(), _RngNo, _RngSinLlamadas (+14 more)

### Community 41 - "simulate"
Cohesion: 0.14
Nodes (12): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias() (+4 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "saving_throw"
Cohesion: 0.02
Nodes (48): parse_damage_type(), _check_fields(), _construir(), _error(), _apply_condition_riders(), SaveAction, AreaSaveAction, _log_target() (+40 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.09
Nodes (7): Paquetes con fachada, BarbarianFeatures, _rasgo(), _condicion_bloqueada(), hooks(), test_las_armas_de_furia_no_distinguen_magical(), test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan()

### Community 47 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 48 - "test_battlerager.py"
Cohesion: 0.19
Nodes (23): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+15 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (24): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+16 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (42): ability_check(), EscapeCheck, resolve_attack_range(), test_ability_check_usa_el_bono_completo(), pj_guerrero500(), _ataque(), _data(), _duelo() (+34 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.12
Nodes (55): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+47 more)

### Community 54 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (14): check_modifiers(), _condiciones(), _eludir_ventaja(), fusionar_modo(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion() (+6 more)

### Community 57 - "apply_rogue"
Cohesion: 0.15
Nodes (23): apply_rogue(), CheckModifiers, test_cunning_action_hide_aparece_desde_nivel_2(), test_steady_aim_aparece_desde_nivel_3(), test_steady_aim_caduca_al_empezar_el_turno_propio(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_apply_rogue_acepta_las_habilidades_de_la_lista(), test_apply_rogue_anade_el_rasgo_picaro() (+15 more)

### Community 59 - "Attack"
Cohesion: 0.07
Nodes (48): Attack, apply_champion(), evaluar_d20(), umbral_critico(), test_alma_bestial_flag_magical_existe(), _champion(), _fighter(), _parchea_d20() (+40 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "Arquitectura de `dnd_sim`"
Cohesion: 0.14
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - ".is_hostile_to"
Cohesion: 0.09
Nodes (12): _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _oportunidad_contra_bando(), _preparar_tirada(), resolve_roll_mode() (+4 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (40): _accion_storm(), _EspiaSalvacion, _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+32 more)

### Community 66 - "test_area.py"
Cohesion: 0.23
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (31): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+23 more)

### Community 68 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (26): ability_mod(), d20(), roll_d20(), _extract(), first_target_policy(), random_policy(), Attach, ExtendRageAction (+18 more)

### Community 69 - "test_enlarge.py"
Cohesion: 0.23
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+8 more)

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.06
Nodes (36): apply_fighter(), apply_arcane_archer(), CurvingShotAction, test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error() (+28 more)

### Community 72 - "Spellcasting"
Cohesion: 0.14
Nodes (11): parse_spellcasting(), _accion_ataque(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+3 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 76 - "apply_rune_knight"
Cohesion: 0.09
Nodes (23): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+15 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.27
Nodes (13): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+5 more)

### Community 78 - "RollMode"
Cohesion: 0.15
Nodes (20): RollMode, save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+12 more)

### Community 79 - "ActionType"
Cohesion: 0.04
Nodes (28): roll_dice(), DamageType, log_line(), proficiency_bonus(), sample(), ActionType, AttackAction, AttackEntry (+20 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.07
Nodes (11): heroic_rally_amount(), ChampionFeatures, apply_eldritch_knight(), EldritchKnightFeatures, test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), _lista(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+3 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "traits/__init__.py"
Cohesion: 0.04
Nodes (20): StateEffect, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+12 more)

### Community 84 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 85 - "legendary_phase"
Cohesion: 0.16
Nodes (28): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_convierte_fallos_automaticos(), test_la_resistencia_no_afecta_a_las_tiradas_de_ataque() (+20 more)

### Community 86 - "loader.py"
Cohesion: 0.09
Nodes (21): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+13 more)

### Community 87 - "preparar_hechizos"
Cohesion: 0.16
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 90 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+11 more)

### Community 91 - "inflict_damage"
Cohesion: 0.03
Nodes (29): _objetivos_impel(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+21 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (14): spell_slots_for(), _guerrero(), _lista_a6(), _oleada(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_los_hechizos_del_pj_entran_en_action_uses_y_se_cuentan_los_espacios() (+6 more)

### Community 95 - "AttackRange"
Cohesion: 0.06
Nodes (61): AttackRange, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _fijar_fallo_reaccion() (+53 more)

### Community 96 - "checks.py"
Cohesion: 0.14
Nodes (13): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), _check_fijo(), _fake() (+5 more)

### Community 97 - "normalize_skill"
Cohesion: 0.09
Nodes (9): normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), CombatantType, _elegir_expertise(), _validar_habilidades() (+1 more)

### Community 98 - "rogue/__init__.py"
Cohesion: 0.19
Nodes (3): CunningHideAction, SteadyAimAction, _rasgo()

### Community 99 - "PJSpellAction"
Cohesion: 0.13
Nodes (11): SubclassDef, PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, Rutina sugerida al abrir sesión (+3 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 103 - "begin_turn"
Cohesion: 0.21
Nodes (16): begin_turn(), abilities(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion() (+8 more)

### Community 104 - "PlayerCharacter"
Cohesion: 0.16
Nodes (19): PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immune_target_takes_zero_damage() (+11 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "D20Result"
Cohesion: 0.13
Nodes (21): D20Result, test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20(), test_el_motor_decide_y_gasta_el_dado_en_el_ataque(), test_parry_no_actua_cuando_el_battle_master_es_el_atacante(), test_parry_no_se_consulta_si_el_ataque_falla() (+13 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.08
Nodes (49): SaveResult, _decision(), espia(), _fallos(), _forma(), _guarda_con(), stub(), _presencia() (+41 more)

### Community 108 - "pj"
Cohesion: 0.13
Nodes (16): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+8 more)

### Community 109 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.11
Nodes (27): attack_modifiers(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 112 - "PsiWarriorFeatures"
Cohesion: 0.17
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 113 - "Condition"
Cohesion: 0.16
Nodes (26): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar() (+18 more)

### Community 114 - "apply_class"
Cohesion: 0.05
Nodes (41): apply_class(), normalize_class_name(), _params_de(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic(), _elige_candidato() (+33 more)

### Community 115 - "race_parser.py"
Cohesion: 0.25
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 116 - "_atacado"
Cohesion: 0.10
Nodes (35): _atacado(), _ejecuta(), _mods(), _parry(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume() (+27 more)

### Community 117 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 118 - "run_combat"
Cohesion: 0.23
Nodes (15): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+7 more)

### Community 120 - "Monster"
Cohesion: 0.07
Nodes (65): Monster, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_arcane_shot_crea_usos_por_nivel(), test_arcane_shot_se_aplica_una_sola_vez_por_turno() (+57 more)

### Community 122 - "load_monster"
Cohesion: 0.11
Nodes (20): _armor_class_value(), load_monster(), test_integracion_grupo_de_tres_pjs(), test_integracion_un_pj_beast_contra_monstruo(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+12 more)

### Community 123 - "test_cunning_action.py"
Cohesion: 0.43
Nodes (6): _accion(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_encola_ventaja_y_la_consume_en_el_ataque(), test_steady_aim_no_se_ofrece_si_ya_hay_ventaja_encolada()

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "mastery.py"
Cohesion: 0.18
Nodes (9): _efectos_tras_tirada(), _reaccionar_al_fallo(), al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria() (+1 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

### Community 127 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 128 - "warnings"
Cohesion: 0.15
Nodes (8): _resistencia_legendaria(), _parse_condition_immunities(), _parse_damage_modifiers(), parse_usage(), UnknownUsageError, _warn(), test_usage_parser_cada_tipo(), test_usage_parser_tipo_desconocido_avisa()

### Community 129 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "pj_lanzador"
Cohesion: 0.26
Nodes (15): construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+7 more)

### Community 135 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 136 - "_ctx"
Cohesion: 0.27
Nodes (15): WarriorHealAction, _accion(), test_after_failed_save_sin_zealot_devuelve_el_mismo_resultado(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores(), test_warrior_curacion_gasta_un_dado_y_suma_pv(), test_warrior_curacion_no_supera_el_maximo(), test_warrior_ejecucion_determinista_con_misma_semilla() (+7 more)

### Community 138 - "test_fighter.py"
Cohesion: 0.08
Nodes (75): _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo(), _pj_con_armas() (+67 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 170 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 171 - "_efectos_de_impacto"
Cohesion: 0.28
Nodes (4): _efectos_de_impacto(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit()

### Community 172 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 173 - "argparse"
Cohesion: 0.39
Nodes (4): generar(), main(), _nombres_publicos(), _primera_frase()

### Community 174 - "medir.py"
Cohesion: 0.39
Nodes (4): _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **52 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `warnings`, `spell_parser.py`, `test_berserker.py`, `pick`, `pj_lanzador`, `test_wild_heart.py`, `Combatant`, `test_spells.py`, `test_skills.py`, `SamuraiFeatures`, `RuneKnightFeatures`, `test_utility.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `test_legendary.py`, `test_samurai.py`, `apply_condition`, `combat/attack.py`, `test_conditions.py`, `test_attach.py`, `test_giant.py`, `test_mastery.py`, `condition_parser.py`, `saving_throw`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_ataque_carga`, `test_magic_resistance.py`, `test_checks_escapes.py`, `test_beast.py`, `roll_modifiers.py`, `Attack`, `test_loader_actions.py`, `_marcado`, `test_rune_knight.py`, `test_lair.py`, `dnd_sim/__init__.py`, `test_enlarge.py`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `apply_rune_knight`, `test_sneak_attack.py`, `RollMode`, `ActionType`, `PsiBulwarkAction`, `traits/__init__.py`, `loader.py`, `test_psi_warrior.py`, `inflict_damage`, `test_hechizos_pj.py`, `ConditionTracker`, `AttackRange`, `checks.py`, `normalize_skill`, `rogue/__init__.py`, `BerserkerFeatures`, `PlayerCharacter`, `psionic_dice_count`, `test_traits.py`, `PsiWarriorFeatures`, `apply_class`, `_atacado`, `Monster`, `RogueFeatures`, `test_cunning_action.py`, `mastery.py`, `test_cavalier.py`, `contexto`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.03813646670789528 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_berserker.py`, `test_proficiency.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `Combatant`, `test_azer.py`, `test_spells.py`, `test_fighter.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_eldritch_knight.py`, `apply_condition`, `test_samurai.py`, `_revienta`, `attack_roll`, `combat/attack.py`, `apply_barbarian`, `test_conditions.py`, `parse_traits`, `test_attach.py`, `test_death.py`, `helpers/__init__.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `test_magical.py`, `test_mastery.py`, `simulate`, `saving_throw`, `test_parry.py`, `_ataque_carga`, `test_battlerager.py`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_beast.py`, `apply_rogue`, `_marcado`, `.is_hostile_to`, `test_rune_knight.py`, `dnd_sim/__init__.py`, `test_enlarge.py`, `apply_fighter`, `Spellcasting`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `apply_rune_knight`, `RollMode`, `ActionType`, `legendary_phase`, `loader.py`, `multiattack_parser.py`, `test_psi_warrior.py`, `test_hechizos_pj.py`, `AttackRange`, `AtaqueSustituido`, `begin_turn`, `PlayerCharacter`, `D20Result`, `psionic_dice_count`, `test_traits.py`, `Condition`, `apply_class`, `_atacado`, `Monster`, `mastery.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `_ctx()` connect `_ctx` to `test_berserker.py`, `test_wild_magic.py`, `test_wild_heart.py`, `test_ancestral_guardian.py`, `test_el_gancho_after_failed_check_desde_ability_check_con_ctx`, `pj_lanzador`, `test_spells.py`, `test_fighter.py`, `test_skills.py`, `test_utility.py`, `test_azer.py`, `test_eldritch_knight.py`, `ctx_runas`, `apply_condition`, `test_samurai.py`, `attack_roll`, `apply_barbarian`, `test_conditions.py`, `parse_traits`, `test_attach.py`, `test_death.py`, `SpellSlots`, `test_giant.py`, `test_magical.py`, `test_mastery.py`, `test_parry.py`, `test_battlerager.py`, `test_magic_resistance.py`, `test_checks_escapes.py`, `random`, `test_call_the_hunt_ordern_de_rng_forma_luego_aliados`, `test_beast.py`, `PLAN OPTIMIZACIÓN`, `test_rune_knight.py`, `test_area.py`, `test_lair.py`, `test_enlarge.py`, `Spellcasting`, `test_extra_damage.py`, `test_superior_invisibility.py`, `apply_rune_knight`, `test_sneak_attack.py`, `RollMode`, `test_martial_advantage.py`, `inflict_damage`, `AttackRange`, `checks.py`, `begin_turn`, `test_zealot.py`, `pj`, `test_traits.py`, `Condition`, `apply_class`, `test_relentless.py`, `test_undead_fortitude.py`, `contexto`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
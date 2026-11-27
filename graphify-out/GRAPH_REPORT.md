# Graph Report - DnDBalancer  (2026-11-27)

## Corpus Check
- 295 files · ~259,165 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4776 nodes · 16928 edges · 180 communities (129 shown, 51 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1767 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e9273ec7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- BattleMasterFeatures
- spell_parser.py
- test_berserker.py
- parse_range_type
- test_wild_magic.py
- AttackRange
- test_ancestral_guardian.py
- CombatAction
- test_rogue.py
- test_spells.py
- dnd_sim/__init__.py
- test_proficiency.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- _commanda
- test_samurai.py
- test_races.py
- _revienta
- .alive
- roll_dice
- apply_barbarian
- apply_condition
- rules/classes/__init__.py
- test_attach.py
- RngExplota
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- test_loader_actions.py
- aplicar_lanzamiento
- test_magic_resistance.py
- test_mastery.py
- test_damage.py
- condition_parser.py
- StormHeraldFeatures
- test_parry.py
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- _trait
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionTracker
- test_beast.py
- test_condition_immunities.py
- legendary.py
- test_champion.py
- argparse
- test_arquitectura.py
- BerserkerFeatures
- _marcado
- test_lair.py
- test_rune_knight.py
- loader.py
- LegendaryState
- test_world_tree.py
- WorldTreeFeatures
- WildHeartFeatures
- apply_fighter
- test_enlarge.py
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- PlayerCharacter
- GiantFeatures
- rage_damage
- _es_aliado
- PsiBulwarkAction
- .on_turn_start
- test_backgrounds.py
- pick
- helpers/__init__.py
- encounter.py
- PLAN OPTIMIZACIÓN
- test_hechizos_pj.py
- json
- warnings
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_regeneration.py
- dorado.py
- Spellcasting
- TurnResources
- test_storm_herald.py
- run_combat
- test_cloud_rune_guards_sin_rng
- _de
- PJSpellAction
- ZealotFeatures
- test_sustituir_ataque.py
- parse_traits
- test_azer.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- apply_beast
- roll_initiative
- DnD Sim
- test_traits.py
- test_psi_warrior.py
- Condition
- apply_class
- AttachOnHitEffect
- consumir_marcas
- test_multiattack.py
- RuneKnightFeatures
- Monster
- capas.py
- load_monster
- Any
- test_undead_fortitude.py
- _duelo
- test_cavalier.py
- pathlib
- ArcaneArcherFeatures
- build_spell_actions
- AGENTS.md — DnDBalancer / dnd_sim
- inflict_damage
- PsiWarriorFeatures
- CombatState
- Any
- save_modifiers
- normalize_skill
- _fighter
- estado.py
- saving_throw
- load_lair
- Combatant
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _parse_monster_attacks
- _mods_atacante
- __dir__
- __getattr__
- apply_concentration
- ctx_recursos
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 260 edges
2. `Condition` - 253 edges
3. `Monster` - 231 edges
4. `attack_roll()` - 207 edges
5. `AttackRange` - 202 edges
6. `apply_condition()` - 191 edges
7. `apply_fighter()` - 168 edges
8. `RollMode` - 146 edges
9. `pick()` - 143 edges
10. `inflict_damage()` - 118 edges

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

## Communities (180 total, 51 thin omitted)

### Community 0 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): _decidir_maniobra(), FeintingAttackAction, _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), test_sin_subclase_el_motor_no_consulta_ni_consume_rng()

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "parse_range_type"
Cohesion: 0.16
Nodes (15): parse_range_type(), _data(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024() (+7 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (28): _sombra(), _con_cola(), _con_efecto(), espia(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+20 more)

### Community 5 - "AttackRange"
Cohesion: 0.10
Nodes (46): AttackRange, apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+38 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "CombatAction"
Cohesion: 0.05
Nodes (26): valid_targets(), actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), MultiattackAction (+18 more)

### Community 8 - "test_rogue.py"
Cohesion: 0.11
Nodes (21): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), apply_rogue(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue() (+13 more)

### Community 9 - "test_spells.py"
Cohesion: 0.16
Nodes (42): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+34 more)

### Community 10 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (26): Attach, StormAuraAction, FighterFeatures, EldritchKnightFeatures, SamuraiFeatures, RogueFeatures, Trait, DamageTransfer (+18 more)

### Community 11 - "test_proficiency.py"
Cohesion: 0.10
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 12 - "test_utility.py"
Cohesion: 0.15
Nodes (22): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+48 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.05
Nodes (85): apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _completa(), _conoce_sweeping() (+77 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (49): apply_eldritch_knight(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error() (+41 more)

### Community 16 - "ctx_runas"
Cohesion: 0.07
Nodes (32): giants_might_uses(), GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+24 more)

### Community 17 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), _spy(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+12 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - ".alive"
Cohesion: 0.07
Nodes (13): _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _oportunidad_contra_bando(), _resolver_defensas(), _aliados_heridos(), _armas_melee_de() (+5 more)

### Community 22 - "roll_dice"
Cohesion: 0.06
Nodes (28): Paquetes con fachada, roll_dice(), _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+20 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (51): apply_barbarian(), ExtendRageAction, RageAction, CheckModifiers, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+43 more)

### Community 24 - "apply_condition"
Cohesion: 0.11
Nodes (48): Abilities, apply_condition(), end_turn(), _label(), resolve_attack_range(), ctx_5(), test_el_bando_pj_tambien_puede_ser_inmune(), test_sin_el_rasgo_la_condicion_no_bloquea() (+40 more)

### Community 25 - "rules/classes/__init__.py"
Cohesion: 0.06
Nodes (13): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_wild_magic(), _cd() (+5 more)

### Community 26 - "test_attach.py"
Cohesion: 0.18
Nodes (28): desenganchar(), enganchador_de(), intentar_desenganche(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos() (+20 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.15
Nodes (16): living_teams(), _objetivo_enganche(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+8 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (39): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), eldritch_knight_prepared() (+31 more)

### Community 31 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.11
Nodes (16): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+8 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.11
Nodes (17): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+9 more)

### Community 37 - "test_loader_actions.py"
Cohesion: 0.21
Nodes (13): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+5 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.11
Nodes (16): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada() (+8 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.15
Nodes (19): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+11 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "test_damage.py"
Cohesion: 0.24
Nodes (13): _guerrero_y_ogro(), _target(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros(), test_invalid_damage_type_raises(), test_no_modifiers_unchanged() (+5 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.09
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+6 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 48 - "_trait"
Cohesion: 0.18
Nodes (23): _check_fallada(), _con_estilo(), _enemigo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+15 more)

### Community 49 - "test_skills.py"
Cohesion: 0.05
Nodes (26): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+18 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.11
Nodes (38): ability_check(), attempt_escapes(), EscapeCheck, begin_turn(), pj_guerrero500(), _data(), _load(), test_con_dos_caracteristicas_se_elige_una_al_azar() (+30 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.06
Nodes (99): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+91 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.20
Nodes (12): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas(), test_la_condicion_de_un_rider_no_se_aplica_si_el_objetivo_es_inmune() (+4 more)

### Community 57 - "legendary.py"
Cohesion: 0.16
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), _presupuesto(), registrar_resistencia_legendaria()

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (45): apply_champion(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+37 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 63 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 64 - "test_lair.py"
Cohesion: 0.16
Nodes (15): pj_lair(), _dragon(), _orden_con(), _spy_turnos(), spy(), test_fixture_sintetica_carga(), test_guarida_pasa_magical_a_las_salvaciones(), test_monstruo_sin_fichero_no_avisa() (+7 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (69): runes_known_count(), apply_rune_knight(), _accion_storm(), _escudo_partida(), _fuego(), _invocada(), _parchea_escudo(), _parchea_fuego() (+61 more)

### Community 66 - "loader.py"
Cohesion: 0.04
Nodes (37): ability_mod(), normalize_ability(), parse_attach_effects(), _check_fields(), _construir(), _error(), _coincide_nombre(), _con_nombre_limpio() (+29 more)

### Community 67 - "LegendaryState"
Cohesion: 0.15
Nodes (15): lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes(), test_no_actua_si_el_combate_cae_en_medio() (+7 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.08
Nodes (24): _decision(), _elige_candidato(), espia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_cura_al_propio_barbaro() (+16 more)

### Community 69 - "WorldTreeFeatures"
Cohesion: 0.16
Nodes (5): apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, test_apply_anade_trait_sin_accion_propia()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.16
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (31): SecondWindAction, apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+23 more)

### Community 72 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.27
Nodes (10): remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 76 - "PlayerCharacter"
Cohesion: 0.14
Nodes (15): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_simulate_con_dragon_reporta_usos_y_areas() (+7 more)

### Community 78 - "rage_damage"
Cohesion: 0.16
Nodes (10): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue() (+2 more)

### Community 79 - "_es_aliado"
Cohesion: 0.06
Nodes (9): _en_5_pies(), _armas_propias(), _cobertura(), _es_aliado_vivo(), _en_5_pies(), _es_aliado(), BattleMasterRallyAction, _aliados() (+1 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (17): bulwark_targets(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+9 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "pick"
Cohesion: 0.04
Nodes (19): DamageType, parse_damage_type(), log_line(), proficiency_bonus(), pick(), sample(), ActionType, AttackEntry (+11 more)

### Community 84 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (58): AreaTargeting, select_area_targets(), _default_targeting(), abilities(), aliado_monstruo(), barbaro(), contexto(), ctx_combat() (+50 more)

### Community 85 - "encounter.py"
Cohesion: 0.09
Nodes (17): combat_finished(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra(), _resultado() (+9 more)

### Community 86 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.10
Nodes (19): parse_condition_effects(), _resistencia_legendaria(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack() (+11 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), _lista_a6() (+16 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "warnings"
Cohesion: 0.17
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 91 - "test_regeneration.py"
Cohesion: 0.28
Nodes (11): _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion(), test_el_troll_muere_en_su_turno_si_no_puede_regenerarse(), test_la_regeneracion_aparece_en_un_combate_completo() (+3 more)

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "Spellcasting"
Cohesion: 0.14
Nodes (11): parse_spellcasting(), _accion_ataque(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+3 more)

### Community 94 - "TurnResources"
Cohesion: 0.23
Nodes (10): TurnResources, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo(), test_un_cantrip_de_ataque_construye_un_ataque_magico() (+2 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (33): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+25 more)

### Community 96 - "run_combat"
Cohesion: 0.16
Nodes (15): run_combat(), _summarize_damage(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga() (+7 more)

### Community 97 - "test_cloud_rune_guards_sin_rng"
Cohesion: 0.12
Nodes (14): rune_uses(), _nube_partida(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+6 more)

### Community 98 - "_de"
Cohesion: 0.08
Nodes (5): _contexto(), _de(), ActionSurgeAction, _rasgo(), _otros_enemigos()

### Community 99 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): SubclassDef, PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok] (+5 more)

### Community 100 - "ZealotFeatures"
Cohesion: 0.18
Nodes (3): _reserva_dados(), ZealotFeatures, test_clave_de_registro_zealot_en_barbarian()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.21
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "parse_traits"
Cohesion: 0.14
Nodes (11): _build_traits(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+3 more)

### Community 103 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (57): D20Result, RollMode, attack_roll(), _efectos_tras_tirada(), _mode_tag(), _preparar_tirada(), _reaccionar_al_fallo(), resolve_roll_mode() (+49 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (68): apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, _accion(), _decision(), espia(), _fallos() (+60 more)

### Community 108 - "apply_beast"
Cohesion: 0.29
Nodes (6): apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_un_pj_beast_nivel_5_no_supera_la_resistencia(), test_un_pj_beast_nivel_6_dana_completo_al_ghost()

### Community 109 - "roll_initiative"
Cohesion: 0.24
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.10
Nodes (27): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 112 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+11 more)

### Community 113 - "Condition"
Cohesion: 0.15
Nodes (28): Condition, attack_modifiers(), _mods_objetivo(), pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque() (+20 more)

### Community 114 - "apply_class"
Cohesion: 0.09
Nodes (27): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart() (+19 more)

### Community 116 - "consumir_marcas"
Cohesion: 0.33
Nodes (7): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador()

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+76 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "load_monster"
Cohesion: 0.09
Nodes (24): _armor_class_value(), load_monster(), _parse_condition_immunities(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+16 more)

### Community 123 - "Any"
Cohesion: 0.12
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 125 - "_duelo"
Cohesion: 0.39
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 126 - "test_cavalier.py"
Cohesion: 0.14
Nodes (17): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cargar_main(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+9 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 129 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "inflict_damage"
Cohesion: 0.09
Nodes (22): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _notify_damage_dealt(), _salvar_a_cero(), test_inflict_damage_absorbe_antes_que_los_pv() (+14 more)

### Community 135 - "Any"
Cohesion: 0.22
Nodes (4): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion()

### Community 136 - "save_modifiers"
Cohesion: 0.33
Nodes (8): save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 137 - "normalize_skill"
Cohesion: 0.07
Nodes (9): normalize_tool(), _clean(), normalize_skill(), skill_ability(), _add(), _skill_name(), _trait_skills(), CombatantType (+1 more)

### Community 138 - "_fighter"
Cohesion: 0.11
Nodes (33): second_wind_uses(), _fighter(), _mods(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+25 more)

### Community 139 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 140 - "saving_throw"
Cohesion: 0.05
Nodes (30): d20(), roll_d20(), _log_target(), ChampionFeatures, legendary_resistance(), check_modifiers(), cobertura_bulwark_activa(), _condiciones() (+22 more)

### Community 141 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 142 - "Combatant"
Cohesion: 0.10
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

### Community 154 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

## Knowledge Gaps
- **51 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `ArcaneArcherFeatures`, `spell_parser.py`, `test_berserker.py`, `BattleMasterFeatures`, `PsiWarriorFeatures`, `AttackRange`, `Any`, `save_modifiers`, `normalize_skill`, `dnd_sim/__init__.py`, `CombatAction`, `saving_throw`, `test_utility.py`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `ctx_runas`, `_mods_atacante`, `test_samurai.py`, `test_legendary.py`, `.alive`, `roll_dice`, `apply_concentration`, `apply_condition`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `test_giant.py`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `condition_parser.py`, `StormHeraldFeatures`, `test_parry.py`, `TelekineticMasterAction`, `BarbarianFeatures`, `_ataque_carga`, `test_spells.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionTracker`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `_marcado`, `test_lair.py`, `test_rune_knight.py`, `loader.py`, `LegendaryState`, `test_world_tree.py`, `WorldTreeFeatures`, `WildHeartFeatures`, `test_enlarge.py`, `test_superior_invisibility.py`, `GiantFeatures`, `PsiBulwarkAction`, `pick`, `helpers/__init__.py`, `PLAN OPTIMIZACIÓN`, `test_hechizos_pj.py`, `Spellcasting`, `test_storm_herald.py`, `test_cloud_rune_guards_sin_rng`, `Attack`, `test_traits.py`, `test_psi_warrior.py`, `AttachOnHitEffect`, `RuneKnightFeatures`, `Monster`, `load_monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.08906882591093117 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `BattleMasterFeatures`, `test_berserker.py`, `AttackRange`, `test_ancestral_guardian.py`, `CombatAction`, `test_rogue.py`, `test_spells.py`, `dnd_sim/__init__.py`, `_fighter`, `test_proficiency.py`, `test_legendary.py`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `_parse_monster_attacks`, `_commanda`, `test_samurai.py`, `_revienta`, `.alive`, `roll_dice`, `apply_barbarian`, `apply_condition`, `rules/classes/__init__.py`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `main.py`, `test_giant.py`, `aplicar_lanzamiento`, `test_magic_resistance.py`, `test_mastery.py`, `test_damage.py`, `test_parry.py`, `_ataque_carga`, `test_checks_escapes.py`, `test_beast.py`, `test_champion.py`, `test_utility.py`, `_marcado`, `test_rune_knight.py`, `loader.py`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `PlayerCharacter`, `rage_damage`, `pick`, `helpers/__init__.py`, `PLAN OPTIMIZACIÓN`, `test_hechizos_pj.py`, `warnings`, `Spellcasting`, `TurnResources`, `test_storm_herald.py`, `run_combat`, `test_cloud_rune_guards_sin_rng`, `parse_traits`, `test_azer.py`, `test_traits.py`, `test_psi_warrior.py`, `Condition`, `Monster`, `_duelo`, `test_cavalier.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `AttackRange` connect `AttackRange` to `ArcaneArcherFeatures`, `BattleMasterFeatures`, `test_berserker.py`, `parse_range_type`, `test_wild_magic.py`, `dnd_sim/__init__.py`, `saving_throw`, `test_utility.py`, `test_battle_master.py`, `ctx_runas`, `_commanda`, `test_samurai.py`, `.alive`, `apply_condition`, `rules/classes/__init__.py`, `RngExplota`, `BeastFeatures`, `main.py`, `test_giant.py`, `test_magic_resistance.py`, `BarbarianFeatures`, `_ataque_carga`, `test_beast.py`, `test_champion.py`, `BerserkerFeatures`, `_marcado`, `test_rune_knight.py`, `test_world_tree.py`, `WorldTreeFeatures`, `WildHeartFeatures`, `apply_fighter`, `GiantFeatures`, `rage_damage`, `pick`, `helpers/__init__.py`, `test_storm_herald.py`, `test_cloud_rune_guards_sin_rng`, `test_sustituir_ataque.py`, `Attack`, `test_zealot.py`, `Condition`, `Monster`, `_duelo`, `test_cavalier.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~269,513 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5002 nodes · 18474 edges · 147 communities (130 shown, 17 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1729 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4c689fab`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AttackRange
- spell_parser.py
- pj_5
- test_turn_resistance.py
- test_wild_magic.py
- pj_1
- Condition
- test_ancestral_guardian.py
- dnd_sim/__init__.py
- test_spells.py
- legendary_phase
- pj_3
- test_utility.py
- test_legendary.py
- test_battle_master.py
- ctx_4
- apply_beast
- encounter.py
- test_samurai.py
- test_races.py
- _parchea_campo
- attack_roll
- ActionUsage
- apply_barbarian
- BarbarianFeatures
- pick
- test_attach.py
- rules/classes/__init__.py
- test_death.py
- _bajo_golpe
- fighter.py
- SpellSlots
- loader.py
- main.py
- test_giant.py
- puntos.py
- simulate
- test_loader_actions.py
- aplicar_lanzamiento
- test_magic_resistance.py
- test_mastery.py
- StormHeraldFeatures
- _revienta
- inflict_damage
- ability_check
- test_psi_warrior.py
- _de
- test_berserker.py
- _con_estilo
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- ConditionInstance
- test_beast.py
- Abilities
- random
- test_champion.py
- argparse
- _es_aliado
- test_arquitectura.py
- check_modifiers
- test_lair.py
- test_rune_knight.py
- _invocada
- abilities_2
- test_world_tree.py
- estado.py
- WildHeartFeatures
- apply_fighter
- _commanda
- test_extra_damage.py
- BeastFeatures
- TODO — DnDBalancer / dnd_sim
- test_damage.py
- AttackAction
- _pj
- test_eldritch_knight.py
- PsiBulwarkAction
- _carga
- test_backgrounds.py
- saving_throw
- test_area.py
- AncestralGuardianFeatures
- apply_rune_knight
- test_hechizos_pj.py
- json
- _pj
- test_pack_tactics.py
- begin_turn
- test_conditions.py
- _escudo_partida
- GiantFeatures
- helpers/__init__.py
- test_parry.py
- _habilitar_armas_naturales
- _marcado
- SpellcastingDef
- consumir_marcas
- test_sustituir_ataque.py
- multiattack_parser.py
- _duelo
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- Combatant
- Puntos de extensión de dnd_sim
- _RngBajo
- test_traits.py
- eldritch_knight_prepared
- attack_modifiers
- apply_class
- test_azer.py
- psionic_dice_count
- dorado.py
- run_combat
- test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando
- Monster
- capas.py
- _RngExplota
- GiantsMightAction
- apply_psi_warrior
- MultiattackAction
- test_cavalier.py
- pathlib
- valid_targets
- Any
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- _ctx_recursos
- test_magical.py
- cavalier_mark_uses
- ActionType
- _trait
- LegendaryAction
- load_monster
- test_orden_inmunidad_resistencia_vulnerabilidad_con_nonmagical
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _RngMax
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 289 edges
2. `Condition` - 251 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 206 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 168 edges
9. `Abilities` - 157 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `SIGUIENTE` --references--> `attack_roll()`  [INFERRED]
  TODO.md → dnd_sim/engine/combat/attack.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (147 total, 17 thin omitted)

### Community 0 - "AttackRange"
Cohesion: 0.12
Nodes (40): AttackRange, test_crushing_throw_no_se_paga_si_el_ataque_falla(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_la_misma_semilla_elige_el_mismo_elemental() (+32 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.06
Nodes (29): is_area_action(), _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+21 more)

### Community 2 - "pj_5"
Cohesion: 0.14
Nodes (32): _berserker(), _ctx(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia(), test_frenzy_se_paga_en_la_primera_acertada_que_cualifica() (+24 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.10
Nodes (28): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), _furia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion() (+20 more)

### Community 5 - "pj_1"
Cohesion: 0.14
Nodes (38): apply_wild_heart(), _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones() (+30 more)

### Community 6 - "Condition"
Cohesion: 0.07
Nodes (30): apply_condition(), _as_condition(), _condicion_bloqueada(), Condition, _contar(), end_turn(), _label(), _queda_accion() (+22 more)

### Community 7 - "test_ancestral_guardian.py"
Cohesion: 0.16
Nodes (20): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+12 more)

### Community 8 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (19): ability_mod(), normalize_ability(), DamageType, _clean(), normalize_skill(), skill_ability(), _parse_proficiencies(), CombatantType (+11 more)

### Community 9 - "test_spells.py"
Cohesion: 0.06
Nodes (64): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+56 more)

### Community 10 - "legendary_phase"
Cohesion: 0.17
Nodes (22): legendary_phase(), _contexto(), _pj(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_no_actua_si_el_combate_ya_terminado() (+14 more)

### Community 11 - "pj_3"
Cohesion: 0.07
Nodes (29): apply_samurai(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_sin_subclase_no_hay_acciones_de_telekinetic_master(), test_sin_subclase_no_hay_rasgo_ni_datos_de_psi_warrior(), _ctx(), _EspiaPrueba, _EspiaSalvacion (+21 more)

### Community 12 - "test_utility.py"
Cohesion: 0.18
Nodes (24): ataque_utilitario(), debe_usar_utilitaria(), _ctx(), _mon(), _pj(), _siempre_falla(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (32): _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_el_ala_que_mezcla_movimiento_avisa(), test_el_cantrip_del_lich_se_omite_con_aviso() (+24 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.04
Nodes (96): roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _conoce_sweeping(), _d20_fijo() (+88 more)

### Community 15 - "ctx_4"
Cohesion: 0.19
Nodes (27): _ek(), _orco(), _RngEspia, test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_el_truco_sustituido_usa_la_cd_y_el_escalado_del_pj(), test_eldritch_strike_en_nivel_9_no_actua(), test_eldritch_strike_marca_al_objetivo_al_impactar_con_arma(), test_eldritch_strike_no_marca_con_ataques_de_hechizo() (+19 more)

### Community 16 - "apply_beast"
Cohesion: 0.31
Nodes (7): apply_beast(), _pj(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), test_un_pj_beast_nivel_5_no_supera_la_resistencia(), test_un_pj_beast_nivel_6_dana_completo_al_ghost()

### Community 17 - "encounter.py"
Cohesion: 0.07
Nodes (24): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _invoke_policy(), _run_combat(), _nuevo_ctx(), _procesar_turnos_extra() (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.10
Nodes (34): _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal() (+26 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (24): Race, load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy(), _keen_senses() (+16 more)

### Community 20 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 21 - "attack_roll"
Cohesion: 0.05
Nodes (36): _actualizar_distancia(), _agrandado(), _apply_condition_riders(), attack_roll(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+28 more)

### Community 22 - "ActionUsage"
Cohesion: 0.08
Nodes (26): ActionUsage, UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (47): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+39 more)

### Community 24 - "BarbarianFeatures"
Cohesion: 0.09
Nodes (7): rage_damage(), BarbarianFeatures, ExtendRageAction, _rasgo(), test_rage_damage_tabla_phb(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 25 - "pick"
Cohesion: 0.03
Nodes (15): pick(), _cd(), _en_30_pies(), _enemigos(), WildMagicFeatures, _aliados_heridos(), _cd_ataque(), _en_10_pies() (+7 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "rules/classes/__init__.py"
Cohesion: 0.05
Nodes (12): heroic_rally_amount(), d20(), roll_d20(), ActionSurgeAction, SecondWindAction, _rasgo(), apply_champion(), ChampionFeatures (+4 more)

### Community 28 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "_bajo_golpe"
Cohesion: 0.18
Nodes (18): _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+23 more)

### Community 31 - "SpellSlots"
Cohesion: 0.14
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), _caster(), _enemigo(), _pj_lanzador(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 32 - "loader.py"
Cohesion: 0.03
Nodes (59): doblar_dados(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects() (+51 more)

### Community 33 - "main.py"
Cohesion: 0.11
Nodes (22): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+14 more)

### Community 34 - "test_giant.py"
Cohesion: 0.14
Nodes (19): apply_giant(), MightyImpelAction, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+11 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "simulate"
Cohesion: 0.19
Nodes (8): _percentil(), simulate(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_dragon_contra_un_grupo_usa_acciones_legendarias(), test_reproducibilidad_con_leyendas_y_resistencia(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes(), test_percentil_es_rango_mas_cercano()

### Community 37 - "test_loader_actions.py"
Cohesion: 0.17
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.18
Nodes (13): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+5 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (20): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy() (+12 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 42 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 43 - "inflict_damage"
Cohesion: 0.13
Nodes (13): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros() (+5 more)

### Community 44 - "ability_check"
Cohesion: 0.12
Nodes (14): ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+6 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (14): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+6 more)

### Community 46 - "_de"
Cohesion: 0.04
Nodes (12): BattleragerFeatures, _armas_melee_de(), BerserkerFeatures, _en_60_pies(), _es_aliado(), _furia_de(), _cobertura(), _contexto() (+4 more)

### Community 47 - "test_berserker.py"
Cohesion: 0.14
Nodes (17): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_furia_via_accion_purga_hechizado() (+9 more)

### Community 48 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _aliado(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+8 more)

### Community 49 - "test_skills.py"
Cohesion: 0.08
Nodes (24): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _ctx(), _pj(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad() (+16 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.10
Nodes (35): attempt_escapes(), EscapeCheck, _ctx(), _data(), _load(), _pj(), test_con_dos_caracteristicas_se_elige_una_al_azar(), test_con_una_sola_caracteristica_no_consume_rng() (+27 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (67): WeaponAttackAction, FormOfTheBeast, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll() (+59 more)

### Community 54 - "Abilities"
Cohesion: 0.10
Nodes (22): Abilities, ctx_5(), _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+14 more)

### Community 57 - "random"
Cohesion: 0.10
Nodes (51): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb() (+43 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (46): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+38 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 62 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 63 - "check_modifiers"
Cohesion: 0.16
Nodes (7): check_modifiers(), _condiciones(), _hooks(), _instancias(), test_los_flags_de_prueba_son_por_caracteristica(), _RasgoDePrueba, test_el_hook_de_pruebas_alimenta_check_modifiers()

### Community 64 - "test_lair.py"
Cohesion: 0.09
Nodes (17): LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _enemigo(), lairs_dir(), _Stub, test_dos_acciones_uniformes() (+9 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (37): _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+29 more)

### Community 66 - "_invocada"
Cohesion: 0.13
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion() (+7 more)

### Community 67 - "abilities_2"
Cohesion: 0.18
Nodes (20): test_el_transfondo_no_toca_las_salvaciones(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_check_bonus_con_competencia(), test_check_bonus_sin_competencia(), test_level_manda_sobre_el_proficiency_explicito(), test_level_recalcula_proficiency() (+12 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.08
Nodes (25): NaturalWeapon, StormAuraAction, apply_world_tree(), WorldTreeFeatures, _aliado(), _elige_candidato(), espia(), _furia() (+17 more)

### Community 69 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 70 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (35): PlayerCharacter, apply_fighter(), maestria_de(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+27 more)

### Community 72 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+12 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.12
Nodes (12): SubclassDef, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+4 more)

### Community 76 - "test_damage.py"
Cohesion: 0.16
Nodes (15): _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros(), test_invalid_damage_type_raises() (+7 more)

### Community 77 - "AttackAction"
Cohesion: 0.09
Nodes (14): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), build_save_action(), AttackAction, SaveAction (+6 more)

### Community 78 - "_pj"
Cohesion: 0.16
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+8 more)

### Community 79 - "test_eldritch_knight.py"
Cohesion: 0.17
Nodes (14): apply_eldritch_knight(), _lista(), _pj(), _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19() (+6 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (13): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+5 more)

### Community 81 - "_carga"
Cohesion: 0.15
Nodes (15): _ataque_carga(), _carga(), _salvacion(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng() (+7 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.11
Nodes (16): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+8 more)

### Community 83 - "saving_throw"
Cohesion: 0.04
Nodes (21): __dir__(), __getattr__(), roll_dice(), log_line(), proficiency_bonus(), sample(), _bolstering(), _espiritu() (+13 more)

### Community 84 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), _area_action(), _ctx(), _npc(), _pj(), _save_forzado() (+13 more)

### Community 85 - "AncestralGuardianFeatures"
Cohesion: 0.14
Nodes (5): AncestralGuardianFeatures, apply_ancestral_guardian(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_ancestral_equivalente_a_los_apply_suelto()

### Community 86 - "apply_rune_knight"
Cohesion: 0.10
Nodes (19): rune_uses(), apply_rune_knight(), _nube_partida(), _parchea_nube(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+11 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "_pj"
Cohesion: 0.18
Nodes (14): _dragon(), _orden_con(), _pj(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones(), test_puntos_siempre_incluyen_bonus_de_guarida(), test_reproducibilidad_con_guarida() (+6 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - "begin_turn"
Cohesion: 0.27
Nodes (15): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 92 - "test_conditions.py"
Cohesion: 0.07
Nodes (45): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _pj() (+37 more)

### Community 93 - "_escudo_partida"
Cohesion: 0.10
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 95 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (44): apply_storm_herald(), _aliado(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _furia(), _herald() (+36 more)

### Community 96 - "test_parry.py"
Cohesion: 0.05
Nodes (75): _entradas(), parse_traits(), ctx_2(), ctx_6(), pj_7(), _aliado(), _datos(), _espada() (+67 more)

### Community 97 - "_habilitar_armas_naturales"
Cohesion: 0.22
Nodes (6): _clamp(), extra_attacks_for(), rage_uses(), _habilitar_armas_naturales(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "_marcado"
Cohesion: 0.24
Nodes (12): _marca_con(), _marcado(), _RngSi, test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan(), test_marca_al_impactar_con_ataque_cuerpo_a_cuerpo(), test_no_marca_con_ataque_a_distancia(), test_no_marca_si_el_ataque_falla() (+4 more)

### Community 99 - "SpellcastingDef"
Cohesion: 0.12
Nodes (9): spell_slots_for(), SpellcastingDef, PCSpellcasting, Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+1 more)

### Community 100 - "consumir_marcas"
Cohesion: 0.21
Nodes (11): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador(), _mods() (+3 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.17
Nodes (9): _sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 102 - "multiattack_parser.py"
Cohesion: 0.21
Nodes (5): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 103 - "_duelo"
Cohesion: 0.25
Nodes (8): _ataque(), _duelo(), _tasa_de_impacto(), test_contra_un_objetivo_a_distancia_baja_el_impacto(), test_melee_or_ranged_consume_rng_siempre_y_el_estado_lo_sigue(), test_objetivo_derribado_y_melee_or_ranged_depende_del_modo(), test_un_ataque_a_distancia_deja_al_atacante_a_distancia(), test_un_ataque_a_distancia_pone_al_atacante_a_distancia()

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.09
Nodes (7): load_class_spell_list(), Eldritch Knight (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (40): maneuvers_known_count(), D20Result, RollMode, Attack, AtaqueSustituido, Arcane Archer (XGE), fijar(), espia() (+32 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (66): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, stub(), stub() (+58 more)

### Community 108 - "Combatant"
Cohesion: 0.10
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, CombatState (+4 more)

### Community 109 - "Puntos de extensión de dnd_sim"
Cohesion: 0.05
Nodes (13): Attach, _armas_propias(), BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _es_radiante() (+5 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (30): Paquetes con fachada, _avisar_ganchos_de_turno(), hooks(), _atacante(), _ataque_melee(), _ctx(), _datos(), _pj() (+22 more)

### Community 112 - "eldritch_knight_prepared"
Cohesion: 0.20
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 113 - "attack_modifiers"
Cohesion: 0.19
Nodes (25): attack_modifiers(), ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 114 - "apply_class"
Cohesion: 0.09
Nodes (23): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_class_registra_los_tres_entornos(), test_apply_class_registra_world_tree(), test_apply_champion_por_debajo_del_nivel_3_da_value_error() (+15 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 116 - "psionic_dice_count"
Cohesion: 0.22
Nodes (6): psionic_dice_count(), _psi(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa(), test_telekinetic_movement_y_psi_powered_leap_son_dato_sin_efecto()

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "run_combat"
Cohesion: 0.18
Nodes (15): run_combat(), _summarize_damage(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+7 more)

### Community 119 - "test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando"
Cohesion: 0.20
Nodes (6): test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy(), test_eldritch_strike_aparece_en_el_log_del_combate(), test_la_oleada_de_accion_del_ek_no_lanza_hechizos(), test_un_ek_lanza_un_truco_sin_gastar_espacio_en_combate()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (88): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _ctx_curving(), _curving(), _disparo() (+80 more)

### Community 121 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 122 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 123 - "GiantsMightAction"
Cohesion: 0.14
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), _runas_sin_fuego(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 124 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (4): apply_psi_warrior(), _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 126 - "test_cavalier.py"
Cohesion: 0.07
Nodes (61): apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _bajo_ataque(), _cargar_main(), _cavalier(), _defiende(), _especial() (+53 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "valid_targets"
Cohesion: 0.08
Nodes (7): parse_damage_type(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), apply_damage_modifiers()

### Community 129 - "Any"
Cohesion: 0.29
Nodes (3): _agarrando(), _condiciones(), _orden_tamano()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Trait"
Cohesion: 0.03
Nodes (16): CallTheHuntBonus, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+8 more)

### Community 133 - "_ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), _ctx_recursos(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos()

### Community 134 - "test_magical.py"
Cohesion: 0.38
Nodes (4): _cache_data(), _ctx(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo()

### Community 135 - "cavalier_mark_uses"
Cohesion: 0.40
Nodes (4): cavalier_mark_uses(), warding_maneuver_uses(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 137 - "ActionType"
Cohesion: 0.06
Nodes (23): ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo() (+15 more)

### Community 138 - "_trait"
Cohesion: 0.12
Nodes (40): second_wind_uses(), _check_fallada(), _ctx(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+32 more)

### Community 141 - "load_monster"
Cohesion: 0.06
Nodes (29): _armor_class_value(), load_monster(), _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+21 more)

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `valid_targets`, `spell_parser.py`, `Any`, `Trait`, `pj_5`, `pj_1`, `AttackRange`, `dnd_sim/__init__.py`, `ActionType`, `test_spells.py`, `pj_3`, `test_utility.py`, `test_legendary.py`, `test_battle_master.py`, `test_samurai.py`, `attack_roll`, `BarbarianFeatures`, `pick`, `test_attach.py`, `rules/classes/__init__.py`, `_bajo_golpe`, `SpellSlots`, `loader.py`, `test_giant.py`, `test_loader_actions.py`, `test_magic_resistance.py`, `test_mastery.py`, `StormHeraldFeatures`, `_revienta`, `inflict_damage`, `ability_check`, `test_psi_warrior.py`, `_de`, `test_berserker.py`, `test_skills.py`, `test_checks_escapes.py`, `ConditionInstance`, `test_beast.py`, `Abilities`, `test_champion.py`, `check_modifiers`, `test_lair.py`, `test_rune_knight.py`, `test_world_tree.py`, `WildHeartFeatures`, `test_damage.py`, `AttackAction`, `_pj`, `test_eldritch_knight.py`, `_carga`, `saving_throw`, `apply_rune_knight`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `test_conditions.py`, `GiantFeatures`, `helpers/__init__.py`, `test_parry.py`, `consumir_marcas`, `Attack`, `Combatant`, `Puntos de extensión de dnd_sim`, `test_traits.py`, `attack_modifiers`, `test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando`, `Monster`, `apply_psi_warrior`, `test_cavalier.py`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `AttackRange` be split into smaller, more focused modules?**
  _Cohesion score 0.12234042553191489 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `pj_5`, `test_wild_magic.py`, `pj_1`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_ancestral_guardian.py`, `dnd_sim/__init__.py`, `ActionType`, `test_spells.py`, `_trait`, `pj_3`, `test_legendary.py`, `test_battle_master.py`, `ctx_4`, `test_utility.py`, `apply_beast`, `test_samurai.py`, `load_monster`, `attack_roll`, `apply_barbarian`, `test_attach.py`, `test_death.py`, `_bajo_golpe`, `Condition`, `loader.py`, `main.py`, `test_giant.py`, `test_magical.py`, `simulate`, `aplicar_lanzamiento`, `test_magic_resistance.py`, `test_mastery.py`, `_revienta`, `test_psi_warrior.py`, `test_berserker.py`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `test_rune_knight.py`, `abilities_2`, `test_world_tree.py`, `apply_fighter`, `_commanda`, `test_extra_damage.py`, `test_damage.py`, `AttackAction`, `_pj`, `test_eldritch_knight.py`, `_carga`, `saving_throw`, `apply_rune_knight`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `begin_turn`, `test_conditions.py`, `_escudo_partida`, `helpers/__init__.py`, `test_parry.py`, `_marcado`, `test_sustituir_ataque.py`, `_duelo`, `test_zealot.py`, `Combatant`, `test_traits.py`, `attack_modifiers`, `apply_class`, `test_azer.py`, `Monster`, `_RngExplota`, `test_cavalier.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 175 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 175 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.060496067755595885 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `AttackRange`, `pj_5`, `test_wild_magic.py`, `pj_1`, `Condition`, `test_ancestral_guardian.py`, `dnd_sim/__init__.py`, `test_spells.py`, `test_magical.py`, `._anadir_acciones_de_rasgos`, `test_utility.py`, `load_monster`, `test_battle_master.py`, `ctx_4`, `test_legendary.py`, `apply_beast`, `test_samurai.py`, `test_orden_inmunidad_resistencia_vulnerabilidad_con_nonmagical`, `_parchea_campo`, `test_attach.py`, `test_death.py`, `_bajo_golpe`, `SpellSlots`, `loader.py`, `test_giant.py`, `test_magic_resistance.py`, `test_mastery.py`, `_revienta`, `test_psi_warrior.py`, `test_berserker.py`, `test_checks_escapes.py`, `test_beast.py`, `Abilities`, `random`, `test_champion.py`, `test_lair.py`, `test_rune_knight.py`, `abilities_2`, `test_world_tree.py`, `apply_fighter`, `_commanda`, `test_damage.py`, `AttackAction`, `_pj`, `test_eldritch_knight.py`, `PsiBulwarkAction`, `_carga`, `test_area.py`, `apply_rune_knight`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `test_conditions.py`, `_escudo_partida`, `helpers/__init__.py`, `test_parry.py`, `_marcado`, `consumir_marcas`, `test_sustituir_ataque.py`, `_duelo`, `Attack`, `test_zealot.py`, `Combatant`, `test_traits.py`, `attack_modifiers`, `test_azer.py`, `test_cavalier.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
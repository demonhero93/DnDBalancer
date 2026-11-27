# Graph Report - DnDBalancer  (2026-11-27)

## Corpus Check
- 296 files · ~261,231 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4815 nodes · 17532 edges · 170 communities (128 shown, 42 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 2193 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d0abd6b4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pick
- spell_parser.py
- AttackRange
- attack_roll
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- model/actions.py
- rogue.py
- test_spells.py
- ZealotFeatures
- test_skills.py
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- dnd_sim/__init__.py
- test_samurai.py
- test_races.py
- test_psi_warrior.py
- .alive
- attack_damage.py
- apply_barbarian
- test_conditions.py
- parse_usage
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
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- TurnResources
- test_mastery.py
- Abilities
- condition_parser.py
- StormHeraldFeatures
- test_parry.py
- TelekineticMasterAction
- Any
- _ataque_carga
- _con_estilo
- parse_escape
- test_checks_escapes.py
- dorado_datos.py
- random
- _ctx
- test_condition_immunities.py
- apply_rogue
- test_champion.py
- argparse
- test_arquitectura.py
- test_loader_actions.py
- _marcado
- .is_hostile_to
- test_rune_knight.py
- test_area.py
- LegendaryState
- test_world_tree.py
- Regeneration
- WildHeartFeatures
- apply_fighter
- Spellcasting
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- hooks
- test_sneak_attack.py
- RollMode
- Trait
- PsiBulwarkAction
- .on_turn_start
- test_backgrounds.py
- typing
- test_martial_advantage.py
- encounter.py
- loader.py
- test_hechizos_pj.py
- json
- multiattack_parser.py
- aplicar_lanzamiento
- .on_turn_start
- dorado.py
- pj
- ConditionTracker
- test_storm_herald.py
- run_combat
- capas.py
- _de
- SpellcastingDef
- build_spell_actions
- test_sustituir_ataque.py
- parse_traits
- test_azer.py
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- _player
- roll_initiative
- DnD Sim
- roll_modifiers.py
- apply_psi_warrior
- Condition
- apply_class
- race_parser.py
- _RngFalla
- test_multiattack.py
- RuneKnightFeatures
- Monster
- RogueFeatures
- load_monster
- estado.py
- test_undead_fortitude.py
- ctx_recursos
- test_cavalier.py
- pathlib
- roll_dice
- apply_cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- inflict_damage
- CombatState
- apply_condition
- Any
- normalize_ability
- _trait
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- conditions.py
- load_lair
- Combatant
- _RngBajo
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Attack` - 260 edges
3. `Condition` - 254 edges
4. `Monster` - 233 edges
5. `attack_roll()` - 209 edges
6. `AttackRange` - 204 edges
7. `apply_condition()` - 193 edges
8. `apply_fighter()` - 167 edges
9. `RollMode` - 146 edges
10. `pick()` - 143 edges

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

## Communities (170 total, 42 thin omitted)

### Community 0 - "pick"
Cohesion: 0.04
Nodes (16): pick(), sample(), _en_5_pies(), _armas_propias(), asignar_maestrias(), _cobertura(), _es_aliado_vivo(), _orden_tamano() (+8 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 2 - "AttackRange"
Cohesion: 0.12
Nodes (35): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones() (+27 more)

### Community 3 - "attack_roll"
Cohesion: 0.11
Nodes (14): attack_roll(), _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _mode_tag(), _oportunidad_contra_bando() (+6 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.05
Nodes (29): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+21 more)

### Community 5 - "_mon"
Cohesion: 0.12
Nodes (36): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara() (+28 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "model/actions.py"
Cohesion: 0.04
Nodes (34): valid_targets(), _check_fields(), _construir(), _error(), actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque() (+26 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.14
Nodes (45): parse_spell(), spell_action(), abilities(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion() (+37 more)

### Community 10 - "ZealotFeatures"
Cohesion: 0.11
Nodes (3): _en_60_pies(), _es_aliado(), ZealotFeatures

### Community 11 - "test_skills.py"
Cohesion: 0.04
Nodes (36): normalize_skill(), skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+28 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (23): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), ctx_basico(), _mon() (+15 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.05
Nodes (90): apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+82 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.10
Nodes (48): _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+40 more)

### Community 16 - "ctx_runas"
Cohesion: 0.09
Nodes (28): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+20 more)

### Community 17 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (44): ActionType, AttackAction, AttackEntry, BarbarianFeatures, ExtendRageAction, RageAction, apply_battlerager(), BattleragerFeatures (+36 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "test_races.py"
Cohesion: 0.12
Nodes (21): Race, load_race(), parse_race(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida(), test_apply_race_habilidad_fuera_de_las_opciones_es_error() (+13 more)

### Community 20 - "test_psi_warrior.py"
Cohesion: 0.09
Nodes (49): psionic_dice_count(), _amiga(), _ataca(), _bajo_golpe(), _guardado(), _parchea_campo(), _parchea_golpe(), _psi() (+41 more)

### Community 21 - ".alive"
Cohesion: 0.10
Nodes (5): _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction, _avisar_ataque_especial_marca(), Cavalier (XGE)

### Community 22 - "attack_damage.py"
Cohesion: 0.11
Nodes (15): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+7 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (57): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+49 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.11
Nodes (39): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+31 more)

### Community 25 - "parse_usage"
Cohesion: 0.13
Nodes (13): _resistencia_legendaria(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso() (+5 more)

### Community 26 - "test_attach.py"
Cohesion: 0.16
Nodes (29): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "helpers/__init__.py"
Cohesion: 0.12
Nodes (19): apply_beast(), test_apply_beast_sin_clase_da_value_error(), barbaro(), contexto(), ctx_quieto(), ctx_semilla(), _espada(), furia() (+11 more)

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
Cohesion: 0.10
Nodes (13): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+5 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.11
Nodes (16): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_copias_de_un_monstruo_tienen_estado_independiente() (+8 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (17): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+9 more)

### Community 38 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.23
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 39 - "TurnResources"
Cohesion: 0.17
Nodes (24): TurnResources, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+16 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "Abilities"
Cohesion: 0.10
Nodes (29): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+21 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "_con_estilo"
Cohesion: 0.22
Nodes (16): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng() (+8 more)

### Community 49 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (62): EscapeCheck, begin_turn(), ctx_5(), _espada_fija(), pj_guerrero500(), pj_regeneracion(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), _ataque() (+54 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.23
Nodes (17): AttackModifiers, _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones() (+9 more)

### Community 53 - "_ctx"
Cohesion: 0.13
Nodes (58): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+50 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.14
Nodes (15): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+7 more)

### Community 57 - "apply_rogue"
Cohesion: 0.16
Nodes (20): apply_rogue(), CheckModifiers, test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_apply_rogue_acepta_las_habilidades_de_la_lista(), test_apply_rogue_anade_el_rasgo_picaro(), test_apply_rogue_anade_herramientas_de_ladron(), test_apply_rogue_asigna_maestria_a_dos_armas_o_menos(), test_apply_rogue_asigna_salvaciones_de_destreza_e_inteligencia() (+12 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (44): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+36 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 63 - "_marcado"
Cohesion: 0.22
Nodes (15): _marca_con(), _marcado(), _mods(), _RngSi, test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan(), test_muerto_el_marcador_anula_la_marca() (+7 more)

### Community 64 - ".is_hostile_to"
Cohesion: 0.13
Nodes (5): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _notify_damage_taken(), Rune Knight (TCE)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.04
Nodes (77): rune_uses(), runes_known_count(), apply_rune_knight(), _accion_storm(), _escudo_partida(), _invocada(), _nube_partida(), _parchea_escudo() (+69 more)

### Community 66 - "test_area.py"
Cohesion: 0.23
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.08
Nodes (24): _decision(), _elige_candidato(), espia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_cura_al_propio_barbaro() (+16 more)

### Community 69 - "Regeneration"
Cohesion: 0.13
Nodes (4): _mark_dead_if_down(), _es_radiante(), _guardar_salvacion(), Regeneration

### Community 70 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (32): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 72 - "Spellcasting"
Cohesion: 0.11
Nodes (14): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _spell_data(), _spellcasting() (+6 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "hooks"
Cohesion: 0.15
Nodes (10): _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_sin_subclase_no_hay_hooks_de_furia(), test_el_motor_reconoce_el_hook_grant_attack_modifiers() (+2 more)

### Community 77 - "test_sneak_attack.py"
Cohesion: 0.25
Nodes (13): _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados(), test_sneak_attack_requiere_arma_finesse_o_a_distancia() (+5 more)

### Community 78 - "RollMode"
Cohesion: 0.12
Nodes (33): RollMode, save_modifiers(), _resolve_mode_str(), saving_throw(), _objetivo(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan() (+25 more)

### Community 79 - "Trait"
Cohesion: 0.02
Nodes (31): __dir__(), __getattr__(), proficiency_bonus(), Attach, _en_5_pies(), _es_aliado(), FighterFeatures, _rasgo() (+23 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.13
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "typing"
Cohesion: 0.03
Nodes (19): ability_mod(), normalize_tool(), DamageType, parse_damage_type(), _clean(), WeaponAttackAction, CombatantType, _habilitar_armas_naturales() (+11 more)

### Community 84 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 85 - "encounter.py"
Cohesion: 0.09
Nodes (18): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+10 more)

### Community 86 - "loader.py"
Cohesion: 0.13
Nodes (10): parse_attach_effects(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders(), build_save_effect(), damage_dice_of(), damage_options() (+2 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.15
Nodes (18): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+10 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 89 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 90 - "aplicar_lanzamiento"
Cohesion: 0.21
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024)

### Community 91 - ".on_turn_start"
Cohesion: 0.18
Nodes (3): _aliados_heridos(), _cd_ataque(), _en_10_pies()

### Community 92 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 93 - "pj"
Cohesion: 0.26
Nodes (8): RuneInvokeAction, test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _prueba(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_rune_invoke_no_elegible_sin_accion_sin_usos_y_sin_runas(), test_una_invocacion_por_runa_aunque_en_nivel_15_haya_dos_usos(), pj()

### Community 95 - "test_storm_herald.py"
Cohesion: 0.06
Nodes (50): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_rechaza_entorno_desconocido() (+42 more)

### Community 96 - "run_combat"
Cohesion: 0.11
Nodes (23): run_combat(), _summarize_damage(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos() (+15 more)

### Community 97 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 98 - "_de"
Cohesion: 0.06
Nodes (4): _armas_melee_de(), _objetivos_impel(), _contexto(), _de()

### Community 99 - "SpellcastingDef"
Cohesion: 0.08
Nodes (19): spell_slots_for(), SpellcastingDef, SubclassDef, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+11 more)

### Community 100 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 102 - "parse_traits"
Cohesion: 0.15
Nodes (10): _build_traits(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+2 more)

### Community 103 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 104 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 105 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.09
Nodes (34): D20Result, Attack, AtaqueSustituido, Arcane Archer (XGE), test_alma_bestial_flag_magical_existe(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia() (+26 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (63): _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma(), _guarda_con(), stub() (+55 more)

### Community 108 - "_player"
Cohesion: 0.27
Nodes (8): _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga(), test_politica_elige_el_aliento_aproximadamente_un_tercio_cuando_esta_cargado(), test_random_policy_no_elige_una_accion_agotada(), test_reproducibilidad_con_recarga_y_area()

### Community 109 - "roll_initiative"
Cohesion: 0.27
Nodes (9): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+1 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (43): _avisar_ganchos_de_turno(), attack_modifiers(), check_modifiers(), cobertura_bulwark_activa(), _condiciones(), _hooks(), _instancias(), modificar_prueba() (+35 more)

### Community 112 - "apply_psi_warrior"
Cohesion: 0.29
Nodes (5): apply_psi_warrior(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 113 - "Condition"
Cohesion: 0.11
Nodes (41): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+33 more)

### Community 114 - "apply_class"
Cohesion: 0.08
Nodes (31): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_los_tres_entornos() (+23 more)

### Community 115 - "race_parser.py"
Cohesion: 0.25
Nodes (3): _skill_name(), _spells_from_description(), _trait_skills()

### Community 116 - "_RngFalla"
Cohesion: 0.14
Nodes (20): consumir_marcas(), _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate() (+12 more)

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.06
Nodes (68): Monster, CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_arcane_shot_crea_usos_por_nivel() (+60 more)

### Community 121 - "RogueFeatures"
Cohesion: 0.15
Nodes (3): _es_arma_apta(), _rasgo(), RogueFeatures

### Community 122 - "load_monster"
Cohesion: 0.06
Nodes (42): _armor_class_value(), load_monster(), apply_damage_modifiers(), _is_petrified(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+34 more)

### Community 123 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 125 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 126 - "test_cavalier.py"
Cohesion: 0.19
Nodes (12): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+4 more)

### Community 127 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 128 - "roll_dice"
Cohesion: 0.06
Nodes (7): d20(), roll_d20(), roll_dice(), CallTheHuntBonus, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 129 - "apply_cavalier"
Cohesion: 0.18
Nodes (11): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_bonus_proficiency_sin_candidatas_no_cambia_nada() (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "inflict_damage"
Cohesion: 0.09
Nodes (23): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _notify_damage_dealt(), _salvar_a_cero() (+15 more)

### Community 135 - "apply_condition"
Cohesion: 0.07
Nodes (29): apply_condition(), _as_condition(), _condicion_bloqueada(), end_turn(), _label(), remove_condition(), test_giant_stature_amplia_el_limite_de_agarrar(), test_nivel_3_no_recibe_elemental_cleaver_ni_mighty_impel() (+21 more)

### Community 138 - "_trait"
Cohesion: 0.09
Nodes (42): second_wind_uses(), _check_fallada(), _fighter(), _mods(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind() (+34 more)

### Community 140 - "conditions.py"
Cohesion: 0.05
Nodes (28): log_line(), _log_target(), attempt_escapes(), _contar(), _queda_accion(), _accion_utilizable(), _acciones_asequibles(), _contar_accion() (+20 more)

### Community 141 - "load_lair"
Cohesion: 0.40
Nodes (3): load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 142 - "Combatant"
Cohesion: 0.14
Nodes (10): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+2 more)

## Knowledge Gaps
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `pick`, `spell_parser.py`, `AttackRange`, `_mon`, `apply_condition`, `Any`, `model/actions.py`, `test_spells.py`, `test_skills.py`, `conditions.py`, `test_utility.py`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `ctx_runas`, `test_samurai.py`, `test_psi_warrior.py`, `.alive`, `attack_damage.py`, `test_conditions.py`, `test_attach.py`, `helpers/__init__.py`, `SpellSlots`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `Abilities`, `condition_parser.py`, `StormHeraldFeatures`, `test_parry.py`, `TelekineticMasterAction`, `_ataque_carga`, `test_checks_escapes.py`, `_ctx`, `test_condition_immunities.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `test_legendary.py`, `LegendaryState`, `test_world_tree.py`, `WildHeartFeatures`, `Spellcasting`, `test_superior_invisibility.py`, `test_sneak_attack.py`, `RollMode`, `Trait`, `PsiBulwarkAction`, `typing`, `loader.py`, `test_hechizos_pj.py`, `ConditionTracker`, `test_storm_herald.py`, `run_combat`, `_de`, `Attack`, `roll_modifiers.py`, `_RngFalla`, `RuneKnightFeatures`, `Monster`, `load_monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.043571237636995455 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `attack_roll`, `_mon`, `test_ancestral_guardian.py`, `model/actions.py`, `test_spells.py`, `_trait`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_skills.py`, `test_legendary.py`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `test_samurai.py`, `test_utility.py`, `test_psi_warrior.py`, `attack_damage.py`, `apply_barbarian`, `test_conditions.py`, `parse_usage`, `test_attach.py`, `test_death.py`, `helpers/__init__.py`, `main.py`, `test_giant.py`, `legendary_parser.py`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `TurnResources`, `test_mastery.py`, `Abilities`, `test_parry.py`, `_ataque_carga`, `test_checks_escapes.py`, `random`, `_ctx`, `apply_rogue`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `test_world_tree.py`, `apply_fighter`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `RollMode`, `Trait`, `typing`, `loader.py`, `test_hechizos_pj.py`, `multiattack_parser.py`, `test_storm_herald.py`, `run_combat`, `parse_traits`, `test_azer.py`, `roll_modifiers.py`, `Condition`, `_RngFalla`, `Monster`, `load_monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08562367864693446 - nodes in this community are weakly interconnected._
- **Why does `AttackRange` connect `AttackRange` to `pick`, `test_wild_magic.py`, `_mon`, `apply_condition`, `conditions.py`, `test_utility.py`, `test_battle_master.py`, `ctx_runas`, `dnd_sim/__init__.py`, `test_samurai.py`, `.alive`, `apply_barbarian`, `test_conditions.py`, `RngExplota`, `helpers/__init__.py`, `BeastFeatures`, `main.py`, `test_giant.py`, `legendary_parser.py`, `TurnResources`, `_ataque_carga`, `test_checks_escapes.py`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `test_world_tree.py`, `WildHeartFeatures`, `apply_fighter`, `RollMode`, `Trait`, `typing`, `test_storm_herald.py`, `_de`, `test_sustituir_ataque.py`, `Attack`, `test_zealot.py`, `roll_modifiers.py`, `_RngFalla`, `Monster`, `RogueFeatures`, `test_cavalier.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
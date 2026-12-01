# Graph Report - DnDBalancer  (2026-12-01)

## Corpus Check
- 323 files · ~284,093 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5250 nodes · 19960 edges · 155 communities (142 shown, 13 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3105 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4f93cff8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- spell_parser.py
- test_berserker.py
- apply_condition
- test_wild_magic.py
- _pj
- test_ancestral_guardian.py
- RogueFeatures
- test_storm_herald.py
- test_spells.py
- _de
- Any
- run_combat
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- PJSpellAction
- SpellSlots
- test_samurai.py
- test_races.py
- _ejecuta
- test_inquisitive_fighting.py
- dnd_sim/__init__.py
- apply_barbarian
- _commanda
- load_monster
- test_attach.py
- RngExplota
- test_death.py
- CombatContext
- fighter.py
- apply_rogue
- BeastFeatures
- main.py
- test_skills.py
- puntos.py
- damage_mitigation.py
- attack_modifiers
- apply_inquisitive
- _mon
- test_mastery.py
- _revienta
- condition_parser.py
- encounter.py
- attack_roll
- TelekineticMasterAction
- ZealotFeatures
- test_assassin_primera_ronda.py
- .alive
- test_magic_resistance.py
- apply_cavalier
- dorado_datos.py
- helpers/__init__.py
- test_beast.py
- Condition
- ability_check
- test_champion.py
- pathlib
- json
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- MastermindFeatures
- test_rune_knight.py
- SaveDamage
- test_lair.py
- test_multiattack.py
- _lista
- ArcaneArcherFeatures
- apply_fighter
- GiantsMightAction
- test_extra_damage.py
- TurnResources
- test_assassin_envenom.py
- ConditionInstance
- AreaSaveAction
- combat/attack.py
- inflict_damage
- PsiBulwarkAction
- Trait
- test_backgrounds.py
- _marcado
- test_conditions.py
- attack_damage.py
- _ataque_carga
- test_cavalier.py
- StormHeraldFeatures
- test_world_tree.py
- test_sustituir_ataque.py
- capas.py
- Combatant
- legendary_parser.py
- PlayerCharacter
- WildMagicFeatures
- test_assassin_death_strike.py
- pick
- BarbarianFeatures
- loader.py
- test_psi_warrior.py
- test_superior_invisibility.py
- saving_throw
- _con_estilo
- roll_modifiers.py
- test_undead_fortitude.py
- RollMode
- test_zealot.py
- psionic_dice_count
- apply_assassin
- DnD Sim
- Spellcasting
- _escudo_partida
- WildHeartFeatures
- test_condition_immunities.py
- test_martial_advantage.py
- test_battle_master.py
- ctx_runas
- random
- legendary.py
- Monster
- ActionUsage
- multiattack_parser.py
- _ctx
- RuneKnightFeatures
- begin_turn
- DamageType
- normalize_skill
- contexto
- test_arquitectura.py
- AGENTS.md — DnDBalancer / dnd_sim
- actor_is_alive
- build_spell_actions
- test_devious_strikes.py
- parse_usage
- apply_rune_knight
- _trait
- PsiWarriorFeatures
- _nube_partida
- apply_class
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- .on_turn_start
- verificar.py
- test_traits.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- pj
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- dorado.py
- Receta para añadir una subclase del Rogue
- _estado
- __getattr__
- argparse
- hooks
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
9. `pick()` - 169 edges
10. `apply_fighter()` - 167 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (155 total, 13 thin omitted)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.10
Nodes (34): _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "apply_condition"
Cohesion: 0.07
Nodes (52): has_escape_text(), parse_escape(), _skills_for(), apply_condition(), attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque() (+44 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (31): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion() (+23 more)

### Community 5 - "_pj"
Cohesion: 0.05
Nodes (72): AttackRange, Attack, test_brutal_strike_2d10_desde_nivel_17(), test_brutal_strike_renuncia_a_la_ventaja_y_paga_1d10(), test_brutal_strike_sin_fue_no_aplica(), test_furia_bonus_de_dano_solo_con_fue(), test_maestria_del_bárbaro_elige_tres_armas(), test_maestria_del_bárbaro_pool_pequeño_elige_todas() (+64 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.20
Nodes (21): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia() (+13 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.06
Nodes (15): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, Alta, DUDAS DE REGLA, Escenario dorado (+7 more)

### Community 8 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (41): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+33 more)

### Community 9 - "test_spells.py"
Cohesion: 0.17
Nodes (40): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+32 more)

### Community 10 - "_de"
Cohesion: 0.05
Nodes (12): GiantFeatures, _objetivos_impel(), _contexto(), _de(), ActionSurgeAction, SecondWindAction, _rasgo(), BattleMasterRallyAction (+4 more)

### Community 11 - "Any"
Cohesion: 0.08
Nodes (4): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), Rune Knight (TCE)

### Community 12 - "run_combat"
Cohesion: 0.20
Nodes (19): run_combat(), ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción() (+11 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (53): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+45 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (33): spell_slots_for(), SpellcastingDef, ClassDef, aplicar_lanzamiento(), PCSpellcasting, hechizo_soportado(), preparar_hechizos(), _legal() (+25 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _sustituir_ataque_por_hechizo(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "PJSpellAction"
Cohesion: 0.11
Nodes (13): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: pendientes reales, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 17 - "SpellSlots"
Cohesion: 0.15
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "_ejecuta"
Cohesion: 0.23
Nodes (12): _ejecuta(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez(), test_goading_attack_marca_al_objetivo_si_falla_la_salvacion(), test_goading_attack_no_marca_si_pasa_la_salvacion(), test_menacing_attack_asusta_si_falla_la_salvacion_de_sabiduria(), test_menacing_attack_no_asusta_si_pasa_la_salvacion() (+4 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.11
Nodes (29): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+21 more)

### Community 22 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (27): ability_mod(), CombatantType, ExtendRageAction, AncestralGuardianFeatures, apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque() (+19 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (65): _clamp(), extra_attacks_for(), rage_uses(), MultiattackAction, apply_barbarian(), RageAction, apply_beast(), _habilitar_armas_naturales() (+57 more)

### Community 24 - "_commanda"
Cohesion: 0.15
Nodes (19): test_decision_no_no_gasta_uso(), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+11 more)

### Community 25 - "load_monster"
Cohesion: 0.10
Nodes (22): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+14 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.13
Nodes (27): _bajo_ataque(), _defiende(), _parchea_warding(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+19 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "CombatContext"
Cohesion: 0.06
Nodes (19): CombatContext, _log(), remove_invisibility_on_action(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction, SpellFixedDamageAction (+11 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (33): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+25 more)

### Community 31 - "apply_rogue"
Cohesion: 0.07
Nodes (61): normalize_tool(), apply_rogue(), apply_mastermind(), CheckModifiers, Master of Intrigue (3), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin() (+53 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_skills.py"
Cohesion: 0.08
Nodes (17): ctx_skills(), _SoloMod, test_ability_check_no_suma_competencia_de_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_las_competencias_de_habilidad_se_normalizan(), test_normalize_skill_acepta_espacios_y_spanish() (+9 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "damage_mitigation.py"
Cohesion: 0.21
Nodes (4): _hooks(), _liberar_turno_extra(), _mitigacion_de_otros(), _salvar_a_cero()

### Community 37 - "attack_modifiers"
Cohesion: 0.16
Nodes (26): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+18 more)

### Community 38 - "apply_inquisitive"
Cohesion: 0.06
Nodes (12): apply_inquisitive(), InquisitiveFeatures, Insightful Fighting (3), _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive(), test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto(), test_inquisitive_activa_los_rasgos_por_nivel(), test_inquisitive_exige_la_clase_picaro() (+4 more)

### Community 39 - "_mon"
Cohesion: 0.13
Nodes (35): _mon(), _mods(), _pick_fijo(), espia(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico(), test_bear_concede_las_resistencias_elementales_durante_la_furia() (+27 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 43 - "encounter.py"
Cohesion: 0.07
Nodes (21): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+13 more)

### Community 44 - "attack_roll"
Cohesion: 0.27
Nodes (20): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (16): _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto() (+8 more)

### Community 46 - "ZealotFeatures"
Cohesion: 0.10
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.09
Nodes (28): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), unerring_eye_uses() (+20 more)

### Community 48 - ".alive"
Cohesion: 0.11
Nodes (5): _armas_melee_de(), CavalierMarkAttackAction, _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), Cavalier (XGE)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.14
Nodes (19): save_modifiers(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan(), test_el_aliento_del_dragon_no_es_magico() (+11 more)

### Community 50 - "apply_cavalier"
Cohesion: 0.15
Nodes (13): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+5 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "helpers/__init__.py"
Cohesion: 0.13
Nodes (23): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+15 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (88): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+80 more)

### Community 54 - "Condition"
Cohesion: 0.11
Nodes (25): Condition, _mods_objetivo(), ctx_quieto(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+17 more)

### Community 57 - "ability_check"
Cohesion: 0.11
Nodes (15): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+7 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (48): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+40 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "json"
Cohesion: 0.16
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 64 - "MastermindFeatures"
Cohesion: 0.07
Nodes (10): MastermindFeatures, MasterOfTacticsAction, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13) (+2 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (32): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+24 more)

### Community 66 - "SaveDamage"
Cohesion: 0.15
Nodes (25): _check_fields(), _construir(), _error(), AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat() (+17 more)

### Community 67 - "test_lair.py"
Cohesion: 0.07
Nodes (34): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "_lista"
Cohesion: 0.14
Nodes (13): eldritch_knight_prepared(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador() (+5 more)

### Community 70 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (36): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _action_surge(), _pj_con_armas(), _RngBajo, test_action_surge_como_maximo_un_vez_por_turno() (+28 more)

### Community 72 - "GiantsMightAction"
Cohesion: 0.15
Nodes (13): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset() (+5 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "TurnResources"
Cohesion: 0.18
Nodes (11): SaveAction, TurnResources, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo() (+3 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "ConditionInstance"
Cohesion: 0.10
Nodes (8): _as_condition(), _condicion_bloqueada(), ConditionInstance, ConditionTracker, _contar(), _dano_de_envenom(), _queda_accion(), test_implicaciones_de_las_condiciones()

### Community 78 - "combat/attack.py"
Cohesion: 0.10
Nodes (14): _actualizar_distancia(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte(), _oportunidad_contra_bando() (+6 more)

### Community 79 - "inflict_damage"
Cohesion: 0.04
Nodes (32): __dir__(), roll_dice(), parse_damage_type(), log_line(), proficiency_bonus(), sample(), valid_targets(), ActionType (+24 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 81 - "Trait"
Cohesion: 0.02
Nodes (19): Attach, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante() (+11 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 84 - "test_conditions.py"
Cohesion: 0.07
Nodes (62): Abilities, end_turn(), _label(), RepeatSave, resolve_attack_range(), ctx_5(), _ataque(), _data() (+54 more)

### Community 85 - "attack_damage.py"
Cohesion: 0.11
Nodes (13): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede() (+5 more)

### Community 86 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 87 - "test_cavalier.py"
Cohesion: 0.16
Nodes (22): _accion_marca(), _cargar_main(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero() (+14 more)

### Community 88 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 89 - "test_world_tree.py"
Cohesion: 0.09
Nodes (23): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+15 more)

### Community 90 - "test_sustituir_ataque.py"
Cohesion: 0.24
Nodes (6): _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 92 - "Combatant"
Cohesion: 0.09
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, CombatState (+4 more)

### Community 93 - "legendary_parser.py"
Cohesion: 0.07
Nodes (20): parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary() (+12 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.08
Nodes (32): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, apply_damage_modifiers() (+24 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.10
Nodes (7): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _sombra(), _teletransporte(), WildMagicFeatures

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (28): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+20 more)

### Community 97 - "pick"
Cohesion: 0.03
Nodes (17): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures (+9 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 99 - "loader.py"
Cohesion: 0.07
Nodes (25): normalize_ability(), doblar_dados(), parse_attach_effects(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _extract_multiattack_alternatives(), _norm_name() (+17 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (21): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+13 more)

### Community 101 - "test_superior_invisibility.py"
Cohesion: 0.10
Nodes (27): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+19 more)

### Community 102 - "saving_throw"
Cohesion: 0.06
Nodes (22): d20(), roll_d20(), _log_target(), _furia_de(), legendary_resistance(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion() (+14 more)

### Community 103 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 104 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (13): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _modificar_tirada(), _mods_atacante(), _mods_fijos() (+5 more)

### Community 105 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 106 - "RollMode"
Cohesion: 0.09
Nodes (32): D20Result, RollMode, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _bm(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido() (+24 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (73): rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, test_rage_damage_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia(), _accion(), _decision() (+65 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "apply_assassin"
Cohesion: 0.11
Nodes (12): apply_assassin(), AssassinFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), test_apply_assassin_activa_el_kit_de_envenenador(), test_apply_assassin_equivale_a_apply_class() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.16
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.11
Nodes (18): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+10 more)

### Community 113 - "WildHeartFeatures"
Cohesion: 0.11
Nodes (7): apply_wild_heart(), _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones()

### Community 114 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (16): ConditionAction, test_la_resistencia_funciona_en_todas_las_rutas(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+8 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.06
Nodes (78): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _completa() (+70 more)

### Community 117 - "ctx_runas"
Cohesion: 0.12
Nodes (17): modificar_salvacion(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados() (+9 more)

### Community 118 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 119 - "legendary.py"
Cohesion: 0.13
Nodes (10): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), LegendaryAction, _presupuesto() (+2 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+76 more)

### Community 121 - "ActionUsage"
Cohesion: 0.10
Nodes (23): ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 122 - "multiattack_parser.py"
Cohesion: 0.22
Nodes (4): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 123 - "_ctx"
Cohesion: 0.13
Nodes (39): _ctx(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+31 more)

### Community 124 - "RuneKnightFeatures"
Cohesion: 0.12
Nodes (5): runic_shield_uses(), RuneKnightFeatures, _rune(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_tabla_runic_shield_uses_es_el_bonificador_de_competencia()

### Community 125 - "begin_turn"
Cohesion: 0.18
Nodes (16): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+8 more)

### Community 126 - "DamageType"
Cohesion: 0.16
Nodes (13): DamageType, RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto() (+5 more)

### Community 127 - "normalize_skill"
Cohesion: 0.24
Nodes (4): _clean(), normalize_skill(), _elegir_expertise(), _validar_habilidades()

### Community 128 - "contexto"
Cohesion: 0.32
Nodes (17): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+9 more)

### Community 129 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "actor_is_alive"
Cohesion: 0.18
Nodes (3): actor_is_alive(), _en_accion_de_ataque(), _living_enemies()

### Community 132 - "build_spell_actions"
Cohesion: 0.22
Nodes (11): load_class_spell_list(), build_spell_actions(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio() (+3 more)

### Community 133 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 134 - "parse_usage"
Cohesion: 0.17
Nodes (7): _declara_uso(), _entradas(), _usage(), parse_usage(), UnknownUsageError, test_usage_parser_cada_tipo(), test_usage_parser_tipo_desconocido_avisa()

### Community 135 - "apply_rune_knight"
Cohesion: 0.14
Nodes (11): rune_uses(), apply_rune_knight(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion(), test_pasivos_y_bonus_proficiencies_congelados_sin_efecto() (+3 more)

### Community 136 - "_trait"
Cohesion: 0.10
Nodes (41): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_reenvía_el_estilo_de_combate() (+33 more)

### Community 138 - "_nube_partida"
Cohesion: 0.17
Nodes (12): runes_known_count(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+4 more)

### Community 139 - "apply_class"
Cohesion: 0.11
Nodes (24): apply_class(), _params_de(), test_apply_class_equivalente_a_apply_battle_master(), test_registro_de_subclase_requiere_nivel_3(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue() (+16 more)

### Community 140 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.21
Nodes (12): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+4 more)

### Community 141 - ".on_turn_start"
Cohesion: 0.20
Nodes (3): _aliados_heridos(), _cd_ataque(), _en_10_pies()

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (30): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+22 more)

### Community 145 - "pj"
Cohesion: 0.24
Nodes (10): _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance() (+2 more)

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 150 - "_estado"
Cohesion: 0.67
Nodes (3): _estado(), test_el_estado_legendario_rellena_gasta_y_reinicia(), test_use_probability_medio_se_usa_about_50_por_ciento()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 175 - "hooks"
Cohesion: 0.16
Nodes (10): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), daño_base_arma() (+2 more)

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_berserker.py`, `apply_condition`, `test_wild_magic.py`, `build_spell_actions`, `test_ancestral_guardian.py`, `apply_rune_knight`, `test_storm_herald.py`, `_trait`, `_nube_partida`, `apply_class`, `run_combat`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `test_traits.py`, `pj`, `test_samurai.py`, `test_races.py`, `dnd_sim/__init__.py`, `apply_barbarian`, `_commanda`, `test_attach.py`, `RngExplota`, `test_death.py`, `apply_rogue`, `test_skills.py`, `attack_modifiers`, `apply_inquisitive`, `_mon`, `_revienta`, `encounter.py`, `attack_roll`, `TelekineticMasterAction`, `hooks`, `test_magic_resistance.py`, `apply_cavalier`, `test_beast.py`, `Condition`, `ability_check`, `test_champion.py`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `test_multiattack.py`, `_lista`, `apply_fighter`, `GiantsMightAction`, `test_extra_damage.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_conditions.py`, `test_cavalier.py`, `test_world_tree.py`, `test_sustituir_ataque.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `_con_estilo`, `roll_modifiers.py`, `test_undead_fortitude.py`, `RollMode`, `test_zealot.py`, `Spellcasting`, `_escudo_partida`, `WildHeartFeatures`, `test_condition_immunities.py`, `test_martial_advantage.py`, `test_battle_master.py`, `ctx_runas`, `random`, `Monster`, `_ctx`, `RuneKnightFeatures`, `begin_turn`, `DamageType`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `contexto`, `apply_condition`, `build_spell_actions`, `_pj`, `test_devious_strikes.py`, `test_storm_herald.py`, `_trait`, `_nube_partida`, `test_spells.py`, `run_combat`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `test_traits.py`, `SpellSlots`, `test_samurai.py`, `Receta para añadir una subclase del Rogue`, `._anadir_acciones_de_rasgos`, `dnd_sim/__init__.py`, `test_inquisitive_fighting.py`, `_commanda`, `load_monster`, `test_attach.py`, `RngExplota`, `test_death.py`, `apply_rogue`, `attack_modifiers`, `_mon`, `test_mastery.py`, `_revienta`, `attack_roll`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `helpers/__init__.py`, `test_beast.py`, `Condition`, `test_champion.py`, `test_rune_knight.py`, `SaveDamage`, `test_lair.py`, `apply_fighter`, `GiantsMightAction`, `TurnResources`, `test_assassin_envenom.py`, `inflict_damage`, `PsiBulwarkAction`, `_marcado`, `test_conditions.py`, `attack_damage.py`, `_ataque_carga`, `test_cavalier.py`, `test_sustituir_ataque.py`, `Combatant`, `PlayerCharacter`, `test_assassin_death_strike.py`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `roll_modifiers.py`, `test_undead_fortitude.py`, `RollMode`, `psionic_dice_count`, `_escudo_partida`, `test_condition_immunities.py`, `test_martial_advantage.py`, `test_battle_master.py`, `ctx_runas`, `_ctx`, `DamageType`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07624113475177305 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `spell_parser.py`, `test_berserker.py`, `apply_condition`, `_pj`, `RogueFeatures`, `test_storm_herald.py`, `test_spells.py`, `_de`, `run_combat`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `SpellSlots`, `test_samurai.py`, `_ejecuta`, `test_inquisitive_fighting.py`, `dnd_sim/__init__.py`, `apply_barbarian`, `test_attach.py`, `CombatContext`, `apply_rogue`, `test_skills.py`, `attack_modifiers`, `apply_inquisitive`, `_mon`, `test_mastery.py`, `condition_parser.py`, `encounter.py`, `attack_roll`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `test_beast.py`, `ability_check`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `test_lair.py`, `ArcaneArcherFeatures`, `test_assassin_envenom.py`, `ConditionInstance`, `inflict_damage`, `PsiBulwarkAction`, `Trait`, `_marcado`, `test_conditions.py`, `_ataque_carga`, `test_cavalier.py`, `StormHeraldFeatures`, `test_world_tree.py`, `Combatant`, `legendary_parser.py`, `PlayerCharacter`, `test_assassin_death_strike.py`, `pick`, `BarbarianFeatures`, `loader.py`, `test_psi_warrior.py`, `test_superior_invisibility.py`, `saving_throw`, `roll_modifiers.py`, `RollMode`, `psionic_dice_count`, `Spellcasting`, `WildHeartFeatures`, `test_condition_immunities.py`, `test_battle_master.py`, `ctx_runas`, `Monster`, `_ctx`, `RuneKnightFeatures`, `begin_turn`, `contexto`, `test_devious_strikes.py`, `PsiWarriorFeatures`, `test_traits.py`, `hooks`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
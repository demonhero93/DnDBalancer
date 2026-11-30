# Graph Report - DnDBalancer  (2026-11-30)

## Corpus Check
- 317 files · ~277,797 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5141 nodes · 19573 edges · 166 communities (122 shown, 44 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 3063 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `57178cbb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- apply_inquisitive
- spell_parser.py
- AttackRange
- test_battlerager.py
- test_wild_magic.py
- _mon
- test_ancestral_guardian.py
- rules/classes/__init__.py
- attack_damage.py
- test_spells.py
- dnd_sim/__init__.py
- roll_modifiers.py
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- pick
- test_samurai.py
- test_races.py
- psionic_dice_count
- test_inquisitive_fighting.py
- ctx_5
- _pj
- test_conditions.py
- load_monster
- test_attach.py
- test_cavalier.py
- test_death.py
- ActionType
- fighter.py
- GiantsMightAction
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- loader.py
- legendary_parser.py
- damage_mitigation.py
- aplicar_lanzamiento
- test_mastery.py
- _revienta
- condition_parser.py
- Combatant
- test_parry.py
- TelekineticMasterAction
- pj_con_espada
- test_assassin_primera_ronda.py
- begin_turn
- test_magic_resistance.py
- save_modifiers
- dorado_datos.py
- test_devious_strikes.py
- _ctx
- BattleragerFeatures
- apply_rogue
- test_champion.py
- pathlib
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- test_loader_actions.py
- MultiattackAction
- helpers/__init__.py
- test_rune_knight.py
- SaveResult
- test_lair.py
- test_multiattack.py
- apply_eldritch_knight
- WildHeartFeatures
- apply_fighter
- ctx_runas
- test_extra_damage.py
- AncestralGuardianFeatures
- test_assassin_envenom.py
- ConditionInstance
- parse_escape
- combat/attack.py
- inflict_damage
- PsiBulwarkAction
- _resolver_dano_y_efectos
- test_backgrounds.py
- estado.py
- apply_condition
- test_skills.py
- _parse_monster_attacks
- SpellSlots
- BerserkerFeatures
- _de
- eldritch_knight_prepared
- capas.py
- trait_parser.py
- AtaqueSustituido
- PlayerCharacter
- WildMagicFeatures
- test_assassin_death_strike.py
- Puntos de extensión de dnd_sim
- BarbarianFeatures
- warnings
- test_psi_warrior.py
- random
- hooks
- _con_estilo
- .__post_init__
- DamageRecorder
- Attack
- test_zealot.py
- __dir__
- attack_modifiers
- DnD Sim
- Spellcasting
- _escudo_partida
- test_enlarge.py
- test_world_tree.py
- __getattr__
- test_battle_master.py
- Monster
- ActionUsage
- Condition
- test_traits.py
- _invocada
- AGENTS.md — DnDBalancer / dnd_sim
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- normalize_ability
- _trait
- test_arquitectura.py
- apply_rune_knight
- apply_class
- _nube_partida
- verificar.py
- run_combat
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- json
- test_inquisitive_eye_for_weakness.py
- _RngBajo
- ctx_recursos
- argparse
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 268 edges
4. `Attack` - 260 edges
5. `Monster` - 256 edges
6. `apply_condition()` - 219 edges
7. `attack_roll()` - 215 edges
8. `AttackRange` - 204 edges
9. `apply_fighter()` - 167 edges
10. `pick()` - 159 edges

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

## Communities (166 total, 44 thin omitted)

### Community 0 - "apply_inquisitive"
Cohesion: 0.04
Nodes (18): apply_inquisitive(), InquisitiveFeatures, DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos (+10 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 2 - "AttackRange"
Cohesion: 0.06
Nodes (53): AttackRange, RageAction, apply_battlerager(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_berserker(), _golpe_sin_armas() (+45 more)

### Community 3 - "test_battlerager.py"
Cohesion: 0.17
Nodes (22): AttackModifiers, _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda(), test_inflict_damage_absorbe_antes_que_los_pv() (+14 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (32): apply_wild_magic(), _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+24 more)

### Community 5 - "_mon"
Cohesion: 0.05
Nodes (72): apply_storm_herald(), apply_wild_heart(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+64 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.15
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "rules/classes/__init__.py"
Cohesion: 0.05
Nodes (14): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures, apply_assassin(), AssassinFeatures, InsightfulFightingAction, Alta (+6 more)

### Community 8 - "attack_damage.py"
Cohesion: 0.17
Nodes (8): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma()

### Community 9 - "test_spells.py"
Cohesion: 0.11
Nodes (52): build_spell_actions(), parse_spell(), TurnResources, spell_action(), apply_concentration(), pj_guerrero100(), test_el_hechizo_enlarge_es_un_estado_self(), _desde_fixture() (+44 more)

### Community 10 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (19): ability_mod(), CombatState, AttackEntry, Attach, desenganchar(), intentar_desenganche(), _ya_cegado_por(), FighterFeatures (+11 more)

### Community 11 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (14): check_modifiers(), _condiciones(), _eludir_ventaja(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+6 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), ctx_basico(), _mon() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (57): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+49 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (27): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+19 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.13
Nodes (11): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión (+3 more)

### Community 17 - "pick"
Cohesion: 0.02
Nodes (25): pick(), _objetivos_impel(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado() (+17 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "test_races.py"
Cohesion: 0.06
Nodes (32): Race, _cache_path(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+24 more)

### Community 20 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 21 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 22 - "ctx_5"
Cohesion: 0.12
Nodes (25): end_turn(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+17 more)

### Community 23 - "_pj"
Cohesion: 0.05
Nodes (75): rage_uses(), apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+67 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.09
Nodes (48): Abilities, resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load() (+40 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (29): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+21 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (83): cavalier_mark_uses(), warding_maneuver_uses(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main(), _cavalier() (+75 more)

### Community 28 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 29 - "ActionType"
Cohesion: 0.04
Nodes (31): _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque() (+23 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+19 more)

### Community 31 - "GiantsMightAction"
Cohesion: 0.16
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.06
Nodes (30): _clamp(), extra_attacks_for(), rage_damage(), _habilitar_armas_naturales(), apply_giant(), GiantFeatures, MightyImpelAction, test_extra_attacks_desde_nivel_5() (+22 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "loader.py"
Cohesion: 0.11
Nodes (18): parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack() (+10 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.09
Nodes (14): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+6 more)

### Community 38 - "damage_mitigation.py"
Cohesion: 0.19
Nodes (5): _hooks(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero()

### Community 39 - "aplicar_lanzamiento"
Cohesion: 0.16
Nodes (12): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+4 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 43 - "Combatant"
Cohesion: 0.06
Nodes (25): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, combat_finished() (+17 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (16): _armas_de(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto() (+8 more)

### Community 46 - "pj_con_espada"
Cohesion: 0.22
Nodes (18): pj_con_espada(), test_los_ataques_de_hechizo_no_reciben_el_1d4(), test_un_arma_gana_1d4_si_el_lanzador_fue_agrandado_por_el_hechizo(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo() (+10 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.08
Nodes (32): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses() (+24 more)

### Community 48 - "begin_turn"
Cohesion: 0.21
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (23): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+15 more)

### Community 50 - "save_modifiers"
Cohesion: 0.19
Nodes (13): save_modifiers(), _prueba(), _sal(), pj(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_el_rasgo_anade_la_fuente_resistencia_magica(), _datos(), _lich() (+5 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 53 - "_ctx"
Cohesion: 0.10
Nodes (70): WeaponAttackAction, _accion_puas(), test_sin_furia_la_accion_no_se_ofrece(), test_spike_action_can_use_requiere_nivel_3(), test_spike_action_can_use_solo_con_furia(), _barb(), _beast(), _en_furia() (+62 more)

### Community 57 - "apply_rogue"
Cohesion: 0.09
Nodes (47): normalize_tool(), apply_rogue(), CheckModifiers, test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), test_apply_assassin_anade_las_herramientas_con_competencia(), test_apply_assassin_por_debajo_del_nivel_3_da_value_error(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+39 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (42): heroic_rally_amount(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+34 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.15
Nodes (5): MultiattackAction, _sustituir_ataque_por_hechizo(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 64 - "helpers/__init__.py"
Cohesion: 0.20
Nodes (21): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+13 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.10
Nodes (29): _fuego(), _parchea_fuego(), _d20(), _piedra(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca(), test_fire_rune_el_objetivo_muerto_limpia_la_marca() (+21 more)

### Community 66 - "SaveResult"
Cohesion: 0.06
Nodes (44): sample(), _check_fields(), _construir(), _error(), _apply_condition_riders(), _efectos_de_impacto(), _trigger_after_dealing_hit(), AreaSaveAction (+36 more)

### Community 67 - "test_lair.py"
Cohesion: 0.06
Nodes (32): load_lair(), _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), lair_phase() (+24 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "apply_eldritch_knight"
Cohesion: 0.20
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 71 - "apply_fighter"
Cohesion: 0.10
Nodes (27): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_no_aplica_a_otro_estilo() (+19 more)

### Community 72 - "ctx_runas"
Cohesion: 0.13
Nodes (16): _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_la_consulta_mira_a_los_otros_vivos_y_no_a_muertos_o_incapacitados(), test_la_ventaja_de_hill_en_salvaciones_de_veneno_es_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto() (+8 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 75 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 76 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 77 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 78 - "combat/attack.py"
Cohesion: 0.10
Nodes (15): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _golpe_de_suerte() (+7 more)

### Community 79 - "inflict_damage"
Cohesion: 0.04
Nodes (37): d20(), roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), _dano_extra_de_arma() (+29 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "_resolver_dano_y_efectos"
Cohesion: 0.27
Nodes (5): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), test_el_log_del_ataque_dice_dano_no_magico()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.12
Nodes (17): Background, get_background(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+9 more)

### Community 83 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 84 - "apply_condition"
Cohesion: 0.09
Nodes (46): ability_check(), apply_condition(), EscapeCheck, pj_guerrero500(), _ataque(), _data(), _duelo(), _load() (+38 more)

### Community 85 - "test_skills.py"
Cohesion: 0.05
Nodes (32): _clean(), normalize_skill(), skill_ability(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+24 more)

### Community 86 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 87 - "SpellSlots"
Cohesion: 0.12
Nodes (24): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), pj_lanzador(), _caster(), _enemigo() (+16 more)

### Community 88 - "BerserkerFeatures"
Cohesion: 0.09
Nodes (10): _armas_melee_de(), BerserkerFeatures, _as_condition(), attempt_escapes(), _contar(), _label(), _queda_accion(), remove_condition() (+2 more)

### Community 89 - "_de"
Cohesion: 0.05
Nodes (10): StormAuraAction, _en_60_pies(), _es_aliado(), _furia_de(), _contexto(), _de(), ActionSurgeAction, _rasgo() (+2 more)

### Community 90 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 91 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 93 - "AtaqueSustituido"
Cohesion: 0.07
Nodes (10): _ctx_con_rng(), _CtxConRng, CurvingShotAction, _otros_enemigos(), AtaqueSustituido, _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion (+2 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (29): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+21 more)

### Community 95 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (8): _en_30_pies(), _enemigos(), _espiritu(), _flores(), _pendiente(), _retribucion(), _teletransporte(), WildMagicFeatures

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.13
Nodes (28): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+20 more)

### Community 97 - "Puntos de extensión de dnd_sim"
Cohesion: 0.03
Nodes (24): _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _mark_dead_if_down(), DamageTransfer, _empuna_arma_melee(), HeatedBody (+16 more)

### Community 98 - "BarbarianFeatures"
Cohesion: 0.08
Nodes (12): BarbarianFeatures, ExtendRageAction, _rasgo(), abilities(), barbaro(), furia(), furia_con_entorno(), ejecutar() (+4 more)

### Community 99 - "warnings"
Cohesion: 0.10
Nodes (10): _build_traits(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (22): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+14 more)

### Community 101 - "random"
Cohesion: 0.05
Nodes (67): _entradas(), parse_traits(), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision() (+59 more)

### Community 102 - "hooks"
Cohesion: 0.14
Nodes (7): _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _condicion_bloqueada(), hooks(), test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan(), test_hooks_con_un_nombre_fuera_del_catalogo_lanza_error()

### Community 103 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 106 - "Attack"
Cohesion: 0.06
Nodes (60): D20Result, RollMode, attack_roll(), _mode_tag(), Attack, _nuevo_ataque(), Arcane Archer (XGE), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+52 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.05
Nodes (71): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _accion(), _decision(), espia() (+63 more)

### Community 109 - "attack_modifiers"
Cohesion: 0.27
Nodes (13): attack_modifiers(), test_sin_invisible_no_hay_desventaja(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Spellcasting"
Cohesion: 0.11
Nodes (9): Paquetes con fachada, parse_spellcasting(), _accion_ataque(), _accion_sin_tirada(), Spellcasting, HealEffect, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+1 more)

### Community 112 - "_escudo_partida"
Cohesion: 0.14
Nodes (16): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+8 more)

### Community 113 - "test_enlarge.py"
Cohesion: 0.21
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+9 more)

### Community 114 - "test_world_tree.py"
Cohesion: 0.07
Nodes (32): apply_world_tree(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara() (+24 more)

### Community 116 - "test_battle_master.py"
Cohesion: 0.04
Nodes (120): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+112 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (80): Monster, apply_arcane_archer(), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7(), test_apply_arcane_archer_exige_la_clase_fighter() (+72 more)

### Community 121 - "ActionUsage"
Cohesion: 0.16
Nodes (11): ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga(), test_per_day_reset_restaura_todos_los_usos(), test_recharge_5_6_porcentaje_de_exito() (+3 more)

### Community 123 - "Condition"
Cohesion: 0.17
Nodes (22): Condition, _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+14 more)

### Community 125 - "test_traits.py"
Cohesion: 0.10
Nodes (27): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 126 - "_invocada"
Cohesion: 0.17
Nodes (15): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+7 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "normalize_ability"
Cohesion: 0.15
Nodes (7): normalize_ability(), _parse_proficiencies(), _save_riders(), build_save_effect(), damage_dice_of(), damage_options(), damage_type_of()

### Community 136 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_apply_class_reenvía_el_estilo_de_combate() (+32 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "apply_rune_knight"
Cohesion: 0.09
Nodes (15): rune_uses(), runic_shield_uses(), apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+7 more)

### Community 139 - "apply_class"
Cohesion: 0.06
Nodes (41): SpellcastingDef, apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_apply_class_nivel_2_da_value_error() (+33 more)

### Community 140 - "_nube_partida"
Cohesion: 0.21
Nodes (11): runes_known_count(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+3 more)

### Community 142 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 143 - "run_combat"
Cohesion: 0.09
Nodes (31): run_combat(), _summarize_damage(), pj_lair(), _dragon(), _orden_con(), _spy_turnos(), spy(), test_guarida_pasa_magical_a_las_salvaciones() (+23 more)

### Community 147 - "json"
Cohesion: 0.13
Nodes (12): _fetch_class_spells(), load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar() (+4 more)

### Community 150 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 171 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 173 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

## Knowledge Gaps
- **44 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `apply_inquisitive`, `AttackRange`, `test_battlerager.py`, `test_wild_magic.py`, `_mon`, `test_ancestral_guardian.py`, `_trait`, `test_spells.py`, `apply_rune_knight`, `apply_class`, `_nube_partida`, `roll_modifiers.py`, `test_legendary.py`, `test_eldritch_knight.py`, `run_combat`, `test_utility.py`, `test_samurai.py`, `test_races.py`, `ctx_5`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `test_death.py`, `GiantsMightAction`, `test_giant.py`, `_revienta`, `test_parry.py`, `TelekineticMasterAction`, `pj_con_espada`, `begin_turn`, `test_magic_resistance.py`, `save_modifiers`, `_ctx`, `apply_rogue`, `test_champion.py`, `test_rune_knight.py`, `SaveResult`, `test_lair.py`, `test_multiattack.py`, `apply_eldritch_knight`, `apply_fighter`, `ctx_runas`, `test_extra_damage.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `apply_condition`, `test_skills.py`, `AtaqueSustituido`, `test_psi_warrior.py`, `random`, `_con_estilo`, `Attack`, `test_zealot.py`, `attack_modifiers`, `_escudo_partida`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `Condition`, `test_traits.py`, `_invocada`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `apply_inquisitive` be split into smaller, more focused modules?**
  _Cohesion score 0.042162698412698416 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `apply_inquisitive`, `spell_parser.py`, `AttackRange`, `_mon`, `rules/classes/__init__.py`, `attack_damage.py`, `test_spells.py`, `dnd_sim/__init__.py`, `roll_modifiers.py`, `test_utility.py`, `test_legendary.py`, `test_hechizos_pj.py`, `test_eldritch_knight.py`, `pick`, `test_samurai.py`, `psionic_dice_count`, `test_inquisitive_fighting.py`, `ctx_5`, `test_conditions.py`, `test_attach.py`, `test_cavalier.py`, `ActionType`, `test_giant.py`, `loader.py`, `test_mastery.py`, `condition_parser.py`, `Combatant`, `test_parry.py`, `TelekineticMasterAction`, `pj_con_espada`, `test_assassin_primera_ronda.py`, `begin_turn`, `test_magic_resistance.py`, `save_modifiers`, `test_devious_strikes.py`, `_ctx`, `apply_rogue`, `test_champion.py`, `test_loader_actions.py`, `helpers/__init__.py`, `test_rune_knight.py`, `test_lair.py`, `WildHeartFeatures`, `ctx_runas`, `test_assassin_envenom.py`, `ConditionInstance`, `inflict_damage`, `PsiBulwarkAction`, `apply_condition`, `test_skills.py`, `SpellSlots`, `BerserkerFeatures`, `PlayerCharacter`, `test_assassin_death_strike.py`, `Puntos de extensión de dnd_sim`, `BarbarianFeatures`, `warnings`, `test_psi_warrior.py`, `random`, `hooks`, `.__post_init__`, `Attack`, `attack_modifiers`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `test_traits.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0797872340425532 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `AttackRange`, `test_battlerager.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `_mon`, `test_ancestral_guardian.py`, `attack_damage.py`, `_trait`, `dnd_sim/__init__.py`, `test_spells.py`, `_nube_partida`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `test_samurai.py`, `psionic_dice_count`, `_pj`, `test_conditions.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `test_death.py`, `ActionType`, `main.py`, `test_giant.py`, `loader.py`, `legendary_parser.py`, `aplicar_lanzamiento`, `test_mastery.py`, `_revienta`, `Combatant`, `test_parry.py`, `pj_con_espada`, `begin_turn`, `test_magic_resistance.py`, `_ctx`, `apply_rogue`, `test_champion.py`, `helpers/__init__.py`, `test_rune_knight.py`, `SaveResult`, `apply_fighter`, `test_extra_damage.py`, `combat/attack.py`, `inflict_damage`, `_resolver_dano_y_efectos`, `apply_condition`, `_parse_monster_attacks`, `PlayerCharacter`, `warnings`, `test_psi_warrior.py`, `random`, `attack_modifiers`, `Spellcasting`, `_escudo_partida`, `test_enlarge.py`, `test_world_tree.py`, `test_battle_master.py`, `Monster`, `test_traits.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
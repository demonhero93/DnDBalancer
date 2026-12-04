# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 345 files · ~302,840 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5689 nodes · 21474 edges · 173 communities (150 shown, 23 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3235 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f37822c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- begin_turn
- test_berserker.py
- apply_condition
- RuneKnightFeatures
- BattleMasterFeatures
- test_ancestral_guardian.py
- RogueFeatures
- apply_soulknife
- test_spells.py
- test_lair.py
- apply_rune_knight
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- test_wild_magic.py
- test_zealot.py
- RngMax
- ZealotFeatures
- apply_barbarian
- test_magical.py
- load_monster
- test_attach.py
- test_cavalier.py
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- rules/classes/__init__.py
- _fighter
- test_conditions.py
- puntos.py
- _mon
- Any
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _bajo_golpe
- attack_effects.py
- encounter.py
- test_parry.py
- TelekineticMasterAction
- PLAN OPTIMIZACIÓN
- apply_class
- test_sustituir_ataque.py
- test_magic_resistance.py
- dnd_sim/__init__.py
- dorado_datos.py
- test_mastermind_misdirection.py
- _ctx
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- MultiattackAction
- MastermindFeatures
- test_rune_knight.py
- saving_throw
- ctx_runas
- _living_enemies
- test_death.py
- .alive
- attack_modifiers
- apply_fighter
- attack_roll
- test_battle_master.py
- argparse
- contexto
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- BeastFeatures
- run_combat
- random
- normalize_skill
- test_backgrounds.py
- legendary_parser.py
- test_checks_escapes.py
- FighterFeatures
- condition_parser.py
- PsiBulwarkAction
- apply_samurai
- Attack
- test_phantom_ghost_walk.py
- ActionUsage
- _trait
- test_scout_ambush_master.py
- helpers/__init__.py
- WildMagicFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- pick
- test_mastery.py
- consumir_marcas
- test_soulknife_knack.py
- warnings
- eldritch_knight_prepared
- test_enlarge.py
- _invocada
- DnD Sim
- save_modifiers
- multiattack_parser.py
- test_inquisitive_eye_for_weakness.py
- pj_con_espada
- test_martial_advantage.py
- attack_damage.py
- test_invisibility.py
- _parchea_golpe
- verificar.py
- Monster
- Trait
- test_assassin_primera_ronda.py
- roll_initiative
- test_hechizos_pj.py
- Spellcasting
- valid_targets
- test_pack_tactics.py
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- CombatContext
- RollMode
- psionic_dice_count
- test_assassin_death_strike.py
- apply_champion
- rogue/__init__.py
- test_arquitectura.py
- CombatState
- _pj
- test_phantom_tokens.py
- lair_loader.py
- test_devious_strikes.py
- test_traits.py
- test_soulknife_veil.py
- attempt_escapes
- inflict_damage
- Soulknife (Pícaro, PHB 2024)
- _de
- parse_escape
- Condition
- ConditionTracker
- build_spell_actions
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- classes/base.py
- Combatant
- MasterOfTacticsAction
- SuddenStrikeAction
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- aliados_capaces
- Scout (Pícaro, Xanathar's Guide to Everything)
- SoulknifeFeatures
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- PsiWarriorFeatures
- ConditionAction
- _hooks
- .reckless_active_this_turn
- __dir__
- __getattr__
- capas.py
- aplicar_lanzamiento
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 284 edges
4. `Monster` - 282 edges
5. `Attack` - 269 edges
6. `attack_roll()` - 228 edges
7. `apply_condition()` - 228 edges
8. `AttackRange` - 210 edges
9. `pj_picaro()` - 193 edges
10. `pick()` - 188 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Insightful Manipulator (9)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Soul of Deceit (17)` --references--> `pick()`  [INFERRED]
  docs/clases/mastermind.md → dnd_sim/core/randomness.py
- `Tokens of the Departed (9)` --references--> `pick()`  [INFERRED]
  docs/clases/phantom.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (173 total, 23 thin omitted)

### Community 1 - "begin_turn"
Cohesion: 0.23
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), test_un_incapacitado_pierde_el_turno_sin_consumir_rng(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+7 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (41): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+33 more)

### Community 3 - "apply_condition"
Cohesion: 0.10
Nodes (33): apply_condition(), end_turn(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+25 more)

### Community 4 - "RuneKnightFeatures"
Cohesion: 0.07
Nodes (7): giants_might_die_sides(), runes_known_count(), RuneKnightFeatures, Rune Knight (TCE), _runas_sin_fuego(), test_tabla_giants_might_die_sides_por_nivel(), test_tabla_runes_known_count_por_nivel()

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.11
Nodes (4): _aliados_elegibles(), BattleMasterFeatures, Battle Master (PHB 2024), _trait()

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.14
Nodes (27): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+19 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.04
Nodes (25): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+17 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.08
Nodes (37): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+29 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+35 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (31): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+23 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.08
Nodes (15): giants_might_uses(), rune_uses(), runic_shield_uses(), apply_rune_knight(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_cloud_rune_guards_sin_rng(), test_karg_runas_invalido_da_error() (+7 more)

### Community 12 - "test_utility.py"
Cohesion: 0.14
Nodes (24): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad() (+16 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.07
Nodes (65): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), legendary_phase(), LegendaryAction, _presupuesto() (+57 more)

### Community 14 - "SpellSlots"
Cohesion: 0.12
Nodes (23): SpellSlots, construir_acciones(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+15 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (45): _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+37 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.14
Nodes (27): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+19 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (25): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+17 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (30): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+22 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (79): rage_damage(), WarriorHealAction, SaveResult, test_rage_damage_tabla_phb(), falla(), espia(), test_retribucion_dania_al_atacante_con_el_dano_de_furia(), _accion() (+71 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "ZealotFeatures"
Cohesion: 0.09
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (62): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), apply_beast(), CheckModifiers, SaveModifiers, _resultado() (+54 more)

### Community 24 - "test_magical.py"
Cohesion: 0.14
Nodes (17): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_las_armas_de_furia_no_distinguen_magical() (+9 more)

### Community 25 - "load_monster"
Cohesion: 0.08
Nodes (26): _armor_class_value(), load_monster(), test_integracion_grupo_de_tres_pjs(), test_integracion_un_pj_beast_contra_monstruo(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+18 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (80): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+72 more)

### Community 28 - "SaveDamage"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (26): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+18 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+21 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (55): apply_rogue(), apply_scout(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(), test_steady_aim_aparece_desde_nivel_3() (+47 more)

### Community 32 - "rules/classes/__init__.py"
Cohesion: 0.10
Nodes (6): ActionSurgeAction, SecondWindAction, _rasgo(), CavalierFeatures, apply_eldritch_knight(), EldritchKnightFeatures

### Community 33 - "_fighter"
Cohesion: 0.07
Nodes (31): second_wind_uses(), _action_surge(), _fighter(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso() (+23 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.11
Nodes (39): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+31 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.05
Nodes (71): _fijar_fallo_reaccion(), _fijar_salvacion(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_requiere_clase_barbara(), test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados() (+63 more)

### Community 37 - "Any"
Cohesion: 0.14
Nodes (3): _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+1 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.09
Nodes (18): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando() (+10 more)

### Community 41 - "_bajo_golpe"
Cohesion: 0.19
Nodes (18): _amiga(), _bajo_golpe(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero() (+10 more)

### Community 42 - "attack_effects.py"
Cohesion: 0.27
Nodes (4): _apply_condition_riders(), _efectos_de_impacto(), _trigger_after_being_hit(), _trigger_after_dealing_hit()

### Community 43 - "encounter.py"
Cohesion: 0.08
Nodes (20): combat_finished(), living_teams(), _objetivo_enganche(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+12 more)

### Community 44 - "test_parry.py"
Cohesion: 0.32
Nodes (18): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones(), test_el_parry_convierte_un_impacto_en_fallo() (+10 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (15): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor() (+7 more)

### Community 46 - "PLAN OPTIMIZACIÓN"
Cohesion: 0.10
Nodes (17): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones(), _rasgo(), test_apply_class_swashbuckler_equivale_a_apply_swashbuckler(), test_bono_de_iniciativa_rakish_audacity(), test_elegant_maneuver_es_dato_sin_efecto() (+9 more)

### Community 47 - "apply_class"
Cohesion: 0.08
Nodes (31): tokens_of_the_departed_max(), wails_from_the_grave_uses(), apply_class(), apply_phantom(), test_registro_de_subclase_requiere_nivel_3(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom() (+23 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.23
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.15
Nodes (17): _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), spy(), test_dos_ventajas_y_una_desventaja_tambien_se_anulan(), test_el_rasgo_anade_la_fuente_resistencia_magica() (+9 more)

### Community 50 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (28): ability_mod(), BarbarianFeatures, ExtendRageAction, RageAction, _rasgo(), AncestralGuardianFeatures, apply_ancestral_guardian(), apply_battlerager() (+20 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (60): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+52 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.08
Nodes (17): skill_bonus(), ctx_skills(), _SoloMod, test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_las_competencias_de_habilidad_se_normalizan(), test_normalize_skill_acepta_espacios_y_spanish() (+9 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (47): evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+39 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "test_races.py"
Cohesion: 0.09
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.08
Nodes (8): load_class_spell_list(), MultiattackAction, modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (34): _accion_storm(), _fuego(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra() (+26 more)

### Community 66 - "saving_throw"
Cohesion: 0.03
Nodes (39): _log_target(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures (+31 more)

### Community 67 - "ctx_runas"
Cohesion: 0.09
Nodes (26): GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva() (+18 more)

### Community 68 - "_living_enemies"
Cohesion: 0.18
Nodes (3): _en_accion_de_ataque(), _living_enemies(), _sustituir_ataque_por_hechizo()

### Community 69 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - ".alive"
Cohesion: 0.07
Nodes (9): _aliados_heridos(), _cd_ataque(), _en_10_pies(), _armas_melee_de(), CavalierMarkAttackAction, _avisar_ataque_especial_marca(), cobertura_bulwark_activa(), O11: acciones opcionales, requieren [ok] (+1 more)

### Community 71 - "attack_modifiers"
Cohesion: 0.11
Nodes (25): resolve_roll_mode(), attack_modifiers(), _condiciones(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo(), _accion() (+17 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (39): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _objetivo(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+31 more)

### Community 73 - "attack_roll"
Cohesion: 0.09
Nodes (30): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+22 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (98): maneuvers_known_count(), apply_battle_master(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm(), _commanda() (+90 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "contexto"
Cohesion: 0.25
Nodes (20): test_picaro_base_no_tiene_la_ventaja_de_help(), _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano() (+12 more)

### Community 77 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.33
Nodes (5): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Unerring Eye (13)

### Community 79 - "run_combat"
Cohesion: 0.32
Nodes (14): run_combat(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "normalize_skill"
Cohesion: 0.07
Nodes (7): _clean(), normalize_skill(), skill_ability(), CombatantType, _elegir_expertise(), _validar_habilidades(), _es_hoja_psiquica()

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "legendary_parser.py"
Cohesion: 0.10
Nodes (13): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+5 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.10
Nodes (41): EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _data(), _duelo(), _load(), _tasa_de_impacto() (+33 more)

### Community 86 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.15
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, remove_condition(), effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno() (+10 more)

### Community 88 - "apply_samurai"
Cohesion: 0.09
Nodes (10): apply_samurai(), SamuraiFeatures, test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab() (+2 more)

### Community 89 - "Attack"
Cohesion: 0.07
Nodes (47): D20Result, AttackRange, Attack, test_retaliation_elige_entre_las_armas_dinamicas(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_crushing_throw_solo_en_arrojadiza_con_fue() (+39 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionUsage"
Cohesion: 0.10
Nodes (23): ActionUsage, UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+15 more)

### Community 92 - "_trait"
Cohesion: 0.17
Nodes (30): _check_fallada(), _con_estilo(), _enemigo(), _mods(), _RngSi, test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo() (+22 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (34): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+26 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.10
Nodes (42): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+34 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "loader.py"
Cohesion: 0.09
Nodes (20): normalize_ability(), parse_attach_effects(), parse_range_type(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+12 more)

### Community 100 - "dorado.py"
Cohesion: 0.11
Nodes (16): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue (+8 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "pick"
Cohesion: 0.05
Nodes (20): roll_dice(), log_line(), proficiency_bonus(), pick(), sample(), ActionType, AttackAction, AttackEntry (+12 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "consumir_marcas"
Cohesion: 0.16
Nodes (19): consumir_marcas(), _mods(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), _marca_con(), _marcado(), _mods() (+11 more)

### Community 105 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 106 - "warnings"
Cohesion: 0.12
Nodes (10): _resistencia_legendaria(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _warn() (+2 more)

### Community 107 - "eldritch_knight_prepared"
Cohesion: 0.25
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 108 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 109 - "_invocada"
Cohesion: 0.19
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "save_modifiers"
Cohesion: 0.19
Nodes (12): save_modifiers(), _prueba(), _sal(), pj(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella() (+4 more)

### Community 112 - "multiattack_parser.py"
Cohesion: 0.12
Nodes (8): _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "pj_con_espada"
Cohesion: 0.26
Nodes (16): pj_con_espada(), _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "attack_damage.py"
Cohesion: 0.09
Nodes (17): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+9 more)

### Community 117 - "test_invisibility.py"
Cohesion: 0.21
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), test_atacar_deja_de_ser_invisible(), test_ejecutar_invisibility_aplica_el_estado(), test_el_duergar_carga_su_invisibility_como_accion_de_estado(), test_el_duergar_visible_no_pierde_nada_al_atacar() (+9 more)

### Community 118 - "_parchea_golpe"
Cohesion: 0.18
Nodes (15): _ataca(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno(), test_el_psionic_strike_no_se_activa_en_ataques_de_hechizo(), test_el_psionic_strike_no_se_activa_si_el_golpe_no_causo_dano() (+7 more)

### Community 119 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (85): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero() (+77 more)

### Community 121 - "Trait"
Cohesion: 0.01
Nodes (27): Attach, CallTheHuntBonus, ArcaneArcherFeatures, InquisitiveFeatures, PhantomFeatures, ScoutFeatures, StateEffect, hooks() (+19 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 123 - "roll_initiative"
Cohesion: 0.28
Nodes (8): d20(), roll_d20(), roll_initiative(), test_sin_champion_la_iniciativa_consume_un_d20_por_combatiente(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20()

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (27): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+19 more)

### Community 125 - "Spellcasting"
Cohesion: 0.14
Nodes (11): Paquetes con fachada, parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+3 more)

### Community 127 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.11
Nodes (20): _build_traits(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali() (+12 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "CombatContext"
Cohesion: 0.07
Nodes (20): actor_is_alive(), CombatContext, _log(), SaveAction, HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellAttackAction (+12 more)

### Community 132 - "RollMode"
Cohesion: 0.11
Nodes (18): RollMode, ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check() (+10 more)

### Community 133 - "psionic_dice_count"
Cohesion: 0.20
Nodes (7): psionic_dice_count(), psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_sin_uso_gratuito_la_activacion_de_telekinetic_master_gasta_un_dado(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 134 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 135 - "apply_champion"
Cohesion: 0.18
Nodes (3): apply_champion(), ChampionFeatures, Champion (PHB 2024)

### Community 136 - "rogue/__init__.py"
Cohesion: 0.06
Nodes (41): normalize_tool(), apply_assassin(), AssassinFeatures, apply_inquisitive(), apply_mastermind(), Alta, Alta, Master of Intrigue (3) (+33 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "_pj"
Cohesion: 0.04
Nodes (75): ability_check_bonus(), test_apply_class_nivel_2_da_value_error(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+67 more)

### Community 140 - "test_phantom_tokens.py"
Cohesion: 0.24
Nodes (12): _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket(), test_tokens_puede_rechazar_el_trinket_sin_gastar_la_reaccion() (+4 more)

### Community 141 - "lair_loader.py"
Cohesion: 0.23
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 142 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 144 - "test_soulknife_veil.py"
Cohesion: 0.26
Nodes (13): PsychicVeilAction, _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse(), test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible() (+5 more)

### Community 145 - "attempt_escapes"
Cohesion: 0.18
Nodes (7): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _label(), _queda_accion(), test_una_condicion_sin_escape_no_genera_intentos()

### Community 146 - "inflict_damage"
Cohesion: 0.05
Nodes (22): DamageType, parse_damage_type(), remove_conditions_ended_by_damage(), _absorber_pv_temporales(), apply_damage_modifiers(), _avisar_muerte(), _hooks(), inflict_damage() (+14 more)

### Community 147 - "Soulknife (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3), Psychic Blades (3) (+3 more)

### Community 148 - "_de"
Cohesion: 0.05
Nodes (13): BattleragerFeatures, _armas_propias(), _contexto(), _de(), BattleMasterRallyAction, FeintingAttackAction, _armas_melee_propias(), CunningHideAction (+5 more)

### Community 149 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 150 - "Condition"
Cohesion: 0.22
Nodes (11): Condition, remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde() (+3 more)

### Community 152 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 153 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (7): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17)

### Community 154 - "classes/base.py"
Cohesion: 0.08
Nodes (18): SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente() (+10 more)

### Community 155 - "Combatant"
Cohesion: 0.09
Nodes (9): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+1 more)

### Community 159 - "aliados_capaces"
Cohesion: 0.29
Nodes (4): aliados_capaces(), _condicion_posicional(), Master of Tactics (3), 4. Convenciones del simulador

### Community 160 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 162 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 176 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (12): aplicar_lanzamiento(), estadisticas_lanzador(), PJSpellAction, Hechizos de PJ (PHB 2024), _def_mago_falso(), _lista_a6(), _oleada(), _registrar_mago_falso() (+4 more)

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `begin_turn`, `test_berserker.py`, `apply_condition`, `RollMode`, `test_relentless.py`, `test_ancestral_guardian.py`, `rogue/__init__.py`, `test_spells.py`, `test_lair.py`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `attempt_escapes`, `test_samurai.py`, `test_wild_magic.py`, `test_zealot.py`, `test_traits.py`, `Condition`, `apply_barbarian`, `test_magical.py`, `load_monster`, `build_spell_actions`, `test_cavalier.py`, `SaveDamage`, `test_attach.py`, `pj_picaro`, `_fighter`, `test_conditions.py`, `_mon`, `ConditionAction`, `_bajo_golpe`, `encounter.py`, `test_parry.py`, `apply_class`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `_ctx`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `attack_modifiers`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `run_combat`, `random`, `test_backgrounds.py`, `test_checks_escapes.py`, `PsiBulwarkAction`, `apply_samurai`, `Attack`, `_trait`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `test_enlarge.py`, `_invocada`, `save_modifiers`, `pj_con_espada`, `test_martial_advantage.py`, `test_invisibility.py`, `_parchea_golpe`, `Monster`, `roll_initiative`, `Spellcasting`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.083710407239819 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `begin_turn`, `apply_condition`, `apply_soulknife`, `test_spells.py`, `test_lair.py`, `apply_rune_knight`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_samurai.py`, `RngMax`, `apply_barbarian`, `test_magical.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `SaveDamage`, `pj_picaro`, `_fighter`, `test_conditions.py`, `_mon`, `test_scout_sudden_strike.py`, `_bajo_golpe`, `test_parry.py`, `TelekineticMasterAction`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `dnd_sim/__init__.py`, `test_mastermind_misdirection.py`, `_ctx`, `test_champion.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `attack_modifiers`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `contexto`, `test_checks_escapes.py`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `helpers/__init__.py`, `stub_salvacion`, `test_psi_warrior.py`, `loader.py`, `dorado.py`, `test_undead_fortitude.py`, `pick`, `test_mastery.py`, `consumir_marcas`, `test_enlarge.py`, `_invocada`, `test_inquisitive_eye_for_weakness.py`, `pj_con_espada`, `test_martial_advantage.py`, `attack_damage.py`, `test_invisibility.py`, `_parchea_golpe`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `test_phantom_deaths_friend.py`, `test_relentless.py`, `RollMode`, `test_assassin_death_strike.py`, `_pj`, `test_phantom_tokens.py`, `test_devious_strikes.py`, `test_traits.py`, `test_soulknife_veil.py`, `Condition`, `build_spell_actions`, `Combatant`, `ConditionAction`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `apply_condition` be split into smaller, more focused modules?**
  _Cohesion score 0.09872241579558652 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_relentless.py`, `test_berserker.py`, `CombatContext`, `begin_turn`, `test_ancestral_guardian.py`, `apply_soulknife`, `test_spells.py`, `_pj`, `apply_rune_knight`, `lair_loader.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `main.py`, `inflict_damage`, `Soulknife (Pícaro, PHB 2024)`, `test_samurai.py`, `test_utility.py`, `Condition`, `apply_barbarian`, `test_magical.py`, `test_attach.py`, `Combatant`, `test_cavalier.py`, `pj_picaro`, `_fighter`, `test_conditions.py`, `_mon`, `combat/attack.py`, `test_parry.py`, `test_magic_resistance.py`, `dnd_sim/__init__.py`, `test_mastermind_misdirection.py`, `_ctx`, `test_extra_damage.py`, `test_champion.py`, `test_rune_knight.py`, `test_death.py`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `random`, `test_traits.py`, `legendary_parser.py`, `test_checks_escapes.py`, `helpers/__init__.py`, `stub_salvacion`, `test_psi_warrior.py`, `loader.py`, `pick`, `test_mastery.py`, `consumir_marcas`, `test_enlarge.py`, `multiattack_parser.py`, `pj_con_espada`, `attack_damage.py`, `_parchea_golpe`, `Monster`, `test_hechizos_pj.py`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
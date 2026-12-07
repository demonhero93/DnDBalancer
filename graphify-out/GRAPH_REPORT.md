# Graph Report - DnDBalancer  (2026-12-07)

## Corpus Check
- 397 files · ~398,587 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 7454 nodes · 26471 edges · 222 communities (162 shown, 60 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 3027 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a2cc993`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- BattleMasterFeatures
- test_berserker.py
- begin_turn
- .alive
- RogueFeatures
- test_swashbuckler_rakish.py
- UsageKind
- contexto
- .cancel_disadvantage
- test_lair.py
- test_spells.py
- Condition
- test_legendary.py
- test_proficiency.py
- test_eldritch_knight.py
- test_battlerager.py
- inflict_damage
- test_samurai.py
- AstralSelfFeatures
- test_zealot.py
- RngMax
- Any
- apply_barbarian
- MonkFeatures
- .get_flurry_cost_modifier
- test_attach.py
- test_cavalier.py
- combatant.py
- spell_parser.py
- fighter.py
- apply_rogue
- MultiattackAction
- test_fighter.py
- _load
- puntos.py
- test_wild_heart.py
- BeastFeatures
- json
- test_scout_sudden_strike.py
- roll_modifiers.py
- _revienta
- legendary_parser.py
- test_arcane_trickster.py
- test_parry.py
- TelekineticMasterAction
- test_mastermind_misdirection.py
- _de
- test_sustituir_ataque.py
- load_monster
- attack_modifiers
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- apply_monk
- test_champion.py
- test_drunken_master.py
- test_races.py
- test_death.py
- load_class_spell_list
- Warrior of the Elements (PHB 2024)
- test_rune_knight.py
- Puntos de extensión de dnd_sim
- Warrior of Mercy (PHB 2024)
- test_thief_reflexes.py
- test_wild_magic.py
- AreaTargeting
- ArcaneArcherFeatures
- test_thief_supreme_sneak.py
- test_battle_master.py
- run_combat
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- TurnResources
- test_inquisitive_fighting.py
- test_multiattack.py
- test_reckless.py
- BerserkerFeatures
- Regeneration
- verificar.py
- _ctx
- test_swashbuckler_panache.py
- dnd_sim/__init__.py
- PsiBulwarkAction
- saving_throw
- attack_roll
- test_phantom_tokens.py
- ActionSurgeAction
- _turno
- condition_parser.py
- Abilities
- BarbarianFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- warnings
- dorado.py
- _escudo_partida
- ActionType
- test_mastery.py
- Attack
- TODO — DnDBalancer / dnd_sim
- Way of the Long Death (Sword Coast Adventurer's Guide)
- test_magical.py
- test_soulknife_homing.py
- test_loader.py
- DnD Sim
- loader.py
- KenseiFeatures
- apply_inquisitive
- test_hechizos_pj.py
- test_inquisitive_eye_for_weakness.py
- apply_soulknife
- test_enlarge.py
- psionic_dice_count
- Way of the Kensei (Xanathar's Guide to Everything)
- Monster
- test_scout_ambush_master.py
- test_phantom_ghost_walk.py
- pathlib
- preparar_hechizos
- CombatContext
- test_loader_actions.py
- test_undead_fortitude.py
- test_ancestral_guardian.py
- combat/__init__.py
- AGENTS.md — DnDBalancer / dnd_sim
- pick
- Cavalier (XGE)
- PsiWarriorFeatures
- Any
- test_pack_tactics.py
- pj_monje
- Arquitectura de `dnd_sim`
- build_spell_actions
- test_world_tree.py
- test_phantom_deaths_friend.py
- apply_fighter
- ARCHITECTURE.md
- test_traits.py
- SoulknifeFeatures
- helpers/__init__.py
- traits/__init__.py
- _mon
- Warrior of the Open Hand (PHB 2024)
- .on_turn_start
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- eldritch_knight_prepared
- SharpenTheBladeAction
- argparse
- MasterOfTacticsAction
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- test_invisibility.py
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- rules/classes/__init__.py
- apply_scout
- tactics.py
- PJSpellAction
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- aplicar_lanzamiento
- test_assassin_primera_ronda.py
- check_modifiers
- Relentless
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- multiattack_parser.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- martial_arts_die
- Thief (Pícaro, PHB 2024)
- Receta para añadir una subclase del Rogue
- aliados_capaces
- psionic_die_sides
- Spellcasting
- TestMonkDatosSinEfecto
- test_clases.py
- TestMonkSalvacionesYHabilidades
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- TestMonkTablaRasgos
- .mod
- _tiene_reflejos_de_ladron
- __dir__
- _RngBajo
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- __getattr__
- test_sun_soul.py
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 433 edges
2. `Attack` - 354 edges
3. `Condition` - 336 edges
4. `pick()` - 321 edges
5. `pj_monje()` - 314 edges
6. `apply_monk()` - 308 edges
7. `Monster` - 300 edges
8. `AttackRange` - 278 edges
9. `apply_condition()` - 264 edges
10. `attack_roll()` - 243 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Augment Breath` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Explosive Fury` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Body of the Astral Self (11)` --references--> `pick()`  [INFERRED]
  docs/clases/astral_self.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (222 total, 60 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.04
Nodes (34): parse_escape(), _skills_for(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+26 more)

### Community 1 - "BattleMasterFeatures"
Cohesion: 0.07
Nodes (8): BattleMasterRallyAction, FeintingAttackAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, evaluar_d20(), Battle Master (PHB 2024)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "begin_turn"
Cohesion: 0.27
Nodes (13): begin_turn(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 4 - ".alive"
Cohesion: 0.03
Nodes (17): _objetivo_enganche(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _pasada(), _armas_melee_de(), _aliados_en_aura(), _en_aura() (+9 more)

### Community 5 - "RogueFeatures"
Cohesion: 0.04
Nodes (26): _clamp(), cunning_strike_max_effects(), expertise_count(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), CunningHideAction (+18 more)

### Community 6 - "test_swashbuckler_rakish.py"
Cohesion: 0.05
Nodes (35): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, Decisiones de simulación, _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas() (+27 more)

### Community 7 - "UsageKind"
Cohesion: 0.09
Nodes (23): UsageKind, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+15 more)

### Community 8 - "contexto"
Cohesion: 0.03
Nodes (57): apply_long_death(), LongDeathFeatures, apply_mercy(), MercyFeatures, HandOfHealingAction, test_apply_long_death_registro(), test_hour_of_reaping_afecta_tambien_a_aliados(), test_hour_of_reaping_es_accion_sin_coste() (+49 more)

### Community 9 - ".cancel_disadvantage"
Cohesion: 0.10
Nodes (16): _reaccionar_al_fallo(), Archivos modificados, Commits, DUDAS DE REGLA, Existentes, `get_flurry_variant` (nivel 17 Drunken Master), Nivel 11 — Drunkard's Luck, Nivel 17 — Intoxicated Frenzy (+8 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (34): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+26 more)

### Community 11 - "test_spells.py"
Cohesion: 0.17
Nodes (40): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+32 more)

### Community 12 - "Condition"
Cohesion: 0.09
Nodes (29): Condition, ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano() (+21 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_proficiency.py"
Cohesion: 0.09
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.11
Nodes (44): _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+36 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.16
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 17 - "inflict_damage"
Cohesion: 0.09
Nodes (15): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _is_petrified(), _mark_dead_if_down(), _liberar_turno_extra() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "AstralSelfFeatures"
Cohesion: 0.04
Nodes (18): AstralSelfFeatures, Registro, test_activar_brazos_cuesta_pf_y_explota(), test_apply_astral_self_clase_incorrecta(), fake_apply(), test_apply_astral_self_registro(), test_arms_propiedades_nivel_3(), test_awakened_propiedades_nivel_17() (+10 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (61): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, _accion() (+53 more)

### Community 21 - "RngMax"
Cohesion: 0.17
Nodes (17): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+9 more)

### Community 22 - "Any"
Cohesion: 0.09
Nodes (11): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+3 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (49): rage_uses(), apply_barbarian(), RageAction, SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+41 more)

### Community 24 - "MonkFeatures"
Cohesion: 0.07
Nodes (4): MonkFeatures, Draconic Strike, "Tipos alternativos del golpe sin armas" (O28, O29, O30, O31), "Armas de Monje adicionales" (Kensei Weapons, O32b)

### Community 25 - ".get_flurry_cost_modifier"
Cohesion: 0.07
Nodes (25): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Improved Shadow Step, Nivel 17 — Cloak of Shadows, Nivel 3 — Shadow Arts (+17 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.04
Nodes (94): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), 8. Trampas de tests, 8. Trampas de tests, _accion_marca(), _ataque_carga(), _bajo_ataque() (+86 more)

### Community 28 - "combatant.py"
Cohesion: 0.07
Nodes (14): _check_fields(), _construir(), _error(), AttackAction, SaveAction, CombatantType, ConditionAction, _accion_utilizable() (+6 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "apply_rogue"
Cohesion: 0.05
Nodes (80): normalize_tool(), apply_rogue(), apply_mastermind(), MastermindFeatures, Master of Intrigue (3), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin() (+72 more)

### Community 33 - "test_fighter.py"
Cohesion: 0.07
Nodes (82): _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo(), _pj_con_armas() (+74 more)

### Community 34 - "_load"
Cohesion: 0.21
Nodes (13): _data(), _ghoul_con_multiataque_de_garras(), _load(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente(), test_el_ghoul_paraliza_hasta_el_fin_del_turno_siguiente(), test_el_hechizado_ahora_si_se_aplica(), test_el_lobo_derriba_al_impactar_como_dice_el_json_2024(), test_el_lobo_derriba_en_cada_impacto_sin_salvacion() (+5 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (36): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+28 more)

### Community 37 - "BeastFeatures"
Cohesion: 0.10
Nodes (3): BeastFeatures, CallTheHuntBonus, _habilitar_armas_naturales()

### Community 38 - "json"
Cohesion: 0.17
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "roll_modifiers.py"
Cohesion: 0.03
Nodes (50): Paquetes con fachada, d20(), roll_d20(), _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+42 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "legendary_parser.py"
Cohesion: 0.11
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.06
Nodes (52): arcane_trickster_cantrips(), arcane_trickster_prepared(), apply_arcane_trickster(), ArcaneTricksterFeatures, Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), Archivos principales, DUDAS DE REGLA (+44 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 47 - "_de"
Cohesion: 0.05
Nodes (25): assassinate_extra_damage(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, _de(), apply_assassin(), AssassinFeatures (+17 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.21
Nodes (8): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "load_monster"
Cohesion: 0.07
Nodes (39): load_monster(), save_modifiers(), ctx_quieto(), test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+31 more)

### Community 50 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.08
Nodes (15): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+7 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (60): WeaponAttackAction, _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+52 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "apply_monk"
Cohesion: 0.04
Nodes (22): FlurryOfBlowsAction, PatientDefenseAction, apply_monk(), test_get_unarmed_damage_type_incluye_elementales(), test_monk_base_rng_inalterado(), crear_pj(), TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor (+14 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (47): apply_champion(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error() (+39 more)

### Community 60 - "test_drunken_master.py"
Cohesion: 0.05
Nodes (31): apply_drunken_master(), DrunkenMasterFeatures, CheckModifiers, test_apply_drunken_master_clase_incorrecta(), fake_apply(), test_apply_drunken_master_registro(), test_bonus_proficiencies_nivel_3(), test_combate_completo_drunken_master_reproducible() (+23 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 62 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "Warrior of the Elements (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Damage Resistance (EFECTO), Decisiones de simulación, Destructive Stride (EFECTO), DUDAS DE REGLA, Empowered Strikes (de la subclase) (EFECTO), Existentes (+12 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (61): GiantsMightAction, RuneInvokeAction, _accion_storm(), _EspiaPrueba, _EspiaSalvacion, _fuego(), _giant_pj(), _invocada() (+53 more)

### Community 66 - "Puntos de extensión de dnd_sim"
Cohesion: 0.04
Nodes (13): Attach, AncestralGuardianFeatures, SecondWindAction, CavalierFeatures, ChampionFeatures, apply_eldritch_knight(), EldritchKnightFeatures, SamuraiFeatures (+5 more)

### Community 67 - "Warrior of Mercy (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Hand of Harm — EFECTO, Hand of Harm — EFECTO, Hand of Healing — EFECTO (+12 more)

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.26
Nodes (13): _luchar(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak(), test_el_segundo_turno_solo_ocurre_en_la_ronda_1() (+5 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.05
Nodes (34): FormOfTheBeast, StormAuraAction, apply_wild_magic(), WildMagicFeatures, WildSurgeAction, _con_cola(), _con_efecto(), espia() (+26 more)

### Community 71 - "AreaTargeting"
Cohesion: 0.22
Nodes (21): AreaTargeting, _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), fake_saving_throw() (+13 more)

### Community 72 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 73 - "test_thief_supreme_sneak.py"
Cohesion: 0.28
Nodes (17): _capturar(), _contiene(), _opciones(), _preparar(), test_cobertura_solo_se_tira_si_se_eligio_stealth(), test_con_cobertura_conserva_la_misma_instancia(), test_la_invisibilidad_de_psychic_veil_no_cuenta_como_esconderse(), test_otra_subclase_no_ve_la_opcion_stealth() (+9 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (121): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+113 more)

### Community 75 - "run_combat"
Cohesion: 0.03
Nodes (46): run_combat(), _summarize_damage(), apply_ascendant_dragon(), apply_astral_self(), apply_elements(), ElementsFeatures, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra() (+38 more)

### Community 76 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.25
Nodes (7): Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 77 - "TurnResources"
Cohesion: 0.29
Nodes (3): TurnResources, SpellAction, test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase()

### Community 78 - "test_inquisitive_fighting.py"
Cohesion: 0.21
Nodes (16): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja(), test_la_marca_no_anula_la_desventaja() (+8 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "test_reckless.py"
Cohesion: 0.30
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "BerserkerFeatures"
Cohesion: 0.12
Nodes (7): _clamp(), extra_attacks_for(), rage_damage(), BerserkerFeatures, test_rage_damage_tabla_phb(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 82 - "Regeneration"
Cohesion: 0.14
Nodes (3): _es_radiante(), Regeneration, UndeadFortitude

### Community 83 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 84 - "_ctx"
Cohesion: 0.05
Nodes (102): has_escape_text(), apply_condition(), attempt_escapes(), EscapeCheck, resolve_attack_range(), _ctx(), ctx_5(), pj_guerrero500() (+94 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.10
Nodes (33): PanacheAction, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Panache (9) (+25 more)

### Community 86 - "dnd_sim/__init__.py"
Cohesion: 0.07
Nodes (20): Background, CombatState, _add(), load_background(), parse_background(), resolve_roll_mode(), NaturalWeapon, test_la_marca_de_enfeebling_mitiga_por_ronda() (+12 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 88 - "saving_throw"
Cohesion: 0.02
Nodes (49): monk_save_dc(), parse_damage_type(), valid_targets(), _apply_condition_riders(), _efectos_de_impacto(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit() (+41 more)

### Community 89 - "attack_roll"
Cohesion: 0.08
Nodes (48): D20Result, RollMode, attack_roll(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+40 more)

### Community 90 - "test_phantom_tokens.py"
Cohesion: 0.04
Nodes (32): tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), GhostWalkAction, PhantomFeatures, Alta, Ghost Walk (13) (+24 more)

### Community 92 - "_turno"
Cohesion: 0.17
Nodes (8): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _procesar_turnos_extra(), _resultado(), _run_combat(), _turno()

### Community 93 - "condition_parser.py"
Cohesion: 0.08
Nodes (17): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+9 more)

### Community 94 - "Abilities"
Cohesion: 0.05
Nodes (57): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+49 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.06
Nodes (67): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+59 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+11 more)

### Community 99 - "warnings"
Cohesion: 0.10
Nodes (12): _resistencia_legendaria(), _build_traits(), _parse_condition_immunities(), _parse_damage_modifiers(), _declara_uso(), _entradas(), _usage(), parse_usage() (+4 more)

### Community 100 - "dorado.py"
Cohesion: 0.18
Nodes (10): 6. Verificación escalonada, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar() (+2 more)

### Community 101 - "_escudo_partida"
Cohesion: 0.09
Nodes (20): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+12 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (30): unerring_eye_uses(), roll_dice(), DamageType, log_line(), proficiency_bonus(), ActionType, CombatAction, _armas_propias() (+22 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.10
Nodes (29): _efectos_tras_tirada(), al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+21 more)

### Community 104 - "Attack"
Cohesion: 0.03
Nodes (68): AttackRange, Attack, apply_kensei(), apply_open_hand(), OpenHandFeatures, test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar(), _decision() (+60 more)

### Community 105 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.13
Nodes (14): Cómo añadir clase lanzadora / subclase Fighter, DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificación, Hechizos PJ: límites del modelo (no deuda), Monje: subclases PHB 2024, PENDIENTES CONOCIDOS (compactados), PLAN OPTIMIZACIÓN — resumen (+6 more)

### Community 106 - "Way of the Long Death (Sword Coast Adventurer's Guide)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Mastery of Death, Nivel 17 — Touch of the Long Death, Nivel 3 — Touch of Death (+7 more)

### Community 107 - "test_magical.py"
Cohesion: 0.11
Nodes (24): apply_beast(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6() (+16 more)

### Community 108 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 109 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.08
Nodes (25): doblar_dados(), parse_attach_effects(), parse_range_type(), _por_datos(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _norm_name() (+17 more)

### Community 113 - "apply_inquisitive"
Cohesion: 0.05
Nodes (16): eye_for_weakness_dice(), apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction, Eye for Weakness (17), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), _nombres_acciones(), test_apply_class_equivale_a_apply_inquisitive() (+8 more)

### Community 114 - "test_hechizos_pj.py"
Cohesion: 0.13
Nodes (26): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), _hechizo() (+18 more)

### Community 115 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 116 - "apply_soulknife"
Cohesion: 0.07
Nodes (37): apply_soulknife(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9) (+29 more)

### Community 117 - "test_enlarge.py"
Cohesion: 0.23
Nodes (16): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados(), test_el_duergar_carga_su_enlarge_como_accion_de_estado() (+8 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "Way of the Kensei (Xanathar's Guide to Everything)"
Cohesion: 0.15
Nodes (10): Archivos modificados, Commits, DUDAS DE REGLA, Existentes, Nuevos, Puntos de extensión, Resumen, Tests (+2 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (81): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving() (+73 more)

### Community 121 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 124 - "preparar_hechizos"
Cohesion: 0.15
Nodes (17): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla() (+9 more)

### Community 125 - "CombatContext"
Cohesion: 0.03
Nodes (33): sample(), _clean(), normalize_skill(), skill_ability(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies() (+25 more)

### Community 126 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 129 - "combat/__init__.py"
Cohesion: 0.10
Nodes (27): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+19 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "pick"
Cohesion: 0.02
Nodes (44): pick(), _objetivos_impel(), _contexto(), AspectOfTheWyrmAction, _contexto(), AwakenedAstralSelfAction, _contexto(), VisageBodyAction (+36 more)

### Community 132 - "Cavalier (XGE)"
Cohesion: 0.21
Nodes (3): _armas_melee_de(), CavalierMarkAttackAction, Cavalier (XGE)

### Community 133 - "PsiWarriorFeatures"
Cohesion: 0.15
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "pj_monje"
Cohesion: 0.02
Nodes (65): apply_class(), apply_shadow(), ShadowFeatures, CloakOfShadowsAction, ImprovedShadowStepAction, ShadowStepAction, test_apply_ascendant_dragon_equivale_a_apply_class(), test_apply_ascendant_dragon_nivel_insuficiente() (+57 more)

### Community 137 - "Arquitectura de `dnd_sim`"
Cohesion: 0.14
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 138 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 139 - "test_world_tree.py"
Cohesion: 0.08
Nodes (18): apply_world_tree(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+10 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 141 - "apply_fighter"
Cohesion: 0.06
Nodes (40): rune_uses(), apply_fighter(), apply_rune_knight(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), test_apply_fighter_acepta_las_habilidades_de_la_lista() (+32 more)

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (29): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 144 - "SoulknifeFeatures"
Cohesion: 0.07
Nodes (28): PsychicVeilAction, SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3() (+20 more)

### Community 145 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (21): ctx_semilla(), ctx_skills(), _espada(), _espada_fija(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar() (+13 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.07
Nodes (7): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), SuperiorInvisibility

### Community 147 - "_mon"
Cohesion: 0.06
Nodes (55): apply_storm_herald(), SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon() (+47 more)

### Community 148 - "Warrior of the Open Hand (PHB 2024)"
Cohesion: 0.18
Nodes (10): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nuevos, Resumen, Tests (+2 more)

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.12
Nodes (13): Activación, Arms of the Astral Self (3), Awakened Astral Self (17), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Efectos mientras están activos, Escenario dorado (+5 more)

### Community 153 - "eldritch_knight_prepared"
Cohesion: 0.25
Nodes (6): eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 155 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 158 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.29
Nodes (6): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 159 - "test_invisibility.py"
Cohesion: 0.11
Nodes (38): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible(), test_atacar_siendo_invisible_da_ventaja() (+30 more)

### Community 160 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.14
Nodes (13): Ascendant Aspect (17), Augment Breath, Blindsight, Draconic Disciple (3), Draconic Presence, DUDAS DE REGLA, Escenario dorado, Explosive Fury (+5 more)

### Community 161 - "rules/classes/__init__.py"
Cohesion: 0.09
Nodes (15): apply_thief(), ThiefFeatures, _nombres_acciones(), _rasgo(), test_sin_picaro_de_nivel_5_no_hay_cunning_strike(), test_apply_class_thief_equivale_a_apply_thief(), test_fast_hands_es_dato_sin_efecto(), test_second_story_work_es_dato_sin_efecto() (+7 more)

### Community 162 - "apply_scout"
Cohesion: 0.05
Nodes (26): superior_mobility_bonus(), apply_scout(), ScoutFeatures, SuddenStrikeAction, Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado (+18 more)

### Community 163 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 166 - "aplicar_lanzamiento"
Cohesion: 0.11
Nodes (19): spell_slots_for(), SpellcastingDef, aplicar_lanzamiento(), Eldritch Knight (Guerrero, PHB 2024), Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6() (+11 more)

### Community 167 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 168 - "check_modifiers"
Cohesion: 0.33
Nodes (7): check_modifiers(), _pj(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos()

### Community 194 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (7): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 195 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 196 - "martial_arts_die"
Cohesion: 0.04
Nodes (28): breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_damage_dice(), breath_damage_die(), breath_line_size(), breath_uses_per_combat() (+20 more)

### Community 197 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.18
Nodes (10): Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack), Thief (Pícaro, PHB 2024) (+2 more)

### Community 198 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.29
Nodes (6): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), Receta para añadir una subclase del Rogue

### Community 199 - "aliados_capaces"
Cohesion: 0.15
Nodes (11): aliados_capaces(), _condicion_posicional(), Master of Tactics (3), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador, 5. Pasos tipo (+3 more)

### Community 200 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 201 - "Spellcasting"
Cohesion: 0.11
Nodes (13): parse_spellcasting(), _accion_ataque(), _accion_condicion(), _accion_salvacion(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador() (+5 more)

### Community 203 - "test_clases.py"
Cohesion: 0.09
Nodes (22): ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_apply_class_equivalente_a_apply_battle_master(), _trait() (+14 more)

### Community 218 - "test_sun_soul.py"
Cohesion: 0.02
Nodes (47): SubclassDef, AscendantDragonFeatures, apply_sun_soul(), SunSoulFeatures, Registro, test_apply_ascendant_dragon_clase_incorrecta(), fake_apply(), test_apply_ascendant_dragon_registro() (+39 more)

## Knowledge Gaps
- **60 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `pick()` connect `pick` to `BattleMasterFeatures`, `AGENTS.md — DnDBalancer / dnd_sim`, `.alive`, `Cavalier (XGE)`, `PsiWarriorFeatures`, `RogueFeatures`, `contexto`, `Arquitectura de `dnd_sim``, `.cancel_disadvantage`, `pj_monje`, `test_swashbuckler_rakish.py`, `apply_fighter`, `test_lair.py`, `test_legendary.py`, `SoulknifeFeatures`, `inflict_damage`, `test_samurai.py`, `traits/__init__.py`, `test_zealot.py`, `AstralSelfFeatures`, `Any`, `ARCHITECTURE.md`, `MonkFeatures`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `SharpenTheBladeAction`, `test_cavalier.py`, `MasterOfTacticsAction`, `combatant.py`, `Mastermind (Pícaro, Xanathar's Guide to Everything)`, `apply_rogue`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `rules/classes/__init__.py`, `fighter.py`, `tactics.py`, `PJSpellAction`, `BeastFeatures`, `aplicar_lanzamiento`, `roll_modifiers.py`, `test_giant.py`, `apply_monk`, `test_champion.py`, `test_world_tree.py`, `Condition`, `Warrior of the Elements (PHB 2024)`, `Puntos de extensión de dnd_sim`, `Inquisitive (Pícaro, Xanathar's Guide to Everything)`, `Any`, `Warrior of Mercy (PHB 2024)`, `test_wild_magic.py`, `aliados_capaces`, `ArcaneArcherFeatures`, `martial_arts_die`, `test_battle_master.py`, `run_combat`, `Phantom (Pícaro, Tasha's Cauldron of Everything)`, `Thief (Pícaro, PHB 2024)`, `_ctx`, `test_swashbuckler_panache.py`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `saving_throw`, `test_phantom_tokens.py`, `WildHeartFeatures`, `ActionType`, `test_mastery.py`, `Attack`, `Way of the Long Death (Sword Coast Adventurer's Guide)`, `KenseiFeatures`, `apply_inquisitive`, `apply_soulknife`, `Monster`, `CombatContext`, `.get_flurry_cost_modifier`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 421 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 421 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0449497620306716 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_skills.py`, `BattleMasterFeatures`, `test_berserker.py`, `.alive`, `RogueFeatures`, `test_swashbuckler_rakish.py`, `contexto`, `test_lair.py`, `test_spells.py`, `test_legendary.py`, `test_eldritch_knight.py`, `inflict_damage`, `test_samurai.py`, `MonkFeatures`, `test_attach.py`, `test_cavalier.py`, `combatant.py`, `spell_parser.py`, `apply_rogue`, `test_wild_heart.py`, `roll_modifiers.py`, `test_arcane_trickster.py`, `test_parry.py`, `TelekineticMasterAction`, `load_monster`, `attack_modifiers`, `test_giant.py`, `test_beast.py`, `apply_monk`, `test_champion.py`, `test_rune_knight.py`, `Puntos de extensión de dnd_sim`, `ArcaneArcherFeatures`, `test_thief_supreme_sneak.py`, `test_battle_master.py`, `test_inquisitive_fighting.py`, `BerserkerFeatures`, `_ctx`, `test_swashbuckler_panache.py`, `dnd_sim/__init__.py`, `PsiBulwarkAction`, `saving_throw`, `attack_roll`, `test_phantom_tokens.py`, `condition_parser.py`, `Abilities`, `BarbarianFeatures`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `warnings`, `_escudo_partida`, `ActionType`, `test_mastery.py`, `Attack`, `loader.py`, `apply_inquisitive`, `test_hechizos_pj.py`, `test_enlarge.py`, `psionic_dice_count`, `Monster`, `test_phantom_ghost_walk.py`, `CombatContext`, `test_loader_actions.py`, `combat/__init__.py`, `pick`, `PsiWarriorFeatures`, `test_pack_tactics.py`, `pj_monje`, `test_world_tree.py`, `apply_fighter`, `test_traits.py`, `SoulknifeFeatures`, `traits/__init__.py`, `_mon`, `test_invisibility.py`, `rules/classes/__init__.py`, `test_assassin_primera_ronda.py`, `check_modifiers`, `Spellcasting`, `test_sun_soul.py`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.06826241134751773 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_ancestral_guardian.py`, `combat/__init__.py`, `test_berserker.py`, `test_swashbuckler_rakish.py`, `test_pack_tactics.py`, `pj_monje`, `contexto`, `test_world_tree.py`, `Condition`, `apply_fighter`, `test_proficiency.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `helpers/__init__.py`, `test_samurai.py`, `AstralSelfFeatures`, `_mon`, `test_legendary.py`, `test_traits.py`, `apply_barbarian`, `test_attach.py`, `test_cavalier.py`, `combatant.py`, `test_invisibility.py`, `apply_rogue`, `test_fighter.py`, `test_wild_heart.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `aplicar_lanzamiento`, `roll_modifiers.py`, `_revienta`, `legendary_parser.py`, `test_parry.py`, `test_mastermind_misdirection.py`, `_de`, `test_sustituir_ataque.py`, `load_monster`, `test_giant.py`, `test_beast.py`, `test_extra_damage.py`, `test_spells.py`, `apply_monk`, `test_champion.py`, `test_drunken_master.py`, `test_death.py`, `test_rune_knight.py`, `multiattack_parser.py`, `martial_arts_die`, `Spellcasting`, `test_battle_master.py`, `run_combat`, `test_reckless.py`, `BerserkerFeatures`, `_ctx`, `test_swashbuckler_panache.py`, `dnd_sim/__init__.py`, `saving_throw`, `attack_roll`, `test_sun_soul.py`, `Abilities`, `stub_salvacion`, `test_psi_warrior.py`, `warnings`, `_escudo_partida`, `ActionType`, `test_mastery.py`, `test_magical.py`, `test_soulknife_homing.py`, `loader.py`, `test_hechizos_pj.py`, `apply_soulknife`, `test_enlarge.py`, `psionic_dice_count`, `Monster`, `CombatContext`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
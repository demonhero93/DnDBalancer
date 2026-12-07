# Graph Report - DnDBalancer  (2026-12-07)

## Corpus Check
- 415 files · ~400,624 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 7697 nodes · 27503 edges · 228 communities (173 shown, 55 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 3426 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1139a6e3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_checks_escapes.py
- main.py
- test_berserker.py
- contexto
- pick
- Any
- test_drunken_master.py
- TurnResources
- apply_monk
- attack_modifiers
- LegendaryState
- test_spells.py
- test_utility.py
- test_legendary.py
- Attack
- test_eldritch_knight.py
- RuneKnightFeatures
- roll_modifiers.py
- test_samurai.py
- test_sun_soul.py
- test_zealot.py
- RngMax
- test_cleric_tablas.py
- apply_barbarian
- .alive
- Warrior of Shadow (PHB 2024)
- test_attach.py
- test_cavalier.py
- combatant.py
- spell_parser.py
- fighter.py
- apply_rogue
- pj_monje
- Condition
- .can_act
- puntos.py
- _mon
- BeastFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- SuddenStrikeAction
- test_arcane_trickster.py
- test_relentless.py
- TelekineticMasterAction
- _fighter
- test_assassin_primera_ronda.py
- AtaqueSustituido
- test_magic_resistance.py
- AttackModifiers
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- _RngSi
- test_champion.py
- attack_roll
- test_races.py
- test_death.py
- hooks
- Warrior of the Elements (PHB 2024)
- _ctx
- test_storm_herald.py
- Warrior of Mercy (PHB 2024)
- FighterFeatures
- test_thief_reflexes.py
- test_wild_magic.py
- AreaTargeting
- test_skills.py
- pytest
- test_battle_master.py
- ElementsFeatures
- ArcaneArcherFeatures
- test_life_domain.py
- test_inquisitive_fighting.py
- MultiattackAction
- BarbarianFeatures
- apply_soulknife
- _atacado
- SpellSlots
- apply_condition
- helpers/__init__.py
- test_backgrounds.py
- PsiBulwarkAction
- _ExplotaSiUsaRng
- D20Result
- test_phantom_deaths_friend.py
- apply_thief
- encounter.py
- test_soulknife_knack.py
- Abilities
- test_superior_invisibility.py
- stub_salvacion
- Combatant
- test_psi_warrior.py
- test_cunning_strike.py
- CunningHideAction
- test_assassin_death_strike.py
- ActionType
- test_mastery.py
- test_reckless.py
- test_devious_strikes.py
- Way of the Long Death (Sword Coast Adventurer's Guide)
- multiattack_parser.py
- traits/__init__.py
- load_monster
- DnD Sim
- loader.py
- legendary.py
- test_phantom_tokens.py
- test_hechizos_pj.py
- _commanda
- roll_initiative
- test_enlarge.py
- psionic_dice_count
- arcane_trickster_cantrips
- Monster
- .amount
- test_phantom_ghost_walk.py
- pathlib
- _hooks
- aplicar_lanzamiento
- save_modifiers
- test_undead_fortitude.py
- test_ancestral_guardian.py
- Thief (Pícaro, PHB 2024)
- AGENTS.md — DnDBalancer / dnd_sim
- _de
- ArcaneTricksterFeatures
- Puntos de extensión de dnd_sim
- apply_psi_warrior
- test_pack_tactics.py
- apply_class
- test_arquitectura.py
- test_swashbuckler_rakish.py
- test_soulknife_homing.py
- test_scout_ambush_master.py
- load_class_spell_list
- RollMode
- _efecto_hechizo
- test_swashbuckler_panache.py
- WeaponAttackAction
- Way of the Kensei (Xanathar's Guide to Everything)
- Warrior of the Open Hand (PHB 2024)
- test_mastermind_misdirection.py
- capas.py
- tactics.py
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- apply_eldritch_knight
- UsageKind
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- martial_arts_die
- WildHeartFeatures
- TestMonkTablaRasgos
- CombatState
- _tiene_reflejos_de_ladron
- apply_fighter
- CombatContext
- aliados_capaces
- PJSpellAction
- _RngSiFalla
- _RngSinLlamadas
- _ataque_carga
- Rasgos por nivel
- _trait
- rage_damage
- Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)
- .on_turn_start
- dnd_sim/__init__.py
- dorado.py
- test_lair.py
- argparse
- LegendaryAction
- __dir__
- __getattr__
- Arcane Trickster (Pícaro, PHB 2024)
- verificar.py
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- Arquitectura de `dnd_sim`
- test_proficiency.py
- test_parry_no_se_consulta_si_el_ataque_falla
- psionic_die_sides
- DamageRecorder
- TestMonkDatosSinEfecto
- Ascendant Aspect (17)
- TestMonkASIYDonEpico
- TestMonkNivelesSubclase
- TestMonkSalvacionesYHabilidades
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- test_preserve_life_split_vectores_exactos
- test_sin_subclase_el_dano_no_consulta_ataques_especiales
- test_versatile_trickster_no_cuenta_para_limite_efectos
- SunSoulFeatures
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 433 edges
2. `Attack` - 356 edges
3. `Condition` - 347 edges
4. `pick()` - 335 edges
5. `pj_monje()` - 314 edges
6. `apply_monk()` - 308 edges
7. `Monster` - 302 edges
8. `AttackRange` - 278 edges
9. `apply_condition()` - 269 edges
10. `attack_roll()` - 245 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Augment Breath` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Explosive Fury` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Usos` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (228 total, 55 thin omitted)

### Community 0 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (56): has_escape_text(), parse_escape(), _skills_for(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+48 more)

### Community 1 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (45): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+37 more)

### Community 3 - "contexto"
Cohesion: 0.05
Nodes (32): apply_open_hand(), OpenHandFeatures, test_apply_open_hand_registro(), test_combate_completo_reproducible_nivel_17(), crear_pj(), test_combate_completo_reproducible_nivel_3(), crear_pj(), test_combate_completo_reproducible_nivel_6() (+24 more)

### Community 4 - "pick"
Cohesion: 0.01
Nodes (48): monk_save_dc(), pick(), valid_targets(), _log_target(), select_area_targets(), _log_line(), BattleMasterRallyAction, FeintingAttackAction (+40 more)

### Community 5 - "Any"
Cohesion: 0.04
Nodes (28): _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), swashbuckler_initiative_bonus() (+20 more)

### Community 6 - "test_drunken_master.py"
Cohesion: 0.03
Nodes (43): apply_astral_self(), AstralSelfFeatures, apply_drunken_master(), DrunkenMasterFeatures, CheckModifiers, Registro, test_activar_brazos_cuesta_pf_y_explota(), test_apply_astral_self_registro() (+35 more)

### Community 7 - "TurnResources"
Cohesion: 0.08
Nodes (23): TurnResources, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+15 more)

### Community 8 - "apply_monk"
Cohesion: 0.02
Nodes (77): run_combat(), apply_monk(), apply_elements(), apply_shadow(), ShadowFeatures, CloakOfShadowsAction, ImprovedShadowStepAction, ShadowStepAction (+69 more)

### Community 9 - "attack_modifiers"
Cohesion: 0.10
Nodes (29): attack_modifiers(), Archivos modificados, Commits, DUDAS DE REGLA, Existentes, `get_flurry_variant` (nivel 17 Drunken Master), Nivel 11 — Drunkard's Luck, Nivel 17 — Intoxicated Frenzy (+21 more)

### Community 10 - "LegendaryState"
Cohesion: 0.11
Nodes (19): lair_phase(), LairAction, LegendaryState, _presupuesto(), MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub (+11 more)

### Community 11 - "test_spells.py"
Cohesion: 0.09
Nodes (62): Paquetes con fachada, build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, pj_guerrero100(), _spell_data() (+54 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (27): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+19 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (54): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno() (+46 more)

### Community 14 - "Attack"
Cohesion: 0.04
Nodes (56): AttackRange, Attack, apply_kensei(), test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar(), _decision(), _elige_candidato() (+48 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (39): _ek(), _orco(), _RngEspia, _RngQueExplota, test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 17 - "roll_modifiers.py"
Cohesion: 0.07
Nodes (22): check_modifiers(), _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), modificar_prueba(), modificar_salvacion() (+14 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_sun_soul.py"
Cohesion: 0.02
Nodes (51): SubclassDef, apply_ascendant_dragon(), AscendantDragonFeatures, _inferir_armas_kensei(), KenseiFeatures, _validar_armas_kensei(), apply_long_death(), LongDeathFeatures (+43 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (78): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion(), _decision() (+70 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "test_cleric_tablas.py"
Cohesion: 0.07
Nodes (18): channel_divinity_uses(), _clamp(), cleric_cantrips_known(), cleric_prepared_spells(), divine_spark_dice(), divine_strike_dice(), _proficiency_bonus(), spell_attack_bonus() (+10 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (47): apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7(), test_apply_habilidad_fuera_de_lista_lanza_error() (+39 more)

### Community 24 - ".alive"
Cohesion: 0.03
Nodes (29): parse_damage_type(), _objetivo_enganche(), _aliados_en_aura(), _aliados_heridos(), ChannelDivinityAction, _divine_spark_damage(), _divine_spark_heal(), DivineInterventionAction (+21 more)

### Community 25 - "Warrior of Shadow (PHB 2024)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, Existentes, Nivel 11 — Improved Shadow Step, Nivel 17 — Cloak of Shadows, Nivel 3 — Shadow Arts, Nivel 6 — Shadow Step (+6 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (84): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _bajo_ataque(), _cargar_main(), _cavalier(), _defiende() (+76 more)

### Community 28 - "combatant.py"
Cohesion: 0.05
Nodes (15): ability_mod(), normalize_ability(), proficiency_bonus(), _clean(), normalize_skill(), skill_ability(), _parse_proficiencies(), _skill_name() (+7 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (32): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+24 more)

### Community 30 - "fighter.py"
Cohesion: 0.04
Nodes (43): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), eldritch_knight_prepared() (+35 more)

### Community 31 - "apply_rogue"
Cohesion: 0.05
Nodes (99): superior_mobility_bonus(), apply_rogue(), apply_scout(), apply_swashbuckler(), _assassin(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin() (+91 more)

### Community 32 - "pj_monje"
Cohesion: 0.04
Nodes (38): apply_mercy(), MercyFeatures, test_apply_mercy_clase_incorrecta(), test_apply_mercy_equivale_a_apply_class(), test_apply_mercy_nivel_insuficiente(), test_apply_mercy_registro(), test_combate_completo_reproducible_nivel_11(), crear_pj() (+30 more)

### Community 33 - "Condition"
Cohesion: 0.07
Nodes (36): Condition, _fuego(), _parchea_fuego(), _piedra(), test_cloud_rune_guards_sin_rng(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo(), test_fire_rune_dos_invocaciones_dejan_una_sola_marca() (+28 more)

### Community 34 - ".can_act"
Cohesion: 0.06
Nodes (14): apply_wild_magic(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.11
Nodes (38): apply_wild_heart(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), fijo(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6() (+30 more)

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.09
Nodes (17): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+9 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "SuddenStrikeAction"
Cohesion: 0.11
Nodes (11): SuddenStrikeAction, Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3) (+3 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.23
Nodes (27): apply_arcane_trickster(), _ctx_con_combatientes(), _ctx_con_lanzador(), _hechizo(), _lista(), _pj(), _rasgo(), test_apply_class_y_apply_arcane_trickster_construyen_lo_mismo() (+19 more)

### Community 44 - "test_relentless.py"
Cohesion: 0.08
Nodes (23): _build_traits(), _declara_uso(), _entradas(), parse_traits(), Attach, _ya_cegado_por(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd() (+15 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "_fighter"
Cohesion: 0.07
Nodes (25): second_wind_uses(), _action_surge(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto() (+17 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.20
Nodes (9): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (26): ConditionEffect, ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+18 more)

### Community 50 - "AttackModifiers"
Cohesion: 0.15
Nodes (27): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+19 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.10
Nodes (16): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.12
Nodes (52): _beast(), _en_furia(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_fiereza(), test_al_terminar_la_furia_quita_forma_y_arma() (+44 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "_RngSi"
Cohesion: 0.04
Nodes (17): _contexto(), FlurryOfBlowsAction, PatientDefenseAction, DUDAS DE REGLA, TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor, TestMonkEmpoweredStrikes, TestMonkExtraAttack (+9 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (41): apply_champion(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+33 more)

### Community 60 - "attack_roll"
Cohesion: 0.14
Nodes (33): attack_roll(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+25 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 63 - "hooks"
Cohesion: 0.07
Nodes (24): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino() (+16 more)

### Community 64 - "Warrior of the Elements (PHB 2024)"
Cohesion: 0.15
Nodes (12): Archivos modificados, Commits, Decisiones de simulación, Existentes, `get_flurry_variant` (nivel 17 Drunken Master, O30), Nuevos, Puntos de extensión, Resumen (+4 more)

### Community 65 - "_ctx"
Cohesion: 0.06
Nodes (65): GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), _invocada() (+57 more)

### Community 66 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (32): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+24 more)

### Community 67 - "Warrior of Mercy (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Hand of Harm — EFECTO, Hand of Harm — EFECTO, Hand of Healing — EFECTO (+12 more)

### Community 68 - "FighterFeatures"
Cohesion: 0.09
Nodes (5): ActionSurgeAction, SecondWindAction, _en_5_pies(), FighterFeatures, _rasgo()

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.26
Nodes (13): _luchar(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak(), test_el_segundo_turno_solo_ocurre_en_la_ronda_1() (+5 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (29): _con_cola(), _con_efecto(), espia(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+21 more)

### Community 71 - "AreaTargeting"
Cohesion: 0.16
Nodes (24): _check_fields(), _construir(), _error(), AreaTargeting, _default_targeting(), ctx_combat(), pj_area(), _area_action() (+16 more)

### Community 72 - "test_skills.py"
Cohesion: 0.07
Nodes (19): _resolve_mods(), skill_bonus(), skill_check(), fusionar_modo(), test_primal_knowledge_tira_intimidacion_como_fue(), test_atletismo_recibe_ventaja_para_el_champion(), test_la_ventaja_de_atletismo_se_anula_con_desventaja(), test_las_demas_habilidades_no_reciben_ventaja_del_champion() (+11 more)

### Community 73 - "pytest"
Cohesion: 0.04
Nodes (24): preserve_life_split(), ClassDef, register_class(), apply_cleric(), ClericFeatures, _rasgo(), apply_life(), _añadir_hechizos_dominio() (+16 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.09
Nodes (33): apply_battle_master(), _atacado_fijo(), _bm(), _completa(), _ripostea_directa(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master() (+25 more)

### Community 76 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 77 - "test_life_domain.py"
Cohesion: 0.08
Nodes (22): _aliados_para_preservar(), _enemigo(), _monstruo_aliado(), _pj_life(), test_aliados_para_preservar_excluye_muertos(), test_aliados_para_preservar_excluye_no_bloodied(), test_aliados_para_preservar_incluye_propio_clerigo(), test_blessed_healer_solo_si_cura_a_otro() (+14 more)

### Community 78 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 79 - "MultiattackAction"
Cohesion: 0.20
Nodes (14): MultiattackAction, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+6 more)

### Community 80 - "BarbarianFeatures"
Cohesion: 0.06
Nodes (8): BarbarianFeatures, ExtendRageAction, RageAction, _rasgo(), _armas_melee_de(), BerserkerFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 81 - "apply_soulknife"
Cohesion: 0.04
Nodes (53): apply_soulknife(), _es_hoja_psiquica(), PsychicBladeBonusAction, PsychicVeilAction, SoulknifeFeatures, Alta, Dados psiónicos, Datos sin efecto (+45 more)

### Community 82 - "_atacado"
Cohesion: 0.11
Nodes (32): consumir_marcas(), _atacado(), _ejecuta(), _mods(), _parry(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco() (+24 more)

### Community 83 - "SpellSlots"
Cohesion: 0.14
Nodes (23): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), _hechizo() (+15 more)

### Community 84 - "apply_condition"
Cohesion: 0.05
Nodes (86): apply_condition(), ConditionAction, end_turn(), _label(), resolve_attack_range(), begin_turn(), ctx_5(), _espada_fija() (+78 more)

### Community 85 - "helpers/__init__.py"
Cohesion: 0.10
Nodes (30): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+22 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (17): bulwark_targets(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 88 - "_ExplotaSiUsaRng"
Cohesion: 0.09
Nodes (30): _accion_feinting(), _atacado_dos_enemigos(), _conoce_sweeping(), _decide(), _ExplotaSiUsaRng, _RngIdx, test_el_ataque_de_reaccion_no_activa_maniobras_de_sesion_1(), test_el_uso_no_se_gasta_si_no_se_ejecuta() (+22 more)

### Community 89 - "D20Result"
Cohesion: 0.12
Nodes (32): D20Result, test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20(), test_el_motor_decide_y_gasta_el_dado_en_el_ataque(), test_parry_no_actua_cuando_el_battle_master_es_el_atacante() (+24 more)

### Community 90 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 91 - "apply_thief"
Cohesion: 0.10
Nodes (15): apply_thief(), ThiefFeatures, _nombres_acciones(), _rasgo(), test_sin_picaro_de_nivel_5_no_hay_cunning_strike(), test_apply_class_thief_equivale_a_apply_thief(), test_fast_hands_es_dato_sin_efecto(), test_second_story_work_es_dato_sin_efecto() (+7 more)

### Community 92 - "encounter.py"
Cohesion: 0.12
Nodes (12): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra(), _resultado() (+4 more)

### Community 93 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 94 - "Abilities"
Cohesion: 0.17
Nodes (22): Abilities, PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_owlbear_multiattack_exact_counts(), test_sin_condiciones_el_dano_no_cambia(), _guerrero_y_ogro(), _target(), test_attack_roll_log_modifier() (+14 more)

### Community 95 - "test_superior_invisibility.py"
Cohesion: 0.13
Nodes (14): _as_condition(), _condicion_bloqueada(), _contar(), _queda_accion(), remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad() (+6 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.17
Nodes (28): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+20 more)

### Community 97 - "Combatant"
Cohesion: 0.09
Nodes (13): Carpetas, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), Combatant (+5 more)

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (15): _guardado(), _psi(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+7 more)

### Community 99 - "test_cunning_strike.py"
Cohesion: 0.20
Nodes (14): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+6 more)

### Community 100 - "CunningHideAction"
Cohesion: 0.12
Nodes (8): expertise_count(), CunningHideAction, SteadyAimAction, _elegir_expertise(), _rasgo(), Cómo añadir una subclase, Rogue / Pícaro (PHB 2024), test_expertise_cuenta_por_nivel()

### Community 101 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (33): unerring_eye_uses(), roll_dice(), DamageType, log_line(), sample(), ActionType, AttackAction, AttackEntry (+25 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.15
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+17 more)

### Community 104 - "test_reckless.py"
Cohesion: 0.23
Nodes (19): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+11 more)

### Community 105 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 106 - "Way of the Long Death (Sword Coast Adventurer's Guide)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Mastery of Death, Nivel 17 — Touch of the Long Death, Nivel 3 — Touch of Death (+7 more)

### Community 107 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada()

### Community 108 - "traits/__init__.py"
Cohesion: 0.04
Nodes (14): StateEffect, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), MartialAdvantage (+6 more)

### Community 109 - "load_monster"
Cohesion: 0.08
Nodes (35): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+27 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.03
Nodes (60): doblar_dados(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects() (+52 more)

### Community 112 - "legendary.py"
Cohesion: 0.16
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), registrar_resistencia_legendaria()

### Community 113 - "test_phantom_tokens.py"
Cohesion: 0.09
Nodes (28): tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto(), test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia() (+20 more)

### Community 114 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (24): spell_slots_for(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+16 more)

### Community 115 - "_commanda"
Cohesion: 0.19
Nodes (17): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles(), test_commanders_strike_no_se_decide_sin_dados() (+9 more)

### Community 116 - "roll_initiative"
Cohesion: 0.20
Nodes (13): d20(), roll_d20(), roll_initiative(), Champion (PHB 2024), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng() (+5 more)

### Community 117 - "test_enlarge.py"
Cohesion: 0.08
Nodes (54): pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+46 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "arcane_trickster_cantrips"
Cohesion: 0.15
Nodes (9): arcane_trickster_cantrips(), arcane_trickster_prepared(), _trucos_iniciales(), _validar_hechizos(), _validar_trucos(), Archivos principales, Arcane Trickster (Pícaro, PHB 2024), test_tabla_de_preparados_niveles_3_a_20() (+1 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (85): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+77 more)

### Community 121 - ".amount"
Cohesion: 0.12
Nodes (9): Datos sin efecto, Decisiones de simulación, DUDAS DE REGLA, Escenario dorado: `subclase_cleric_life_17`, Hechizos de dominio, Life Domain (Dominio de la Vida, PHB 2024), Rasgos por nivel, test_supreme_healing_cure_wounds_espacio_1_max() (+1 more)

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 124 - "_hooks"
Cohesion: 0.13
Nodes (7): _avisar_muerte(), _hooks(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _salvar_a_cero()

### Community 125 - "aplicar_lanzamiento"
Cohesion: 0.22
Nodes (12): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+4 more)

### Community 126 - "save_modifiers"
Cohesion: 0.26
Nodes (9): save_modifiers(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica() (+1 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.16
Nodes (25): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+17 more)

### Community 129 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "_de"
Cohesion: 0.04
Nodes (18): assassinate_extra_damage(), _living_enemies(), GiantFeatures, _objetivos_impel(), _en_60_pies(), _es_aliado(), _furia_de(), _armas_propias() (+10 more)

### Community 132 - "ArcaneTricksterFeatures"
Cohesion: 0.08
Nodes (6): ArcaneTricksterFeatures, _bloquear_hechizo_lanzador(), _condicion_incapacitado(), _max_slot_level(), Spell Thief (17), test_registrado_con_tercio_int_lista_mago_y_minimo_3()

### Community 133 - "Puntos de extensión de dnd_sim"
Cohesion: 0.02
Nodes (24): ChampionFeatures, EldritchKnightFeatures, RogueFeatures, apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction (+16 more)

### Community 134 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "apply_class"
Cohesion: 0.03
Nodes (33): apply_class(), normalize_class_name(), _params_de(), test_apply_ascendant_dragon_equivale_a_apply_class(), test_apply_ascendant_dragon_nivel_insuficiente(), test_apply_astral_self_clase_incorrecta(), fake_apply(), test_apply_astral_self_equivale_a_apply_class() (+25 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "test_swashbuckler_rakish.py"
Cohesion: 0.18
Nodes (17): _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura(), test_a_solas_sin_otras_criaturas_no_consume_rng(), test_con_aliado_capaz_no_se_evalua_rakish(), test_con_ventaja_no_se_evalua_rakish(), test_rakish_activa_sneak_a_solas_en_el_ataque() (+9 more)

### Community 140 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 141 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 142 - "load_class_spell_list"
Cohesion: 0.14
Nodes (6): load_class_spell_list(), _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 143 - "RollMode"
Cohesion: 0.09
Nodes (31): RollMode, _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba (+23 more)

### Community 144 - "_efecto_hechizo"
Cohesion: 0.19
Nodes (6): _ctx_spell_thief(), _efecto_hechizo(), test_spell_thief_hechizo_robado_aparece_en_lanzables(), test_spell_thief_lanzador_no_puede_repetir_hechizo(), test_spell_thief_otros_objetivos_area_no_afectados(), test_spell_thief_truco_o_nivel_alto_solo_anula_no_roba()

### Community 145 - "test_swashbuckler_panache.py"
Cohesion: 0.05
Nodes (38): PanacheAction, SwashbucklerFeatures, romper_panache(), Decisiones de simulación, Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13) (+30 more)

### Community 146 - "WeaponAttackAction"
Cohesion: 0.24
Nodes (9): WeaponAttackAction, _habilitar_armas_naturales(), _espiar_attack_roll(), _pj_con_garras(), test_garras_ataque_extra_una_vez_por_turno(), test_garras_dano_cortante_con_furia(), test_garras_extra_tambien_si_la_tirada_falla(), test_garras_no_extra_con_accion_bonus() (+1 more)

### Community 147 - "Way of the Kensei (Xanathar's Guide to Everything)"
Cohesion: 0.11
Nodes (16): Archivos modificados, "Armas de Monje adicionales" (Kensei Weapons, O32b), Commits, DUDAS DE REGLA, Existentes, Nivel 11 — Sharpen the Blade, Nivel 17 — Unerring Accuracy, Nivel 3 — Path of the Kensei (+8 more)

### Community 148 - "Warrior of the Open Hand (PHB 2024)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Fleet Step, Nivel 17 — Quivering Palm, Nivel 6 — Wholeness of Body (+6 more)

### Community 149 - "test_mastermind_misdirection.py"
Cohesion: 0.04
Nodes (40): normalize_tool(), apply_mastermind(), MastermindFeatures, MasterOfTacticsAction, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3) (+32 more)

### Community 150 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 151 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.13
Nodes (12): Activación, Arms of the Astral Self (3), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Efectos mientras están activos, Escenario dorado, Resumen de rasgos (+4 more)

### Community 153 - "apply_eldritch_knight"
Cohesion: 0.24
Nodes (10): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19() (+2 more)

### Community 154 - "UsageKind"
Cohesion: 0.17
Nodes (16): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+8 more)

### Community 155 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.13
Nodes (11): Draconic Disciple (3), Draconic Presence, Draconic Strike, DUDAS DE REGLA, Escenario dorado, Resumen de rasgos, Tests, Tongue of Dragons (+3 more)

### Community 156 - "martial_arts_die"
Cohesion: 0.04
Nodes (29): breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_damage_dice(), breath_damage_die(), breath_line_size(), breath_uses_per_combat() (+21 more)

### Community 157 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (4): _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_class_registra_wild_heart()

### Community 161 - "apply_fighter"
Cohesion: 0.07
Nodes (36): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), _RngBajo, test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+28 more)

### Community 162 - "CombatContext"
Cohesion: 0.04
Nodes (32): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _log(), HandOfHealingAction, _absorber_pv_temporales(), AidAction, AuraOfLifeAction (+24 more)

### Community 163 - "aliados_capaces"
Cohesion: 0.06
Nodes (31): aliados_capaces(), _condicion_posicional(), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador, 5. Enganches disponibles en ClericFeatures, 6. Pasos tipo (+23 more)

### Community 164 - "PJSpellAction"
Cohesion: 0.11
Nodes (10): SpellcastingDef, PJSpellAction, Eldritch Knight (Guerrero, PHB 2024), Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), PENDIENTES CONOCIDOS (no hacer ahora), PENDIENTES CONOCIDOS (no hacer ahora), PREGUNTAS ABIERTAS (+2 more)

### Community 167 - "_ataque_carga"
Cohesion: 0.26
Nodes (9): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo(), test_ferocious_charger_salvacion_fallida_derriba_y_exitosa_no(), test_ferocious_charger_solo_cuerpo_a_cuerpo_y_solo_tras_impactar() (+1 more)

### Community 168 - "Rasgos por nivel"
Cohesion: 0.25
Nodes (8): Damage Resistance (EFECTO), Destructive Stride (EFECTO), Empowered Strikes (de la subclase) (EFECTO), Nivel 11 — Stride of the Elements, Nivel 17 — Elemental Epitome, Nivel 3 — Elemental Attunement, Nivel 6 — Elemental Burst, Rasgos por nivel

### Community 169 - "_trait"
Cohesion: 0.12
Nodes (40): _check_fallada(), _con_estilo(), _enemigo(), _mods(), _objetivo(), _RngSi, _save_fallada(), _saving_nueva() (+32 more)

### Community 170 - "rage_damage"
Cohesion: 0.19
Nodes (8): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 171 - "Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (10): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nuevos, Resumen, Tests (+2 more)

### Community 173 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (42): _apply_condition_riders(), SaveAction, AreaSaveAction, desenganchar(), intentar_desenganche(), AncestralGuardianFeatures, apply_battlerager(), BattleragerFeatures (+34 more)

### Community 174 - "dorado.py"
Cohesion: 0.27
Nodes (7): calcular(), _combatiente_subclase(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

### Community 175 - "test_lair.py"
Cohesion: 0.12
Nodes (19): load_lair(), pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido() (+11 more)

### Community 176 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 181 - "Arcane Trickster (Pícaro, PHB 2024)"
Cohesion: 0.22
Nodes (8): Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), DUDAS DE REGLA, Mage Hand Legerdemain (3) — dato sin efecto, Magical Ambush (9), Rasgos por nivel, Spellcasting (3), Tabla de espacios y preparados

### Community 187 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 188 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 189 - "Arquitectura de `dnd_sim`"
Cohesion: 0.33
Nodes (6): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 193 - "test_proficiency.py"
Cohesion: 0.09
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 196 - "test_parry_no_se_consulta_si_el_ataque_falla"
Cohesion: 0.33
Nodes (4): test_parry_no_se_consulta_si_el_ataque_falla(), test_relentless_no_consulta_pick_por_debajo_del_nivel_15(), _revienta(), test_riposte_no_dispara_tras_un_acierto_enemigo()

### Community 200 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 204 - "Ascendant Aspect (17)"
Cohesion: 0.50
Nodes (4): Ascendant Aspect (17), Augment Breath, Blindsight, Explosive Fury

### Community 218 - "SunSoulFeatures"
Cohesion: 0.04
Nodes (26): apply_sun_soul(), SunSoulFeatures, test_combate_completo_reproducible_nivel_17(), crear_pj(), test_combate_completo_reproducible_nivel_3(), crear_pj(), test_combate_completo_reproducible_nivel_6(), crear_pj() (+18 more)

## Knowledge Gaps
- **55 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `pick()` connect `pick` to `test_checks_escapes.py`, `Thief (Pícaro, PHB 2024)`, `AGENTS.md — DnDBalancer / dnd_sim`, `_de`, `ArcaneTricksterFeatures`, `Puntos de extensión de dnd_sim`, `apply_psi_warrior`, `Any`, `apply_monk`, `attack_modifiers`, `LegendaryState`, `test_utility.py`, `test_legendary.py`, `load_class_spell_list`, `Attack`, `RuneKnightFeatures`, `test_swashbuckler_panache.py`, `test_samurai.py`, `roll_modifiers.py`, `Way of the Kensei (Xanathar's Guide to Everything)`, `test_mastermind_misdirection.py`, `Warrior of the Open Hand (PHB 2024)`, `tactics.py`, `.alive`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `Warrior of Shadow (PHB 2024)`, `test_cavalier.py`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `WildHeartFeatures`, `martial_arts_die`, `pj_monje`, `apply_fighter`, `CombatContext`, `.can_act`, `PJSpellAction`, `BeastFeatures`, `aliados_capaces`, `Rasgos por nivel`, `Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)`, `dnd_sim/__init__.py`, `_RngSi`, `test_champion.py`, `Phantom (Pícaro, Tasha's Cauldron of Everything)`, `Arquitectura de `dnd_sim``, `Warrior of the Elements (PHB 2024)`, `Warrior of Mercy (PHB 2024)`, `FighterFeatures`, `test_wild_magic.py`, `test_battle_master.py`, `ElementsFeatures`, `ArcaneArcherFeatures`, `Ascendant Aspect (17)`, `BarbarianFeatures`, `apply_soulknife`, `apply_condition`, `PsiBulwarkAction`, `apply_thief`, `encounter.py`, `test_sun_soul.py`, `CunningHideAction`, `ActionType`, `test_mastery.py`, `Way of the Long Death (Sword Coast Adventurer's Guide)`, `legendary.py`, `roll_initiative`, `Monster`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 421 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 421 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_checks_escapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05765765765765766 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_checks_escapes.py`, `test_berserker.py`, `contexto`, `pick`, `apply_monk`, `attack_modifiers`, `LegendaryState`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `Attack`, `test_eldritch_knight.py`, `RuneKnightFeatures`, `roll_modifiers.py`, `test_samurai.py`, `test_sun_soul.py`, `RngMax`, `.alive`, `test_attach.py`, `test_cavalier.py`, `combatant.py`, `spell_parser.py`, `apply_rogue`, `pj_monje`, `_mon`, `test_arcane_trickster.py`, `test_relentless.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `test_giant.py`, `test_beast.py`, `_RngSi`, `test_champion.py`, `attack_roll`, `hooks`, `_ctx`, `test_storm_herald.py`, `test_skills.py`, `pytest`, `test_battle_master.py`, `ArcaneArcherFeatures`, `test_inquisitive_fighting.py`, `BarbarianFeatures`, `apply_soulknife`, `_atacado`, `SpellSlots`, `apply_condition`, `PsiBulwarkAction`, `apply_thief`, `Abilities`, `test_superior_invisibility.py`, `stub_salvacion`, `Combatant`, `test_psi_warrior.py`, `test_cunning_strike.py`, `CunningHideAction`, `test_assassin_death_strike.py`, `ActionType`, `test_mastery.py`, `test_devious_strikes.py`, `traits/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `test_enlarge.py`, `psionic_dice_count`, `Monster`, `test_phantom_ghost_walk.py`, `save_modifiers`, `_de`, `ArcaneTricksterFeatures`, `Puntos de extensión de dnd_sim`, `apply_psi_warrior`, `test_pack_tactics.py`, `RollMode`, `test_swashbuckler_panache.py`, `UsageKind`, `WildHeartFeatures`, `CombatContext`, `_ataque_carga`, `dnd_sim/__init__.py`, `test_lair.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_checks_escapes.py`, `main.py`, `test_berserker.py`, `contexto`, `pick`, `test_drunken_master.py`, `apply_monk`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `roll_modifiers.py`, `test_samurai.py`, `test_sun_soul.py`, `apply_barbarian`, `test_attach.py`, `test_cavalier.py`, `combatant.py`, `spell_parser.py`, `apply_rogue`, `pj_monje`, `Condition`, `_mon`, `combat/attack.py`, `_revienta`, `test_relentless.py`, `_fighter`, `test_magic_resistance.py`, `AttackModifiers`, `test_giant.py`, `test_beast.py`, `test_extra_damage.py`, `_RngSi`, `test_champion.py`, `attack_roll`, `test_death.py`, `hooks`, `_ctx`, `test_storm_herald.py`, `AreaTargeting`, `test_battle_master.py`, `test_life_domain.py`, `apply_soulknife`, `_atacado`, `apply_condition`, `helpers/__init__.py`, `_ExplotaSiUsaRng`, `D20Result`, `Abilities`, `test_superior_invisibility.py`, `stub_salvacion`, `Combatant`, `test_psi_warrior.py`, `ActionType`, `test_mastery.py`, `test_reckless.py`, `load_monster`, `loader.py`, `test_hechizos_pj.py`, `_commanda`, `test_enlarge.py`, `psionic_dice_count`, `Monster`, `aplicar_lanzamiento`, `test_ancestral_guardian.py`, `test_pack_tactics.py`, `test_swashbuckler_rakish.py`, `test_soulknife_homing.py`, `RollMode`, `test_swashbuckler_panache.py`, `test_mastermind_misdirection.py`, `martial_arts_die`, `apply_fighter`, `_ataque_carga`, `rage_damage`, `dnd_sim/__init__.py`, `test_proficiency.py`, `test_parry_no_se_consulta_si_el_ataque_falla`, `SunSoulFeatures`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
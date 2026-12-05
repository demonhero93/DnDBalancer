# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 370 files · ~338,482 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 6362 nodes · 22802 edges · 182 communities (142 shown, 40 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2646 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0d0b5093`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- pick
- test_berserker.py
- test_regeneration.py
- RuneKnightFeatures
- RogueFeatures
- test_swashbuckler_rakish.py
- ActionUsage
- Condition
- Rune Knight (TCE)
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- Attack
- test_eldritch_knight.py
- TurnResources
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- WildMagicFeatures
- apply_barbarian
- spells/__init__.py
- apply_fighter
- test_attach.py
- test_cavalier.py
- AreaSaveAction
- spell_parser.py
- fighter.py
- pj_picaro
- InsightfulFightingAction
- test_fighter.py
- test_conditions.py
- puntos.py
- AttackRange
- monk.py
- json
- test_scout_sudden_strike.py
- inflict_damage
- _revienta
- martial_arts_die
- test_arcane_trickster.py
- attack_roll
- TelekineticMasterAction
- test_mastermind_misdirection.py
- rogue/__init__.py
- AtaqueSustituido
- test_magic_resistance.py
- attack_modifiers
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- apply_monk
- test_champion.py
- Monk / Monje (PHB 2024)
- test_races.py
- test_death.py
- load_class_spell_list
- rage_damage
- test_rune_knight.py
- SwashbucklerFeatures
- ctx_runas
- Soulknife (Pícaro, PHB 2024)
- test_thief_reflexes.py
- test_wild_magic.py
- SaveDamage
- .spell_thief_intercept
- test_condition_immunities.py
- test_battle_master.py
- encounter.py
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- monk_save_dc
- ExtraDamage
- test_multiattack.py
- random
- _de
- verificar.py
- apply_condition
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- saving_throw
- D20Result
- apply_phantom
- ActionSurgeAction
- _con_estilo
- condition_parser.py
- Abilities
- BarbarianFeatures
- stub_salvacion
- WildHeartFeatures
- _guardado
- loader.py
- dorado.py
- _escudo_partida
- ActionType
- test_mastery.py
- SpellcastingDef
- test_soulknife_homing.py
- load_monster
- DnD Sim
- legendary_parser.py
- test_inquisitive_eye_for_weakness.py
- test_enlarge.py
- test_psi_warrior.py
- test_apply_monk_subclase_clase_incorrecta
- Monster
- apply_scout
- contexto
- pathlib
- test_hechizos_pj.py
- CombatContext
- test_loader_actions.py
- test_undead_fortitude.py
- test_ancestral_guardian.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- Any
- psionic_dice_count
- CombatState
- test_pack_tactics.py
- apply_class
- test_arquitectura.py
- build_spell_actions
- test_world_tree.py
- test_phantom_deaths_friend.py
- apply_rune_knight
- RollMode
- apply_soulknife
- helpers/__init__.py
- dnd_sim/__init__.py
- test_storm_herald.py
- test_phantom_tokens.py
- Arquitectura de `dnd_sim`
- aliados_capaces
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _ctx
- Scout (Pícaro, Xanathar's Guide to Everything)
- checks.py
- test_assassin_primera_ronda.py
- test_monk_tablas.py
- Thief (Pícaro, PHB 2024)
- TestMonkDatosSinEfecto
- TestMonkTablaRasgos
- run_combat
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- AscendantDragonFeatures
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 308 edges
3. `Monster` - 300 edges
4. `Attack` - 288 edges
5. `apply_condition()` - 245 edges
6. `attack_roll()` - 234 edges
7. `pick()` - 231 edges
8. `pj_picaro()` - 227 edges
9. `AttackRange` - 225 edges
10. `apply_rogue()` - 223 edges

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

## Communities (182 total, 40 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.04
Nodes (34): parse_escape(), _skills_for(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+26 more)

### Community 1 - "pick"
Cohesion: 0.04
Nodes (12): pick(), _armas_propias(), _ctx_con_rng(), _CtxConRng, _otros_enemigos(), FeintingAttackAction, _aliados(), _aliados_elegibles() (+4 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "test_regeneration.py"
Cohesion: 0.28
Nodes (11): _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion(), test_el_troll_muere_en_su_turno_si_no_puede_regenerarse(), test_la_regeneracion_aparece_en_un_combate_completo() (+3 more)

### Community 5 - "RogueFeatures"
Cohesion: 0.03
Nodes (23): _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), sneak_attack_dice(), stroke_of_luck_uses(), wails_from_the_grave_dice(), CunningHideAction, SteadyAimAction (+15 more)

### Community 6 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (33): swashbuckler_initiative_bonus(), apply_swashbuckler(), _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura(), test_a_solas_sin_otras_criaturas_no_consume_rng() (+25 more)

### Community 7 - "ActionUsage"
Cohesion: 0.10
Nodes (17): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+9 more)

### Community 8 - "Condition"
Cohesion: 0.14
Nodes (25): PsychicVeilAction, Condition, Psychic Veil (13), _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13() (+17 more)

### Community 9 - "Rune Knight (TCE)"
Cohesion: 0.09
Nodes (14): _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+6 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (35): load_lair(), _contexto_de(), lair_phase(), LairAction, LegendaryState, _presupuesto(), ctx_combat_quieto(), pj_lair() (+27 more)

### Community 11 - "test_spells.py"
Cohesion: 0.14
Nodes (46): parse_spell(), spell_action(), pj_guerrero100(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_un_cantrip_de_ataque_construye_un_ataque_magico(), test_un_cantrip_de_salvacion_construye_un_save_damage_magico() (+38 more)

### Community 12 - "test_utility.py"
Cohesion: 0.10
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "Attack"
Cohesion: 0.07
Nodes (21): Attack, ability_check_bonus(), test_parry_no_se_consulta_si_el_ataque_falla(), _revienta(), test_riposte_no_dispara_tras_un_acierto_enemigo(), _parchea_warding(), test_warding_convierte_el_impacto_en_fallo(), test_warding_no_convierte_un_critico_natural_y_aun_asi_resiste() (+13 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (54): eldritch_knight_prepared(), MultiattackAction, apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _RngEspia (+46 more)

### Community 16 - "TurnResources"
Cohesion: 0.12
Nodes (29): TurnResources, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+21 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.04
Nodes (70): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult (+62 more)

### Community 21 - "RngMax"
Cohesion: 0.07
Nodes (51): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+43 more)

### Community 22 - "WildMagicFeatures"
Cohesion: 0.06
Nodes (15): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+7 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (49): rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+41 more)

### Community 24 - "spells/__init__.py"
Cohesion: 0.07
Nodes (23): _parse_condicion_spell(), _parse_estado_spell(), SpellAttackAction, SpellFixedDamageAction, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, _accion_ataque() (+15 more)

### Community 25 - "apply_fighter"
Cohesion: 0.08
Nodes (24): apply_fighter(), apply_samurai(), test_sin_subclase_no_se_registra_la_accion_rally(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista(), test_archery_permite_acertar_donde_sin_el_bonus_se_fallaria() (+16 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (88): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), 8. Trampas de tests, 8. Trampas de tests, _accion_marca(), _ataque_carga(), _bajo_ataque() (+80 more)

### Community 28 - "AreaSaveAction"
Cohesion: 0.06
Nodes (25): _auto_condition_effects(), _check_fields(), _construir(), _error(), SaveAction, AreaSaveAction, ConditionEffect, Ascendant Aspect (17) (+17 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.09
Nodes (22): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+14 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (31): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+23 more)

### Community 31 - "pj_picaro"
Cohesion: 0.05
Nodes (80): normalize_tool(), rogue_weapon_mastery_count(), apply_rogue(), apply_mastermind(), apply_thief(), CheckModifiers, Master of Intrigue (3), _con_assassin() (+72 more)

### Community 33 - "test_fighter.py"
Cohesion: 0.07
Nodes (66): second_wind_uses(), _action_surge(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas(), _RngBajo, _save_fallada() (+58 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.10
Nodes (42): end_turn(), resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load() (+34 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "AttackRange"
Cohesion: 0.08
Nodes (52): AttackRange, apply_wild_heart(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _mon(), _mods(), _pick_fijo() (+44 more)

### Community 37 - "monk.py"
Cohesion: 0.15
Nodes (6): breath_augmented_cone_size(), breath_augmented_line_size(), breath_cone_size(), breath_line_size(), breath_uses_per_combat(), _proficiency_bonus()

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "inflict_damage"
Cohesion: 0.03
Nodes (44): Paquetes con fachada, parse_damage_type(), _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque() (+36 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "martial_arts_die"
Cohesion: 0.17
Nodes (6): breath_augmented_damage_die(), breath_damage_dice(), breath_damage_die(), _clamp(), martial_arts_die(), TestMonkTablasBasicas

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.05
Nodes (54): arcane_trickster_cantrips(), arcane_trickster_prepared(), apply_arcane_trickster(), ArcaneTricksterFeatures, _validar_hechizos(), _validar_trucos(), Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024) (+46 more)

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (20): attack_roll(), test_marca_al_impactar_con_ataque_cuerpo_a_cuerpo(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 47 - "rogue/__init__.py"
Cohesion: 0.04
Nodes (26): apply_assassin(), AssassinFeatures, apply_inquisitive(), MastermindFeatures, ScoutFeatures, Alta, Alta, DUDAS DE REGLA (+18 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.08
Nodes (36): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), _objetivo(), _spell_data() (+28 more)

### Community 50 - "attack_modifiers"
Cohesion: 0.10
Nodes (28): attack_modifiers(), check_modifiers(), _condiciones(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+20 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.07
Nodes (19): apply_giant(), GiantFeatures, MightyImpelAction, _objetivos_impel(), _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+11 more)

### Community 53 - "test_beast.py"
Cohesion: 0.12
Nodes (58): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+50 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "apply_monk"
Cohesion: 0.05
Nodes (22): _contexto(), FlurryOfBlowsAction, PatientDefenseAction, apply_monk(), test_apply_ascendant_dragon_equivale_a_apply_class(), test_apply_ascendant_dragon_nivel_insuficiente(), TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor (+14 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (46): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+38 more)

### Community 60 - "Monk / Monje (PHB 2024)"
Cohesion: 0.15
Nodes (6): deflect_redirect_damage(), deflect_reduce_damage(), Cómo añadir una subclase, Escenario dorado, Monk / Monje (PHB 2024), TestMonkDeflectAttacks

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_death.py"
Cohesion: 0.14
Nodes (17): living_teams(), _objetivo_enganche(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+9 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.17
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "rage_damage"
Cohesion: 0.22
Nodes (7): _clamp(), extra_attacks_for(), rage_damage(), test_rage_damage_tabla_phb(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (40): _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+32 more)

### Community 66 - "SwashbucklerFeatures"
Cohesion: 0.10
Nodes (4): d20(), roll_d20(), SwashbucklerFeatures, Champion (PHB 2024)

### Community 67 - "ctx_runas"
Cohesion: 0.07
Nodes (34): giants_might_uses(), GiantsMightAction, RuneInvokeAction, modificar_prueba(), _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba() (+26 more)

### Community 68 - "Soulknife (Pícaro, PHB 2024)"
Cohesion: 0.18
Nodes (10): Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3), Psychic Blades (3) (+2 more)

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.19
Nodes (14): _luchar(), _tiene_reflejos_de_ladron(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak() (+6 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (29): _con_cola(), _con_efecto(), espia(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+21 more)

### Community 71 - "SaveDamage"
Cohesion: 0.23
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 72 - ".spell_thief_intercept"
Cohesion: 0.21
Nodes (5): _bloquear_hechizo_lanzador(), _condicion_incapacitado(), _max_slot_level(), _robar_hechizo(), _trucos_iniciales()

### Community 73 - "test_condition_immunities.py"
Cohesion: 0.15
Nodes (12): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+4 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (125): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+117 more)

### Community 75 - "encounter.py"
Cohesion: 0.10
Nodes (15): combat_finished(), resolve_roll_mode(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra() (+7 more)

### Community 76 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 77 - "monk_save_dc"
Cohesion: 0.29
Nodes (3): monk_save_dc(), stunning_strike_dc(), TestMonkCDs

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "_de"
Cohesion: 0.02
Nodes (24): _oportunidad_contra_bando(), actor_is_alive(), _en_accion_de_ataque(), _living_enemies(), _sustituir_ataque_por_hechizo(), _armas_melee_de(), _aliados_heridos(), _cd_ataque() (+16 more)

### Community 83 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 84 - "apply_condition"
Cohesion: 0.07
Nodes (61): has_escape_text(), ability_check(), apply_condition(), EscapeCheck, begin_turn(), ctx_5(), pj_guerrero500(), test_el_bando_pj_tambien_puede_ser_inmune() (+53 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.08
Nodes (33): PanacheAction, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3) (+25 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 88 - "saving_throw"
Cohesion: 0.03
Nodes (39): assassinate_extra_damage(), _apply_condition_riders(), _efectos_de_impacto(), _reaccion_si_procede(), _trigger_after_attack_roll(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), _log_target() (+31 more)

### Community 89 - "D20Result"
Cohesion: 0.12
Nodes (33): D20Result, fijar(), espia(), _atacado_fijo(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico(), _d20() (+25 more)

### Community 90 - "apply_phantom"
Cohesion: 0.10
Nodes (30): wails_from_the_grave_uses(), apply_phantom(), _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre() (+22 more)

### Community 91 - "ActionSurgeAction"
Cohesion: 0.08
Nodes (4): ActionSurgeAction, SecondWindAction, _en_5_pies(), _rasgo()

### Community 92 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "condition_parser.py"
Cohesion: 0.10
Nodes (11): normalize_ability(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+3 more)

### Community 94 - "Abilities"
Cohesion: 0.06
Nodes (42): Carpetas, Abilities, _tag_modificadores(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil() (+34 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.11
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.06
Nodes (67): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+59 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 99 - "loader.py"
Cohesion: 0.05
Nodes (35): parse_attach_effects(), _resistencia_legendaria(), _apply_enlarged_damage(), _build_legendary(), _build_traits(), _extract_multiattack_alternatives(), _norm_name(), _parse_attack_actions() (+27 more)

### Community 100 - "dorado.py"
Cohesion: 0.16
Nodes (11): calcular(), _combatiente_subclase(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia(), _funciones() (+3 more)

### Community 101 - "_escudo_partida"
Cohesion: 0.09
Nodes (20): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+12 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (31): __dir__(), __getattr__(), unerring_eye_uses(), roll_dice(), DamageType, log_line(), proficiency_bonus(), sample() (+23 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 105 - "SpellcastingDef"
Cohesion: 0.07
Nodes (22): spell_slots_for(), SpellcastingDef, PJSpellAction, test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), test_spellcastingdef_valida_la_progresión_y_expone_espacios(), DUDAS DE REGLA (+14 more)

### Community 108 - "test_soulknife_homing.py"
Cohesion: 0.13
Nodes (23): hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre(), test_la_adicional_no_se_ofrece_sin_haber_atacado_con_la_hoja() (+15 more)

### Community 109 - "load_monster"
Cohesion: 0.07
Nodes (34): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+26 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "legendary_parser.py"
Cohesion: 0.06
Nodes (28): parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre() (+20 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 117 - "test_enlarge.py"
Cohesion: 0.15
Nodes (23): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice() (+15 more)

### Community 118 - "test_psi_warrior.py"
Cohesion: 0.22
Nodes (19): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+11 more)

### Community 119 - "test_apply_monk_subclase_clase_incorrecta"
Cohesion: 0.22
Nodes (4): test_apply_monk_subclase_clase_incorrecta(), test_apply_monk_subclase_nivel_insuficiente(), fake_apply(), test_registro_subclase_falsa_limpio()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (79): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+71 more)

### Community 121 - "apply_scout"
Cohesion: 0.11
Nodes (29): superior_mobility_bonus(), apply_scout(), _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1() (+21 more)

### Community 122 - "contexto"
Cohesion: 0.27
Nodes (19): test_golpe_de_suerte_se_integra_en_la_tirada_de_ataque(), _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano() (+11 more)

### Community 123 - "pathlib"
Cohesion: 0.11
Nodes (15): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+7 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.08
Nodes (51): SpellSlots, construir_acciones(), preparar_hechizos(), _muestrear(), pj_lanzador(), _caster(), _def_a5(), _def_mago_falso() (+43 more)

### Community 125 - "CombatContext"
Cohesion: 0.10
Nodes (8): CombatContext, _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellAction, SpellStateAction, apply_concentration(), _tiene_estado()

### Community 126 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.11
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "Any"
Cohesion: 0.06
Nodes (11): MartialArtsBonusAction, _rasgo(), AspectOfTheWyrmAction, _contexto(), _elegir_tipo_elemental(), a) Frightful Presence, Aspect of the Wyrm (11), b) Resistance (+3 more)

### Community 133 - "psionic_dice_count"
Cohesion: 0.12
Nodes (12): psionic_dice_count(), psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia() (+4 more)

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "apply_class"
Cohesion: 0.06
Nodes (44): apply_class(), _params_de(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart(), test_apply_class_por_clave_aplica_zealot(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_requiere_nivel_3(), _trait() (+36 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "build_spell_actions"
Cohesion: 0.18
Nodes (12): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_reaccion_gasta_su_uso_propio() (+4 more)

### Community 139 - "test_world_tree.py"
Cohesion: 0.08
Nodes (25): _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+17 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 141 - "apply_rune_knight"
Cohesion: 0.07
Nodes (26): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego() (+18 more)

### Community 143 - "RollMode"
Cohesion: 0.11
Nodes (27): RollMode, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+19 more)

### Community 144 - "apply_soulknife"
Cohesion: 0.09
Nodes (27): apply_soulknife(), SoulknifeFeatures, test_la_adicional_no_cambia_la_lista_del_picaro_base(), _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto() (+19 more)

### Community 145 - "helpers/__init__.py"
Cohesion: 0.21
Nodes (14): _espada_fija(), _hacha(), pj_guerrero_sin_armas(), pj_regeneracion(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio() (+6 more)

### Community 146 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (43): ability_mod(), Attach, AncestralGuardianFeatures, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, CallTheHuntBonus (+35 more)

### Community 147 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (32): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+24 more)

### Community 152 - "test_phantom_tokens.py"
Cohesion: 0.19
Nodes (14): _proficiency_bonus(), tokens_of_the_departed_max(), _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9() (+6 more)

### Community 153 - "Arquitectura de `dnd_sim`"
Cohesion: 0.33
Nodes (6): Arquitectura de `dnd_sim`, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 156 - "aliados_capaces"
Cohesion: 0.06
Nodes (20): MasterOfTacticsAction, aliados_capaces(), Master of Tactics (3), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador, 5. Pasos tipo (+12 more)

### Community 159 - "_ctx"
Cohesion: 0.13
Nodes (39): _ctx(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja(), test_atacar_deja_de_ser_invisible() (+31 more)

### Community 162 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 163 - "checks.py"
Cohesion: 0.05
Nodes (12): expertise_count(), _clean(), normalize_skill(), skill_ability(), _skill_name(), _trait_skills(), CombatantType, _elegir_habilidades() (+4 more)

### Community 167 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 196 - "test_monk_tablas.py"
Cohesion: 0.11
Nodes (7): extra_attacks_for(), focus_points(), TestMonkAtaquesPorAccion, TestMonkDadosArtesMarciales, TestMonkMovimientoSinArmadura, TestMonkPuntosEnfoque, TestMonkSalvacionesYHabilidades

### Community 197 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 207 - "run_combat"
Cohesion: 0.14
Nodes (13): run_combat(), _summarize_damage(), DamageRecorder, _eventos(), _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_dos_combates_seguidos_empiezan_con_el_aliento_cargado(), test_dragon_nunca_usa_el_aliento_dos_turnos_seguidos_sin_recarga() (+5 more)

### Community 218 - "AscendantDragonFeatures"
Cohesion: 0.06
Nodes (15): apply_ascendant_dragon(), AscendantDragonFeatures, Registro, test_apply_ascendant_dragon_clase_incorrecta(), fake_apply(), test_apply_ascendant_dragon_registro(), test_draconic_disciple_propiedades_nivel_3(), test_draconic_disciple_propiedades_nivel_6() (+7 more)

## Knowledge Gaps
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_skills.py`, `pick`, `test_berserker.py`, `RuneKnightFeatures`, `RogueFeatures`, `test_pack_tactics.py`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `apply_rune_knight`, `test_legendary.py`, `test_eldritch_knight.py`, `apply_soulknife`, `test_spells.py`, `dnd_sim/__init__.py`, `StormHeraldFeatures`, `test_storm_herald.py`, `test_samurai.py`, `RngMax`, `RollMode`, `spells/__init__.py`, `test_attach.py`, `test_cavalier.py`, `AreaSaveAction`, `spell_parser.py`, `pj_picaro`, `_ctx`, `test_conditions.py`, `checks.py`, `AttackRange`, `test_assassin_primera_ronda.py`, `inflict_damage`, `test_arcane_trickster.py`, `attack_roll`, `TelekineticMasterAction`, `test_magic_resistance.py`, `attack_modifiers`, `test_giant.py`, `test_beast.py`, `apply_monk`, `test_champion.py`, `test_rune_knight.py`, `SwashbucklerFeatures`, `ctx_runas`, `.spell_thief_intercept`, `test_condition_immunities.py`, `test_battle_master.py`, `_de`, `apply_condition`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `saving_throw`, `AscendantDragonFeatures`, `apply_phantom`, `condition_parser.py`, `Abilities`, `BarbarianFeatures`, `stub_salvacion`, `WildHeartFeatures`, `_guardado`, `loader.py`, `ActionType`, `test_mastery.py`, `legendary_parser.py`, `test_enlarge.py`, `test_psi_warrior.py`, `Monster`, `contexto`, `test_hechizos_pj.py`, `CombatContext`, `test_loader_actions.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04406779661016949 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_relentless.py`, `test_swashbuckler_rakish.py`, `Condition`, `test_lair.py`, `test_spells.py`, `test_phantom_deaths_friend.py`, `apply_rune_knight`, `Attack`, `test_eldritch_knight.py`, `TurnResources`, `helpers/__init__.py`, `dnd_sim/__init__.py`, `test_storm_herald.py`, `test_samurai.py`, `RngMax`, `test_legendary.py`, `RollMode`, `test_phantom_tokens.py`, `apply_fighter`, `test_attach.py`, `test_cavalier.py`, `pj_picaro`, `_ctx`, `test_fighter.py`, `test_conditions.py`, `AttackRange`, `test_assassin_primera_ronda.py`, `test_scout_sudden_strike.py`, `_revienta`, `attack_roll`, `TelekineticMasterAction`, `test_mastermind_misdirection.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `attack_modifiers`, `test_beast.py`, `build_spell_actions`, `test_champion.py`, `test_utility.py`, `test_death.py`, `test_rune_knight.py`, `ctx_runas`, `test_thief_reflexes.py`, `SaveDamage`, `test_condition_immunities.py`, `test_battle_master.py`, `apply_condition`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `D20Result`, `apply_phantom`, `Abilities`, `stub_salvacion`, `loader.py`, `_escudo_partida`, `ActionType`, `test_mastery.py`, `test_soulknife_homing.py`, `load_monster`, `test_inquisitive_eye_for_weakness.py`, `test_enlarge.py`, `test_psi_warrior.py`, `apply_scout`, `contexto`, `test_hechizos_pj.py`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 205 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 205 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.043623043623043624 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `test_skills.py`, `AGENTS.md — DnDBalancer / dnd_sim`, `Any`, `RuneKnightFeatures`, `RogueFeatures`, `Condition`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `StormHeraldFeatures`, `test_zealot.py`, `WildMagicFeatures`, `spells/__init__.py`, `Arquitectura de `dnd_sim``, `apply_fighter`, `test_cavalier.py`, `aliados_capaces`, `AreaSaveAction`, `pj_picaro`, `InsightfulFightingAction`, `test_conditions.py`, `checks.py`, `inflict_damage`, `TelekineticMasterAction`, `rogue/__init__.py`, `test_giant.py`, `apply_monk`, `Monk / Monje (PHB 2024)`, `SwashbucklerFeatures`, `Soulknife (Pícaro, PHB 2024)`, `Thief (Pícaro, PHB 2024)`, `test_wild_magic.py`, `SaveDamage`, `.spell_thief_intercept`, `test_condition_immunities.py`, `test_battle_master.py`, `encounter.py`, `Phantom (Pícaro, Tasha's Cauldron of Everything)`, `_de`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `saving_throw`, `ActionSurgeAction`, `WildHeartFeatures`, `ActionType`, `test_mastery.py`, `SpellcastingDef`, `test_soulknife_homing.py`, `Monster`, `CombatContext`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
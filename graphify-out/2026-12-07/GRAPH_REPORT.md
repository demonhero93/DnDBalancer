# Graph Report - DnDBalancer  (2026-12-07)

## Corpus Check
- 414 files · ~399,700 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 7688 nodes · 27474 edges · 219 communities (165 shown, 54 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 3406 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1139a6e3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_checks_escapes.py
- main.py
- test_berserker.py
- _RngSi
- pick
- ThiefFeatures
- test_drunken_master.py
- ActionUsage
- apply_monk
- .cancel_disadvantage
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- Attack
- test_eldritch_knight.py
- RuneKnightFeatures
- pytest
- test_samurai.py
- apply_class
- test_zealot.py
- RngMax
- test_cleric_tablas.py
- apply_barbarian
- cleric/actions.py
- .get_flurry_cost_modifier
- test_attach.py
- test_cavalier.py
- _rasgo
- spell_parser.py
- fighter.py
- apply_rogue
- pj_monje
- test_world_tree.py
- .can_act
- puntos.py
- test_wild_heart.py
- BeastFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- Scout (Pícaro, Xanathar's Guide to Everything)
- test_arcane_trickster.py
- test_superior_invisibility.py
- TelekineticMasterAction
- MasterOfTacticsAction
- test_assassin_primera_ronda.py
- AtaqueSustituido
- test_magic_resistance.py
- attack_modifiers
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- FlurryOfBlowsAction
- test_champion.py
- test_parry.py
- test_races.py
- test_death.py
- RepeatSave
- .get_unarmed_damage_type
- test_rune_knight.py
- _mon
- Warrior of Mercy (PHB 2024)
- CavalierFeatures
- test_thief_reflexes.py
- test_wild_magic.py
- AreaTargeting
- test_skills.py
- ClericFeatures
- test_battle_master.py
- MonkFeatures
- test_life_domain.py
- helpers/__init__.py
- test_multiattack.py
- BarbarianFeatures
- apply_soulknife
- condition_parser.py
- spells/__init__.py
- _ctx
- test_martial_advantage.py
- test_backgrounds.py
- PsiBulwarkAction
- _marcado
- attack_roll
- test_phantom_deaths_friend.py
- trait_parser.py
- encounter.py
- SoulknifeFeatures
- Abilities
- WorldTreeFeatures
- stub_salvacion
- Combatant
- test_psi_warrior.py
- test_cunning_strike.py
- Respuestas C1-C10 (O32a)
- test_assassin_death_strike.py
- ActionType
- test_mastery.py
- ._terminar_quivering_palm
- test_devious_strikes.py
- Way of the Long Death (Sword Coast Adventurer's Guide)
- multiattack_parser.py
- traits/__init__.py
- load_monster
- DnD Sim
- loader.py
- KenseiFeatures
- test_phantom_tokens.py
- test_hechizos_pj.py
- test_inquisitive_eye_for_weakness.py
- test_azer.py
- Condition
- psionic_dice_count
- .repetir_d20
- Monster
- HealEffect
- test_phantom_ghost_walk.py
- pathlib
- inflict_damage
- aplicar_lanzamiento
- test_soulknife_veil.py
- test_undead_fortitude.py
- test_ancestral_guardian.py
- Thief (Pícaro, PHB 2024)
- AGENTS.md — DnDBalancer / dnd_sim
- _de
- Any
- dnd_sim/__init__.py
- PsiWarriorFeatures
- test_pack_tactics.py
- test_shadow.py
- test_arquitectura.py
- test_swashbuckler_rakish.py
- test_soulknife_homing.py
- test_scout_ambush_master.py
- load_class_spell_list
- test_traits.py
- al_acertar
- test_swashbuckler_panache.py
- Receta para añadir una subclase del Cleric (Dominio)
- Way of the Kensei (Xanathar's Guide to Everything)
- Warrior of the Open Hand (PHB 2024)
- apply_assassin
- capas.py
- tactics.py
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- BerserkerFeatures
- test_loader_actions.py
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- Monk / Monje (PHB 2024)
- WildHeartFeatures
- TestMonkTablaRasgos
- CombatState
- _tiene_reflejos_de_ladron
- test_clases.py
- CombatContext
- aliados_capaces
- hechizo_soportado
- _RngSiFalla
- _RngSinLlamadas
- breath_uses_per_combat
- Rasgos por nivel
- apply_fighter
- rage_damage
- _RngNo
- begin_turn
- apply_save_damage
- dorado.py
- AreaSaveAction
- argparse
- LegendaryAction
- __dir__
- __getattr__
- breath_damage_die
- verificar.py
- ability_check
- _clamp
- ARCHITECTURE.md
- psionic_die_sides
- TestMonkDatosSinEfecto
- test_monk_tablas.py
- test_sun_soul.py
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

## Communities (219 total, 54 thin omitted)

### Community 0 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (47): has_escape_text(), parse_escape(), _skills_for(), EscapeCheck, resolve_attack_range(), pj_guerrero500(), _ataque(), _check_fijo() (+39 more)

### Community 1 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "_RngSi"
Cohesion: 0.04
Nodes (38): apply_open_hand(), OpenHandFeatures, _accion_feinting(), test_feinting_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_rally_es_elegible_con_bonus_libre_y_decision_aleatoria(), TestMonkDeflectAttacks, TestMonkEmpoweredStrikes, test_apply_open_hand_registro() (+30 more)

### Community 4 - "pick"
Cohesion: 0.01
Nodes (45): monk_save_dc(), parse_damage_type(), pick(), _objetivo_enganche(), valid_targets(), _log_target(), select_area_targets(), _hostil() (+37 more)

### Community 5 - "ThiefFeatures"
Cohesion: 0.04
Nodes (17): _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), _dano_ojo_debilidad() (+9 more)

### Community 6 - "test_drunken_master.py"
Cohesion: 0.05
Nodes (29): apply_drunken_master(), DrunkenMasterFeatures, CheckModifiers, test_apply_drunken_master_equivale_a_apply_class(), test_apply_drunken_master_nivel_insuficiente(), test_apply_drunken_master_registro(), test_bonus_proficiencies_nivel_3(), test_combate_completo_drunken_master_reproducible() (+21 more)

### Community 7 - "ActionUsage"
Cohesion: 0.08
Nodes (25): _uso_de_entrada(), ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player() (+17 more)

### Community 8 - "apply_monk"
Cohesion: 0.03
Nodes (80): run_combat(), apply_monk(), apply_ascendant_dragon(), apply_astral_self(), apply_elements(), elemental_burst_damage_die(), ElementsFeatures, apply_long_death() (+72 more)

### Community 9 - ".cancel_disadvantage"
Cohesion: 0.12
Nodes (14): Archivos modificados, Commits, Existentes, `get_flurry_variant` (nivel 17 Drunken Master), Nivel 11 — Drunkard's Luck, Nivel 17 — Intoxicated Frenzy, Nivel 3 — Bonus Proficiencies + Drunken Technique, Nuevos (+6 more)

### Community 10 - "test_lair.py"
Cohesion: 0.09
Nodes (30): lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo(), lairs_dir() (+22 more)

### Community 11 - "test_spells.py"
Cohesion: 0.09
Nodes (62): build_spell_actions(), parse_spell(), parse_spellcasting(), SpellAction, SpellFixedDamageAction, spell_action(), apply_concentration(), pj_guerrero100() (+54 more)

### Community 12 - "test_utility.py"
Cohesion: 0.10
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "Attack"
Cohesion: 0.05
Nodes (39): extra_attacks_for(), AttackRange, Attack, apply_kensei(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar(), test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+31 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.06
Nodes (60): eldritch_knight_cantrips(), eldritch_knight_prepared(), MultiattackAction, _sustituir_ataque_por_hechizo(), apply_eldritch_knight(), modificar_salvacion(), _modificar_tirada(), Magical Ambush (9) (+52 more)

### Community 17 - "pytest"
Cohesion: 0.07
Nodes (29): apply_inquisitive(), check_modifiers(), Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos (+21 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.07
Nodes (46): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+38 more)

### Community 19 - "apply_class"
Cohesion: 0.02
Nodes (50): apply_class(), normalize_class_name(), _params_de(), SubclassDef, AscendantDragonFeatures, Registro, test_apply_ascendant_dragon_clase_incorrecta(), fake_apply() (+42 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (68): apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion(), _decision() (+60 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "test_cleric_tablas.py"
Cohesion: 0.07
Nodes (18): channel_divinity_uses(), _clamp(), cleric_cantrips_known(), cleric_prepared_spells(), divine_spark_dice(), divine_strike_dice(), _proficiency_bonus(), spell_attack_bonus() (+10 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.07
Nodes (48): rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+40 more)

### Community 24 - "cleric/actions.py"
Cohesion: 0.13
Nodes (16): ChannelDivinityAction, _divine_spark_damage(), _divine_spark_heal(), DivineInterventionAction, _ejecutar_efecto(), _hay_aliado_herido(), _hay_enemigo(), _hay_no_muerto() (+8 more)

### Community 25 - ".get_flurry_cost_modifier"
Cohesion: 0.07
Nodes (25): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Improved Shadow Step, Nivel 17 — Cloak of Shadows, Nivel 3 — Shadow Arts (+17 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (77): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+69 more)

### Community 28 - "_rasgo"
Cohesion: 0.03
Nodes (16): _rasgo(), AstralSelfFeatures, AwakenedAstralSelfAction, _contexto(), VisageBodyAction, Registro, test_arms_propiedades_nivel_3(), test_awakened_propiedades_nivel_17() (+8 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (37): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+29 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (24): action_surge_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp(), giants_might_die_sides(), indomitable_uses() (+16 more)

### Community 31 - "apply_rogue"
Cohesion: 0.05
Nodes (92): superior_mobility_bonus(), apply_rogue(), apply_scout(), apply_thief(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20() (+84 more)

### Community 32 - "pj_monje"
Cohesion: 0.03
Nodes (44): apply_mercy(), _contexto(), MercyFeatures, HandOfHealingAction, test_activar_brazos_cuesta_pf_y_explota(), test_brazos_no_se_ofrecen_si_ya_activos(), test_apply_mercy_equivale_a_apply_class(), test_apply_mercy_nivel_insuficiente() (+36 more)

### Community 33 - "test_world_tree.py"
Cohesion: 0.07
Nodes (26): apply_world_tree(), _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado() (+18 more)

### Community 34 - ".can_act"
Cohesion: 0.06
Nodes (14): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.10
Nodes (36): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart(), test_apply_requiere_clase_barbara() (+28 more)

### Community 38 - "json"
Cohesion: 0.11
Nodes (12): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+4 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.08
Nodes (20): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _efectos_tras_tirada() (+12 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.06
Nodes (51): arcane_trickster_cantrips(), arcane_trickster_prepared(), apply_arcane_trickster(), ArcaneTricksterFeatures, Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), Archivos principales, DUDAS DE REGLA (+43 more)

### Community 44 - "test_superior_invisibility.py"
Cohesion: 0.11
Nodes (25): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+17 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.21
Nodes (8): AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (33): save_modifiers(), ctx_quieto(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+25 more)

### Community 50 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.08
Nodes (16): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+8 more)

### Community 53 - "test_beast.py"
Cohesion: 0.05
Nodes (109): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+101 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "FlurryOfBlowsAction"
Cohesion: 0.14
Nodes (5): FlurryOfBlowsAction, PatientDefenseAction, TestMonkFlurryOfBlows, TestMonkHeightenedFocus, TestMonkPatientDefense

### Community 59 - "test_champion.py"
Cohesion: 0.04
Nodes (59): heroic_rally_amount(), d20(), roll_d20(), apply_champion(), ChampionFeatures, _condiciones(), _eludir_ventaja(), evaluar_d20() (+51 more)

### Community 60 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 61 - "test_races.py"
Cohesion: 0.10
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 63 - "RepeatSave"
Cohesion: 0.07
Nodes (19): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo() (+11 more)

### Community 64 - ".get_unarmed_damage_type"
Cohesion: 0.11
Nodes (14): Tests, Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, `get_flurry_variant` (nivel 17 Drunken Master, O30), Nuevos (+6 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (114): giants_might_uses(), rune_uses(), runes_known_count(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm(), _escudo_partida() (+106 more)

### Community 66 - "_mon"
Cohesion: 0.08
Nodes (39): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+31 more)

### Community 67 - "Warrior of Mercy (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Hand of Harm — EFECTO, Hand of Harm — EFECTO, Hand of Healing — EFECTO (+12 more)

### Community 68 - "CavalierFeatures"
Cohesion: 0.05
Nodes (8): ActionSurgeAction, SecondWindAction, _en_5_pies(), _es_aliado(), _rasgo(), _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.26
Nodes (13): _luchar(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak(), test_el_segundo_turno_solo_ocurre_en_la_ronda_1() (+5 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.06
Nodes (34): FormOfTheBeast, NaturalWeapon, apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion() (+26 more)

### Community 71 - "AreaTargeting"
Cohesion: 0.24
Nodes (20): AreaTargeting, _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), test_cada_pj_es_elegido_aproximadamente_el_62_5_por_ciento() (+12 more)

### Community 72 - "test_skills.py"
Cohesion: 0.08
Nodes (12): ctx_skills(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos(), test_escape_con_competencia_en_atletismo_sube_el_bono(), test_normalize_skill_acepta_espacios_y_spanish(), test_normalize_skill_desconocida_lanza_value_error() (+4 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (107): _reducir_dano_recibido(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm() (+99 more)

### Community 76 - "MonkFeatures"
Cohesion: 0.11
Nodes (5): MonkFeatures, Draconic Strike, Efectos mientras están activos, "Armas de Monje adicionales" (Kensei Weapons, O32b), Existentes

### Community 77 - "test_life_domain.py"
Cohesion: 0.06
Nodes (24): _aliados_para_preservar(), apply_life(), _encadenar_after_spell_cast(), LifeFeatures, _enemigo(), _monstruo_aliado(), _pj_life(), test_aliados_para_preservar_excluye_muertos() (+16 more)

### Community 78 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (27): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+19 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "BarbarianFeatures"
Cohesion: 0.05
Nodes (12): normalize_ability(), _parse_proficiencies(), WeaponAttackAction, CombatantType, BarbarianFeatures, ExtendRageAction, _rasgo(), _habilitar_armas_naturales() (+4 more)

### Community 81 - "apply_soulknife"
Cohesion: 0.07
Nodes (36): apply_soulknife(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9) (+28 more)

### Community 82 - "condition_parser.py"
Cohesion: 0.07
Nodes (18): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+10 more)

### Community 83 - "spells/__init__.py"
Cohesion: 0.13
Nodes (23): SpellSlots, construir_acciones(), estadisticas_lanzador(), PCSpellcasting, pj_lanzador(), _caster(), _enemigo(), _hechizo() (+15 more)

### Community 84 - "_ctx"
Cohesion: 0.07
Nodes (73): apply_condition(), ConditionAction, end_turn(), _ctx(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+65 more)

### Community 85 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.14
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 88 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 89 - "attack_roll"
Cohesion: 0.07
Nodes (55): D20Result, RollMode, attack_roll(), _mode_tag(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling() (+47 more)

### Community 90 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 91 - "trait_parser.py"
Cohesion: 0.25
Nodes (3): _declara_uso(), _entradas(), _usage()

### Community 92 - "encounter.py"
Cohesion: 0.10
Nodes (16): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra() (+8 more)

### Community 93 - "SoulknifeFeatures"
Cohesion: 0.09
Nodes (15): _es_hoja_psiquica(), SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3() (+7 more)

### Community 94 - "Abilities"
Cohesion: 0.09
Nodes (33): Abilities, ability_mod(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate() (+25 more)

### Community 95 - "WorldTreeFeatures"
Cohesion: 0.17
Nodes (4): _aliados_heridos(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 96 - "stub_salvacion"
Cohesion: 0.17
Nodes (28): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+20 more)

### Community 97 - "Combatant"
Cohesion: 0.09
Nodes (9): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, resolve_roll_mode() (+1 more)

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "test_cunning_strike.py"
Cohesion: 0.20
Nodes (14): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+6 more)

### Community 100 - "Respuestas C1-C10 (O32a)"
Cohesion: 0.16
Nodes (6): apply_cleric(), PJSpellAction, test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_un_combatiente_sin_lanzamiento_no_tiene_espacios_y_reset_es_inofensivo(), PREGUNTAS ABIERTAS, Respuestas C1-C10 (O32a)

### Community 101 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (38): Paquetes con fachada, breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_line_size(), expertise_count(), unerring_eye_uses() (+30 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.27
Nodes (18): ctx_mastery(), _arma(), _atacante(), _hab(), _objetivo(), test_el_motor_invoca_topple_al_acertar(), test_graze_aplica_el_modificador_de_caracteristica_al_fallar(), test_graze_sin_modificador_positivo_no_hace_dano() (+10 more)

### Community 104 - "._terminar_quivering_palm"
Cohesion: 0.11
Nodes (3): _contexto(), QuiveringPalmAction, WholenessOfBodyAction

### Community 105 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 106 - "Way of the Long Death (Sword Coast Adventurer's Guide)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Mastery of Death, Nivel 17 — Touch of the Long Death, Nivel 3 — Touch of Death (+7 more)

### Community 107 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (7): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 108 - "traits/__init__.py"
Cohesion: 0.05
Nodes (11): DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), SuperiorInvisibility, _es_radiante(), _guardar_salvacion() (+3 more)

### Community 109 - "load_monster"
Cohesion: 0.06
Nodes (41): _armor_class_value(), load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+33 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.05
Nodes (41): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre() (+33 more)

### Community 112 - "KenseiFeatures"
Cohesion: 0.07
Nodes (5): _contexto(), _inferir_armas_kensei(), KenseiFeatures, SharpenTheBladeAction, _validar_armas_kensei()

### Community 113 - "test_phantom_tokens.py"
Cohesion: 0.08
Nodes (29): tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), Alta, _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto() (+21 more)

### Community 114 - "test_hechizos_pj.py"
Cohesion: 0.14
Nodes (19): spell_slots_for(), preparar_hechizos(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto() (+11 more)

### Community 115 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 116 - "test_azer.py"
Cohesion: 0.21
Nodes (16): HeatedBody, _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 117 - "Condition"
Cohesion: 0.11
Nodes (42): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+34 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - ".repetir_d20"
Cohesion: 0.18
Nodes (3): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (84): arcane_shot_options_known(), arcane_shot_uses(), TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero() (+76 more)

### Community 121 - "HealEffect"
Cohesion: 0.13
Nodes (7): preserve_life_split(), HealEffect, test_preserve_life_split_pool_cero_o_negativo(), test_preserve_life_split_vectores_exactos(), test_supreme_healing_cure_wounds_espacio_1_max(), test_supreme_healing_healing_word_espacio_1_max(), PLAN OPTIMIZACIÓN — Life Domain (O33)

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 124 - "inflict_damage"
Cohesion: 0.09
Nodes (13): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros() (+5 more)

### Community 125 - "aplicar_lanzamiento"
Cohesion: 0.22
Nodes (12): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+4 more)

### Community 126 - "test_soulknife_veil.py"
Cohesion: 0.34
Nodes (12): _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse(), test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible(), test_velo_psiquico_reset_restaura_uso_y_estado() (+4 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (13): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+5 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 129 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "_de"
Cohesion: 0.02
Nodes (38): _living_enemies(), _armas_melee_de(), _objetivos_impel(), _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura() (+30 more)

### Community 132 - "Any"
Cohesion: 0.13
Nodes (7): _bloquear_hechizo_lanzador(), _condicion_incapacitado(), _max_slot_level(), _robar_hechizo(), _trucos_iniciales(), _validar_hechizos(), _validar_trucos()

### Community 133 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (16): Attach, BattleragerFeatures, EldritchKnightFeatures, RogueFeatures, AssassinFeatures, InquisitiveFeatures, InsightfulFightingAction, MastermindFeatures (+8 more)

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "test_shadow.py"
Cohesion: 0.04
Nodes (33): apply_shadow(), _contexto(), ShadowFeatures, CloakOfShadowsAction, ImprovedShadowStepAction, ShadowStepAction, test_apply_shadow_equivale_a_apply_class(), test_apply_shadow_nivel_insuficiente() (+25 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (36): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota() (+28 more)

### Community 140 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 141 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 142 - "load_class_spell_list"
Cohesion: 0.18
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 144 - "al_acertar"
Cohesion: 0.31
Nodes (6): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria()

### Community 145 - "test_swashbuckler_panache.py"
Cohesion: 0.04
Nodes (53): swashbuckler_initiative_bonus(), apply_swashbuckler(), PanacheAction, SwashbucklerFeatures, romper_panache(), Decisiones de simulación, Alta, Datos sin efecto (+45 more)

### Community 146 - "Receta para añadir una subclase del Cleric (Dominio)"
Cohesion: 0.22
Nodes (8): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Enganches disponibles en ClericFeatures, 6. Pasos tipo, 8. Cierre (checklist), 9. Trampas de tests, Receta para añadir una subclase del Cleric (Dominio)

### Community 147 - "Way of the Kensei (Xanathar's Guide to Everything)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, DUDAS DE REGLA, Nivel 11 — Sharpen the Blade, Nivel 17 — Unerring Accuracy, Nivel 3 — Path of the Kensei, Nivel 6 — One with the Blade, Nuevos (+6 more)

### Community 148 - "Warrior of the Open Hand (PHB 2024)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Fleet Step, Nivel 17 — Quivering Palm, Nivel 3 — Open Hand Technique (+7 more)

### Community 149 - "apply_assassin"
Cohesion: 0.08
Nodes (35): normalize_tool(), apply_assassin(), apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3) (+27 more)

### Community 150 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 151 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.13
Nodes (12): Activación, Arms of the Astral Self (3), Awakened Astral Self (17), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Resumen de rasgos (+4 more)

### Community 154 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 155 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.14
Nodes (13): Ascendant Aspect (17), Augment Breath, Blindsight, Decisiones de diseño, Draconic Disciple (3), Draconic Presence, DUDAS DE REGLA, Escenario dorado (+5 more)

### Community 156 - "Monk / Monje (PHB 2024)"
Cohesion: 0.12
Nodes (8): deflect_redirect_damage(), deflect_reduce_damage(), stunning_strike_dc(), Cómo añadir una subclase, Escenario dorado, Monk / Monje (PHB 2024), TestMonkCDs, TestMonkDeflectAttacks

### Community 161 - "test_clases.py"
Cohesion: 0.14
Nodes (14): ClassDef, register_class(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_ancestral_equivalente_a_los_apply_suelto(), test_apply_class_battlerager_equivalente_a_los_apply_suelto(), test_apply_class_normaliza_el_nombre(), test_apply_class_reenvia_kwargs_a_la_clase(), test_apply_class_sin_subclase_equivalente_a_apply_barbarian() (+6 more)

### Community 162 - "CombatContext"
Cohesion: 0.04
Nodes (28): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _log(), _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar() (+20 more)

### Community 163 - "aliados_capaces"
Cohesion: 0.08
Nodes (20): aliados_capaces(), _condicion_posicional(), PackTactics, 4. Convenciones del simulador, 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador (+12 more)

### Community 164 - "hechizo_soportado"
Cohesion: 0.10
Nodes (12): SpellcastingDef, _añadir_hechizos_dominio(), hechizo_soportado(), _legal(), Eldritch Knight (Guerrero, PHB 2024), Hechizos de PJ (PHB 2024), test_los_hechizos_de_bonus_action_y_reaccion_no_entran_en_el_pool(), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+4 more)

### Community 168 - "Rasgos por nivel"
Cohesion: 0.25
Nodes (8): Damage Resistance (EFECTO), Destructive Stride (EFECTO), Empowered Strikes (de la subclase) (EFECTO), Nivel 11 — Stride of the Elements, Nivel 17 — Elemental Epitome, Nivel 3 — Elemental Attunement, Nivel 6 — Elemental Burst, Rasgos por nivel

### Community 169 - "apply_fighter"
Cohesion: 0.05
Nodes (101): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), _action_surge(), _check_fallada(), _con_estilo(), _enemigo() (+93 more)

### Community 170 - "rage_damage"
Cohesion: 0.24
Nodes (6): _clamp(), extra_attacks_for(), rage_damage(), test_rage_damage_tabla_phb(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), test_retribucion_dania_al_atacante_con_el_dano_de_furia()

### Community 172 - "begin_turn"
Cohesion: 0.23
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+7 more)

### Community 173 - "apply_save_damage"
Cohesion: 0.07
Nodes (19): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+11 more)

### Community 174 - "dorado.py"
Cohesion: 0.16
Nodes (11): 7. Verificación escalonada, 6. Verificación escalonada, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 175 - "AreaSaveAction"
Cohesion: 0.16
Nodes (8): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AreaSaveAction, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 176 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 187 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 193 - "ability_check"
Cohesion: 0.07
Nodes (24): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+16 more)

### Community 196 - "_clamp"
Cohesion: 0.29
Nodes (3): breath_damage_dice(), _clamp(), TestMonkTablasBasicas

### Community 197 - "ARCHITECTURE.md"
Cohesion: 0.11
Nodes (7): Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 200 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 206 - "test_monk_tablas.py"
Cohesion: 0.08
Nodes (8): focus_points(), TestMonkASIYDonEpico, TestMonkAtaquesPorAccion, TestMonkDadosArtesMarciales, TestMonkMovimientoSinArmadura, TestMonkNivelesSubclase, TestMonkPuntosEnfoque, TestMonkSalvacionesYHabilidades

### Community 218 - "test_sun_soul.py"
Cohesion: 0.03
Nodes (34): martial_arts_die(), apply_sun_soul(), _contexto(), SunSoulFeatures, RadiantSunBoltBonusAction, SearingArcStrikeAction, SunShieldReaction, test_apply_sun_soul_equivale_a_apply_class() (+26 more)

## Knowledge Gaps
- **54 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `pick()` connect `pick` to `test_checks_escapes.py`, `Thief (Pícaro, PHB 2024)`, `AGENTS.md — DnDBalancer / dnd_sim`, `_de`, `dnd_sim/__init__.py`, `PsiWarriorFeatures`, `test_drunken_master.py`, `test_shadow.py`, `.cancel_disadvantage`, `ThiefFeatures`, `test_lair.py`, `test_utility.py`, `test_legendary.py`, `apply_monk`, `test_eldritch_knight.py`, `RuneKnightFeatures`, `test_swashbuckler_panache.py`, `test_samurai.py`, `al_acertar`, `pytest`, `Way of the Kensei (Xanathar's Guide to Everything)`, `apply_assassin`, `tactics.py`, `cleric/actions.py`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `Warrior of the Open Hand (PHB 2024)`, `test_cavalier.py`, `_rasgo`, `WildHeartFeatures`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `Monk / Monje (PHB 2024)`, `pj_monje`, `.get_flurry_cost_modifier`, `CombatContext`, `.can_act`, `aliados_capaces`, `BeastFeatures`, `hechizo_soportado`, `test_world_tree.py`, `Rasgos por nivel`, `apply_fighter`, `apply_save_damage`, `MasterOfTacticsAction`, `FlurryOfBlowsAction`, `test_champion.py`, `.get_unarmed_damage_type`, `Warrior of Mercy (PHB 2024)`, `CavalierFeatures`, `ARCHITECTURE.md`, `test_wild_magic.py`, `Attack`, `ClericFeatures`, `test_battle_master.py`, `Any`, `MonkFeatures`, `apply_soulknife`, `spells/__init__.py`, `PsiBulwarkAction`, `test_sun_soul.py`, `encounter.py`, `SoulknifeFeatures`, `WorldTreeFeatures`, `Combatant`, `Respuestas C1-C10 (O32a)`, `ActionType`, `._terminar_quivering_palm`, `Way of the Long Death (Sword Coast Adventurer's Guide)`, `KenseiFeatures`, `.repetir_d20`, `Monster`, `inflict_damage`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 421 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 421 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_checks_escapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07247223845704266 - nodes in this community are weakly interconnected._
- **Why does `Condition` connect `Condition` to `test_checks_escapes.py`, `test_berserker.py`, `_RngSi`, `pick`, `ThiefFeatures`, `apply_monk`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `Attack`, `test_eldritch_knight.py`, `RuneKnightFeatures`, `pytest`, `test_samurai.py`, `apply_class`, `RngMax`, `cleric/actions.py`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `apply_rogue`, `pj_monje`, `test_world_tree.py`, `test_wild_heart.py`, `test_arcane_trickster.py`, `test_superior_invisibility.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `attack_modifiers`, `test_giant.py`, `test_beast.py`, `test_champion.py`, `test_parry.py`, `RepeatSave`, `test_rune_knight.py`, `_mon`, `CavalierFeatures`, `test_skills.py`, `test_battle_master.py`, `MonkFeatures`, `test_life_domain.py`, `helpers/__init__.py`, `BarbarianFeatures`, `condition_parser.py`, `spells/__init__.py`, `_ctx`, `PsiBulwarkAction`, `_marcado`, `attack_roll`, `SoulknifeFeatures`, `Abilities`, `WorldTreeFeatures`, `stub_salvacion`, `Combatant`, `test_psi_warrior.py`, `test_cunning_strike.py`, `test_assassin_death_strike.py`, `ActionType`, `test_mastery.py`, `test_devious_strikes.py`, `traits/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `psionic_dice_count`, `Monster`, `test_phantom_ghost_walk.py`, `test_soulknife_veil.py`, `_de`, `Any`, `dnd_sim/__init__.py`, `PsiWarriorFeatures`, `test_pack_tactics.py`, `test_shadow.py`, `test_traits.py`, `al_acertar`, `test_swashbuckler_panache.py`, `BerserkerFeatures`, `test_loader_actions.py`, `WildHeartFeatures`, `CombatContext`, `ability_check`, `test_sun_soul.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `main.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_ancestral_guardian.py`, `main.py`, `test_berserker.py`, `_de`, `pick`, `dnd_sim/__init__.py`, `test_drunken_master.py`, `_RngSi`, `test_shadow.py`, `apply_monk`, `test_swashbuckler_rakish.py`, `test_spells.py`, `test_soulknife_homing.py`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_pack_tactics.py`, `test_swashbuckler_panache.py`, `test_samurai.py`, `apply_class`, `test_traits.py`, `apply_barbarian`, `test_attach.py`, `test_cavalier.py`, `_rasgo`, `spell_parser.py`, `apply_rogue`, `pj_monje`, `test_world_tree.py`, `test_checks_escapes.py`, `test_wild_heart.py`, `combat/attack.py`, `apply_fighter`, `rage_damage`, `_revienta`, `begin_turn`, `test_superior_invisibility.py`, `AreaSaveAction`, `test_magic_resistance.py`, `test_giant.py`, `test_beast.py`, `test_extra_damage.py`, `FlurryOfBlowsAction`, `test_champion.py`, `test_parry.py`, `test_death.py`, `RepeatSave`, `test_rune_knight.py`, `ability_check`, `test_wild_magic.py`, `test_battle_master.py`, `test_life_domain.py`, `helpers/__init__.py`, `apply_soulknife`, `condition_parser.py`, `_ctx`, `_marcado`, `attack_roll`, `test_sun_soul.py`, `Abilities`, `stub_salvacion`, `Combatant`, `test_psi_warrior.py`, `ActionType`, `test_mastery.py`, `multiattack_parser.py`, `load_monster`, `loader.py`, `test_hechizos_pj.py`, `test_azer.py`, `Condition`, `psionic_dice_count`, `Monster`, `aplicar_lanzamiento`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
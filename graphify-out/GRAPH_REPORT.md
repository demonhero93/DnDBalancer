# Graph Report - DnDBalancer  (2026-12-08)

## Corpus Check
- 445 files · ~436,609 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 8327 nodes · 29288 edges · 227 communities (174 shown, 53 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 3683 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a6a0f2b0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_checks_escapes.py
- test_light_domain.py
- test_berserker.py
- apply_monk
- test_arcana_domain.py
- stats.py
- test_drunken_master.py
- ActionUsage
- test_elements.py
- save_modifiers
- test_monk_ofensiva.py
- test_spells.py
- test_utility.py
- test_legendary.py
- test_world_tree.py
- test_eldritch_knight.py
- GraveFeatures
- roll_modifiers.py
- RollMode
- apply_class
- test_zealot.py
- RngMax
- cleric.py
- apply_barbarian
- CombatContext
- Warrior of Shadow (PHB 2024)
- test_attach.py
- test_cavalier.py
- traits/__init__.py
- spell_parser.py
- fighter.py
- apply_rogue
- contexto
- MonkFeatures
- BattleMasterFeatures
- puntos.py
- _mon
- BeastFeatures
- json
- saving_throw
- combat/attack.py
- _revienta
- rules/classes/__init__.py
- test_arcane_trickster.py
- test_superior_invisibility.py
- TelekineticMasterAction
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_assassin_primera_ronda.py
- AtaqueSustituido
- test_magic_resistance.py
- _pj_light
- dorado_datos.py
- test_rune_knight.py
- _ctx
- test_extra_damage.py
- InquisitiveFeatures
- test_champion.py
- attack_roll
- test_races.py
- test_death.py
- attack_bonuses.py
- Warrior of the Elements (PHB 2024)
- PhantomFeatures
- Attack
- Warrior of Mercy (PHB 2024)
- Any
- test_thief_reflexes.py
- test_wild_magic.py
- AreaTargeting
- test_skills.py
- test_clases.py
- test_battle_master.py
- KenseiFeatures
- apply_fighter
- test_life_domain.py
- test_inquisitive_fighting.py
- test_giant.py
- apply_condition
- test_soulknife_veil.py
- dnd_sim/__init__.py
- SpellSlots
- test_conditions.py
- test_martial_advantage.py
- test_backgrounds.py
- PsiBulwarkAction
- test_inquisitive_eye_for_weakness.py
- D20Result
- test_phantom_deaths_friend.py
- ThiefFeatures
- encounter.py
- Detalle por flag
- LegendaryState
- _de
- stub_salvacion
- test_damage.py
- test_psi_warrior.py
- ForgeFeatures
- SoulknifeFeatures
- multiattack_parser.py
- pick
- test_mastery.py
- WildMagicFeatures
- ._terminar_quivering_palm
- Way of the Long Death (Sword Coast Adventurer's Guide)
- AttackModifiers
- SwashbucklerFeatures
- load_monster
- DnD Sim
- loader.py
- Any
- test_phantom_tokens.py
- test_hechizos_pj.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- CunningHideAction
- Condition
- _bajo_golpe
- ClericFeatures
- Monster
- .amount
- test_phantom_ghost_walk.py
- pathlib
- test_scout_sudden_strike.py
- SpellcastingDef
- psionic_dice_count
- test_undead_fortitude.py
- test_ancestral_guardian.py
- Thief (Pícaro, PHB 2024)
- legendary.py
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- LightFeatures
- pytest
- Any
- test_pack_tactics.py
- AstralSelfFeatures
- test_arquitectura.py
- test_swashbuckler_rakish.py
- test_azer.py
- test_scout_ambush_master.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- test_traits.py
- Abilities
- test_swashbuckler_panache.py
- apply_soulknife
- Way of the Kensei (Xanathar's Guide to Everything)
- Warrior of the Open Hand (PHB 2024)
- apply_mastermind
- capas.py
- test_reckless.py
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- apply_eldritch_knight
- test_loader_actions.py
- _rasgo
- helpers/__init__.py
- _con_estilo
- TestMonkTablaRasgos
- Rune Knight (TCE)
- attack_modifiers
- test_fighter.py
- argparse
- ConditionAction
- test_assassin_death_strike.py
- ctx_5
- check_modifiers
- MultiattackAction
- test_mastermind_misdirection.py
- Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)
- hooks
- AGENTS.md — DnDBalancer / dnd_sim
- ConditionTracker
- Swashbuckler (Pícaro, Xanathar's Guide to Everything)
- dorado.py
- test_lair.py
- DodgeAction
- Arcana Domain (Dominio Arcano, SCAG 2014)
- attack_damage.py
- tactics.py
- _añadir_hechizos_dominio
- Arquitectura de `dnd_sim`
- __dir__
- begin_turn
- _tiene_reflejos_de_ladron
- _RngBajo
- CombatState
- __getattr__
- modificar_salvacion
- test_proficiency.py
- martial_arts_die
- inflict_damage
- Light Domain (Dominio de la Luz, PHB 2024)
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- TestMonkDatosSinEfecto
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- Receta para añadir una subclase del Cleric (Dominio)
- TestMonkSalvacionesYHabilidades
- pj_monje
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 433 edges
2. `Attack` - 381 edges
3. `Condition` - 365 edges
4. `pick()` - 355 edges
5. `pj_monje()` - 314 edges
6. `apply_monk()` - 308 edges
7. `Monster` - 306 edges
8. `apply_condition()` - 282 edges
9. `AttackRange` - 278 edges
10. `contexto()` - 265 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  docs/AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  docs/ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Augment Breath` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Explosive Fury` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Usos` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (227 total, 53 thin omitted)

### Community 0 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (50): has_escape_text(), parse_escape(), _skills_for(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _data() (+42 more)

### Community 1 - "test_light_domain.py"
Cohesion: 0.04
Nodes (40): SpellAction, SpellAttackAction, SpellFixedDamageAction, _accion_ataque(), _accion_condicion(), _accion_salvacion(), _accion_sin_tirada(), spell_action() (+32 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.11
Nodes (33): _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+25 more)

### Community 3 - "apply_monk"
Cohesion: 0.04
Nodes (36): apply_monk(), apply_open_hand(), OpenHandFeatures, TestMonkEvasion, TestMonkSuperiorDefense, test_apply_open_hand_equivale_a_apply_class(), test_apply_open_hand_nivel_insuficiente(), test_apply_open_hand_registro() (+28 more)

### Community 4 - "test_arcana_domain.py"
Cohesion: 0.03
Nodes (49): apply_arcana(), ArcanaFeatures, _cr_to_float(), _validar_arcane_mastery(), _fiend(), _pj_arcana(), _pj_arcana_abj(), _pj_arcana_mastery() (+41 more)

### Community 5 - "stats.py"
Cohesion: 0.06
Nodes (23): build_parser(), _colorize_log_line(), handle_list_commands(), _print_classes_list(), _print_subclasses_list(), setup_colors(), colorize(), LogColor (+15 more)

### Community 6 - "test_drunken_master.py"
Cohesion: 0.06
Nodes (27): apply_drunken_master(), DrunkenMasterFeatures, CheckModifiers, test_apply_drunken_master_registro(), test_bonus_proficiencies_nivel_3(), test_combate_completo_drunken_master_reproducible(), test_drunkards_luck_cancela_desventaja_ataque(), test_drunkards_luck_cancela_desventaja_prueba() (+19 more)

### Community 7 - "ActionUsage"
Cohesion: 0.07
Nodes (37): ActionUsage, UsageKind, pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+29 more)

### Community 8 - "test_elements.py"
Cohesion: 0.03
Nodes (33): apply_ascendant_dragon(), AscendantDragonFeatures, ElementsFeatures, Registro, test_apply_ascendant_dragon_registro(), test_draconic_disciple_propiedades_nivel_3(), test_draconic_disciple_propiedades_nivel_6(), test_draconic_presence_son_dato_sin_efecto() (+25 more)

### Community 9 - "save_modifiers"
Cohesion: 0.09
Nodes (23): save_modifiers(), Archivos modificados, Commits, Existentes, `get_flurry_variant` (nivel 17 Drunken Master), Nivel 11 — Drunkard's Luck, Nivel 17 — Intoxicated Frenzy, Nivel 3 — Bonus Proficiencies + Drunken Technique (+15 more)

### Community 10 - "test_monk_ofensiva.py"
Cohesion: 0.05
Nodes (11): FlurryOfBlowsAction, PatientDefenseAction, TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor, TestMonkEmpoweredStrikes, TestMonkExtraAttack, TestMonkFlurryOfBlows, TestMonkHeightenedFocus (+3 more)

### Community 11 - "test_spells.py"
Cohesion: 0.11
Nodes (53): build_spell_actions(), parse_spell(), parse_spellcasting(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), _npc(), _spell_data() (+45 more)

### Community 12 - "test_utility.py"
Cohesion: 0.17
Nodes (22): ConditionInstance, ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (58): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+50 more)

### Community 14 - "test_world_tree.py"
Cohesion: 0.07
Nodes (21): _elige_candidato(), espia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_life_giving_cura_con_rage_damage_d6_y_loguea(), test_life_giving_no_cura_al_propio_barbaro(), test_life_giving_no_pasa_de_los_pv_maximos() (+13 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "GraveFeatures"
Cohesion: 0.06
Nodes (6): _cr_to_float(), _encadenar_hooks(), after_hit_encadenado(), defensa_encadenada(), GraveFeatures, TestGraveDomainRegistroFachada

### Community 17 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (11): _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo() (+3 more)

### Community 18 - "RollMode"
Cohesion: 0.10
Nodes (35): RollMode, _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional() (+27 more)

### Community 19 - "apply_class"
Cohesion: 0.02
Nodes (71): apply_class(), _params_de(), SubclassDef, apply_shadow(), ShadowFeatures, CloakOfShadowsAction, ImprovedShadowStepAction, ShadowStepAction (+63 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.06
Nodes (72): WarriorHealAction, SaveResult, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma() (+64 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "cleric.py"
Cohesion: 0.06
Nodes (20): arcana_banishment_cr_threshold(), channel_divinity_uses(), _clamp(), cleric_cantrips_known(), cleric_prepared_spells(), _cr_to_float(), divine_spark_dice(), divine_strike_dice() (+12 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (54): rage_uses(), AttackAction, apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), maestria_de(), SaveModifiers, _resultado() (+46 more)

### Community 24 - "CombatContext"
Cohesion: 0.03
Nodes (37): _reaccion_si_procede(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _en_60_pies(), _añadir_hechizos_dominio() (+29 more)

### Community 25 - "Warrior of Shadow (PHB 2024)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, Existentes, Nivel 11 — Improved Shadow Step, Nivel 17 — Cloak of Shadows, Nivel 3 — Shadow Arts, Nivel 6 — Shadow Step (+6 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (93): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+85 more)

### Community 28 - "traits/__init__.py"
Cohesion: 0.04
Nodes (17): DamageTransfer, _empuna_arma_melee(), Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), _condicion_posicional(), MartialAdvantage (+9 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (31): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+23 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (28): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+20 more)

### Community 31 - "apply_rogue"
Cohesion: 0.06
Nodes (76): rogue_weapon_mastery_count(), apply_rogue(), apply_thief(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+68 more)

### Community 32 - "contexto"
Cohesion: 0.03
Nodes (59): apply_long_death(), LongDeathFeatures, apply_mercy(), MercyFeatures, test_damage_resistance_termina_con_attunement(), test_elemental_burst_cuesta_pf_y_hace_area(), test_elemental_burst_no_se_ofrece_sin_enemigos(), test_apply_long_death_registro() (+51 more)

### Community 33 - "MonkFeatures"
Cohesion: 0.08
Nodes (3): MonkFeatures, Draconic Strike, "Tipos alternativos del golpe sin armas" (O28, O29, O30, O31)

### Community 34 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (5): BattleMasterRallyAction, _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.06
Nodes (67): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+59 more)

### Community 38 - "json"
Cohesion: 0.12
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), MonsterNotFoundError, NetworkError (+2 more)

### Community 39 - "saving_throw"
Cohesion: 0.02
Nodes (55): monk_save_dc(), _objetivo_enganche(), valid_targets(), _apply_condition_riders(), AreaSaveAction, _log_target(), select_area_targets(), _aliados_en_aura() (+47 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.10
Nodes (17): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll(), _golpe_de_suerte() (+9 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "rules/classes/__init__.py"
Cohesion: 0.05
Nodes (27): superior_mobility_bonus(), apply_scout(), ScoutFeatures, SuddenStrikeAction, Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado (+19 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.06
Nodes (50): at_third_caster_prepared(), apply_arcane_trickster(), ArcaneTricksterFeatures, fusionar_modo(), Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), Archivos principales, DUDAS DE REGLA (+42 more)

### Community 44 - "test_superior_invisibility.py"
Cohesion: 0.11
Nodes (26): parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_el_umbral_se_saca_de_cada_descripcion() (+18 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.08
Nodes (26): AtaqueSustituido, Arcane Archer (XGE), _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas() (+18 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.13
Nodes (24): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+16 more)

### Community 50 - "_pj_light"
Cohesion: 0.02
Nodes (29): _enemigo(), _get_cleric_features(), _pj_light(), test_corona_of_light_activacion_y_duracion(), test_corona_of_light_desventaja_salvaciones_hechizo_fuego_radiante(), test_corona_of_light_desventaja_salvaciones_radiance(), test_corona_of_light_no_afecta_hechizos_no_hechizo(), test_corona_of_light_no_desventaja_si_inactiva() (+21 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_rune_knight.py"
Cohesion: 0.03
Nodes (107): giants_might_uses(), rune_uses(), runes_known_count(), runic_shield_uses(), GiantsMightAction, RuneInvokeAction, apply_rune_knight(), _accion_storm() (+99 more)

### Community 53 - "_ctx"
Cohesion: 0.11
Nodes (67): WeaponAttackAction, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+59 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "InquisitiveFeatures"
Cohesion: 0.08
Nodes (3): eye_for_weakness_dice(), InquisitiveFeatures, test_eye_for_weakness_solo_desde_nivel_17()

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (45): apply_champion(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+37 more)

### Community 60 - "attack_roll"
Cohesion: 0.13
Nodes (33): attack_roll(), _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla() (+25 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 62 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 63 - "attack_bonuses.py"
Cohesion: 0.16
Nodes (8): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma()

### Community 64 - "Warrior of the Elements (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Damage Resistance (EFECTO), Decisiones de simulación, Destructive Stride (EFECTO), DUDAS DE REGLA, Empowered Strikes (de la subclase) (EFECTO), Existentes (+12 more)

### Community 66 - "Attack"
Cohesion: 0.04
Nodes (56): AttackRange, Attack, apply_elements(), apply_kensei(), _validar_armas_kensei(), test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar() (+48 more)

### Community 67 - "Warrior of Mercy (PHB 2024)"
Cohesion: 0.10
Nodes (20): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Hand of Harm — EFECTO, Hand of Harm — EFECTO, Hand of Healing — EFECTO (+12 more)

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.26
Nodes (13): _luchar(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak(), test_el_segundo_turno_solo_ocurre_en_la_ronda_1() (+5 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.07
Nodes (36): _clamp(), extra_attacks_for(), rage_damage(), apply_wild_magic(), WildSurgeAction, test_rage_damage_tabla_phb(), _con_cola(), _con_efecto() (+28 more)

### Community 71 - "AreaTargeting"
Cohesion: 0.24
Nodes (20): AreaTargeting, _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), test_cada_pj_es_elegido_aproximadamente_el_62_5_por_ciento() (+12 more)

### Community 72 - "test_skills.py"
Cohesion: 0.07
Nodes (23): skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+15 more)

### Community 73 - "test_clases.py"
Cohesion: 0.11
Nodes (19): ClassDef, normalize_class_name(), register_class(), test_apply_class_equivalente_a_apply_arcane_archer(), _trait(), test_apply_class_equivalente_a_apply_cavalier(), _trait(), test_apply_class_equivalente_a_apply_psi_warrior() (+11 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (104): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _bm(), _completa() (+96 more)

### Community 76 - "apply_fighter"
Cohesion: 0.08
Nodes (25): apply_fighter(), apply_samurai(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+17 more)

### Community 77 - "test_life_domain.py"
Cohesion: 0.06
Nodes (26): preserve_life_split(), _aliados_para_preservar(), apply_life(), _encadenar_after_spell_cast(), LifeFeatures, _enemigo(), _monstruo_aliado(), _pj_life() (+18 more)

### Community 78 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 79 - "test_giant.py"
Cohesion: 0.08
Nodes (16): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+8 more)

### Community 80 - "apply_condition"
Cohesion: 0.04
Nodes (42): unerring_eye_uses(), roll_d20(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample() (+34 more)

### Community 81 - "test_soulknife_veil.py"
Cohesion: 0.30
Nodes (13): _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse(), test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible() (+5 more)

### Community 82 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (42): BarbarianFeatures, RageAction, AncestralGuardianFeatures, apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast (+34 more)

### Community 83 - "SpellSlots"
Cohesion: 0.14
Nodes (21): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+13 more)

### Community 84 - "test_conditions.py"
Cohesion: 0.09
Nodes (45): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+37 more)

### Community 85 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 88 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 89 - "D20Result"
Cohesion: 0.12
Nodes (34): D20Result, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+26 more)

### Community 90 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 92 - "encounter.py"
Cohesion: 0.12
Nodes (12): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra(), _resultado() (+4 more)

### Community 93 - "Detalle por flag"
Cohesion: 0.11
Nodes (19): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+11 more)

### Community 94 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 95 - "_de"
Cohesion: 0.03
Nodes (18): _armas_melee_de(), _objetivos_impel(), _con_beneficio(), _en_5_pies(), _hostil(), _es_aliado(), _furia_de(), _de() (+10 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.10
Nodes (42): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+34 more)

### Community 97 - "test_damage.py"
Cohesion: 0.09
Nodes (24): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes() (+16 more)

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (15): _guardado(), _psi(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado() (+7 more)

### Community 99 - "ForgeFeatures"
Cohesion: 0.09
Nodes (13): apply_forge(), _encadenar_on_turn_start(), ForgeFeatures, Archivos principales, Datos sin efecto (DATO), Decisiones de simulación, DUDAS DE REGLA, Escenario dorado: `subclase_cleric_forge_17` (+5 more)

### Community 100 - "SoulknifeFeatures"
Cohesion: 0.14
Nodes (14): SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira() (+6 more)

### Community 101 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (7): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack(), AttackEntry

### Community 102 - "pick"
Cohesion: 0.01
Nodes (43): assassinate_extra_damage(), pick(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _divine_spark_damage(), _divine_spark_heal(), _log_line() (+35 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "WildMagicFeatures"
Cohesion: 0.07
Nodes (12): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+4 more)

### Community 105 - "._terminar_quivering_palm"
Cohesion: 0.10
Nodes (3): _contexto(), QuiveringPalmAction, WholenessOfBodyAction

### Community 106 - "Way of the Long Death (Sword Coast Adventurer's Guide)"
Cohesion: 0.13
Nodes (14): Archivos modificados, Commits, Decisiones de simulación, Existentes, Nivel 11 — Mastery of Death, Nivel 17 — Touch of the Long Death, Nivel 3 — Touch of Death, Nivel 6 — Hour of Reaping (+6 more)

### Community 107 - "AttackModifiers"
Cohesion: 0.14
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+18 more)

### Community 109 - "load_monster"
Cohesion: 0.07
Nodes (36): _armor_class_value(), load_monster(), CombatantType, _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+28 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.03
Nodes (62): normalize_ability(), doblar_dados(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects() (+54 more)

### Community 112 - "Any"
Cohesion: 0.09
Nodes (21): _arcane_abjuration(), ChannelDivinityAction, _corona_of_light(), _ejecutar_efecto(), _hay_aliado_herido(), _hay_enemigo(), _hay_no_muerto(), _hechizos_elegibles() (+13 more)

### Community 113 - "test_phantom_tokens.py"
Cohesion: 0.09
Nodes (29): _proficiency_bonus(), tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto() (+21 more)

### Community 114 - "test_hechizos_pj.py"
Cohesion: 0.09
Nodes (37): spell_slots_for(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _def_mago_falso(), _get_spell_fixture(), _hechizo() (+29 more)

### Community 115 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.22
Nodes (8): DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 116 - "CunningHideAction"
Cohesion: 0.11
Nodes (10): _clamp(), cunning_strike_max_effects(), expertise_count(), sneak_attack_dice(), stroke_of_luck_uses(), CunningHideAction, SteadyAimAction, _rasgo() (+2 more)

### Community 117 - "Condition"
Cohesion: 0.11
Nodes (41): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+33 more)

### Community 118 - "_bajo_golpe"
Cohesion: 0.21
Nodes (18): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (79): TurnResources, Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo() (+71 more)

### Community 121 - ".amount"
Cohesion: 0.08
Nodes (19): Archivos modificados/creados, Decisiones de simulación, DUDAS DE REGLA, Grave Domain (Dominio de la Tumba, XGE 2014 / TCE 2021), Modificados, Nuevos, Pendientes (TODO.md), Regla original (XGE p19 / TCE p34) (+11 more)

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "pathlib"
Cohesion: 0.12
Nodes (18): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+10 more)

### Community 124 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 125 - "SpellcastingDef"
Cohesion: 0.09
Nodes (14): ek_third_caster_cantrips(), ek_third_caster_prepared(), _get_SpellcastingDef(), make_third_caster_def(), third_caster_cantrips(), third_caster_prepared(), SpellcastingDef, test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+6 more)

### Community 126 - "psionic_dice_count"
Cohesion: 0.14
Nodes (8): psionic_dice_count(), psionic_die_sides(), apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 129 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 130 - "legendary.py"
Cohesion: 0.14
Nodes (9): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+1 more)

### Community 131 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.14
Nodes (13): Ascendant Aspect (17), Augment Breath, Blindsight, Draconic Disciple (3), Draconic Presence, DUDAS DE REGLA, Escenario dorado, Explosive Fury (+5 more)

### Community 132 - "LightFeatures"
Cohesion: 0.06
Nodes (13): apply_light(), _encadenar_hooks(), LightFeatures, PENDIENTES CONOCIDOS (no hacer ahora), PENDIENTES CONOCIDOS (no hacer ahora), PENDIENTES CONOCIDOS (no hacer ahora), PLAN OPTIMIZACIÓN — Arcana Domain (O38), PLAN OPTIMIZACIÓN — Light Domain (O34) (+5 more)

### Community 133 - "pytest"
Cohesion: 0.06
Nodes (34): d20(), apply_assassin(), AssassinFeatures, apply_inquisitive(), InsightfulFightingAction, Alta, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+26 more)

### Community 134 - "Any"
Cohesion: 0.14
Nodes (7): at_third_caster_cantrips(), _bloquear_hechizo_lanzador(), _condicion_incapacitado(), _max_slot_level(), _trucos_iniciales(), _validar_hechizos(), _validar_trucos()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "AstralSelfFeatures"
Cohesion: 0.06
Nodes (17): apply_astral_self(), AstralSelfFeatures, Registro, test_activar_brazos_cuesta_pf_y_explota(), test_apply_astral_self_registro(), test_arms_propiedades_nivel_3(), test_awakened_propiedades_nivel_17(), test_body_derivado_solo_con_brazos_y_rostro() (+9 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (33): swashbuckler_initiative_bonus(), apply_swashbuckler(), _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura(), test_a_solas_sin_otras_criaturas_no_consume_rng() (+25 more)

### Community 140 - "test_azer.py"
Cohesion: 0.21
Nodes (16): HeatedBody, _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 141 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 143 - "test_traits.py"
Cohesion: 0.08
Nodes (31): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+23 more)

### Community 144 - "Abilities"
Cohesion: 0.04
Nodes (37): Abilities, ability_mod(), Combatant, PlayerCharacter, apply_cleric(), apply_grave(), PLAN OPTIMIZACIÓN — Grave Domain (O40), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+29 more)

### Community 145 - "test_swashbuckler_panache.py"
Cohesion: 0.14
Nodes (25): PanacheAction, romper_panache(), Panache (9), _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler() (+17 more)

### Community 146 - "apply_soulknife"
Cohesion: 0.06
Nodes (47): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado (+39 more)

### Community 147 - "Way of the Kensei (Xanathar's Guide to Everything)"
Cohesion: 0.11
Nodes (16): Archivos modificados, "Armas de Monje adicionales" (Kensei Weapons, O32b), Commits, DUDAS DE REGLA, Existentes, Nivel 11 — Sharpen the Blade, Nivel 17 — Unerring Accuracy, Nivel 3 — Path of the Kensei (+8 more)

### Community 148 - "Warrior of the Open Hand (PHB 2024)"
Cohesion: 0.12
Nodes (15): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nivel 11 — Fleet Step, Nivel 17 — Quivering Palm, Nivel 3 — Open Hand Technique (+7 more)

### Community 149 - "apply_mastermind"
Cohesion: 0.05
Nodes (27): normalize_tool(), apply_mastermind(), MastermindFeatures, MasterOfTacticsAction, Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9) (+19 more)

### Community 150 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 151 - "test_reckless.py"
Cohesion: 0.23
Nodes (19): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+11 more)

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.13
Nodes (12): Activación, Arms of the Astral Self (3), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Efectos mientras están activos, Escenario dorado, Resumen de rasgos (+4 more)

### Community 153 - "apply_eldritch_knight"
Cohesion: 0.20
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 154 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 155 - "_rasgo"
Cohesion: 0.02
Nodes (18): _rasgo(), AspectOfTheWyrmAction, _contexto(), _elegir_tipo_elemental(), AwakenedAstralSelfAction, _contexto(), VisageBodyAction, _contexto() (+10 more)

### Community 156 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (15): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+7 more)

### Community 157 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 159 - "Rune Knight (TCE)"
Cohesion: 0.27
Nodes (4): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), Rune Knight (TCE)

### Community 160 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 161 - "test_fighter.py"
Cohesion: 0.07
Nodes (67): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas(), _save_fallada(), _saving_nueva(), _second_wind() (+59 more)

### Community 162 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 163 - "ConditionAction"
Cohesion: 0.19
Nodes (7): _check_fields(), _construir(), _error(), load_lair(), SaveAction, ConditionAction, test_targeting_fuera_de_rango()

### Community 164 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 165 - "ctx_5"
Cohesion: 0.18
Nodes (16): ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+8 more)

### Community 166 - "check_modifiers"
Cohesion: 0.44
Nodes (6): check_modifiers(), _pj(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9()

### Community 168 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 169 - "Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (10): Archivos modificados, Commits, Decisiones de simulación, DUDAS DE REGLA, Existentes, Nuevos, Resumen, Tests (+2 more)

### Community 170 - "hooks"
Cohesion: 0.16
Nodes (8): _efectos_de_impacto(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), hooks(), test_sin_subclase_no_hay_hooks_de_furia(), test_el_motor_reconoce_el_hook_grant_attack_modifiers(), test_el_hook_after_failed_save_esta_registrado(), test_el_catalogo_cubre_hooks_que_los_rasgos_aun_no_usan()

### Community 171 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 173 - "Swashbuckler (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3), Master Duelist (17), Rasgos (+1 more)

### Community 174 - "dorado.py"
Cohesion: 0.27
Nodes (7): calcular(), _combatiente_subclase(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

### Community 175 - "test_lair.py"
Cohesion: 0.12
Nodes (17): pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido(), test_guarida_pasa_magical_a_las_salvaciones() (+9 more)

### Community 176 - "DodgeAction"
Cohesion: 0.22
Nodes (4): _agarrando(), _condiciones(), DodgeAction, _orden_tamano()

### Community 177 - "Arcana Domain (Dominio Arcano, SCAG 2014)"
Cohesion: 0.22
Nodes (8): Arcana Domain (Dominio Arcano, SCAG 2014), Datos sin efecto (DATO), DUDAS DE REGLA, Escenario dorado: `subclase_cleric_arcana_17`, Filtrados (sin efecto de combate modelable), Hechizos de dominio, Rasgos por nivel, Soportados (con efecto en combate)

### Community 178 - "attack_damage.py"
Cohesion: 0.16
Nodes (9): _dano_de_asesino(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _mode_tag(), _reducir_dano_recibido(), test_sin_subclase_el_motor_no_consulta_la_reduccion_de_dano() (+1 more)

### Community 179 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 180 - "_añadir_hechizos_dominio"
Cohesion: 0.25
Nodes (4): _añadir_hechizos_dominio(), _crear_elemental_weapon_hardcoded(), _crear_hechizos_forge_faltantes(), _crear_searing_smite_hardcoded()

### Community 181 - "Arquitectura de `dnd_sim`"
Cohesion: 0.25
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 184 - "begin_turn"
Cohesion: 0.16
Nodes (19): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+11 more)

### Community 189 - "modificar_salvacion"
Cohesion: 0.25
Nodes (4): _sustituir_ataque_por_hechizo(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 193 - "test_proficiency.py"
Cohesion: 0.10
Nodes (11): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_ability_check_usa_el_bono_completo(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda() (+3 more)

### Community 194 - "martial_arts_die"
Cohesion: 0.04
Nodes (30): breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_damage_dice(), breath_damage_die(), breath_line_size(), breath_uses_per_combat() (+22 more)

### Community 195 - "inflict_damage"
Cohesion: 0.07
Nodes (21): _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica() (+13 more)

### Community 197 - "Light Domain (Dominio de la Luz, PHB 2024)"
Cohesion: 0.25
Nodes (7): Datos sin efecto, Decisiones de simulación, DUDAS DE REGLA, Escenario dorado: `subclase_cleric_light_17`, Hechizos de dominio, Light Domain (Dominio de la Luz, PHB 2024), Rasgos por nivel

### Community 207 - "Receta para añadir una subclase del Cleric (Dominio)"
Cohesion: 0.06
Nodes (26): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Enganches disponibles en ClericFeatures, 6. Pasos tipo, 7. Verificación escalonada, 8. Cierre (checklist), 9. Trampas de tests (+18 more)

### Community 218 - "pj_monje"
Cohesion: 0.03
Nodes (53): run_combat(), apply_sun_soul(), SunSoulFeatures, test_ascendant_dragon_rng_inalterado(), test_monk_base_sin_subclase_rng_inalterado(), test_astral_self_rng_inalterado(), test_combate_completo_elements_reproducible(), test_drunken_master_rng_inalterado() (+45 more)

## Knowledge Gaps
- **53 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_checks_escapes.py`, `test_light_domain.py`, `test_berserker.py`, `apply_monk`, `test_arcana_domain.py`, `test_elements.py`, `save_modifiers`, `test_monk_ofensiva.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_world_tree.py`, `test_eldritch_knight.py`, `GraveFeatures`, `roll_modifiers.py`, `RollMode`, `apply_class`, `RngMax`, `CombatContext`, `test_attach.py`, `test_cavalier.py`, `traits/__init__.py`, `spell_parser.py`, `apply_rogue`, `contexto`, `MonkFeatures`, `BattleMasterFeatures`, `_mon`, `saving_throw`, `test_arcane_trickster.py`, `test_superior_invisibility.py`, `TelekineticMasterAction`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `_pj_light`, `test_rune_knight.py`, `_ctx`, `InquisitiveFeatures`, `test_champion.py`, `attack_roll`, `attack_bonuses.py`, `PhantomFeatures`, `Attack`, `test_skills.py`, `test_battle_master.py`, `test_life_domain.py`, `test_inquisitive_fighting.py`, `test_giant.py`, `apply_condition`, `test_soulknife_veil.py`, `dnd_sim/__init__.py`, `SpellSlots`, `test_conditions.py`, `PsiBulwarkAction`, `ThiefFeatures`, `LegendaryState`, `_de`, `stub_salvacion`, `test_damage.py`, `test_psi_warrior.py`, `SoulknifeFeatures`, `pick`, `test_mastery.py`, `SwashbucklerFeatures`, `loader.py`, `test_hechizos_pj.py`, `CunningHideAction`, `_bajo_golpe`, `Monster`, `test_phantom_ghost_walk.py`, `LightFeatures`, `Any`, `test_pack_tactics.py`, `test_traits.py`, `Abilities`, `test_swashbuckler_panache.py`, `test_loader_actions.py`, `helpers/__init__.py`, `attack_modifiers`, `test_assassin_death_strike.py`, `ctx_5`, `check_modifiers`, `ConditionTracker`, `test_lair.py`, `DodgeAction`, `.__post_init__`, `pj_monje`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 421 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 421 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_checks_escapes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07062146892655367 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_checks_escapes.py`, `test_light_domain.py`, `test_berserker.py`, `apply_monk`, `test_arcana_domain.py`, `stats.py`, `test_drunken_master.py`, `test_elements.py`, `test_monk_ofensiva.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_world_tree.py`, `test_eldritch_knight.py`, `roll_modifiers.py`, `RollMode`, `apply_class`, `apply_barbarian`, `test_attach.py`, `test_cavalier.py`, `apply_rogue`, `contexto`, `_mon`, `saving_throw`, `combat/attack.py`, `test_superior_invisibility.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `_pj_light`, `test_rune_knight.py`, `_ctx`, `test_extra_damage.py`, `test_champion.py`, `attack_roll`, `test_death.py`, `attack_bonuses.py`, `test_battle_master.py`, `apply_fighter`, `test_life_domain.py`, `test_giant.py`, `apply_condition`, `dnd_sim/__init__.py`, `test_conditions.py`, `D20Result`, `stub_salvacion`, `test_damage.py`, `test_psi_warrior.py`, `multiattack_parser.py`, `pick`, `test_mastery.py`, `AttackModifiers`, `load_monster`, `loader.py`, `test_hechizos_pj.py`, `Condition`, `_bajo_golpe`, `Monster`, `test_ancestral_guardian.py`, `LightFeatures`, `test_pack_tactics.py`, `AstralSelfFeatures`, `test_swashbuckler_rakish.py`, `test_azer.py`, `test_traits.py`, `Abilities`, `test_swashbuckler_panache.py`, `apply_soulknife`, `test_reckless.py`, `helpers/__init__.py`, `test_fighter.py`, `ConditionAction`, `test_mastermind_misdirection.py`, `attack_damage.py`, `begin_turn`, `test_proficiency.py`, `martial_arts_die`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `pj_monje`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_light_domain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04481792717086835 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `Thief (Pícaro, PHB 2024)`, `legendary.py`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `test_arcana_domain.py`, `LightFeatures`, `test_elements.py`, `save_modifiers`, `test_monk_ofensiva.py`, `test_utility.py`, `test_legendary.py`, `test_world_tree.py`, `GraveFeatures`, `test_swashbuckler_panache.py`, `roll_modifiers.py`, `apply_class`, `Way of the Kensei (Xanathar's Guide to Everything)`, `apply_mastermind`, `Warrior of the Open Hand (PHB 2024)`, `apply_soulknife`, `CombatContext`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `Warrior of Shadow (PHB 2024)`, `test_cavalier.py`, `_rasgo`, `traits/__init__.py`, `contexto`, `MonkFeatures`, `BattleMasterFeatures`, `BeastFeatures`, `MultiattackAction`, `saving_throw`, `Way of the Sun Soul (SCAG / Xanathar's Guide to Everything)`, `test_arcane_trickster.py`, `AGENTS.md — DnDBalancer / dnd_sim`, `TelekineticMasterAction`, `Swashbuckler (Pícaro, Xanathar's Guide to Everything)`, `Arcana Domain (Dominio Arcano, SCAG 2014)`, `tactics.py`, `Arquitectura de `dnd_sim``, `test_champion.py`, `modificar_salvacion`, `Warrior of the Elements (PHB 2024)`, `PhantomFeatures`, `martial_arts_die`, `Warrior of Mercy (PHB 2024)`, `inflict_damage`, `Light Domain (Dominio de la Luz, PHB 2024)`, `test_wild_magic.py`, `Attack`, `test_battle_master.py`, `apply_fighter`, `test_giant.py`, `apply_condition`, `dnd_sim/__init__.py`, `test_conditions.py`, `PsiBulwarkAction`, `ThiefFeatures`, `encounter.py`, `LegendaryState`, `_de`, `ForgeFeatures`, `test_mastery.py`, `WildMagicFeatures`, `._terminar_quivering_palm`, `Way of the Long Death (Sword Coast Adventurer's Guide)`, `SwashbucklerFeatures`, `Any`, `Inquisitive (Pícaro, Xanathar's Guide to Everything)`, `CunningHideAction`, `ClericFeatures`, `Monster`, `.amount`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
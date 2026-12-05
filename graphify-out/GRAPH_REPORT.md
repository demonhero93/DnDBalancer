# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 353 files · ~310,780 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5870 nodes · 22195 edges · 181 communities (138 shown, 43 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3301 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e4351ba1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- BattleMasterFeatures
- test_berserker.py
- begin_turn
- RuneKnightFeatures
- RogueFeatures
- test_ancestral_guardian.py
- ActionSurgeAction
- apply_soulknife
- combat/attack.py
- LegendaryState
- test_spells.py
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- TurnResources
- main.py
- test_samurai.py
- dnd_sim/__init__.py
- test_zealot.py
- RngMax
- _save_condition_effects
- _pj
- Spellcasting
- load_monster
- test_attach.py
- test_cavalier.py
- test_lair.py
- spell_parser.py
- fighter.py
- pj_picaro
- Attack
- _fighter
- apply_condition
- puntos.py
- _mon
- inflict_damage
- json
- test_scout_sudden_strike.py
- attack_damage.py
- _revienta
- ThiefFeatures
- WildMagicFeatures
- attack_roll
- TelekineticMasterAction
- test_swashbuckler_rakish.py
- rules/classes/__init__.py
- combat/__init__.py
- test_magic_resistance.py
- roll_modifiers.py
- dorado_datos.py
- test_giant.py
- _ctx
- test_extra_damage.py
- check_modifiers
- test_champion.py
- _escudo_partida
- test_races.py
- _revienta
- load_class_spell_list
- apply_mastermind
- test_rune_knight.py
- apply_champion
- ability_check
- CavalierFeatures
- test_assassin_primera_ronda.py
- test_wild_magic.py
- test_area.py
- apply_fighter
- Rune Knight (TCE)
- test_battle_master.py
- tactics.py
- apply_inquisitive
- GiantsMightAction
- BeastFeatures
- test_multiattack.py
- random
- _de
- test_enlarge.py
- verificar.py
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- test_azer.py
- RollMode
- test_phantom_ghost_walk.py
- ActionUsage
- _trait
- test_mastermind_tactics.py
- run_combat
- BarbarianFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_phantom_tokens.py
- pick
- test_mastery.py
- aliados_capaces
- aplicar_lanzamiento
- Regeneration
- argparse
- test_soulknife_homing.py
- test_magical.py
- DnD Sim
- skill_check
- eldritch_knight_prepared
- test_inquisitive_eye_for_weakness.py
- apply_eldritch_knight
- Any
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Condition
- psionic_dice_count
- save_modifiers
- Monster
- apply_scout
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- pathlib
- test_hechizos_pj.py
- ActionType
- apply_class
- action_surge_uses
- AncestralGuardianFeatures
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_scout_ambush_master.py
- rage_damage
- psionic_die_sides
- CombatState
- attack_modifiers
- classes/base.py
- Arquitectura de `dnd_sim`
- build_spell_actions
- test_world_tree.py
- test_phantom_deaths_friend.py
- indomitable_uses
- .reckless_active_this_turn
- test_traits.py
- test_soulknife_knack.py
- Trait
- ZealotFeatures
- apply_phantom
- Combatant
- test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- ctx_fighter
- ARCHITECTURE.md
- normalize_skill
- _RngBajo
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 299 edges
4. `Condition` - 290 edges
5. `Attack` - 277 edges
6. `apply_condition()` - 234 edges
7. `attack_roll()` - 229 edges
8. `pj_picaro()` - 224 edges
9. `AttackRange` - 220 edges
10. `apply_rogue()` - 216 edges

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

## Communities (181 total, 43 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.08
Nodes (19): parse_escape(), _skills_for(), skill_bonus(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada() (+11 more)

### Community 1 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (6): BattleMasterRallyAction, _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (45): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+37 more)

### Community 3 - "begin_turn"
Cohesion: 0.14
Nodes (19): begin_turn(), _espada_fija(), pj_regeneracion(), _breath(), _FixedRandom, test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset() (+11 more)

### Community 5 - "RogueFeatures"
Cohesion: 0.03
Nodes (30): _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), _dano_ojo_debilidad() (+22 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (24): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+16 more)

### Community 7 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 8 - "apply_soulknife"
Cohesion: 0.06
Nodes (41): apply_soulknife(), PsychicBladeBonusAction, PsychicVeilAction, SoulknifeFeatures, Psychic Veil (13), _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng() (+33 more)

### Community 9 - "combat/attack.py"
Cohesion: 0.09
Nodes (19): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+11 more)

### Community 10 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 11 - "test_spells.py"
Cohesion: 0.15
Nodes (44): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+36 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (27): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), ctx_basico() (+19 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria(), _load() (+48 more)

### Community 14 - "SpellSlots"
Cohesion: 0.16
Nodes (21): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos() (+13 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (39): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 16 - "TurnResources"
Cohesion: 0.13
Nodes (27): TurnResources, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+19 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (45): fighting_spirit_uses(), apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes() (+37 more)

### Community 19 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (70): _check_fields(), _construir(), _error(), SaveAction, AreaSaveAction, _log_target(), apply_battlerager(), BattleragerFeatures (+62 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (75): ZealousPresenceAction, SaveResult, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma() (+67 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "_save_condition_effects"
Cohesion: 0.18
Nodes (7): _condition_from_phrase(), _dc_ability(), _duration_rounds(), _failure_condition_effects(), _save_condition_effects(), _sentence_with(), _warn_unknown_duration()

### Community 23 - "_pj"
Cohesion: 0.05
Nodes (82): ability_check_bonus(), apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque() (+74 more)

### Community 24 - "Spellcasting"
Cohesion: 0.24
Nodes (6): parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 25 - "load_monster"
Cohesion: 0.10
Nodes (19): _armor_class_value(), load_monster(), _parse_condition_immunities(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+11 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (93): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), consumir_marcas(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+85 more)

### Community 28 - "test_lair.py"
Cohesion: 0.11
Nodes (21): pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+13 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.08
Nodes (20): arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighting_spirit_temp_hp(), giants_might_die_sides(), runes_known_count() (+12 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (85): apply_rogue(), apply_thief(), CheckModifiers, _sal(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20() (+77 more)

### Community 32 - "Attack"
Cohesion: 0.11
Nodes (27): AttackRange, Attack, test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar() (+19 more)

### Community 33 - "_fighter"
Cohesion: 0.12
Nodes (24): second_wind_uses(), _action_surge(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto() (+16 more)

### Community 34 - "apply_condition"
Cohesion: 0.07
Nodes (69): apply_condition(), resolve_attack_range(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune() (+61 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.06
Nodes (66): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), _mon(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+58 more)

### Community 37 - "inflict_damage"
Cohesion: 0.03
Nodes (31): Paquetes con fachada, roll_dice(), DamageType, parse_damage_type(), _dano_extra_de_arma(), ExtraDamage, ArcaneArcherFeatures, _ctx_con_rng() (+23 more)

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "attack_damage.py"
Cohesion: 0.10
Nodes (15): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino() (+7 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (20): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.13
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.12
Nodes (28): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+20 more)

### Community 47 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (22): swashbuckler_initiative_bonus(), InquisitiveFeatures, InsightfulFightingAction, PhantomFeatures, ScoutFeatures, apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones() (+14 more)

### Community 48 - "combat/__init__.py"
Cohesion: 0.19
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (23): _auto_condition_effects(), ConditionEffect, ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab() (+15 more)

### Community 50 - "roll_modifiers.py"
Cohesion: 0.10
Nodes (13): cobertura_bulwark_activa(), _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _modificar_tirada(), _mods_atacante() (+5 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.09
Nodes (25): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+17 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (61): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+53 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "check_modifiers"
Cohesion: 0.29
Nodes (6): check_modifiers(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos()

### Community 59 - "test_champion.py"
Cohesion: 0.11
Nodes (32): _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura(), test_defense_como_primero_no_duplica_la_ca(), test_el_critico_con_19_impacta_aunque_no_alcance_la_ca() (+24 more)

### Community 60 - "_escudo_partida"
Cohesion: 0.16
Nodes (14): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+6 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "_revienta"
Cohesion: 0.10
Nodes (11): test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_fire_rune_no_consulta_rng(), test_sin_subclase_la_stone_rune_no_consulta_rng(), test_sin_subclase_la_storm_rune_no_consulta_pick(), test_sin_subclase_runic_shield_no_consulta_rng(), test_stone_rune_no_invoca_sobre_un_aliado() (+3 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "apply_mastermind"
Cohesion: 0.05
Nodes (29): normalize_tool(), apply_mastermind(), MastermindFeatures, MasterOfTacticsAction, Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9) (+21 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (45): apply_rune_knight(), _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20(), _piedra(), _rune() (+37 more)

### Community 66 - "apply_champion"
Cohesion: 0.12
Nodes (7): heroic_rally_amount(), apply_champion(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), _trait()

### Community 67 - "ability_check"
Cohesion: 0.09
Nodes (25): ability_check(), RuneInvokeAction, modificar_prueba(), _EspiaPrueba, _EspiaSalvacion, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+17 more)

### Community 68 - "CavalierFeatures"
Cohesion: 0.15
Nodes (3): _armas_melee_de(), CavalierFeatures, CavalierMarkAttackAction

### Community 69 - "test_assassin_primera_ronda.py"
Cohesion: 0.06
Nodes (50): assassinate_extra_damage(), combat_finished(), living_teams(), _objetivo_enganche(), _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno() (+42 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (29): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible(), test_backlash_se_dispara_tras_fallar_una_salvacion(), test_backlash_usa_la_reaccion_y_sustituye_el_efecto() (+21 more)

### Community 71 - "test_area.py"
Cohesion: 0.26
Nodes (20): AreaTargeting, select_area_targets(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado(), test_cada_pj_es_elegido_aproximadamente_el_62_5_por_ciento() (+12 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (35): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+27 more)

### Community 73 - "Rune Knight (TCE)"
Cohesion: 0.15
Nodes (13): rune_uses(), Rune Knight (TCE), _nube_partida(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_cloud_rune_gasta_la_reaccion_en_el_primer_golpe() (+5 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (114): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm() (+106 more)

### Community 75 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 76 - "apply_inquisitive"
Cohesion: 0.10
Nodes (28): apply_inquisitive(), Alta, _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido() (+20 more)

### Community 77 - "GiantsMightAction"
Cohesion: 0.16
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_dado_de_daño_sube_con_el_nivel(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "_de"
Cohesion: 0.05
Nodes (6): _rasgo(), _objetivos_impel(), _contexto(), _de(), _rasgo(), GhostWalkAction

### Community 82 - "test_enlarge.py"
Cohesion: 0.16
Nodes (22): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice() (+14 more)

### Community 83 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.09
Nodes (44): attempt_escapes(), EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _data(), _duelo(), _load() (+36 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.09
Nodes (34): PanacheAction, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3) (+26 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (18): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras() (+10 more)

### Community 88 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 89 - "RollMode"
Cohesion: 0.09
Nodes (43): D20Result, RollMode, test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20() (+35 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionUsage"
Cohesion: 0.11
Nodes (13): RageAction, PJSpellAction, ActionUsage, UsageKind, test_at_will_nunca_se_agota(), test_media_de_turnos_hasta_recargar(), test_per_day_dos_usos_y_luego_can_use_falso(), test_per_day_no_tira_recarga() (+5 more)

### Community 92 - "_trait"
Cohesion: 0.18
Nodes (23): _check_fallada(), _con_estilo(), _enemigo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+15 more)

### Community 93 - "test_mastermind_tactics.py"
Cohesion: 0.34
Nodes (13): _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo(), test_help_no_sobrevive_al_limite_de_ronda() (+5 more)

### Community 94 - "run_combat"
Cohesion: 0.07
Nodes (44): Abilities, run_combat(), _summarize_damage(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil() (+36 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.06
Nodes (5): BarbarianFeatures, ExtendRageAction, BerserkerFeatures, GiantFeatures, test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.05
Nodes (69): CheckResult, _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17() (+61 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez() (+11 more)

### Community 99 - "loader.py"
Cohesion: 0.03
Nodes (71): is_area_action(), parse_attach_effects(), _escape_condition_effects(), has_condition_text(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions() (+63 more)

### Community 100 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 101 - "test_phantom_tokens.py"
Cohesion: 0.23
Nodes (13): tokens_of_the_departed_max(), _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket() (+5 more)

### Community 102 - "pick"
Cohesion: 0.03
Nodes (29): __dir__(), __getattr__(), expertise_count(), unerring_eye_uses(), d20(), roll_d20(), log_line(), proficiency_bonus() (+21 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "aliados_capaces"
Cohesion: 0.15
Nodes (10): aliados_capaces(), _condicion_posicional(), 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador, 5. Pasos tipo, 7. Cierre (checklist) (+2 more)

### Community 105 - "aplicar_lanzamiento"
Cohesion: 0.22
Nodes (5): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), Fighter: pendientes reales

### Community 106 - "Regeneration"
Cohesion: 0.19
Nodes (3): _es_radiante(), _guardar_salvacion(), Regeneration

### Community 107 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 108 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 109 - "test_magical.py"
Cohesion: 0.16
Nodes (16): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico() (+8 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "skill_check"
Cohesion: 0.09
Nodes (18): _finish_check(), _guia(), _resolve_mods(), skill_check(), DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3) (+10 more)

### Community 112 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (11): apply_eldritch_knight(), hechizo_soportado(), _legal(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19() (+3 more)

### Community 115 - "Any"
Cohesion: 0.20
Nodes (5): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _presupuesto()

### Community 117 - "Condition"
Cohesion: 0.16
Nodes (26): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), _accion(), _ataque(), _datos(), _duergar() (+18 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "save_modifiers"
Cohesion: 0.33
Nodes (8): save_modifiers(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (78): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, _arco(), _arquero(), _curving(), _disparo() (+70 more)

### Community 121 - "apply_scout"
Cohesion: 0.10
Nodes (17): superior_mobility_bonus(), apply_scout(), SuddenStrikeAction, Sudden Strike (17), _nombres_acciones(), test_apply_class_equivale_a_apply_scout(), test_scout_activa_los_rasgos_por_nivel(), test_scout_exige_la_clase_picaro() (+9 more)

### Community 123 - "pathlib"
Cohesion: 0.11
Nodes (16): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+8 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.09
Nodes (33): spell_slots_for(), preparar_hechizos(), _muestrear(), _def_a5(), _def_mago_falso(), _guerrero(), _lista(), _lista_a6() (+25 more)

### Community 125 - "ActionType"
Cohesion: 0.03
Nodes (38): valid_targets(), CombatResult, _invoke_policy(), _pasada(), _resultado(), _run_combat(), ActionType, actor_is_alive() (+30 more)

### Community 126 - "apply_class"
Cohesion: 0.05
Nodes (34): apply_class(), apply_assassin(), AssassinFeatures, test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_giant(), test_apply_class_registra_wild_heart(), test_apply_class_registra_wild_magic() (+26 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.05
Nodes (52): _declara_uso(), _entradas(), parse_traits(), pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio() (+44 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 132 - "rage_damage"
Cohesion: 0.18
Nodes (9): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_damage_tabla_phb(), test_rage_uses_tabla_phb(), test_la_furia_base_no_suma_en_ataques_arrojadizos() (+1 more)

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "attack_modifiers"
Cohesion: 0.27
Nodes (13): attack_modifiers(), test_picaro_base_no_tiene_la_ventaja_de_help(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 136 - "classes/base.py"
Cohesion: 0.07
Nodes (21): SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_subclase_de_otra_clase_da_value_error(), test_spellcastingdef_valida_la_progresión_y_expone_espacios() (+13 more)

### Community 137 - "Arquitectura de `dnd_sim`"
Cohesion: 0.14
Nodes (12): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+4 more)

### Community 138 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 139 - "test_world_tree.py"
Cohesion: 0.09
Nodes (21): _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree(), test_apply_requiere_clase_barbara(), test_branches_y_travel_no_consumen_rng_ni_cambian_estado(), test_la_misma_semilla_curra_lo_mismo(), test_life_giving_cura_con_rage_damage_d6_y_loguea() (+13 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 144 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 146 - "Trait"
Cohesion: 0.03
Nodes (29): _apply_condition_riders(), _efectos_de_impacto(), _trigger_after_being_hit(), _trigger_after_dealing_hit(), Attach, _avisar_fallo_prueba(), ChampionFeatures, EldritchKnightFeatures (+21 more)

### Community 148 - "ZealotFeatures"
Cohesion: 0.11
Nodes (3): _en_60_pies(), _es_aliado(), ZealotFeatures

### Community 152 - "apply_phantom"
Cohesion: 0.09
Nodes (24): wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Ghost Walk (13) (+16 more)

### Community 153 - "Combatant"
Cohesion: 0.07
Nodes (11): Combatant, _armas_melee_de(), Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything) (+3 more)

### Community 154 - "test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor"
Cohesion: 0.25
Nodes (4): test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor(), test_la_iniciativa_tira_dos_d20_y_toma_el_mayor_solo_para_el_champion(), test_los_dados_del_critico_se_doblan_con_el_rango_ampliado(), espia()

### Community 158 - "ctx_fighter"
Cohesion: 0.22
Nodes (16): _mods(), _objetivo(), _save_fallada(), _saving_nueva(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13() (+8 more)

### Community 163 - "normalize_skill"
Cohesion: 0.05
Nodes (11): ability_mod(), normalize_ability(), _clean(), normalize_skill(), skill_ability(), _parse_proficiencies(), _skill_name(), _trait_skills() (+3 more)

## Knowledge Gaps
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_skills.py`, `test_superior_invisibility.py`, `test_berserker.py`, `begin_turn`, `rage_damage`, `test_ancestral_guardian.py`, `attack_modifiers`, `classes/base.py`, `build_spell_actions`, `test_world_tree.py`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `TurnResources`, `test_traits.py`, `test_samurai.py`, `dnd_sim/__init__.py`, `test_zealot.py`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `test_cavalier.py`, `test_lair.py`, `test_attach.py`, `pj_picaro`, `Attack`, `_fighter`, `apply_condition`, `_mon`, `_revienta`, `attack_roll`, `TelekineticMasterAction`, `combat/__init__.py`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_giant.py`, `_ctx`, `test_extra_damage.py`, `check_modifiers`, `test_champion.py`, `_escudo_partida`, `test_races.py`, `_revienta`, `test_rune_knight.py`, `apply_champion`, `ability_check`, `test_assassin_primera_ronda.py`, `test_wild_magic.py`, `test_area.py`, `apply_fighter`, `Rune Knight (TCE)`, `test_battle_master.py`, `apply_inquisitive`, `GiantsMightAction`, `test_multiattack.py`, `random`, `test_enlarge.py`, `test_checks_escapes.py`, `test_backgrounds.py`, `PsiBulwarkAction`, `test_azer.py`, `RollMode`, `_trait`, `test_psi_warrior.py`, `test_magical.py`, `skill_check`, `apply_eldritch_knight`, `Condition`, `save_modifiers`, `Monster`, `apply_class`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08045977011494253 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_superior_invisibility.py`, `test_berserker.py`, `begin_turn`, `rage_damage`, `RogueFeatures`, `test_ancestral_guardian.py`, `attack_modifiers`, `combat/attack.py`, `test_world_tree.py`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `TurnResources`, `main.py`, `test_samurai.py`, `dnd_sim/__init__.py`, `test_traits.py`, `_pj`, `Combatant`, `test_la_desventaja_de_iniciativa_tira_dos_d20_y_toma_el_menor`, `test_cavalier.py`, `test_attach.py`, `spell_parser.py`, `pj_picaro`, `_fighter`, `apply_condition`, `_mon`, `inflict_damage`, `attack_damage.py`, `_revienta`, `attack_roll`, `test_swashbuckler_rakish.py`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_giant.py`, `_ctx`, `test_extra_damage.py`, `test_champion.py`, `_escudo_partida`, `_revienta`, `test_rune_knight.py`, `test_assassin_primera_ronda.py`, `apply_fighter`, `Rune Knight (TCE)`, `test_battle_master.py`, `random`, `test_enlarge.py`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `test_azer.py`, `RollMode`, `run_combat`, `stub_salvacion`, `test_psi_warrior.py`, `loader.py`, `pick`, `test_mastery.py`, `test_soulknife_homing.py`, `test_magical.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `Condition`, `psionic_dice_count`, `Monster`, `test_hechizos_pj.py`, `ActionType`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.08536585365853659 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `AncestralGuardianFeatures`, `test_superior_invisibility.py`, `BattleMasterFeatures`, `RuneKnightFeatures`, `RogueFeatures`, `apply_soulknife`, `test_traits.py`, `dnd_sim/__init__.py`, `ZealotFeatures`, `Any`, `apply_condition`, `inflict_damage`, `.on_rage_start`, `ThiefFeatures`, `WildMagicFeatures`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `rules/classes/__init__.py`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_attack_modifiers`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `.on_creature_death`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `apply_mastermind`, `.defensa_ante_ataque`, `.modify_incoming_damage`, `CavalierFeatures`, `Rune Knight (TCE)`, `BeastFeatures`, `.on_rage_end`, `.reduce_damage_to_allies`, `BarbarianFeatures`, `WildHeartFeatures`, `loader.py`, `pick`, `Regeneration`, `combat/__init__.py`, `ActionType`, `apply_class`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
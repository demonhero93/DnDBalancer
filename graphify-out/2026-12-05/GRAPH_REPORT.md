# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 354 files · ~312,350 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5882 nodes · 22213 edges · 192 communities (145 shown, 47 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3307 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `50b99c41`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- pick
- AttackRange
- test_regeneration.py
- .alive
- RogueFeatures
- apply_swashbuckler
- run_combat
- test_soulknife_veil.py
- combat/attack.py
- LegendaryState
- parse_spell
- test_utility.py
- test_legendary.py
- SpellSlots
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- wild_magic.py
- apply_barbarian
- Spellcasting
- load_monster
- test_attach.py
- test_cavalier.py
- test_lair.py
- spell_parser.py
- fighter.py
- pj_picaro
- _clamp
- test_fighter.py
- _ctx
- puntos.py
- _mon
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- attack_damage.py
- _revienta
- apply_thief
- .can_act
- test_parry.py
- TelekineticMasterAction
- test_swashbuckler_rakish.py
- rogue/__init__.py
- AtaqueSustituido
- test_magic_resistance.py
- roll_modifiers.py
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- inflict_damage
- test_champion.py
- SoulknifeFeatures
- test_races.py
- test_death.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- apply_mastermind
- test_rune_knight.py
- .on_turn_start
- ctx_runas
- .ataque_de_oportunidad
- test_assassin_primera_ronda.py
- test_wild_magic.py
- test_area.py
- apply_fighter
- legendary_phase
- test_battle_master.py
- tactics.py
- apply_inquisitive
- saves.py
- BeastFeatures
- test_multiattack.py
- random
- _de
- aplicar_lanzamiento
- verificar.py
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- test_azer.py
- Attack
- test_phantom_ghost_walk.py
- ExtendRageAction
- _con_estilo
- attack_modifiers
- Abilities
- BarbarianFeatures
- test_soulknife_rend_mind.py
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- simulate
- Trait
- test_mastery.py
- aliados_capaces
- .construir
- MastermindFeatures
- argparse
- test_soulknife_homing.py
- test_magical.py
- DnD Sim
- skill_check
- stub_salvacion
- test_inquisitive_eye_for_weakness.py
- apply_eldritch_knight
- Any
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- Condition
- psionic_dice_count
- test_assassin_death_strike.py
- Monster
- apply_scout
- test_devious_strikes.py
- pathlib
- test_hechizos_pj.py
- dnd_sim/__init__.py
- test_loader_actions.py
- test_undead_fortitude.py
- AncestralGuardianFeatures
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- test_scout_ambush_master.py
- attach.py
- psionic_die_sides
- CombatState
- test_pack_tactics.py
- apply_class
- test_arquitectura.py
- test_spells.py
- _pj
- test_phantom_deaths_friend.py
- BerserkerFeatures
- WorldTreeFeatures
- test_traits.py
- test_soulknife_knack.py
- test_martial_advantage.py
- traits/__init__.py
- SaveResult
- GiantFeatures
- test_assassin_envenom.py
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- apply_phantom
- Combatant
- capas.py
- test_relentless.py
- MasterOfTacticsAction
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- Swashbuckler (Pícaro, Xanathar's Guide to Everything)
- helpers/__init__.py
- Receta para añadir una subclase del Rogue
- _avisar
- ARCHITECTURE.md
- normalize_skill
- NaturalWeapon
- __dir__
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
10. `apply_rogue()` - 217 edges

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

## Communities (192 total, 47 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.08
Nodes (19): parse_escape(), _skills_for(), skill_bonus(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_caracteristica_asociada(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos() (+11 more)

### Community 1 - "pick"
Cohesion: 0.02
Nodes (22): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, _aliados(), _aliados_elegibles(), _armas_melee_propias() (+14 more)

### Community 2 - "AttackRange"
Cohesion: 0.12
Nodes (34): AttackRange, _golpe_sin_armas(), _berserker(), _furia_lista(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones(), test_frenzy_paga_bonus_de_furia() (+26 more)

### Community 3 - "test_regeneration.py"
Cohesion: 0.26
Nodes (12): pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion(), test_el_troll_muere_en_su_turno_si_no_puede_regenerarse() (+4 more)

### Community 4 - ".alive"
Cohesion: 0.05
Nodes (7): _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _aliados_heridos(), _modificar_tirada(), Rune Knight (TCE), test_sin_subclase_la_cloud_rune_no_consulta_rng()

### Community 5 - "RogueFeatures"
Cohesion: 0.05
Nodes (21): sneak_attack_dice(), _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), _permite_stealth_attack(), _resolver_stealth_attack(), RogueFeatures, Alta (+13 more)

### Community 6 - "apply_swashbuckler"
Cohesion: 0.08
Nodes (17): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones(), test_rakish_audacity_no_existe_antes_del_nivel_3(), _rasgo(), test_apply_class_swashbuckler_equivale_a_apply_swashbuckler(), test_bono_de_iniciativa_rakish_audacity() (+9 more)

### Community 7 - "run_combat"
Cohesion: 0.11
Nodes (19): CombatResult, _resultado(), run_combat(), _run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom (+11 more)

### Community 8 - "test_soulknife_veil.py"
Cohesion: 0.25
Nodes (14): PsychicVeilAction, _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 9 - "combat/attack.py"
Cohesion: 0.07
Nodes (23): _actualizar_distancia(), _bonus_defensivo(), _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _efectos_tras_tirada(), _apply_condition_riders() (+15 more)

### Community 10 - "LegendaryState"
Cohesion: 0.14
Nodes (15): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), _enemigo(), _Stub, test_dos_acciones_uniformes() (+7 more)

### Community 11 - "parse_spell"
Cohesion: 0.20
Nodes (29): parse_spell(), spell_action(), _spell_data(), _spellcasting(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot(), test_el_dano_del_cantrip_escala_con_el_nivel_del_lanzador(), test_el_daño_extra_del_hechizo_verdadero_no_baja_de_cinco(), test_el_hechizo_de_hechizar_deja_el_estado_hechizado() (+21 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (27): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), ctx_basico() (+19 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.11
Nodes (33): _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo(), test_con_un_punto_solo_son_asequibles_las_de_coste_uno(), test_con_use_probability_uno_el_danio_es_mayor_que_con_cero(), test_el_ala_que_mezcla_movimiento_avisa() (+25 more)

### Community 14 - "SpellSlots"
Cohesion: 0.15
Nodes (20): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error() (+12 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (23): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+15 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (71): apply_zealot(), WarriorHealAction, ZealousPresenceAction, _accion(), _decision(), espia(), _espiar_divine(), _fallos() (+63 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "wild_magic.py"
Cohesion: 0.10
Nodes (14): apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion() (+6 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.04
Nodes (69): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), RageAction, apply_berserker(), IntimidatingPresenceAction (+61 more)

### Community 24 - "Spellcasting"
Cohesion: 0.15
Nodes (11): _parse_curacion(), parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions() (+3 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (23): _armor_class_value(), load_monster(), _parse_condition_immunities(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network() (+15 more)

### Community 26 - "test_attach.py"
Cohesion: 0.21
Nodes (26): enganchador_de(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche(), test_con_ventaja_el_enganche_es_a_la_cabeza_y_ciega() (+18 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.05
Nodes (84): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga(), _cargar_main() (+76 more)

### Community 28 - "test_lair.py"
Cohesion: 0.10
Nodes (21): pj_lair(), _dragon(), lairs_dir(), _orden_con(), _spy_turnos(), spy(), test_esquema_invalido(), test_fixture_sintetica_carga() (+13 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (27): _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _frases(), _parse_ataque_spell() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (32): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+24 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (89): apply_rogue(), apply_soulknife(), PsychicBladeBonusAction, CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba() (+81 more)

### Community 32 - "_clamp"
Cohesion: 0.07
Nodes (11): _clamp(), cunning_strike_max_effects(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), Eye for Weakness (17), test_eye_for_weakness_solo_desde_nivel_17() (+3 more)

### Community 33 - "test_fighter.py"
Cohesion: 0.07
Nodes (62): _action_surge(), _check_fallada(), _fighter(), _objetivo(), _RngBajo, _save_fallada(), _saving_nueva(), _second_wind() (+54 more)

### Community 34 - "_ctx"
Cohesion: 0.07
Nodes (74): apply_condition(), end_turn(), _label(), RepeatSave, _ctx(), ctx_5(), _ghoul(), _InmuneMientrasActivo (+66 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.11
Nodes (39): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+31 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.13
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "attack_damage.py"
Cohesion: 0.11
Nodes (13): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), _dano_de_asesino(), _dano_extra_de_rasgo() (+5 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "apply_thief"
Cohesion: 0.10
Nodes (14): apply_thief(), ThiefFeatures, _nombres_acciones(), _rasgo(), test_apply_class_thief_equivale_a_apply_thief(), test_fast_hands_es_dato_sin_efecto(), test_second_story_work_es_dato_sin_efecto(), test_thief_activa_rasgos_por_nivel() (+6 more)

### Community 44 - "test_parry.py"
Cohesion: 0.27
Nodes (20): _espada_fija(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.12
Nodes (28): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+20 more)

### Community 47 - "rogue/__init__.py"
Cohesion: 0.03
Nodes (20): d20(), apply_assassin(), AssassinFeatures, InquisitiveFeatures, PhantomFeatures, ScoutFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+12 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.21
Nodes (8): AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.11
Nodes (28): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+20 more)

### Community 50 - "roll_modifiers.py"
Cohesion: 0.07
Nodes (20): check_modifiers(), cobertura_bulwark_activa(), _condiciones(), _eludir_ventaja(), evaluar_d20(), fusionar_modo(), _hooks(), _instancias() (+12 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.11
Nodes (21): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia() (+13 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (61): FormOfTheBeast, _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo() (+53 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "inflict_damage"
Cohesion: 0.09
Nodes (13): _absorber_pv_temporales(), _avisar_muerte(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica() (+5 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (34): _champion(), _fighter(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_atletismo_recibe_ventaja_para_el_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+26 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_death.py"
Cohesion: 0.17
Nodes (16): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento() (+8 more)

### Community 64 - "apply_mastermind"
Cohesion: 0.16
Nodes (19): normalize_tool(), apply_mastermind(), Alta, Master of Intrigue (3), test_apply_assassin_anade_las_herramientas_con_competencia(), _nombres_acciones(), test_apply_class_equivale_a_apply_mastermind(), test_insightful_manipulator_es_dato_sin_efecto() (+11 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.04
Nodes (84): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _accion_storm(), _escudo_partida(), _fuego(), _invocada() (+76 more)

### Community 67 - "ctx_runas"
Cohesion: 0.07
Nodes (32): giants_might_uses(), GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+24 more)

### Community 68 - ".ataque_de_oportunidad"
Cohesion: 0.09
Nodes (12): _armas_melee_de(), CavalierMarkAttackAction, Cavalier (XGE), Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything) (+4 more)

### Community 69 - "test_assassin_primera_ronda.py"
Cohesion: 0.09
Nodes (32): _EstadoCombate, _luchar(), _procesar_turnos_extra(), _tiene_reflejos_de_ladron(), _turno(), _golpe_forzado(), _politica_simple(), _preparar() (+24 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.06
Nodes (53): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+45 more)

### Community 71 - "test_area.py"
Cohesion: 0.22
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (30): apply_fighter(), apply_samurai(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_remarkable_athlete_no_concede_competencia_en_atletismo(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), test_sin_la_subclase_no_hay_espacios_ni_acciones_de_hechizo(), _pj_con_armas() (+22 more)

### Community 73 - "legendary_phase"
Cohesion: 0.23
Nodes (23): legendary_phase(), pj_legendary(), _contexto(), test_con_una_sola_accion_asequible_pick_no_consume_rng(), test_dos_duenos_legendarios_actuan_cada_uno_una_vez(), test_el_combate_termina_en_medio_de_la_fase(), test_la_fase_ocurre_despues_del_end_turn(), test_la_resistencia_funciona_en_todas_las_rutas() (+15 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (122): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+114 more)

### Community 75 - "tactics.py"
Cohesion: 0.38
Nodes (3): _extract(), first_target_policy(), random_policy()

### Community 76 - "apply_inquisitive"
Cohesion: 0.11
Nodes (27): apply_inquisitive(), _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas() (+19 more)

### Community 77 - "saves.py"
Cohesion: 0.15
Nodes (11): legendary_resistance(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria(), _evasion_de(), _inflict_for_save(), _reaccion_si_procede() (+3 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "_de"
Cohesion: 0.03
Nodes (22): _objetivos_impel(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de(), _contexto(), _de() (+14 more)

### Community 82 - "aplicar_lanzamiento"
Cohesion: 0.15
Nodes (11): SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+3 more)

### Community 83 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (48): ability_check(), attempt_escapes(), EscapeCheck, resolve_attack_range(), begin_turn(), pj_guerrero500(), _ataque(), _check_fijo() (+40 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.15
Nodes (24): PanacheAction, romper_panache(), _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler(), test_panache_empate_falla_por_la_cd_del_otro_mas_uno() (+16 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.15
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (16): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+8 more)

### Community 88 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 89 - "Attack"
Cohesion: 0.06
Nodes (73): D20Result, RollMode, attack_roll(), Attack, _nuevo_ataque(), Psychic Blades (3), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+65 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 92 - "_con_estilo"
Cohesion: 0.25
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 94 - "Abilities"
Cohesion: 0.14
Nodes (25): Abilities, PlayerCharacter, _build_pj(), test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_en_run_combat_strength_before_death_da_un_turno_extra(), test_owlbear_multiattack_exact_counts(), test_sin_condiciones_el_dano_no_cambia(), _guerrero_y_ogro() (+17 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "test_soulknife_rend_mind.py"
Cohesion: 0.27
Nodes (17): _golpe(), _instancia(), _opciones(), _preparar(), test_los_hooks_ordenan_cunning_strike_antes_que_rend_mind(), test_rend_mind_gasta_el_recurso_aunque_la_salvacion_lo_evite(), test_rend_mind_gasta_el_uso_gratuito_y_aturde(), test_rend_mind_gasta_tres_dados_si_no_queda_uso() (+9 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (19): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+11 more)

### Community 99 - "loader.py"
Cohesion: 0.03
Nodes (68): ability_mod(), normalize_ability(), parse_attach_effects(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects() (+60 more)

### Community 100 - "dorado.py"
Cohesion: 0.13
Nodes (12): load_class_spell_list(), 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar() (+4 more)

### Community 101 - "simulate"
Cohesion: 0.17
Nodes (9): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), _duelo(), test_metricas_de_riesgo_y_percentiles_son_coherentes() (+1 more)

### Community 102 - "Trait"
Cohesion: 0.03
Nodes (35): Paquetes con fachada, __getattr__(), assassinate_extra_damage(), unerring_eye_uses(), roll_d20(), roll_dice(), DamageType, parse_damage_type() (+27 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "aliados_capaces"
Cohesion: 0.36
Nodes (3): aliados_capaces(), _condicion_posicional(), 4. Convenciones del simulador

### Community 107 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 108 - "test_soulknife_homing.py"
Cohesion: 0.26
Nodes (13): hoja_psiquica(), test_la_hoja_psiquica_es_un_arma_magica_finesse_arrojadiza(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados() (+5 more)

### Community 109 - "test_magical.py"
Cohesion: 0.13
Nodes (21): apply_beast(), test_apply_beast_sin_clase_da_value_error(), _cache_data(), _spell_data(), _spellcasting(), test_bestial_solo_marca_las_armas_magicas_desde_el_nivel_6(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost() (+13 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "skill_check"
Cohesion: 0.14
Nodes (11): _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra(), _fake() (+3 more)

### Community 112 - "stub_salvacion"
Cohesion: 0.22
Nodes (15): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+7 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "apply_eldritch_knight"
Cohesion: 0.15
Nodes (14): eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador() (+6 more)

### Community 115 - "Any"
Cohesion: 0.13
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contexto_de(), LegendaryAction, _presupuesto(), _legendaria()

### Community 117 - "Condition"
Cohesion: 0.09
Nodes (44): doblar_dados(), _condicion_bloqueada(), Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar() (+36 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.21
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "test_assassin_death_strike.py"
Cohesion: 0.28
Nodes (13): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (81): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+73 more)

### Community 121 - "apply_scout"
Cohesion: 0.12
Nodes (15): superior_mobility_bonus(), apply_scout(), _nombres_acciones(), test_apply_class_equivale_a_apply_scout(), test_scout_activa_los_rasgos_por_nivel(), test_scout_exige_la_clase_picaro(), test_scout_exige_nivel_3(), test_scout_no_cambia_las_acciones_del_picaro_base_a_nivel_5() (+7 more)

### Community 122 - "test_devious_strikes.py"
Cohesion: 0.22
Nodes (12): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+4 more)

### Community 123 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.10
Nodes (32): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _guerrero() (+24 more)

### Community 125 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (54): _objetivo_enganche(), valid_targets(), is_area_action(), _check_fields(), _construir(), _error(), load_lair(), _build_legendary() (+46 more)

### Community 126 - "test_loader_actions.py"
Cohesion: 0.29
Nodes (13): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+5 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.12
Nodes (19): _declara_uso(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+11 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 132 - "attach.py"
Cohesion: 0.20
Nodes (4): Attach, desenganchar(), intentar_desenganche(), _ya_cegado_por()

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "apply_class"
Cohesion: 0.05
Nodes (41): apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class() (+33 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "test_spells.py"
Cohesion: 0.13
Nodes (22): build_spell_actions(), TurnResources, _contexto_de_reaccion(), trigger_reaction(), pj_guerrero100(), _desde_fixture(), _monstruo_lanzador(), _npc() (+14 more)

### Community 139 - "_pj"
Cohesion: 0.04
Nodes (85): ability_check_bonus(), apply_world_tree(), test_apply_class_nivel_2_da_value_error(), _fijar_fallo_reaccion(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+77 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 142 - "WorldTreeFeatures"
Cohesion: 0.19
Nodes (3): _cd_ataque(), _en_10_pies(), WorldTreeFeatures

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (31): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+23 more)

### Community 144 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 145 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.04
Nodes (13): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, MartialAdvantage, PackTactics, SuperiorInvisibility (+5 more)

### Community 147 - "SaveResult"
Cohesion: 0.22
Nodes (11): _log_target(), _mode_tag(), _outcome_tag(), _log_line_outcome(), SaveResult, falla(), test_revivificacion_no_roba_el_gasto_de_furia_inaguantable(), falla() (+3 more)

### Community 149 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 150 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (8): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17)

### Community 152 - "apply_phantom"
Cohesion: 0.08
Nodes (29): tokens_of_the_departed_max(), wails_from_the_grave_dice(), wails_from_the_grave_uses(), apply_phantom(), Alta, _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto() (+21 more)

### Community 153 - "Combatant"
Cohesion: 0.12
Nodes (11): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+3 more)

### Community 154 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 155 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 158 - "Swashbuckler (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Panache (9), Rakish Audacity (3), Rasgos (+1 more)

### Community 159 - "helpers/__init__.py"
Cohesion: 0.29
Nodes (7): barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar(), _hacha()

### Community 160 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 161 - "_avisar"
Cohesion: 0.33
Nodes (4): _avisar(), _extender_tabla(), _parse_ignorado(), _sumar_dados()

### Community 162 - "ARCHITECTURE.md"
Cohesion: 0.06
Nodes (24): DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13), Death's Friend (17), DUDAS DE REGLA (+16 more)

### Community 163 - "normalize_skill"
Cohesion: 0.09
Nodes (9): expertise_count(), _clean(), normalize_skill(), skill_ability(), _skill_name(), _trait_skills(), CombatantType, _elegir_expertise() (+1 more)

## Knowledge Gaps
- **47 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_pj()` connect `_pj` to `test_skills.py`, `test_superior_invisibility.py`, `AttackRange`, `test_regeneration.py`, `.alive`, `run_combat`, `apply_class`, `test_pack_tactics.py`, `test_spells.py`, `parse_spell`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_martial_advantage.py`, `test_samurai.py`, `test_traits.py`, `test_zealot.py`, `wild_magic.py`, `apply_barbarian`, `Spellcasting`, `test_attach.py`, `test_cavalier.py`, `test_lair.py`, `test_relentless.py`, `pj_picaro`, `test_fighter.py`, `_ctx`, `_mon`, `_revienta`, `test_parry.py`, `TelekineticMasterAction`, `AtaqueSustituido`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_giant.py`, `test_beast.py`, `test_extra_damage.py`, `test_champion.py`, `test_races.py`, `test_death.py`, `test_rune_knight.py`, `ctx_runas`, `test_wild_magic.py`, `test_area.py`, `apply_fighter`, `legendary_phase`, `test_battle_master.py`, `apply_inquisitive`, `test_multiattack.py`, `random`, `test_checks_escapes.py`, `test_backgrounds.py`, `PsiBulwarkAction`, `test_azer.py`, `Attack`, `_con_estilo`, `test_psi_warrior.py`, `test_magical.py`, `skill_check`, `apply_eldritch_knight`, `Condition`, `Monster`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07526881720430108 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_superior_invisibility.py`, `AttackRange`, `.alive`, `test_pack_tactics.py`, `combat/attack.py`, `test_spells.py`, `_pj`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `main.py`, `test_samurai.py`, `test_traits.py`, `apply_barbarian`, `Combatant`, `test_attach.py`, `test_cavalier.py`, `helpers/__init__.py`, `pj_picaro`, `test_fighter.py`, `_ctx`, `NaturalWeapon`, `_mon`, `attack_damage.py`, `_revienta`, `test_parry.py`, `test_swashbuckler_rakish.py`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_giant.py`, `test_beast.py`, `test_extra_damage.py`, `test_champion.py`, `test_death.py`, `test_rune_knight.py`, `test_wild_magic.py`, `apply_fighter`, `legendary_phase`, `test_battle_master.py`, `random`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `test_azer.py`, `Abilities`, `test_soulknife_rend_mind.py`, `test_psi_warrior.py`, `loader.py`, `simulate`, `Trait`, `test_mastery.py`, `test_soulknife_homing.py`, `test_magical.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `Condition`, `psionic_dice_count`, `Monster`, `test_hechizos_pj.py`, `dnd_sim/__init__.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.0242796410014171 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `AncestralGuardianFeatures`, `test_superior_invisibility.py`, `pick`, `attach.py`, `RogueFeatures`, `apply_swashbuckler`, `.alive`, `apply_class`, `BerserkerFeatures`, `WorldTreeFeatures`, `test_traits.py`, `traits/__init__.py`, `StormHeraldFeatures`, `GiantFeatures`, `wild_magic.py`, `Any`, `_ctx`, `ArcaneArcherFeatures`, `.on_rage_start`, `apply_thief`, `.can_act`, `.extra_attack_damage`, `.damage_dice_upgrades`, `.modify_save_modifiers`, `rogue/__init__.py`, `.grant_save_modifiers`, `.after_failed_save`, `.modify_attack_modifiers`, `.modify_check_modifiers`, `.after_failed_check`, `.blocks_condition`, `.on_turn_start`, `.on_turn_end`, `.on_any_turn_start`, `.on_any_turn_end`, `.survives_at_zero_hp`, `.on_reduced_to_zero_hp`, `SoulknifeFeatures`, `.extra_actions`, `.defensive_ac_bonus`, `.grant_attack_modifiers`, `.defensa_ante_ataque`, `.on_creature_death`, `.modify_incoming_damage`, `BeastFeatures`, `_de`, `.on_rage_end`, `.reduce_damage_to_allies`, `BarbarianFeatures`, `WildHeartFeatures`, `loader.py`, `MastermindFeatures`, `AtaqueSustituido`, `dnd_sim/__init__.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
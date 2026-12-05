# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 367 files · ~331,359 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 6234 nodes · 22441 edges · 223 communities (164 shown, 59 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2606 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `388b914d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- BattleMasterFeatures
- test_berserker.py
- begin_turn
- RuneKnightFeatures
- RogueFeatures
- apply_swashbuckler
- run_combat
- test_soulknife_veil.py
- _resolver_defensas
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- SpellSlots
- _ctx
- test_battlerager.py
- main.py
- test_samurai.py
- StormHeraldFeatures
- test_zealot.py
- RngMax
- WildMagicFeatures
- apply_barbarian
- Spellcasting
- test_loader.py
- test_attach.py
- test_cavalier.py
- _construir
- spell_parser.py
- fighter.py
- pj_picaro
- Any
- apply_fighter
- test_conditions.py
- puntos.py
- _mon
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- ThiefFeatures
- test_arcane_trickster.py
- test_parry.py
- test_psi_warrior.py
- test_swashbuckler_rakish.py
- rules/classes/__init__.py
- AtaqueSustituido
- test_magic_resistance.py
- roll_modifiers.py
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- apply_monk
- test_champion.py
- test_monk_tablas.py
- test_races.py
- test_death.py
- load_class_spell_list
- apply_mastermind
- Condition
- ChampionFeatures
- ctx_runas
- fighter/subclasses/__init__.py
- test_thief_reflexes.py
- test_wild_magic.py
- test_area.py
- .spell_thief_intercept
- apply_condition
- test_battle_master.py
- encounter.py
- test_inquisitive_fighting.py
- registrar_resistencia
- BeastFeatures
- test_multiattack.py
- random
- pick
- SpellcastingDef
- verificar.py
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- MonkFeatures
- D20Result
- test_phantom_ghost_walk.py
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
- attack_roll
- inflict_damage
- test_mastery.py
- aliados_capaces
- PJSpellAction
- argparse
- apply_soulknife
- load_monster
- DnD Sim
- legendary_parser.py
- ZealotFeatures
- test_inquisitive_eye_for_weakness.py
- eldritch_knight_prepared
- legendary.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_enlarge.py
- _bajo_golpe
- fighter/__init__.py
- Monster
- apply_scout
- helpers/__init__.py
- pathlib
- test_hechizos_pj.py
- dnd_sim/__init__.py
- UsageKind
- test_undead_fortitude.py
- test_ancestral_guardian.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- FlurryOfBlowsAction
- Attach
- psionic_dice_count
- CombatState
- RollMode
- apply_class
- test_arquitectura.py
- build_spell_actions
- Attack
- test_phantom_deaths_friend.py
- apply_rune_knight
- SamuraiFeatures
- test_traits.py
- test_soulknife_knack.py
- test_martial_advantage.py
- traits/__init__.py
- test_storm_herald.py
- GiantFeatures
- RngExplota
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- test_phantom_tokens.py
- Combatant
- capas.py
- Puntos de extensión de dnd_sim
- MasterOfTacticsAction
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _ataque_carga
- test_invisibility.py
- Receta para añadir una subclase del Rogue
- _marcado
- ARCHITECTURE.md
- normalize_skill
- warnings
- __dir__
- pj_lanzador
- test_assassin_primera_ronda.py
- apply_cavalier
- BattleragerFeatures
- save_modifiers
- aplicar_lanzamiento
- parametrize
- Thief (Pícaro, PHB 2024)
- test_superior_invisibility.py
- parse_escape
- multiattack_parser.py
- ConditionTracker
- TestMonkDatosSinEfecto
- Receta para añadir una subclase del Monk
- consumir_marcas
- ctx_recursos
- TestMonkTablaRasgos
- DamageRecorder
- _escenarios_subclases
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- TestMonkSalvacionesYHabilidades
- __getattr__
- README.md
- test_apply_class_equivalente_a_apply_battle_master
- test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 306 edges
3. `Monster` - 300 edges
4. `Attack` - 288 edges
5. `apply_condition()` - 243 edges
6. `attack_roll()` - 233 edges
7. `pj_picaro()` - 227 edges
8. `AttackRange` - 225 edges
9. `apply_rogue()` - 221 edges
10. `pick()` - 220 edges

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

## Communities (223 total, 59 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.04
Nodes (36): ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+28 more)

### Community 1 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (4): _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (46): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+38 more)

### Community 3 - "begin_turn"
Cohesion: 0.21
Nodes (15): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+7 more)

### Community 5 - "RogueFeatures"
Cohesion: 0.04
Nodes (19): cunning_strike_max_effects(), sneak_attack_dice(), wails_from_the_grave_dice(), CunningHideAction, SteadyAimAction, _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak() (+11 more)

### Community 6 - "apply_swashbuckler"
Cohesion: 0.08
Nodes (17): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones(), test_rakish_audacity_no_existe_antes_del_nivel_3(), _rasgo(), test_apply_class_swashbuckler_equivale_a_apply_swashbuckler(), test_bono_de_iniciativa_rakish_audacity() (+9 more)

### Community 7 - "run_combat"
Cohesion: 0.09
Nodes (25): run_combat(), _summarize_damage(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos(), test_at_will_nunca_se_agota() (+17 more)

### Community 8 - "test_soulknife_veil.py"
Cohesion: 0.25
Nodes (14): PsychicVeilAction, _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse() (+6 more)

### Community 9 - "_resolver_defensas"
Cohesion: 0.09
Nodes (13): _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+5 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (31): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+23 more)

### Community 11 - "test_spells.py"
Cohesion: 0.15
Nodes (44): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+36 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (25): ConditionInstance, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano(), ctx_basico() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (57): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+49 more)

### Community 14 - "SpellSlots"
Cohesion: 0.18
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_sobrecarga_elige_entre_los_espacios_disponibles_con_pick(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_sin_espacios_no_es_elegible_y_no_toca_el_rng(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 15 - "_ctx"
Cohesion: 0.12
Nodes (46): _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador() (+38 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (27): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_exige_clase_barbaro() (+19 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "StormHeraldFeatures"
Cohesion: 0.08
Nodes (9): _aliados_en_aura(), apply_storm_herald(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction (+1 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (73): _clamp(), extra_attacks_for(), rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, test_rage_damage_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia() (+65 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "WildMagicFeatures"
Cohesion: 0.05
Nodes (18): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _pendiente() (+10 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (49): rage_uses(), apply_barbarian(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+41 more)

### Community 24 - "Spellcasting"
Cohesion: 0.15
Nodes (10): parse_spellcasting(), Spellcasting, _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo() (+2 more)

### Community 25 - "test_loader.py"
Cohesion: 0.16
Nodes (12): _armor_class_value(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre(), test_load_monster_maps_owlbear_multiattack() (+4 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.12
Nodes (29): _accion_marca(), _cargar_main(), _especial(), _parchea_ataque(), _parchea_warding(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla() (+21 more)

### Community 28 - "_construir"
Cohesion: 0.24
Nodes (6): _check_fields(), _construir(), _error(), load_lair(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 29 - "spell_parser.py"
Cohesion: 0.08
Nodes (27): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+19 more)

### Community 30 - "fighter.py"
Cohesion: 0.07
Nodes (25): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_uses() (+17 more)

### Community 31 - "pj_picaro"
Cohesion: 0.07
Nodes (77): apply_rogue(), apply_thief(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+69 more)

### Community 32 - "Any"
Cohesion: 0.11
Nodes (6): DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Unerring Eye (13)

### Community 33 - "apply_fighter"
Cohesion: 0.07
Nodes (70): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _check_fallada(), _fighter(), _objetivo(), _pj_con_armas(), _save_fallada(), _saving_nueva() (+62 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.11
Nodes (38): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+30 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.11
Nodes (38): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+30 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 38 - "json"
Cohesion: 0.17
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.07
Nodes (24): Paquetes con fachada, _actualizar_distancia(), _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos() (+16 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.06
Nodes (47): apply_arcane_trickster(), ArcaneTricksterFeatures, Arcane Focus (3) — dato sin efecto, Arcane Trickster (Pícaro, PHB 2024), DUDAS DE REGLA, Limitaciones conocidas, Mage Hand Legerdemain (3) — dato sin efecto, Magical Ambush (9) (+39 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.12
Nodes (22): TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor() (+14 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.09
Nodes (37): test_el_aura_de_la_tundra_da_pv_temporales_al_barbaro_y_aliados(), test_las_resistencias_concedidas_tambien_se_retiran_en_reset(), test_nivel_3_no_recibe_storm_soul_ni_shielding_ni_raging(), test_nivel_6_no_recibe_shielding_ni_raging(), test_shielding_storm_no_quita_resistencias_ajenas(), test_shielding_storm_otorga_la_resistencia_a_los_aliados(), _d20_fijo(), _explota() (+29 more)

### Community 47 - "rules/classes/__init__.py"
Cohesion: 0.03
Nodes (19): wails_from_the_grave_uses(), InquisitiveFeatures, MastermindFeatures, apply_phantom(), PhantomFeatures, ScoutFeatures, SoulknifeFeatures, _nombres_acciones() (+11 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.20
Nodes (9): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "roll_modifiers.py"
Cohesion: 0.07
Nodes (23): check_modifiers(), CheckModifiers, cobertura_bulwark_activa(), _condiciones(), effective_ac(), _eludir_ventaja(), evaluar_d20(), _hooks() (+15 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.11
Nodes (15): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_sube_a_2d6_en_el_nivel_14() (+7 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (62): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+54 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "apply_monk"
Cohesion: 0.08
Nodes (12): apply_monk(), TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor, TestMonkEmpoweredStrikes, TestMonkEvasion, TestMonkExtraAttack, TestMonkPuntosEnfoque, TestMonkSelfRestoration (+4 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (45): apply_champion(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+37 more)

### Community 60 - "test_monk_tablas.py"
Cohesion: 0.09
Nodes (16): _clamp(), deflect_redirect_damage(), deflect_reduce_damage(), extra_attacks_for(), focus_points(), martial_arts_die(), monk_save_dc(), _proficiency_bonus() (+8 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 62 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.16
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "apply_mastermind"
Cohesion: 0.11
Nodes (31): normalize_tool(), apply_mastermind(), Master of Intrigue (3), test_apply_assassin_anade_las_herramientas_con_competencia(), _nombres_acciones(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro() (+23 more)

### Community 65 - "Condition"
Cohesion: 0.07
Nodes (44): Condition, _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+36 more)

### Community 66 - "ChampionFeatures"
Cohesion: 0.16
Nodes (3): heroic_rally_amount(), ChampionFeatures, test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero()

### Community 67 - "ctx_runas"
Cohesion: 0.08
Nodes (31): GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _giant_pj(), _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+23 more)

### Community 68 - "fighter/subclasses/__init__.py"
Cohesion: 0.10
Nodes (5): CavalierFeatures, apply_eldritch_knight(), EldritchKnightFeatures, apply_psi_warrior(), PsiWarriorFeatures

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.19
Nodes (14): _luchar(), _tiene_reflejos_de_ladron(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(), _begin(), test_el_segundo_turno_reinicia_el_uso_de_sneak() (+6 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.05
Nodes (41): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_wild_magic(), WildSurgeAction, apply_world_tree() (+33 more)

### Community 71 - "test_area.py"
Cohesion: 0.23
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 72 - ".spell_thief_intercept"
Cohesion: 0.06
Nodes (21): arcane_trickster_cantrips(), arcane_trickster_prepared(), _clamp(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses() (+13 more)

### Community 73 - "apply_condition"
Cohesion: 0.10
Nodes (29): apply_condition(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+21 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (105): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo() (+97 more)

### Community 75 - "encounter.py"
Cohesion: 0.11
Nodes (13): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _pasada(), _procesar_turnos_extra(), _resultado() (+5 more)

### Community 76 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 77 - "registrar_resistencia"
Cohesion: 0.07
Nodes (19): assassinate_extra_damage(), _apply_condition_riders(), attempt_escapes(), _condicion_bloqueada(), _contar(), end_turn(), _label(), _queda_accion() (+11 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "random"
Cohesion: 0.21
Nodes (19): d20(), roll_d20(), Champion (PHB 2024), _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben() (+11 more)

### Community 81 - "pick"
Cohesion: 0.03
Nodes (28): pick(), _objetivo_enganche(), _armas_melee_de(), BerserkerFeatures, _furia_de(), _contexto(), _de(), CurvingShotAction (+20 more)

### Community 82 - "SpellcastingDef"
Cohesion: 0.13
Nodes (10): spell_slots_for(), SpellcastingDef, PCSpellcasting, Eldritch Knight (Guerrero, PHB 2024), Hechizos de PJ (PHB 2024), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo() (+2 more)

### Community 83 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.10
Nodes (43): EscapeCheck, pj_guerrero500(), _ataque(), _check_fijo(), _fake(), _data(), _duelo(), _load() (+35 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.10
Nodes (33): PanacheAction, romper_panache(), Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3) (+25 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.18
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 89 - "D20Result"
Cohesion: 0.08
Nodes (40): D20Result, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico() (+32 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionSurgeAction"
Cohesion: 0.07
Nodes (4): ActionSurgeAction, SecondWindAction, _en_5_pies(), _rasgo()

### Community 92 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "condition_parser.py"
Cohesion: 0.10
Nodes (15): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+7 more)

### Community 94 - "Abilities"
Cohesion: 0.07
Nodes (41): Abilities, _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter (+33 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.07
Nodes (55): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+47 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 99 - "loader.py"
Cohesion: 0.09
Nodes (20): parse_attach_effects(), parse_range_type(), _apply_enlarged_damage(), _build_legendary(), _damage_type(), _extra_damage(), _extract_multiattack_alternatives(), _norm_name() (+12 more)

### Community 100 - "dorado.py"
Cohesion: 0.27
Nodes (7): calcular(), _combatiente_subclase(), _combatientes(), comparar(), guardar(), main(), _primera_diferencia()

### Community 101 - "attack_roll"
Cohesion: 0.12
Nodes (24): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+16 more)

### Community 102 - "inflict_damage"
Cohesion: 0.04
Nodes (29): unerring_eye_uses(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), sample(), _sombra() (+21 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 104 - "aliados_capaces"
Cohesion: 0.31
Nodes (4): aliados_capaces(), _condicion_posicional(), 4. Convenciones del simulador, 4. Convenciones del simulador

### Community 105 - "PJSpellAction"
Cohesion: 0.11
Nodes (15): PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, Monje: subclases pendientes (PHB 2024), O11: acciones opcionales, requieren [ok] (+7 more)

### Community 107 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 108 - "apply_soulknife"
Cohesion: 0.06
Nodes (48): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado (+40 more)

### Community 109 - "load_monster"
Cohesion: 0.07
Nodes (36): load_monster(), apply_beast(), test_apply_beast_sin_clase_da_value_error(), test_una_criatura_que_se_salva_no_queda_marcada_como_muerta(), test_fixture_sintetica_carga(), test_monstruo_no_legendario_no_carga_guaridas(), test_monstruo_sin_fichero_no_avisa(), test_copias_de_un_monstruo_tienen_estado_independiente() (+28 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "legendary_parser.py"
Cohesion: 0.10
Nodes (14): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_datos() (+6 more)

### Community 112 - "ZealotFeatures"
Cohesion: 0.11
Nodes (4): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 115 - "legendary.py"
Cohesion: 0.12
Nodes (10): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+2 more)

### Community 117 - "test_enlarge.py"
Cohesion: 0.11
Nodes (35): doblar_dados(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+27 more)

### Community 118 - "_bajo_golpe"
Cohesion: 0.25
Nodes (17): _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 119 - "fighter/__init__.py"
Cohesion: 0.11
Nodes (10): ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, test_apply_monk_subclase_clase_incorrecta(), test_apply_monk_subclase_nivel_insuficiente(), fake_apply() (+2 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (81): TurnResources, Monster, apply_arcane_archer(), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+73 more)

### Community 121 - "apply_scout"
Cohesion: 0.11
Nodes (29): superior_mobility_bonus(), apply_scout(), _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1() (+21 more)

### Community 122 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (14): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+6 more)

### Community 123 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.16
Nodes (19): hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+11 more)

### Community 125 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (49): valid_targets(), build_save_action(), ActionType, actor_is_alive(), AttackAction, AttackEntry, CombatAction, CombatContext (+41 more)

### Community 126 - "UsageKind"
Cohesion: 0.19
Nodes (14): is_area_action(), UsageKind, _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite() (+6 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.10
Nodes (21): _declara_uso(), _entradas(), parse_traits(), _usage(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), _datos() (+13 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "FlurryOfBlowsAction"
Cohesion: 0.13
Nodes (7): _contexto(), FlurryOfBlowsAction, PatientDefenseAction, _rasgo(), TestMonkFlurryOfBlows, TestMonkHeightenedFocus, TestMonkPatientDefense

### Community 133 - "psionic_dice_count"
Cohesion: 0.20
Nodes (5): psionic_dice_count(), psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_los_dados_psionicos_son_doble_del_bonificador_de_competencia(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "RollMode"
Cohesion: 0.12
Nodes (25): RollMode, _preparar_tirada(), resolve_roll_mode(), attack_modifiers(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20(), _EspiaSalvacion, test_un_rasgo_espia_de_salvacion_confirma_la_consulta() (+17 more)

### Community 136 - "apply_class"
Cohesion: 0.05
Nodes (43): apply_class(), apply_assassin(), AssassinFeatures, apply_inquisitive(), Alta, Alta, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj() (+35 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.31
Nodes (4): _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 139 - "Attack"
Cohesion: 0.05
Nodes (46): AttackRange, Attack, test_retaliation_elige_entre_las_armas_dinamicas(), test_crushing_throw_solo_en_arrojadiza_con_fue(), test_elemental_cleaver_suma_1d6_al_impactar(), test_la_furia_base_no_suma_en_ataques_arrojadizos(), _decision(), _elige_candidato() (+38 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 141 - "apply_rune_knight"
Cohesion: 0.09
Nodes (17): giants_might_uses(), rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+9 more)

### Community 142 - "SamuraiFeatures"
Cohesion: 0.11
Nodes (4): fighting_spirit_temp_hp(), SamuraiFeatures, Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel()

### Community 143 - "test_traits.py"
Cohesion: 0.09
Nodes (30): _avisar_ganchos_de_turno(), BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+22 more)

### Community 144 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 145 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.05
Nodes (14): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), MartialAdvantage, PackTactics (+6 more)

### Community 147 - "test_storm_herald.py"
Cohesion: 0.07
Nodes (36): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+28 more)

### Community 149 - "RngExplota"
Cohesion: 0.17
Nodes (21): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_sin_subclase_la_defensa_ante_ataque_no_consulta_ni_toca_rng() (+13 more)

### Community 150 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (8): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Tactics (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Misdirection (13), Rasgos, Soul of Deceit (17)

### Community 152 - "test_phantom_tokens.py"
Cohesion: 0.23
Nodes (13): tokens_of_the_departed_max(), _preparar(), test_tokens_da_ventaja_en_salvaciones_de_constitucion(), test_tokens_no_crea_trinket_al_morir_el_propio_phantom(), test_tokens_no_crea_trinket_con_el_maximo_alcanzado(), test_tokens_no_crea_trinket_con_la_reaccion_gastada(), test_tokens_no_crea_trinkets_antes_del_nivel_9(), test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket() (+5 more)

### Community 153 - "Combatant"
Cohesion: 0.12
Nodes (11): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Cómo comprobar que todo sigue en orden, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia (+3 more)

### Community 154 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 155 - "Puntos de extensión de dnd_sim"
Cohesion: 0.12
Nodes (4): giants_might_die_sides(), Rune Knight (TCE), Puntos de extensión de dnd_sim, test_tabla_giants_might_die_sides_por_nivel()

### Community 158 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 159 - "test_invisibility.py"
Cohesion: 0.21
Nodes (17): _accion(), _ataque(), _datos(), _duergar(), test_atacar_deja_de_ser_invisible(), test_ejecutar_invisibility_aplica_el_estado(), test_el_duergar_carga_su_invisibility_como_accion_de_estado(), test_el_duergar_visible_no_pierde_nada_al_atacar() (+9 more)

### Community 160 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 161 - "_marcado"
Cohesion: 0.21
Nodes (16): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+8 more)

### Community 162 - "ARCHITECTURE.md"
Cohesion: 0.07
Nodes (17): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3) (+9 more)

### Community 163 - "normalize_skill"
Cohesion: 0.06
Nodes (11): ability_mod(), normalize_ability(), _clean(), normalize_skill(), skill_ability(), _parse_proficiencies(), CombatantType, _elegir_habilidades() (+3 more)

### Community 164 - "warnings"
Cohesion: 0.16
Nodes (7): _resistencia_legendaria(), _parse_condition_immunities(), _parse_damage_modifiers(), parse_usage(), UnknownUsageError, _warn(), test_usage_parser_tipo_desconocido_avisa()

### Community 166 - "pj_lanzador"
Cohesion: 0.27
Nodes (15): construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+7 more)

### Community 167 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 168 - "apply_cavalier"
Cohesion: 0.15
Nodes (13): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+5 more)

### Community 193 - "save_modifiers"
Cohesion: 0.23
Nodes (11): save_modifiers(), _prueba(), _sal(), pj(), _datos(), _lich(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion() (+3 more)

### Community 195 - "aplicar_lanzamiento"
Cohesion: 0.24
Nodes (11): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 196 - "parametrize"
Cohesion: 0.15
Nodes (4): TestMonkAtaquesPorAccion, TestMonkDadosArtesMarciales, TestMonkMovimientoSinArmadura, TestMonkPuntosEnfoque

### Community 197 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 198 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 199 - "parse_escape"
Cohesion: 0.20
Nodes (6): has_escape_text(), parse_escape(), _skills_for(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), test_escape_de_telaraña_usa_atletismo(), test_escape_sin_caracteristica_usa_atletismo_y_acrobacias()

### Community 200 - "multiattack_parser.py"
Cohesion: 0.22
Nodes (4): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 203 - "Receta para añadir una subclase del Monk"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Monk

### Community 204 - "consumir_marcas"
Cohesion: 0.38
Nodes (5): consumir_marcas(), _mods(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada()

### Community 205 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 208 - "_escenarios_subclases"
Cohesion: 0.40
Nodes (3): 6. Verificación escalonada, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), _escenarios_subclases()

## Knowledge Gaps
- **59 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_skills.py`, `BattleMasterFeatures`, `test_berserker.py`, `RuneKnightFeatures`, `RogueFeatures`, `apply_swashbuckler`, `test_soulknife_veil.py`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `_ctx`, `test_samurai.py`, `StormHeraldFeatures`, `RngMax`, `Spellcasting`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `test_conditions.py`, `_mon`, `ArcaneArcherFeatures`, `combat/attack.py`, `ThiefFeatures`, `test_arcane_trickster.py`, `test_parry.py`, `test_psi_warrior.py`, `rules/classes/__init__.py`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_giant.py`, `test_beast.py`, `apply_monk`, `test_champion.py`, `fighter/subclasses/__init__.py`, `test_wild_magic.py`, `.spell_thief_intercept`, `apply_condition`, `test_battle_master.py`, `test_inquisitive_fighting.py`, `registrar_resistencia`, `pick`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `MonkFeatures`, `test_phantom_ghost_walk.py`, `condition_parser.py`, `Abilities`, `BarbarianFeatures`, `stub_salvacion`, `WildHeartFeatures`, `_guardado`, `loader.py`, `attack_roll`, `inflict_damage`, `test_mastery.py`, `test_enlarge.py`, `_bajo_golpe`, `Monster`, `helpers/__init__.py`, `test_hechizos_pj.py`, `dnd_sim/__init__.py`, `UsageKind`, `RollMode`, `Attack`, `SamuraiFeatures`, `test_traits.py`, `traits/__init__.py`, `test_storm_herald.py`, `GiantFeatures`, `Combatant`, `_ataque_carga`, `test_invisibility.py`, `_marcado`, `normalize_skill`, `warnings`, `pj_lanzador`, `test_assassin_primera_ronda.py`, `save_modifiers`, `test_superior_invisibility.py`, `ConditionTracker`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.042576823398741206 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `test_skills.py`, `BattleMasterFeatures`, `AGENTS.md — DnDBalancer / dnd_sim`, `FlurryOfBlowsAction`, `RuneKnightFeatures`, `RogueFeatures`, `_resolver_defensas`, `test_lair.py`, `Attack`, `test_utility.py`, `test_legendary.py`, `SamuraiFeatures`, `test_samurai.py`, `StormHeraldFeatures`, `GiantFeatures`, `WildMagicFeatures`, `Mastermind (Pícaro, Xanathar's Guide to Everything)`, `Combatant`, `Puntos de extensión de dnd_sim`, `MasterOfTacticsAction`, `apply_fighter`, `test_conditions.py`, `normalize_skill`, `ARCHITECTURE.md`, `ArcaneArcherFeatures`, `apply_cavalier`, `ThiefFeatures`, `rules/classes/__init__.py`, `roll_modifiers.py`, `test_champion.py`, `test_monk_tablas.py`, `apply_mastermind`, `fighter/subclasses/__init__.py`, `Thief (Pícaro, PHB 2024)`, `test_wild_magic.py`, `test_area.py`, `.spell_thief_intercept`, `test_battle_master.py`, `encounter.py`, `registrar_resistencia`, `BeastFeatures`, `random`, `SpellcastingDef`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `MonkFeatures`, `ActionSurgeAction`, `WildHeartFeatures`, `inflict_damage`, `test_mastery.py`, `aliados_capaces`, `PJSpellAction`, `apply_soulknife`, `ZealotFeatures`, `legendary.py`, `Monster`, `dnd_sim/__init__.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 204 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 204 INFERRED edges - model-reasoned connections that need verification._
- **Should `BattleMasterFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.09103840682788052 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_skills.py`, `test_relentless.py`, `test_soulknife_veil.py`, `test_lair.py`, `Attack`, `test_phantom_deaths_friend.py`, `test_legendary.py`, `test_utility.py`, `_ctx`, `test_battlerager.py`, `test_spells.py`, `test_samurai.py`, `test_storm_herald.py`, `test_martial_advantage.py`, `RngExplota`, `RngMax`, `test_traits.py`, `test_phantom_tokens.py`, `Combatant`, `test_attach.py`, `test_cavalier.py`, `_ataque_carga`, `pj_picaro`, `Receta para añadir una subclase del Rogue`, `_marcado`, `apply_fighter`, `test_conditions.py`, `_mon`, `test_invisibility.py`, `pj_lanzador`, `test_assassin_primera_ronda.py`, `test_scout_sudden_strike.py`, `_revienta`, `test_parry.py`, `test_psi_warrior.py`, `test_swashbuckler_rakish.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `roll_modifiers.py`, `test_beast.py`, `build_spell_actions`, `test_champion.py`, `test_death.py`, `apply_mastermind`, `Condition`, `ctx_runas`, `test_thief_reflexes.py`, `test_superior_invisibility.py`, `test_area.py`, `apply_condition`, `test_battle_master.py`, `Receta para añadir una subclase del Monk`, `consumir_marcas`, `test_inquisitive_fighting.py`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `D20Result`, `test_phantom_ghost_walk.py`, `test_sin_subclase_el_walker_del_motor_no_consulta_ni_tira_rng`, `Abilities`, `stub_salvacion`, `loader.py`, `attack_roll`, `inflict_damage`, `test_mastery.py`, `apply_soulknife`, `load_monster`, `test_inquisitive_eye_for_weakness.py`, `test_enlarge.py`, `_bajo_golpe`, `apply_scout`, `helpers/__init__.py`, `test_hechizos_pj.py`, `dnd_sim/__init__.py`, `test_undead_fortitude.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
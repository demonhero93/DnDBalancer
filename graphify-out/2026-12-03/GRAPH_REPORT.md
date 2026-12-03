# Graph Report - DnDBalancer  (2026-12-03)

## Corpus Check
- 341 files · ~299,334 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5620 nodes · 21234 edges · 171 communities (146 shown, 25 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3214 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e4c47bb4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- apply_condition
- test_berserker.py
- condition_parser.py
- RuneKnightFeatures
- pick
- test_ancestral_guardian.py
- Any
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
- _mon
- test_zealot.py
- RngMax
- Arquitectura de `dnd_sim`
- apply_barbarian
- test_magical.py
- load_monster
- test_attach.py
- RngExplota
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- StormHeraldFeatures
- .alive
- test_conditions.py
- puntos.py
- test_wild_heart.py
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- multiattack_parser.py
- encounter.py
- attack_roll
- test_psi_warrior.py
- Trait
- test_assassin_primera_ronda.py
- test_sustituir_ataque.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- _ctx
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- apply_mastermind
- test_rune_knight.py
- Any
- ctx_runas
- run_combat
- test_death.py
- _pj
- attack_modifiers
- test_fighter.py
- _escudo_partida
- test_battle_master.py
- argparse
- InquisitiveFeatures
- apply_inquisitive
- BeastFeatures
- test_multiattack.py
- PsiBulwarkAction
- dnd_sim/__init__.py
- test_backgrounds.py
- saving_throw
- test_checks_escapes.py
- _ataque_carga
- parse_legendary
- SpellcastingDef
- Any
- D20Result
- test_phantom_ghost_walk.py
- _RngFalla
- .decidir_homing_strike
- test_scout_ambush_master.py
- Combatant
- inflict_damage
- helpers/__init__.py
- WildHeartFeatures
- apply_class
- loader.py
- _guardado
- test_undead_fortitude.py
- conditions.py
- test_mastery.py
- _marcado
- SoulknifeFeatures
- apply_cavalier
- apply_eldritch_knight
- psionic_dice_count
- _invocada
- DnD Sim
- Scout (Pícaro, Xanathar's Guide to Everything)
- _parchea_ataque
- apply_save_damage
- TurnResources
- test_martial_advantage.py
- roll_modifiers.py
- Condition
- random
- Monster
- ActionUsage
- test_azer.py
- rogue/subclasses/__init__.py
- test_hechizos_pj.py
- verificar.py
- .is_hostile_to
- RollMode
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- ActionType
- AreaSaveAction
- psionic_die_sides
- GiantFeatures
- AncestralGuardianFeatures
- apply_fighter
- test_arquitectura.py
- apply_arcane_archer
- barbarian/__init__.py
- mastery.py
- test_regeneration.py
- test_traits.py
- test_soulknife_veil.py
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- .on_turn_start
- dorado.py
- _de
- eldritch_knight_prepared
- attempt_escapes
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_relentless.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj
- CombatState
- ConditionAction
- _RngSiFalla
- _RngSinLlamadas
- _RngNo
- capas.py
- build_spell_actions
- TODO — DnDBalancer / dnd_sim
- estado.py
- apply_assassin
- Receta para añadir una subclase del Rogue
- _RngBajo
- test_cavalier.py
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Condition` - 283 edges
4. `Monster` - 280 edges
5. `Attack` - 266 edges
6. `attack_roll()` - 227 edges
7. `apply_condition()` - 227 edges
8. `AttackRange` - 210 edges
9. `pick()` - 182 edges
10. `pj_picaro()` - 180 edges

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

## Communities (171 total, 25 thin omitted)

### Community 0 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 1 - "apply_condition"
Cohesion: 0.09
Nodes (36): Abilities, apply_condition(), end_turn(), ctx_5(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats() (+28 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (46): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+38 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.07
Nodes (15): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+7 more)

### Community 5 - "pick"
Cohesion: 0.03
Nodes (17): pick(), _armas_propias(), _en_5_pies(), _es_aliado(), FighterFeatures, BattleMasterRallyAction, _aliados(), _aliados_elegibles() (+9 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.21
Nodes (20): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste(), test_daño_sin_marca_no_cambia(), test_desventaja_salvo_contra_el_marcador() (+12 more)

### Community 8 - "apply_soulknife"
Cohesion: 0.08
Nodes (37): apply_soulknife(), hoja_psiquica(), PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+29 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (44): parse_spell(), spell_action(), pj_guerrero100(), _npc(), _spell_data(), _spellcasting(), test_al_recibir_dano_en_un_ataque_se_dispara_la_reaccion(), test_el_dano_de_un_hechizo_con_slot_escala_con_el_slot() (+36 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+25 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.07
Nodes (26): rune_uses(), runes_known_count(), runic_shield_uses(), apply_rune_knight(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+18 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), ctx_basico(), _mon() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (55): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+47 more)

### Community 14 - "SpellSlots"
Cohesion: 0.11
Nodes (28): SpellSlots, aplicar_lanzamiento(), construir_acciones(), estadisticas_lanzador(), PCSpellcasting, Hechizos de PJ (PHB 2024), pj_lanzador(), _caster() (+20 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.12
Nodes (39): modificar_salvacion(), _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio() (+31 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.11
Nodes (31): apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer() (+23 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (33): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+25 more)

### Community 19 - "_mon"
Cohesion: 0.05
Nodes (72): apply_storm_herald(), apply_wild_magic(), WildSurgeAction, SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia() (+64 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (63): rage_damage(), apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, test_rage_damage_tabla_phb(), _accion() (+55 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 22 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (57): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia() (+49 more)

### Community 24 - "test_magical.py"
Cohesion: 0.12
Nodes (19): parse_spellcasting(), Spellcasting, _cache_data(), _spell_data(), _spellcasting(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico() (+11 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (22): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+14 more)

### Community 26 - "test_attach.py"
Cohesion: 0.16
Nodes (27): enganchador_de(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker(), _datos(), _enganche() (+19 more)

### Community 27 - "RngExplota"
Cohesion: 0.20
Nodes (19): _bajo_ataque(), _defiende(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo(), test_vigilant_defender_no_tiene_reacción_especial_por_debajo_del_nivel_18() (+11 more)

### Community 28 - "SaveDamage"
Cohesion: 0.23
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.07
Nodes (28): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+20 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (29): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+21 more)

### Community 31 - "pj_picaro"
Cohesion: 0.07
Nodes (72): apply_rogue(), apply_scout(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+64 more)

### Community 32 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 33 - ".alive"
Cohesion: 0.09
Nodes (4): WildMagicFeatures, _armas_melee_de(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 34 - "test_conditions.py"
Cohesion: 0.12
Nodes (36): resolve_attack_range(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto() (+28 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "test_wild_heart.py"
Cohesion: 0.11
Nodes (35): apply_wild_heart(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara(), test_aspect_of_the_wilds_no_tiene_efecto_mecanico() (+27 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (3): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng

### Community 38 - "json"
Cohesion: 0.11
Nodes (13): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+5 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.08
Nodes (19): _actualizar_distancia(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada() (+11 more)

### Community 41 - "_revienta"
Cohesion: 0.18
Nodes (16): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+8 more)

### Community 42 - "multiattack_parser.py"
Cohesion: 0.16
Nodes (6): _extract_multiattack_alternatives(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack()

### Community 43 - "encounter.py"
Cohesion: 0.10
Nodes (17): combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada(), _procesar_turnos_extra() (+9 more)

### Community 44 - "attack_roll"
Cohesion: 0.31
Nodes (19): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (26): apply_psi_warrior(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre() (+18 more)

### Community 46 - "Trait"
Cohesion: 0.02
Nodes (24): Attach, CallTheHuntBonus, StateEffect, Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry (+16 more)

### Community 47 - "test_assassin_primera_ronda.py"
Cohesion: 0.06
Nodes (37): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+29 more)

### Community 48 - "test_sustituir_ataque.py"
Cohesion: 0.21
Nodes (7): _sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20(), test_sin_rasgo_que_sustituya_devuelve_none_sin_rng()

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.16
Nodes (20): ctx_quieto(), _objetivo(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical(), spy() (+12 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.26
Nodes (13): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+5 more)

### Community 53 - "_ctx"
Cohesion: 0.12
Nodes (63): _barb(), _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola() (+55 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.27
Nodes (17): ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional(), test_ataque_sin_extra_no_llama_al_bucle() (+9 more)

### Community 57 - "test_skills.py"
Cohesion: 0.06
Nodes (30): parse_escape(), ability_check_bonus(), _avisar_fallo_prueba(), _guia(), _resolve_mods(), skill_bonus(), skill_check(), test_sin_subclase_atletismo_tira_normal_sin_ventaja_ni_rng_extra() (+22 more)

### Community 59 - "test_champion.py"
Cohesion: 0.05
Nodes (47): heroic_rally_amount(), apply_champion(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally() (+39 more)

### Community 60 - "pathlib"
Cohesion: 0.27
Nodes (6): build_registry(), hits_for(), read(), scan(), transform_file(), write()

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 64 - "apply_mastermind"
Cohesion: 0.05
Nodes (26): apply_mastermind(), MastermindFeatures, MasterOfTacticsAction, Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3) (+18 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.07
Nodes (38): _fuego(), _parchea_fuego(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+30 more)

### Community 66 - "Any"
Cohesion: 0.12
Nodes (8): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto()

### Community 67 - "ctx_runas"
Cohesion: 0.09
Nodes (27): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 68 - "run_combat"
Cohesion: 0.10
Nodes (21): run_combat(), _summarize_damage(), PlayerCharacter, DamageRecorder, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), test_owlbear_multiattack_exact_counts(), barbaro(), furia() (+13 more)

### Community 69 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - "_pj"
Cohesion: 0.04
Nodes (104): AttackRange, Attack, test_maestria_del_bárbaro_elige_tres_armas(), test_maestria_del_bárbaro_pool_pequeño_elige_todas(), test_alma_bestial_flag_magical_existe(), _giant(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara() (+96 more)

### Community 71 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 72 - "test_fighter.py"
Cohesion: 0.08
Nodes (73): _action_surge(), _check_fallada(), _con_estilo(), _enemigo(), _fighter(), _mods(), _objetivo(), _RngSi (+65 more)

### Community 73 - "_escudo_partida"
Cohesion: 0.19
Nodes (12): _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+4 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (83): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _atacado(), _atacado_dos_enemigos(), _bm(), _completa(), _conoce_sweeping() (+75 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 77 - "apply_inquisitive"
Cohesion: 0.15
Nodes (19): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+11 more)

### Community 79 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.14
Nodes (15): bulwark_targets(), _armas_de(), _elegibles_bulwark(), PsiBulwarkAction, _telekinetic_master_vigente(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados() (+7 more)

### Community 81 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (29): ability_mod(), normalize_tool(), sample(), _clean(), normalize_skill(), skill_ability(), _add(), _skill_name() (+21 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "saving_throw"
Cohesion: 0.14
Nodes (17): save_modifiers(), _con_resistencia_legendaria(), _resolve_mode_str(), saving_throw(), _prueba(), _sal(), pj(), test_resistance_probability_medio_convierte_about_50_por_ciento() (+9 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (50): ability_check(), CheckResult, EscapeCheck, effective_ac(), begin_turn(), Cavalier (XGE), Psi Warrior (PHB 2024), test_el_bulwark_se_ignora_con_dueno_incapacitado_y_se_reanuda() (+42 more)

### Community 85 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 86 - "parse_legendary"
Cohesion: 0.11
Nodes (10): _coincide_nombre(), _coste_y_nombre(), _motivo_omision(), parse_legendary(), _por_referencia(), _warn(), _build_legendary(), LegendaryAction (+2 more)

### Community 87 - "SpellcastingDef"
Cohesion: 0.28
Nodes (3): SpellcastingDef, test_spellcastingdef_valida_la_progresión_y_expone_espacios(), Hechizos de PJ: cómo añadir una clase lanzadora

### Community 88 - "Any"
Cohesion: 0.09
Nodes (8): _condiciones(), fusionar_modo(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo(), _mods_rasgos()

### Community 89 - "D20Result"
Cohesion: 0.10
Nodes (26): D20Result, fijar(), espia(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion(), _d20(), test_el_dado_de_reaccion_no_se_duplica_en_critico() (+18 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "_RngFalla"
Cohesion: 0.15
Nodes (19): _ejecuta(), _mods(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez() (+11 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "Combatant"
Cohesion: 0.06
Nodes (28): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), Combatant, _duelo() (+20 more)

### Community 95 - "inflict_damage"
Cohesion: 0.05
Nodes (21): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _pendiente(), _retribucion(), _sombra() (+13 more)

### Community 96 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (53): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+45 more)

### Community 98 - "apply_class"
Cohesion: 0.05
Nodes (43): apply_ancestral_guardian(), apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), SubclassDef, ScoutFeatures (+35 more)

### Community 99 - "loader.py"
Cohesion: 0.04
Nodes (44): doblar_dados(), parse_attach_effects(), _escape_condition_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _con_nombre_limpio() (+36 more)

### Community 100 - "_guardado"
Cohesion: 0.17
Nodes (8): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga()

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "conditions.py"
Cohesion: 0.05
Nodes (20): __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), proficiency_bonus(), AttackEntry (+12 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.27
Nodes (18): ctx_mastery(), _arma(), _atacante(), _hab(), _objetivo(), test_el_motor_invoca_topple_al_acertar(), test_graze_aplica_el_modificador_de_caracteristica_al_fallar(), test_graze_sin_modificador_positivo_no_hace_dano() (+10 more)

### Community 104 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 105 - "SoulknifeFeatures"
Cohesion: 0.14
Nodes (14): SoulknifeFeatures, _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira() (+6 more)

### Community 106 - "apply_cavalier"
Cohesion: 0.14
Nodes (12): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+4 more)

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.20
Nodes (8): apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_espacios_y_conteos_de_hechizos_por_nivel_3_7_y_19(), test_kwargs_de_preparacion_invalidos_son_error(), test_war_bond_y_arcane_charge_son_datos_sin_efecto()

### Community 108 - "psionic_dice_count"
Cohesion: 0.20
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+10 more)

### Community 109 - "_invocada"
Cohesion: 0.14
Nodes (16): RuneInvokeAction, modificar_prueba(), _accion_storm(), _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion(), test_las_distancias_de_las_runas_son_dato_sin_efecto() (+8 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 112 - "_parchea_ataque"
Cohesion: 0.20
Nodes (17): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+9 more)

### Community 113 - "apply_save_damage"
Cohesion: 0.12
Nodes (12): _log_target(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _evasion_de(), _inflict_for_save(), _mode_tag(), _outcome_tag() (+4 more)

### Community 114 - "TurnResources"
Cohesion: 0.16
Nodes (14): TurnResources, _accion_feinting(), _accion_rally(), _commanda(), test_feinting_es_elegible_con_bonus_libre_y_decision_aleatoria(), test_feinting_sin_datos_es_inelegible_sin_rng(), test_los_pv_temporales_de_rally_no_se_acumulan(), test_rally_con_relentless_no_gasta_dado() (+6 more)

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "roll_modifiers.py"
Cohesion: 0.06
Nodes (25): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja() (+17 more)

### Community 117 - "Condition"
Cohesion: 0.10
Nodes (46): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+38 more)

### Community 118 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.07
Nodes (68): Monster, AtaqueSustituido, Arcane Archer (XGE), _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+60 more)

### Community 121 - "ActionUsage"
Cohesion: 0.11
Nodes (16): RageAction, ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 122 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 123 - "rogue/subclasses/__init__.py"
Cohesion: 0.07
Nodes (25): tokens_of_the_departed_max(), apply_phantom(), PhantomFeatures, _nombres_acciones(), test_la_pregunta_al_espiritu_es_dato_sin_efecto(), test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia(), test_phantom_activa_los_rasgos_por_nivel(), test_phantom_exige_la_clase_picaro() (+17 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (28): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+20 more)

### Community 125 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 126 - ".is_hostile_to"
Cohesion: 0.13
Nodes (4): giants_might_die_sides(), _modificar_tirada(), Rune Knight (TCE), test_tabla_giants_might_die_sides_por_nivel()

### Community 127 - "RollMode"
Cohesion: 0.11
Nodes (23): roll_d20(), RollMode, _finish_check(), check_modifiers(), Champion (PHB 2024), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes() (+15 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.12
Nodes (20): _entradas(), parse_traits(), remove_invisibility_on_action(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+12 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "ActionType"
Cohesion: 0.04
Nodes (33): _objetivo_enganche(), valid_targets(), ActionType, actor_is_alive(), AttackAction, CombatAction, CombatContext, _en_accion_de_ataque() (+25 more)

### Community 132 - "AreaSaveAction"
Cohesion: 0.18
Nodes (6): _check_fields(), _construir(), _error(), AreaSaveAction, RepeatSave, test_la_resistencia_funciona_en_todas_las_rutas()

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 136 - "apply_fighter"
Cohesion: 0.08
Nodes (27): apply_fighter(), apply_samurai(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+19 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "apply_arcane_archer"
Cohesion: 0.12
Nodes (12): apply_arcane_archer(), CurvingShotAction, test_apply_arcane_archer_exige_la_clase_fighter(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_lore_da_competencia(), test_arcane_archer_lore_guarda_el_truco_como_dato(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_opciones_explicitas_valido() (+4 more)

### Community 139 - "barbarian/__init__.py"
Cohesion: 0.12
Nodes (11): FormOfTheBeast, NaturalWeapon, apply_giant(), MightyImpelAction, apply_world_tree(), WorldTreeFeatures, test_apply_anade_trait_y_accion(), test_mighty_impel_lanza_al_agarrado() (+3 more)

### Community 140 - "mastery.py"
Cohesion: 0.24
Nodes (7): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), _nombre(), resolver_maestria()

### Community 142 - "test_regeneration.py"
Cohesion: 0.24
Nodes (13): _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(), test_el_troll_carga_su_regeneracion() (+5 more)

### Community 143 - "test_traits.py"
Cohesion: 0.12
Nodes (23): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo() (+15 more)

### Community 144 - "test_soulknife_veil.py"
Cohesion: 0.34
Nodes (12): _accion(), _preparar(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate(), test_velo_psiquico_es_accion_principal_al_nivel_13(), test_velo_psiquico_no_existe_antes_del_nivel_13(), test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse(), test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible(), test_velo_psiquico_reset_restaura_uso_y_estado() (+4 more)

### Community 146 - ".on_turn_start"
Cohesion: 0.20
Nodes (3): _aliados_heridos(), _cd_ataque(), _en_10_pies()

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - "_de"
Cohesion: 0.04
Nodes (18): ExtendRageAction, _rasgo(), _armas_melee_de(), BerserkerFeatures, StormAuraAction, _con_beneficio(), _en_60_pies(), _es_aliado() (+10 more)

### Community 149 - "eldritch_knight_prepared"
Cohesion: 0.18
Nodes (8): eldritch_knight_cantrips(), eldritch_knight_prepared(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red(), cargador(), test_build_party_sin_plantilla_ek_no_toca_el_cargador(), test_eldritch_knight_cantrips_es_cero_dos_o_tres(), test_eldritch_knight_prepared_es_cero_por_debajo_del_nivel_3(), test_la_tabla_de_hechizos_preparados_coincide_con_el_phb()

### Community 150 - "attempt_escapes"
Cohesion: 0.20
Nodes (6): _as_condition(), attempt_escapes(), _condicion_bloqueada(), _contar(), _label(), test_una_condicion_sin_escape_no_genera_intentos()

### Community 152 - "test_relentless.py"
Cohesion: 0.33
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 153 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.25
Nodes (7): Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 154 - "test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj"
Cohesion: 0.47
Nodes (5): _guerrero(), _oleada(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj(), policy(), test_sin_hechizos_la_pasada_extra_de_oleada_no_cambia_nada()

### Community 172 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 175 - "build_spell_actions"
Cohesion: 0.38
Nodes (8): build_spell_actions(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 176 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.16
Nodes (8): DUDAS DE REGLA, Fighter: pendientes reales, Grafo y verificacion, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE, TODO — DnDBalancer / dnd_sim, TODOs en código (marcados `# TODO`)

### Community 177 - "estado.py"
Cohesion: 0.39
Nodes (5): _collected_tests(), _line_count(), main(), _python_files(), report()

### Community 178 - "apply_assassin"
Cohesion: 0.08
Nodes (19): d20(), apply_assassin(), AssassinFeatures, Assassin / Asesino (Pícaro, PHB 2024), _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+11 more)

### Community 179 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 185 - "test_cavalier.py"
Cohesion: 0.16
Nodes (13): _cargar_main(), _parchea_warding(), test_apply_class_equivalente_a_apply_cavalier(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), test_sin_subclase_no_hay_rasgo_ni_charge_probability(), test_warding_convierte_el_impacto_en_fallo() (+5 more)

## Knowledge Gaps
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `apply_condition`, `test_berserker.py`, `condition_parser.py`, `RuneKnightFeatures`, `pick`, `GiantFeatures`, `ActionType`, `test_superior_invisibility.py`, `test_spells.py`, `test_lair.py`, `barbarian/__init__.py`, `test_utility.py`, `mastery.py`, `apply_rune_knight`, `test_eldritch_knight.py`, `test_soulknife_veil.py`, `test_legendary.py`, `test_samurai.py`, `_mon`, `_de`, `RngMax`, `attempt_escapes`, `SpellSlots`, `test_traits.py`, `test_attach.py`, `spell_parser.py`, `pj_picaro`, `StormHeraldFeatures`, `test_conditions.py`, `test_wild_heart.py`, `ArcaneArcherFeatures`, `attack_roll`, `test_psi_warrior.py`, `Trait`, `test_assassin_primera_ronda.py`, `test_magic_resistance.py`, `BarbarianFeatures`, `_ctx`, `test_skills.py`, `test_cavalier.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `ctx_runas`, `_pj`, `attack_modifiers`, `test_battle_master.py`, `InquisitiveFeatures`, `dnd_sim/__init__.py`, `saving_throw`, `test_checks_escapes.py`, `_ataque_carga`, `Any`, `test_phantom_ghost_walk.py`, `_RngFalla`, `Combatant`, `helpers/__init__.py`, `WildHeartFeatures`, `loader.py`, `_guardado`, `conditions.py`, `test_mastery.py`, `_marcado`, `SoulknifeFeatures`, `psionic_dice_count`, `roll_modifiers.py`, `Monster`, `rogue/subclasses/__init__.py`, `test_hechizos_pj.py`, `RollMode`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `apply_condition` be split into smaller, more focused modules?**
  _Cohesion score 0.08865248226950355 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `apply_condition`, `test_berserker.py`, `test_superior_invisibility.py`, `AreaSaveAction`, `test_ancestral_guardian.py`, `apply_fighter`, `test_spells.py`, `apply_arcane_archer`, `barbarian/__init__.py`, `apply_rune_knight`, `test_lair.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_utility.py`, `test_samurai.py`, `_mon`, `test_zealot.py`, `test_regeneration.py`, `attempt_escapes`, `apply_barbarian`, `test_relentless.py`, `test_attach.py`, `RngExplota`, `SaveDamage`, `pj_picaro`, `test_conditions.py`, `test_wild_heart.py`, `combat/attack.py`, `_revienta`, `encounter.py`, `attack_roll`, `test_psi_warrior.py`, `build_spell_actions`, `test_sustituir_ataque.py`, `test_magic_resistance.py`, `_ctx`, `test_extra_damage.py`, `test_cavalier.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `test_death.py`, `test_fighter.py`, `_escudo_partida`, `test_battle_master.py`, `apply_inquisitive`, `test_multiattack.py`, `PsiBulwarkAction`, `test_traits.py`, `test_backgrounds.py`, `saving_throw`, `test_checks_escapes.py`, `D20Result`, `apply_class`, `test_undead_fortitude.py`, `apply_cavalier`, `apply_eldritch_knight`, `_invocada`, `TurnResources`, `test_martial_advantage.py`, `Condition`, `random`, `Monster`, `test_azer.py`, `RollMode`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_berserker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0750151240169389 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `_pj` to `test_superior_invisibility.py`, `test_berserker.py`, `ActionType`, `AreaSaveAction`, `test_ancestral_guardian.py`, `apply_soulknife`, `apply_fighter`, `test_spells.py`, `barbarian/__init__.py`, `apply_rune_knight`, `test_legendary.py`, `test_regeneration.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `main.py`, `test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque`, `test_samurai.py`, `_mon`, `test_utility.py`, `test_traits.py`, `apply_barbarian`, `test_magical.py`, `test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj`, `test_attach.py`, `pj_picaro`, `test_conditions.py`, `test_wild_heart.py`, `combat/attack.py`, `multiattack_parser.py`, `attack_roll`, `test_psi_warrior.py`, `test_magic_resistance.py`, `test_mastermind_misdirection.py`, `_ctx`, `test_extra_damage.py`, `test_cavalier.py`, `test_champion.py`, `test_rune_knight.py`, `run_combat`, `test_death.py`, `test_fighter.py`, `_escudo_partida`, `test_battle_master.py`, `dnd_sim/__init__.py`, `test_checks_escapes.py`, `_ataque_carga`, `parse_legendary`, `D20Result`, `_RngFalla`, `Combatant`, `helpers/__init__.py`, `loader.py`, `conditions.py`, `test_mastery.py`, `_marcado`, `psionic_dice_count`, `_parchea_ataque`, `roll_modifiers.py`, `Condition`, `random`, `Monster`, `test_azer.py`, `test_hechizos_pj.py`, `RollMode`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
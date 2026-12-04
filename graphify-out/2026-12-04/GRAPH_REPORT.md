# Graph Report - DnDBalancer  (2026-12-04)

## Corpus Check
- 347 files · ~305,174 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5753 nodes · 21747 edges · 182 communities (153 shown, 29 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3259 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1964d0f8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ARCHITECTURE.md
- pick
- test_berserker.py
- _ctx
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
- AttackRange
- RngMax
- apply_phantom
- apply_barbarian
- test_magical.py
- load_monster
- test_attach.py
- test_cavalier.py
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- _ataque_carga
- _trait
- test_conditions.py
- puntos.py
- _mon
- ArcaneArcherFeatures
- json
- test_scout_sudden_strike.py
- combat/attack.py
- _revienta
- _pj
- _commanda
- test_parry.py
- .can_act
- test_swashbuckler_rakish.py
- apply_class
- AtaqueSustituido
- saving_throw
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- dnd_sim/__init__.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- MultiattackAction
- MastermindFeatures
- test_rune_knight.py
- StormHeraldFeatures
- ctx_runas
- apply_condition
- test_death.py
- legendary_parser.py
- apply_samurai
- apply_fighter
- attack_roll
- test_battle_master.py
- encounter.py
- test_giant.py
- .dano_ojo_debilidad
- BeastFeatures
- run_combat
- random
- _skill_name
- condition_parser.py
- GiantFeatures
- test_checks_escapes.py
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- test_soulknife_homing.py
- Attack
- test_phantom_ghost_walk.py
- ActionUsage
- _con_estilo
- test_scout_ambush_master.py
- PlayerCharacter
- barbarian/subclasses/__init__.py
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- loader.py
- dorado.py
- test_undead_fortitude.py
- conditions.py
- test_mastery.py
- consumir_marcas
- test_soulknife_knack.py
- inflict_damage
- apply_eldritch_knight
- multiattack_parser.py
- _invocada
- DnD Sim
- AttackAction
- BattleragerFeatures
- test_inquisitive_eye_for_weakness.py
- test_azer.py
- helpers/__init__.py
- hooks
- Condition
- psionic_dice_count
- _monstruo
- Monster
- rogue/__init__.py
- test_assassin_primera_ronda.py
- Regeneration
- test_hechizos_pj.py
- ActionType
- _RngSi
- test_pack_tactics.py
- test_phantom_deaths_friend.py
- test_relentless.py
- AGENTS.md — DnDBalancer / dnd_sim
- .alive
- Any
- psionic_die_sides
- Combatant
- rules/classes/__init__.py
- apply_mastermind
- test_arquitectura.py
- CombatState
- test_world_tree.py
- rogue.py
- apply_cavalier
- BerserkerFeatures
- test_traits.py
- SoulknifeFeatures
- ctx_fighter
- Trait
- Soulknife (Pícaro, PHB 2024)
- _de
- Puntos de extensión de dnd_sim
- test_superior_invisibility.py
- ConditionTracker
- build_spell_actions
- CunningHideAction
- caster.py
- _especial
- TODO — DnDBalancer / dnd_sim
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- _RngSiFalla
- Scout (Pícaro, Xanathar's Guide to Everything)
- _RngSinLlamadas
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- SuddenStrikeAction
- trait_parser.py
- CavalierFeatures
- Assassin / Asesino (Pícaro, PHB 2024)
- .ataque_de_oportunidad
- _rasgo
- ConditionEffect
- debe_usar_utilitaria
- Mastermind (Pícaro, Xanathar's Guide to Everything)
- ctx_recursos
- normalize_ability
- tactics.py
- classes/base.py
- _RngBajo
- FormOfTheBeast
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 287 edges
4. `Condition` - 287 edges
5. `Attack` - 275 edges
6. `apply_condition()` - 230 edges
7. `attack_roll()` - 228 edges
8. `AttackRange` - 220 edges
9. `pj_picaro()` - 202 edges
10. `apply_rogue()` - 196 edges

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

## Communities (182 total, 29 thin omitted)

### Community 0 - "ARCHITECTURE.md"
Cohesion: 0.12
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 1 - "pick"
Cohesion: 0.04
Nodes (17): proficiency_bonus(), pick(), sample(), _en_5_pies(), _armas_propias(), asignar_maestrias(), _cobertura(), _es_aliado_vivo() (+9 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "_ctx"
Cohesion: 0.08
Nodes (51): Abilities, begin_turn(), _ctx(), ctx_5(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+43 more)

### Community 5 - "BattleMasterFeatures"
Cohesion: 0.09
Nodes (5): _aliados(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, _trait()

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (24): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+16 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.08
Nodes (4): _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), RogueFeatures

### Community 8 - "apply_soulknife"
Cohesion: 0.11
Nodes (26): apply_soulknife(), PsychicBladeBonusAction, Psychic Blades (3), _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base() (+18 more)

### Community 9 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), _spell_data(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _npc() (+35 more)

### Community 10 - "test_lair.py"
Cohesion: 0.06
Nodes (37): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), lair_phase(), LairAction (+29 more)

### Community 11 - "apply_rune_knight"
Cohesion: 0.17
Nodes (9): apply_rune_knight(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion(), test_pasivos_y_bonus_proficiencies_congelados_sin_efecto() (+1 more)

### Community 12 - "test_utility.py"
Cohesion: 0.24
Nodes (16): _agarrando(), ataque_utilitario(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción(), test_agarrar_no_alcanza_dos_tamanos_mayores() (+8 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "SpellSlots"
Cohesion: 0.14
Nodes (23): SpellSlots, construir_acciones(), pj_lanzador(), _caster(), _enemigo(), _hechizo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+15 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.15
Nodes (31): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj() (+23 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.11
Nodes (34): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+26 more)

### Community 19 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (31): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+23 more)

### Community 20 - "AttackRange"
Cohesion: 0.04
Nodes (81): AttackRange, apply_zealot(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult, _accion() (+73 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (34): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+26 more)

### Community 22 - "apply_phantom"
Cohesion: 0.10
Nodes (26): tokens_of_the_departed_max(), wails_from_the_grave_uses(), apply_phantom(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto(), test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia(), test_phantom_activa_los_rasgos_por_nivel() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (63): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), _resultado() (+55 more)

### Community 24 - "test_magical.py"
Cohesion: 0.16
Nodes (15): _tag_modificadores(), ctx_quieto(), _cache_data(), _spell_data(), _spellcasting(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_las_armas_dinamicas_de_la_furia_heredan_el_flag() (+7 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (26): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+18 more)

### Community 26 - "test_attach.py"
Cohesion: 0.11
Nodes (31): Attach, AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach() (+23 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.11
Nodes (36): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+28 more)

### Community 28 - "SaveDamage"
Cohesion: 0.22
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, ctx_combat(), pj_area(), _area_action(), _npc() (+14 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (34): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+26 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (26): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), _clamp(), giants_might_die_sides(), giants_might_uses(), indomitable_uses() (+18 more)

### Community 31 - "pj_picaro"
Cohesion: 0.07
Nodes (75): apply_rogue(), apply_scout(), _con_assassin(), test_assassinate_da_ventaja_en_iniciativa(), test_la_ventaja_solo_la_pide_el_assassin(), test_sin_assassin_la_iniciativa_sigue_siendo_un_d20(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2() (+67 more)

### Community 32 - "_ataque_carga"
Cohesion: 0.15
Nodes (14): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+6 more)

### Community 33 - "_trait"
Cohesion: 0.13
Nodes (28): _check_fallada(), _fighter(), _save_fallada(), _saving_nueva(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2(), test_apply_class_reenvía_el_estilo_de_combate(), test_ataques_estudiados_no_actua_si_el_atacante_no_es_el_dueno() (+20 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.13
Nodes (34): resolve_attack_range(), _ataque(), _data(), _duelo(), _ghoul_con_multiataque_de_garras(), _load(), _tasa_de_impacto(), test_atacante_afectado_tiene_desventaja() (+26 more)

### Community 35 - "puntos.py"
Cohesion: 0.09
Nodes (20): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir() (+12 more)

### Community 36 - "_mon"
Cohesion: 0.11
Nodes (38): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+30 more)

### Community 37 - "ArcaneArcherFeatures"
Cohesion: 0.10
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "combat/attack.py"
Cohesion: 0.08
Nodes (20): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_homing_strike(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando() (+12 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "_pj"
Cohesion: 0.06
Nodes (55): ability_check_bonus(), apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion() (+47 more)

### Community 43 - "_commanda"
Cohesion: 0.13
Nodes (20): _accion_rally(), _commanda(), _sustituye(), test_commanders_strike_cede_el_ataque_si_hay_feinting_encolado(), _spy(), test_commanders_strike_no_se_decide_si_el_aliado_no_tiene_armas(), test_commanders_strike_no_se_decide_si_el_aliado_ya_uso_su_reaccion(), test_commanders_strike_no_se_decide_sin_aliados_elegibles() (+12 more)

### Community 44 - "test_parry.py"
Cohesion: 0.18
Nodes (26): parse_traits(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+18 more)

### Community 45 - ".can_act"
Cohesion: 0.10
Nodes (20): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, remove_condition(), Psi Warrior (PHB 2024), _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre() (+12 more)

### Community 46 - "test_swashbuckler_rakish.py"
Cohesion: 0.06
Nodes (34): swashbuckler_initiative_bonus(), apply_swashbuckler(), SwashbucklerFeatures, _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura() (+26 more)

### Community 47 - "apply_class"
Cohesion: 0.13
Nodes (22): apply_class(), SubclassDef, test_apply_class_equivalente_a_apply_battle_master(), test_apply_class_rechaza_assassin_por_debajo_del_nivel_3(), test_apply_class_equivale_a_apply_inquisitive(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_apply_class_equivale_a_apply_scout(), _registrar_subclase_falsa() (+14 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.19
Nodes (9): AtaqueSustituido, Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+1 more)

### Community 49 - "saving_throw"
Cohesion: 0.08
Nodes (35): _log_target(), legendary_resistance(), save_modifiers(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria(), _evasion_de() (+27 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.28
Nodes (12): _d20_fijo(), _explota(), _monstruo(), _preparar(), test_con_candidatos_el_pick_incluye_sin_cobertura(), _pick(), test_misdirection_no_se_aplica_a_salvaciones(), test_picaro_base_y_subclases_ya_hechas_no_redirigen() (+4 more)

### Community 53 - "test_beast.py"
Cohesion: 0.15
Nodes (41): _beast(), _en_furia(), _forma(), _pj_con_cola(), test_al_terminar_la_furia_quita_forma_y_arma(), test_alma_bestial_flag_magical_existe(), test_antes_del_nivel_3_no_hay_forma(), test_aplica_crea_armas_y_accion_de_atacar() (+33 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "dnd_sim/__init__.py"
Cohesion: 0.03
Nodes (60): ability_mod(), d20(), roll_d20(), RollMode, _clean(), normalize_skill(), skill_ability(), CombatantType (+52 more)

### Community 59 - "test_champion.py"
Cohesion: 0.08
Nodes (40): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion(), test_con_muy_baja_heroic_rally_da_cero_y_no_cura() (+32 more)

### Community 60 - "pathlib"
Cohesion: 0.08
Nodes (23): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+15 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.20
Nodes (14): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+6 more)

### Community 63 - "MultiattackAction"
Cohesion: 0.10
Nodes (8): load_class_spell_list(), MultiattackAction, Eldritch Knight (PHB 2024), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MastermindFeatures"
Cohesion: 0.09
Nodes (3): MastermindFeatures, MasterOfTacticsAction, Misdirection (13)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.09
Nodes (33): _accion_storm(), _fuego(), _pick(), _parchea_fuego(), _piedra(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_fire_rune_al_fallar_la_salvacion_restringe_con_dano_extra(), test_fire_rune_dania_2d6_al_inicio_del_turno_del_objetivo() (+25 more)

### Community 66 - "StormHeraldFeatures"
Cohesion: 0.09
Nodes (8): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormAuraAction, StormHeraldFeatures

### Community 67 - "ctx_runas"
Cohesion: 0.12
Nodes (22): GiantsMightAction, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo(), test_en_pruebas_de_habilidad_se_pasa_la_caracteristica_efectiva(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno() (+14 more)

### Community 68 - "apply_condition"
Cohesion: 0.06
Nodes (22): _cd_ataque(), apply_condition(), _as_condition(), _condicion_bloqueada(), ConditionAction, ConditionInstance, _contar(), _dano_de_envenom() (+14 more)

### Community 69 - "test_death.py"
Cohesion: 0.19
Nodes (15): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+7 more)

### Community 70 - "legendary_parser.py"
Cohesion: 0.08
Nodes (15): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+7 more)

### Community 71 - "apply_samurai"
Cohesion: 0.07
Nodes (16): fighting_spirit_temp_hp(), fighting_spirit_uses(), apply_samurai(), SamuraiFeatures, Samurai (XGE), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres() (+8 more)

### Community 72 - "apply_fighter"
Cohesion: 0.07
Nodes (36): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+28 more)

### Community 73 - "attack_roll"
Cohesion: 0.09
Nodes (30): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio() (+22 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (84): maneuvers_known_count(), roll_initiative(), apply_battle_master(), _accion_feinting(), _atacado(), _atacado_dos_enemigos(), _atacado_fijo(), _bm() (+76 more)

### Community 75 - "encounter.py"
Cohesion: 0.10
Nodes (17): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+9 more)

### Community 76 - "test_giant.py"
Cohesion: 0.10
Nodes (22): apply_giant(), MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_crushing_throw_no_se_paga_si_el_ataque_falla() (+14 more)

### Community 77 - ".dano_ojo_debilidad"
Cohesion: 0.22
Nodes (6): DUDAS DE REGLA, Escenario dorado, Eye for Weakness (17), Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Unerring Eye (13)

### Community 79 - "run_combat"
Cohesion: 0.18
Nodes (19): run_combat(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso() (+11 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 82 - "condition_parser.py"
Cohesion: 0.11
Nodes (13): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+5 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.06
Nodes (56): has_escape_text(), parse_escape(), _skills_for(), ability_check(), attempt_escapes(), EscapeCheck, _EspiaPrueba, test_el_bonificador_de_la_consulta_se_suma_a_la_prueba() (+48 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.16
Nodes (23): PanacheAction, _marcar(), _preparar(), _stub_check(), _check(), test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler(), test_panache_empate_falla_por_la_cd_del_otro_mas_uno(), test_panache_es_una_accion_principal_al_nivel_9() (+15 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 88 - "test_soulknife_homing.py"
Cohesion: 0.28
Nodes (12): hoja_psiquica(), _decidir(), _preparar(), test_homing_strikes_no_se_ofrece_antes_del_nivel_9(), test_homing_strikes_no_se_ofrece_con_un_1_natural(), test_homing_strikes_no_se_ofrece_si_ya_impacto(), test_homing_strikes_no_se_ofrece_sin_dados(), test_homing_strikes_que_impacta_gasta_un_dado() (+4 more)

### Community 89 - "Attack"
Cohesion: 0.11
Nodes (30): D20Result, Attack, fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado(), test_commanders_strike_el_dueño_nunca_es_el_aliado_elegido(), test_commanders_strike_sustituye_el_ataque_y_el_aliado_gasta_su_reaccion() (+22 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "ActionUsage"
Cohesion: 0.09
Nodes (25): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+17 more)

### Community 92 - "_con_estilo"
Cohesion: 0.22
Nodes (15): _con_estilo(), _enemigo(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb(), test_interception_sin_rng_no_actúa() (+7 more)

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.08
Nodes (32): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, apply_damage_modifiers() (+24 more)

### Community 95 - "barbarian/subclasses/__init__.py"
Cohesion: 0.06
Nodes (15): NaturalWeapon, apply_wild_magic(), _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores() (+7 more)

### Community 96 - "stub_salvacion"
Cohesion: 0.06
Nodes (67): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+59 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.11
Nodes (20): apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10() (+12 more)

### Community 99 - "loader.py"
Cohesion: 0.09
Nodes (25): parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _norm_name(), _parse_attack_actions(), _parse_condition_action() (+17 more)

### Community 100 - "dorado.py"
Cohesion: 0.12
Nodes (15): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), 7. Cierre (checklist), Receta para añadir una subclase del Rogue, calcular() (+7 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "conditions.py"
Cohesion: 0.06
Nodes (11): __dir__(), __getattr__(), roll_dice(), DamageType, parse_damage_type(), log_line(), AttackEntry, CombatAction (+3 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.15
Nodes (25): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+17 more)

### Community 104 - "consumir_marcas"
Cohesion: 0.20
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 105 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 106 - "inflict_damage"
Cohesion: 0.11
Nodes (12): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _avisar_muerte(), _hooks(), inflict_damage(), _mark_dead_if_down(), _liberar_turno_extra(), _mitigacion_de_otros() (+4 more)

### Community 107 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 108 - "multiattack_parser.py"
Cohesion: 0.10
Nodes (10): doblar_dados(), _apply_enlarged_damage(), _extract_multiattack_alternatives(), _parse_monster_attacks(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 109 - "_invocada"
Cohesion: 0.18
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "AttackAction"
Cohesion: 0.12
Nodes (10): _check_fields(), _construir(), _error(), load_lair(), _build_legendary(), AttackAction, SaveAction, AreaSaveAction (+2 more)

### Community 113 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.31
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 114 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 115 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (20): barbaro(), _espada_fija(), furia(), furia_con_entorno(), ejecutar(), ejecutar(), _hacha(), pj_guerrero_sin_armas() (+12 more)

### Community 116 - "hooks"
Cohesion: 0.07
Nodes (22): Paquetes con fachada, _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_de_asesino(), _dano_extra_de_arma() (+14 more)

### Community 117 - "Condition"
Cohesion: 0.11
Nodes (42): Condition, attack_modifiers(), pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro() (+34 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.22
Nodes (17): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno(), test_el_psionic_strike_gasta_un_solo_dado_por_turno() (+9 more)

### Community 119 - "_monstruo"
Cohesion: 0.15
Nodes (19): WeaponAttackAction, _espiar_attack_roll(), spy(), _monstruo(), _pj_con_garras(), _pj_fiereza(), simular(), test_fiereza_cd_y_uso_por_impacto() (+11 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (82): Monster, apply_arcane_archer(), CurvingShotAction, 8. Trampas de tests, _arco(), _arquero(), _curving(), _disparo() (+74 more)

### Community 121 - "rogue/__init__.py"
Cohesion: 0.03
Nodes (27): apply_assassin(), AssassinFeatures, apply_inquisitive(), InquisitiveFeatures, InsightfulFightingAction, PhantomFeatures, ScoutFeatures, Alta (+19 more)

### Community 122 - "test_assassin_primera_ronda.py"
Cohesion: 0.29
Nodes (14): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+6 more)

### Community 123 - "Regeneration"
Cohesion: 0.11
Nodes (5): _es_radiante(), _guardar_salvacion(), Regeneration, Relentless, UndeadFortitude

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (23): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error() (+15 more)

### Community 125 - "ActionType"
Cohesion: 0.12
Nodes (11): ActionType, TurnResources, SpellAction, SpellFixedDamageAction, apply_concentration(), _tiene_estado(), _contexto_de_reaccion(), trigger_reaction() (+3 more)

### Community 126 - "_RngSi"
Cohesion: 0.11
Nodes (19): test_decision_de_impacto_no_gasta_el_uso_hasta_impactar(), test_piercing_gasta_el_uso_al_sustituir(), test_todas_las_opciones_del_pool_son_elegibles(), _ejecuta(), test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_efectos_sin_implementacion_no_alteran_el_combate(), test_el_dano_de_la_maniobra_se_suma_una_sola_vez(), test_goading_attack_marca_al_objetivo_si_falla_la_salvacion() (+11 more)

### Community 127 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_relentless.py"
Cohesion: 0.23
Nodes (12): _prueba(), _sal(), pj(), _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos() (+4 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - ".alive"
Cohesion: 0.08
Nodes (11): _objetivo_enganche(), valid_targets(), actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), _sustituir_ataque_por_hechizo() (+3 more)

### Community 132 - "Any"
Cohesion: 0.13
Nodes (3): _en_60_pies(), _es_aliado(), _furia_de()

### Community 133 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 135 - "rules/classes/__init__.py"
Cohesion: 0.07
Nodes (13): champion_crit_threshold(), heroic_rally_amount(), ActionSurgeAction, SecondWindAction, apply_champion(), ChampionFeatures, PsiWarriorFeatures, test_apply_champion_sin_clase_guerrero_da_value_error() (+5 more)

### Community 136 - "apply_mastermind"
Cohesion: 0.11
Nodes (32): normalize_tool(), apply_mastermind(), Master of Intrigue (3), test_apply_assassin_anade_las_herramientas_con_competencia(), _nombres_acciones(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro() (+24 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "test_world_tree.py"
Cohesion: 0.06
Nodes (35): _aliados_heridos(), apply_world_tree(), _en_10_pies(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia() (+27 more)

### Community 140 - "rogue.py"
Cohesion: 0.07
Nodes (22): assassinate_extra_damage(), _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), sneak_attack_dice() (+14 more)

### Community 141 - "apply_cavalier"
Cohesion: 0.12
Nodes (14): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier() (+6 more)

### Community 143 - "test_traits.py"
Cohesion: 0.17
Nodes (21): pj_guerrero_sin_arma(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo(), test_blood_frenzy_actua_durante_el_combate_completo() (+13 more)

### Community 144 - "SoulknifeFeatures"
Cohesion: 0.08
Nodes (17): _es_hoja_psiquica(), PsychicVeilAction, SoulknifeFeatures, Psychic Veil (13), _accion(), _preparar(), test_apply_class_soulknife_anade_velo_psiquico(), test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate() (+9 more)

### Community 145 - "ctx_fighter"
Cohesion: 0.22
Nodes (15): second_wind_uses(), _mods(), _objetivo(), _second_wind(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13() (+7 more)

### Community 146 - "Trait"
Cohesion: 0.03
Nodes (16): Trait, DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces() (+8 more)

### Community 147 - "Soulknife (Pícaro, PHB 2024)"
Cohesion: 0.18
Nodes (10): Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3), Rasgos (+2 more)

### Community 148 - "_de"
Cohesion: 0.13
Nodes (5): _contexto(), _de(), FeintingAttackAction, GhostWalkAction, Ghost Walk (13)

### Community 150 - "test_superior_invisibility.py"
Cohesion: 0.27
Nodes (10): remove_invisibility_on_action(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible() (+2 more)

### Community 152 - "build_spell_actions"
Cohesion: 0.18
Nodes (12): build_spell_actions(), parse_spellcasting(), _desde_fixture(), _monstruo_lanzador(), test_el_lanzador_se_lee_de_los_actions(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_la_reaccion_gasta_su_uso_propio() (+4 more)

### Community 153 - "CunningHideAction"
Cohesion: 0.22
Nodes (3): CunningHideAction, SteadyAimAction, _rasgo()

### Community 154 - "caster.py"
Cohesion: 0.13
Nodes (7): SpellcastingDef, aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, Hechizos de PJ (PHB 2024), test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 155 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 156 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: pendientes reales, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 160 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 162 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 165 - "trait_parser.py"
Cohesion: 0.25
Nodes (3): _declara_uso(), _entradas(), _usage()

### Community 168 - ".ataque_de_oportunidad"
Cohesion: 0.33
Nodes (4): _oportunidad_contra_bando(), Cavalier (XGE), O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS

### Community 170 - "ConditionEffect"
Cohesion: 0.29
Nodes (4): ConditionEffect, spy(), test_los_riders_de_ataque_pasan_magical(), test_una_condicion_sin_salvacion_ni_escape_lanza_value_error()

### Community 171 - "debe_usar_utilitaria"
Cohesion: 0.29
Nodes (4): _condiciones(), debe_usar_utilitaria(), test_p_medio_usa_utilitaria_a_la_frecuencia_configurada(), test_p_uno_siempre_decide_sin_consumir_rng()

### Community 172 - "Mastermind (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.29
Nodes (6): DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos, Soul of Deceit (17)

### Community 173 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 176 - "classes/base.py"
Cohesion: 0.12
Nodes (15): ClassDef, normalize_class_name(), _params_de(), register_class(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada() (+7 more)

## Knowledge Gaps
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `pick`, `test_berserker.py`, `_ctx`, `RuneKnightFeatures`, `BattleMasterFeatures`, `RogueFeatures`, `test_spells.py`, `test_lair.py`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_samurai.py`, `RngMax`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `_ataque_carga`, `test_conditions.py`, `_mon`, `ArcaneArcherFeatures`, `_pj`, `test_parry.py`, `.can_act`, `test_swashbuckler_rakish.py`, `saving_throw`, `BarbarianFeatures`, `test_beast.py`, `dnd_sim/__init__.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `StormHeraldFeatures`, `ctx_runas`, `apply_condition`, `legendary_parser.py`, `apply_samurai`, `attack_roll`, `test_battle_master.py`, `test_giant.py`, `condition_parser.py`, `GiantFeatures`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `test_phantom_ghost_walk.py`, `PlayerCharacter`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `loader.py`, `conditions.py`, `test_mastery.py`, `consumir_marcas`, `hooks`, `psionic_dice_count`, `Monster`, `rogue/__init__.py`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `ActionType`, `_RngSi`, `test_pack_tactics.py`, `Combatant`, `rules/classes/__init__.py`, `test_world_tree.py`, `BerserkerFeatures`, `test_traits.py`, `SoulknifeFeatures`, `Trait`, `test_superior_invisibility.py`, `ConditionTracker`, `CunningHideAction`, `CavalierFeatures`, `ConditionEffect`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `ARCHITECTURE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_relentless.py`, `test_berserker.py`, `_ctx`, `test_ancestral_guardian.py`, `rules/classes/__init__.py`, `test_spells.py`, `test_lair.py`, `test_world_tree.py`, `apply_rune_knight`, `apply_cavalier`, `test_legendary.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `ctx_fighter`, `test_samurai.py`, `test_wild_magic.py`, `AttackRange`, `test_utility.py`, `test_superior_invisibility.py`, `apply_barbarian`, `test_magical.py`, `load_monster`, `build_spell_actions`, `test_cavalier.py`, `SaveDamage`, `test_attach.py`, `fighter.py`, `pj_picaro`, `_trait`, `test_conditions.py`, `_mon`, `_revienta`, `ConditionEffect`, `_commanda`, `test_parry.py`, `.can_act`, `apply_class`, `AtaqueSustituido`, `saving_throw`, `test_call_the_hunt_ordern_de_rng_forma_luego_aliados`, `test_beast.py`, `test_extra_damage.py`, `dnd_sim/__init__.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `ctx_runas`, `apply_condition`, `test_death.py`, `apply_samurai`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `encounter.py`, `test_giant.py`, `run_combat`, `random`, `test_traits.py`, `test_checks_escapes.py`, `test_backgrounds.py`, `PsiBulwarkAction`, `Attack`, `_con_estilo`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `apply_eldritch_knight`, `_invocada`, `test_azer.py`, `helpers/__init__.py`, `Condition`, `_monstruo`, `Monster`, `rogue/__init__.py`, `ActionType`, `test_pack_tactics.py`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.038569424964936885 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `ARCHITECTURE.md`, `_ctx`, `apply_soulknife`, `test_spells.py`, `test_lair.py`, `test_utility.py`, `test_legendary.py`, `SpellSlots`, `test_eldritch_knight.py`, `test_battlerager.py`, `test_samurai.py`, `RngMax`, `apply_phantom`, `apply_barbarian`, `test_magical.py`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `SaveDamage`, `pj_picaro`, `_ataque_carga`, `_trait`, `test_conditions.py`, `_mon`, `test_scout_sudden_strike.py`, `_revienta`, `_pj`, `_commanda`, `test_parry.py`, `.can_act`, `test_swashbuckler_rakish.py`, `AtaqueSustituido`, `saving_throw`, `test_mastermind_misdirection.py`, `test_beast.py`, `dnd_sim/__init__.py`, `test_champion.py`, `test_rune_knight.py`, `ctx_runas`, `apply_condition`, `test_death.py`, `apply_samurai`, `apply_fighter`, `attack_roll`, `test_battle_master.py`, `run_combat`, `test_checks_escapes.py`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `test_soulknife_homing.py`, `Attack`, `test_phantom_ghost_walk.py`, `test_scout_ambush_master.py`, `PlayerCharacter`, `stub_salvacion`, `test_psi_warrior.py`, `loader.py`, `test_undead_fortitude.py`, `conditions.py`, `test_mastery.py`, `consumir_marcas`, `_invocada`, `test_inquisitive_eye_for_weakness.py`, `test_azer.py`, `helpers/__init__.py`, `Condition`, `psionic_dice_count`, `_monstruo`, `test_assassin_primera_ronda.py`, `test_hechizos_pj.py`, `_RngSi`, `test_phantom_deaths_friend.py`, `test_relentless.py`, `Combatant`, `apply_mastermind`, `test_traits.py`, `SoulknifeFeatures`, `test_superior_invisibility.py`, `build_spell_actions`, `_especial`, `ConditionEffect`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
# Graph Report - DnDBalancer  (2026-12-02)

## Corpus Check
- 335 files · ~295,095 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 5502 nodes · 20762 edges · 159 communities (136 shown, 23 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 3170 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1c06f5ea`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- roll_d20
- PhantomFeatures
- test_berserker.py
- condition_parser.py
- ArcaneArcherFeatures
- Puntos de extensión de dnd_sim
- test_ancestral_guardian.py
- RogueFeatures
- ZealotFeatures
- test_spells.py
- test_lair.py
- RuneKnightFeatures
- test_utility.py
- test_legendary.py
- test_hechizos_pj.py
- test_eldritch_knight.py
- TODO — DnDBalancer / dnd_sim
- pick
- test_samurai.py
- attack_roll
- test_zealot.py
- RngMax
- Combatant
- apply_barbarian
- ctx_runas
- load_monster
- test_attach.py
- test_cavalier.py
- IntimidatingPresenceAction
- spell_parser.py
- fighter.py
- pj_picaro
- BeastFeatures
- main.py
- _ctx
- puntos.py
- _mon
- attack_modifiers
- InquisitiveFeatures
- test_scout_sudden_strike.py
- test_mastery.py
- _revienta
- parse_usage
- encounter.py
- test_parry.py
- TelekineticMasterAction
- Trait
- apply_phantom
- test_devious_strikes.py
- test_magic_resistance.py
- BarbarianFeatures
- dorado_datos.py
- test_mastermind_misdirection.py
- test_beast.py
- test_extra_damage.py
- test_skills.py
- test_champion.py
- pathlib
- test_races.py
- test_loader_actions.py
- load_class_spell_list
- MastermindFeatures
- test_rune_knight.py
- test_area.py
- legendary.py
- test_multiattack.py
- test_death.py
- apply_damage_modifiers
- test_storm_herald.py
- _fighter
- helpers/__init__.py
- test_battle_master.py
- argparse
- apply_assassin
- test_inquisitive_eye_for_weakness.py
- combat/attack.py
- normalize_skill
- PsiBulwarkAction
- loader.py
- test_backgrounds.py
- apply_mastermind
- test_checks_escapes.py
- test_pack_tactics.py
- AttackAction
- AncestralGuardianFeatures
- json
- _pj
- test_phantom_ghost_walk.py
- DamageType
- Psi Warrior (PHB 2024)
- test_scout_ambush_master.py
- run_combat
- WildMagicFeatures
- test_assassin_death_strike.py
- traits/__init__.py
- dnd_sim/__init__.py
- legendary_parser.py
- test_psi_warrior.py
- test_undead_fortitude.py
- inflict_damage
- _trait
- SpellSlots
- ScoutFeatures
- Attack
- attack_damage.py
- psionic_dice_count
- test_wild_magic.py
- DnD Sim
- aplicar_lanzamiento
- random
- WildHeartFeatures
- _de
- test_martial_advantage.py
- hooks
- roll_modifiers.py
- apply_eldritch_knight
- test_assassin_primera_ronda.py
- Monster
- ActionUsage
- warnings
- Condition
- PJSpellAction
- verificar.py
- test_azer.py
- GiantFeatures
- test_phantom_deaths_friend.py
- test_superior_invisibility.py
- AGENTS.md — DnDBalancer / dnd_sim
- ActionType
- MultiattackAction
- apply_psi_warrior
- capas.py
- _RngSi
- apply_fighter
- test_arquitectura.py
- StormHeraldFeatures
- apply_class
- Scout (Pícaro, Xanathar's Guide to Everything)
- normalize_ability
- test_traits.py
- _RngBajo
- test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- dorado.py
- .alive
- rune_uses
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- _parse_monster_attacks
- ctx_recursos
- furia_de
- __dir__
- __getattr__
- README.md

## God Nodes (most connected - your core abstractions)
1. `_pj()` - 798 edges
2. `_ctx()` - 434 edges
3. `Monster` - 274 edges
4. `Condition` - 273 edges
5. `Attack` - 262 edges
6. `attack_roll()` - 224 edges
7. `apply_condition()` - 222 edges
8. `AttackRange` - 204 edges
9. `pick()` - 176 edges
10. `apply_fighter()` - 167 edges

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

## Communities (159 total, 23 thin omitted)

### Community 2 - "test_berserker.py"
Cohesion: 0.10
Nodes (35): _golpe_sin_armas(), _berserker(), _furia_lista(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara(), test_frenzy_critico_duplica_dados(), test_frenzy_no_paga_en_nivel_minimo_de_subclase(), test_frenzy_no_paga_fuera_de_su_turno_ni_en_reacciones() (+27 more)

### Community 3 - "condition_parser.py"
Cohesion: 0.11
Nodes (14): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), parse_condition_effects() (+6 more)

### Community 4 - "ArcaneArcherFeatures"
Cohesion: 0.07
Nodes (13): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos(), AtaqueSustituido, Arcane Archer (XGE), _trait(), _blanco() (+5 more)

### Community 5 - "Puntos de extensión de dnd_sim"
Cohesion: 0.09
Nodes (5): Attach, BattleMasterFeatures, PackTactics, Battle Master (PHB 2024), Puntos de extensión de dnd_sim

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.17
Nodes (23): _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+15 more)

### Community 7 - "RogueFeatures"
Cohesion: 0.05
Nodes (11): sneak_attack_dice(), CunningHideAction, SteadyAimAction, _dano_ojo_debilidad(), _es_arma_apta(), _marca_permite_sneak(), _rasgo(), RogueFeatures (+3 more)

### Community 8 - "ZealotFeatures"
Cohesion: 0.09
Nodes (6): apply_zealot(), _es_aliado(), _reserva_dados(), ZealotFeatures, ZealousPresenceAction, test_apply_anade_trait_y_dos_acciones_bonus()

### Community 9 - "test_spells.py"
Cohesion: 0.09
Nodes (60): build_spell_actions(), parse_spell(), parse_spellcasting(), spell_action(), apply_concentration(), pj_guerrero100(), test_un_lanzador_carga_el_hechizo_con_su_uso_propio(), _spell_data() (+52 more)

### Community 10 - "test_lair.py"
Cohesion: 0.07
Nodes (37): load_lair(), lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, ctx_combat_quieto(), pj_lair(), _dragon() (+29 more)

### Community 12 - "test_utility.py"
Cohesion: 0.09
Nodes (25): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), _orden_tamano(), test_giant_stature_amplia_el_limite_de_agarrar() (+17 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.09
Nodes (59): legendary_phase(), LegendaryAction, pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _legendaria() (+51 more)

### Community 14 - "test_hechizos_pj.py"
Cohesion: 0.11
Nodes (28): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+20 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.13
Nodes (38): _ek(), _orco(), _RngEspia, _RngQueExplota, test_ek_lanza_un_hechizo_de_concentracion_y_queda_concentrando(), test_ek_nivel_10_con_sobrecarga_elige_espacio_sup_con_pick(), test_ek_nivel_3_lanza_un_hechizo_de_nivel_1_en_combate_y_gasta_un_espacio(), policy() (+30 more)

### Community 16 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.18
Nodes (10): DUDAS DE REGLA, Fighter: cómo añadir una subclase, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS, Pícaro: pendientes reales, Rutina sugerida al abrir sesión, SIGUIENTE (+2 more)

### Community 17 - "pick"
Cohesion: 0.05
Nodes (15): pick(), sample(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado() (+7 more)

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (44): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+36 more)

### Community 19 - "attack_roll"
Cohesion: 0.09
Nodes (30): attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick(), _parchea_nube(), test_cloud_rune_con_pick_no_no_redirige(), test_cloud_rune_conserva_el_critico_sobre_el_nuevo_objetivo() (+22 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.05
Nodes (75): WarriorHealAction, SaveResult, _accion(), _decision(), espia(), _espiar_divine(), _fallos(), _forma() (+67 more)

### Community 21 - "RngMax"
Cohesion: 0.09
Nodes (35): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+27 more)

### Community 22 - "Combatant"
Cohesion: 0.09
Nodes (9): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, Combatant (+1 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (64): _clamp(), extra_attacks_for(), rage_uses(), apply_barbarian(), apply_beast(), _habilitar_armas_naturales(), SaveModifiers, _resultado() (+56 more)

### Community 24 - "ctx_runas"
Cohesion: 0.08
Nodes (28): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+20 more)

### Community 25 - "load_monster"
Cohesion: 0.09
Nodes (25): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+17 more)

### Community 26 - "test_attach.py"
Cohesion: 0.15
Nodes (29): desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar(), _cloaker() (+21 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.04
Nodes (92): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+84 more)

### Community 28 - "IntimidatingPresenceAction"
Cohesion: 0.19
Nodes (11): RageAction, apply_berserker(), IntimidatingPresenceAction, _presencia_ctx(), test_presencia_afecta_a_un_numero_aleatorio_de_enemigos(), test_presencia_requiere_nivel_14(), test_presencia_sin_usos_no_esta_disponible(), test_presencia_uso_adicional_gasta_un_uso_de_furia() (+3 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.07
Nodes (28): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+20 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (32): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), fighter_extra_attacks_for(), fighting_spirit_temp_hp() (+24 more)

### Community 31 - "pj_picaro"
Cohesion: 0.08
Nodes (55): apply_rogue(), apply_scout(), CheckModifiers, _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(), test_hide_no_aplica_invisible_si_falla_la_prueba(), test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible() (+47 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "_ctx"
Cohesion: 0.07
Nodes (73): Abilities, apply_condition(), end_turn(), resolve_attack_range(), _ctx(), _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune() (+65 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.12
Nodes (36): test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), fijo(), test_la_misma_semilla_elige_el_mismo_elemental(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_requiere_clase_barbara() (+28 more)

### Community 37 - "attack_modifiers"
Cohesion: 0.29
Nodes (15): attack_modifiers(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz(), test_help_no_se_ofrece_sin_enemigo_vivo() (+7 more)

### Community 38 - "InquisitiveFeatures"
Cohesion: 0.07
Nodes (3): InquisitiveFeatures, InsightfulFightingAction, Insightful Fighting (3)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.11
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery(), _arma() (+20 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "parse_usage"
Cohesion: 0.13
Nodes (13): _resistencia_legendaria(), _norm_name(), _parse_attack_actions(), _parse_condition_action(), _parse_condition_attack(), _parse_save_action(), _parse_state_action(), _declara_uso() (+5 more)

### Community 43 - "encounter.py"
Cohesion: 0.09
Nodes (18): combat_finished(), living_teams(), _avisar_ganchos_de_turno(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar(), _pasada() (+10 more)

### Community 44 - "test_parry.py"
Cohesion: 0.30
Nodes (19): pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador(), test_el_gladiador_carga_su_parry_desde_las_reacciones() (+11 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.12
Nodes (17): _armas_de(), _telekinetic_master_vigente(), TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional() (+9 more)

### Community 46 - "Trait"
Cohesion: 0.03
Nodes (8): Paquetes con fachada, _en_5_pies(), _en_60_pies(), _cobertura(), _en_5_pies(), _es_aliado(), FighterFeatures, Trait

### Community 47 - "apply_phantom"
Cohesion: 0.05
Nodes (41): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), _proficiency_bonus(), rogue_weapon_mastery_count(), stroke_of_luck_uses(), superior_mobility_bonus() (+33 more)

### Community 48 - "test_devious_strikes.py"
Cohesion: 0.20
Nodes (13): _opciones(), _preparar(), test_daze_limita_el_siguiente_turno_del_objetivo(), test_daze_no_limita_si_supera_la_salvacion(), test_devious_strikes_solo_desde_nivel_14(), test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(), test_golpe_de_suerte_en_prueba_de_caracteristica(), test_golpe_de_suerte_en_salvacion() (+5 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.09
Nodes (31): ConditionAction, save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data() (+23 more)

### Community 50 - "BarbarianFeatures"
Cohesion: 0.10
Nodes (5): BarbarianFeatures, ExtendRageAction, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 51 - "dorado_datos.py"
Cohesion: 0.24
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_mastermind_misdirection.py"
Cohesion: 0.09
Nodes (30): apply_inquisitive(), Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Rasgos, Steady Eye (9), Unerring Eye (13) (+22 more)

### Community 53 - "test_beast.py"
Cohesion: 0.07
Nodes (88): WeaponAttackAction, AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus() (+80 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "test_skills.py"
Cohesion: 0.06
Nodes (31): parse_escape(), _skills_for(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods(), skill_bonus() (+23 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (44): _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+36 more)

### Community 60 - "pathlib"
Cohesion: 0.17
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), _collected_tests(), _line_count() (+3 more)

### Community 61 - "test_races.py"
Cohesion: 0.08
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 62 - "test_loader_actions.py"
Cohesion: 0.26
Nodes (14): _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga(), test_ataque_con_usage_conserva_el_actionusage() (+6 more)

### Community 63 - "load_class_spell_list"
Cohesion: 0.18
Nodes (4): load_class_spell_list(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 64 - "MastermindFeatures"
Cohesion: 0.06
Nodes (14): MastermindFeatures, MasterOfTacticsAction, aliados_capaces(), _condicion_posicional(), Master of Tactics (3), Misdirection (13), 1. Entorno, 2. Reglas de trabajo (+6 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.08
Nodes (42): _accion_storm(), _fuego(), _invocada(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado() (+34 more)

### Community 66 - "test_area.py"
Cohesion: 0.23
Nodes (21): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+13 more)

### Community 67 - "legendary.py"
Cohesion: 0.12
Nodes (10): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto() (+2 more)

### Community 68 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 69 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 70 - "apply_damage_modifiers"
Cohesion: 0.16
Nodes (8): apply_damage_modifiers(), _is_petrified(), Assassin / Asesino (Pícaro, PHB 2024), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_orden_inmunidad_resistencia_vulnerabilidad_con_nonmagical(), test_resistencia_a_bps_del_ghost_aplica_tambien_al_dano_magico(), test_tipos_fuera_de_bps_no_usan_los_conjuntos_nonmagical()

### Community 71 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (33): _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+25 more)

### Community 72 - "_fighter"
Cohesion: 0.10
Nodes (30): second_wind_uses(), _fighter(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1(), test_action_surge_usos_por_nivel_son_1_y_2(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno() (+22 more)

### Community 73 - "helpers/__init__.py"
Cohesion: 0.21
Nodes (20): _efecto(), _enemigo(), test_elusive_descarta_la_ventaja_contra_el_picaro(), test_elusive_mantiene_la_desventaja(), test_elusive_no_aplica_antes_del_nivel_18(), test_elusive_no_aplica_incapacitado(), test_evasion_exito_anula_el_dano(), test_evasion_fallo_deja_la_mitad_del_dano() (+12 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.04
Nodes (107): maneuvers_known_count(), roll_initiative(), apply_battle_master(), consumir_marcas(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+99 more)

### Community 75 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 76 - "apply_assassin"
Cohesion: 0.08
Nodes (19): d20(), apply_assassin(), AssassinFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9(), _con_assassin() (+11 more)

### Community 77 - "test_inquisitive_eye_for_weakness.py"
Cohesion: 0.35
Nodes (10): _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite(), test_eye_for_weakness_se_duplica_en_critico() (+2 more)

### Community 78 - "combat/attack.py"
Cohesion: 0.08
Nodes (17): _actualizar_distancia(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _efectos_tras_tirada(), _trigger_after_attack_roll() (+9 more)

### Community 79 - "normalize_skill"
Cohesion: 0.13
Nodes (6): _clean(), normalize_skill(), skill_ability(), CombatantType, _elegir_expertise(), _validar_habilidades()

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (15): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate() (+7 more)

### Community 81 - "loader.py"
Cohesion: 0.10
Nodes (16): is_area_action(), parse_attach_effects(), parse_range_type(), _por_datos(), _damage_type(), _extra_damage(), _parse_regular_attack(), _save_riders() (+8 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.13
Nodes (16): Background, _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones() (+8 more)

### Community 83 - "apply_mastermind"
Cohesion: 0.12
Nodes (23): normalize_tool(), apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3), Mastermind (Pícaro, Xanathar's Guide to Everything) (+15 more)

### Community 84 - "test_checks_escapes.py"
Cohesion: 0.07
Nodes (64): has_escape_text(), ability_check(), attempt_escapes(), EscapeCheck, begin_turn(), ctx_5(), _espada_fija(), pj_guerrero500() (+56 more)

### Community 85 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 86 - "AttackAction"
Cohesion: 0.09
Nodes (13): _check_fields(), _construir(), _error(), _apply_condition_riders(), AttackAction, SaveAction, AreaSaveAction, _log_target() (+5 more)

### Community 88 - "json"
Cohesion: 0.14
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 89 - "_pj"
Cohesion: 0.06
Nodes (48): ability_check_bonus(), test_combatant_reset_restaura_el_tamano_tras_giant_stature(), test_demiurgic_colossus_pasa_a_huge_en_furia(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia(), test_elemental_cleaver_restaura_el_arma_al_terminar_la_furia(), test_giant_stature_devuelve_el_tamano_al_terminar_la_furia(), test_giant_stature_hace_grande_al_barbaro_en_furia(), _elige_candidato() (+40 more)

### Community 90 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 91 - "DamageType"
Cohesion: 0.12
Nodes (13): DamageType, RuneInvokeAction, apply_rune_knight(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_karg_runas_invalido_da_error() (+5 more)

### Community 92 - "Psi Warrior (PHB 2024)"
Cohesion: 0.25
Nodes (5): psionic_die_sides(), CombatState, Psi Warrior (PHB 2024), test_la_marca_de_enfeebling_mitiga_por_ronda(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel()

### Community 93 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 94 - "run_combat"
Cohesion: 0.07
Nodes (42): run_combat(), _summarize_damage(), _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate() (+34 more)

### Community 96 - "test_assassin_death_strike.py"
Cohesion: 0.10
Nodes (38): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+30 more)

### Community 97 - "traits/__init__.py"
Cohesion: 0.04
Nodes (13): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), MartialAdvantage, SuperiorInvisibility (+5 more)

### Community 98 - "dnd_sim/__init__.py"
Cohesion: 0.05
Nodes (30): apply_ancestral_guardian(), apply_battlerager(), BattleragerFeatures, SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_giant(), MightyImpelAction (+22 more)

### Community 99 - "legendary_parser.py"
Cohesion: 0.09
Nodes (11): _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _motivo_omision(), _nombres_candidatas(), parse_legendary(), _por_referencia() (+3 more)

### Community 100 - "test_psi_warrior.py"
Cohesion: 0.15
Nodes (14): _guardado(), _psi(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga() (+6 more)

### Community 101 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 102 - "inflict_damage"
Cohesion: 0.03
Nodes (52): roll_dice(), parse_damage_type(), log_line(), proficiency_bonus(), _objetivo_enganche(), valid_targets(), _bolstering(), _cd() (+44 more)

### Community 103 - "_trait"
Cohesion: 0.25
Nodes (21): _con_estilo(), _enemigo(), _mods(), test_apply_class_reenvía_el_estilo_de_combate(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13(), test_ataques_estudiados_solo_da_ventaja_en_el_siguiente_ataque(), test_interception_con_un_aliado_no_baja_de_cero_el_daño() (+13 more)

### Community 104 - "SpellSlots"
Cohesion: 0.14
Nodes (21): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador() (+13 more)

### Community 106 - "Attack"
Cohesion: 0.06
Nodes (60): D20Result, RollMode, AttackRange, Attack, _nuevo_ataque(), test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar() (+52 more)

### Community 107 - "attack_damage.py"
Cohesion: 0.11
Nodes (13): _dano_de_asesino(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), _resolver_dano_y_efectos(), _tag_modificadores(), _wails_from_the_grave(), _efectos_de_impacto(), _reaccion_si_procede() (+5 more)

### Community 108 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 109 - "test_wild_magic.py"
Cohesion: 0.08
Nodes (32): _con_cola(), _con_efecto(), espia(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara(), test_backlash_no_se_usa_sin_reaccion_disponible() (+24 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "aplicar_lanzamiento"
Cohesion: 0.12
Nodes (16): SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _oleada(), _registrar_mago_falso() (+8 more)

### Community 112 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 113 - "WildHeartFeatures"
Cohesion: 0.15
Nodes (3): _con_beneficio(), _hostil(), WildHeartFeatures

### Community 114 - "_de"
Cohesion: 0.08
Nodes (6): _furia_de(), _contexto(), _de(), ActionSurgeAction, SecondWindAction, _rasgo()

### Community 115 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 116 - "hooks"
Cohesion: 0.16
Nodes (9): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo(), _dados_de_ataque(), _piso_dados_rasgos(), _renunciar_ventaja(), daño_base_arma() (+1 more)

### Community 117 - "roll_modifiers.py"
Cohesion: 0.09
Nodes (17): check_modifiers(), _condiciones(), _eludir_ventaja(), evaluar_d20(), _hooks(), _instancias(), _mods_atacante(), _mods_fijos() (+9 more)

### Community 118 - "apply_eldritch_knight"
Cohesion: 0.13
Nodes (16): eldritch_knight_cantrips(), eldritch_knight_prepared(), apply_eldritch_knight(), _lista(), _spell(), test_aplicar_sin_guerrero_o_con_nivel_inferior_a_3_es_error(), test_apply_class_y_apply_eldritch_knight_construyen_el_mismo_lanzador(), test_build_party_carga_la_lista_de_la_plantilla_ek_sin_red() (+8 more)

### Community 119 - "test_assassin_primera_ronda.py"
Cohesion: 0.23
Nodes (16): assassinate_extra_damage(), _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2() (+8 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (77): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+69 more)

### Community 121 - "ActionUsage"
Cohesion: 0.13
Nodes (15): ActionUsage, UsageKind, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion(), test_media_de_turnos_hasta_recargar() (+7 more)

### Community 122 - "warnings"
Cohesion: 0.11
Nodes (10): _build_traits(), _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada() (+2 more)

### Community 123 - "Condition"
Cohesion: 0.11
Nodes (41): Condition, pj_con_espada(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice() (+33 more)

### Community 125 - "verificar.py"
Cohesion: 0.35
Nodes (7): capas_ok(), comprobar(), comprobar_baseline(), contar_tests(), ejecutar(), linea(), main()

### Community 126 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 128 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 129 - "test_superior_invisibility.py"
Cohesion: 0.08
Nodes (31): _entradas(), parse_traits(), _condicion_bloqueada(), _contar(), remove_invisibility_on_action(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad() (+23 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "ActionType"
Cohesion: 0.05
Nodes (29): ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), TurnResources (+21 more)

### Community 132 - "MultiattackAction"
Cohesion: 0.15
Nodes (5): MultiattackAction, _sustituir_ataque_por_hechizo(), modificar_salvacion(), _modificar_tirada(), Eldritch Knight (PHB 2024)

### Community 133 - "apply_psi_warrior"
Cohesion: 0.17
Nodes (5): apply_psi_warrior(), PsiWarriorFeatures, test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 134 - "capas.py"
Cohesion: 0.25
Nodes (5): capa_de(), main(), visit_ImportFrom(), modulo_de(), resolver()

### Community 135 - "_RngSi"
Cohesion: 0.22
Nodes (7): ability_mod(), _check_fallada(), _RngSi, test_tactical_mind_no_gasta_el_uso_si_aun_asi_falla(), test_tactical_mind_sin_ctx_no_actua(), test_tactical_mind_sin_usos_no_actua_y_no_consume_rng(), test_tactical_mind_suma_d10_y_gasta_un_uso_si_la_tirada_final_pasa()

### Community 136 - "apply_fighter"
Cohesion: 0.09
Nodes (32): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _objetivo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 139 - "apply_class"
Cohesion: 0.08
Nodes (35): apply_class(), _params_de(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_giant(), test_apply_class_registra_wild_heart(), test_apply_class_equivalente_a_apply_arcane_archer(), test_arcane_archer_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master() (+27 more)

### Community 141 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.18
Nodes (10): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Sudden Strike (17) (+2 more)

### Community 143 - "test_traits.py"
Cohesion: 0.08
Nodes (31): BloodFrenzy, pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+23 more)

### Community 147 - "dorado.py"
Cohesion: 0.19
Nodes (9): 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main() (+1 more)

### Community 148 - ".alive"
Cohesion: 0.06
Nodes (11): rage_damage(), _armas_melee_de(), BerserkerFeatures, _aliados_heridos(), _en_10_pies(), WorldTreeFeatures, _armas_melee_de(), CavalierFeatures (+3 more)

### Community 149 - "rune_uses"
Cohesion: 0.22
Nodes (4): rune_uses(), test_cloud_rune_el_reset_de_combate_deja_todo_limpio(), test_runas_conocidas_segun_el_nivel(), test_tabla_rune_uses_por_nivel()

### Community 150 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 152 - "_parse_monster_attacks"
Cohesion: 0.29
Nodes (4): doblar_dados(), _apply_enlarged_damage(), _parse_monster_attacks(), test_doblar_dados_duplica_los_dados_y_no_el_bonus()

### Community 154 - "ctx_recursos"
Cohesion: 0.48
Nodes (7): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), ctx_recursos()

### Community 155 - "furia_de"
Cohesion: 0.40
Nodes (6): barbaro(), furia(), furia_con_entorno(), ejecutar(), furia_de(), ejecutar()

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `PhantomFeatures`, `test_superior_invisibility.py`, `condition_parser.py`, `ArcaneArcherFeatures`, `Puntos de extensión de dnd_sim`, `apply_psi_warrior`, `RogueFeatures`, `test_berserker.py`, `test_spells.py`, `StormHeraldFeatures`, `RuneKnightFeatures`, `test_utility.py`, `test_lair.py`, `test_legendary.py`, `test_eldritch_knight.py`, `test_hechizos_pj.py`, `test_traits.py`, `test_samurai.py`, `attack_roll`, `.alive`, `RngMax`, `Combatant`, `ActionType`, `ctx_runas`, `test_attach.py`, `test_cavalier.py`, `IntimidatingPresenceAction`, `spell_parser.py`, `pj_picaro`, `_ctx`, `_mon`, `attack_modifiers`, `InquisitiveFeatures`, `test_mastery.py`, `test_parry.py`, `TelekineticMasterAction`, `test_devious_strikes.py`, `test_magic_resistance.py`, `BarbarianFeatures`, `test_beast.py`, `test_skills.py`, `test_champion.py`, `test_loader_actions.py`, `test_rune_knight.py`, `apply_damage_modifiers`, `test_storm_herald.py`, `helpers/__init__.py`, `test_battle_master.py`, `normalize_skill`, `PsiBulwarkAction`, `loader.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `_pj`, `test_phantom_ghost_walk.py`, `run_combat`, `test_assassin_death_strike.py`, `traits/__init__.py`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `inflict_damage`, `SpellSlots`, `Attack`, `psionic_dice_count`, `WildHeartFeatures`, `hooks`, `roll_modifiers.py`, `test_assassin_primera_ronda.py`, `Monster`, `warnings`, `GiantFeatures`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 790 inferred relationships involving `_pj()` (e.g. with `_danio_al_aliado()` and `test_apply_anade_trait_con_nivel()`) actually correct?**
  _`_pj()` has 790 INFERRED edges - model-reasoned connections that need verification._
- **Should `roll_d20` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `_pj()` connect `_pj` to `test_superior_invisibility.py`, `test_berserker.py`, `ActionType`, `ArcaneArcherFeatures`, `apply_psi_warrior`, `test_ancestral_guardian.py`, `ZealotFeatures`, `apply_fighter`, `test_lair.py`, `apply_class`, `test_utility.py`, `test_legendary.py`, `test_spells.py`, `test_eldritch_knight.py`, `test_traits.py`, `test_samurai.py`, `attack_roll`, `.alive`, `test_zealot.py`, `rune_uses`, `apply_barbarian`, `ctx_runas`, `load_monster`, `test_attach.py`, `test_cavalier.py`, `IntimidatingPresenceAction`, `pj_picaro`, `_ctx`, `_mon`, `_revienta`, `encounter.py`, `test_parry.py`, `TelekineticMasterAction`, `test_magic_resistance.py`, `test_mastermind_misdirection.py`, `test_beast.py`, `test_extra_damage.py`, `test_skills.py`, `test_champion.py`, `test_races.py`, `test_rune_knight.py`, `test_area.py`, `test_multiattack.py`, `test_death.py`, `test_storm_herald.py`, `_fighter`, `test_battle_master.py`, `PsiBulwarkAction`, `test_backgrounds.py`, `test_checks_escapes.py`, `test_pack_tactics.py`, `DamageType`, `run_combat`, `dnd_sim/__init__.py`, `test_psi_warrior.py`, `test_undead_fortitude.py`, `_trait`, `Attack`, `test_wild_magic.py`, `random`, `test_martial_advantage.py`, `roll_modifiers.py`, `apply_eldritch_knight`, `Monster`, `Condition`, `test_azer.py`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `PhantomFeatures` be split into smaller, more focused modules?**
  _Cohesion score 0.09425287356321839 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `test_superior_invisibility.py`, `PhantomFeatures`, `ArcaneArcherFeatures`, `Puntos de extensión de dnd_sim`, `apply_psi_warrior`, `RogueFeatures`, `ZealotFeatures`, `StormHeraldFeatures`, `RuneKnightFeatures`, `test_traits.py`, `.alive`, `fighter.py`, `BeastFeatures`, `_ctx`, `InquisitiveFeatures`, `parse_usage`, `BarbarianFeatures`, `MastermindFeatures`, `apply_assassin`, `AncestralGuardianFeatures`, `WildMagicFeatures`, `traits/__init__.py`, `dnd_sim/__init__.py`, `inflict_damage`, `ScoutFeatures`, `WildHeartFeatures`, `GiantFeatures`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
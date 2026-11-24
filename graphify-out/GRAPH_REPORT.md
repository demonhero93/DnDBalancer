# Graph Report - DnDBalancer  (2026-11-24)

## Corpus Check
- 284 files · ~268,959 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4969 nodes · 18365 edges · 136 communities (121 shown, 15 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1705 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c97fbc47`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_world_tree.py
- spell_parser.py
- test_berserker.py
- test_turn_resistance.py
- test_wild_magic.py
- test_wild_heart.py
- attack_roll
- helpers/__init__.py
- test_battle_master.py
- test_spells.py
- test_legendary.py
- _invocada
- test_utility.py
- Monster
- ZealotFeatures
- test_eldritch_knight.py
- test_magical.py
- Combatant
- RollMode
- test_races.py
- BarbarianFeatures
- saving_throw
- ActionUsage
- apply_barbarian
- _de
- .alive
- test_attach.py
- dnd_sim/__init__.py
- AncestralGuardianFeatures
- psionic_dice_count
- fighter.py
- _hechizo
- loader.py
- Detalle por flag
- AttackRange
- puntos.py
- GiantsMightAction
- Abilities
- _registrar_mago_falso
- test_magic_resistance.py
- test_mastery.py
- apply_condition
- _revienta
- ActionType
- Any
- test_psi_warrior.py
- test_loader_actions.py
- apply_class
- _trait
- test_skills.py
- test_checks_escapes.py
- dorado_datos.py
- BattleragerFeatures
- test_beast.py
- test_condition_immunities.py
- random
- test_champion.py
- argparse
- test_martial_advantage.py
- test_undead_fortitude.py
- Regeneration
- test_lair.py
- test_rune_knight.py
- PsiWarriorFeatures
- test_proficiency.py
- test_extra_damage.py
- warnings
- Any
- apply_fighter
- _parchea_campo
- ability_check_bonus
- BeastFeatures
- TODO — DnDBalancer / dnd_sim
- begin_turn
- test_relentless.py
- test_enlarge.py
- test_death.py
- PsiBulwarkAction
- Spellcasting
- ArcaneArcherFeatures
- StormHeraldFeatures
- test_area.py
- classes/base.py
- pj_3
- test_hechizos_pj.py
- json
- legendary.py
- test_pack_tactics.py
- .after_being_hit
- test_conditions.py
- abilities_4
- SpellSlots
- pj_1
- test_parry.py
- extra_attacks_for
- apply_psi_warrior
- spells/__init__.py
- load_monster
- test_sustituir_ataque.py
- WildHeartFeatures
- _RngMax
- verificar.py
- load_class_spell_list
- Attack
- test_zealot.py
- ConditionInstance
- pick
- _RngBajo
- test_traits.py
- test_arquitectura.py
- Condition
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- test_azer.py
- offense.py
- dorado.py
- test_multiattack.py
- consumir_marcas
- _RngExplota
- _save_fallada
- .execute
- SpellFixedDamageAction
- ability_check
- test_cavalier.py
- pathlib
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno
- AGENTS.md — DnDBalancer / dnd_sim
- CombatAction
- _fighter
- lair_loader.py
- inflict_damage
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 280 edges
2. `Condition` - 245 edges
3. `Monster` - 242 edges
4. `attack_roll()` - 221 edges
5. `AttackRange` - 201 edges
6. `apply_condition()` - 191 edges
7. `pj_1()` - 176 edges
8. `apply_fighter()` - 168 edges
9. `Abilities` - 157 edges
10. `RollMode` - 146 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `SIGUIENTE` --references--> `_parse_attack_actions()`  [INFERRED]
  TODO.md → dnd_sim/data/loader.py
- `Fighter: cómo añadir una subclase` --references--> `SubclassDef`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py

## Import Cycles
- None detected.

## Communities (136 total, 15 thin omitted)

### Community 0 - "test_world_tree.py"
Cohesion: 0.10
Nodes (33): _aliado(), _decision(), _elige_candidato(), espia(), _furia(), _salvacion(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree() (+25 more)

### Community 1 - "spell_parser.py"
Cohesion: 0.07
Nodes (28): _avisar(), build_spell_actions(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+20 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.10
Nodes (47): RageAction, apply_berserker(), IntimidatingPresenceAction, _berserker(), _ctx(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "test_turn_resistance.py"
Cohesion: 0.26
Nodes (8): _datos(), _lich(), _pj(), test_con_ventaja_acierta_mas_que_sin_ella(), test_da_ventaja_si_la_salvacion_es_de_conversion(), test_el_lich_carga_su_turn_resistance(), test_sin_el_tipo_de_efecto_no_aplica(), test_solo_afecta_a_las_criaturas_con_el_rasgo()

### Community 4 - "test_wild_magic.py"
Cohesion: 0.11
Nodes (24): _con_cola(), _con_efecto(), espia(), _furia(), _salvacion(), test_al_entrar_en_furia_tira_en_la_tabla(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+16 more)

### Community 5 - "test_wild_heart.py"
Cohesion: 0.13
Nodes (36): _aliado(), _furia(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+28 more)

### Community 6 - "attack_roll"
Cohesion: 0.07
Nodes (30): rune_uses(), runic_shield_uses(), _actualizar_distancia(), attack_roll(), _escudo_partida(), _nube_partida(), _parchea_escudo(), _pick() (+22 more)

### Community 7 - "helpers/__init__.py"
Cohesion: 0.14
Nodes (25): _aliado(), _ataque_fijo(), _ctx(), _danio_al_aliado(), _escudo(), _esperado(), test_daño_del_marcado_a_terceros_se_resiste(), test_daño_del_marcado_contra_su_marcador_no_se_resiste() (+17 more)

### Community 8 - "test_battle_master.py"
Cohesion: 0.04
Nodes (116): maneuvers_known_count(), roll_initiative(), TurnResources, apply_battle_master(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos() (+108 more)

### Community 9 - "test_spells.py"
Cohesion: 0.10
Nodes (45): parse_spell(), AttackAction, spell_action(), apply_concentration(), _ctx(), _npc(), _pj(), _spell_data() (+37 more)

### Community 10 - "test_legendary.py"
Cohesion: 0.07
Nodes (58): legendary_phase(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), _pj(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+50 more)

### Community 11 - "_invocada"
Cohesion: 0.13
Nodes (14): RuneInvokeAction, _accion_storm(), _invocada(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), _sal(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_la_storm_rune_registra_su_accion_de_invocacion() (+6 more)

### Community 12 - "test_utility.py"
Cohesion: 0.11
Nodes (31): _invoke_policy(), _pasada(), _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), DodgeAction, hay_utilitaria_accion() (+23 more)

### Community 13 - "Monster"
Cohesion: 0.05
Nodes (85): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, _arco(), _arquero(), _ctx_curving(), _curving() (+77 more)

### Community 14 - "ZealotFeatures"
Cohesion: 0.10
Nodes (5): _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, _furia_de()

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.08
Nodes (53): eldritch_knight_prepared(), apply_eldritch_knight(), _ek(), _lista(), _orco(), _pj(), _RngEspia, _RngQueExplota (+45 more)

### Community 16 - "test_magical.py"
Cohesion: 0.10
Nodes (23): apply_beast(), _habilitar_armas_naturales(), _cache_data(), _ctx(), _pj(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost() (+15 more)

### Community 17 - "Combatant"
Cohesion: 0.04
Nodes (28): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia, CombatState (+20 more)

### Community 18 - "RollMode"
Cohesion: 0.11
Nodes (33): RollMode, _capturador(), _contador_pick(), _ctx(), _ctx_ataque(), _enemigo(), _samurai(), _si() (+25 more)

### Community 19 - "test_races.py"
Cohesion: 0.08
Nodes (25): Race, get_race(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills(), _fiendish_legacy() (+17 more)

### Community 20 - "BarbarianFeatures"
Cohesion: 0.05
Nodes (18): BarbarianFeatures, apply_battlerager(), SpikedArmorAction, FormOfTheBeast, apply_giant(), GiantFeatures, MightyImpelAction, apply_storm_herald() (+10 more)

### Community 21 - "saving_throw"
Cohesion: 0.03
Nodes (56): Paquetes con fachada, parse_damage_type(), _agrandado(), _apply_condition_riders(), _bando_del(), _bonus_de_rasgos(), _bonus_de_tamano(), _bonus_defensivo() (+48 more)

### Community 22 - "ActionUsage"
Cohesion: 0.08
Nodes (26): ActionUsage, UsageKind, _load_fixture(), _breath(), _eventos(), _FixedRandom, _player(), test_aliento_se_usa_en_una_fraccion_plausible_de_turnos() (+18 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.09
Nodes (48): apply_barbarian(), CheckModifiers, SaveModifiers, _ctx(), _pj(), _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota() (+40 more)

### Community 24 - "_de"
Cohesion: 0.06
Nodes (7): ExtendRageAction, _rasgo(), _contexto(), _de(), ActionSurgeAction, _rasgo(), FeintingAttackAction

### Community 25 - ".alive"
Cohesion: 0.05
Nodes (7): _objetivos_impel(), _aliados_heridos(), _cd_ataque(), _en_10_pies(), _armas_melee_de(), RuneKnightFeatures, Rune Knight (TCE)

### Community 26 - "test_attach.py"
Cohesion: 0.12
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), _atacar(), _cloaker(), _ctx() (+22 more)

### Community 27 - "dnd_sim/__init__.py"
Cohesion: 0.02
Nodes (24): Attach, NaturalWeapon, BerserkerFeatures, SubclassDef, SecondWindAction, CavalierFeatures, apply_champion(), ChampionFeatures (+16 more)

### Community 28 - "AncestralGuardianFeatures"
Cohesion: 0.14
Nodes (5): AncestralGuardianFeatures, apply_ancestral_guardian(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_apply_class_ancestral_equivalente_a_los_apply_suelto()

### Community 29 - "psionic_dice_count"
Cohesion: 0.17
Nodes (20): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), _salvacion(), _fake(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor() (+12 more)

### Community 30 - "fighter.py"
Cohesion: 0.07
Nodes (23): arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighting_spirit_temp_hp(), fighting_spirit_uses() (+15 more)

### Community 31 - "_hechizo"
Cohesion: 0.28
Nodes (16): construir_acciones(), _caster(), _enemigo(), _hechizo(), _pj_lanzador(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod(), test_la_concentracion_se_pierde_al_morir() (+8 more)

### Community 32 - "loader.py"
Cohesion: 0.04
Nodes (31): normalize_ability(), parse_attach_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), has_condition_text(), parse_condition_effects(), parse_range_type() (+23 more)

### Community 33 - "Detalle por flag"
Cohesion: 0.12
Nodes (18): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+10 more)

### Community 34 - "AttackRange"
Cohesion: 0.09
Nodes (51): AttackRange, _furia(), _giant(), _siempre_falla(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_combatant_reset_restaura_el_tamano_tras_giant_stature() (+43 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "GiantsMightAction"
Cohesion: 0.15
Nodes (12): giants_might_uses(), GiantsMightAction, _giant_pj(), test_giant_might_da_ventaja_solo_en_fuerza(), test_giant_might_daño_extra_una_vez_por_turno(), test_giant_might_el_daño_extra_es_del_tipo_del_arma(), test_giant_might_el_tamano_vuelve_al_original_en_reset(), test_giant_might_en_nivel_dieciocho_el_tamano_es_enorme() (+4 more)

### Community 37 - "Abilities"
Cohesion: 0.08
Nodes (34): Abilities, CombatResult, run_combat(), _summarize_damage(), _percentil(), print_report(), simulate(), PlayerCharacter (+26 more)

### Community 38 - "_registrar_mago_falso"
Cohesion: 0.21
Nodes (11): _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 39 - "test_magic_resistance.py"
Cohesion: 0.12
Nodes (20): save_modifiers(), _objetivo(), _pj(), _spell_data(), _spellcasting(), _tasa(), test_aturdido_falla_fue_des_sin_tirar_dados_y_con_ventaja_en_sab(), test_condition_action_de_hechizo_pasa_magical() (+12 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (28): al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), _arma(), _atacante() (+20 more)

### Community 41 - "apply_condition"
Cohesion: 0.11
Nodes (24): apply_condition(), _as_condition(), _condicion_bloqueada(), _contar(), _label(), resolve_attack_range(), _ataque(), _duelo() (+16 more)

### Community 42 - "_revienta"
Cohesion: 0.15
Nodes (10): _guardado(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick(), test_guarded_mind_sin_ctx_rng_no_purga(), test_guarded_mind_sin_dados_no_purga() (+2 more)

### Community 43 - "ActionType"
Cohesion: 0.05
Nodes (18): roll_dice(), DamageType, log_line(), valid_targets(), ActionType, actor_is_alive(), CombatContext, _en_accion_de_ataque() (+10 more)

### Community 44 - "Any"
Cohesion: 0.12
Nodes (7): _cd(), _en_30_pies(), _enemigos(), _espiritu(), _infusion(), _pendiente(), _sombra()

### Community 45 - "test_psi_warrior.py"
Cohesion: 0.13
Nodes (17): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+9 more)

### Community 46 - "test_loader_actions.py"
Cohesion: 0.09
Nodes (20): is_area_action(), _declara_uso(), _usage(), parse_usage(), UnknownUsageError, _area_action(), _data(), _load() (+12 more)

### Community 47 - "apply_class"
Cohesion: 0.12
Nodes (20): apply_class(), test_registro_de_subclase_requiere_nivel_3(), test_registro_de_subclase_cavalier_requiere_nivel_3(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_class_equivalente_a_apply_champion(), _trait(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_class_reenvía_el_estilo_de_combate() (+12 more)

### Community 48 - "_trait"
Cohesion: 0.15
Nodes (30): ability_mod(), _aliado(), _check_fallada(), _con_estilo(), _ctx(), _enemigo(), _mods(), _RngSi (+22 more)

### Community 49 - "test_skills.py"
Cohesion: 0.08
Nodes (26): has_escape_text(), parse_escape(), _skills_for(), check_modifiers(), abilities_2(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _ctx(), _pj() (+18 more)

### Community 50 - "test_checks_escapes.py"
Cohesion: 0.08
Nodes (45): attempt_escapes(), EscapeCheck, _ataque(), _check_fijo(), _ctx(), _data(), _duelo(), _load() (+37 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (66): WeaponAttackAction, _abilities(), _barb(), _beast(), _ctx(), _en_furia(), _espiar_attack_roll(), spy() (+58 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.09
Nodes (15): ConditionAction, _ghoul(), _InmuneMientrasActivo, _pj(), test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture() (+7 more)

### Community 57 - "random"
Cohesion: 0.11
Nodes (48): AttackModifiers, _abilities(), _accion_puas(), _ataque(), _barb(), _barrer(), _bj(), _ctx() (+40 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (50): heroic_rally_amount(), umbral_critico(), test_sin_subclase_el_dano_no_consulta_ataques_especiales(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_sin_clase_guerrero_da_value_error() (+42 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_martial_advantage.py"
Cohesion: 0.26
Nodes (14): ctx_6(), _aliado(), _datos(), _espada(), _hobgoblin(), _pj(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque() (+6 more)

### Community 62 - "test_undead_fortitude.py"
Cohesion: 0.22
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 64 - "test_lair.py"
Cohesion: 0.07
Nodes (31): lair_phase(), LairAction, LegendaryState, MAPA de dnd_sim, _ctx(), _dragon(), _enemigo(), lairs_dir() (+23 more)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.05
Nodes (43): _ctx(), _EspiaPrueba, _EspiaSalvacion, _fuego(), _parchea_fuego(), _piedra(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+35 more)

### Community 66 - "PsiWarriorFeatures"
Cohesion: 0.16
Nodes (3): PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), _trait()

### Community 67 - "test_proficiency.py"
Cohesion: 0.07
Nodes (33): Background, normalize_tool(), _add(), load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo() (+25 more)

### Community 68 - "test_extra_damage.py"
Cohesion: 0.17
Nodes (18): DamageRecorder, _azer(), _ctx(), _datos(), _dragon(), _espiar_inflict(), _pj(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 69 - "warnings"
Cohesion: 0.10
Nodes (10): _extract_multiattack_alternatives(), _parse_condition_immunities(), _parse_damage_modifiers(), _parse_multiattack(), extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada(), resolve_multiattack() (+2 more)

### Community 70 - "Any"
Cohesion: 0.21
Nodes (3): _con_beneficio(), _en_5_pies(), _hostil()

### Community 71 - "apply_fighter"
Cohesion: 0.09
Nodes (39): fighter_extra_attacks_for(), weapon_mastery_count(), apply_fighter(), maestria_de(), _objetivo(), _pj_con_armas(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero() (+31 more)

### Community 72 - "_parchea_campo"
Cohesion: 0.14
Nodes (15): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+7 more)

### Community 73 - "ability_check_bonus"
Cohesion: 0.20
Nodes (4): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_sin_autoexito_ni_autofallo_en_pruebas()

### Community 75 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.12
Nodes (13): Arcane Archer (XGE), test_ever_ready_shot_no_cambia_los_usos_al_empezar_un_combate(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, O11: acciones opcionales, requieren [ok], PENDIENTES CONOCIDOS (+5 more)

### Community 76 - "begin_turn"
Cohesion: 0.30
Nodes (14): begin_turn(), _ctx(), _datos(), _pj(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 77 - "test_relentless.py"
Cohesion: 0.27
Nodes (10): _datos(), _jabali(), _pj(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless() (+2 more)

### Community 78 - "test_enlarge.py"
Cohesion: 0.13
Nodes (24): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _pj(), _spell_data() (+16 more)

### Community 79 - "test_death.py"
Cohesion: 0.17
Nodes (14): _BonusQueAnota, _npc(), _pj(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (14): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_concede_media_cobertura_al_dueno_y_a_los_aliados(), test_el_bulwark_dura_todo_el_combate(), test_el_bulwark_gasta_un_dado_sin_uso_gratuito() (+6 more)

### Community 81 - "Spellcasting"
Cohesion: 0.15
Nodes (6): parse_spellcasting(), Spellcasting, test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_hechizo_de_accion_bonus_se_comprueba_en_su_fase(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 82 - "ArcaneArcherFeatures"
Cohesion: 0.09
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 83 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 84 - "test_area.py"
Cohesion: 0.19
Nodes (23): AreaTargeting, select_area_targets(), _default_targeting(), SaveDamage, _area_action(), _ctx(), _npc(), _pj() (+15 more)

### Community 85 - "classes/base.py"
Cohesion: 0.09
Nodes (13): spell_slots_for(), SpellcastingDef, ClassDef, normalize_class_name(), _params_de(), register_class(), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales() (+5 more)

### Community 86 - "pj_3"
Cohesion: 0.11
Nodes (22): apply_rune_knight(), apply_samurai(), _rune(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error(), test_apply_class_y_apply_rune_knight_son_equivalentes(), test_karg_runas_invalido_da_error(), test_master_of_runes_registra_las_tres_acciones_de_invocacion() (+14 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.20
Nodes (15): preparar_hechizos(), _muestrear(), _def_a5(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_preparacion_alcanza_los_conteos_de_la_tabla(), test_la_preparacion_es_determinista_con_la_semilla_por_defecto(), test_las_escuelas_restringidas_filtran_el_pool() (+7 more)

### Community 88 - "json"
Cohesion: 0.15
Nodes (9): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), get_trait(), MonsterNotFoundError, NetworkError (+1 more)

### Community 89 - "legendary.py"
Cohesion: 0.12
Nodes (11): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), LegendaryAction (+3 more)

### Community 90 - "test_pack_tactics.py"
Cohesion: 0.24
Nodes (13): _aliado(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), _pj(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 91 - ".after_being_hit"
Cohesion: 0.15
Nodes (3): _armas_melee_de(), _golpe_sin_armas(), test_golpe_sin_armas_unidad()

### Community 92 - "test_conditions.py"
Cohesion: 0.09
Nodes (39): end_turn(), ctx_5(), _data(), _dragon_sintetico(), _ghoul_con_multiataque_de_garras(), _load(), _pj(), test_cada_fixture_tiene_un_tipo_de_ataque_coherente() (+31 more)

### Community 93 - "abilities_4"
Cohesion: 0.13
Nodes (12): test_rune_knight_integra_en_run_combat_con_semilla_fija(), test_sin_la_subclase_rune_knight_no_se_consume_rng(), _revienta(), test_sin_subclase_giant_might_no_consulta_rng(), test_sin_subclase_la_cloud_rune_no_consulta_rng(), test_sin_subclase_la_fire_rune_no_consulta_rng(), test_sin_subclase_la_stone_rune_no_consulta_rng(), test_sin_subclase_la_storm_rune_no_consulta_pick() (+4 more)

### Community 94 - "SpellSlots"
Cohesion: 0.20
Nodes (6): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 95 - "pj_1"
Cohesion: 0.12
Nodes (33): _aliado(), _fijar_fallo_reaccion(), _fijar_salvacion(), _furia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos(), test_apply_rechaza_entorno_desconocido() (+25 more)

### Community 96 - "test_parry.py"
Cohesion: 0.11
Nodes (39): _entradas(), parse_traits(), remove_invisibility_on_action(), ctx_2(), pj_7(), _arquero_parry(), _ataque(), _datos() (+31 more)

### Community 97 - "extra_attacks_for"
Cohesion: 0.28
Nodes (5): _clamp(), extra_attacks_for(), rage_uses(), test_extra_attacks_desde_nivel_5(), test_rage_uses_tabla_phb()

### Community 98 - "apply_psi_warrior"
Cohesion: 0.15
Nodes (9): psionic_die_sides(), apply_psi_warrior(), _psi(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), test_los_dados_y_el_tamano_segun_el_nivel_se_rellenan_al_aplicar(), test_reset_rellena_la_reserva_completa() (+1 more)

### Community 99 - "spells/__init__.py"
Cohesion: 0.13
Nodes (8): aplicar_lanzamiento(), estadisticas_lanzador(), PCSpellcasting, PJSpellAction, hechizo_soportado(), _legal(), Hechizos de PJ (PHB 2024), test_los_hechizos_de_bonus_action_y_reaccion_no_entran_en_el_pool()

### Community 100 - "load_monster"
Cohesion: 0.06
Nodes (27): _armor_class_value(), load_monster(), CombatantType, _load_fixture(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper() (+19 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.16
Nodes (10): _sustituir_ataque(), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _pj(), _RasgoQueSustituye, _RasgoSinSustitucion, _RngExplota, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 104 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 105 - "load_class_spell_list"
Cohesion: 0.15
Nodes (6): load_class_spell_list(), _get_spell_fixture(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela(), test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get()

### Community 106 - "Attack"
Cohesion: 0.07
Nodes (38): D20Result, Attack, _nuevo_ataque(), fijar(), espia(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), test_commanders_strike_con_relentless_no_gasta_dado() (+30 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.06
Nodes (66): rage_damage(), apply_zealot(), WarriorHealAction, ZealousPresenceAction, SaveResult, falla(), espia(), stub() (+58 more)

### Community 108 - "ConditionInstance"
Cohesion: 0.22
Nodes (3): ConditionInstance, ConditionTracker, test_implicaciones_de_las_condiciones()

### Community 109 - "pick"
Cohesion: 0.03
Nodes (18): __dir__(), __getattr__(), proficiency_bonus(), pick(), sample(), _armas_propias(), _cobertura(), _es_aliado_vivo() (+10 more)

### Community 111 - "test_traits.py"
Cohesion: 0.08
Nodes (29): _ataque_melee(), _ctx(), _datos(), _pj(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin(), _sahuagin_con_rasgo() (+21 more)

### Community 112 - "test_arquitectura.py"
Cohesion: 0.21
Nodes (6): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo(), test_los_paquetes_con_fachada_reexportan_su_api()

### Community 113 - "Condition"
Cohesion: 0.18
Nodes (27): Condition, attack_modifiers(), ctx_3(), _accion(), _ataque(), _datos(), _duergar(), _pj() (+19 more)

### Community 115 - "test_azer.py"
Cohesion: 0.24
Nodes (16): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _pj(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia() (+8 more)

### Community 117 - "dorado.py"
Cohesion: 0.21
Nodes (8): calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases(), guardar(), main(), _primera_diferencia()

### Community 118 - "test_multiattack.py"
Cohesion: 0.12
Nodes (16): MultiattackAction, _sustituir_ataque_por_hechizo(), Eldritch Knight (PHB 2024), _chimera_con_alternativas_sinteticas(), _data(), _load(), _pj(), _raw_multiattack() (+8 more)

### Community 120 - "consumir_marcas"
Cohesion: 0.33
Nodes (7): consumir_marcas(), _mods(), test_distracting_da_ventaja_a_un_tercero_y_se_consume(), test_distracting_no_concede_ventaja_si_ya_caduco(), test_distracting_no_da_ventaja_al_marcador_ni_se_consume(), test_goading_caduca_en_la_ronda_indicada(), test_goading_no_se_consume_y_no_aplica_al_atacar_al_marcador()

### Community 121 - "_RngExplota"
Cohesion: 0.25
Nodes (4): _RngExplota, test_interception_sin_arma_ni_escudo_no_actúa_y_no_consume_rng(), test_resolver_maestria_sin_maestria_no_consulta_tactical_master(), test_tactical_master_no_sustituye_bajo_el_nivel_9()

### Community 122 - "_save_fallada"
Cohesion: 0.33
Nodes (6): _save_fallada(), _saving_nueva(), test_indomitable_no_actua_bajo_el_nivel_9(), test_indomitable_repite_la_salvacion_con_bonificador_igual_al_nivel(), test_indomitable_sin_usos_no_repites_y_no_consume_rng(), test_indomitable_usa_la_nueva_tirada_incluso_si_vuelve_a_fallar()

### Community 124 - "SpellFixedDamageAction"
Cohesion: 0.50
Nodes (3): SpellFixedDamageAction, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar()

### Community 125 - "ability_check"
Cohesion: 0.10
Nodes (15): _clean(), normalize_skill(), skill_ability(), ability_check(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia() (+7 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.04
Nodes (92): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), CavalierMarkAttackAction, _accion_marca(), _ataque_carga(), _bajo_ataque(), _carga() (+84 more)

### Community 127 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 129 - "test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno"
Cohesion: 0.36
Nodes (6): _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio(), test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 137 - "CombatAction"
Cohesion: 0.10
Nodes (8): CombatAction, SaveAction, AreaSaveAction, RepeatSave, SpellAction, SpellAttackAction, SpellStateAction, HealEffect

### Community 138 - "_fighter"
Cohesion: 0.08
Nodes (26): action_surge_uses(), indomitable_uses(), second_wind_uses(), _action_surge(), _ctx_recursos(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno() (+18 more)

### Community 139 - "lair_loader.py"
Cohesion: 0.18
Nodes (7): _check_fields(), _construir(), _error(), load_lair(), ConditionEffect, test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 141 - "inflict_damage"
Cohesion: 0.06
Nodes (17): _absorber_pv_temporales(), _avisar_ataque_especial_marca(), _hooks(), inflict_damage(), _is_petrified(), _liberar_turno_extra(), _mark_dead_if_down(), _mitigacion_de_otros() (+9 more)

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_world_tree.py`, `spell_parser.py`, `test_berserker.py`, `test_wild_heart.py`, `attack_roll`, `helpers/__init__.py`, `test_battle_master.py`, `test_spells.py`, `test_legendary.py`, `test_utility.py`, `inflict_damage`, `Monster`, `test_eldritch_knight.py`, `Combatant`, `RollMode`, `BarbarianFeatures`, `saving_throw`, `.alive`, `test_attach.py`, `dnd_sim/__init__.py`, `psionic_dice_count`, `_hechizo`, `loader.py`, `AttackRange`, `Abilities`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `_revienta`, `ActionType`, `test_psi_warrior.py`, `test_loader_actions.py`, `test_skills.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `test_lair.py`, `test_rune_knight.py`, `PsiWarriorFeatures`, `warnings`, `test_enlarge.py`, `PsiBulwarkAction`, `ArcaneArcherFeatures`, `StormHeraldFeatures`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `test_conditions.py`, `abilities_4`, `pj_1`, `test_parry.py`, `load_monster`, `WildHeartFeatures`, `Attack`, `ConditionInstance`, `pick`, `test_traits.py`, `ability_check`, `test_cavalier.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `Attack` (e.g. with `_parse_multiattack()` and `attack_roll()`) actually correct?**
  _`Attack` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_world_tree.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09758454106280193 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_world_tree.py`, `test_berserker.py`, `test_wild_magic.py`, `test_wild_heart.py`, `attack_roll`, `helpers/__init__.py`, `test_battle_master.py`, `CombatAction`, `test_spells.py`, `lair_loader.py`, `_fighter`, `Monster`, `test_legendary.py`, `test_eldritch_knight.py`, `test_utility.py`, `Combatant`, `RollMode`, `test_magical.py`, `saving_throw`, `apply_barbarian`, `test_attach.py`, `dnd_sim/__init__.py`, `psionic_dice_count`, `loader.py`, `AttackRange`, `Abilities`, `_registrar_mago_falso`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `_revienta`, `ActionType`, `test_psi_warrior.py`, `apply_class`, `test_checks_escapes.py`, `test_beast.py`, `random`, `test_champion.py`, `test_undead_fortitude.py`, `test_rune_knight.py`, `test_proficiency.py`, `test_extra_damage.py`, `warnings`, `apply_fighter`, `begin_turn`, `test_relentless.py`, `test_enlarge.py`, `test_death.py`, `pj_3`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `.after_being_hit`, `test_conditions.py`, `abilities_4`, `pj_1`, `test_parry.py`, `test_sustituir_ataque.py`, `test_zealot.py`, `test_traits.py`, `Condition`, `test_azer.py`, `_RngExplota`, `test_cavalier.py`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 169 inferred relationships involving `Condition` (e.g. with `_condition_from_phrase()` and `parse_condition_effects()`) actually correct?**
  _`Condition` has 169 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07346938775510205 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `test_world_tree.py`, `test_un_hechizo_a_voluntad_se_puede_lanzar_en_cada_turno`, `test_berserker.py`, `test_wild_magic.py`, `test_wild_heart.py`, `attack_roll`, `helpers/__init__.py`, `test_battle_master.py`, `test_spells.py`, `_fighter`, `test_legendary.py`, `test_utility.py`, `test_eldritch_knight.py`, `test_magical.py`, `Combatant`, `RollMode`, `test_attach.py`, `dnd_sim/__init__.py`, `psionic_dice_count`, `_hechizo`, `loader.py`, `AttackRange`, `GiantsMightAction`, `Abilities`, `test_magic_resistance.py`, `test_mastery.py`, `apply_condition`, `_revienta`, `ActionType`, `test_psi_warrior.py`, `test_checks_escapes.py`, `test_beast.py`, `test_condition_immunities.py`, `random`, `test_champion.py`, `test_martial_advantage.py`, `test_undead_fortitude.py`, `test_lair.py`, `test_rune_knight.py`, `test_proficiency.py`, `apply_fighter`, `_parchea_campo`, `test_relentless.py`, `test_enlarge.py`, `test_death.py`, `PsiBulwarkAction`, `test_area.py`, `test_hechizos_pj.py`, `test_pack_tactics.py`, `test_conditions.py`, `abilities_4`, `pj_1`, `test_parry.py`, `load_monster`, `test_sustituir_ataque.py`, `Attack`, `test_zealot.py`, `test_traits.py`, `Condition`, `test_azer.py`, `consumir_marcas`, `test_cavalier.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
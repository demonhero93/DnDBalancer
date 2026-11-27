# Graph Report - DnDBalancer  (2026-11-27)

## Corpus Check
- 295 files · ~260,180 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 4792 nodes · 16986 edges · 148 communities (128 shown, 20 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 1769 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c5898c3d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Puntos de extensión de dnd_sim
- spell_parser.py
- test_berserker.py
- combat/attack.py
- test_wild_magic.py
- AttackRange
- test_ancestral_guardian.py
- pick
- rogue.py
- test_spells.py
- traits/__init__.py
- ability_check
- test_utility.py
- test_legendary.py
- test_battle_master.py
- test_eldritch_knight.py
- ctx_runas
- dnd_sim/__init__.py
- test_samurai.py
- test_races.py
- _revienta
- .alive
- attack_damage.py
- apply_barbarian
- test_conditions.py
- WildMagicFeatures
- test_attach.py
- RngExplota
- test_death.py
- psionic_dice_count
- fighter.py
- SpellSlots
- BeastFeatures
- main.py
- test_giant.py
- puntos.py
- ActionUsage
- legendary_parser.py
- aplicar_lanzamiento
- test_battlerager.py
- test_mastery.py
- apply_damage_modifiers
- condition_parser.py
- StormHeraldFeatures
- attack_roll
- TelekineticMasterAction
- BarbarianFeatures
- _ataque_carga
- _trait
- test_skills.py
- apply_condition
- dorado_datos.py
- random
- test_beast.py
- test_condition_immunities.py
- test_rogue.py
- test_champion.py
- argparse
- test_arquitectura.py
- BerserkerFeatures
- _marcado
- _es_aliado
- test_rune_knight.py
- test_area.py
- test_lair.py
- test_world_tree.py
- Regeneration
- WildHeartFeatures
- apply_fighter
- test_enlarge.py
- test_extra_damage.py
- test_superior_invisibility.py
- _parchea_ataque
- Any
- ctx_fighter
- RollMode
- FighterFeatures
- PsiBulwarkAction
- rules/classes/__init__.py
- test_backgrounds.py
- conditions.py
- helpers/__init__.py
- encounter.py
- loader.py
- test_hechizos_pj.py
- json
- warnings
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- begin_turn
- dorado.py
- TurnResources
- test_magical.py
- test_storm_herald.py
- run_combat
- apply_rune_knight
- _de
- PJSpellAction
- _escudo_partida
- test_sustituir_ataque.py
- parse_traits
- test_azer.py
- re
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- Attack
- test_zealot.py
- BattleragerFeatures
- roll_initiative
- DnD Sim
- test_traits.py
- test_psi_warrior.py
- Condition
- apply_class
- SamuraiFeatures
- _atacado
- Samurai (XGE)
- test_multiattack.py
- RuneKnightFeatures
- Monster
- CheckModifiers
- load_monster
- MartialAdvantage
- test_undead_fortitude.py
- EldritchKnightFeatures
- test_cavalier.py
- pathlib
- valid_targets
- _cavalier
- AGENTS.md — DnDBalancer / dnd_sim
- Trait
- inflict_damage
- PsiWarriorFeatures
- CombatState
- Any
- save_modifiers
- normalize_skill
- _fighter
- test_call_the_hunt_ordern_de_rng_forma_luego_aliados
- saving_throw
- load_lair
- Combatant
- _RngBajo
- test_tactical_master_nivel_9_elige_entre_original_push_sap_slow
- roll_modifiers.py
- README.md

## God Nodes (most connected - your core abstractions)
1. `Attack` - 260 edges
2. `Condition` - 253 edges
3. `Monster` - 231 edges
4. `attack_roll()` - 207 edges
5. `AttackRange` - 202 edges
6. `apply_condition()` - 191 edges
7. `apply_fighter()` - 167 edges
8. `RollMode` - 146 edges
9. `pick()` - 143 edges
10. `inflict_damage()` - 118 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `TODOs en código (marcados `# TODO`)` --references--> `pick()`  [INFERRED]
  TODO.md → dnd_sim/core/randomness.py
- `O11: acciones opcionales, requieren [ok]` --references--> `apply_class()`  [INFERRED]
  TODO.md → dnd_sim/rules/classes/base.py
- `Psi Warrior (PHB 2024)` --references--> `psionic_dice_count()`  [INFERRED]
  docs/clases/psi_warrior.md → dnd_sim/core/classes/fighter.py

## Import Cycles
- None detected.

## Communities (148 total, 20 thin omitted)

### Community 0 - "Puntos de extensión de dnd_sim"
Cohesion: 0.10
Nodes (6): _armas_propias(), _aliados_elegibles(), _armas_melee_propias(), BattleMasterFeatures, Battle Master (PHB 2024), Puntos de extensión de dnd_sim

### Community 1 - "spell_parser.py"
Cohesion: 0.06
Nodes (27): parse_damage_type(), _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales() (+19 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.07
Nodes (47): RageAction, apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion() (+39 more)

### Community 3 - "combat/attack.py"
Cohesion: 0.09
Nodes (15): _actualizar_distancia(), _bonus_defensivo(), _renunciar_ventaja(), _decidir_maniobra(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando() (+7 more)

### Community 4 - "test_wild_magic.py"
Cohesion: 0.06
Nodes (36): apply_battlerager(), _nuevo_ataque(), SpikedArmorAction, FormOfTheBeast, NaturalWeapon, apply_wild_magic(), WildSurgeAction, _con_cola() (+28 more)

### Community 5 - "AttackRange"
Cohesion: 0.09
Nodes (48): AttackRange, test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _mon(), _mods(), _pick_fijo(), espia() (+40 more)

### Community 6 - "test_ancestral_guardian.py"
Cohesion: 0.10
Nodes (25): AncestralGuardianFeatures, apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara() (+17 more)

### Community 7 - "pick"
Cohesion: 0.05
Nodes (29): pick(), ActionType, actor_is_alive(), CombatAction, CombatContext, _en_accion_de_ataque(), _living_enemies(), _log() (+21 more)

### Community 8 - "rogue.py"
Cohesion: 0.14
Nodes (11): _clamp(), cunning_strike_max_effects(), expertise_count(), rogue_weapon_mastery_count(), sneak_attack_dice(), stroke_of_luck_uses(), test_cunning_strike_maximo_de_efectos_por_nivel(), test_expertise_cuenta_por_nivel() (+3 more)

### Community 9 - "test_spells.py"
Cohesion: 0.05
Nodes (91): build_spell_actions(), _parse_curacion(), parse_spell(), parse_spellcasting(), spell_action(), Spellcasting, ctx_quieto(), pj_guerrero100() (+83 more)

### Community 10 - "traits/__init__.py"
Cohesion: 0.08
Nodes (8): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), SuperiorInvisibility, Relentless

### Community 11 - "ability_check"
Cohesion: 0.06
Nodes (24): skill_ability(), ability_check(), ability_check_bonus(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+16 more)

### Community 12 - "test_utility.py"
Cohesion: 0.08
Nodes (29): ConditionInstance, ConditionTracker, _agarrando(), ataque_utilitario(), _condiciones(), debe_usar_utilitaria(), hay_utilitaria_accion(), _orden_tamano() (+21 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.06
Nodes (67): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), legendary_phase(), LegendaryAction (+59 more)

### Community 14 - "test_battle_master.py"
Cohesion: 0.06
Nodes (64): apply_battle_master(), _accion_rally(), _atacado_dos_enemigos(), _bm(), _commanda(), _completa(), _ExplotaSiUsaRng, _parry() (+56 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (52): eldritch_knight_cantrips(), apply_eldritch_knight(), modificar_salvacion(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota (+44 more)

### Community 16 - "ctx_runas"
Cohesion: 0.07
Nodes (37): GiantsMightAction, RuneInvokeAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), _invocada(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion() (+29 more)

### Community 17 - "dnd_sim/__init__.py"
Cohesion: 0.08
Nodes (6): ability_mod(), AttackEntry, CombatantType, StormAuraAction, ActionSurgeAction, SecondWindAction

### Community 18 - "test_samurai.py"
Cohesion: 0.08
Nodes (43): apply_samurai(), _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero() (+35 more)

### Community 19 - "test_races.py"
Cohesion: 0.09
Nodes (26): Race, get_race(), get_trait(), load_race(), parse_race(), _skill_name(), _spells_from_description(), _trait_skills() (+18 more)

### Community 20 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 21 - ".alive"
Cohesion: 0.08
Nodes (3): _aliados_heridos(), _avisar_ataque_especial_marca(), cobertura_bulwark_activa()

### Community 22 - "attack_damage.py"
Cohesion: 0.10
Nodes (15): _agrandado(), _bonus_de_rasgos(), _bonus_de_tamano(), _dados_de_ataque(), _piso_dados_rasgos(), _dano_extra_de_arma(), _dano_extra_de_rasgo(), daño_base_arma() (+7 more)

### Community 23 - "apply_barbarian"
Cohesion: 0.05
Nodes (63): _clamp(), extra_attacks_for(), rage_damage(), rage_uses(), apply_barbarian(), ExtendRageAction, apply_beast(), SaveModifiers (+55 more)

### Community 24 - "test_conditions.py"
Cohesion: 0.08
Nodes (56): Abilities, end_turn(), resolve_attack_range(), ctx_5(), _ataque(), _data(), _dragon_sintetico(), _duelo() (+48 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "RngExplota"
Cohesion: 0.16
Nodes (22): _bajo_ataque(), _defiende(), test_bonus_proficiency_sin_candidatas_no_cambia_nada(), test_hold_the_line_con_decision_negativa_no_gasta_nada(), test_hold_the_line_exige_nivel_10(), test_hold_the_line_no_contra_un_atacante_muerto_o_no_enemigo(), test_hold_the_line_no_reentra_con_un_ataque_de_reacción(), test_hold_the_line_no_se_usa_sin_reacción_o_sin_ataque_cuerpo_a_cuerpo() (+14 more)

### Community 28 - "test_death.py"
Cohesion: 0.21
Nodes (14): pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo(), test_el_combate_terminado_se_detecta_al_momento(), test_el_daño_no_deja_los_pv_por_debajo_de_cero() (+6 more)

### Community 29 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 30 - "fighter.py"
Cohesion: 0.05
Nodes (35): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_prepared(), fighter_extra_attacks_for() (+27 more)

### Community 31 - "SpellSlots"
Cohesion: 0.14
Nodes (22): SpellSlots, construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones() (+14 more)

### Community 33 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 34 - "test_giant.py"
Cohesion: 0.08
Nodes (14): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+6 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "ActionUsage"
Cohesion: 0.11
Nodes (17): _uso_de_entrada(), ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas() (+9 more)

### Community 37 - "legendary_parser.py"
Cohesion: 0.08
Nodes (23): is_area_action(), _coincide_nombre(), _con_nombre_limpio(), _condicion_de(), _coste_y_nombre(), _nombres_candidatas(), _por_datos(), _por_referencia() (+15 more)

### Community 38 - "aplicar_lanzamiento"
Cohesion: 0.13
Nodes (15): SpellcastingDef, aplicar_lanzamiento(), PCSpellcasting, Hechizos de PJ (PHB 2024), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada() (+7 more)

### Community 39 - "test_battlerager.py"
Cohesion: 0.25
Nodes (22): _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda(), test_reckless_abandon_concede_pv_temporales() (+14 more)

### Community 40 - "test_mastery.py"
Cohesion: 0.10
Nodes (30): al_acertar(), al_fallar(), _cd_topple(), consumir_marcas(), _log(), maestria_de(), _nombre(), resolver_maestria() (+22 more)

### Community 41 - "apply_damage_modifiers"
Cohesion: 0.23
Nodes (14): apply_damage_modifiers(), _is_petrified(), _guerrero_y_ogro(), _target(), test_danio_medio_por_combatiente_y_equipo(), test_etiqueta_de_modificadores_se_deriva_del_dano_final(), test_immunity_zero(), test_informe_final_con_apartados_de_pj_y_monstruros() (+6 more)

### Community 42 - "condition_parser.py"
Cohesion: 0.11
Nodes (12): _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text(), _save_condition_effects() (+4 more)

### Community 43 - "StormHeraldFeatures"
Cohesion: 0.10
Nodes (7): _aliados_en_aura(), _cd(), _dado_mar(), _en_aura(), _enemigos_en_aura(), _escalado(), StormHeraldFeatures

### Community 44 - "attack_roll"
Cohesion: 0.29
Nodes (20): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "BarbarianFeatures"
Cohesion: 0.12
Nodes (4): BarbarianFeatures, _rasgo(), test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 47 - "_ataque_carga"
Cohesion: 0.16
Nodes (13): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+5 more)

### Community 48 - "_trait"
Cohesion: 0.19
Nodes (23): _check_fallada(), _con_estilo(), _enemigo(), _RngSi, test_apply_class_reenvía_el_estilo_de_combate(), test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj() (+15 more)

### Community 49 - "test_skills.py"
Cohesion: 0.07
Nodes (17): has_escape_text(), parse_escape(), _skills_for(), ctx_skills(), test_el_escape_de_la_telaraña_se_parsea_del_texto(), _SoloMod, test_attempt_escapes_tira_la_habilidad(), test_caracteristica_asociada() (+9 more)

### Community 50 - "apply_condition"
Cohesion: 0.10
Nodes (46): apply_condition(), attempt_escapes(), EscapeCheck, _label(), pj_guerrero500(), _ataque(), _check_fijo(), _data() (+38 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "random"
Cohesion: 0.23
Nodes (17): AttackModifiers, _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones() (+9 more)

### Community 53 - "test_beast.py"
Cohesion: 0.11
Nodes (58): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+50 more)

### Community 54 - "test_condition_immunities.py"
Cohesion: 0.18
Nodes (14): _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse(), test_el_rasgo_no_bloquea_condiciones_distintas() (+6 more)

### Community 57 - "test_rogue.py"
Cohesion: 0.20
Nodes (18): apply_rogue(), test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(), test_apply_rogue_acepta_las_habilidades_de_la_lista(), test_apply_rogue_anade_el_rasgo_picaro(), test_apply_rogue_anade_herramientas_de_ladron(), test_apply_rogue_asigna_maestria_a_dos_armas_o_menos(), test_apply_rogue_asigna_salvaciones_de_destreza_e_inteligencia(), test_apply_rogue_desde_nivel_6_permite_cuatro_expertise() (+10 more)

### Community 59 - "test_champion.py"
Cohesion: 0.07
Nodes (42): apply_cavalier(), evaluar_d20(), umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_ataque_de_hechizo_no_usa_el_umbral_de_champion() (+34 more)

### Community 60 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 61 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 63 - "_marcado"
Cohesion: 0.19
Nodes (17): _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador(), test_las_marcas_de_goading_y_cavalier_no_se_pisan() (+9 more)

### Community 64 - "_es_aliado"
Cohesion: 0.14
Nodes (5): _oportunidad_contra_bando(), _es_aliado(), _armas_melee_de(), CavalierMarkAttackAction, Cavalier (XGE)

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (43): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+35 more)

### Community 66 - "test_area.py"
Cohesion: 0.06
Nodes (37): sample(), _check_fields(), _construir(), _error(), build_condition_action(), build_save_action(), build_save_effect(), damage_type_of() (+29 more)

### Community 67 - "test_lair.py"
Cohesion: 0.08
Nodes (24): _accion_utilizable(), _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), lair_phase(), LairAction (+16 more)

### Community 68 - "test_world_tree.py"
Cohesion: 0.06
Nodes (28): apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, _decision(), _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia() (+20 more)

### Community 69 - "Regeneration"
Cohesion: 0.13
Nodes (4): _mark_dead_if_down(), _es_radiante(), Regeneration, UndeadFortitude

### Community 70 - "WildHeartFeatures"
Cohesion: 0.12
Nodes (7): apply_wild_heart(), _con_beneficio(), _hostil(), WildHeartFeatures, test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_requiere_clase_barbara()

### Community 71 - "apply_fighter"
Cohesion: 0.08
Nodes (33): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), test_sin_subclase_no_hay_rasgo_ni_datos_de_champion(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con() (+25 more)

### Community 72 - "test_enlarge.py"
Cohesion: 0.19
Nodes (18): doblar_dados(), _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spy_roll_dice(), test_doblar_dados_duplica_los_dados_y_no_el_bonus() (+10 more)

### Community 73 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 74 - "test_superior_invisibility.py"
Cohesion: 0.33
Nodes (9): _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado(), test_el_monstruo_recibe_su_accion_al_construirse(), test_lanzar_un_hechizo_tampoco_la_pierde(), test_no_se_ofrece_si_ya_es_invisible(), test_remove_invisibility_on_action_respeta_el_flag() (+1 more)

### Community 75 - "_parchea_ataque"
Cohesion: 0.18
Nodes (18): _accion_marca(), _especial(), _parchea_ataque(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno() (+10 more)

### Community 76 - "Any"
Cohesion: 0.13
Nodes (9): _bolstering(), _cd(), _en_30_pies(), _enemigos(), _espiritu(), _flores(), _infusion(), _sombra() (+1 more)

### Community 77 - "ctx_fighter"
Cohesion: 0.17
Nodes (17): _mods(), _objetivo(), _save_fallada(), _saving_nueva(), test_ataques_estudiados_caduca_al_final_del_siguiente_turno(), test_ataques_estudiados_da_ventaja_contra_el_objetivo_tras_un_fallo(), test_ataques_estudiados_es_por_objetivo(), test_ataques_estudiados_no_actua_bajo_el_nivel_13() (+9 more)

### Community 78 - "RollMode"
Cohesion: 0.22
Nodes (13): RollMode, resolve_roll_mode(), _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics() (+5 more)

### Community 80 - "PsiBulwarkAction"
Cohesion: 0.17
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), Psi Warrior (PHB 2024), _bulwark(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 81 - "rules/classes/__init__.py"
Cohesion: 0.09
Nodes (10): heroic_rally_amount(), CavalierFeatures, apply_champion(), ChampionFeatures, Champion (PHB 2024), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion(), test_la_cura_de_heroic_rally_es_5_mas_el_mod_de_con_sin_bajar_de_cero() (+2 more)

### Community 82 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 83 - "conditions.py"
Cohesion: 0.05
Nodes (13): __dir__(), __getattr__(), roll_dice(), DamageType, log_line(), proficiency_bonus(), _en_5_pies(), _pendiente() (+5 more)

### Community 84 - "helpers/__init__.py"
Cohesion: 0.15
Nodes (22): abilities(), aliado_monstruo(), barbaro(), contexto(), ctx_semilla(), furia(), furia_con_entorno(), ejecutar() (+14 more)

### Community 85 - "encounter.py"
Cohesion: 0.09
Nodes (17): d20(), roll_d20(), combat_finished(), living_teams(), CombatResult, _EstadoCombate, _invoke_policy(), _luchar() (+9 more)

### Community 86 - "loader.py"
Cohesion: 0.08
Nodes (25): parse_attach_effects(), parse_condition_effects(), parse_range_type(), _apply_enlarged_damage(), _damage_type(), _extra_damage(), _extract_multiattack_alternatives(), _norm_name() (+17 more)

### Community 87 - "test_hechizos_pj.py"
Cohesion: 0.12
Nodes (26): spell_slots_for(), hechizo_soportado(), preparar_hechizos(), _legal(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo() (+18 more)

### Community 88 - "json"
Cohesion: 0.17
Nodes (8): _cache_path(), get_background(), _get_entry(), get_monster(), get_spell(), MonsterNotFoundError, NetworkError, _fetch_class_spells()

### Community 89 - "warnings"
Cohesion: 0.08
Nodes (12): _warn_excluded_conditions(), _warn_unmodelled_conditions(), _motivo_omision(), parse_legendary(), _resistencia_legendaria(), _warn(), _parse_condition_immunities(), _parse_damage_modifiers() (+4 more)

### Community 91 - "begin_turn"
Cohesion: 0.25
Nodes (14): begin_turn(), _espada_fija(), pj_regeneracion(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(), test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno() (+6 more)

### Community 92 - "dorado.py"
Cohesion: 0.14
Nodes (11): load_class_spell_list(), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes(), comparar(), _escenarios_subclases() (+3 more)

### Community 93 - "TurnResources"
Cohesion: 0.22
Nodes (14): TurnResources, _arco(), _curving(), test_curving_can_use_requiere_bonus_libre(), test_curving_can_use_si_con_la_decision_si(), test_curving_decision_no_no_re_tira(), test_curving_execute_sin_otro_enemigo_no_llama_nada(), test_curving_re_tira_contra_otro_enemigo() (+6 more)

### Community 94 - "test_magical.py"
Cohesion: 0.15
Nodes (13): _cache_data(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_el_log_del_ataque_dice_dano_no_magico(), test_inflict_damage_registra_la_bandera_magical(), test_inmunidad_a_dano_no_magico_no_afecta_al_magico(), test_las_variantes_de_materiales_siguen_con_aviso(), test_magic_weapons_marca_los_ataques_del_monstruo() (+5 more)

### Community 95 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (33): apply_storm_herald(), _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+25 more)

### Community 96 - "run_combat"
Cohesion: 0.10
Nodes (30): run_combat(), _summarize_damage(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat(), pj_lair(), _dragon(), _orden_con(), _spy_turnos() (+22 more)

### Community 97 - "apply_rune_knight"
Cohesion: 0.08
Nodes (24): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _pick(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error() (+16 more)

### Community 98 - "_de"
Cohesion: 0.11
Nodes (6): _objetivos_impel(), _contexto(), _de(), _es_aliado_vivo(), _rasgo(), _aliados()

### Community 99 - "PJSpellAction"
Cohesion: 0.12
Nodes (13): SubclassDef, PJSpellAction, DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion, Hechizos de PJ: cómo añadir una clase lanzadora, O11: acciones opcionales, requieren [ok] (+5 more)

### Community 100 - "_escudo_partida"
Cohesion: 0.20
Nodes (12): _escudo_partida(), _parchea_escudo(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete(), test_runic_shield_no_actua_si_el_golpe_original_falla(), test_runic_shield_no_actua_sobre_el_dueno_ni_contra_enemigos() (+4 more)

### Community 101 - "test_sustituir_ataque.py"
Cohesion: 0.13
Nodes (15): _prueba(), _sal(), pj(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas(), test_resultado_sustituido_se_devuelve_sin_tirar_d20() (+7 more)

### Community 102 - "parse_traits"
Cohesion: 0.10
Nodes (13): _build_traits(), _declara_uso(), _entradas(), parse_traits(), _usage(), Attach, test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd() (+5 more)

### Community 103 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 104 - "re"
Cohesion: 0.19
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 106 - "Attack"
Cohesion: 0.12
Nodes (28): D20Result, Attack, test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_el_motor_mitiga_el_dano_con_la_marca_de_enfeebling(), _atacado_fijo(), test_commanders_strike_con_relentless_no_gasta_dado() (+20 more)

### Community 107 - "test_zealot.py"
Cohesion: 0.04
Nodes (73): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), WarriorHealAction, ZealotFeatures, ZealousPresenceAction, SaveResult (+65 more)

### Community 109 - "roll_initiative"
Cohesion: 0.31
Nodes (10): roll_initiative(), _d20_fijo(), test_ambush_con_la_decision_no_no_gasta_nada(), test_ambush_con_relentless_no_gasta_dado(), test_ambush_sin_dados_no_consume_rng(), test_ambush_sin_la_maniobra_no_consume_rng(), test_ambush_suma_un_dado_a_la_tirada_de_iniciativa(), test_sin_subclase_roll_initiative_no_consulta_bonus() (+2 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "test_traits.py"
Cohesion: 0.09
Nodes (29): _avisar_ganchos_de_turno(), attack_modifiers(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion (+21 more)

### Community 112 - "test_psi_warrior.py"
Cohesion: 0.10
Nodes (22): psionic_die_sides(), apply_psi_warrior(), _guardado(), _psi(), test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel() (+14 more)

### Community 113 - "Condition"
Cohesion: 0.16
Nodes (25): Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos(), _duergar(), test_atacar_a_un_invisible_tiene_desventaja() (+17 more)

### Community 114 - "apply_class"
Cohesion: 0.09
Nodes (29): apply_class(), ClassDef, normalize_class_name(), _params_de(), register_class(), test_apply_exige_clase_barbaro(), test_apply_class_nivel_2_da_value_error(), test_apply_class_registra_wild_heart() (+21 more)

### Community 116 - "_atacado"
Cohesion: 0.09
Nodes (42): _atacado(), _conoce_sweeping(), _decide(), _ejecuta(), _mods(), _RngIdx, test_disarming_attack_no_altera_el_combate_mas_que_el_dano(), test_distracting_da_ventaja_a_un_tercero_y_se_consume() (+34 more)

### Community 117 - "Samurai (XGE)"
Cohesion: 0.15
Nodes (3): fighting_spirit_uses(), Samurai (XGE), test_tabla_fighting_spirit_uses_por_nivel()

### Community 118 - "test_multiattack.py"
Cohesion: 0.35
Nodes (13): pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta(), test_el_aliento_dentro_del_multiataque_gasta_su_uso(), test_el_dragon_hace_tres_ataques_por_turno() (+5 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (71): Monster, apply_arcane_archer(), CurvingShotAction, AtaqueSustituido, Arcane Archer (XGE), _arquero(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+63 more)

### Community 121 - "CheckModifiers"
Cohesion: 0.20
Nodes (3): _rasgo(), RogueFeatures, CheckModifiers

### Community 122 - "load_monster"
Cohesion: 0.11
Nodes (20): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+12 more)

### Community 123 - "MartialAdvantage"
Cohesion: 0.21
Nodes (4): aliados_capaces(), _condicion_posicional(), MartialAdvantage, PackTactics

### Community 124 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 126 - "test_cavalier.py"
Cohesion: 0.16
Nodes (14): _cargar_main(), _parchea_warding(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_bonus_proficiency_anade_una_habilidad_no_conocida(), test_born_to_the_saddle_es_dato_sin_efecto(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli() (+6 more)

### Community 127 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 128 - "valid_targets"
Cohesion: 0.09
Nodes (6): _objetivo_enganche(), valid_targets(), ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 129 - "_cavalier"
Cohesion: 0.33
Nodes (5): cavalier_mark_uses(), warding_maneuver_uses(), _cavalier(), test_tablas_de_usos_de_cavalier(), test_usos_de_marca_y_warding_segun_las_tablas()

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 132 - "inflict_damage"
Cohesion: 0.08
Nodes (25): _absorber_pv_temporales(), _hooks(), inflict_damage(), _liberar_turno_extra(), _mitigacion_de_otros(), _proteccion_psionica(), _notify_damage_dealt(), _notify_damage_taken() (+17 more)

### Community 133 - "PsiWarriorFeatures"
Cohesion: 0.15
Nodes (3): _armas_de(), PsiWarriorFeatures, _telekinetic_master_vigente()

### Community 135 - "Any"
Cohesion: 0.29
Nodes (3): _as_condition(), _condicion_bloqueada(), _contar()

### Community 136 - "save_modifiers"
Cohesion: 0.15
Nodes (10): check_modifiers(), _condiciones(), _hooks(), _modificar_tirada(), _mods_rasgos(), save_modifiers(), test_inmovilizado_da_desventaja_solo_en_des(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza() (+2 more)

### Community 137 - "normalize_skill"
Cohesion: 0.10
Nodes (8): normalize_tool(), _clean(), normalize_skill(), _add(), _parse_proficiencies(), asignar_maestrias(), _elegir_expertise(), _validar_habilidades()

### Community 138 - "_fighter"
Cohesion: 0.10
Nodes (25): second_wind_uses(), _action_surge(), _fighter(), _second_wind(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto() (+17 more)

### Community 140 - "saving_throw"
Cohesion: 0.07
Nodes (21): normalize_ability(), _log_target(), apply_save_damage(), _as_combat_context(), _avisar_fallo_salvacion(), _con_resistencia_legendaria(), _inflict_for_save(), _mode_tag() (+13 more)

### Community 141 - "load_lair"
Cohesion: 0.29
Nodes (4): load_lair(), _build_legendary(), test_esquema_invalido(), test_targeting_fuera_de_rango()

### Community 142 - "Combatant"
Cohesion: 0.09
Nodes (17): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Paquetes con fachada, Reglas de dependencia (+9 more)

### Community 146 - "roll_modifiers.py"
Cohesion: 0.17
Nodes (4): _instancias(), _mods_atacante(), _mods_fijos(), _mods_objetivo()

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `valid_targets`, `spell_parser.py`, `test_berserker.py`, `Puntos de extensión de dnd_sim`, `PsiWarriorFeatures`, `AttackRange`, `Any`, `save_modifiers`, `pick`, `traits/__init__.py`, `ability_check`, `test_utility.py`, `saving_throw`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `roll_modifiers.py`, `ctx_runas`, `test_samurai.py`, `test_legendary.py`, `attack_damage.py`, `test_conditions.py`, `test_attach.py`, `psionic_dice_count`, `SpellSlots`, `test_giant.py`, `legendary_parser.py`, `test_mastery.py`, `apply_damage_modifiers`, `condition_parser.py`, `StormHeraldFeatures`, `attack_roll`, `TelekineticMasterAction`, `BarbarianFeatures`, `_ataque_carga`, `test_spells.py`, `test_skills.py`, `apply_condition`, `test_beast.py`, `test_condition_immunities.py`, `test_champion.py`, `BerserkerFeatures`, `_marcado`, `test_rune_knight.py`, `test_lair.py`, `test_world_tree.py`, `WildHeartFeatures`, `test_enlarge.py`, `test_superior_invisibility.py`, `RollMode`, `PsiBulwarkAction`, `rules/classes/__init__.py`, `conditions.py`, `loader.py`, `test_hechizos_pj.py`, `warnings`, `test_storm_herald.py`, `apply_rune_knight`, `_de`, `Attack`, `test_traits.py`, `test_psi_warrior.py`, `SamuraiFeatures`, `_atacado`, `RuneKnightFeatures`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Attack` (e.g. with `_apply_enlarged_damage()` and `_build_legendary()`) actually correct?**
  _`Attack` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `Puntos de extensión de dnd_sim` be split into smaller, more focused modules?**
  _Cohesion score 0.09851551956815115 - nodes in this community are weakly interconnected._
- **Why does `Attack` connect `Attack` to `test_berserker.py`, `combat/attack.py`, `test_wild_magic.py`, `AttackRange`, `test_ancestral_guardian.py`, `pick`, `test_spells.py`, `_fighter`, `ability_check`, `test_utility.py`, `load_lair`, `Combatant`, `test_battle_master.py`, `test_eldritch_knight.py`, `dnd_sim/__init__.py`, `test_samurai.py`, `test_legendary.py`, `_revienta`, `attack_damage.py`, `apply_barbarian`, `test_conditions.py`, `test_attach.py`, `test_death.py`, `psionic_dice_count`, `main.py`, `test_giant.py`, `legendary_parser.py`, `aplicar_lanzamiento`, `test_battlerager.py`, `test_mastery.py`, `apply_damage_modifiers`, `attack_roll`, `_ataque_carga`, `apply_condition`, `random`, `test_beast.py`, `test_rogue.py`, `test_champion.py`, `_marcado`, `test_rune_knight.py`, `test_area.py`, `test_world_tree.py`, `apply_fighter`, `test_enlarge.py`, `test_extra_damage.py`, `test_superior_invisibility.py`, `_parchea_ataque`, `RollMode`, `conditions.py`, `helpers/__init__.py`, `loader.py`, `test_hechizos_pj.py`, `begin_turn`, `TurnResources`, `test_magical.py`, `test_storm_herald.py`, `run_combat`, `apply_rune_knight`, `_escudo_partida`, `parse_traits`, `test_azer.py`, `test_traits.py`, `test_psi_warrior.py`, `Condition`, `_atacado`, `Monster`, `test_cavalier.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 177 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 177 INFERRED edges - model-reasoned connections that need verification._
- **Should `spell_parser.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06127946127946128 - nodes in this community are weakly interconnected._
- **Why does `Trait` connect `Trait` to `valid_targets`, `Puntos de extensión de dnd_sim`, `spell_parser.py`, `PsiWarriorFeatures`, `test_ancestral_guardian.py`, `normalize_skill`, `traits/__init__.py`, `Combatant`, `dnd_sim/__init__.py`, `WildMagicFeatures`, `fighter.py`, `BeastFeatures`, `test_giant.py`, `StormHeraldFeatures`, `BarbarianFeatures`, `test_condition_immunities.py`, `BerserkerFeatures`, `test_world_tree.py`, `Regeneration`, `WildHeartFeatures`, `FighterFeatures`, `rules/classes/__init__.py`, `conditions.py`, `test_sustituir_ataque.py`, `parse_traits`, `test_zealot.py`, `BattleragerFeatures`, `test_traits.py`, `SamuraiFeatures`, `RuneKnightFeatures`, `CheckModifiers`, `MartialAdvantage`, `EldritchKnightFeatures`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
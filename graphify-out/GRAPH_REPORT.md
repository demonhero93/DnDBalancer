# Graph Report - DnDBalancer  (2026-12-05)

## Corpus Check
- 373 files · ~346,565 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .ini 1)

## Summary
- 6479 nodes · 23142 edges · 221 communities (170 shown, 51 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 2680 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `476fcbea`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_skills.py
- pick
- test_berserker.py
- begin_turn
- RuneKnightFeatures
- RogueFeatures
- pytest
- ActionUsage
- test_superior_invisibility.py
- Rune Knight (TCE)
- test_lair.py
- test_spells.py
- test_utility.py
- test_legendary.py
- test_proficiency.py
- test_eldritch_knight.py
- test_battlerager.py
- main.py
- _samurai
- AstralSelfFeatures
- test_zealot.py
- RngMax
- WildMagicFeatures
- apply_barbarian
- caster.py
- apply_fighter
- test_attach.py
- test_cavalier.py
- SaveDamage
- spell_parser.py
- fighter.py
- pj_picaro
- roll_modifiers.py
- _trait
- test_conditions.py
- puntos.py
- _mon
- BeastFeatures
- json
- test_scout_sudden_strike.py
- inflict_damage
- _revienta
- ZealotFeatures
- test_arcane_trickster.py
- attack_roll
- TelekineticMasterAction
- test_mastermind_misdirection.py
- rogue/__init__.py
- AtaqueSustituido
- test_magic_resistance.py
- attack_modifiers
- dorado_datos.py
- test_giant.py
- test_beast.py
- test_extra_damage.py
- apply_monk
- test_champion.py
- test_astral_self.py
- test_races.py
- test_death.py
- test_la_lista_se_guarda_en_cache_y_la_segunda_vez_no_toca_la_red
- rage_uses
- test_rune_knight.py
- rules/classes/__init__.py
- ctx_runas
- Soulknife (Pícaro, PHB 2024)
- test_thief_reflexes.py
- test_wild_magic.py
- test_area.py
- ArcaneArcherFeatures
- test_condition_immunities.py
- test_battle_master.py
- test_samurai.py
- Phantom (Pícaro, Tasha's Cauldron of Everything)
- TurnResources
- test_inquisitive_fighting.py
- run_combat
- random
- _de
- SamuraiFeatures
- verificar.py
- apply_condition
- test_swashbuckler_panache.py
- test_backgrounds.py
- PsiBulwarkAction
- apply_save_damage
- Attack
- apply_phantom
- ActionSurgeAction
- _con_estilo
- condition_parser.py
- PlayerCharacter
- BarbarianFeatures
- stub_salvacion
- WildHeartFeatures
- test_psi_warrior.py
- parse_traits
- dorado.py
- _escudo_partida
- ActionType
- test_mastery.py
- AttackRange
- TODO — DnDBalancer / dnd_sim
- consumir_marcas
- test_magical.py
- helpers/__init__.py
- load_monster
- DnD Sim
- loader.py
- _ctx
- apply_inquisitive
- pj_lanzador
- RuneInvokeAction
- test_soulknife_blades.py
- test_enlarge.py
- psionic_dice_count
- test_cunning_strike.py
- Monster
- test_scout_ambush_master.py
- test_phantom_ghost_walk.py
- pathlib
- test_hechizos_pj.py
- CombatContext
- test_loader_actions.py
- test_undead_fortitude.py
- test_ancestral_guardian.py
- combat/__init__.py
- AGENTS.md — DnDBalancer / dnd_sim
- PatientDefenseAction
- test_soulknife_knack.py
- apply_psi_warrior
- .enfeeble_mitiga
- test_pack_tactics.py
- apply_class
- test_arquitectura.py
- build_spell_actions
- test_world_tree.py
- test_phantom_deaths_friend.py
- apply_rune_knight
- test_traits.py
- apply_soulknife
- test_martial_advantage.py
- traits/__init__.py
- test_storm_herald.py
- test_azer.py
- apply_battle_master
- SpellSlots
- Way of the Astral Self (Monje, Tasha's Cauldron of Everything)
- Arquitectura de `dnd_sim`
- _ataque_carga
- argparse
- MastermindFeatures
- test_el_gancho_after_failed_check_desde_ability_check_con_ctx
- apply_cavalier
- Condition
- Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)
- ThiefFeatures
- Scout (Pícaro, Xanathar's Guide to Everything)
- dnd_sim/__init__.py
- PJSpellAction
- ctx_recursos
- aplicar_lanzamiento
- test_assassin_primera_ronda.py
- check_modifiers
- test_assassin_envenom.py
- _especial
- DodgeAction
- multiattack_parser.py
- Inquisitive (Pícaro, Xanathar's Guide to Everything)
- test_monk_tablas.py
- Thief (Pícaro, PHB 2024)
- Receta para añadir una subclase del Rogue
- Receta para añadir una subclase del Monk
- psionic_die_sides
- parse_spellcasting
- TestMonkDatosSinEfecto
- ClassDef
- .execute
- _RngSiFalla
- TestMonkTablaRasgos
- _RngSinLlamadas
- _tiene_reflejos_de_ladron
- _RngBajo
- TestMonkNivelesSubclase
- TestMonkASIYDonEpico
- LegendaryAction
- __getattr__
- AscendantDragonFeatures
- README.md

## God Nodes (most connected - your core abstractions)
1. `_ctx()` - 434 edges
2. `Condition` - 309 edges
3. `Monster` - 300 edges
4. `Attack` - 291 edges
5. `apply_condition()` - 246 edges
6. `pick()` - 240 edges
7. `attack_roll()` - 234 edges
8. `pj_picaro()` - 227 edges
9. `AttackRange` - 225 edges
10. `apply_rogue()` - 225 edges

## Surprising Connections (you probably didn't know these)
- `§6 Reglas de habilidades (resumen; texto completo en el prompt)` --references--> `pick()`  [INFERRED]
  AGENTS.md → dnd_sim/core/randomness.py
- `Guaridas: política fija` --references--> `pick()`  [INFERRED]
  ARCHITECTURE.md → dnd_sim/core/randomness.py
- `Augment Breath` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Explosive Fury` --references--> `pick()`  [INFERRED]
  docs/clases/ascendant_dragon.md → dnd_sim/core/randomness.py
- `Body of the Astral Self (11)` --references--> `pick()`  [INFERRED]
  docs/clases/astral_self.md → dnd_sim/core/randomness.py

## Import Cycles
- None detected.

## Communities (221 total, 51 thin omitted)

### Community 0 - "test_skills.py"
Cohesion: 0.05
Nodes (26): has_escape_text(), parse_escape(), _skills_for(), _avisar_fallo_prueba(), CheckResult, _finish_check(), _guia(), _resolve_mods() (+18 more)

### Community 1 - "pick"
Cohesion: 0.02
Nodes (41): pick(), _objetivo_enganche(), _pasada(), _objetivos_impel(), _aliados_en_aura(), _cd(), _dado_mar(), _en_aura() (+33 more)

### Community 2 - "test_berserker.py"
Cohesion: 0.08
Nodes (45): apply_berserker(), _golpe_sin_armas(), IntimidatingPresenceAction, _berserker(), _furia_lista(), _presencia_ctx(), test_apply_anade_trait_y_accion(), test_apply_requiere_clase_barbara() (+37 more)

### Community 3 - "begin_turn"
Cohesion: 0.21
Nodes (16): begin_turn(), _espada_fija(), pj_regeneracion(), test_esquiva_se_limpia_al_inicio_del_turno_y_en_reset(), _datos(), test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(), test_el_daño_normal_no_bloquea_la_regeneracion(), test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate() (+8 more)

### Community 5 - "RogueFeatures"
Cohesion: 0.04
Nodes (21): _clamp(), cunning_strike_max_effects(), expertise_count(), eye_for_weakness_dice(), sneak_attack_dice(), stroke_of_luck_uses(), _dano_ojo_debilidad(), _elegir_expertise() (+13 more)

### Community 6 - "pytest"
Cohesion: 0.07
Nodes (43): swashbuckler_initiative_bonus(), apply_swashbuckler(), test_apply_exige_clase_barbaro(), _nombres_acciones(), _daga(), _preparar(), test_a_solas_con_criaturas_pick_incluye_a_solas(), test_a_solas_falla_si_el_pick_elige_una_criatura() (+35 more)

### Community 7 - "ActionUsage"
Cohesion: 0.11
Nodes (16): ActionUsage, UsageKind, MAPA de dnd_sim, _breath(), _FixedRandom, test_at_will_nunca_se_agota(), test_begin_turn_no_tira_nada_si_estan_cargadas(), test_begin_turn_reinicia_recursos_y_tira_una_recarga_por_accion() (+8 more)

### Community 8 - "test_superior_invisibility.py"
Cohesion: 0.20
Nodes (13): remove_invisibility_on_action(), SpellFixedDamageAction, test_el_proyectil_magico_pasa_por_los_modificadores_de_dano(), lanzar(), _accion(), _pixie(), test_atacar_con_ventaja_y_no_pierde_la_invisibilidad(), test_ejecutarla_aplica_el_estado() (+5 more)

### Community 9 - "Rune Knight (TCE)"
Cohesion: 0.09
Nodes (16): _decidir_homing_strike(), _decidir_maniobra(), _decidir_master_duelist(), _defensa_del_bando(), _bando_del(), _redirigir_del_bando(), _repetir_d20_del_bando(), _golpe_de_suerte() (+8 more)

### Community 10 - "test_lair.py"
Cohesion: 0.08
Nodes (33): load_lair(), lair_phase(), LairAction, LegendaryState, ctx_combat_quieto(), pj_lair(), _dragon(), _enemigo() (+25 more)

### Community 11 - "test_spells.py"
Cohesion: 0.15
Nodes (43): parse_spell(), spell_action(), pj_guerrero100(), test_el_hechizo_enlarge_es_un_estado_self(), test_lanzar_el_hechizo_agranda_al_lanzador(), _npc(), _spell_data(), _spellcasting() (+35 more)

### Community 12 - "test_utility.py"
Cohesion: 0.13
Nodes (22): ConditionInstance, ataque_utilitario(), debe_usar_utilitaria(), ctx_basico(), _mon(), test_actor_no_disponible_no_consulta_la_probabilidad(), test_agarrar_admite_hasta_un_tamano_mayor(), test_agarrar_aplica_agarrado_con_escape_de_acción() (+14 more)

### Community 13 - "test_legendary.py"
Cohesion: 0.10
Nodes (56): legendary_phase(), pj_legendary(), _contexto(), _data(), _dragon_con_ala_legendaria(), _estado(), _load(), test_cada_accion_omitida_avisa_con_monstruo_accion_y_motivo() (+48 more)

### Community 14 - "test_proficiency.py"
Cohesion: 0.09
Nodes (10): ability_check_bonus(), test_ability_check_bonus_delega_en_check_bonus(), test_ability_check_bonus_sin_metodo_check_bonus(), test_monstruo_no_tiene_level(), test_nivel_recortado_al_rango_1_20(), test_tabla_niveles(), test_to_hit_attack_bonus_fijo_manda(), test_to_hit_sin_competencia() (+2 more)

### Community 15 - "test_eldritch_knight.py"
Cohesion: 0.09
Nodes (52): eldritch_knight_prepared(), _sustituir_ataque_por_hechizo(), _ek(), _lista(), _orco(), _RngEspia, _RngQueExplota, _spell() (+44 more)

### Community 16 - "test_battlerager.py"
Cohesion: 0.16
Nodes (26): AttackModifiers, _accion_puas(), _ataque(), _barrer(), _bj(), _monstruo(), test_apply_anade_trait_y_accion_bonus(), test_apply_nivel_explicito_manda() (+18 more)

### Community 17 - "main.py"
Cohesion: 0.09
Nodes (24): CLI del simulador: `build_parser()`, Detalle por flag, Ejemplos, Flujo de `main()`, `--legendary-p`, `--legendary-points`, `--monster` / `-m`, Observaciones (para humanos y IA) (+16 more)

### Community 18 - "_samurai"
Cohesion: 0.10
Nodes (33): _capturador(), _contador_pick(), _enemigo(), _samurai(), _si(), test_con_el_pick_no_la_muerte_sigue_normal(), test_con_ventaja_puede_renunciar_y_hace_un_ataque_adicional(), test_el_ataque_adicional_no_gasta_los_ataques_de_la_accion() (+25 more)

### Community 19 - "AstralSelfFeatures"
Cohesion: 0.05
Nodes (10): _rasgo(), apply_astral_self(), AstralSelfFeatures, AwakenedAstralSelfAction, _contexto(), VisageBodyAction, test_activar_brazos_cuesta_pf_y_explota(), test_arms_propiedades_nivel_3() (+2 more)

### Community 20 - "test_zealot.py"
Cohesion: 0.06
Nodes (56): rage_damage(), test_rage_damage_tabla_phb(), test_retribucion_dania_al_atacante_con_el_dano_de_furia(), _decision(), espia(), _espiar_divine(), _fallos(), _forma() (+48 more)

### Community 21 - "RngMax"
Cohesion: 0.11
Nodes (34): _d20_fijo(), _explota(), _preparar(), _sin_segundo(), test_attack_roll_dispara_wails_tras_el_sneak(), test_destruir_trinket_no_gasta_uso(), test_fuera_del_turno_del_phantom_no_hay_rng(), test_opciones_incluyen_sin_wails_uso_y_trinket() (+26 more)

### Community 22 - "WildMagicFeatures"
Cohesion: 0.09
Nodes (7): _bolstering(), _en_30_pies(), _flores(), _infusion(), _pendiente(), _retribucion(), WildMagicFeatures

### Community 23 - "apply_barbarian"
Cohesion: 0.06
Nodes (53): apply_barbarian(), apply_beast(), SaveModifiers, _resultado(), test_apply_anade_acciones_de_furia(), test_apply_extra_attack_sin_ataques_no_explota(), test_apply_extra_attack_sustituye_ataques_por_multiataque(), test_apply_feral_instinct_nivel_7() (+45 more)

### Community 24 - "caster.py"
Cohesion: 0.14
Nodes (3): SpellcastingDef, PCSpellcasting, test_spellcastingdef_valida_la_progresión_y_expone_espacios()

### Community 25 - "apply_fighter"
Cohesion: 0.09
Nodes (32): apply_fighter(), test_sin_subclase_no_se_registra_la_accion_rally(), _pj_con_armas(), test_apply_class_fighter_sin_subclase_equivalente_a_apply_fighter(), test_apply_fighter_acepta_las_habilidades_de_la_lista(), test_apply_fighter_anade_el_rasgo_guerrero(), test_apply_fighter_asigna_salvaciones_de_fue_y_con(), test_apply_fighter_rechaza_habilidades_fuera_de_la_lista() (+24 more)

### Community 26 - "test_attach.py"
Cohesion: 0.14
Nodes (30): AttachOnHitEffect, desenganchar(), enganchador_de(), intentar_desenganche(), _ya_cegado_por(), ctx_attach(), pj_attach(), _atacar() (+22 more)

### Community 27 - "test_cavalier.py"
Cohesion: 0.10
Nodes (38): _bajo_ataque(), _cargar_main(), _defiende(), _parchea_ataque(), _parchea_warding(), test_el_flag_charge_p_llega_al_rasgo(), test_flag_charge_p_en_el_cli(), test_hold_the_line_con_decision_negativa_no_gasta_nada() (+30 more)

### Community 28 - "SaveDamage"
Cohesion: 0.14
Nodes (9): _check_fields(), _construir(), _error(), build_save_action(), SaveAction, AreaSaveAction, SaveDamage, _accion_salvacion() (+1 more)

### Community 29 - "spell_parser.py"
Cohesion: 0.06
Nodes (33): _avisar(), _condicion_con_salvacion(), _condiciones_de_frase(), _crear_spell(), _dados_hasta(), _elementos_por_nivel(), _elementos_totales(), _extender_tabla() (+25 more)

### Community 30 - "fighter.py"
Cohesion: 0.06
Nodes (27): action_surge_uses(), arcane_shot_options_known(), arcane_shot_uses(), cavalier_mark_extra_damage(), champion_crit_threshold(), _clamp(), eldritch_knight_cantrips(), fighter_extra_attacks_for() (+19 more)

### Community 31 - "pj_picaro"
Cohesion: 0.06
Nodes (79): rogue_weapon_mastery_count(), superior_mobility_bonus(), apply_rogue(), apply_scout(), apply_thief(), _accion(), test_cunning_action_hide_aparece_desde_nivel_2(), test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito() (+71 more)

### Community 32 - "roll_modifiers.py"
Cohesion: 0.05
Nodes (20): MultiattackAction, WeaponAttackAction, CombatantType, _habilitar_armas_naturales(), SuddenStrikeAction, _condiciones(), _eludir_ventaja(), fusionar_modo() (+12 more)

### Community 33 - "_trait"
Cohesion: 0.12
Nodes (39): second_wind_uses(), _check_fallada(), _fighter(), _objetivo(), _save_fallada(), _saving_nueva(), _second_wind(), test_action_surge_no_existe_en_nivel_1() (+31 more)

### Community 34 - "test_conditions.py"
Cohesion: 0.08
Nodes (55): Abilities, resolve_attack_range(), ctx_5(), _ataque(), _data(), _dragon_sintetico(), _duelo(), _ghoul_con_multiataque_de_garras() (+47 more)

### Community 35 - "puntos.py"
Cohesion: 0.15
Nodes (12): _assigned_names(), _call_name(), CallCollector, CallContext, _collect_consumers(), _hook_registry(), _implementations(), main() (+4 more)

### Community 36 - "_mon"
Cohesion: 0.11
Nodes (38): apply_wild_heart(), _mon(), _mods(), _pick_fijo(), espia(), test_apply_acepta_el_aspecto_de_nivel_6(), test_apply_anade_trait_sin_acciones(), test_apply_class_registra_wild_heart() (+30 more)

### Community 38 - "json"
Cohesion: 0.14
Nodes (10): _cache_path(), get_background(), _get_entry(), get_monster(), get_race(), get_spell(), get_trait(), MonsterNotFoundError (+2 more)

### Community 39 - "test_scout_sudden_strike.py"
Cohesion: 0.21
Nodes (17): _accion(), _preparar(), _sneak(), test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria(), test_golpe_repentino_es_accion_adicional(), test_golpe_repentino_no_existe_antes_del_nivel_17(), test_golpe_repentino_no_se_ofrece_sin_accion_adicional(), test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo() (+9 more)

### Community 40 - "inflict_damage"
Cohesion: 0.02
Nodes (66): Paquetes con fachada, assassinate_extra_damage(), wails_from_the_grave_dice(), CombatState, roll_dice(), parse_damage_type(), _actualizar_distancia(), _agrandado() (+58 more)

### Community 41 - "_revienta"
Cohesion: 0.16
Nodes (17): _amiga(), _parchea_campo(), _recibe(), test_el_protective_field_comparte_la_reaccion_del_turno(), test_el_protective_field_no_actua_con_cero_de_dano(), test_el_protective_field_no_actua_por_debajo_del_nivel_tres(), test_el_protective_field_no_baja_el_daño_de_cero(), test_el_protective_field_no_protege_a_un_enemigo() (+9 more)

### Community 42 - "ZealotFeatures"
Cohesion: 0.10
Nodes (7): apply_zealot(), _en_60_pies(), _es_aliado(), _reserva_dados(), ZealotFeatures, test_apply_anade_trait_y_dos_acciones_bonus(), test_apply_requiere_clase_barbara()

### Community 43 - "test_arcane_trickster.py"
Cohesion: 0.05
Nodes (55): arcane_trickster_cantrips(), arcane_trickster_prepared(), apply_arcane_trickster(), ArcaneTricksterFeatures, _trucos_iniciales(), _validar_hechizos(), _validar_trucos(), Arcane Focus (3) — dato sin efecto (+47 more)

### Community 44 - "attack_roll"
Cohesion: 0.27
Nodes (20): attack_roll(), pj_parry(), _arquero_parry(), _ataque(), _datos(), _fijar_d20(), espia(), _gladiador() (+12 more)

### Community 45 - "TelekineticMasterAction"
Cohesion: 0.15
Nodes (15): TelekineticMasterAction, TelekineticMasterAttackAction, _master(), test_el_ataque_adicional_exige_efecto_activo_y_bonus_libre(), test_el_ataque_adicional_usa_el_helper_de_ataque_del_motor(), test_el_efecto_de_telekinesis_solo_concede_el_ataque_adicional(), test_el_efecto_termina_con_el_dueno_incapacitado_o_muerto(), test_la_activacion_de_telekinetic_master_gasta_el_uso_gratuito() (+7 more)

### Community 46 - "test_mastermind_misdirection.py"
Cohesion: 0.09
Nodes (35): apply_mastermind(), Alta, DUDAS DE REGLA, Escenario dorado, Insightful Manipulator (9), Master of Intrigue (3), Mastermind (Pícaro, Xanathar's Guide to Everything), Rasgos (+27 more)

### Community 47 - "rogue/__init__.py"
Cohesion: 0.03
Nodes (20): apply_assassin(), AssassinFeatures, InquisitiveFeatures, ScoutFeatures, _assassin(), test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj(), test_infiltration_expertise_no_consume_rng(), test_infiltration_expertise_solo_desde_nivel_9() (+12 more)

### Community 48 - "AtaqueSustituido"
Cohesion: 0.18
Nodes (10): _sustituir_ataque(), AtaqueSustituido, Arcane Archer (XGE), test_sin_subclase_el_motor_no_consulta_sustituir_ataque(), _blanco(), _RasgoQueSustituye, _RasgoSinSustitucion, test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas() (+2 more)

### Community 49 - "test_magic_resistance.py"
Cohesion: 0.10
Nodes (31): save_modifiers(), _prueba(), _sal(), ctx_quieto(), pj(), _objetivo(), _spell_data(), _spellcasting() (+23 more)

### Community 50 - "attack_modifiers"
Cohesion: 0.25
Nodes (16): attack_modifiers(), _mods_objetivo(), _accion(), _preparar(), test_help_caduca_al_inicio_del_siguiente_turno_del_maestro(), test_help_da_ventaja_y_se_consume_en_la_primera_tirada(), test_help_marca_al_aliado_contra_el_enemigo(), test_help_no_se_ofrece_sin_aliado_capaz() (+8 more)

### Community 51 - "dorado_datos.py"
Cohesion: 0.22
Nodes (14): _canonico(), comparar(), _entradas(), _es_hechizo(), _es_monstruo(), generar(), _get_spell_local(), guardar() (+6 more)

### Community 52 - "test_giant.py"
Cohesion: 0.09
Nodes (14): apply_giant(), GiantFeatures, MightyImpelAction, _giant(), test_apply_anade_trait_y_accion(), test_apply_class_registra_giant(), test_apply_requiere_clase_barbara(), test_elemental_cleaver_imbuye_un_arma_al_entrar_en_furia() (+6 more)

### Community 53 - "test_beast.py"
Cohesion: 0.10
Nodes (59): _beast(), _en_furia(), _espiar_attack_roll(), spy(), _forma(), _monstruo(), _pj_con_cola(), _pj_con_garras() (+51 more)

### Community 54 - "test_extra_damage.py"
Cohesion: 0.19
Nodes (18): DamageRecorder, ctx_dano(), pj_dano(), _azer(), _datos(), _dragon(), _espiar_inflict(), test_al_impactar_se_infinge_tambien_el_daño_adicional() (+10 more)

### Community 57 - "apply_monk"
Cohesion: 0.07
Nodes (15): FlurryOfBlowsAction, apply_monk(), test_draconic_strike_sin_elementales_antes_nivel_3(), TestMonkDeflectAttacks, TestMonkDisciplinedSurvivor, TestMonkEmpoweredStrikes, TestMonkEvasion, TestMonkExtraAttack (+7 more)

### Community 59 - "test_champion.py"
Cohesion: 0.06
Nodes (48): umbral_critico(), _champion(), _fighter(), _parchea_d20(), _rally(), test_apply_champion_por_debajo_del_nivel_3_da_value_error(), test_apply_champion_sin_clase_guerrero_da_value_error(), test_apply_class_equivalente_a_apply_champion() (+40 more)

### Community 60 - "test_astral_self.py"
Cohesion: 0.08
Nodes (14): CheckModifiers, test_apply_astral_self_clase_incorrecta(), fake_apply(), test_apply_astral_self_equivale_a_apply_class(), test_apply_astral_self_registro(), test_body_derivado_solo_con_brazos_y_rostro(), test_body_propiedades_nivel_11(), test_brazos_no_se_ofrecen_si_ya_activos() (+6 more)

### Community 61 - "test_races.py"
Cohesion: 0.11
Nodes (22): Race, load_race(), parse_race(), _spells_from_description(), _fiendish_legacy(), _keen_senses(), test_apply_race_añade_competencias_fijas(), test_apply_race_con_habilidad_pedida() (+14 more)

### Community 62 - "test_death.py"
Cohesion: 0.16
Nodes (16): combat_finished(), living_teams(), pj_death(), _BonusQueAnota, _npc(), _RepresaliaMortal, test_el_ataque_que_remata_deja_el_objetivo_a_cero(), test_el_combate_termina_en_el_mismo_golpe_cuando_cae_el_ultimo_enemigo() (+8 more)

### Community 64 - "rage_uses"
Cohesion: 0.32
Nodes (4): _clamp(), extra_attacks_for(), rage_uses(), test_rage_uses_tabla_phb()

### Community 65 - "test_rune_knight.py"
Cohesion: 0.06
Nodes (44): _accion_storm(), _fuego(), _parchea_fuego(), _d20(), _piedra(), _rune(), test_activar_storm_gasta_un_uso_y_levanta_el_estado(), test_apply_class_y_apply_rune_knight_son_equivalentes() (+36 more)

### Community 66 - "rules/classes/__init__.py"
Cohesion: 0.08
Nodes (5): CavalierFeatures, apply_champion(), ChampionFeatures, apply_eldritch_knight(), EldritchKnightFeatures

### Community 67 - "ctx_runas"
Cohesion: 0.09
Nodes (27): giants_might_uses(), GiantsMightAction, _EspiaPrueba, _EspiaSalvacion, _giant_pj(), test_el_bonificador_de_la_consulta_se_suma_a_la_prueba(), test_el_bonificador_de_la_consulta_se_suma_a_la_salvacion(), _d20_fijo() (+19 more)

### Community 68 - "Soulknife (Pícaro, PHB 2024)"
Cohesion: 0.18
Nodes (10): Alta, Dados psiónicos, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Homing Strikes (9), Psi-Bolstered Knack (3), Psychic Blades (3) (+2 more)

### Community 69 - "test_thief_reflexes.py"
Cohesion: 0.16
Nodes (16): _EstadoCombate, _luchar(), _procesar_turnos_extra(), _turno(), _capturar_turnos(), _estado(), _ladron(), test_el_segundo_turno_es_completo_y_reinicia_la_reaccion() (+8 more)

### Community 70 - "test_wild_magic.py"
Cohesion: 0.09
Nodes (26): apply_wild_magic(), WildSurgeAction, _con_cola(), _con_efecto(), espia(), test_apply_anade_trait_y_accion(), test_apply_class_registra_wild_magic(), test_apply_requiere_clase_barbara() (+18 more)

### Community 71 - "test_area.py"
Cohesion: 0.21
Nodes (22): AreaTargeting, select_area_targets(), _default_targeting(), ctx_combat(), pj_area(), _area_action(), _npc(), _save_forzado() (+14 more)

### Community 72 - "ArcaneArcherFeatures"
Cohesion: 0.11
Nodes (4): ArcaneArcherFeatures, _ctx_con_rng(), _CtxConRng, _otros_enemigos()

### Community 73 - "test_condition_immunities.py"
Cohesion: 0.13
Nodes (15): ConditionAction, _ghoul(), _InmuneMientrasActivo, test_apply_condition_no_crea_instancia_si_el_objetivo_es_inmune(), test_apply_condition_no_cuenta_la_condicion_bloqueada_en_stats(), test_el_bando_pj_tambien_puede_ser_inmune(), test_el_cargador_carga_las_inmunidades_del_fixture(), test_el_rasgo_deja_de_bloquear_al_desactivarse() (+7 more)

### Community 74 - "test_battle_master.py"
Cohesion: 0.05
Nodes (99): roll_initiative(), _accion_feinting(), _accion_rally(), _atacado(), _atacado_dos_enemigos(), _bm(), _commanda(), _conoce_sweeping() (+91 more)

### Community 75 - "test_samurai.py"
Cohesion: 0.14
Nodes (13): fighting_spirit_uses(), apply_samurai(), test_apply_class_y_apply_samurai_son_equivalentes(), test_apply_samurai_exige_la_clase_guerrero(), test_apply_samurai_exige_nivel_minimo_tres(), test_el_bonus_proficiency_anade_una_habilidad_nueva(), test_el_elegant_courtier_concede_sab_desde_el_nivel_siete(), test_el_elegant_courtier_elige_int_o_cha_si_ya_tiene_sab() (+5 more)

### Community 76 - "Phantom (Pícaro, Tasha's Cauldron of Everything)"
Cohesion: 0.22
Nodes (8): Alta, Death's Friend (17), DUDAS DE REGLA, Escenario dorado, Phantom (Pícaro, Tasha's Cauldron of Everything), Rasgos, Tokens of the Departed (9), Whispers of the Dead (3)

### Community 77 - "TurnResources"
Cohesion: 0.13
Nodes (7): TurnResources, SpellAction, apply_concentration(), _tiene_estado(), _contexto_de_reaccion(), trigger_reaction(), test_solo_se_mantiene_una_concentracion()

### Community 78 - "test_inquisitive_fighting.py"
Cohesion: 0.18
Nodes (18): _dano(), _preparar(), test_el_picaro_ciego_no_tiene_objetivos(), test_la_accion_marca_al_ganar_la_prueba_enfrentada(), _skill(), test_la_accion_solo_es_elegible_con_un_enemigo_valido(), test_la_marca_expira_a_las_diez_rondas(), test_la_marca_habilita_sneak_attack_sin_ventaja() (+10 more)

### Community 79 - "run_combat"
Cohesion: 0.16
Nodes (23): run_combat(), _summarize_damage(), pj_multiattack(), _chimera_con_alternativas_sinteticas(), _data(), _load(), _raw_multiattack(), test_el_aliento_de_la_quimera_no_compite_como_accion_suelta() (+15 more)

### Community 80 - "random"
Cohesion: 0.33
Nodes (16): _decide(), test_antes_del_nivel_2_no_hay_decision_ni_rng(), test_en_turno_ajeno_no_decide(), test_frecuencia_0_5_es_aproximadamente_la_mitad_de_los_turnos(), test_las_reacciones_no_deciden_ni_reciben(), test_los_ataques_contra_el_no_tienen_ventaja_sin_decision(), test_misma_semilla_produce_las_mismas_decisiones(), serie() (+8 more)

### Community 81 - "_de"
Cohesion: 0.02
Nodes (24): ExtendRageAction, RageAction, _rasgo(), apply_battlerager(), BattleragerFeatures, _nuevo_ataque(), SpikedArmorAction, _armas_melee_de() (+16 more)

### Community 82 - "SamuraiFeatures"
Cohesion: 0.12
Nodes (4): fighting_spirit_temp_hp(), SamuraiFeatures, Samurai (XGE), test_tabla_fighting_spirit_temp_hp_por_nivel()

### Community 83 - "verificar.py"
Cohesion: 0.18
Nodes (12): _collected_tests(), _line_count(), main(), _python_files(), report(), capas_ok(), comprobar(), comprobar_baseline() (+4 more)

### Community 84 - "apply_condition"
Cohesion: 0.09
Nodes (47): ability_check(), apply_condition(), attempt_escapes(), EscapeCheck, test_ability_check_usa_el_bono_completo(), pj_guerrero500(), _ataque(), _data() (+39 more)

### Community 85 - "test_swashbuckler_panache.py"
Cohesion: 0.06
Nodes (33): PanacheAction, SwashbucklerFeatures, Alta, Datos sin efecto, DUDAS DE REGLA, Elegant Maneuver (13), Escenario dorado, Fancy Footwork (3) (+25 more)

### Community 86 - "test_backgrounds.py"
Cohesion: 0.17
Nodes (15): Background, load_background(), parse_background(), test_apply_background_añade_las_competencias(), test_apply_background_no_duplica_competencias_existentes(), test_apply_background_sin_competencias_es_inofensivo(), test_el_transfondo_no_toca_las_salvaciones(), test_load_background_descarga_solo_el_pedido() (+7 more)

### Community 87 - "PsiBulwarkAction"
Cohesion: 0.16
Nodes (17): bulwark_targets(), _elegibles_bulwark(), PsiBulwarkAction, effective_ac(), _bulwark(), test_bulwark_targets_es_el_mod_de_int_con_minimo_uno(), test_el_bulwark_bonifica_las_salvaciones_de_des_pero_no_las_otras(), _d20() (+9 more)

### Community 88 - "apply_save_damage"
Cohesion: 0.07
Nodes (18): _acciones_asequibles(), _contar_accion(), _contar_puntos(), _contar_resistencia(), _contexto_de(), legendary_resistance(), _presupuesto(), apply_save_damage() (+10 more)

### Community 89 - "Attack"
Cohesion: 0.08
Nodes (55): D20Result, RollMode, Attack, test_frenzy_solo_ataques_de_fuerza(), test_crushing_throw_no_se_paga_si_el_ataque_falla(), fijar(), espia(), test_crushing_throw_solo_en_arrojadiza_con_fue() (+47 more)

### Community 90 - "apply_phantom"
Cohesion: 0.09
Nodes (28): _proficiency_bonus(), tokens_of_the_departed_max(), wails_from_the_grave_uses(), apply_phantom(), _nombres_acciones(), test_apply_class_equivale_a_apply_phantom(), test_la_pregunta_al_espiritu_es_dato_sin_efecto(), test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia() (+20 more)

### Community 91 - "ActionSurgeAction"
Cohesion: 0.24
Nodes (3): ActionSurgeAction, SecondWindAction, _rasgo()

### Community 92 - "_con_estilo"
Cohesion: 0.23
Nodes (16): _con_estilo(), _enemigo(), _mods(), _RngSi, test_interception_con_un_aliado_no_baja_de_cero_el_daño(), test_interception_no_actúa_con_la_reacción_gastada(), test_interception_no_actúa_contra_un_no_aliado_ni_con_el_mismo_pj(), test_interception_reduce_el_daño_al_aliado_con_1d10_mas_pb() (+8 more)

### Community 93 - "condition_parser.py"
Cohesion: 0.09
Nodes (13): normalize_ability(), _auto_condition_effects(), _condition_from_phrase(), _dc_ability(), _duration_rounds(), _escape_condition_effects(), _failure_condition_effects(), has_condition_text() (+5 more)

### Community 94 - "PlayerCharacter"
Cohesion: 0.09
Nodes (29): _acumular_resultados(), _hp_metrics(), _limites_de_acciones(), _metricas_de_riesgo(), _percentil(), simulate(), PlayerCharacter, test_el_cuerpo_de_turno_extraido_no_cambia_run_combat() (+21 more)

### Community 95 - "BarbarianFeatures"
Cohesion: 0.13
Nodes (3): BarbarianFeatures, test_reckless_active_this_turn_refleja_el_estado(), test_las_armas_de_furia_no_distinguen_magical()

### Community 96 - "stub_salvacion"
Cohesion: 0.09
Nodes (44): _golpe(), _preparar(), _resultado(), test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(), test_death_strike_exige_sneak_attack_aplicado(), test_death_strike_no_duplica_si_supera_la_salvacion(), test_death_strike_no_existe_antes_del_nivel_17(), test_death_strike_no_se_consulta_fuera_de_la_ronda_1() (+36 more)

### Community 97 - "WildHeartFeatures"
Cohesion: 0.13
Nodes (4): _con_beneficio(), _en_5_pies(), _hostil(), WildHeartFeatures

### Community 98 - "test_psi_warrior.py"
Cohesion: 0.14
Nodes (15): _guardado(), _psi(), test_apply_psi_warrior_por_debajo_del_nivel_3_da_value_error(), test_guarded_mind_con_pick_no_no_purga_ni_gasta(), test_guarded_mind_concede_resistencia_psiquica_a_partir_del_nivel_10(), test_guarded_mind_no_actua_por_debajo_del_nivel_diez(), test_guarded_mind_purga_charmed_y_frightened_gastando_un_dado(), test_guarded_mind_sin_condicion_no_consulta_pick() (+7 more)

### Community 99 - "parse_traits"
Cohesion: 0.13
Nodes (11): _declara_uso(), _entradas(), parse_traits(), test_una_descripcion_no_interpretable_no_aporta_daño(), test_el_parry_de_una_ficha_sin_api_se_parsea_desde_el_srd(), test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad(), test_el_umbral_se_saca_de_cada_descripcion(), test_una_descripcion_no_interpretable_no_hace_nada() (+3 more)

### Community 100 - "dorado.py"
Cohesion: 0.13
Nodes (13): load_class_spell_list(), 6. Verificación escalonada, 6. Verificación escalonada (autorizada por el mantenedor solo para pasos de subclases del Rogue), test_un_hechizo_que_no_existe_se_omite_sin_romper_la_lista(), _get(), calcular(), _combatiente_subclase(), _combatientes() (+5 more)

### Community 101 - "_escudo_partida"
Cohesion: 0.15
Nodes (15): runic_shield_uses(), _escudo_partida(), _parchea_escudo(), _pick(), test_cloud_rune_sin_otro_enemigo_no_consulta_pick(), test_runic_shield_convierte_un_impacto_en_fallo(), test_runic_shield_gasta_la_reaccion_compartida(), test_runic_shield_no_actua_por_debajo_del_nivel_siete() (+7 more)

### Community 102 - "ActionType"
Cohesion: 0.04
Nodes (25): normalize_tool(), __dir__(), unerring_eye_uses(), DamageType, log_line(), proficiency_bonus(), sample(), valid_targets() (+17 more)

### Community 103 - "test_mastery.py"
Cohesion: 0.14
Nodes (26): _efectos_tras_tirada(), al_acertar(), al_fallar(), _cd_topple(), _log(), _nombre(), resolver_maestria(), ctx_mastery() (+18 more)

### Community 104 - "AttackRange"
Cohesion: 0.13
Nodes (15): AttackRange, test_elemental_cleaver_sube_a_2d6_en_el_nivel_14(), test_elemental_cleaver_suma_1d6_al_impactar(), fijo(), _decision(), test_topple_derriba_si_falla_la_salvacion_de_con(), test_topple_no_derriba_si_supera_la_salvacion(), test_topple_no_exige_furia_activa() (+7 more)

### Community 105 - "TODO — DnDBalancer / dnd_sim"
Cohesion: 0.10
Nodes (18): spell_slots_for(), test_spell_slots_for_con_progresión_desconocida_es_un_value_error(), test_spell_slots_for_devuelve_la_tupla_sin_ceros_finales(), test_spell_slots_for_sin_espacios_por_debajo_del_minimo(), DUDAS DE REGLA, Fighter: cómo añadir una subclase, Fighter: pendientes reales, Grafo y verificacion (+10 more)

### Community 106 - "consumir_marcas"
Cohesion: 0.20
Nodes (17): consumir_marcas(), _marca_con(), _marcado(), _mods(), _RngSi, test_incapacitado_el_marcador_anula_la_marca(), test_la_marca_caduca_en_la_ronda_indicada(), test_la_marca_no_se_consume_y_no_aplica_al_atacar_al_marcador() (+9 more)

### Community 107 - "test_magical.py"
Cohesion: 0.14
Nodes (18): _cache_data(), _spell_data(), _spellcasting(), test_ataque_con_magical_true_tambien_se_reduce_contra_el_ghost(), test_ataque_magico_contra_un_bárbaro_en_furia_se_reduce_a_la_mitad(), test_el_log_del_ataque_dice_dano_no_magico(), test_el_proyectil_magico_dana_completo_al_ghost(), test_inflict_damage_registra_la_bandera_magical() (+10 more)

### Community 108 - "helpers/__init__.py"
Cohesion: 0.10
Nodes (35): hoja_psiquica(), _golpe(), test_sneak_attack_anade_dados_con_ventaja(), test_sneak_attack_aplica_con_aliado_capaz(), test_sneak_attack_duplica_dados_en_critico(), test_sneak_attack_no_aplica_a_hechizos(), test_sneak_attack_no_aplica_con_desventaja(), test_sneak_attack_no_aplica_sin_ventaja_ni_aliados() (+27 more)

### Community 109 - "load_monster"
Cohesion: 0.09
Nodes (23): _armor_class_value(), load_monster(), _ogre_data(), test_armor_class_as_list(), test_armor_class_as_number(), test_armor_class_helper(), test_cache_avoids_second_network(), test_load_monster_maps_ogre() (+15 more)

### Community 110 - "DnD Sim"
Cohesion: 0.18
Nodes (10): Características, CLI, Como biblioteca, DnD Sim, Ejemplos, Estructura del proyecto, Instalación, Requisitos (+2 more)

### Community 111 - "loader.py"
Cohesion: 0.04
Nodes (49): doblar_dados(), parse_attach_effects(), parse_condition_effects(), parse_range_type(), _warn_excluded_conditions(), _warn_unmodelled_conditions(), _coincide_nombre(), _con_nombre_limpio() (+41 more)

### Community 112 - "_ctx"
Cohesion: 0.23
Nodes (17): WarriorHealAction, test_life_giving_solo_con_furia_activa(), test_vitality_surge_no_se_activa_por_debajo_del_nivel_3(), _wild(), _accion(), test_fanatical_no_activo_sin_furia(), test_nivel_3_no_recibe_rasgos_superiores(), test_warrior_curacion_gasta_un_dado_y_suma_pv() (+9 more)

### Community 113 - "apply_inquisitive"
Cohesion: 0.14
Nodes (20): apply_inquisitive(), _dano(), _preparar(), test_eye_for_weakness_no_apila_si_falta_el_sneak(), test_eye_for_weakness_no_aplica_a_nivel_16(), test_eye_for_weakness_no_aplica_a_otro_objetivo(), test_eye_for_weakness_no_aplica_sin_marca(), test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite() (+12 more)

### Community 114 - "pj_lanzador"
Cohesion: 0.25
Nodes (16): construir_acciones(), estadisticas_lanzador(), pj_lanzador(), _caster(), _enemigo(), test_apply_class_con_la_clase_falsa_crea_espacios_y_acciones(), test_en_run_combat_el_pj_lanzador_gasta_espacios_sin_excederlos(), test_la_cd_del_pj_es_8_mas_pb_mas_mod_y_el_ataque_pb_mas_mod() (+8 more)

### Community 115 - "RuneInvokeAction"
Cohesion: 0.18
Nodes (12): RuneInvokeAction, _invocada(), test_frost_invocado_suma_dos_a_fue_y_con_en_pruebas_y_salvaciones(), test_hill_concede_resistencia_bpc_no_acumula_y_se_revoca_al_reset(), test_las_distancias_de_las_runas_son_dato_sin_efecto(), test_las_pruebas_caracteristicas_de_storm_son_dato_sin_efecto(), test_las_runas_despertadas_son_dato_sin_efecto(), test_master_of_runes_da_cinco_runas_y_dos_usos_desde_el_nivel_15() (+4 more)

### Community 116 - "test_soulknife_blades.py"
Cohesion: 0.20
Nodes (13): PsychicBladeBonusAction, _preparar(), test_atacar_con_otra_arma_no_habilita_la_adicional(), test_con_una_sola_arma_el_pick_no_consume_rng(), test_la_adicional_ataca_con_1d4_y_elige_objetivo(), test_la_adicional_no_cambia_la_lista_del_picaro_base(), test_la_adicional_no_se_ofrece_sin_accion_adicional_libre(), test_la_adicional_no_se_ofrece_sin_haber_atacado_con_la_hoja() (+5 more)

### Community 117 - "test_enlarge.py"
Cohesion: 0.20
Nodes (18): _accion(), _ataque(), _datos(), _duergar(), _ogro(), _spell_data(), _spy_roll_dice(), test_el_duergar_agrandado_tira_sus_dados_duplicados() (+10 more)

### Community 118 - "psionic_dice_count"
Cohesion: 0.24
Nodes (18): psionic_dice_count(), _ataca(), _bajo_golpe(), _parchea_golpe(), test_el_ataque_adicional_no_activa_psionic_strike_mas_de_una_vez(), test_el_dado_del_psionic_strike_sigue_la_regla_de_criticos_del_motor(), test_el_empuje_de_10_ft_de_telekinetic_thrust_es_dato_sin_efecto(), test_el_flag_de_psionic_strike_se_reinicia_cada_turno() (+10 more)

### Community 119 - "test_cunning_strike.py"
Cohesion: 0.20
Nodes (14): _elegir(), _preparar(), test_cunning_strike_no_existe_antes_del_nivel_5(), test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(), test_cunning_strike_sin_efecto_no_aplica_nada(), test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(), test_improved_cunning_strike_permite_dos_efectos(), test_los_dados_pagados_se_restan_antes_de_tirar() (+6 more)

### Community 120 - "Monster"
Cohesion: 0.05
Nodes (80): Monster, apply_arcane_archer(), CurvingShotAction, _arco(), _arquero(), _curving(), _disparo(), test_accion_curving_se_anade_desde_el_nivel_7() (+72 more)

### Community 121 - "test_scout_ambush_master.py"
Cohesion: 0.31
Nodes (14): _golpear(), _preparar(), test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca(), test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13(), test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout(), test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1(), test_ambush_master_marca_aunque_el_golpe_no_cause_dano(), test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13() (+6 more)

### Community 122 - "test_phantom_ghost_walk.py"
Cohesion: 0.28
Nodes (16): _accion(), _preparar(), test_ghost_walk_caduca_a_las_100_rondas(), test_ghost_walk_da_desventaja_a_los_ataques_contra_el_phantom(), test_ghost_walk_gasta_primero_el_uso_libre(), test_ghost_walk_gasta_un_trinket_si_no_queda_uso_libre(), test_ghost_walk_no_consume_rng_al_ofrecerse(), test_ghost_walk_no_da_desventaja_sin_activar() (+8 more)

### Community 123 - "pathlib"
Cohesion: 0.14
Nodes (11): build_registry(), hits_for(), read(), scan(), transform_file(), write(), capa_de(), main() (+3 more)

### Community 124 - "test_hechizos_pj.py"
Cohesion: 0.18
Nodes (19): preparar_hechizos(), _muestrear(), _def_a5(), _get_spell_fixture(), _hechizo(), _lista(), test_exceder_el_conteo_de_la_tabla_es_un_value_error(), test_la_lista_de_clase_se_parsea_con_nivel_y_escuela() (+11 more)

### Community 125 - "CombatContext"
Cohesion: 0.09
Nodes (8): actor_is_alive(), CombatContext, _en_accion_de_ataque(), _living_enemies(), _log(), HealAction, _romper_invisibilidad_al_lanzar(), SpellStateAction

### Community 126 - "test_loader_actions.py"
Cohesion: 0.19
Nodes (15): is_area_action(), _area_action(), _data(), _load(), _raw_action(), test_accion_con_dc_sin_dano_carga_como_condition_action(), test_accion_con_usage_desconocido_se_omite(), test_aliento_mapeado_a_area_con_recarga() (+7 more)

### Community 127 - "test_undead_fortitude.py"
Cohesion: 0.24
Nodes (12): _datos(), _salva(), test_a_un_zombi_ya_caido_no_le_vuelven_a_salvar(), test_el_danyo_radiante_no_da_salvacion(), test_el_zombi_carga_su_undead_fortitude_con_su_dc(), test_la_cd_es_cinco_mas_el_danyo_recibido(), test_la_salvacion_puede_salvarlo_o_no(), test_queda_a_un_pv_y_lo_registra_en_el_log() (+4 more)

### Community 128 - "test_ancestral_guardian.py"
Cohesion: 0.09
Nodes (30): apply_ancestral_guardian(), _ataque_fijo(), _danio_al_aliado(), _escudo(), _esperado(), test_apply_anade_trait_con_nivel(), test_apply_requiere_clase_barbara(), test_daño_del_marcado_a_terceros_se_resiste() (+22 more)

### Community 129 - "combat/__init__.py"
Cohesion: 0.26
Nodes (9): _datos(), _jabali(), test_el_jabali_carga_su_relentless_con_umbral_y_uso(), test_relentless_no_necesita_contexto_ni_rng(), test_reset_reestablece_el_umbral_y_los_usos(), test_solo_puede_salvarse_una_vez_por_combate(), test_un_combate_completo_usa_relentless(), test_un_danyo_dentro_del_umbral_lo_deja_a_un_pv() (+1 more)

### Community 130 - "AGENTS.md — DnDBalancer / dnd_sim"
Cohesion: 0.22
Nodes (8): §2 Invariantes del plan (no negociables), §3 Reglas del proyecto, §4 Disciplina de contexto (ahorro de tokens), §6 Reglas de habilidades (resumen; texto completo en el prompt), §7 Registro y pendientes, AGENTS.md — DnDBalancer / dnd_sim, Invariante del simulador, Verificacion al cerrar cada paso

### Community 131 - "PatientDefenseAction"
Cohesion: 0.18
Nodes (4): _contexto(), MartialArtsBonusAction, PatientDefenseAction, TestMonkPatientDefense

### Community 132 - "test_soulknife_knack.py"
Cohesion: 0.25
Nodes (13): _preparar(), _resultado(), test_knack_exito_gasta_un_dado_y_supera_la_prueba(), test_knack_fallo_no_gasta_el_dado(), test_knack_no_consume_rng_sin_contexto(), test_knack_no_se_ofrece_bajo_nivel_3(), test_knack_rechazado_no_gasta_dado_ni_tira(), test_knack_sin_dados_no_consume_rng() (+5 more)

### Community 133 - "apply_psi_warrior"
Cohesion: 0.13
Nodes (6): apply_psi_warrior(), PsiWarriorFeatures, test_apply_class_equivalente_a_apply_psi_warrior(), test_apply_psi_warrior_sin_clase_guerrero_da_value_error(), test_guarded_mind_no_acumula_la_resistencia_si_ya_la_tenia(), _trait()

### Community 135 - "test_pack_tactics.py"
Cohesion: 0.33
Nodes (11): _datos(), _lobo(), _mods_con_estado(), _mordisco(), test_con_aliados_la_ventaja_se_sortea(), test_el_lobo_carga_su_pack_tactics(), test_pack_tactics_actua_en_un_combate_completo(), test_sin_aliados_no_hay_sorteo_ni_ventaja() (+3 more)

### Community 136 - "apply_class"
Cohesion: 0.06
Nodes (22): apply_class(), normalize_class_name(), _params_de(), SubclassDef, test_apply_class_nivel_2_da_value_error(), test_registro_de_subclase_requiere_nivel_3(), test_apply_ascendant_dragon_clase_incorrecta(), fake_apply() (+14 more)

### Community 137 - "test_arquitectura.py"
Cohesion: 0.27
Nodes (5): Cómo comprobar que todo sigue en orden, _capa(), _modulo_y_paquete(), test_las_capas_no_se_miran_hacia_arriba(), test_las_excepciones_siguen_existiendo()

### Community 138 - "build_spell_actions"
Cohesion: 0.23
Nodes (9): build_spell_actions(), _uso_de_entrada(), _desde_fixture(), _monstruo_lanzador(), test_gastar_un_uso_no_afecta_a_los_otros_hechizos(), test_la_reaccion_gasta_su_uso_propio(), test_max_spell_level_limita_el_nivel_cargado(), test_se_cargan_hechizos_de_todos_los_niveles_con_uso_propio() (+1 more)

### Community 139 - "test_world_tree.py"
Cohesion: 0.07
Nodes (15): apply_world_tree(), _cd_ataque(), _en_10_pies(), WorldTreeFeatures, _elige_candidato(), espia(), test_apply_anade_trait_sin_accion_propia(), test_apply_class_registra_world_tree() (+7 more)

### Community 140 - "test_phantom_deaths_friend.py"
Cohesion: 0.25
Nodes (12): _preparar(), test_deaths_friend_aplica_resistencias_por_separado(), test_deaths_friend_el_trinket_inicial_permite_wails_sin_uso(), test_deaths_friend_empieza_el_combate_con_un_trinket(), test_deaths_friend_no_da_trinket_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_antes_del_nivel_17(), test_deaths_friend_no_dana_al_primero_si_no_se_usa_wails(), test_deaths_friend_reset_vuelve_a_dejar_un_trinket() (+4 more)

### Community 141 - "apply_rune_knight"
Cohesion: 0.10
Nodes (22): rune_uses(), runes_known_count(), apply_rune_knight(), _nube_partida(), _parchea_nube(), _runas_sin_fuego(), test_aplicar_con_nivel_inferior_a_tres_da_error(), test_aplicar_sin_clase_guerrero_da_error() (+14 more)

### Community 143 - "test_traits.py"
Cohesion: 0.10
Nodes (28): _avisar_ganchos_de_turno(), pj_guerrero_sin_arma(), _atacante(), _ataque_melee(), _datos(), _RasgoDePrueba, _RasgoDeSalvacion, _sahuagin() (+20 more)

### Community 144 - "apply_soulknife"
Cohesion: 0.07
Nodes (28): apply_soulknife(), PsychicVeilAction, SoulknifeFeatures, Psychic Veil (13), _nombres_acciones(), _rasgo(), test_apply_class_soulknife_equivale_a_apply_soulknife(), test_psionic_power_es_dato_sin_efecto_fuera_de_los_dados() (+20 more)

### Community 145 - "test_martial_advantage.py"
Cohesion: 0.32
Nodes (11): pj_guerrero_sin_armas(), _datos(), _espada(), _hobgoblin(), test_con_aliados_el_daño_extra_es_aleatorio(), test_el_daño_extra_aparece_en_el_log_del_ataque(), test_el_daño_extra_entra_en_el_ataque_y_se_resiste(), test_el_hobgoblin_carga_su_martial_advantage() (+3 more)

### Community 146 - "traits/__init__.py"
Cohesion: 0.04
Nodes (21): DamageTransfer, _empuna_arma_melee(), HeatedBody, Parry, TurnResistance, _ve_al_atacante(), aliados_capaces(), BloodFrenzy (+13 more)

### Community 147 - "test_storm_herald.py"
Cohesion: 0.08
Nodes (38): SaveResult, _fijar_fallo_reaccion(), falla(), _fijar_salvacion(), espia(), _herald(), test_apply_anade_trait_y_accion(), test_apply_class_registra_los_tres_entornos() (+30 more)

### Community 148 - "test_azer.py"
Cohesion: 0.24
Nodes (15): _ataque_melee(), _ataque_ranged(), _azer(), _datos(), _rasgo(), test_ataque_a_distancia_no_dispara_la_represalia(), test_cada_impacto_dispara_su_propia_represalia(), test_el_azer_carga_su_rasgo_heated_body() (+7 more)

### Community 149 - "apply_battle_master"
Cohesion: 0.12
Nodes (14): maneuvers_known_count(), apply_battle_master(), test_apply_battle_master_exige_la_clase_fighter(), test_apply_battle_master_requiere_nivel_3(), test_apply_class_equivalente_a_apply_battle_master(), test_kwarg_con_las_maniobras_de_reaccion_de_sesion_2_es_valido(), test_kwarg_con_recuento_equivocado_da_value_error(), test_kwarg_de_maniobras_explicitas_valido() (+6 more)

### Community 150 - "SpellSlots"
Cohesion: 0.19
Nodes (7): SpellSlots, test_al_agotar_un_nivel_las_ofertas_superiores_siguen_disponibles(), test_combatant_reset_restaura_los_espacios_del_pj_lanzador(), test_gastar_un_espacio_agotado_es_un_value_error(), test_la_sobrecarga_elige_entre_los_espacios_disponibles_con_pick(), test_reset_rellena_los_espacios_igual_que_al_crearlos(), test_un_truco_no_gasta_espacio_y_un_hechizo_de_nivel_1_si()

### Community 152 - "Way of the Astral Self (Monje, Tasha's Cauldron of Everything)"
Cohesion: 0.12
Nodes (14): Activación, Arms of the Astral Self (3), Awakened Astral Self (17), Body of the Astral Self (11), Datos sin efecto, DUDAS DE REGLA, Efectos mientras están activos, Escenario dorado (+6 more)

### Community 153 - "Arquitectura de `dnd_sim`"
Cohesion: 0.29
Nodes (7): Arquitectura de `dnd_sim`, Carpetas, Clases, subclases y hechizos: detalle, Excepción única admitida, Guaridas: política fija, Imports diferidos, Reglas de dependencia

### Community 154 - "_ataque_carga"
Cohesion: 0.18
Nodes (12): _ataque_carga(), _carga(), test_ferocious_charger_cd_es_ocho_mas_pb_mas_fuerza(), test_ferocious_charger_con_p_medio_tira_un_random(), test_ferocious_charger_el_flag_se_reinicia_cada_turno(), test_ferocious_charger_nivel_14_no_actua_sin_rng(), test_ferocious_charger_p_cero_no_carga_sin_rng(), test_ferocious_charger_p_uno_carga_siempre_con_impacto_cuerpo_a_cuerpo() (+4 more)

### Community 155 - "argparse"
Cohesion: 0.20
Nodes (8): generar(), main(), _nombres_publicos(), _primera_frase(), _funciones(), _lineas_fichero(), main(), medir()

### Community 158 - "apply_cavalier"
Cohesion: 0.15
Nodes (13): cavalier_mark_uses(), warding_maneuver_uses(), apply_cavalier(), _cavalier(), test_apply_cavalier_exige_la_clase_fighter(), test_apply_cavalier_requiere_nivel_3(), test_apply_class_equivalente_a_apply_cavalier(), test_bonus_proficiency_anade_una_habilidad_no_conocida() (+5 more)

### Community 159 - "Condition"
Cohesion: 0.13
Nodes (27): _as_condition(), _condicion_bloqueada(), Condition, pj_con_espada(), test_el_enum_no_contiene_condiciones_excluidas(), _accion(), _ataque(), _datos() (+19 more)

### Community 160 - "Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)"
Cohesion: 0.12
Nodes (15): Ascendant Aspect (17), Augment Breath, Blindsight, Breath of the Dragon (3 y 11), Decisiones de diseño, Draconic Disciple (3), Draconic Presence, DUDAS DE REGLA (+7 more)

### Community 162 - "Scout (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.20
Nodes (9): Alta, Ambush Master (13), DUDAS DE REGLA, Escenario dorado, Rasgos, Scout (Pícaro, Xanathar's Guide to Everything), Skirmisher (3), Superior Mobility (9) (+1 more)

### Community 163 - "dnd_sim/__init__.py"
Cohesion: 0.04
Nodes (25): ability_mod(), d20(), roll_d20(), _clean(), normalize_skill(), skill_ability(), _add(), _skill_name() (+17 more)

### Community 164 - "PJSpellAction"
Cohesion: 0.18
Nodes (6): PJSpellAction, hechizo_soportado(), _legal(), Eldritch Knight (Guerrero, PHB 2024), Hechizos de PJ (PHB 2024), Hechizos de PJ: cómo añadir una clase lanzadora

### Community 165 - "ctx_recursos"
Cohesion: 0.15
Nodes (9): _action_surge(), test_action_surge_como_maximo_un_vez_por_turno(), test_action_surge_ejecutada_restaura_la_accion_y_gasta_un_uso(), test_action_surge_no_es_elegible_si_la_accion_no_se_ha_gastado(), test_action_surge_no_es_elegible_si_la_bonus_ya_se_gasto(), test_action_surge_no_es_elegible_sin_usos(), test_la_sustitucion_de_tactical_master_solo_dura_ese_ataque(), test_tactical_master_nivel_9_elige_entre_original_push_sap_slow() (+1 more)

### Community 166 - "aplicar_lanzamiento"
Cohesion: 0.24
Nodes (11): aplicar_lanzamiento(), _def_mago_falso(), _guerrero(), _lista_a6(), _oleada(), _registrar_mago_falso(), _apply(), test_la_accion_extra_de_oleada_no_puede_lanzar_un_hechizo_del_pj() (+3 more)

### Community 167 - "test_assassin_primera_ronda.py"
Cohesion: 0.26
Nodes (15): _golpe_forzado(), _politica_simple(), _preparar(), test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1(), test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo(), test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo(), test_assassinate_no_anade_extra_en_ronda_2(), test_assassinate_no_consume_rng() (+7 more)

### Community 168 - "check_modifiers"
Cohesion: 0.29
Nodes (8): check_modifiers(), _pj(), test_steady_eye_da_ventaja_en_percepcion_e_investigacion(), test_steady_eye_no_afecta_a_otras_habilidades(), test_steady_eye_no_afecta_a_otros_combatientes(), test_steady_eye_solo_desde_nivel_9(), test_agrandado_da_ventaja_en_pruebas_y_salvaciones_de_fuerza(), test_check_modifiers_pasa_la_habilidad_a_los_rasgos()

### Community 178 - "test_assassin_envenom.py"
Cohesion: 0.38
Nodes (10): _envenenar(), _preparar(), test_envenom_anade_2d6_si_falla_la_salvacion_inicial(), test_envenom_ignora_la_resistencia_al_veneno(), test_envenom_no_anade_nada_si_supera_la_salvacion(), test_envenom_no_dana_si_la_repeticion_tiene_exito(), test_envenom_no_ignora_la_inmunidad_al_veneno(), test_envenom_se_repite_en_cada_fallo_de_la_salvacion() (+2 more)

### Community 190 - "_especial"
Cohesion: 0.33
Nodes (11): _accion_marca(), _especial(), _pick_sin_decision(), test_el_ataque_especial_no_gasta_un_uso_ni_la_reaccion(), test_el_ataque_especial_no_suma_dano_extra_si_falla(), test_el_ataque_especial_se_arma_cuando_el_marcado_dana_a_un_tercero(), test_el_ataque_especial_solo_vale_en_el_siguiente_turno(), test_el_ataque_especial_suma_el_dano_extra_si_impacta() (+3 more)

### Community 193 - "DodgeAction"
Cohesion: 0.20
Nodes (5): _agarrando(), _condiciones(), DodgeAction, _orden_tamano(), test_esquivar_activa_el_estado_y_bloquea_la_siguiente_utilitaria()

### Community 194 - "multiattack_parser.py"
Cohesion: 0.25
Nodes (3): extract_multiattack_alternatives(), _norm_name(), _opcion_a_entrada()

### Community 195 - "Inquisitive (Pícaro, Xanathar's Guide to Everything)"
Cohesion: 0.22
Nodes (8): Alta, DUDAS DE REGLA, Escenario dorado, Inquisitive (Pícaro, Xanathar's Guide to Everything), Insightful Fighting (3), Rasgos, Steady Eye (9), Unerring Eye (13)

### Community 196 - "test_monk_tablas.py"
Cohesion: 0.04
Nodes (29): breath_augmented_cone_size(), breath_augmented_damage_die(), breath_augmented_line_size(), breath_cone_size(), breath_damage_dice(), breath_damage_die(), breath_line_size(), breath_uses_per_combat() (+21 more)

### Community 197 - "Thief (Pícaro, PHB 2024)"
Cohesion: 0.17
Nodes (11): Alta, Datos sin efecto, DUDAS DE REGLA, Escenario dorado, Fast Hands (3), Rasgos, Second-Story Work (3), Supreme Sneak (9) — Golpe Furtivo (Stealth Attack) (+3 more)

### Community 198 - "Receta para añadir una subclase del Rogue"
Cohesion: 0.22
Nodes (8): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 4. Convenciones del simulador, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Rogue

### Community 199 - "Receta para añadir una subclase del Monk"
Cohesion: 0.25
Nodes (7): 1. Entorno, 2. Reglas de trabajo, 3. Patrón de código, 5. Pasos tipo, 7. Cierre (checklist), 8. Trampas de tests, Receta para añadir una subclase del Monk

### Community 200 - "psionic_die_sides"
Cohesion: 0.29
Nodes (3): psionic_die_sides(), test_el_tamano_del_dado_psionico_es_d6_d8_d10_o_d12_segun_el_nivel(), test_dados_psionicos_siguen_la_tabla_del_psi_warrior()

### Community 201 - "parse_spellcasting"
Cohesion: 0.29
Nodes (4): parse_spellcasting(), test_el_lanzador_se_lee_de_los_actions(), test_initialize_slots_usa_la_tabla_local_de_un_lanzador_completo(), test_un_monstruo_sin_lanzar_hechizos_no_tiene_estado()

### Community 203 - "ClassDef"
Cohesion: 0.47
Nodes (4): ClassDef, register_class(), test_subclase_de_otra_clase_da_value_error(), test_una_clase_sin_lanzamiento_no_cambia_al_combatiente()

### Community 218 - "AscendantDragonFeatures"
Cohesion: 0.05
Nodes (16): apply_ascendant_dragon(), AscendantDragonFeatures, AspectOfTheWyrmAction, _contexto(), _elegir_tipo_elemental(), Implementación, Registro, test_apply_ascendant_dragon_registro() (+8 more)

## Knowledge Gaps
- **51 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Condition` connect `Condition` to `test_skills.py`, `pick`, `test_berserker.py`, `RuneKnightFeatures`, `RogueFeatures`, `test_superior_invisibility.py`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_eldritch_knight.py`, `_samurai`, `RngMax`, `test_attach.py`, `test_cavalier.py`, `spell_parser.py`, `pj_picaro`, `roll_modifiers.py`, `test_conditions.py`, `_mon`, `inflict_damage`, `test_arcane_trickster.py`, `attack_roll`, `TelekineticMasterAction`, `rogue/__init__.py`, `test_magic_resistance.py`, `attack_modifiers`, `test_giant.py`, `test_beast.py`, `apply_monk`, `test_champion.py`, `test_rune_knight.py`, `rules/classes/__init__.py`, `ctx_runas`, `ArcaneArcherFeatures`, `test_condition_immunities.py`, `test_battle_master.py`, `test_samurai.py`, `TurnResources`, `test_inquisitive_fighting.py`, `_de`, `SamuraiFeatures`, `apply_condition`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `condition_parser.py`, `PlayerCharacter`, `BarbarianFeatures`, `stub_salvacion`, `WildHeartFeatures`, `test_psi_warrior.py`, `ActionType`, `test_mastery.py`, `AttackRange`, `consumir_marcas`, `helpers/__init__.py`, `loader.py`, `pj_lanzador`, `test_enlarge.py`, `psionic_dice_count`, `test_cunning_strike.py`, `Monster`, `test_phantom_ghost_walk.py`, `test_hechizos_pj.py`, `test_loader_actions.py`, `apply_psi_warrior`, `test_pack_tactics.py`, `test_world_tree.py`, `apply_rune_knight`, `test_traits.py`, `apply_soulknife`, `traits/__init__.py`, `test_storm_herald.py`, `_ataque_carga`, `ThiefFeatures`, `dnd_sim/__init__.py`, `test_assassin_primera_ronda.py`, `check_modifiers`, `test_assassin_envenom.py`, `DodgeAction`, `.has`, `AscendantDragonFeatures`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 422 inferred relationships involving `_ctx()` (e.g. with `test_inflict_damage_pasa_por_la_fase_1b()` and `test_spirit_shield_condiciones()`) actually correct?**
  _`_ctx()` has 422 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_skills.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05224963715529753 - nodes in this community are weakly interconnected._
- **Why does `pick()` connect `pick` to `AGENTS.md — DnDBalancer / dnd_sim`, `PatientDefenseAction`, `RuneKnightFeatures`, `apply_psi_warrior`, `RogueFeatures`, `test_lair.py`, `test_world_tree.py`, `test_utility.py`, `test_legendary.py`, `apply_soulknife`, `traits/__init__.py`, `AstralSelfFeatures`, `apply_battle_master`, `WildMagicFeatures`, `caster.py`, `Arquitectura de `dnd_sim``, `apply_fighter`, `Way of the Astral Self (Monje, Tasha's Cauldron of Everything)`, `MastermindFeatures`, `apply_cavalier`, `roll_modifiers.py`, `ThiefFeatures`, `test_conditions.py`, `dnd_sim/__init__.py`, `PJSpellAction`, `BeastFeatures`, `Way of the Ascendant Dragon (Monje, Fizban's Treasury of Dragons)`, `inflict_damage`, `ZealotFeatures`, `test_mastermind_misdirection.py`, `rogue/__init__.py`, `test_giant.py`, `apply_monk`, `rules/classes/__init__.py`, `Inquisitive (Pícaro, Xanathar's Guide to Everything)`, `test_monk_tablas.py`, `Soulknife (Pícaro, PHB 2024)`, `Thief (Pícaro, PHB 2024)`, `test_area.py`, `ArcaneArcherFeatures`, `test_condition_immunities.py`, `Receta para añadir una subclase del Rogue`, `test_samurai.py`, `.execute`, `TurnResources`, `Phantom (Pícaro, Tasha's Cauldron of Everything)`, `test_wild_magic.py`, `_de`, `SamuraiFeatures`, `apply_condition`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `AscendantDragonFeatures`, `WildHeartFeatures`, `ActionType`, `test_mastery.py`, `AttackRange`, `TODO — DnDBalancer / dnd_sim`, `test_soulknife_blades.py`, `Monster`, `CombatContext`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 205 inferred relationships involving `Condition` (e.g. with `_auto_condition_effects()` and `_condition_from_phrase()`) actually correct?**
  _`Condition` has 205 INFERRED edges - model-reasoned connections that need verification._
- **Should `pick` be split into smaller, more focused modules?**
  _Cohesion score 0.01825870646766169 - nodes in this community are weakly interconnected._
- **Why does `Monster` connect `Monster` to `pytest`, `test_superior_invisibility.py`, `Rune Knight (TCE)`, `test_lair.py`, `test_spells.py`, `test_utility.py`, `test_legendary.py`, `test_proficiency.py`, `test_eldritch_knight.py`, `test_battlerager.py`, `_samurai`, `RngMax`, `apply_fighter`, `test_attach.py`, `test_cavalier.py`, `pj_picaro`, `_trait`, `test_conditions.py`, `_mon`, `test_scout_sudden_strike.py`, `inflict_damage`, `_revienta`, `attack_roll`, `TelekineticMasterAction`, `test_mastermind_misdirection.py`, `AtaqueSustituido`, `test_magic_resistance.py`, `attack_modifiers`, `test_beast.py`, `test_champion.py`, `test_death.py`, `test_rune_knight.py`, `ctx_runas`, `test_thief_reflexes.py`, `test_area.py`, `test_condition_immunities.py`, `test_battle_master.py`, `test_samurai.py`, `test_inquisitive_fighting.py`, `apply_condition`, `test_swashbuckler_panache.py`, `PsiBulwarkAction`, `Attack`, `apply_phantom`, `PlayerCharacter`, `stub_salvacion`, `test_psi_warrior.py`, `parse_traits`, `_escudo_partida`, `ActionType`, `test_mastery.py`, `AttackRange`, `consumir_marcas`, `test_magical.py`, `helpers/__init__.py`, `load_monster`, `loader.py`, `apply_inquisitive`, `pj_lanzador`, `RuneInvokeAction`, `test_soulknife_blades.py`, `test_enlarge.py`, `psionic_dice_count`, `test_cunning_strike.py`, `test_scout_ambush_master.py`, `test_phantom_ghost_walk.py`, `test_hechizos_pj.py`, `test_undead_fortitude.py`, `combat/__init__.py`, `build_spell_actions`, `test_phantom_deaths_friend.py`, `apply_rune_knight`, `test_traits.py`, `apply_soulknife`, `test_martial_advantage.py`, `test_storm_herald.py`, `test_azer.py`, `Arquitectura de `dnd_sim``, `_ataque_carga`, `Condition`, `dnd_sim/__init__.py`, `test_assassin_primera_ronda.py`, `check_modifiers`, `test_assassin_envenom.py`, `_especial`, `Receta para añadir una subclase del Rogue`, `Receta para añadir una subclase del Monk`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
import { create } from "zustand";
import { previewParty } from "../api/client";
import type { PreviewMemberOutput, PartyTrait, PartyMemberInput } from "../api/client";

export type { PreviewMemberOutput, PartyTrait, PartyMemberInput };

export interface PartyMember {
  name: string;
  class_key: string;
  subclass_key: string;
  level: number;
  hp: number;
  max_hp: number;
  ac: number;
  abilities: Record<string, number>;
  attacks: { name: string; damage: string; ability: string; range: string }[];
  class_applied?: boolean;
  race: string;        // Campo vacío por ahora (se rellenará vía API D&D 2024 Fase 7)
  background: string;    // Campo vacío por ahora
  traits: PartyTrait[];
  // Estado de verificación para el editor (no persistente)
  race_verified?: boolean | null;       // true = encontrada, false = no encontrada, null = sin verificar
  background_verified?: boolean | null; // ídem
  /** Snapshot de plantilla al generarse/re-sortear: base para diff de overrides (nunca anidado). */
  baseline?: PartyMember;
}

export interface EditorState {
  isOpen: boolean;
  selectedIndex: number | null;
  draft: PartyMember | null;
  originalSnapshot: PartyMember | null;
  isDirty: boolean;
  tab: "base" | "stats" | "attacks" | "equipment" | "spells" | "origin";
  lastSavedSnapshot: PartyMember | null;
}

export interface PartyEditState {
  active: boolean;
  seed: number;
  exclude_class_keys: string[];
}

export interface EnemyRow {
  index: string;
  name: string;
  cr: string;
  hp: number;
  ac: number;
  legendary: boolean;
  lair: boolean;
  count: number;
}

export interface SimulationParams {
  n: number;
  seed: number;
  show_first_combat: boolean;
  reckless_p: number;
  charge_p: number;
  utility_p: number;
  legendary_p: number;
  resistance_p: number;
  legendary_points: number | null;
}

export interface SimulationResult {
  n: number;
  win_rate: { pjs: number; monsters: number; draws: number };
  draw_rate: number;
  rounds_avg: number;
  rounds_median: number;
  rounds_max: number;
  hp_left_avg: Record<string, number>;
  hp_max: Record<string, number>;
  hp_left_pct_avg: Record<string, number>;
  damage_dealt_avg: Record<string, number>;
  damage_received_avg: Record<string, number>;
  teams: Record<string, "PJ" | "NPC">;
  conditions_applied_avg: Record<string, number>;
  turns_lost_incapacitated_avg: Record<string, number>;
  escape_attempts_avg: Record<string, number>;
  escape_successes_avg: Record<string, number>;
  attacks_vs_at_range_avg: number;
  legendary_actions_used_avg: Record<string, number>;
  legendary_points_spent_avg: number;
  legendary_resistances_used_avg: number;
  any_pj_downed_rate: number;
  multi_pj_downed_rate: number;
  pj_downed_rate: Record<string, number>;
  hp_min_frac_p5: number;
  hp_min_frac_p10: number;
  hp_min_frac_p25: number;
  hp_min_frac_p10_by_name: Record<string, number>;
  rounds_std: number;
  rounds_p10: number;
  rounds_p50: number;
  rounds_p90: number;
  rounds_p99: number;
  rounds_dist: Record<string, number>;
  hp_left_dist: Record<string, number[]>;
  damage_dealt_dist: Record<string, number[]>;
  damage_received_dist: Record<string, number[]>;
  first_combat_log: string[] | null;
  [key: string]: unknown;
}

export interface SimulationTask {
  task_id: string;
  status: "pending" | "running" | "done" | "cancelled" | "error";
  progress: number;
  result: SimulationResult | null;
  first_combat_log: string[] | null;
  error: string | null;
}

export interface EncounterState {
  // Party
  party: PartyMember[];
  /** Salida de POST /api/party/preview; alineada por índice con party. */
  preview_members: PreviewMemberOutput[];
  party_mode: "manual" | "random" | "diverse" | "by_class" | "by_subclass";
  party_class_key: string | null;
  party_subclass_keys: string[];
  party_generating: boolean;
  /** Semilla de /party/generate con la que se construyó el grupo; null = usar sim_params.seed. */
  party_seed: number | null;
  /** Estado del editor de partido: para añadir PJ uno a la vez en modo diverso */
  party_edit: PartyEditState;
  
  // Enemies
  enemies: EnemyRow[];
  monsters_cache: MonsterSummary[];
  monsters_loading: boolean;
  search_query: string;
  cr_filter: string;
  type_filter: string;
  size_filter: string;
  page: number;
  
  // Simulation
  sim_params: SimulationParams;
  sim_task: SimulationTask | null;
  sim_polling: boolean;
  sim_advanced_open: boolean;
  estimated_time: string;
  
  // Editor
  editor: EditorState;
  
  // Actions - Party
  set_party: (party: PartyMember[]) => void;
  set_preview_members: (members: PreviewMemberOutput[]) => void;
  add_party_member: (member: PartyMember) => void;
  remove_party_member: (index: number) => void;
  update_party_member: (index: number, member: Partial<PartyMember>) => void;
  set_party_mode: (mode: PartyMode) => void;
  set_party_class_key: (key: string | null) => void;
  set_party_subclass_keys: (keys: string[]) => void;
  set_party_generating: (v: boolean) => void;
  set_party_seed: (seed: number | null) => void;
  begin_party_edit: () => void;
  cancel_party_edit: () => void;
  finish_party_edit: () => void;
  
  // Actions - Enemies
  set_enemies: (enemies: EnemyRow[]) => void;
  add_enemy: (monster: MonsterSummary) => void;
  change_enemy_count: (index: string, delta: number) => void;
  remove_enemy: (index: string) => void;
  set_monsters_cache: (monsters: MonsterSummary[]) => void;
  set_monsters_loading: (v: boolean) => void;
  set_search_query: (q: string) => void;
  set_cr_filter: (cr: string) => void;
  set_type_filter: (t: string) => void;
  set_size_filter: (s: string) => void;
  set_page: (p: number) => void;
  
  // Actions - Simulation
  set_sim_params: (params: Partial<SimulationParams>) => void;
  set_sim_task: (task: SimulationTask | null) => void;
  set_sim_polling: (v: boolean) => void;
  set_sim_advanced_open: (v: boolean) => void;
  set_estimated_time: (time: string) => void;
  
  // Actions - Editor
  open_editor: (index: number) => void;
  close_editor: () => void;
  set_editor_tab: (tab: "base" | "stats" | "attacks" | "equipment" | "spells" | "origin") => void;
  update_editor_draft: (field: keyof PartyMember, value: unknown) => void;
  reset_editor_field: (field: keyof PartyMember) => void;
  reset_editor_all: () => void;
  save_editor: () => void;
  set_editor_last_saved: (snapshot: PartyMember | null) => void;
  
  // Computed
  total_enemies: () => number;
  total_xp: () => number;
  difficulty_official: () => string;
  difficulty_simulated: () => string;
  can_simulate: () => boolean;
}

export type PartyMode = "manual" | "random" | "diverse" | "by_class" | "by_subclass";

export interface MonsterSummary {
  index: string;
  name: string;
  cr: string;
  type: string;
  size: string;
  hp: number;
  ac: number;
  xp: number;
  legendary: boolean;
  lair: boolean;
}

const DEFAULT_SIM_PARAMS: SimulationParams = {
  n: 1000,
  seed: 1,
  show_first_combat: true,
  reckless_p: 0.5,
  charge_p: 0.5,
  utility_p: 0.05,
  legendary_p: 1.0,
  resistance_p: 1.0,
  legendary_points: null,
};

/** Copia el miembro y guarda su snapshot de plantilla en baseline (sin anidar). */
function withBaseline(m: PartyMember): PartyMember {
  const { baseline, ...rest } = m;
  void baseline;
  return { ...rest, baseline: rest as PartyMember };
}

/**
 * Overrides = diff miembro actual vs baseline (plantilla).
 * Solo claves válidas de schema v1 que el backend _apply_overrides acepta.
 * abilities va parcial (solo entradas distintas); attacks reemplaza la lista completa.
 */
export function computeOverrides(member: PartyMember): Record<string, unknown> {
  const base = member.baseline;
  if (!base) return {};
  const overrides: Record<string, unknown> = {};
  const abilities: Record<string, number> = {};
  for (const k of Object.keys(member.abilities)) {
    if (member.abilities[k] !== base.abilities?.[k]) abilities[k] = member.abilities[k];
  }
  if (Object.keys(abilities).length > 0) overrides.abilities = abilities;
  if (member.hp !== base.hp) overrides.hp = member.hp;
  if (member.max_hp !== base.max_hp) overrides.max_hp = member.max_hp;
  if (member.ac !== base.ac) overrides.ac = member.ac;
  if (JSON.stringify(member.attacks) !== JSON.stringify(base.attacks)) {
    overrides.attacks = member.attacks;
  }
  return overrides;
}

/** Receta de grupo compartida por POST /api/simulate, /api/party/preview y export. */
export function buildPartyRecipe(state: EncounterState) {
  return {
    mode: state.party_mode,
    size: state.party.length,
    class_key: state.party_class_key ?? "",
    subclass_keys: state.party_subclass_keys,
    members: state.party.map((m) => ({
      class_key: m.class_key ?? "",
      subclass_key: m.subclass_key ?? "",
      level: m.level,
      overrides: computeOverrides(m),
      // Nombre de plantilla original (baseline) para reconstruir miembros genéricos sin class_key
      template_name: m.baseline?.name ?? m.name,
    })),
    seed: state.party_seed ?? state.sim_params.seed,
    reckless_p: state.sim_params.reckless_p,
    charge_p: state.sim_params.charge_p,
  };
}

/** JSON del encuentro (schema v1) para el botón "Guardar encuentro". */
export function buildEncounterJSON(state: EncounterState) {
  return {
    schema: 1,
    name: "encounter",
    seed: state.party_seed ?? state.sim_params.seed,
    party: {
      mode: state.party_mode,
      members: state.party.map((m) => ({
        class: m.class_key,
        subclass: m.subclass_key,
        level: m.level,
        overrides: computeOverrides(m),
      })),
    },
    enemies: state.enemies.map((e) => ({ index: e.index, count: e.count })),
    simulation: {
      n: state.sim_params.n,
      show_first_combat: state.sim_params.show_first_combat,
      legendary_p: state.sim_params.legendary_p,
      resistance_p: state.sim_params.resistance_p,
      legendary_points: state.sim_params.legendary_points,
      reckless_p: state.sim_params.reckless_p,
      charge_p: state.sim_params.charge_p,
      utility_p: state.sim_params.utility_p,
    },
    results: null,
  };
}

export const useEncounterStore = create<EncounterState>()(
  (set, get) => ({
    // Party
    party: [],
    preview_members: [],
    party_mode: "random",
    party_class_key: null,
    party_subclass_keys: [],
    party_generating: false,
    party_seed: null,
    party_edit: {
      active: false,
      seed: 1 as number,
      exclude_class_keys: [],
    },
    
    // Enemies
    enemies: [],
    monsters_cache: [],
    monsters_loading: false,
    search_query: "",
    cr_filter: "",
    type_filter: "",
    size_filter: "",
    page: 1,
    
    // Simulation
    sim_params: DEFAULT_SIM_PARAMS,
    sim_task: null,
    sim_polling: false,
    sim_advanced_open: false,
    estimated_time: "~0s",
    
    // Editor
    editor: {
      isOpen: false,
      selectedIndex: null,
      draft: null,
      originalSnapshot: null,
      isDirty: false,
      tab: "base",
      lastSavedSnapshot: null,
    },
    
    // Party actions
    set_party: (party) => set({ party: party.map(withBaseline), party_edit: { active: false, seed: 1, exclude_class_keys: [] } }),
    set_preview_members: (members) => set({ preview_members: members }),
    add_party_member: (member) => {
      const currentParty = get().party;
      const currentExcludeKeys = get().party_edit.exclude_class_keys;
      
      // Calcular nueva exclusion basada en el miembro añadido
      const newKey = member.class_key;
      const newSubKey = member.subclass_key;
      const excludeToAdd = newKey ? (newSubKey ? `${newKey}:${newSubKey}` : newKey) : null;
      
      const newExcludeKeys = excludeToAdd 
        ? [...currentExcludeKeys, excludeToAdd]
        : currentExcludeKeys;
      
      // Si estamos en party_edit.active, actualizar exclude_class_keys
      const isEditActive = get().party_edit.active;
      
      return set({
        party: [...currentParty, withBaseline(member)],
        party_mode: isEditActive ? "diverse" : "manual",
        ...(isEditActive ? { party_edit: { ...get().party_edit, exclude_class_keys: newExcludeKeys } } : {}),
      });
    },
    remove_party_member: (index) => {
      const currentParty = get().party;
      const removed = currentParty[index];
      
      // Calcular exclusiones actualizadas remitiendo el miembro removido
      const currentExcludeKeys = get().party_edit.exclude_class_keys;
      const newExcludeKeys = removed && removed.class_key
        ? currentExcludeKeys.filter(k => {
            const [ck, sk] = k.split(":");
            return !(ck === removed.class_key && (!sk || sk === removed.subclass_key));
          })
        : currentExcludeKeys;
      
      return set({
        party: currentParty.filter((_, i) => i !== index),
        preview_members: get().preview_members.filter((_, i) => i !== index),
        party_mode: get().party_edit.active ? "diverse" : "manual",
        ...(get().party_edit.active ? { party_edit: { ...get().party_edit, exclude_class_keys: newExcludeKeys } } : {}),
      });
    },
    update_party_member: (index, member) => {
      const currentParty = get().party;
      const isEditActive = get().party_edit.active;
      
      const updated = currentParty.map((m, i) => {
        if (i !== index) return m;
        const merged = { ...m, ...member };
        // Re-sorteo (trae class_key) = nueva plantilla → reinicia baseline; cambios parciales lo conservan
        return member.class_key !== undefined ? withBaseline(merged) : merged;
      });
      
      // Actualizar exclude_class_keys si se cambió class_key o subclass_key
      let newExcludeKeys = get().party_edit.exclude_class_keys;
      if (isEditActive) {
        const updatedMember = updated[index];
        // Si el miembro cambió de clase/subclase, recalcular exclusions
        if (member.class_key !== undefined || member.subclass_key !== undefined) {
          if (updatedMember.class_key) {
            newExcludeKeys = updatedMember.subclass_key 
              ? updated.map((m): string | null => {
                  const k = `${m.class_key}:${m.subclass_key}`;
                  return m.class_key === updatedMember.class_key && m.subclass_key === updatedMember.subclass_key 
                    ? null 
                    : (m.class_key && m.subclass_key ? k : m.class_key);
                }).filter((k): k is string => k !== null)
              : updated.map(m => m.class_key).filter((k, i, arr) => arr.indexOf(k) === i);
          }
        }
      }
      
      set({
        party: updated,
        ...(isEditActive 
          ? { party_mode: "diverse", party_edit: { ...get().party_edit, exclude_class_keys: newExcludeKeys } } 
          : { party_mode: "manual", party_edit: get().party_edit }
        ),
      });
    },
    set_party_mode: (mode) => set({ party_mode: mode }),
    set_party_class_key: (key) => set({ party_class_key: key }),
    set_party_subclass_keys: (keys) => set({ party_subclass_keys: keys }),
    set_party_generating: (v) => set({ party_generating: v }),
    set_party_seed: (seed) => set({ party_seed: seed }),
    
    // Party edit actions (para añadir PJ uno a la vez en modo diverso)
    begin_party_edit: () => {
      const currentSeed = useEncounterStore.getState().party_seed ?? DEFAULT_SIM_PARAMS.seed;
      const excludeKeys = useEncounterStore.getState().party_edit.exclude_class_keys;
      set({
        party_mode: "diverse",
        party_edit: {
          active: true,
          seed: currentSeed,
          exclude_class_keys: [...excludeKeys],
        },
      });
    },
    cancel_party_edit: () => set({
      party_mode: "random",
      party_edit: {
        active: false,
        seed: 1,
        exclude_class_keys: [],
      },
    }),
    finish_party_edit: () => set({
      party_mode: "random",
      party_edit: {
        active: false,
        seed: 1,
        exclude_class_keys: [],
      },
    }),
    
    // Enemies actions
    set_enemies: (enemies) => set({ enemies }),
    add_enemy: (monster) => set({
      enemies: get().enemies.some(e => e.index === monster.index)
        ? get().enemies.map(e => e.index === monster.index ? { ...e, count: e.count + 1 } : e)
        : [...get().enemies, { ...monster, count: 1 }]
    }),
    change_enemy_count: (index, delta) => set({
      enemies: get().enemies.map(e => e.index === index ? { ...e, count: Math.max(1, Math.min(20, e.count + delta)) } : e)
    }),
    remove_enemy: (index) => set({ enemies: get().enemies.filter(e => e.index !== index) }),
    set_monsters_cache: (monsters) => set({ monsters_cache: monsters }),
    set_monsters_loading: (v) => set({ monsters_loading: v }),
    set_search_query: (q) => set({ search_query: q, page: 1 }),
    set_cr_filter: (cr) => set({ cr_filter: cr, page: 1 }),
    set_type_filter: (t) => set({ type_filter: t, page: 1 }),
    set_size_filter: (s) => set({ size_filter: s, page: 1 }),
    set_page: (p) => set({ page: p }),
    
    // Simulation actions
    set_sim_params: (params) => set({ sim_params: { ...get().sim_params, ...params } }),
    set_sim_task: (task) => set({ sim_task: task }),
    set_sim_polling: (v) => set({ sim_polling: v }),
    set_sim_advanced_open: (v) => set({ sim_advanced_open: v }),
    set_estimated_time: (time) => set({ estimated_time: time }),
    
    // Editor actions
    open_editor: (index: number) => set((state) => {
      const member = state.party[index];
      if (!member) return state;
      const draft = { ...member };
      return {
        editor: {
          isOpen: true,
          selectedIndex: index,
          draft,
          originalSnapshot: { ...draft },
          isDirty: false,
          tab: "base",
          lastSavedSnapshot: state.editor.lastSavedSnapshot,
        },
      };
    }),
    close_editor: () => set((state) => ({
      editor: {
        ...state.editor,
        isOpen: false,
        selectedIndex: null,
        draft: null,
        originalSnapshot: null,
        isDirty: false,
        tab: "base",
      },
    })),
    set_editor_tab: (tab: "base" | "stats" | "attacks" | "equipment" | "spells" | "origin") => set((state) => ({
      editor: { ...state.editor, tab },
    })),
    update_editor_draft: (field: keyof PartyMember, value: unknown) => set((state) => {
      if (!state.editor.draft) return state;
      const newDraft = { ...state.editor.draft, [field]: value };
      const original = state.editor.originalSnapshot;
      // Check if field differs from original (template)
      const isDirty = original && JSON.stringify(newDraft) !== JSON.stringify(original);
      return {
        editor: {
          ...state.editor,
          draft: newDraft,
          isDirty: !!isDirty,
        },
      };
    }),
    reset_editor_field: (field: keyof PartyMember) => set((state) => {
      if (!state.editor.draft || !state.editor.originalSnapshot) return state;
      const newDraft = { ...state.editor.draft, [field]: state.editor.originalSnapshot[field] };
      const isDirty = JSON.stringify(newDraft) !== JSON.stringify(state.editor.originalSnapshot);
      return {
        editor: {
          ...state.editor,
          draft: newDraft,
          isDirty: !!isDirty,
        },
      };
    }),
    reset_editor_all: () => set((state) => {
      if (!state.editor.originalSnapshot) return state;
      return {
        editor: {
          ...state.editor,
          draft: { ...state.editor.originalSnapshot },
          isDirty: false,
        },
      };
    }),
    save_editor: () => set((state) => {
      if (!state.editor.draft || state.editor.selectedIndex === null) return state;
      const idx = state.editor.selectedIndex;
      const draft = state.editor.draft;
      const prev = state.party[idx];
      const updatedParty = state.party.map((m, i) => i === idx ? draft : m);
      // Cambiar clase/subclase exige reconstruir por plantilla → modo manual
      const reclassed = prev !== undefined &&
        (draft.class_key !== prev.class_key || draft.subclass_key !== prev.subclass_key);
      return {
        party: updatedParty,
        ...(reclassed ? { party_mode: "manual" as const } : {}),
        editor: {
          ...state.editor,
          isDirty: false,
          originalSnapshot: { ...draft },
          lastSavedSnapshot: { ...draft },
        },
      };
    }),
    set_editor_last_saved: (snapshot: PartyMember | null) => set((state) => ({
      editor: { ...state.editor, lastSavedSnapshot: snapshot },
    })),
    
    // Computed
    total_enemies: () => get().enemies.reduce((sum, e) => sum + e.count, 0),
    total_xp: () => {
      // XP preferentemente del backend (monsters_cache); fallback a tabla CR->XP simplificada
      const crToXp: Record<string, number> = {
        "0": 0, "1/8": 25, "1/4": 50, "1/2": 100, "1": 200, "2": 450, "3": 700,
        "4": 1100, "5": 1800, "6": 2300, "7": 2900, "8": 3900, "9": 5000,
        "10": 5900, "11": 7200, "12": 8400, "13": 10000, "14": 11500,
        "15": 13000, "16": 15000, "17": 18000, "18": 20000, "19": 22000,
        "20": 25000, "21": 33000, "22": 41000, "23": 50000, "24": 62000,
        "25": 75000, "26": 90000, "27": 105000, "28": 120000, "29": 135000,
        "30": 155000,
      };
      return get().enemies.reduce((sum, e) => {
        const monster = get().monsters_cache.find(m => m.index === e.index);
        const xp = monster?.xp ?? crToXp[e.cr] ?? 0;
        return sum + xp * e.count;
      }, 0);
    },
    difficulty_official: () => {
      const totalXp = get().total_xp();
      if (totalXp === 0) return "Sin enemigos";
      if (totalXp < 500) return "Baja";
      if (totalXp < 1000) return "Moderada";
      if (totalXp < 1500) return "Alta";
      return "Superior a Alta";
    },
    difficulty_simulated: () => {
      const result = get().sim_task?.result;
      if (!result) return "—";
      const pFall = result.any_pj_downed_rate || 0;
      const pDefeat = result.win_rate?.monsters || 0;
      if (pDefeat > 0.25) return "Superior";
      if (pDefeat > 0.05 || pFall > 0.6) return "Alta";
      if (pFall > 0.25) return "Moderada";
      return "Baja";
    },
    can_simulate: () => get().party.length > 0 && get().enemies.length > 0 && !get().sim_polling,
  })
);

/**
 * Recalcula preview_members (skills, spellcasting, level_warning) vía
 * POST /api/party/preview. Best-effort: si el backend falla se conserva
 * el último preview y la UI sigue funcionando.
 */
export async function refreshPreview(): Promise<void> {
  const state = useEncounterStore.getState();
  if (state.party.length === 0) {
    state.set_preview_members([]);
    return;
  }
  try {
    const res = await previewParty(buildPartyRecipe(state));
    useEncounterStore.getState().set_preview_members(res.members);
  } catch {
    // Preview best-effort: no bloquea la UI
  }
}
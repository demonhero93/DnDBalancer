import { create } from "zustand";
import { previewParty, getTraits, getOriginTraits } from "../api/client";
import type { PreviewMemberOutput, PartyTrait, PartyMemberInput, PartyMemberOutput, OriginKind } from "../api/client";

export type { PreviewMemberOutput, PartyTrait, PartyMemberInput, OriginKind };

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
  race: string;
  background: string;
  traits: PartyTrait[];
  // Estado de verificación para el draft de edición (no persistente)
  race_verified?: boolean | null;       // true = encontrada, false = no encontrada, null = sin verificar
  background_verified?: boolean | null; // ídem
  /** Snapshot de plantilla al generarse/re-sortear: base para diff de overrides (nunca anidado). */
  baseline?: PartyMember;
}

export interface PartyEditState {
  active: boolean;
  /** Copia profunda de `party` al entrar en modo edición; null fuera de él. */
  draft: PartyMember[] | null;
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
  party_mode: "random" | "diverse" | "by_class" | "by_subclass";
  party_class_key: string | null;
  party_subclass_keys: string[];
  party_generating: boolean;
  /** Semilla de /party/generate con la que se construyó el grupo; null = usar sim_params.seed. */
  party_seed: number | null;
  /** Modo edición global de la pantalla Grupo: borrador con todos los PJ (Fase 3). */
  party_edit: PartyEditState;
  /** Estado de carga/error por rasgos por PJ del draft (Fase 7b-2, no persistido). */
  traits_status: Record<number, "idle" | "loading" | "error">;
  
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
  save_party_edit: () => void;
  update_draft_member: (index: number, patch: Partial<PartyMember>) => void;
  remove_draft_member: (index: number) => void;
  set_draft_level: (index: number, level: number) => void;
  /** Fase 8: verifica raza/trasfondo contra la API D&D 2024 (debounce 600 ms). */
  set_draft_origin: (index: number, kind: OriginKind, value: string) => void;
  /** Fase 8: verificación inmediata (onBlur); descarta el debounce pendiente. */
  verify_draft_origin_now: (index: number, kind: OriginKind) => void;
  add_draft_attack: (index: number) => void;
  remove_draft_attack: (index: number, attackIndex: number) => void;
  validateDraftMember: (member: PartyMember) => boolean;
  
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
  
  // Computed
  total_enemies: () => number;
  total_xp: () => number;
  difficulty_official: () => string;
  difficulty_simulated: () => string;
  can_simulate: () => boolean;
  party_edit_can_save: () => boolean;
}

export type PartyMode = "random" | "diverse" | "by_class" | "by_subclass";

// Fase 7b-2: debounce + respuestas obsoletas por índice de draft (no persistido)
const _draftTimers: Record<number, ReturnType<typeof setTimeout>> = {};
const _draftReqSeq: Record<number, number> = {};
// Fase 7b-2: rasgos que escalan por nivel (solo visual, opcional).
// Clave: class|subclass|feature. Si falta, se muestra solo el nombre.
const SCALING_DETAIL: Record<string, (level: number) => string | undefined> = {
  "rogue|:sneak_attack": (lvl) => {
    const dice = Math.floor((lvl + 1) / 2); // 1d6 a nivel 1, +1d6 cada 2 niveles
    return dice >= 1 ? `${dice}d6` : undefined;
  },
};

const _clearDraftLevel = (index: number) => {
  const t = _draftTimers[index];
  if (t) clearTimeout(t);
  delete _draftTimers[index];
};

// Fase 8: verificación de raza/trasfondo contra la API D&D 2024.
// Debounce 600 ms + respuestas obsoletas por clave `${index}:${kind}` (no persistido).
const _originTimers: Record<string, ReturnType<typeof setTimeout>> = {};
const _originReqSeq: Record<string, number> = {};
const _originKey = (index: number, kind: OriginKind) => `${index}:${kind}`;
const _clearOriginTimer = (key: string) => {
  const t = _originTimers[key];
  if (t) clearTimeout(t);
  delete _originTimers[key];
};
const _clearAllOrigin = () => {
  Object.keys(_originTimers).forEach(_clearOriginTimer);
  for (const k of Object.keys(_originReqSeq)) delete _originReqSeq[k];
};

const _verifiedPatch = (kind: OriginKind, value: boolean | null): Partial<PartyMember> =>
  kind === "race" ? { race_verified: value } : { background_verified: value };

/** Texto vacío: sin rojo (verified=null) y se quitan los rasgos de ese origen; sin petición. */
const _applyEmptyOrigin = (index: number, kind: OriginKind) => {
  const st = useEncounterStore.getState();
  const draft = st.party_edit.draft;
  if (!draft || !draft[index]) return;
  const traits = draft[index].traits.filter((t) => t.source !== kind);
  st.update_draft_member(index, { traits, ..._verifiedPatch(kind, null) });
};

/** Petición a /catalog/origin. Respuesta obsoleta (reqId) se descarta. */
async function _fetchOrigin(index: number, kind: OriginKind, value: string, reqId: number) {
  const key = _originKey(index, kind);
  try {
    const res = await getOriginTraits(kind, value);
    if (_originReqSeq[key] !== reqId) return; // respuesta obsoleta
    const st = useEncounterStore.getState();
    const draft = st.party_edit.draft;
    if (!draft || !draft[index]) return;
    const member = draft[index];
    if (res.status === "error") {
      // Error de red/timeout: conserva rasgos, sin rojo, no bloquea
      st.update_draft_member(index, _verifiedPatch(kind, null));
      return;
    }
    if (res.status === "not_found") {
      // No encontrada: quita rasgos de ese origen y marca el campo en rojo
      const traits = member.traits.filter((t) => t.source !== kind);
      st.update_draft_member(index, { traits, ..._verifiedPatch(kind, false) });
      return;
    }
    // Encontrada: sustituye los rasgos de ese origen por los de la API, en su posición
    const own = res.traits.map((name) => ({ name, source: kind }));
    let replaced = false;
    const traits = member.traits.flatMap((t) => {
      if (t.source !== kind) return [t];
      if (replaced) return [];
      replaced = true;
      return own;
    });
    if (!replaced) traits.push(...own);
    st.update_draft_member(index, { traits, ..._verifiedPatch(kind, true) });
  } catch {
    if (_originReqSeq[key] !== reqId) return;
    // Sin respuesta (red/caída): conserva rasgos, sin rojo, no bloquea
    useEncounterStore.getState().update_draft_member(index, _verifiedPatch(kind, null));
  }
}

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

/** Normaliza un miembro de POST /api/party/generate al modelo del store (con baseline). */
export function normalizePartyMember(out: PartyMemberOutput): PartyMember {
  return withBaseline({
    name: out.name,
    class_key: out.class_key,
    subclass_key: out.subclass_key,
    level: out.level,
    hp: out.hp,
    max_hp: out.max_hp,
    ac: out.ac,
    abilities: out.abilities,
    attacks: out.attacks,
    class_applied: out.class_applied,
    race: out.race,
    background: out.background,
    traits: out.traits,
  });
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
      draft: null,
    },
    traits_status: {},
    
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
    
    // Party actions
    set_party: (party) => set({ party: party.map(withBaseline), party_edit: { active: false, draft: null } }),
    set_preview_members: (members) => set({ preview_members: members }),
    add_party_member: (member) => set({
      party: [...get().party, withBaseline(member)],
    }),
    remove_party_member: (index) => set({
      party: get().party.filter((_, i) => i !== index),
      preview_members: get().preview_members.filter((_, i) => i !== index),
    }),
    update_party_member: (index, member) => set({
      party: get().party.map((m, i) => {
        if (i !== index) return m;
        const merged = { ...m, ...member };
        // Re-sorteo (trae class_key) = nueva plantilla → reinicia baseline; cambios parciales lo conservan
        return member.class_key !== undefined ? withBaseline(merged) : merged;
      }),
    }),
    set_party_mode: (mode) => set({ party_mode: mode }),
    set_party_class_key: (key) => set({ party_class_key: key }),
    set_party_subclass_keys: (keys) => set({ party_subclass_keys: keys }),
    set_party_generating: (v) => set({ party_generating: v }),
    set_party_seed: (seed) => set({ party_seed: seed }),
    
    // Party edit actions (modo edición global de la pantalla Grupo, Fase 3)
    begin_party_edit: () => set({
      party_edit: {
        active: true,
        draft: get().party.map((m) => structuredClone(m)),
      },
    }),
    cancel_party_edit: () => {
      Object.keys(_draftTimers).forEach((k) => _clearDraftLevel(Number(k)));
      for (const k of Object.keys(_draftReqSeq)) delete _draftReqSeq[Number(k)];
      _clearAllOrigin();
      set({
        party_edit: { active: false, draft: null },
        traits_status: {},
      });
    },
    save_party_edit: () => {
      const draft = get().party_edit.draft;
      if (!draft) return;
      Object.keys(_draftTimers).forEach((k) => _clearDraftLevel(Number(k)));
      for (const k of Object.keys(_draftReqSeq)) delete _draftReqSeq[Number(k)];
      _clearAllOrigin();
      set({
        // hp se iguala a max_hp al guardar (4.5); se descartan ataques con nombre vacío
        party: draft.map((m) => {
          const cleaned: PartyMember = {
            ...m,
            hp: m.max_hp,
            attacks: m.attacks.filter((a) => a.name.trim() !== ""),
          };
          // race_verified/background_verified son estado del draft, no se persisten
          delete cleaned.race_verified;
          delete cleaned.background_verified;
          return cleaned;
        }),
        party_edit: { active: false, draft: null },
        traits_status: {},
      });
    },
    update_draft_member: (index, patch) => set((state) => {
      const draft = state.party_edit.draft;
      if (!draft || !draft[index]) return state;
      const newDraft = draft.map((m, i) => (i === index ? { ...m, ...patch } : m));
      return { party_edit: { ...state.party_edit, draft: newDraft } };
    }),
    remove_draft_member: (index) => {
      _clearDraftLevel(index);
      delete _draftReqSeq[index];
      // Los índices se desplazan: cancela verificaciones de origen pendientes
      _clearAllOrigin();
      set((state) => {
        const draft = state.party_edit.draft;
        if (!draft) return state;
        const newTraitsStatus = { ...state.traits_status };
        delete newTraitsStatus[index];
        // re-indexar: los índices siguientes bajan uno
        const reindexed: Record<number, "idle" | "loading" | "error"> = {};
        Object.entries(newTraitsStatus).forEach(([k, v]) => {
          const n = Number(k);
          if (n < index) reindexed[n] = v;
          else if (n > index) reindexed[n - 1] = v;
        });
        return {
          party_edit: {
            ...state.party_edit,
            draft: draft.filter((_, i) => i !== index),
          },
          traits_status: reindexed,
        };
      });
    },
    add_draft_attack: (index) => set((state) => {
      const draft = state.party_edit.draft;
      if (!draft || !draft[index]) return state;
      const newDraft = draft.map((m, i) =>
        i === index
          ? { ...m, attacks: [...m.attacks, { name: "", damage: "", ability: "", range: "" }] }
          : m,
      );
      return { party_edit: { ...state.party_edit, draft: newDraft } };
    }),
    remove_draft_attack: (index, attackIndex) => set((state) => {
      const draft = state.party_edit.draft;
      if (!draft || !draft[index]) return state;
      const newDraft = draft.map((m, i) =>
        i === index
          ? { ...m, attacks: m.attacks.filter((_, j) => j !== attackIndex) }
          : m,
      );
      return { party_edit: { ...state.party_edit, draft: newDraft } };
    }),
    
    // Validación del draft (Fase 7)
    validateDraftMember: (member: PartyMember) => {
      if (!member.name?.trim()) return false;
      if (!Number.isInteger(member.level) || member.level < 1 || member.level > 20) return false;
      if (member.hp < 1 || member.hp > 999) return false;
      if (member.ac < 1 || member.ac > 30) return false;
      const abilities = Object.values(member.abilities);
      return abilities.every((v) => v >= 1 && v <= 30 && Number.isInteger(v));
    },
    
    // Fase 7b-2: nivel editable. Debounce 500ms + respuestas obsoletas.
    set_draft_level: (index, level) => {
      const draft = get().party_edit.draft;
      if (!draft || !draft[index]) return;
      const member = draft[index];
      // 1) actualiza nivel del draft (input y validación)
      get().update_draft_member(index, { level });
      // 2) cancelar petición previa por borrado/valor inválido
      _clearDraftLevel(index);
      const valid = Number.isInteger(level) && level >= 1 && level <= 20;
      _draftReqSeq[index] = (_draftReqSeq[index] ?? 0) + 1;
      const reqId = _draftReqSeq[index];
      if (!valid) {
        // Sin petición: conservan rasgos actuales
        set((s) => ({ traits_status: { ...s.traits_status, [index]: "idle" } }));
        return;
      }
      set((s) => ({ traits_status: { ...s.traits_status, [index]: "loading" } }));
      _draftTimers[index] = setTimeout(async () => {
        try {
          const res = await getTraits(
            member.class_key,
            member.subclass_key || null,
            level,
          );
          if (_draftReqSeq[index] !== reqId) return; // respuesta obsoleta
          const d = get().party_edit.draft;
          if (!d || !d[index]) return;
          const m = d[index];
          const origin = m.traits.filter(
            (t) => t.source === "race" || t.source === "background",
          );
          const scalingKey = `${m.class_key}|${m.subclass_key || ""}`;
          const newTraits = [
            ...origin,
            ...res.traits.map((t) => {
              const detail = SCALING_DETAIL[`${scalingKey}|:${t.name}`]?.(level);
              return { name: t.name, source: t.source, ...(detail ? { detail } : {}) };
            }),
          ];
          get().update_draft_member(index, { traits: newTraits });
          set((s) => ({ traits_status: { ...s.traits_status, [index]: "idle" } }));
        } catch {
          if (_draftReqSeq[index] !== reqId) return;
          set((s) => ({ traits_status: { ...s.traits_status, [index]: "error" } }));
        }
      }, 500);
    },

    // Fase 8: raza/trasfondo contra la API D&D 2024. Debounce 600 ms al escribir.
    set_draft_origin: (index, kind, value) => {
      const draft = get().party_edit.draft;
      if (!draft || !draft[index]) return;
      get().update_draft_member(index, kind === "race" ? { race: value } : { background: value });
      const key = _originKey(index, kind);
      _clearOriginTimer(key);
      _originReqSeq[key] = (_originReqSeq[key] ?? 0) + 1;
      if (!value.trim()) {
        _applyEmptyOrigin(index, kind);
        return;
      }
      const reqId = _originReqSeq[key];
      _originTimers[key] = setTimeout(() => {
        void _fetchOrigin(index, kind, value.trim(), reqId);
      }, 600);
    },

    // Fase 8: onBlur verifica ya (descarta el debounce pendiente).
    verify_draft_origin_now: (index, kind) => {
      const draft = get().party_edit.draft;
      if (!draft || !draft[index]) return;
      const value = draft[index][kind];
      const key = _originKey(index, kind);
      _clearOriginTimer(key);
      _originReqSeq[key] = (_originReqSeq[key] ?? 0) + 1;
      if (!value.trim()) {
        _applyEmptyOrigin(index, kind);
        return;
      }
      const reqId = _originReqSeq[key];
      void _fetchOrigin(index, kind, value.trim(), reqId);
    },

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
    party_edit_can_save: () => {
      const draft = get().party_edit.draft;
      if (!draft) return false;
      return draft.every((m) => get().validateDraftMember(m));
    },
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
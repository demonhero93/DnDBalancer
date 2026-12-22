/**
 * Cliente API centralizado para el frontend de DnD Sim GUI.
 *
 * Trazabilidad Hito 2:
 *   B1 — Endpoint dificultad oficial (GET /api/difficulty/xp-budget, POST /api/difficulty/)
 *   B2 — Paridad CLI vs API (endpoints /api/party/generate, /api/simulate)
 *   B3 — D5 progress-callback (documentado, sin aplicar al working tree)
 *   B4 — D6 issue hash estable (documentado, sin aplicar al working tree)
 *   B5 — Frontend: este módulo centraliza todas las llamadas a /api/*
 *   B6 — Verificación visual/e2e: SimulationZone usa este cliente
 *
 * Todas las funciones lanzan Error si la respuesta no es OK.
 */

const API_BASE = ""; // Same origin (servido por FastAPI en /api)

async function request<T>(path: string, opts?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}/api${path}`, {
    headers: { "Content-Type": "application/json", ...opts?.headers },
    ...opts,
  });
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`API ${res.status} ${res.statusText}: ${text}`);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

/** ===== Health ===== */
export interface HealthResponse { status: string; }
export async function getHealth(): Promise<HealthResponse> {
  return request<HealthResponse>("/health");
}

/** ===== Version ===== */
export interface VersionResponse { app: string; engine: string; name: string; }
export async function getVersion(): Promise<VersionResponse> {
  return request<VersionResponse>("/version");
}

/** ===== Catalog: classes ===== */
export interface SubclassEntry { key: string; name: string; }
export interface ClassEntry {
  key: string;
  name: string;
  base_subclass: string | null;
  subclasses: SubclassEntry[];
}
export interface CatalogClassesResponse { classes: ClassEntry[]; }
export async function getCatalogClasses(): Promise<CatalogClassesResponse> {
  return request<CatalogClassesResponse>("/catalog/classes");
}

export interface CatalogSubclassesResponse { subclasses: SubclassEntry[]; }
export async function getCatalogSubclasses(classKey: string): Promise<CatalogSubclassesResponse> {
  return request<CatalogSubclassesResponse>(`/catalog/subclasses?class_key=${encodeURIComponent(classKey)}`);
}

/** ===== Catalog: monsters ===== */
export interface MonsterSummary {
  index: string;
  name: string;
  cr: string;
  type: string;
  size: string;
  hp: number;
  ac: number;
  legendary: boolean;
  lair: boolean;
}
export interface MonsterSearchResponse {
  monsters: MonsterSummary[];
  total: number;
  page: number;
  page_size: number;
}
export interface SearchMonstersParams {
  q?: string;
  cr?: string;
  type?: string;
  size?: string;
  page?: number;
  page_size?: number;
}
export async function searchMonsters(
  params: SearchMonstersParams = {},
): Promise<MonsterSearchResponse> {
  const qs = new URLSearchParams();
  if (params.q) qs.set("q", params.q);
  if (params.cr) qs.set("cr", params.cr);
  if (params.type) qs.set("type", params.type);
  if (params.size) qs.set("size", params.size);
  if (params.page !== undefined) qs.set("page", String(params.page));
  if (params.page_size !== undefined) qs.set("page_size", String(params.page_size));
  return request<MonsterSearchResponse>(`/catalog/monsters?${qs}`);
}

export interface FilterOptions { cr: string[]; types: string[]; sizes: string[]; }
export async function getMonsterFilters(): Promise<FilterOptions> {
  return request<FilterOptions>("/catalog/monsters/meta/filters");
}

export interface MonsterDetail {
  index: string;
  name: string;
  size: string;
  type: string;
  alignment: string;
  cr: string;
  xp: number;
  hp: number;
  ac: number;
  speed: string;
  abilities: { str: number; dex: number; con: number; int: number; wis: number; cha: number };
  saves: Record<string, number>;
  skills: Record<string, number>;
  resistances: string[];
  immunities: string[];
  condition_immunities: string[];
  legendary: boolean;
  legendary_actions: Array<{ name: string; description: string }>;
  lair: boolean;
  lair_actions: Array<{ name: string; description: string }>;
  actions: Array<{ name: string; description: string }>;
}
export async function getMonsterDetail(index: string): Promise<MonsterDetail> {
  return request<MonsterDetail>(`/catalog/monsters/${encodeURIComponent(index)}`);
}

/** ===== Party ===== */
export interface PartyMemberInput {
  class_key: string;
  subclass_key: string;
  level: number;
  overrides: Record<string, unknown>;
}
export interface PartyGenerateRequest {
  mode: "random" | "diverse" | "by_class" | "by_subclass";
  size: number;
  class_key?: string;
  subclass_keys: string[];
  members: PartyMemberInput[];
  seed: number;
  reckless_p: number;
  charge_p: number;
  exclude_class_keys?: string[];  // Claves de clases/subclases a excluir (formato "class:subclass" o "class")
}
export interface PartyTrait {
  name: string;
  source: string; // "class", "subclass", "race", "background"
  /** Detalle opcional de escalado (p. ej. "2d6", "2 ataques"). Solo visual; no afecta a dedup ni al guardado. */
  detail?: string;
}

export interface PartyMemberOutput {
  name: string;
  class_key: string;
  subclass_key: string;
  level: number;
  hp: number;
  max_hp: number;
  ac: number;
  abilities: Record<string, number>;
  attacks: Array<{ name: string; damage: string; ability: string; range: string }>;
  class_applied: boolean;
  race: string;
  background: string;
  traits: PartyTrait[];
}
export interface PartyGenerateResponse {
  mode: string;
  seed: number;
  party_seed: number;
  members: PartyMemberOutput[];
  recipe: Record<string, unknown>;
}
export async function generateParty(
  req: PartyGenerateRequest,
): Promise<PartyGenerateResponse> {
  return request<PartyGenerateResponse>("/party/generate", {
    method: "POST",
    body: JSON.stringify(req),
  });
}

/** Miembro serializado por /party/preview (habilidades, hechizos, avisos de nivel). */
export interface PreviewMemberOutput {
  name: string;
  class_key: string;
  subclass_key: string;
  level: number;
  hp: number;
  max_hp: number;
  ac: number;
  proficiency_bonus: number;
  abilities: Record<string, number>;
  attacks: { name: string; damage: string; ability: string; range: string; mastery?: string }[];
  skills: string[];
  save_proficiencies: string[];
  spellcasting: {
    spellcasting_ability: string;
    spell_save_dc: number;
    spell_attack_bonus: number;
    slots: Record<number, { level: number; max: number; used: number }>;
  } | null;
  level_warning?: { type: "error" | "info"; message: string } | null;
  race: string;
  background: string;
  traits: PartyTrait[];
}
export interface PartyPreviewResponse {
  mode: string;
  seed: number;
  members: PreviewMemberOutput[];
}
/** Preview en vivo del grupo (misma forma de receta que /simulate). */
export async function previewParty(
  req: PartyGenerateRequest,
): Promise<PartyPreviewResponse> {
  return request<PartyPreviewResponse>("/party/preview", {
    method: "POST",
    body: JSON.stringify(req),
  });
}

/** ===== Simulation ===== */
export interface SimulationRequest {
  party_recipe: Record<string, unknown>;
  enemies: Array<{ index: string; count: number }>;
  n?: number;
  seed?: number;
  show_first_combat?: boolean;
  legendary_p?: number;
  resistance_p?: number;
  legendary_points?: number | null;
  reckless_p?: number;
  charge_p?: number;
  utility_p?: number;
}
export interface SimulationStartResponse {
  task_id: string;
  status: string;
  message: string;
}
export async function startSimulation(
  req: SimulationRequest,
): Promise<SimulationStartResponse> {
  return request<SimulationStartResponse>("/simulate", {
    method: "POST",
    body: JSON.stringify(req),
  });
}

export interface SimulationStatusResponse {
  task_id: string;
  status: "pending" | "running" | "done" | "cancelled" | "error";
  progress: number;
  result: Record<string, unknown> | null;
  first_combat_log: string[] | null;
  error: string | null;
}
export async function getSimulationStatus(
  taskId: string,
): Promise<SimulationStatusResponse> {
  return request<SimulationStatusResponse>(`/simulate/${encodeURIComponent(taskId)}`);
}

export async function cancelSimulation(taskId: string): Promise<{ cancelled: boolean; status: string }> {
  return request(`/simulate/${encodeURIComponent(taskId)}`, { method: "DELETE" });
}

/** ===== Dificultad oficial (B1) ===== */
export interface TablaConsultadaOficial {
  consultada: boolean;
  fuente: string;
  url: string;
  fecha_consulta: string;
  nota: string;
}
export interface XpBudgetResponse {
  tabla: Record<string, unknown>;
  tabla_consultada_oficial: TablaConsultadaOficial;
}
export async function getXpBudget(): Promise<XpBudgetResponse> {
  return request<XpBudgetResponse>("/difficulty/xp-budget");
}

export interface DifficultyRequest {
  party_levels: number[];
  monsters: Array<Record<string, unknown>>;
}
export interface DifficultyResponse {
  xp_total: number;
  party_xp_budget: { low: number; moderate: number; high: number };
  xp_per_level: Array<Record<string, unknown>>;
  label: string;
  label_es: string;
  position: number;
}
export async function calculateDifficulty(
  req: DifficultyRequest,
): Promise<DifficultyResponse> {
  return request<DifficultyResponse>("/difficulty/", {
    method: "POST",
    body: JSON.stringify(req),
  });
}

/** ===== Party Features ===== */
export interface SubclassFeaturesResponse {
  class_key: string;
  subclass_key: string | null;
  level: number;
  features: string[];
}
export async function getSubclassFeatures(
  classKey: string,
  subclassKey?: string | null,
  level: number = 5,
): Promise<SubclassFeaturesResponse> {
  const params = new URLSearchParams({
    class_key: classKey,
    level: String(level),
  });
  if (subclassKey) params.set("subclass_key", subclassKey);
  return request<SubclassFeaturesResponse>(`/party/features?${params}`);
}

/** ===== Party Traits (Fase 7b-1/2) ===== */
export interface TraitEntry {
  name: string;
  source: "class" | "subclass" | "race" | "background";
}
export interface TraitsResponse {
  traits: TraitEntry[];
  missing: boolean;
}
export async function getTraits(
  classKey: string,
  subclassKey: string | null,
  level: number,
): Promise<TraitsResponse> {
  const params = new URLSearchParams({
    class_key: classKey,
    level: String(level),
  });
  if (subclassKey) params.set("subclass_key", subclassKey);
  return request<TraitsResponse>(`/party/traits?${params}`);
}

/** ===== Origen (raza/trasfondo) vs API D&D 2024 (Fase 8) ===== */
export type OriginKind = "race" | "background";
export interface OriginTraitsResponse {
  /** found = coincide con la API; not_found = no existe; error = red/timeout (nunca bloquea). */
  status: "found" | "not_found" | "error";
  traits: string[];
}
export async function getOriginTraits(
  kind: OriginKind,
  name: string,
): Promise<OriginTraitsResponse> {
  const params = new URLSearchParams({ kind, name });
  return request<OriginTraitsResponse>(`/catalog/origin?${params}`);
}

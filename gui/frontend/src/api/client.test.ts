import { describe, it, expect, vi, beforeEach, afterEach } from "vitest";

// Mockeamos fetch global antes de importar el módulo
const mockFetch = vi.fn();
vi.stubGlobal("fetch", mockFetch);

import {
  getHealth,
  getVersion,
  getCatalogClasses,
  getCatalogSubclasses,
  searchMonsters,
  getMonsterFilters,
  getMonsterDetail,
  generateParty,
  startSimulation,
  getSimulationStatus,
  cancelSimulation,
  getXpBudget,
  getTraits,
  type PartyGenerateRequest,
} from "./client";

const BASE = "/api";

function mockOk(data: unknown, status = 200) {
  mockFetch.mockResolvedValue({
    ok: true,
    status,
    text: async () => JSON.stringify(data),
    json: async () => data,
  } as Response);
}

function mockError(status: number, statusText: string, body = "") {
  mockFetch.mockResolvedValue({
    ok: false,
    status,
    statusText,
    text: async () => body,
  } as Response);
}

beforeEach(() => {
  mockFetch.mockClear();
});

afterEach(() => {
  mockFetch.mockReset();
});

describe("client.getHealth", () => {
  it("devuelve { status: 'ok' }", async () => {
    mockOk({ status: "ok" });
    const res = await getHealth();
    expect(res).toEqual({ status: "ok" });
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/health`,
      expect.objectContaining({ headers: { "Content-Type": "application/json" } }),
    );
  });

  it("lanza error si no es OK", async () => {
    mockError(503, "Service Unavailable");
    await expect(getHealth()).rejects.toThrow(/API 503/);
  });
});

describe("client.getVersion", () => {
  it("devuelve app, engine y name", async () => {
    mockOk({ app: "0.1.0", engine: "0.1.0", name: "DnD Sim GUI" });
    const res = await getVersion();
    expect(res.app).toBe("0.1.0");
    expect(res.engine).toBe("0.1.0");
    expect(res.name).toBe("DnD Sim GUI");
  });
});

describe("client.getCatalogClasses", () => {
  it("devuelve lista de clases", async () => {
    const data = { classes: [{ key: "fighter", name: "Guerrero", base_subclass: "champion", subclasses: [] }] };
    mockOk(data);
    const res = await getCatalogClasses();
    expect(res.classes).toHaveLength(1);
    expect(res.classes[0].key).toBe("fighter");
    expect(mockFetch).toHaveBeenCalledWith(`${BASE}/catalog/classes`, expect.anything());
  });
});

describe("client.getCatalogSubclasses", () => {
  it("envía class_key como query param", async () => {
    mockOk({ subclasses: [{ key: "champion", name: "Campeón" }] });
    const res = await getCatalogSubclasses("fighter");
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/catalog/subclasses?class_key=fighter`,
      expect.anything(),
    );
    expect(res.subclasses).toHaveLength(1);
  });
});

describe("client.searchMonsters", () => {
  it("construye query string con filtros", async () => {
    mockOk({ monsters: [], total: 0, page: 1, page_size: 20 });
    await searchMonsters({ q: "goblin", cr: "1/4", page: 2, page_size: 10 });
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/catalog/monsters?q=goblin&cr=1%2F4&page=2&page_size=10`,
      expect.anything(),
    );
  });

  it("usa valores por defecto", async () => {
    mockOk({ monsters: [], total: 0, page: 1, page_size: 20 });
    await searchMonsters();
    expect(mockFetch).toHaveBeenCalledWith(`${BASE}/catalog/monsters?`, expect.anything());
  });
});

describe("client.getMonsterFilters", () => {
  it("devuelve cr, types y sizes", async () => {
    mockOk({ cr: ["1/4", "1", "5"], types: ["humanoid"], sizes: ["Medium"] });
    const res = await getMonsterFilters();
    expect(res.cr).toEqual(["1/4", "1", "5"]);
    expect(res.types).toEqual(["humanoid"]);
    expect(res.sizes).toEqual(["Medium"]);
  });
});

describe("client.getMonsterDetail", () => {
  it("devuelve detalle del monstruo por index", async () => {
    const data = {
      index: "goblin",
      name: "Goblin",
      cr: "1/4",
      xp: 50,
      hp: 7,
      ac: 15,
    };
    mockOk(data);
    const res = await getMonsterDetail("goblin");
    expect(mockFetch).toHaveBeenCalledWith(`${BASE}/catalog/monsters/goblin`, expect.anything());
    expect(res.index).toBe("goblin");
    expect(res.name).toBe("Goblin");
  });
});

describe("client.generateParty", () => {
  it("envía POST con receta del grupo", async () => {
    const req: PartyGenerateRequest = {
      mode: "by_subclass" as PartyGenerateRequest["mode"],
      size: 3,
      subclass_keys: ["champion", "life"],
      members: [],
      seed: 1,
      reckless_p: 0.5,
      charge_p: 0.5,
    };
    const respData = {
      mode: "by_subclass",
      seed: 1,
      party_seed: 1,
      members: [],
      recipe: {},
    };
    mockOk(respData);
    const res = await generateParty(req);
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/party/generate`,
      expect.objectContaining({ method: "POST", body: JSON.stringify(req) }),
    );
    expect(res.mode).toBe("by_subclass");
  });
});

describe("client.startSimulation", () => {
  it("envía POST a /api/simulate y devuelve task_id", async () => {
    const req = {
      party_recipe: { mode: "random", size: 4, seed: 1 },
      enemies: [{ index: "troll", count: 1 }],
      n: 200,
      seed: 1,
    };
    const respData = { task_id: "abc-123", status: "pending", message: "ok" };
    mockOk(respData);
    const res = await startSimulation(req);
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/simulate`,
      expect.objectContaining({ method: "POST", body: JSON.stringify(req) }),
    );
    expect(res.task_id).toBe("abc-123");
  });
});

describe("client.getSimulationStatus", () => {
  it("devuelve estado de la simulación", async () => {
    mockOk({ task_id: "abc", status: "done", progress: 100, result: null, first_combat_log: null, error: null });
    const res = await getSimulationStatus("abc");
    expect(mockFetch).toHaveBeenCalledWith(`${BASE}/simulate/abc`, expect.anything());
    expect(res.status).toBe("done");
  });
});

describe("client.cancelSimulation", () => {
  it("envía DELETE", async () => {
    mockOk({ cancelled: true, status: "cancelled" });
    const res = await cancelSimulation("abc");
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/simulate/abc`,
      expect.objectContaining({ method: "DELETE" }),
    );
    expect(res.cancelled).toBe(true);
  });
});

describe("client.getXpBudget (B1)", () => {
  it("devuelve tabla completa y tabla_consultada_oficial", async () => {
    const data = {
      tabla: { "1": { low: 25, moderate: 50, high: 75 }, "5": { low: 500, moderate: 750, high: 1100 } },
      tabla_consultada_oficial: {
        consultada: true,
        fuente: "SRD 5.2.1 (D&D 2024)",
        url: "https://dnd.wizards.com/articles/features/rules-and-rules-updates-5-2",
        fecha_consulta: "2024-09",
        nota: "Tabla de presupuesto de XP por nivel. Fuente oficial consultada en URL indicada; no es de memoria.",
      },
    };
    mockOk(data);
    const res = await getXpBudget();
    expect(mockFetch).toHaveBeenCalledWith(`${BASE}/difficulty/xp-budget`, expect.anything());
    expect(res.tabla["5"]).toEqual({ low: 500, moderate: 750, high: 1100 });
    expect(res.tabla_consultada_oficial.consultada).toBe(true);
    expect(res.tabla_consultada_oficial.url).toContain("dnd.wizards.com");
  });
});

describe("client.getTraits (7b-1)", () => {
  it("devuelve traits de clase y subclase para nivel válido", async () => {
    const data = {
      traits: [
        { name: "Ataque furtivo", source: "class" },
        { name: "Asesinato", source: "subclass" },
      ],
      missing: false,
    };
    mockOk(data);
    const res = await getTraits("rogue", "assassin", 5);
    expect(mockFetch).toHaveBeenCalledWith(
      `${BASE}/party/traits?class_key=rogue&level=5&subclass_key=assassin`,
      expect.anything(),
    );
    expect(res.traits).toHaveLength(2);
    expect(res.traits[0].source).toBe("class");
    expect(res.traits[1].source).toBe("subclass");
    expect(res.missing).toBe(false);
  });

  it("devuelve missing: true para clase desconocida", async () => {
    const data = { traits: [], missing: true };
    mockOk(data);
    const res = await getTraits("clase_inexistente", null, 5);
    expect(res.missing).toBe(true);
    expect(res.traits).toEqual([]);
  });

  it("envía 422 para nivel fuera de rango", async () => {
    mockError(422, "Unprocessable Entity");
    await expect(getTraits("fighter", "champion", 0)).rejects.toThrow(/API 422/);
  });
});

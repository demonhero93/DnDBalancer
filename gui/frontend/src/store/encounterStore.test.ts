import { describe, it, expect, beforeEach, afterEach, vi } from "vitest";
const mockFetch = vi.fn();
vi.stubGlobal("fetch", mockFetch);

import { useEncounterStore } from "./encounterStore";

type PartyMember = {
  name: string;
  class_key: string;
  subclass_key: string;
  level: number;
  hp: number;
  max_hp: number;
  ac: number;
  abilities: Record<string, number>;
  attacks: Array<{ name: string; damage: string; ability: string; range: string }>;
  race: string;
  background: string;
  traits: Array<{ name: string; source: string }>;
};

type EnemyInput = {
  index: string;
  name: string;
  cr: string;
  hp: number;
  ac: number;
  legendary: boolean;
  lair: boolean;
};

type EnemyRow = {
  index: string;
  name: string;
  cr: string;
  hp: number;
  ac: number;
  legendary: boolean;
  lair: boolean;
  count: number;
};

describe("encounterStore", () => {
  beforeEach(() => {
    // Resetear el store a estado inicial antes de cada test
    useEncounterStore.setState({
      party: [],
      party_mode: "random",
      party_class_key: null,
      party_subclass_keys: [],
      party_generating: false,
      enemies: [],
      monsters_cache: [],
      monsters_loading: false,
      search_query: "",
      cr_filter: "",
      type_filter: "",
      size_filter: "",
      page: 1,
      sim_params: {
        n: 1000,
        seed: 1,
        show_first_combat: true,
        reckless_p: 0.5,
        charge_p: 0.5,
        utility_p: 0.05,
        legendary_p: 1.0,
        resistance_p: 1.0,
        legendary_points: null,
      },
      sim_task: null,
      sim_polling: false,
      sim_advanced_open: false,
      estimated_time: "~0s",
    });
  });

  describe("Party actions", () => {
    it("set_party reemplaza el grupo", () => {
      const { set_party } = useEncounterStore.getState();
      set_party([
        {
          name: "A",
          class_key: "fighter",
          subclass_key: "champion",
          level: 5,
          hp: 30,
          max_hp: 30,
          ac: 15,
          abilities: {},
          attacks: [],
          race: "",
          background: "",
          traits: [],
        },
      ]);
      expect(useEncounterStore.getState().party).toHaveLength(1);
      expect(useEncounterStore.getState().party[0].name).toBe("A");
    });

    it("add_party_member añade un miembro", () => {
      const { add_party_member } = useEncounterStore.getState();
      const p1: PartyMember = {
        name: "A",
        class_key: "fighter",
        subclass_key: "champion",
        level: 5,
        hp: 30,
        max_hp: 30,
        ac: 15,
        abilities: {},
        attacks: [],
        race: "",
        background: "",
        traits: [],
      };
      const p2: PartyMember = {
        name: "B",
        class_key: "cleric",
        subclass_key: "life",
        level: 5,
        hp: 35,
        max_hp: 35,
        ac: 14,
        abilities: {},
        attacks: [],
        race: "",
        background: "",
        traits: [],
      };
      add_party_member(p1);
      add_party_member(p2);
      expect(useEncounterStore.getState().party).toHaveLength(2);
    });

    it("remove_party_member elimina por índice", () => {
      const { set_party, remove_party_member } = useEncounterStore.getState();
      set_party([
        {
          name: "A",
          class_key: "fighter",
          subclass_key: "champion",
          level: 5,
          hp: 30,
          max_hp: 30,
          ac: 15,
          abilities: {},
          attacks: [],
          race: "",
          background: "",
          traits: [],
        },
        {
          name: "B",
          class_key: "cleric",
          subclass_key: "life",
          level: 5,
          hp: 35,
          max_hp: 35,
          ac: 14,
          abilities: {},
          attacks: [],
          race: "",
          background: "",
          traits: [],
        },
      ]);
      remove_party_member(0);
      expect(useEncounterStore.getState().party).toHaveLength(1);
      expect(useEncounterStore.getState().party[0].name).toBe("B");
    });

    it("update_party_member actualiza campos parciales", () => {
      const { set_party, update_party_member } = useEncounterStore.getState();
      set_party([
        {
          name: "A",
          class_key: "fighter",
          subclass_key: "champion",
          level: 5,
          hp: 30,
          max_hp: 30,
          ac: 15,
          abilities: {},
          attacks: [],
          race: "",
          background: "",
          traits: [],
        },
      ]);
      update_party_member(0, { hp: 20 });
      expect(useEncounterStore.getState().party[0].hp).toBe(20);
      expect(useEncounterStore.getState().party[0].max_hp).toBe(30);
    });

    it("set_party_mode cambia el modo", () => {
      const { set_party_mode } = useEncounterStore.getState();
      set_party_mode("by_subclass");
      expect(useEncounterStore.getState().party_mode).toBe("by_subclass");
    });

    it("set_party_class_key y set_party_subclass_keys", () => {
      const { set_party_class_key, set_party_subclass_keys } = useEncounterStore.getState();
      set_party_class_key("fighter");
      set_party_subclass_keys(["champion", "battle_master"]);
      expect(useEncounterStore.getState().party_class_key).toBe("fighter");
      expect(useEncounterStore.getState().party_subclass_keys).toEqual([
        "champion",
        "battle_master",
      ]);
    });
  });

  describe("Enemies actions", () => {
    it("set_enemies reemplaza la lista", () => {
      const { set_enemies } = useEncounterStore.getState();
      set_enemies([
        {
          index: "troll",
          name: "Troll",
          cr: "5",
          hp: 94,
          ac: 15,
          legendary: false,
          lair: false,
          count: 1,
        },
      ] as EnemyRow[]);
      expect(useEncounterStore.getState().enemies).toHaveLength(1);
    });

    it("add_enemy acumula count si ya existe", () => {
      const { set_enemies, add_enemy } = useEncounterStore.getState();
      set_enemies([
        {
          index: "goblin-minion",
          name: "Goblin Minion",
          cr: "1/8",
          hp: 7,
          ac: 15,
          legendary: false,
          lair: false,
          count: 1,
        },
      ]);
      add_enemy({
        index: "goblin-minion",
        name: "Goblin Minion",
        cr: "1/8",
        hp: 7,
        ac: 15,
        xp: 25,
        legendary: false,
        lair: false,
        type: "humanoid",
        size: "Small",
      });
      expect(useEncounterStore.getState().enemies[0].count).toBe(2);
    });

    it("add_enemy añade nuevo si no existe", () => {
      const { add_enemy } = useEncounterStore.getState();
      add_enemy({
        index: "troll",
        name: "Troll",
        cr: "5",
        hp: 94,
        ac: 15,
        xp: 1800,
        legendary: false,
        lair: false,
        type: "humanoid",
        size: "Medium",
      });
      add_enemy({
        index: "goblin-boss",
        name: "Goblin Boss",
        cr: "3",
        hp: 21,
        ac: 17,
        xp: 700,
        legendary: true,
        lair: false,
        type: "humanoid",
        size: "Medium",
      });
      expect(useEncounterStore.getState().enemies).toHaveLength(2);
    });

    it("change_enemy_count ajusta count entre 1 y 20", () => {
      const { set_enemies, change_enemy_count } = useEncounterStore.getState();
      const e: EnemyInput = {
        index: "troll",
        name: "Troll",
        cr: "5",
        hp: 94,
        ac: 15,
        legendary: false,
        lair: false,
      };
      set_enemies([{ ...e, count: 1 }]);
      change_enemy_count("troll", 5);
      expect(useEncounterStore.getState().enemies[0].count).toBe(6);
      change_enemy_count("troll", -100);
      expect(useEncounterStore.getState().enemies[0].count).toBe(1);
    });

    it("remove_enemy elimina por index", () => {
      const { set_enemies, remove_enemy } = useEncounterStore.getState();
      set_enemies([
        {
          index: "troll",
          name: "Troll",
          cr: "5",
          hp: 94,
          ac: 15,
          legendary: false,
          lair: false,
          count: 1,
        },
        {
          index: "goblin-boss",
          name: "Goblin Boss",
          cr: "3",
          hp: 21,
          ac: 17,
          legendary: true,
          lair: false,
          count: 1,
        },
      ] as EnemyRow[]);
      remove_enemy("troll");
      expect(useEncounterStore.getState().enemies).toHaveLength(1);
      expect(useEncounterStore.getState().enemies[0].index).toBe("goblin-boss");
    });
  });

  describe("Filters", () => {
    it("set_search_query resetea page a 1", () => {
      const { set_page, set_search_query } = useEncounterStore.getState();
      set_page(5);
      set_search_query("dragon");
      expect(useEncounterStore.getState().search_query).toBe("dragon");
      expect(useEncounterStore.getState().page).toBe(1);
    });

    it("set_cr_filter, set_type_filter, set_size_filter", () => {
      const { set_cr_filter, set_type_filter, set_size_filter } = useEncounterStore.getState();
      set_cr_filter("5");
      set_type_filter("humanoid");
      set_size_filter("Medium");
      expect(useEncounterStore.getState().cr_filter).toBe("5");
      expect(useEncounterStore.getState().type_filter).toBe("humanoid");
      expect(useEncounterStore.getState().size_filter).toBe("Medium");
    });

    it("set_page", () => {
      const { set_page } = useEncounterStore.getState();
      set_page(3);
      expect(useEncounterStore.getState().page).toBe(3);
    });
  });

  describe("Simulation actions", () => {
    it("set_sim_params fusiona parámetros", () => {
      const { set_sim_params } = useEncounterStore.getState();
      set_sim_params({ n: 500, reckless_p: 0.8 });
      const s = useEncounterStore.getState().sim_params;
      expect(s.n).toBe(500);
      expect(s.reckless_p).toBe(0.8);
      expect(s.seed).toBe(1);
    });

    it("set_sim_task y set_sim_polling", () => {
      const { set_sim_task, set_sim_polling } = useEncounterStore.getState();
      set_sim_task({
        task_id: "t1",
        status: "running",
        progress: 50,
        result: null,
        first_combat_log: null,
        error: null,
      });
      set_sim_polling(true);
      expect(useEncounterStore.getState().sim_task?.task_id).toBe("t1");
      expect(useEncounterStore.getState().sim_polling).toBe(true);
    });
  });

  describe("Computed", () => {
    it("total_enemies suma los counts", () => {
      const { set_enemies } = useEncounterStore.getState();
      set_enemies([
        {
          index: "a",
          name: "A",
          cr: "1",
          hp: 10,
          ac: 10,
          legendary: false,
          lair: false,
          count: 3,
        },
        {
          index: "b",
          name: "B",
          cr: "2",
          hp: 20,
          ac: 12,
          legendary: false,
          lair: false,
          count: 2,
        },
      ]);
      expect(useEncounterStore.getState().total_enemies()).toBe(5);
    });

    it("total_xp calcula desde CR", () => {
      const { set_enemies } = useEncounterStore.getState();
      set_enemies([
        {
          index: "goblin",
          name: "Goblin",
          cr: "1/4",
          hp: 7,
          ac: 15,
          legendary: false,
          lair: false,
          count: 4,
        },
      ]);
      // 50 XP * 4 = 200
      expect(useEncounterStore.getState().total_xp()).toBe(200);
    });

    it("difficulty_official con tabla oficial (simplificada)", () => {
      const { set_enemies } = useEncounterStore.getState();
      // 1 goblin = 50 XP -> Baja (< 500)
      set_enemies([
        {
          index: "g",
          name: "Goblin",
          cr: "1/4",
          hp: 7,
          ac: 15,
          legendary: false,
          lair: false,
          count: 1,
        },
      ]);
      expect(useEncounterStore.getState().difficulty_official()).toBe("Baja");

      // 4 ogros (CR 4 = 1100 XP each) = 4400 -> Superior a Alta (>= 1500)
      set_enemies([
        {
          index: "o",
          name: "Ogro",
          cr: "4",
          hp: 59,
          ac: 11,
          legendary: false,
          lair: false,
          count: 4,
        },
      ]);
      expect(useEncounterStore.getState().difficulty_official()).toBe("Superior a Alta");
    });

    it("difficulty_official sin enemigos devuelve 'Sin enemigos'", () => {
      expect(useEncounterStore.getState().difficulty_official()).toBe("Sin enemigos");
    });

    it("can_simulate requiere party y enemigos y no polling", () => {
      const { set_party, set_enemies, set_sim_polling } = useEncounterStore.getState();
      set_sim_polling(false);
      set_party([
        {
          name: "A",
          class_key: "fighter",
          subclass_key: "champion",
          level: 5,
          hp: 30,
          max_hp: 30,
          ac: 15,
          abilities: {},
          attacks: [],
          race: "",
          background: "",
          traits: [],
        },
      ]);
      set_enemies([
        {
          index: "t",
          name: "Troll",
          cr: "5",
          hp: 94,
          ac: 15,
          legendary: false,
          lair: false,
          count: 1,
        },
      ]);
      expect(useEncounterStore.getState().can_simulate()).toBe(true);

      set_sim_polling(true);
      expect(useEncounterStore.getState().can_simulate()).toBe(false);
    });
  });

  describe("validateDraftMember", () => {
    const base: PartyMember = {
      name: "A",
      class_key: "fighter",
      subclass_key: "champion",
      level: 5,
      hp: 30,
      max_hp: 30,
      ac: 15,
      abilities: { str: 10, dex: 10, con: 10, int: 10, wis: 10, cha: 10 },
      attacks: [],
      race: "",
      background: "",
      traits: [],
    };

    it("acepta nivel válido (1-20)", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, level: 1 })).toBe(true);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, level: 20 })).toBe(true);
    });

    it("rechaza nivel fuera de rango (0 y 21)", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, level: 0 })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, level: 21 })).toBe(false);
    });

    it("rechaza HP fuera de rango (0 y 1000) y acepta 1-999", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, hp: 0 })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, hp: 1000 })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, hp: 1, max_hp: 999 })).toBe(true);
    });

    it("rechaza CA fuera de rango (0 y 31) y acepta 1-30", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, ac: 0 })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, ac: 31 })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, ac: 1 })).toBe(true);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, ac: 30 })).toBe(true);
    });

    it("rechaza atributos fuera de rango o no enteros", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, abilities: { ...base.abilities, str: 0 } })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, abilities: { ...base.abilities, dex: 31 } })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, abilities: { ...base.abilities, int: 10.5 } })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember(base)).toBe(true);
    });

    it("rechaza nombre vacío o en blanco", () => {
      expect(useEncounterStore.getState().validateDraftMember({ ...base, name: "" })).toBe(false);
      expect(useEncounterStore.getState().validateDraftMember({ ...base, name: "   " })).toBe(false);
    });
  });

  describe("save_party_edit", () => {
    const male: PartyMember = {
      name: "A",
      class_key: "fighter",
      subclass_key: "champion",
      level: 5,
      hp: 30,
      max_hp: 30,
      ac: 15,
      abilities: { str: 10, dex: 10, con: 10, int: 10, wis: 10, cha: 10 },
      attacks: [],
      race: "",
      background: "",
      traits: [],
    };

    beforeEach(() => {
      useEncounterStore.setState({
        party: [{ ...male }],
        party_edit: { active: false, draft: null },
        traits_status: {},
      });
      useEncounterStore.getState().begin_party_edit();
    });

    it("Guardar persiste el draft en party y lo limpia", () => {
      useEncounterStore.getState().update_draft_member(0, { name: "Renombrado", max_hp: 45, hp: 1 });
      useEncounterStore.getState().save_party_edit();

      const s = useEncounterStore.getState();
      expect(s.party[0].name).toBe("Renombrado");
      expect(s.party[0].max_hp).toBe(45);
      expect(s.party[0].hp).toBe(45); // hp = max_hp al guardar
      expect(s.party_edit.draft).toBeNull();
      expect(s.party_edit.active).toBe(false);
      expect(s.traits_status).toEqual({});
    });

    it("descarta ataques sin nombre y no persiste verified", () => {
      useEncounterStore.getState().update_draft_member(0, {
        attacks: [
          { name: "", damage: "1d4", ability: "fuerza", range: "cuerpo a cuerpo" },
          { name: "Golpe", damage: "1d8", ability: "fuerza", range: "cuerpo a cuerpo" },
        ],
        race_verified: true,
        background_verified: false,
      });
      useEncounterStore.getState().save_party_edit();

      const saved = useEncounterStore.getState().party[0];
      expect(saved.attacks).toHaveLength(1);
      expect(saved.attacks[0].name).toBe("Golpe");
      expect(saved.race_verified).toBeUndefined();
      expect(saved.background_verified).toBeUndefined();
    });
  });

  describe("PartyTrait detail de escalado", () => {
    const base = {
      name: "A",
      class_key: "fighter",
      subclass_key: "champion",
      level: 5,
      hp: 30,
      max_hp: 30,
      ac: 15,
      abilities: { str: 10, dex: 10, con: 10, int: 10, wis: 10, cha: 10 },
      attacks: [],
      race: "",
      background: "",
      traits: [],
    };
    it("admite trait con campo detail opcional sin romper validateDraftMember", () => {
      const { validateDraftMember } = useEncounterStore.getState();
      const member = {
        ...base,
        traits: [{ name: "Ataque furtivo", source: "class", detail: "3d6" }],
      };
      expect(validateDraftMember(member)).toBe(true);
    });
  });

  describe("set_draft_level (Fase 7b-2)", () => {

  const male = {
    name: "A",
    class_key: "fighter",
    subclass_key: "champion",
    level: 5,
    hp: 30,
    max_hp: 30,
    ac: 15,
    abilities: { str: 10, dex: 10, con: 10, int: 10, wis: 10, cha: 10 },
    attacks: [],
    race: "",
    background: "",
    traits: [
      { name: "Vieja Clase", source: "class" },
      { name: "Vieja Subclase", source: "subclass" },
      { name: "Raza 1", source: "race" },
      { name: "Trasfondo 1", source: "background" },
    ],
  };

  beforeEach(() => {
    vi.useFakeTimers();
    mockFetch.mockReset();
    useEncounterStore.setState({
      party: [{ ...male }],
      party_edit: { active: false, draft: null },
      traits_status: {},
    });
    useEncounterStore.getState().begin_party_edit();
  });

  afterEach(() => {
    vi.useRealTimers();
  });

  it("reemplaza rasgos de clase/subclase y conserva raza/trasfondo", async () => {
    mockFetch.mockResolvedValue({
      ok: true,
      status: 200,
      text: async () => "",
      json: async () => ({
        traits: [
          { name: "Nueva Clase", source: "class" },
          { name: "Nueva Subclase", source: "subclass" },
        ],
        missing: false,
      }),
    } as Response);

    useEncounterStore.getState().set_draft_level(0, 10);
    await vi.advanceTimersByTimeAsync(600);

    const draft = useEncounterStore.getState().party_edit.draft!;
    expect(draft[0].level).toBe(10);
    expect(draft[0].traits).toEqual([
      { name: "Raza 1", source: "race" },
      { name: "Trasfondo 1", source: "background" },
      { name: "Nueva Clase", source: "class" },
      { name: "Nueva Subclase", source: "subclass" },
    ]);
    expect(useEncounterStore.getState().traits_status[0]).toBe("idle");
  });

  it("ignora respuestas obsoletas (petición previa cancelada)", async () => {
    useEncounterStore.getState().set_draft_level(0, 10);
    useEncounterStore.getState().set_draft_level(0, 12);
    await vi.advanceTimersByTimeAsync(600);
    // la respuesta con seq obsoleto no debe aplicarse
    const draft = useEncounterStore.getState().party_edit.draft!;
    expect(draft[0].level).toBe(12);
  });

  it("valor inválido (NaN) no lanza petición y conserva rasgos", async () => {
    mockFetch.mockResolvedValue({
      ok: true,
      status: 200,
      text: async () => "",
      json: async () => ({ traits: [], missing: false }),
    } as Response);
    useEncounterStore.getState().set_draft_level(0, NaN);
    await vi.advanceTimersByTimeAsync(600);
    expect(mockFetch).not.toHaveBeenCalled();
    const draft = useEncounterStore.getState().party_edit.draft!;
    expect(draft[0].traits.map((t) => t.name)).toEqual([
      "Vieja Clase",
      "Vieja Subclase",
      "Raza 1",
      "Trasfondo 1",
    ]);
  });

  it("cancela y revierte nivel y rasgos a valores originales", async () => {
    // Primero cambiamos el nivel con un fetch exitoso
    mockFetch.mockResolvedValue({
      ok: true,
      status: 200,
      text: async () => "",
      json: async () => ({
        traits: [
          { name: "Clase Nueva", source: "class" },
          { name: "Subclase Nueva", source: "subclass" },
        ],
        missing: false,
      }),
    } as Response);

    useEncounterStore.getState().set_draft_level(0, 10);
    await vi.advanceTimersByTimeAsync(600);

    let draft = useEncounterStore.getState().party_edit.draft!;
    expect(draft[0].level).toBe(10);
    // Tras el fetch, los nuevos rasgos deben incluir el origen + los nuevos
    // El orden es: [race, background, class, subclass]
    expect(draft[0].traits.map((t) => t.name)).toContain("Clase Nueva");

    // Cancelar edición
    useEncounterStore.getState().cancel_party_edit();

    // Verificar que se reviertió a los valores originales
    const party = useEncounterStore.getState().party;
    expect(party[0].level).toBe(5);
    expect(useEncounterStore.getState().party_edit.active).toBe(false);
    expect(useEncounterStore.getState().party_edit.draft).toBeNull();
  });

  it("establece estado loading al iniciar solicitud y error tras fallo", async () => {
    mockFetch.mockImplementationOnce(() => Promise.resolve({
      ok: false,
      status: 500,
      text: async () => "Server error",
    } as Response));

    useEncounterStore.getState().set_draft_level(0, 5);
    expect(useEncounterStore.getState().traits_status[0]).toBe("loading");

    await vi.advanceTimersByTimeAsync(600);
    expect(useEncounterStore.getState().traits_status[0]).toBe("error");
  });
  });

  describe("set_draft_origin (Fase 8)", () => {
    const male = {
      name: "A",
      class_key: "fighter",
      subclass_key: "champion",
      level: 5,
      hp: 30,
      max_hp: 30,
      ac: 15,
      abilities: { str: 10, dex: 10, con: 10, int: 10, wis: 10, cha: 10 },
      attacks: [],
      race: "Humano",
      background: "Soldado",
      traits: [
        { name: "Vieja Clase", source: "class" },
        { name: "Vieja Subclase", source: "subclass" },
        { name: "Raza 1", source: "race" },
        { name: "Trasfondo 1", source: "background" },
      ],
    };

    const okResponse = (data: unknown) =>
      ({
        ok: true,
        status: 200,
        text: async () => "",
        json: async () => data,
      } as Response);

    beforeEach(() => {
      vi.useFakeTimers();
      mockFetch.mockReset();
      useEncounterStore.setState({
        party: [{ ...male }],
        party_edit: { active: false, draft: null },
        traits_status: {},
      });
      useEncounterStore.getState().begin_party_edit();
    });

    afterEach(() => {
      vi.useRealTimers();
    });

    it("raza encontrada: sustituye rasgos de raza y marca verified=true", async () => {
      mockFetch.mockResolvedValue(
        okResponse({ status: "found", traits: ["Resourceful", "Skillful"] }),
      );

      useEncounterStore.getState().set_draft_origin(0, "race", "Humano");
      await vi.advanceTimersByTimeAsync(700);

      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].race_verified).toBe(true);
      expect(draft[0].traits).toEqual([
        { name: "Vieja Clase", source: "class" },
        { name: "Vieja Subclase", source: "subclass" },
        { name: "Resourceful", source: "race" },
        { name: "Skillful", source: "race" },
        { name: "Trasfondo 1", source: "background" },
      ]);
      // No toca los rasgos de clase/subclase ni el trasfondo
      expect(draft[0].background).toBe("Soldado");
    });

    it("raza inventada: quita rasgos de raza y marca verified=false", async () => {
      mockFetch.mockResolvedValue(okResponse({ status: "not_found", traits: [] }));

      useEncounterStore.getState().set_draft_origin(0, "race", "Gnomo Volador");
      await vi.advanceTimersByTimeAsync(700);

      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].race_verified).toBe(false);
      expect(draft[0].traits.map((t) => t.source)).toEqual([
        "class",
        "subclass",
        "background",
      ]);
      // verified=false no bloquea guardar
      expect(useEncounterStore.getState().party_edit_can_save()).toBe(true);
    });

    it("API caída: conserva rasgos, verified=null (sin rojo)", async () => {
      mockFetch.mockRejectedValue(new Error("network down"));

      useEncounterStore.getState().set_draft_origin(0, "background", "Sabio");
      await vi.advanceTimersByTimeAsync(700);

      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].background_verified).toBeNull();
      expect(draft[0].traits.map((t) => t.name)).toContain("Trasfondo 1");
      expect(useEncounterStore.getState().party_edit_can_save()).toBe(true);
    });

    it("texto vacío: quita rasgos de ese origen sin petición", async () => {
      useEncounterStore.getState().set_draft_origin(0, "race", "   ");
      await vi.advanceTimersByTimeAsync(700);

      expect(mockFetch).not.toHaveBeenCalled();
      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].race_verified).toBeNull();
      expect(draft[0].traits.map((t) => t.source)).toEqual([
        "class",
        "subclass",
        "background",
      ]);
    });

    it("onBlur verifica sin esperar al debounce", async () => {
      mockFetch.mockResolvedValue(okResponse({ status: "found", traits: ["Versatile"] }));

      useEncounterStore.getState().set_draft_origin(0, "race", "Humano");
      useEncounterStore.getState().verify_draft_origin_now(0, "race");
      expect(mockFetch).toHaveBeenCalledTimes(1);
      await vi.advanceTimersByTimeAsync(700);

      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].race_verified).toBe(true);
      expect(draft[0].traits.map((t) => t.name)).toContain("Versatile");
    });

    it("escribir otra vez cancela el debounce anterior (una sola petición)", async () => {
      mockFetch.mockResolvedValue(okResponse({ status: "not_found", traits: [] }));

      useEncounterStore.getState().set_draft_origin(0, "race", "H");
      useEncounterStore.getState().set_draft_origin(0, "race", "Humano");
      await vi.advanceTimersByTimeAsync(700);

      expect(mockFetch).toHaveBeenCalledTimes(1);
      const draft = useEncounterStore.getState().party_edit.draft!;
      expect(draft[0].race).toBe("Humano");
      expect(draft[0].race_verified).toBe(false);
    });
  });
});

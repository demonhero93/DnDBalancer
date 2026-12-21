import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import { PartyHeader } from "./PartyHeader";
import { MemberCardView } from "./MemberCardView";
import { BatchEditModal } from "./BatchEditModal";

const NS = "encounter.party";

const MODE_DESCRIPTIONS: Record<string, string> = {
  manual: "Tú eliges cada personaje y su nivel",
  random: "Grupo generado al azar",
  diverse: "Mezcla de clases variadas",
  by_class: "Grupo de una misma clase",
  by_subclass: "Grupo de una misma subclase",
};

export function PartyZone() {
  const { t } = useTranslation();
  const {
    party,
    party_mode,
    party_class_key,
    party_subclass_keys,
    party_edit,
    set_party_mode,
    set_party_class_key,
    set_party_subclass_keys,
    set_party_generating,
    remove_party_member,
    open_editor,
    sim_params,
    begin_party_edit,
    finish_party_edit,
  } = useEncounterStore();

  const [error, setError] = useState<string | null>(null);
  const [showBatchEdit, setShowBatchEdit] = useState(false);
  const [class_subclasses, set_class_subclasses] = useState<Record<string, { key: string; name: string }[]>>({});

  // El seed viene de los parámetros de simulación (los modos aleatorios lo usan)
  const seed = sim_params.seed;

  // Cargar clases y subclases al montar
  useEffect(() => {
    async function loadClasses() {
      try {
        const res = await fetch("/api/catalog/classes");
        if (!res.ok) throw new Error("Failed to fetch classes");
        const data = await res.json();
        const subclasses: Record<string, { key: string; name: string }[]> = {};
        for (const c of data.classes) {
          subclasses[c.key] = c.subclasses;
        }
        set_class_subclasses(subclasses);
      } catch (e) {
        console.error(e);
      }
    }
    loadClasses();
  }, []);

  async function generateParty() {
    setError(null);
    set_party_generating(true);
    try {
      const body: Record<string, unknown> = {
        mode: party_mode,
        seed,
        reckless_p: sim_params.reckless_p,
        charge_p: sim_params.charge_p,
        class_key: party_class_key,
        subclass_keys: party_subclass_keys,
      };
      if (party_mode === "manual") {
        body.members = party.map((m) => ({
          class_key: m.class_key,
          subclass_key: m.subclass_key,
          level: m.level,
          overrides: {},
        }));
      } else {
        body.size = 4;
      }
      const res = await fetch("/api/party/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error("Failed to generate party");
      const data = await res.json();
      const partyMembers = data.members.map((m: any) => ({
        name: m.name,
        class_key: m.class_key,
        subclass_key: m.subclass_key,
        level: m.level,
        hp: m.hp,
        max_hp: m.max_hp,
        ac: m.ac,
        abilities: m.abilities,
        attacks: m.attacks,
        class_applied: m.class_applied,
        race: m.race ?? "",
        background: m.background ?? "",
        traits: m.traits ?? [],
      }));
      useEncounterStore.getState().set_party(partyMembers);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    } finally {
      set_party_generating(false);
    }
  }

  async function addSingleRandomMember() {
    setError(null);
    try {
      const isEditActive = party_edit.active;
      const body = {
        mode: isEditActive ? "diverse" : party_mode,
        size: 1,
        seed: isEditActive ? party_edit.seed : seed + party.length + 1,
        reckless_p: sim_params.reckless_p,
        charge_p: sim_params.charge_p,
        class_key: party_class_key,
        subclass_keys: party_subclass_keys,
        exclude_class_keys: isEditActive ? party_edit.exclude_class_keys : [],
      };
      const res = await fetch("/api/party/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error("Failed to generate party member");
      const data = await res.json();
      useEncounterStore.getState().add_party_member(data.members[0]);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    }
  }

  const subclasses_for_class = class_subclasses[party_class_key || ""] || [];
  const maxReached = party.length >= 10;
  const isManual = party_mode === "manual";

  if (error) {
    return (
      <div className="zone-content flex flex-col p-4">
        <div className="text-center text-danger py-8">{error}</div>
      </div>
    );
  }

  return (
    <div className="zone-content flex flex-col p-4 h-full gap-4">
      {/* 1. Header de configuración */}
      <PartyHeader
        currentCount={party.length}
        maxCount={10}
        partyMode={party_mode}
        seed={seed}
        isEditing={party_edit.active}
        onModeChange={set_party_mode}
        onBatchEdit={() => setShowBatchEdit(true)}
        onGenerateGroup={generateParty}
        onCancelEdit={() => begin_party_edit()}
        onSaveChanges={() => finish_party_edit()}
        />

      {/* Modal de edición por lotes */}
      <BatchEditModal
        isOpen={showBatchEdit}
        onClose={() => setShowBatchEdit(false)}
      />

      {/* 2. Modos de generación (selector compacto en el header se encarga de los modos,
          esta sección mantiene los filtros de clase/subclase y descripción) */}
      {party_mode === "manual" || party_mode === "random" || party_mode === "diverse" ? (
        <section className="party-modes-desc p-3 border rounded-lg" style={{ borderColor: "var(--color-border)", background: "var(--color-bg-elevated)" }}>
          <p className="text-sm text-muted">{MODE_DESCRIPTIONS[party_mode]}</p>
        </section>
      ) : null}

      {/* Filtros de clase / subclase (solo modos correspondientes) */}
      {(party_mode === "by_class" || party_mode === "by_subclass") && (
        <section className="party-filters p-3 border rounded-lg" style={{ borderColor: "var(--color-border)", background: "var(--color-bg-elevated)" }}>
          <div className="flex flex-col gap-2">
            <label className="block text-xs text-muted uppercase tracking-wider">{t(`${NS}.class_filter.label`)}</label>
            <select
              value={party_class_key || ""}
              onChange={(e) => set_party_class_key(e.target.value || null)}
              className="w-full px-2 py-1.5 rounded border"
              style={{ borderColor: "var(--color-border)", background: "var(--color-bg)" }}
            >
              <option value="">{t(`${NS}.class_filter.select`)}</option>
              {Object.keys(class_subclasses).map((key) => (
                <option key={key} value={key}>
                  {key.charAt(0).toUpperCase() + key.slice(1)}
                </option>
              ))}
            </select>
          </div>
        </section>
      )}

      {(party_mode === "by_subclass") && party_class_key && (
        <section className="party-filters p-3 border rounded-lg" style={{ borderColor: "var(--color-border)", background: "var(--color-bg-elevated)" }}>
          <div className="flex flex-col gap-2">
            <label className="block text-xs text-muted uppercase tracking-wider">{t(`${NS}.subclass_filter.label`)}</label>
            <select
              value={party_subclass_keys[0] || ""}
              onChange={(e) => set_party_subclass_keys(e.target.value ? [e.target.value] : [])}
              className="w-full px-2 py-1.5 rounded border"
              style={{ borderColor: "var(--color-border)", background: "var(--color-bg)" }}
            >
              {subclasses_for_class.map((s) => (
                <option key={s.key} value={s.key}>{s.name}</option>
              ))}
            </select>
          </div>
        </section>
      )}

      {/* 3. Miembros del grupo - grid de 4 columnas */}
      <section className="party-members flex-1 overflow-y-auto">
        <div className="party-members-grid grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
          {party.length === 0 ? (
            <div className="col-span-4 party-empty flex flex-col items-center justify-center py-12 text-center">
              <div className="party-empty-icon flex items-center justify-center" style={{
                width: "var(--space-12)",
                height: "var(--space-12)",
                borderRadius: "var(--radius-lg)",
                background: "var(--color-bg-hover)",
                border: "2px dashed var(--color-border)",
                marginBottom: "var(--space-4)",
              }}>
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" style={{ opacity: "0.5" }}>
                  <circle cx="12" cy="12" r="10" /><path d="M12 2v20M2 12h20" />
                </svg>
              </div>
              <h3 className="party-empty-title font-medium">{t(`${NS}.empty_title`)}</h3>
              <p className="party-empty-desc text-muted text-sm">{t(`${NS}.empty_desc`, { add: t(`${NS}.add_one`) })}</p>
              <button
                type="button"
                className="btn-primary mt-4"
                onClick={async () => { await addSingleRandomMember(); }}
                disabled={maxReached}
              >
                {t(`${NS}.add_one`)}
              </button>
            </div>
          ) : (
            party.map((member, idx) => (
              <MemberCardView
                key={`${member.name}-${idx}`}
                member={member}
                idx={idx}
                isManual={isManual}
                onEdit={(i) => open_editor(i)}
                onRemove={(i) => remove_party_member(i)}
              />
            ))
          )}
        </div>
      </section>
    </div>
  );
}

import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import { PartyHeader } from "./PartyHeader";
import { MemberCardView } from "./MemberCardView";
import { BatchEditModal } from "./BatchEditModal";
import { ConfirmDialog } from "./ConfirmDialog";

const NS = "encounter.party";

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
    update_party_member,
    open_editor,
    sim_params,
    begin_party_edit,
    finish_party_edit,
  } = useEncounterStore();

  const [error, setError] = useState<string | null>(null);
  const [showBatchEdit, setShowBatchEdit] = useState(false);
  const [showConfirmGenerate, setShowConfirmGenerate] = useState(false);
  const [class_subclasses, set_class_subclasses] = useState<Array<{ key: string; name: string; subclasses: { key: string; name: string }[] }>>([]);

  // El seed viene de los parámetros de simulación (los modos aleatorios lo usan)
  const seed = sim_params.seed;

  // Cargar clases y subclases al montar
  useEffect(() => {
    async function loadClasses() {
      try {
        const res = await fetch("/api/catalog/classes");
        if (!res.ok) throw new Error("Failed to fetch classes");
        const data = await res.json();
        // Convertir a un formato más fácil de usar: array de clases con nombre
        const classList = data.classes.map((c: any) => ({
          key: c.key,
          name: c.name,
          subclasses: c.subclasses,
        }));
        set_class_subclasses(classList);
      } catch (e) {
        console.error(e);
      }
    }
    loadClasses();
  }, []);

  async function generateParty() {
    setError(null);
    // Si hay PJ existentes, mostrar confirmación
    if (party.length > 0) {
      setShowConfirmGenerate(true);
      return;
    }
    await doGenerateParty();
  }

  async function doGenerateParty() {
    set_party_generating(true);
    try {
      const body: Record<string, unknown> = {};
      if (party_mode === "manual") {
        body.mode = "manual";
        body.members = party.map((m) => ({
          class_key: m.class_key,
          subclass_key: m.subclass_key,
          level: m.level,
          overrides: {},
        }));
      } else {
        body.mode = "diverse";
        body.size = 4;
        // Para "diverse" con subclase única también
        body.exclude_class_keys = [];
      }
      body.seed = seed;
      body.reckless_p = sim_params.reckless_p;
      body.charge_p = sim_params.charge_p;
      body.class_key = party_class_key;
      body.subclass_keys = party_subclass_keys;
      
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
      
      // Calcular exclusiones dinámicas según el modo
      let excludeClassKeys: string[] = [];
      
      if (isEditActive) {
        // En modo edición, usar las exclusiones guardadas
        excludeClassKeys = party_edit.exclude_class_keys;
      } else if (party_mode === "random") {
        // Modo Aleatorio: excluir clases que ya estén en el grupo
        const classesInGroup = new Set<string>();
        party.forEach(m => classesInGroup.add(m.class_key));
        excludeClassKeys = Array.from(classesInGroup);
      } else if (party_mode === "diverse") {
        // Modo Diverso: excluir clases del grupo
        const classesInGroup = new Set<string>();
        party.forEach(m => classesInGroup.add(m.class_key));
        excludeClassKeys = Array.from(classesInGroup);
      } else if (party_mode === "by_class" && party_class_key) {
        // Modo Por clase: excluir subclases de la clase elegida
        const subclassesInGroup = new Set<string>();
        party.forEach(m => {
          if (m.subclass_key) {
            subclassesInGroup.add(`${m.class_key}:${m.subclass_key}`);
          }
        });
        excludeClassKeys = Array.from(subclassesInGroup);
      }
      
      const body = {
        mode: isEditActive ? "diverse" : party_mode,
        size: 1,
        seed: isEditActive ? party_edit.seed : seed + party.length + 1,
        reckless_p: sim_params.reckless_p,
        charge_p: sim_params.charge_p,
        class_key: party_class_key,
        subclass_keys: party_subclass_keys,
        exclude_class_keys: excludeClassKeys,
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

  const currentClass = class_subclasses.find(c => c.key === party_class_key);
  const subclasses_for_class = currentClass?.subclasses || [];
  const maxReached = party.length >= 10;
  const isEditing = party_edit.active;

  // Determinar si el botón "Añadir" está habilitado según el modo actual
  const addButtonDisabled = isEditing || maxReached ||
    (party_mode === "by_class" && !party_class_key) ||
    (party_mode === "by_subclass" && (!party_class_key || party_subclass_keys.length === 0));

  // Determinar si el botón "Generar grupo" está habilitado
  const generateButtonDisabled = isEditing || maxReached;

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

      {/* 2. Panel "Añadir personajes" */}
      <section className="party-add-panel border rounded-lg p-4" style={{ borderColor: "var(--color-border)", background: "var(--color-bg-elevated)" }}>
        {/* Fila 1: Modo y botón Añadir */}
        <div className="flex items-center gap-4 flex-wrap">
          <span className="text-xs text-muted uppercase tracking-wider">{t(`${NS}.modes.label`)}</span>
          
          {/* Botones de modo segmentados */}
          <div className="inline-flex rounded-md shadow-sm" role="group">
            <button
              type="button"
              className={`px-3 py-1.5 text-sm font-medium rounded-l-md transitions-all ${
                party_mode === "random" 
                  ? "bg-yellow-500 text-white" 
                  : "bg-transparent text-muted border border-transparent hover:border-border"
              }`}
              aria-pressed={party_mode === "random"}
              onClick={() => {
                set_party_mode("random");
                set_party_class_key(null);
                set_party_subclass_keys([]);
              }}
              style={{ 
                borderColor: party_mode === "random" ? "var(--color-primary)" : "var(--color-border)",
                backgroundColor: party_mode === "random" ? "var(--color-primary)" : "var(--color-bg)",
                color: party_mode === "random" ? "var(--color-bg)" : "var(--color-text-muted)"
              }}
            >
              {t(`${NS}.modes.random`)}
            </button>
            <button
              type="button"
              className={`px-3 py-1.5 text-sm font-medium transitions-all ${
                party_mode === "diverse" 
                  ? "bg-yellow-500 text-white rounded-r-md" 
                  : "bg-transparent text-muted border border-transparent hover:border-border rounded-r-md"
              }`}
              aria-pressed={party_mode === "diverse"}
              onClick={() => {
                set_party_mode("diverse");
                set_party_class_key(null);
                set_party_subclass_keys([]);
              }}
              style={{ 
                borderColor: party_mode === "diverse" ? "var(--color-primary)" : "var(--color-border)",
                backgroundColor: party_mode === "diverse" ? "var(--color-primary)" : "var(--color-bg)",
                color: party_mode === "diverse" ? "var(--color-bg)" : "var(--color-text-muted)"
              }}
            >
              {t(`${NS}.modes.diverse`)}
            </button>
            <button
              type="button"
              className={`px-3 py-1.5 text-sm font-medium transitions-all ${
                party_mode === "by_class" 
                  ? "bg-yellow-500 text-white " 
                  : "bg-transparent text-muted border border-transparent hover:border-border"
              }`}
              aria-pressed={party_mode === "by_class"}
              onClick={() => {
                set_party_mode("by_class");
                set_party_subclass_keys([]);
              }}
              style={{ 
                borderColor: party_mode === "by_class" ? "var(--color-primary)" : "var(--color-border)",
                backgroundColor: party_mode === "by_class" ? "var(--color-primary)" : "var(--color-bg)",
                color: party_mode === "by_class" ? "var(--color-bg)" : "var(--color-text-muted)"
              }}
            >
              {t(`${NS}.modes.by_class`)}
            </button>
            <button
              type="button"
              className={`px-3 py-1.5 text-sm font-medium transitions-all ${
                party_mode === "by_subclass" 
                  ? "bg-yellow-500 text-white rounded-r-md" 
                  : "bg-transparent text-muted border border-transparent hover:border-border rounded-r-md"
              }`}
              aria-pressed={party_mode === "by_subclass"}
              onClick={() => {
                set_party_mode("by_subclass");
              }}
              style={{ 
                borderColor: party_mode === "by_subclass" ? "var(--color-primary)" : "var(--color-border)",
                backgroundColor: party_mode === "by_subclass" ? "var(--color-primary)" : "var(--color-bg)",
                color: party_mode === "by_subclass" ? "var(--color-bg)" : "var(--color-text-muted)"
              }}
            >
              {t(`${NS}.modes.by_subclass`)}
            </button>
          </div>
          
          {/* Botón Añadir */}
          <button
            type="button"
            className="btn-primary px-4 py-1.5 text-sm font-medium"
            onClick={() => { addSingleRandomMember(); }}
            disabled={addButtonDisabled}
            title={t(`${NS}.add_button`)}
          >
            {t(`${NS}.add_button`)}
          </button>
        </div>
        
        {/* Fila 2: Paneles de Clase y Subclase (solo por clase/subclase) */}
        {(party_mode === "by_class" || party_mode === "by_subclass") && !isEditing && (
          <div className="mt-4 grid grid-cols-1 md:grid-cols-[3fr_2fr] gap-3">
            {/* Panel de Clase */}
            <div className="flex flex-col gap-2">
              <label className="text-xs text-muted uppercase tracking-wider">{t(`${NS}.class_filter.label`)}</label>
              <div className="flex flex-wrap gap-1.5">
                {class_subclasses.map((c) => (
                  <button
                    key={c.key}
                    type="button"
                    className={`px-2 py-0.5 text-xs rounded transition-all ${
                      party_class_key === c.key
                        ? "bg-yellow-500 text-white"
                        : "bg-transparent text-muted border border-border hover:border-primary"
                    }`}
                    aria-pressed={party_class_key === c.key}
                    onClick={() => {
                      set_party_class_key(party_class_key === c.key ? null : c.key);
                      if (party_mode === "by_subclass") {
                        set_party_subclass_keys([]);
                      }
                    }}
                    style={{
                      borderColor: party_class_key === c.key ? "var(--color-primary)" : "var(--color-border)",
                      backgroundColor: party_class_key === c.key ? "var(--color-primary)" : "var(--color-bg)",
                      color: party_class_key === c.key ? "var(--color-bg)" : "var(--color-text-muted)"
                    }}
                  >
                    {c.name}
                  </button>
                ))}
              </div>
            </div>
            
            {/* Panel de Subclase */}
            {party_mode === "by_subclass" ? (
              party_class_key ? (
                <div className="flex flex-col gap-2">
                  <label className="text-xs text-muted uppercase tracking-wider">
                    {t(`${NS}.subclass_filter.label`, { class: class_subclasses.find(c => c.key === party_class_key)?.name || "" })}
                  </label>
                  <div className="flex flex-wrap gap-1.5">
                    {subclasses_for_class.length > 0 ? (
                      subclasses_for_class.map((s) => (
                        <button
                          key={s.key}
                          type="button"
                          className={`px-2 py-0.5 text-xs rounded transition-all ${
                            party_subclass_keys[0] === s.key
                              ? "bg-yellow-500 text-white"
                              : "bg-transparent text-muted border border-border hover:border-primary"
                          }`}
                          aria-pressed={party_subclass_keys[0] === s.key}
                          onClick={() => {
                            set_party_subclass_keys(party_subclass_keys[0] === s.key ? [] : [s.key]);
                          }}
                          style={{
                            borderColor: party_subclass_keys[0] === s.key ? "var(--color-primary)" : "var(--color-border)",
                            backgroundColor: party_subclass_keys[0] === s.key ? "var(--color-primary)" : "var(--color-bg)",
                            color: party_subclass_keys[0] === s.key ? "var(--color-bg)" : "var(--color-text-muted)"
                          }}
                        >
                          {s.name}
                        </button>
                      ))
                    ) : null}
                  </div>
                </div>
              ) : (
                <div className="text-xs text-muted">
                  {t(`${NS}.class_filter.select`)}
                </div>
              )
            ) : null}
          </div>
        )}
        
        {/* Fila 3: Botón Generar grupo de 4 */}
        <div className="mt-4 flex items-center gap-2">
          <button
            type="button"
            className="btn-primary px-4 py-1.5 text-sm font-medium"
            onClick={generateParty}
            disabled={generateButtonDisabled}
            title={t(`${NS}.generate_group_4`)}
          >
            {party_edit.active || maxReached ? t("common.loading") : t(`${NS}.generate_group_4`)}
          </button>
          <span className="text-xs text-muted">{t(`${NS}.generate_group_help`)}</span>
        </div>
      </section>

      {/* 3. Miembros del grupo - grid de 4 columnas */}
      <section className="party-members flex-1 overflow-y-auto">
        <div className="party-grid">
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
              <p className="party-empty-desc text-muted text-sm">{t(`${NS}.empty_desc`)}</p>
              <button
                type="button"
                className="btn-primary mt-4"
                onClick={async () => { await addSingleRandomMember(); }}
                disabled={maxReached}
              >
                {t(`${NS}.add_button`)}
              </button>
            </div>
          ) : (
            party.map((member, idx) => (
              <MemberCardView
                key={`${member.name}-${idx}`}
                member={member}
                idx={idx}
                isEditing={isEditing}
                onEdit={(i) => open_editor(i)}
                onRemove={(i) => remove_party_member(i)}
                onUpdate={(updates) => update_party_member(idx, updates)}
              />
            ))
          )}
        </div>
      </section>
      
      {/* Diálogo de confirmación para reemplazar grupo */}
      <ConfirmDialog
        title={t("encounter.party.confirm_replace_title")}
        message={t("encounter.party.confirm_replace_message")}
        isOpen={showConfirmGenerate}
        onConfirm={async () => {
          setShowConfirmGenerate(false);
          await doGenerateParty();
        }}
        onCancel={() => setShowConfirmGenerate(false)}
      />
    </div>
  );
}

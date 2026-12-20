import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore, refreshPreview } from "../store/encounterStore";
import { PartyMemberCard } from "./PartyMemberCard";

const NS = "encounter.party";

interface PartyGenerateResponse {
  mode: string;
  seed: number;
  party_seed: number;
  members: {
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
  }[];
}

type PartyMode = "manual" | "random" | "diverse" | "by_class" | "by_subclass";

const MODES: { key: PartyMode; icon: JSX.Element }[] = [
  {
    key: "manual",
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 2L2 7l10 5 10-5-10-5z" /><path d="M2 17l10 5 10-5" /><path d="M2 12l10 5 10-5" />
      </svg>
    ),
  },
  {
    key: "random",
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="4" /><path d="M12 2v20M2 12h20" />
      </svg>
    ),
  },
  {
    key: "diverse",
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 2L2 7l10 5 10-5-10-5z" /><path d="M2 17l10 5 10-5" /><path d="M2 12l10 5 10-5" /><path d="M12 17v5" />
      </svg>
    ),
  },
  {
    key: "by_class",
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 2L3 7v10c0 6 6 6 6 6s6 0 6-6V7z" />
      </svg>
    ),
  },
  {
    key: "by_subclass",
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 2L3 7v10c0 6 6 6 6 6s6 0 6-6V7z" /><circle cx="12" cy="12" r="4" />
      </svg>
    ),
  },
];

const MODE_DESCRIPTIONS: Record<PartyMode, string> = {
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
    party_generating,
    set_party,
    set_party_mode, 
    set_party_class_key, 
    set_party_subclass_keys,
    remove_party_member,
    update_party_member,
    add_party_member,
    open_editor,
    close_editor,
    editor,
  } = useEncounterStore();

  const [error, setError] = useState<string | null>(null);
  const [seed] = useState(1);
  const [class_subclasses, set_class_subclasses] = useState<Record<string, {key: string, name: string}[]>>({});

  useEffect(() => {
    async function fetchSubclasses() {
      try {
        const res = await fetch("/api/catalog/classes");
        if (!res.ok) throw new Error("Failed to fetch classes");
        const data = await res.json();
        const subclasses: Record<string, {key: string, name: string}[]> = {};
        for (const c of data.classes) {
          subclasses[c.key] = c.subclasses;
        }
        set_class_subclasses(subclasses);
      } catch (e) {
        console.error(e);
      }
    }
    fetchSubclasses();
  }, []);

  async function generateParty() {
    setError(null);
    try {
      const body: Record<string, unknown> = {
        mode: party_mode,
        seed,
        reckless_p: 0.5,
        charge_p: 0.5,
        class_key: party_class_key,
        subclass_keys: party_subclass_keys,
      };
      if (party_mode === "manual") {
        body.members = party.map(m => ({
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
      const data: PartyGenerateResponse = await res.json();
      const partyMembers = data.members.map(m => ({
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
      }));
      set_party(partyMembers);
      await refreshPreview();
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    }
  }

  async function addSingleRandomMember() {
    setError(null);
    try {
      const body: Record<string, unknown> = {
        mode: party_mode,
        size: 1,
        seed: seed + party.length + 1,
        reckless_p: 0.5,
        charge_p: 0.5,
        class_key: party_class_key,
        subclass_keys: party_subclass_keys,
      };
      const res = await fetch("/api/party/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error("Failed to generate party member");
      const data: PartyGenerateResponse = await res.json();
      add_party_member(data.members[0]);
      await refreshPreview();
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    }
  }

  async function rerollMember(index: number) {
    setError(null);
    try {
      const res = await fetch("/api/party/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          mode: party_mode, 
          size: 1, 
          seed: seed + index + 1,
          reckless_p: 0.5, 
          charge_p: 0.5,
          class_key: party_class_key,
          subclass_keys: party_subclass_keys,
        }),
      });
      if (!res.ok) throw new Error("Failed to reroll");
      const data: PartyGenerateResponse = await res.json();
      update_party_member(index, data.members[0]);
      await refreshPreview();
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    }
  }

  // function handleLevelChange(index: number, level: number) {
  //   if (level < 1 || level > 20) return;
  //   update_party_member(index, { level, max_hp: Math.max(1, level * 5 + 10) });
  //   void refreshPreview();
  // }
  // Note: PartyMemberCard moderno maneja el editor inline, no se necesita esta función

  const subclasses_for_class = class_subclasses[party_class_key || ""] || [];
  const maxReached = party.length >= 10;
  const progressPct = Math.round((party.length / 10) * 100);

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
       <header className="party-header">
         <div className="party-header-info">
           <h2 id="party-title" className="party-header-title">{t(`${NS}.title`)}</h2>
           <div className="party-header-count flex items-baseline gap-1">
             <span className="party-header-count-current tabular-nums font-display">{party.length}</span>
             <span className="party-header-count-total text-muted">/10</span>
           </div>
         </div>
         <div className="party-header-progress">
           <div className="party-header-progress-label flex justify-between mb-1 text-xs text-muted">
             <span>{t(`${NS}.count`, { count: party.length })}</span>
             <span className="tabular-nums">{progressPct}%</span>
           </div>
           <div className="party-header-progress-track" role="progressbar" aria-valuenow={party.length} aria-valuemin={0} aria-valuemax={10}>
             <div className="party-header-progress-fill" style={{ width: `${progressPct}%` }} />
           </div>
         </div>
         <div className="party-header-actions flex items-center gap-2">
           {party_mode === "manual" && party.length > 0 ? (
             <button
               type="button"
               className="btn-primary party-header-btn"
               onClick={async () => { await generateParty(); }}
               disabled={party_generating || maxReached}
               title={party_generating ? t("common.loading") : t(`${NS}.edit_header`)}
             >
               {party_generating ? t("common.loading") : t(`${NS}.edit_header`)}
             </button>
           ) : (
             <>
               <button
                 type="button"
                 className="btn-add party-header-btn"
                 aria-label={t(`${NS}.add_one`)}
                 onClick={async () => { await addSingleRandomMember(); }}
                 disabled={maxReached}
                 title={maxReached ? t(`${NS}.party_full`) : t(`${NS}.add_one`)}
               >
                 <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                   <line x1="12" y1="5" x2="12" y2="19" /><line x1="5" y1="12" x2="19" y2="12" />
                 </svg>
                 <span>{t(`${NS}.add_one`)}</span>
               </button>
               <button
                 type="button"
                 className="btn-primary party-header-btn"
                 onClick={async () => { await generateParty(); }}
                 disabled={party_generating || maxReached}
                 title={party_generating ? t("common.loading") : t(`${NS}.generate`)}
               >
                 {party_generating ? t("common.loading") : t(`${NS}.generate`)}
               </button>
             </>
           )}
         </div>
       </header>

       {/* 2. Modos de generación */}
       <section className="party-modes" aria-label={t(`${NS}.modes.label`)} role="radiogroup">
         <div className="party-modes-grid">
           {MODES.map(({ key, icon }) => {
             const selected = party_mode === key;
             return (
               <label
                 key={key}
                 className={`party-mode-card ${selected ? "party-mode-card-selected" : ""}`}
                 style={{
                   borderColor: selected ? "var(--party-mode-card-selected-border)" : "var(--party-mode-card-border)",
                 }}
               >
                 <input
                   type="radio"
                   name="party-mode"
                   value={key}
                   checked={selected}
                   onChange={() => set_party_mode(key)}
                   className="sr-only"
                 />
                 <div className="party-mode-icon flex items-center justify-center" style={{
                   width: "var(--space-8)",
                   height: "var(--space-8)",
                   borderRadius: "var(--radius-lg)",
                   background: selected ? "var(--color-primary)" : "var(--color-bg-hover)",
                   color: selected ? "var(--color-bg)" : "var(--color-text)",
                   border: "1px solid var(--color-border)",
                   marginBottom: "var(--space-3)",
                 }}>
                   {icon}
                 </div>
                 <h3 className="party-mode-name font-medium">{t(`${NS}.modes.${key}`)}</h3>
                 <p className="party-mode-desc text-xs text-muted leading-relaxed">{MODE_DESCRIPTIONS[key]}</p>
               </label>
             );
           })}
         </div>
       </section>

       {/* Filtros de clase / subclase (solo modos correspondientes) */}
       {(party_mode === "by_class" || party_mode === "by_subclass") && (
         <section className="party-filters">
           <div className="party-filter-group space-y-2">
             <label className="block text-xs text-muted uppercase tracking-wider">{t(`${NS}.class_filter.label`)}</label>
             <select 
               value={party_class_key || ""} 
               onChange={e => set_party_class_key(e.target.value || null)}
               className="w-full"
             >
               <option value="">{t(`${NS}.class_filter.select`)}</option>
               {Object.keys(class_subclasses).map(key => (
                 <option key={key} value={key}>{key.charAt(0).toUpperCase() + key.slice(1)}</option>
               ))}
             </select>
           </div>
         </section>
       )}

       {(party_mode === "by_subclass") && party_class_key && (
         <section className="party-filters">
           <div className="party-filter-group space-y-2">
             <label className="block text-xs text-muted uppercase tracking-wider">{t(`${NS}.subclass_filter.label`)}</label>
             <select 
               value={party_subclass_keys[0] || ""} 
               onChange={e => set_party_subclass_keys(e.target.value ? [e.target.value] : [])}
               className="w-full"
             >
               {subclasses_for_class.map(s => (
                 <option key={s.key} value={s.key}>{s.name}</option>
               ))}
             </select>
             {party_subclass_keys[0] && (
               <span className="text-xs text-muted">Seleccionado: {subclasses_for_class.find(s => s.key === party_subclass_keys[0])?.name}</span>
             )}
           </div>
         </section>
       )}

       {/* 3. Miembros del grupo */}
       <section className="party-members flex-1 overflow-y-auto">
         <div className="party-members-grid">
           {party.length === 0 ? (
             <div className="party-empty flex flex-col items-center justify-center py-12 text-center">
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
               <PartyMemberCard
                 key={`${member.name}-${idx}`}
                 member={member}
                 idx={idx}
                 party_mode={party_mode}
                 isExpanded={editor.isOpen && editor.selectedIndex === idx}
                 onReroll={rerollMember}
                 onEdit={(i) => open_editor(i)}
                 onRemove={remove_party_member}
                 onClose={close_editor}
                 t={t}
                 NS={NS}
               />
             ))
           )}
         </div>
       </section>
     </div>
   );
}
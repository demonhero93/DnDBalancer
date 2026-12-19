import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import { EditorPanel } from "./EditorPanel";
import { refreshPreview } from "../store/encounterStore";

interface PartyMemberCardProps {
  member: {
    name: string;
    class_key: string;
    subclass_key: string;
    level: number;
    hp: number;
    max_hp: number;
    ac: number;
    abilities: Record<string, number>;
    attacks: { name: string; damage: string; ability: string; range: string }[];
  };
  idx: number;
  onLevelChange: (idx: number, level: number) => void;
  onReroll: (idx: number) => void;
  onEdit: (idx: number) => void;
  onRemove: (idx: number) => void;
  t: (key: string, options?: Record<string, string>) => string;
  NS: string;
}

function PartyMemberCard({
  member,
  idx,
  onLevelChange,
  onReroll,
  onEdit,
  onRemove,
  t,
  NS,
}: PartyMemberCardProps) {
  return (
    <details key={`${member.name}-${idx}`} className="class-group" style={{ border: "1px solid var(--color-border)", borderRadius: "var(--radius-md)" }}>
      <summary className="p-3 cursor-pointer flex items-center justify-between font-medium" style={{ background: "var(--color-bg-elevated)" }}>
        <span>{member.name} <span className="text-muted text-sm ml-2">Nv.{member.level} | HP {member.hp} | CA {member.ac}</span></span>
        <span className="text-muted text-sm">{member.class_key} / {member.subclass_key}</span>
      </summary>
      <div className="p-3 space-y-2" style={{ borderTop: "1px solid var(--color-border)" }}>
        <div className="grid grid-cols-2 gap-2 text-sm">
          <div><span className="text-muted">{t(`${NS}.stats.str`)}:</span> {member.abilities.str}</div>
          <div><span className="text-muted">{t(`${NS}.stats.dex`)}:</span> {member.abilities.dex}</div>
          <div><span className="text-muted">{t(`${NS}.stats.con`)}:</span> {member.abilities.con}</div>
          <div><span className="text-muted">{t(`${NS}.stats.int`)}:</span> {member.abilities.int}</div>
          <div><span className="text-muted">{t(`${NS}.stats.wis`)}:</span> {member.abilities.wis}</div>
          <div><span className="text-muted">{t(`${NS}.stats.cha`)}:</span> {member.abilities.cha}</div>
        </div>
        
        <div className="flex items-center gap-2">
          <label className="text-sm text-muted">{t(`${NS}.level.label`)}</label>
          <input
            type="number"
            value={member.level}
            min="1"
            max="20"
            onChange={e => onLevelChange(idx, parseInt(e.target.value) || 1)}
            className="w-20 text-center"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-1) var(--space-2)",
            }}
          />
        </div>
        
        <div className="space-y-1">
          {member.attacks.map((atk, i) => (
            <div key={i} className="text-sm">
              <span className="font-medium">{atk.name}</span> ({atk.damage}, {atk.ability}, {atk.range})
            </div>
          ))}
        </div>
        
        <div className="flex gap-2 pt-2">
          <button
            className="btn-secondary text-xs px-2 py-1"
            onClick={() => onReroll(idx)}
            disabled={true}
          >
            Reroll
          </button>
          <button
            className="btn-secondary text-xs px-2 py-1"
            onClick={() => onEdit(idx)}
            disabled={true}
          >
            Edit
          </button>
          <button
            className="btn-secondary text-xs px-2 py-1"
            onClick={() => onRemove(idx)}
            disabled={false}
          >
            Delete
          </button>
        </div>
      </div>
    </details>
  );
}

const NS = "encounter.party";

const DEFAULT_PJ = {
  name: "Nuevo PJ",
  class_key: "fighter",
  subclass_key: "champion",
  level: 1,
  hp: 12,
  max_hp: 12,
  ac: 16,
  abilities: { str: 16, dex: 13, con: 14, int: 10, wis: 12, cha: 11 },
  attacks: [{ name: "Greatsword", damage: "2d6+3", ability: "str", range: "melee" }],
};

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
      const res = await fetch("/api/party/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          mode: party_mode, 
          size: 4, 
          seed, 
          reckless_p: 0.5, 
          charge_p: 0.5,
          class_key: party_class_key,
          subclass_keys: party_subclass_keys,
        }),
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

  function handleLevelChange(index: number, level: number) {
    if (level < 1 || level > 20) return;
    update_party_member(index, { level, max_hp: Math.max(1, level * 5 + 10) });
    void refreshPreview();
  }

  const subclasses_for_class = class_subclasses[party_class_key || ""] || [];

  if (error) {
    return (
      <div className="zone-content flex flex-col p-4">
        <div className="text-center text-danger py-8">{error}</div>
      </div>
    );
  }

  return (
    <div className="zone-content flex flex-col p-4 h-full">
      <div className="flex items-center justify-between mb-4">
        <h2 id="party-title" className="text-lg font-display">
          {t(`${NS}.title`)} <span className="text-muted text-sm">({party.length}/10)</span>
        </h2>
        <div className="flex gap-2">
          <button
            className="btn-secondary text-sm"
            style={{ padding: "var(--space-1) var(--space-3)" }}
            onClick={() => add_party_member(DEFAULT_PJ)}
            disabled={party.length >= 10}
          >
            {t(`${NS}.add_one`)}
          </button>
          <button
            className="btn-primary text-sm"
            style={{ padding: "var(--space-1) var(--space-3)" }}
            onClick={async () => { await generateParty(); }}
            disabled={party_generating || party.length >= 10}
          >
            {party_generating ? t("common.loading") : t(`${NS}.add`)}
          </button>
        </div>
      </div>

      <div className="mb-4" role="group" aria-label={t(`${NS}.modes.label`)}>
        {(["manual", "random", "diverse", "by_class", "by_subclass"] as const).map((m) => (
          <label key={m} className="mode-option flex items-center gap-1 px-3 py-1 rounded border transition cursor-pointer" style={{ borderColor: "var(--color-border)" }}>
            <input type="radio" name="party-mode" value={m} checked={party_mode === m} onChange={() => set_party_mode(m)} className="sr-only" />
            <span className="text-sm">{t(`${NS}.modes.${m}`)}</span>
          </label>
        ))}
      </div>

      {(party_mode === "by_class" || party_mode === "by_subclass") && (
        <div className="mb-4 space-y-2">
          <label className="block text-sm mb-1">{t(`${NS}.class_filter.label`)}</label>
          <select 
            value={party_class_key || ""} 
            onChange={e => set_party_class_key(e.target.value || null)}
            className="w-full"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-2) var(--space-3)",
            }}
          >
            <option value="">{t(`${NS}.class_filter.select`)}</option>
            {Object.keys(class_subclasses).map(key => (
              <option key={key} value={key}>{key.charAt(0).toUpperCase() + key.slice(1)}</option>
            ))}
          </select>
        </div>
      )}

      {(party_mode === "by_subclass") && party_class_key && (
        <div className="mb-4 space-y-2">
          <label className="block text-sm mb-1">{t(`${NS}.subclass_filter.label`)}</label>
          <select 
            value={party_subclass_keys.join(",")} 
            onChange={e => set_party_subclass_keys(e.target.value.split(",").filter(Boolean))}
            multiple
            className="w-full"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-2) var(--space-3)",
              minHeight: "80px",
            }}
          >
            {subclasses_for_class.map(s => (
              <option key={s.key} value={s.key}>{s.name}</option>
            ))}
          </select>
          <p className="text-xs text-muted">{t(`${NS}.subclass_filter.help`)}</p>
        </div>
      )}

      <div className="flex-1 overflow-y-auto space-y-2">
        {party.length === 0 ? (
          <p className="text-center text-muted py-8">{t(`${NS}.empty`)}</p>
        ) : (
          <div>
            {party.map((member, idx) => (
              <PartyMemberCard
                key={`${member.name}-${idx}`}
                member={member}
                idx={idx}
                onLevelChange={handleLevelChange}
                onReroll={rerollMember}
                onEdit={open_editor}
                onRemove={remove_party_member}
                t={t}
                NS={NS}
              />
            ))}
          </div>
        )}
      </div>

      <EditorPanel />
    </div>
  );
}

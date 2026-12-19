import { useEffect, useRef, useCallback } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import { getAbilityModifier } from "../utils/calculations";

const abilityKeys = ["str", "dex", "con", "int", "wis", "cha"] as const;
type AbilityKey = (typeof abilityKeys)[number];

const ABILITY_LABELS: Record<AbilityKey, string> = {
  str: "character_editor.stats.str",
  dex: "character_editor.stats.dex",
  con: "character_editor.stats.con",
  int: "character_editor.stats.int",
  wis: "character_editor.stats.wis",
  cha: "character_editor.stats.cha",
};

type EditorTab = "base" | "stats" | "attacks" | "equipment" | "spells" | "origin";

const TAB_LABELS: Record<EditorTab, string> = {
  base: "character_editor.tabs.base",
  stats: "character_editor.tabs.stats",
  attacks: "character_editor.tabs.attacks",
  equipment: "character_editor.tabs.equipment",
  spells: "character_editor.tabs.spells",
  origin: "character_editor.tabs.origin",
};

export function EditorPanel() {
  const { t } = useTranslation("character_editor");
  const {
    editor,
    party,
    close_editor,
    set_editor_tab,
    update_editor_draft,
    reset_editor_field,
    reset_editor_all,
    save_editor,
    preview_members,
  } = useEncounterStore();

  const panelRef = useRef<HTMLDivElement>(null);
  const previousActiveElement = useRef<HTMLElement | null>(null);

  // Focus trap and ESC handling
  useEffect(() => {
    if (!editor.isOpen) return;

    previousActiveElement.current = document.activeElement as HTMLElement;
    const panel = panelRef.current;
    if (panel) {
      panel.focus();
    }

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        close_editor();
      }
      // Tab trapping
      if (e.key === "Tab" && panel) {
        const focusable = panel.querySelectorAll<HTMLElement>(
          'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
        );
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last?.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first?.focus();
        }
      }
    };

    document.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("keydown", handleKeyDown);
      previousActiveElement.current?.focus();
    };
  }, [editor.isOpen, close_editor]);

  // Update draft on live changes with debounce
  const debouncedUpdate = useRef<Record<string, NodeJS.Timeout>>({});
  const handleInputChange = useCallback((field: keyof import("../store/encounterStore").PartyMember, value: unknown) => {
    // Clear previous timeout for this field
    if (debouncedUpdate.current[field]) {
      clearTimeout(debouncedUpdate.current[field]);
    }
    // Debounce 300ms
    debouncedUpdate.current[field] = setTimeout(() => {
      update_editor_draft(field, value);
    }, 300);
  }, [update_editor_draft]);

  // Cleanup timeouts on unmount
  useEffect(() => {
    const timeouts = debouncedUpdate.current;
    return () => {
      Object.values(timeouts).forEach(clearTimeout);
    };
  }, []);

  if (!editor.isOpen || editor.selectedIndex === null || !editor.draft) {
    return null;
  }

  const member = editor.draft;
  const original = editor.originalSnapshot;

  // Helper to check if field differs from original (template)
  const isFieldOverridden = (field: keyof typeof member) => {
    if (!original) return false;
    return member[field] !== original[field];
  };

  // Render a single ability row
  const renderAbilityRow = (ability: typeof abilityKeys[number]) => {
    const value = member.abilities[ability];
    const mod = getAbilityModifier(value);
    
    return (
      <div key={ability} className="flex items-center gap-2">
        <label className="text-sm text-muted w-12" htmlFor={`ability-${ability}`}>
          {t(ABILITY_LABELS[ability])}
        </label>
        <div className="flex items-center gap-1">
          <input
            id={`ability-${ability}`}
            type="number"
            min="1"
            max="30"
            value={member.abilities[ability]}
            onChange={(e) => handleInputChange("abilities", { ...member.abilities, [ability]: parseInt(e.target.value) || 1 })}
            className="w-16 text-center"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-1) var(--space-2)",
            }}
          />
          <span className="text-sm font-mono tabular-nums w-8 text-right">
            {mod >= 0 ? "+" : ""}{mod}
          </span>
          {isFieldOverridden("abilities") && (
            <span 
              className="text-warning cursor-help" 
              title={t("character_editor.override.asterisk_tooltip")}
              aria-label={t("character_editor.override.asterisk_tooltip")}
            >
              *
            </span>
          )}
          <button
            type="button"
            className="text-xs text-muted hover:text-primary"
            onClick={() => reset_editor_field("abilities")}
            title={t("character_editor.override.reset_field")}
            aria-label={t("character_editor.override.reset_field")}
          >
            ⟲
          </button>
        </div>
      </div>
    );
  };

  // Base tab content
  const renderBaseTab = () => {
    const templateClass = editor.originalSnapshot?.class_key;
    const templateSubclass = editor.originalSnapshot?.subclass_key;
    const templateLevel = editor.originalSnapshot?.level;

    return (
      <div className="space-y-4">
        {/* Class/Subclass cascade with search */}
        <div className="space-y-3">
          <div>
            <label className="block text-sm mb-1">{t("character_editor.base.class")}</label>
            <select
              value={member.class_key}
              onChange={(e) => handleInputChange("class_key", e.target.value)}
              className="w-full"
              style={{
                background: "var(--color-bg-elevated)",
                color: "var(--color-text)",
                border: "1px solid var(--color-border)",
                borderRadius: "var(--radius-md)",
                padding: "var(--space-2) var(--space-3)",
              }}
            >
              <option value="">{t("character_editor.base.search_placeholder")}</option>
              {/* Classes would be loaded from catalog - for now using party templates */}
            </select>
          </div>
          
          <div>
            <label className="block text-sm mb-1">{t("character_editor.base.subclass")}</label>
            <select
              value={member.subclass_key}
              onChange={(e) => handleInputChange("subclass_key", e.target.value)}
              className="w-full"
              style={{
                background: "var(--color-bg-elevated)",
                color: "var(--color-text)",
                border: "1px solid var(--color-border)",
                borderRadius: "var(--radius-md)",
                padding: "var(--space-2) var(--space-3)",
              }}
            >
              <option value="">{t("character_editor.base.subclass_search_placeholder")}</option>
              {/* Subclasses would be loaded based on class */}
            </select>
          </div>
          
          <div>
            <label className="block text-sm mb-1">{t("character_editor.base.level")}</label>
            <div className="flex items-center gap-2">
              <input
                type="number"
                min="1"
                max="20"
                value={member.level}
                onChange={(e) => handleInputChange("level", parseInt(e.target.value) || 1)}
                className="w-20 text-center"
                style={{
                  background: "var(--color-bg-elevated)",
                  color: "var(--color-text)",
                  border: "1px solid var(--color-border)",
                  borderRadius: "var(--radius-md)",
                  padding: "var(--space-1) var(--space-2)",
                }}
              />
              {/* Level warning */}
              {editor.selectedIndex !== null && party[editor.selectedIndex!] && (
                <span className="text-xs text-warning">
                  {t("character_editor.level_warning_info", { level: member.level })}
                </span>
              )}
            </div>
          </div>

          {/* Template base info */}
          {templateClass && templateSubclass && templateLevel && (
            <p className="text-xs text-muted">
              {t("character_editor.base.template_base", {
                class: templateClass,
                subclass: templateSubclass,
                level: templateLevel,
              })}
            </p>
          )}

          <div className="pt-2">
            <button
              type="button"
              className="btn-secondary text-sm w-full"
              onClick={reset_editor_all}
              disabled={!editor.isDirty}
            >
              {t("character_editor.base.reset")}
            </button>
          </div>
        </div>
      </div>
      );
    };

  const renderStatsTab = () => {
    const preview = preview_members[editor.selectedIndex!] as import("../store/encounterStore").PreviewMemberOutput | undefined;
    if (!preview) return null;

    return (
      <div className="space-y-4">
        <div className="space-y-2">
          <h3 className="text-sm font-medium">{t("character_editor.stats.abilities")}</h3>
          <p className="text-xs text-muted">{t("character_editor.stats.hp_note")}</p>
          <p className="text-xs text-muted">{t("character_editor.stats.auto_note")}</p>
          <div className="space-y-2">
            {abilityKeys.map(renderAbilityRow)}
          </div>
        </div>

        <div className="pt-4 border-t" style={{ borderColor: "var(--color-border)" }}>
          <div className="grid grid-cols-3 gap-4 text-center">
            <div>
              <p className="text-xs text-muted">{t("character_editor.stats.hp")}</p>
              <p className="font-mono text-lg">{member.max_hp}</p>
            </div>
            <div>
              <p className="text-xs text-muted">{t("character_editor.stats.ac")}</p>
              <p className="font-mono text-lg">{member.ac}</p>
            </div>
            <div>
              <p className="text-xs text-muted">{t("character_editor.stats.proficiency")}</p>
              <p className="font-mono text-lg">{preview.proficiency_bonus}</p>
            </div>
          </div>
          <p className="text-xs text-muted mt-2">{t("character_editor.stats.hp_note")}</p>
          <p className="text-xs text-muted">{t("character_editor.stats.auto_note")}</p>
        </div>
      </div>
      );
    };

  // Attacks tab
  const renderAttacksTab = () => (
    <div className="space-y-4">
      <div className="space-y-2">
        <h3 className="text-sm font-medium">{t("character_editor.attacks.title")}</h3>
        <div className="space-y-2">
          {member.attacks.map((attack, idx) => (
            <div key={idx} className="flex items-center gap-2 bg-elevated rounded p-3" style={{ background: "var(--color-bg-elevated)" }}>
              <div className="flex-1 flex flex-col gap-1">
                <div className="flex items-center gap-2">
                  <label className="text-sm text-muted w-12" htmlFor={`attack-${idx}-name`}>{t("character_editor.attacks.name")}</label>
                  <input
                    type="text"
                    id={`attack-${idx}-name`}
                    value={attack.name}
                    onChange={(e) => handleInputChange("attacks", member.attacks.map((a, i) => i === idx ? { ...a, name: e.target.value } : a))}
                    className="w-full text-center"
                    style={{
                      background: "var(--color-bg-elevated)",
                      color: "var(--color-text)",
                      border: "1px solid var(--color-border)",
                      borderRadius: "var(--radius-md)",
                      padding: "var(--space-1) var(--space-2)",
                    }}
                  />
                </div>
                <div className="grid grid-cols-3 gap-2">
                  <div>
                    <label className="text-xs text-muted" htmlFor={`attack-${idx}-damage`}>{t("character_editor.attacks.damage")}</label>
                    <input
                      type="text"
                      id={`attack-${idx}-damage`}
                      value={attack.damage}
                      onChange={(e) => handleInputChange("attacks", member.attacks.map((a, i) => i === idx ? { ...a, damage: e.target.value } : a))}
                      className="w-full text-center"
                      style={{
                        background: "var(--color-bg-elevated)",
                        color: "var(--color-text)",
                        border: "1px solid var(--color-border)",
                        borderRadius: "var(--radius-md)",
                        padding: "var(--space-1) var(--space-2)",
                      }}
                    />
                  </div>
                  <div>
                    <label className="text-xs text-muted" htmlFor={`attack-${idx}-ability`}>{t("character_editor.attacks.ability")}</label>
                    <input
                      type="text"
                      id={`attack-${idx}-ability`}
                      value={attack.ability}
                      onChange={(e) => handleInputChange("attacks", member.attacks.map((a, i) => i === idx ? { ...a, ability: e.target.value } : a))}
                      className="w-full text-center"
                      style={{
                        background: "var(--color-bg-elevated)",
                        color: "var(--color-text)",
                        border: "1px solid var(--color-border)",
                        borderRadius: "var(--radius-md)",
                        padding: "var(--space-1) var(--space-2)",
                      }}
                    />
                  </div>
                  <div>
                    <label className="text-xs text-muted" htmlFor={`attack-${idx}-range`}>{t("character_editor.attacks.range")}</label>
                    <input
                      type="text"
                      id={`attack-${idx}-range`}
                      value={attack.range}
                      onChange={(e) => handleInputChange("attacks", member.attacks.map((a, i) => i === idx ? { ...a, range: e.target.value } : a))}
                      className="w-full text-center"
                      style={{
                        background: "var(--color-bg-elevated)",
                        color: "var(--color-text)",
                        border: "1px solid var(--color-border)",
                        borderRadius: "var(--radius-md)",
                        padding: "var(--space-1) var(--space-2)",
                      }}
                    />
                  </div>
                </div>
              </div>
              <button
                type="button"
                className="text-xs text-muted hover:text-danger"
                onClick={() => handleInputChange("attacks", member.attacks.filter((_, i) => i !== idx))}
                title={t("character_editor.attacks.remove")}
                aria-label={t("character_editor.attacks.remove")}
              >
                ×
              </button>
            </div>
          ))}
          <div className="pt-2">
            <button
              type="button"
              className="btn-secondary text-sm w-full"
              onClick={() => handleInputChange("attacks", [...member.attacks, { name: "", damage: "", ability: "", range: "" }])}
            >
              {t("character_editor.attacks.add")}
            </button>
          </div>
        </div>
      </div>
    </div>
  );

  // Equipment tab
  const renderEquipmentTab = () => (
    <div className="space-y-4">
      <div className="space-y-2">
        <h3 className="text-sm font-medium">{t("character_editor.equipment.title")}</h3>
        <p className="text-xs text-muted">{t("character_editor.equipment.notice")}</p>
        <div className="pt-4 border-t" style={{ borderColor: "var(--color-border)" }}>
          <div className="grid grid-cols-2 gap-4 text-center text-sm">
            <div>
              <p className="text-muted">{t("character_editor.equipment.main_weapon")}</p>
              <p className="text-sm text-muted">—</p>
            </div>
            <div>
              <p className="text-muted">{t("character_editor.equipment.armor")}</p>
              <p className="text-sm text-muted">—</p>
            </div>
            <div>
              <p className="text-muted">{t("character_editor.equipment.shield")}</p>
              <p className="text-sm text-muted">—</p>
            </div>
            <div>
              <p className="text-muted">{t("character_editor.equipment.objects")}</p>
              <p className="text-sm text-muted">—</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );

  // Spells tab
  const renderSpellsTab = () => {
    const preview = preview_members[editor.selectedIndex!] as import("../store/encounterStore").PreviewMemberOutput | undefined;
    const spellcasting = preview?.spellcasting;

    return (
      <div className="space-y-4">
        {!spellcasting ? (
          <div className="space-y-2 text-center py-8">
            <p className="text-xs text-muted">{t("character_editor.spells.notice")}</p>
          </div>
        ) : (
          <>
            <div className="space-y-2">
              <h3 className="text-sm font-medium">{t("character_editor.spells.title")}</h3>
              <div className="grid grid-cols-3 gap-4 text-center">
                <div>
                  <p className="text-xs text-muted">{t("character_editor.spells.ability")}</p>
                  <p className="font-mono text-sm">{spellcasting.spellcasting_ability}</p>
                </div>
                <div>
                  <p className="text-xs text-muted">{t("character_editor.spells.dc")}</p>
                  <p className="font-mono text-sm">{spellcasting.spell_save_dc}</p>
                </div>
                <div>
                  <p className="text-xs text-muted">{t("character_editor.spells.attack")}</p>
                  <p className="font-mono text-sm">{spellcasting.spell_attack_bonus}</p>
                </div>
              </div>
            </div>
            <div className="space-y-2">
              <h4 className="text-sm font-medium mb-2">{t("character_editor.spells.slots")}</h4>
              <div className="grid grid-cols-9 gap-1">
                {Object.entries(spellcasting.slots).map(([level, slot]) => (
                  <div key={level} className="flex flex-col items-center gap-1">
                    <div className="text-xs text-muted">{slot.level}</div>
                    <div className="w-6 h-6 bg-elevated rounded flex items-center justify-center text-xs" style={{ background: "var(--color-bg-elevated)" }}>
                      {slot.max > 0 ? slot.max : "—"}
                    </div>
                    <div className="text-[10px] text-muted">{slot.used}</div>
                  </div>
                ))}
              </div>
            </div>
          </>
        )}
      </div>
  );
  };

  // Origin tab
  const renderOriginTab = () => (
    <div className="space-y-4">
      <div className="space-y-2">
        <h3 className="text-sm font-medium">{t("character_editor.origin.title")}</h3>
        <div className="grid grid-cols-2 gap-4 text-sm">
          <div>
            <p className="text-muted">{t("character_editor.origin.race")}</p>
            <p className="text-sm">—</p>
          </div>
          <div>
            <p className="text-muted">{t("character_editor.origin.background")}</p>
            <p className="text-sm">—</p>
          </div>
        </div>
        <div className="pt-4 border-t" style={{ borderColor: "var(--color-border)" }}>
          <h4 className="text-sm font-medium mb-2">{t("character_editor.origin.traits")}</h4>
          <p className="text-xs text-muted">{t("character_editor.origin.subtitle")}</p>
          <div className="space-y-1">
            {/* Traits would be listed here based on class/subclass data */}
          </div>
        </div>
      </div>
    </div>
  );

  const renderTab = () => {
    switch (editor.tab) {
      case "base": return renderBaseTab();
      case "stats": return renderStatsTab();
      case "attacks": return renderAttacksTab();
      case "equipment": return renderEquipmentTab();
      case "spells": return renderSpellsTab();
      case "origin": return renderOriginTab();
      default: return renderBaseTab();
    }
  };

  return (
    <div
      ref={panelRef}
      className="fixed inset-y-0 right-0 z-50 w-full max-w-md bg-bg-primary shadow-xl flex flex-col"
      style={{ borderLeft: "1px solid var(--color-border)" }}
      role="dialog"
      aria-modal="true"
      aria-labelledby="editor-title"
    >
      <div className="flex items-center justify-between p-4 border-b" style={{ borderColor: "var(--color-border)" }}>
        <h2 id="editor-title" className="text-lg font-display">
          {t("character_editor.title", { name: editor.draft?.name || "" })}
        </h2>
        <div className="flex items-center gap-2">
          {editor.isDirty && (
            <span 
              className="text-xs text-warning flex items-center gap-1"
              title={t("character_editor.unsaved_tooltip")}
            >
              <span className="text-warning">●</span>
              {t("character_editor.unsaved")}
            </span>
          )}
          <button
            type="button"
            className="p-1 rounded hover:bg-bg-elevated transition"
            onClick={close_editor}
            aria-label={t("character_editor.close_editor")}
          >
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <line x1="18" y1="6" x2="6" y2="18" />
              <line x1="6" y1="6" x2="18" y2="18" />
            </svg>
          </button>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex border-b" style={{ borderColor: "var(--color-border)" }} role="tablist">
        {[...Object.keys(TAB_LABELS) as EditorTab[]].map((tabKey) => (
          <button
            key={tabKey}
            role="tab"
            aria-selected={editor.tab === tabKey}
            onClick={() => set_editor_tab(tabKey)}
            className={`px-4 py-2 text-sm font-medium transition ${editor.tab === tabKey
              ? "bg-primary text-white"
              : "text-muted hover:text-white"}`}
          >
            {t(TAB_LABELS[tabKey])}
          </button>
        ))}
      </div>

      {/* Tab content */}
      <div className="flex-1 overflow-y-auto p-4">
        {renderTab()}
      </div>

      {/* Footer */}
      <div className="p-4 border-t flex gap-2 justify-end" style={{ borderColor: "var(--color-border)" }}>
        <button
          type="button"
          className="btn-secondary"
          onClick={reset_editor_all}
          disabled={!editor.isDirty}
        >
          {t("character_editor.base.reset")}
        </button>
        <button
          type="button"
          className="btn-primary"
          onClick={save_editor}
          disabled={!editor.isDirty}
        >
          {t("common.save")}
        </button>
      </div>
    </div>
  );
}
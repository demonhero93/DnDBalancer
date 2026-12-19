import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import { buildEncounterJSON } from "../store/encounterStore";

interface HeaderProps {
  currentLang: "es" | "en";
  onLangChange: (lang: "es" | "en") => void;
  theme: "dark" | "light";
  onThemeToggle: () => void;
}

export function Header({ currentLang, onLangChange, theme, onThemeToggle }: HeaderProps) {
  const { t } = useTranslation();
  const { party, enemies, can_simulate } = useEncounterStore();

  function downloadEncounter() {
    if (party.length === 0 && enemies.length === 0) return;
    const json = buildEncounterJSON(useEncounterStore.getState());
    const blob = new Blob([JSON.stringify(json, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `encounter-${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
    window.dispatchEvent(new Event("dndsim:save"));
  }

  return (
    <header className="header flex items-center justify-between p-4 border-b" style={{ borderColor: "var(--color-border)" }}>
      <div className="flex items-center gap-4">
        <h1 className="text-2xl font-display">{t("app.name")}</h1>
        <nav className="flex gap-2" role="tablist" aria-label={t("header.tabs.label")}>
          <button
            role="tab"
            aria-selected={true}
            className="px-3 py-1 rounded text-sm transition"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-primary)",
            }}
          >
            {t("header.tabs.encounter")}
          </button>
          <button
            role="tab"
            aria-selected={false}
            className="px-3 py-1 rounded text-sm transition"
            style={{
              background: "transparent",
              color: "var(--color-text-muted)",
            }}
          >
            {t("header.tabs.results")}
          </button>
        </nav>
      </div>

      <div className="flex items-center gap-4">
        {/* Selector de idioma */}
        <div className="flex items-center gap-1" role="group" aria-label={t("header.language.label")}>
          <button
            onClick={() => onLangChange("es")}
            aria-pressed={currentLang === "es"}
            className="px-2 py-1 text-xs rounded transition"
            style={{
              background: currentLang === "es" ? "var(--color-primary)" : "transparent",
              color: currentLang === "es" ? "var(--color-bg)" : "var(--color-text)",
            }}
          >
            {t("header.language.es")}
          </button>
          <button
            onClick={() => onLangChange("en")}
            aria-pressed={currentLang === "en"}
            className="px-2 py-1 text-xs rounded transition"
            style={{
              background: currentLang === "en" ? "var(--color-primary)" : "transparent",
              color: currentLang === "en" ? "var(--color-bg)" : "var(--color-text)",
            }}
          >
            {t("header.language.en")}
          </button>
        </div>

        {/* Toggle tema */}
        <button
          onClick={onThemeToggle}
          aria-label={theme === "dark" ? t("header.theme.toggle_light") : t("header.theme.toggle_dark")}
          className="p-2 rounded transition"
          style={{ background: "var(--color-bg-elevated)", color: "var(--color-text)" }}
        >
          {theme === "dark" ? (
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="12" cy="12" r="5" />
              <line x1="12" y1="1" x2="12" y2="3" />
              <line x1="12" y1="21" x2="12" y2="23" />
              <line x1="4.22" y1="4.22" x2="5.64" y2="5.64" />
              <line x1="18.36" y1="18.36" x2="19.78" y2="19.78" />
              <line x1="1" y1="12" x2="3" y2="12" />
              <line x1="21" y1="12" x2="23" y2="12" />
              <line x1="4.22" y1="19.78" x2="5.64" y2="18.36" />
              <line x1="18.36" y1="5.64" x2="19.78" y2="4.22" />
            </svg>
          ) : (
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
            </svg>
          )}
        </button>

        {/* Botones de acción */}
        <div className="flex gap-2">
          <button 
            className="btn-secondary px-4 py-2 rounded text-sm"
            disabled={party.length === 0 && enemies.length === 0}
            title={t("header.actions.save.tooltip")}
            onClick={downloadEncounter}
          >
            {t("header.actions.save")}
          </button>
          <button 
            className="btn-primary px-4 py-2 rounded text-sm font-medium"
            disabled={!can_simulate()}
            title={t("header.actions.simulate.tooltip")}
            onClick={() => window.dispatchEvent(new Event("dndsim:start-simulation"))}
          >
            {t("header.actions.simulate")}
          </button>
        </div>
      </div>
    </header>
  );
}
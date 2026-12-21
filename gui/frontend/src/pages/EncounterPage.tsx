import { useState } from "react";
import { useTranslation } from "react-i18next";
import { PartyZone } from "../components/party/PartyZone";
import { EnemiesZone } from "../components/EnemiesZone";
import { SimulationZone } from "../components/SimulationZone";
import { ResultsPage } from "./ResultsPage";

type Tab = "encounter" | "results";

export function EncounterPage() {
  const { t } = useTranslation(); // default namespace con todas las claves completas
  const [activeTab, setActiveTab] = useState<Tab>("encounter");

  return (
    <div className="encounter-page flex flex-col h-screen">
      {/* Header con tabs principales */}
      <header className="flex items-center justify-between p-4 border-b bg-elevated" style={{ borderColor: "var(--color-border)", background: "var(--color-bg-elevated)" }}>
        <h1 className="text-xl font-display">{t("app.name")}</h1>
        <nav className="flex gap-2" role="tablist" aria-label={t("header.tabs.label")}>
          <button
            role="tab"
            aria-selected={activeTab === "encounter"}
            onClick={() => setActiveTab("encounter")}
            className={`px-4 py-2 rounded text-sm font-medium transition ${activeTab === "encounter"
              ? "bg-primary text-white"
              : "bg-transparent text-muted hover:text-white"}`}
          >
            {t("header.tabs.encounter")}
          </button>
          <button
            role="tab"
            aria-selected={activeTab === "results"}
            onClick={() => setActiveTab("results")}
            className={`px-4 py-2 rounded text-sm font-medium transition ${activeTab === "results"
              ? "bg-primary text-white"
              : "bg-transparent text-muted hover:text-white"}`}
          >
            {t("header.tabs.results")}
          </button>
        </nav>
        <div className="flex items-center gap-2">
          {/* Selector idioma */}
          <div className="flex items-center gap-1" role="group" aria-label={t("header.language.label")}>
            <button className="px-2 py-1 text-xs rounded transition text-muted hover:text-white">{t("header.language.es")}</button>
            <button className="px-2 py-1 text-xs rounded transition text-primary font-medium">{t("header.language.en")}</button>
          </div>
          <button className="btn-secondary px-4 py-2 rounded text-sm">{t("header.actions.save")}</button>
          <button 
            className="btn-primary px-4 py-2 rounded text-sm font-medium"
            onClick={() => window.dispatchEvent(new Event("dndsim:start-simulation"))}
            title={t("header.actions.simulate.tooltip")}
          >
            {t("header.actions.simulate")}
          </button>
        </div>
      </header>

      {/* Contenido principal */}
      <main className="flex-1 overflow-hidden">
        {activeTab === "encounter" && (
          <div className="grid grid-cols-3 gap-4 h-full" style={{ minHeight: "calc(100vh - 120px)" }}>
            {/* Zona Grupo */}
            <section className="zone party-zone" aria-labelledby="party-title">
              <PartyZone />
            </section>

            {/* Zona Enemigos */}
            <section className="zone enemies-zone" aria-labelledby="enemies-title">
              <EnemiesZone />
            </section>

            {/* Zona Simulación */}
            <section className="zone simulation-zone" aria-labelledby="simulation-title">
              <SimulationZone />
            </section>
          </div>
        )}

        {activeTab === "results" && (
          <ResultsPage />
        )}
      </main>
    </div>
  );
}
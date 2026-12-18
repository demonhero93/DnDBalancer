import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";

interface SimulationResult {
  n: number;
  win_rate: { pjs: number; monsters: number; draws: number };
  draw_rate: number;
  rounds_avg: number;
  rounds_median: number;
  rounds_max: number;
  hp_left_avg: Record<string, number>;
  hp_max: Record<string, number>;
  hp_left_pct_avg: Record<string, number>;
  damage_dealt_avg: Record<string, number>;
  damage_received_avg: Record<string, number>;
  teams: Record<string, "PJ" | "NPC">;
  conditions_applied_avg: Record<string, number>;
  turns_lost_incapacitated_avg: Record<string, number>;
  escape_attempts_avg: Record<string, number>;
  escape_successes_avg: Record<string, number>;
  attacks_vs_at_range_avg: number;
  legendary_actions_used_avg: Record<string, number>;
  legendary_points_spent_avg: number;
  legendary_resistances_used_avg: number;
  any_pj_downed_rate: number;
  multi_pj_downed_rate: number;
  pj_downed_rate: Record<string, number>;
  hp_min_frac_p5: number;
  hp_min_frac_p10: number;
  hp_min_frac_p25: number;
  hp_min_frac_p10_by_name: Record<string, number>;
  rounds_std: number;
  rounds_p10: number;
  rounds_p50: number;
  rounds_p90: number;
  rounds_p99: number;
  rounds_dist: Record<string, number>;
  hp_left_dist: Record<string, number[]>;
  damage_dealt_dist: Record<string, number[]>;
  damage_received_dist: Record<string, number[]>;
  first_combat_log: string[] | null;
}

interface CombatantSummary {
  name: string;
  type: "PJ" | "NPC" | "Monstruo";
  damage_dealt: number;
  damage_received: number;
  hp_remaining: number;
  hp_p10: number;
  hp_p90: number;
  survival: number;
}

type ResultsTab = "summary" | "combatants" | "rounds" | "risk" | "log" | "data";

const ChartPlaceholder: React.FC<{ label: string; style?: React.CSSProperties }> = ({ label, style }) => (
  <div className="bg-elevated rounded flex items-center justify-center" style={{ 
    background: "var(--color-bg-elevated)", 
    border: "1px solid var(--color-border)",
    minHeight: "200px",
    ...style
  }}>
    <span className="text-muted">📊 {label}</span>
  </div>
);

export function ResultsPage() {
  const { t } = useTranslation("results");
  const [activeTab, setActiveTab] = useState<ResultsTab>("summary");
  const [result, setResult] = useState<SimulationResult | null>(null);
  const [showIndividuals, setShowIndividuals] = useState(false);
  const [logFilters, setLogFilters] = useState({
    onlyDamage: false,
    hideMisses: false,
    byCombatant: false,
  });

  useEffect(() => {
    const stored = sessionStorage.getItem("lastSimulationResult");
    if (stored) {
      try {
        setResult(JSON.parse(stored));
      } catch {
        // Ignore parse errors
      }
    }
  }, []);

  function downloadJSON() {
    if (!result) return;
    const blob = new Blob([JSON.stringify(result, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `simulation-result-${result.n}-${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
  }

  function getCombatantSummaries(): CombatantSummary[] {
    if (!result) return [];
    const summaries: CombatantSummary[] = [];
    Object.entries(result.teams).forEach(([name, type]) => {
      summaries.push({
        name,
        type,
        damage_dealt: result.damage_dealt_avg[name] || 0,
        damage_received: result.damage_received_avg[name] || 0,
        hp_remaining: result.hp_left_avg[name] || 0,
        hp_p10: result.hp_left_dist[name]?.[0] || result.hp_left_avg[name] || 0,
        hp_p90: result.hp_left_dist[name]?.slice(-1)[0] || result.hp_left_avg[name] || 0,
        survival: ((result.hp_left_pct_avg[name] || 0) * 100),
      });
    });
    return summaries;
  }

  function renderSummaryTab() {
    if (!result) return <div className="text-center text-muted py-8">{t("common.loading")}</div>;
    return (
      <div className="space-y-6">
        <section>
          <h2 className="text-lg font-medium mb-3">{t("summary.wins.title")}</h2>
          <ChartPlaceholder label={t("summary.wins.title")} style={{ minHeight: "160px" }} />
          <div className="text-sm text-muted mt-2">
            {t("summary.wins.margin_note")}: ±{(1.96 * Math.sqrt(0.5 * 0.5 / result.n) * 100).toFixed(1)}%
          </div>
        </section>

        <section className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h2 className="text-lg font-medium mb-3">{t("summary.kpis.title")}</h2>
            <div className="grid grid-cols-2 gap-2 text-sm">
              <div><span className="text-muted">{t("summary.kpis.avg_rounds")}:</span> <span className="font-mono tabular-nums font-bold">{result.rounds_avg.toFixed(1)}</span></div>
              <div><span className="text-muted">{t("summary.kpis.median_rounds")}:</span> <span className="font-mono tabular-nums">{result.rounds_median}</span></div>
              <div><span className="text-muted">{t("summary.kpis.max_rounds")}:</span> <span className="font-mono tabular-nums">{result.rounds_max}</span></div>
              <div><span className="text-muted">{t("summary.kpis.p_any_fall")}:</span> <span className="font-bold text-danger">{(result.any_pj_downed_rate * 100).toFixed(1)}%</span></div>
              <div><span className="text-muted">{t("summary.kpis.p_defeat")}:</span> <span className="font-bold text-danger">{(result.win_rate.monsters * 100).toFixed(1)}%</span></div>
              <div><span className="text-muted">{t("summary.kpis.p_draw")}:</span> <span className="font-bold text-muted">{(result.draw_rate * 100).toFixed(1)}%</span></div>
            </div>
          </div>

          <div>
            <h2 className="text-lg font-medium mb-3">{t("summary.difficulty.official")}</h2>
            <div className="mb-4">
              <div className="h-4 rounded overflow-hidden flex" style={{ background: "var(--color-bg-elevated)" }}>
                <div className="h-full" style={{ width: "33%", background: "var(--color-secondary)" }}></div>
                <div className="h-full" style={{ width: "33%", background: "var(--color-warning)" }}></div>
                <div className="h-full" style={{ width: "34%", background: "var(--color-danger)" }}></div>
              </div>
              <p className="text-sm text-muted mt-1">{t("summary.difficulty.official_tooltip")}</p>
            </div>
            <h2 className="text-lg font-medium mb-3 mt-6">{t("summary.difficulty.simulated")}</h2>
            <div className="h-4 rounded overflow-hidden flex" style={{ background: "var(--color-bg-elevated)" }}>
              <div className="h-full" style={{ width: "25%", background: "var(--color-secondary)" }}></div>
              <div className="h-full" style={{ width: "35%", background: "var(--color-warning)" }}></div>
              <div className="h-full" style={{ width: "25%", background: "var(--color-danger)" }}></div>
              <div className="h-full" style={{ width: "15%", background: "#8b0000" }}></div>
            </div>
            <p className="text-xs text-muted mt-1">{t("summary.difficulty.simulated_tooltip")}</p>
          </div>
        </section>

        <section className="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-6">
          <div>
            <h3 className="text-md font-medium mb-3">{t("summary.rounds_histogram")}</h3>
            <ChartPlaceholder label={t("summary.rounds_histogram")} />
          </div>
          <div>
            <h3 className="text-md font-medium mb-3">{t("summary.damage_by_combatant")}</h3>
            <ChartPlaceholder label={t("summary.damage_by_combatant")} />
          </div>
        </section>
      </div>
    );
  }

  function renderCombatantsTab() {
    if (!result) return <div className="text-center text-muted py-8">{t("common.loading")}</div>;
    const combatants = getCombatantSummaries();
    return (
      <section>
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-medium">{t("tabs.combatants")}</h2>
          {combatants.length > 10 && (
            <label className="flex items-center gap-2 text-sm cursor-pointer">
              <input type="checkbox" checked={showIndividuals} onChange={e => setShowIndividuals(e.target.checked)} />
              {t("combatants.group_by_type")}
            </label>
          )}
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm" style={{ borderCollapse: "collapse" }}>
            <thead>
              <tr style={{ borderBottom: "2px solid var(--color-border)" }}>
                <th className="text-left p-2">{t("combatants.columns.name")}</th>
                <th className="text-left p-2">{t("combatants.columns.type")}</th>
                <th className="text-right p-2 font-mono tabular-nums">{t("combatants.columns.damage_dealt")}</th>
                <th className="text-right p-2 font-mono tabular-nums">{t("combatants.columns.damage_received")}</th>
                <th className="text-right p-2 font-mono tabular-nums">{t("combatants.columns.hp_remaining")}</th>
                <th className="text-right p-2 font-mono tabular-nums">{t("combatants.columns.win_rate")}</th>
              </tr>
            </thead>
            <tbody>
              {(
                showIndividuals
                  ? combatants
                  : combatants.filter(c => c.type === "PJ" || !combatants.some(c2 => c2.type === "Monstruo" && c2.name.startsWith(c.name)))
              ).map(c => (
                <tr key={c.name} style={{ borderBottom: "1px solid var(--color-border)" }}>
                  <td className="p-2 font-medium">{c.name} <span className="text-muted text-xs ml-1">{c.type === "PJ" ? "🛡️" : "💀"}</span></td>
                  <td className="p-2 text-muted">{c.type}</td>
                  <td className="text-right p-2 font-mono tabular-nums">{c.damage_dealt.toFixed(1)}</td>
                  <td className="text-right p-2 font-mono tabular-nums">{c.damage_received.toFixed(1)}</td>
                  <td className="text-right p-2 font-mono tabular-nums">{c.hp_remaining.toFixed(1)}</td>
                  <td className="text-right p-2 font-mono tabular-nums">{c.survival.toFixed(1)}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    );
  }

  function renderRoundsTab() {
    if (!result) return <div className="text-center text-muted py-8">{t("common.loading")}</div>;
    return (
      <section>
        <h2 className="text-lg font-medium mb-4">{t("tabs.rounds")}</h2>
        <ChartPlaceholder label={t("tabs.rounds")} style={{ minHeight: "320px" }} />
        <div className="grid grid-cols-4 gap-4 mt-4 text-sm">
          <div><span className="text-muted">{t("rounds.mean")}:</span> <span className="font-bold">{result.rounds_avg.toFixed(1)}</span></div>
          <div><span className="text-muted">{t("rounds.median")}:</span> <span className="font-bold">{result.rounds_median}</span></div>
          <div><span className="text-muted">{t("rounds.std")}:</span> <span className="font-bold">{result.rounds_std.toFixed(1)}</span></div>
          <div><span className="text-muted">{t("rounds.max")}:</span> <span className="font-bold">{result.rounds_max}</span></div>
        </div>
      </section>
    );
  }

  function renderRiskTab() {
    if (!result) return <div className="text-center text-muted py-8">{t("common.loading")}</div>;
    return (
      <section className="space-y-6">
        <h2 className="text-lg font-medium">{t("tabs.risk")}</h2>
        <ChartPlaceholder label={t("risk.heatmap")} />
        <div className="grid grid-cols-2 gap-6">
          <div>
            <h3 className="text-md font-medium mb-3">{t("risk.percentiles")}</h3>
            <div className="space-y-2 text-sm">
              <div><span className="text-muted">P5:</span> <span className="font-mono tabular-nums">{(result.hp_min_frac_p5 * 100).toFixed(1)}%</span></div>
              <div><span className="text-muted">P10:</span> <span className="font-mono tabular-nums">{(result.hp_min_frac_p10 * 100).toFixed(1)}%</span></div>
              <div><span className="text-muted">P25:</span> <span className="font-mono tabular-nums">{(result.hp_min_frac_p25 * 100).toFixed(1)}%</span></div>
            </div>
          </div>
          <div>
            <h3 className="text-md font-medium mb-3">{t("risk.heatmap")}</h3>
            <ChartPlaceholder label={t("risk.heatmap")} />
          </div>
        </div>
      </section>
    );
  }

  function renderLog() {
    if (!result) return null;
    const log = result.first_combat_log;
    if (!log || log.length === 0) {
      return (
        <div className="font-mono text-xs max-h-[300px] overflow-y-auto bg-elevated p-3 rounded" style={{ background: "var(--color-bg-elevated)", border: "1px solid var(--color-border)" }}>
          <div className="text-muted">{t("log.empty")}</div>
        </div>
      );
    }
    return (
      <div className="font-mono text-xs max-h-[300px] overflow-y-auto bg-elevated p-3 rounded" style={{ background: "var(--color-bg-elevated)", border: "1px solid var(--color-border)" }}>
        {log.map((line, i) => (
          <div key={i} className="py-1 border-b" style={{ borderColor: "var(--color-border)" }}>
            {line}
          </div>
        ))}
      </div>
    );
  }

  function renderLogTab() {
    return (
      <section className="space-y-4">
        <h2 className="text-lg font-medium">{t("tabs.log")}</h2>
        <div className="flex flex-wrap gap-2 mb-4">
          <label className="flex items-center gap-1 text-sm cursor-pointer">
            <input type="checkbox" checked={logFilters.onlyDamage} onChange={e => setLogFilters({...logFilters, onlyDamage: e.target.checked})} />
            {t("log.filters.only_damage")}
          </label>
          <label className="flex items-center gap-1 text-sm cursor-pointer">
            <input type="checkbox" checked={logFilters.hideMisses} onChange={e => setLogFilters({...logFilters, hideMisses: e.target.checked})} />
            {t("log.filters.hide_misses")}
          </label>
          <label className="flex items-center gap-1 text-sm cursor-pointer">
            <input type="checkbox" checked={logFilters.byCombatant} onChange={e => setLogFilters({...logFilters, byCombatant: e.target.checked})} />
            {t("log.filters.by_combatant")}
          </label>
        </div>
        {renderLog()}
      </section>
    );
  }

  function renderDataTab() {
    if (!result) return <div className="text-center text-muted py-8">{t("common.loading")}</div>;
    return (
      <section className="space-y-4">
        <h2 className="text-lg font-medium">{t("tabs.data")}</h2>
        <div className="bg-elevated p-4 rounded overflow-auto max-h-[400px]" style={{ background: "var(--color-bg-elevated)", border: "1px solid var(--color-border)" }}>
          <pre className="font-mono text-xs whitespace-pre-wrap">{JSON.stringify(result, null, 2)}</pre>
        </div>
        <button className="btn-secondary" onClick={downloadJSON}>{t("data.export_json")}</button>
      </section>
    );
  }

  const tabRenderers: Record<ResultsTab, () => React.ReactNode> = {
    summary: renderSummaryTab,
    combatants: renderCombatantsTab,
    rounds: renderRoundsTab,
    risk: renderRiskTab,
    log: renderLogTab,
    data: renderDataTab,
  };

  if (!result) {
    return (
      <div className="flex items-center justify-center h-[500px]">
        <div className="text-center text-muted">{t("common.loading")}</div>
      </div>
    );
  }

  return (
    <div className="results-page flex flex-col h-full">
      <header className="flex items-center justify-between p-4 border-b" style={{ borderColor: "var(--color-border)" }}>
        <h1 className="text-xl font-display">{t("title")}</h1>
        <div className="flex gap-2">
          <button className="btn-secondary" onClick={downloadJSON}>{t("data.export_json")}</button>
        </div>
      </header>

      <nav className="flex gap-1 p-4 border-b" style={{ borderColor: "var(--color-border)" }} role="tablist">
        {([
          { id: "summary", label: t("tabs.summary") },
          { id: "combatants", label: t("tabs.combatants") },
          { id: "rounds", label: t("tabs.rounds") },
          { id: "risk", label: t("tabs.risk") },
          { id: "log", label: t("tabs.log") },
          { id: "data", label: t("tabs.data") },
        ] as const).map(tab => (
          <button
            key={tab.id}
            role="tab"
            aria-selected={activeTab === tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-4 py-2 rounded text-sm transition ${activeTab === tab.id
              ? "bg-primary text-white"
              : "text-muted hover:text-white"}`}
          >
            {tab.label}
          </button>
        ))}
      </nav>

      <main className="flex-1 p-4 overflow-auto">
        {tabRenderers[activeTab]()}
      </main>
    </div>
  );
}
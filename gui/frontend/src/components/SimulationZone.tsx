import { useState, useEffect, useCallback } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";
import type { SimulationResult } from "../store/encounterStore";

const NS = "encounter.simulation";

interface SimulationTaskResponse {
  task_id: string;
  status: string;
  message: string;
}

interface SimulationStatusResponse {
  task_id: string;
  status: "pending" | "running" | "done" | "cancelled" | "error";
  progress: number;
  result: SimulationResult | null;
  first_combat_log: string[] | null;
  error: string | null;
}

export function SimulationZone() {
  const { t } = useTranslation();
  const [combats, setCombats] = useState(1000);
  const [seed, setSeed] = useState(1);
  const [showFirstCombat, setShowFirstCombat] = useState(true);
  const [advancedOpen, setAdvancedOpen] = useState(false);
  const [recklessP, setRecklessP] = useState(0.5);
  const [chargeP, setChargeP] = useState(0.5);
  const [utilityP, setUtilityP] = useState(0.05);
  const [legendaryP, setLegendaryP] = useState(1.0);
  const [resistanceP, setResistanceP] = useState(1.0);
  const [legendaryPoints, setLegendaryPoints] = useState<string>("");

  const [simulationTask, setSimulationTask] = useState<SimulationStatusResponse | null>(null);
  const [polling, setPolling] = useState(false);
  
  // Sincronizar sim_task con el store global para ResultsPage
  const setSimTask = useEncounterStore(s => s.set_sim_task) as (task: SimulationStatusResponse | null) => void;
  const [estimatedTime, setEstimatedTime] = useState("~0s");

  // Estimar tiempo
  useEffect(() => {
    const baseTime = combats * 0.012; // ~12ms por combate aprox
    const time = baseTime < 1 ? "<1s" : baseTime < 60 ? `${Math.round(baseTime)}s` : `${Math.round(baseTime / 60)}m ${Math.round(baseTime % 60)}s`;
    setEstimatedTime(time);
  }, [combats]);

  // Polling de simulación
  useEffect(() => {
    if (!polling || !simulationTask) return;

    const interval = setInterval(async () => {
      try {
        const res = await fetch(`/api/simulate/${simulationTask.task_id}`);
        if (res.ok) {
          const data: SimulationStatusResponse = await res.json();
          setSimulationTask(data);
          setSimTask(data);
          if (data.status === "done" || data.status === "error" || data.status === "cancelled") {
            setPolling(false);
          }
        }
      } catch (e) {
        console.error(e);
        setPolling(false);
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [polling, simulationTask, setSimTask]);

  const startSimulation = useCallback(async () => {
    // Usar party y enemies del store global
    const party = useEncounterStore.getState().party;
    const enemies = useEncounterStore.getState().enemies;

    if (party.length === 0 || enemies.length === 0) {
      alert("Se requiere al menos un PJ y un enemigo para simular");
      return;
    }

    try {
      const res = await fetch("/api/simulate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          party,
          enemies,
          n: combats,
          seed,
          show_first_combat: showFirstCombat,
          legendary_p: legendaryP,
          resistance_p: resistanceP,
          legendary_points: legendaryPoints ? parseInt(legendaryPoints) : null,
          reckless_p: recklessP,
          charge_p: chargeP,
          utility_p: utilityP,
        }),
      });
      if (!res.ok) throw new Error("Failed to start simulation");
      const data: SimulationTaskResponse = await res.json();
      setSimulationTask({
        task_id: data.task_id,
        status: data.status as SimulationStatusResponse["status"],
        progress: 0,
        result: null,
        first_combat_log: null,
        error: null,
      });
      setPolling(true);
      // Marcar como guardado para evitar aviso beforeunload
      window.dispatchEvent(new Event("dndsim:save"));
    } catch (e) {
      alert(e instanceof Error ? e.message : "Error starting simulation");
    }
  }, [combats, seed, showFirstCombat, legendaryP, resistanceP, legendaryPoints, recklessP, chargeP, utilityP, setSimulationTask]);

  async function cancelSimulation() {
    if (!simulationTask) return;
    try {
      await fetch(`/api/simulate/${simulationTask.task_id}`, { method: "DELETE" });
      setPolling(false);
      setSimulationTask(null);
      setSimTask(null);
    } catch (e) {
      console.error(e);
    }
  }

  // Escuchar evento global para iniciar simulación desde el header
  useEffect(() => {
    const handleStartSimulation = () => startSimulation();
    window.addEventListener("dndsim:start-simulation", handleStartSimulation);
    return () => window.removeEventListener("dndsim:start-simulation", handleStartSimulation);
  }, [startSimulation]);

  function randomSeed() {
    setSeed(Math.floor(Math.random() * 2147483647));
  }

  return (
    <div className="zone-content flex flex-col p-4 h-full">
      <h2 id="simulation-title" className="text-lg font-display mb-4">
        {t(`${NS}.title`)}
      </h2>

      <div className="space-y-4">
        {/* Número de combates */}
        <div>
          <label className="block text-sm mb-1">{t(`${NS}.combats.label`)}</label>
          <div className="flex items-center gap-2">
            <input
              type="range"
              min="1"
              max="100000"
              value={combats}
              onChange={e => setCombats(parseInt(e.target.value))}
              className="flex-1"
              style={{ accentColor: "var(--color-primary)" }}
            />
            <input
              type="number"
              value={combats}
              min="1"
              max="100000"
              onChange={e => setCombats(parseInt(e.target.value))}
              className="w-24 text-center"
              style={{
                background: "var(--color-bg-elevated)",
                color: "var(--color-text)",
                border: "1px solid var(--color-border)",
                borderRadius: "var(--radius-md)",
                padding: "var(--space-1) var(--space-2)",
              }}
            />
          </div>
          <div className="flex gap-1 mt-1">
            {["100", "1k", "5k", "10k"].map((v) => (
              <button key={v} className="btn-secondary text-xs px-2 py-1" onClick={() => setCombats(parseInt(v.replace("k", "000")))}>
                {v}
              </button>
            ))}
          </div>
        </div>

        {/* Semilla */}
        <div>
          <label className="block text-sm mb-1 flex items-center justify-between">
            <span>{t(`${NS}.seed.label`)}</span>
            <button className="btn-secondary text-xs px-2 py-1" onClick={randomSeed}>{t(`${NS}.seed.random`)}</button>
          </label>
          <input
            type="number"
            value={seed}
            min="0"
            max="2147483647"
            onChange={e => setSeed(parseInt(e.target.value) || 0)}
            className="w-full"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-2) var(--space-3)",
            }}
          />
        </div>

        {/* Ver primer combate */}
        <label className="flex items-center gap-2 cursor-pointer">
          <input type="checkbox" checked={showFirstCombat} onChange={e => setShowFirstCombat((e.target as HTMLInputElement).checked)} />
          <span className="text-sm">{t(`${NS}.show_first_combat`)}</span>
        </label>

        {/* Avanzado (IA) */}
        <details className="border rounded p-3" open={advancedOpen} onToggle={() => setAdvancedOpen(!advancedOpen)}>
          <summary className="cursor-pointer font-medium">{t(`${NS}.advanced.title`)}</summary>
          <div className="mt-3 space-y-3">
            <AdvancedSlider
              label={t(`${NS}.advanced.reckless_p.label`)}
              tooltip={t(`${NS}.advanced.reckless_p.tooltip`)}
              value={recklessP}
              onChange={setRecklessP}
            />
            <AdvancedSlider
              label={t(`${NS}.advanced.charge_p.label`)}
              tooltip={t(`${NS}.advanced.charge_p.tooltip`)}
              value={chargeP}
              onChange={setChargeP}
            />
            <AdvancedSlider
              label={t(`${NS}.advanced.utility_p.label`)}
              tooltip={t(`${NS}.advanced.utility_p.tooltip`)}
              value={utilityP}
              onChange={setUtilityP}
            />
            <AdvancedSlider
              label={t(`${NS}.advanced.legendary_p.label`)}
              tooltip={t(`${NS}.advanced.legendary_p.tooltip`)}
              value={legendaryP}
              onChange={setLegendaryP}
            />
            <AdvancedSlider
              label={t(`${NS}.advanced.resistance_p.label`)}
              tooltip={t(`${NS}.advanced.resistance_p.tooltip`)}
              value={resistanceP}
              onChange={setResistanceP}
            />
            <div>
              <label className="block text-sm mb-1">{t(`${NS}.advanced.legendary_points.label`)}</label>
              <input
                type="number"
                placeholder="auto"
                value={legendaryPoints}
                onChange={e => setLegendaryPoints(e.target.value)}
                className="w-full"
                style={{
                  background: "var(--color-bg-elevated)",
                  color: "var(--color-text)",
                  border: "1px solid var(--color-border)",
                  borderRadius: "var(--radius-md)",
                  padding: "var(--space-2) var(--space-3)",
                }}
                title={t(`${NS}.advanced.legendary_points.tooltip`)}
              />
            </div>
          </div>
        </details>

        {/* Botones de acción */}
        <div className="flex gap-2 pt-2">
          <button
            className="btn-primary flex-1 py-2"
            onClick={startSimulation}
            disabled={polling || simulationTask?.status === "running"}
          >
            {polling ? t("common.loading") : t(`${NS}.simulate`)}
          </button>
          {polling && (
            <button className="btn-secondary px-4 py-2" onClick={cancelSimulation}>
              {t(`${NS}.cancel`)}
            </button>
          )}
        </div>

        {/* Progreso de simulación */}
        {simulationTask && (
          <div className="space-y-2 pt-4 border-t" style={{ borderColor: "var(--color-border)" }}>
            <div className="flex justify-between text-sm">
              <span>{simulationTask.status === "running" ? t(`${NS}.running`) : simulationTask.status}</span>
              <span>{simulationTask.progress}%</span>
            </div>
            <div className="h-2 rounded overflow-hidden" style={{ background: "var(--color-bg-elevated)" }}>
              <div className="h-full transition-all duration-300" style={{ width: `${simulationTask.progress}%`, background: "var(--color-primary)" }}></div>
            </div>
            {simulationTask.status === "error" && (
              <div className="text-sm text-danger">{simulationTask.error}</div>
            )}
          </div>
        )}

        {/* Tiempo estimado y catálogo */}
        <div className="pt-4 border-t text-sm text-muted" style={{ borderColor: "var(--color-border)" }}>
          <div>{t(`${NS}.estimated_time`)} {estimatedTime}</div>
          <div>{t(`${NS}.catalog_status`)} <span className="text-success">✓</span></div>
        </div>
      </div>
    </div>
  );
}

function AdvancedSlider({ label, tooltip, value, onChange }: { label: string; tooltip: string; value: number; onChange: (v: number) => void }) {
  return (
    <div>
      <label className="block text-sm mb-1" title={tooltip}>
        {label}
      </label>
      <div className="flex items-center gap-2">
        <input
          type="range"
          min="0"
          max="1"
          step="0.01"
          value={value}
          onChange={e => onChange(parseFloat(e.target.value))}
          className="flex-1"
          style={{ accentColor: "var(--color-primary)" }}
        />
        <span className="text-xs text-muted font-mono tabular-nums w-10 text-right">
          {(value * 100).toFixed(0)}%
        </span>
      </div>
    </div>
  );
}
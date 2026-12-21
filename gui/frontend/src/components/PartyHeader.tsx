import { useState } from "react";
import { useTranslation } from "react-i18next";
import { type PartyMode } from "../store/encounterStore";

interface PartyHeaderProps {
  currentCount: number;
  maxCount: number;
  partyMode: PartyMode;
  seed: number;
  isEditing: boolean;
  onModeChange: (mode: PartyMode) => void;
  onBatchEdit: () => void;
  onGenerateGroup: () => void;
  onCancelEdit: () => void;
  onSaveChanges: () => void;
}

const MODES: { key: PartyMode; label: string }[] = [
  { key: "manual", label: "Manual" },
  { key: "random", label: "Aleatorio" },
  { key: "diverse", label: "Diverso" },
  { key: "by_class", label: "Por clase" },
  { key: "by_subclass", label: "Por subclase" },
];

export function PartyHeader({ 
  currentCount, 
  maxCount, 
  partyMode, 
  seed,
  isEditing,
  onModeChange,
  onBatchEdit,
  onGenerateGroup,
  onCancelEdit,
  onSaveChanges,
}: PartyHeaderProps) {
  const { t } = useTranslation();
  const [showSubmenu, setShowSubmenu] = useState(false);

  return (
    <div className="bg-elevated border-b" style={{ borderColor: "var(--color-border)" }}>
      {/* Primera fila: Título y acciones */}
      <div className="flex items-center justify-between p-4">
        <div className="flex items-baseline gap-2">
          <h2 id="party-title" className="text-2xl font-display">
            {t("encounter.party.title")}
          </h2>
          {isEditing && (
            <span className="text-sm text-muted" style={{ color: "var(--color-text-muted)" }}>
              {t("encounter.party.edit_active")}
            </span>
          )}
          <span className="text-lg text-muted" style={{ color: "var(--color-text-muted)" }}>
            ({currentCount}/{maxCount})
          </span>
        </div>
        {isEditing ? (
          <>
            <button
              type="button"
              className="btn-secondary px-4 py-2 rounded text-sm font-medium"
              onClick={onCancelEdit}
              title={t("encounter.party.cancel")}
            >
              {t("encounter.party.cancel")}
            </button>
            <button
              type="button"
              className="btn-primary px-4 py-2 rounded text-sm font-medium"
              onClick={onSaveChanges}
              title={t("encounter.party.save_changes")}
            >
              {t("encounter.party.save_changes")}
            </button>
          </>
        ) : (
          <button
            type="button"
            className="btn-primary px-4 py-2 rounded text-sm font-medium"
            onClick={onBatchEdit}
            title={t("encounter.party.edit")}
          >
            {t("encounter.party.edit")}
          </button>
        )}
      </div>

      {/* Segunda fila: Modos y generación */}
      <div className="flex items-center gap-4 px-4 pb-3">
        {/* Selector de modos */}
        <div className="flex items-center gap-2">
          <span className="text-sm text-muted">{t("encounter.party.modes.label")}</span>
          <div className="relative">
            <button
              type="button"
              className="px-3 py-1 text-sm rounded border"
              style={{
                background: "var(--color-bg-elevated)",
                borderColor: "var(--color-border)",
                color: "var(--color-text)",
              }}
              onClick={() => setShowSubmenu(!showSubmenu)}
            >
              {partyMode === "manual" ? "Manual" : 
               partyMode === "random" ? "Aleatorio" :
               partyMode === "diverse" ? "Diverso" :
               partyMode === "by_class" ? "Por clase" :
               "Por subclase"}
            </button>
            {showSubmenu && (
              <div
                className="absolute top-full left-0 mt-1 p-2 rounded shadow-lg"
                style={{
                  background: "var(--color-bg-elevated)",
                  borderColor: "var(--color-border)",
                  borderWidth: "1px",
                }}
              >
                {MODES.map((mode) => (
                  <label key={mode.key} className="flex items-center gap-2 px-3 py-1.5 hover" style={{ background: "var(--color-bg)" }}>
                    <input
                      type="radio"
                      name="party-mode"
                      checked={partyMode === mode.key}
                      onChange={() => onModeChange(mode.key)}
                      className="accent-primary"
                    />
                    <span>{mode.label}</span>
                  </label>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Botón generar grupo de 4 */}
        <button
          type="button"
          className="btn-secondary px-3 py-1.5 text-sm rounded"
          onClick={onGenerateGroup}
          title={t("encounter.party.generate_group_4")}
        >
          {t("encounter.party.generate_group_4")}
        </button>

        {/* Semilla de la simulación */}
        <div className="flex items-center gap-2 text-sm text-muted">
          <span>{t("encounter.party.seed")}: {seed}</span>
        </div>
      </div>
    </div>
  );
}

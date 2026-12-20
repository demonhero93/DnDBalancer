import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore, type PartyMember } from "../store/encounterStore";

interface BatchEditModalProps {
  isOpen: boolean;
  onClose: () => void;
}

const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;

export function BatchEditModal({ isOpen, onClose }: BatchEditModalProps) {
  const { t } = useTranslation();
  const { party, update_party_member } = useEncounterStore();

  const [draft, setDraft] = useState<Partial<PartyMember>>({});
  const [hasChanges, setHasChanges] = useState(false);

  // Cargar estado actual cuando se abre el modal
  useEffect(() => {
    if (isOpen && party.length > 0) {
      // Calcular valores promedio de las habilidades
      const avgAbilities: Record<string, number> = {};
      for (const key of ABILITY_KEYS) {
        const sum = party.reduce((acc, m) => acc + (m.abilities[key] || 0), 0);
        avgAbilities[key] = Math.round(sum / party.length);
      }

      setDraft({
        hp: Math.round(party.reduce((acc, m) => acc + m.hp, 0) / party.length),
        max_hp: Math.round(party.reduce((acc, m) => acc + m.max_hp, 0) / party.length),
        ac: Math.round(party.reduce((acc, m) => acc + m.ac, 0) / party.length),
        abilities: avgAbilities,
      });
    }
  }, [isOpen, party]);

  useEffect(() => {
    if (isOpen) {
      const hasAnyChange = Object.keys(draft).length > 1; // Más que vacío
      setHasChanges(hasAnyChange);
    }
  }, [draft, isOpen]);

  if (!isOpen) return null;

  const handleApply = () => {
    if (!hasChanges) return;

    party.forEach((_, idx) => {
      update_party_member(idx, draft as PartyMember);
    });

    onClose();
  };

  const handleInputChange = (key: string, value: string) => {
    if (key === "abilities") {
      setDraft(prev => ({
        ...prev,
        abilities: { ...(prev.abilities || {} as Record<string, number>), ...{ [value]: parseInt(value.split(":")[1]) } }
      }));
    } else {
      const numValue = parseInt(value, 10);
      if (!isNaN(numValue)) {
        setDraft(prev => ({ ...prev, [key]: numValue }));
      }
    }
  };

  return (
    <div className="modal-backdrop fixed inset-0 z-50 flex items-center justify-center" style={{ background: "rgba(0,0,0,0.5)" }}>
      <div
        className="modal-content bg-elevated rounded-lg shadow-xl w-full max-w-md mx-4"
        style={{ borderColor: "var(--color-border)" }}
      >
        {/* Header */}
        <div className="flex items-center justify-between p-4 border-b" style={{ borderColor: "var(--color-border)" }}>
          <h3 className="text-lg font-medium">{t("encounter.party.edit_header")}</h3>
          <button
            type="button"
            className="btn-ghost p-1 rounded-full"
            onClick={onClose}
            aria-label="Cerrar"
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="18" y1="6" x2="6" y2="18" />
              <line x1="6" y1="6" x2="18" y2="18" />
            </svg>
          </button>
        </div>

        {/* Body */}
        <div className="p-4 space-y-4 max-h-96 overflow-y-auto">
          <p className="text-xs text-muted">Editar todos los personajes al mismo tiempo</p>

          {/* Stats básicos */}
          <div className="space-y-3">
            <div>
              <label className="block text-xs text-muted mb-1">PV</label>
              <input
                type="number"
                min="1"
                max="1000"
                value={draft.hp ?? ""}
                onChange={(e) => handleInputChange("hp", e.target.value)}
                className="w-full px-3 py-2 rounded border"
                style={{ borderColor: "var(--color-border)", background: "var(--color-bg)" }}
              />
            </div>

            <div>
              <label className="block text-xs text-muted mb-1">CA</label>
              <input
                type="number"
                min="1"
                max="30"
                value={draft.ac ?? ""}
                onChange={(e) => handleInputChange("ac", e.target.value)}
                className="w-full px-3 py-2 rounded border"
                style={{ borderColor: "var(--color-border)", background: "var(--color-bg)" }}
              />
            </div>
          </div>

          {/* Habilidades */}
          <div>
            <h4 className="text-xs text-muted mb-2">Habilidades</h4>
            <div className="grid grid-cols-3 gap-2">
              {ABILITY_KEYS.map(ab => (
                <div key={ab}>
                  <label className="block text-xs text-muted mb-1">{t(`encounter.party.stats.${ab}`)}</label>
                  <input
                    type="number"
                    min="1"
                    max="30"
                    value={draft.abilities?.[ab] ?? ""}
                    onChange={(e) => {
                      const val = parseInt(e.target.value, 10);
                      setDraft(prev => ({
                        ...prev,
                        abilities: {
                          ...(prev.abilities || {} as Record<string, number>),
                          [ab]: isNaN(val) ? 0 : val
                        }
                      }));
                    }}
                    className="w-full px-2 py-1 text-sm rounded border"
                    style={{ borderColor: "var(--color-border)", background: "var(--color-bg)" }}
                  />
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="flex items-center justify-end gap-2 p-4 border-t" style={{ borderColor: "var(--color-border)" }}>
          <button type="button" className="btn-ghost" onClick={onClose}>
            Cancelar
          </button>
          <button
            type="button"
            className="btn-primary"
            onClick={handleApply}
            disabled={!hasChanges}
          >
            Aplicar
          </button>
        </div>
      </div>
    </div>
  );
}
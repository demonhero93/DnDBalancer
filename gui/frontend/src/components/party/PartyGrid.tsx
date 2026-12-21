import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import { CharacterCard } from "./CharacterCard";
import "./PartyGrid.css";

export function PartyGrid() {
  const { t } = useTranslation();
  const party = useEncounterStore((s) => s.party);

  // Estado vacío
  if (party.length === 0) {
    return (
      <div className="party-grid party-grid-empty">
        <div className="party-grid-empty-content">
          <h3 className="party-grid-empty-title">
            {t("encounter.party.empty_title")}
          </h3>
          <p className="party-grid-empty-desc">
            {t("encounter.party.empty_desc")}
          </p>
        </div>
      </div>
    );
  }

  // Tarjetas con los miembros
  return (
    <div className="party-grid">
      {party.map((member, idx) => (
        <CharacterCard key={idx} member={member} />
      ))}
    </div>
  );
}
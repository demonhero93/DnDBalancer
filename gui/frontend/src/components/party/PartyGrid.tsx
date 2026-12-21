import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import { CharacterCard } from "./CharacterCard";
import { CharacterCardEdit } from "./CharacterCardEdit";
import "./PartyGrid.css";

export function PartyGrid() {
  const { t } = useTranslation();
  const party = useEncounterStore((s) => s.party);
  const editing = useEncounterStore((s) => s.party_edit.active);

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

  // Tarjetas con los miembros (lectura o edición)
  return (
    <div className="party-grid">
      {party.map((member, idx) => (
        <div key={idx}>
          {editing ? <CharacterCardEdit member={member} index={idx} /> : <CharacterCard member={member} />}
        </div>
      ))}
    </div>
  );
}
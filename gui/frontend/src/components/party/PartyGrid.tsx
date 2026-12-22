import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import { CharacterCard } from "./CharacterCard";
import { CharacterCardEdit } from "./CharacterCardEdit";
import "./PartyGrid.css";

export function PartyGrid() {
  const { t } = useTranslation();
  const party = useEncounterStore((s) => s.party);
  const editing = useEncounterStore((s) => s.party_edit.active);
  const draft = useEncounterStore((s) => s.party_edit.draft);

  const members = editing ? (draft ?? []) : party;

  // Estado vacío
  if (members.length === 0) {
    return (
      <div className="party-grid party-grid-empty">
        <div className="party-grid-empty-content">
          <h3 className="party-grid-empty-title">
            {t("encounter.party.empty_title")}
          </h3>
          <p className="party-grid-empty-desc">
            {t("encounter.party.empty_desc", { add: t("encounter.party.add") })}
          </p>
        </div>
      </div>
    );
  }

  // Tarjetas (lectura o edición). En edición se renderiza el draft.
  return (
    <div className="party-grid">
      {members.map((member, idx) => (
        <div key={idx}>
          {editing ? <CharacterCardEdit index={idx} /> : <CharacterCard member={member} />}
        </div>
      ))}
    </div>
  );
}
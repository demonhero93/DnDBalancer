import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import "./PartyTitleBar.css";

/** Apartado 1: título GRUPO (n/10) + Editar / Cancelar + Guardar cambios. */
export function PartyTitleBar() {
  const { t } = useTranslation();
  const count = useEncounterStore((s) => s.party.length);
  const editing = useEncounterStore((s) => s.party_edit.active);
  const canSave = useEncounterStore((s) => s.party_edit_can_save());
  const begin_party_edit = useEncounterStore((s) => s.begin_party_edit);
  const cancel_party_edit = useEncounterStore((s) => s.cancel_party_edit);
  const save_party_edit = useEncounterStore((s) => s.save_party_edit);

  return (
    <div className="party-title-bar">
      <div className="flex items-center gap-2">
        <h2 id="party-title" className="party-title">
          {t("encounter.party.title")}
          <span className="party-title-count">
            {t("encounter.party.count", { count })}
          </span>
        </h2>
        {editing && (
          <span className="party-title-editing">{t("encounter.party.edit_active")}</span>
        )}
      </div>
      <div className="party-title-actions">
        {editing ? (
          <>
            <button className="btn-secondary" onClick={cancel_party_edit}>
              {t("encounter.party.cancel")}
            </button>
            <button className="btn-primary" onClick={save_party_edit} disabled={!canSave}>
              {t("encounter.party.save_changes")}
            </button>
          </>
        ) : (
          <button className="btn-primary" onClick={begin_party_edit}>
            {t("encounter.party.edit")}
          </button>
        )}
      </div>
    </div>
  );
}

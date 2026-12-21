import { useTranslation } from "react-i18next";

export function PartyZone() {
  const { t } = useTranslation();

  return (
    <div className="zone-content flex flex-col p-4 h-full">
      <h2 id="party-title">{t("encounter.party.title")}</h2>
    </div>
  );
}

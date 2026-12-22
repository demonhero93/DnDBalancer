import { useTranslation } from "react-i18next";
import type { PartyMember } from "../../store/encounterStore";
import "./CharacterCard.css";

function capitalize(key: string): string {
  return key.charAt(0).toUpperCase() + key.slice(1);
}

interface CharacterCardProps {
  member: PartyMember;
}

export function CharacterCard({ member }: CharacterCardProps) {
  const { t } = useTranslation();
  
  const classDisplay = member.class_key;
  const subclassDisplay = member.subclass_key;
  const classLine = subclassDisplay
    ? `${capitalize(classDisplay)} / ${capitalize(subclassDisplay)}`
    : capitalize(classDisplay);

  return (
    <div className="character-card">
      {/* 1. Nombre + badge de nivel */}
      <div className="character-card-name">
        <strong className="character-card-name-text">{member.name || "—"}</strong>
        <span className="character-card-level">
          {t("encounter.party.level_badge", { level: member.level })}
        </span>
      </div>

      {/* 2. Clase / Subclase */}
      <div className="character-card-class">{classLine}</div>

      {/* 3. Raza · Trasfondo */}
      <div className="character-card-origin">
        {member.race || "—"} · {member.background || "—"}
      </div>

      {/* 4. HP y CA - dos cajas iguales */}
      <div className="character-card-stats">
        <div className="character-card-stat">
          <div className="stat-value">{t("encounter.party.hp")}</div>
          <div className="stat-label">
            {member.hp} / {member.max_hp}
          </div>
        </div>
        <div className="character-card-stat">
          <div className="stat-value">{t("encounter.party.ac")}</div>
          <div className="stat-label">{member.ac}</div>
        </div>
      </div>

      {/* 5. Seis cajitas de atributos: FUE DES CON INT SAB CAR */}
      <div className="character-card-abilities">
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.str}</div>
          <div className="ability-label">{t("encounter.party.stats.str")}</div>
        </div>
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.dex}</div>
          <div className="ability-label">{t("encounter.party.stats.dex")}</div>
        </div>
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.con}</div>
          <div className="ability-label">{t("encounter.party.stats.con")}</div>
        </div>
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.int}</div>
          <div className="ability-label">{t("encounter.party.stats.int")}</div>
        </div>
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.wis}</div>
          <div className="ability-label">{t("encounter.party.stats.wis")}</div>
        </div>
        <div className="character-card-ability">
          <div className="ability-value">{member.abilities.cha}</div>
          <div className="ability-label">{t("encounter.party.stats.cha")}</div>
        </div>
      </div>

      {/* 6. Ataques */}
      {member.attacks.length > 0 && (
        <div className="character-card-attacks">
          <div className="character-card-attacks-title">
            {t("encounter.party.attacks_title")}
          </div>
          {member.attacks.map((attack, idx) => (
            <div key={idx} className="character-card-attack">
              {attack.name} {attack.damage}
            </div>
          ))}
        </div>
      )}

      {/* 7. Rasgos */}
      {member.traits.length > 0 && (
        <div className="character-card-traits">
          <div className="character-card-traits-title">
            {t("encounter.party.traits_title")}
          </div>
          <div className="character-card-traits-list">
            {member.traits.map((trait, idx) => (
              <span key={idx} className="character-card-trait">
                {trait.name}{trait.detail ? ` (${trait.detail})` : ""}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
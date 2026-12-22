import { useState } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import type { PartyMember } from "../../store/encounterStore";
import "./CharacterCard.css";

function capitalize(key: string): string {
  return key.charAt(0).toUpperCase() + key.slice(1);
}

interface CharacterCardEditProps {
  index: number;
}

export function CharacterCardEdit({ index }: CharacterCardEditProps) {
  const { t } = useTranslation();
  const draft = useEncounterStore((s) => s.party_edit.draft ?? []);
  const traitsStatus = useEncounterStore((s) => s.traits_status[index] ?? "idle");
  const remove_draft_member = useEncounterStore((s) => s.remove_draft_member);
  const update_draft_member = useEncounterStore((s) => s.update_draft_member);
  const set_draft_level = useEncounterStore((s) => s.set_draft_level);
  const set_draft_origin = useEncounterStore((s) => s.set_draft_origin);
  const verify_draft_origin_now = useEncounterStore((s) => s.verify_draft_origin_now);

  // Estado de carga de rasgos para este PJ
  const isTraitsLoading = traitsStatus === "loading";
  const isTraitsError = traitsStatus === "error";

  const current = draft[index];
  const classDisplay = current.class_key;
  const subclassDisplay = current.subclass_key;
  const classLine = subclassDisplay
    ? `${capitalize(classDisplay)} / ${capitalize(subclassDisplay)}`
    : capitalize(classDisplay);

  // Nivel: input numérico — el valor mostrado vive localmente para mostrar "" / inválido
  const [levelDraft, setLevelDraft] = useState(String(current.level));

  // Validación
  const nameEmpty = current.name.trim() === "";
  const levelInvalid = !Number.isInteger(current.level) || current.level < 1 || current.level > 20;
  const hpInvalid = current.hp < 1 || current.hp > 999;
  const acInvalid = current.ac < 1 || current.ac > 30;
  const abilityInvalid = Object.values(current.abilities).some(
    (v) => v < 1 || v > 30 || !Number.isInteger(v),
  );
  const invalid = nameEmpty || levelInvalid || hpInvalid || acInvalid || abilityInvalid;

  const fieldErrors: Record<string, boolean> = {
    name: nameEmpty,
    level: levelInvalid,
    hp: hpInvalid,
    ac: acInvalid,
    str: current.abilities.str < 1 || current.abilities.str > 30,
    dex: current.abilities.dex < 1 || current.abilities.dex > 30,
    con: current.abilities.con < 1 || current.abilities.con > 30,
    int: current.abilities.int < 1 || current.abilities.int > 30,
    wis: current.abilities.wis < 1 || current.abilities.wis > 30,
    cha: current.abilities.cha < 1 || current.abilities.cha > 30,
  };

  const update = (patch: Partial<PartyMember>) => {
    update_draft_member(index, patch);
  };

  const handleLevelChange = (raw: string) => {
    setLevelDraft(raw);
    set_draft_level(index, parseInt(raw, 10));
  };

  const addAttack = () => {
    const next = [...current.attacks, { name: "", damage: "", ability: "", range: "" }];
    update({ attacks: next });
  };

  const removeAttack = (attackIdx: number) => {
    const next = current.attacks.filter((_, i) => i !== attackIdx);
    update({ attacks: next });
  };

  const updateAttack = (
    attackIdx: number,
    field: keyof { name: string; damage: string; ability: string; range: string },
    value: string,
  ) => {
    const next = current.attacks.map((a, i) => (i === attackIdx ? { ...a, [field]: value } : a));
    update({ attacks: next });
  };

  const handleDelete = () => {
    remove_draft_member(index);
  };

  return (
    <div className="character-card character-card-edit">
      {/* Header: nombre + nivel + papelera */}
      <div className="character-card-name">
        <input
          className="character-card-name-input"
          value={current.name}
          onChange={(e) => update({ name: e.target.value })}
          disabled={fieldErrors.name}
          aria-invalid={fieldErrors.name || undefined}
          aria-label={t("encounter.party.name")}
          placeholder={t("encounter.party.name_placeholder")}
        />
        <span className="character-card-level">
          <input
            type="number"
            min="1"
            max="20"
            value={levelDraft}
            onChange={(e) => handleLevelChange(e.target.value)}
            className={`stat-input${fieldErrors.level ? " stat-input-error" : ""}`}
            aria-invalid={fieldErrors.level || undefined}
            aria-label={t("encounter.party.level")}
            title={t("encounter.party.level_help", {
              defaultValue: "Nivel (1-20). Al cambiarlo se recalculan los rasgos de clase y subclase.",
            })}
          />
        </span>
        <button
          type="button"
          className="btn-secondary character-card-delete"
          onClick={handleDelete}
          aria-label={t("encounter.party.delete")}
        >
          ×
        </button>
      </div>

      {/* Clase / Subclase - solo lectura */}
      <div className="character-card-class character-card-readonly">
        {classLine}
      </div>

      {/* Raza y trasfondo - editables (Fase 8: verificación contra API D&D 2024) */}
      <div className="character-card-origin">
        <div className="character-card-origin-field">
          <input
            className={`character-card-origin-input${current.race_verified === false ? " character-card-origin-input-error" : ""}`}
            value={current.race}
            onChange={(e) => set_draft_origin(index, "race", e.target.value)}
            onBlur={() => verify_draft_origin_now(index, "race")}
            aria-invalid={current.race_verified === false || undefined}
            aria-label={t("encounter.party.race")}
            placeholder={t("encounter.party.race_placeholder")}
          />
          {current.race_verified === false && (
            <span className="character-card-origin-error">
              {t("encounter.party.origin_not_found")}
            </span>
          )}
        </div>
        <span className="character-card-separator">·</span>
        <div className="character-card-origin-field">
          <input
            className={`character-card-origin-input${current.background_verified === false ? " character-card-origin-input-error" : ""}`}
            value={current.background}
            onChange={(e) => set_draft_origin(index, "background", e.target.value)}
            onBlur={() => verify_draft_origin_now(index, "background")}
            aria-invalid={current.background_verified === false || undefined}
            aria-label={t("encounter.party.background")}
            placeholder={t("encounter.party.background_placeholder")}
          />
          {current.background_verified === false && (
            <span className="character-card-origin-error">
              {t("encounter.party.origin_not_found")}
            </span>
          )}
        </div>
      </div>

      {/* HP y CA */}
      <div className="character-card-stats">
        <div className="character-card-stat">
          <label className="stat-label">{t("encounter.party.hp_max")}</label>
          <input
            type="number"
            min="1"
            max="999"
            value={current.hp}
            onChange={(e) =>
              update({ hp: parseInt(e.target.value, 10) || current.hp })
            }
            className={`stat-input${fieldErrors.hp ? " stat-input-error" : ""}`}
            aria-invalid={fieldErrors.hp || undefined}
          />
        </div>
        <div className="character-card-stat">
          <label className="stat-label">{t("encounter.party.ac")}</label>
          <input
            type="number"
            min="1"
            max="30"
            value={current.ac}
            onChange={(e) =>
              update({ ac: parseInt(e.target.value, 10) || current.ac })
            }
            className={`stat-input${fieldErrors.ac ? " stat-input-error" : ""}`}
            aria-invalid={fieldErrors.ac || undefined}
          />
        </div>
      </div>

      {/* Seis atributos */}
      <div className="character-card-abilities">
        {[
          { key: "str", label: t("encounter.party.stats.str") },
          { key: "dex", label: t("encounter.party.stats.dex") },
          { key: "con", label: t("encounter.party.stats.con") },
          { key: "int", label: t("encounter.party.stats.int") },
          { key: "wis", label: t("encounter.party.stats.wis") },
          { key: "cha", label: t("encounter.party.stats.cha") },
        ].map(({ key, label }) => (
          <div key={key} className="character-card-ability">
            <input
              type="number"
              min="1"
              max="30"
              value={current.abilities[key] ?? 10}
              onChange={(e) =>
                update({ abilities: { ...current.abilities, [key]: parseInt(e.target.value, 10) || 10 } })
              }
              className={`ability-input${fieldErrors[key] ? " stat-input-error" : ""}`}
              aria-invalid={fieldErrors[key] || undefined}
              aria-label={label}
            />
            <div className="ability-label">{label}</div>
          </div>
        ))}
      </div>

      {/* Ataques */}
      <div className="character-card-attacks">
        <div className="character-card-attacks-header">
          <span className="character-card-attacks-title">
            {t("encounter.party.attacks_title")}
          </span>
          <button type="button" className="btn-secondary" onClick={addAttack} aria-label={t("encounter.party.attack.add")}>
            + {t("encounter.party.attack.add")}
          </button>
        </div>
        {current.attacks.map((attack, aIdx) => (
          <div key={aIdx} className="character-card-attack-row">
            <input
              type="text"
              value={attack.name}
              onChange={(e) => updateAttack(aIdx, "name", e.target.value)}
              placeholder={t("encounter.party.attack.name")}
              aria-label={t("encounter.party.attack.name")}
            />
            <input
              type="text"
              value={attack.damage}
              onChange={(e) => updateAttack(aIdx, "damage", e.target.value)}
              placeholder={t("encounter.party.attack.dice")}
              aria-label={t("encounter.party.attack.dice")}
            />
            <input
              type="text"
              value={attack.ability}
              onChange={(e) => updateAttack(aIdx, "ability", e.target.value)}
              placeholder={t("encounter.party.attack.ability")}
              aria-label={t("encounter.party.attack.ability")}
            />
            <input
              type="text"
              value={attack.range}
              onChange={(e) => updateAttack(aIdx, "range", e.target.value)}
              placeholder={t("encounter.party.attack.range")}
              aria-label={t("encounter.party.attack.range")}
            />
            <button
              type="button"
              className="btn-secondary"
              onClick={() => removeAttack(aIdx)}
              aria-label={t("encounter.party.attack.remove")}
            >
              ×
            </button>
          </div>
        ))}
      </div>

      {/* Rasgos - solo lectura */}
      <div className="character-card-traits">
        <span className="character-card-traits-title">
          {t("encounter.party.traits_title")}
        </span>
        {current.traits.length > 0 ? (
          <div className="character-card-traits-list">
            {current.traits.map((trait, tIdx) => (
              <span
                key={tIdx}
                className={isTraitsLoading ? "character-card-trait character-card-trait-loading" : "character-card-trait"}
              >
                {trait.name}{trait.detail ? ` (${trait.detail})` : ""}
              </span>
            ))}
          </div>
        ) : (
          <span className="character-card-empty">{t("encounter.party.no_traits")}</span>
        )}
        {isTraitsLoading && (
          <span className="character-card-traits-error">
            {t("encounter.party.traits_updating")}
          </span>
        )}
        {isTraitsError && !isTraitsLoading && (
          <span className="character-card-traits-error">
            {t("encounter.party.traits_update_failed")}
          </span>
        )}
      </div>

      {/* Mensaje de validación */}
      {invalid && (
        <div className="character-card-validation-error">
          {nameEmpty && t("encounter.party.error_name_required")}
          {levelInvalid && t("encounter.party.level_invalid")}
        {hpInvalid && t("encounter.party.error_hp_range")}
          {acInvalid && t("encounter.party.error_ac_range")}
          {abilityInvalid && t("encounter.party.error_ability_range")}
        </div>
      )}
    </div>
  );
}
import { useState } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../../store/encounterStore";
import type { PartyMember } from "../../store/encounterStore";
import "./CharacterCard.css";

function capitalize(key: string): string {
  return key.charAt(0).toUpperCase() + key.slice(1);
}

interface CharacterCardEditProps {
  member: PartyMember;
  index: number;
}

export function CharacterCardEdit({ member, index }: CharacterCardEditProps) {
  const { t } = useTranslation();
  const draft = useEncounterStore((s) => s.party_edit.draft ?? []);
  const remove_draft_member = useEncounterStore((s) => s.remove_draft_member);
  const remove_draft_attack = useEncounterStore((s) => s.remove_draft_attack);
  const update_draft_member = useEncounterStore((s) => s.update_draft_member);

  const current = draft[index];
  const classDisplay = current.class_key;
  const subclassDisplay = current.subclass_key;
  const classLine = subclassDisplay
    ? `${capitalize(classDisplay)} / ${capitalize(subclassDisplay)}`
    : capitalize(classDisplay);

  // Estado local del draft (sincronizado con el store al mutar)
  const [draftMember, setDraftMember] = useState<PartyMember>({ ...current });
  const [attacks, setAttacks] = useState<{ name: string; damage: string; ability: string; range: string }[]>([
    ...current.attacks,
  ]);

  // Validación
  const nameEmpty = draftMember.name.trim() === "";
  const hpInvalid = draftMember.hp < 1 || draftMember.hp > 999;
  const acInvalid = draftMember.ac < 1 || draftMember.ac > 30;
  const abilityInvalid = Object.values(draftMember.abilities).some(
    (v) => v < 1 || v > 30 || !Number.isInteger(v),
  );
  const invalid = nameEmpty || hpInvalid || acInvalid || abilityInvalid;

  const fieldErrors: Record<string, boolean> = {
    name: nameEmpty,
    hp: hpInvalid,
    ac: acInvalid,
    str: draftMember.abilities.str < 1 || draftMember.abilities.str > 30,
    dex: draftMember.abilities.dex < 1 || draftMember.abilities.dex > 30,
    con: draftMember.abilities.con < 1 || draftMember.abilities.con > 30,
    int: draftMember.abilities.int < 1 || draftMember.abilities.int > 30,
    wis: draftMember.abilities.wis < 1 || draftMember.abilities.wis > 30,
    cha: draftMember.abilities.cha < 1 || draftMember.abilities.cha > 30,
  };

  const update = (patch: Partial<PartyMember>) => {
    setDraftMember((prev) => ({ ...prev, ...patch }));
    update_draft_member(index, patch);
  };

  const addAttack = () => {
    const next = [...attacks, { name: "", damage: "", ability: "", range: "" }];
    setAttacks(next);
    update_draft_member(index, { attacks: next });
  };

  const removeAttack = (attackIdx: number) => {
    const next = attacks.filter((_, i) => i !== attackIdx);
    setAttacks(next);
    remove_draft_attack(index, attackIdx);
  };

  const updateAttack = (
    attackIdx: number,
    field: keyof { name: string; damage: string; ability: string; range: string },
    value: string,
  ) => {
    const next = attacks.map((a, i) => (i === attackIdx ? { ...a, [field]: value } : a));
    setAttacks(next);
    update_draft_member(index, { attacks: next });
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
          value={draftMember.name}
          onChange={(e) => update({ name: e.target.value })}
          disabled={fieldErrors.name}
          aria-invalid={fieldErrors.name || undefined}
          aria-label={t("character_editor.edit.name")}
          placeholder={t("character_editor.edit.name_placeholder")}
        />
        <span className="character-card-level">
          {t("encounter.party.level_badge", { level: member.level })}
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

      {/* Raza y trasfondo - editables */}
      <div className="character-card-origin">
        <input
          className="character-card-origin-input"
          value={draftMember.race}
          onChange={(e) => update({ race: e.target.value })}
          aria-label={t("character_editor.edit.race")}
          placeholder={t("character_editor.edit.race_placeholder")}
        />
        <span className="character-card-separator">·</span>
        <input
          className="character-card-origin-input"
          value={draftMember.background}
          onChange={(e) => update({ background: e.target.value })}
          aria-label={t("character_editor.edit.background")}
          placeholder={t("character_editor.edit.background_placeholder")}
        />
      </div>

      {/* HP y CA */}
      <div className="character-card-stats">
        <div className="character-card-stat">
          <label className="stat-label">{t("character_editor.edit.max_hp")}</label>
          <input
            type="number"
            min="1"
            max="999"
            value={draftMember.hp}
            onChange={(e) =>
              update({ hp: parseInt(e.target.value, 10) || draftMember.hp })
            }
            className={`stat-input${fieldErrors.hp ? " stat-input-error" : ""}`}
            aria-invalid={fieldErrors.hp || undefined}
          />
        </div>
        <div className="character-card-stat">
          <label className="stat-label">{t("character_editor.edit.ac")}</label>
          <input
            type="number"
            min="1"
            max="30"
            value={draftMember.ac}
            onChange={(e) =>
              update({ ac: parseInt(e.target.value, 10) || draftMember.ac })
            }
            className={`stat-input${fieldErrors.ac ? " stat-input-error" : ""}`}
            aria-invalid={fieldErrors.ac || undefined}
          />
        </div>
      </div>

      {/* Seis atributos */}
      <div className="character-card-abilities">
        {[
          { key: "str", label: t("stats.str") },
          { key: "dex", label: t("stats.dex") },
          { key: "con", label: t("stats.con") },
          { key: "int", label: t("stats.int") },
          { key: "wis", label: t("stats.wis") },
          { key: "cha", label: t("stats.cha") },
        ].map(({ key, label }) => (
          <div key={key} className="character-card-ability">
            <input
              type="number"
              min="1"
              max="30"
              value={draftMember.abilities[key] ?? 10}
              onChange={(e) =>
                update({ abilities: { ...draftMember.abilities, [key]: parseInt(e.target.value, 10) || 10 } })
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
          <button type="button" className="btn-secondary" onClick={addAttack} aria-label={t("character_editor.attacks.add")}>
            + {t("character_editor.attacks.add")}
          </button>
        </div>
        {attacks.map((attack, aIdx) => (
          <div key={aIdx} className="character-card-attack-row">
            <input
              type="text"
              value={attack.name}
              onChange={(e) => updateAttack(aIdx, "name", e.target.value)}
              placeholder={t("character_editor.attacks.name")}
              aria-label={t("character_editor.attacks.name")}
            />
            <input
              type="text"
              value={attack.damage}
              onChange={(e) => updateAttack(aIdx, "damage", e.target.value)}
              placeholder={t("character_editor.attacks.damage")}
              aria-label={t("character_editor.attacks.damage")}
            />
            <input
              type="text"
              value={attack.ability}
              onChange={(e) => updateAttack(aIdx, "ability", e.target.value)}
              placeholder={t("character_editor.attacks.ability")}
              aria-label={t("character_editor.attacks.ability")}
            />
            <input
              type="text"
              value={attack.range}
              onChange={(e) => updateAttack(aIdx, "range", e.target.value)}
              placeholder={t("character_editor.attacks.range")}
              aria-label={t("character_editor.attacks.range")}
            />
            <button
              type="button"
              className="btn-secondary"
              onClick={() => removeAttack(aIdx)}
              aria-label={t("character_editor.attacks.remove")}
            >
              ×
            </button>
          </div>
        ))}
      </div>

      {/* Rasgos - solo lectura */}
      <div className="character-card-traits">
        <span className="character-card-traits-title">
          {t("character_editor.cards.traits.title")}
        </span>
        {draftMember.traits.length > 0 ? (
          <div className="character-card-traits-list">
            {draftMember.traits.map((trait, tIdx) => (
              <span key={tIdx} className="character-card-trait">
                {trait.name}
              </span>
            ))}
          </div>
        ) : (
          <span className="character-card-empty">{t("character_editor.cards.traits.no_traits")}</span>
        )}
      </div>

      {/* Mensaje de validación */}
      {invalid && (
        <div className="character-card-validation-error">
          {nameEmpty && t("character_editor.error.name_required")}
          {hpInvalid && t("character_editor.error.hp_range")}
          {acInvalid && t("character_editor.error.ac_range")}
          {abilityInvalid && t("character_editor.error.ability_range")}
        </div>
      )}
    </div>
  );
}
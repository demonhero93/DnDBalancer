import { useState, useCallback, useEffect } from "react";
import { useTranslation } from "react-i18next";
import type { PartyMember } from "../store/encounterStore";
import { useVerification } from "../hooks/useVerification";

interface MemberCardEditViewProps {
  member: PartyMember;
  onUpdate: (updates: Partial<PartyMember>) => void;
  onRemove: () => void;
  onCancel: () => void;
}

const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;

export function MemberCardEditView({
  member,
  onUpdate,
  onRemove,
  onCancel,
}: MemberCardEditViewProps) {
  const { t } = useTranslation();
  const { verifyRace, verifyBackground, verifying } = useVerification();
  
  // Estado local de edición
  const [draft, setDraft] = useState<Partial<PartyMember>>({
    name: member.name,
    race: member.race,
    background: member.background,
    max_hp: member.max_hp,
    ac: member.ac,
    abilities: { ...member.abilities },
    attacks: [...member.attacks],
    race_verified: member.race_verified ?? null,
    background_verified: member.background_verified ?? null,
  });
  
  // Estado de validación
  const [errors, setErrors] = useState<Record<string, string>>({});
  
  // Estado de verificación visual
  const [raceVerification, setRaceVerification] = useState<{
    status: "pending" | "valid" | "invalid";
    message?: string;
  }>({ status: "valid" });
  
  const [backgroundVerification, setBackgroundVerification] = useState<{
    status: "pending" | "valid" | "invalid";
    message?: string;
  }>({ status: "valid" });

  const abilityLabels: Record<string, string> = {
    str: t("encounter.party.stats.str"),
    dex: t("encounter.party.stats.dex"),
    con: t("encounter.party.stats.con"),
    int: t("encounter.party.stats.int"),
    wis: t("encounter.party.stats.wis"),
    cha: t("encounter.party.stats.cha"),
  };

  // Validación
  const validateField = useCallback((field: string, value: any): string | null => {
    if (field === "name" && (!value || typeof value !== "string" || !value.trim())) {
      return t("encounter.party.errors.name_required");
    }
    if (field === "max_hp") {
      const num = parseInt(value, 10);
      if (isNaN(num) || num < 1 || num > 999) {
        return t("encounter.party.errors.hp_range");
      }
    }
    if (field === "ac") {
      const num = parseInt(value, 10);
      if (isNaN(num) || num < 1 || num > 30) {
        return t("encounter.party.errors.ac_range");
      }
    }
    if (field.startsWith("abilities.")) {
      const num = parseInt(value, 10);
      if (isNaN(num) || num < 1 || num > 30) {
        return t("encounter.party.errors.ability_range");
      }
    }
    return null;
  }, [t]);

  const handleUpdate = useCallback((field: string, value: any) => {
    setDraft(prev => ({ ...prev, [field]: value }));
    const error = validateField(field, value);
    setErrors(prev => ({ ...prev, [field]: error || "" }));
  }, [validateField]);

  const isFormValid = Object.values(errors).every(e => !e);

  // Verificar raza en tiempo real (con debounce)
  useEffect(() => {
    const raceValue = draft.race?.trim();
    if (!raceValue) {
      setRaceVerification({ status: "valid" });
      return;
    }

    const controller = new AbortController();
    
    const verify = async () => {
      setRaceVerification({ status: "pending" });
      const result = await verifyRace(raceValue);
      if (!controller.signal.aborted) {
        setRaceVerification({
          status: result.found ? "valid" : "invalid",
          message: result.error,
        });
        setDraft(prev => ({ ...prev, race_verified: result.found }));
      }
    };

    // Debounce de 500ms
    const timeout = setTimeout(verify, 500);
    
    return () => {
      clearTimeout(timeout);
      controller.abort();
    };
  }, [draft.race, verifyRace]);

  // Verificar trasfondo en tiempo real (con debounce)
  useEffect(() => {
    const bgValue = draft.background?.trim();
    if (!bgValue) {
      setBackgroundVerification({ status: "valid" });
      return;
    }

    const controller = new AbortController();
    
    const verify = async () => {
      setBackgroundVerification({ status: "pending" });
      const result = await verifyBackground(bgValue);
      if (!controller.signal.aborted) {
        setBackgroundVerification({
          status: result.found ? "valid" : "invalid",
          message: result.error,
        });
        setDraft(prev => ({ ...prev, background_verified: result.found }));
      }
    };

    // Debounce de 500ms
    const timeout = setTimeout(verify, 500);
    
    return () => {
      clearTimeout(timeout);
      controller.abort();
    };
  }, [draft.background, verifyBackground]);

  // Manejar ataque
  const handleAttackChange = (index: number, field: string, value: any) => {
    setDraft(prev => {
      const newAttacks = [...(prev.attacks || [])];
      newAttacks[index] = { ...newAttacks[index], [field]: value };
      return { ...prev, attacks: newAttacks };
    });
  };

  const addAttack = () => {
    setDraft(prev => ({
      ...prev,
      attacks: [...(prev.attacks || []), { name: "", damage: "", ability: "", range: "" }],
    }));
  };

  const removeAttack = (index: number) => {
    setDraft(prev => ({
      ...prev,
      attacks: (prev.attacks || []).filter((_, i) => i !== index),
    }));
  };

  return (
    <article
      className="party-card"
      style={{
        borderColor: "var(--color-border)",
        borderRadius: "var(--radius-lg)",
        padding: "var(--space-3)",
      }}
    >
      {/* Header: nombre + badge de nivel + papelera */}
      <div className="party-card-head flex items-center gap-3">
        <div className="flex-1 min-w-0">
          {/* Nombre editable */}
          <div className="flex items-baseline gap-2 mb-1">
            <input
              type="text"
              value={draft.name || ""}
              onChange={e => {
                handleUpdate("name", e.target.value);
              }}
              className={`text-lg font-medium break-words border rounded px-1.5 py-0.5 w-full focus:outline-none ${
                errors.name ? "border-red-500" : "border-border"
              }`}
              aria-label={t("encounter.party.edit.name")}
              placeholder={t("encounter.party.edit.name_placeholder")}
            />
            <span
              className="party-card-badge"
              style={{
                background: "var(--party-badge-bg)",
                color: "var(--color-primary)",
                border: "1px solid var(--color-primary)",
                padding: "0.25rem 0.5rem",
                fontSize: "0.75rem",
              }}
            >
              Nv.{member.level}
            </span>
          </div>
          {/* Clase / Subclase - no editable */}
          <div className="text-xs text-muted mt-1 leading-none">
            <span className="font-medium">
              {member.class_key.charAt(0).toUpperCase() + member.class_key.slice(1)}
            </span>
            {member.subclass_key && (
              <>
                <span>/</span>
                <span>
                  {member.subclass_key.charAt(0).toUpperCase() + member.subclass_key.slice(1)}
                </span>
              </>
            )}
          </div>
          {/* Raza · Trasfondo - editable con verificación visual (Fase 7) */}
          <div className="flex items-center gap-4 text-xs text-muted mt-1 leading-none">
            <div className="flex items-center gap-2">
              <span className="whitespace-nowrap">{t("encounter.party.stats.race")}:</span>
              <input
                type="text"
                value={draft.race || ""}
                onChange={e => {
                  handleUpdate("race", e.target.value);
                }}
                className={`px-1.5 py-0.5 rounded border text-xs focus:outline-none ${
                  errors.race ? "border-red-500" : raceVerification.status === "valid" ? "border-green-500" : "border-border"
                }`}
                aria-label={t("encounter.party.edit.race")}
                placeholder={t("encounter.party.edit.race_placeholder")}
              />
              {verifying && raceVerification.status === "pending" && (
                <span className="text-xs text-muted" aria-label="Verificando...">...</span>
              )}
              {raceVerification.status === "valid" && !verifying && draft.race && (
                <span className="text-xs text-green-500" aria-label="Verificado">✓</span>
              )}
              {errors.race && (
                <span className="text-xs text-red-500" aria-label={t("encounter.party.errors.race_not_found")}>
                  {errors.race}
                </span>
              )}
              {!errors.race && raceVerification.status === "invalid" && (
                <span className="text-xs text-red-500" aria-label={t("encounter.party.errors.race_not_found")}>
                  {raceVerification.message}
                </span>
              )}
            </div>
            <div className="flex items-center gap-2">
              <span className="whitespace-nowrap">{t("encounter.party.stats.background")}:</span>
              <input
                type="text"
                value={draft.background || ""}
                onChange={e => {
                  handleUpdate("background", e.target.value);
                }}
                className={`px-1.5 py-0.5 rounded border text-xs focus:outline-none ${
                  errors.background ? "border-red-500" : backgroundVerification.status === "valid" ? "border-green-500" : "border-border"
                }`}
                aria-label={t("encounter.party.edit.background")}
                placeholder={t("encounter.party.edit.background_placeholder")}
              />
              {verifying && backgroundVerification.status === "pending" && (
                <span className="text-xs text-muted" aria-label="Verificando...">...</span>
              )}
              {backgroundVerification.status === "valid" && !verifying && draft.background && (
                <span className="text-xs text-green-500" aria-label="Verificado">✓</span>
              )}
              {errors.background && (
                <span className="text-xs text-red-500" aria-label={t("encounter.party.errors.background_not_found")}>
                  {errors.background}
                </span>
              )}
              {!errors.background && backgroundVerification.status === "invalid" && (
                <span className="text-xs text-red-500" aria-label={t("encounter.party.errors.background_not_found")}>
                  {backgroundVerification.message}
                </span>
              )}
            </div>
          </div>
        </div>
        {/* Acciones: Cancelar yEliminar */}
        <div className="party-card-actions flex items-center gap-1">
          <button
            type="button"
            className="btn-secondary p-1"
            aria-label={t("encounter.party.cancel")}
            onClick={onCancel}
            title={t("encounter.party.cancel")}
          >
            ✕
          </button>
          <button
            type="button"
            className="btn-ghost party-card-btn party-card-btn-danger"
            aria-label={t("encounter.party.delete")}
            onClick={onRemove}
            title={t("encounter.party.delete")}
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <polyline points="3 6 5 6 21 6" />
              <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" />
            </svg>
          </button>
        </div>
      </div>

      {/* Stats compact - HP, CA, ATAQUES */}
      <div className="party-card-stats grid grid-cols-3 gap-2 p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {/* HP editable */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">PV</p>
          <input
            type="number"
            value={draft.max_hp || member.max_hp}
            onChange={e => handleUpdate("max_hp", e.target.value)}
            className={`font-mono text-sm w-12 text-center border rounded ${
              errors.max_hp ? "border-red-500" : "border-border"
            }`}
            inputMode="numeric"
            aria-label={t("encounter.party.edit.max_hp")}
            min={1}
            max={999}
          />
          {errors.max_hp && (
            <span className="text-xs text-red-500">{errors.max_hp}</span>
          )}
        </div>
        {/* CA editable */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">CA</p>
          <input
            type="number"
            value={draft.ac || member.ac}
            onChange={e => handleUpdate("ac", e.target.value)}
            className={`font-mono text-sm w-10 text-center border rounded ${
              errors.ac ? "border-red-500" : "border-border"
            }`}
            inputMode="numeric"
            aria-label={t("encounter.party.edit.ac")}
            min={1}
            max={30}
          />
          {errors.ac && (
            <span className="text-xs text-red-500">{errors.ac}</span>
          )}
        </div>
        {/* Ataques count */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">{t("encounter.party.attacks_title")}</p>
          <p className="font-mono text-sm tabular-nums">{(draft.attacks || member.attacks).length}</p>
        </div>
      </div>

      {/* Stats line: FUE DES CON INT SAB CAR */}
      <div className="party-card-abilities flex gap-2 p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {ABILITY_KEYS.map(ab => (
          <div key={ab} className="text-center flex-1">
            <span className="text-xs text-muted block">{abilityLabels[ab].toUpperCase()}</span>
            <input
              type="number"
              value={draft.abilities?.[ab] ?? member.abilities[ab]}
              onChange={e => handleUpdate(`abilities.${ab}`, e.target.value)}
              className={`font-mono text-sm w-8 text-center border rounded ${
                errors[`abilities.${ab}`] ? "border-red-500" : "border-border"
              }`}
              inputMode="numeric"
              aria-label={`${abilityLabels[ab]} ${t("encounter.party.stats")}`}
              min={1}
              max={30}
            />
            {errors[`abilities.${ab}`] && (
              <span className="text-xs text-red-500">{errors[`abilities.${ab}`]}</span>
            )}
          </div>
        ))}
      </div>

      {/* ATAQUES - editable */}
      <div className="party-card-attacks p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        <p className="text-xs text-muted uppercase tracking-wider mb-2">{t("encounter.party.attacks.title")}</p>
        {(draft.attacks || member.attacks).map((attack, i) => (
          <div key={i} className="flex items-center gap-2 mb-2">
            <input
              type="text"
              value={attack.name}
              onChange={e => handleAttackChange(i, "name", e.target.value)}
              className="text-xs flex-1 px-1.5 py-0.5 border rounded focus:outline-none"
              placeholder={t("encounter.party.attacks.name")}
              aria-label={`${t("encounter.party.attacks.name")} ${i + 1}`}
            />
            <input
              type="text"
              value={attack.damage}
              onChange={e => handleAttackChange(i, "damage", e.target.value)}
              className="text-xs w-16 px-1.5 py-0.5 border rounded focus:outline-none"
              placeholder={t("encounter.party.attacks.damage")}
              aria-label={`${t("encounter.party.attacks.damage")} ${i + 1}`}
            />
            <select
              value={attack.ability}
              onChange={e => handleAttackChange(i, "ability", e.target.value)}
              className="text-xs w-16 px-1.5 py-0.5 border rounded bg-bg focus:outline-none"
              aria-label={`${t("encounter.party.attacks.ability")} ${i + 1}`}
            >
              <option value="">{t("encounter.party.attacks.ability")}</option>
              {ABILITY_KEYS.map(ab => (
                <option key={ab} value={ab}>{abilityLabels[ab].toUpperCase()}</option>
              ))}
            </select>
            <input
              type="text"
              value={attack.range}
              onChange={e => handleAttackChange(i, "range", e.target.value)}
              className="text-xs w-20 px-1.5 py-0.5 border rounded focus:outline-none"
              placeholder={t("encounter.party.attacks.range")}
              aria-label={`${t("encounter.party.attacks.range")} ${i + 1}`}
            />
            <button
              type="button"
              className="btn-ghost p-1 text-red-500"
              aria-label={t("encounter.party.attacks.remove")}
              onClick={() => removeAttack(i)}
            >
              ×
            </button>
          </div>
        ))}
        {(draft.attacks || member.attacks).length === 0 && (
          <p className="text-xs text-muted">—</p>
        )}
        <button
          type="button"
          className="btn-secondary w-full mt-2"
          onClick={addAttack}
        >
          + {t("encounter.party.attacks.add")}
        </button>
      </div>

      {/* RASGOS - solo lectura */}
      <div className="party-card-traits p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        <p className="text-xs text-muted uppercase tracking-wider mb-2">
          {t("encounter.party.cards.traits.title")}
        </p>
        {member.traits && member.traits.length > 0 ? (
          <div className="flex flex-wrap gap-1">
            {member.traits.slice(0, 3).map((trait, i) => (
              <span
                key={i}
                className="text-xs bg-bg-hover px-2 py-0.5 rounded"
                style={{ background: "var(--color-bg-hover)" }}
              >
                {trait.name}
              </span>
            ))}
            {member.traits.length > 3 && (
              <span className="text-xs text-muted">
                +{member.traits.length - 3} más
              </span>
            )}
          </div>
        ) : (
          <p className="text-xs text-muted">—</p>
        )}
      </div>

      {/* Botón Guardar */}
      {onUpdate && (
        <div className="p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
          <button
            type="button"
            className="btn-primary px-4 py-1.5 text-sm font-medium"
            onClick={() => {
              // Filtrar ataques con nombre vacío
              const filteredAttacks = (draft.attacks || []).filter(a => a.name && a.name.trim());
              onUpdate({
                name: draft.name || "",
                race: draft.race || "",
                background: draft.background || "",
                max_hp: typeof draft.max_hp === "string" ? parseInt(draft.max_hp, 10) : (draft.max_hp ?? member.max_hp),
                ac: typeof draft.ac === "string" ? parseInt(draft.ac, 10) : (draft.ac ?? member.ac),
                abilities: { ...member.abilities, ...draft.abilities },
                attacks: filteredAttacks,
              });
            }}
            disabled={!isFormValid}
          >
            {t("common.save")}
          </button>
        </div>
      )}
    </article>
  );
}
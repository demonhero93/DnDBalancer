import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import {
  generateParty,
  getCatalogClasses,
  type ClassEntry,
  type PartyGenerateRequest,
} from "../../api/client";
import { normalizePartyMember, useEncounterStore } from "../../store/encounterStore";
import "./AddMembersPanel.css";

const MODES = ["random", "diverse", "by_class", "by_subclass"] as const;
const MAX_PARTY = 10;

function capitalize(key: string): string {
  return key.charAt(0).toUpperCase() + key.slice(1);
}

/** Apartado 2: panel "Añadir personajes" (PLAN_GRUPO 4.3 + acciones 5.2). */
export function AddMembersPanel() {
  const { t } = useTranslation();
  const party = useEncounterStore((s) => s.party);
  const mode = useEncounterStore((s) => s.party_mode);
  const classKey = useEncounterStore((s) => s.party_class_key);
  const subclassKeys = useEncounterStore((s) => s.party_subclass_keys);
  const generating = useEncounterStore((s) => s.party_generating);
  const editing = useEncounterStore((s) => s.party_edit.active);
  const partySeed = useEncounterStore((s) => s.party_seed);
  const simSeed = useEncounterStore((s) => s.sim_params.seed);
  const recklessP = useEncounterStore((s) => s.sim_params.reckless_p);
  const chargeP = useEncounterStore((s) => s.sim_params.charge_p);
  const set_party_mode = useEncounterStore((s) => s.set_party_mode);
  const set_party_class_key = useEncounterStore((s) => s.set_party_class_key);
  const set_party_subclass_keys = useEncounterStore((s) => s.set_party_subclass_keys);
  const set_party = useEncounterStore((s) => s.set_party);
  const set_party_generating = useEncounterStore((s) => s.set_party_generating);
  const set_party_seed = useEncounterStore((s) => s.set_party_seed);

  const [classes, setClasses] = useState<ClassEntry[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [confirming, setConfirming] = useState(false);

  useEffect(() => {
    let alive = true;
    getCatalogClasses()
      .then((res) => {
        if (alive) setClasses(res.classes);
      })
      .catch(() => {
        if (alive) setError(t("encounter.party.error.generic"));
      });
    return () => {
      alive = false;
    };
  }, [t]);

  const full = party.length >= MAX_PARTY;
  const selectedSub = subclassKeys[0] ?? "";
  const selectedClass = classes.find((c) => c.key === classKey) ?? null;
  const canAdd =
    mode === "random" || mode === "diverse"
      ? true
      : mode === "by_class"
        ? !!classKey
        : !!classKey && !!selectedSub;
  const baseSeed = partySeed ?? simSeed;

  /** 5.2: Añadir = generate size:1; semilla desplazada por posición. Nunca reemplaza. */
  async function runAdd() {
    set_party_generating(true);
    setError(null);
    try {
      const req: PartyGenerateRequest = {
        mode,
        size: 1,
        seed: baseSeed + party.length + 1,
        reckless_p: recklessP,
        charge_p: chargeP,
        subclass_keys: [],
        members: [],
      };
      if (mode === "diverse") {
        req.exclude_class_keys = [...new Set(party.map((m) => m.class_key))];
      }
      if (mode === "by_class" || mode === "by_subclass") {
        req.class_key = classKey ?? "";
      }
      if (mode === "by_subclass") {
        req.subclass_keys = [selectedSub];
      }
      const res = await generateParty(req);
      set_party([...party, ...res.members.map(normalizePartyMember)]);
    } catch {
      setError(t("encounter.party.error.generic"));
    } finally {
      set_party_generating(false);
    }
  }

  /** 5.2: Generar 4 = diverse size:4, reemplaza el grupo completo. */
  async function runGenerate4() {
    set_party_generating(true);
    setError(null);
    try {
      const res = await generateParty({
        mode: "diverse",
        size: 4,
        seed: baseSeed,
        reckless_p: recklessP,
        charge_p: chargeP,
        subclass_keys: [],
        members: [],
      });
      set_party(res.members.map(normalizePartyMember));
      set_party_seed(res.party_seed);
      setConfirming(false);
    } catch {
      setError(t("encounter.party.error.generic"));
    } finally {
      set_party_generating(false);
    }
  }

  function onGenerate4() {
    if (party.length > 0 && !confirming) {
      setConfirming(true);
      return;
    }
    void runGenerate4();
  }

  return (
    <div className={`party-add${editing ? " is-editing" : ""}`}>
      <fieldset className="party-add-body" disabled={editing}>
        {/* Fila 1: Modo + Añadir */}
        <div className="party-add-row">
          <span className="party-add-mode-label">{t("encounter.party.mode.label")}</span>
          <div className="party-add-modes" role="group" aria-label={t("encounter.party.mode.label")}>
            {MODES.map((m) => (
              <button
                key={m}
                type="button"
                className={`party-add-mode${mode === m ? " is-active" : ""}`}
                aria-pressed={mode === m}
                disabled={generating}
                onClick={() => {
                  set_party_mode(m);
                  setConfirming(false);
                }}
              >
                {t(`encounter.party.mode.${m}`)}
              </button>
            ))}
          </div>
          <button
            type="button"
            className="btn-primary party-add-btn"
            disabled={!canAdd || full || generating}
            title={full ? t("encounter.party.max_reached") : undefined}
            onClick={() => void runAdd()}
          >
            {t("encounter.party.add_button")}
          </button>
          {generating && (
            <span className="party-add-loading" role="status">
              {t("encounter.party.loading")}
            </span>
          )}
        </div>

        {/* Fila 2: chips de clase / subclase (solo por clase y por subclase) */}
        {(mode === "by_class" || mode === "by_subclass") && (
          <div className={`party-add-panels${mode === "by_subclass" ? " is-split" : ""}`}>
            <div className="party-add-panel">
              <span className="party-add-panel-title">{t("encounter.party.panel.class")}</span>
              <div className="party-add-chips">
                {classes.map((c) => (
                  <button
                    key={c.key}
                    type="button"
                    className={`party-add-chip${classKey === c.key ? " is-active" : ""}`}
                    aria-pressed={classKey === c.key}
                    disabled={generating}
                    onClick={() => {
                      set_party_class_key(c.key);
                      set_party_subclass_keys([]);
                    }}
                  >
                    {capitalize(c.key)}
                  </button>
                ))}
              </div>
            </div>
            {mode === "by_subclass" && (
              <div className="party-add-panel">
                {selectedClass ? (
                  <>
                    <span className="party-add-panel-title">
                      {t("encounter.party.panel.subclass_of", { class: selectedClass.name })}
                    </span>
                    <div className="party-add-chips">
                      {selectedClass.subclasses.map((s) => (
                        <button
                          key={s.key}
                          type="button"
                          className={`party-add-chip${selectedSub === s.key ? " is-active" : ""}`}
                          aria-pressed={selectedSub === s.key}
                          disabled={generating}
                          onClick={() => set_party_subclass_keys([s.key])}
                        >
                          {capitalize(s.key)}
                        </button>
                      ))}
                    </div>
                  </>
                ) : (
                  <span className="party-add-panel-empty">
                    {t("encounter.party.panel.pick_class_first")}
                  </span>
                )}
              </div>
            )}
          </div>
        )}

        {/* Fila 3: Generar grupo de 4 (con confirmación en línea si hay PJ) */}
        {confirming ? (
          <div className="party-add-confirm" role="status">
            <span className="party-add-confirm-text">{t("encounter.party.confirm_replace")}</span>
            <button
              type="button"
              className="btn-secondary"
              disabled={generating}
              onClick={() => setConfirming(false)}
            >
              {t("encounter.party.cancel")}
            </button>
            <button
              type="button"
              className="btn-primary"
              disabled={generating}
              onClick={() => void runGenerate4()}
            >
              {t("encounter.party.confirm_yes")}
            </button>
          </div>
        ) : (
          <div className="party-add-row">
            <button type="button" className="btn-primary" disabled={generating} onClick={onGenerate4}>
              {t("encounter.party.generate4")}
            </button>
            <span className="party-add-hint">{t("encounter.party.generate4_hint")}</span>
          </div>
        )}

        {error && (
          <div className="party-add-error" role="alert">
            {error}
          </div>
        )}
      </fieldset>
    </div>
  );
}

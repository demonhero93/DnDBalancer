import { useTranslation } from "react-i18next";
import type { PartyMember } from "../store/encounterStore";
import { MemberCardEditView } from "./MemberCardEditView";

interface MemberCardViewProps {
  member: PartyMember;
  idx: number;
  isManual?: boolean;
  isEditing?: boolean;
  onEdit: (idx: number) => void;
  onRemove: (idx: number) => void;
  onUpdate: (updates: Partial<PartyMember>) => void;
}

export function MemberCardView({
  member,
  idx,
  isManual,
  isEditing = false,
  onEdit,
  onRemove,
  onUpdate,
}: MemberCardViewProps) {
  const { t } = useTranslation();
  // En modo edición, los botones están deshabilitados (se muestran pero no funcionan)
  const canEdit = isManual && !isEditing;

  // Si está en modo edición (Party edit mode), muestra el editor inline
  if (isEditing) {
    return (
      <MemberCardEditView
        member={member}
        onUpdate={onUpdate}
        onRemove={() => onRemove(idx)}
        onCancel={() => onEdit(idx)} // Usar onEdit para cancelar
      />
    );
  }

  // Formatear raza y trasfondo, mostrar "—" si están vacíos
  const raceDisplay = member.race && member.race.trim() ? member.race : "—";
  const backgroundDisplay = member.background && member.background.trim() ? member.background : "—";
  const hasRace = member.race && member.race.trim();
  const hasBackground = member.background && member.background.trim();

  return (
    <article
      className="party-card"
      style={{
        borderColor: "var(--color-border)",
        borderRadius: "var(--radius-lg)",
        padding: "var(--space-3)",
      }}
    >
      {/* Header: nombre + badge de nivel */}
      <div className="party-card-head flex items-center gap-3">
        <div className="flex-1 min-w-0">
          <div className="flex items-baseline gap-2">
            <span className="party-card-name font-medium leading-tight break-words">
              {member.name}
            </span>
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
          {/* Línea 2: Clase / Subclase */}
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
          {/* Línea 3: Raza · Trasfondo */}
          <div className="text-xs text-muted mt-1 leading-none">
            {hasRace && hasBackground && (
              <>
                {raceDisplay} • {backgroundDisplay}
              </>
            )}
            {(!hasRace && hasBackground) && <span>{backgroundDisplay}</span>}
            {(hasRace && !hasBackground) && <span>{raceDisplay}</span>}
            {!hasRace && !hasBackground && <span>— · —</span>}
          </div>
        </div>
        <div className="party-card-actions flex items-center gap-1">
          {canEdit && (
            <>
              <button
                type="button"
                className="btn-ghost party-card-btn"
                aria-label={t("encounter.party.edit")}
                onClick={() => onEdit(idx)}
                title={t("encounter.party.edit")}
              >
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                  <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7" />
                  <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z" />
                </svg>
              </button>
              <button
                type="button"
                className="btn-ghost party-card-btn party-card-btn-danger"
                aria-label={t("encounter.party.delete")}
                onClick={() => onRemove(idx)}
                title={t("encounter.party.delete")}
              >
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                  <polyline points="3 6 5 6 21 6" />
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" />
                </svg>
              </button>
            </>
          )}
        </div>
      </div>

      {/* Stats compact - HP, CA, ATAQUES */}
      <div className="party-card-stats grid grid-cols-3 gap-2 p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {/* HP box */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">PV</p>
          <p className="font-mono text-sm tabular-nums">{member.hp}/{member.max_hp}</p>
        </div>
        {/* CA box */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">CA</p>
          <p className="font-mono text-sm tabular-nums">{member.ac}</p>
        </div>
        {/* Ataques count */}
        <div className="flex flex-col items-center">
          <p className="text-xs text-muted">{t("encounter.party.attacks_title")}</p>
          <p className="font-mono text-sm tabular-nums">{member.attacks.length}</p>
        </div>
      </div>

      {/* Stats line: FUE DES CON INT SAB CAR */}
      <div className="party-card-abilities flex gap-2 p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {["str", "dex", "con", "int", "wis", "cha"].map((ab) => (
          <span key={ab} className="text-center flex-1">
            <span className="text-xs text-muted block">{t("encounter.party.stats." + ab).toUpperCase()}</span>
            <span className="font-mono text-sm tabular-nums block">{member.abilities[ab]}</span>
          </span>
        ))}
      </div>

      {/* Ataques resumidos */}
      <div className="party-card-attacks p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {member.attacks.length > 0 ? (
          <div className="flex flex-wrap gap-1">
            {member.attacks.slice(0, 2).map((atk, i) => (
              <span key={i} className="text-xs bg-bg-hover px-2 py-0.5 rounded" style={{ background: "var(--color-bg-hover)" }}>
                {atk.name} {atk.damage}
              </span>
            ))}
            {member.attacks.length > 2 && (
              <span className="text-xs text-muted">
                +{member.attacks.length - 2} más
              </span>
            )}
          </div>
        ) : (
          <p className="text-xs text-muted">—</p>
        )}
      </div>

      {/* Rasgos (traits) */}
      <div className="party-card-traits p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        {/* Etiqueta sección */}
        <p className="text-xs text-muted uppercase tracking-wider mb-2">
          {t("encounter.party.cards.traits.title")}
        </p>
        {/* Chips de rasgos */}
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
    </article>
  );
}
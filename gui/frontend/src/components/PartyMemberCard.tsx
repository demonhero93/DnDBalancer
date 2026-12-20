import { InlineCharacterEditor } from "./InlineCharacterEditor";

interface PartyMemberCardProps {
  member: {
    name: string;
    class_key: string;
    subclass_key: string;
    level: number;
    hp: number;
    max_hp: number;
    ac: number;
    abilities: Record<string, number>;
    attacks: { name: string; damage: string; ability: string; range: string }[];
  };
  idx: number;
  party_mode: string;
  isExpanded: boolean;
  onReroll: (idx: number) => void;
  onEdit: (idx: number) => void;
  onRemove: (idx: number) => void;
  onClose: () => void;
  t: (key: string, options?: Record<string, string>) => string;
  NS: string;
}

function classIcon(classKey: string): JSX.Element {
  const icons: Record<string, JSX.Element> = {
    fighter: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <line x1="22" y1="2" x2="11" y2="13" /><polygon points="2 22 2 12 7 17 12 9" /><line x1="2" y1="2" x2="7" y2="17" /><line x1="12" y1="9" x2="7" y2="17" />
      </svg>
    ),
    wizard: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M3 3l18 18" /><path d="M19 3l-4 6M5 3l4 6M12 18l4-6M12 18l-4-6" />
      </svg>
    ),
    rogue: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 8 8 10 8 10" />
      </svg>
    ),
    cleric: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="4" /><path d="M5 20V10l7-3 7 3v10" />
      </svg>
    ),
    bard: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M9 18V5l12-2v13" /><circle cx="6" cy="18" r="3" /><circle cx="18" cy="16" r="1" />
      </svg>
    ),
    barbarian: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M20 21V19a2 2 0 0 0-2-2h-3a2 2 0 0 0-2-2V9a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v2a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h3a2 2 0 0 0 2 2v2a2 2 0 0 0 2 2h3a2 2 0 0 0 2 2v2a2 2 0 0 0 2 2z" />
      </svg>
    ),
    druid: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10" /><circle cx="12" cy="12" r="3" />
      </svg>
    ),
    monk: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <circle cx="12" cy="8" r="7" /><path d="M5 21v-5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v5" />
      </svg>
    ),
    paladin: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 2L3 7v10c0 6 6 6 6 6s6 0 6-6V7z" /><polyline points="12 2 12 8 12 14" /><line x1="4.93" y1="9.93" x2="9.07" y2="14.07" /><line x1="19.07" y1="9.93" x2="14.93" y2="14.07" />
      </svg>
    ),
    ranger: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M3 3l18 18" /><path d="M10 11h4v13h-4zM14 11h4v13h-4z" />
      </svg>
    ),
    sorcerer: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10" /><circle cx="12" cy="12" r="3" />
      </svg>
    ),
    warlock: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10" /><path d="M12 12l2-2M12 12l-2-2M12 12l-2 2M12 12l2 2" />
      </svg>
    ),
  };
  return icons[classKey] ?? (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <circle cx="12" cy="12" r="10" /><path d="M12 2v20M2 12h20" />
    </svg>
  );
}

export function PartyMemberCard({
  member,
  idx,
  party_mode,
  isExpanded,
  onReroll,
  onEdit,
  onRemove,
  onClose,
  t,
  NS,
}: PartyMemberCardProps) {
  const isManual = party_mode === "manual";
  const canEdit = isManual;
  const abilityLabels: Record<string, string> = {
    str: t(`${NS}.stats.str`),
    dex: t(`${NS}.stats.dex`),
    con: t(`${NS}.stats.con`),
    int: t(`${NS}.stats.int`),
    wis: t(`${NS}.stats.wis`),
    cha: t(`${NS}.stats.cha`),
  };

  const expandStyle: React.CSSProperties = {
    maxHeight: isExpanded ? 1000 : 0,
    opacity: isExpanded ? 1 : 0,
    overflow: "hidden",
    transition: "max-height 250ms ease, opacity 250ms ease",
  };

  return (
    <article
      className="party-card"
      style={{
        borderColor: isExpanded ? "var(--color-primary)" : "var(--party-card-border)",
      }}
    >
      {/* Header: siempre visible */}
      <div className="party-card-head flex items-center gap-3 p-3">
        <div className="party-card-icon flex items-center justify-center" style={{
          width: "var(--space-8)",
          height: "var(--space-8)",
          borderRadius: "var(--radius-lg)",
          background: "var(--color-bg-hover)",
          border: "1px solid var(--color-border)",
        }}>
          {classIcon(member.class_key)}
        </div>
        <div className="flex-1 min-w-0">
          <div className="flex items-baseline gap-2">
            <span className="party-card-name font-medium leading-tight">{member.name}</span>
            <span className="party-card-badge" style={{ background: "var(--party-badge-bg)", color: "var(--color-primary)", border: "1px solid var(--color-primary)" }}>
              Nv.{member.level}
            </span>
          </div>
          <div className="flex items-center gap-3 text-xs text-muted mt-1">
            <span className="flex items-center gap-1">
              <span className="font-medium">{member.class_key.charAt(0).toUpperCase() + member.class_key.slice(1)}</span>
              {member.subclass_key && <span>/</span>}
              {member.subclass_key && <span>{member.subclass_key.charAt(0).toUpperCase() + member.subclass_key.slice(1)}</span>}
            </span>
            <span className="party-card-divider" aria-hidden="true">•</span>
            <span className="tabular-nums">HP {member.hp}/{member.max_hp}</span>
            <span className="party-card-divider" aria-hidden="true">•</span>
            <span className="tabular-nums">CA {member.ac}</span>
          </div>
        </div>
        <div className="party-card-actions flex items-center gap-1">
          {canEdit && (
            <button
              type="button"
              className="btn-ghost party-card-btn"
              aria-label={t(`${NS}.edit`)}
              onClick={() => onEdit(idx)}
              title={t(`${NS}.edit`)}
            >
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7" /><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z" />
              </svg>
            </button>
          )}
          <button
            type="button"
            className="btn-ghost party-card-btn party-card-btn-danger"
            aria-label={t(`${NS}.delete`)}
            onClick={() => onRemove(idx)}
            title={t(`${NS}.delete`)}
            disabled={!canEdit}
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <polyline points="3 6 5 6 21 6" /><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" />
            </svg>
          </button>
        </div>
      </div>

      {/* Cuerpo: habilidades + ataques (siempre visibles, compacto) */}
      <div className="party-card-body p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
        <div className="party-card-stats grid grid-cols-2 gap-1 text-xs mb-2">
          {["str", "dex", "con", "int", "wis", "cha"].map((ab) => (
            <div key={ab} className="flex flex-col gap-1">
              <span className="text-muted">{abilityLabels[ab]}</span>
              <span className="tabular-nums">{member.abilities[ab]}</span>
            </div>
          ))}
        </div>
        <div className="party-card-attacks mb-2">
          <p className="text-xs text-muted uppercase tracking-wider mb-1">{t(`${NS}.attacks_title`)}</p>
          <ul className="space-y-0.5 text-xs">
            {member.attacks.map((atk, i) => (
              <li key={i} className="flex items-center gap-1 text-muted">
                <span className="w-2 text-xs" aria-hidden="true">—</span>
                <span className="font-medium">{atk.name}</span>
                <span className="text-xs opacity-70">({atk.damage}, {atk.ability}, {atk.range})</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Controles de edición rápidos (solo manual) */}
        {canEdit && (
          <div className="flex items-center gap-2 pt-2 border-t" style={{ borderColor: "var(--color-border)" }}>
            <button
              type="button"
              className="btn-ghost text-xs party-card-btn flex-1"
              onClick={() => onReroll(idx)}
              disabled={false}
            >
              {t(`${NS}.reroll`)}
            </button>
            <button
              type="button"
              className="btn-secondary text-xs px-3 py-1.5 flex-1"
              onClick={() => onEdit(idx)}
              disabled={!canEdit}
            >
              {t(`${NS}.edit`)}
            </button>
            <button
              type="button"
              className="btn-danger text-xs px-3 py-1.5 flex-1"
              onClick={() => onRemove(idx)}
              disabled={!canEdit}
            >
              {t(`${NS}.delete`)}
            </button>
          </div>
        )}
      </div>

      {/* Editor inline: se expande dentro de la misma tarjeta */}
      <div className="editor-expand-wrapper" style={expandStyle}>
        <div className="p-3 border-t" style={{ borderColor: "var(--color-border)" }}>
          <InlineCharacterEditor index={idx} onClose={onClose} />
        </div>
      </div>
    </article>
  );
}

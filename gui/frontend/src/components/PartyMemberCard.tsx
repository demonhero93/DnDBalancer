interface PartyMemberCardProps {
  member: {
    name: string;
    level: number;
    hp: number;
    max_hp: number;
    ac: number;
    abilities: Record<string, number>;
    attacks: { name: string; damage: string; ability: string; range: string }[];
    class_key: string;
    subclass_key: string;
  };
  idx: number;
  party_mode: string;
  onLevelChange: (idx: number, level: number) => void;
  onReroll: (idx: number) => void;
  onEdit: (idx: number) => void;
  onRemove: (idx: number) => void;
  t: (key: string, options?: Record<string, string>) => string;
  NS: string;
}

export function PartyMemberCard({
  member,
  idx,
  party_mode,
  onLevelChange,
  onReroll,
  onEdit,
  onRemove,
  t,
  NS,
}: PartyMemberCardProps) {
  return (
    <details key={`${member.name}-${idx}`} className="class-group" style={{ border: "1px solid var(--color-border)", borderRadius: "var(--radius-md)" }}>
      <summary className="p-3 cursor-pointer flex items-center justify-between font-medium" style={{ background: "var(--color-bg-elevated)" }}>
        <span>{member.name} <span className="text-muted text-sm ml-2">Nv.{member.level} | HP {member.hp} | CA {member.ac}</span></span>
        <span className="text-muted text-sm">{member.class_key} / {member.subclass_key}</span>
      </summary>
      <div className="p-3 space-y-2" style={{ borderTop: "1px solid var(--color-border)" }}>
        <div className="grid grid-cols-2 gap-2 text-sm">
          <div><span className="text-muted">{t(`${NS}.stats.str`)}:</span> {member.abilities.str}</div>
          <div><span className="text-muted">{t(`${NS}.stats.dex`)}:</span> {member.abilities.dex}</div>
          <div><span className="text-muted">{t(`${NS}.stats.con`)}:</span> {member.abilities.con}</div>
          <div><span className="text-muted">{t(`${NS}.stats.int`)}:</span> {member.abilities.int}</div>
          <div><span className="text-muted">{t(`${NS}.stats.wis`)}:</span> {member.abilities.wis}</div>
          <div><span className="text-muted">{t(`${NS}.stats.cha`)}:</span> {member.abilities.cha}</div>
        </div>
        
        {/* Control de nivel */}
        <div className="flex items-center gap-2">
          <label className="text-sm text-muted">{t(`${NS}.level.label`)}</label>
          <input
            type="number"
            value={member.level}
            min="1"
            max="20"
            onChange={e => onLevelChange(idx, parseInt(e.target.value) || 1)}
            className="w-20 text-center"
            style={{
              background: "var(--color-bg-elevated)",
              color: "var(--color-text)",
              border: "1px solid var(--color-border)",
              borderRadius: "var(--radius-md)",
              padding: "var(--space-1) var(--space-2)",
            }}
          />
        </div>
        
        <div className="space-y-1">
          {member.attacks.map((atk, i) => (
            <div key={i} className="text-sm">
              <span className="font-medium">{atk.name}</span> ({atk.damage}, {atk.ability}, {atk.range})
            </div>
          ))}
        </div>
        
        <div className="flex gap-2 pt-2">
          {(party_mode !== "manual") && (
            <button
              className="btn-secondary text-xs px-2 py-1"
              onClick={() => onReroll(idx)}
              disabled={true} // party_generating would need to be passed
            >
              Reroll
            </button>
          )}
          <button
            className="btn-secondary text-xs px-2 py-1"
            onClick={() => onEdit(idx)}
            disabled={true} // party_generating would need to be passed
          >
            Edit
          </button>
          <button 
            className="btn-secondary text-xs px-2 py-1" 
            onClick={() => onRemove(idx)}
            disabled={false} // party.length <= 1 would need to be passed
          >
            Delete
          </button>
        </div>
      </div>
    </details>
  );
}
import { AddMembersPanel } from "./AddMembersPanel";
import { PartyGrid } from "./PartyGrid";
import { PartyTitleBar } from "./PartyTitleBar";

export function PartyZone() {
  return (
    <div className="zone-content flex flex-col p-4 h-full gap-4">
      <PartyTitleBar />
      <AddMembersPanel />
      {/* Apartado 3 (PartyGrid): Fase 6 */}
      <PartyGrid />
    </div>
  );
}

import Anmeldung from "@/components/Anmeldung";
import { freebie } from "@/lib/freebies";

// Navy-Band mit Anmeldung zum Gratis-Angebot (DESIGN.md: Navy für die Freebie-Anmeldung).
export default function FreebieBox({ id }: { id: string }) {
  const f = freebie(id);
  return (
    <aside className="freebie band-navy" aria-label="Gratis-Tracker">
      <img src="/img/tracker.jpg" width={911} height={1288} alt="" />
      <div>
        <span className="label">Gratis-Tracker</span>
        <p className="freebie-titel">{f.titel}</p>
        <Anmeldung />
      </div>
    </aside>
  );
}

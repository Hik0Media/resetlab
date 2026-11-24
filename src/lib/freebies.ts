// Gratis-Angebote laut BRIEF.md. Unbekannte ID = Build-Fehler.
export type Freebie = { titel: string; pdf: string };

const FREEBIES: Record<string, Freebie> = {
  "52-wochen-tracker-2027": {
    titel: "52-Wochen-Challenge 2027 – Tracker zum Ausdrucken",
    pdf: "/downloads/52-wochen-challenge-2027.pdf",
  },
};

export function freebie(id: string): Freebie {
  const f = FREEBIES[id];
  if (!f) throw new Error(`Unbekannte Freebie-ID "${id}" – nicht in src/lib/freebies.ts.`);
  return f;
}

import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";

const THEMEN_DIR = path.join(process.cwd(), "content", "themen");

// Reihenfolge laut BRIEF.md (Seitentabelle). Unbekannte Dateien kommen hinten dran.
const REIHENFOLGE = [
  "52-wochen-challenge",
  "spar-challenges",
  "umschlagmethode",
  "fixkosten-senken",
  "strom-gas-preiserhoehung",
  "3-konten-modell",
  "notgroschen",
  "haushaltsbuch-vorlage",
];

export type ThemaMeta = {
  slug: string;
  titel: string;
  beschreibung: string;
  pin: string;
  links: string[];
  freebie?: string;
  stand: string;
};

export type Thema = ThemaMeta & { inhalt: string };

function pflicht(wert: unknown, feld: string, datei: string): string {
  if (typeof wert !== "string" || wert.trim() === "") {
    throw new Error(`content/themen/${datei}: Frontmatter-Feld "${feld}" fehlt oder ist leer.`);
  }
  return wert;
}

export function themaLesen(slug: string): Thema {
  const datei = `${slug}.md`;
  const roh = fs.readFileSync(path.join(THEMEN_DIR, datei), "utf8");
  const { data, content } = matter(roh);
  const stand = pflicht(data.stand, "stand", datei);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(stand)) {
    throw new Error(`content/themen/${datei}: "stand" muss JJJJ-MM-TT sein.`);
  }
  return {
    slug,
    titel: pflicht(data.titel, "titel", datei),
    beschreibung: pflicht(data.beschreibung, "beschreibung", datei),
    pin: pflicht(data.pin, "pin", datei),
    links: Array.isArray(data.links) ? data.links.map(String) : [],
    freebie: typeof data.freebie === "string" ? data.freebie : undefined,
    stand,
    inhalt: content,
  };
}

/** Slugs aller Themenseiten, deren Markdown-Datei existiert – in BRIEF-Reihenfolge. */
export function themenSlugs(): string[] {
  if (!fs.existsSync(THEMEN_DIR)) return [];
  const vorhanden = fs
    .readdirSync(THEMEN_DIR)
    .filter((f) => f.endsWith(".md"))
    .map((f) => f.replace(/\.md$/, ""));
  const rang = (s: string) => {
    const i = REIHENFOLGE.indexOf(s);
    return i === -1 ? REIHENFOLGE.length : i;
  };
  return vorhanden.sort((a, b) => rang(a) - rang(b) || a.localeCompare(b));
}

export function alleThemen(): ThemaMeta[] {
  return themenSlugs().map((s) => {
    const { inhalt: _inhalt, ...meta } = themaLesen(s);
    return meta;
  });
}

/** Pfad zur Themenseite – nur wenn die Datei existiert, sonst null. */
export function themenPfad(slug: string): string | null {
  return themenSlugs().includes(slug) ? `/${slug}/` : null;
}

const MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];

/** "2026-12-01" -> "Dezember 2026" */
export function standText(stand: string): string {
  const [jahr, monat] = stand.split("-").map(Number);
  return `${MONATE[monat - 1]} ${jahr}`;
}

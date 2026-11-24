import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";

export type Rechtstext = { titel: string; stand: string; inhalt: string };

/**
 * Liest content/rechtliches/<name>.md.
 * Offene Stellen sind dort mit ⚠ markiert. Mit RECHTSTEXTE_STRENG=1 (für das
 * Live-Deployment, Phase 5) bricht der Build ab, solange noch eine drinsteht.
 */
export function rechtstext(name: "impressum" | "datenschutz"): Rechtstext {
  const datei = path.join(process.cwd(), "content", "rechtliches", `${name}.md`);
  const { data, content } = matter(fs.readFileSync(datei, "utf8"));
  if (typeof data.titel !== "string" || typeof data.stand !== "string") {
    throw new Error(`content/rechtliches/${name}.md: titel oder stand fehlt im Frontmatter.`);
  }
  const offen = content.split("\n").filter((z) => z.includes("⚠")).length;
  if (offen > 0) {
    const meldung = `content/rechtliches/${name}.md: ${offen} offene ⚠-Stelle(n).`;
    if (process.env.RECHTSTEXTE_STRENG === "1") throw new Error(meldung);
    console.warn(`⚠ ${meldung} Vor Go-live klären.`);
  }
  return { titel: data.titel, stand: data.stand, inhalt: content };
}

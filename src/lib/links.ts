import links from "@content/links.json";

export type PartnerEintrag = {
  name: string;
  programm: string;
  url: string;
  status: "aktiv" | "offen" | string;
  geprueft: string;
  notiz?: string;
};

const eintraege = links as unknown as Record<string, PartnerEintrag>;

/** Liefert den Eintrag aus content/links.json. Unbekannte ID bricht den Build ab. */
export function partnerLink(id: string): PartnerEintrag {
  const eintrag = id.startsWith("_") ? undefined : eintraege[id];
  if (!eintrag) {
    throw new Error(`Unbekannte Partnerlink-ID "${id}" – nicht in content/links.json.`);
  }
  return eintrag;
}

/** Nur Einträge mit status "aktiv" und URL werden gerendert. */
export function istAktiv(id: string): boolean {
  const e = partnerLink(id);
  return e.status === "aktiv" && e.url.trim() !== "";
}

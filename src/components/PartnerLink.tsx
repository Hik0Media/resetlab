import type { ReactNode } from "react";
import { istAktiv, partnerLink } from "@/lib/links";

/**
 * Partnerlink mit Sternchen und rel="sponsored noopener".
 * Inaktive Einträge rendern nichts. Der Hinweistext gehört in denselben Abschnitt.
 */
export default function PartnerLink({ id, children }: { id: string; children?: ReactNode }) {
  const eintrag = partnerLink(id);
  if (!istAktiv(id)) return null;
  return (
    <a href={eintrag.url} rel="sponsored noopener" target="_blank">
      {children ?? eintrag.name}*
    </a>
  );
}

import fs from "node:fs";
import path from "node:path";
import type { Metadata } from "next";
import { Children, cloneElement, isValidElement } from "react";
import type { ComponentProps, ReactElement, ReactNode } from "react";
import { MDXRemote } from "next-mdx-remote/rsc";
import remarkGfm from "remark-gfm";
import FreebieBox from "@/components/FreebieBox";
import PartnerLink from "@/components/PartnerLink";
import Werbehinweis from "@/components/Werbehinweis";
import { istAktiv, partnerLink } from "@/lib/links";
import { standText, themaLesen, themenSlugs } from "@/lib/themen";

export const dynamicParams = false;

export function generateStaticParams() {
  return themenSlugs().map((slug) => ({ slug }));
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const t = themaLesen((await params).slug);
  return {
    title: `${t.titel} – RESET LAB`,
    description: t.beschreibung,
    openGraph: {
      title: t.titel,
      description: t.beschreibung,
      images: [{ url: t.pin, width: 1000, height: 1500 }],
    },
  };
}

// Seiten außerhalb von content/themen, auf die Texte verlinken dürfen.
const FESTE_SEITEN = ["/", "/danke/", "/impressum/", "/datenschutz/"];

/**
 * Prüft beim Build, was sonst erst live auffallen würde: unbekannte Link-IDs,
 * fehlendes Pin-Bild, interne Links ins Leere.
 * Rückgabe: ob auf der Seite mindestens ein aktiver Partnerlink steht.
 */
function pruefen(slug: string, inhalt: string, links: string[], pin: string): boolean {
  const datei = `content/themen/${slug}.md`;
  const imText = [...inhalt.matchAll(/<PartnerLink\s+id="([^"]+)"/g)].map((m) => m[1]);
  for (const id of [...links, ...imText]) partnerLink(id); // wirft bei unbekannter ID

  if (!fs.existsSync(path.join(process.cwd(), "public", pin))) {
    throw new Error(`${datei}: Pin-Bild ${pin} fehlt in public/ (npm run pins).`);
  }
  const erlaubt = new Set([...FESTE_SEITEN, ...themenSlugs().map((s) => `/${s}/`)]);
  for (const m of inhalt.matchAll(/\]\((\/[^)\s#]*)/g)) {
    if (!erlaubt.has(m[1])) {
      throw new Error(`${datei}: interner Link ${m[1]} zeigt auf keine Seite.`);
    }
  }
  return imText.some(istAktiv);
}

// Reiner Text eines React-Knotens (für die Spaltenköpfe).
function text(knoten: ReactNode): string {
  if (typeof knoten === "string" || typeof knoten === "number") return String(knoten);
  if (Array.isArray(knoten)) return knoten.map(text).join("");
  if (isValidElement<{ children?: ReactNode }>(knoten)) return text(knoten.props.children);
  return "";
}

type MitKindern = { children?: ReactNode };

/**
 * Tabelle aus dem Markdown. Jede Zelle bekommt ihren Spaltenkopf als data-label,
 * damit die Zeilen am Handy als Karten erscheinen (CSS .tabelle, max-width 640px).
 */
function Tabelle({ children, ...rest }: ComponentProps<"table">) {
  const teile = Children.toArray(children).filter(isValidElement<MitKindern>);
  const kopf = teile.find((t) => t.type === "thead");
  const zeileKopf = kopf && Children.toArray(kopf.props.children).find(isValidElement<MitKindern>);
  const labels = zeileKopf
    ? Children.toArray(zeileKopf.props.children).filter(isValidElement<MitKindern>).map((th) => text(th.props.children))
    : [];

  const mitLabels = teile.map((teil) => {
    if (teil.type !== "tbody") return teil;
    const zeilen = Children.toArray(teil.props.children)
      .filter(isValidElement<MitKindern>)
      .map((tr) => {
        const zellen = Children.toArray(tr.props.children)
          .filter(isValidElement<MitKindern>)
          .map((td, i) => cloneElement(td as ReactElement<Record<string, unknown>>, { "data-label": labels[i] ?? "" }));
        return cloneElement(tr, {}, zellen);
      });
    return cloneElement(teil, {}, zeilen);
  });

  return (
    <div className="tabelle">
      <table {...rest}>{mitLabels}</table>
    </div>
  );
}

// Im Markdown stehen PartnerLinks als eigene Zeile. Inaktiv = Zeile fällt komplett weg.
function PartnerZeile({ id, children }: { id: string; children?: ReactNode }) {
  if (!istAktiv(id)) return null;
  return (
    <p className="partner">
      <PartnerLink id={id}>{children}</PartnerLink>
    </p>
  );
}

export default async function Themenseite({ params }: Props) {
  const { slug } = await params;
  const t = themaLesen(slug);
  const werbungSichtbar = pruefen(slug, t.inhalt, t.links, t.pin);

  const components = {
    PartnerLink: PartnerZeile,
    Werbehinweis: () => <Werbehinweis sichtbar={werbungSichtbar} />,
    Freebie: ({ id }: { id: string }) => <FreebieBox id={id} quelle={`/${slug}/`} />,
    table: Tabelle,
  };

  return (
    <article className="thema">
      <div className="wrap schmal">
        <span className="label">Stand: {standText(t.stand)}</span>
        <h1>{t.titel}</h1>
        <p className="lead">{t.beschreibung}</p>
        <div className="text">
          <MDXRemote
            source={t.inhalt}
            components={components}
            options={{ mdxOptions: { remarkPlugins: [remarkGfm] } }}
          />
        </div>
        <figure className="pin">
          <img src={t.pin} width={1000} height={1500} alt={t.titel} loading="lazy" />
        </figure>
      </div>
    </article>
  );
}

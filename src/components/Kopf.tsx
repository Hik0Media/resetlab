import Link from "next/link";
import { themenPfad } from "@/lib/themen";

// Navigation laut Entwurf. Punkte ohne vorhandene Themenseite bleiben ausgeblendet.
const NAV = [
  { slug: "spar-challenges", text: "Spar-Challenges" },
  { slug: "fixkosten-senken", text: "Fixkosten" },
  { slug: "notgroschen", text: "Notgroschen" },
];

export default function Kopf() {
  const punkte = NAV.flatMap((n) => {
    const href = themenPfad(n.slug);
    return href ? [{ ...n, href }] : [];
  });
  return (
    <header>
      <div className="wrap">
        <Link className="logo" href="/">
          <img src="/img/logo.png" alt="" width={36} height={44} />
          <span>RESET LAB</span>
        </Link>
        <nav aria-label="Hauptnavigation">
          {punkte.map((p) => (
            <Link key={p.slug} href={p.href}>
              {p.text}
            </Link>
          ))}
          <Link className="btn" href="/#start">
            Gratis-Tracker
          </Link>
        </nav>
      </div>
    </header>
  );
}

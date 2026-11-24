import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Bestätige deine E-Mail – RESET LAB",
  robots: { index: false, follow: false },
};

export default function Danke() {
  return (
    <section>
      <div className="wrap schmal">
        <span className="label">Fast geschafft</span>
        <h1>
          Bestätige deine <span className="hl">E-Mail.</span>
        </h1>
        <p className="lead">
          In der Regel bekommst du in wenigen Minuten eine Mail mit einem Bestätigungslink. Klick darauf,
          dann kommt dein Tracker. Keine Mail da? Schau im Spam-Ordner nach.
        </p>
        <p>
          <Link href="/">Zurück zur Startseite</Link>
        </p>
      </div>
    </section>
  );
}

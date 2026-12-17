import type { Metadata } from "next";
import Link from "next/link";
import { freebie } from "@/lib/freebies";

// Ziel von Brevos redirectionUrl nach dem Bestätigungsklick. Texte aus BRIEF.md.
export const metadata: Metadata = {
  title: "Du bist dabei – RESET LAB",
  robots: { index: false, follow: false },
};

export default function Bestaetigt() {
  const tracker = freebie("52-wochen-tracker-2027");
  return (
    <section>
      <div className="wrap schmal">
        <span className="label">Geschafft</span>
        <h1>
          Du bist dabei. Hier ist dein <span className="hl">Tracker.</span>
        </h1>
        <p>
          <a className="btn btn-terra" href={tracker.pdf} download>
            Tracker herunterladen (PDF)
          </a>
        </p>
        <p className="lead">
          Den Link bekommst du auch per Mail, falls du ihn später brauchst. In den nächsten drei
          Wochen schicke ich dir ein paar kurze Mails, damit du dranbleibst, danach etwa eine im
          Monat – abmelden kannst du dich jederzeit mit einem Klick.
        </p>
        <p>
          <Link href="/52-wochen-challenge/">Wie die 52-Wochen-Challenge funktioniert →</Link>
        </p>
        <p>
          Lieber mit den großen Beträgen im Januar starten oder doppelt sparen? Die Variante
          „rückwärts“, die doppelte Version und alles im A6-Format für den Budget-Binder gibt es
          als Set in unserem{" "}
          <a href="https://www.etsy.com/de/listing/4626748333" target="_blank" rel="noopener">
            RESET LAB Shop auf Etsy
          </a>
          .
        </p>
      </div>
    </section>
  );
}

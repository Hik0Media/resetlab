import Link from "next/link";

type Props = {
  /** Seite, auf der das Formular steht – geht als "quelle" an n8n/Brevo. */
  quelle: string;
  /** Freebie-ID aus src/lib/freebies.ts */
  freebie?: string;
};

// Schickt an public/api/newsletter.php. Kein Drittanbieter-Formular, kein JavaScript nötig.
// Der Handler leitet bei Erfolg auf /danke/ weiter.
export default function Anmeldung({ quelle, freebie = "52-wochen-tracker-2027" }: Props) {
  return (
    <>
      <form className="anmeldung" action="/api/newsletter.php" method="post">
        <label className="hp" aria-hidden="true">
          Website <input name="website" tabIndex={-1} autoComplete="off" />
        </label>
        <input type="hidden" name="quelle" value={quelle} />
        <input type="hidden" name="freebie" value={freebie} />
        <input
          type="email"
          name="email"
          required
          maxLength={254}
          placeholder="Deine E-Mail-Adresse"
          aria-label="E-Mail-Adresse"
          autoComplete="email"
        />
        <button className="btn btn-terra" type="submit">
          Tracker schicken
        </button>
      </form>
      <span className="hint">
        Kostenlos. Du bestätigst kurz deine Adresse, dann kommt das PDF. Danach gibt es Spar-Tipps
        per Mail: in den ersten drei Wochen bis zu sieben, dann etwa eine im Monat – auch mit
        Empfehlungen unserer Partner (*). Abmelden mit einem Klick –{" "}
        <Link href="/datenschutz/">Datenschutz</Link>.
      </span>
    </>
  );
}

import Link from "next/link";

// Formular schickt an den PHP-Handler (Phase 3). Kein Drittanbieter-Formular.
export default function Anmeldung() {
  return (
    <>
      <form className="anmeldung" action="/api/newsletter.php" method="post">
        <label className="hp" aria-hidden="true">
          Website <input name="website" tabIndex={-1} autoComplete="off" />
        </label>
        <input
          type="email"
          name="email"
          required
          placeholder="Deine E-Mail-Adresse"
          aria-label="E-Mail-Adresse"
          autoComplete="email"
        />
        <button className="btn btn-terra" type="submit">
          Tracker schicken
        </button>
      </form>
      <span className="hint">
        Kostenlos. Du bestätigst kurz deine Adresse, dann kommt das PDF und ein paar Mails mit
        Tipps fürs Durchhalten. Abmelden mit einem Klick – <Link href="/datenschutz/">Datenschutz</Link>.
      </span>
    </>
  );
}

import Link from "next/link";

export default function NichtGefunden() {
  return (
    <section>
      <div className="wrap">
        <h1>Seite nicht gefunden.</h1>
        <p className="lead">
          <Link href="/">Zur Startseite</Link>
        </p>
      </div>
    </section>
  );
}

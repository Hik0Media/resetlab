import Link from "next/link";
import Anmeldung from "@/components/Anmeldung";
import PartnerLink from "@/components/PartnerLink";
import { istAktiv } from "@/lib/links";
import { alleThemen } from "@/lib/themen";

// Texte aus entwurf/index.html (v3). Die Themen-Liste kommt aus content/themen/*.md
// (titel + beschreibung aus dem Frontmatter) – keine Platzhalter, kein Text im Code.

// Werkzeuge laut Entwurf. Karten erscheinen nur, wenn der Link in
// content/links.json den Status "aktiv" hat.
const WERKZEUGE = [
  { id: "tagesgeld-vergleich", label: "Challenge-Geld", titel: "Tagesgeldkonto", text: "Getrennt vom Girokonto, täglich verfügbar, mit Zinsen. Vergleichen lohnt sich.", linkText: "Zum Tagesgeld-Vergleich" },
  { id: "strom-vergleich", label: "Fixkosten", titel: "Strom- & Gasvergleich", text: "Einmal im Jahr vergleichen, Wechsel in zehn Minuten erledigt.", linkText: "Zum Stromvergleich", weitere: [{ id: "gas-vergleich", linkText: "Zum Gasvergleich" }] },
  { id: "budget-app", label: "Überblick", titel: "Budget-App", text: "Erkennt Verträge und Abos automatisch aus deinen Kontoumsätzen.", linkText: "Zur App" },
];

export default function Startseite() {
  const themen = alleThemen();
  const werkzeuge = WERKZEUGE.filter((w) => istAktiv(w.id));

  return (
    <>
      <div className="hero" id="start">
        <div className="wrap">
          <div>
            <span className="label">Spar-Challenge 2027</span>
            <h1>
              So bleibt am Monatsende endlich <span className="hl">was übrig.</span>
            </h1>
            <p className="lead">
              Mit 1 € anfangen, nach einem Jahr 1.378 € haben. Hol dir den Tracker für die
              52-Wochen-Challenge – zum Ausdrucken und Abhaken.
            </p>
            <Anmeldung />
          </div>
          <div className="vorschau">
            <img
              src="/img/tracker.jpg"
              width={911}
              height={1288}
              alt="Vorschau des Trackers: 52 Wochen mit Beträgen von 1 bis 52 Euro und Kästchen zum Abhaken"
            />
            <div className="stempel">
              Ziel nach 52 Wochen<b className="num">1.378 €</b>
            </div>
          </div>
        </div>
      </div>

      <div className="band-navy">
        <div className="wrap rechnung">
          <div><b className="num">1 €</b><span>in Woche 1</span></div>
          <span className="op" aria-hidden="true">→</span>
          <div><b className="num">52 €</b><span>in Woche 52</span></div>
          <span className="op" aria-hidden="true">→</span>
          <div><b className="num">1.378 €</b><span>nach einem Jahr</span></div>
        </div>
      </div>

      <section>
        <div className="wrap">
          <span className="label">So startest du</span>
          <h2>
            Drei Schritte, <span className="hl">ein Abend.</span>
          </h2>
          <p className="sub">
            Du brauchst kein Finanzwissen und kein dickes Gehalt. Nur einen Plan, der ohne
            Willenskraft weiterläuft.
          </p>
          <div className="schritte">
            <div className="schritt">
              <span className="nr num">01</span>
              <h3>Tracker ausdrucken</h3>
              <p>An den Kühlschrank oder neben den Schreibtisch. Jedes Kreuz ist ein kleiner Sieg.</p>
            </div>
            <div className="schritt">
              <span className="nr num">02</span>
              <h3>Eigenes Sparkonto</h3>
              <p>
                Das Challenge-Geld kommt nicht ins Sparschwein, sondern auf ein eigenes
                Tagesgeldkonto. Was getrennt liegt, gibst du nicht aus.
              </p>
            </div>
            <div className="schritt">
              <span className="nr num">03</span>
              <h3>Dauerauftrag einrichten</h3>
              <p>Jeden Montag automatisch. Du hakst nur noch ab – und siehst die Summe wachsen.</p>
            </div>
          </div>
        </div>
      </section>

      {themen.length > 0 && (
        <section id="themen" className="anschluss">
          <div className="wrap">
            <span className="label">Mehr Geld übrig</span>
            <h2>
              Fang dort an, wo es <span className="hl">am meisten bringt.</span>
            </h2>
            <p className="sub">Jedes Thema für sich in einem Abend umsetzbar.</p>
            <ul className="themen">
              {themen.map((t) => (
                <li key={t.slug}>
                  <Link href={`/${t.slug}/`}>
                    <div>
                      <h3>{t.titel}</h3>
                      <p>{t.beschreibung}</p>
                    </div>
                    <span className="pf" aria-hidden="true">→</span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        </section>
      )}

      {werkzeuge.length > 0 && (
        <section className="anschluss">
          <div className="wrap">
            <span className="label">Werkzeug</span>
            <h2>
              Was dir die Arbeit <span className="hl">abnimmt.</span>
            </h2>
            <p className="sub">
              Passend zu den Themen oben. Alles kostenlos oder mit kostenloser Grundversion.
            </p>
            <div className="tools">
              {werkzeuge.map((w) => (
                <div className="tool" key={w.id}>
                  <span className="label">{w.label}</span>
                  <h3>{w.titel}</h3>
                  <p>{w.text}</p>
                  <p className="tool-links">
                    <PartnerLink id={w.id}>{w.linkText}</PartnerLink>
                    {w.weitere?.map((x) => (
                      <PartnerLink key={x.id} id={x.id}>
                        {x.linkText}
                      </PartnerLink>
                    ))}
                  </p>
                </div>
              ))}
            </div>
            <p className="werbung">
              * Partnerlink. Wenn du darüber ein Konto eröffnest oder wechselst, erhält RESET LAB
              eine Provision. Für dich ändert sich am Preis nichts. Keine Anlageberatung.
            </p>
          </div>
        </section>
      )}

      <div className="band-navy cta">
        <div className="wrap">
          <h2>
            Woche 1 kostet dich <span className="hl">einen Euro.</span>
          </h2>
          <a className="btn btn-terra" href="#start">
            Tracker holen →
          </a>
        </div>
      </div>
    </>
  );
}

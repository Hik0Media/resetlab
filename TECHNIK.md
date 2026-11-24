# TECHNIK — RESET LAB

---

## Die Entscheidung

**Next.js mit statischem Export**, wie Hauskauf-Lotse und HS Media.
Keine Pflegeseite wie bei der Küz.

Begründung: Niemand außer Heiko (bzw. Claude Code) pflegt Inhalte. Neue
Themenseiten kommen als Markdown-Datei ins Repository, Push auf `main`,
fertig. Das ist genau der Fall, für den der statische Export da ist.
WordPress fällt weg: Updates, Plugins und Datenbank für eine Handvoll
Ratgeberseiten sind Maschinerie ohne Gegenwert.

## Hosting

netcup-Webhosting, Plesk, Abonnement roadmapforyourfuture.de
(Systembenutzer `hosting171417`). Aktuell WordPress im `httpdocs`.
Wird **abgelöst, nicht migriert**. Übernommen werden nur die Inhalte,
die in `BRIEF.md` stehen.

## Verzeichnisse

```
src/app/                   Seiten (App Router, output: 'export')
content/
  themen/*.md              Themenseiten, Frontmatter siehe unten
  links.json               ALLE Partnerlinks, sonst nirgends
public/
  fonts/                   selbst gehostet, woff2
  img/pins/                Hochformatbilder 1000x1500 je Themenseite
  api/newsletter.php       Handler, wird mit exportiert
_private/                  AUSSERHALB von httpdocs
  config.php               n8n-URL, Token
```

## Themenseiten

```markdown
---
titel: "Das 3-Konten-Modell"
beschreibung: "Gehalt rein, Fixkosten raus, Rest aufteilen."
pin: "/img/pins/3-konten-modell.webp"
links: ["c24-girokonto"]
stand: "2026-11-23"
---
```

`stand` wird auf der Seite angezeigt ("Stand: November 2026"). Bei
Finanzthemen erwartet man das, und es zwingt uns zum Nachprüfen.

## Partnerlinks — `content/links.json`

```json
{
  "c24-girokonto": {
    "name": "C24 Girokonto",
    "url": "https://a.check24.net/misc/click.php?...",
    "programm": "CHECK24",
    "geprueft": "2026-11-23"
  }
}
```

- Eine Komponente `<PartnerLink id="c24-girokonto">` rendert Link,
  Sternchen und `rel="sponsored noopener"`. Unbekannte ID = Build-Fehler.
- Kein eigener `/go/`-Weiterleiter. Amazon untersagt verschleierte
  Links, und für ein Klickzählen bräuchte es ein Protokoll, das wieder
  in die Datenschutzerklärung müsste. Klicks sieht man im Netzwerk.

## Newsletter-Strecke

```
Formular (eigenes HTML)
  -> /api/newsletter.php     Honigtopf, IP-Ratenbegrenzung, Validierung
  -> n8n  RESET – Newsletter  X-Webhook-Token, eigenes Token für RESET
  -> Brevo API               Kontakt anlegen, Double-Opt-in-Vorlage
  -> Brevo Automation        Mail-Serie "Geld-Reset"
Rückfallebene: mail() an Heiko, wenn n8n nicht antwortet.
```

n8n läuft (Docker) auf Heikos Server bei **one.com** (One.com A/S, DK).
Website liegt bei **netcup** (Plesk). Brevo: Brevo GmbH, Berlin.

**Warum Brevo und nicht nur n8n:** n8n ist ein Automatisierer, kein
Newsletter-System. Double-Opt-in-Nachweis, Abmeldelink, Bounce- und
Spam-Beschwerde-Behandlung und eine Versand-IP mit gutem Ruf müsste man
sonst selbst bauen. Brevo ist schon eingerichtet. n8n bleibt der
Eingang für alle Formulare, wie bei den anderen Projekten — damit ist
ein späterer Wechsel (z. B. zu selbst gehostetem listmonk mit SMTP-
Relay) nur eine Änderung im Workflow, nicht auf der Seite.

Neu prüfen, wenn die Liste Brevos kostenlosen Rahmen sprengt.

## Kein Cookie-Banner

- Keine Analyse-Werkzeuge. Reichweite kommt aus Pinterest Analytics,
  Klicks aus den Partner-Dashboards.
- Kein Pinterest-Tag. Bräuchte Einwilligung.
- Brevo wird erst nach dem Absenden kontaktiert, serverseitig über n8n.
  Beim Laden der Seite geht kein Request an Dritte.

## Deployment

GitHub Actions, lftp über FTPS auf netcup, Push auf `main` = live.
Repository: GitHub **Hik0Media/resetlab** (privat), Branch `main`. Nicht in der
HS-Media-Organisation; Deploy-Secrets (FTPS netcup) kommen in dieses Repo.
Workflow und Stolpersteine von `zurkuez-redesign\TECHNIK.md` übernehmen.
`_private/` wird nicht gespiegelt.

## Umleitungen (301)

| Alt | Neu |
|---|---|
| `/die-resetlab-toolbox/` | `/` |
| `/index.php/die-resetlab-toolbox/` | `/` |
| `/?p=*`, `/?page_id=*` | `/` |

Weitere alte Adressen vor der Umschaltung aus der WordPress-Datenbank
oder der Sitemap ziehen (siehe `OFFEN.md`).

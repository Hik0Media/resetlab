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
  -> Brevo Automation        Mail-Serie "Dein Spar-Jahr"
Rückfallebene: mail() an Heiko, wenn n8n nicht antwortet.
```

n8n läuft (Docker) auf Heikos Server bei **one.com** (One.com Group AB, Malmö, Schweden).
Website liegt bei **netcup** (Plesk). Brevo: Brevo GmbH, Berlin.

**Warum Brevo und nicht nur n8n:** n8n ist ein Automatisierer, kein
Newsletter-System. Double-Opt-in-Nachweis, Abmeldelink, Bounce- und
Spam-Beschwerde-Behandlung und eine Versand-IP mit gutem Ruf müsste man
sonst selbst bauen. Brevo ist schon eingerichtet. n8n bleibt der
Eingang für alle Formulare, wie bei den anderen Projekten — damit ist
ein späterer Wechsel (z. B. zu selbst gehostetem listmonk mit SMTP-
Relay) nur eine Änderung im Workflow, nicht auf der Seite.

Neu prüfen, wenn die Liste Brevos kostenlosen Rahmen sprengt.

**Deploy-Auslöser (17.12.2026):** Push auf main startet den Deploy nur, wenn sich etwas außerhalb von `studio/`, `.claude/`, `entwurf/`, `pins/` und Markdown-Dateien im Hauptordner geändert hat (`paths-ignore`). Hintergrund: Lauf #15 brach nach mehreren Deploys am selben Tag mit `mirror: Fatal error: max-retries exceeded` ab (FTP-Verbindung zu netcup). `content/*.md` liegt in einem Unterordner und löst weiterhin aus. Manuell: Actions → Deploy to netcup → Run workflow.

## Studio (`studio/`)

Arbeitsordner der Agentenkette: `recherche/`, `plan/`, `produkte/<slug>/`,
`pins/JJJJ-MM-TT/`, `texte/`, `freigabe/`, `daten/` (CSV-Exporte), `auswertung/`.
Wird nicht deployt (lftp spiegelt nur `out/`). Pin-Bilder für den
Pinterest-Massenupload liegen zusätzlich unter `public/img/pins/` und sind damit
öffentlich abrufbar. Bezahlte Produktdateien gehören nie nach `public/`.

**Pins per n8n:** Der veroeffentlicher schreibt freigegebene Pins mit Datum in
`public/pins/warteschlange.json` (öffentlich, enthält nur Pin-Texte und
Bild-Adressen). n8n-Workflow `n8n Workflows\RESET - Pins posten\` (one.com) holt
die Datei täglich um 10:00, ordnet die Pinnwand per Name zu (legt fehlende an)
und postet über die Pinterest-API v5 mit dem Credential „RESET – Pinterest“.
Trial Access: `api_basis` = `https://api-sandbox.pinterest.com/v5`, nach Standard
Access `https://api.pinterest.com/v5`. Kein Webhook, kein Secret im Projekt.
**Etsy per n8n (lesen):** Workflow `n8n Workflows\RESET - Etsy lesen\`, Webhook
`GET https://n8n.roadmapforyourfuture.de/webhook/reset/etsy?tage=30`, geschützt mit
Header `X-Studio-Token` (Credential „RESET – Studio Token“). Liefert Shop-Kennzahlen,
Bestellungen (ohne Namen/Adressen, nur Land) und aktive Artikel. Etsy-Aufrufe mit
OAuth2 (Credential „RESET – Etsy“, PKCE) plus Header `x-api-key: Keystring:SharedSecret`
aus dem Node „Einstellungen“ (n8n kann pro HTTP-Node nur ein Credential). Der
auswerter holt die Daten mit dem Token aus `_private/studio.env` (gitignored, nie
deployt).

**Etsy per n8n (Entwürfe):** Workflow `n8n Workflows\RESET - Etsy Entwürfe\`, Webhook
`POST …/webhook/reset/etsy-entwurf` (multipart, gleicher Token). Absender ist
`studio/werkzeuge/etsy_entwurf.py <slug>` (liest `etsy.md`, `--probe` prüft nur).
n8n prüft Titel/Tags/Preis, legt per `createDraftListing` einen Download-Entwurf an
(who_made i_did, when_made 2020_2026, Menge 999, Kategorie = `taxonomy_id` des
zuletzt aktiven Artikels) und lädt Bilder und PDFs hoch. Veröffentlicht wird nur
von Heiko in Etsy.

## Kein Cookie-Banner

- Keine Analyse-Werkzeuge. Reichweite kommt aus Pinterest Analytics,
  Klicks aus den Partner-Dashboards.
- Kein Pinterest-Tag. Bräuchte Einwilligung.
- Brevo wird erst nach dem Absenden kontaktiert, serverseitig über n8n.
  Beim Laden der Seite geht kein Request an Dritte.

## Deployment

GitHub Actions (`.github/workflows/deploy.yml`), lftp über FTPS auf netcup,
Push auf `main` = live. Repository: GitHub **Hik0Media/resetlab** (privat),
Branch `main`. Nicht in der HS-Media-Organisation; eigene Deploy-Secrets
`RESET_FTP_SERVER`, `RESET_FTP_USERNAME`, `RESET_FTP_PASSWORD`,
`RESET_FTP_REMOTE_DIR` (muss auf `…/httpdocs/` enden).

- Der Job läuft nur, wenn die Repository-Variable `DEPLOY_AKTIV` = `ja` ist.
  Die setzt Heiko bei der Umschaltung (README.md).
- Build mit `RECHTSTEXTE_STRENG=1`: Eine ⚠-Stelle in `content/rechtliches/`
  bricht den Deploy ab.
- Vor dem Upload: Abbruch, wenn `config*.php` oder `_private/` im Export liegt.
- `mirror --reverse` **ohne `--delete`**; `_private/`, `config*.php` und
  `.well-known/` ausgenommen.
- Server `a2fc7.netcup.net` (nicht `hosting…a2fc7.netcup.net`, Zertifikat).
- `_private/config.php` liegt **neben** `httpdocs/`; `newsletter.php` sucht
  sie unter `dirname(__DIR__, 2)/_private/`.
- Plesk: PHP 8.3+ als FPM-Anwendung, **bereitgestellt von Apache** (nicht
  nginx – sonst greifen die `.htaccess`-Regeln für `.php` nicht).
- Plesk: HTTPS-Weiterleitung in Plesk aus (macht die `.htaccess`),
  „Intelligente Verarbeitung statischer Dateien“ aus (sonst fehlen die
  Sicherheits-Header bei Dateien, die nginx direkt ausliefert).

Die Umschaltung von WordPress steht Schritt für Schritt in `README.md`.

## Umleitungen (301)

In `public/.htaccess`, Abschnitt 1 (vor HTTPS/www, absolute Ziele →
genau eine Weiterleitung). Laut `wp-sitemap.xml` (abgerufen
24.11.2026) hatte die WordPress-Seite nur `/` und `/die-resetlab-toolbox/`.

| Alt | Neu |
|---|---|
| `/die-resetlab-toolbox/` | `/` |
| `/index.php/die-resetlab-toolbox/`, `/index.php` | `/` |
| `/?p=*`, `/?page_id=*` | `/` (ohne Query) |
| `/feed/` | `/` |
| `/wp-sitemap*.xml`, `/sitemap_index.xml` | `/sitemap.xml` |

`wp-login.php`, `xmlrpc.php`, `/wp-admin/` usw. geben 404. PHP ist nur für
`/api/newsletter.php` erlaubt. `/sitemap.xml` und `/robots.txt` erzeugt Next
beim Build (`src/app/sitemap.ts`, `robots.ts`); `/danke/` und `/bestaetigt/`
fehlen dort bewusst (noindex).

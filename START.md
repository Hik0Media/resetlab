# START — die Prompts für Claude Code

Ordner in VS Code öffnen, Claude Code starten, Phase für Phase.
Nach jeder Phase committen und selbst draufschauen.

---

## Phase 0 — Gerüst

```
Lies CLAUDE.md, BRIEF.md, DESIGN.md und TECHNIK.md vollständig. Schau
dir dann entwurf/index.html an — das ist die abgenommene Gestaltung.

Lege das Next.js-Projekt mit output: 'export' an, die Verzeichnisse nach
TECHNIK.md, .gitignore (mit _private/), und config.php.beispiel ohne
echte Werte. Noch keine Inhalte.

Sag mir in drei Sätzen, was du angelegt hast und was dir widersprüchlich
vorkam.
```

## Phase 1 — Startseite und Gestaltung

```
Baue die Startseite nach entwurf/index.html (v3). Farben als Token wie in
DESIGN.md. Schrift nur Inter: woff2 aus pins/fonts/ nach public/fonts/
kopieren, nicht von Google laden. Logo: pins/img/icon.png, Tracker-Vorschau:
pins/img/tracker.jpg. Links zu Themenseiten nur für Dateien, die in
content/themen/ existieren – die 52-Wochen-Challenge gehört dazu.
Teaser je Themenkarte = Frontmatter-Feld `beschreibung`. Die Regel, die
unter 860px Links ausblendet, gilt nur für den Header, nie für den Footer.
Prüf 400px Breite.
```

## Phase 2 — Themenseiten und Partnerlinks

```
Lege content/links.json und die Komponente PartnerLink nach TECHNIK.md an.
Unbekannte Link-ID = Build-Fehler. Dann eine Vorlage für Themenseiten aus
content/themen/*.md mit Stand-Angabe und Werbehinweis im Abschnitt.
Die Texte liegen fertig in content/themen/*.md — übernehmen, nicht umschreiben.
Komponenten im Markdown: <PartnerLink id>, <Werbehinweis />, <Freebie id>.
Nur links.json-Einträge mit status "aktiv" rendern; inaktive PartnerLinks
samt Zeile weglassen. PDF freebie/ nach public/downloads/ kopieren.
```

## Phase 3 — Newsletter

```
Anmeldeformular (Startseite + jede Themenseite mit <Freebie>) und public/api/newsletter.php nach dem Muster
von Hauskauf-Lotse: Honigtopf, IP-Ratenbegrenzung, cURL an n8n mit
X-Webhook-Token aus _private/config.php, mail() als Rückfallebene,
Weiterleitung auf /danke/. Kein Brevo-iframe.
```

## Phase 4 — Rechtstexte

```
impressum/ nach § 5 DDG, datenschutz/ deckt ab: Hosting und Logs,
Newsletter mit Double-Opt-in, n8n und Brevo als Auftragsverarbeiter,
Affiliate-Links (was beim Klick passiert, bei wem). Nur behaupten, was
am Code geprüft ist. Ziel: kein Cookie-Banner.
```

## Phase 5 — Umschaltung

```
GitHub-Actions-Workflow mit lftp (FTPS), _private/ ausgenommen.
301-Umleitungen nach TECHNIK.md in die .htaccess. README mit allem, was
ich von Hand tun muss: WordPress sichern, httpdocs leeren, config.php
hochladen, Reihenfolge.
```

---

## Phase 6 — Studio (ab 26.11.2026)

```
Lies studio/BRIEFING.md und .claude/commands/tageslauf.md. Führe /tageslauf
einmal komplett aus. Erstes Ziel der Woche: 10 Spar-Challenge-Vorlagen als
PDF für Etsy (A4 + A6) mit Vorschaubildern und Etsy-Texten, dazu 7 Pins.
Schreib die Freigabeliste und warte auf Heiko.
```

## Wenn Claude Code etwas erfinden will

Dann fehlt etwas in den Dokumenten. In `OFFEN.md` eintragen und Heiko
fragen — keinen Platzhalter schreiben, der später für echt gehalten wird.

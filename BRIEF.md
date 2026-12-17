# BRIEF — RESET LAB

Neubau von roadmapforyourfuture.de. Stand: 24. November 2026
Grundlage aller Inhalte: `CONTENT-STRATEGIE.md` (Recherche vom 23.11.2026).

---

## Wer

**RESET LAB** — Geld sparen & Spar-Challenges.
Betreiber: Heiko Stricker, Einzelunternehmer – ohne „HS-Media“, getrennt vom IT-Geschäft (Impressum: `content/rechtliches/impressum.md`).
Domain: roadmapforyourfuture.de · Pinterest: @resetlabhub · Instagram: @resetlab.hub

## Was RESET LAB ist

Ein Ratgeber für junge Leute, bei denen am Ende des Geldes noch Monat übrig
ist. Einstieg über Spar-Challenges und Vorlagen, danach einfache Systeme:
eigenes Sparkonto, 3 Konten, Fixkosten einmal im Jahr prüfen, Notgroschen.

Geschäftsmodell (seit 26.11.2026): **ein Motor, drei Kassen.** Pinterest bringt
Besucher zu (1) eigenen digitalen Vorlagen im Etsy-Shop „RESET LAB“, (2) der
Website mit Gratis-Tracker, Mail-Serie und Partnerlinks (Affiliate bleibt), und
ab Frühjahr (3) Taschenbüchern über KDP. Details: `studio/BRIEFING.md`.
Die Website bleibt werbefrei bis auf gekennzeichnete Partnerlinks und den
Hinweis auf den eigenen Etsy-Shop.

## Zielgruppe

**Lena, 24–32**, erste eigene Wohnung, Konto am 20. leer. Kommt über Pinterest
(Suche "geld sparen": 89 % Frauen, 75 % zwischen 18 und 34). Will kein
Börsenwissen, sondern das Gefühl, es im Griff zu haben. Texte neutral, aber
für Lena geschrieben.

## Keine Figur

Coach Atlas ist eingestellt (23.11.2026). Die Marke spricht ("Dein RESET LAB").
Keine Personenfotos, keine KI-Personen.

## Gratis-Angebot (verbindlich)

**52-Wochen-Challenge 2027 – Tracker zum Ausdrucken**
Datei: `freebie/52-Wochen-Challenge-2027.pdf` → ausgeliefert unter
`/downloads/52-wochen-challenge-2027.pdf`. Anmeldung auf der Startseite und auf jeder Themenseite mit `<Freebie>`,
Danke-Seite `/danke/`. Das PDF ist bewusst öffentlich (statische Datei, Link
in Mail 1) – kein Schutz nötig.

Seite `/bestaetigt/` (noindex), Aufbau wie `/danke/`:
- Label „Geschafft“, H1 „Du bist dabei. Hier ist dein Tracker.“
- Button „Tracker herunterladen (PDF)“ → `/downloads/52-wochen-challenge-2027.pdf`
- Text: „Den Link bekommst du auch per Mail, falls du ihn später brauchst. In den
  nächsten drei Wochen schicke ich dir ein paar kurze Mails, damit du dranbleibst,
  danach etwa eine im Monat – abmelden kannst du dich jederzeit mit einem Klick.“
- Link „Wie die 52-Wochen-Challenge funktioniert →“ auf `/52-wochen-challenge/`.
- Absatz mit Hinweis auf das Etsy-Set (Rückwärts, Doppelt, A6-Binder) mit Link auf den
  Etsy-Artikel 4626748333 (eigener Shop, kein Affiliate-Link, `rel="noopener"`, kein Preis).

**Abgrenzung Gratis ↔ Etsy (entschieden 27.11.):** Das Freebie ist nur die
**klassische** Variante in **A4** (2 Seiten). Das Etsy-Set „52-Wochen-Challenge 2027“
enthält zusätzlich Rückwärts und Doppelt, die A6-Binder-Version (7 Seiten) und eine
Anleitung. Regel für alle künftigen Produkte: Ein Gratis-Download ist nie identisch mit
einem Etsy-Produkt, sondern immer die kleinere Grundversion; das Etsy-Produkt bietet
sichtbar mehr. Website und Mails dürfen auf das Set hinweisen, die Etsy-Beschreibung
verweist nicht auf die Website (Etsy-Regeln).

Footer: nur „© 2026 RESET LAB“ – kein Hinweis auf HS Media (strikte Trennung).
`stand` im Frontmatter = Datum der letzten inhaltlichen Prüfung, nie in der Zukunft.

Die alte Daily-Reset-Checkliste ist **kein** Freebie für den Start. Es gibt
**keine** Seite `/checkliste/`.

## Seiten (verbindlich)

| Pfad | Inhalt | Quelle | Start (10.12.) |
|---|---|---|---|
| `/` | Startseite | `entwurf/index.html` (v3) | ✅ |
| `/52-wochen-challenge/` | Themenseite 1 | `content/themen/52-wochen-challenge.md` | ✅ |
| `/spar-challenges/` | Themenseite 2 | `content/themen/spar-challenges.md` | ✅ |
| `/umschlagmethode/` | Themenseite 3 | folgt | später |
| `/fixkosten-senken/` | Themenseite 4 | folgt | später |
| `/strom-gas-preiserhoehung/` | Themenseite (Säule Energie und Verträge, Freigabe 16.12.) | `content/themen/strom-gas-preiserhoehung.md` | ✅ 17.12. |
| `/3-konten-modell/` | Themenseite 5 | folgt | später |
| `/notgroschen/` | Themenseite 6 | folgt | später |
| `/haushaltsbuch-vorlage/` | Themenseite 7 | folgt | später |
| `/danke/` | "Bestätige deine E-Mail" | – | ✅ |
| `/bestaetigt/` | nach dem Bestätigungsklick (Brevo `redirectionUrl`), noindex | Text siehe unten | Phase 4 |
| `/impressum/` | | `content/rechtliches/impressum.md` | ✅ |
| `/datenschutz/` | | `content/rechtliches/datenschutz.md` | ✅ |

Themenseiten, deren Markdown noch fehlt, werden **nicht** als Platzhalter
gebaut. Links auf der Startseite zu fehlenden Seiten bleiben ausgeblendet,
bis die Datei existiert (Build liest `content/themen/`).

Themen-Liste auf der Startseite: **alle** vorhandenen Themenseiten, auch
`/52-wochen-challenge/` (zusätzlich zum Hero). Teaser-Text je Karte ist das
Frontmatter-Feld `beschreibung` der Markdown-Datei – kein eigener Text im Code.
Reihenfolge: 52-Wochen-Challenge zuerst, dann wie in der Tabelle.

Wegfallen: `/checkliste/`, `/werkzeugkasten/`, iPad-Setup, Growth Mindset.
Die alte URL `/die-resetlab-toolbox/` leitet per 301 auf `/` weiter.

## Partnerlinks

Einzige Quelle: `content/links.json`. Nur Einträge mit `status: "aktiv"`
werden gerendert. Stand 24.11.: CHECK24 (C24, Strom, Gas, DSL, Handy) aktiv;
Tagesgeld, Budget-App, Amazon offen. CHECK24-Regeln stehen in `_regeln_check24`.

## Mail-Serie

`content/mails/dein-spar-jahr.md` (7 Mails, 21 Tage). Wird in Brevo
eingerichtet, nicht im Code.

## Ton

Warm, klar, geduzt. Kurze Sätze. Zahlen nur nachrechenbar oder mit Quelle.
Kein "broke", kein Coach-Sprech, keine Ausrufezeichen-Kaskaden. Details in
CONTENT-STRATEGIE.md, Abschnitt 3.

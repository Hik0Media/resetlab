# CLAUDE.md — RESET LAB

Projekt: Neubau von **roadmapforyourfuture.de** (Marke RESET LAB).
Ablösung der bestehenden WordPress-Installation. Eigenes Projekt von
Heiko Stricker, kein Kundenauftrag. Umsetzung nach der Vorlage aus
`zurkuez-redesign\`.

## Lies das zuerst

| Datei | Inhalt |
|---|---|
| `START.md` | Die Prompts Phase für Phase — hier fängt Heiko an |
| `BRIEF.md` | Was RESET LAB ist, Zielgruppe, Seiten, Angebote, Inhalte |
| `DESIGN.md` | Farben, Schriften, Aufbau, Gestaltungsregeln |
| `TECHNIK.md` | Architektur, Newsletter-Strecke, Links, Hosting, Deployment |
| `OFFEN.md` | Was vor dem Start geklärt werden muss |
| `CONTENT-STRATEGIE.md` | Zielgruppe, Ton, Themen, Pins, Mails — verbindlich für Inhalte |
| `content/` | Fertige Texte (themen, rechtliches, mails) und `links.json` |
| `freebie/`, `pins/` | Tracker-PDF, Pin-Grafiken, Schriften, Logo |
| `entwurf/` | Der Gestaltungsentwurf (v3) — Referenz |

Bei Widersprüchen gilt: `entwurf/` schlägt `DESIGN.md`,
`BRIEF.md` (Stand-Datum) schlägt ältere Notizen in `OFFEN.md`,
Heikos Anweisung im Gespräch schlägt alles. Findest du einen Widerspruch,
frag nach, bevor du baust.

## Was diese Seite ist

Eine **Affiliate-Seite**. Sie verdient Geld, wenn Besucher über unsere
Links ein Konto eröffnen, einen Vertrag wechseln oder ein Produkt kaufen.
Daraus folgen die wichtigsten Regeln unten.

## Grundregeln

1. **Deutsch, geduzt.** Texte, Kommentare, Commit-Nachrichten.
2. **Challenger Mindset.** Wenn etwas technisch, rechtlich oder
   wirtschaftlich nicht trägt, sag es, bevor du es baust.
3. **Nichts erfinden.** Keine Zinssätze, Prämien, Preise, Ersparnisse
   oder Erfahrungsberichte, die nicht in `BRIEF.md` stehen. Zahlen von
   Banken ändern sich wöchentlich — auf der Seite stehen keine Zinssätze
   im Fließtext, nur Verweise auf den Anbieter.
4. **Keine Heilsversprechen.** Kein "Banken aushebeln", kein "passives
   Einkommen", kein "jährlich bis zu 1.500 € sparen" ohne Beleg.
   Superlative und Ersparnisbehauptungen müssen nach § 5 UWG belegbar
   sein.
5. **Keine Anlageberatung.** Konten, Depots und Apps vergleichen und
   verlinken: ja. Konkrete Wertpapiere, ETFs oder Anlagestrategien
   empfehlen: nein.
6. **Jeder Affiliate-Link ist gekennzeichnet.** Sternchen am Link plus
   Hinweis im selben Abschnitt, nicht nur in der Fußzeile.
   `rel="sponsored noopener"`.

## Harte Grenzen

- **`_private/config.php` wird niemals committet oder deployt.** Sie
  enthält das n8n-Token. Steht in `.gitignore`, liegt außerhalb des
  Webroots.
- **Kein Tracking auf der eigenen Seite.** Kein Pinterest-Tag, kein
  Google Analytics, kein Meta-Pixel. Die Seite soll ohne Cookie-Banner
  auskommen. Affiliate-Tracking passiert beim Netzwerk nach dem Klick.
- **Keine Google Fonts von Google**, keine eingebetteten Formulare von
  Drittanbietern (kein Brevo-iframe), keine Social-Media-Einbettungen.
- **DNS-Mail-Einträge nicht anfassen.** Nur `@` und `www`.
- **Nichts aus dem Hauptjob, nichts von HS-Media-Kunden.** RESET LAB ist
  vom IT-Geschäft getrennt.

## Stack

Next.js mit statischem Export, wie Hauskauf-Lotse und HS Media.
Inhalte der Themenseiten als Markdown in `content/`. PHP nur für den
Newsletter-Handler. Begründung in `TECHNIK.md`.

## Fertig heißt

- [ ] Läuft bei 400px Breite ohne waagerechtes Scrollen
- [ ] Impressum (§ 5 DDG) und Datenschutz von jeder Seite erreichbar
- [ ] Jeder Affiliate-Link mit Sternchen, Hinweis und `rel="sponsored"`
- [ ] Kein Cookie-Banner nötig, keine Requests an Dritte beim Laden
- [ ] Newsletter mit Double-Opt-in, Handler mit `mail()`-Rückfallebene
- [ ] Jede Themenseite hat ein Pinterest-taugliches Hochformatbild (2:3)
- [ ] 301-Umleitungen von den alten WordPress-Adressen
- [ ] `config.php` nicht im Repository

## Selbstständig arbeiten (ab 24.11.2026)

Heiko will kein Hin-und-her-Kopieren mehr. Du arbeitest die Phasen in
START.md der Reihe nach ab und entscheidest selbst. Ablauf je Phase:

1. Bauen.
2. Subagent **pruefer** aufrufen.
3. Alles aus „Selbst lösbar“ beheben und erneut prüfen, bis er nichts
   mehr findet (höchstens drei Runden).
4. **Kette nachziehen:** Jede Entscheidung, die du triffst oder änderst,
   sofort in alle betroffenen Dateien eintragen (BRIEF, DESIGN, TECHNIK,
   START, OFFEN, CLAUDE.md, entwurf/). Keine Datei darf einer anderen
   widersprechen.
5. Committen und pushen (nie force).
6. Nächste Phase.

**Du entscheidest selbst** über Texte, Inhalte, Gestaltung, Formulierungen
der Rechtstexte (am Code ausgerichtet, nichts behaupten, was der Code nicht
tut), Seitenaufbau und technische Umsetzung. Heiko hat Inhalte und Texte
ausdrücklich an Claude abgegeben. Maßstab: BRIEF.md, CONTENT-STRATEGIE.md,
DESIGN.md. Bei zwei gleichwertigen Wegen den einfacheren nehmen und in
OFFEN.md eine Zeile „entschieden: …“ notieren.

**Du hältst nur an** für Dinge, die ausschließlich Heiko kann: Zugangsdaten
und Secrets, Verträge (AV), Geld, Bewerbungen bei Partnerprogrammen, Fakten
über ihn oder seine Server, Löschen auf GitHub und das erste Live-Schalten
auf die echte Domain. Diese Punkte sammelst du in OFFEN.md unter
**„## Nur Heiko“** – als Checkliste mit Ort und Klickweg – und arbeitest am
Rest weiter, statt zu warten.

**Am Ende** eine kurze Meldung: eine Zeile je fertiger Phase und
„Nur Heiko: siehe OFFEN.md“. Keine Rückfragen, die du mit den Dokumenten
selbst beantworten kannst.

## Studio und Agentenkette (ab 26.11.2026)

Neben der Website gibt es das **RESET LAB Studio** in `studio/` (Etsy-Produkte,
Pins, Texte, Auswertung). Briefing: `studio/BRIEFING.md`.

- Täglicher Lauf: `/tageslauf` (`.claude/commands/tageslauf.md`) – Kette
  trendscout → redaktion → produktbauer / pinbauer / texter → pruefer →
  auswerter, Ergebnis ist die Freigabeliste `studio/freigabe/JJJJ-MM-TT.md`.
- Veröffentlichen nur mit `/freigeben` und nur, was Heiko abgehakt hat.
- Agenten liegen in `.claude/agents/`. Start beim Hochfahren:
  `studio/start-tageslauf.cmd` (Autostart, richtet Heiko ein).
- Für die Website gelten weiter alle Regeln oben; Studio-Agenten schreiben in
  `content/` nur über den texter und nur mit Freigabe.

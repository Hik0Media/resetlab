# OFFEN — RESET LAB

Stand: 23. November 2026

---

## Sofort, unabhängig vom Umbau

### 1. Die laufende Seite hat kein Impressum und keine Datenschutzerklärung

Auf roadmapforyourfuture.de ist weder ein Impressum noch eine
Datenschutzerklärung verlinkt. Die Seite enthält Affiliate-Links und ein
Newsletter-Formular (Brevo). Das ist abmahnfähig.

→ Bis zum Umbau ein Impressum (§ 5 DDG) und eine Datenschutzerklärung
  in WordPress anlegen und in der Fußzeile verlinken. Datenschutz muss
  Brevo und das Hosting abdecken.

### 2. "Jährlich bis zu 1.500 € retten" (Versicherungs-Check)

Ersparnisbehauptung ohne Beleg → § 5 UWG. Bis zum Umbau entschärfen
oder entfernen.

---

## Vor dem Start zu klären

### Mit Heiko

- [ ] **Impressumsdaten:** Name, ladungsfähige Anschrift, E-Mail. Welche
      Anschrift, wenn der Wohnsitz ins Wohnmobil wechselt?
- [ ] **Gewerbe und Steuer:** Affiliate-Provisionen sind gewerbliche
      Einkünfte und zählen bei der Kleinunternehmergrenze mit den
      anderen Gewerben zusammen. Deckt die bestehende Gewerbeanmeldung
      "Vermittlung / Online-Marketing" ab? Mit Steuerberater klären.
- [ ] **Domain vs. Marke:** RESET LAB läuft unter roadmapforyourfuture.de.
      Bleibt das, oder eigene Domain? Muss vor dem Start feststehen,
      weil Pinterest die Domain bestätigt und alle Pins dorthin zeigen.
- [x] **Haupt-Freebie:** `freebie/52-Wochen-Challenge-2027.pdf` (neu, erzeugt mit `gen_tracker.py`). Daily Reset wird Zweit-Freebie.
- [ ] **Brevo:** AV-Vertrag (Auftragsverarbeitung) abgeschlossen?
      Double-Opt-in-Vorlage vorhanden?
- [ ] **Root-CLAUDE.md** um RESET LAB als drittes Projekt ergänzen.

### Partnerprogramme

- [ ] Awin: als Publisher registrieren (Website roadmapforyourfuture.de)
- [ ] financeAds: als Publisher registrieren
- [ ] Finanzguru oder andere Budget-App über Awin beantragen
- [ ] Tagesgeld-Programme beantragen
- [ ] CHECK24: Links für Strom, Gas, DSL, Handy, Versicherungen erzeugen

### Technisch

- [ ] n8n: Workflow `RESET – Newsletter`, eigenes Token
- [ ] Brevo-API-Schlüssel als Credential in n8n (nur dort)
- [x] Schrift: nur **Inter** (400/600/700/800), woff2 liegen in `pins/fonts/` – nach `public/fonts/` kopieren
- [ ] GitHub-Repository `resetlab-web` (persönliches Konto oder
      Organisation? RESET LAB ist kein Kundenprojekt)
- [ ] Alte WordPress-Adressen für die 301-Tabelle sammeln (`/die-resetlab-toolbox/` → `/`)

### Pinterest

- [ ] Boards umbauen: "Technik die du benötigst!", "Sport und Freizeit",
      "You know it?", "Upgrade dein Leben: Die Tool-Box" auflösen;
      neu: 3-Konten-Modell, Fixkosten senken, Haushaltsbuch,
      Notgroschen (Boards laut CONTENT-STRATEGIE.md, Abschnitt 10)
- [ ] Domain in Pinterest bestätigen
- [ ] API-Zugang für n8n beantragen (Standard Access)

---

## Bewusst nicht gebaut

- **Kommentare.** Moderationsaufwand, Spam, Haftung.
- **Eigene Produkte, Coaching.** Erst wenn die Affiliate-Strecke trägt.
- **Zinsrechner mit Live-Zinsen.** Zinsen ändern sich laufend, falsche
  Zahlen sind schlimmer als keine.
- **Pinterest-Tag / Analytics.** Siehe TECHNIK.md, kein Cookie-Banner.

---

## Aus dem bestehenden Material (E:\Content SM\Resetlab)

- [x] **Coach Atlas eingestellt** (23.11.2026). War: KI-Figur. Auf der Seite klar als Figur
      bzw. Markenstimme führen. Aussagen wie "nutze ich selbst täglich"
      nur, wenn sie für Heiko stimmen — sonst irreführend (§ 5 UWG).
      Pinterest kennzeichnet KI-Bilder ohnehin.
- [ ] **Zielgruppe:** Markendokument sagt "männlich, 25–45".
      Pinterest-Publikum ist überwiegend weiblich. Texte so schreiben,
      dass beide sich angesprochen fühlen — oder bewusst entscheiden.
- [ ] **Vorlage 05_stat:** "12.500 € pro Jahr … Quelle: Konsumstudie
      DACH 2025" — Quelle nicht auffindbar belegt. Nicht verwenden,
      bis die Studie vorliegt.
- [ ] **`n8n workflows/notion_token.txt`** liegt als Klartext im
      Content-Ordner. Token in n8n-Credentials verschieben, Datei
      löschen, Token in Notion neu erzeugen.
- [ ] Logo als SVG (Kopf + Wortmarke)
- [x] ~~Freebie Daily Reset verkleinern~~ — entfällt, Freebie ist der 52-Wochen-Tracker (siehe BRIEF.md)
- [ ] (alt) `Freebie - DAILY RESET.pdf` (39 MB) für den Mailversand
      verkleinern; `5_Min_Resetlab_Free.pdf` — welches ist aktuell?

---

## Stand 24.11.2026

- [x] Impressum: `content/rechtliches/impressum.md` (Anschrift wie hsmedia-services.de)
- [ ] Postfach **kontakt@roadmapforyourfuture.de** in Plesk anlegen (steht im Impressum)
- [ ] Datenschutzerklärung schreiben (Phase 4)
- [ ] Awin/financeAds: Programme beantragen (1822direkt, DKB, Finanzguru), Links in `content/links.json`
- [ ] Nebenbefund: Impressum auf hsmedia-services.de nennt noch "§ 5 TMG" und "§ 55 RStV" — beide abgelöst (DDG bzw. § 18 MStV). Bei Gelegenheit anpassen.
- [x] Mail-Serie: `content/mails/dein-spar-jahr.md` (7 Mails) – in Brevo als Automation einrichten
- [x] Datenschutz-Entwurf: `content/rechtliches/datenschutz.md` – ⚠-Stellen klären:
      AV-Vertrag netcup + Brevo, Log-Aufbewahrung (Plesk), Hoster des n8n-Servers, LDI-NRW-Anschrift
- [ ] PDF unter `/downloads/52-wochen-challenge-2027.pdf` ausliefern (Link in Mail 1)

## Stand 24.11.2026 (Phase 1)

- [x] **Widerspruch Partnerlinks:** ERLEDIGT 24.11. – links.json neu (6 aktiv inkl. `_regeln_check24`). BRIEF.md sagt "CHECK24 (C24, Strom, Gas,
      DSL, Handy) aktiv" und verweist auf `_regeln_check24` in `links.json`.
      In `content/links.json` ist nur `c24-girokonto` aktiv, `strom-vergleich`
      steht auf "offen" ohne URL, `_regeln_check24` fehlt. Folge: Der
      Werkzeug-Abschnitt der Startseite bleibt ausgeblendet, bis ein Link
      aus Tagesgeld/Strom/Budget-App aktiv ist.
- [x] Footer-Navigation: 860px-Regel nur noch für den Header (Code + entwurf/index.html).
- [x] Themen-Liste: 52-Wochen-Challenge gehört rein, Teaser = Frontmatter `beschreibung` (BRIEF/START ergänzt).

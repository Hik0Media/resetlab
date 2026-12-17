# OFFEN — RESET LAB

Stand: 27. November 2026

---

## Nur Heiko

- [x] **Etsy-Einstellungen** (26.11. eingerichtet, Urlaubsmodus bis erste Artikel; offen nur USt-IdNr.-Klärung): Checkliste `studio/etsy/einstellungen-checkliste.md` abarbeiten (u. a. alten Produktionspartner löschen, USt-IdNr. NICHT bei Etsy hinterlegen bis Finanzamt-Klärung).
- [x] **Etsy-Shop ResetLabDE** (Alt-Shop umbenannt 26.11.) fertig einrichten: Shop-Info, Profil,
      Logo, Banner aus `studio/etsy/` hochladen; Verkäuferprofil
      gewerblich, Impressum wie Website, Kleinunternehmer § 19 UStG, AGB/Widerruf
      für digitale Downloads hinterlegen. Shop-Name vorher auf Verfügbarkeit prüfen.
- [ ] **Autostart:** Verknüpfung zu `studio\start-tageslauf.cmd` in den Autostart-Ordner
      (Win+R → `shell:startup`).
- [ ] **Exporte für den auswerter:** einmal pro Woche Pinterest Analytics (CSV) nach
      `studio/daten/` legen – Etsy holt der auswerter seit 27.11. selbst.
- [ ] **API-Zugänge Pinterest und Etsy** – Schritt für Schritt siehe Abschnitt
      „### API-Zugänge (Pinterest, Etsy)“ direkt unten. Danach veröffentlicht die
      Kette ohne Handarbeit.
- [x] **Fixkosten-Check 2027 veröffentlichen** (erledigt 17.12., laut Etsy-Abruf „active“; ID nach „artikel“ verschoben, Etsy-Link auf `/strom-gas-preiserhoehung/` gesetzt, Pins beim pinbauer) (listing_id 4642400501):
      https://www.etsy.com/your/shops/me/listing-editor/edit/4642400501 → Umlaute in Titel/Tags/
      Beschreibung prüfen (ü, ö), Kategorie, 7 Bilder, 2 PDFs, Preis 3,90 € → **Veröffentlichen**
      (Einstellgebühr). Dann Bescheid geben → Claude verschiebt die ID in `studio/etsy/artikel.json`
      nach „artikel“, setzt den Etsy-Link auf `/strom-gas-preiserhoehung/` und baut die Pins.
- [ ] **Optional: Actions-Lauf zu cc32a49 ansehen** (GitHub → Hik0Media/resetlab → Actions → „Deploy to netcup“).
      Die Seite war erst nach dem zweiten Push (6d6f13c) live – war der erste Lauf rot, steht dort der Grund.
- [ ] **Zurückgehaltene Änderungen entscheiden:** Etsy-Hinweis auf `/bestaetigt/`
      (`src/app/bestaetigt/page.tsx`) und PS in Mail 3 (`content/mails/dein-spar-jahr.md`) liegen
      seit 27.11. unkommittet im Arbeitsverzeichnis, ohne Freigabe – dreimal (08., 15., 17.12.) nicht
      mit veröffentlicht. In eine Freigabeliste aufnehmen (Etsy-Link 4626748333 ist live) oder verwerfen.

### API-Zugänge (Pinterest, Etsy)

Grundregel: **App-ID, App-Secret, Keystring, Shared Secret und Tokens kommen nur
in n8n unter Credentials.** Nicht ins Projekt, nicht in den Chat, nicht in
GitHub, nicht in `config.php`. Claude baut die Workflows und braucht nur den
**Namen** des Credentials.

**Pinterest**

- [x] 1. App beantragt (27.11.): developers.pinterest.com → Meine Apps → App verknüpfen,
      Name „RESET LAB Studio“, persönlicher API-Zugang, Anwendungsfälle „Erstellung und
      Planung von Pins“ + „Berichte“, Zielgruppe Content-Creators, liest Daten „Ja, meine“.
- [ ] 2. Auf die Mail „Trial Access genehmigt“ warten (meist 1–3 Tage). Claude Bescheid geben.
- [ ] 3. developers.pinterest.com → Meine Apps → RESET LAB Studio öffnen. Dort stehen
      **App-ID** und **App-Secret** (Secret über „Anzeigen“).
- [ ] 4. In derselben App unter **Redirect-URIs** die Rückruf-Adresse aus n8n eintragen
      (steht in Schritt 5 im Credential-Fenster als „OAuth Redirect URL“, Form
      `https://<deine-n8n-Adresse>/rest/oauth2-credential/callback`) → Speichern.
- [ ] 5. n8n → links **Credentials** → **Add credential** → **OAuth2 API** →
      Name **„RESET – Pinterest“**:
      - Grant Type: Authorization Code
      - Authorization URL: `https://www.pinterest.com/oauth/`
      - Access Token URL: `https://api.pinterest.com/v5/oauth/token`
      - Client ID: App-ID · Client Secret: App-Secret
      - Scope: `boards:read,pins:read,pins:write,user_accounts:read`
      - Authentication: Header
      → **Connect my account** → mit resetlab.hub anmelden → „Zulassen“ → Speichern.
- [ ] 6. Workflow importieren: n8n → oben rechts **⋯ → Import from File** →
      `E:\KI Business Zentrale\n8n Workflows\RESET - Pins posten\RESET - Pins posten.json`.
      In den drei Nodes „Pinnwände laden“, „Pinnwand anlegen“, „Pin anlegen“ jeweils
      Credential **RESET – Pinterest** auswählen → Speichern. Noch **nicht** aktivieren.
      Claude Bescheid geben → Claude legt einen Test-Pin in die Warteschlange und
      schreibt das Drehbuch für das Demo-Video.
- [ ] 7. Video nach Drehbuch aufnehmen (Bildschirm, ca. 1 Min.) und unter Meine Apps →
      RESET LAB Studio → **Upgrade / Standard Access beantragen** hochladen.
      Erst danach sind Pins öffentlich, bis dahin weiter CSV-Massenupload.
- [ ] 8. Nach Standard Access: im Workflow Node **Einstellungen** → `api_basis` auf
      `https://api.pinterest.com/v5` ändern → Workflow oben rechts **Active** einschalten.
      Dann hier abhaken: **Pins per API aktiv** (ab dann keine CSV mehr nötig).

**Etsy** (Seller App am 27.11. freigegeben – alles eingerichtet und getestet)

- [x] 1.–5. Seller App „RESET LAB Studio“, Callback-URL, Credential **„RESET – Etsy“**
      (OAuth2, PKCE, Authentication Body) – 27.11. Das Header-Credential „RESET – Etsy Key“
      wird nicht gebraucht (n8n erlaubt pro HTTP-Node nur ein Credential) und darf gelöscht
      werden; `Keystring:SharedSecret` steht stattdessen im Node „Einstellungen“ der Workflows.
- [x] 6. Workflow **„RESET - Etsy lesen“** aktiv (Credential „RESET – Studio Token“, Token in
      `_private/studio.env`). Der auswerter holt Etsy-Zahlen selbst, kein CSV-Export mehr.
- [x] 7. Workflow **„RESET - Etsy Entwürfe“** aktiv. `python studio\werkzeuge\etsy_entwurf.py <slug>`
      legt einen Entwurf an (`--probe` prüft nur). Titel ohne €-Zeichen.
      27.11.: alle 5 Produkte live, IDs in `studio/etsy/artikel.json`, Pins auf Artikel-Links.
- [ ] **Shared Secret erneuern:** Am 27.11. war der volle Wert `Keystring:SharedSecret` auf einem
      Screenshot im Chat zu sehen. etsy.com/developers/your-apps → App → falls angeboten
      Shared Secret neu erzeugen → neuen Wert in **beiden** Workflows im Node „Einstellungen“
      eintragen (RESET - Etsy lesen, RESET - Etsy Entwürfe).
- [x] **Python** installiert (27.11., winget).

Alles, was ausschließlich du tun kannst. Gesammelt aus den Abschnitten
unten – dort steht der Hintergrund. Reihenfolge = sinnvolle Abarbeitung.

### Vor dem Live-Schalten

- [x] **AV-Vertrag netcup** – netcup-CCP → Stammdaten → „Vertrag zur
      Auftragsverarbeitung“ abschließen, PDF ablegen. Danach in
      `content/rechtliches/datenschutz.md` Abschnitt 3 das ⚠ streichen.
- [x] **AV-Vertrag Brevo** – Brevo → Konto (oben rechts) → Einstellungen →
      Sicherheit/Rechtliches → DPA herunterladen, ablegen. Dazu entscheiden:
      Öffnungs-/Klickmessung an lassen (dann bleibt der Satz) oder in Brevo aus
      (dann Satz in Abschnitt 4 „Versanddienstleister Brevo“ kürzen). ⚠ streichen.
- [x] **one.com** – Kundenkonto oder Rechnung: Anschrift von One.com A/S und
      Rechenzentrumsstandort des gebuchten Servers; DPA als PDF ablegen.
      In datenschutz.md Abschnitt 4 eintragen, ⚠ streichen.
- [x] **Log-Aufbewahrung** – Plesk → Websites & Domains →
      roadmapforyourfuture.de → Protokolle → Protokollrotation → 7 Tage.
      In datenschutz.md Abschnitt 3 „nach 7 Tagen“ eintragen, ⚠ streichen.
      (Solange ⚠ übrig sind, bricht der Deploy-Build ab – gewollt.)
- [X] **Postfach** `kontakt@roadmapforyourfuture.de` – Plesk → Mail →
      E-Mail-Adresse erstellen. Steht im Impressum und in der Datenschutzerklärung.
- [x] **Brevo vorbereiten** – Kontakte → Listen → „Liste anlegen“:
      „RESET LAB – Tracker 2027“ (ID notieren). Kampagnen → Vorlagen →
      Double-Opt-in-Vorlage anlegen (ID notieren). Absender, Domains & IPs →
      Absender → `kontakt@roadmapforyourfuture.de` hinzufügen, Code aus dem
      Postfach bestätigen. **Keine** Domain-Authentifizierung in Brevo ohne
      bewusste Entscheidung – die verlangt DKIM/`_dmarc`-Einträge, und
      DNS-Mail-Einträge sind laut harter Regel tabu.
- [x] **Laufende WordPress-Seite bis zur Umschaltung** – hat kein Impressum/keine
      Datenschutzerklärung und die „1.500 €“-Aussage (siehe „Sofort, unabhängig vom
      Umbau“ unten). Erledigt sich mit der Umschaltung; zieht sie sich, in WordPress
      Impressum + Datenschutz verlinken und die Aussage entfernen.
- [x] **Name im Impressum:** entschieden 24.11. – nur „Heiko Stricker“ (Einzelunternehmer,
      Firmenbezeichnung freiwillig; passt zur Trennung von HS Media und zur Datenschutzerklärung).
- [x] **Gewerbe NEU angemeldet 24.11.2026** (Beginn 01.12.2026, IT + Immobilienkauf-Beratung + Online-Werbung) (altes Gewerbe „HS-Datentechnik“ zum 30.11.2025 abgemeldet):
      Wirtschafts-Service-Portal.NRW → Gewerbeanmeldung Troisdorf, Beginn 01.12.2026, Nebenerwerb.
      EIN Gewerbe für alles: IT-Dienstleistungen (HS Media), Beratung beim Immobilienkauf
      (Hauskauf-Lotse), Internetseiten mit Online-Werbung/Affiliate-Links (RESET LAB) –
      NICHT „Vermittlung von Versicherungen/Finanzprodukten/Darlehen“ (erlaubnispflichtig, §§ 34c/d/f GewO).
- [x] **Finanzamt (ELSTER):** Fragebogen versendet 24.11.2026 (Kleinunternehmer). Steuernummer erhalten (Brief 03.12.2026, Kleinunternehmer bestätigt); USt-IdNr. DE349928954 laut VIES am 10.12.2026 gültig, bleibt im Impressum. War: nach der Anmeldung „Fragebogen zur steuerlichen Erfassung – Einzelunternehmen“,
      Kleinunternehmer § 19 UStG ankreuzen. USt-IdNr. im Impressum danach prüfen/aktualisieren.
- [x] **Partnerkonten:** bei CHECK24, Awin, financeAds Steuerstatus „Kleinunternehmer § 19 UStG“
      hinterlegen (Gutschriften ohne USt).
- [x] **n8n** – `n8n Workflows\RESET - Newsletter\RESET - Newsletter.json`
      importieren; Credential „RESET – Webhook-Token“ (Header Auth, Name exakt
      `X-Webhook-Token`, eigenes Token) und „RESET – Brevo“ anlegen und in
      beiden Nodes auswählen; `liste_id`/`vorlage_id` eintragen; Tag `RESET`;
      Workflow-Einstellungen prüfen: „Save successful/failed executions“ =
      *Do not save* (so steht es in der Vorlage und in der Datenschutzerklärung).
      Aktivieren.
- [x] **config.php** – aus `_private/config.php.beispiel` mit echten Werten
      auf dem Server anlegen, **neben** `httpdocs/` (README.md, Schritt 4).

### Live-Schalten (README.md, Schritte 2–8)

- [x] WordPress sichern (Plesk → Backup-Manager → Vollständig), herunterladen.
- [x] FTP-Pfad mit FileZilla ermitteln (`a2fc7.netcup.net`).
- [x] Plesk-Einstellungen: PHP 8.3 als FPM-Anwendung, bereitgestellt von Apache; HTTPS-Weiterleitung in Plesk aus,
      „Intelligente Verarbeitung statischer Dateien“ aus.
- [x] GitHub → Hik0Media/resetlab → Settings → Secrets and variables →
      Actions: Secrets `RESET_FTP_SERVER`, `RESET_FTP_USERNAME`,
      `RESET_FTP_PASSWORD`, `RESET_FTP_REMOTE_DIR`.
- [x] `httpdocs/` leeren (außer `.well-known/`), Variable `DEPLOY_AKTIV` = `ja`,
      Actions → „Deploy to netcup“ → Run workflow.
- [x] Prüfliste README.md, Schritt 8 (inkl. Newsletter-Test und Rückfall-Test).

### Nach dem Start / unabhängig

- [ ] Partnerprogramme beantragen: Awin/financeAds (1822direkt, DKB,
      Finanzguru, Tagesgeld). Freigegebene Links an Claude geben → links.json.
- [ ] Pinterest: Domain bestätigen (Pinterest → Einstellungen → Konto
      beanspruchen → Website; Meta-Tag oder HTML-Datei an Claude geben),
      Boards umbauen. API-Zugang: siehe „### API-Zugänge (Pinterest, Etsy)“ oben.
- [ ] Brevo: Mail-Serie `content/mails/dein-spar-jahr.md` als Automation anlegen.
      (Stand 27.11.: Mail 3 hat ein PS mit Link auf das Etsy-Set – falls schon angelegt, dort ergänzen.)
- [ ] GitHub: altes Repo `hsmedia-services/Resetlab` löschen
      (Settings → Danger Zone → Delete this repository).
- [ ] `E:\Content SM\Resetlab\n8n workflows\notion_token.txt`: Token in Notion
      neu erzeugen, in n8n-Credentials ablegen, Datei löschen.
- [x] Gewerbe und Steuer: siehe „Gewerbeamt“/„Finanzamt“ oben.
- [ ] Nebenbefund hsmedia-services.de: Impressum nennt noch „§ 5 TMG“/„§ 55 RStV“.
- [ ] Nach ein paar Wochen ohne Probleme: WordPress-Datenbank in Plesk löschen.

### Entschieden (Claude, 24.11.)

- entschieden (14.12., mit Heiko): Nische „Sparen im Alltag“ (Vorlagen + Alltags-Spartipps inkl. Reisen), kein zweites Pinterest-Konto, kein Werbebanner-Modell, Messpunkt 15.03.2027 (studio/BRIEFING.md).

- entschieden (27.11.): Freebie = 52 Wochen klassisch A4; Etsy-Set = 3 Varianten + A6 + Anleitung. Hinweis aufs Set auf /bestaetigt/ und in Mail 3 (BRIEF.md, Abgrenzung Gratis ↔ Etsy).

- entschieden: Deploy läuft nur mit Repository-Variable `DEPLOY_AKTIV` = `ja` –
  so kann kein Push vor der Umschaltung versehentlich live gehen.
- entschieden: Deploy ohne `--delete` (wie Hauskauf-Lotse) – auf dem Server wird nie gelöscht.
- entschieden: `/sitemap.xml` und `/robots.txt` werden mitgebaut; alte WP-Sitemaps leiten dorthin.
- entschieden: Verantwortlicher in der Datenschutzerklärung = „Heiko Stricker“
  (natürliche Person), Firmenname nur im Impressum.
- entschieden: Rate-Limit ohne Token in config.php wird übersprungen, statt mit
  öffentlichem Schlüssel zu rechnen.
- entschieden: n8n-Vorlage speichert keine Ausführungen (E-Mail-Adressen nicht im Protokoll).
- entschieden: Einwilligungstext am Formular nennt Häufigkeit und Partnerempfehlungen
  (wie Datenschutz Abschnitt 4 und Mail 7).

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

- [x] **Impressumsdaten:** erledigt 24.11. (content/rechtliches/impressum.md). Name, ladungsfähige Anschrift, E-Mail. Welche
      Anschrift, wenn der Wohnsitz ins Wohnmobil wechselt?
- [x] **Gewerbe und Steuer:** (siehe Nur Heiko) Affiliate-Provisionen sind gewerbliche
      Einkünfte und zählen bei der Kleinunternehmergrenze mit den
      anderen Gewerben zusammen. Deckt die bestehende Gewerbeanmeldung
      "Vermittlung / Online-Marketing" ab? Mit Steuerberater klären.
- [x] **Domain vs. Marke:** entschieden – bleibt roadmapforyourfuture.de. RESET LAB läuft unter roadmapforyourfuture.de.
      Bleibt das, oder eigene Domain? Muss vor dem Start feststehen,
      weil Pinterest die Domain bestätigt und alle Pins dorthin zeigen.
- [x] **Haupt-Freebie:** `freebie/52-Wochen-Challenge-2027.pdf` (neu, erzeugt mit `gen_tracker.py`). Daily Reset wird Zweit-Freebie.
- [ ] **Brevo:** (AV-Vertrag siehe Sammelpunkt unten) (Auftragsverarbeitung) abgeschlossen?
      Double-Opt-in-Vorlage vorhanden?
- [x] **Root-CLAUDE.md** um RESET LAB als drittes Projekt ergänzen.

### Partnerprogramme

- [x] Awin: als Publisher registriert (Website roadmapforyourfuture.de)
- [x] financeAds: als Publisher registriert
- [ ] Finanzguru oder andere Budget-App über Awin beantragen
- [ ] Tagesgeld-Programme beantragen
- [x] CHECK24: Links für Strom, Ökostrom, Gas, DSL, Handy in links.json (Versicherungen später)

### Technisch

- [ ] n8n: Workflow `RESET – Newsletter`, eigenes Token
- [ ] Brevo-API-Schlüssel als Credential in n8n (nur dort)
- [x] Schrift: nur **Inter** (400/600/700/800), woff2 liegen in `pins/fonts/` – nach `public/fonts/` kopieren
- [x] GitHub-Repository: entschieden **Hik0Media/resetlab** (privat), nicht hsmedia-services. Remote umstellen und pushen.
- [x] erledigt 24.11. (wp-sitemap.xml: nur / und /die-resetlab-toolbox/, siehe .htaccess) – Alte WordPress-Adressen für die 301-Tabelle sammeln (`/die-resetlab-toolbox/` → `/`)

### Pinterest

- [ ] Boards umbauen: "Technik die du benötigst!", "Sport und Freizeit",
      "You know it?", "Upgrade dein Leben: Die Tool-Box" auflösen;
      neu: 3-Konten-Modell, Fixkosten senken, Haushaltsbuch,
      Notgroschen (Boards laut CONTENT-STRATEGIE.md, Abschnitt 10)
- [ ] Domain in Pinterest bestätigen
- [ ] API-Zugang: siehe „### API-Zugänge (Pinterest, Etsy)“ unter „Nur Heiko“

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
- [x] **Zielgruppe:** entschieden – „Lena, 24–32“ (BRIEF.md). Alt: Markendokument sagt "männlich, 25–45".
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
- [x] entfällt (Daily Reset = Zweit-Freebie, später) – (alt) `Freebie - DAILY RESET.pdf` (39 MB) für den Mailversand
      verkleinern; `5_Min_Resetlab_Free.pdf` — welches ist aktuell?

---

## Stand 24.11.2026

- [x] Impressum: `content/rechtliches/impressum.md` (Anschrift wie hsmedia-services.de)
- [ ] Postfach **kontakt@roadmapforyourfuture.de** in Plesk anlegen (steht im Impressum)
- [x] Datenschutzerklärung geschrieben (content/rechtliches/datenschutz.md), ⚠-Stellen siehe unten
- [ ] Awin/financeAds: Programme beantragen (1822direkt, DKB, Finanzguru), Links in `content/links.json`
- [ ] Nebenbefund: Impressum auf hsmedia-services.de nennt noch "§ 5 TMG" und "§ 55 RStV" — beide abgelöst (DDG bzw. § 18 MStV). Bei Gelegenheit anpassen.
- [x] Mail-Serie: `content/mails/dein-spar-jahr.md` (7 Mails) – in Brevo als Automation einrichten
- [x] Datenschutz-Entwurf: Hoster n8n und LDI erledigt; AV netcup/Brevo/one.com und Log-Dauer → **Nur Heiko**. Ursprünglich: ⚠-Stellen klären:
      AV-Vertrag netcup + Brevo, Log-Aufbewahrung (Plesk), Hoster des n8n-Servers, LDI-NRW-Anschrift
- [x] PDF liegt in public/downloads/ – unter `/downloads/52-wochen-challenge-2027.pdf` ausliefern (Link in Mail 1)

## Stand 24.11.2026 (Phase 1)

- [x] **Widerspruch Partnerlinks:** ERLEDIGT 24.11. – links.json neu (6 aktiv inkl. `_regeln_check24`). BRIEF.md sagt "CHECK24 (C24, Strom, Gas,
      DSL, Handy) aktiv" und verweist auf `_regeln_check24` in `links.json`.
      In `content/links.json` ist nur `c24-girokonto` aktiv, `strom-vergleich`
      steht auf "offen" ohne URL, `_regeln_check24` fehlt. Folge: Der
      Werkzeug-Abschnitt der Startseite bleibt ausgeblendet, bis ein Link
      aus Tagesgeld/Strom/Budget-App aktiv ist.
- [x] Footer-Navigation: 860px-Regel nur noch für den Header (Code + entwurf/index.html).
- [x] Themen-Liste: 52-Wochen-Challenge gehört rein, Teaser = Frontmatter `beschreibung` (BRIEF/START ergänzt).
- [x] Hoster n8n = one.com → in datenschutz.md und TECHNIK.md eingetragen.
- [ ] AV-Verträge: netcup (im CCP abschließen), Brevo (im Konto prüfen/herunterladen), one.com (DPA gilt laut one.com für EU-Kunden mit dem Hauptvertrag – als PDF ablegen).
- [ ] Plesk: Protokollrotation der Domain auf 7 Tage stellen, dann ⚠ in datenschutz.md durch „7 Tage“ ersetzen.
- [x] Phase 2 Rückfragen (24.11.): stand → 2026-11-24, Formular auf allen Themenseiten mit <Freebie>, Werbehinweis allgemein (auch Mail-Serie angepasst), PDF bewusst öffentlich, Footer ohne „Made by HS Media“.
- [x] erledigt 24.11.: Rewrite in `public/.htaccess` (Datei liegt als `__next.$d$slug/__PAGE__.txt`), in Apache getestet → 200. – Vor Go-live auf dem Server prüfen: Next-Prefetch-Dateien `__next.$d$slug.__PAGE__.txt` lieferten in der lokalen Vorschau 404 (Konsole), Seiten selbst ok.

## Stand 24.11.2026 (Phase 3 – Newsletter)

Handler `public/api/newsletter.php` ist fertig und in PHP 8.3 (Docker) getestet:
Erfolg → 303 auf `/danke/`, Honigtopf → still `/danke/`, ungültige Adresse → 400,
6. Anmeldung pro IP und Stunde → 429, n8n weg → `mail()` an `fallback_mail` → `/danke/`,
n8n weg **und** `mail()` scheitert → 502-Fehlerseite, `config.php` fehlt → 503.

### Was Heiko in n8n anlegen muss – Workflow `RESET – Newsletter`

- [ ] **Tag** `RESET`. Eigenes Token, nur für RESET LAB (nicht das HKL-Token).
- [ ] **Credential „RESET – Webhook-Token“** (Typ *Header Auth*):
      Name `X-Webhook-Token`, Wert = langes Zufallstoken (z. B. `openssl rand -hex 32`).
- [ ] **Credential „RESET – Brevo“**: Brevo-API-Schlüssel, nur hier, nirgends sonst.
- [ ] **Node 1 – Webhook:** Methode `POST`, Pfad mit Kundenkürzel, z. B. `reset/newsletter`,
      Authentication = *Header Auth* mit dem Credential oben.
      *Respond* = **„When Last Node Finishes“** – wichtig: Nur so bekommt der PHP-Handler
      einen Fehler zurück, wenn Brevo scheitert, und greift auf `mail()` zurück.
- [ ] Eingehende Daten (JSON):
      `email`, `freebie` (`52-wochen-tracker-2027`), `quelle` (z. B. `/spar-challenges/`),
      `angemeldet_am` (ISO-8601, Europe/Berlin). Keine IP-Adresse.
- [ ] **Node 2 – HTTP Request an Brevo** (Double-Opt-in):
      `POST https://api.brevo.com/v3/contacts/doubleOptinConfirmation`, Header `api-key` aus dem Credential, Body:
      `email`, `includeListIds` = [ID der Liste „RESET LAB – Tracker 2027“],
      `templateId` = ID der DOI-Vorlage, `redirectionUrl` = Seite nach dem Bestätigungsklick (siehe Frage unten),
      `attributes` optional `QUELLE` = `quelle` (Attribut vorher in Brevo anlegen).
- [ ] Production-URL des Webhooks + Token in `_private/config.php` auf dem Server eintragen
      (Vorlage `_private/config.php.beispiel`), dazu `fallback_mail` und `fallback_from`
      (Absender muss zur Domain passen, z. B. `kontakt@roadmapforyourfuture.de`).
- [x] Vorlage zum Importieren liegt bereit: `n8n Workflows/RESET - Newsletter/RESET - Newsletter.json` (Liste-ID und Vorlagen-ID eintragen). Nach Änderungen wieder als JSON nach `E:\KI Business Zentrale\n8n Workflows\` exportieren.
- [ ] Test: einmal anmelden → DOI-Mail kommt; einmal mit falschem Token in der config → Rückfall-Mail kommt.

### Fragen / Folgen für Phase 4

- [x] **`redirectionUrl` nach der Bestätigung:** ENTSCHIEDEN 24.11. → `https://roadmapforyourfuture.de/bestaetigt/` (Text in BRIEF.md). Eine Seite „Bestätigt – dein Tracker kommt gleich“
      gibt es laut BRIEF nicht. Vorschlag: auf `/52-wochen-challenge/` leiten, oder eine Seite
      `/bestaetigt/` ergänzen (dann BRIEF anpassen).
- [x] **datenschutz.md, Abschnitt Newsletter:** ERLEDIGT 24.11. Dort stand, dass die IP-Adresse bei der Anmeldung
      gespeichert wird. Der Handler gibt **keine** IP an n8n/Brevo weiter; Brevo protokolliert die IP
      beim **Bestätigungsklick**. Satz in Phase 4 entsprechend am Code ausrichten.
- [x] **datenschutz.md ergänzen:** ERLEDIGT 24.11. (Abschnitt „Schutz vor Missbrauch“). Rate-Limit speichert eine Stunde lang einen HMAC der IP-Adresse
      (keine Klartext-IP) im Temp-Ordner des Servers; Fehlerlog enthält weder E-Mail noch IP.
- [x] entschieden 24.11.: /danke/ sagt jetzt „In der Regel … in wenigen Minuten“; Rückfall ist selten. – Rückfall-Fall: Die DOI-Mail kommt erst, wenn Heiko die Adresse von Hand in Brevo einträgt.
      Die Danke-Seite sagt „Wir haben dir gerade eine Mail geschickt“ – stimmt dann nur verzögert.
- [ ] GitHub: altes Repo `hsmedia-services/Resetlab` löschen (Heiko, von Hand).

## Stand 24.11.2026 (Phase 4 – Rechtstexte, Abgleich Code)

Gebaut: `/impressum/`, `/datenschutz/` (aus `content/rechtliches/*.md`, unverändert),
`/bestaetigt/` (noindex, Texte aus BRIEF). Offene ⚠-Stellen werden beim Build gemeldet;
mit `RECHTSTEXTE_STRENG=1` bricht der Build ab – in Phase 5 im Deploy-Workflow setzen.

### datenschutz.md gegen newsletter.php

- [x] 5 Anmeldungen pro IP und Stunde – stimmt (6. → 429).
- [x] Keine IP an n8n/Brevo, Felder E-Mail, Seite, Download, Zeitpunkt – stimmt.
- [x] Fehlerlog ohne E-Mail und IP – stimmt.
- [x] Löschung: Code geändert – abgelaufene Zähler werden jetzt bei **jedem** Formularaufruf
      gelöscht (vorher zufällig jeder 50.). Getestet in PHP 8.3.
- [x] erledigt 24.11.: Text angepasst („beim nächsten gültigen Absenden gelöscht“), keine Plesk-Aufgabe. – **„höchstens eine Stunde lang; danach wird er gelöscht“** stimmt trotzdem nur,
      solange das Formular benutzt wird: Ohne weiteren Aufruf bleibt eine abgelaufene Datei
      im Temp-Ordner liegen. Entweder Text anpassen („… wird nach Ablauf der Stunde beim
      nächsten Aufruf des Formulars gelöscht“) oder in Plesk eine stündliche Aufgabe, die
      `resetlab-ratelimit/*.json` älter als 60 Minuten löscht. Entscheidung Heiko.
- [x] erledigt 24.11. – **„verschlüsselter Prüfwert (HMAC)“**: HMAC ist keine Verschlüsselung, sondern ein
      Prüfwert mit geheimem Schlüssel. Vorschlag: „einen mit einem geheimen Schlüssel
      berechneten Prüfwert (HMAC)“.
- [x] erledigt 24.11. – **„Rückschlüsse auf deine Person sind daraus nicht möglich“** ist zu stark: Wer den
      Schlüssel (= n8n-Token in config.php) hat, kann alle IPv4-Adressen durchprobieren.
      Vorschlag: „Ohne diesen Schlüssel lässt sich daraus keine IP-Adresse ableiten.“
- [x] erledigt 24.11. (nur Pinterest) – **Abschnitt 7 nennt Pinterest und Instagram** – im Footer ist nur Pinterest verlinkt.
      Instagram-Link ergänzen (Profil @resetlab.hub) oder Text auf Pinterest kürzen.

### impressum.md

- [x] erledigt 24.11. (USt-IdNr. vorhanden, Root-CLAUDE.md angeglichen) – **USt-IdNr. DE349928954**: Root-CLAUDE.md sagt „Kleinunternehmer … keine USt-ID“.
      Entweder gibt es inzwischen eine (dann CLAUDE.md anpassen), oder die Zeile muss raus.
- [x] erledigt 24.11. – Partnerlink-Absatz sagt „einen Vertrag **wechselst**“, Werbehinweis und Mails sagen
      „einen Vertrag **abschließt**“ – angleichen.

### n8n-Vorlage `n8n Workflows\RESET - Newsletter\RESET - Newsletter.json` (offene Punkte → Nur Heiko)

- [x] Pfad `reset/newsletter`, POST, Header Auth, Respond „lastNode“ – passt zu newsletter.php.
- [x] Liest `body.email` – passt. `freebie`, `quelle`, `angemeldet_am` werden angenommen,
      aber nicht genutzt (kein Fehler; QUELLE-Attribut in Brevo damit nicht gesetzt).
- [x] `redirectionUrl` = https://roadmapforyourfuture.de/bestaetigt/ – Seite existiert jetzt.
- [ ] **Header-Name steht nicht in der JSON**, sondern im Credential: beim Anlegen von
      „RESET – Webhook-Token“ Name exakt `X-Webhook-Token`.
- [ ] **Keine Credentials verknüpft** (Webhook und Brevo-Node): nach dem Import beide auswählen.
- [ ] `liste_id` und `vorlage_id` stehen auf `0` – bis sie eingetragen sind, lehnt Brevo ab
      und jede Anmeldung landet per Rückfall-Mail bei dir.
- [ ] **Keine Tags** – laut Root-CLAUDE.md Tag je Projekt, hier `RESET`.
- Info: Ungültige E-Mail → „Abbruch“ (Stop and Error) → n8n antwortet 500 → newsletter.php
      schickt die Rückfall-Mail. Selten, weil PHP vorher prüft; nur zur Info.

## Stand 24.11. nach Phase 4 – erledigt
- [x] n8n-Vorlage: Ausführungen werden nicht gespeichert (settings); Datenschutz sagt das.
- [x] Einwilligungstext am Formular, /bestaetigt/ und BRIEF: Häufigkeit + Partnerempfehlungen.
- [x] Datenschutz: Verantwortlicher „Heiko Stricker“, Logfiles-Ausnahme in „Das Wichtigste“, Partnerabsatz nur CHECK24.
- [x] newsletter.php: kein Rate-Limit-Zähler ohne geheimen Schlüssel.
- [x] Rate-Limit-Sätze (HMAC = Prüfwert, Löschung bei nächster Anmeldung, keine „keine Rückschlüsse“-Aussage)
- [x] Abschnitt 7 nur Pinterest; Partnerliste nur CHECK24 (Awin/Amazon kommen rein, sobald aktiv)
- [x] LDI-NRW-Anschrift eingetragen; Impressum „Vertrag abschließt“; USt-IdNr. bleibt (Root-CLAUDE.md angeglichen)
→ Verbleibende ⚠ (AV netcup, AV Brevo, one.com, Log-Dauer): siehe **Nur Heiko** oben.

## Stand 24.11. (Phase 5 – Umschaltung)

- [x] `.github/workflows/deploy.yml`: lftp/FTPS, `RECHTSTEXTE_STRENG=1`, Prüfung auf config/_private,
      läuft nur mit `DEPLOY_AKTIV` = `ja`.
- [x] `public/.htaccess`: HTTPS + ohne www, 301 aus TECHNIK.md, PHP nur `/api/newsletter.php`,
      Sicherheits-Header, CSP ohne Dritte. In Apache 2.4 (Docker) getestet.
- [x] `README.md`: Umschaltung Schritt für Schritt. Offene Handgriffe → **Nur Heiko** oben.

# RESET LAB – roadmapforyourfuture.de

Statischer Next.js-Export plus ein PHP-Handler für den Newsletter.
Grundlagen: `CLAUDE.md`, `BRIEF.md`, `TECHNIK.md`. Offene Punkte: `OFFEN.md`.

```
npm ci
npm run dev        # lokal ansehen, http://localhost:3000
npm run build      # erzeugt out/ – das ist 1:1 der Inhalt von httpdocs/
```

So baut der Deploy (bricht bei einer ⚠-Stelle in den Rechtstexten ab):

```
# PowerShell (Windows)
$env:RECHTSTEXTE_STRENG="1"; npm run build; Remove-Item Env:RECHTSTEXTE_STRENG

# Bash
RECHTSTEXTE_STRENG=1 npm run build
```

Push auf `main` = live, **sobald** die Repository-Variable `DEPLOY_AKTIV`
auf `ja` steht (siehe Schritt 7). Vorher läuft der Workflow gar nicht.

---

## Umschaltung von WordPress – Reihenfolge

Alles in dieser Liste macht Heiko von Hand. **DNS wird nicht angefasst**:
Die Domain liegt schon auf dem netcup-Webhosting, es ändert sich nur der
Inhalt von `httpdocs/`. MX, SPF, DKIM, `_dmarc` bleiben, wie sie sind.

### 1. Voraussetzungen (vorher erledigt)

Alles aus `OFFEN.md` → **Nur Heiko** → „Vor dem Live-Schalten“, insbesondere:

- [ ] Protokollrotation in Plesk auf 7 Tage (Websites & Domains →
      roadmapforyourfuture.de → Protokolle → Protokollrotation).
- [ ] Alle ⚠-Stellen in `content/rechtliches/datenschutz.md` sind geklärt
      und entfernt (AV netcup, AV Brevo, one.com, Log-Dauer).
      Sonst bricht der Build im Deploy ab – gewollt.
- [ ] Firmenname/Gewerbe im Impressum geklärt.
- [ ] Postfach `kontakt@roadmapforyourfuture.de` existiert
      (Plesk → Mail → E-Mail-Adresse erstellen). Steht im Impressum.
- [ ] Brevo: Liste und DOI-Vorlage angelegt, Absender
      `kontakt@roadmapforyourfuture.de` verifiziert.
- [ ] n8n-Workflow `RESET – Newsletter` importiert, Credentials verknüpft,
      Liste und DOI-Vorlage eingetragen, aktiv (Details: `OFFEN.md`, Phase 3).
- [ ] Lokal grün: strenger Build (Befehl ganz oben in dieser README).

### 2. WordPress sichern

Plesk → Websites & Domains → roadmapforyourfuture.de → **Backup-Manager**
→ „Sichern“ → *Vollständig* (Dateien **und** Datenbank) → OK.
Danach die Sicherung herunterladen und lokal ablegen, z. B. unter
`E:\KI Business Zentrale\Allgemeine Dokumente\Backups\`. Die WordPress-
Datenbank bleibt in Plesk bestehen, bis du sie in ein paar Wochen löschst.

### 3. FTP-Pfad herausfinden

Mit FileZilla (FTPS, „Explizites FTP über TLS“) auf **`a2fc7.netcup.net`**
anmelden – nicht `hosting…a2fc7.netcup.net`, sonst passt das Zertifikat
nicht. Benutzer: `hosting171417` oder ein eigener FTP-Benutzer für diese
Domain (Plesk → Websites & Domains → FTP-Zugang).

Schau, wo du nach dem Login landest:
- siehst du direkt `httpdocs/`, ist der Pfad `/httpdocs/`
- siehst du `roadmapforyourfuture.de/httpdocs/`, ist er
  `/roadmapforyourfuture.de/httpdocs/`

Wichtig ist nur: **`_private/` liegt neben `httpdocs/`, nicht darin.**

### 4. `config.php` hochladen

Vorlage: `_private/config.php.beispiel`. Echte Werte eintragen (n8n-URL,
eigenes RESET-Token, `fallback_mail`, `fallback_from` =
`kontakt@roadmapforyourfuture.de`) und als `_private/config.php`
**neben** `httpdocs/` ablegen (Plesk-Dateimanager oder FileZilla).
Die Datei nie ins Repository, nie in `httpdocs/`.

Falls PHP sie nicht lesen darf (`open_basedir`): Plesk → PHP-Einstellungen
→ `open_basedir` = `{WEBSPACEROOT}{/}{:}{TMP}{/}`.

### 5. Plesk-Einstellungen der Domain

- **PHP:** 8.3 oder neuer, „FPM-Anwendung, bereitgestellt von **Apache**“
  (Plesk → PHP). Nicht „von nginx“ – sonst gelten die `.htaccess`-Regeln
  für `.php` nicht (PHP-Sperre, Header).
- **Hosting & DNS → SSL/TLS-Zertifikate:** Let's-Encrypt-Zertifikat für
  `roadmapforyourfuture.de` und `www.` aktiv. Die Option
  „Permanente SEO-sichere 301-Weiterleitung von HTTP zu HTTPS“ **aus** –
  das macht die `.htaccess`, sonst wird doppelt umgeleitet.
- **Apache & nginx-Einstellungen:** „Intelligente Verarbeitung statischer Dateien“
  **aus**. Sonst liefert nginx `.html`, Bilder und PDFs direkt aus, und
  die Sicherheits-Header aus der `.htaccess` fehlen dort.
- **Protokolle:** Protokollrotation 7 Tage – schon in Schritt 1 erledigt.

### 6. GitHub-Secrets anlegen

github.com/Hik0Media/resetlab → Settings → Secrets and variables →
Actions → **Secrets** → „New repository secret“:

| Name | Wert |
|---|---|
| `RESET_FTP_SERVER` | `a2fc7.netcup.net` |
| `RESET_FTP_USERNAME` | FTP-Benutzer aus Schritt 3 |
| `RESET_FTP_PASSWORD` | dessen Passwort |
| `RESET_FTP_REMOTE_DIR` | Pfad aus Schritt 3, endet auf `httpdocs/` |

Eigene Secrets nur für RESET LAB – nicht die von Hauskauf-Lotse oder
HS Media wiederverwenden.

### 7. Umschalten (kurze Auszeit, ein paar Minuten)

Vorher sicherstellen, dass der Deploy durchläuft – sonst steht die Seite
leer da:
- lokal der strenge Build grün (Befehl oben, Schritt 1),
- FTP-Login mit **genau** den Werten aus den Secrets klappt (Schritt 3).

1. Plesk-Dateimanager → `httpdocs/` → alles markieren **außer
   `.well-known/`** → Löschen. (Die Sicherung aus Schritt 2 hast du.)
2. GitHub → Settings → Secrets and variables → Actions → **Variables** →
   „New repository variable“: `DEPLOY_AKTIV` = `ja`.
3. GitHub → Actions → „Deploy to netcup“ → **Run workflow** (Branch `main`).
4. Warten, bis der Lauf grün ist (ca. 2 Minuten).

Bricht der Lauf trotzdem ab: Sicherung aus Schritt 2 zurückspielen
(siehe unten), Fehler im Actions-Log lesen.

### 8. Prüfen

- [ ] `https://roadmapforyourfuture.de/` lädt (kein „500 Internal Server
      Error“ – sonst erlaubt der Server eine Zeile der `.htaccess` nicht,
      z. B. `Options`; Fehlerprotokoll in Plesk → Protokolle). Schrift ist Inter.
- [ ] `http://www.roadmapforyourfuture.de/die-resetlab-toolbox/` landet
      mit **einer** Weiterleitung auf `https://roadmapforyourfuture.de/`.
- [ ] `https://roadmapforyourfuture.de/wp-login.php` → 404.
- [ ] `https://roadmapforyourfuture.de/_private/config.php` → 404.
- [ ] Impressum und Datenschutz unten verlinkt.
- [ ] Browser-Entwicklertools → Netzwerk: keine Anfrage an fremde Domains.
- [ ] Entwicklertools → Konsole: kein 404 auf `__next.….__PAGE__.txt`,
      wenn du mit der Maus über Themenlinks fährst.
- [ ] Newsletter: einmal mit eigener Adresse anmelden → `/danke/` →
      DOI-Mail → Klick → `/bestaetigt/` → PDF lädt.
- [ ] Rückfallebene: in `config.php` kurz ein falsches Token eintragen,
      anmelden → Rückfall-Mail kommt an `fallback_mail`. Token zurücksetzen.
- [ ] Google Search Console (falls eingerichtet): Sitemap
      `https://roadmapforyourfuture.de/sitemap.xml` einreichen.

### Zurück, falls etwas schiefgeht

`DEPLOY_AKTIV` auf `nein` setzen, `httpdocs/` leeren (außer `.well-known/`),
im Backup-Manager die Sicherung aus Schritt 2 wiederherstellen.

---

## Deployment im Alltag

- Workflow: `.github/workflows/deploy.yml` – Build mit
  `RECHTSTEXTE_STRENG=1`, Prüfung auf `config.php`/`_private/` im Export,
  dann `lftp mirror` per FTPS nach `httpdocs/`.
- **Kein `--delete`:** Auf dem Server wird nie etwas gelöscht. Alte
  `_next/static/`-Dateien sammeln sich an; bei Bedarf ab und zu von Hand
  aufräumen.
- `_private/`, `config*.php` und `.well-known/` sind vom Spiegeln
  ausgenommen.

## Weiterleitungen (301)

Stehen in `public/.htaccess`, Abschnitt 1 (vor HTTPS/www, damit es genau
eine Weiterleitung ist). Die alte WordPress-Seite hatte
laut `wp-sitemap.xml` (abgerufen 24.11.2026) nur `/` und
`/die-resetlab-toolbox/`. Abgedeckt: `/die-resetlab-toolbox/` (auch mit
`/index.php/` davor), `/?p=…`, `/?page_id=…`, `/feed/`, alte Sitemaps →
`/sitemap.xml`. WordPress-Dateien (`wp-login.php`, `xmlrpc.php`,
`/wp-admin/` …) geben 404.

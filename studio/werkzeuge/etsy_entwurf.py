#!/usr/bin/env python3
"""Schickt ein Produkt aus studio/produkte/<slug>/ als Etsy-Entwurf an n8n.

Aufruf (aus dem Projektordner):
    python studio/werkzeuge/etsy_entwurf.py <slug> --probe   # nur prüfen, nichts senden
    python studio/werkzeuge/etsy_entwurf.py <slug>           # Entwurf anlegen

Liest Titel, Preis, Tags, Beschreibung, Bilder und Dateien aus etsy.md.
Token und Adresse kommen aus _private/studio.env (nie ausgeben, nie loggen).
Legt nur einen ENTWURF an - veröffentlichen tut Heiko bei Etsy.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PROJEKT = Path(__file__).resolve().parents[2]
WEBHOOK_PFAD = "/webhook/reset/etsy-entwurf"


def block(text, ueberschrift):
    m = re.search(r"\*\*" + re.escape(ueberschrift) + r"\*\*[^\n]*\n```\n(.*?)\n```", text, re.S)
    if not m:
        raise SystemExit(f"etsy.md: Block '{ueberschrift}' fehlt")
    return m.group(1).strip()


def zeile(text, ueberschrift):
    m = re.search(r"\*\*" + re.escape(ueberschrift) + r":?\*\*:?\s*(.+)", text)
    if not m:
        raise SystemExit(f"etsy.md: Zeile '{ueberschrift}' fehlt")
    return m.group(1).strip()


def lies_produkt(slug):
    ordner = PROJEKT / "studio" / "produkte" / slug
    md = (ordner / "etsy.md").read_text(encoding="utf-8")
    titel = block(md, "Titel")
    tags = [t.strip() for t in block(md, "Tags").split(",") if t.strip()]
    beschreibung = block(md, "Beschreibung")
    preis = re.search(r"(\d+[.,]\d{2})", zeile(md, "Preis")).group(1).replace(",", ".")
    dateien = re.findall(r"[\w.-]+\.pdf", zeile(md, "Dateien zum Hochladen"))
    bilder = re.findall(r"[\w.-]+\.(?:png|jpe?g)", zeile(md, "Bilder"))
    fehlt = [d for d in dateien + bilder if not (ordner / d).is_file()]
    probleme = []
    if fehlt:
        probleme.append("Dateien fehlen: " + ", ".join(fehlt))
    if len(titel) > 140:
        probleme.append(f"Titel {len(titel)} > 140")
    # Etsy lehnt im Titel u. a. € ab; % : & + nur je einmal erlaubt.
    unerlaubt = sorted({c for c in titel if not (c.isalnum() or c in " |-,.'/()%:&+")})
    if unerlaubt:
        probleme.append("Titel enthält unerlaubte Zeichen: " + " ".join(unerlaubt) + " (€ als 'Euro' schreiben)")
    if any(titel.count(c) > 1 for c in "%:&+"):
        probleme.append("Titel: % : & + jeweils höchstens einmal")
    if len(tags) != 13 or any(len(t) > 20 for t in tags):
        probleme.append("nicht genau 13 Tags <= 20 Zeichen")
    if not dateien or not bilder:
        probleme.append("keine PDFs oder keine Bilder angegeben")
    return ordner, dict(titel=titel, tags=tags, beschreibung=beschreibung, preis=preis,
                        dateien=dateien, bilder=bilder), probleme


def env():
    werte = {}
    for z in (PROJEKT / "_private" / "studio.env").read_text(encoding="utf-8").splitlines():
        if "=" in z and not z.startswith("#"):
            k, v = z.split("=", 1)
            werte[k.strip()] = v.strip()
    basis = werte["ETSY_WEBHOOK_URL"].split("/webhook/")[0]
    return basis + WEBHOOK_PFAD, werte["STUDIO_TOKEN_HEADER"], werte["STUDIO_TOKEN"]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    slug, probe = sys.argv[1], "--probe" in sys.argv
    ordner, p, probleme = lies_produkt(slug)
    print(json.dumps({k: (v if k != "beschreibung" else f"{len(v)} Zeichen") for k, v in p.items()},
                     ensure_ascii=False, indent=2))
    if probleme:
        raise SystemExit("Nicht gesendet: " + " · ".join(probleme))
    if probe:
        print("Probe ok - nichts gesendet.")
        return
    url, header, token = env()
    cmd = ["curl", "-sS", "--fail-with-body", "-X", "POST", url, "-H", f"{header}: {token}",
           "--form-string", f"titel={p['titel']}",
           "--form-string", f"beschreibung={p['beschreibung']}",
           "--form-string", f"tags={','.join(p['tags'])}",
           "--form-string", f"preis={p['preis']}"]
    for i, b in enumerate(p["bilder"], 1):
        cmd += ["-F", f"bild{i}=@{ordner / b};type=image/{'png' if b.endswith('.png') else 'jpeg'}"]
    for i, d in enumerate(p["dateien"], 1):
        cmd += ["-F", f"datei{i}=@{ordner / d};type=application/pdf"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode:
        raise SystemExit("Fehler beim Anlegen des Entwurfs (siehe oben).")


if __name__ == "__main__":
    main()

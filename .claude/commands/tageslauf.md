---
description: Täglicher Lauf des RESET LAB Studios – Recherche, Plan, Produkte, Pins, Texte, Prüfung, Freigabeliste für Heiko.
---

Starte den Tageslauf des RESET LAB Studios. Datum = heute. Lies zuerst `studio/BRIEFING.md` und `CLAUDE.md`.

Arbeite die Kette der Reihe nach mit den Subagents ab. Jeder Agent liest die Ergebnisse des vorigen aus `studio/`:

1. **trendscout** – nur wenn die neueste Datei in `studio/recherche/` älter als 3 Tage ist, sonst überspringen.
2. **redaktion** – Plan der Woche prüfen oder anlegen, Liste „Heute“ festlegen.
3. Für jede Aufgabe in „Heute“ den passenden Agent: **produktbauer**, **pinbauer**, **texter**. Unabhängige Aufgaben parallel.
4. **pruefer** – alles Neue prüfen. „Selbst lösbar“ an den jeweiligen Agent zurückgeben, höchstens zwei Runden.
5. **auswerter** – nur wenn neue Dateien in `studio/daten/` liegen; montags immer.

Dann `studio/freigabe/JJJJ-MM-TT.md` schreiben – kurz, damit Heiko in 10 Minuten durch ist:

```
# Freigabe JJJJ-MM-TT

## Zur Freigabe (Haken setzen = darf raus)
- [ ] Produkt: <Name> – <1 Satz> – Vorschau: studio/produkte/<slug>/vorschau-1.png – Preis: <x €>
- [ ] Pins (n Stück): studio/pins/JJJJ-MM-TT/ – Ziele: <kurz>
- [ ] Website: <Seite/Änderung>

## Nur Heiko
- [ ] <Login / Upload / Antwort, mit Klickweg>

## Was heute passiert ist
<3–5 Zeilen>
```

Zum Schluss im Chat nur: „Freigabe liegt in studio/freigabe/JJJJ-MM-TT.md – X Punkte zur Freigabe, Y Punkte nur für dich.“
Nichts veröffentlichen. Das macht erst `/freigeben`.

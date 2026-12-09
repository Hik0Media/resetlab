# Haushaltsbuch 2027 – Monatsplaner (Slug: haushaltsbuch-monat-2027)

## Inhalt
- 12 Monatsseiten Januar bis Dezember 2027, je mit: Monatskalender (Mo–So), Einnahmen (4 Posten + 1 frei), Fixkosten (8 + 1 frei), variable Ausgaben (8 + 1 frei), Sparen (3 + 1 frei), jeweils Spalten „Plan €“ und „Ist €“ mit Summenzeile; Saldo-Formel Einnahmen − Fixkosten − Variabel − Sparen = Übrig (Plan und Ist); Rückblick-Zeile.
- Jahresübersicht: 12 Monate × Einnahmen/Fixkosten/Variabel/Sparen/Übrig, Zeilen „Summe 2027“ und „Ø pro Monat“, Feld „Mein Ziel für 2027“.
- Anleitung: 5 Schritte, Rechenbeispiel (ausgedachte Zahlen, so gekennzeichnet), Tipp zu Jahreskosten ÷ 12.
- Keine Sparversprechen, keine Anlageberatung.

## Formate und Seitenzahl
- `haushaltsbuch-monat-2027-A4.pdf` – **14 Seiten** (12 Monate à 1 Seite, Jahresübersicht, Anleitung)
- `haushaltsbuch-monat-2027-A6.pdf` – **27 Seiten** (12 Monate à 2 Seiten, Jahresübersicht, Anleitung 2 Seiten), Rand links 12 mm zum Lochen
- Bilder: `vorschau-1.png`, `vorschau-2.png`, `etsy-1.jpg` … `etsy-7.jpg` (2000×2000)
- Erzeugt mit `gen.py` (Aufruf `python gen.py --etsy`, braucht playwright + chromium und pymupdf). Stil DESIGN.md, nur Inter.

## Per Code geprüft (gen.py, `pruefen()`, Lauf 08.12.2026)
- Tage je Monat 2027: 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 – Februar 28 Tage, kein Schaltjahr, Summe 365.
- 01.01.2027 = Freitag. Monatserste: Jan Fr, Feb Mo, Mär Mo, Apr Do, Mai Sa, Jun Di, Jul Do, Aug So, Sep Mi, Okt Fr, Nov Mo, Dez Mi.
- Jede Kalenderzelle aller 12 Monate gegen `datetime.weekday()` geprüft (Montag = erste Spalte): fehlerfrei. Mai und August haben 6 Kalenderzeilen, passt auf A4 und A6.
- Rechenbeispiel: 2.100 € − 1.050 € − 620 € − 250 € = 180 €; Ausgaben + Sparen = 1.920 € (Werte auch auf etsy-4.jpg).
- Seitenzahlen aus den PDFs gezählt (A4 14, A6 27) und gegen meta.py abgeglichen.
- Überlauf-Prüfung im Browser (kein Element über Seitenrand oder Fußzeile): keiner. Alle 41 Seiten als PNG gerendert und angesehen: nichts abgeschnitten oder überlappt.
- Kleinste Schrift laut PDF-Textauswertung (pymupdf): A4 5,5 pt, A6 5,0 pt (Kalender-, Spalten- und Saldoköpfe auf 5 pt angehoben).
- Hook auf etsy-1.jpg: „12 Monate“ = Anzahl Monatsseiten, im PDF nachzählbar.

## Preis
**Empfehlung: 3,90 €** (oberes Ende der bisherigen 2,90–3,90 €).

Begründung: Das umfangreichste Set im Shop (14/27 Seiten, ganzes Jahr nutzbar), daher gleichauf mit 52 Wochen und Sinking Funds, nicht darunter. Nicht höher, solange der Shop keine Bewertungen hat; nach 10 Bewertungen +1 € prüfen.

Vergleich (aus der Recherche `studio/recherche/2026-12-08.md`, dort als Suchauszug abgerufen; Etsy blockt direkte Abrufe mit 403, die Listings habe ich nicht selbst geöffnet):
1. Etsy-Marktseite „Haushaltsbuch Excel Vorlage“ – etsy.com/market/haushaltsbuch_excel_vorlage: Haushaltsbuch-2027-Listings meist Excel/Sheets ca. 3–23 USD, PDF ca. 4,69 USD.
2. Sheets-Haushaltsbuch mit 33 Bewertungen – etsy.com/listing/1686164102 (Preis im Suchauszug nicht genannt).
3. Deutsches Set „2027, 72 Sparchallenges + 100 Umschläge, A6“ 2,90–5,83 € – etsy.com/be/market/52_wochen_planer.
Eine A6-Druckversion eines Haushaltsbuchs fand die Recherche nicht (beweist nicht, dass es keine gibt). Mit 3,90 € liegen wir unter dem PDF-Vergleich und im Rahmen der günstigen deutschen Sets.

Erstellt: 08.12.2026 (produktbauer). etsy.md schreibt der texter.

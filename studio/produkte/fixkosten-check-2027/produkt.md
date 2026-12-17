# Vertrags- und Fixkosten-Check 2027 (Slug: fixkosten-check-2027)

## Inhalt
- **Vertragsliste** „Meine Verträge“: 15 nummerierte Zeilen mit den Spalten Vertrag/Kategorie, Anbieter, Kosten pro Monat €, Zahlweise, Laufzeit bis, Kündigungsfrist laut Vertrag, Nächster Prüftermin. Legende zur Zahlweise (m/v/h/j) mit Umrechnung auf einen Monat (÷ 12, ÷ 6, ÷ 3). Darunter die Formel „Summe pro Monat × 12 = Summe pro Jahr“.
- **Kategorien-Spickzettel**: 10 Bereiche (Strom, Gas, Internet/Telefon, Handy, Versicherungen, Streaming/Abos, Fitness, Kfz, Bank/Konto, Sonstiges). Je Bereich eine Überschrift, eine Zeile mit Vertragsarten als Erinnerung (keine Anbieternamen), Leerzeilen und ein Kästchen „übertragen“.
- **Prüfkalender 2027**: 12 Monatskarten, je mit erstem und letztem Tag samt Wochentag und Tagesanzahl, den Feldern „Was prüfe ich diesen Monat?“ und „Kündigen bis“ sowie einem Kästchen „erledigt“.
- **Preiserhöhungsbrief prüfen**: (1) Brief vom, Preis gilt ab, Anbieter/Vertrag, Sonderkündigung möglich bis (laut Brief); (2) Tabelle Arbeitspreis (Cent je kWh) und Grundpreis (Einheit laut Brief), alt/neu/Unterschied; (3) Mehrkosten selbst ausrechnen: A = Unterschied Arbeitspreis × Verbrauch ÷ 100, B = Unterschied Grundpreis pro Monat × 12, A + B = Mehrkosten pro Jahr, ÷ 12 = pro Monat; (4) Vergleich gemacht am, bestes Angebot, Entscheidung (bleiben / anderer Tarif beim gleichen Anbieter / Anbieter wechseln / noch offen), umgesetzt am, Bestätigung am; (5) Notizen. Hinweis „Keine Rechtsberatung. Im Zweifel hilft die Verbraucherzentrale.“
- **Spar-Bilanz 2027**: 12 Zeilen mit Vertrag, vorher €/Monat, nachher €/Monat, Unterschied €/Monat, × 12 = €/Jahr, dazu eine Summenzeile und die Formel (vorher − nachher) × 12. Auf A4 kommt das Feld „Wohin mit dem Unterschied?“ dazu.
- **Anleitung** in 5 Schritten (Sammeln, Eintragen, Prüftermine setzen, Preisbrief prüfen, Bilanz ziehen) mit Hinweis „Keine Rechtsberatung …, Vorlage enthält bewusst keine gesetzlichen Fristen“ und **3 Rechenbeispielen**, alle als „ausgedachte Zahlen“ gekennzeichnet.
- Keine gesetzlichen Fristen, keine §§, keine Prozentangaben, keine Anbieternamen, keine Sparversprechen (Regel der Redaktion vom 16.12.).

**Abgrenzung zum Haushaltsbuch 2027:** Dort stehen Fixkosten nur als Monatsposten (Plan/Ist). Hier wird jeder einzelne Vertrag mit Laufzeit, Kündigungsfrist und Prüftermin erfasst. Neu sind außerdem der Prüfkalender, die Preisbrief-Prüfung und die Spar-Bilanz. Keine Seite wiederholt eine Seite des Haushaltsbuchs.

## Formate und Seitenzahl
- `fixkosten-check-2027-A4.pdf`: **7 Seiten** (Vertragsliste, Spickzettel, Prüfkalender, Preisbrief, Spar-Bilanz, Anleitung mit Beispiel 1, Beispiele 2 und 3 mit Tipp)
- `fixkosten-check-2027-A6.pdf`: **11 Seiten** (Vertragsliste 2 Seiten mit gleicher Zeilennummerierung, Spickzettel 2, Prüfkalender 2 mit je 6 Monaten, Preisbrief 2, Spar-Bilanz 1, Anleitung 1, Rechenbeispiele 1), links 12 mm Lochrand
- Bilder: `vorschau-1.png`, `vorschau-2.png`, `etsy-1.jpg` … `etsy-7.jpg` (2000×2000)
- Erzeugt mit `gen.py` (Aufruf `python gen.py --etsy`, braucht playwright + chromium und pymupdf). Stil nach DESIGN.md, nur Inter. Eintrag in `_generator/meta.py` und in `EXTRA` von `_generator/etsy_bilder.py`. Dort gibt es neu die optionalen Schlüssel `punkte` (Bild 7) und `hook_stil` (Bild 1). Ohne diese Schlüssel bleiben die anderen Produkte unverändert.

## Per Code geprüft (gen.py, `pruefen()` und `pruefen_pdf()`, Lauf 16.12.2026)
- Kalender 2027: Monatslängen 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31. Summe 365, kein Schaltjahr, 01.01.2027 = Freitag. Für jeden Monat wird geprüft, dass der Tag nach dem letzten Tag im Folgemonat liegt.
- Prüfkalender (erster bis letzter Tag, Wochentag aus `datetime`): Jan Fr 01.01.–So 31.01., Feb Mo 01.02.–So 28.02., Mär Mo 01.03.–Mi 31.03., Apr Do 01.04.–Fr 30.04., Mai Sa 01.05.–Mo 31.05., Jun Di 01.06.–Mi 30.06., Jul Do 01.07.–Sa 31.07., Aug So 01.08.–Di 31.08., Sep Mi 01.09.–Do 30.09., Okt Fr 01.10.–So 31.10., Nov Mo 01.11.–Di 30.11., Dez Mi 01.12.–Fr 31.12. Jede dieser 12 Angaben wurde zusätzlich im PDF-Text (A4 und A6) gesucht und gefunden.
- Beispiel 1 (ausgedacht): 15,00 € + 39,99 € + 5,00 € + 9,99 € = 69,98 € pro Monat. × 12 = 839,76 € pro Jahr. Haftpflicht 60,00 € jährlich ÷ 12 = 5,00 €.
- Beispiel 2 (ausgedacht): (36 − 32) Cent × 1.800 kWh ÷ 100 = 72,00 €. (11,50 − 10,00) € × 12 = 18,00 €. Summe 90,00 € Mehrkosten pro Jahr, ÷ 12 = 7,50 € pro Monat. Rechnung in Cent ohne Rundung.
- Beispiel 3 (ausgedacht): Unterschied 10,00 € + 9,99 € = 19,99 € pro Monat. × 12 = 239,88 € pro Jahr (= 120,00 € + 119,88 €).
- Die Werte auf etsy-4.jpg (69,98 €, 839,76 €, 7,50 €) stammen aus diesen Beispielen. Die Überschrift dort lautet „Rechenbeispiele mit ausgedachten Zahlen“, die Karten heißen wie in der Anleitung „Beispiel 1: pro Monat“, „Beispiel 1: × 12“ und „Beispiel 2: Preisbrief“.
- Hook auf etsy-1.jpg: „15 Verträge“ entspricht den 15 Zeilen der Vertragsliste und lässt sich im PDF nachzählen.
- Textprüfung beider PDFs: kein „§“, kein „%“, keine Treffer für StromGVV, GasGVV, EnWG, BGB, „Wochen“, „Paragraf“ oder „garantiert“. „Keine Rechtsberatung“ und „Verbraucherzentrale“ kommen vor. „ausgedacht“ steht mindestens 3-mal im Text.
- Seitenzahlen aus den PDFs gezählt (A4 7, A6 11) und gegen `meta.py` abgeglichen.
- Überlauf-Prüfung im Browser (Elemente über Seitenrand oder Fußzeile, abgeschnittene Zellen): keiner auf A4 und A6. Alle 18 Seiten als PNG gerendert und angesehen: nichts abgeschnitten, nichts überlappt. Die 7 Etsy-Bilder und 2 Vorschauen habe ich ebenfalls angesehen.
- Kleinste Schrift laut PDF-Textauswertung (pymupdf): A4 6,0 pt, A6 5,0 pt (gemessen 4,99 pt, gesetzt sind 5 pt, die Abweichung ist Rundung). Grenze A6 ≥ 5 pt eingehalten. Ein Zusatz „(laut Brief)“ lag zuerst bei 4,5 pt und wurde auf 5,2 pt angehoben.
- Nachprüfung 16.12.2026 nach Prüfbefund: Eingebettete Schriften (pymupdf `get_fonts`) in A4 und A6 nur Inter-Regular, -SemiBold, -Bold und -ExtraBold. Die Ersatzschrift ArialMT kam vom Pfeil „→“ in Beispiel 2. Der Text heißt jetzt „Arbeitspreis von 32 auf 36 Cent je kWh, Grundpreis von 10,00 auf 11,50 € pro Monat“. Kein „→“ mehr im PDF-Text, auch nicht in Etsy-Bildern oder Vorschauen.
- Einheiten in Großbuchstaben-Labels: „Verbrauch pro Jahr (kWh)“ behält die Schreibweise kWh (`text-transform:none`), im PDF-Text kein „KWH“. Alle anderen Großbuchstaben-Labels und Tabellenköpfe enthalten nur „€“ oder „Cent“, dort gibt es keine Einheit, die durch Großschreibung falsch wird.
- Nach dem Neuerzeugen: A4 7 Seiten, A6 11 Seiten, kleinste Schrift A4 6,0 pt / A6 5,0 pt (gemessen 4,99 pt), Überlauf keiner. A4 S. 4 und 7, A6 S. 8 und 11, vorschau-2.png und etsy-4.jpg angesehen. Alle etsy-1 bis etsy-7 haben 2000 × 2000 px. Die Dateien der anderen Produkte sind per Prüfsumme unverändert.

## Preis
**Empfehlung: 3,90 €**

Begründung: Das Produkt hat mehr Seitentypen als die Challenges (5 Arbeitsblätter + Anleitung) und lässt sich das ganze Jahr nutzen, liegt also auf Höhe von Haushaltsbuch, 52 Wochen und Sinking Funds (alle 3,90 €). Höher sollte es nicht liegen, solange der Shop kaum Bewertungen hat. Nach 10 Bewertungen +1 € prüfen. Später kann es mit dem Haushaltsbuch ins Bundle „Spar-Start 2027“ (KW 2/2027), weil sich beide ergänzen und nicht doppeln.

Vergleich: Etsy liefert bei direkten Abrufen weiter Fehler 403. Den Webzugriff hat heute außerdem die Rechteprüfung gesperrt. Die drei Belege stammen deshalb aus der Recherche `studio/recherche/2026-12-08.md` (Suchauszüge). Ein Angebot speziell für eine **Vertragsübersicht** ist nicht darunter. Der trendscout sollte das im nächsten Lauf nachrecherchieren.
1. Etsy-Marktseite „Haushaltsbuch Excel Vorlage“, https://www.etsy.com/market/haushaltsbuch_excel_vorlage: Budget-Vorlagen für 2027 meist als Excel/Sheets für ca. 3–23 USD, PDF ca. 4,69 USD.
2. Deutsches Set „2027, 72 Sparchallenges + 100 Umschläge, A6“, 2,90–5,83 €, https://www.etsy.com/be/market/52_wochen_planer
3. A6-Cash-Stuffing-Tracker 2027 für CHF 2,78 mit ca. 7.100 Bewertungen, https://www.etsy.com/ch/market/spar_challenge
Mit 3,90 € liegt das Produkt unter dem PDF-Vergleich aus 1 und im Rahmen der günstigen deutschen A6-Sets.

Erstellt: 16.12.2026 (produktbauer). Die etsy.md schreibt der texter. Titel und Tags enthalten keine Fristen, keine Marken Dritter und den Hinweis „keine Rechtsberatung“.

# 365-Tage-Kleingeld-Challenge

- Live: https://www.etsy.com/de/listing/4626761364
- Inhalt: 365 Felder von 1 bis 365 Cent, Anleitung mit Feld für das Sparziel, **neu ab 15.12.2026: Bonusseite „2-€-Kleingeld-Challenge“** (100 Kreise à 2 € zum Ankreuzen, laufende Summe am Zeilenende, Felder für eigenes Ziel, Betrag, Münzen, Datum; Rechenhilfe „Betrag ÷ 2 = Münzen“; kein vorgegebenes Sparziel).
- Formate: A4 (**3 S.**, bisher 2), A6 Binder (**6 S.**, bisher 5), PDF
  - A4: S. 1 Raster 365 Felder · S. 2 Anleitung · S. 3 Bonus 2 €
  - A6: S. 1–4 Raster (98/98/98/71 Felder) · S. 5 Anleitung · S. 6 Bonus 2 €
- Ergebnis/Rechnung: 667,95 € (365-Tage-Raster), Bonusraster voll = 200 €
- Preis: 3,50 € (unverändert). Vergleich vom 26.11.2026 übernommen, nicht neu geprüft (Etsy 403). Preis unverändert. Damals notiert: deutsche Spar-Challenge-Sets auf Etsy ca. 4–25 $ (**Spanne ungeprüft**, Stand 26.11.2026; z. B. JulezBudget, etsy.com/shop/julezbudget). Einstieg bewusst günstig, um erste Bewertungen zu sammeln; nach 10 Bewertungen +1 € prüfen. Die Bonusseite ist ein Update für bestehende und neue Käufer, keine Preiserhöhung.
- Erstellt: 26.11.2026 · Update Bonusseite: 15.12.2026
- Generator: `gen.py` in diesem Ordner (`python gen.py --etsy`), Seiteninhalt in `_generator/products.py` (`p365`, `bonus2`), Etsy-Bilder `_generator/etsy_bilder.py` (Detailbild etsy-2 zeigt jetzt die Bonusseite).

## Rechnung per Code geprüft (gen.py, 15.12.2026)

| Prüfung | Ergebnis |
|---|---|
| Summe 1 + 2 + … + 365 Cent | 66.795 Cent = **667,95 €** (assert) |
| Felder gesamt / A6-Aufteilung | 365 = 98 + 98 + 98 + 71 |
| Bonus: Münzen im Raster | 10 × 10 = **100** |
| Bonus: Zeilensummen (laufend) | 20, 40, 60, 80, 100, 120, 140, 160, 180, **200 €** – jede Zeile +20 € (10 × 2 €), assert |
| Bonus: Raster voll | 100 × 2 € = **200 €** (= letzte Zeilensumme) |
| Bonus: Rechenbeispiel | 50 € ÷ 2 € = **25 Münzen** (ganzzahlig, assert) |
| Seitenzahl PDF = Seitenzahl in meta.py | A4 3 = 3, A6 6 = 6 (assert) |
| Überlauf/Abschneiden (Browser-Check + Sichtprüfung aller 9 Seiten als PNG) | keiner |
| Kreisbeschriftung „2 €“ A6 | 5,5 pt (vorher 4,6 pt), passt in die Kreise, kein Überlauf (15.12.2026) |

15.12.2026: Hinweis Bargeld/Versicherung korrigiert („bringt keine Zinsen“ statt „nicht versichert“), PDFs und Etsy-Bilder neu.

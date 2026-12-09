# Erstausgabe der Etsy-Texte vom 26.11.2026 (schreibt nur nach out/ und pins/).
# Quelle der Wahrheit für Titel, Tags und Beschreibung ist <slug>/etsy.md (pflegt der texter),
# nicht dieses Skript. Beispiel: no-spend-monat/etsy.md hat seit 08.12.2026 eine neue Fassung
# (Januar 2027), die hier bewusst nicht nachgezogen ist. Produkte mit eigenem gen.py und ohne
# Eintrag in E (z. B. haushaltsbuch-monat-2027) werden übersprungen.
import json,csv,os
from meta import META
E={
'52-wochen-challenge-2027':dict(
 titel='52 Wochen Challenge 2027 Deutsch | Spar Challenge zum Ausdrucken | A4 + A6 Budget Binder | Sparplan 1378 Euro | PDF Download',
 tags=['52 wochen challenge','spar challenge','sparchallenge 2027','budget binder a6','umschlagmethode','sparplan','geld sparen','cash stuffing','budgetplaner','spar tracker','challenge deutsch','sparen vorlage','pdf zum ausdrucken'],
 intro='Mit 1 € anfangen und nach einem Jahr 1.378 € zur Seite gelegt haben: Die 52-Wochen-Challenge ist der einfachste Einstieg ins Sparen. Alle Wochen 2027 sind schon mit Datum eingetragen – du musst nur noch abhaken.'),
'100-umschlaege-challenge':dict(
 titel='100 Umschläge Challenge Deutsch | Spar Challenge Tracker zum Ausdrucken | A4 + A6 Budget Binder | 5050 Euro sparen | PDF',
 tags=['100 umschläge','100 envelope','spar challenge','sparchallenge','umschlagmethode','budget binder a6','cash stuffing','geld sparen','spar tracker','sparplan','budgetplaner','challenge deutsch','pdf zum ausdrucken'],
 intro='100 Felder, 1 € bis 100 €, Reihenfolge frei: Bei der 100-Umschläge-Challenge ziehst du einen Umschlag, füllst ihn und streichst das Feld durch. Wer alle schafft, hat 5.050 € gespart – wer langsamer macht, hat trotzdem jede Woche mehr.'),
'365-tage-kleingeld':dict(
 titel='365 Tage Kleingeld Challenge | Spar Challenge Deutsch zum Ausdrucken | Cent Tracker A4 + A6 Budget Binder | PDF',
 tags=['365 tage challenge','kleingeld challenge','spar challenge','sparchallenge','budget binder a6','umschlagmethode','cash stuffing','geld sparen','spar tracker','sparschwein','budgetplaner','challenge deutsch','pdf zum ausdrucken'],
 intro='Jeden Tag ein paar Cent – nach einem Jahr 667,95 €. Bei der 365-Tage-Kleingeld-Challenge steht jedes Feld für einen Betrag in Cent. Du wählst jeden Tag eins aus: kleine Zahlen für knappe Tage, große für gute.'),
'sinking-funds-spartoepfe':dict(
 titel='Sinking Funds Tracker Deutsch | Spartöpfe Vorlage zum Ausdrucken | A4 + A6 Budget Binder | Sparziele Planer | PDF',
 tags=['sinking funds','spartöpfe','sparziele','spar tracker','budget binder a6','umschlagmethode','cash stuffing','budgetplaner','geld sparen','finanzplaner','haushaltsbuch','rücklagen planen','pdf zum ausdrucken'],
 intro='Versicherung, Geschenke, Urlaub, Reparaturen: Diese Kosten kommen sicher – nur nicht jeden Monat. Mit Sinking Funds legst du dafür monatlich einen festen Betrag zurück, damit dich die nächste große Rechnung nicht umhaut.'),
'no-spend-monat':dict(
 titel='No Spend Challenge Deutsch | No-Spend-Monat Tracker zum Ausdrucken | 31 Tage | A4 + A6 Budget Binder | PDF',
 tags=['no spend challenge','no spend monat','spar challenge','sparchallenge','budget binder a6','geld sparen','cash stuffing','budgetplaner','spar tracker','minimalismus','umschlagmethode','challenge deutsch','pdf zum ausdrucken'],
 intro='Ein Monat lang nur das Nötigste – und am Ende siehst du schwarz auf weiß, was übrig bleibt. Der No-Spend-Monat hilft dir, Spontankäufe zu erkennen und Geld für deine Ziele frei zu machen. Für jeden Monat nutzbar.'),
}
probleme=[]
for slug,m in META.items():
    if slug not in E: continue
    e=E[slug]
    if len(e['titel'])>140: probleme.append((slug,'titel',len(e['titel'])))
    if len(e['tags'])!=13: probleme.append((slug,'tags',len(e['tags'])))
    for t in e['tags']:
        if len(t)>20: probleme.append((slug,'tag',t,len(t)))
    inh='\n'.join(f'✓ {x}' for x in m['inhalt'])
    beschr=f"""{e['intro']}

WAS DRIN IST
{inh}

FORMATE
• A4 ({m['seiten_a4']} Seiten) – für jeden Drucker
• A6 ({m['seiten_a6']} Seiten) – passt in den A6-Budget-Binder (6-Loch)

SO GEHT'S
1. Kaufen und die PDF-Dateien herunterladen.
2. Zuhause oder im Copyshop ausdrucken (Farbe oder Schwarz-Weiß).
3. Für den Binder: A6 zuschneiden und lochen.
4. Loslegen und abhaken.

BITTE BEACHTEN
• Digitaler Download – du bekommst kein physisches Produkt zugeschickt.
• Nur für den persönlichen Gebrauch, nicht zum Weiterverkauf.
• Farben können je nach Bildschirm und Drucker leicht abweichen.
• Keine Finanz- oder Anlageberatung.

Fragen? Schreib mir einfach über Etsy – du bekommst eine Antwort auf Deutsch."""
    d=f'out/{slug}'
    open(f'{d}/etsy.md','w').write(f"""# Etsy-Listing: {m['name']}

**Titel** ({len(e['titel'])}/140 Zeichen)
```
{e['titel']}
```

**Preis:** {m['preis']}

**Tags** (13, je ≤ 20 Zeichen)
```
{', '.join(e['tags'])}
```

**Kategorie:** Papier & Partybedarf → Papier → Kalender & Planer (oder: Planer-Einlagen) · Art: Digitale Dateien · Wer hat es gemacht: Ich · Was ist es: Ein fertiges Produkt · Wann: 2020–2026

**Dateien zum Hochladen:** {slug}-A4.pdf, {slug}-A6.pdf

**Bilder:** vorschau-1.png (Titelbild), vorschau-2.png

**Beschreibung**
```
{beschr}
```
""")
    open(f'{d}/produkt.md','w').write(f"""# {m['name']}

- Formate: A4 ({m['seiten_a4']} S.), A6 ({m['seiten_a6']} S.), PDF
- Ergebnis/Rechnung: {m['ergebnis']} (per Code geprüft, siehe Freigabe)
- Preis: {m['preis']} – Vergleich: deutsche Spar-Challenge-Sets auf Etsy liegen meist bei ca. 4–25 $ (z. B. JulezBudget, etsy.com/shop/julezbudget). Einstieg bewusst günstig, um erste Bewertungen zu sammeln; nach 10 Bewertungen +1 € prüfen.
- Erstellt: 26.11.2026, Generator: studio/produkte/_generator/
""")
print('Probleme:',probleme)
# Pins CSV – Link direkt auf den Etsy-Artikel, falls schon live (studio/etsy/artikel.json)
_reg=os.path.join(os.path.dirname(__file__),'..','..','etsy','artikel.json')
ARTIKEL=json.load(open(_reg,encoding='utf-8'))['artikel'] if os.path.exists(_reg) else {}
def ziel(slug):
    basis=f'https://www.etsy.com/de/listing/{ARTIKEL[slug]}' if slug in ARTIKEL else 'https://www.etsy.com/shop/ResetLabDE'
    return basis+'?utm_source=pinterest&utm_medium=pin&utm_campaign='+slug
rows=[]
for i,(slug,m) in enumerate(META.items()):
    if slug not in E: continue
    t=f"{m['name']} zum Ausdrucken – {m['zeile']}"[:100]
    desc=f"{E[slug]['intro']} Deutsch, A4 + A6 für den Budget-Binder, als PDF-Download. #sparchallenge #geldsparen #budgetbinder"[:500]
    rows.append([f'{i+1:02d}-{slug}.png',t,desc,'Spar-Challenges & Vorlagen',ziel(slug),f"Vorlage {m['name']} von RESET LAB als Ausdruck"])
with open('pins/pins.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['datei','titel','beschreibung','board','link','alt_text']); w.writerows(rows)
with open('pins/pinterest-upload.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords'])
    for r in rows: w.writerow([r[1],'https://roadmapforyourfuture.de/img/pins/'+r[0],r[3],'',r[2],r[4],'','sparchallenge,geld sparen,budget binder'])
print([len(r[1]) for r in rows],[len(r[2]) for r in rows])

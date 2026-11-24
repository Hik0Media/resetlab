"""Erzeugt Pinterest-Pins (1000x1500) im RESET-LAB-Look + pins.csv.
Aufruf: python3 gen_pins.py  (braucht playwright + chromium, fonts/ und img/ neben dem Skript)
"""
import base64, csv, html, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
B = lambda p: base64.b64encode(open(os.path.join(HERE, p), 'rb').read()).decode()
FONTS = ''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{B(f'fonts/inter-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400, 600, 700, 800))
ICON = 'data:image/png;base64,' + B('img/icon.png')
TRACKER = 'data:image/jpeg;base64,' + B('img/tracker.jpg')
SITE = 'https://roadmapforyourfuture.de'

CSS = FONTS + """
*{box-sizing:border-box;margin:0}
body{width:1000px;height:1500px;font-family:Inter,sans-serif;color:#1A2B5F;background:#F2EDE8;position:relative;overflow:hidden}
.navy{background:#1A2B5F;color:#F2EDE8}
.pad{padding:90px 84px}
.label{font-size:26px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:16px}
.label::before{content:"";width:16px;height:16px;border-radius:50%;background:#D4896A}
h1{font-weight:800;letter-spacing:-.035em;line-height:1.0}
.t{color:#B86E50}.navy .t{color:#D4896A}
.foot{position:absolute;left:84px;right:84px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600}
.foot .b{display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:.3em}
.foot img{width:44px;mix-blend-mode:multiply}
.navy .foot img{mix-blend-mode:normal;filter:invert(1) brightness(1.6);opacity:.9}
.big{font-weight:800;letter-spacing:-.05em;line-height:.9}
.sub{font-size:38px;line-height:1.35;color:#5B6585;font-weight:500}
.navy .sub{color:#C4CADD}
ol,ul{list-style:none;padding:0}
.list li{display:flex;gap:26px;align-items:baseline;font-size:42px;font-weight:700;padding:22px 0;border-bottom:2px solid #D9D1C7;letter-spacing:-.01em}
.navy .list li{border-color:rgba(242,237,232,.2)}
.list li span{color:#D4896A;font-weight:800;min-width:56px}
.chip{display:inline-block;background:#D4896A;color:#1A2B5F;font-weight:800;font-size:30px;padding:16px 26px;border-radius:6px}
"""

def foot(url_path):
    return f"<div class='foot'><span class='b'><img src='{ICON}'>RESET LAB</span><span>{html.escape(SITE.replace('https://',''))}</span></div>"

def tracker_pin(label, title, chip):
    return f"""<div class='pad' style='height:100%'>
<div class='label'>{label}</div>
<h1 style='font-size:92px;margin:40px 0 50px'>{title}</h1>
<div style='position:relative'><img src='{TRACKER}' style='width:640px;transform:rotate(-3deg);box-shadow:0 30px 60px -30px rgba(26,43,95,.5);border-radius:4px;margin-left:90px'>
<div class='chip' style='position:absolute;left:0;bottom:60px;transform:rotate(-4deg)'>{chip}</div></div>
{foot('')}</div>"""

def zahl_pin(label, vor, zahl, nach, navy=False):
    return f"""<div class='pad {'navy' if navy else ''}' style='height:100%'>
<div class='label'>{label}</div>
<p class='sub' style='margin-top:300px;font-size:46px;color:inherit;font-weight:700'>{vor}</p>
<div class='big t' style='font-size:230px;margin:30px 0 40px'>{zahl}</div>
<p class='sub' style='font-size:44px'>{nach}</p>
{foot('')}</div>"""

def liste_pin(label, title, items, navy=False):
    lis = ''.join(f"<li><span>{i+1:02d}</span>{html.escape(x)}</li>" for i, x in enumerate(items))
    return f"""<div class='pad {'navy' if navy else ''}' style='height:100%'>
<div class='label'>{label}</div>
<h1 style='font-size:88px;margin:40px 0 50px'>{title}</h1>
<ol class='list'>{lis}</ol>
{foot('')}</div>"""

def text_pin(label, title, sub, navy=False):
    return f"""<div class='pad {'navy' if navy else ''}' style='height:100%'>
<div class='label'>{label}</div>
<h1 style='font-size:118px;margin:330px 0 60px'>{title}</h1>
<p class='sub' style='font-size:44px;max-width:780px'>{sub}</p>
{foot('')}</div>"""

PINS = [
 # (datei, html, titel, beschreibung, board, ziel)
 ("01-tracker-2027", tracker_pin("Kostenlos zum Ausdrucken", "52-Wochen-<span class='t'>Challenge</span> 2027", "Tracker gratis"),
  "52-Wochen-Challenge 2027: Tracker zum Ausdrucken (kostenlos)",
  "Mit 1 € anfangen, jede Woche einen Euro mehr – nach einem Jahr hast du 1.378 € gespart. Hol dir den kostenlosen Tracker für 2027 mit allen 52 Wochen, Datum und Kästchen zum Abhaken. #sparchallenge #geldsparen #52wochenchallenge",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("02-1-euro-1378", zahl_pin("52-Wochen-Challenge", "Mit 1 € anfangen.<br>Mit", "1.378 €", "aufhören. Jede Woche einen Euro mehr – ein Jahr lang.", navy=True),
  "Mit 1 € anfangen, mit 1.378 € aufhören – die 52-Wochen-Challenge",
  "So funktioniert die 52-Wochen-Spar-Challenge: Woche 1 sparst du 1 €, Woche 52 sparst du 52 €. Ergebnis: 1.378 € in einem Jahr. Mit Rechnung, Varianten und kostenlosem Tracker. #geldsparen #sparen #sparchallenge",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("03-rueckwaerts", text_pin("52-Wochen-Challenge", "Spar <span class='t'>rückwärts</span>.", "Start mit 52 €, Ende mit 1 €. Gleiche 1.378 € – aber der Dezember wird leicht."),
  "Die 52-Wochen-Challenge rückwärts: so wird der Dezember leicht",
  "Bei der klassischen 52-Wochen-Challenge kommen die größten Beträge vor Weihnachten. Rückwärts sparst du im Januar viel und im Dezember wenig – gleiches Ergebnis: 1.378 €. #52wochenchallenge #sparchallenge #geldsparen",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("04-wohin-mit-dem-geld", text_pin("52-Wochen-Challenge", "Wohin mit dem <span class='t'>Challenge-Geld?</span>", "Nicht ins Sparschwein. Warum ein eigenes Konto der Trick ist, mit dem du durchhältst.", navy=True),
  "52-Wochen-Challenge: Wohin mit dem gesparten Geld?",
  "Sparschwein, Girokonto oder Tagesgeld? Warum dein Challenge-Geld auf ein eigenes Konto gehört – und worauf du beim Vergleich achten solltest. #geldsparen #notgroschen #sparchallenge",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("05-doppelt-2756", zahl_pin("Für Fortgeschrittene", "Die 52-Wochen-Challenge doppelt:", "2.756 €", "2 € in Woche 1, 104 € in Woche 52. Für alle mit kleinem Polster."),
  "52-Wochen-Challenge doppelt: 2.756 € in einem Jahr sparen",
  "Die doppelte Variante der 52-Wochen-Challenge: Jeder Wochenbetrag mal zwei. Ergebnis nach einem Jahr: 2.756 €. Mit kostenlosem Tracker zum Ausdrucken. #sparchallenge #geldsparen #sparen",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("06-vorlage-kostenlos", tracker_pin("Spar-Challenge Vorlage", "Gratis-<span class='t'>Vorlage</span> zum Abhaken", "52 Wochen · 1.378 €"),
  "Spar-Challenge Vorlage kostenlos zum Ausdrucken (2027)",
  "Kostenlose Spar-Challenge-Vorlage für 2027: 52 Wochen mit Beträgen, Datum und laufender Summe. Ausdrucken, an den Kühlschrank hängen, abhaken. #sparchallengevorlage #geldsparen #budget",
  "52-Wochen-Challenge", "/52-wochen-challenge/"),
 ("07-sieben-challenges", liste_pin("Spar-Challenges 2027", "7 Spar-Challenges, die <span class='t'>funktionieren</span>", ["Kleingeld-Challenge", "5-Euro-Schein-Challenge", "1-Prozent-Challenge", "52-Wochen-Challenge", "30 Tage No-Spend", "100 Umschläge", "Abo-Challenge"]),
  "7 Spar-Challenges für 2027 – welche passt zu dir?",
  "Von der Kleingeld-Challenge bis zum No-Spend-Monat: sieben Spar-Challenges im Vergleich mit Dauer, Ergebnis und Aufwand. Finde die, die zu deinem Budget passt. #sparchallenge #geldsparen #sparen",
  "Spar-Challenges", "/spar-challenges/"),
 ("08-no-spend-regeln", liste_pin("30-Tage-Challenge", "No-Spend-Monat: <span class='t'>die Regeln</span>", ["Vorher festlegen, was nötig ist", "Miete & Lebensmittel: ja", "Lieferdienst & Shopping: Pause", "Fast-Käufe aufschreiben", "Rest am Ende überweisen"], navy=True),
  "30-Tage-No-Spend-Challenge: die Regeln",
  "Einen Monat nur das Nötigste ausgeben: So funktioniert die No-Spend-Challenge, was erlaubt ist und warum die Liste der Fast-Käufe das Spannendste ist. #nospendchallenge #geldsparen #sparchallenge",
  "Spar-Challenges", "/spar-challenges/"),
 ("09-kleingeld", text_pin("Spar-Challenge für Anfänger", "Jede <span class='t'>Münze</span> zählt.", "Die Kleingeld-Challenge: Wechselgeld abends ins Glas, einmal im Monat aufs Sparkonto."),
  "Kleingeld-Challenge: die einfachste Spar-Challenge für Anfänger",
  "Wechselgeld sammeln, einmal im Monat zählen und überweisen: Die Kleingeld-Challenge merkst du kaum – und siehst trotzdem, wie das Glas voller wird. #sparchallenge #geldsparen #sparentipps",
  "Spar-Challenges", "/spar-challenges/"),
 ("10-100-umschlaege", zahl_pin("100-Umschläge-Challenge", "100 Umschläge, 100 Tage:", "5.050 €", "Ehrlich: Das ist viel. So rechnest du vorher nach – und so geht es langsamer.", navy=True),
  "100-Umschläge-Challenge: so funktioniert sie (5.050 €)",
  "100 nummerierte Umschläge, jeden Tag einer: Nach 100 Tagen hast du 5.050 € gespart. So funktioniert die 100-Envelope-Challenge – und die machbare Variante mit 2–3 Umschlägen pro Woche. #100umschlägechallenge #cashstuffing #sparchallenge",
  "Spar-Challenges", "/spar-challenges/"),
 ("11-5-euro-schein", text_pin("Spar-Challenge", "Jeder <span class='t'>5er</span> bleibt.", "Die 5-Euro-Schein-Challenge: Jeder Fünfer im Portemonnaie wandert in den Umschlag. Wie viel es wird, ist Zufall."),
  "5-Euro-Schein-Challenge: jeder Fünfer bleibt",
  "Jeder 5-Euro-Schein, den du bekommst, wird gespart. Einfach, spannend und perfekt für alle, die gern bar zahlen. #sparchallenge #geldsparen #sparentipps",
  "Spar-Challenges", "/spar-challenges/"),
 ("12-abo-challenge", text_pin("Ein Abend, dauerhaft weniger", "Die <span class='t'>Abo</span>-Challenge.", "Drei Monate Kontoauszüge, ein Textmarker, alles kündigen, was du nicht nutzt. Die Ersparnis kommt jeden Monat wieder.", navy=True),
  "Abo-Challenge: ein Abend, dauerhaft weniger Fixkosten",
  "Streaming, Apps, Fitnessstudio: Geh einmal deine Kontoauszüge durch und kündige alles, was du in vier Wochen nicht genutzt hast. Die einfachste Spar-Challenge mit Dauerwirkung. #fixkostensenken #geldsparen #sparchallenge",
  "Spar-Challenges", "/spar-challenges/"),
]

def main():
    out = os.path.join(HERE, 'png'); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
        for name, body, *_ in PINS:
            pg.set_content(f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(250)
            pg.screenshot(path=os.path.join(out, name + '.png'))
        b.close()
    with open(os.path.join(HERE, 'pins.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['datei', 'titel', 'beschreibung', 'board', 'link', 'alt_text'])
        for name, _, titel, beschr, board, ziel in PINS:
            w.writerow([f'png/{name}.png', titel, beschr, board, SITE + ziel, titel])

if __name__ == '__main__':
    main()

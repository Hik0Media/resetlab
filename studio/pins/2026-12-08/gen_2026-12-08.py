"""Pins 08.12.2026 (Sparvorsaetze 2027 -> Etsy). Nutzt CSS/Logo/Fonts aus pins/gen_pins.py.
Rendert mit lokalem Chrome headless (kein playwright noetig).
Aufruf: python gen_2026-12-08.py
"""
import csv, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
GEN = os.path.join(ROOT, 'pins', 'gen_pins.py')
ns = {'__file__': GEN, '__name__': 'gen_pins_lib'}
exec(open(GEN, encoding='utf-8').read().replace('from playwright.sync_api import sync_playwright', ''), ns)
CSS, ICON = ns['CSS'] + '.navy .foot img{filter:invert(1);mix-blend-mode:screen;opacity:1}', ns['ICON']
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PROD = os.path.join(ROOT, 'studio', 'produkte')
MEDIA = 'https://roadmapforyourfuture.de/img/pins/'
BOARD = 'Spar-Challenges & Vorlagen'

def uri(p):
    return 'file:///' + p.replace('\\', '/')

def a4(slug, w, extra=''):
    """A4-Seite 1 aus etsy-3.jpg (Blatt bei x180 y880, 760 breit, 1075 hoch im 2000er Bild)."""
    s = w / 760
    h = round(1075 * s)
    img = uri(os.path.join(PROD, slug, 'etsy-3.jpg'))
    return (f"<div style='position:absolute;width:{w}px;height:{h}px;overflow:hidden;background:#fff;{extra}'>"
            f"<img src='{img}' style='position:absolute;width:{round(2000*s)}px;left:{-round(180*s)}px;top:{-round(880*s)}px'></div>")

def foot(navy=False):
    return (f"<div class='foot'><span class='b'><img src='{ICON}'>RESET LAB</span><span>Etsy · ResetLabDE</span></div>")

# Pin 1: Kalenderblatt "Start 04.01.2027" + Vorlage rechts angeschnitten (Creme)
PIN1 = f"""<div class='pad' style='height:100%'>
<div class='label'>Sparvorsatz 2027</div>
<h1 style='font-size:104px;margin:40px 0 0'>Dein Plan<br>für <span class='t'>2027</span><br>steht schon.</h1>
<div style='position:absolute;left:84px;top:610px;width:400px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(26,43,95,.45);transform:rotate(-3deg)'>
 <div style='background:#1A2B5F;color:#F2EDE8;font-size:30px;font-weight:800;letter-spacing:.22em;padding:22px 30px'>JANUAR 2027</div>
 <div style='padding:20px 30px 34px'><div class='big' style='font-size:210px;color:#1A2B5F'>04</div>
 <div style='font-size:34px;font-weight:700;margin-top:12px'>Montag · Woche 1</div>
 <div style='font-size:30px;color:#5B6585;margin-top:8px'>Start mit 1 €</div></div></div>
{a4('52-wochen-challenge-2027', 520, 'right:-80px;top:560px;transform:rotate(5deg);box-shadow:0 40px 80px -30px rgba(26,43,95,.5)')}
<div class='chip' style='position:absolute;left:84px;top:1130px'>52-Wochen-Challenge · A4 + A6</div>
{foot()}</div>"""

# Pin 2: Drei Schritte oben (weiss), Vorlage gross unten auf Navy
STEPS = [('01', 'Ziehen', 'einen Umschlag von 1 bis 100'), ('02', 'Füllen', 'genau diesen Betrag'), ('03', 'Abstreichen', 'Feld auf der Vorlage')]
steps = ''.join(f"<div style='flex:1;border-top:4px solid #D4896A;padding-top:18px'><div style='font-size:28px;font-weight:800;color:#B86E50'>{n}</div>"
                f"<div style='font-size:44px;font-weight:800;letter-spacing:-.02em;margin:6px 0 8px'>{t}</div><div style='font-size:26px;color:#5B6585;line-height:1.3'>{d}</div></div>" for n, t, d in STEPS)
PIN2 = f"""<div style='position:absolute;inset:0;background:#fff'></div>
<div style='position:absolute;left:0;right:0;top:690px;bottom:0;background:#1A2B5F'></div>
<div class='pad' style='position:relative;height:100%'>
<div class='label'>Sparvorsatz 2027 · Umschlagmethode</div>
<h1 style='font-size:96px;margin:36px 0 50px'>100 Umschläge.<br><span class='t'>Dein Tempo.</span></h1>
<div style='display:flex;gap:34px'>{steps}</div>
{a4('100-umschlaege-challenge', 600, 'left:200px;top:770px;transform:rotate(-2deg);box-shadow:0 40px 80px -20px rgba(0,0,0,.6);height:560px')}
<div class='chip' style='position:absolute;right:84px;top:1180px;transform:rotate(3deg)'>Reihenfolge frei</div>
<div class='navy' style='background:none'>{foot(True)}</div></div>"""

# Pin 3: Navy, 12-Monats-Raster mit Dezember-Ziel, Formel, Vorlage klein
MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
tiles = ''.join(
    (f"<div style='background:#D4896A;color:#1A2B5F;border-radius:10px;padding:16px 18px;font-size:30px;font-weight:800'>{m}<div style='font-size:22px;font-weight:700;margin-top:26px'>Geschenke</div></div>"
     if m == 'Dez' else
     f"<div style='border:2px solid rgba(242,237,232,.35);border-radius:10px;padding:16px 18px;font-size:30px;font-weight:700'>{m}<div style='width:30px;height:30px;border:3px solid #D4896A;border-radius:5px;margin-top:22px'></div></div>")
    for m in MON)
PIN3 = f"""<div class='pad navy' style='height:100%'>
<div class='label'>Sinking Funds · Spartopf</div>
<h1 style='font-size:100px;margin:40px 0 50px'>Weihnachten 2027?<br><span class='t'>Ab Januar</span> ansparen.</h1>
<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:14px;width:832px'>{tiles}</div>
<p class='sub' style='margin-top:44px;font-size:36px;max-width:470px;color:#F2EDE8;font-weight:600'>Budget ÷ Monate bis Dezember = <span class='t'>deine Rate.</span><br><span style='color:#C4CADD;font-weight:500'>Jeden Monat zurücklegen, Kästchen abhaken.</span></p>
{a4('sinking-funds-spartoepfe', 290, 'right:100px;top:930px;transform:rotate(4deg);box-shadow:0 40px 80px -20px rgba(0,0,0,.6)')}
{foot(True)}</div>"""

def link(slug, lid, nr):
    return f'https://www.etsy.com/de/listing/{lid}?utm_source=pinterest&utm_medium=pin&utm_campaign={slug}&utm_content=2026-12-08-pin-{nr}'

PINS = [
 ('pin-1', PIN1,
  'Sparvorsatz 2027: 52-Wochen-Challenge zum Ausdrucken – Start am Montag, 04.01.2027',
  'Dein Sparvorsatz für 2027 bekommt einen festen Termin: Die 52-Wochen-Challenge startet am Montag, 04.01.2027. In Woche 1 legst du 1 € zurück, danach jede Woche einen Euro mehr. Alle Wochen 2027 stehen schon mit Datum drin, dazu die Varianten rückwärts und doppelt. Deutsch, A4 + A6 für den Budget-Binder, PDF zum Ausdrucken. #sparvorsatz #sparchallenge #52wochenchallenge #geldsparen',
  'Kalenderblatt Januar 2027 mit dem Datum Montag, 4. Januar, Woche 1, Start mit 1 Euro, daneben die ausgedruckte Vorlage 52-Wochen-Challenge 2027 von RESET LAB',
  link('52-wochen-challenge-2027', '4626748333', 1), 'sparvorsatz 2027,52 wochen challenge,spar challenge,geld sparen'),
 ('pin-2', PIN2,
  '100-Umschläge-Challenge: ziehen, füllen, abstreichen – Sparvorsatz 2027 zum Ausdrucken',
  'Sparvorsatz 2027 mit der Umschlagmethode: Nummeriere 100 Umschläge von 1 bis 100, zieh einen, steck genau diesen Betrag hinein und streich das Feld auf der Vorlage durch. Die Reihenfolge bestimmst du selbst, das Tempo auch. Die Vorlage hat 100 Felder von 1 € bis 100 € und eine ehrliche Anleitung mit Tempo-Tipp. Deutsch, A4 + A6 für den Budget-Binder, PDF zum Ausdrucken. #100umschlägechallenge #umschlagmethode #cashstuffing #sparvorsatz',
  'Drei Schritte der 100-Umschläge-Challenge – ziehen, füllen, abstreichen – über der ausgedruckten Vorlage mit 100 Feldern von 1 bis 100 Euro von RESET LAB',
  link('100-umschlaege-challenge', '4626752125', 2), '100 umschläge challenge,umschlagmethode,cash stuffing,sparvorsatz 2027'),
 ('pin-3', PIN3,
  'Weihnachten 2027 ab Januar ansparen – Sinking Funds Spartöpfe zum Ausdrucken',
  'Die Geschenke kommen jedes Jahr im Dezember – die Ausgabe muss trotzdem nicht auf einmal kommen. Leg im Januar einen Spartopf „Weihnachten 2027“ an: Budget festlegen, durch die Monate bis Dezember teilen, jeden Monat die Rate zurücklegen und abhaken. Die Vorlage hat 6 Spartöpfe mit Ziel, Betrag, Datum und Rate, 20 Kästchen pro Topf und ein Rechenbeispiel. Deutsch, A4 + A6, PDF zum Ausdrucken. #sinkingfunds #weihnachtsbudget #spartöpfe #budgetbinder',
  'Raster mit den zwölf Monaten 2027 zum Abhaken, der Dezember als Ziel „Geschenke“ hervorgehoben, Formel Budget geteilt durch Monate gleich Rate und die Sinking-Funds-Vorlage von RESET LAB',
  link('sinking-funds-spartoepfe', '4626752329', 3), 'sinking funds,weihnachten sparen,spartöpfe,budget binder'),
]

def render(name, body):
    htm = os.path.join(HERE, f'_{name}.html')
    with open(htm, 'w', encoding='utf-8') as f:
        f.write(f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
    png = os.path.join(HERE, name + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--force-device-scale-factor=1', '--window-size=1000,1500', '--virtual-time-budget=3000',
                    f'--screenshot={png}', uri(htm)], check=True, capture_output=True)
    os.remove(htm)

def main():
    for name, body, *_ in PINS:
        assert len(PINS[[p[0] for p in PINS].index(name)][2]) <= 100
        render(name, body)
    with open(os.path.join(HERE, 'pins.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['datei', 'titel', 'beschreibung', 'board', 'link', 'alt_text'])
        for name, _, t, d, alt, l, _k in PINS:
            assert len(t) <= 100 and len(d) <= 500 and len(alt) <= 500, name
            w.writerow([name + '.png', t, d, BOARD, l, alt])
    with open(os.path.join(HERE, 'pinterest-upload.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords'])
        for name, _, t, d, alt, l, k in PINS:
            w.writerow([t, MEDIA + f'2026-12-08-{name}.png', BOARD, '', d, l, '', k])
    for name, _, t, d, alt, *_ in PINS:
        print(name, len(t), len(d), len(alt))

if __name__ == '__main__':
    main()

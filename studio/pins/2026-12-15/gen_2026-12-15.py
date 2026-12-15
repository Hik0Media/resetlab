"""Pins 15.12.2026 (Paket 1, KW 51). Nutzt CSS/Logo/Fonts aus pins/gen_pins.py, Hilfen wie gen_2026-12-08.py.
Rendert mit lokalem Chrome headless. Aufruf: python gen_2026-12-15.py [pin-1 pin-4 ...]  (ohne Argument alle Pins; CSVs immer komplett)
Layouts: 1 Register (creme) · 2 Kalender (navy) · 3 Ticket (weiss/terrakotta) · 4 Freebie-Band (navy/creme) · 5 Tabelle (weiss)
"""
import calendar, csv, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
GEN = os.path.join(ROOT, 'pins', 'gen_pins.py')
ns = {'__file__': GEN, '__name__': 'gen_pins_lib'}
exec(open(GEN, encoding='utf-8').read().replace('from playwright.sync_api import sync_playwright', ''), ns)
CSS = ns['CSS'] + '.navy .foot img{filter:invert(1);mix-blend-mode:screen;opacity:1}'
ICON, TRACKER = ns['ICON'], ns['TRACKER']
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PROD = os.path.join(ROOT, 'studio', 'produkte')
MEDIA = 'https://roadmapforyourfuture.de/img/pins/'
BOARD = 'Spar-Challenges & Vorlagen'
DATUM = '2026-12-15'


def uri(p):
    return 'file:///' + p.replace('\\', '/')


def a4(slug, w, extra=''):
    """A4-Seite aus etsy-3.jpg (Blatt bei x180 y880, 760 breit, 1075 hoch im 2000er Bild)."""
    s = w / 760
    h = round(1075 * s)
    img = uri(os.path.join(PROD, slug, 'etsy-3.jpg'))
    return (f"<div style='position:absolute;width:{w}px;height:{h}px;overflow:hidden;background:#fff;{extra}'>"
            f"<img src='{img}' style='position:absolute;width:{round(2000*s)}px;left:{-round(180*s)}px;top:{-round(880*s)}px'></div>")


def foot(rechts='Etsy · ResetLabDE'):
    return f"<div class='foot'><span class='b'><img src='{ICON}'>RESET LAB</span><span>{rechts}</span></div>"


SITE = 'roadmapforyourfuture.de'
MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']

# Pin 1 – Register: Monatsseite gerade, zwei Blätter dahinter, Monatsreiter rechts (creme)
tabs = ''.join(
    f"<div style='height:52px;border-radius:0 8px 8px 0;display:flex;align-items:center;padding-left:16px;font-size:22px;font-weight:800;"
    f"{'background:#D4896A;color:#1A2B5F;width:112px' if i == 0 else 'background:#1A2B5F;color:#F2EDE8;width:96px'}'>{m}</div>"
    for i, m in enumerate(MON))
PIN1 = f"""<div class='pad' style='height:100%'>
<div class='label'>Haushaltsbuch 2027</div>
<h1 style='font-size:96px;margin:40px 0 0'>Jeder Monat 2027<br>auf <span class='t'>einer<br>A4&#8209;Seite.</span></h1>
<div style='position:absolute;left:150px;top:520px;width:580px;height:820px;background:#fff;transform:rotate(-5deg);box-shadow:0 20px 40px -25px rgba(26,43,95,.4)'></div>
<div style='position:absolute;left:130px;top:510px;width:580px;height:820px;background:#fff;transform:rotate(-2.5deg);box-shadow:0 20px 40px -25px rgba(26,43,95,.4)'></div>
{a4('haushaltsbuch-monat-2027', 580, 'left:110px;top:500px;box-shadow:0 40px 80px -30px rgba(26,43,95,.55)')}
<div style='position:absolute;left:690px;top:520px;display:flex;flex-direction:column;gap:9px'>{tabs}</div>
<div class='chip' style='position:absolute;left:84px;top:1250px;transform:rotate(-2deg)'>Plan · Ist · Saldo · auch in A6</div>
{foot()}</div>"""

# Pin 2 – Kalender Januar 2027 mit Kästchen (navy). 01.01.2027 = Freitag.
erster = calendar.weekday(2027, 1, 1)  # 4 = Freitag
assert erster == 4 and calendar.monthrange(2027, 1)[1] == 31
kopf = ''.join(f"<div style='font-size:22px;font-weight:800;letter-spacing:.12em;color:#D4896A;text-align:center'>{d}</div>" for d in ['MO', 'DI', 'MI', 'DO', 'FR', 'SA', 'SO'])
zellen = "<div></div>" * erster + ''.join(
    f"<div style='height:96px;border:2px solid rgba(242,237,232,.35);border-radius:10px;padding:10px 12px;position:relative;font-size:28px;font-weight:800'>{t}"
    f"<div style='position:absolute;right:10px;bottom:10px;width:26px;height:26px;border:3px solid #D4896A;border-radius:5px'></div></div>"
    for t in range(1, 32))
PIN2 = f"""<div class='pad navy' style='height:100%'>
<div class='label'>No-Spend-Januar 2027</div>
<h1 style='font-size:104px;margin:40px 0 24px'>31 Tage.<br><span class='t'>Nur das Nötigste.</span></h1>
<p class='sub' style='font-size:34px;margin-bottom:44px'>Miete, Rechnungen, Lebensmittel: ja.<br>Alles andere hat einen Monat Pause.</p>
<div style='display:grid;grid-template-columns:repeat(7,1fr);gap:10px;width:832px'>{kopf}{zellen}</div>
<div class='chip' style='position:absolute;right:84px;top:1240px;transform:rotate(3deg)'>Jeden Tag ankreuzen</div>
{foot()}</div>"""

# Pin 3 – Ticket "Urlaub 2027" (weiss oben, terrakotta unten), Vorlage angeschnitten
felder = ''.join(f"<div style='border-bottom:2px solid #D9D1C7;padding:12px 0;font-size:28px;font-weight:700;display:flex;justify-content:space-between'><span style='color:#5B6585;font-weight:600'>{k}</span><span>{v}</span></div>"
                 for k, v in [('Ziel', 'Urlaub 2027'), ('Betrag', '______ €'), ('Bis', '______'), ('Rate pro Monat', '______ €')])
kaestchen = ''.join("<div style='width:34px;height:34px;border:3px solid #1A2B5F;border-radius:6px'></div>" for _ in range(20))
PIN3 = f"""<div style='position:absolute;inset:0;background:#fff'></div>
<div style='position:absolute;left:0;right:0;top:980px;bottom:0;background:#D4896A'></div>
<div class='pad' style='position:relative;height:100%'>
<div class='label'>Spartopf · Sinking Funds</div>
<h1 style='font-size:96px;margin:40px 0 50px'>Der Urlaub 2027<br>fängt im <span class='t'>Januar</span> an.</h1>
<div style='position:relative;width:832px;background:#F2EDE8;border-radius:18px;display:flex;box-shadow:0 30px 60px -30px rgba(26,43,95,.45);transform:rotate(-1.5deg)'>
 <div style='width:200px;background:#1A2B5F;color:#F2EDE8;border-radius:18px 0 0 18px;padding:30px 24px;display:flex;flex-direction:column;justify-content:space-between'>
  <div style='font-size:22px;font-weight:800;letter-spacing:.2em'>SPAR-<br>TOPF</div>
  <div style='font-size:64px;font-weight:800;letter-spacing:-.04em;color:#D4896A;line-height:.95'>20<br><span style='font-size:22px;color:#F2EDE8;letter-spacing:.1em'>KÄSTCHEN</span></div></div>
 <div style='flex:1;padding:24px 34px 30px;border-left:4px dashed #D9D1C7'>{felder}
  <div style='display:grid;grid-template-columns:repeat(10,34px);gap:12px;margin-top:24px'>{kaestchen}</div></div></div>
{a4('sinking-funds-spartoepfe', 430, 'left:84px;top:1040px;height:300px;transform:rotate(-3deg);box-shadow:0 40px 80px -20px rgba(26,43,95,.5)')}
<div class='chip' style='position:absolute;right:84px;top:1110px;background:#1A2B5F;color:#F2EDE8;transform:rotate(3deg)'>6 Spartöpfe · A4 + A6</div>
<div style='position:absolute;right:84px;top:1210px;font-size:30px;font-weight:700;color:#1A2B5F;text-align:right;line-height:1.3'>Betrag ÷ Monate<br>= deine Rate</div>
{foot()}</div>"""

# Pin 4 – Freebie-Band: navy oben, Tracker gross angeschnitten auf creme, runder Gratis-Sticker
PIN4 = f"""<div style='position:absolute;left:0;right:0;top:0;height:640px;background:#1A2B5F'></div>
<div class='pad' style='position:relative;height:100%;color:#F2EDE8'>
<div class='label'>Kostenlos zum Ausdrucken</div>
<h1 style='font-size:100px;margin:40px 0 26px'>Dein 52-Wochen-<br>Tracker für <span style='color:#D4896A'>2027</span></h1>
<p style='font-size:34px;font-weight:600;color:#C4CADD'>Alle 52 Wochen mit Montags-Datum.<br>Start am 04.01.2027.</p>
<div style='position:absolute;left:84px;top:560px;width:832px;height:720px;overflow:hidden;background:#fff;border-radius:8px;box-shadow:0 40px 80px -30px rgba(26,43,95,.55)'>
 <img src='{TRACKER}' style='position:absolute;width:832px;left:0;top:-104px'></div>
<div style='position:absolute;right:50px;top:500px;width:200px;height:200px;border-radius:50%;background:#D4896A;color:#1A2B5F;display:flex;align-items:center;justify-content:center;text-align:center;font-size:36px;font-weight:800;line-height:1.05;transform:rotate(10deg);box-shadow:0 20px 40px -20px rgba(0,0,0,.5)'>Gratis-<br>PDF</div>
<div style='color:#1A2B5F'>{foot(SITE)}</div></div>"""

# Pin 5 – Tabelle: 7 Challenges mit Dauer und Aufwand (Werte aus content/themen/spar-challenges.md)
CH = [('Kleingeld', 'offen', 'sehr gering', 1), ('5-Euro-Schein', 'offen', 'gering', 2), ('1 Prozent', '12 Monate', 'gering', 2),
      ('52 Wochen', '1 Jahr', 'mittel', 3), ('No-Spend', '1 Monat', 'mittel bis hoch', 4), ('100 Umschläge', '100 Tage', 'hoch', 5),
      ('Abo-Check', '1 Abend', 'gering', 2)]
CH.sort(key=lambda c: c[3])


def punkte(n):
    voll = "<div style='width:24px;height:24px;border-radius:50%;background:#D4896A'></div>"
    leer = "<div style='width:24px;height:24px;border-radius:50%;border:3px solid #D9D1C7'></div>"
    return voll * n + leer * (5 - n)


rows = ''.join(
    f"<div style='display:grid;grid-template-columns:320px 190px 1fr;align-items:center;padding:20px 0;border-bottom:2px solid #D9D1C7'>"
    f"<div style='font-size:38px;font-weight:800;letter-spacing:-.02em'>{n}</div><div style='font-size:28px;color:#5B6585;font-weight:600'>{d}</div>"
    f"<div style='display:flex;gap:6px;align-items:center'>{punkte(s)}"
    f"<span style='font-size:22px;color:#5B6585;margin-left:8px;white-space:nowrap'>{a}</span></div></div>"
    for n, d, a, s in CH)
PIN5 = f"""<div style='position:absolute;inset:0;background:#fff'></div>
<div class='pad' style='position:relative;height:100%'>
<div class='label'>Spar-Challenges 2027</div>
<h1 style='font-size:92px;margin:40px 0 44px'>7 Challenges.<br><span class='t'>Sortiert nach Aufwand.</span></h1>
<div style='display:grid;grid-template-columns:320px 190px 1fr;font-size:22px;font-weight:800;letter-spacing:.18em;color:#B86E50;padding-bottom:10px;border-bottom:4px solid #1A2B5F'>
<div>CHALLENGE</div><div>DAUER</div><div>AUFWAND</div></div>{rows}
<div class='chip' style='position:absolute;left:84px;top:1250px'>Vergleich + Gratis-Tracker</div>
{foot(SITE)}</div>"""


def etsy(slug, lid, nr):
    return f'https://www.etsy.com/de/listing/{lid}?utm_source=pinterest&utm_medium=pin&utm_campaign={slug}&utm_content={DATUM}-pin-{nr}'


def seite(pfad, slug, nr):
    return f'https://roadmapforyourfuture.de/{pfad}/?utm_source=pinterest&utm_medium=pin&utm_campaign={slug}&utm_content={DATUM}-pin-{nr}'


PINS = [
 ('pin-1', PIN1,
  'Haushaltsbuch 2027 zum Ausdrucken: jeder Monat auf einer A4-Seite – Plan, Ist und Saldo',
  'Jeder Monat auf einer A4-Seite, und du siehst, wohin dein Geld 2027 geht. Das Haushaltsbuch 2027 hat für alle 12 Monate Kalender, Einnahmen, Fixkosten, variable Ausgaben und Sparen, jeweils Plan und Ist nebeneinander, dazu den Saldo am Monatsende und eine Jahresübersicht. Mit Anleitung und Rechenbeispiel. Deutsch, PDF zum Ausdrucken. A4: ein Blatt pro Monat (14 Seiten), A6 für den Budget-Binder (27 Seiten, 2 Seiten pro Monat). #haushaltsbuch #haushaltsbuch2027 #budgetplaner #budgetbinder',
  'A4-Monatsseite Januar 2027 aus dem Haushaltsbuch 2027 von RESET LAB mit Einnahmen, Fixkosten, variablen Ausgaben, Sparen und Saldo, dahinter weitere Blätter und Monatsreiter von Januar bis Dezember',
  etsy('haushaltsbuch-monat-2027', '4635954532', 1), 'haushaltsbuch 2027,haushaltsbuch vorlage,budgetplaner,budget binder'),
 ('pin-2', PIN2,
  'No-Spend-Januar 2027: 31 Tage nur das Nötigste – Tracker zum Ausdrucken',
  'Nach den Feiertagen einen Monat Pause für Spontankäufe: Beim No-Spend-Januar gibst du nur Geld für das Nötigste aus – Miete, Rechnungen, Lebensmittel, Medikamente. Alles andere wartet. Auf der Vorlage kreuzt du jeden Tag ohne Extra-Ausgabe an, notierst, was du nicht ausgegeben hast, legst eigene Regeln fest und ziehst am Monatsende Bilanz. Für jeden Monat nutzbar. Deutsch, A4 + A6, PDF zum Ausdrucken. #nospendchallenge #nospendjanuar #sparchallenge #geldsparen',
  'Kalender Januar 2027 mit 31 Tagen und je einem Kästchen zum Ankreuzen auf dunkelblauem Grund, Überschrift 31 Tage, nur das Nötigste, für die No-Spend-Vorlage von RESET LAB',
  etsy('no-spend-monat', '4626750021', 2), 'no spend challenge,no spend januar,spar challenge,geld sparen'),
 ('pin-3', PIN3,
  'Urlaub 2027 ab Januar ansparen – Spartopf-Vorlage (Sinking Funds) zum Ausdrucken',
  'Statt die Reise im Sommer auf einmal zu bezahlen, legst du ab Januar jeden Monat einen festen Betrag in den Spartopf „Urlaub 2027“: Ziel und Betrag eintragen, durch die Monate bis zur Reise teilen, Rate zurücklegen, Kästchen abhaken. Die Vorlage hat 6 Spartöpfe mit Ziel, Betrag, Datum und Rate, 20 Kästchen pro Topf und ein Rechenbeispiel – Platz auch für Auto, Geschenke oder Versicherungen. Deutsch, A4 + A6, PDF. #sinkingfunds #urlaubsparen #spartöpfe #budgetbinder',
  'Spartopf-Karte im Stil eines Reisetickets mit den Feldern Ziel Urlaub 2027, Betrag, Bis und Rate pro Monat und 20 Kästchen zum Abhaken, darunter die Sinking-Funds-Vorlage von RESET LAB',
  etsy('sinking-funds-spartoepfe', '4626752329', 3), 'sinking funds,urlaub sparen,spartöpfe,budget binder'),
 ('pin-4', PIN4,
  '52-Wochen-Challenge 2027: kostenloser Tracker zum Ausdrucken – Start am 04.01.2027',
  'Dein Sparvorsatz für 2027 auf einem Blatt: Der kostenlose Tracker zur 52-Wochen-Challenge hat alle 52 Wochen mit dem Montags-Datum für 2027, den Betrag pro Woche und ein Kästchen zum Abhaken. Woche 1 startet am 04.01.2027 mit 1 €, danach jede Woche einen Euro mehr. Auf Seite 2: Varianten, drei Regeln zum Durchhalten und Platz für dein Sparziel. Das PDF bekommst du gratis per E-Mail. #52wochenchallenge #sparchallenge #sparvorsatz #geldsparen',
  'Ausschnitt aus dem kostenlosen Tracker 52-Wochen-Challenge 2027 mit Kalenderwochen, Datum, Betrag und Kästchen zum Abhaken, darüber die Überschrift Dein 52-Wochen-Tracker für 2027 und ein Sticker Gratis-PDF',
  seite('52-wochen-challenge', '52-wochen-challenge', 4), '52 wochen challenge,sparvorsatz 2027,spar challenge,tracker kostenlos'),
 ('pin-5', PIN5,
  '7 Spar-Challenges für 2027 im Überblick – sortiert nach Aufwand: welche passt zu dir?',
  'Kleingeld, 5-Euro-Schein, 1 Prozent, 52 Wochen, No-Spend, 100 Umschläge oder Abo-Check: sieben Spar-Challenges im Vergleich, mit Dauer, Aufwand und für wen sie passen. Von fast unmerklich bis fordernd – such dir die aus, die zu deinem Alltag und deinem Budget passt, und starte am 04.01.2027. Mit ehrlichen Hinweisen zu jeder Challenge und dem kostenlosen 52-Wochen-Tracker. #sparchallenge #sparchallenges #geldsparen #sparvorsatz2027',
  'Tabelle mit sieben Spar-Challenges von Kleingeld bis 100 Umschläge, je mit Dauer und Aufwand als Punkte von eins bis fünf, Überschrift 7 Challenges, sortiert nach Aufwand',
  seite('spar-challenges', 'spar-challenges', 5), 'spar challenges,sparvorsatz 2027,geld sparen,52 wochen challenge'),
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
    for name, body, t, d, alt, *_ in PINS:
        assert len(t) <= 100 and len(d) <= 500 and len(alt) <= 500, name
        if not sys.argv[1:] or name in sys.argv[1:]:
            render(name, body)
    with open(os.path.join(HERE, 'pins.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['datei', 'titel', 'beschreibung', 'board', 'link', 'alt_text'])
        for name, _, t, d, alt, l, _k in PINS:
            w.writerow([name + '.png', t, d, BOARD, l, alt])
    with open(os.path.join(HERE, 'pinterest-upload.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords'])
        for name, _, t, d, alt, l, k in PINS:
            w.writerow([t, MEDIA + f'{DATUM}-{name}.png', BOARD, '', d, l, '', k])
    for name, _, t, d, alt, *_ in PINS:
        print(name, len(t), len(d), len(alt))


if __name__ == '__main__':
    main()

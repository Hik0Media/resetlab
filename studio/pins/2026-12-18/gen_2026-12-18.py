"""Pins 18.12.2026 (Paket 2b, KW 51): Strom/Gas-Themenseite und Etsy Fixkosten-Check 2027.
Nutzt CSS/Logo/Fonts aus pins/gen_pins.py, Aufbau wie gen_2026-12-15.py. Rendert mit lokalem Chrome headless,
Produktseiten werden mit pymupdf aus dem A4-PDF gerendert (temporaer, danach geloescht).
Aufruf: python gen_2026-12-18.py [pin-15 ...]  (ohne Argument alle Pins; CSVs immer komplett)
Layouts: 15 Blatt + Sticker (creme) · 16 Brief mit Markierungen (navy) · 17 Band + Ausschnitt (weiss/terrakotta) · 18 Drei Schritte (creme)
Regeln Strom/Gas-Pins: keine Fristen, Prozente, Euro-Betraege, Markennamen auf dem Bild; „Werbung“ im Bild und in der Beschreibung
(Ziel-Seite enthaelt Partnerlinks).
"""
import csv, os, subprocess, sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
GEN = os.path.join(ROOT, 'pins', 'gen_pins.py')
ns = {'__file__': GEN, '__name__': 'gen_pins_lib'}
exec(open(GEN, encoding='utf-8').read().replace('from playwright.sync_api import sync_playwright', ''), ns)
CSS = ns['CSS'] + '.navy .foot img{filter:invert(1);mix-blend-mode:screen;opacity:1}'
ICON = ns['ICON']
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PDF = os.path.join(ROOT, 'studio', 'produkte', 'fixkosten-check-2027', 'fixkosten-check-2027-A4.pdf')
MEDIA = 'https://roadmapforyourfuture.de/img/pins/'
BOARD = 'Spar-Challenges & Vorlagen'
DATUM = '2026-12-18'
SITE = 'roadmapforyourfuture.de'
LID = '4642400501'  # studio/etsy/artikel.json -> artikel -> fixkosten-check-2027


def uri(p):
    return 'file:///' + p.replace('\\', '/')


def seite_png(nr):
    """Rendert A4-Seite nr (1-basiert) als PNG, 1600 px breit. Gibt Pfad zurueck."""
    p = os.path.join(HERE, f'_seite-{nr}.png')
    d = pymupdf.open(PDF)
    pg = d[nr - 1]
    pg.get_pixmap(matrix=pymupdf.Matrix(1600 / pg.rect.width, 1600 / pg.rect.width)).save(p)
    return p


def foot(rechts):
    return f"<div class='foot'><span class='b'><img src='{ICON}'>RESET LAB</span><span>{rechts}</span></div>"


WERBUNG = f"{SITE} · <span style='font-size:20px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;opacity:.75'>Werbung</span>"


def blatt(png, w, top_crop=0, h=None, extra=''):
    """A4-Seite als Blatt; top_crop/h in Anteilen der Seitenhoehe (A4 = 1 : 1,414)."""
    hs = round(w * 1.4142)
    hh = round(hs * h) if h else hs
    return (f"<div style='position:absolute;width:{w}px;height:{hh}px;overflow:hidden;background:#fff;{extra}'>"
            f"<img src='{uri(png)}' style='position:absolute;width:{w}px;left:0;top:{-round(hs * top_crop)}px'></div>")


def bodies(s1, s4):
    # Pin 15 – Blatt + Sticker (creme): Vertragsliste schraeg, runder Sticker „15 Vertraege“
    p15 = f"""<div class='pad' style='height:100%'>
<div class='label'>Fixkosten-Check 2027</div>
<h1 style='font-size:100px;margin:40px 0 0'>Alle Verträge<br>auf <span class='t'>einer Seite.</span></h1>
<div style='position:absolute;left:150px;top:560px;width:680px;height:820px;background:#fff;transform:rotate(-1deg);box-shadow:0 20px 40px -25px rgba(26,43,95,.4)'></div>
{blatt(s1, 680, 0, 0.86, 'left:120px;top:540px;transform:rotate(3deg);box-shadow:0 40px 80px -30px rgba(26,43,95,.55)')}
<div style='position:absolute;left:770px;top:390px;width:200px;height:200px;border-radius:50%;background:#D4896A;color:#1A2B5F;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(10deg);box-shadow:0 20px 40px -20px rgba(26,43,95,.5)'>
 <div style='font-size:84px;font-weight:800;letter-spacing:-.04em;line-height:.9'>15</div><div style='font-size:28px;font-weight:800'>Verträge</div></div>
<div class='chip' style='position:absolute;right:84px;top:1290px;background:#1A2B5F;color:#F2EDE8;transform:rotate(-2deg)'>+ Prüfkalender 2027 · A4 + A6</div>
{foot('Etsy · ResetLabDE')}</div>"""

    # Pin 16 – Brief mit Markierungen (navy): weisses Briefblatt, 5 Felder mit Textmarker
    felder = ['Ab wann gilt der neue Preis?', 'Arbeitspreis: alt und neu', 'Grundpreis: alt und neu',
              'Warum wird es teurer?', 'Hinweis auf dein Kündigungsrecht']
    zeilen = ''.join(
        f"<div style='display:flex;align-items:center;gap:22px;padding:26px 0;border-bottom:2px solid #E6DED4'>"
        f"<div style='width:44px;height:44px;border:3px solid #1A2B5F;border-radius:8px;flex:none;position:relative'>"
        f"<div style='position:absolute;left:10px;top:2px;width:14px;height:26px;border:solid #D4896A;border-width:0 6px 6px 0;transform:rotate(40deg)'></div></div>"
        f"<span style='font-size:39px;font-weight:700;letter-spacing:-.01em;background:linear-gradient(transparent 55%,rgba(212,137,106,.45) 55%);padding:0 4px'>{t}</span></div>"
        for t in felder)
    p16 = f"""<div class='pad navy' style='height:100%'>
<div class='label'>Strom &amp; Gas</div>
<h1 style='font-size:110px;margin:60px 0 22px'>Brief vom<br><span class='t'>Anbieter?</span></h1>
<p class='sub' style='font-size:38px;margin-bottom:46px'>Diese 5 Dinge suchst du zuerst.</p>
<div style='position:relative;background:#fff;color:#1A2B5F;border-radius:6px;padding:40px 50px 34px;transform:rotate(-1.5deg);box-shadow:0 40px 80px -30px rgba(0,0,0,.6)'>
 <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:10px'>
  <div style='font-size:22px;font-weight:800;letter-spacing:.2em;color:#B86E50'>PREISANPASSUNG</div>
  <div style='width:120px;height:14px;background:#E6DED4;border-radius:7px'></div></div>
 <div style='width:62%;height:12px;background:#EFE9E1;border-radius:6px;margin:16px 0 8px'></div>
 <div style='width:48%;height:12px;background:#EFE9E1;border-radius:6px;margin-bottom:8px'></div>
 {zeilen}
</div>
<p class='sub' style='font-size:34px;margin-top:44px'>Danach: rechnen, kündigen oder wechseln.</p>
{foot(WERBUNG)}</div>"""

    # Pin 17 – Band + Ausschnitt (weiss oben, terrakotta unten): Seite „Preiserhoehungsbrief pruefen“
    p17 = f"""<div style='position:absolute;inset:0;background:#fff'></div>
<div style='position:absolute;left:0;right:0;top:1060px;bottom:0;background:#D4896A'></div>
<div class='pad' style='position:relative;height:100%'>
<div class='label'>Fixkosten-Check 2027</div>
<h1 style='font-size:88px;margin:40px 0 20px'>Preiserhöhung<br>im Briefkasten?</h1>
<p style='font-size:42px;font-weight:800;color:#B86E50;letter-spacing:-.02em;margin-bottom:0'>Erst ausfüllen, dann entscheiden.</p>
{blatt(s4, 860, 0.088, 0.462, 'left:70px;top:520px;border:2px solid #E6DED4;transform:rotate(-1.5deg);box-shadow:0 40px 80px -30px rgba(26,43,95,.55)')}
<div class='chip' style='position:absolute;left:84px;top:1170px;background:#1A2B5F;color:#F2EDE8;transform:rotate(-2deg)'>Mehrkosten selbst ausrechnen</div>
<div style='position:absolute;right:84px;top:1260px;font-size:28px;font-weight:700;color:#1A2B5F;text-align:right'>Teil des Sets · A4 + A6</div>
{foot('Etsy · ResetLabDE')}</div>"""

    # Pin 18 – Drei Schritte (creme): grosse Ziffern, je Schritt Kopf + Satz
    schritte = [('Daten bereitlegen', 'Jahresverbrauch, Zählernummer und Postleitzahl stehen auf der letzten Jahresabrechnung.'),
                ('Vergleichen und abschließen', 'Nicht nur aufs erste Jahr schauen: Laufzeit, Kündigungsfrist, Preisgarantie.'),
                ('Kündigen und bestätigen lassen', 'Alter und neuer Anbieter bestätigen dir Kündigung und Lieferbeginn in Textform.')]
    blocks = ''.join(
        f"<div style='display:flex;gap:34px;align-items:flex-start;padding:34px 0;border-bottom:3px solid #D9D1C7'>"
        f"<div class='big' style='font-size:190px;color:#D4896A;width:120px;flex:none;line-height:.8'>{i + 1}</div>"
        f"<div><div style='font-size:46px;font-weight:800;letter-spacing:-.02em;line-height:1.1;margin-bottom:12px'>{k}</div>"
        f"<div style='font-size:30px;line-height:1.35;color:#5B6585;font-weight:500'>{t}</div></div></div>"
        for i, (k, t) in enumerate(schritte))
    p18 = f"""<div class='pad' style='height:100%'>
<div class='label'>Strom &amp; Gas wechseln</div>
<h1 style='font-size:110px;margin:40px 0 40px'>Wechseln in<br><span class='t'>3 Schritten.</span></h1>
<div style='border-top:4px solid #1A2B5F'>{blocks}</div>
{foot(WERBUNG)}</div>"""
    return {'pin-15': p15, 'pin-16': p16, 'pin-17': p17, 'pin-18': p18}


def etsy(nr):
    return f'https://www.etsy.com/de/listing/{LID}?utm_source=pinterest&utm_medium=pin&utm_campaign=fixkosten-check-2027&utm_content={DATUM}-pin-{nr}'


def seite(nr):
    return f'https://roadmapforyourfuture.de/strom-gas-preiserhoehung/?utm_source=pinterest&utm_medium=pin&utm_campaign=strom-gas-preiserhoehung&utm_content={DATUM}-pin-{nr}'


PINS = [
 ('pin-15',
  'Fixkosten-Check 2027: alle Verträge auf einer Seite – Vertragsübersicht zum Ausdrucken',
  'Strom, Handy, Versicherungen, Streaming: Wie viele Verträge laufen bei dir, und wann kannst du sie kündigen? Im Fixkosten-Check 2027 trägst du bis zu 15 Verträge mit Anbieter, Kosten pro Monat, Laufzeit, Kündigungsfrist laut Vertrag und nächstem Prüftermin ein. Dazu Summe pro Monat und Jahr, Prüfkalender 2027, Preisbrief-Seite und Spar-Bilanz. Deutsch, A4 + A6 für den Budget-Binder, PDF zum Ausdrucken. #fixkosten #vertragsübersicht #fixkostensenken #budgetplaner',
  'Leere Vertragsliste „Meine Verträge“ aus dem Fixkosten-Check 2027 von RESET LAB mit Spalten für Anbieter, Kosten, Laufzeit und Kündigungsfrist, daneben ein runder Sticker 15 Verträge, Überschrift Alle Verträge auf einer Seite',
  etsy(15), 'fixkosten übersicht,vertragsübersicht,fixkosten senken,budgetplaner 2027'),
 ('pin-16',
  'Preiserhöhung bei Strom oder Gas: diese 5 Dinge prüfst du im Brief zuerst',
  'Werbung (die Seite enthält Partnerlinks zu Vergleichsrechnern). Post vom Strom- oder Gasanbieter mit „Preisanpassung“? Bevor du dich ärgerst, such im Brief: ab wann der neue Preis gilt, Arbeitspreis und Grundpreis alt und neu, den Grund und den Hinweis auf dein Kündigungsrecht. Auf der Seite: Mehrkosten selbst ausrechnen, Grundversorgung oder Sondervertrag erkennen, Sonderkündigung und Wechsel. Keine Rechtsberatung. #strompreiserhöhung #gaspreis #sonderkündigung #fixkostensenken',
  'Weißes Briefblatt mit der Überschrift Preisanpassung auf dunkelblauem Grund, darauf fünf abgehakte, farbig markierte Punkte: Ab wann gilt der neue Preis, Arbeitspreis alt und neu, Grundpreis alt und neu, Warum wird es teurer, Hinweis auf dein Kündigungsrecht',
  seite(16), 'strompreiserhöhung,gaspreiserhöhung,sonderkündigung strom,preiserhöhung brief'),
 ('pin-17',
  'Preiserhöhungsbrief prüfen: Vorlage zum Ausfüllen – Mehrkosten selbst ausrechnen',
  'Ein Vertrag wird teurer, und du willst in Ruhe entscheiden? Auf der Seite „Preiserhöhungsbrief prüfen“ trägst du Brief, Preis alt und neu und deinen Verbrauch ein, rechnest die Mehrkosten pro Jahr und Monat selbst aus und hältst Vergleich und Entscheidung fest. Teil des Fixkosten-Check 2027 mit Vertragsliste, Prüfkalender und Spar-Bilanz. Keine Rechtsberatung. Deutsch, A4 + A6, PDF zum Ausdrucken. #fixkosten #preiserhöhung #vertragsübersicht #haushaltsbuch',
  'Ausschnitt der Vorlagenseite Preiserhöhungsbrief prüfen mit Feldern für Brief, Arbeitspreis und Grundpreis alt und neu und einer Rechenzeile für die Mehrkosten, Überschrift Preiserhöhung im Briefkasten? Erst ausfüllen, dann entscheiden',
  etsy(17), 'preiserhöhung prüfen,fixkosten check,vertragsübersicht,haushaltsbuch'),
 ('pin-18',
  'Strom oder Gas wechseln in 3 Schritten – nach der Preiserhöhung ruhig entscheiden',
  'Werbung (die Seite enthält Partnerlinks zu Vergleichsrechnern). Stromanbieter oder Gasanbieter wechseln ist weniger Aufwand, als viele denken: Daten von der Jahresabrechnung bereitlegen, Tarife vergleichen und dabei auf Laufzeit, Kündigungsfrist und Preisgarantie achten, dann kündigen und den Wechsel bestätigen lassen. Auf der Seite steht, was bei Grundversorgung und Sondervertrag gilt. Keine Rechtsberatung. #stromanbieterwechseln #gasanbieterwechseln #strompreiserhöhung #geldsparen',
  'Drei große Ziffern mit den Schritten Daten bereitlegen, Vergleichen und abschließen, Kündigen und bestätigen lassen, Überschrift Wechseln in 3 Schritten, Strom und Gas wechseln, RESET LAB',
  seite(18), 'stromanbieter wechseln,gasanbieter wechseln,strompreiserhöhung,fixkosten senken'),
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
    for name, t, d, alt, *_ in PINS:
        assert len(t) <= 100 and len(d) <= 500 and len(alt) <= 500, name
    s1, s4 = seite_png(1), seite_png(4)
    try:
        b = bodies(s1, s4)
        for name, *_ in PINS:
            if not sys.argv[1:] or name in sys.argv[1:]:
                render(name, b[name])
    finally:
        os.remove(s1); os.remove(s4)
    with open(os.path.join(HERE, 'pins.csv'), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['datei', 'titel', 'beschreibung', 'board', 'link', 'alt_text'])
        for name, t, d, alt, l, _k in PINS:
            w.writerow([name + '.png', t, d, BOARD, l, alt])
    with open(os.path.join(HERE, 'pinterest-upload.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords'])
        for name, t, d, alt, l, k in PINS:
            w.writerow([t, MEDIA + f'{DATUM}-{name}.png', BOARD, '', d, l, '', k])
    for name, t, d, alt, *_ in PINS:
        print(name, len(t), len(d), len(alt))


if __name__ == '__main__':
    main()

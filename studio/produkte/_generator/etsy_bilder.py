"""Etsy-Bilder für RESET LAB: 7 Bilder je Produkt (2000x2000).
Wichtiges liegt im mittleren 4:3-Streifen (y 250-1750), damit Etsys Vorschau-Zuschnitt nichts abschneidet.
Aufruf: python etsy_bilder.py [slug ...]  (ohne slug alle; erwartet seiten/<slug>/A4-n.png, A6-n.png, gross-1.png – erzeugt z. B. von <slug>/gen.py mit pymupdf)
"""
import base64, glob, os
from playwright.sync_api import sync_playwright
from lib import FONTS, ICON
from meta import META

B = lambda p: 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

EXTRA = {
    '52-wochen-challenge-2027': dict(
        hook='1.378 €', hook_zeile='in 52 Wochen – mit 1 € pro Woche angefangen',
        karten=[('Klassisch', '1 € → 52 €', '1.378 €'), ('Rückwärts', '52 € → 1 €', '1.378 €'), ('Doppelt', '2 € → 104 €', '2.756 €')],
        varianten_titel='3 Varianten – such dir deine aus'),
    '100-umschlaege-challenge': dict(
        hook='5.050 €', hook_zeile='mit 100 Umschlägen von 1 € bis 100 €',
        karten=[('Umschlag ziehen', 'Zahl von 1 bis 100', ''), ('Füllen', 'genau diesen Betrag', ''), ('Abstreichen', 'Feld durchstreichen', '')],
        varianten_titel='So einfach geht es'),
    '365-tage-kleingeld': dict(
        hook='667,95 €', hook_zeile='aus Kleingeld – jeden Tag ein paar Cent',
        karten=[('Knapper Tag', 'kleine Zahl wählen', '0,01 €'), ('Guter Tag', 'große Zahl wählen', '3,65 €'), ('Nach 365 Feldern', 'alles zusammen', '667,95 €')],
        varianten_titel='Du entscheidest jeden Tag',
        # ab 15.12.2026: Detailbild zeigt die Bonusseite 2-€-Challenge (A4 Seite 3, 100 Münzen = 200 €, per Code geprüft)
        gross='gross-3.png', detail_titel="Bonus: <span style='color:#D4896A'>2-€-Challenge.</span>",
        detail_stil='width:1400px;position:absolute;left:180px;top:-180px'),
    'sinking-funds-spartoepfe': dict(
        hook='6 Töpfe', hook_zeile='für Kosten, die sicher kommen – ohne Überraschung',
        karten=[('Ziel', 'z. B. Urlaub, Auto, Geschenke', ''), ('Rate', 'Betrag ÷ Monate bis zum Termin', ''), ('Abhaken', '20 Kästchen pro Topf', '')],
        varianten_titel='So funktionieren Spartöpfe'),
    'no-spend-monat': dict(
        hook='31 Tage', hook_zeile='ohne Extra-Ausgaben – und am Ende siehst du, was übrig bleibt',
        karten=[('Regeln', 'was erlaubt ist, was Pause hat', ''), ('Jeden Tag', 'ankreuzen und notieren', ''), ('Monatsende', 'Summe eintragen', '')],
        varianten_titel='Dein Monat in drei Schritten'),
    # Haushaltsbuch: Hook = Anzahl Monatsseiten (12, im PDF nachzählbar); Karten = Rechenbeispiel aus der Anleitung (per Code geprüft)
    'haushaltsbuch-monat-2027': dict(
        label='Budget-Vorlage zum Ausdrucken',
        hook='12 Monate', hook_zeile='Januar bis Dezember 2027 – Einnahmen, Ausgaben, Sparen, Saldo',
        karten=[('Einnahmen', 'alles, was reinkommt', '2.100 €'), ('Ausgaben + Sparen', 'fix, variabel, Sparbetrag', '1.920 €'), ('Übrig', 'Saldo am Monatsende', '180 €')],
        varianten_titel='Ein Monat, eine Rechnung (Beispiel)',
        detail_titel="Plan und Ist, <span style='color:#D4896A'>Zeile für Zeile.</span>",
        loslegen='Plan für Januar eintragen',
        # Ausschnitt: ganze Seitenbreite, von „Einnahmen“ bis unter den Saldo-Kasten (Seite 1600 px breit, Rahmen 1760x1380)
        detail_stil='width:1600px;position:absolute;left:80px;top:-484px'),
    # Fixkosten-Check: Hook = Zeilen der Vertragsliste (15, im PDF nachzählbar); Karten = Beispiel 1 der Anleitung (ausgedacht, per Code geprüft)
    'fixkosten-check-2027': dict(
        label='Vorlage zum Ausdrucken',
        hook='15 Verträge', hook_zeile='auf einer Seite – mit Kündigungsfrist, Prüftermin und Summe pro Jahr', hook_stil='font-size:150px',
        karten=[('Beispiel 1:<br>pro Monat', 'alle Verträge zusammen', '69,98 €'), ('Beispiel 1:<br>× 12', 'aufs Jahr gerechnet', '839,76 €'), ('Beispiel 2:<br>Preisbrief', 'Mehrkosten pro Monat', '7,50 €')],
        varianten_titel='Rechenbeispiele mit ausgedachten Zahlen',
        detail_titel="Jeder Vertrag, <span style='color:#D4896A'>eine Zeile.</span>",
        loslegen='Verträge sammeln und eintragen',
        detail_stil='width:1900px;position:absolute;left:-60px;top:-220px',
        punkte=['Digitaler Download – es wird nichts verschickt', 'Auf Deutsch, in Euro', 'A4 und A6 als PDF', 'Druckt auch in Schwarz-Weiß',
                'Keine Rechtsberatung – im Zweifel Verbraucherzentrale', 'Für den persönlichen Gebrauch']),
}

CSS = FONTS + """*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;color:#1A2B5F;overflow:hidden;width:2000px;height:2000px;position:relative}
.label{font-weight:700;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:16px;font-size:34px}
.label::before{content:'';width:18px;height:18px;border-radius:50%;background:#D4896A}
.chip{display:inline-block;background:#D4896A;color:#1A2B5F;font-weight:800;padding:14px 26px;border-radius:10px}
.marke{position:absolute;left:120px;bottom:100px;display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:.3em;font-size:32px}
.marke img{width:60px;mix-blend-mode:multiply}
.mitte{position:absolute;left:120px;right:120px;top:0;bottom:200px;display:flex;flex-direction:column;justify-content:center}
.blatt{position:absolute;background:#fff;box-shadow:0 50px 90px -30px rgba(26,43,95,.45)}
h2{font-size:96px;font-weight:800;letter-spacing:-.04em;line-height:1.02}
"""

def marke(hell=False):
    farbe = '#F2EDE8' if hell else '#1A2B5F'
    blend = 'screen' if hell else 'multiply'
    return f"<div class='marke' style='color:{farbe}'><img src='{ICON}' style='mix-blend-mode:{blend}'>RESET LAB</div>"

def b1_titel(m, x, s):
    return f"""<body style='background:#F2EDE8'>
<div style='position:absolute;left:120px;top:260px;width:900px'>
<div class='label'>{x.get('label', 'Spar-Vorlage zum Ausdrucken')}</div>
<h1 style='font-size:104px;font-weight:800;letter-spacing:-.04em;line-height:1;margin:36px 0 30px'>{m['name']}</h1>
<div style='font-size:210px;font-weight:800;letter-spacing:-.05em;color:#B86E50;line-height:1;{x.get('hook_stil', '')}'>{x['hook']}</div>
<p style='font-size:44px;color:#5B6585;line-height:1.3;margin-top:14px;width:820px'>{x['hook_zeile']}</p>
<div style='margin-top:48px;display:flex;gap:18px;flex-wrap:wrap;font-size:38px;width:860px'>
<span class='chip'>A4 + A6 Binder</span><span class='chip' style='background:#1A2B5F;color:#F2EDE8'>PDF sofort</span></div></div>
<img class='blatt' src='{s['a4'][0]}' style='right:150px;top:250px;width:800px;transform:rotate(4deg)'>
<img class='blatt' src='{s['a6'][0]}' style='right:90px;top:1000px;width:430px;transform:rotate(-5deg);box-shadow:0 40px 70px -20px rgba(26,43,95,.55)'>
{marke()}</body>"""

def b2_detail(m, x, s):
    return f"""<body style='background:#1A2B5F;color:#F2EDE8'>
<div style='position:absolute;left:120px;top:110px'><div class='label' style='color:#F2EDE8'>So sieht es aus</div>
<h2 style='margin-top:24px;color:#F2EDE8'>{x.get('detail_titel', "Klar, groß, zum <span style='color:#D4896A'>Abhaken.</span>")}</h2></div>
<div style='position:absolute;left:120px;right:120px;top:420px;height:1380px;border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 60px 100px -40px rgba(0,0,0,.6)'>
<img src='{s['a4_gross']}' style='{x.get('detail_stil', 'width:2200px;position:absolute;left:-100px;top:-120px')}'></div>
{marke(True)}</body>"""

def b3_inhalt(m, x, s):
    lis = ''.join(f"<li style='display:flex;gap:24px;padding:22px 0;border-bottom:2px solid #D9D1C7;break-inside:avoid'><span style='color:#D4896A;font-weight:800'>{i+1:02d}</span>{t}</li>" for i, t in enumerate(m['inhalt']))
    return f"""<body style='background:#fff'>
<div style='position:absolute;left:120px;top:110px;width:1760px'><div class='label'>Was drin ist</div>
<ul style='list-style:none;padding:0;margin-top:26px;font-size:46px;font-weight:700;line-height:1.25;columns:2;column-gap:80px'>{lis}</ul>
<p style='margin-top:30px;font-size:36px;color:#5B6585'>A4: {m['seiten_a4']} Seiten · A6: {m['seiten_a6']} Seiten · druckt auch in Schwarz-Weiß</p></div>
<div style='position:absolute;left:0;right:0;top:800px;bottom:0;background:#F2EDE8'></div>
<img class='blatt' src='{s['a4'][0]}' style='left:180px;top:880px;width:760px'>
<img class='blatt' src='{s['a6'][0]}' style='left:1160px;top:1040px;width:540px'>
<div style='position:absolute;left:180px;top:1960px;font-size:30px;font-weight:700;color:#5B6585'></div></body>"""

def b4_varianten(m, x, s):
    karten = ''
    for i, (t, z, w) in enumerate(x['karten']):
        bild = s['a4'][i] if m['name'].startswith('52') and i < len(s['a4']) else None
        oben = f"<img src='{bild}' style='width:100%;border-radius:8px;box-shadow:0 20px 40px -20px rgba(26,43,95,.4)'>" if bild else f"<div style='font-size:150px;font-weight:800;color:#D4896A;line-height:1'>{i+1}</div>"
        wert = f"<div style='font-size:64px;font-weight:800;color:#B86E50;margin-top:18px;letter-spacing:-.03em'>{w}</div>" if w else ''
        karten += f"<div style='background:#fff;border-radius:22px;padding:40px;width:540px'>{oben}<div style='font-size:52px;font-weight:800;margin-top:30px'>{t}</div><div style='font-size:36px;color:#5B6585;margin-top:8px'>{z}</div>{wert}</div>"
    return f"""<body style='background:#F2EDE8'>
<div class='mitte'><div class='label'>{m['kurz']}</div><h2 style='margin:24px 0 70px'>{x['varianten_titel']}</h2>
<div style='display:flex;justify-content:space-between;align-items:stretch'>{karten}</div></div>
{marke()}</body>"""

def b5_binder(m, x, s):
    a6 = s['a6'][:3]
    blaetter = ''.join(f"<img class='blatt' src='{p}' style='left:{760+i*300}px;top:{360+i*70}px;width:560px;transform:rotate({-6+i*6}deg);z-index:{3-i}'>" for i, p in enumerate(a6))
    loecher = ''.join(f"<div style='width:34px;height:34px;border-radius:50%;background:#F2EDE8;border:3px solid #D9D1C7'></div>" for _ in range(6))
    return f"""<body style='background:#E8E1D9'>
<div style='position:absolute;left:120px;top:420px;width:640px'><div class='label' style='white-space:nowrap'>Budget-Binder</div>
<h2 style='margin-top:24px'>Passt in <span style='color:#B86E50'>A6.</span></h2>
<p style='font-size:42px;color:#5B6585;line-height:1.35;margin-top:30px'>Eigene A6-Datei mit breitem Rand links – auf A6 drucken oder zuschneiden, lochen, abheften. Für 6-Loch-Binder.</p>
</div>
{blaetter}{marke()}</body>"""

def b6_anleitung(m, x, s):
    schritte = [('Kaufen', 'und die PDF-Dateien sofort herunterladen'), ('Drucken', 'zu Hause oder im Copyshop, Farbe oder Schwarz-Weiß'),
                ('Abheften', 'A4 in den Ordner, A6 zuschneiden und lochen'), ('Loslegen', x.get('loslegen', 'Ziel eintragen und das erste Feld abhaken'))]
    li = ''.join(f"<div style='display:flex;gap:40px;align-items:flex-start;padding:38px 0;border-bottom:3px solid #D9D1C7'><div style='font-size:96px;font-weight:800;color:#D4896A;width:120px;line-height:1'>{i+1}</div><div><div style='font-size:62px;font-weight:800'>{t}</div><div style='font-size:40px;color:#5B6585;margin-top:6px'>{d}</div></div></div>" for i, (t, d) in enumerate(schritte))
    return f"""<body style='background:#fff'>
<div class='mitte'><div class='label'>So geht's</div><h2 style='margin-top:24px'>In 5 Minuten startklar.</h2>
<div style='margin-top:50px'>{li}</div></div>{marke()}</body>"""

def b7_gut(m, x, s):
    punkte = x.get('punkte') or ['Digitaler Download – es wird nichts verschickt', 'Auf Deutsch, in Euro', 'A4 und A6 als PDF', 'Druckt auch in Schwarz-Weiß',
              'Für den persönlichen Gebrauch', 'Fragen? Antwort auf Deutsch über Etsy']
    li = ''.join(f"<div style='display:flex;gap:28px;align-items:center;font-size:50px;font-weight:700;padding:26px 0'><span style='width:64px;height:64px;border-radius:50%;background:#D4896A;color:#1A2B5F;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800;flex:none'>✓</span>{p}</div>" for p in punkte)
    return f"""<body style='background:#1A2B5F;color:#F2EDE8'>
<div class='mitte'><div class='label' style='color:#F2EDE8'>Gut zu wissen</div>
<h2 style='margin-top:24px;color:#F2EDE8'>Sofort da. <span style='color:#D4896A'>Sofort nutzbar.</span></h2><div style='margin-top:50px'>{li}</div></div>{marke(True)}</body>"""

BILDER = [b1_titel, b2_detail, b3_inhalt, b4_varianten, b5_binder, b6_anleitung, b7_gut]

if __name__ == '__main__':
    import sys
    wahl = sys.argv[1:] or list(META)
    with sync_playwright() as p:
        br = p.chromium.launch()
        for slug in wahl:
            m = META[slug]
            d = f'seiten/{slug}'
            nr = lambda f: int(f.rsplit('-', 1)[1].split('.')[0])
            s = dict(a4=[B(f) for f in sorted(glob.glob(f'{d}/A4-*.png'), key=nr)],
                     a6=[B(f) for f in sorted(glob.glob(f'{d}/A6-*.png'), key=nr)],
                     a4_gross=B(f"{d}/{EXTRA[slug].get('gross', 'gross-1.png')}"))
            os.makedirs(f'out/{slug}', exist_ok=True)
            for i, f in enumerate(BILDER, 1):
                pg = br.new_page(viewport={'width': 2000, 'height': 2000})
                pg.set_content(f"<style>{CSS}</style>" + f(m, EXTRA[slug], s))
                pg.wait_for_timeout(250)
                pg.screenshot(path=f'out/{slug}/etsy-{i}.png')
                pg.close()
            print(slug, 'ok')
        br.close()

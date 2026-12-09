"""Haushaltsbuch 2027 (Monatsplaner) – erzeugt PDFs A4/A6, Seiten-PNGs, Vorschauen und Etsy-Bilder.

Aufruf (braucht playwright + chromium, pymupdf):
    python gen.py            -> PDFs, Seiten-PNGs (Prüfung), vorschau-1/2.png
    python gen.py --etsy     -> zusätzlich etsy-1..7.jpg über _generator/etsy_bilder.py
Basis: _generator/lib.py (Stil wie freebie/gen_tracker.py, Inter aus pins/fonts/).
"""
import calendar, datetime, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.normpath(os.path.join(HERE, '..', '_generator'))
sys.path.insert(0, GEN)
from lib import *  # noqa: E402,F403

SLUG = 'haushaltsbuch-monat-2027'
JAHR = 2027
MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
KURZ = ['Jan.', 'Feb.', 'März', 'Apr.', 'Mai', 'Juni', 'Juli', 'Aug.', 'Sep.', 'Okt.', 'Nov.', 'Dez.']
WT = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']
WT_LANG = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag']

EINNAHMEN = ['Gehalt / Lohn', 'Nebenjob', 'Kindergeld', 'Zuschüsse / Sonstiges', '']
FIX = ['Miete / Rate', 'Nebenkosten', 'Strom & Gas', 'Internet & Handy', 'Versicherungen', 'Ticket / Kfz',
       'Abos & Beiträge', 'Kredite / Raten', '']
VARIABEL = ['Lebensmittel', 'Drogerie & Haushalt', 'Tanken / Fahrten', 'Essen gehen', 'Freizeit & Hobby',
            'Kleidung', 'Gesundheit', 'Geschenke', '']
SPAREN = ['Notgroschen', 'Spartöpfe', 'Sparziel: _________', '']
BEISPIEL = dict(ein=210000, fix=105000, var=62000, spar=25000)  # Cent

# ---------- Prüfungen (per Code) ----------
CHECKS = {}
def pruefen():
    tage = [calendar.monthrange(JAHR, m)[1] for m in range(1, 13)]
    assert tage == [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], tage
    assert not calendar.isleap(JAHR)
    assert sum(tage) == 365
    assert datetime.date(JAHR, 1, 1).weekday() == 4  # Freitag
    # Jede Zelle des Monatskalenders gegen datetime prüfen
    for m in range(1, 13):
        for r in calendar.Calendar(0).monthdayscalendar(JAHR, m):
            for i, d in enumerate(r):
                if d:
                    assert datetime.date(JAHR, m, d).weekday() == i, (m, d)
    b = BEISPIEL
    rest = b['ein'] - b['fix'] - b['var'] - b['spar']
    assert rest == 18000 and b['fix'] + b['var'] + b['spar'] == 192000
    CHECKS['Tage je Monat'] = dict(zip(MONATE, tage))
    CHECKS['Summe Tage'] = sum(tage)
    CHECKS['Februar 2027'] = tage[1]
    CHECKS['Schaltjahr'] = calendar.isleap(JAHR)
    CHECKS['Monatserster'] = {MONATE[m - 1]: WT_LANG[datetime.date(JAHR, m, 1).weekday()] for m in range(1, 13)}
    CHECKS['Beispiel'] = f"{eur(b['ein'])} - {eur(b['fix'])} - {eur(b['var'])} - {eur(b['spar'])} = {eur(rest)}; Ausgaben+Sparen {eur(b['fix']+b['var']+b['spar'])}"
    return tage

# ---------- Zusatz-CSS ----------
def extra(fmt):
    a4 = fmt == 'A4'
    s = 1.0 if a4 else .5
    rh = '6.2mm' if a4 else '3.9mm'
    return f"""
.kopf{{display:flex;justify-content:space-between;align-items:flex-start;gap:{6*s}mm;margin-top:{6*s+1}mm}}
.kopf h1{{margin:0 0 {2*s}mm}}
.kopf .sub{{margin:0}}
.kal{{border-collapse:collapse;width:auto;font-size:{7*s+1.6}pt;font-variant-numeric:tabular-nums}}
.kal th{{font-size:{5.5 if a4 else 5}pt;letter-spacing:.04em;text-align:center;padding:0 0 {.8*s+.2}mm;border-bottom:{1.2*s+.3}px solid {NAVY};color:{GRAU}}}
.kal td{{text-align:center;padding:{.55*s+.2}mm 0;width:{6.2*s+.6}mm;border-bottom:none;font-weight:600}}
.kal td.we{{color:{TD};font-weight:700}}
.sp{{display:grid;grid-template-columns:1fr 1fr;gap:0 {6*s+.5}mm;margin-top:{5*s+1}mm}}
.blk{{margin-bottom:{4*s+.8}mm}}
.blk h3{{font-size:{10*s+2}pt;font-weight:800;letter-spacing:-.01em;margin:0 0 {1.2*s+.3}mm;display:flex;justify-content:space-between;align-items:baseline}}
.blk h3 small{{font-size:{6.5 if a4 else 5}pt;font-weight:700;letter-spacing:.12em;color:{GRAU};text-transform:uppercase}}
.hb{{table-layout:fixed;font-size:{8.5*s+1.8}pt}}
.hb th{{font-size:{6 if a4 else 5}pt;letter-spacing:.1em;padding:0 0 {1*s+.3}mm}}
.hb th.n,.hb td.n{{text-align:right}}
.hb td{{height:{rh};padding:0 {1.2*s+.3}mm 0 0;vertical-align:bottom;padding-bottom:{.8*s+.3}mm;white-space:nowrap;overflow:hidden}}
.hb td.n{{border-left:.5px solid {LINIE}}}
.hb tr.sum td{{border-bottom:none;font-weight:800;box-shadow:inset 0 {1.5*s+.4}px 0 {NAVY}}}
.saldo{{border:{1.5*s+.5}px solid {NAVY};border-radius:{2*s+.5}px;padding:{3*s+.8}mm {4*s+.8}mm}}
.saldo h3{{font-size:{11*s+2}pt;font-weight:800;margin:0 0 {2*s+.4}mm}}
.formel{{display:grid;grid-template-columns:{'9mm' if a4 else '6.5mm'} repeat(4,1fr auto) 1fr;align-items:end;gap:{1.5*s+.3}mm;font-variant-numeric:tabular-nums}}
.formel .h{{font-size:{5.6 if a4 else 5}pt;letter-spacing:.06em;text-transform:uppercase;color:{GRAU};font-weight:700;white-space:nowrap}}
.formel .f{{border-bottom:{1.2*s+.3}px solid {NAVY};height:{7*s+1.5}mm}}
.formel .f.ende{{border:{1.5*s+.4}px solid {TD};border-radius:{1.5*s+.4}px;height:{7*s+1.5}mm}}
.formel .o{{font-weight:800;font-size:{11*s+2}pt;padding-bottom:{.6*s}mm}}
.formel .r{{font-weight:800;font-size:{7*s+1.6}pt;padding-bottom:{1*s+.2}mm}}
.jt{{table-layout:fixed;font-size:{9*s+2}pt}}
.jt th{{font-size:{6 if a4 else 5}pt;letter-spacing:.06em}}
.jt td{{height:{'10.5mm' if a4 else '5.6mm'};padding:0 {1.2*s+.3}mm {.8*s+.3}mm 0;vertical-align:bottom;white-space:nowrap}}
.jt td+td{{border-left:.5px solid {LINIE}}}
.jt tr.sum td{{font-weight:800;box-shadow:inset 0 {1.5*s+.4}px 0 {NAVY}}}
.creme p{{font-size:{10*s+2}pt;line-height:1.45}}
.bsp{{font-variant-numeric:tabular-nums;width:100%;border-collapse:collapse;font-size:{10*s+2}pt}}
.bsp td{{padding:{1.2*s+.3}mm 0;border-bottom:.5px solid {LINIE}}}
.bsp td.n{{text-align:right;font-weight:700}}
.bsp tr.sum td{{border-top:{1.5*s+.4}px solid {NAVY};border-bottom:none;font-weight:800;color:{TD}}}
"""

def kal(m):
    rows = calendar.Calendar(0).monthdayscalendar(JAHR, m)
    h = ''.join(f'<th>{w}</th>' for w in WT)
    b = ''.join('<tr>' + ''.join(f"<td class='{'we' if i > 4 else ''}'>{d if d else ''}</td>" for i, d in enumerate(r)) + '</tr>' for r in rows)
    return f"<table class='kal'><tr>{h}</tr>{b}</table>"

def block(titel, posten, sumname, hinweis=''):
    cols = "<colgroup><col><col style='width:24%'><col style='width:24%'></colgroup>"
    rows = ''.join(f"<tr><td>{p}</td><td class='n'></td><td class='n'></td></tr>" for p in posten)
    rows += f"<tr class='sum'><td>{sumname}</td><td class='n'></td><td class='n'></td></tr>"
    hw = f'<small>{hinweis}</small>' if hinweis else ''
    return f"<div class='blk'><h3>{titel}{hw}</h3><table class='hb'>{cols}<tr><th>Posten</th><th class='n'>Plan €</th><th class='n'>Ist €</th></tr>{rows}</table></div>"

def saldo(fmt):
    heads = ['', 'Einnahmen', '', 'Fixkosten', '', 'Variabel', '', 'Sparen', '', 'Übrig']
    ops = ['−', '−', '−', '=']
    def row(lbl):
        z = f"<div class='r'>{lbl}</div>"
        for i in range(4):
            z += f"<div class='f'></div><div class='o'>{ops[i]}</div>"
        return z + "<div class='f ende'></div>"
    h = ''.join(f"<div class='h'>{x}</div>" for x in heads)
    return f"<div class='saldo'><h3>Saldo am Monatsende</h3><div class='formel'>{h}{row('Plan')}{row('Ist')}</div></div>"

def notizen(fmt, n=2):
    return f"<div class='box' style='margin-top:{5 if fmt == 'A4' else 2.5}mm'><h2>Rückblick</h2><p class='small' style='margin:0'>Was lief gut? Was plane ich im nächsten Monat anders?</p>" + "<div class='line'></div>" * n + "</div>"

def monat_seiten(fmt, m, tage):
    name = MONATE[m - 1]
    erster = WT_LANG[datetime.date(JAHR, m, 1).weekday()]
    letzter = WT_LANG[datetime.date(JAHR, m, tage[m - 1]).weekday()]
    sub = f"{tage[m-1]} Tage · 1. {name} ist ein {erster}, der {tage[m-1]}. ein {letzter}."
    label = 'HAUSHALTSBUCH 2027'
    ein = block('Einnahmen', EINNAHMEN, 'Summe Einnahmen')
    fix = block('Fixkosten', FIX, 'Summe Fixkosten', 'fest')
    var = block('Variable Ausgaben', VARIABEL, 'Summe variabel', 'schwankt')
    spa = block('Sparen', SPAREN, 'Summe Sparen', 'gleich am Anfang')
    if fmt == 'A4':
        kopf = f"<div class='kopf'><div><h1>{name} <span>{JAHR}</span></h1><p class='sub'>{sub}</p></div>{kal(m)}</div>"
        body = f"<div class='sp'><div>{ein}{fix}</div><div>{var}{spa}</div></div>"
        return [f"<div class='page'>{top(label)}{kopf}{body}{saldo(fmt)}{notizen(fmt, 1)}{foot(f'Monat {m:02d}/12 · Beträge in Euro')}</div>"]
    kopf = f"<div class='kopf'><div><h1 style='font-size:15pt'>{name} <span>{JAHR}</span></h1><p class='sub' style='font-size:6.2pt'>{tage[m-1]} Tage · 1. = {erster}</p></div>{kal(m)}</div>"
    p1 = f"<div class='page'>{top('HAUSHALTSBUCH')}{kopf}<div style='margin-top:2.5mm'>{ein}{fix}</div>{notizen(fmt, 1)}{foot(f'{name} 1/2')}</div>"
    p2 = f"<div class='page'>{top('HAUSHALTSBUCH')}<h1 style='font-size:15pt;margin-top:3.5mm'>{name} <span>2/2</span></h1><div style='margin-top:2mm'>{var}{spa}</div>{saldo(fmt)}{foot(f'{name} 2/2')}</div>"
    return [p1, p2]

def jahr_seiten(fmt):
    cols = ['Monat', 'Einnahmen', 'Fixkosten', 'Variabel', 'Sparen', 'Übrig']
    if fmt == 'A6':
        cols = ['Monat', 'Einn.', 'Fix', 'Variabel', 'Sparen', 'Übrig']
    cg = "<colgroup><col style='width:" + ('16%' if fmt == 'A4' else '15%') + "'>" + "<col>" * 5 + "</colgroup>"
    h = '<tr>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr>'
    namen = MONATE if fmt == 'A4' else KURZ
    rows = ''.join(f"<tr><td class='w'>{n}</td>" + '<td></td>' * 5 + '</tr>' for n in namen)
    rows += "<tr class='sum'><td>" + ('Summe 2027' if fmt == 'A4' else 'Summe') + "</td>" + '<td></td>' * 5 + '</tr>'
    rows += "<tr><td class='w'>" + ('Ø pro Monat' if fmt == 'A4' else 'Ø Monat') + "</td>" + '<td></td>' * 5 + '</tr>'
    tab = f"<table class='jt'>{cg}{h}{rows}</table>"
    if fmt == 'A4':
        sub = 'Am Monatsende die Ist-Summen hierher übertragen. Ø pro Monat = Summe 2027 ÷ 12.'
        ziel = "<div class='box'><h2>Mein Ziel für 2027</h2><div class='line'></div><div class='line'></div></div>"
        return [f"<div class='page'>{top('HAUSHALTSBUCH 2027')}<h1>Jahres<span>übersicht</span></h1><p class='sub'>{sub}</p>{tab}{ziel}{foot('Beträge in Euro')}</div>"]
    return [f"<div class='page'>{top('HAUSHALTSBUCH')}<h1 style='font-size:15pt'>Jahres<span>übersicht</span></h1><p class='sub' style='font-size:6.2pt;margin-bottom:2mm'>Ist-Summen übertragen. Ø = Summe ÷ 12.</p>{tab}{foot('Beträge in Euro')}</div>"]

SCHRITTE = [
    '<b>Monatsanfang:</b> Spalte „Plan“ ausfüllen – was reinkommt, was fest abgeht, wie viel für Variables drin ist und wie viel du sparst.',
    '<b>Sparen zuerst:</b> Den Sparbetrag gleich nach dem Gehalt beiseitelegen, nicht erst mit dem, was am Ende übrig ist.',
    '<b>Einmal pro Woche:</b> Spalte „Ist“ aus Kontoauszug, Banking-App oder Kassenbons nachtragen.',
    '<b>Monatsende:</b> Summen bilden und den Saldo rechnen. Plus: ab in einen Spartopf. Minus: Plan für den nächsten Monat anpassen, kein Drama.',
    '<b>Jahresübersicht:</b> Die Ist-Summen jedes Monats übertragen – so siehst du, wohin dein Geld 2027 geht.',
]

def beispiel():
    b = BEISPIEL; rest = b['ein'] - b['fix'] - b['var'] - b['spar']
    z = [('Einnahmen', eur(b['ein'])), ('− Fixkosten', eur(b['fix'])), ('− Variable Ausgaben', eur(b['var'])), ('− Sparen', eur(b['spar']))]
    rows = ''.join(f"<tr><td>{a}</td><td class='n'>{v}</td></tr>" for a, v in z)
    return f"<table class='bsp'>{rows}<tr class='sum'><td>= Übrig</td><td class='n'>{eur(rest)}</td></tr></table>"

def anleitung_seiten(fmt):
    st = ''.join(f'<li>{s}</li>' for s in SCHRITTE)
    tipp = "<div class='creme'><p style='margin:0'><b>Tipp:</b> Kosten, die nur einmal im Jahr kommen (z. B. Kfz-Versicherung), durch 12 teilen und als Fixkosten einplanen. Dann trifft dich die Rechnung nicht unvorbereitet.</p></div>"
    bsp = f"<div class='box'><h2>Rechenbeispiel</h2><p class='small' style='margin:0 0 2mm'>Ausgedachte Zahlen, nur um die Rechnung zu zeigen.</p>{beispiel()}</div>"
    if fmt == 'A4':
        return [f"<div class='page'>{top('HAUSHALTSBUCH 2027')}<h1>So <span>klappt es</span></h1><div class='box'><h2>Schritt für Schritt</h2><ol>{st}</ol></div>{bsp}{tipp}{foot()}</div>"]
    p1 = f"<div class='page'>{top('HAUSHALTSBUCH')}<h1 style='font-size:15pt'>So <span>klappt es</span></h1><div class='box'><h2>Schritt für Schritt</h2><ol>{st}</ol></div>{foot()}</div>"
    p2 = f"<div class='page'>{top('HAUSHALTSBUCH')}<h1 style='font-size:15pt'>Beispiel & <span>Tipp</span></h1>{bsp}{tipp}{foot()}</div>"
    return [p1, p2]

def seiten(fmt, tage):
    p = []
    for m in range(1, 13):
        p += monat_seiten(fmt, m, tage)
    return p + jahr_seiten(fmt) + anleitung_seiten(fmt)

def html(fmt, pages):
    return f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{css(fmt)}{extra(fmt)}</style></head><body>{''.join(pages)}</body></html>"

# ---------- Rendern ----------
OV_JS = """[...document.querySelectorAll('.page')].map((p,i)=>{const r=p.getBoundingClientRect();let bad=[];
p.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom-1||q.right>r.right+1))bad.push(e.className||e.tagName)});
const f=p.querySelector('.foot');if(f){const fr=f.getBoundingClientRect();p.querySelectorAll(':scope > *:not(.foot)').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>fr.top-1)bad.push('ueber-fuss:'+(e.className||e.tagName))})}
return [i+1,bad.slice(0,4)]}).filter(x=>x[1].length)"""

def main():
    import fitz
    from playwright.sync_api import sync_playwright
    tage = pruefen()
    seiten_dir = os.path.join(GEN, 'seiten', SLUG)
    os.makedirs(seiten_dir, exist_ok=True)
    zahl = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fmt in ('A4', 'A6'):
            pages = seiten(fmt, tage)
            h = html(fmt, pages)
            pdf = os.path.join(HERE, f'{SLUG}-{fmt}.pdf')
            pg = br.new_page(); pg.set_content(h); pg.wait_for_timeout(400)
            pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True)
            w, hh = (794, 1123) if fmt == 'A4' else (397, 559)
            pg2 = br.new_page(viewport={'width': w, 'height': hh}); pg2.set_content(h); pg2.wait_for_timeout(400)
            ov = pg2.evaluate(OV_JS)
            pg.close(); pg2.close()
            d = fitz.open(pdf); zahl[fmt] = d.page_count
            assert d.page_count == len(pages), (fmt, d.page_count, len(pages))
            for i, p in enumerate(d):
                p.get_pixmap(dpi=150 if fmt == 'A4' else 220).save(os.path.join(seiten_dir, f'{fmt}-{i+1}.png'))
            if fmt == 'A4':
                d[0].get_pixmap(dpi=250).save(os.path.join(seiten_dir, 'gross-1.png'))
            print(fmt, 'Seiten', d.page_count, 'Überlauf', ov or 'keiner')
        # Vorschauen (Layouts aus _generator/previews.py)
        import previews
        from meta import META
        m = META[SLUG]
        assert m['seiten_a4'] == zahl['A4'] and m['seiten_a6'] == zahl['A6'], (m, zahl)
        Bp = previews.B
        def shot(body, path):
            pg = br.new_page(viewport={'width': 2000, 'height': 2000}); pg.set_content(f"<style>{previews.CSS}</style>" + body)
            pg.wait_for_timeout(300); pg.screenshot(path=path); pg.close()
        shot(previews.v1(m, Bp(os.path.join(seiten_dir, 'A4-1.png'))), os.path.join(HERE, 'vorschau-1.png'))
        shot(previews.v2(m, Bp(os.path.join(seiten_dir, f"A4-{zahl['A4']-1}.png")), Bp(os.path.join(seiten_dir, 'A6-1.png'))), os.path.join(HERE, 'vorschau-2.png'))
        br.close()
    if '--etsy' in sys.argv:
        import subprocess
        subprocess.run([sys.executable, os.path.join(GEN, 'etsy_bilder.py'), SLUG], cwd=GEN, check=True)
        for i in range(1, 8):
            src = os.path.join(GEN, 'out', SLUG, f'etsy-{i}.png')
            pix = fitz.Pixmap(src)
            if pix.alpha: pix = fitz.Pixmap(pix, 0)
            pix.save(os.path.join(HERE, f'etsy-{i}.jpg'), jpg_quality=90)
    for k, v in CHECKS.items():
        print(k, ':', v)

if __name__ == '__main__':
    main()

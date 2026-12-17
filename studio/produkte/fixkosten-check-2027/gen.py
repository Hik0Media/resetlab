"""Vertrags- und Fixkosten-Check 2027 – erzeugt PDFs A4/A6, Seiten-PNGs, Vorschauen und Etsy-Bilder.

Aufruf (braucht playwright + chromium, pymupdf):
    python gen.py            -> PDFs, Seiten-PNGs (Prüfung), vorschau-1/2.png, Prüfprotokoll
    python gen.py --etsy     -> zusätzlich etsy-1..7.jpg über _generator/etsy_bilder.py
Basis: _generator/lib.py (Stil wie freebie/gen_tracker.py, Inter aus pins/fonts/).
Muster: ../haushaltsbuch-monat-2027/gen.py

Inhaltliche Regel (Redaktion 16.12.2026): keine gesetzlichen Fristen, keine Paragrafen, keine Prozentangaben
im PDF. Nur Felder zum Ausfüllen, Hinweis „Keine Rechtsberatung“ und Verweis auf die Verbraucherzentrale.
Wird in pruefen_pdf() per Textauswertung erzwungen.
"""
import calendar, datetime, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.normpath(os.path.join(HERE, '..', '_generator'))
sys.path.insert(0, GEN)
from lib import *  # noqa: E402,F403

SLUG = 'fixkosten-check-2027'
JAHR = 2027
MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
WT = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']
ZEILEN = 15  # Zeilen der Vertragsliste (Hook auf etsy-1)
BILANZ_ZEILEN = 12
HINWEIS = 'Keine Rechtsberatung. Im Zweifel hilft die Verbraucherzentrale.'

KATEGORIEN = [
    ('Strom', 'Stromvertrag, Abschlag, Zählernummer'),
    ('Gas', 'Gasvertrag oder Fernwärme, Abschlag'),
    ('Internet / Telefon', 'Festnetz, DSL, Kabel oder Glasfaser, Router'),
    ('Handy', 'Verträge und Prepaid, auch für die Familie'),
    ('Versicherungen', 'Haftpflicht, Hausrat und alle weiteren Policen'),
    ('Streaming / Abos', 'Video, Musik, Zeitschriften, Apps, Cloud'),
    ('Fitness', 'Studio, Verein, Kurse'),
    ('Kfz', 'Versicherung, Leasing, Stellplatz, Club'),
    ('Bank / Konto', 'Kontoführung, Karten, Depot'),
    ('Sonstiges', 'Mitgliedschaften, Spenden, Lieferdienste'),
]

# ---------- Rechenbeispiele (ausgedacht, in Cent) ----------
# Beispiel 1: Vertragsliste – Monatssumme und Jahressumme (×12), ein Vertrag jährlich bezahlt (÷12)
BSP_LISTE = [('Handy', 'monatlich', 1500), ('Internet', 'monatlich', 3999), ('Haftpflicht', 'jährlich 60,00 €', 6000 // 12), ('Streaming', 'monatlich', 999)]
BSP_HAFT_JAHR = 6000
# Beispiel 2: Preisbrief Strom – Arbeitspreis in Cent je kWh, Grundpreis in Cent je Monat, Verbrauch kWh/Jahr
BSP_BRIEF = dict(ap_alt=32, ap_neu=36, kwh=1800, gp_alt=1000, gp_neu=1150)
# Beispiel 3: Spar-Bilanz – (vorher, nachher) in Cent pro Monat
BSP_BILANZ = [('Handy', 2500, 1500), ('Streaming (gekündigt)', 999, 0)]

CHECKS = {}

def eur(c):  # immer mit Cent: 1.234,50 € / 15,00 €
    e, ct = divmod(c, 100)
    return f"{e:,}".replace(',', '.') + f',{ct:02d} €'

def kalender():
    """Kalenderdaten 2027 für den Prüfkalender, jede Angabe gegen datetime geprüft."""
    out = []
    tage = [calendar.monthrange(JAHR, m)[1] for m in range(1, 13)]
    assert tage == [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], tage
    assert not calendar.isleap(JAHR) and sum(tage) == 365
    assert datetime.date(JAHR, 1, 1).weekday() == 4  # Freitag
    for m in range(1, 13):
        a, e = datetime.date(JAHR, m, 1), datetime.date(JAHR, m, tage[m - 1])
        assert (e + datetime.timedelta(days=1)).month == (m % 12) + 1  # wirklich letzter Tag
        out.append(dict(m=m, name=MONATE[m - 1], tage=tage[m - 1],
                        von=f'{WT[a.weekday()]} {a:%d.%m.}', bis=f'{WT[e.weekday()]} {e:%d.%m.}'))
    return out

def pruefen():
    kal = kalender()
    # Beispiel 1
    monat = sum(c for _, _, c in BSP_LISTE)
    assert BSP_HAFT_JAHR % 12 == 0 and BSP_HAFT_JAHR // 12 == 500
    assert monat == 6998, monat
    jahr = monat * 12
    assert jahr == 83976, jahr
    # Beispiel 2: (36-32) ct * 1800 kWh = 7200 ct = 72 €, (11,50-10,00) €*12 = 18 €, Summe 90 €, /12 = 7,50 €
    b = BSP_BRIEF
    a_jahr = (b['ap_neu'] - b['ap_alt']) * b['kwh']
    g_jahr = (b['gp_neu'] - b['gp_alt']) * 12
    mehr_jahr = a_jahr + g_jahr
    assert (a_jahr, g_jahr, mehr_jahr) == (7200, 1800, 9000)
    assert mehr_jahr % 12 == 0 and mehr_jahr // 12 == 750
    # Beispiel 3
    diffs = [(v - n) for _, v, n in BSP_BILANZ]
    assert diffs == [1000, 999] and sum(diffs) == 1999
    assert [d * 12 for d in diffs] == [12000, 11988] and sum(diffs) * 12 == 23988 == sum(d * 12 for d in diffs)
    CHECKS['Tage je Monat'] = dict(zip(MONATE, [k['tage'] for k in kal]))
    CHECKS['Summe Tage / Schaltjahr'] = f"{sum(k['tage'] for k in kal)} / {calendar.isleap(JAHR)}"
    CHECKS['Prüfkalender (erster–letzter)'] = {k['name']: f"{k['von']}–{k['bis']}" for k in kal}
    CHECKS['Beispiel 1'] = ' + '.join(eur(c) for _, _, c in BSP_LISTE) + f' = {eur(monat)} pro Monat; × 12 = {eur(jahr)} pro Jahr; Haftpflicht {eur(BSP_HAFT_JAHR)} ÷ 12 = {eur(BSP_HAFT_JAHR // 12)}'
    CHECKS['Beispiel 2'] = f"(36 − 32) ct × 1.800 kWh = {eur(a_jahr)}; (11,50 − 10,00) € × 12 = {eur(g_jahr)}; Summe {eur(mehr_jahr)} pro Jahr; ÷ 12 = {eur(mehr_jahr // 12)} pro Monat"
    CHECKS['Beispiel 3'] = f"Unterschied {eur(diffs[0])} + {eur(diffs[1])} = {eur(sum(diffs))} pro Monat; × 12 = {eur(sum(diffs) * 12)} pro Jahr ({eur(diffs[0]*12)} + {eur(diffs[1]*12)})"
    return kal

# ---------- Zusatz-CSS ----------
def extra(fmt):
    a4 = fmt == 'A4'
    s = 1.0 if a4 else .5
    k = lambda a, b: a if a4 else b  # A4-Wert, A6-Wert
    return f"""
h1.k{{font-size:{k('30pt','15pt')};margin-top:{k('8mm','3.5mm')}}}
.sub{{font-size:{k('10pt','6.2pt')};margin-bottom:{k('5mm','2.2mm')}}}
.vl{{table-layout:fixed;font-size:{k('9pt','6.4pt')}}}
.vl th{{font-size:{k('6pt','5pt')};letter-spacing:.05em;white-space:normal;line-height:1.2;vertical-align:bottom;padding-right:{k('1.5mm','.8mm')}}}
.vl td{{height:{k('9.4mm','6.1mm')};padding:0 {k('1.2mm','.6mm')} 0 0;vertical-align:bottom}}
.vl td+td{{border-left:.5px solid {LINIE}}}
.vl td.nr{{color:{GRAU};font-size:{k('7pt','5pt')};font-weight:700;vertical-align:middle}}
.vl th.n{{text-align:right}}
.legende{{font-size:{k('7pt','5pt')};color:{GRAU};margin-top:{k('1.5mm','1mm')};line-height:1.35}}
.formel{{display:flex;align-items:flex-end;gap:{k('3mm','1.5mm')};border:{1.5*s+.5}px solid {NAVY};border-radius:{2*s+.5}px;padding:{k('3mm','1.6mm')} {k('4mm','2mm')};margin-top:{k('5mm','2.5mm')};font-variant-numeric:tabular-nums}}
.formel .fg{{flex:1}}
.formel .h{{font-size:{k('6pt','5pt')};letter-spacing:.06em;text-transform:uppercase;color:{GRAU};font-weight:700;margin-bottom:{k('1mm','.6mm')};white-space:nowrap}}
.formel .f{{border-bottom:{1.2*s+.3}px solid {NAVY};height:{k('8mm','5mm')}}}
.formel .f.ende{{border:{1.5*s+.4}px solid {TD};border-radius:{1.5*s+.4}px}}
.formel .o{{font-weight:800;font-size:{k('13pt','7.5pt')};padding-bottom:{k('1mm','.4mm')}}}
.kat{{display:grid;grid-template-columns:1fr 1fr;gap:{k('5mm 7mm','0')}}}
.kc{{border-top:{2*s+.5}px solid {NAVY};padding-top:{k('2mm','1.2mm')};margin-bottom:{k('0','2.4mm')}}}
.kc h3{{font-size:{k('12pt','8pt')};font-weight:800;letter-spacing:-.01em;margin:0;display:flex;justify-content:space-between;align-items:center}}
.kc p{{font-size:{k('7.5pt','5.4pt')};color:{GRAU};margin:{k('.8mm','.4mm')} 0 0}}
.kc .ln{{border-bottom:.6px solid {LINIE};height:{k('7.5mm','5.6mm')}}}
.box1{{display:inline-block;width:{k('3.4mm','2.4mm')};height:{k('3.4mm','2.4mm')};border:{1.2*s+.3}px solid {NAVY};border-radius:1px;vertical-align:middle;margin-right:{k('1.5mm','1mm')}}}
.kc h3 small{{font-size:{k('6.5pt','5pt')};font-weight:600;color:{GRAU};letter-spacing:0}}
.mon{{display:grid;grid-template-columns:{k('1fr 1fr 1fr','1fr 1fr')};gap:{k('4mm 5mm','2.2mm 3mm')}}}
.mc{{border:{1.2*s+.3}px solid {NAVY};border-radius:{2*s+.5}px;padding:{k('2.5mm 3mm','1.4mm 1.6mm')}}}
.mc h3{{font-size:{k('12pt','8pt')};font-weight:800;margin:0;letter-spacing:-.01em}}
.mc .d{{font-size:{k('7pt','5pt')};color:{GRAU};font-weight:600;margin:{k('.5mm','.2mm')} 0 {k('1.5mm','.8mm')};font-variant-numeric:tabular-nums}}
.mc .h{{font-size:{k('6pt','5pt')};letter-spacing:.06em;text-transform:uppercase;color:{GRAU};font-weight:700;margin-top:{k('1.5mm','.9mm')}}}
.mc .ln{{border-bottom:.6px solid {LINIE};height:{k('6.5mm','4.3mm')}}}
.mc .kb{{display:flex;align-items:flex-end;gap:{k('2mm','1mm')};margin-top:{k('2mm','1.2mm')}}}
.mc .kb .h{{margin:0;white-space:nowrap}}
.mc .kb .f{{flex:1;border-bottom:{1.2*s+.3}px solid {TD};height:{k('6mm','4mm')}}}
.mc .ok{{font-size:{k('7pt','5pt')};color:{GRAU};margin-top:{k('2mm','1.1mm')};font-weight:600}}
.fe{{display:grid;grid-template-columns:{k('1fr 1fr','1fr')};gap:{k('0 7mm','0')}}}
.fd{{display:flex;align-items:flex-end;gap:{k('2mm','1mm')};height:{k('9mm','6mm')};border-bottom:.6px solid {LINIE}}}
.fd .h{{font-size:{k('7.5pt','5.4pt')};font-weight:700;white-space:nowrap;padding-bottom:{k('1mm','.5mm')}}}
.fd .h small{{font-weight:600;color:{GRAU};font-size:{k('7pt','5.2pt')}}}
.sec{{font-size:{k('11pt','7.5pt')};font-weight:800;margin:{k('5mm','2.6mm')} 0 {k('1.2mm','.6mm')};letter-spacing:-.01em;display:flex;gap:{k('2mm','1.2mm')};align-items:baseline}}
.sec b{{color:{TD}}}
.pt{{table-layout:fixed;font-size:{k('8.5pt','6pt')}}}
.pt th{{font-size:{k('6pt','5pt')};letter-spacing:.06em}}
.pt td{{height:{k('9mm','6mm')};vertical-align:bottom;padding:0 {k('1.2mm','.6mm')} {k('1mm','.5mm')} 0}}
.pt td+td{{border-left:.5px solid {LINIE}}}
.pt td small{{color:{GRAU};font-size:{k('6.5pt','5pt')}}}
.rz{{display:grid;grid-template-columns:{k('1fr auto 1fr auto 1fr','1fr auto 1fr')};align-items:end;gap:{k('2mm','1mm')};margin-bottom:{k('2mm','1.2mm')};font-variant-numeric:tabular-nums}}
.rz .h{{font-size:{k('6pt','5pt')};letter-spacing:.04em;text-transform:uppercase;color:{GRAU};font-weight:700;line-height:1.2}}
.rz .f{{border-bottom:{1.2*s+.3}px solid {NAVY};height:{k('7mm','4.6mm')}}}
.rz .f.ende{{border:{1.2*s+.4}px solid {TD};border-radius:{1.5*s+.4}px}}
.rz .o{{font-weight:800;font-size:{k('11pt','7pt')};padding-bottom:{k('.8mm','.3mm')}}}
.ent{{display:flex;flex-wrap:wrap;gap:{k('1.5mm 6mm','1mm 3mm')};font-size:{k('8.5pt','6pt')};font-weight:600;margin:{k('2mm','1mm')} 0}}
.hw{{background:{CREME};padding:{k('3mm 4mm','1.6mm 2mm')};margin-top:{k('5mm','2.5mm')};font-size:{k('8.5pt','5.8pt')};font-weight:700;line-height:1.4}}
.hw span{{font-weight:400}}
.bt{{table-layout:fixed;font-size:{k('9pt','6.2pt')}}}
.bt th{{font-size:{k('6pt','5pt')};letter-spacing:.05em;white-space:normal;line-height:1.2;vertical-align:bottom}}
.bt th.n,.bt td.n{{text-align:right}}
.bt td{{height:{k('9mm','6.2mm')};vertical-align:bottom;padding:0 {k('1.2mm','.6mm')} {k('1mm','.5mm')} 0}}
.bt td+td{{border-left:.5px solid {LINIE}}}
.bt tr.sum td{{font-weight:800;box-shadow:inset 0 {1.5*s+.4}px 0 {NAVY};border-bottom:none}}
.box ol li{{margin-bottom:{k('2.2mm','1mm')}}}
.bsp{{font-variant-numeric:tabular-nums;width:100%;border-collapse:collapse;font-size:{k('9.5pt','6.2pt')}}}
.bsp td{{padding:{k('1.4mm','.7mm')} 0;border-bottom:.5px solid {LINIE}}}
.bsp td.n{{text-align:right;font-weight:700;white-space:nowrap;padding-left:{k('3mm','1.5mm')}}}
.bsp td.g{{color:{GRAU};font-size:{k('7.5pt','5.2pt')}}}
.bsp tr.sum td{{border-top:{1.5*s+.4}px solid {NAVY};border-bottom:none;font-weight:800;color:{TD}}}
.bsp tr.zw td{{font-weight:700}}
.aus{{font-size:{k('7.5pt','5.2pt')};color:{GRAU};margin:0 0 {k('2mm','1mm')}}}
.bh{{font-size:{k('11pt','7.5pt')};font-weight:800;margin:{k('5mm','2.4mm')} 0 {k('1mm','.5mm')}}}
"""

# ---------- Bausteine ----------
LABEL = lambda fmt: 'FIXKOSTEN-CHECK 2027' if fmt == 'A4' else 'FIXKOSTEN-CHECK'

def page(fmt, inner, rechts=None):
    return f"<div class='page'>{top(LABEL(fmt))}{inner}{foot(rechts) if rechts else foot()}</div>"

def summen(fmt):
    def g(h, ende=False):
        return f"<div class='fg'><div class='h'>{h}</div><div class='f{' ende' if ende else ''}'></div></div>"
    return f"<div class='formel'>{g('Summe pro Monat')}<div class='o'>× 12</div><div class='o'>=</div>{g('Summe pro Jahr', True)}</div>"

def vertragsliste(fmt):
    if fmt == 'A4':
        cg = "<colgroup><col style='width:6mm'><col style='width:20%'><col style='width:17%'><col style='width:11%'><col style='width:11%'><col style='width:11.5%'><col style='width:14%'><col></colgroup>"
        h = ('<tr><th>Nr.</th><th>Vertrag / Kategorie</th><th>Anbieter</th><th>Kosten pro Monat €</th><th>Zahlweise</th>'
             '<th>Laufzeit bis</th><th>Kündigungsfrist laut Vertrag</th><th>Nächster Prüftermin</th></tr>')
        rows = ''.join(f"<tr><td class='nr'>{i}</td>" + '<td></td>' * 7 + '</tr>' for i in range(1, ZEILEN + 1))
        leg = ("Zahlweise: m = monatlich, v = vierteljährlich, h = halbjährlich, j = jährlich. "
               "Wird nicht monatlich gezahlt, den Betrag auf einen Monat umrechnen (jährlich ÷ 12, halbjährlich ÷ 6, vierteljährlich ÷ 3). "
               "Die Kündigungsfrist steht im Vertrag, in den Vertragsunterlagen oder im Kundenkonto beim Anbieter.")
        inner = (f"<h1 class='k'>Meine <span>Verträge</span></h1><p class='sub'>Alles, was regelmäßig abgebucht wird – eine Zeile pro Vertrag.</p>"
                 f"<table class='vl'>{cg}{h}{rows}</table><p class='legende'>{leg}</p>{summen(fmt)}")
        return [page(fmt, inner, 'Vertragsliste · Beträge in Euro')]
    # A6: zwei Seiten mit gleichen Zeilennummern
    rows = lambda n: ''.join(f"<tr><td class='nr'>{i}</td>" + '<td></td>' * n + '</tr>' for i in range(1, ZEILEN + 1))
    cg1 = "<colgroup><col style='width:4mm'><col style='width:34%'><col style='width:28%'><col style='width:19%'><col></colgroup>"
    h1_ = "<tr><th>Nr.</th><th>Vertrag / Kategorie</th><th>Anbieter</th><th>€ pro Monat</th><th>Zahl&shy;weise</th></tr>"
    p1 = (f"<h1 class='k'>Meine <span>Verträge</span> 1/2</h1>"
          f"<table class='vl'>{cg1}{h1_}{rows(4)}</table><p class='legende'>Zahlweise: m, v, h, j. Nicht monatlich? Auf einen Monat umrechnen (jährlich ÷ 12).</p>")
    cg2 = "<colgroup><col style='width:4mm'><col style='width:28%'><col style='width:38%'><col></colgroup>"
    h2_ = "<tr><th>Nr.</th><th>Laufzeit bis</th><th>Kündigungsfrist laut Vertrag</th><th>Nächster Prüftermin</th></tr>"
    p2 = (f"<h1 class='k'>Meine <span>Verträge</span> 2/2</h1>"
          f"<table class='vl'>{cg2}{h2_}{rows(3)}</table>{summen(fmt)}")
    return [page(fmt, p1, 'Vertragsliste 1/2'), page(fmt, p2, 'Vertragsliste 2/2')]

def kat_karte(fmt, t, hint, n):
    lines = "<div class='ln'></div>" * n
    return f"<div class='kc'><h3>{t}<small><span class='box1'></span>übertragen</small></h3><p>{hint}</p>{lines}</div>"

def spickzettel(fmt):
    sub = 'Geh jede Kategorie durch: Was habe ich davon? Notiere den Anbieter und übertrage ihn dann in die Vertragsliste.'
    if fmt == 'A4':
        karten = ''.join(kat_karte(fmt, t, h, 3) for t, h in KATEGORIEN)
        inner = f"<h1 class='k'>Was habe ich <span>alles?</span></h1><p class='sub'>{sub}</p><div class='kat'>{karten}</div>"
        return [page(fmt, inner, 'Kategorien-Spickzettel')]
    out = []
    for j in range(2):
        karten = ''.join(kat_karte(fmt, t, h, 2) for t, h in KATEGORIEN[j * 5:(j + 1) * 5])
        kopf = f"<h1 class='k'>Was habe ich <span>alles?</span></h1><p class='sub'>Jede Kategorie durchgehen, Anbieter notieren, in die Vertragsliste übertragen.</p>" if j == 0 else f"<h1 class='k'>Was habe ich <span>alles?</span> 2/2</h1>"
        out.append(page(fmt, f"{kopf}<div class='kat' style='grid-template-columns:1fr'>{karten}</div>", f'Spickzettel {j+1}/2'))
    return out

def monat_karte(fmt, k):
    n = 2 if fmt == 'A4' else 2
    lines = "<div class='ln'></div>" * n
    return (f"<div class='mc'><h3>{k['name']}</h3><div class='d'>{k['von']} – {k['bis']}{JAHR} · {k['tage']} Tage</div>"
            f"<div class='h'>Was prüfe ich diesen Monat?</div>{lines}"
            f"<div class='kb'><div class='h'>Kündigen bis</div><div class='f'></div></div>"
            f"<div class='ok'><span class='box1'></span>erledigt</div></div>")

def pruefkalender(fmt, kal):
    sub = 'Prüftermine aus der Vertragsliste in den passenden Monat übertragen. „Kündigen bis“ selbst aus der Kündigungsfrist laut Vertrag ausrechnen und ein paar Tage Puffer lassen.'
    if fmt == 'A4':
        inner = f"<h1 class='k'>Prüfkalender <span>{JAHR}</span></h1><p class='sub'>{sub}</p><div class='mon'>{''.join(monat_karte(fmt, k) for k in kal)}</div>"
        return [page(fmt, inner, 'Prüfkalender')]
    out = []
    for j in range(2):
        teil = kal[j * 6:(j + 1) * 6]
        kopf = f"<h1 class='k'>Prüfkalender <span>{JAHR}</span></h1>" + ("<p class='sub'>Prüftermine eintragen, „Kündigen bis“ selbst ausrechnen, Puffer lassen.</p>" if j == 0 else '')
        if j: kopf = f"<h1 class='k'>Prüfkalender <span>{JAHR}</span> 2/2</h1>"
        out.append(page(fmt, f"{kopf}<div class='mon'>{''.join(monat_karte(fmt, k) for k in teil)}</div>", f'Prüfkalender {j+1}/2'))
    return out

def fd(label, klein=''):
    k = f' <small>{klein}</small>' if klein else ''
    return f"<div class='fd'><div class='h'>{label}{k}</div></div>"

def rz(fmt, teile):
    z = ''
    for t in teile:
        if t in ('×', '−', '+', '=', '÷ 100 =', '÷ 12 =', '× 12 ='):
            z += f"<div class='o'>{t}</div>"
        else:
            ende = t.startswith('!')
            z += f"<div><div class='h'>{t.lstrip('!')}</div><div class='f{' ende' if ende else ''}'></div></div>"
    cols = ' '.join('auto' if t in ('×', '−', '+', '=', '÷ 100 =', '÷ 12 =', '× 12 =') else '1fr' for t in teile)
    return f"<div class='rz' style='grid-template-columns:{cols}'>{z}</div>"

def brief_teile(fmt):
    a = (f"<div class='sec'><b>1</b>Der Brief</div><div class='fe'>{fd('Anbieter / Vertrag')}{fd('Brief vom')}{fd('Preis gilt ab')}"
         f"{fd('Sonderkündigung möglich bis', '(laut Brief)')}</div>")
    cg = "<colgroup><col style='width:" + ('34%' if fmt == 'A4' else '33%') + "'><col><col><col></colgroup>"
    pt = (f"<table class='pt'>{cg}<tr><th>Preis</th><th>alt</th><th>neu</th><th>Unterschied</th></tr>"
          f"<tr><td>Arbeitspreis <small>(Cent je kWh)</small></td><td></td><td></td><td></td></tr>"
          f"<tr><td>Grundpreis <small>(Einheit laut Brief)</small></td><td></td><td></td><td></td></tr></table>")
    b = f"<div class='sec'><b>2</b>Preis alt und neu</div>{pt}"
    if fmt == 'A4':
        r = (rz(fmt, ['Unterschied Arbeitspreis (Cent)', '×', "Verbrauch pro Jahr (<span style='text-transform:none'>kWh</span>)", '÷ 100 =', '!A: Euro pro Jahr'])
             + rz(fmt, ['Unterschied Grundpreis pro Monat (€)', '× 12 =', '!B: Euro pro Jahr'])
             + rz(fmt, ['A + B = Mehrkosten pro Jahr (€)', '÷ 12 =', '!Mehrkosten pro Monat (€)']))
    else:
        r = (rz(fmt, ['Unterschied Arbeitspreis (Cent)', '×', "Verbrauch pro Jahr (<span style='text-transform:none'>kWh</span>)"])
             + rz(fmt, ['Ergebnis der Zeile oben', '÷ 100 =', '!A: Euro pro Jahr'])
             + rz(fmt, ['Unterschied Grundpreis pro Monat (€)', '× 12 =', '!B: Euro pro Jahr'])
             + rz(fmt, ['A + B = Mehrkosten pro Jahr (€)', '÷ 12 =', '!Mehrkosten pro Monat (€)']))
    c = (f"<div class='sec'><b>3</b>Mehrkosten selbst ausrechnen</div><p class='aus'>Verbrauch steht auf der letzten Jahresabrechnung. "
         f"Ist der Grundpreis pro Jahr angegeben, erst durch 12 teilen.</p>{r}")
    d = (f"<div class='sec'><b>4</b>Vergleichen und entscheiden</div><div class='fe'>{fd('Vergleich gemacht am')}{fd('Bestes Angebot', '(€ pro Monat)')}</div>"
         f"<div class='ent'><span><span class='box1'></span>bleiben</span><span><span class='box1'></span>anderer Tarif, gleicher Anbieter</span>"
         f"<span><span class='box1'></span>Anbieter wechseln</span><span><span class='box1'></span>noch offen</span></div>"
         f"<div class='fe'>{fd('Entscheidung umgesetzt am')}{fd('Bestätigung erhalten am')}</div>")
    return a, b, c, d

def preisbrief(fmt):
    a, b, c, d = brief_teile(fmt)
    hw = f"<div class='hw'>{HINWEIS} <span>Diese Seite ist eine Ausfüll-Hilfe. Welche Fristen und Rechte für deinen Vertrag gelten, steht im Brief und in deinen Vertragsunterlagen.</span></div>"
    lh = '8mm' if fmt == 'A4' else '6mm'
    notiz = f"<div class='sec'><b>5</b>Notizen <span class='aus' style='font-weight:400;margin:0'>Kundennummer, Telefonat, Rückfragen</span></div>" + f"<div class='line' style='height:{lh}'></div>" * (2 if fmt == 'A4' else 4)
    if fmt == 'A4':
        inner = f"<h1 class='k'>Preiserhöhungs<span>brief</span> prüfen</h1><p class='sub' style='margin-bottom:0'>Für Strom, Gas oder jeden anderen Vertrag, der teurer wird. Erst ausfüllen, dann entscheiden.</p>{a}{b}{c}{d}{notiz}{hw}"
        return [page(fmt, inner, 'Keine Rechtsberatung')]
    p1 = f"<h1 class='k'>Preis<span>brief</span> prüfen</h1><p class='sub' style='margin-bottom:0'>Erst ausfüllen, dann entscheiden.</p>{a}{b}{notiz}"
    p2 = f"<h1 class='k'>Preis<span>brief</span> 2/2</h1>{c}{d}{hw}"
    return [page(fmt, p1, 'Keine Rechtsberatung'), page(fmt, p2, 'Keine Rechtsberatung')]

def bilanz(fmt):
    n = BILANZ_ZEILEN
    if fmt == 'A4':
        cg = "<colgroup><col style='width:30%'><col><col><col><col style='width:19%'></colgroup>"
        h = "<tr><th>Vertrag</th><th class='n'>vorher € / Monat</th><th class='n'>nachher € / Monat</th><th class='n'>Unterschied € / Monat</th><th class='n'>× 12 = € / Jahr</th></tr>"
        sumr = "<tr class='sum'><td>Summe</td><td></td><td></td><td></td><td></td></tr>"
    else:
        cg = "<colgroup><col style='width:31%'><col><col><col><col style='width:20%'></colgroup>"
        h = "<tr><th>Vertrag</th><th class='n'>vorher /Monat</th><th class='n'>nachher /Monat</th><th class='n'>Unter-schied /Monat</th><th class='n'>× 12 = pro Jahr</th></tr>"
        sumr = "<tr class='sum'><td>Summe</td><td></td><td></td><td></td><td></td></tr>"
    rows = ''.join('<tr>' + '<td></td>' * 5 + '</tr>' for _ in range(n))
    tab = f"<table class='bt'>{cg}{h}{rows}{sumr}</table>"
    def g(hh, ende=False):
        return f"<div class='fg'><div class='h'>{hh}</div><div class='f{' ende' if ende else ''}'></div></div>"
    formel = f"<div class='formel'>{g('vorher')}<div class='o'>−</div>{g('nachher')}<div class='o'>=</div>{g('pro Monat')}<div class='o'>× 12</div>{g('pro Jahr', True)}</div>"
    if fmt == 'A4':
        wohin = "<div class='box'><h2>Wohin mit dem Unterschied?</h2><p class='small' style='margin:0'>Zum Beispiel als Dauerauftrag in einen Spartopf. Betrag und Ziel:</p><div class='line'></div></div>"
        inner = f"<h1 class='k'>Spar-<span>Bilanz</span> {JAHR}</h1><p class='sub'>Was hat der Check gebracht? Pro Vertrag: vorher, nachher, Unterschied. Rechnung: (vorher − nachher) × 12 = Unterschied pro Jahr.</p>{tab}{formel}{wohin}"
        return [page(fmt, inner, 'Spar-Bilanz · Beträge in Euro')]
    inner = f"<h1 class='k'>Spar-<span>Bilanz</span></h1><p class='sub'>(vorher − nachher) × 12 = Unterschied pro Jahr. Beträge in Euro.</p>{tab}"
    return [page(fmt, inner, 'Spar-Bilanz')]

SCHRITTE = [
    '<b>Sammeln:</b> Kontoauszüge der letzten 12 Monate durchgehen. Achte auch auf Beträge, die nur einmal im Jahr abgehen. Der Kategorien-Spickzettel hilft, nichts zu vergessen.',
    '<b>Eintragen:</b> Jeden Vertrag in die Vertragsliste. Nicht monatliche Beträge auf einen Monat umrechnen. Laufzeit und Kündigungsfrist stehen im Vertrag, in den Unterlagen oder im Kundenkonto. Unten die Summe pro Monat bilden und mal 12 nehmen.',
    '<b>Prüftermine setzen:</b> Für jeden Vertrag einen Prüftermin wählen und in den Prüfkalender übertragen. „Kündigen bis“ rechnest du selbst aus der Frist laut Vertrag aus – lieber mit ein paar Tagen Puffer.',
    '<b>Preisbrief prüfen:</b> Kommt ein Brief mit neuen Preisen, die Seite „Preiserhöhungsbrief prüfen“ ausfüllen, die Mehrkosten ausrechnen, vergleichen und erst dann entscheiden.',
    '<b>Bilanz ziehen:</b> Jede Änderung in die Spar-Bilanz eintragen. Den Unterschied pro Jahr kannst du zum Beispiel in einen Spartopf lenken.',
]

def bsp1():
    rows = ''.join(f"<tr><td>{n} <span class='g'>({z})</span></td><td class='n'>{eur(c)}</td></tr>" for n, z, c in BSP_LISTE)
    monat = sum(c for _, _, c in BSP_LISTE)
    rows = rows.replace("<span class='g'>", "<span style='color:#5B6585'>")
    return (f"<div class='bh'>Beispiel 1: Summe pro Monat und pro Jahr</div><p class='aus'>Ausgedachte Zahlen, nur um die Rechnung zu zeigen. Haftpflicht: 60,00 € jährlich ÷ 12 = 5,00 € pro Monat.</p>"
            f"<table class='bsp'>{rows}<tr class='zw'><td>Summe pro Monat</td><td class='n'>{eur(monat)}</td></tr>"
            f"<tr class='sum'><td>× 12 = Summe pro Jahr</td><td class='n'>{eur(monat * 12)}</td></tr></table>")

def bsp2():
    b = BSP_BRIEF
    a = (b['ap_neu'] - b['ap_alt']) * b['kwh']; g = (b['gp_neu'] - b['gp_alt']) * 12; s = a + g
    z = [(f"A: ({b['ap_neu']} − {b['ap_alt']}) Cent × {b['kwh']:,} kWh ÷ 100".replace(',', '.'), eur(a)),
         (f"B: ({b['gp_neu']/100:.2f} − {b['gp_alt']/100:.2f}) € Grundpreis × 12".replace('.', ','), eur(g)),
         ('A + B = Mehrkosten pro Jahr', eur(s))]
    rows = ''.join(f"<tr{' class=zw' if i == 2 else ''}><td>{t}</td><td class='n'>{v}</td></tr>" for i, (t, v) in enumerate(z))
    return (f"<div class='bh'>Beispiel 2: Preisbrief Strom</div><p class='aus'>Ausgedachte Zahlen, kein echter Tarif: Arbeitspreis von 32 auf 36 Cent je kWh, "
            f"Grundpreis von 10,00 auf 11,50 € pro Monat, Verbrauch 1.800&nbsp;kWh im Jahr.</p>"
            f"<table class='bsp'>{rows}<tr class='sum'><td>÷ 12 = Mehrkosten pro Monat</td><td class='n'>{eur(s // 12)}</td></tr></table>")

def bsp3():
    rows = ''.join(f"<tr><td>{n}: {eur(v)} − {eur(nn)}</td><td class='n'>{eur((v - nn) * 12)}</td></tr>" for n, v, nn in BSP_BILANZ)
    d = sum(v - nn for _, v, nn in BSP_BILANZ)
    return (f"<div class='bh'>Beispiel 3: Spar-Bilanz</div><p class='aus'>Ausgedachte Zahlen. Unterschied pro Monat × 12 = pro Jahr.</p>"
            f"<table class='bsp'>{rows}<tr class='sum'><td>Summe: {eur(d)} pro Monat × 12</td><td class='n'>{eur(d * 12)}</td></tr></table>")

def anleitung(fmt):
    st = ''.join(f'<li>{s}</li>' for s in SCHRITTE)
    hw = f"<div class='hw'>{HINWEIS} <span>Die Vorlage enthält bewusst keine gesetzlichen Fristen. Maßgeblich ist, was in deinem Vertrag und im Brief deines Anbieters steht.</span></div>"
    if fmt == 'A4':
        p1 = f"<h1 class='k'>So <span>klappt es</span></h1><div class='box'><h2>In 5 Schritten</h2><ol>{st}</ol></div>{hw}{bsp1()}"
        p2 = f"<h1 class='k'>Rechen<span>beispiele</span></h1><p class='sub' style='margin-bottom:0'>Alle Zahlen auf dieser Seite sind ausgedacht und zeigen nur, wie gerechnet wird.</p>{bsp2()}{bsp3()}<div class='creme'><p style='margin:0'><b>Tipp:</b> Trag die Summe pro Jahr aus der Vertragsliste auch in deinen Jahresplan ein. Dann siehst du auf einen Blick, wie viel jeden Monat fest verplant ist.</p></div>"
        return [page(fmt, p1, 'Anleitung'), page(fmt, p2, 'Ausgedachte Zahlen')]
    p1 = f"<h1 class='k'>So <span>klappt es</span></h1><div class='box' style='margin-top:1.5mm'><h2>In 5 Schritten</h2><ol>{st}</ol></div>{hw}"
    p2 = f"<h1 class='k'>Rechen<span>beispiele</span></h1><p class='sub' style='margin-bottom:0'>Ausgedachte Zahlen, nur zum Zeigen der Rechnung.</p>{bsp1()}{bsp2()}{bsp3()}"
    return [page(fmt, p1, 'Anleitung'), page(fmt, p2, 'Ausgedachte Zahlen')]

def seiten(fmt, kal):
    return vertragsliste(fmt) + spickzettel(fmt) + pruefkalender(fmt, kal) + preisbrief(fmt) + bilanz(fmt) + anleitung(fmt)

def html(fmt, pages):
    return f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{css(fmt)}{extra(fmt)}</style></head><body>{''.join(pages)}</body></html>"

# ---------- Rendern ----------
OV_JS = """[...document.querySelectorAll('.page')].map((p,i)=>{const r=p.getBoundingClientRect();let bad=[];
p.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom-1||q.right>r.right+1))bad.push(e.className||e.tagName)});
const f=p.querySelector('.foot');if(f){const fr=f.getBoundingClientRect();p.querySelectorAll(':scope > *:not(.foot)').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>fr.top-1)bad.push('ueber-fuss:'+(e.className||e.tagName))})}
p.querySelectorAll('td,th,.h,.fd .h,li,p').forEach(e=>{if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible')bad.push('abgeschnitten:'+(e.className||e.tagName))});
return [i+1,bad.slice(0,4)]}).filter(x=>x[1].length)"""

VERBOTEN = [r'§', r'%', r'StromGVV', r'GasGVV', r'EnWG', r'BGB', r'\bWochen\b', r'Paragraf', r'garantiert']

def pruefen_pdf(d, fmt):
    import fitz
    minsize, texte = 99, []
    for p in d:
        t = p.get_text()
        texte.append(t)
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if s['text'].strip():
                        minsize = min(minsize, s['size'])
    alles = '\n'.join(texte)
    treffer = [v for v in VERBOTEN if re.search(v, alles)]
    assert not treffer, (fmt, treffer)
    assert 'Keine Rechtsberatung' in alles and 'Verbraucherzentrale' in alles
    assert alles.count('Ausgedachte') + alles.count('ausgedacht') >= 3, 'Beispiele nicht gekennzeichnet'
    for k in kalender():
        assert f"{k['von']} – {k['bis']}{JAHR}" in alles.replace('\n', ' '), k
    grenze = 5.0 if fmt == 'A6' else 5.5
    assert minsize >= grenze - 0.05, (fmt, minsize)
    return round(minsize, 2), len(treffer)

def main():
    import fitz
    from playwright.sync_api import sync_playwright
    kal = pruefen()
    seiten_dir = os.path.join(GEN, 'seiten', SLUG)
    os.makedirs(seiten_dir, exist_ok=True)
    for f in os.listdir(seiten_dir):
        os.remove(os.path.join(seiten_dir, f))
    zahl = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fmt in ('A4', 'A6'):
            pages = seiten(fmt, kal)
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
            mins, _ = pruefen_pdf(d, fmt)
            CHECKS[f'{fmt}: Seiten / kleinste Schrift / Überlauf'] = f"{d.page_count} / {mins} pt / {ov or 'keiner'}"
            for i, p in enumerate(d):
                p.get_pixmap(dpi=150 if fmt == 'A4' else 220).save(os.path.join(seiten_dir, f'{fmt}-{i+1}.png'))
            if fmt == 'A4':
                d[0].get_pixmap(dpi=250).save(os.path.join(seiten_dir, 'gross-1.png'))
            d.close()
            print(fmt, 'Seiten', zahl[fmt], 'Überlauf', ov or 'keiner')
        import previews
        from meta import META
        m = META[SLUG]
        assert m['seiten_a4'] == zahl['A4'] and m['seiten_a6'] == zahl['A6'], (m, zahl)
        Bp = previews.B
        def shot(body, path):
            pg = br.new_page(viewport={'width': 2000, 'height': 2000}); pg.set_content(f"<style>{previews.CSS}</style>" + body)
            pg.wait_for_timeout(300); pg.screenshot(path=path); pg.close()
        shot(previews.v1(m, Bp(os.path.join(seiten_dir, 'A4-1.png'))), os.path.join(HERE, 'vorschau-1.png'))
        shot(previews.v2(m, Bp(os.path.join(seiten_dir, 'A4-4.png')), Bp(os.path.join(seiten_dir, 'A6-1.png'))), os.path.join(HERE, 'vorschau-2.png'))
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

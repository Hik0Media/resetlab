import base64, datetime
F='/tmp/fonts/package/files/'
def f64(w): return base64.b64encode(open(F+f'inter-latin-{w}-normal.woff2','rb').read()).decode()
fonts=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{f64(w)}) format('woff2')}}" for w in (400,600,700,800))
icon='data:image/png;base64,'+base64.b64encode(open('/tmp/icon.png','rb').read()).decode()
start=datetime.date(2027,1,4)  # Montag KW 1/2027 (ISO)
def rows(order):
    out=[];total=0
    for i,amt in enumerate(order):
        total+=amt; d=start+datetime.timedelta(weeks=i)
        out.append(f"<tr><td class='w'>{i+1}</td><td class='d'>{d:%d.%m.}</td><td class='a'>{amt} €</td><td class='s'>{total:,} €</td><td class='c'><span></span></td></tr>".replace(',', '.'))
    return out
def table(order):
    r=rows(order); cols=[r[i:i+13] for i in range(0,52,13)]
    head="<tr><th>KW</th><th>ab</th><th>Betrag</th><th>Summe</th><th></th></tr>"
    return ''.join(f"<table>{head}{''.join(c)}</table>" for c in cols)
css=f"""{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:#1A2B5F;background:#fff}}
.page{{width:210mm;height:297mm;padding:16mm 14mm 12mm;position:relative;page-break-after:always}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:9pt;font-weight:700;letter-spacing:.2em}}
.top .b{{display:flex;align-items:center;gap:8px}}.top img{{width:20px}}
.dot{{display:inline-block;width:7px;height:7px;border-radius:50%;background:#D4896A;margin-right:8px}}
h1{{font-weight:800;font-size:34pt;letter-spacing:-.03em;line-height:1;margin:10mm 0 3mm}}
h1 span{{color:#B86E50}}
.sub{{font-size:10.5pt;color:#5B6585;margin:0 0 7mm;max-width:150mm}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm}}
table{{border-collapse:collapse;font-size:9pt;width:100%}}
th{{padding-right:1.6mm!important;font-size:6.5pt;letter-spacing:.12em;text-transform:uppercase;text-align:left;color:#5B6585;padding:0 0 2mm;border-bottom:1.5px solid #1A2B5F}}
td{{padding:1.55mm 1.6mm 1.55mm 0;border-bottom:.5px solid #D9D1C7;font-variant-numeric:tabular-nums}}
td.w{{font-weight:700;width:7mm}}td.c{{width:5mm;text-align:right;padding-right:0}}td.d{{color:#5B6585;font-size:7.5pt}}td.a{{font-weight:700}}td.s{{color:#5B6585;font-size:7.5pt}}
td.c span{{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #1A2B5F;border-radius:1px}}
.ziel{{margin-top:7mm;display:flex;justify-content:space-between;align-items:end;border-top:2px solid #1A2B5F;padding-top:4mm}}
.ziel b{{font-size:30pt;font-weight:800;color:#B86E50;letter-spacing:-.03em}}
.ziel small{{font-size:9pt;color:#5B6585;display:block;max-width:105mm}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:10mm;font-size:7.5pt;color:#5B6585;display:flex;justify-content:space-between}}
.v{{display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:4mm}}
.box{{border-top:2px solid #1A2B5F;padding-top:4mm}}
.box h2{{font-size:15pt;font-weight:800;margin:0 0 2mm;letter-spacing:-.02em}}
.box p,.box li{{font-size:10pt;line-height:1.5;margin:0 0 2mm}}
.box .big{{font-size:24pt;font-weight:800;color:#B86E50}}
.tipps{{margin-top:9mm}}.tipps ol{{padding-left:5mm}}
.wohin{{margin-top:9mm;background:#F2EDE8;padding:6mm 7mm}}
.wohin h2{{margin:0 0 2mm;font-size:15pt;font-weight:800}}.wohin p{{margin:0;font-size:10pt;line-height:1.5}}
"""
p1=f"""<div class='page'>
<div class='top'><span class='b'><img src='{icon}'>RESET LAB</span><span><span class='dot'></span>SPAR-CHALLENGE 2027</span></div>
<h1>52-Wochen-<br><span>Challenge</span> 2027</h1>
<p class='sub'>Jede Woche legst du so viele Euro zurück, wie die Woche zählt. Woche 1: 1 €, Woche 52: 52 €. Kreuz ab, was geschafft ist – Lücken holst du einfach nach.</p>
<div class='grid'>{table(list(range(1,53)))}</div>
<div class='ziel'><small>Nach 52 Wochen hast du – ohne einen einzigen großen Betrag – gespart:</small><b>1.378 €</b></div>
<div class='foot'><span>roadmapforyourfuture.de</span><span>Wochenstart jeweils montags (Kalenderwochen 2027)</span></div></div>"""
p2=f"""<div class='page'>
<div class='top'><span class='b'><img src='{icon}'>RESET LAB</span><span><span class='dot'></span>SO KLAPPT ES</span></div>
<h1>Zwei <span>Varianten</span>,<br>drei Regeln.</h1>
<div class='v'>
 <div class='box'><h2>Rückwärts</h2><p>Du startest mit 52 € und endest mit 1 €. Die großen Beträge fallen in den Januar statt in den teuren Dezember.</p><p class='big'>1.378 €</p></div>
 <div class='box'><h2>Doppelt</h2><p>Jeder Betrag mal zwei: Woche 1 = 2 €, Woche 52 = 104 €. Für alle, die schon ein Polster haben.</p><p class='big'>2.756 €</p></div>
</div>
<div class='box tipps'><h2>Die drei Regeln</h2><ol>
 <li><b>Dauerauftrag statt Disziplin.</b> Richte die Überweisung einmal ein – jeden Montag, auf ein eigenes Konto.</li>
 <li><b>Eigenes Konto, nicht Sparschwein.</b> Was getrennt liegt, gibst du nicht aus.</li>
 <li><b>Lücke? Weiter.</b> Eine verpasste Woche ist kein Abbruch. Nachholen, abhaken, weiter.</li></ol></div>
<div class='box tipps'><h2>Wofür sparst du?</h2><p>Schreib dein Ziel auf – Urlaub, Notgroschen, neues Fahrrad. Mit Ziel hältst du länger durch.</p><p style='border-bottom:1.5px solid #1A2B5F;height:12mm'></p></div><div class='wohin'><h2>Wohin mit dem Geld?</h2><p>Am besten auf ein Tagesgeldkonto: getrennt vom Girokonto, täglich verfügbar, und das Geld bekommt Zinsen. Welche Konten sich eignen und worauf du beim Vergleich achtest, steht auf roadmapforyourfuture.de/notgroschen</p></div>
<div class='foot'><span>RESET LAB · roadmapforyourfuture.de</span><span>Keine Anlageberatung. Stand: Dezember 2026</span></div></div>"""
open('tracker.html','w').write(f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{css}</style></head><body>{p1}{p2}</body></html>")

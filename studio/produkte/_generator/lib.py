import base64, os
H=os.path.dirname(os.path.abspath(__file__))
PINS=os.path.normpath(os.path.join(H,'..','..','..','pins'))  # Fallback: fonts/ und img/ direkt aus pins/ (kein Kopieren nötig)
def _pfad(p): return os.path.join(H,p) if os.path.exists(os.path.join(H,p)) else os.path.join(PINS,p)
B=lambda p: base64.b64encode(open(_pfad(p),'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{B(f'fonts/inter-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400,600,700,800))
ICON='data:image/png;base64,'+B('img/icon.png')
NAVY='#1A2B5F'; TERRA='#D4896A'; TD='#B86E50'; CREME='#F2EDE8'; GRAU='#5B6585'; LINIE='#D9D1C7'
def css(fmt):
    if fmt=='A4':
        W,Hh,pad='210mm','297mm','15mm 14mm 12mm 14mm'; s=1.0
    else:
        W,Hh,pad='105mm','148mm','7mm 7mm 6mm 12mm'; s=0.5
    return FONTS+f"""@page{{size:{W} {Hh};margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,sans-serif;color:{NAVY};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:{W};height:{Hh};padding:{pad};position:relative;page-break-after:always;overflow:hidden}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:{9*s+1.5}pt;font-weight:700;letter-spacing:.2em}}
.top .b{{display:flex;align-items:center;gap:{8*s}px}}.top img{{width:{20*s+4}px}}
.dot{{display:inline-block;width:{7*s+1}px;height:{7*s+1}px;border-radius:50%;background:{TERRA};margin-right:{6*s+2}px}}
h1{{font-weight:800;font-size:{30*s+3}pt;letter-spacing:-.03em;line-height:1.02;margin:{8*s+1}mm 0 {3*s}mm}}
h1 span{{color:{TD}}}
.sub{{font-size:{10*s+2}pt;color:{GRAU};margin:0 0 {6*s}mm;line-height:1.4}}
.grid{{display:grid;gap:{1.6*s+.4}mm}}
.cell{{border:{1.2*s+.3}px solid {NAVY};border-radius:{2*s+.5}px;display:flex;align-items:center;justify-content:center;font-weight:700;font-variant-numeric:tabular-nums}}
.foot{{position:absolute;left:{'14mm' if fmt=='A4' else '12mm'};right:{'14mm' if fmt=='A4' else '7mm'};bottom:{'9mm' if fmt=='A4' else '4mm'};font-size:{7.5*s+1.8}pt;color:{GRAU};display:flex;justify-content:space-between}}
.ziel{{margin-top:{5*s+1}mm;display:flex;justify-content:space-between;align-items:end;border-top:{2*s+.5}px solid {NAVY};padding-top:{3*s+1}mm}}
.ziel b{{font-size:{26*s+4}pt;font-weight:800;color:{TD};letter-spacing:-.03em}}
.ziel small{{font-size:{9*s+2}pt;color:{GRAU};max-width:60%}}
table{{border-collapse:collapse;width:100%;font-size:{9*s+2.2}pt}}
th{{font-size:{6.5*s+1.8}pt;letter-spacing:.12em;text-transform:uppercase;text-align:left;color:{GRAU};padding:0 0 {1.5*s+.5}mm;border-bottom:{1.5*s+.4}px solid {NAVY}}}
td{{padding:{1.4*s+.5}mm {1.4*s+.4}mm {1.4*s+.5}mm 0;border-bottom:.5px solid {LINIE};font-variant-numeric:tabular-nums}}
td.w{{font-weight:700}}td.d,td.s{{color:{GRAU};font-size:{7.5*s+1.8}pt}}td.a{{font-weight:700}}
td.c{{text-align:right;padding-right:0}}td.c span{{display:inline-block;width:{3.4*s+1}mm;height:{3.4*s+1}mm;border:{1.2*s+.3}px solid {NAVY};border-radius:1px}}
.box{{border-top:{2*s+.5}px solid {NAVY};padding-top:{3*s+1}mm;margin-top:{6*s+1}mm}}
.box h2{{font-size:{14*s+2}pt;font-weight:800;margin:0 0 {2*s}mm;letter-spacing:-.02em}}
.box p,.box li{{font-size:{10*s+2}pt;line-height:1.45;margin:0 0 {1.6*s+.4}mm}}
.box ol,.box ul{{padding-left:{5*s+1}mm;margin:0}}
.creme{{background:{CREME};padding:{5*s+1}mm {6*s+1}mm;margin-top:{6*s+1}mm}}
.line{{border-bottom:{1.2*s+.3}px solid {NAVY};height:{9*s+2}mm}}
.a4w table{{font-size:8.6pt;table-layout:fixed}}.a4w th,.a4w td{{white-space:nowrap}}.a4w th{{padding-right:0;letter-spacing:.04em;font-size:6pt}}.a4w td{{padding:2.6mm .6mm 2.6mm 0}}.a4w col.w{{width:5.5mm}}.a4w col.d{{width:9mm}}.a4w col.a{{width:9.5mm}}.a4w col.s{{width:12mm}}.a4w col.c{{width:4.5mm}}.a4w td.d,.a4w td.s{{font-size:6.8pt}}
.small{{font-size:{8*s+2}pt;color:{GRAU}}}
"""
def top(label): return f"<div class='top'><span class='b'><img src='{ICON}'>RESET LAB</span><span><span class='dot'></span>{label}</span></div>"
def foot(r='Zum Ausdrucken. Nur für den persönlichen Gebrauch.'): return f"<div class='foot'><span>RESET LAB · ResetLabDE auf Etsy</span><span>{r}</span></div>"
def doc(fmt,pages): return f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{css(fmt)}</style></head><body>{''.join(pages)}</body></html>"
def eur(c):  # cents -> '1.234,50 €' or '12 €'
    e,ct=divmod(c,100); s=f"{e:,}".replace(',','.')
    return f"{s} €" if ct==0 else f"{s},{ct:02d} €"

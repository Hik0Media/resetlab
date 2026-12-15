import datetime
from lib import *
START=datetime.date(2027,1,4)
def weeks(order):
    out=[];t=0
    for i,a in enumerate(order):
        t+=a; d=START+datetime.timedelta(weeks=i)
        out.append((i+1,f"{d:%d.%m.}",f"{a} €",f"{t:,} €".replace(',','.')))
    return out,t
def wtable(rows):
    h="<tr><th>KW</th><th>ab</th><th>Betrag</th><th>Summe</th><th></th></tr>"
    return "<table><colgroup><col class='w'><col class='d'><col class='a'><col class='s'><col class='c'></colgroup>"+h+''.join(f"<tr><td class='w'>{w}</td><td class='d'>{d}</td><td class='a'>{a}</td><td class='s'>{s}</td><td class='c'><span></span></td></tr>" for w,d,a,s in rows)+"</table>"
VAR=[('Klassisch','vorwärts',list(range(1,53)),'Woche 1: 1 €, Woche 52: 52 €.'),
     ('Rückwärts','rückwärts',list(range(52,0,-1)),'Woche 1: 52 €, Woche 52: 1 €. Die großen Beträge liegen im Januar, nicht im teuren Dezember.'),
     ('Doppelt','doppelt',[2*i for i in range(1,53)],'Jeder Betrag mal zwei: Woche 1: 2 €, Woche 52: 104 €.')]
CHECKS={}
def p52(fmt):
    pages=[]
    for name,slug,order,txt in VAR:
        rows,t=weeks(order); CHECKS[f'52 {name}']=t
        if fmt=='A4':
            cols=[rows[i:i+13] for i in range(0,52,13)]
            grid="<div class='grid a4w' style='grid-template-columns:repeat(4,1fr);gap:3mm'>"+''.join(wtable(c) for c in cols)+"</div>"
            pages.append(f"<div class='page'>{top('52-WOCHEN-CHALLENGE 2027')}<h1>52 Wochen · <span>{name}</span></h1><p class='sub'>{txt} Kreuz ab, was geschafft ist – Lücken holst du einfach nach.</p>{grid}<div class='ziel'><small>Nach 52 Wochen hast du gespart:</small><b>{t:,} €</b></div>{foot('Wochenstart montags, Kalenderwochen 2027')}</div>".replace(f"{t:,} €",f"{t:,} €".replace(',','.')))
        else:
            for k,part in enumerate([rows[:26],rows[26:]]):
                cols=[part[:13],part[13:]]
                grid="<div class='grid' style='grid-template-columns:1fr 1fr;gap:3mm'>"+''.join(wtable(c) for c in cols)+"</div>"
                z=f"<div class='ziel'><small>Gespart nach 52 Wochen:</small><b>{f'{t:,}'.replace(',','.')} €</b></div>" if k==1 else ""
                pages.append(f"<div class='page'>{top('52 WOCHEN 2027')}<h1 style='font-size:15pt'>{name} <span>{k+1}/2</span></h1><p class='sub'>{txt if k==0 else 'Weiter geht’s – Woche 27 bis 52.'}</p>{grid}{z}{foot('KW 2027, ab Montag')}</div>")
    pages.append(anleitung(fmt,'52-WOCHEN-CHALLENGE','So klappt es',[
        'Such dir eine Variante aus: klassisch, rückwärts oder doppelt.',
        'Leg jeden Montag den Betrag der Woche zurück – am besten per Dauerauftrag auf ein eigenes Konto oder in einen Umschlag.',
        'Kreuz das Kästchen ab. In der Spalte „Summe“ siehst du, wie viel schon zusammen ist.',
        'Eine Woche verpasst? Kein Abbruch. Nachholen, abhaken, weiter.'],'Klassisch und rückwärts: 1.378 € · doppelt: 2.756 €'))
    return pages
def anleitung(fmt,label,title,steps,ergebnis):
    st=''.join(f"<li>{s}</li>" for s in steps)
    goal="<div class='box'><h2>Mein Sparziel</h2><p class='small'>Wofür sparst du? Mit Ziel hältst du länger durch.</p><div class='line'></div><div class='line'></div></div>"
    return f"<div class='page'>{top(label)}<h1>{title.split(' ',1)[0]} <span>{title.split(' ',1)[1]}</span></h1><div class='box'><h2>Schritt für Schritt</h2><ol>{st}</ol></div><div class='creme'><p style='margin:0;font-weight:700'>{ergebnis}</p></div>{goal}{foot()}</div>"
def cells_page(fmt,label,title,sub,items,cols,cellh,fs,ziel=None,gap=None):
    gs=f';gap:{gap}mm' if gap else ''
    g=f"<div class='grid' style='grid-template-columns:repeat({cols},1fr){gs}'>"+''.join(f"<div class='cell' style='height:{cellh}mm;font-size:{fs}pt'>{x}</div>" for x in items)+"</div>"
    z=f"<div class='ziel'><small>{ziel[0]}</small><b>{ziel[1]}</b></div>" if ziel else ""
    return f"<div class='page'>{top(label)}<h1>{title}</h1><p class='sub'>{sub}</p>{g}{z}{foot()}</div>"
def p100(fmt):
    items=[f"{i} €" for i in range(1,101)]; t=sum(range(1,101)); CHECKS['100 Umschläge']=t
    sub='Nummerier 100 Umschläge von 1 bis 100. Zieh einen, steck den Betrag hinein und streich das Feld durch – in welcher Reihenfolge, entscheidest du.'
    if fmt=='A4':
        pages=[cells_page(fmt,'100-UMSCHLÄGE-CHALLENGE',"100 <span>Umschläge</span>",sub,items,10,15.5,11,('Alle 100 Umschläge gefüllt:',eur(t*100)))]
    else:
        pages=[cells_page(fmt,'100 UMSCHLÄGE',f"Umschläge <span>{k+1}/2</span>",'Feld durchstreichen, wenn der Umschlag gefüllt ist.' if k==0 else 'Umschlag 51 bis 100.',items[k*50:(k+1)*50],5,7.2,7,('Alle gefüllt:',eur(t*100)) if k==1 else None) for k in range(2)]
    pages.append(anleitung(fmt,'100-UMSCHLÄGE-CHALLENGE','So klappt es',[
        'Beschrifte 100 Umschläge mit 1 bis 100 (oder nutze nur dieses Blatt und eine Spardose).',
        'Zieh einen Umschlag – oder wähle ein Feld –, leg den Betrag in Euro hinein und streich das Feld durch.',
        'Rechne ehrlich mit deinem Budget: Die großen Beträge sind viel Geld. Zwei oder drei Felder pro Woche sind ein gutes Tempo.',
        'Bargeld zu Hause bringt keine Zinsen – größere Beträge zwischendurch aufs Sparkonto bringen.'],f'Alle 100 Felder ergeben {eur(t*100)}.'))
    return pages
def p365(fmt):
    t=sum(range(1,366)); CHECKS['365 Tage (Cent)']=t
    items=[str(i) for i in range(1,366)]
    sub='Jeden Tag ein Feld: Die Zahl ist der Betrag in Cent. 1 = 1 Cent, 365 = 3,65 €. Streich durch, was im Glas ist – Reihenfolge egal.'
    if fmt=='A4':
        pages=[cells_page(fmt,'365-TAGE-KLEINGELD-CHALLENGE',"365 Tage <span>Kleingeld</span>",sub,items,15,5.3,7.5,('Alle 365 Felder in Cent ergeben:',eur(t)),gap=1.3)]
    else:
        per=98; chunks=[items[i:i+per] for i in range(0,365,per)]
        pages=[cells_page(fmt,'365 TAGE',f"Kleingeld <span>{k+1}/{len(chunks)}</span>",'Zahl = Cent. Durchstreichen, wenn gespart.',c,7,5.6,6,('Alle 365 Felder:',eur(t)) if k==len(chunks)-1 else None) for k,c in enumerate(chunks)]
    pages.append(anleitung(fmt,'365-TAGE-KLEINGELD','So klappt es',[
        'Stell ein Glas oder eine Spardose bereit.',
        'Wähl jeden Tag ein Feld und leg die Zahl in Cent hinein: Feld 120 = 1,20 €.',
        'Kleine Feld-Zahlen für knappe Tage, große für gute Tage – du entscheidest.',
        'Am Ende des Jahres zählst du nach und bringst das Geld aufs Sparkonto.'],f'Alle 365 Felder ergeben {eur(t)}.'))
    pages.append(bonus2(fmt))
    return pages
# Bonusseite 2-€-Kleingeld-Challenge (ab 15.12.2026): 10 x 10 Münzen, laufende Summe am Zeilenende
B2_SP,B2_ZE=10,10; B2_BEISPIEL=5000  # Beispiel-Ziel in Cent (50 €)
def bonus2_check():
    zeilen=[200*B2_SP*(z+1) for z in range(B2_ZE)]  # Cent, laufende Summe je Zeile
    assert zeilen[-1]==sum(200 for _ in range(B2_SP*B2_ZE))==20000
    assert all(b-a==200*B2_SP for a,b in zip([0]+zeilen,zeilen))
    assert B2_BEISPIEL//200==25 and B2_BEISPIEL%200==0
    CHECKS['Bonus 2 € Münzen']=B2_SP*B2_ZE; CHECKS['Bonus 2 € Zeilensummen']=[eur(c) for c in zeilen]
    CHECKS['Bonus 2 € Raster voll']=eur(zeilen[-1]); CHECKS['Bonus Beispiel']=f'{eur(B2_BEISPIEL)} ÷ 2 € = {B2_BEISPIEL//200} Münzen'
    return zeilen
def bonus2(fmt):
    a4=fmt=='A4'; s=1.0 if a4 else .5; zeilen=bonus2_check()
    kreis=f"<div style='aspect-ratio:1;border:{1.2*s+.3}px solid {NAVY};border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:{7 if a4 else 5.5}pt;font-weight:600;color:#9AA0B8'>2 €</div>"
    sumc=lambda c: f"<div style='display:flex;align-items:center;justify-content:flex-end;font-size:{8.5 if a4 else 5.6}pt;font-weight:700;color:{GRAU};font-variant-numeric:tabular-nums;white-space:nowrap'>{eur(c)}</div>"
    g=f"<div style='display:grid;grid-template-columns:repeat({B2_SP},1fr) {13 if a4 else 9}mm;gap:{2.2 if a4 else 1.1}mm {2.2 if a4 else 1.1}mm;width:{'150mm' if a4 else '74mm'};margin:0 auto'>"+''.join(kreis*B2_SP+sumc(c) for c in zeilen)+"</div>"
    lbl=f"font-size:{8*s+2}pt;font-weight:700;white-space:nowrap"
    ziel=(f"<div style='display:grid;grid-template-columns:auto 1fr auto 1fr;gap:{2*s+.5}mm {3*s+.5}mm;align-items:end;margin:0 0 {5*s+1 if a4 else 2.5}mm'>"
          f"<span style='{lbl}'>Mein Ziel:</span><div class='line' style='height:{6*s+1.5}mm'></div><span style='{lbl}'>Betrag:</span><div style='display:flex;align-items:end;gap:1mm'><div class='line' style='height:{6*s+1.5}mm;flex:1'></div><span style='{lbl}'>€</span></div>"
          f"<span style='{lbl}'>Münzen:</span><div class='line' style='height:{6*s+1.5}mm'></div><span style='{lbl}'>Bis:</span><div class='line' style='height:{6*s+1.5}mm'></div></div>")
    sub=('Jede 2-€-Münze, die in deinem Portemonnaie landet, kommt ins Glas. Für jede Münze kreuzt du einen Kreis an. Wie viele es werden, bestimmst du selbst.' if a4
         else 'Jede 2-€-Münze aus dem Portemonnaie kommt ins Glas. Pro Münze einen Kreis ankreuzen.')
    tipp=(f"<p class='small' style='margin:{4*s+1}mm 0 0;line-height:1.4'>So rechnest du: Betrag ÷ 2 = Münzen. Beispiel: {eur(B2_BEISPIEL)} ÷ 2 = {B2_BEISPIEL//200} Münzen. "
          "Raster voll? Einfach neu ausdrucken. Bargeld zu Hause bringt keine Zinsen – größere Beträge zwischendurch aufs Sparkonto bringen.</p>" if a4
          else f"<p class='small' style='margin:{4*s+1}mm 0 0;line-height:1.35'>Betrag ÷ 2 = Münzen. Beispiel: {eur(B2_BEISPIEL)} ÷ 2 = {B2_BEISPIEL//200}. Raster voll? Neu ausdrucken.</p>")
    z=f"<div class='ziel' style='margin-top:{4*s+1}mm'><small>Raster voll: {B2_SP*B2_ZE} Münzen à 2 € =</small><b>{eur(zeilen[-1])}</b></div>"
    h=f"<h1>2-€-<span>Challenge</span></h1>" if a4 else f"<h1 style='font-size:15pt'>2-€-<span>Challenge</span></h1>"
    return f"<div class='page'>{top('BONUS · 2-€-KLEINGELD-CHALLENGE' if a4 else 'BONUS · 2 €')}{h}<p class='sub'>{sub}</p>{ziel}{g}{z}{tipp}{foot()}</div>"
IDEEN=['Kfz-Versicherung & Steuer','Geschenke & Weihnachten','Urlaub','Technik & Handy','Kleidung','Arzt, Brille, Zahnarzt','Haustier & Tierarzt','Reparaturen & Haushalt','Jahresabos & Mitgliedschaften','Notgroschen']
def fund_card(fs):
    boxes=''.join("<div class='cell' style='height:5.5mm'></div>" for _ in range(20))
    return f"<div style='border:1.2px solid {NAVY};border-radius:3px;padding:3mm'><div style='display:grid;grid-template-columns:1fr 1fr;gap:2mm;font-size:{fs}pt;font-weight:700'><div>Ziel:<div class='line' style='height:6mm'></div></div><div>Betrag:<div class='line' style='height:6mm'></div></div><div>Bis:<div class='line' style='height:6mm'></div></div><div>Pro Monat:<div class='line' style='height:6mm'></div></div></div><p class='small' style='margin:2.5mm 0 1.5mm'>Ein Kästchen = je ____ €</p><div class='grid' style='grid-template-columns:repeat(10,1fr)'>{boxes}</div></div>"
def psf(fmt):
    sub='Sinking Funds sind Spartöpfe für Kosten, die sicher kommen – nur nicht jeden Monat. Teil den Betrag durch die Monate bis zur Fälligkeit, dann trifft dich nichts unerwartet.'
    if fmt=='A4':
        cards=''.join(fund_card(9) for _ in range(6))
        pages=[f"<div class='page'>{top('SINKING FUNDS')}<h1>Meine <span>Spartöpfe</span></h1><p class='sub'>{sub}</p><div class='grid' style='grid-template-columns:1fr 1fr;gap:5mm'>{cards}</div>{foot()}</div>"]
    else:
        pages=[f"<div class='page'>{top('SINKING FUNDS')}<h1 style='font-size:15pt'>Spartopf <span>{k+1}</span></h1>{fund_card(7)}<div class='box'><h2>Notizen</h2><div class='line'></div><div class='line'></div><div class='line'></div></div>{foot()}</div>" for k in range(6)]
    ide=''.join(f"<li>{x}</li>" for x in IDEEN)
    pages.append(f"<div class='page'>{top('SINKING FUNDS')}<h1>Ideen & <span>Rechnung</span></h1><div class='box'><h2>Typische Spartöpfe</h2><ul>{ide}</ul></div><div class='creme'><p style='margin:0'><b>So rechnest du:</b> Betrag ÷ Monate bis zur Fälligkeit = monatliche Rate. Beispiel: 480 € Versicherung im Oktober, Start im Januar → 480 € ÷ 10 = 48 € pro Monat.</p></div>{foot()}</div>")
    CHECKS['Sinking Beispiel 480/10']=480/10
    return pages
def pns(fmt):
    def day(n,h): return f"<div style='border:1.2px solid {NAVY};border-radius:3px;height:{h}mm;padding:1.2mm 1.6mm;display:flex;flex-direction:column;justify-content:space-between'><div style='display:flex;justify-content:space-between;font-weight:800;font-size:{9 if fmt=='A4' else 6.5}pt'><span>{n}</span><span style='display:inline-block;width:3mm;height:3mm;border:1.2px solid {NAVY}'></span></div><div class='small' style='font-size:{6.5 if fmt=='A4' else 5}pt'>____ €</div></div>"
    sub='Einen Monat lang nur das Nötigste: Miete, Rechnungen, Lebensmittel, Medikamente. Alles andere hat Pause. Kreuz jeden Tag ohne Extra-Ausgabe an.'
    if fmt=='A4':
        g="<div class='grid' style='grid-template-columns:repeat(7,1fr);gap:2mm'>"+''.join(day(i,19) for i in range(1,32))+"</div>"
        pages=[f"<div class='page'>{top('NO-SPEND-CHALLENGE')}<h1>No-Spend-<span>Monat</span></h1><p class='sub'>{sub}</p><p class='small' style='margin:0 0 3mm'>Monat: ______________ · Unter jeden Tag: was du nicht ausgegeben hast.</p>{g}<div class='ziel'><small>Nicht ausgegeben in diesem Monat:</small><b>______ €</b></div>{foot()}</div>"]
    else:
        pages=[]
        for k,(a,b) in enumerate([(1,16),(17,31)]):
            g="<div class='grid' style='grid-template-columns:repeat(4,1fr);gap:1.6mm'>"+''.join(day(i,15) for i in range(a,b+1))+"</div>"
            pages.append(f"<div class='page'>{top('NO-SPEND')}<h1 style='font-size:15pt'>No-Spend <span>{k+1}/2</span></h1><p class='small' style='margin:0 0 2mm'>Monat: ____________</p>{g}{foot()}</div>")
    pages.append(f"<div class='page'>{top('NO-SPEND-CHALLENGE')}<h1>Deine <span>Regeln</span></h1><div class='box'><h2>Erlaubt</h2><div class='line'></div><div class='line'></div><div class='line'></div></div><div class='box'><h2>Pause</h2><div class='line'></div><div class='line'></div><div class='line'></div></div><div class='creme'><p style='margin:0'><b>Tipp:</b> Leg das, was du nicht ausgibst, am Monatsende wirklich zur Seite – sonst verschwindet es im Alltag.</p></div>{foot()}</div>")
    return pages
PRODUCTS={'52-wochen-challenge-2027':p52,'100-umschlaege-challenge':p100,'365-tage-kleingeld':p365,'sinking-funds-spartoepfe':psf,'no-spend-monat':pns}

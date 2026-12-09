import base64,os
from playwright.sync_api import sync_playwright
from lib import FONTS,ICON
from meta import META
B=lambda p: 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
CSS=FONTS+"*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;color:#1A2B5F;overflow:hidden}.label{font-weight:700;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:16px}.label::before{content:'';width:18px;height:18px;border-radius:50%;background:#D4896A}.chip{display:inline-block;background:#D4896A;color:#1A2B5F;font-weight:800;padding:14px 24px;border-radius:8px}.b{display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:.3em}"
def v1(m,page):
    return f"""<body style='width:2000px;height:2000px;background:#F2EDE8;position:relative'>
<div style='position:absolute;left:120px;top:130px;width:900px'><div class='label' style='font-size:34px'>Zum Ausdrucken</div>
<h1 style='width:780px;font-size:112px;font-weight:800;letter-spacing:-.04em;line-height:1;margin:40px 0 36px'>{m['name']}</h1>
<p style='font-size:46px;color:#5B6585;line-height:1.3'>{m['zeile']}</p>
<div style='margin-top:70px;display:flex;flex-direction:column;align-items:flex-start;gap:22px;font-size:40px;font-weight:700;width:640px'><span class='chip'>A4 + A6 (Binder)</span><span class='chip' style='background:#1A2B5F;color:#F2EDE8'>PDF · Sofort-Download</span><span class='chip' style='background:#fff'>Auf Deutsch · in Euro</span></div></div>
<img src='{page}' style='position:absolute;right:110px;top:190px;width:860px;transform:rotate(3deg);box-shadow:0 50px 90px -30px rgba(26,43,95,.45)'>
<div class='b' style='position:absolute;left:120px;bottom:110px;font-size:34px'><img src='{ICON}' style='width:64px;mix-blend-mode:multiply'>RESET LAB</div></body>"""
def v2(m,a4,a6):
    lis=''.join(f"<li style='display:flex;gap:24px;padding:20px 0;border-bottom:2px solid #D9D1C7'><span style='color:#D4896A;font-weight:800'>{i+1:02d}</span>{x}</li>" for i,x in enumerate(m['inhalt']))
    return f"""<body style='width:2000px;height:2000px;background:#fff;position:relative'>
<div style='position:absolute;left:120px;top:110px;width:1760px'><div class='label' style='font-size:34px'>Was drin ist</div>
<ul style='list-style:none;padding:0;margin-top:30px;font-size:44px;font-weight:700;line-height:1.25;columns:2;column-gap:80px'>{lis}</ul>
<p style='margin-top:30px;font-size:36px;color:#5B6585'>A4: {m['seiten_a4']} Seiten · A6: {m['seiten_a6']} Seiten · druckt auch in Schwarz-Weiß</p></div>
<div style='position:absolute;left:0;right:0;top:760px;bottom:0;background:#F2EDE8'></div>
<img src='{a4}' style='position:absolute;left:200px;top:840px;width:740px;box-shadow:0 40px 80px -30px rgba(26,43,95,.4)'>
<img src='{a6}' style='position:absolute;left:1180px;top:1020px;width:520px;box-shadow:0 40px 80px -30px rgba(26,43,95,.5)'>
<div style='position:absolute;left:200px;top:1900px;font-size:34px;font-weight:700;color:#5B6585'>A4</div><div style='position:absolute;left:1180px;top:1780px;font-size:34px;font-weight:700;color:#5B6585'>A6 für den Budget-Binder</div></body>"""
def pin(m,page):
    return f"""<body style='width:1000px;height:1500px;background:#1A2B5F;color:#F2EDE8;position:relative;padding:90px 84px'>
<div class='label' style='font-size:26px'>Spar-Vorlage zum Ausdrucken</div>
<h1 style='font-size:96px;font-weight:800;letter-spacing:-.035em;line-height:1;margin:40px 0 24px'>{m['name']}</h1>
<p style='font-size:40px;color:#C4CADD'>{m['zeile']}</p>
<img src='{page}' style='position:absolute;left:220px;top:560px;width:560px;transform:rotate(-3deg);box-shadow:0 40px 80px -20px rgba(0,0,0,.6)'>
<div class='chip' style='position:absolute;left:84px;top:1120px;font-size:34px;transform:rotate(-3deg)'>{m['ergebnis']}</div>
<div style='position:absolute;left:84px;right:84px;bottom:66px;display:flex;justify-content:space-between;font-size:26px;font-weight:600'><span class='b'>RESET LAB</span><span>Etsy · ResetLabDE</span></div></body>"""
if __name__=='__main__':
    os.makedirs('pins',exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch()
        def shot(html,w,h,path):
            pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(f"<style>{CSS}</style>"+html); pg.wait_for_timeout(300); pg.screenshot(path=path); pg.close()
        for i,(slug,m) in enumerate(META.items()):
            if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',slug,'gen.py')): continue  # eigenes gen.py erzeugt die Vorschauen
            d=f'out/{slug}'; a4=B(f'{d}/check-A4-1.png'); a6=B(f'{d}/check-A6-1.png')
            shot(v1(m,a4),2000,2000,f'{d}/vorschau-1.png')
            shot(v2(m,B(f'{d}/check-A4-{m["seiten_a4"]}.png'),a6),2000,2000,f'{d}/vorschau-2.png')
            shot(pin(m,a4),1000,1500,f'pins/{i+1:02d}-{slug}.png')
        b.close()
    print('ok')

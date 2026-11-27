import base64
from playwright.sync_api import sync_playwright
B=lambda p: base64.b64encode(open(p,'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{B(f'fonts/inter-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400,600,700,800))
ICON='data:image/png;base64,'+B('img/icon.png'); TR='data:image/jpeg;base64,'+B('img/tracker.jpg')
CSS=FONTS+"*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;color:#1A2B5F;overflow:hidden}"
logo=f"""<body style='width:1000px;height:1000px;background:#1A2B5F;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px'>
<div style='width:520px;height:520px;border-radius:50%;background:#f8f7f2;display:flex;align-items:center;justify-content:center'>
<img src='{ICON}' style='height:400px;'></div>
<div style='color:#F2EDE8;font-weight:800;font-size:104px;letter-spacing:.18em'>RESET<span style='color:#D4896A'> LAB</span></div></body>"""
def banner(w,h,s):
    return f"""<body style='width:{w}px;height:{h}px;background:#F2EDE8;position:relative'>
<div style='position:absolute;left:{int(260*s)}px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:{int(22*s)}px;width:{int(1700*s)}px'>
<div style='font-size:{int(40*s)}px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:{int(18*s)}px'><span style='width:{int(20*s)}px;height:{int(20*s)}px;border-radius:50%;background:#D4896A;display:inline-block'></span>RESET LAB</div>
<div style='font-size:{int(150*s)}px;font-weight:800;letter-spacing:-.035em;line-height:1'>Sparen, das man <span style='color:#B86E50'>abhaken</span> kann.</div>
<div style='font-size:{int(54*s)}px;font-weight:500;color:#5B6585'>Spar-Challenges &amp; Budget-Vorlagen zum Ausdrucken</div></div>
<div style='position:absolute;right:0;top:0;bottom:0;width:{int(1100*s)}px;background:#1A2B5F'></div>
<img src='{TR}' style='position:absolute;right:{int(330*s)}px;top:{int(110*s)}px;width:{int(620*s)}px;transform:rotate(-4deg);box-shadow:0 {int(30*s)}px {int(60*s)}px -{int(20*s)}px rgba(0,0,0,.5);border-radius:6px'>
</body>"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,html,w,h in [('etsy-logo.png',logo,1000,1000),('etsy-banner-3360x840.png',banner(3360,840,1),3360,840),('etsy-banner-mini-1200x300.png',banner(1200,300,300/840),1200,300)]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(f"<style>{CSS}</style>"+html); pg.wait_for_timeout(400); pg.screenshot(path=name); pg.close()
    b.close()

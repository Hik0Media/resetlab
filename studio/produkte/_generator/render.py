import os,sys
from playwright.sync_api import sync_playwright
from products import *
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for slug,fn in PRODUCTS.items():
        for fmt in ('A4','A6'):
            html=doc(fmt,fn(fmt)); d=f'out/{slug}'; os.makedirs(d,exist_ok=True)
            pg=b.new_page(); pg.set_content(html); pg.wait_for_timeout(300)
            pg.pdf(path=f'{d}/{slug}-{fmt}.pdf',prefer_css_page_size=True,print_background=True)
            # page PNGs for checking
            w,h=(794,1123) if fmt=='A4' else (397,559)
            pg2=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2 if fmt=='A4' else 3)
            pg2.set_content(html); pg2.wait_for_timeout(300)
            n=pg2.evaluate("document.querySelectorAll('.page').length")
            for i in range(n):
                el=pg2.query_selector_all('.page')[i]
                el.screenshot(path=f'{d}/check-{fmt}-{i+1}.png')
            # overflow check
            ov=pg2.evaluate("[...document.querySelectorAll('.page')].map((p,i)=>{const r=p.getBoundingClientRect();let bad=[];p.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>r.bottom+1||q.right>r.right+1)bad.push(e.className||e.tagName)});return [i+1,bad.slice(0,3)]}).filter(x=>x[1].length)")
            print(slug,fmt,'pages',n,'overflow',ov)
            pg.close();pg2.close()
    b.close()
print(CHECKS)

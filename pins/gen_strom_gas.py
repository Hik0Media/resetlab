"""Pin-Bild (1000x1500, 2:3) für die Themenseite /strom-gas-preiserhoehung/.
Nutzt Stil und Bausteine aus gen_pins.py. Aufruf: python pins/gen_strom_gas.py, danach
WebP nach public/img/pins/strom-gas-preiserhoehung.webp (sharp, Qualität 82 wie npm run pins).
Keine Fristen, Prozente, Euro-Beträge oder Markennamen auf dem Bild (Seite kann sich ändern, Bild nicht).
"""
import os
from playwright.sync_api import sync_playwright
import html
from gen_pins import CSS, HERE, foot

NAME = "strom-gas-preiserhoehung"
ITEMS = ["Brief lesen: ab wann, wie viel", "Grundversorgung oder Sondervertrag?", "Kündigungsrecht nutzen", "In 3 Schritten wechseln"]
BODY = f"""<div class='pad' style='height:100%'>
<div class='label'>Strom &amp; Gas</div>
<h1 style='font-size:112px;margin:150px 0 34px'>Post vom <span class='t'>Strom&shy;anbieter?</span></h1>
<p class='sub' style='font-size:44px;margin-bottom:70px'>Preiserhöhung prüfen, kündigen, wechseln.</p>
<ol class='list'>{''.join(f"<li><span>{i+1:02d}</span>{html.escape(x)}</li>" for i, x in enumerate(ITEMS))}</ol>
{foot('')}</div>"""

def main():
    out = os.path.join(HERE, "png"); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1000, "height": 1500})
        pg.set_content(f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{BODY}</body></html>")
        pg.wait_for_timeout(250)
        pg.screenshot(path=os.path.join(out, NAME + ".png"))
        b.close()

if __name__ == "__main__":
    main()

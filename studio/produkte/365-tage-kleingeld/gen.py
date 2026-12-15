"""365-Tage-Kleingeld-Challenge (mit Bonusseite 2-€-Challenge, ab 15.12.2026) – PDFs A4/A6, Seiten-PNGs, Vorschauen, Etsy-Bilder.

Aufruf (braucht playwright + chromium, pymupdf):
    python gen.py            -> PDFs, Seiten-PNGs (Prüfung), vorschau-1/2.png
    python gen.py --etsy     -> zusätzlich etsy-1..7.jpg über _generator/etsy_bilder.py
Seiteninhalt kommt aus _generator/products.py (p365 + bonus2), Stil aus _generator/lib.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.normpath(os.path.join(HERE, '..', '_generator'))
sys.path.insert(0, GEN)
from products import p365, CHECKS, doc, eur  # noqa: E402

SLUG = '365-tage-kleingeld'
OV_JS = """[...document.querySelectorAll('.page')].map((p,i)=>{const r=p.getBoundingClientRect();let bad=[];
p.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom-1||q.right>r.right+1))bad.push(e.className||e.tagName)});
const f=p.querySelector('.foot');if(f){const fr=f.getBoundingClientRect();p.querySelectorAll(':scope > *:not(.foot)').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>fr.top-1)bad.push('ueber-fuss:'+(e.className||e.tagName))})}
return [i+1,bad.slice(0,4)]}).filter(x=>x[1].length)"""


def pruefen():
    t = sum(range(1, 366))
    assert t == 66795 and eur(t) == '667,95 €'
    assert len(range(1, 366)) == 365
    a6 = [list(range(1, 366))[i:i + 98] for i in range(0, 365, 98)]
    assert [len(c) for c in a6] == [98, 98, 98, 71] and sum(map(len, a6)) == 365
    CHECKS['365 Felder'] = 365
    CHECKS['A6 Felder je Seite'] = [len(c) for c in a6]


def main():
    import fitz
    from playwright.sync_api import sync_playwright
    pruefen()
    seiten_dir = os.path.join(GEN, 'seiten', SLUG)
    os.makedirs(seiten_dir, exist_ok=True)
    zahl = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fmt in ('A4', 'A6'):
            pages = p365(fmt)
            h = doc(fmt, pages)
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
                d[len(d) - 1].get_pixmap(dpi=250).save(os.path.join(seiten_dir, f'gross-{len(d)}.png'))  # Bonusseite fürs Detailbild
            print(fmt, 'Seiten', d.page_count, 'Überlauf', ov or 'keiner')
        import previews
        from meta import META
        m = META[SLUG]
        assert m['seiten_a4'] == zahl['A4'] and m['seiten_a6'] == zahl['A6'], (m, zahl)
        Bp = previews.B
        def shot(body, path):
            pg = br.new_page(viewport={'width': 2000, 'height': 2000}); pg.set_content(f"<style>{previews.CSS}</style>" + body)
            pg.wait_for_timeout(300); pg.screenshot(path=path); pg.close()
        shot(previews.v1(m, Bp(os.path.join(seiten_dir, 'A4-1.png'))), os.path.join(HERE, 'vorschau-1.png'))
        # vorschau-2: A4-Bonusseite (letzte Seite) + A6-Rasterseite
        shot(previews.v2(m, Bp(os.path.join(seiten_dir, f"A4-{zahl['A4']}.png")), Bp(os.path.join(seiten_dir, 'A6-1.png'))), os.path.join(HERE, 'vorschau-2.png'))
        br.close()
    if '--etsy' in sys.argv:
        import subprocess
        subprocess.run([sys.executable, os.path.join(GEN, 'etsy_bilder.py'), SLUG], cwd=GEN, check=True, stdin=subprocess.DEVNULL)
        for i in range(1, 8):
            pix = fitz.Pixmap(os.path.join(GEN, 'out', SLUG, f'etsy-{i}.png'))
            if pix.alpha: pix = fitz.Pixmap(pix, 0)
            pix.save(os.path.join(HERE, f'etsy-{i}.jpg'), jpg_quality=90)
    for k, v in CHECKS.items():
        print(k, ':', v)


if __name__ == '__main__':
    main()

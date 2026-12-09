# Generator
Aufruf im Ordner: fonts/ und img/ aus pins/ hierher kopieren, dann
  python3 render.py && python3 previews.py && python3 texte.py
(braucht playwright + chromium). Ausgabe in out/ und pins/.

Ab 08.12.2026: fonts/ und img/ müssen nicht mehr kopiert werden (lib.py nimmt sonst pins/).
Neue Produkte haben ein eigenes gen.py im Produktordner (Beispiel: ../haushaltsbuch-monat-2027/gen.py,
Aufruf `python gen.py --etsy`, braucht zusätzlich pymupdf). etsy_bilder.py nimmt optional Slugs:
`python etsy_bilder.py <slug>`.

# DESIGN — RESET LAB

Die Marke existiert bereits (`E:\Content SM\Resetlab\`): Logo, (eingestellte) Coach-Atlas-
Avatare, Social-Vorlagen in `templates/`. Die Website übernimmt diese
Marke, sie erfindet keine neue. Referenz: `entwurf/index.html` (v3),
sobald abgenommen.

---

## Die Idee in einem Satz

Die Social-Vorlagen als Website: Creme-Grund, Navy-Schrift in fetter
Inter, Terrakotta für das eine Wort, das zählt.

## Grundregeln

1. **Fette Aussagen statt Deko.** Überschriften in Inter 800, eng
   gesetzt (letter-spacing −0,03 em). Ein Wort pro Überschrift in
   `--terra` — wie auf den Pins.
2. **Label-Zeile** mit Terrakotta-Punkt und gesperrten Versalien über
   jedem Abschnitt ("● RESETLAB · GELD-WAHRHEITEN") — identisch zu den
   Vorlagen, damit Pin und Seite zusammengehören.
3. **Zwei Flächen:** Creme für Inhalt, Navy-Bänder für Zahlen und die
   Freebie-Anmeldung. Keine weiteren Hintergrundfarben.
4. **Keine Figur, keine Personenfotos.** Coach Atlas ist eingestellt
   (Entscheidung 23.11.2026, siehe CONTENT-STRATEGIE.md). Das Strich-
   Logo ist das einzige Markenzeichen. Bildelement im Einstieg ist die
   Vorschau des Freebies.
5. **Werbung sichtbar machen.** Partnerlinks mit Sternchen, Hinweis im
   selben Abschnitt.

## Farben (aus templates/*.html)

```css
:root{
  --creme:   #F2EDE8;  /* Grund */
  --creme-2: #E8E1D9;
  --navy:    #1A2B5F;  /* Schrift, Bänder, Primärbutton */
  --terra:   #D4896A;  /* Akzentwort, Zahlen, Aktionsbutton */
  --terra-dunkel:#B86E50; /* Terrakotta als Textfarbe auf Creme (Kontrast) */
  --grau:    #5B6585;  /* Nebentext */
  --linie:   #D9D1C7;
}
```

`--terra` als Textfarbe nur ab 28px fett (Kontrast auf Creme reicht für
kleinen Text nicht) — darunter `--terra-dunkel`.

## Schrift

**Inter** 400/600/700/800, selbst gehostet als woff2 (SIL OFL).
Zahlen mit `tabular-nums`.

## Bilder

- Logo: `Avatare/Logo.png` — für die Seite als SVG nachzeichnen lassen
  (siehe OFFEN.md), bis dahin der freigestellte Kopf.
- Freebie-Vorschau: aus `freebie/52-Wochen-Challenge-2027.pdf` gerendert.
- Keine Stockfotos.

## Nicht

- Keine Countdown-Timer, Pop-ups, "Nur heute"
- Keine erfundenen Statistiken auf Bildern (siehe OFFEN.md, 12.500 €)

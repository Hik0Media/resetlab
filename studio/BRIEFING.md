# RESET LAB Studio – Briefing für alle Agenten

Stand: 26.11.2026. Grundlage: Marktcheck-Dokument „RESET LAB – Marktcheck & Neuausrichtung“.
Dieses Briefing gilt zusätzlich zu CLAUDE.md, BRIEF.md und DESIGN.md. Bei Widerspruch: Heiko > CLAUDE.md > dieses Briefing.

## Geschäftsmodell: ein Motor, drei Kassen

- **Motor:** Pinterest (faceless), bestehendes Konto resetlab.hub (bleibt, laut Heiko 26.11.). Jeder Pin führt entweder zu einem Etsy-Produkt oder zu einer Themenseite auf roadmapforyourfuture.de.
- **Kasse 1 – Etsy-Shop „ResetLabDE“** (https://www.etsy.com/shop/ResetLabDE, umbenannter Alt-Shop von 2021, Shop-Texte und -Bilder in `studio/etsy/`): digitale Spar-Vorlagen (PDF), ab Januar Budget-Tabellen (Google Sheets/Excel), ab Februar Browser-App „Umschlagmethode digital“ (Einmalkauf).
- **Kasse 2 – Website:** Gratis-52-Wochen-Tracker → Brevo-Mail-Serie → Partnerlinks (CHECK24, Awin, Amazon, Digistore nur passende Produkte) und Hinweis auf den Etsy-Shop.
- **Kasse 3 – KDP (ab Frühjahr):** die drei bestverkauften Etsy-Sets als Taschenbuch.

Nicht machen: Instagram als eigener Kanal mit Gesicht, Coaching, Kurse, App-Store-Apps, physische Ware mit Lager, Hochpreis-„Geld verdienen“-Produkte.

## Zielgruppe

„Lena“, 24–32, will am Monatsende etwas übrig haben, mag Umschlagmethode, Spar-Challenges, Sinking Funds. Vorbild für Ton und Produktart: Budget-Community auf Instagram/TikTok (z. B. @budgetit_), aber **nichts kopieren** – keine fremden Texte, Layouts, Namen, Bilder.

## Produktregeln (Etsy)

- Gratis-Downloads der Website sind nie identisch mit einem Etsy-Produkt, sondern immer die kleinere Grundversion (Beispiel: Freebie = 52 Wochen klassisch A4; Etsy-Set = 3 Varianten + A6 + Anleitung). Neue Produkte, die einem Freebie ähneln, müssen sichtbar mehr bieten.

- Sprache Deutsch, Beträge in Euro, Formate A4 und A6 (Binder), druckfreundlich.
- Stil: DESIGN.md (Navy #1A2B5F, Terrakotta #D4896A, Creme #F2EDE8, nur Inter). Technische Basis: `freebie/gen_tracker.py`.
- Jede Vorlage rechnerisch geprüft (Summen, Wochen, Daten). Keine Versprechen („garantiert sparen“), keine Anlageberatung.
- Etsy-Titel max. 140 Zeichen (kein €-Zeichen, % : & + je höchstens einmal), genau 13 Tags à max. 20 Zeichen, Beschreibung mit Inhalt, Format, Seitenzahl, Hinweis „digitaler Download, kein physisches Produkt“.
- Keine Marken Dritter (z. B. „Cash Stuffing“ ist ok als Begriff, keine fremden Shopnamen).

## Pinterest-Regeln

- Hochformat 1000×1500, Titel ≤ 100 Zeichen, Beschreibung ≤ 500 Zeichen, Alt-Text.
- Partnerlinks auf Pinterest nur mit Kennzeichnung „Werbung“/„Anzeige“; Etsy-Links eigener Produkte sind keine Affiliate-Links, aber Eigenwerbung.
- Pin-Bilder werden über `public/img/pins/` auf der Website gehostet (öffentliche URL nötig für den CSV-Massenupload).

## Freigabe – die eine Regel

Kein Agent veröffentlicht etwas ohne Haken von Heiko in `studio/freigabe/JJJJ-MM-TT.md`.
Alles, was nur Heiko kann (Logins, Zwei-Faktor, Etsy-Nachrichten, Geld, Verträge), steht dort unter „Nur Heiko“.

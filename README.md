# wo-rein.de

Eine parodistische Online-Investmentberatung. Drei Risikoprofile, drei Empfehlungen — genau wie echte Beratung, nur ohne die zwölf Seiten Dokumentation danach.

## Hintergrund

„Wo soll ich rein?“ (wohin mit dem Geld, welche Aktie, welcher ETF?) ist ein Dauerbrenner auf deutschen Anlegern-Subreddits wie r/Finanzen und r/mauerstrassenwetten. Die Community antwortet auf solche Fragen standa­rdmäßig mit „FTSE All World, fertig“ oder „70/30 Welt/Anleihen“ — der Insider-Witz der Domain wurde u. a. im Finanzfluss-Podcast „Marktgeflüster“ (Kehl/Graf) aufgegriffen und die .de-Domain dann schlicht gekauft. Die Idee stand damit fest: eine Website, die die Frage beantwortet.

*(Beleg für die Podcast-Stelle steht noch aus — Episode + Minutestempel nachtragen, sobald wiedererkommen.)*

## Der Witz

Die Seite inszeniert sich als tote-seriöser Beratungsbogen. Je nach „Risikoprofil“ fällt die Antwort anders aus:

- **Risikoklasse 🌱🐢 „Ich hab keine Ahnung“** — bekommt immer die richtige Antwort: *70/30 All-World/Emerging Markets*, die Dauerantwort des Podcasts. Konfidenz 100 %, falsche Antworten: 0.
- **Risikoklasse 🚀🎲 „YOLO“** — bekommt einen gewürfelten Meme-Vorschlag (Bitcoin, Nvidia, physisches Silber, Seltene Erden 3x, VW Stamm, Kaffee-Futures, SpaceX Puts …) mit Deadpan-Begründung.
- **Risikoklasse 🐑🐑 „Ich bin ein Schaf“** — (noch in Arbeit) bekommt die Herde als Antwort: einmal täglich eine ganz billige Reddit-Sentiment-Analyse.

Über jeder Empfehlung landet konsequent der Stempel „Keine Anlageberatung“ — der Witz schützt sich selbst.

## Richtung

- **YOLO** kann später statt zu würfeln echte Daten nutzen: Momentum, höchste Vola des Tages, was auch immer am lautesten ist.
- **Schaf-Button**: Ticker-Namen in Feeds von r/mauerstrassenwetten / r/Finanzen zählen, naive Stimmung per Keyword-Liste — ohne API-Kosten, reicht für den Joke.
- Denkbar: ein „Antwort des Tages“-Modus, damit es einen Grund gibt zurückzukommen.

## Rechtliches

Alles Satire, keine Anlageberatung. **Vor der Veröffentlichung: Impressum ergänzen** (Deutschland, Pflicht). Der Disclaimer ist bewusst auf jeder Empfehlung sichtbar, nicht nur im Footer.

## Technik

Eine einzige statische `index.html` — keine Build-Schritte, keine Abhängigkeiten außer Google Fonts (Anton, IBM Plex Sans/Mono). Deployment auf einen Static-Host (z. B. Cloudflare Pages, die Domain hängt ohnehin schon dort).

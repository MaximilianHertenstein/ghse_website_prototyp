# GHSE – Gestaltungsvariante „Kompass“ (Theme 8)

**Technische Kennung:** `kompass`  
**Sichtbarer Name:** Kompass  
**Kurzform im Umschalter:** Kompass  
**Stand:** 30. November 2026  
**Status:** implementiert, geprüft, lokal committet, nicht veröffentlicht

![Vorschaubild Kompass](static/bilder/themes/kompass.webp)

---

## 1. Gestalterische Grundidee

**Die GHSE als zweispaltiger Bildungs-Kompass.** Eine Besucherin findet sich
auf der Startseite in zwei Schritten zurecht: Links steht eine stehende
Orientierungsspalte mit der Frage des Abschnitts, rechts liegt die
zugehörige Inhaltsbühne. Der Hero setzt den tiefblauen GHSE-Horizont neben
das Schulgebäude und darunter eine nummerierte Fünf-Wege-Matrix der
Abschlüsse. Die Seite ist ein Leitsystem, kein Kartenkatalog: ruhige
Mineralfächen, klare Haarlinien, ein gelber Signalton und genau eine
Akzentfarbe pro Zusammenhang.

**Hallmark-Spur:** eigener Pfad (`theme: custom`), Haltung `committed`,
Achsen `light/geometric-sans/cool`, Copy `verbatim`. Die Startseite ist die
einzige Bühne mit Hero; Innenseiten beginnen mit einem kompakten Masthead
und übergeben den ersten Bildschirm dem Inhalt.

### Signatur

Die **nummerierte Abschlussmatrix 01–05** im Hero. Fünf echte Ziele, keine
Deko-Chips: zwei breite Felder in der ersten Zeile, drei in der zweiten.
Jedes Feld nennt den Abschluss, trägt seine Nummer und führt auf die
Schulart, die ihn anbietet.

---

## 2. Farbe

Die vier GHSE-Originalfarben bleiben unverändert:

| Rolle | Wert |
| --- | --- |
| GHSE-Dunkelblau | `#222D71` |
| GHSE-Blau | `#006AB4` |
| GHSE-Orange | `#EE7330` |
| GHSE-Gelb | `#F6DC56` |

Daraus entsteht ein dokumentiertes Blauspektrum von `#091A38` bis
`#D5E6F7`. Die Verläufe bleiben im Blaubereich (etwa 248–256° Hue); es gibt
keinen Violett-Sprung und keine Fremdfarbe. Die hellen Flächen sind
mineralisch getönt (`#F3F6FA`, `#E7EDF6`, `#DAE3F0`), nie reines Weiß;
die Tinte ist `#10192B`, nie reines Schwarz.

- **Gelb** trägt die Primäraktion, die Nummern der Abschlussmatrix und die
  Fokusmarke auf dunklem Grund.
- **Orange** markiert den nächsten Termin, die zweite Service-Kante und
  Ausnahmen (Teilzeitschularten).
- **Blau** trägt Links, aktive Navigation, Registerkanten und die
  Horizontbänder.
- **Grün, Magenta und ein tiefes Orange** erscheinen nur in den fünf
  Leitbildmarken und in Statusfarben; sie sind keine Flächenfarben.

Alle Paare sind geprüft: Text auf Papier, Text auf Blau, Text auf Gelb und
Text im Dunkelmodus erreichen mindestens 4,5:1 (große Schrift 3:1).

---

## 3. Typografie

Zwei lokal eingebundene Variable-Fonts, keine externen Requests:

| Rolle | Schrift | Datei |
| --- | --- | --- |
| Display, Überschriften, Nummern | **Sora** (`400–700`) | `assets/fonts/kompass/sora-var-latin.woff2`, 25.284 B |
| Fließtext, Bedienung, Tabellen | **Figtree** (`400–700`) | `assets/fonts/kompass/figtree-var-latin.woff2`, 20.156 B |

Beide stehen unter der SIL Open Font License 1.1
(`assets/fonts/kompass/LIZENZ.txt`). Sie werden erst geladen, wenn
`kompass` aktiv ist (`layouts/_partials/schriften-kompass.html`), ohne
Preload und mit `font-display: swap`. Der Unicode-Bereich ist auf Latin
begrenzt.

Die Skala baut auf 16 px Body auf:

- `--text-display`: `clamp(2.35rem, 3.9vw, 3.45rem)` für H1 und Hero.
- `--text-section`: `clamp(2.1rem, 3.1vw, 2.75rem)` für H2 und
  Abschnittsköpfe.
- `--text-title`: `clamp(1.2rem, 1.55vw, 1.45rem)` für Karten- und
  Listentitel.
- `--text-body`: `1.0625rem`, `--text-small`: `0.9375rem`,
  `--text-caption`: `0.875rem`.

Gewichte: 400 für Fließtext, 500 für Bedienung und Metadaten, 700 für
Überschriften und Nummern. Keine Versalien, keine kursive Auszeichnung,
keine künstliche Synthese (`font-synthesis: none`). Überschriften tragen
`text-wrap: balance` und negatives Tracking; Absätze `text-wrap: pretty`.

---

## 4. Layout

### Startseite: Orientierungsspalte und Bühne

Ab 1080 px teilt ein 12-Spalten-Raster jede Sektion:

- **Spalten 1–4:** stehender Abschnittskopf (H2, Einleitung, Aktion). Er
  bleibt beim Scrollen unter dem Kopf stehen (`position: sticky`,
  `--kp-sticky-offset`).
- **Spalten 5–12:** Inhaltsbühne mit Karten, Listen, Kalendern oder
  Fotostrecken.
- Der Wechsel von „Unsere Schularten“ zu „Instagram“, „Aktuelles“,
  „Termine“, „Service“, „Schulleben“ und „Partner“ ist immer derselbe
  Rhythmus: links die Frage, rechts die Antwort.

Unter 1080 px fällt die Spalte in den Fluss zurück; die Sektion wird eine
ruhige Einspaltenfolge, der Abschnittskopf steht über dem Inhalt.

### Seitenköpfe

- **Startseite:** `Horizon Split Ledger` mit Schulgebäude rechts und
  Abschlussmatrix links; 41,5–48 rem hoch, damit der Fold hält.
- **Innenseiten:** kompakter Masthead aus Brotkrumen, H1, Lead und
  Aktion; darunter beginnt direkt der Inhalt. Diese Entscheidung ist als
  Hallmark-Waiver 44c/79 dokumentiert – ein Masthead ist kein Hero.

### Karten und Register

- `.karte`: helle Fläche, 1-px-Rahmen, 10-px-Radius, eine farbige
  Oberkante (Blau, Orange oder Gelb im Wechsel), ein weicher Schatten.
- Nachrichtenkarten: ruhiges Registerblatt statt Plakatblock; die erste
  Meldung darf die volle Bühnenbreite tragen, die nächsten zwei teilen
  sich eine Zeile.
- Downloads: tabellarische Zeilen mit Titel, Beschreibung, Format/Größe
  und einer leisen „Herunterladen“-Aktion; die Datei bleibt die Hauptsache,
  nicht der Knopf.
- Fotostrecken: gesetzte Spalten (`columns`) statt starrem Raster. Damit
  gibt es keine Waisenreihe, und die Bilder behalten ihr eigenes Format.

### Kopf und Fuß

- Zweistufiges **Horizont-Dock**: tiefblaue Nutzleiste (Adresse,
  Schnellzugriffe, Stilwahl, Farbmodus) über heller Navigationszeile.
- Das Logo steht ohne Platte, Rahmen und Polster direkt auf dem Dock;
  nur der Tastaturfokus legt einen Ring darum.
- Mobil: eine Zeile mit Logo, Krankmelden, Farbmodus und Menü; die
  Nutzleiste verschwindet unter 900 px, das Menü übernimmt ihre
  Schnellzugriffe.
- Fuß: vierspaltiges Register-Kolophon auf `#111942`, gelbe Titel,
  Haarlinien, eine gelb-orange-blaue Abschlusskante.

---

## 5. Seiten und Bausteine

| Seite | Behandlung |
| --- | --- |
| Startseite | Hero mit Matrix, Schularten (2×2), Instagram (2×2 + Konten), Aktuelles, Termine (3×3), Service (2×2), Schulleben (3), Partner (4+3) |
| Schularten-Übersicht | Gruppen aus den Kategorien; Karten mit Bild, Marke, Titel, Kurztext |
| Schulart-Detailseite | 7/5-Raster: Fließtext und Galerie links, stehende „Auf einen Blick“-Seitenleiste rechts; Downloadzeilen am Fuß |
| Nachrichten | Liste mit einer großen Meldung und Dreierzeilen; Detailseite als Lesespalte mit zoombaren Scans |
| Downloads | Kategorien als stehende Spalte, Zeilen als Register, leise Einzelaktion |
| Prosa und Service | 52-rem-Lesespalte, ruhige H2/H3-Hierarchie, Tabellen, Hinweise, Bildraster |
| 404 | Kurzer blauer Masthead mit den häufigsten Aufgaben, direkt zum Ziel |

Shortcodes bleiben unverändert: `bild`, `bilder`, `video`, `hinweis`,
`karten`, `downloads`, `werte`, `mehr`. Sie lesen nur die gemeinsamen
Tokens und die vorhandene HTML-Struktur.

---

## 6. Dunkelmodus

Der Dunkelmodus folgt dem System (`prefers-color-scheme`) und dem
Kopfschalter (`data-theme="dark"`). Beide Sätze setzen dieselben
Token-Namen; der dunkle Satz ersetzt Werte, nicht Regeln:

- Papier `#0B1120`, Flächen `#131D33`, Tinte `#EDF2FA`.
- Blau wird zu `#85BFF2` für Links; Gelb bleibt der Fokus- und
  Akzentton.
- Karten, Zeilen und Dropdowns liegen auf dunklen Flächen mit heller
  Haarlinie; das Logo behält seine helle Platte.
- Der Hero bleibt der blaue Horizont; das Schulgebäude und die gelbe
  Kante tragen weiter.

Geprüft mit axe-core (WCAG 2.1/2.2 AA) auf Startseite, Downloads und
TG-Detailseite: 0 Verstöße.

---

## 7. Bewegung, Fokus und Lesbarkeit

- Übergänge nur auf Farbe, Rahmen und `transform`; keine Animation von
  `width`, `height`, `top` oder `left`, kein `transition: all`.
- `prefers-reduced-motion: reduce` setzt alle Dauern auf 0,01 ms.
- Jedes interaktive Element hat einen sofort sichtbaren
  `:focus-visible`-Ring: dunkelblau auf hellem Grund, gelb auf Blau und
  im Fuß.
- Die Sprungmarke ist fokussierbar und erscheint oben links; sie ist
  nicht dauerhaft sichtbar.
- Fließtext bleibt bei 66 Zeichen; Tabellen und Karten brechen um, statt
  seitlich zu scrollen.
- Touch-Ziele außerhalb des Fließtexts: mindestens 44 px; Textlinks
  mindestens 24 px.

---

## 8. Responsive

| Breite | Verhalten |
| --- | --- |
| ≥ 1200 px | volle Navigation, Nutzleiste, Stilwahl in der Leiste |
| 901–1199 px | Nutzleiste bleibt, Navigation wird zum Menü, Stilwahl wandert ins Menü |
| ≤ 900 px | Nutzleiste entfällt, Kopf ist 72 px hoch; Schnellzugriffe stehen im Menü |
| ≤ 1079 px | Hero und Sektionsraster werden einspaltig; Karten 2-spaltig |
| ≤ 767 px | Karten, Kalender, Service und Instagram einspaltig; Fotostrecken 2-spaltig; Kategorieleiste scrollt waagerecht in einer Zeile |
| ≤ 380 px | Fotostrecken einspaltig, kleinere Logo- und Knopfmaße |

Die tatsächliche Kopfhöhe wird zur Laufzeit gemessen und als
`--kopfhoehe` gesetzt; die CSS-Tokens (125 px ab 901 px, 72 px darunter)
sind der No-JS-Fallback. `qa/layout.py` prüft Ankersprünge, Überlappung
und Touch-Ziele an 1440/640/390 px.

---

## 9. Hallmark-Prüfung

Geprüft mit `sloplint` (Rendering in Chromium, 1440×900, 1280×800,
1920×1080, 375×812):

| Seite | Ergebnis |
| --- | --- |
| Startseite | 0 FAIL, 0 WARN, 2 NOTE (verbatim Copy) |
| Downloads | 0 FAIL, 0 WARN, 2 WAIVED, 1 NOTE |
| TG-Detailseite | 0 FAIL, 0 WARN, 2 WAIVED, 1 NOTE |
| Meldung | 0 FAIL, 0 WARN, 2 WAIVED |
| 404 | 0 FAIL, 0 WARN, 1 WAIVED |
| Schularten-Übersicht | 0 FAIL, 0 WARN, 3 WAIVED, 2 NOTE |
| Die GHSE | 0 FAIL, 0 WARN, 2 WAIVED, 1 NOTE |

Dokumentierte Waivers im CSS-Kopf:

- **44c** – der Masthead der Innenseiten ist kein Hero; der erste
  Bildschirm gehört dem Inhalt.
- **79** – die Lücke zwischen Masthead und Inhalt entsteht durch kurze
  Kopfdaten, nicht durch fehlende Masse.
- **77** – Detail-, Meldungs- und Dienstseiten sind keine Landingpages;
  ihre Masse liegt im Artikel.

Die Notizen betreffen ausschließlich die wortgetreue Copy
(`copy: verbatim`), nicht die Gestaltung.

---

## 10. Qualitätssicherung

| Prüfung | Ergebnis |
| --- | --- |
| `qa/themes.py` | 8 Varianten × 5 Seiten × 5 Breiten, 0 Befunde |
| `qa/design.py` | 8 Optionen, Wechsel, Speicherung, Neuladen, `?design=…`, Sora/Figtree |
| `qa/layout.py --design kompass` | 0 Befunde (Kopf 125/72 px, Anker, Touch-Ziele) |
| `qa/reflow.py --design kompass` | 82 Seiten × 11 Breiten = 902 Kombinationen, 0 Probleme |
| `qa/linkcheck.py` | 6016 Ziele, 0 Fehlschläge |
| `qa/kompass-isolation.py` | 328 gestaltende Regeln, 6 Token-Selektoren, 0 Befunde |
| `qa/design6-guard.py` | 704 Dateien, `neo-ruhig` und `kompass` additiv |
| `qa/theme5-guard.py` | 692 Dateien, `lesebuch`, `design-06`, `neo-ruhig`, `kompass` additiv |
| `qa/themebilder.py` | 126 Aufnahmen der sieben Bestandsthemes pixelgleich |
| Lighthouse Accessibility (hell) | 100 |
| axe-core (dunkel) | 0 Verstöße auf Startseite, Downloads, TG |

---

## 11. Dateien und Registrierung

- `assets/css/kompass.css` – alle gestaltenden Regeln und Tokens.
- `layouts/_partials/schriften-kompass.html` – Sora und Figtree,
  selbst gehostet, kein Preload.
- `assets/fonts/kompass/` – beide WOFF2-Dateien und `LIZENZ.txt`.
- `static/bilder/themes/kompass.webp` – Vorschau, 960 × 600.
- `qa/kompass-isolation.py` – Isolation, Tokenblöcke, Schriften,
  GHSE-Farben.
- `hugo.toml` – additiver Eintrag nach `neo-ruhig`:

```toml
  [[params.designs]]
    id = "kompass"
    name = "Kompass"
    kurz = "Kompass"
    css = "css/kompass.css"
    fonts = "schriften-kompass.html"
```

Die bestehenden sieben Varianten, ihre CSS-Dateien, Templates und Inhalte
bleiben unverändert. `kompass.css` wird auf jeder Seite mitgeladen, wirkt
aber ausschließlich unter `:root[data-design="kompass"]`; die globalen
Tokenblöcke an `:root` setzen nur `--kp-*`-Namen, die keine andere Variante
liest. `qa/themebilder.py` bestätigt die Pixelgleichheit der sieben
Bestandsthemes.

---

## 12. Pflegehinweise

- Neue Farben und Abstände gehören in den Tokenblock, nicht in einzelne
  Regeln.
- Der helle und der dunkle Satz setzen dieselben Token-Namen; sonst scheint
  ein Wert aus `main.css` durch.
- Neue Komponenten tragen `:root[data-design="kompass"]`; die
  Isolationprüfung schlägt sonst an.
- Die fünf Abschlussfelder sind Inhalt, keine Dekoration: Nummern und Ziele
  kommen aus der vorhandenen Startseite, nicht aus einer erfundenen Liste.
- Die Schriften dürfen nicht durch einen externen Font-Dienst ersetzt
  werden; die Dateien liegen lokal, die Lizenz liegt daneben.

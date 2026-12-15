# GHSE Emmendingen – Website

Statische Website der Gewerblichen und Hauswirtschaftlich-Sozialpflegerischen
Schulen Emmendingen, gebaut mit Hugo und redaktionell gepflegt über Pages CMS.

**Vorschau:** <https://maximilianhertenstein.github.io/ghse_website_prototyp/>
**Live-Messwerte:** [METRIKEN.md](METRIKEN.md)
**Bestehende Schulwebsite:** <https://www.ghse.de/>

Dieses Repository enthält einen Prototyp der Schulwebsite. Ob er den
WordPress-Auftritt ablösen soll, ist noch offen. Bei jedem Push auf `main`
aktualisiert GitHub Pages die Vorschau.

---

## 1. Lokal starten

Voraussetzung: Hugo **0.170.1** (extended) oder neuer.

Für die QA-Skripte: Python **3.15** mit den Abhängigkeiten aus
`qa/requirements.txt`:

```bash
python3 -m pip install -r qa/requirements.txt
hugo server -D                 # http://localhost:1313
hugo                           # Produktionsbau nach public/
python3 tools/preview-server.py # public/ wie GitHub Pages ausliefern (Port 1314)
```

Es gibt keine npm- oder PostCSS-Kette. CSS und JavaScript liegen unter
`assets/` und werden von Hugo verkleinert und mit Hash ausgeliefert. Bilder,
Videos und Schriften liegen unter `static/` bzw. `assets/fonts/`.

---

## 2. Aufbau

| Pfad | Inhalt |
|---|---|
| `content/` | Seiten, Meldungen, Schularten und Download-Einträge |
| `layouts/` | Hugo-Templates, Partials und Shortcodes |
| `assets/` | CSS, JavaScript, Schriften und Download-Dateien |
| `static/` | Bilder, Videos und Favicon |
| `config/_default/` | Navigation und Website-Einstellungen |
| `data/` | Hinweisleiste und Instagram-Ersatzkarten |
| `tools/` | Build-, Feed-, Umzugs- und Vorschau-Werkzeuge |
| `qa/` | Link-, Layout-, Reflow-, Kontrast-, Text- und Theme-Prüfungen |
| `umzug/` | Weiterleitungen und Cutover-Anleitung |

`hugo.toml` enthält nur noch die technische Konfiguration. Schulname,
Kontaktdaten und die neun Gestaltungsvarianten stehen in
`config/_default/params.toml`; die Navigation in
`config/_default/menus.yaml`.

### Seitenmodell

- **Startseite:** Hero, Schularten-Auswahl, Instagram, Aktuelles, Termine,
  Berufsinformation, Service, Schulleben und Partner.
- **Schularten:** Übersicht, acht Bildungsgänge und 27 Richtungsseiten.
- **Aktuelles:** Presse- und Schulinformationen mit Datum, Quelle, Bildern und
  optionalem Volltext.
- **Downloads:** 49 PDF-, ZIP- und DOC-Dateien in sieben Kategorien.
- **Service:** Anfahrt, Anmeldung, Krankmeldung, Vertretungsplan, Beratung,
  Schulsozialarbeit, UNESCO, Erasmus+ und weitere Schulseiten.

Die Website hat 88 gebaute Seiten. Alle internen Links und Anker werden bei
jedem Bau geprüft.

---

## 3. Redaktion mit Pages CMS

<https://app.pagescms.org> öffnet das Repository direkt. Jede Speicherung ist
ein Commit auf dem gewählten Branch; ein Push auf `main` löst den
GitHub-Pages-Bau aus.

Der erste Menüpunkt **Wo ändere ich was?** zeigt die [Kurzanleitung](REDAKTION.md)
schreibgeschützt im CMS. Sie liegt außerhalb der öffentlichen Website.

### Bearbeitbar sind

- **Hinweisleiste:** Text, Link und Anzeigezeitraum. Der Hinweis verschwindet
  nach seinem Enddatum beim nächsten Bau automatisch.
- **Navigation:** Hauptmenü und Schnellzugriff inklusive Reihenfolge.
- **Website-Einstellungen:** Schulname, Adresse, Telefon, Fax, E-Mail,
  Standard-Meta-Beschreibung und Logo. Das Logo erscheint im Kopfbereich und
  dient als Standard-Vorschaubild beim Teilen.
- **Startseite:** Hauptüberschrift, Startbild, Ankündigung / nächster Termin
  (mit optionalem Bild), Schularten-Karten, Abschnittsüberschriften und
  Buttons, Termine, Berufsinformation, Service-Karten, Instagram-Accounts,
  Schulleben und Partnerlogos. Titel und Datum sind für beide Terminformate
  nötig. Mit Text erscheint eine große Meldung, ohne Text und mit Link
  ein kompakter Hinweis.
- **Instagram-Ersatzkarten:** die vier Karten, die erscheinen, solange der
  automatische Feed nicht geladen werden kann.
- **Aktuelles:** Meldungen anlegen, planen (`publishDate`), ausblenden
  (`expiryDate`), hervorheben (`featured`) oder als Entwurf speichern.
- **Schularten:** Bildungsgänge und Richtungen mit Bildern, Downloads,
  Karten und Reihenfolge.
- **Downloads:** Dokumente mit Titel, Beschreibung, Kategorie und Reihenfolge.
- **Seiten:** alle Textseiten außer Startseite, Aktuelles, Schularten und Downloads.
  Neue Seiten lassen sich hier anlegen. «Unsere Schule» mit dem Leitbild bleibt
  ein eigener Eintrag.

### Medien

| Mediathek | Repository-Ordner | Pfad im Inhalt |
|---|---|---|
| Bilder | `static/bilder` | `/bilder/...` |
| Dokumente | `assets/downloads` | `/downloads/...` |

Für Bilder sind WebP, JPG, JPEG und PNG bis 10 MB möglich. Dokumente liegen flach in der Mediathek,
damit die Download-Links stabil bleiben.

### Bilder ändern

- **In einem Bildfeld:** auf das Bild klicken, «Select» wählen und ein
  vorhandenes Bild aus der Mediathek nehmen oder direkt ein neues hochladen.
- **Im Fließtext:** Bilder stehen als Markdown-Bild im Inhalt und werden in
  Pages CMS als Bild angezeigt. Anklicken, im Dialog ersetzen und den
  Alternativtext dort anpassen.
- **Bildergalerie:** unter «Seiten» oder «Schularten» Bilder hinzufügen,
  beschriften und sortieren. Ohne vorhandenen `{{< bilder >}}`-Baustein
  erscheint die Galerie automatisch am Textende.
- **Unsere Schule und Leitbild:** Das Feld «Organigramm» aktualisiert auch
  den Link zur Vergrößerung. Die Porträts stehen direkt darunter.
- **Video-Vorschaubilder:** für jedes der drei Videos ein Motiv auswählen.
- **Überall austauschen:** in «Bilder» eine gleichnamige Datei im selben
  Ordner hochladen und bei der Rückfrage «Replace» wählen, sofern erlaubt.
  Für eine einzelne Seite stattdessen einen neuen Dateinamen wählen.
  Bei der SMV-Folie und dem SSD-Flyer prüft der Text-Guard die Originaldatei.
- **Bild über die volle Lesespalte:** Im Markdown trägt es den Titel `voll`,
  zum Beispiel `![Beschreibung](/bilder/datei.webp "voll")`. Beim Ersetzen
  bleibt dieser Titel erhalten.

### Aktionen

- **Instagram-Feed aktualisieren** startet den stündlichen Feed-Job manuell.
- **Vorschau erneut aktualisieren** startet den GitHub-Pages-Build.

Die Aktionen brauchen die Workflows in `.github/workflows/`. Der Instagram-Job
veröffentlicht den Feed auf dem Branch `instagram-feed`; die Website liest ihn
erst beim Scrollen und fällt auf die Karten in `data/instagram.yaml` zurück.
Blockiert Instagram den öffentlichen Abruf, versucht der Job die Embed-Seite
über den öffentlichen Jina Reader zu laden. Bei Zeitüberschreitungen versucht
der Job jeden Abruf bis zu dreimal. Bleiben die Profildaten aus oder läuft
ein Bildabruf wiederholt ins Zeitlimit, meldet der Job eine Warnung und
behält den zuletzt veröffentlichten Feed. Ohne vorhandenen Feed schlägt
der Lauf in diesem Fall fehl.

### Redaktionsregeln

- Seitenpfade und Dateinamen nicht umbenennen: URLs und interne Links hängen
  daran. Umbenennen ist in Pages CMS deshalb für Sammlungen gesperrt.
- Neue Seiten, Meldungen und Downloads erhalten ihren Dateinamen aus dem Titel.
  Eine neue Seite liegt danach unter `/<dateiname>/`; den Navigationseintrag
  ergänzt du anschließend unter «Navigation».
- Technische Felder wie `build` werden beim Speichern erhalten; die
  Download-Seiten erben `build.render: never` aus `content/downloads/_index.md`.
- Richtungsseiten erscheinen nicht als eigene Karten in der Schulartenübersicht.
  Bild und Text ihrer Karten auf der übergeordneten Seite sind im CMS änderbar.
- Bilder brauchen einen Alternativtext. Bei Zeitungsscans beschreibt er den
  sichtbaren Ausschnitt.

---

## 4. Gestaltungsvarianten

Alle Varianten nutzen dieselben Templates und Inhalte. Die Wahl wird im
Browser gespeichert (`ghse-design`) oder per `?design=<id>` gesetzt.

| ID | Name | CSS | Schriften |
|---|---|---|---|
| `neobrutalismus` | Neobrutalismus | `main.css` | Inter |
| `klar` | Klar (Standard) | `css/klar.css` | Roboto, Poppins |
| `funktional` | Funktional | `css/funktional.css` | Hanken Grotesk |
| `modern` | Modern | `css/modern.css` | Familjen Grotesk |
| `lesebuch` | Lesebuch | `css/lesebuch.css` | Public Sans |
| `design-06` | Wegweiser | `css/design-06.css` | Archivo |
| `neo-ruhig` | Neo Ruhig | `css/neo-ruhig.css` | Inter |
| `neo-ruhig-blau` | Neo Ruhig Blau | `css/neo-ruhig-blau.css` | Inter |
| `kompass` | Kompass | `css/kompass.css` | Sora, Figtree |

Die Varianten sind in `config/_default/params.toml` registriert. Eine neue
Variante braucht dort einen Eintrag, eine CSS-Datei mit Regeln unter
`:root[data-design="<id>"]` und bei eigenen Schriften ein Partial unter
`layouts/_partials/schriften-*.html`. Details stehen in [DESIGN.md](DESIGN.md).

---

## 5. Qualitätssicherung

Nach Änderungen an Templates, CSS oder Inhalten:

```bash
python3 qa/linkcheck.py public       # interne Links und Anker
python3 qa/reflow.py                 # 82 Seiten × 11 Breiten
python3 qa/layout.py                 # Kopf, Anker, Touch-Ziele
python3 qa/theme-guard.py            # alle geschützten Dateien
python3 qa/text_guard.py             # Texte gegen Quellen und Freigaben
python3 qa/download_guard.py         # Download-Dateien und Seitenzahlen
python3 -m unittest discover -s qa -p 'test_*.py'
python3 qa/design6-isolation.py
python3 qa/neo-ruhig-blau-isolation.py
python3 qa/kompass-isolation.py
```

### Text gegen Erfindungen absichern

`qa/text_guard.py` vergleicht jede Texteinheit aus `content/` mit dem
eingefrorenen Quellenstand in `qa/text-quellen.json`. Ein Satz gilt als
gedeckt, wenn er dort nahezu wörtlich vorkommt. Alles andere muss in
`qa/text-freigaben.json` stehen; damit sind neue Formulierungen bewusst
geprüft und können nicht unbemerkt als scheinbarer Inhalt entstehen.
Zahlen, Kontakte und Adressen werden zusätzlich gegen die Quellen geprüft;
auch sie führen ohne Quellennachweis oder Freigabe zu Exit 1. Ausnahmen
stehen mit Begründung in `qa/fakten-freigaben.txt`.

- `python3 qa/text_guard.py` prüft gegen den eingefrorenen Stand.
- `python3 qa/text_guard.py --live` lädt die Quellen neu von
  `www.ghse.de` und aktualisiert `qa/text-quellen.json`. Das ist eine
  bewusste Änderung und gehört mit ins Commit.
- `python3 qa/text_guard.py --neu` schreibt nur einen Vorschlag nach
  `qa/text-freigaben-vorschlag.json`; nichts wird automatisch freigegeben.
- `python3 qa/text_guard.py --liste` zeigt auch bei Erfolg alle Stellen,
  die nur über eine Freigabe abgedeckt sind.
- Seiten mit sechs oder mehr Texteinheiten brauchen mindestens eine
  Quellendeckung. Ausnahmen stehen mit Bild-Hash in
  `qa/text-dateien-freigaben.json`; ändert sich das Bild, schlägt die
  Prüfung fehl.
- Die Tests decken Normalisierung, HTML-Text, Satzzerlegung, Treffer,
  Freigaben, Faktenprüfung, Seitenabdeckung, Bild-Hashes und Downloads ab.

Der Guard ersetzt keine redaktionelle Prüfung. Er verhindert, dass neue
Texte unbemerkt ohne Quelle oder bewusste Freigabe entstehen; ob eine
Quelle selbst richtig ist, bleibt eine inhaltliche Entscheidung. Der
eingefrorene Stand ist für die Migrationsphase gedacht; nach dem Cutover
bleibt er als Referenz erhalten und wird nicht mehr gegen die neue Seite
aktualisiert.

`qa/download_guard.py` prüft zusätzlich, dass jeder Download-Eintrag auf
eine vorhandene Datei unter `assets/downloads/` zeigt, dass der Pfad das
Verzeichnis nicht verlässt und dass angegebene Seitenzahlen, ZIP-Anzahlen
und Word-Formate zur Datei passen.

Weitere Prüfungen:

- `qa/extlinkcheck.py` und `qa/livecheck.py` prüfen externe und Live-Ziele.
- `qa/themes.py` prüft alle Varianten im Browser (Playwright).
- `qa/klar_pruefung.py`, `qa/kontrast.py` und `qa/kontrast_klar.py` prüfen
  Farben, Schriftgrößen und Bedienziele.
- `qa/unterpfad.py` prüft den Bau unter dem GitHub-Pages-Unterpfad.

Die Schutzprüfung vergleicht alle Dateien unter `assets/`, `layouts/`,
`content/` und `static/` mit `qa/theme-baseline.json`. Nach einer bewussten
Änderung wird der Stand mit `python3 qa/theme-guard.py --neu` neu geschrieben.

---

## 6. Veröffentlichung

### GitHub Pages

`.github/workflows/deploy.yml` baut bei jedem Push auf `main`, täglich um
05:17 UTC und auf Knopfdruck. Vor dem Bau laufen die Tests und der
Textabgleich; ein ungedeckter oder nicht freigegebener Satz blockiert die
Veröffentlichung. Der Workflow prüft zusätzlich einen Produktionsbau für
`https://www.ghse.de/`, erzeugt die `.htaccess` und prüft alle Links.

### Test bei ALL-INKL

**Testadresse: `https://prototyp.ghse-unterricht.de/`** – [Testumgebung
einrichten und prüfen](umzug/PROTOTYP-UNTERRICHT.pdf).
Die Nameserver von ALL-INKL liefern für den Testnamen bereits die Serveradresse
(Stand 12.12.2026). Im KAS die Zuordnung zum eigenen Testordner, HTTPS und
Verzeichnisschutz prüfen. Ein Domainkauf oder eine Änderung bei IServ entfällt.

Testversion lokal in einem eigenen Ordner erstellen:

```bash
hugo --baseURL https://prototyp.ghse-unterricht.de/ --minify --destination .cache/unterricht --cleanDestinationDir
python3 qa/linkcheck.py .cache/unterricht
```

Nach erfolgreicher Prüfung nur den **Inhalt** von `.cache/unterricht/` über den
eingeschränkten FTPS-Zugang übertragen. Keine Dateien im Ziel automatisch
löschen, keine Produktions-`.htaccess` übertragen. Der KAS-Verzeichnisschutz
muss erhalten bleiben. `deploy-ghse.yml` ist nur für die spätere Produktion.

Frühere Varianten für andere Testadressen:
[Übergangsdomain](umzug/PROTOTYP-KAS.pdf) und
[`www.prototyp.ghse.de` mit DNS-Anfrage an die Schul-IT](umzug/PROTOTYP.pdf).

PDFs aus der [Typst-Quelle](umzug/PROTOTYP.typ) erzeugen (Source Sans 3 und Source Code Pro):

```bash
typst compile --root . --input adresse=unterricht umzug/PROTOTYP.typ umzug/PROTOTYP-UNTERRICHT.pdf
typst compile --root . --input adresse=kas umzug/PROTOTYP.typ umzug/PROTOTYP-KAS.pdf
typst compile --root . umzug/PROTOTYP.typ
```

### Möglicher Umzug auf www.ghse.de

Die folgenden Schritte gelten nur für einen späteren, ausdrücklich
freigegebenen Umzug. `www.ghse.de` läuft derzeit mit WordPress.

1. Produktionsbau und Regeln erzeugen:
   ```bash
   hugo --baseURL "https://www.ghse.de/" --minify --gc --cleanDestinationDir
   python3 tools/umzug-htaccess.py --out public/.htaccess
   python3 tools/umzug-pruefen.py public --base "https://www.ghse.de/"
   python3 qa/linkcheck.py public
   ```
2. Manuell `.github/workflows/deploy-ghse.yml` starten. Der Workflow lädt per
   FTPS in ein Staging-Verzeichnis auf dem all-inkl-Server und ist durch das
   GitHub-Environment `produktion` geschützt.
3. Erst nach der Abnahme in KAS das Webspace-Ziel für `www.ghse.de` auf das
   Staging-Verzeichnis umstellen.

Details und Rollback: [umzug/ANLEITUNG.md](umzug/ANLEITUNG.md) und
[umzug/CUTOVER.md](umzug/CUTOVER.md).

---

## 7. Technische Entscheidungen

- **Keine Datenbank, kein Analytics, keine externen Font-CDNs.** Alle
  Schriften liegen lokal; Instagram wird erst beim Scrollen geladen.
- **Kein Autolinking.** Adressen im Fließtext bleiben Text; Links entstehen
  nur aus ausgeschriebenen Markdown-Zielen.
- **Keine Pagination, keine Taxonomien.** Sitemap, robots.txt und der
  Nachrichten-Feed bleiben erhalten.
- **Barrierefreiheit:** WCAG 2.2 AA, Tastaturbedienung, sichtbare Fokuszustände,
  reduzierte Bewegung und kein horizontaler Überlauf ab 320 px.
- **Bilder und Downloads** sind echte GHSE-Dateien. Fehlende oder tote
  Originalziele werden als Klartext geführt, nicht erfunden.

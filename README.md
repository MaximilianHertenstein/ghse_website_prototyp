# GHSE Emmendingen – Redesign (Hugo + Pages CMS)

**Live:** [https://maximilianhertenstein.github.io/ghse_website_prototyp/](https://maximilianhertenstein.github.io/ghse_website_prototyp/)
[![Qualitäts-Metriken](https://github.com/MaximilianHertenstein/ghse_website_prototyp/actions/workflows/metriken.yml/badge.svg)](https://github.com/MaximilianHertenstein/ghse_website_prototyp/actions/workflows/metriken.yml)
– aktuelle Messwerte (Lighthouse, Yellow Lab Tools, Observatory) in
[METRIKEN.md](METRIKEN.md)

Neubau von [www.ghse.de](https://www.ghse.de/) mit Hugo, gedacht als
vollständige Ablöse des Originals – nicht als Demo.
Einstieg ist die Variante **Klar** (Clean), dazu **Neo** (reduzierter
Neobrutalismus, Grundlage: Skill `neobrutalism` aus
[bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills)),
**Neo Ruhig** (dieselbe Farb- und Schriftenwelt ohne Schräglage),
**Funktional** (funktionaler Minimalismus), **Modern** (Weiterentwicklung
des GHSE-Auftritts), **Lesebuch** (Buchbindung mit blauer Kopfleiste,
Grotesk und Verzeichnis), **Wegweiser** (begehbares Schulhaus aus Schildern
und Zielwegen) und **Kompass** (zweispaltiges Leitsystem mit stehender
Orientierungsspalte, Sora und Figtree); mit echten GHSE-Inhalten, Texten,
Bildern und Dokumenten.

---

## 1. Starten

Voraussetzung: Hugo **v0.146 oder neuer** (getestet mit `v0.166.0+extended`).

```bash
hugo server -D        # Entwicklung: http://localhost:1313
hugo                   # Produktionsbau nach public/
hugo server            # public/ lokal ansehen: hugo server -s public ...
python3 tools/preview-server.py   # public/ so ausliefern wie GitHub Pages
                                   # (Keep-Alive + gzip, Port 1314)
```

Es gibt keine npm-/PostCSS-Toolchain: CSS und JS liegen unter `assets/`
(Hugo Pipes, minify + fingerprint), Schriften und Bilder unter `static/`.
Inter ist die selbst gehostete Variable-Font der Neo-Variante; Klar
bringt Roboto und Poppins mit, Funktional Hanken Grotesk, Modern
Familjen Grotesk (Hallmark-Referenz Cobalt), Lesebuch Public Sans,
Wegweiser Archivo und Kompass Sora (Überschriften) und Figtree
(Fließtext). Alle Schriften liegen lokal unter `assets/fonts/`.

---

## 2. Seitenumfang (bewusst begrenzt)

| Bereich | Umsetzung | URL |
|---|---|---|
| A Landingpage | Hero (Schulnamen-Badge, Abschluss-Chips), 4 Schularten, Instagram (Profil-Feed + 8 Accounts), Aktuelles (3 Meldungen + Link auf alle), Termine (9 Kalender), Service (4 Karten), Schulleben, Partner (logobreit); Berufs-/Studieninformation nur bei aktuellen Terminen (Momentan-Ausblendung, siehe §3) | `/` |
| B Schularten-Übersicht | 8 Schularten, gruppiert nach Vollzeit/Teilzeit; darunter die zwei Übersichtsseiten des Originals (Vollzeit- und Teilzeitschularten) mit Kacheln | `/schularten/`, `/schularten/vollzeitschularten/`, `/schularten/teilzeitschularten/` |
| C Detailseite Bildungsgang | Alle 8 Schularten vollständig: Einleitung, Voraussetzungen, Abschlussmöglichkeiten, weiterführende Informationen, Bilder, Downloads | `/schularten/<bildungsgang>/` |
| D Newsbereich | Liste mit 10 echten Meldungen + Detailseiten (Zeitungsscan zoombar) | `/news/` |
| E Downloadbereich | 49 Dokumente (44 PDFs, 4 ZIPs, 1 DOC) in 7 Kategorien, je mit Titel, Beschreibung, Format, Größe | `/downloads/` |
| F Service- und Schülerseiten | 18 eigene Seiten: Anfahrt, Anmeldeformulare, AV-Dual Begleitung, besser@GHSE, Beratungssystem, Fachgruppen, Infoveranstaltung, Krankmeldung, Nextcloud, Oberstufeninformationen, Projekte und Software, Schulsanitätsdienst, Schulbienen, Schulsozialarbeit, SMV, Studienfahrten, UNESCO-Aktivitäten, Vertretungsplan | `/anfahrt/`, `/smv/`, `/studienfahrten/`, `/oberstufeninformationen/`, `/infoveranstaltung/` … |
| G Themenseiten | 2 weitere Seiten mit eigener Quelle: UNESCO („Was heißt UNESCO-Projektschule?") und Erasmus+ | `/unesco/`, `/erasmus/` |

Die übrigen 7 Schularten sind als **vollständige Detailseiten** umgesetzt:
Fließtext, Faktenkasten, Bilder und – wo vorhanden – Downloads. Damit gibt
es keine toten Karten und keinen Umweg über die Originalseite.

**Unterseiten:** Die Schularten gliedern sich wie im Original in Richtungen,
jede mit eigener Seite und eigenem Wortlaut. Die Berufsschule führt ihre fünf
Fachbereiche – Bautechnik, Elektrotechnik, Holztechnik, Kraftfahrzeugtechnik,
Metalltechnik – unter `/schularten/berufsschule/<bereich>/`. Sie gehören zur
Berufsschule und tragen deshalb `karte: "nein"`: eigene Detailseite, aber
keine eigene Karte auf der Schularten-Übersicht, die zeigt weiter genau die
acht Bildungsgänge. Erreichbar sind sie über die fünf Überschriften unter
„Die fünf Bereiche" auf der Berufsschule-Seite. Die übrigen Schularten
führen ihre Richtungen ebenso als Unterseiten:

| Schulart | Unterseiten | Pfad |
|---|---|---|
| Pflege | 5 (Generalistische Pflegeausbildung, dreijährige Berufsfachschule für Altenpflege, zweijährige und einjährige Berufsfachschule Altenpflegehilfe, berufspädagogische Zusatzqualifikation) | `/schularten/pflege/<richtung>/` |
| Sozialwissenschaftliches Gymnasium | 2 (sechs- und dreijährig) | `/schularten/sozialwissenschaftliches-gymnasium/<laufzeit>/` |
| Zweijährige Berufsfachschulen | 4 (Metalltechnik, Elektrotechnik, Hauswirtschaft und Ernährung, Gesundheit und Pflege) | `/schularten/zweijahrige-berufsfachschulen/<richtung>/` |
| Einjährige Berufsfachschulen | 3 (Metalltechnik, Holztechnik, Fahrzeugtechnik) | `/schularten/einjahrige-berufsfachschulen/<richtung>/` |
| Technisches Gymnasium | 3 (Informationstechnik, Mechatronik/Technik, Technik und Management) | `/schularten/technisches-gymnasium/<richtung>/` |
| Berufsschule | 5 (Bautechnik, Elektrotechnik, Holztechnik, Kraftfahrzeugtechnik, Metalltechnik) | `/schularten/berufsschule/<bereich>/` |
| Berufsvorbereitung | 5 (AV-Dual, AV-K, BVE, VABKF, VABO) | `/schularten/berufsvorbereitende-schularten/<angebot>/` |

Das zweijährige Berufskolleg für Informationstechnische Assistentinnen und
Assistenten hat wie im Original keine Untertafel. Insgesamt 27 Unterseiten;
jede trägt ein Bild des jeweiligen Schwerpunkts und, wo vorhanden, den
Flyer des Bildungsgangs. Die Übersichtsseite jedes Bildungsgangs stellt die
Richtungen mit je einem Bild voran – dieselben Aufnahmen, die das Original an
dieselben Stellen zeigt.

**Bildinhalte als Text:** Mehrere Originalseiten liefern ihren Inhalt als
Bild statt als Text – die SMV-Folie, der Flyer des Schulsanitätsdienstes,
die Tabelle des Beratungssystems und die „Stimmen Ehemaliger" des TG. Alle
vier stehen auf den neuen Seiten als Bild **und** als mitlesbarer Text
drunter (Namen, Räume, Termine, Zitate unverändert übernommen); wer das
Bild nicht lesen kann oder will, verliert keine Information.

**Sitemap und robots.txt:** Beides gab es auf ghse.de und gibt es jetzt
wieder – ohne sie finden Suchmaschinen die Seiten nicht. Die Sitemap führt
alle 82 Seiten, die robots.txt verweist darauf. Der Nachrichtenbereich
liefert außerdem wieder einen Feed (`/news/index.xml`) wie das Original –
mit deutschen Texten statt der englischen Hugo-Standardtexte.

**Videos:** Das Technische Gymnasium hat auf der Originalseite drei Filme –
das Gespräch mit einem ehemaligen Schüler (TG Informationstechnik), den
Werbefilm zum Profil Technik und Management und den Werbefilm der GHSE
(TG Technik und Management). Sie liegen jetzt bei uns unter `static/videos/`
und laufen über den Baustein `video` an derselben Stelle der Seite
(Informationstechnik: nach dem einleitenden Absatz; Technik und Management:
vor der jeweiligen Überschrift). Die Originaldateien sind 1280 × 720 Pixel
und 49 bis 86 MB groß; für die Website wurden sie auf 854 × 480 Pixel
neu kodiert (20, 11 und 12 MB, zusammen 42 MB statt 194 MB). Das Video
Am Platz des Films steht zunächst das Vorschaubild mit einem Play-Knopf;
erst der Klick ersetzt ihn durch das Video und lädt es nach. Grund: ein
`<video>`-Element bringt den Mediaplayer mit und kostet rund 200 ms
Hauptthread-Zeit, auch wenn gar nichts abgespielt wird – die Seite wäre
damit langsamer (gemessen: 96 statt 100 Punkte bei Lighthouse mobil).
Ohne JavaScript bleibt das Vorschaubild mit dem Link auf die Datei.

**Bewusst kein Autolinking:** bloße Adressangaben im Fließtext werden nicht
automatisch verlinkt; `markup.goldmark.extensions.linkify` ist abgeschaltet.
Links entstehen nur über ausgeschriebene Markdown-Ziele – genau die prüft
`qa/extlinkcheck.py`. Wo das Original Adressen verlinkt, verlinken wir mit;
zwei Ziele sind inzwischen tot („www.muetze-voll-leben.de" und
softatomos.com/kane/, Domains weg) und stehen deshalb als reiner Text –
ebenso der Sea-Shepherd-Verweis, der im Original auf den alten
vorgelagerten Server zeigt.

**Für die Ablöse vorbereitet:** die Migration der alten URLs
(`umzug/weiterleitungen.csv`, erzeugt als `.htaccess`; siehe Abschnitt 8,
Punkt 7). Offen bleiben der vollständige Serviceersatz (IServ bleibt als
Dienst stehen) und das Buchungssystem. Die Architektur (Hugo-Layouts,
Sections, `.pages.yml`) lässt sich dafür ohne Umbau erweitern.

---

## 3. Quellen der Originalinhalte

Inhalte wurden von den unten stehenden Seiten der Originalseite übernommen
(Texte unverändert bzw. für Karten/Teaser gekürzt), Bilder und PDFs in den
Projektordner geladen und einzeln geprüft.

| Inhalt | Quelle |
|---|---|
| Hero, Fakten, Karten-Titel | `https://www.ghse.de/`, `https://www.ghse.de/die-ghse/` |
| Aktuelles (5 Meldungen inkl. Abbildungen) | `https://www.ghse.de/` (Abschnitt „Aktuelles") bzw. `https://www.ghse.de/presse/<schlagzeile>/` |
| Termine (Einleitung, 9 Kalender-Links) | `https://www.ghse.de/` (Abschnitt „Termine") → öffentliche Nextcloud-Kalender der GHSE |
| Berufs- und Studieninformation (Startseite) | `https://www.ghse.de/` (Abschnitt „Berufs- und Studieninformation") → Einzelbeiträge; nur Einträge mit Zukunftsdatum erscheinen, die drei Aufzeichnungs-Einträge von 2024 sind ausgeblendet |
| Instagram (Einleitung, 8 Accounts, 4 automatisch aktualisierte Beiträge) | `https://www.ghse.de/` (Abschnitt „Die GHSE bei Instagram") → `instagram.com/ghse_emmendingen` |
| Schüler/innen – Schulleben – Lehrer/innen | `https://www.ghse.de/schueler-schulleben-lehrer/` (Aufzeichnung `recherche/quellen/schueler-schulleben-lehrer.html`) |
| MINT | `https://www.ghse.de/mint/` (Aufzeichnung `recherche/quellen/mint.html`) |
| Berufsinformation | `https://www.ghse.de/berufsinformation/` (Aufzeichnung `recherche/quellen/berufsinformation.html`) |
| Förderverein | `https://www.ghse.de/unsere-schule/ueber-uns/foerderverein-2/` (Aufzeichnung `recherche/quellen/foerderverein.html`) |
| Partner-Logostreifen | `https://www.ghse.de/` (Abschnitt „Partner") |
| Schularten-Übersicht + Detailseiten | `https://www.ghse.de/schularten/…` (Teilzeit-/Vollzeitschularten) |
| Schularten im Wortlaut (29 Seiten) | `https://www.ghse.de/schularten/…` – Aufzeichnungen `recherche/quellen/schulart-*.html`: Pflege (6), Sozialwissenschaftliches Gymnasium (3), zweijährige Berufsfachschulen (5), einjährige Berufsfachschulen (4), Technisches Gymnasium (4), Berufsschule (6), zweijähriges Berufskolleg (1) |
| Detailseite TG | `https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/` |
| Berufsvorbereitung: AV-Dual, VABO, VABKF, BVE | `https://www.ghse.de/schularten/vollzeitschularten/berufsvorbereitung/` samt vier Untertafeln (Aufzeichnungen `recherche/quellen/berufsvorbereitung.html`, `bv-av-dual.html`, `bv-vabo.html`, `bv-vabkf.html`, `bv-bve.html`) |
| News (10 Meldungen inkl. Abbildungen) | `https://www.ghse.de/presse/` bzw. `https://www.ghse.de/presse/<schlagzeile>/` |
| Downloads (Titel, Kategorien, Dateien) | `https://www.ghse.de/downloads/…`, WP-Download-Manager-Pakete |
| Videos des Technischen Gymnasiums (3) | `https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/tg-informationstechnik-2/` (`GHSE_Tgi_2021_ehemSchueler_small_1080p.mp4`), `…/tg-technik-und-management/` (`tgtm.mp4`, `werbefilm_kleiner.mp4`) |
| Oberstufeninformationen | `https://www.ghse.de/schueler/oberstufeninformationen/` (Aufzeichnung `recherche/oberstufeninformationen-roh.md`) |
| Infoveranstaltung | `https://www.ghse.de/infoveranstaltung/` (Aufzeichnung `recherche/infoveranstaltung-roh.md`) |
| Kontakt, Öffnungszeiten, Service-Links | Impressum-/Footer-Angaben der Originalseite |
| Service- und Schülerseiten (16) | `https://www.ghse.de/anfahrt/`, `/schulbienen/`, `/schulsanitaetsdienst/`, `/schueler/smv/`, `/schueler/beratung/`, `/schueler/beratung-2/`, `/schueler/av-dual-begleitung/`, `/schueler/vertretungsplan/`, `/schueler/besserghse-de/`, `/online-abmelden/`, `/nextcloud/`, `/unsere-schule/organisatorisches/fachgruppen/`, `/downloads/studienfahrten/`, `/downloads/projekte-software/`, `/downloads/anmeldeformulare/`, `/unesco/unesco-aktivitaeten/` |
| UNESCO-Einstiegsseite | `https://www.ghse.de/unesco/was-heisst-unesco-projektschule/` |
| Erasmus+ | `https://www.ghse.de/ghse-emmendingen-ist-erasmus-akkreditiert-europa-erleben/` |
| Die GHSE | `https://www.ghse.de/die-ghse/` (Aufzeichnung `recherche/quellen/die-ghse.html`, Stand 9. Dezember 2025) |
| Safer Space | eigene Aufzeichnung (`recherche/saferspace-roh.md`, ohne Seiten-URL erfasst) |
| BewO (Bewerbung online) | `https://www.ghse.de/bewo/` (Aufzeichnung `recherche/bewo-roh.md`) |
| Praktikum für Studierende | `https://www.ghse.de/praktikum-fuer-studierende/` (Aufzeichnung `recherche/praktikum-fuer-studierende-roh.md`) |
| Impressum und Datenschutz | `https://www.ghse.de/impressum/`, `https://www.ghse.de/datenschutz/` (Aufzeichnung als Markdown) |

**Nachrichtentext:** Die Pressebeiträge der GHSE bestehen auf der Originalseite
aus Überschrift, Quelle + Datum, Teaser, Abbildung(en) (Zeitungsausschnitte)
und externem Quellenlink – ohne Fließtext. Die Detailseite zeigt genau diese
Felder; es wurde bewusst kein Text erfunden. Die Vollständigkeit wurde gegen
die Presse-Sitemap von ghse.de geprüft (160 Beiträge): alle zehn Beiträge mit
Pressedatum vom 30.06.2026 bis 07.10.2026 sind übernommen, vier davon wurden
dabei nachträglich ergänzt. Meldungen ohne Teaser („Besuch aus China",
drei Abbildungen) und ohne Abbildung („Von Pädagogik bis Physik prämiert")
sind in Templates und CMS-Feldern abgedeckt. Startseite und Newsliste zeigen
dieselben Beiträge; die Startseite listet die drei neuesten plus einen
Link auf alle Meldungen.

**Instagram:** Die Startseite zeigt vier aktuelle Beiträge von
`@ghse_emmendingen` als Kartenraster. Im ausgelieferten HTML stehen die
zuletzt hinterlegten Karten; sobald der Bereich in Sichtweite kommt, lädt
der Browser einen statischen Feed-Schnappschuss von GitHub und ersetzt die
Karten ohne Klick. Der Schnappschuss entsteht stündlich im Workflow
`.github/workflows/instagram-feed.yml` aus dem öffentlichen Profil und
liegt auf dem Branch `instagram-feed`; die Website wird dafür nicht neu
gebaut. Eine Verbindung zu Instagram (Meta) entsteht beim Seitenaufruf
nicht. Fällt der Abruf aus, bleiben die Karten aus `data/instagram.yaml`
sichtbar. Einleitung und die acht Account-Links lassen sich in Pages CMS
unter **Startseite** bearbeiten.

**Kleinere Textkorrekturen** (dokumentiert, weil das Original fehlerhaft ist):
„Badischen Zeitung" → „Badische Zeitung" (Quellenlabel), „Die Einjährige
Berufsfachschulen sind…" → „Die Einjährigen Berufsfachschulen sind…".

Für die vierunddreißig Seiten mit eigener Quelle – die zwanzig Service-,
Schüler- und Themenseiten (darunter die Oberstufeninformationen und die
Infoveranstaltung), die vier Untertafeln der Berufsvorbereitung
sowie Die GHSE, MINT, Schulleben, Förderverein, Berufsinformation, BewO,
Praktikum, Impressum, Datenschutz und Safer Space –
gilt dieselbe Regel: jedes Wort steht so, wie die Quelle es schreibt, nur wo
diese offensichtlich fehlerhaft ist, wird richtig gestellt.
Diese Fälle sind es, jeder einzelne gegen die Originalseite nachgeprüft
(siehe Abschnitt 6, `qa/paare.py`):

*UNESCO-Aktivitäten:* „UNSECO" → „UNESCO", „Kathastrophe" → „Katastrophe",
„30ten mal" → „30. Mal", „Mittepunkt." → „Mittelpunkt.",
„Unesco-Projektetage" → „UNESCO-Projektstage", „engagiereN" → „engagieren",
„Flash Mop" → „Flashmob", „einen ein Scheck" → „einen Scheck",
„berichtete/" → „berichtete", „Januar. 2018" → „Januar 2018",
„UNESCO- Projekte" → „UNESCO-Projekte", „Welterbe- Erde/" → „Welterbe-Erde /",
„2 BFH2" → „2BFH2", „2 BFP2-Klassen" → „2BFP2-Klassen", „u. a." →
„unter anderem", „z.B." → „zum Beispiel", „versch." → „verschiedenen",
„span." → „spanischen", „verg." → „vergangenen", „Leitg." → „Leitung",
„13.ten Klassen" → „13. Klassen", „Hausw. Verantw." → „Hauswirtschaft
verantwortlich", „UNESCO Projektschule" → „UNESCO-Projektschule",
„UNESCO – Regionaltagung" → „UNESCO-Regionaltagung" (zweimal),
„UNESCO Aktivitäten im 2. Halbjahr-an" → „UNESCO-Aktivitäten im 2. Halbjahr
an" (Linktext des zweiten Berichts in der Download-Liste), „08.März" →
„08. März",
„14.12 – 19.12. 2003" → „14.12. – 19.12.2003" und „2.7 – 5.7. 2003" →
„2.7. – 5.7.2003" (Datumsbereiche), „stattgafunden." → „stattgefunden.".
„Monika Bre" → „Monika Bresch": der Name
ist auf der Originalseite an der Zeilenkante abgeschnitten und steht zweimal
vollständig auf derselben Seite. Dazu die Umbruch- und Bindestrichrestaurie-
rungen, die jede Seite mitbringt, wenn Zeilenenden hart umgebrochen waren
(„KFZ- Abteilung-" → „KFZ-Abteilung", „GHSE- Combo" → „GHSE-Combo",
„Tschernobyl Gedenktag-" → „Tschernobyl-Gedenktag", „DM-Markt Kette" →
„DM-Markt-Kette", „UNESCO Arbeit" → „UNESCO-Arbeit", „Relax Bank" →
„Relax-Bank", „SG10 Spanisch-Kurses" → „SG10-Spanisch-Kurses",
„Französisch Fachschaft" → „Französisch-Fachschaft"). Zwei Einträge fehlen
bewusst, weil die Quelle sie doppelt führt: unter „2007/2008" stand
„Baumpflanzaktion zum Weltfriedenstag" zweimal, dieselbe Zeile noch einmal
nach „Internationales Polarjahr – Klimawandel"; und der Reiter „2022/2023"
steht dort zweimal mit demselben Text, sein Inhalt – „2022/2023 Die
Regionaltagung der UNESCO-Projektschulen Baden-Württemberg mit aktuell 34
Bildungseinrichtungen …" und alles, was darunter in diesem Reiter folgt –
steht bei uns genau einmal. Zwei Stellen bleiben unangetastet, weil sie
Original sind und kein Tippfehler: das „???" beim Musikzugprojekt (Mai 2016)
und „kommt noch" (Schuljahr 2020/2021, das die Quelle offen hält).

*Projekte und Software:* „Hall of fame" → „Hall of Fame", „Java Runtime
EnvironmentTM" → „Java Runtime Environment", „dass sie das Java Runtime
Environment … installiert" → „dass Sie …" (zweimal), „TG Informationstechnik
des TG" → „TG Informationstechnik", „z.B." → „zum Beispiel", „voraus. Abi-
Jhg." → „voraussichtlicher Abiturjahrgang" und „Abi-Jhg." → „Abiturjahrgang"
(Abkürzungen ausgeschrieben). Ein Tensewechsel mit Begründung: „sind … zu
finden" → „waren … zu finden", weil das Projekt unter `softatomos.com/kane/`
nicht mehr erreichbar ist – die Domain löst beim Nachprüfen gar nicht mehr
auf (NXDOMAIN, im Gegensatz zu `ghse.de`). Die tote Adresse bleibt bewusst
als Klartext im Text stehen, ohne Link: Sie ist Teil der Projektdokumentation
und führte nach dem Cutover sonst ins Leere.

*Vertretungsplan:* „verschiendenen" → „verschiedenen", „große Monitor" →
„große Monitore". Außerdem zeigt der Satzanfang nicht mehr die Adresse
„Unter https://www.ghse.de/ekb", sondern „Im WebUntis" – das Original zeigt
diese Adresse als Linktext und schickt schon selbst weiter auf
`erato.webuntis.com/WebUntis`, das Ziel ist also unverändert; als sichtbarer
Text bleibt nur die Adresse, die auch das Ziel ist.

*Fachgruppen:* „unter Anderem" → „unter anderem".

*Beratungssystem:* „Beratungslehrer innen" → „Beratungslehrerinnen" (im
Original durch ein Tag mitten im Wort getrennt).

*Schulsozialarbeit:* „Schülerinennen" → „Schülerinnen" (Tippfehler der
Vorlage) und „zuständig für" → „Zuständig für" als Satzanfang. Der
Kastentitel „Schulsozialarbeit" steht im Original fünfmal, jedes Mal direkt
vor dem Namen („Schulsozialarbeit Luzia Bindner", „Schulsozialarbeit Kolja
Chmieliczek" …); bei uns heißt der Block nur einmal so und die Namen stehen
fett – Räume, Durchwahlen und Klassen bleiben unverändert.

*UNESCO-Einstiegsseite („Was heißt UNESCO-Projektschule?"):* „exclusiv" →
„exklusiv", „mit zu machen" → „mitzumachen", „Donnerstag Nachmittag." →
„Donnerstagnachmittag.", „z.B." → „zum Beispiel" (zweimal) und der Linktext
„Email" → „E-Mail", weil die Seite sonst ohne Angabe darauf verweist.

*AV-Dual Begleitung:* Der Titel heißt wie im Original „AV-Dual Begleitung",
im Fließtext steht die Bezeichnung einheitlich, während das Original sie
dreifach mischt („AV-Dual Begleitung", „AV-dual Begleitung",
„AV-dual-Begleitung"). Gleiches gilt für die Angebotsüberschrift: das
Original schreibt „Angebote für AV-dual Schülerinnen und Schüler", bei uns
steht die Zusammensetzung mit Bindestrich („AV-dual-Schülerinnen"). Die
Großschreibung von „Du" und „Dir" in den beiden
Sätzen an die Eltern steht genauso im Original und wurde nicht angeglichen.

*Schulsanitätsdienst und SMV:* Diese beiden Seiten bestehen im Original aus
einem Bild; was darauf steht, steht bei uns als Text darunter (Abschnitt 2).
Übernommen wurde wörtlich, geglättet nur die Trennstriche der Grafik
(„Ersten – Hilfe" → „Ersten Hilfe", „Erste – Hilfe Kursen" →
„Erste-Hilfe-Kursen").

*Die GHSE:* „allgemeinenen" → „allgemeinen", „Namen" → „Name" (Grammatik)
und „AV dual" → „AV-Dual", weil die Quelle die Verbundform einmal mit und
einmal ohne Bindestrich schreibt.

*BewO:* „vorläufigen Zu- oder Absage" → „vorläufige Zu- oder Absage" und
„vorläufige Zu- oder Absagen" → „vorläufige Zu- oder Absage" (die Quelle
mischt Einzahl und Mehrzahl), „Niveaum" → „Niveau", „Bewo- Infoblatt" →
„BewO-Infoblatt", „z.B." → „z. B."; in der Ansprechpartner-Liste
„Ansprechpartner sind für das Technische Gymnasium" → „Technisches
Gymnasium" und „das Sozialwissenschaftlich Gymnasium" → „das
Sozialwissenschaftliches Gymnasium" (Grammatik), außerdem das „2BKI" →
„Berufskolleg für Informations- und Kommunikationstechnik", wie der
Bildungsgang auf seiner Schulartseite heißt.

*Praktikum:* „nahe zu" → „nahezu", „zahleichen" → „zahlreichen",
„allgemein bildender" und „allgemein bildenden" → „allgemeinbildender" und
„allgemeinbildenden", „z. Zt. Herr Michael Feißt, Frau Annina Schäfer" →
„zurzeit Herrn Michael Feißt und Frau Annina Schäfer" (Dativ nach „durch",
dazu „und" statt Komma). Der Seitentitel trägt wieder die volle
Quellenüberschrift „Praxissemester oder Orientierungspraktikum an den GHSE".

*Datenschutz:* „Rechtsanwälteerstellt." → „Rechtsanwälte erstellt." – im
Original verschluckt die Verlinkung der Kanzlei das Leerzeichen.

*MINT:* „Unsere Angebote und Aktion" → „Unsere Angebote und Aktionen"
(in der Quellenüberschrift ist das „en" abgeschnitten), „Pflichfach" →
„Pflichtfach" (zweimal, Tippfehler), „zahlreiche Preis und Platzierungen" →
„zahlreiche Preise und Platzierungen", „in praktischen Bereich" → „im
praktischen Bereich", „des Sozialwissenschaftlichen Gymnasium" → „… des
Sozialwissenschaftlichen Gymnasiums", „richten sich an Jugendlichen und
junge Erwachsene" → „… an Jugendliche …" und „in einem Ausbildungsberufe" →
„in einem Ausbildungsberuf" (Grammatik), „z.B." → „z. B.". Die beiden
Zwischenüberschriften tragen wieder die Kurzformen der Quelle („2-jährige
Berufsfachschule", „1-jährige Berufsfachschule – Technik pur").

*Förderverein:* „1.Vorsitz" und „2.Vorsitz" → „1. Vorsitz" und
„2. Vorsitz" (fehlende Leerzeichen), „Beitritterklärung" →
„Beitrittserklärung" (Tippfehler).

*Berufsinformation:* „an anderen Schule" → „an anderen Schulen", „auf den
Jobstartbörse" → „auf der Jobstartbörse", „des Hochschulteam der Agentur
für Arbeit" → „des Hochschulteams …" (Grammatik), „des 6jährigen SG" →
„des 6-jährigen SG" (Trennstrich). Die Anrede „SchülerInnen" des Originals
steht als „Schülerinnen und Schüler" (Geschlechterform nach Absprache).

*Geschlechterform (Beschluss):* Im Bestand steht die volle Form — wo die
Quelle den Stern nutzt, bleibt das als beabsichtigte Abweichung stehen:
„Schüler*innen" → „Schülerinnen und Schüler" (MINT, Förderverein,
unsere-schule, VABKF), „Beratungslehrer*innen" → „Beratungslehrerinnen und
Beratungslehrer" und „Lehrer*innen und Mitschüler*innen" → „Lehrerinnen
und Lehrern sowie Mitschülerinnen und Mitschülern" (Beratungssystem),
„die Sozialarbeiter*innen" → „die Sozialarbeiterinnen und Sozialarbeiter"
(VABKF), „Schüler*innen und Lehrkräfte" → „Schülerinnen und Schüler sowie
Lehrkräfte", „Mobilitäten für Schüler*innen" → „… für Schülerinnen und
Schüler" und „Kolleg*innen" → „Kolleginnen und Kollegen" (Erasmus+),
„Mitschüler*innen" → „Mitschülerinnen und Mitschülern" (Schulsanitätsdienst).

*Berufsvorbereitende Schularten (Übersichts- und vier Detailseiten):* die
vier Untertafeln (AV-Dual, VABO, VABKF, BVE) führen als eigene Seiten mit
dem vollen Quellwortlaut; die Übersichtsseite ergänzt den Einleitungssatz
mit den vier Links und je einen „Mehr erfahren"-Verweis wie die
Kacheln der Quelle (die VABKW-Kachel zeigt wie im Original auf die
Kooperationsschule fbs-emmendingen.de). Korrekturen: „Berufvorbereitende
Einrichtung" → „Berufsvorbereitende Einrichtung" (Tippfehler der
Quellenüberschrift), „Deutschkenntnis-sen" → „Deutschkenntnissen"
(Zeilentrennung), „SBBZabgeschlossen" → „SBBZ abgeschlossen" und
„KooperationF" → „Kooperation F" (in der Quelle zusammengerückt),
„V= VorqualifizierungsjahrA= ArbeitB= BerufK= mit einem SBBZ" als
Listenpunkte auseinandergezogen, das abgerutschte „l" hinter der FAQ-Frage
„Was gefällt den Schüler*innen am VABKF?" entfernt; die FAQ führt die
Frage „Wie sieht es mit Englisch aus?" doppelt, wie die Quelle,
„wesentlichen Unterstützungsbedarf, der … nicht
zulässt" → „wesentlicher Unterstützungsbedarf …" (Grammatik),
„entwickeln die jugendlichen" → „die Jugendlichen" (Großschreibung),
„von 7.45 Uhr – 15.00" → „… – 15.00 Uhr" (fehlendes „Uhr"). Die
„Impressionen"-Galerien der vier Detailseiten sind noch nicht übernommen;
je ein Bild des Bildungsgangs steht auf der Übersichtsseite.

*Schularten im Wortlaut (29 Seiten):* Übersicht und Untertafeln aller
Bildungsgänge sind aus den Originalseiten übernommen (Aufzeichnungen
`recherche/quellen/schulart-*.html`, Bilder über
`python3 tools/schularten-bilder.py` als WebP unter
`static/bilder/schularten/`). Die Struktur folgt der Vorlage: Pflege (eine
Übersicht mit fünf Wegen), Sozialwissenschaftliches Gymnasium (Übersicht,
6-jähriges und 3-jähriges SG), zweijährige Berufsfachschulen (Übersicht,
Metalltechnik, Elektrotechnik, Hauswirtschaft und Ernährung, Gesundheit und
Pflege), einjährige Berufsfachschulen (Übersicht, Metalltechnik,
Holztechnik, Fahrzeugtechnik), Technisches Gymnasium (Übersicht,
Informationstechnik, Mechatronik/Technik, Technik und Management),
Berufsschule (Übersicht, Bautechnik, Elektrotechnik, Holztechnik,
Kraftfahrzeugtechnik, Metalltechnik) und das zweijährige Berufskolleg für
Informationstechnische Assistentinnen und Assistenten. Die FAQ-Akkordeons
der Vorlage stehen bei uns als Überschrift mit Antwort darunter, die
Bildunterschriften der Galerien als Bildunterschrift. Korrekturen an der
Vorlage: „machen.Außerdem" → „machen. Außerdem" (2BFAHM),
„Bäumepflanzen in Palenstina" → „… in Palästina" (TG),
„maßgebend.D.h." → „maßgebend. D.h." und „Landkreis.Es" → „Landkreis. Es"
(Berufsschule) – das sind die einzigen drei Stellen, an denen zwei Sätze im
Original ohne Abstand in einem Textfeld stehen; außerdem
„Die Einjährige Berufsfachschulen sind…" → „Die Einjährigen Berufsfachschulen
sind…" (siehe oben). Die Seitentitel der Untertafeln nennen den
Schwerpunkt ausgeschrieben („Metalltechnik (2BFM)", „TG Informationstechnik",
„Berufsschule: Bautechnik"), weil die Vorlage dort nur die Kurzform
verwendet; die Menüpunkte tragen weiterhin die Bezeichnungen der
Navigationsleiste. Die Übersichtsseiten der zweijährigen und einjährigen
Berufsfachschulen stellen jede Richtung mit dem Bild voran, das das Original
an derselben Stelle zeigt (`2bfe`, `2bfh2`, `2bfm-1`, `2bfp2` bzw. `1bfm`,
`1bfz`, `1bfr`). Wo die Seitenleiste sonst das gleiche Foto zeigte, steht
dort eine andere Aufnahme derselben Sammlung (`2bfp-2` bzw. `1bfz-1`); im
Fließtext bleiben ausschließlich die Originalbilder.

*Neue Übersichtsseiten:* Das Original kennt zwei Seiten zwischen den
Schularten und den einzelnen Bildungsgängen: „Vollzeitschularten"
(`https://www.ghse.de/schularten/vollzeitschularten/`) und
„Teilzeitschularten" (`https://www.ghse.de/schularten/teilzeitschularten/`).
Beide gibt es jetzt bei uns: `/schularten/vollzeitschularten/` mit dem
Originaltext („Etwa die Hälfte der Schüler der GHSE besucht eine Schulart …")
und `/schularten/teilzeitschularten/` (das Original hat dort keinen Text,
nur die Karten der beiden Teilzeitschularten). Die Karten zeigen die
Schularten wie auf der Startseite. Die Aufzählung der Bereiche
(„Schularten, die zum Abitur führen" und so weiter) steht als Liste im
Text, weil das Original sie als Kartenüberschriften führt.

*Drei Kachel-Überschriften und ein Textabsatz* sind von uns ergänzt: die
Überschrift „Die drei Ausbildungsrichtungen" vor den Richtungskacheln des
Technischen Gymnasiums (das Original führt dort sofort die Richtung), und
auf der 2BKIK-Seite die drei Sätze der Übersichtsseite „Berufskollegs"
(„Für die Aufnahme in das Berufskolleg sind neben dem Mittleren
Bildungsabschluss teilweise weitere Voraussetzungen (zum Beispiel ein
Praktikumsplatz) zu erfüllen. Das Berufskolleg endet in der Regel mit
einer Abschlussprüfung. Dabei kann man bei mindestens zweijährigen (auch
gestuften) Bildungsgängen sowohl die Fachhochschulreife als auch einen
Berufsabschluss (beispielsweise „Staatlich geprüfter Assistent" bzw.
„Staatlich geprüfte Assistentin") erwerben.").

*Die Richtungen des Technischen Gymnasiums stehen als Kacheln* – mit dem
Text des Originals und dem Link, den die Kachel ohnehin mitbringt. Die
Abschnitte darunter (Überschrift, Text und „mehr erfahren"-Link) sind
entfallen; ihr Text steht jetzt in der Kachel: Mechatronik/Technik –
„Du möchtest wissen, wie man mit Metall arbeitet, wie Schaltungen
funktionieren, was Statik ist? Du möchtest mal Maschinenbau oder
Elektrotechnik studieren?", Informationstechnik – „Computer bedienen
klappt bei dir. Aber wie funktionieren die Geräte und wie programmiert man
sie? Informatik ist dein Ding?", Technik und Management – „Ahnung von
Technik und von Betriebswirtschaft bekommen? Vielleicht
Wirtschaftsingenieurwesen studieren?".

*Oberstufeninformationen:* Die Seite
`https://www.ghse.de/schueler/oberstufeninformationen/` (Aufzeichnung
`recherche/oberstufeninformationen-roh.md`) ist als eigene Seite unter
`/oberstufeninformationen/` übernommen: die sieben Überschriften des
Originals, der Link zum Universalnotenrechner, die beiden Verweise auf die
offiziellen Infos des Ministeriums und der Satz „Keine Downloads gefunden!"
unter dem Abiturjahrgang 2029 stehen im Wortlaut. Die Dokumente sind die
aus der Sammlung (22 Einträge wie im Original); jede Zeile zeigt Titel,
Kurzbeschreibung, Format und Größe. Zwei Abweichungen: der Seitentitel
„Oberstufeninformationen" (das Original beginnt im Text mit
„Informationen für die Oberstufe des Beruflichen Gymnasiums", führt die
Seite im Menü aber unter derselben Bezeichnung), und der Eintrag
„Leitfaden zum Abi 2028" – das Paket auf dem Originalserver trägt keine
Datei mehr, der Download antwortet mit „No file is attached with this
package!"; bei uns steht an der Stelle der Hinweis „Die Datei zum
Leitfaden zum Abi 2028 ist derzeit nicht verfügbar." Die Zeilen
„1 Datei(en) … KB Download" des Download-Managers fehlen hier wie auf der
Download-Seite (der Build rechnet Größe und Format aus der Datei selbst).

*Infoveranstaltung:* Die Seite `https://www.ghse.de/infoveranstaltung/`
(Aufzeichnung `recherche/infoveranstaltung-roh.md`) ist mit ihrem Wortlaut
übernommen: die Überschrift „Infoveranstaltungen@ghse 2023", der
Einladungstext, das Programm des Tages der offenen Tür mit derselben
Verschachtelung der Aufzählungen, die Liste der Schularten für den Infoabend
und der Schlusssatz „Wir freuen uns auf Ihren Besuch." Zwei Abweichungen:
der Seitentitel „Infoveranstaltung" (das Original beginnt im Text mit der
Überschrift „Infoveranstaltungen@ghse 2023"), und die beiden Links des
Originals auf seine eigenen Veranstaltungsseiten – „bitte hier anmelden"
(Tag der offenen Tür) und „Infoabend für die meisten Schularten" – stehen
als Klartext im Text, nicht als Link: die erste Seite leitet nur noch auf
die Startseite um, die zweite auf eine leere Seite (siehe Abschnitt 8,
Punkt 3). Das Original führt die Seite in keinem Menü; bei uns steht sie
unter „Anmeldung", damit sie erreichbar bleibt.

**Seiten des Originals, die nicht übernommen sind** (jede mit Grund, damit
die Ablöse nachprüfbar bleibt):
- **Galerien** – eine Sammelseite aller Fotogalerien; die Galerien stehen
  bei den jeweiligen Schularten (Pflege, TG, Berufsschule).
- **Presse Archiv** – die älteren Pressemitteilungen; übernommen sind die
  zehn aktuellen Meldungen (die Sitemap des Originals nennt 160
  Beiträge, davon die zehn mit Pressedatum vom 30.06.2026 bis 07.10.2026).
- **Kalender**, **Calendar**, **Termine und Blockpläne**, **Stundenplan** –
  die neun öffentlichen Kalender stehen auf der Startseite, der
  Stundenplan verweist auf WebUntis.
- **Cookie-Richtlinie** – wir setzen keine Cookies (kein Tracking, kein
  Einwilligungsmodul, Abschnitt 8 Punkt 4); die Datenschutzerklärung
  steht unter `/datenschutz/`.
- **Hausordnung**, **Anmeldeformulare**, **Flyer**, **iPad-Leihe**,
  **Projekte/Software**, **Studienfahrten** (Download-Seiten) – die Dateien
  stehen bei uns in `/downloads/`; die Hausordnung dort als PDF.
- **Meisterkurs**, **1BKFH** – die Seiten leiten inzwischen auf die
  Startseite um, die Bildungsgänge gibt es nicht mehr.
- **Corona**, **Projekttage2019**, **50TG** (zwei Seiten), **Test**,
  **Video**, **Player Embed**, **User Videos**, **Search Videos**,
  **Video Tag**, **Video Category** – historische bzw. technische Seiten
  ohne schulischen Inhalt.
- **Vorlage_Schulart**, **vorlage_schultypen** – Redaktionsvorlagen des
  Originals ohne Inhalt.
- **Jugendauslandsberatung**, **UNESCO Partner schools** – die Seiten
  haben auf ghse.de keinen Text (nur Kopf- und Fußbereich).

**Abweichungen, die keine Textkorrekturen sind** (jeweils mit Begründung):
die Meta-Beschreibungen, weil das Original auf jeder Seite denselben
Baustein-Text führt („Gewerbliche und Hauswirtschaftlich-Sozialpflegerische
Schulen Emmendingen (GHSE)") und keine seitenbezogene Beschreibung kennt;
die Einbettungen, die zu einfachen Links werden (die OpenStreetMap-Karte der
Anfahrtseite, die Live-Waage der Schulbienen mit identischem Ziel);
die Sprungmarke auf die beiden PDF-Berichte der UNESCO-Seite („Die Berichte
des Schuljahres als PDF:") als Überschrift für vier Original-Dateien;
der Linktext auf der Anmeldeformularseite ohne `https://`, wobei das Ziel
`ghse.schulanmeldungen.com` dasselbe wie im Original ist;
vier Überschriften, die ein Wort aus dem Originalsatz über genau den Satz
stellen, der dort ohne Überschrift steht: „Trägerschaft" auf AV-Dual und
Schulsozialarbeit, „Veranstaltungen" und „Koordinatorinnen" auf der
UNESCO-Einstiegsseite;
vier Zwischenüberschriften auf der Seite Die GHSE, die die Fettlabels und
Foliensätze der Quelle als Überschrift führen („Eine Schule und für viele
gleichzeitig viele Schulen", „Gewerblich geprägt ist ein Großteil unserer
Schule", „Hauswirtschaftlich ist die Schule seit 1993", „Sozialpflegerisch");
fünf Seitenüberschriften, weil die Vorlage ihre Hero-Überschrift nicht als
`title` führt – bei uns steht dieselbe Zeile im `<h1>` und im Browser-Titel:
„Anfahrt an die GHSE", „Willkommen bei der AV-Dual Begleitung", „Beratung",
„Projektarbeiten/Software", „Vertretungsplan der GHSE";
die Seitenüberschriften „Impressum" und „Datenschutz", weil die Quelle dort
ohne Seitenüberschrift mit dem Schulnamen bzw. mit der Zwischenüberschrift
„Datenschutzerklärung" beginnt, und drei Zwischenüberschriften auf der
BewO-Seite
(„Sicherer Schulplatz", „Fast sicherer Schulplatz", „Ansprechpartner"), die
je eine Liste einleiten, welche die Quelle ohne Überschrift führt – die
letzte ersetzt den Listenauftakt „Ansprechpartner sind für das";
die beiden BewO-Linktexte, die in der Quelle die volle Adresse nennen
(`https://bewo.kultus-bw.de/,Lde/Startseite/BewO` und
`https://bewo.kultus-bw.de/,Lde/Startseite/BewO/Downloads`) und bei uns als
Domain stehen, sowie der Sekretariatsverweis, der statt der damaligen
kasserver-Adresse auf die eigene Seite zeigt (nur das Ziel, der Text bleibt);
vier Menülabels, die wieder so geschrieben sind wie in der Navigationsleiste
der Vorlage („2-jähriges Berufskolleg für Informationstechnische Assistenten",
„Unesco Aktivitäten", „Was heißt UNESCO Projektschule?", „Projekte/Software");
drei Menüpunkte weichen davon ab, weil der Punkt sonst zu lang wird oder die
Seite anders heißt als er: „Schülerinnen, Schulleben, Lehrerinnen" (Vorlage
„SchülerInnen – Schulleben – LehrerInnen", das ist der Seitentitel),
„Anmeldung" (Vorlage „An der Schule anmelden") und „für Berufliches
Gymnasium, BK und 2BF (BewO)" (Vorlage „für das Berufliches Gymnasium, BK,
2BF (BewO)"); und die Download-Listen, weil das Original
Dateianzahl und Dateigröße als eigenen Text neben jedem Titel führt
(„1 Datei(en) 53.19 MB Download") beziehungsweise auf der
UNESCO-Einstiegsseite eine Tabelle („Anhänge Datei Beschreibung Jahresschrift
2016"). Bei uns steht dort nur Titeltext, ohne die Größenangaben dazwischen:
„Downloads Projektarbeit (TGI): ClipClick Projektarbeiten (TGI):
Papiercomputer Projektarbeiten (TGI): Vokabeltrainer" auf der Projektseite,
„Regelungen bei Schulveranstaltungen Angebote für Studienfahrten" auf
Studienfahrten. Größe und Format ermittelt der Build aus der Datei selbst
(Abschnitt 3, „Getestete Downloads").

**Seiten ohne Wortpaar:** Die Startseite und „Unsere Schule" sind
Zusammensetzungen mehrerer Originalseiten und werden nicht paarweise
geprüft. Die Startseite führt neun Abschnitte, deren jede ihre Quelle in
der Tabelle oben hat (Aktuelles und Berufsinformation als Auszüge der
jeweiligen Originalseiten); „Unsere Schule" fasst fünf Ursprungsseiten
zusammen (Aufzeichnungen unter `recherche/quellen/`: `unsere-schule.html`
mit den Öffnungszeiten, `-organigram.html`, `-schulleitungsteam.html`,
`-sekretariat.html`, `-leitbild.html`) und formatiert sie um: Tabellen
sind Fließtext geworden (die Öffnungszeiten „07 30 12 00" stehen als
„7.30 bis 12.00 Uhr"), Abkürzungen sind ausgeschrieben („2-jähr. BFS" →
„Zweijährige Berufsfachschule", „TG SG" → „Technisches Gymnasium,
Sozialwissenschaftliches Gymnasium"), die Bilder tragen eigene
Beschreibungen (deshalb der Satz über die 24 Fachschaften, der zur
Organigramm-Beschreibung gehört), und die ÖPR-Mitglieder des
Schulleitungsteams sind in die Liste aufgenommen.

**Weitere beabsichtigte Abweichungen:**
der Seitentitel „MINT-freundliche Schule", weil die Originalseite ohne
eigene Überschrift beginnt (das Menü heißt dort wie bei uns „MINT");
der Seitentitel „Förderverein" als Menülabel, wo das Original
„Der Förderverein der GHSE" schreibt, dazu der Einleitungssatz „… e. V.
unterstützt die Schule und ihre Schülerinnen und Schüler." als kurze
Einordnung, deren Inhalt die Aufgabenliste der Quelle selbst führt;
auf der Schulleben-Seite der Kasten „Neueste Beiträge" der Originalseite
(„ghse.de Neueste Beiträge Universität Tübingen Aktionswoche zur
Studienorientierung 13.-17. Mai 2024, Tag der offenen Tür …"), der bei uns
nicht wiederholt wird, weil die Meldungen unter `/news/` leben;
auf der Berufsinformationsseite der „Aktuelles"-Kasten und der Abschnitt
„Externe Angebote" der Originalseite (23 terminierte Angebote externer
Hochschulen und Arbeitgeber, Stand der Aufzeichnung 2024), die aus demselben
Grund nicht übernommen sind, sowie der Moodle-Verweis: die
Terminbuchung zeigt auf die Instanz `04102015300.moodle.bw.schule/` statt
in die stillgelegte Dienstadresse, der Deep-Link
„unter dem Link https://moodle.ghse.de/moodle/mod/scheduler/view.php?id=10929"
entfällt, der Einschreibeschlüssel bleibt.

**Bildnachweise:** Logo, Gebäudeaufnahme, Schulartbilder und Presseabbildungen
stammen von `www.ghse.de` (Theme „ziegenhagel", Uploads). Eingebunden als
Arbeitsstand; die Freigabe der GHSE für den www.ghse.de-Bestand ist in
Abschnitt 8, Punkt 2 dokumentiert. Die Presseabbildungen stammen von den
regionalen Zeitungen. Vier Wappen der Träger und Förderer liegen
zusätzlich als eigene Dateien darunter (`landratsamt-emmendingen.webp`, `kvjs-logo.webp`,
`ministerium-wirtschaft-arbeit-tourismus.webp`,
`ministerium-soziales-gesundheit-integration.webp`): sie stehen über dem
Förderabsatz auf AV-Dual Begleitung und Schulsozialarbeit, mit leerem
`alt`-Attribut wie im Original.

**Partner-Logostreifen:** Diese Fassung nutzt die aktuelle Fassung von ghse.de
(1023×494 px, sieben Logos, Upload 2025). Auf der vollen Containerbreite
(1180 px) wird die Datei minimal hochskaliert – bewusst zugunsten der
inhaltlichen Aktualität; das größere Original von 2023 (2116×1014 px) zeigt
ein inzwischen entferntes „Approved Test Centre"-Logo und wird deshalb nicht
verwendet.

**Getestete Downloads** (jeweils `HTTP 200`, MIME-Typ und Magic-Bytes
geprüft, Inhalt per `pdftotext` gegen den Titel abgeglichen): zunächst die
16 Dateien der vier Startkategorien (`flyer-tg`, `flyer-sg`, `flyer-2bkik`,
`flyer-2bfp`, `wochenplan-2026-27`, `26-27-blockplan-{holz,kfz,altenpflegehilfe}`,
`oberstufeninformation`, `leitfaden-2027`, `terminuebersicht-abitur-2027`,
`bewertungstabelle-ab-abi-2021-2`, `hausordnung`, `ablaufplan-bewo`,
`bewo-bewerberleitfaden`, `einrichtung-der-ipad-leihgeraete`), danach die
vollständige Ablösung des WP-Download-Managers: heute 49 Dateien, das
vollständige Verzeichnis mit Titel, Beschreibung, Kategorie und Dateiname
steht in `content/downloads/`. Dateien liegen lokal unter
`assets/downloads/` und werden von Hugo nach `/downloads/<datei>` veröf-
fentlicht; Format und Größe ermittelt der Build bei jedem Lauf aus der
Datei selbst (keine eingetippten Werte).

**Wichtig:** Assets ohne passenden Eintrag in `content/downloads/` werden
nicht veröffentlicht – das gilt besonders für die drei Projekt-ZIPs
(ClipClick 53 MB, Papiercomputer 0,5 MB, Vokabeltrainer 1,9 MB). Sie liegen
bewusst im Repository, weil die Originalseite sie verlinkt und die Links
nach dem Cutover sonst ins Leere liefen; ihre Kategorie heißt „Projekte &amp;
Software".

---

## 4. Pages CMS einrichten

Bei [Pages CMS](https://app.pagescms.org/) mit GitHub anmelden, die
GitHub-App für dieses Repository zulassen und `main` öffnen. Pages CMS
liest [`.pages.yml`](.pages.yml) aus dem Wurzelverzeichnis. Beim Speichern
bleiben auch Hugo-Felder erhalten, die im Formular nicht erscheinen.

**Hinweisleiste**, **Navigation**, **Startseite**, **Aktuelles**,
**Schularten** und **Downloads** stehen direkt in der Seitenleiste.
Die Einleitungen für die drei Sammlungen liegen separat unter
**Übersichtsseiten**. Einzelne Seiten findest du unter **Schule und
Schulleben**, **Service und Formulare**, **Für Schülerinnen und Schüler**
oder **Rechtliches**. In der Seitenleiste stehen außerdem die Knöpfe
**Instagram-Feed aktualisieren** und **Website jetzt neu bauen**.

### Inhalte bearbeiten

- **Hinweis ganz oben anzeigen:** Unter **Hinweisleiste** den kurzen
  Hinweistext schreiben, z. B. zu einem kurzfristigen Termin oder
  Stellenangebot. Überschrift, Linkziel und Linkbeschriftung sind optional.
  Aktiviere **Hinweis auf der Website anzeigen** und speichere. Nach der
  Veröffentlichung steht die Leiste über der Navigation auf allen Seiten.
  Zum sofortigen Ausblenden schaltest du den Hinweis wieder aus; sein Text
  bleibt zum Bearbeiten gespeichert. Für einen befristeten Hinweis trage
  **Anzeigen ab** und **Anzeigen bis** ein; auf GitHub Pages erscheint
  und verschwindet die Leiste beim täglichen Website-Bau, bei All-Inkl
  beim nächsten manuellen Upload.
- **Menü ändern:** Unter **Navigation** einen Eintrag in **Hauptmenü**
  oder **Schnellzugriff** öffnen. Hier bearbeitest du die Beschriftung,
  das Ziel und die Reihenfolge. Kleinere Zahlen erscheinen auf derselben
  Ebene zuerst. Für Unterpunkte gib bei **Unterordnen unter** die
  Menü-ID des übergeordneten Eintrags ein, zum Beispiel `anmeldung`.
  Hauptpunkte brauchen ein Ziel. Nutze **Interne Seite** für einen
  Seitenpfad wie `/anmeldeformulare` und **Link oder Sprungziel** für
  Links wie `/#termine` oder externe Adressen. Wenn du einen
  übergeordneten Eintrag entfernst, ordne seine Unterpunkte zuerst neu zu.
- **Meldung anlegen:** Unter **Aktuelles** einen neuen Eintrag öffnen.
  Titel, Datum und Quelle (für eigene Meldungen z. B. `GHSE`) sind
  Pflichtfelder. Teaser, Text, Quellenlink und bis zu drei Abbildungen
  sind optional. Bilder im Nachrichtentext fügst du mit `/image` aus
  der Mediathek ein. Zu einer Abbildung gehört ein Alt-Text. Die
  Startseite zeigt die drei veröffentlichten Meldungen mit dem neuesten
  Datum. Mit **Entwurf** bereitest du eine Meldung vor, ohne sie zu
  veröffentlichen; sie erscheint erst, wenn du den Schalter ausschaltest.
  Mit **Veröffentlichen am** planst du eine Meldung für einen späteren
  Tag; sie erscheint automatisch beim täglichen Bau. Mit **Ausblenden ab**
  verschwindet sie ab dem gewählten Tag automatisch; das tägliche Bauen
  bzw. der nächste Upload setzt es um. Mit **Auf der Startseite
  hervorheben** bleibt eine wichtige Meldung oben, auch wenn sie älter ist.
- **Nächsten Termin im Kopfbereich:** Unter **Startseite** im Feld
  **Nächster Termin** Bezeichnung, Datum, Ort und Link eintragen. Der
  Termin verschwindet nach seinem Datum automatisch beim nächsten Bau.
- **Karten auf der Startseite:** Unter **Startseite** im Feld **Karten
  auf der Startseite** ein bis vier Schularten auswählen. Auswahl und
  Reihenfolge bestimmen den Abschnitt „Unsere Schularten“.
- **Überschriften und Buttons:** Unter **Startseite** im Feld
  **Überschriften und Buttons** die Abschnittsüberschriften und
  Schaltflächen der Startseite anpassen.
- **Service-Karten:** Unter **Startseite** im Feld **Service-Karten** die
  vier Karten bearbeiten. Jede Karte hat Titel, Text und optionale Links;
  die Reihenfolge in der Liste entspricht der Anzeige.
- **Website neu bauen:** In der Seitenleiste unter **Website jetzt neu
  bauen** den GitHub-Pages-Build sofort starten, z. B. nach einer
  geplanten Meldung. Normalerweise genügt Speichern oder der tägliche Bau.
- **Ein Dokument hochladen oder ersetzen:** Unter **Downloads** einen
  Eintrag öffnen oder anlegen. Die Datei (z. B. PDF, DOC oder ZIP)
  direkt in der Mediathek **Dokumente** ablegen und im Feld **Datei**
  auswählen. Neue Dateien kannst du auch im Feld **Datei** hochladen.
  Damit direkte Links zur Datei gültig bleiben, lade den Ersatz in der
  Mediathek unter demselben Namen hoch und wähle **Replace**.
  Pages CMS erlaubt Uploads bis 20 MB pro Datei. Größere Dateien kannst
  du per Git direkt in `assets/downloads/` einchecken und anschließend
  im CMS auswählen.
  Dateigröße und Format ermittelt Hugo aus der Datei; Kategorie und
  Reihenfolge legst du im Formular fest. Neue Kategorien ergänzt du in
  `.pages.yml` bei `downloads → kategorie → options.values`.
- **Instagram-Feed aktualisieren:** In der Seitenleiste unter
  **Instagram-Feed aktualisieren** den Feed sofort neu erzeugen, wenn
  ein neuer Beitrag fehlt. Normalerweise genügt der stündliche Lauf.
- **Schulart oder Einzelseite bearbeiten:** Im Feld **Inhalt** kannst
  du Text, Links und Bilder bearbeiten. Bilder für ein vorhandenes
  Raster pflegst du im Feld **Bilder im Raster**. Wechsle für Änderungen
  an Hugo-Bausteinen wie `{{< bilder >}}` oder `{{< downloads … >}}`
  zu **Source**. Unter **Zugehörige Downloads** wählst du die Dokumente
  aus der Liste aus; die Titel stammen aus dem Bereich **Downloads**.
  Dateinamen musst du nicht mehr eintippen.

Pages CMS erzeugt den Dateinamen eines neuen Eintrags aus seinem Titel.
Beim späteren Ändern des Titels bleibt der Dateiname gleich, damit Links
gültig bleiben.

Ein Speichern auf `main` erzeugt einen GitHub-Commit. Die Nachricht
beginnt mit „Redaktion:“ und nennt die bearbeitete Datei, zum Beispiel
„Redaktion: content/news/… bearbeitet“. Der Workflow **Website deployen**
aktualisiert daraufhin automatisch die GitHub-Pages-Vorschau. Der Knopf
**Website jetzt neu bauen** startet denselben Lauf ohne neue Änderung.
Für `www.ghse.de` ist der [All-Inkl-Upload](umzug/ANLEITUNG.md) ein eigener
manueller Schritt.

---

## 5. Technischer Aufbau

```
.github/workflows/  deploy.yml (Pages-Pipeline: Hugo-Bau + Veröffentlichung,
                    täglich, bei Push oder über Pages CMS)
                    deploy-ghse.yml (manueller Produktions-Upload nach All-Inkl)
                    instagram-feed.yml (stündlicher Feed-Schnappschuss auf
                    dem Branch instagram-feed)
config/_default/    menus.yaml (Hauptmenü und Schnellzugriff)
data/               hinweisleiste.yaml (Hinweis oberhalb der Navigation)
                    instagram.yaml (Ersatzkarten und Feed-Adresse)
content/            _index.md (Landingpage), schularten/, news/, downloads/
                    und 18 Einzelseiten im Wurzelverzeichnis (Service,
                    Schüler, Rechtliches, Mint, UNESCO)
layouts/            baseof.html, home.html, 404.html
  _partials/        header, footer, karte-schulart, karte-news, karte-instagram,
                    zeile-download, stilwahl (Theme-Umschalter), theme-button,
                    schriften-klar, schriften-modern, schriften-design06,
                    schriften-kompass
  news/             section.html, page.html
  schularten/       section.html, page.html
  downloads/        section.html
assets/css/         main.css (Neo), neo-ruhig.css, neo-ruhig-blau.css,
                    klar.css, funktional.css, modern.css, lesebuch.css,
                    design-06.css, kompass.css
                    – Hugo Pipes: minify + fingerprint
assets/js/          nav.js, video.js, design.js, instagram.js – Hugo Pipes: minify + fingerprint
assets/fonts/klar/  Roboto und Poppins für Klar
assets/fonts/funktional/ Hanken Grotesk für Funktional
assets/fonts/modern/ Familjen Grotesk für Modern
assets/fonts/lesebuch/ Public Sans für Lesebuch
assets/fonts/design-06/ Archivo für Wegweiser
assets/fonts/kompass/ Sora und Figtree für Kompass
assets/downloads/   Originaldateien (Hugo veröffentlicht sie unter /downloads/)
static/             fonts/, bilder/, favicon.svg
tools/              preview-server.py (Mess-Server: Keep-Alive + gzip wie GitHub Pages)
                    instagram-feed.py (Feed-Schnappschuss für den Branch erzeugen)
                    umzug-htaccess.py (Apache-Regeln für www.ghse.de erzeugen)
                    umzug-pruefen.py (Produktionsbau vor dem FTP-Upload prüfen)
                    umzug-pdf.sh (PDF der Umzugsanleitung erzeugen)
umzug/              weiterleitungen.csv (alte ghse.de-Pfade), ANLEITUNG.md,
                    ANLEITUNG.pdf und CUTOVER.md
public/             gebaute Website (nicht eingecheckt, siehe .gitignore)
recherche/          Roh-Extrakte der Originalseite (Arbeitsstand, nicht eingecheckt)
```

* **Komponenten:** Kopf-/Fußleiste, Karten (Schulart, News) und Download-Zeile
  existieren je einmal und werden von Startseite, Übersichten und Detailseiten
  wiederverwendet.
* **Pfade:** Interne Links, Bildpfade und Datei-Downloads laufen durch
  `relURL`/`relPermalink` – die Ausgabe funktioniert unter `/` und unter
  `/<repo>/` ohne Änderung an den Vorlagen.
* **Suchmaschinen:** `layouts/baseof.html` setzt Canonical, Open Graph,
  Twitter Cards und `og:image:alt`; `layouts/_partials/jsonld.html` liefert
  `School` und `WebSite` auf jeder Seite, `BreadcrumbList` auf
  Schulart-Detailseiten und `NewsArticle` auf Meldungen. Die Pages-Pipeline
  baut mit `--minify --gc`; `keepQuotes` in `hugo.toml` erhält die
  Attribut-Anführungszeichen für `linkcheck` und `livecheck`.
* **Front Matter ↔ CMS:** Die Feldnamen in `.pages.yml` entsprechen
  den Hugo-Inhalten. `settings.content.merge` erhält nicht bearbeitete
  Schlüssel wie `type`. Neue Download-Einträge bekommen `build.render:
  never`, damit sie in der Download-Liste erscheinen und keine eigene
  HTML-Seite erhalten. Die Download-Auswahl der Schularten ist ein
  Referenzfeld auf die Downloads-Sammlung und speichert den Pfad
  `content/downloads/…`; `layouts/schularten/page.html` löst auch ältere
  Slug-Werte auf. Die Service-Karten der Startseite stehen als Liste in
  `content/_index.md`, ihre Links laufen durch `relURL`. Die Aktionen
  **Instagram-Feed aktualisieren** und **Website jetzt neu bauen** starten
  die Workflows direkt aus Pages CMS.
* **Strukturierung:** Inhalte sind getrennte Markdown-Dateien mit Schlüssel-
  werten; Kategorien und Gruppen entstehen aus den Daten, nicht aus der Vorlage.

### Gestaltungsvarianten (neun Themes)

Dieselben Seiten gibt es in neun Varianten; alle nutzen dieselben Templates,
Inhalte und URLs:

| Kennung | Kurzform | Aussehen |
| --- | --- | --- |
| `neobrutalismus` | Neo | GHSE-Gelb/Orange/Blau, harte Schatten, Inter |
| `klar` | Klar | Clean, Weißraum, Roboto/Poppins, GHSE-Farben sparsam (Einstieg) |
| `funktional` | Funktional | Blauer Hero, weiße Flächen, Hanken Grotesk, GHSE-Logofarben als Akzente, flache Kästen |
| `modern` | Modern | Marineblau/GHSE-Blau/Gelb/Orange, Familjen Grotesk, weiße Karten |
| `lesebuch` | Lesebuch | Graugrünes Papier, blaue Kopfleiste als Verzeichnis, Public Sans, Tafeln statt Karten, ein gelbes Lesebändchen |
| `design-06` | Wegw. | GHSE-Blauverlauf als Wand, weiße Emailschilder, gelbe Zielwege, Archivo, Standortleiste und Spezifikationsetiketten |
| `neo-ruhig` | Neo Ruhig | Wie Neo, aber ohne jede Schräglage; Farben, Kontraste, Schatten und Inter unverändert |
| `neo-ruhig-blau` | Neo Ruhig Blau | Wie Neo Ruhig, aber mit blauem Hero, weißer Schrift, gelber Unterstreichung und weißem Bildrahmen |
| `kompass` | Kompass | GHSE-Blauverlauf, helle Mineralfächen, Sora/Figtree, stehende Orientierungsspalte links, Inhaltsbühne rechts, nummerierte Abschlussmatrix |

* **Umschalter:** `_partials/stilwahl.html` steht ab 1101 px in der
  Kopfleiste und bis 1100 px im Menü. `assets/js/design.js` setzt
  `data-design` am `<html>`, speichert die Wahl unter `localStorage`
  (`ghse-design`) und hält beide Menüs synchron.
* **Ohne JavaScript** bleibt Neobrutalismus; die Seite funktioniert
  vollständig. `?design=klar` öffnet die zweite Variante ohne zu speichern
  (QA und Teilen).
* **Laden:** `klar.css` wird auf jeder Seite mitgeladen, wirkt aber nur
  unter `:root[data-design="klar"]`. Roboto/Poppins (Klar), Hanken Grotesk
  (Funktional), Familjen Grotesk (Modern), Public Sans (Lesebuch), Archivo
  (Wegweiser), Inter (Neo Ruhig und Neo Ruhig Blau) sowie Sora und Figtree
  (Kompass) stehen als `@font-face` bereit und werden erst geladen, wenn
  die Variante sie benutzt (kein Preload, `font-display: swap`).
* **Kompatibilität:** Die neuen Theme-Dateien fixieren die vorherige Breite
  des Theme-Feldes für Neo/Klar (59,78 px / 72 px). Dadurch bleiben die
  bestehenden Köpfe pixelgleich, ohne deren CSS zu ändern.
* **Lesebuch:** Das fünfte Theme führt das Verzeichnis in einer blauen
  Kopfleiste über der Seite; darunter liegt die helle Serviceleiste.
  Public Sans trägt Lesetext, Überschriften und Bedienung; eine
  Serifenschrift wird nicht mehr verwendet. Alle Regeln stehen unter
  `:root[data-design="lesebuch"]`; die Farbtokens
  heißen `--lb-*` und werden von keiner anderen Variante gelesen. Der
  Bestandsschutz läuft über `qa/theme5-guard.py` (Prüfsummen) und
  `qa/themebilder.py` (Referenzaufnahmen der vier bestehenden Varianten).
* **Weiteres Theme:** Eintrag in `params.designs` (`hugo.toml`) mit `id`,
  `name`, `kurz`, `css` und optional `fonts`; die CSS-Regeln unter
  `:root[data-design="<id>"]` schreiben; Dokument anlegen. Templates,
  Umschalter und Skript bleiben unverändert, die CSS-Datei wird automatisch
  mitgeladen.
* **Neo Ruhig:** Das siebte Theme erbt Neobrutalismus vollständig und
  begradigt nur die gekippten Flächen. `assets/css/neo-ruhig.css` enthält
  ausschließlich `transform: none` unter
  `:root[data-design="neo-ruhig"]`; Neobrutalismus und `main.css` bleiben
  unverändert.
* **Neo Ruhig Blau:** Das achte Theme erbt Neo Ruhig und färbt nur den
  Hero in GHSE-Blau. Die Hero-Typografie wird weiß, die Unterstreichung
  gelb, der Bildrahmen weiß; Karten und Chips bleiben weiß mit schwarzer
  Schrift. Der Bereich „Unsere Schularten“ und alle folgenden Bänder
  bleiben wie bei Neo Ruhig. `qa/neo-ruhig-blau-isolation.py` prüft die
  Isolation und den blauen Hero.
* **Kompass:** Das neunte Theme ist eine eigenständige Designwelt. Auf der
  Startseite steht links eine stehende Orientierungsspalte, rechts die
  Inhaltsbühne; der Hero verbindet das Schulgebäude mit einer nummerierten
  Fünf-Wege-Matrix der Abschlüsse. Sora und Figtree sind lokal eingebunden
  (SIL OFL, kein externer Request). Alle gestaltenden Regeln stehen unter
  `:root[data-design="kompass"]`; `qa/kompass-isolation.py` prüft die
  Isolation, die Tokenblöcke und die Schriftdateien.
* **Dokumente:** `Neobrutalismus-DESIGN.md`, `clean-DESIGN.md`,
  `funktional-DESIGN.md`, `modern-DESIGN.md`, `lesebuch-DESIGN.md`,
  `design-06-DESIGN.md`, `neo-ruhig-DESIGN.md`, `kompass-DESIGN.md`,
  gemeinsam `DESIGN.md`. Vorschaubilder der neuen Themes:
  [Funktional](static/bilder/themes/funktional.webp),
  [Modern](static/bilder/themes/modern.webp),
  [Lesebuch](static/bilder/themes/lesebuch.webp),
  [Neo Ruhig](static/bilder/themes/neo-ruhig.webp),
  [Neo Ruhig Blau](static/bilder/themes/neo-ruhig-blau.webp) und
  [Kompass](static/bilder/themes/kompass.webp); der bestehende
  Umschalter bleibt ein natives Auswahlfeld ohne Bildkonvention.
* **QA:** `qa/kontrast.py` prüft Neo, `qa/kontrast_klar.py` prüft Klar
  (Hell und Dunkel, AAA). `qa/klar_pruefung.py <bau>` misst die
  Klar-Variante im Browser; `qa/themes.py <url>` prüft alle neun Varianten
  auf Überlauf, Schriftgrößen, Kontraste und Zeigeziele, die neuen
  Varianten zusätzlich auf Versalien und Neo Ruhig/Blau auf Rotation;
  `qa/design.py <url>` prüft Umschalter, Speicherung, Neuladen und
  `?design=klar` (inklusive Sora/Figtree für Kompass). `qa/theme-guard.py`
  vergleicht alle 681 vorhandenen Layout-, Asset-, Inhalts- und statischen
  Dateien mit dem Schutzstand `qa/theme-baseline.json`; nach einer bewussten
  Änderung an Neo oder Klar wird die Baseline neu erzeugt.
  `qa/theme5-guard.py` schützt zusätzlich alle 692 Dateien der vier
  Varianten vor dem Stand `3aa9a4c`; `hugo.toml` darf dort nur `lesebuch`,
  `design-06`, `neo-ruhig` und `kompass` additiv ergänzen.
  `qa/design6-guard.py` schützt den Stand `ea4e557` (704 Dateien) und
  erlaubt `neo-ruhig` und `kompass` als additive Einträge.
  `qa/neo-ruhig-isolation.py` prüft die Begradigungsdatei,
  `qa/kompass-isolation.py` die 327 gestaltenden Regeln, sechs
  Token-Selektoren, Schriftdateien und die GHSE-Originalfarben.
  `qa/themebilder.py` nimmt sechs Seiten × drei Breiten je Variante auf und
  vergleicht zwei Läufe per SHA-256 der PNG-Dateien; der Kompass-Lauf
  bestätigt 126 von 126 Aufnahmen der sieben Bestandsthemes pixelgleich.
  Voraussetzung für die Browserprüfungen ist Playwright mit Chromium.

### Farbmodus (Hell/Dunkel)

Hugo selbst kann keinen Dark Mode – ein statischer Generator kennt keine
Nutzereinstellung. Umgesetzt ist deshalb der Standardweg für statische
Websites: CSS `prefers-color-scheme` plus ein Umschalten per JavaScript.

* Semantische Tokens in `:root` (`--schrift`, `--flaeche`, `--papier`,
  `--rand`, `--link`, `--schatten-farbe`, `--streifen` …). Die Komponenten
  referenzieren nur diese Tokens; der dunkle Satz ersetzt Werte, nicht Regeln.
  Karten, Zeilen und Knöpfe liegen im dunklen Modus auf `#222222`, damit
  die weiße Kontur nicht mit dem schwarzen Papier verschmilzt. Der Hero
  bleibt die gelbe Markenfläche; Abschluss-Chips und Schulnamen-Badge
  tragen dort in beiden Modi schwarze Kontur und schwarzen Schatten.
* Alle Abschnitte liegen auf derselben Papierfläche; Gelb, Orange und Blau
  sind Akzente (Aktionen, Kategorien, Links). Gelb füllt nur noch
  einzelne Komponenten wie `.kasten--gelb` oder Schaltflächen, keine ganzen
  Seitenbänder.
* Die Akzentfarben stehen so im GHSE-Logo (`static/bilder/logo-zeichen.webp`,
  aus der Logo-Vorlage übernommen):
  Gelb `#F6DC56` (246, 220, 86), Orange `#EE7330` (238, 115, 48),
  Blau `#114C92` als Mitte zwischen (34, 45, 113) und (0, 106, 180);
  Grau `#00000A` (0, 0, 10).
  `qa/kontrast.py` liest die Tokens direkt aus `assets/css/main.css` und
  prüft beide Farbmodi gegen diese Werte.
* Der dunkle Satz steht zweimal: in `@media (prefers-color-scheme: dark)`
  (ohne gespeicherte Wahl, `:root:not([data-theme="light"])`) und unter
  `:root[data-theme="dark"]` für die gespeicherte Wahl. Bewusste
  Vereinfachung ohne Präprozessor.
* Schalter im Kopf (`.modusknopf`, Sonne/Mond, `aria-pressed`); die Wahl
  liegt in `localStorage` (`ghse-theme`), ein Inline-Skript in `baseof.html`
  setzt sie vor dem Rendern (kein Aufblitzen). Ohne gespeicherte Wahl folgt
  die Seite dem System (`prefers-color-scheme`).
* Gelbe Flächen behalten in beiden Modi dunkle Schrift (`--tinte`), das Logo
  wird im Dunkeln weiß ausgegeben, Marker hinter `<strong>` abgeschwächt.
* `@media print` setzt alle Tokens auf Hell zurück – ausgedruckt wird nie
  die dunkle Variante.

---

## 6. Qualitätssicherung

* Semantische Struktur: `header/nav/main/footer`, genau eine `h1` je Seite,
  Überschriften-Hierarchie, `figure/figcaption`, `time`, `address`.
* WCAG 2.2 AA im Blick: Sprungmarke „Direkt zum Inhalt", sichtbare
  Fokusringe (`:focus-visible`, orange), `aria-expanded`/`aria-controls` am
  Mobilmenü und an den einklappbaren Kategorien, `aria-current="page"` in
  der Navigation, Alt-Texte für alle
  Bilder (Bilder einzeln betrachtet und beschrieben), Farben auf Kontrast
  geprüft – `qa/kontrast.py` liest die Tokens direkt aus dem Stylesheet und
  rechnet alle Paare in Hell **und** Dunkel durch (kleinster Textwert
  5,46:1 für Tieforange auf Papier, alle Paare bestehen),
  Touch-Ziele ≥ 44 px, `prefers-reduced-motion` respektiert.
* Responsive: Breakpoints 1199/1000/900/640/560 px – Karten- und Zeilenraster
  stapeln sich, unter 1200 px wird die Navigation zum Aufklappmenü, das
  zunächst nur die Kategorien zeigt; ein Pfeil klärt die Untertafel der
  getippten Kategorie auf und zu (die aktuelle Sektion steht offen),
  Download-Zeilen werden zu Vollbreiten-Karten mit großem Button. Nachgemessen
  wird das mit `qa/layout.py` (Ankersprung unter Kopf **und** Sprungleiste,
  Kopfhöhe, Touch-Ziele an 1440/640/390 px; statische Marken wie PDF/Größe
  zählen nicht als Ziel) und `qa/reflow.py` (82 Seiten ×
  11 Breiten = 902 Kombinationen, 0 Probleme – nichts bricht horizontales
  Scrollen aus). Dieselben drei Prüfungen laufen zusätzlich gegen einen Bau
  mit `--baseURL /ghse_website_prototyp/` (`qa/unterpfad.py`) – dort sind
  Schriften und alle Inhalts-Links fürchterlich schnell kaputt, weil die
  Seite unter dem GitHub-Pages-Unterpfad liegt und ein Pfad ohne `relURL`
  (Schriftquelle, zwei Schaltflächen-Ziele, alle Markdown-Links der
  Inhalte) unsichtbar unter "/" ins Leere lief; ein Render-Hook
  (`layouts/_default/_markup/render-link.html`) schreibt sie um.
* Links: alle internen Ziele geprüft (`qa/linkcheck.py`) – alle 83
  HTML-Dateien (82 Seiten plus `404.html`) sowie alle eingebundenen Bilder,
  Schriften und Dokumente (über 5.400 Ziele gesamt, keine Fehlschläge,
  einschließlich der Sprungziele der Download-Kategorien). Die über 60 externen Links prüft `qa/extlinkcheck.py` einzeln:
  keiner ist nachweisbar tot – darunter die 9 öffentlichen Nextcloud-
  Terminkalender, acht Instagram-Accounts, BewO,
  Moodle, OSM, WebUntis, die alte Nextcloud-Speicherfreigabe,
  Impressum/Datenschutz und die Berufsinformations-Beiträge. Zwei Domains
  (`bauen-hat-zukunft.de`, `berufe-lexikon.de`) und die
  Meta-Datenschutzseite sperren die Messumgebung und werden deshalb als
  „lebend, aber gesperrt" geführt; ein weiterer Link,
  `softatomos.com/kane/` (Projektseite von VplanTouch), zeigt ins Leere und
  steht deshalb als Klartext im Text, nicht als Link.
* UI-Texte: Bei neuen Labels, Buttons, Überschriften und Alt-Texten den
  lokalen `copy-lint` des design-taste-Skills auf den geänderten Seiten
  laufen lassen. Die Originaltexte bleiben unangetastet; die zwei bekannten
  Fehlalarme (Download-Dokumenttitel, UNESCO-Datumslabels) werden
  ignoriert. Der vollständige Lauf über alle 83 Seiten meldet keinen
  echten Prosa-Slop.
* Satzbild: `text-wrap: balance` für Überschriften und `pretty` für Absätze
  verhindern einzelne Wörter am Zeilenende („Seiten).") und ausgefranste
  Überschriften. Der Impeccable-Browser-Detector meldet auf neun
  Seitentypen (1440 und 390 px) keine `line-length`-, `straggler`- oder
  `unbalanced-heading`-Befunde mehr. Übrig bleiben `overused-font` (Inter
  als Hausschrift), die Großbuchstaben-Labels und die harten Schatten –
  bewusste GHSE-Merkmale, kein Slop.
* Hallmark-`sloplint`: Kicker (54), Fokus-Latenz (15), fehlender
  Überlaufschutz (34) und der Gedankenstrich im Seitentitel sind
  bereinigt. Was bleibt, ist Absicht: reines Schwarz/Weiß (7a), die
  Großbuchstaben-Labels (67), die orangen Strukturlinien (3), der
  Karten-Zoom 1,03 (11), die Länge der Originaltexte (58) und die
  verschiedenen Spaltenabstände (F15).
* Hallmark „Kompass“: `sloplint` meldet auf Startseite, Downloads,
  Schulart-Detailseite, Meldung, 404, Schularten-Übersicht und „Die GHSE“
  **0 FAIL und 0 WARN**. Die zwei Notizen auf der Startseite betreffen die
  wortgetreue Instagram- und Hero-Copy (`copy: verbatim`), nicht die
  Gestaltung. Die kompakten Mastheads der Innenseiten sind mit den im CSS
  dokumentierten Gründen für 44c/79/77 gewaivert. `qa/layout.py` meldet
  0 Befunde (auch die Ankersprünge unter Sprungleiste und Kopf),
  `qa/reflow.py` 902 Kombinationen ohne Überlauf, `qa/themes.py`
  9 × 5 × 5 ohne Befund, `qa/linkcheck.py` 6056 Ziele ohne Fehlschlag.
  Lighthouse-Accessibility hell: 100; axe-core im Dunkelmodus: 0
  Verstöße auf Startseite, Downloads und TG-Detailseite.
* Pages CMS: Der offizielle 3.0.1-Validator meldet keine Befunde für
  Download-Referenzen, Linkfelder, Hinweis-Zeitraum, Entwürfe,
  geplante, hervorgehobene und ablaufende Meldungen, Service-Karten,
  Abschnittsüberschriften, Instagram-Aktion, Rebuild-Aktion und
  Commit-Texte. Die Navigation
  und die Hinweisleiste wurden im Browser mit dem simulierten
  GitHub-Repository gespeichert und neu geladen.
  Der „Nächste Termin“ und die Meldungsplanung wurden mit vergangenen,
  heutigen und zukünftigen Daten geprüft.
* Worttreue gegen die Vorlage: alle Seiten mit eigener Quelle werden Wort für
  Wort gegen ihre Originalseite geprüft – `qa/treue.py`
  vergleicht die Folge der Wörter (Kopf-, Navigations- und Fußblock der
  Vorlage fallen raus, ebenso der Adress- und Öffnungszeitblock, den die
  Vorlage auf jeder Seite mitschleift) und zählt reine Satzzeichen- und
  Trennstrich-Anpassungen getrennt, `qa/satzpruefung.py` zeigt für einzelne
  Sätze das passende Stück der Quelle und nur die abweichenden Wörter.
  Achtundsechzig Quellseiten liegen als HTML unter `recherche/quellen/` (68
  Aufzeichnungen insgesamt), sieben
  als Text (Impressum, Datenschutz, BewO, Praktikum, Safer Space,
  Oberstufeninformationen, Infoveranstaltung), damit die
  Prüfung nicht bei jedem Lauf ins Netz muss; die Zuordnung der
  fünfundsechzig Quellpaare ist explizit, weil Datei- und Seitennamen sich
  nicht decken (`schulsozialarbeit` liegt unter
  `/schueler/beratung-2/`), und `qa/paare.py` läuft alle Paare auf einmal
  durch und gleicht den Befund gegen Abschnitt 3 dieser Datei ab – ohne
  offene Stelle meldet es „davon 0 nicht zitiert" und Beendigungscode 0,
  sonst die Stellen, die noch fehlen. Der Lauf zählt derzeit 202
  Abweichungen, jede in Abschnitt 3 belegt. Erster Lauf dieser Prüfung hat
  vier stille Textänderungen und einen erfundenen Absatz gefunden, ein
  späterer noch einen erfundenen Satz und zwei Überschriften ohne Vorlage
  (die Details stehen in Abschnitt 3) – seither ist der Befund null. Beim
  Ausbau auf die fünf Textquellen und die Seite Die GHSE kam eine erfundene
  Adresse auf der Datenschutzseite ans Licht (die Anschrift des
  Landesbeauftragten, die die Quelle nicht führt), auf der BewO-Seite
  mehrere Umformulierungen („Bewerber" zu „Bewerberinnen und Bewerber",
  eingeschobenes „Uhr", zusammengezogene Listen) – alles zurück auf den
  Quellwortlaut. Was die Prüfung weiter meldet, sind die dort
  dokumentierten beabsichtigten Abweichungen, Baustein-Aufrufe und
  Linkadressen sowie zwei Restfetzen der Vorlage im Quelltext
  („Anfahrt Maps Anrufen Krank", „Uhr"), die aus zu kurzen Wortgruppen
  bestehen, um sie wie den übrigen Kopf- und Fußblock zu filtern, und die
  Aufzeichnungsvermerke der Textquellen („QUELLE saferspace", der
  Word-Kopf „Normal 0 21 false …") – `qa/paare.py` lässt sie als bekannt weg.
* Lighthouse: Performance mobil **98–100** (Startseite 99, News-Übersicht 99,
  Meldungsseiten 98–100, Download- und Schulartseiten 99–100), Desktop
  **100** (LCP 0,4–0,5 s); nach dem Dark-Mode-Einbau stichprobenartig
  neu gemessen: Startseite mobil 98 / Desktop 100, Download-Seite mobil 100,
  Meldungsseite mobil 99 – Accessibility und SEO jeweils 100. Best Practices
  überall 100 außer der Seite „Besuch aus China" (96): Der dortige
  Zeitungsausschnitt ist auf ghse.de nur 360 px breit, das Audit
  `image-size-responsive` moniert genau diese Auflösung – hochskalieren
  würde nur weichzeichnen, daher bleibt es bei der ehrlichen Quelldatei.
  Die beiden Hochformat-Scans stagnieren bei 98, weil ihr scharfes
  Zoom-Bild (171/188 KB) automatisch mitgeladen wird – scharf ist hier der
  bessere Deal. Gemessen wurde gegen `tools/preview-server.py`, der wie
  GitHub Pages mit Keep-Alive und gzip antwortet – das mitgelieferte
  `python3 -m http.server` verkettet Anfragen nicht und bläht damit jedes
  Ergebnis künstlich auf.
* Lighthouse nach dem Migrationsstand (15 neue Seiten, 49 Dokumente, keine
  Links mehr auf die Originalseite): mobil Startseite 98, Download-Seite 99,
  UNESCO-Aktivitäten 99 (38 KB HTML), Projekte und Software 99,
  Studienfahrten 99 – Accessibility, Best Practices und SEO jeweils 100,
  TBT überall 0 ms.
* Lighthouse nach dem Ausbau der Schularten (Lighthouse 13.5, mobil, gegen
  `tools/preview-server.py`): Startseite 99, Schularten-Übersicht 99,
  zweijährige Berufsfachschulen 99, Metalltechnik (2BFM) 100, Unsere Schule
  100, News-Übersicht 100 – Accessibility, Best Practices und SEO jeweils
  100, Bildspringen (CLS) überall 0. Zwei Befunde hat diese Messung
  aufgedeckt und beide sind behoben: der Menüknopf der Mobilnavigation
  verlor auf kleinen Bildschirmen seinen Namen (das Wort war mit
  `display: none` auch für Screenreader weg – jetzt nur visuell versteckt),
  und die Karten-Aktion („Mehr erfahren") war in der Akzentfarbe gesetzt
  (Gelb auf Weiß 1,36:1, Orange 3,03:1 – die Farbe trägt jetzt den
  Unterstrich, der Text bleibt schwarz).
* News-Lesbarkeit: Der Zeitungsscan bricht auf Detailseiten breiter als die
  Textspalte aus (bis 1048 px), wird aber nie über die Quellauflösung hinaus
  vergrößert – `srcset` liefert je Display die passende Datei, die
  Originalauflösung liegt als `<name>-gross.webp` vor und liegt hinter der
  „Vergrößern"-Plakette zum Zoomen in einem neuen Tab. Die Plakette hängt
  unter der Bildkante und verdeckt beim Lesen keine Textzeile;
  Bilderunterschriften sind auf 700 px Zeilenlänge begrenzt, Fließtexte
  trennen silbentrennend (`hyphens: auto`). Dazu Druck-Styles für Artikel
  und Downloads sowie durchgehende Hover-/Fokus-Zustände für Karten.
* Performance-Optimierungen: alle Inhaltsbilder als WebP (die 18 Bilder der
  Startseite von 1738 KB auf 998 KB, davon lädt Lighthouse im mobilen Lauf
  447 KiB, der Rest lädt lazy unterhalb des Bildschirms), passend zur
  Anzeigegröße skaliert (Mobil: 384 CSS-px × 1,75 DPR), Hero auf 4:3
  beschnitten, weil die CSS-Box (`aspect-ratio: 4/3`, `object-fit: cover`)
  die Seiten ohnehin abschneidet, Hero-Preload im `<head>`, `imageConfig`
  liefert für jedes Bild echte `width/height`-Maße (verhindert
  Layoutverschiebungen).
  Bewusst nicht optimiert: der Hero ließe sich mit ~20 KB auf 100 bringen,
  wäre dann aber auf hochauflösenden Displays sichtbar weicher – 99 mit
  scharfem Bild ist hier der bessere Deal.
* Automatische Messwerte: Der Workflow
  [.github/workflows/metriken.yml](.github/workflows/metriken.yml) misst
  wöchentlich montags (zusätzlich manuell unter „Actions" →
  „Qualitäts-Metriken" → „Run workflow") gegen die Live-Seite und schreibt
  die Ergebnisse nach [METRIKEN.md](METRIKEN.md) zurück. Die Zieladresse
  steht in der Repository-Variable `SEITE`; ohne sie wird der
  GitHub-Pages-Prototyp gemessen. Nach dem Umzug wird sie auf
  `https://www.ghse.de/` gesetzt.
  **GL** – Google Lighthouse, Durchschnitt der vier Kategorien aus einem
  mobilen Lauf;
  **YL** – Yellow Lab Tools Gesamtscore über dessen Public API
  (Anti-Flood: max. 12 Läufe je 24 Stunden, der wöchentliche Rhythmus
  bleibt weit darunter);
  **MO** – MDN/Mozilla Observatory, gelaufen als CLI
  (`@mdn/mdn-http-observatory`), denn dessen API-Variante kennt keine
  Unterpfade und scheitert am Host `maximilianhertenstein.github.io`
  sonst mit 404 an der Seitenwurzel.
  Die Lighthouse- und Observatory-JSONs landen als Artefakt im jeweiligen
  Workflow-Lauf. Fällt ein Dienst aus (Quota, Warteschlange, Umbau), wird
  die betroffene Metrik als „n/a" mit Grund eingetragen, statt den Lauf
  abzubrechen. Vor dem Umzug fällt die Observatory-Note mittelmäßig aus,
  weil die Sicherheits-Header von GitHub Pages zentral gesetzt werden; auf
  all-inkl greifen die Header aus der erzeugten `.htaccess`.

---

## 7. Veröffentlichung auf GitHub Pages

Die Website ist auf einen Unterverzeichnis-Aufruf ausgelegt
(`https://<benutzer>.github.io/<repo>/`): alle internen Links, Bildpfade und
Datei-Downloads werden mit `relURL` bzw. `relPermalink` erzeugt und tragen
damit automatisch den richtigen Basispfad – lokal unter `/` genauso wie im
Unterverzeichnis.

Der Workflow [.github/workflows/deploy.yml](.github/workflows/deploy.yml)
baut bei jedem Push nach `main` mit Hugo **0.166.0 (extended)** und stellt
`public/` über die offiziellen Pages-Actions bereit. Er berechnet die
Zieladresse selbst: Repos, die auf `<benutzer>.github.io` enden, landen unter
der Domain-Wurzel, alle anderen unter `/<repo>/`.

Der Workflow [.github/workflows/metriken.yml](.github/workflows/metriken.yml)
misst zusätzlich wöchentlich gegen die Live-Seite und aktualisiert
[METRIKEN.md](METRIKEN.md) (Abschnitt 6); sein Commit trägt `[skip ci]`,
damit kein neuer Deploy entsteht.

### Einmalig einrichten

1. Repository anlegen (Name frei wählbar, z. B. `ghse-prototyp`).
2. Projekt committen und schieben:

   ```bash
   git init -b main
   git add .
   git commit -m "GHSE-Redesign-Prototyp"
   git remote add origin git@github.com:<benutzer>/<repo>.git
   git push -u origin main
   ```

3. Im Repository: **Settings → Pages → Build and deployment → Source:
   „GitHub Actions"** auswählen.
4. Nach dem ersten Lauf unter
   `https://<benutzer>.github.io/<repo>/` erreichbar.

**Hinweis:** `public/` liegt in der `.gitignore` – die Ausgabe entsteht immer
frisch in der Pipeline. Lokal ansehen:
`hugo && python3 -m http.server -d public 1314`.

### Umzug auf www.ghse.de

Der Umzug auf den all-inkl-Server ist vorbereitet, aber nicht ausgelöst.
**Umgestellt wird nur `www.ghse.de`.** `ghse.de` ohne www und
`ghse.de/iserv/` laufen auf IServ; DNS- und MX-Einträge der
Hauptadressen bleiben unverändert. Der Cutover ändert in KAS nur das
Webspace-Ziel für `www.ghse.de`; eine TTL-Änderung ist nicht nötig.

- **Produktionsbau:** `hugo --baseURL "https://www.ghse.de/" --minify --gc --cleanDestinationDir`
- **Apache-Regeln:** `python3 tools/umzug-htaccess.py --out public/.htaccess`
  erzeugt die HTTPS-Regel für `www.ghse.de`, 301-Weiterleitungen der alten
  ghse.de-Pfade, Sicherheits- und Cache-Kopfzeilen. Die nackte Domain
  `ghse.de` wird bewusst nicht umgeleitet; HSTS bleibt aus. Die Datei
  liegt nicht in `static/`, damit GitHub Pages sie nicht ausliefert.
- **Prüfung:** `python3 tools/umzug-pruefen.py public` prüft Domain,
  Sitemap, Canonicals, Pflichtdateien und jedes Weiterleitungsziel;
  `qa/linkcheck.py public` prüft zusätzlich alle internen Links.
- **Upload:** `.github/workflows/deploy-ghse.yml` ist ausschließlich manuell
  auslösbar, hängt am GitHub-Environment `produktion` und lädt per FTPS in
  ein eigenes Staging-Verzeichnis. Im Ziel muss die Markierungsdatei
  `.ghse-staging` liegen; die Wurzel `/` ist gesperrt. Das Webspace-Ziel
  für `www.ghse.de` wird erst nach der Abnahme in KAS auf das Verzeichnis
  umgestellt.
- **Weiterleitungen:** `umzug/weiterleitungen.csv` führt die kanonischen
  Altadressen aus `recherche/quellen/` und die übernommenen Presse-Meldungen
  auf die neuen Seiten. Die kleinschrittige Anleitung für GitHub und
  All-Inkl steht in [`umzug/ANLEITUNG.md`](umzug/ANLEITUNG.md) und als
  [`umzug/ANLEITUNG.pdf`](umzug/ANLEITUNG.pdf); die technische
  Cutover-Checkliste in [`umzug/CUTOVER.md`](umzug/CUTOVER.md).

**Spätere Inhaltsänderungen:** [Pages CMS](https://pagescms.org) speichert
ins Repository. Ein Commit auf `main` aktualisiert die GitHub-Pages-Vorschau;
die Veröffentlichung bei All-Inkl startest du separat.

---

## 8. Offene Punkte und getroffene Entscheidungen

1. **Presse-Meldungen ohne Volltext:** Solange ghse.de nur Teaser + Abbildung
   + Quellenlink liefert, bleibt die Detailseite bei diesen Feldern. Sobald
   Volltexte gepflegt werden, ist das `body`-Feld im CMS bereits angebunden.
2. **Bildfreigabe (erledigt):** Die GHSE hält die Freigaben für den
   www.ghse.de-Bestand; was dort veröffentlicht ist, ist freigegeben —
   die Einbindung von Bildern und PDFs ist damit für die Ablöse gedeckt.
3. **Kein Verweis mehr auf die Originalseite:** Alle 54 zieltragenden
   Menüeinträge (von 59 insgesamt; fünf sind reine Zwischenüberschriften)
   sind auf eigene Seiten, Anker oder die echten Dienste (WebUntis, Moodle,
   Shop, OSM, alter Nextcloud-Speicher) umgebucht; `grep -rho … ghse\.de` über
   `public/` liefert ausgeliefert nur noch `https://ghse.de/iserv/` – der
   IServ-Dienstpfad als Dienstadresse. `ghse.de` ohne www bleibt insgesamt
   bei IServ; die Website läuft unter `www.ghse.de`. Auch die Hinweisblöcke „Prototyp",
   der „Originalseite"-Link im Fuß, der Prototyp-Hinweis unter dem
   Copyright und die Quellen-URLs der zehn Pressemeldungen sind entfernt
   (die Quellenangabe selbst bleibt als Klartext im Bildtext stehen). Vier
   tote Original-Links stehen jetzt als Klartext: der Kultusportal-Deeplink,
   zwei km-bw-Deeplinks und ein Twitter-Status; `qa/extlinkcheck.py` meldet
   damit keine nachweisbar toten Ziele mehr (drei Ziele sind nur
   bot-gesperrt).
4. **Kein Analytics:** Beim Aufruf der Website wird keine Verbindung zu
   Instagram aufgebaut. Der Instagram-Bereich lädt einen statischen
   Feed-Schnappschuss von GitHub, sobald er in Sichtweite kommt; die
   Bilder sind in der Datei eingebettet.
5. **Instagram-Feed:** Ein stündlicher GitHub-Actions-Job liest das
   öffentliche Profil, erzeugt vier Karten mit eingebetteten WebP-Bildern
   und veröffentlicht sie auf dem Branch `instagram-feed`. Die Website
   baut dafür nicht neu. Fällt der Job aus, bleiben die zuletzt
   veröffentlichten Karten stehen.
6. **Bewusst nicht gebaut:** kein Taxonomie-/Blog-System, kein
   Pagination-Layout, kein SVG-Sprite-Katalog
   – die Ablöse braucht davon nichts; Erweiterungen sind über die
   Sammlungen in `.pages.yml` ohne Umbau möglich.
7. **Deployment zur Ablöse (vorbereitet):** Die Seite läuft weiter auf
   GitHub Pages. Für den Umzug gibt es den manuellen Workflow
   `.github/workflows/deploy-ghse.yml`: Er baut mit
   `--baseURL https://www.ghse.de/`, prüft den Stand und überträgt ihn per
   FTPS in ein Staging-Verzeichnis auf dem all-inkl-Server. Die
   Weiterleitungen der alten ghse.de-Pfade liegen in
   `umzug/weiterleitungen.csv` und werden als `.htaccess` erzeugt.
   Umgestellt wird nur `www.ghse.de`; `ghse.de` ohne www und
   `ghse.de/iserv/` bleiben auf IServ. Die Reihenfolge, die
   GitHub-Variablen und der Rollback stehen in
   [`umzug/ANLEITUNG.md`](umzug/ANLEITUNG.md) (PDF:
   [`umzug/ANLEITUNG.pdf`](umzug/ANLEITUNG.pdf)) und in
   [`umzug/CUTOVER.md`](umzug/CUTOVER.md).

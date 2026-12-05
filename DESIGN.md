---
name: GHSE – neun Gestaltungsvarianten
colors:
  primary: "#F6DC56"
  secondary: "#114C92"
  success: "#1A9C5A"
  warning: "#EE7330"
  danger: "#B8430F"
  surface: "#FFFFFF"
  text: "#000000"
  neutral: "#FFFFFF"
typography:
  h1:
    fontFamily: "Inter"
    fontSize: 2.1rem
  body-md:
    fontFamily: "Inter"
    fontSize: 1.0625rem
  weights: "100–900 (variabel)"
rounded:
  sm: 0
  md: 0
spacing:
  sm: 4px
  md: 8px
---

# Gestaltung

Dieselben Seiten, Inhalte und URLs gibt es in neun Varianten. Alle nutzen
dieselben Hugo-Templates; nur Farben, Schriften und Formen wechseln. Die
Auswahl ist eine reine Darstellungswahl und wird im Browser gespeichert.

## Varianten

| Variante | Kennung | Aussehen | CSS |
|---|---|---|---|
| **Neobrutalismus** | `neobrutalismus` | GHSE-Gelb/Orange/Blau, schwarze Konturen, harte Schatten, Inter | `main.css` |
| **Klar** (Standard) | `klar` | viel Weißraum, Roboto/Poppins, Blau für Text und Aktionen, Orange für Linien | `klar.css` |
| **Funktional** | `funktional` | Weiß/Schwarz, Hanken Grotesk, GHSE-Farben als Akzente, flache Kästen | `funktional.css` |
| **Modern** | `modern` | Marineblau/GHSE-Blau/Gelb/Orange, Familjen Grotesk, weiche Karten | `modern.css` |
| **Lesebuch** | `lesebuch` | graugrünes Papier, blaue Kopfleiste als Verzeichnis, Public Sans | `lesebuch.css` |
| **Wegweiser** | `design-06` | blauer GHSE-Verlauf, weiße Schilder, gelbe Zielwege, Archivo | `design-06.css` |
| **Neo Ruhig** | `neo-ruhig` | Neobrutalismus ohne Schräglage, Inter | `neo-ruhig.css` |
| **Neo Ruhig Blau** | `neo-ruhig-blau` | Neo Ruhig mit blauem Hero und weißer Schrift | `neo-ruhig-blau.css` |
| **Kompass** | `kompass` | blauer Horizont, Mineralfächen, Sora/Figtree, stehende Orientierungsspalte | `kompass.css` |

Die Varianten stehen in `config/_default/params.toml` unter `designs`. Jede
Variante bringt nur eine auf `:root[data-design="<id>"]` begrenzte CSS-Datei
mit; `neobrutalismus` steht in `main.css` und braucht keine eigene Datei.

## Grundlage

- **Farben:** Dunkelblau `#222D71`, Blau `#006AB4`, Orange `#EE7330`, Gelb
  `#F6DC56`. Das Blauspektrum zwischen den beiden Blauankern ist frei; die
  vier Originalwerte bleiben unverändert.
- **Schriften:** Inter (Neo, Neo Ruhig), Roboto/Poppins (Klar), Hanken Grotesk
  (Funktional), Familjen Grotesk (Modern), Public Sans (Lesebuch), Archivo
  (Wegweiser), Sora/Figtree (Kompass). Alle Schriften liegen lokal unter
  `assets/fonts/`; es gibt keine externen Font-Requests.
- **Form:** Die Varianten teilen Komponenten, Abstände und Hierarchie. Keine
  Variante erfindet Inhalte oder zusätzliche Ziele.
- **Barrierefreiheit:** WCAG 2.2 AA, sichtbare Fokuszustände, vollständige
  Tastaturbedienung, reduzierte Bewegung, kein horizontaler Überlauf ab
  320 px.

## Umschaltung

- `config/_default/params.toml` listet die Varianten mit `id`, `name`, `kurz`,
  optional `css` und `fonts`.
- `layouts/baseof.html` setzt `data-design` am `<html>` vor dem ersten Bild
  (localStorage `ghse-design`, sonst `params.design`). Ohne gespeicherte Wahl
  startet die Seite in `klar`.
- Der Umschalter (`layouts/_partials/stilwahl.html`) steht ab 1101 px in der
  Kopfleiste, bis 1100 px im Menü. `assets/js/design.js` schaltet um, speichert
  die Wahl und hält beide Menüs synchron.
- `?design=klar` öffnet eine Variante ohne zu speichern (QA, Teilen).

## Neues Theme

1. Eintrag in `config/_default/params.toml` unter `designs`.
2. CSS-Datei unter `assets/css/`; alle gestaltenden Regeln unter
   `:root[data-design="<id>"]` einschließen.
3. Bei eigenen Schriften ein Partial `layouts/_partials/schriften-<id>.html`
   und die Dateien unter `assets/fonts/<id>/` ablegen.
4. `qa/themes.py` und `qa/themebilder.py` prüfen die Variante im Browser.

## Schutz und Prüfung

Die bestehenden Varianten sind über Prüfsummen geschützt:

| Prüfung | Umfang |
|---|---|
| `qa/theme-guard.py` | alle Dateien unter `assets/`, `layouts/`, `content/`, `static/` |
| `qa/design6-isolation.py` | Wegweiser-Regeln |
| `qa/neo-ruhig-isolation.py` | Neo-Ruhig-Regeln |
| `qa/neo-ruhig-blau-isolation.py` | Neo-Ruhig-Blau-Regeln und Hero |
| `qa/kompass-isolation.py` | Kompass-Regeln und Token |
| `qa/themes.py` | alle Varianten im Browser |
| `qa/themebilder.py` | Referenzaufnahmen |

Nach einer bewussten Änderung wird der Stand mit
`python3 qa/theme-guard.py --neu` neu eingefroren.

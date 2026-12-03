#!/usr/bin/env bash
# Erzeugt umzug/ANLEITUNG.pdf aus umzug/ANLEITUNG.md.
# Voraussetzungen: pandoc, xelatex (TeX Live) und die Schriften Latin Modern.
set -euo pipefail

cd "$(dirname "$0")/.."

for werkzeug in pandoc xelatex; do
  if ! command -v "$werkzeug" >/dev/null 2>&1; then
    echo "Fehlt: $werkzeug"
    exit 1
  fi
done

meta="$(mktemp)"
kopf="$(mktemp)"
text="$(mktemp)"
trap 'rm -f "$meta" "$kopf" "$text"' EXIT

cat > "$meta" <<'EOF'
---
title: "Umzug nach www.ghse.de"
subtitle: "Schritt-für-Schritt-Anleitung für GitHub und All-Inkl"
author: "GHSE Emmendingen"
date: "Stand: 3. Dezember 2026"
lang: de-DE
---
EOF

cat > "$kopf" <<'EOF'
\usepackage{fancyhdr}
\usepackage{microtype}
\usepackage{xurl}
\definecolor{ghse}{HTML}{1F4D3A}
\setlength{\headheight}{14pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textcolor{ghse}{Umzug nach www.ghse.de}}
\fancyhead[R]{\small Stand: 3. Dezember 2026}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\contentsname}{Inhalt}
\AtBeginDocument{\thispagestyle{empty}}
EOF

# Der PDF-Titel kommt aus den Metadaten. Die H1 und die Stand-Zeile aus
# der Markdown-Datei würden ihn im Inhaltsverzeichnis und im Text
# wiederholen; für den Satz werden sie deshalb weggelassen.
if [ "$(sed -n '1p' umzug/ANLEITUNG.md)" != "# Umzug nach www.ghse.de: Schritt für Schritt" ] \
  || [ -n "$(sed -n '2p' umzug/ANLEITUNG.md)" ] \
  || [ "$(sed -n '3p' umzug/ANLEITUNG.md)" != "Stand: 3. Dezember 2026" ]; then
  echo "Der Kopf von umzug/ANLEITUNG.md hat sich geändert; bitte tools/umzug-pdf.sh anpassen."
  exit 1
fi
tail -n +4 umzug/ANLEITUNG.md > "$text"

pandoc "$text" \
  --metadata-file "$meta" \
  --from markdown \
  --to pdf \
  --pdf-engine=xelatex \
  --output umzug/ANLEITUNG.pdf \
  --toc \
  --toc-depth=2 \
  -V documentclass=scrartcl \
  -V classoption=titlepage=true \
  -V classoption=parskip=half \
  -V papersize=a4 \
  -V fontsize=10pt \
  -V geometry:margin=2.2cm \
  -V mainfont="Latin Modern Sans" \
  -V monofont="Latin Modern Mono" \
  -V linestretch=1.05 \
  -V colorlinks=true \
  -V linkcolor=ghse \
  -V urlcolor=ghse \
  -V toccolor=black \
  --include-in-header "$kopf"

echo "umzug/ANLEITUNG.pdf"

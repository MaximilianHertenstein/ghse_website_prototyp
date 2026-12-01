# Umzug auf www.ghse.de

- **Stand:** 1. Dezember 2026
- **Ziel:** Diese Website löst den WordPress-Bestand auf **https://www.ghse.de/** ab.
- **Hosting:** all-inkl (Apache), Upload per FTPS aus GitHub Actions.
- Der GitHub-Pages-Bau bleibt zunächst als Vorschau erhalten.

---

## 1. Was vorbereitet ist

| Baustein | Datei | Zweck |
| --- | --- | --- |
| Produktions-Workflow | `.github/workflows/deploy-ghse.yml` | Baut mit `https://www.ghse.de/`, prüft, lädt per FTPS ins Staging-Verzeichnis |
| Apache-Konfiguration | `tools/umzug-htaccess.py` | Erzeugt `.htaccess` mit HTTPS/www, 301-Weiterleitungen, Sicherheits- und Cache-Kopfzeilen |
| Weiterleitungsliste | `umzug/weiterleitungen.csv` | Alte ghse.de-Pfade → neue Pfade, mit Quellenhinweis |
| Umzugsprüfung | `tools/umzug-pruefen.py` | Prüft Domain, Sitemap, Canonicals, Pflichtdateien und alle Redirect-Ziele |
| Metrik-Umschaltung | `.github/workflows/metriken.yml` | Misst nach dem Umzug die Variable `SEITE`, sonst weiter GitHub Pages |

Die `.htaccess` liegt **nicht** in `static/`: GitHub Pages soll sie weder
ausliefern noch anwenden. Sie entsteht nur im Produktionsbau.

---

## 2. Was nur die Schule erledigen kann

1. **All-inkl-Zugang:** FTP-/FTPS-Host, Benutzer, Passwort und ein leeres
   Zielverzeichnis, z. B. `/ghse-neu/`.
2. **Domain-Verwaltung:** `www.ghse.de` und `ghse.de` auf das neue
   Verzeichnis zeigen lassen; MX-Einträge für E-Mail **nicht** anfassen.
3. **TLS:** Zertifikat für `www.ghse.de` und `ghse.de` (all-inkl KAS).
4. **Freigabe:** Der Workflow nutzt das GitHub-Environment `produktion`.
   Dort müssen Pflicht-Reviewer und das Deployment auf `main` eingestellt
   sein.

Ohne diese vier Punkte bleibt der Workflow bewusst wirkungslos.

---

## 3. GitHub einrichten

Im Repository unter **Settings → Environments → produktion**:

**Variables**

| Name | Beispiel | Bedeutung |
| --- | --- | --- |
| `FTP_HOST` | `ftp.ghse.de` | nur der Hostname, kein `ftp://` |
| `FTP_PORT` | `21` | optional; Standard 21 |
| `FTP_DIR` | `/ghse-neu/` | leeres Staging-Verzeichnis, **nicht** `/` |

**Secrets**

| Name | Bedeutung |
| --- | --- |
| `FTP_USER` | all-inkl-FTP-Benutzer |
| `FTP_PASSWORD` | all-inkl-FTP-Passwort |

Der Workflow verweigert `FTP_DIR=/`. Dadurch wird der alte WordPress-Bestand
nicht überschrieben. Nach dem Hochladen wird die Domain in KAS auf das
Staging-Verzeichnis umgestellt; weitere Uploads gehen weiter dorthin.

---

## 4. Trockenlauf lokal

```bash
rm -rf /tmp/ghse-produktion
hugo --baseURL "https://www.ghse.de/" --destination /tmp/ghse-produktion --minify --gc --cleanDestinationDir
python3 tools/umzug-htaccess.py --out /tmp/ghse-produktion/.htaccess
python3 tools/umzug-pruefen.py /tmp/ghse-produktion --base "https://www.ghse.de/"
python3 qa/linkcheck.py /tmp/ghse-produktion
```

Erwartet:

- `Produktionsbau ist umzugsfertig …`
- `Fehlschläge Ziel: 0`, `Fehlschläge Anker: 0`

Die Weiterleitungen lassen sich erst auf dem Apache-Server testen; der
Python-Preview-Server ignoriert `.htaccess`.

---

## 5. Staging und Abnahme

1. Workflow **Website zu ghse.de veröffentlichen** starten,
   `www.ghse.de` als Bestätigung eintippen.
2. Im Job-Log prüfen: Umzugsprüfung, Linkprüfung und FTPS-Upload sind grün.
3. Auf dem all-inkl-Server prüfen, dass `/.htaccess` angekommen ist
   (der Workflow macht `cls -a` auf die Datei).
4. Die Staging-Adresse in KAS öffnen (oder vorübergehend per
   Hosts-Eintrag testen):
   - Startseite, alle acht Gestaltungsvarianten, Downloads, News, TG,
     404 und Dunkelmodus.
   - `http://…` leitet auf `https://…` um.
5. Erst danach die Domain in KAS auf das Verzeichnis umstellen.

---

## 6. Cutover

1. **TTL senken:** 24–48 Stunden vorher die TTL der Web-DNS-Einträge auf
   300 Sekunden setzen.
2. **Backup:** Dateien und Datenbank des alten WordPress-Bestands sichern
   (all-inkl-Backup plus eigener Export).
3. **Staging abnehmen** (Abschnitt 5).
4. **Domain umstellen:** in KAS das Domain-Ziel auf `/ghse-neu/` setzen.
   MX-/Mail-Einträge unverändert lassen.
5. **HTTPS prüfen:** `https://www.ghse.de/`, `https://ghse.de/` und
   `http://ghse.de/` müssen auf `https://www.ghse.de/` führen.
6. **Weiterleitungen prüfen** (Stichprobe):

   ```bash
   curl -sI https://www.ghse.de/schueler/smv/ | head -n 3
   curl -sI https://www.ghse.de/schueler/beratung/ | head -n 3
   curl -sI https://www.ghse.de/presse/ | head -n 3
   curl -sI https://www.ghse.de/feed/ | head -n 3
   curl -sI https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/ | head -n 3
   ```

   Jeweils `301` und ein Ziel unter `https://www.ghse.de/`.
7. **Sitemap und robots.txt:**
   `https://www.ghse.de/sitemap.xml` und
   `https://www.ghse.de/robots.txt` öffnen; beide müssen die
   Produktionsdomain nennen.
8. **Search Console:** Property `https://www.ghse.de/` prüfen, Sitemap
   einreichen, Indexierung der Startseite und der Schularten beantragen.
9. **Metriken umstellen:** Repository-Variable `SEITE` auf
   `https://www.ghse.de/` setzen. Der nächste Lauf misst dann die echte
   Seite.
10. **GitHub Pages:** Nach ein bis zwei Wochen stabilem Betrieb den
    Prototyp unter GitHub Pages als Vorschau behalten oder deaktivieren.
    Falls er öffentlich bleibt: mindestens auf `noindex` setzen, damit
    keine doppelten Inhalte entstehen.

---

## 7. Rollback

- **Vor dem Domainwechsel:** Nichts zu tun; der alte Bestand bleibt
  unberührt.
- **Nach dem Domainwechsel:** In KAS das Domain-Ziel wieder auf das alte
  WordPress-Verzeichnis zeigen lassen. DNS-TTL bleibt niedrig.
- **Nach dem Domainwechsel, neue Dateien fehlerhaft:** Altes Verzeichnis
  wieder als Ziel setzen, Fehler im Staging korrigieren, erneut hochladen.
- Die alte Datenbank und die alten Dateien erst löschen, wenn die neue
  Seite mehrere Wochen stabil läuft und die Schule zugestimmt hat.

---

## 8. Nach dem Umzug

- [ ] `www`/`https`/`404` geprüft
- [ ] alle acht Themes geprüft
- [ ] Download-Dateien und Videos erreichbar
- [ ] Weiterleitungsstichproben und `sitemap.xml` geprüft
- [ ] Search Console eingerichtet
- [ ] `SEITE` in GitHub gesetzt
- [ ] Passwörter für FTP nach dem Umzug rotieren
- [ ] Backup des alten Bestands archiviert
- [ ] GitHub-Pages-Vorschau: behalten oder `noindex`/deaktivieren

---

## 9. Bekannte Grenzen

- Die Weiterleitungsliste deckt die kanonischen Altadressen aus
  `recherche/quellen/` und die übernommenen Presse-Meldungen ab. Nicht
  übernommene Presse-Artikel landen gesammelt unter `/news/`.
- Alte WordPress-Medien unter `/wp-content/` werden mit `410 Gone`
  beantwortet; die neuen Bilder liegen unter `/bilder/`.
- `.htaccess` gilt nur für Apache/all-inkl. GitHub Pages ignoriert sie.
- Die Domain-Umstellung, DNS-Änderungen und der FTP-Upload sind bewusst
  nicht automatisiert; der Workflow bereitet den Upload vor und wartet auf
  eine manuelle Freigabe.

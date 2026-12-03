# Umzug auf www.ghse.de

- **Stand:** 3. Dezember 2026
- **Ziel:** Diese Website löst den WordPress-Bestand unter **https://www.ghse.de/** ab.
- **Hosting:** All-Inkl, Apache mit `.htaccess`, Upload per FTPS aus GitHub Actions.
- `ghse.de` ohne `www` bleibt bei IServ. Die DNS-Einträge für `ghse.de`
  und `www.ghse.de` sowie die Mail-Einstellungen bleiben unverändert.

Die Schritt-für-Schritt-Anleitung für die Schule steht in
[ANLEITUNG.md](ANLEITUNG.md) und als [ANLEITUNG.pdf](ANLEITUNG.pdf).

## 1. Hostaufteilung

| Host | DNS | Server | Bleibt / ändert sich |
| --- | --- | --- | --- |
| `www.ghse.de` | A `85.13.130.100` | All-Inkl (`dd45130.kasserver.com`) | Webspace-Ziel wird auf `ghse-neu` geändert |
| `ghse.de` | A `93.240.138.110` | IServ | unverändert |
| `ghse.de/iserv/` | über `ghse.de` | IServ | unverändert |
| Mail `@ghse.de` | MX `10 ghse.de`, `50 offline.iserv.eu` | IServ | unverändert |

Die Nameserver von `ghse.de` liegen derzeit bei IServ (`ns1.iserv.eu`
bis `ns4.iserv.eu`). All-Inkl hostet nur den Webspace, den
`www.ghse.de` per A-Record erreicht. Der Cutover ist deshalb kein
DNS-Umzug: Geändert wird in KAS nur das Feld **Ziel** unter **Webspace**
für den Host `www.ghse.de`. Eine TTL-Änderung ist nicht nötig.

Die IPs sind eine Momentaufnahme vom 3. Dezember 2026. Am Umschalttag
prüfen:

```bash
dig +short www.ghse.de
dig +short ghse.de
dig +short MX ghse.de
```

## 2. Was vorbereitet ist

| Baustein | Datei | Zweck |
| --- | --- | --- |
| Produktions-Workflow | `.github/workflows/deploy-ghse.yml` | Baut mit `https://www.ghse.de/`, prüft, lädt per FTPS ins Staging-Verzeichnis |
| Apache-Konfiguration | `tools/umzug-htaccess.py` | Erzeugt `.htaccess` mit HTTPS für www, 301-Weiterleitungen, Sicherheits- und Cache-Kopfzeilen |
| Weiterleitungsliste | `umzug/weiterleitungen.csv` | Alte ghse.de-Pfade → neue Pfade, mit Quellenhinweis |
| Umzugsprüfung | `tools/umzug-pruefen.py` | Prüft Domain, Sitemap, Canonicals, Pflichtdateien und alle Redirect-Ziele |
| Anleitung | `umzug/ANLEITUNG.md`, `umzug/ANLEITUNG.pdf` | Klickwege für All-Inkl und GitHub |
| PDF-Erzeugung | `tools/umzug-pdf.sh` | Erzeugt das PDF aus der Markdown-Anleitung |
| Metrik-Umschaltung | `.github/workflows/metriken.yml` | Misst nach dem Umzug die Variable `SEITE`, sonst weiter GitHub Pages |

Die `.htaccess` liegt **nicht** in `static/`: GitHub Pages soll sie weder
ausliefern noch anwenden. Sie entsteht nur im Produktionsbau.

## 3. Apache-Regeln

- HTTPS-Weiterleitung nur für `www.ghse.de`. `ghse.de` ohne www wird
  nicht umgeleitet, weil dort IServ läuft.
- 301-Weiterleitungen für die exakten Altpfade aus
  `umzug/weiterleitungen.csv`.
- 301 für nicht einzeln übernommene Presse-Meldungen unter
  `/presse/…` auf `/news/`.
- 301 für alte WordPress-Taxonomien `/category`, `/tag` und `/author`
  auf `/news/`.
- 410 für alte WordPress-Systempfade unter `/wp-content`, `/wp-admin`,
  `/wp-includes`, `/wp-json` und ähnliche.
- Sicherheits- und Cache-Kopfzeilen, UTF-8, `DirectoryIndex` und
  `ErrorDocument 404 /404.html`.
- Die erzeugte `.htaccess` setzt keinen HSTS-Header.

Die Regeln lassen sich erst auf dem Apache-Server testen. Der lokale
Python-Preview-Server ignoriert `.htaccess`.

## 4. Lokaler Trockenlauf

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

Das PDF lässt sich neu erzeugen mit:

```bash
tools/umzug-pdf.sh
```

Die Prüfung kontrolliert den gebauten Stand, nicht die Apache-Antworten
und nicht das TLS-Zertifikat. Diese Punkte werden nach dem Upload und
nach dem Cutover auf dem Server geprüft.

## 5. GitHub und Upload

Im Repository unter **Settings → Environments → produktion**:

**Variables**

| Name | Wert | Bedeutung |
| --- | --- | --- |
| `FTP_HOST` | z. B. `w0123456.kasserver.com` | exakt aus KAS, nur der Hostname, kein `ftp://` |
| `FTP_PORT` | optional, Standard `21` | FTPS-Port |
| `FTP_DIR` | `.` oder `/ghse-neu/` | `.` bei auf `ghse-neu` eingeschränktem FTP-Benutzer, sonst absoluter Pfad |

**Secrets**

| Name | Bedeutung |
| --- | --- |
| `FTP_USER` | All-Inkl-FTP-Benutzer |
| `FTP_PASSWORD` | All-Inkl-FTP-Passwort |

`FTP_DIR=.` bedeutet die Wurzel des FTP-Zugangs. Ist der Benutzer auf
`ghse-neu` eingeschränkt, ist das der Staging-Ordner. Sieht der Benutzer
den ganzen Account, wird `/ghse-neu/` eingetragen. `FTP_DIR=/` ist
gesperrt. Der Workflow akzeptiert nur `.` oder einen absoluten Pfad.

Im Ziel muss die leere Markierungsdatei `.ghse-staging` liegen. Fehlt
sie, prüfe den FTP-Pfad in KAS, `FTP_DIR` und die Datei in `ghse-neu`.
Der Upload benutzt `lftp` mit `set cmd:fail-exit yes`; ein fehlgeschlagener
Befehl beendet den Job mit Fehler.

Der Workflow wird ausschließlich manuell gestartet:
**Actions → Website zu ghse.de veröffentlichen → Run workflow**, Branch
`main`, Bestätigung `www.ghse.de`. Wenn GitHub auf eine Freigabe wartet,
bestätigt die eingetragene Person den Lauf. Bis zur Umschaltung liefert
All-Inkl weiterhin WordPress aus.

### Optionale Vorschau unter `neu.ghse.de`

`neu.ghse.de` zeigt beim Stand vom 3. Dezember 2026 auf IServ. Lege für
die Vorschau in KAS eine Subdomain `neu.ghse.de` mit Ziel `ghse-neu` an.
Danach muss die DNS-Verwaltung der Schule bei IServ einen
A-Record `neu` auf die All-Inkl-IP setzen (aktuell `85.13.130.100`).
Anschließend ein Let's-Encrypt-Zertifikat beziehen. Nach der Abnahme den
A-Record und den KAS-Eintrag wieder entfernen.

Ohne diese Subdomain kannst du den Inhalt vorab auf GitHub Pages prüfen.
Die Apache-Regeln prüfst du dann direkt nach der Umschaltung.

## 6. Cutover

1. **Backup:** Dateien und Datenbank des alten WordPress-Bestands sichern
   (FTPS-Download plus phpMyAdmin-Export, zusätzlich eine Hoster-Sicherung,
   falls vorhanden).
2. **Upload:** FTPS-Schritt erfolgreich, `.htaccess` auf dem Server
   gefunden und Vorschau geprüft.
3. **Webspace-Ziel:** KAS → **Domain** → Eintrag, der `www.ghse.de`
   bedient → **Bearbeiten** → **Ziel** unter **Webspace** → `ghse-neu` →
   **Speichern**. Falls KAS einen Pfad verlangt: `/ghse-neu`.
4. Die Änderung betrifft nur die Webspace-Zuordnung bei All-Inkl.
   Die DNS- und Mail-Einstellungen sowie IServ bleiben unverändert.
5. **Sofort prüfen:**

   ```bash
   curl -sSI https://www.ghse.de/
   curl -sSI http://www.ghse.de/
   curl -sSI https://www.ghse.de/schueler/smv/
   curl -sSI https://www.ghse.de/schueler/beratung/
   curl -sSI https://www.ghse.de/presse/
   curl -sSI https://www.ghse.de/feed/
   curl -sSI https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/
   curl -sSI https://www.ghse.de/diese-seite-gibt-es-nicht/
   curl -sSI https://ghse.de/iserv/
   ```

   Erwartet:

   - `https://www.ghse.de/` → `200`
   - `http://www.ghse.de/` → `301` auf `https://www.ghse.de/`
   - `schueler/smv/` → `301` auf `/smv/`
   - `schueler/beratung/` → `301` auf `/beratungssystem/`
   - `presse/` → `301` auf `/news/`
   - `feed/` → `301` auf `/news/index.xml`
   - Alter Link zum Technischen Gymnasium → `301` auf
     `/schularten/technisches-gymnasium/`
   - `diese-seite-gibt-es-nicht/` → `404`
   - `https://ghse.de/iserv/` → `302` auf die IServ-Anmeldung, kein
     `301` auf `www.ghse.de`

6. Schlägt eine wichtige Prüfung der Website fehl, stelle das alte
   Webspace-Ziel wieder her.

## 7. Rollback

- Trage in KAS wieder das alte Webspace-Ziel ein. Den Wert hast du bei
  der [Vorbereitung](ANLEITUNG.md#1-all-inkl-vorbereiten) notiert.
- Die neuen Dateien bleiben in `ghse-neu`; Fehler beheben, erneut
  hochladen, wieder umstellen.
- Die alte Datenbank und die alten Dateien erst löschen, wenn die neue
  Seite mehrere Wochen stabil läuft und die Schule zugestimmt hat.

## 8. Nach dem Umzug

- [ ] `www`/HTTPS/404 geprüft
- [ ] alle acht Themes geprüft
- [ ] Download-Dateien und Videos erreichbar
- [ ] Weiterleitungsstichproben und `sitemap.xml` geprüft
- [ ] `https://ghse.de/iserv/` weiter erreichbar
- [ ] Search Console für `https://www.ghse.de/` eingerichtet
- [ ] `SEITE` in GitHub gesetzt
- [ ] README-Live-Link auf `https://www.ghse.de/` umgestellt
- [ ] optionale `neu.ghse.de`-Vorschau entfernt
- [ ] `FTP_PASSWORD` in GitHub angepasst, falls das Passwort geändert wurde
- [ ] Backup des alten Bestands archiviert
- [ ] GitHub-Pages-Vorschau: behalten oder deaktivieren

## 9. Bekannte Grenzen

- Die Weiterleitungsliste deckt die kanonischen Altadressen aus
  `recherche/quellen/` und die übernommenen Presse-Meldungen ab. Nicht
  übernommene Presse-Artikel landen gesammelt unter `/news/`.
- Alte WordPress-Medien unter `/wp-content/` werden mit `410 Gone`
  beantwortet; die neuen Bilder liegen unter `/bilder/`.
- `.htaccess` gilt nur für Apache/all-inkl. GitHub Pages ignoriert sie.
- GitHub überträgt die Dateien, sobald du den Upload-Workflow manuell
  startest und eine eventuell eingerichtete Freigabe erteilt ist. Das
  Webspace-Ziel änderst du in KAS.

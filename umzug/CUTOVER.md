# Umzug auf www.ghse.de

- **Stand:** 3. Dezember 2026
- **Ziel:** Diese Website löst den WordPress-Bestand unter **https://www.ghse.de/** ab.
- **Hosting:** All-Inkl, Apache mit `.htaccess`, Upload per FTPS aus GitHub Actions.
- **Nicht Teil des Umzugs:** `ghse.de` ohne www, `ghse.de/iserv/`, DNS-Einträge der Hauptadressen und Mail. Diese laufen auf IServ.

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
- Kein HSTS. `includeSubDomains` würde auch `ghse.de` (IServ) und alle
  Subdomains erfassen. Das wird erst nach einer eigenen Entscheidung
  aktiviert.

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
| `FTP_PORT` | `21` | FTPS-Port; Standard 21 |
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

Im Ziel muss die leere Markierungsdatei `.ghse-staging` liegen. Der
Workflow prüft sie vor dem Upload und bricht ab, wenn sie fehlt. Dadurch
kann er nicht versehentlich den alten WordPress-Ordner überschreiben.
Meldet der Job eine fehlende `.ghse-staging`, zeigt `FTP_DIR` auf das
falsche Verzeichnis. Bei einem vollen Account `/ghse-neu/` setzen.
Der Upload benutzt `lftp` mit `set cmd:fail-exit yes`; ein fehlgeschlagener
Befehl beendet den Job mit Fehler.

Der Workflow wird ausschließlich manuell gestartet:
**Actions → Website zu ghse.de veröffentlichen → Run workflow**, Branch
`main`, Bestätigung `www.ghse.de`. Danach die Freigabe im Environment
`produktion` erteilen. Der Upload füllt nur `ghse-neu`; die Live-Seite
bleibt zunächst der alte WordPress-Bestand.

### Optionale Vorschau unter `neu.ghse.de`

`neu.ghse.de` zeigt heute über einen Wildcard-CNAME auf IServ. Für eine
Vorschau vor dem Cutover in KAS `neu.ghse.de` mit Ziel `ghse-neu`
anlegen (je nach KAS-Version **Neue Domain** oder **Neue Subdomain**).
Danach muss die IServ- oder DNS-Verwaltung der Schule einen
A-Record `neu` auf die All-Inkl-IP setzen (aktuell `85.13.130.100`).
Anschließend ein Let's-Encrypt-Zertifikat beziehen. Nach der Abnahme den
A-Record und den KAS-Eintrag wieder entfernen.

Ohne diesen DNS-Eintrag gibt es keine Vorschau vor dem Umschalten. Dann
wird direkt nach dem KAS-Wechsel getestet und bei einem Fehler sofort
zurückgestellt.

## 6. Cutover

1. **Backup:** Dateien und Datenbank des alten WordPress-Bestands sichern
   (FTP-Download plus phpMyAdmin-Export, zusätzlich eine Hoster-Sicherung,
   falls vorhanden).
2. **Upload:** Workflow grün, `.ghse-staging` vorhanden,
   `.htaccess` auf dem Server gefunden, Vorschau abgenommen oder
   direkter Test vorbereitet.
3. **Webspace-Ziel:** KAS → **Domain** → Eintrag, der `www.ghse.de`
   bedient → **Bearbeiten** → **Ziel** unter **Webspace** → `ghse-neu` →
   **Speichern**. Falls KAS einen Pfad verlangt: `/ghse-neu`.
4. **Nicht ändern:** DNS-Einträge, MX-/Mail-Einträge, IServ und den
   Eintrag für `ghse.de` ohne www. Der Cutover ist kein DNS-Wechsel.
5. **Sofort prüfen:**

   ```bash
   curl -sI https://www.ghse.de/ | head -n 3
   curl -sI http://www.ghse.de/ | head -n 3
   curl -sI https://www.ghse.de/schueler/smv/ | head -n 3
   curl -sI https://www.ghse.de/schueler/beratung/ | head -n 3
   curl -sI https://www.ghse.de/presse/ | head -n 3
   curl -sI https://www.ghse.de/feed/ | head -n 3
   curl -sI https://ghse.de/iserv/ | head -n 3
   ```

   Erwartet:

   - `https://www.ghse.de/` → `200`
   - `http://www.ghse.de/` → `301` auf `https://www.ghse.de/`
   - `schueler/smv/` → `301` auf `/smv/`
   - `schueler/beratung/` → `301` auf `/beratungssystem/`
   - `presse/` → `301` auf `/news/`
   - `feed/` → `301` auf `/news/index.xml`
   - `https://ghse.de/iserv/` → `302` auf die IServ-Anmeldung, kein
     `301` auf `www.ghse.de`

6. **Bei einem Fehler:** sofort Rollback nach Abschnitt 7. Nicht erst
   lange auf dem live geschalteten Server debuggen.

## 7. Rollback

- **Vor dem Umschalten:** Nichts zu tun; der alte Bestand bleibt
  unberührt.
- **Nach dem Umschalten:** In KAS das Webspace-Ziel wieder auf den
  alten WordPress-Ordner aus Abschnitt 2.1 setzen.
- Der Rollback braucht keinen DNS-Wartefaktor.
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
- [ ] FTP-Passwort nach dem Umzug rotiert
- [ ] Backup des alten Bestands archiviert
- [ ] GitHub-Pages-Vorschau: behalten oder deaktivieren

## 9. Bekannte Grenzen

- Die Weiterleitungsliste deckt die kanonischen Altadressen aus
  `recherche/quellen/` und die übernommenen Presse-Meldungen ab. Nicht
  übernommene Presse-Artikel landen gesammelt unter `/news/`.
- Alte WordPress-Medien unter `/wp-content/` werden mit `410 Gone`
  beantwortet; die neuen Bilder liegen unter `/bilder/`.
- `.htaccess` gilt nur für Apache/all-inkl. GitHub Pages ignoriert sie.
- Eine Vorschau unter `neu.ghse.de` braucht einen DNS-Eintrag bei IServ.
  Ohne ihn wird direkt nach dem KAS-Wechsel getestet.
- Die KAS-Umstellung, die optionale DNS-Änderung für die Vorschau und
  der FTP-Upload sind bewusst nicht automatisiert; der Workflow bereitet
  den Upload vor und wartet auf eine manuelle Freigabe.

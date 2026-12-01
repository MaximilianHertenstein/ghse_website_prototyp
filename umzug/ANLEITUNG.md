# Umzug nach www.ghse.de: Schritt für Schritt

Stand: 1. Dezember 2026

Diese Anleitung führt durch die Einrichtung bei All-Inkl und GitHub. Die
Einrichtung ändert die Domain noch nicht. Der Cutover folgt nächste Woche
in Abschnitt D.

---

## 0. Diese Werte brauchst du

| Wert | Woher |
| --- | --- |
| FTP-Host | KAS → FTP; exakt abschreiben, zum Beispiel `w0123456.kasserver.com` |
| FTP-Benutzer | KAS → FTP |
| FTP-Passwort | beim Anlegen des FTP-Nutzers vergeben |
| FTP-Port | normalerweise `21` |
| Zielordner | von dir angelegt, zum Beispiel `ghse-neu` |

---

## A. All-Inkl vorbereiten

### A1. KAS öffnen

1. `https://kas.all-inkl.com` öffnen und anmelden.
2. **Domain** öffnen.
3. Bei `ghse.de` auf **Bearbeiten** klicken.
4. Das bisherige **Stammverzeichnis** notieren. Dort liegt der alte
   WordPress-Bestand.
5. Noch nichts ändern.

### A2. Alten Bestand sichern

1. Ein All-Inkl-Backup des alten Webspaces erstellen.
2. Zusätzlich alle alten Dateien per FTP herunterladen.
3. Falls WordPress eine Datenbank nutzt: Datenbank exportieren.
4. Das Backup sicher ablegen.

### A3. Neuen Ordner anlegen

1. Im Webspace den Ordner **`ghse-neu`** anlegen.
2. Der Ordner bleibt leer.
3. Den alten WordPress-Ordner nicht überschreiben.

### A4. FTP-Benutzer anlegen

1. KAS → **FTP** → **Neuen FTP-Nutzer anlegen**.
2. Beschreibung: `ghse-website-github`.
3. **Pfad:** `ghse-neu` auswählen. Der Benutzer sieht nur diesen Ordner.
4. Passwort: lang und zufällig. Sofort sicher speichern.
5. Speichern.
6. Host, Benutzername und Port notieren.

Der Workflow trägt später `FTP_DIR=.` ein. Der Punkt bezeichnet die Wurzel
dieses FTP-Zugangs, also `ghse-neu`. Wenn du den FTP-Benutzer auf die
Account-Wurzel legst, wäre `FTP_DIR=/ghse-neu/` richtig; das gibt dem
Benutzer aber mehr Rechte. Nimm die eingeschränkte Variante.

### A5. Vorschau-Subdomain anlegen

1. KAS → **Domain** → **Neue Domain anlegen**.
2. Subdomain `neu.ghse.de` anlegen.
3. Ziel: Ordner `ghse-neu`.
4. Speichern und warten, bis DNS und SSL bereit sind.
5. Die Vorschau läuft später unter `https://neu.ghse.de/`.

Nutze nicht die All-Inkl-Übergangsdomain mit dem Zusatz `/ghse-neu/` als
Vorschau. Die internen Links beginnen mit `/` und würden dort ins Leere
laufen.

### A6. Domain noch nicht umstellen

`ghse.de` und `www.ghse.de` zeigen weiter auf den alten WordPress-Ordner.
Ändere keine MX- oder Mail-Einträge.

---

## B. GitHub einrichten

### B1. Aktuellen Stand pushen

1. Den aktuellen Stand auf `main` pushen.
2. Warten, bis **Actions → Website deployen** grün ist.
3. Dieser Lauf aktualisiert nur die GitHub-Pages-Vorschau, nicht
   `www.ghse.de`.

### B2. Environment anlegen

1. Repository → **Settings** → **Environments**.
2. **New environment**.
3. Name: **`produktion`**.
4. **Configure environment**.

### B3. Schutz einstellen

1. **Required reviewers** aktivieren.
2. Die freigebende Person eintragen.
3. **Deployment branches and tags** → **Selected branches**.
4. Branch **`main`** erlauben.
5. Speichern.

### B4. Variablen eintragen

Im Environment `produktion` → **Environment variables** → **Add variable**:

| Name | Wert |
| --- | --- |
| `FTP_HOST` | exakter Host aus KAS, zum Beispiel `w0123456.kasserver.com` |
| `FTP_PORT` | `21` |
| `FTP_DIR` | `.` |

`FTP_DIR=.` gilt bei FTP-Benutzer-Pfad `ghse-neu`. Keine
Anführungszeichen, kein `ftp://`, keine Leerzeichen.

### B5. Secrets eintragen

Im Environment `produktion` → **Environment secrets** → **Add secret**:

| Name | Wert |
| --- | --- |
| `FTP_USER` | FTP-Benutzername aus KAS |
| `FTP_PASSWORD` | FTP-Passwort aus KAS |

Die Namen müssen exakt so geschrieben werden.

### B6. Upload starten

1. GitHub → **Actions**.
2. Links **Website zu ghse.de veröffentlichen** auswählen.
3. **Run workflow**.
4. Branch: **main**.
5. Bestätigung: **`www.ghse.de`** eintippen.
6. **Run workflow**.
7. Falls eine Freigabe verlangt wird: **Review deployments** →
   `produktion` → **Approve and deploy**.

### B7. Log prüfen

Im Job müssen grün sein:

- Produktionsbau
- Apache-Konfiguration
- Umzugsprüfung
- Interne Linkprüfung
- FTPS-Upload
- `cls -a` findet die `.htaccess`

Wenn ein Schritt rot ist, stelle die Domain nicht um. Behebe zuerst den
Fehler.

### B8. Vorschau prüfen

Öffne `https://neu.ghse.de/` und prüfe:

- Startseite
- alle acht Gestaltungsvarianten
- Downloads
- News
- TG-Detailseite
- 404
- Dunkelmodus
- Bilder, Schriften, PDFs und Videos
- Smartphone-Ansicht

Erst wenn das passt, geht es nächste Woche weiter.

---

## C. Nächste Woche: Cutover

### C1. 24 bis 48 Stunden vorher

1. Die TTL der Web-DNS-Einträge auf **300 Sekunden** setzen.
2. Noch ein Backup des alten Bestands erstellen.
3. Die Staging-Vorschau ein letztes Mal prüfen.

### C2. Domain in KAS umstellen

1. KAS → **Domain**.
2. Bei `ghse.de` → **Bearbeiten**.
3. **Ziel / Webspace:** Ordner `ghse-neu` auswählen.
4. Speichern.
5. Dasselbe bei `www.ghse.de`.
6. MX- und Mail-Einträge unverändert lassen.

Liegt die Domain bei einem anderen Anbieter, müssen dort die Nameserver
oder A/AAAA-Einträge auf All-Inkl zeigen. Kläre das vor dem Cutover mit
All-Inkl und prüfe vorher, wo die MX-Einträge liegen.

### C3. SSL prüfen

1. KAS → **SSL**.
2. Zertifikat für `ghse.de` und `www.ghse.de` prüfen oder ausstellen.
3. Warten, bis HTTPS aktiv ist.

### C4. Sofort testen

Diese Adressen müssen funktionieren:

- `https://www.ghse.de/`
- `https://ghse.de/` → Weiterleitung auf `https://www.ghse.de/`
- `http://ghse.de/` → Weiterleitung auf `https://www.ghse.de/`
- `https://www.ghse.de/schularten/technisches-gymnasium/`
- `https://www.ghse.de/downloads/`
- `https://www.ghse.de/news/`
- eine nicht existierende Adresse → 404

Weiterleitungen stichprobenartig:

```bash
curl -sI https://www.ghse.de/schueler/smv/ | head -n 3
curl -sI https://www.ghse.de/schueler/beratung/ | head -n 3
curl -sI https://www.ghse.de/presse/ | head -n 3
curl -sI https://www.ghse.de/feed/ | head -n 3
curl -sI https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/ | head -n 3
```

Jede Antwort muss `301` und ein Ziel unter `https://www.ghse.de/` zeigen.

### C5. Sitemap und robots.txt

Öffne:

- `https://www.ghse.de/sitemap.xml`
- `https://www.ghse.de/robots.txt`

Beide müssen `https://www.ghse.de/` nennen.

### C6. Search Console

1. Property `https://www.ghse.de/` anlegen oder prüfen.
2. Sitemap `https://www.ghse.de/sitemap.xml` einreichen.
3. Indexierung der Startseite und wichtiger Schularten beantragen.

### C7. Metriken umstellen

1. GitHub → **Settings → Secrets and variables → Actions → Variables**.
2. Neue Repository-Variable anlegen:
   - Name: `SEITE`
   - Wert: `https://www.ghse.de/`
3. Workflow **Qualitäts-Metriken** manuell starten und prüfen.

### C8. Alten Bestand aufräumen

1. Den alten WordPress-Bestand und die Backups zwei bis vier Wochen
   behalten.
2. Danach die GitHub-Pages-Vorschau deaktivieren oder auf `noindex`
   setzen.
3. Die alten Dateien und die Datenbank erst löschen, wenn der Rollback
   nicht mehr nötig ist.

---

## D. Rollback

1. KAS → **Domain**.
2. Bei `ghse.de` und `www.ghse.de` wieder das alte Stammverzeichnis
   eintragen.
3. Speichern.
4. Die Seite testen.
5. Die DNS-TTL niedrig halten, bis der Fehler behoben ist.

Die alten Dateien und die Datenbank dürfen dafür noch nicht gelöscht sein.

---

## E. Diese Fehler vermeiden

- Trage nicht `FTP_DIR=/` ein.
- Lade nicht in den alten WordPress-Ordner.
- Ändere keine MX- oder Mail-Einträge.
- Stelle die Domain nicht um, bevor die Staging-Vorschau geprüft ist.
- Setze `SEITE` nicht vor dem Cutover.
- Nutze nicht die Übergangsdomain mit `/ghse-neu/` als Vorschau.
- Schalte FTPS nicht ab, wenn der Upload scheitert. Prüfe Host, Port und
  Passwort.

Die technische Fassung mit Dateien, Prüfbefehlen und Hintergründen steht in
[CUTOVER.md](CUTOVER.md).

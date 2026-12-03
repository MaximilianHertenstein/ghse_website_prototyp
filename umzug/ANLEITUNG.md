# Umzug nach www.ghse.de: Schritt für Schritt

Stand: 3. Dezember 2026

Diese Anleitung stellt die Website aus diesem Repository unter
**https://www.ghse.de/** online. Die Adresse bleibt `www.ghse.de`.

**Nur `www.ghse.de` wird umgestellt.** `ghse.de` ohne www,
`ghse.de/iserv/`, die DNS-Einträge der Hauptadressen und Mail bleiben
unverändert. Es gibt keinen DNS-Wechsel für `www.ghse.de` und `ghse.de`;
eine TTL-Änderung ist nicht nötig.

## 0. Die Adressen und ihre Server

| Adresse | Heute | Nach dem Umzug |
| --- | --- | --- |
| `https://www.ghse.de/` | All-Inkl, alter WordPress-Ordner | All-Inkl, Ordner `ghse-neu` |
| `https://ghse.de/` | IServ | unverändert |
| `https://ghse.de/iserv/` | IServ-Anmeldung | unverändert |
| Mail `@ghse.de` | IServ (MX) | unverändert |

`www.ghse.de` zeigt bereits per DNS auf All-Inkl. Umgestellt wird deshalb
nur das Feld **Ziel** unter **Webspace** im KAS. `ghse.de` ohne www zeigt
per DNS auf IServ und bleibt dort. Die Nameserver von `ghse.de` liegen
derzeit bei IServ. Diese Anleitung ändert keine DNS- oder MX-Einträge
für `ghse.de` und `www.ghse.de`.

## 1. Was du brauchst

| Wert | Woher |
| --- | --- |
| KAS-Zugang | `https://kas.all-inkl.com` |
| FTP-Host | KAS → FTP, exakt abschreiben |
| FTP-Benutzer | KAS → FTP |
| FTP-Passwort | beim Anlegen des FTP-Nutzers vergeben |
| FTP-Port | `21` |
| Zielordner | `ghse-neu` im Webspace |
| GitHub-Adminrechte | für Environment, Variablen und Secrets |

## 2. All-Inkl vorbereiten

### 2.1 Alten Stand notieren

1. In KAS **Domain** öffnen.
2. Den Domain-Eintrag öffnen, der `www.ghse.de` bedient (meist
   `ghse.de`), über **Bearbeiten**.
3. Das bisherige **Ziel** unter **Webspace** notieren. Das ist der alte
   WordPress-Ordner. Du brauchst den Wert für den Rollback.
4. Noch nichts ändern.

### 2.2 Alten Bestand sichern

1. Den alten WordPress-Ordner komplett per FTP oder FileZilla auf den
   Rechner laden.
2. In KAS **Datenbanken** öffnen, bei der WordPress-Datenbank
   **phpMyAdmin** wählen, dann **Exportieren → Schnell → OK**. Die
   SQL-Datei speichern.
3. Prüfe im KAS, ob zusätzlich eine Sicherung des Hosters vorhanden ist.
   Lade sie herunter, wenn möglich.
4. Lege die Sicherung außerhalb des Servers ab.
5. Nichts löschen.

### 2.3 Eigenen Ordner `ghse-neu` anlegen

1. In KAS **WebFTP** öffnen oder FileZilla mit dem normalen FTP-Zugang
   verbinden.
2. Im Webspace-Stamm den Ordner `ghse-neu` anlegen. Er muss ein eigener
   Ordner sein, nicht der alte WordPress-Ordner.
3. Den Ordner öffnen. Er darf keine alten Website-Dateien enthalten.
4. Eine leere Datei `.ghse-staging` anlegen:
   - WebFTP: **Neue Datei** wählen, Name `.ghse-staging`, leer speichern.
   - FileZilla: Rechtsklick → **Neue Datei** → `.ghse-staging`.
   - Falls WebFTP den Punkt am Anfang nicht akzeptiert, nimm FileZilla.
5. Die Datei ist der Marker für den GitHub-Workflow. Er lädt nur hoch,
   wenn dieser Marker im Ziel liegt. So kann er nicht versehentlich den
   alten WordPress-Ordner überschreiben.
6. Die Datei nicht löschen, solange der Workflow genutzt wird.

### 2.4 FTP-Benutzer für GitHub anlegen

1. In KAS **FTP** öffnen und **Neuen FTP-Nutzer anlegen** wählen.
2. Beschreibung: `ghse-website-github`.
3. Pfad: `ghse-neu` auswählen. Der Benutzer sieht nur diesen Ordner.
4. Passwort: lang und zufällig. Sofort sicher speichern.
5. Speichern.
6. Host, Benutzername und Port notieren.
7. Zugang einmal mit FileZilla testen:
   - Host aus KAS, Port `21`
   - Verschlüsselung **Explizites FTP über TLS**
   - Benutzer und Passwort aus KAS
   - Du musst die Datei `.ghse-staging` sehen. Wenn nicht, versteckte
     Dateien einblenden und bei einem vollen Account in `ghse-neu`
     wechseln.
8. Falls KAS keinen eingeschränkten Pfad anbietet: Benutzer auf der
   Account-Wurzel lassen und später `FTP_DIR=/ghse-neu/` eintragen. Der
   Marker schützt trotzdem vor dem falschen Ziel.

### 2.5 Optionale Vorschau unter `neu.ghse.de`

Eine Vorschau vor dem Umschalten braucht einen DNS-Eintrag bei IServ.
`neu.ghse.de` zeigt heute über einen Wildcard-CNAME auf IServ. All-Inkl
kann diesen Eintrag nicht selbst anlegen.

1. In KAS **Domain → Neue Domain anlegen** wählen (je nach KAS-Version
   **Neue Subdomain**).
2. `neu.ghse.de` ohne www eintragen, Ziel `ghse-neu`.
3. Bei IServ einen A-Record `neu` auf die IP setzen, auf die
   `www.ghse.de` heute zeigt (aktuell `85.13.130.100`). Das macht die
   IServ- oder DNS-Verwaltung der Schule.
4. Warten, bis `dig +short neu.ghse.de` diese IP zeigt.
5. In KAS bei `neu.ghse.de` unter **SSL-Schutz** ein Let's-Encrypt-
   Zertifikat beziehen.
6. `https://neu.ghse.de/` öffnen.

Nach der Abnahme den A-Record und den KAS-Eintrag wieder entfernen.

Wenn die Schule den DNS-Eintrag nicht anlegen will: diesen Abschnitt
überspringen und nach dem Umschalten in Abschnitt 4.3 sofort testen. Der
Rollback ist ein KAS-Klick.

Nutze nicht die All-Inkl-Übergangsdomain mit dem Zusatz `/ghse-neu/` als
Vorschau. Die internen Links beginnen mit `/` und würden dort ins Leere
laufen.

## 3. GitHub einrichten

### 3.1 Stand auf `main` bringen

1. Den aktuellen Stand auf `main` pushen.
2. Warten, bis **Actions → Website deployen** grün ist.
3. Dieser Lauf aktualisiert nur die GitHub-Pages-Vorschau, nicht
   `www.ghse.de`.

### 3.2 Environment `produktion` anlegen

1. Repository → **Settings** → **Environments**.
2. **New environment**.
3. Name: **`produktion`**.
4. **Configure environment**.
5. Unter **Required reviewers** die freigebende Person eintragen und
   **Save protection rules** wählen.
6. Unter **Deployment branches and tags** → **Selected branches and
   tags** → **Add deployment branch or tag rule** → **Branch** →
   `main` → **Add rule**.
7. Im Environment **Environment variables** öffnen und die drei
   Variablen anlegen:

   | Name | Wert |
   | --- | --- |
   | `FTP_HOST` | exakt aus KAS, z. B. `w0123456.kasserver.com` |
   | `FTP_PORT` | `21` |
   | `FTP_DIR` | `.` oder `/ghse-neu/` |

8. Im selben Environment **Environment secrets** öffnen und die zwei
   Secrets anlegen:

   | Name | Wert |
   | --- | --- |
   | `FTP_USER` | FTP-Benutzername aus KAS |
   | `FTP_PASSWORD` | FTP-Passwort aus KAS |

`FTP_DIR=.` bedeutet: Wurzel des FTP-Zugangs. Ist der Benutzer auf
`ghse-neu` eingeschränkt, ist das der Staging-Ordner. Sieht der Benutzer
den ganzen Account, trage `/ghse-neu/` ein. `FTP_DIR=/` ist gesperrt.

Der Workflow prüft vor dem Upload, ob `.ghse-staging` im Ziel liegt.
Fehlt die Datei, bricht er ab. Namen exakt schreiben, Werte ohne
Anführungszeichen und ohne `ftp://`.

### 3.3 Upload starten

1. GitHub → **Actions**.
2. Links **Website zu ghse.de veröffentlichen** auswählen.
3. **Run workflow**.
4. Branch: **`main`**.
5. Bestätigung: **`www.ghse.de`** eintippen.
6. **Run workflow**.
7. Falls eine Freigabe verlangt wird: **Review deployments** →
   `produktion` → **Approve and deploy**.

Im Job müssen grün sein:

- Produktionsbau für www.ghse.de
- Apache-Konfiguration erzeugen
- Umzug prüfen
- Interne Links prüfen
- Per FTPS auf den all-inkl-Server übertragen
- `cls -a` findet die `.htaccess`

Wenn ein Schritt rot ist, stelle die Domain nicht um. Behebe zuerst den
Fehler. Der Upload füllt nur `ghse-neu`; `www.ghse.de` zeigt weiter auf
den alten WordPress-Ordner.

Wenn der Upload mit einer fehlenden `.ghse-staging` abbricht: Der
FTP-Pfad zeigt nicht auf `ghse-neu`. Prüfe den Pfad des FTP-Benutzers
und setze `FTP_DIR` passend (`.` oder `/ghse-neu/`).

### 3.4 Vorschau abnehmen

Falls `neu.ghse.de` eingerichtet ist, `https://neu.ghse.de/` öffnen und
prüfen:

- Startseite
- alle acht Gestaltungsvarianten über den Umschalter
- Downloads
- News
- TG-Detailseite
- 404-Seite, z. B. `https://neu.ghse.de/diese-seite-gibt-es-nicht/`
- Dunkelmodus
- Smartphone-Ansicht
- Bilder, Schriften, PDFs und Videos
- `https://neu.ghse.de/schueler/smv/` leitet mit 301 auf `/smv/` um

Die Canonical-Adressen zeigen schon auf `https://www.ghse.de/`. Das ist
richtig. Für die Vorschau reicht `https://neu.ghse.de/`; die spätere
HTTPS-Regel in der `.htaccess` gilt nur für `www.ghse.de`.

Wenn keine Vorschau eingerichtet ist: diesen Abschnitt überspringen und
nach dem Umschalten in Abschnitt 4.3 sofort testen.

## 4. Cutover

### 4.1 Letzte Vorbereitung

1. Die Schule informieren: ab jetzt keine Änderungen mehr im alten
   WordPress.
2. Prüfen, dass die Sicherung aus Abschnitt 2.2 außerhalb des Servers
   liegt.
3. Prüfen, dass der Upload-Workflow grün ist und `.htaccess` gefunden
   wurde.
4. Die Vorschau abnehmen oder den direkten Test nach dem Umschalten
   vorbereiten.
5. Das alte Webspace-Ziel aus Abschnitt 2.1 bereithalten.

Es gibt keinen DNS-Wechsel für `www.ghse.de` und `ghse.de`.
`www.ghse.de` zeigt bereits auf All-Inkl. Eine TTL-Änderung ist nicht
nötig.

### 4.2 Ziel für `www.ghse.de` umstellen

1. KAS → **Domain**.
2. Den Domain-Eintrag öffnen, der `www.ghse.de` bedient (meist
   `ghse.de`), über **Bearbeiten**. Falls `www.ghse.de` einen eigenen
   Eintrag hat, nimm diesen.
3. **Ziel** unter **Webspace**: Ordner `ghse-neu` auswählen. Falls KAS
   einen Pfad verlangt: `/ghse-neu`.
4. **Speichern**.
5. Nicht ändern: DNS-Einträge, MX- oder Mail-Einträge, den IServ-Eintrag
   für `ghse.de` ohne www.
6. Die Änderung wirkt in der Regel sofort, nicht erst nach einer
   DNS-TTL.

Falls KAS nur einen gemeinsamen Eintrag für `ghse.de` und `www.ghse.de`
hat: Ändere dort das Webspace-Ziel. `ghse.de` bleibt trotzdem bei IServ,
weil sein DNS-Eintrag auf IServ zeigt. Ändere keine DNS-Einträge.

### 4.3 Sofort testen

Öffne `https://www.ghse.de/` in einem privaten Fenster und lade die Seite
neu.

- Startseite, alle acht Gestaltungsvarianten, Downloads, News,
  TG-Detailseite, 404-Seite, Dunkelmodus und Smartphone-Ansicht
- Bilder, Schriften, PDFs und Videos
- `http://www.ghse.de/` leitet auf `https://www.ghse.de/` um
- `https://www.ghse.de/schueler/smv/` leitet mit 301 auf `/smv/` um
- `https://www.ghse.de/schueler/beratung/` leitet mit 301 auf
  `/beratungssystem/` um
- `https://www.ghse.de/presse/` leitet mit 301 auf `/news/` um
- `https://www.ghse.de/feed/` leitet mit 301 auf `/news/index.xml` um
- `https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/`
  leitet mit 301 auf `/schularten/technisches-gymnasium/` um
- `https://ghse.de/iserv/` zeigt weiter die IServ-Anmeldung. Eine
  Weiterleitung zur Anmeldung ist normal.
- `https://ghse.de/` bleibt IServ und zeigt nicht die neue Website.

Wenn eine Prüfung fehlschlägt: sofort Rollback nach Abschnitt 5, dann
den Fehler suchen. Lass die Seite nicht mit einem bekannten Fehler
online.

### 4.4 Nach dem Umschalten

1. **HTTPS prüfen:** `https://www.ghse.de/` muss ein gültiges Zertifikat
   für `www.ghse.de` zeigen. Falls nicht: KAS → Domain →
   `www.ghse.de` → **SSL-Schutz** → Let's Encrypt beziehen.
2. **Sitemap und robots.txt:** <https://www.ghse.de/sitemap.xml> und
   <https://www.ghse.de/robots.txt> öffnen. Beide müssen
   <https://www.ghse.de/> nennen.
3. **Search Console:** Property `https://www.ghse.de/` prüfen und
   `https://www.ghse.de/sitemap.xml` einreichen. `https://ghse.de/`
   nicht einreichen, das ist IServ.
4. **Metriken:** GitHub → Settings → Secrets and variables → Actions →
   Variables → `SEITE` auf `https://www.ghse.de/` setzen. Danach
   **Qualitäts-Metriken** manuell starten.
5. **Vorschau aufräumen:** Falls `neu.ghse.de` genutzt wurde, den
   A-Record bei IServ und den Eintrag in KAS entfernen.
6. **Alten Bestand behalten:** WordPress-Dateien, Datenbank und
   Sicherungen zwei bis vier Wochen aufbewahren.
7. **GitHub Pages:** Nach der Abnahme entscheiden, ob die Vorschau
   bleibt. Wenn nicht, den Workflow **Website deployen** deaktivieren
   und die Pages-Seite in **Settings → Pages** stilllegen. Das ist der
   einfachste Weg gegen doppelte Inhalte.
8. **FTP-Passwort wechseln:** KAS → FTP → Benutzer → Passwort ändern.
   Danach das Secret `FTP_PASSWORD` in GitHub aktualisieren.
9. **Alten Bestand löschen:** erst nach mehreren Wochen stabilem
   Betrieb und mit Zustimmung der Schule.

## 5. Rollback

1. KAS → **Domain**.
2. Denselben Domain-Eintrag über **Bearbeiten** öffnen.
3. **Ziel** unter **Webspace** wieder auf den alten WordPress-Ordner
   aus Abschnitt 2.1 setzen.
4. **Speichern**.
5. `https://www.ghse.de/` in einem privaten Fenster prüfen. Die alte
   Seite muss wieder erscheinen.

Der Rollback braucht keinen DNS-Wartefaktor. IServ, DNS und Mail bleiben
unverändert. Die neuen Dateien bleiben in `ghse-neu`; du kannst den
Fehler beheben, erneut hochladen und wieder umstellen.

## 6. Diese Fehler vermeiden

- `FTP_DIR=/` eintragen.
- In den alten WordPress-Ordner hochladen.
- Die Datei `.ghse-staging` löschen.
- DNS-Einträge für `ghse.de` oder `www.ghse.de` ändern.
- MX- oder Mail-Einträge ändern.
- Den IServ-Eintrag für `ghse.de` ohne www umstellen.
- Die Domain umstellen, bevor der Upload grün ist.
- `SEITE` vor dem Cutover setzen.
- FTPS abschalten, wenn der Upload klemmt. Prüfe Host, Port, Benutzer
  und Passwort.
- Die Übergangsdomain mit `/ghse-neu/` als Vorschau nutzen.
- Alte Dateien oder Sicherungen zu früh löschen.

## 7. Kurzcheckliste für den Umschalttag

- [ ] Sicherung von Dateien und Datenbank liegt außerhalb des Servers.
- [ ] `.ghse-staging` liegt in `ghse-neu`.
- [ ] Upload-Workflow ist grün; `.htaccess` wurde gefunden.
- [ ] Vorschau getestet oder direkter Test vorbereitet.
- [ ] Altes Webspace-Ziel notiert.
- [ ] Nur das Webspace-Ziel für `www.ghse.de` geändert.
- [ ] `https://www.ghse.de/` zeigt die neue Seite.
- [ ] `http://www.ghse.de/` leitet auf HTTPS um.
- [ ] Alte Pfade leiten mit 301 um.
- [ ] 404-Seite funktioniert.
- [ ] `https://ghse.de/iserv/` funktioniert weiter.
- [ ] Sitemap und robots.txt nennen `www.ghse.de`.
- [ ] Search Console informiert.
- [ ] `SEITE` in GitHub gesetzt.
- [ ] Rollback-Ziel bekannt.

Die technische Fassung mit Prüfbefehlen und Hintergründen steht in
`umzug/CUTOVER.md`. Diese Anleitung wird aus `umzug/ANLEITUNG.md` mit
`tools/umzug-pdf.sh` erzeugt.

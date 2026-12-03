# Neue Website für www.ghse.de

Stand: 3. Dezember 2026

Die Hugo-Website aus diesem Repository ersetzt WordPress unter
**[www.ghse.de](https://www.ghse.de/)**. Die Adresse zeigt bereits auf
All-Inkl und bleibt gleich. Am Umschalttag änderst du im KAS, der
technischen Verwaltung von All-Inkl, nur das **Webspace-Ziel** der Website.

`ghse.de` ohne `www` bleibt bei IServ. Die IServ-Anmeldung, die
bestehenden DNS-Einträge für `ghse.de` und `www.ghse.de` und die
Mail-Einstellungen bleiben unverändert.

## 1. All-Inkl vorbereiten

### Altes Webspace-Ziel und Backup

1. Melde dich im [KAS](https://kas.all-inkl.com/) an und öffne **Domain**.
2. Klicke beim Eintrag für `www.ghse.de` auf **Bearbeiten**. Wenn `www`
   keinen eigenen Eintrag hat, kann der zuständige KAS-Eintrag `ghse.de`
   heißen. Prüfe, ob sein Webspace-Ziel auf den WordPress-Ordner zeigt.
3. Notiere den Namen des Eintrags und den bisherigen Wert im Feld
   **Ziel** unter **Webspace**. Diesen Wert brauchst du, falls du zu
   WordPress zurückwechselst. Lass ihn bis zur Umschaltung stehen.
4. Lade den vollständigen WordPress-Ordner per FTPS herunter, auch
   versteckte Dateien wie `.htaccess`.
5. Öffne in KAS **Datenbanken**. Starte bei der WordPress-Datenbank
   **phpMyAdmin** und wähle **Exportieren → Schnell → OK**. Bewahre die
   SQL-Datei und die Dateisicherung außerhalb des Webspaces auf.
   Lass Dateien und Datenbank auf dem Server liegen.

### Neuer Ordner und FTP-Zugang

1. Lege in **WebFTP** oder FileZilla im Webspace-Stamm einen leeren
   Ordner `ghse-neu` an.
2. Lege darin über **Neue Datei** eine leere Datei namens
   `.ghse-staging` an. Wenn WebFTP den führenden Punkt nicht zulässt,
   lege die Datei in FileZilla an. Der Workflow sucht sie vor jedem
   Upload im Zielordner.
3. Wähle in KAS **FTP → Neuen FTP-Nutzer anlegen**. Trage als
   **Beschreibung** `ghse-website-github` ein, wähle als **Pfad**
   `ghse-neu` und vergib ein eigenes, zufälliges Passwort. Speichere
   den Zugang.
4. Teste den neuen Zugang in FileZilla mit dem FTP-Host aus KAS, Port
   `21` und **explizitem FTP über TLS**. Beim Anmelden solltest du
   direkt im Ordner mit `.ghse-staging` landen. Blende bei Bedarf
   versteckte Dateien ein.

### Vorschau bei All-Inkl (optional)

Unter `neu.ghse.de` kannst du die neue Website vorab bei All-Inkl prüfen.
Ohne diese Subdomain nutzt du vorab die GitHub-Pages-Vorschau. Die
Apache-Regeln prüfst du dann nach der Umschaltung.

1. Lege in KAS unter **Subdomain** den Eintrag `neu.ghse.de` mit dem
   Webspace-Ziel `ghse-neu` an. Die Links beginnen mit `/`, deshalb braucht
   die Vorschau eine eigene Adresse ohne `/ghse-neu/` am Ende.
2. Bitte die Schul-IT um einen eigenen A-Eintrag `neu` bei IServ, der
   auf dieselbe All-Inkl-IP wie `www.ghse.de` zeigt. Der Eintrag gilt
   nur für die Vorschau.
3. Sobald die Adresse auf All-Inkl zeigt, richte im KAS unter
   **SSL-Schutz** ein Zertifikat für `neu.ghse.de` ein.

## 2. GitHub einrichten

1. Pushe den vorgesehenen Stand auf `main`. Warte, bis unter
   **Actions → Website deployen** die GitHub-Pages-Vorschau erfolgreich
   gebaut wurde. Den Upload zu All-Inkl startest du in Abschnitt 3.
2. Öffne mit Adminrechten **Settings → Environments → produktion**.
   Wenn der Eintrag fehlt, wähle **New environment**, gib `produktion`
   ein und klicke auf **Configure environment**.
3. Wähle **Deployment branches and tags → Selected branches and tags**.
   Füge über **Add deployment branch or tag rule** den Branch `main`
   hinzu. Wenn die Schule eine Freigabe in GitHub verlangt, trage unter
   **Required reviewers** die zuständige Person ein und speichere die
   Schutzregel. GitHub zeigt die Option je nach Tarif und Repository an.
4. Lege unter **Environment variables → Add variable** diese Werte an:

   | Name | Wert |
   | ----------- | ---------------------------------------- |
   | `FTP_HOST` | Hostname aus KAS ohne `ftp://`, z. B. `w0123456.kasserver.com` |
   | `FTP_PORT` | optional, Standard `21` |
   | `FTP_DIR` | `.` (ein Punkt), wenn der FTP-Zugang auf `ghse-neu` beschränkt ist |

5. Lege unter **Environment secrets → Add secret** die Zugangsdaten an:

   | Name | Wert |
   | --- | --- |
   | `FTP_USER` | FTP-Benutzername aus KAS |
   | `FTP_PASSWORD` | Passwort, das du für diesen Zugang vergeben hast |

Wenn du einen FTP-Zugang mit Zugriff auf den ganzen Webspace nutzt,
setze `FTP_DIR` auf `/ghse-neu/`. Die Webspace-Wurzel `/` ist gesperrt.

## 3. Hochladen und prüfen

1. Öffne **Actions → Website zu ghse.de veröffentlichen** und klicke auf
   **Run workflow**.
2. Wähle `main`, tippe zur Bestätigung `www.ghse.de` ein und klicke
   erneut auf **Run workflow**.
3. Wenn GitHub auf eine Freigabe wartet, wählt die eingetragene Person
   **Review deployments → produktion → Approve and deploy**.
4. Öffne das Job-Log. Der Produktionsbau, die Linkprüfung und der
   Schritt **Per FTPS auf den all-inkl-Server übertragen** müssen
   erfolgreich sein. Am Ende des Upload-Schritts muss `.htaccess`
   in der Ausgabe stehen.

Wenn der Upload fehlschlägt, lass das alte Webspace-Ziel stehen. Fehlt
`.ghse-staging`, prüfe den FTP-Pfad in KAS, den Wert von `FTP_DIR` und
ob die Datei in `ghse-neu` liegt.

### Vorschau im Browser prüfen

Öffne [neu.ghse.de](https://neu.ghse.de/), falls eingerichtet, sonst die
[GitHub-Pages-Vorschau](https://maximilianhertenstein.github.io/ghse_website_prototyp/).
Prüfe am Rechner und am Smartphone die Startseite, News, Downloads und
die Seite des Technischen Gymnasiums. Öffne ein PDF, starte ein Video
und prüfe Bilder und Schriften. Teste die acht Gestaltungsvarianten
und den Dunkelmodus.

Falls `neu.ghse.de` eingerichtet ist, teste dort auch `/schueler/smv/`
(Weiterleitung auf `/smv/`) und eine nicht vorhandene Adresse.

## 4. `www.ghse.de` umschalten

### Vor dem Speichern

- [ ] Die Schule hat den Stand freigegeben und ändert den alten
  WordPress-Auftritt ab jetzt nicht mehr.
- [ ] Die Sicherung ist aktuell. Den KAS-Eintrag und das alte Ziel hast
  du notiert.
- [ ] Der FTPS-Schritt war erfolgreich, `.htaccess` ist im Ziel und du
  hast die Vorschau geprüft.
- [ ] `https://www.ghse.de/` ist mit gültigem Zertifikat erreichbar.
  Kläre Zertifikatsprobleme vor der Umschaltung im KAS unter
  **SSL-Schutz**.

Öffne im KAS unter **Domain** den in Abschnitt 1 notierten Eintrag.
Wähle bei **Ziel** unter **Webspace** den Ordner `ghse-neu` (als Pfad:
`/ghse-neu`) und klicke auf **Speichern**.

### Gleich danach testen

Öffne [www.ghse.de](https://www.ghse.de/) in einem privaten Browserfenster.
Prüfe, ob die neue Startseite erscheint. Wiederhole die Browserprüfungen
aus Abschnitt 3 unter `www.ghse.de` und rufe auch diese Adressen auf:

| Adresse | Erwartetes Ergebnis |
| ----------------------------- | ------------------------------------------- |
| <http://www.ghse.de/> | Leitet auf `https://www.ghse.de/` weiter. |
| [`/schueler/smv/`](https://www.ghse.de/schueler/smv/) | Leitet mit `301` auf `/smv/` weiter. |
| [`/schueler/beratung/`](https://www.ghse.de/schueler/beratung/) | Leitet mit `301` auf `/beratungssystem/` weiter. |
| [`/presse/`](https://www.ghse.de/presse/) | Leitet mit `301` auf `/news/` weiter. |
| [`/feed/`](https://www.ghse.de/feed/) | Leitet mit `301` auf `/news/index.xml` weiter. |
| [Alter Link zum Technischen Gymnasium](https://www.ghse.de/schularten/vollzeitschularten/technisches-gymnasium/) | Leitet mit `301` auf `/schularten/technisches-gymnasium/` weiter. |
| [`/diese-seite-gibt-es-nicht/`](https://www.ghse.de/diese-seite-gibt-es-nicht/) | Zeigt die Fehlerseite mit Status `404`. |
| <https://ghse.de/iserv/> | Öffnet weiterhin die IServ-Anmeldung. Eine Weiterleitung dorthin ist normal. |

Die Befehle für die Statuscodes stehen in der technischen
[Checkliste `CUTOVER.md`](CUTOVER.md#6-cutover).

Öffne auch [sitemap.xml](https://www.ghse.de/sitemap.xml) und
[robots.txt](https://www.ghse.de/robots.txt). Die Sitemap muss URLs unter
`https://www.ghse.de/` enthalten, die `robots.txt` muss auf diese Sitemap
verweisen.

Wenn die Website nicht lädt oder wichtige Seiten und Downloads fehlen,
stell das alte Webspace-Ziel wieder her (Abschnitt 5).

## 5. Zu WordPress zurückwechseln

1. Öffne denselben KAS-Eintrag und trage im Feld **Ziel** unter
   **Webspace** den alten Wert aus Abschnitt 1 ein.
2. Klicke auf **Speichern** und rufe `https://www.ghse.de/` erneut in
   einem privaten Fenster auf. Dort muss wieder WordPress erscheinen.
3. Behebe den Fehler in `ghse-neu` und prüfe den neuen Upload, bevor du
   erneut umschaltest.

## 6. Nach der Abnahme

1. Reiche in der Google Search Console für `https://www.ghse.de/` die
   [Sitemap](https://www.ghse.de/sitemap.xml) ein.
2. Setze in GitHub unter **Settings → Secrets and variables → Actions →
   Variables** die Repository-Variable `SEITE` auf `https://www.ghse.de/`.
   Starte unter **Actions → Qualitäts-Metriken** einen Lauf über
   **Run workflow**.
3. Wenn du `neu.ghse.de` genutzt hast, lass die Schul-IT den dafür
   angelegten DNS-Eintrag entfernen. Entferne den Subdomain-Eintrag
   in KAS. `ghse-neu` bleibt das Ziel für `www.ghse.de`.
4. Wenn GitHub Pages nicht weiter als Vorschau dienen soll, deaktiviere
   **Website deployen** und stelle die Vorschau unter **Settings →
   Pages** offline.
5. Wenn du das FTP-Passwort nach dem Umzug änderst, aktualisiere auch
   `FTP_PASSWORD` im Environment `produktion`. Weitere manuelle
   Workflow-Läufe schreiben in den jetzt live genutzten Ordner.
6. Bewahre die WordPress-Dateien, Datenbank und Sicherungen zwei bis
   vier Wochen auf. Lösche den alten Bestand erst, wenn die Website
   stabil läuft und die Schule zugestimmt hat.

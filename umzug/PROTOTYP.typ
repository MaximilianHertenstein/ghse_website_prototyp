// Im Projektordner: typst compile --root . umzug/PROTOTYP.typ
// Ohne DNS-Änderung: typst compile --root . --input adresse=kas umzug/PROTOTYP.typ umzug/PROTOTYP-KAS.pdf
// Test auf ghse-unterricht.de: typst compile --root . --input adresse=unterricht umzug/PROTOTYP.typ umzug/PROTOTYP-UNTERRICHT.pdf
#let adresse = sys.inputs.at("adresse", default: "iserv")
#assert(("iserv", "kas", "unterricht").contains(adresse), message: "Unbekannte Testadresse")
#let nur-kas = adresse == "kas"
#let unterricht = adresse == "unterricht"
#let host = if unterricht { "prototyp.ghse-unterricht.de" } else { "www.prototyp.ghse.de" }
#set document(
  title: "GHSE – Prototyp der Schulwebsite bei ALL-INKL testen",
  description: if nur-kas { "Übergangsdomain ohne Domainkauf und ohne DNS-Änderung prüfen" } else { "Testumgebung auf " + host + " einrichten und prüfen" },
)
#let blau = rgb("#114c92")
#let tinte = rgb("#172c40")
#let leise = rgb("#42586d")
#let linie = rgb("#c0cfde")
#let stand = "12.12.2026"
#let url = "https://" + host + "/"
#let kas = "https://kas.all-inkl.com/login"
#let hilfe = "https://all-inkl.com/wichtig/anleitungen/"
#let ssl = hilfe + "kas/ssl-schutz/ssl-zertifikat/einbindung-lets-encrypt-zertifikat_470.html"
#let schutz = hilfe + "kas/tools/administrative-werkzeuge/verzeichnisschutz_110.html"
#let ftps = hilfe + "programme/ftp/winscp/verbinden-und-dateien-hochladen_452.html"

#set text(font: "Source Sans 3", size: 12pt, lang: "de", fill: tinte, hyphenate: false)
#set par(leading: 0.53em, spacing: 0.98em)
#show raw: set text(font: "Source Code Pro", size: 1.08em)
#show raw.where(block: false): it => box(it)
#show link: it => text(fill: blau, underline(it))
#set page(
  paper: "a4",
  margin: (x: 19mm, top: 29mm, bottom: 23mm),
  header: [
    #set text(size: 10pt, fill: blau, weight: "bold")
    #grid(columns: (auto, 1fr, auto), align: horizon, column-gutter: 3mm,
      image("../static/bilder/logo-zeichen.webp", height: 8mm, alt: "GHSE"),
      [GHSE Emmendingen],
      [Schulwebsite #h(2mm) / #h(2mm) Testbetrieb])
    #v(2mm)
    #line(length: 100%, stroke: 0.7pt + blau)
  ],
  footer: [
    #line(length: 100%, stroke: 0.6pt + linie)
    #v(1mm)
    #text(size: 9.5pt, fill: leise)[#if nur-kas [ALL-INKL · Übergangsdomain] else [#host] #h(1fr) Stand: #stand #h(6mm) #context counter(page).display("1 / 1", both: true)]
  ],
)
#show heading.where(level: 1): set text(size: 24pt, fill: blau)
#show heading.where(level: 1): set heading(numbering: none)
#show heading.where(level: 2): set text(size: 15pt, fill: blau)
#show heading.where(level: 2): set block(above: 1.35em, below: 0.7em)
#set heading(numbering: (..ns) => if ns.pos().len() == 2 { str(ns.pos().last()) + "." })
#set table(stroke: (x: none, y: 0.5pt + linie), inset: (x: 2mm, y: 1.5mm))
#let hinweis(body, gelb: false) = block(
  width: 100%, inset: (x: 4mm, y: 3mm),
  fill: if gelb { rgb("#fff8da") } else { rgb("#eff5fc") },
  stroke: (left: 3pt + if gelb { rgb("#f6dc56") } else { blau }),
  body,
)
#let hilfelinks(body) = {
  v(1fr)
  text(size: 10pt, fill: leise)[*ALL-INKL* #h(3mm) #body]
}

#let https-anleitung = [
  == HTTPS für die Testadresse aktivieren

  Im KAS unter *Subdomain* bei #raw(host) auf *Bearbeiten* klicken. Unter *SSL-Schutz → bearbeiten* die Option *SSL Zertifikat (Let’s Encrypt)* wählen. Die Bedingungen prüfen und akzeptieren, dann das Zertifikat beziehen und einbinden.

  Nach etwa zehn Minuten #link(url + "probe.txt") öffnen. Wenn der Text „GHSE-Prototyp“ ohne Zertifikatswarnung erscheint, *SSL erzwingen* aktivieren und speichern. Andernfalls zuerst das Zertifikat und den Zielordner prüfen.
]

#let zweck = [
  Auf einer passwortgeschützten Testseite lässt sich der Prototyp der GHSE-Schulwebsite am Computer und auf dem Smartphone erproben. Die bestehende Website unter `www.ghse.de` bleibt in Betrieb. Über eine Ablösung ist noch nicht entschieden.
]

#if nur-kas [
  = Website ohne Domainkauf testen

  #zweck

  == Übergangsdomain im KAS prüfen

  Öffnen Sie #link(kas)[kas.all-inkl.com/login] und wählen Sie *Domain → Bearbeiten*. Lesen Sie das Feld *Übergangsdomain* ab. Über diese Adresse lässt sich der Webspace unabhängig von den DNS-Einstellungen der Schule erreichen.

  #hinweis(gelb: true)[
    *Wichtig:* Die angezeigte Adresse kann zum selben Ordner wie die aktuelle Website führen. Ändern Sie dort kein Ziel und speichern Sie nichts. Für den Test brauchen wir eine Adresse, die ausschließlich den Testordner öffnet.
  ]

  == Eigene Testadresse bestätigen lassen

  Wenn keine separate HTTPS-Adresse für den Testordner erkennbar ist, senden Sie dem #link("https://all-inkl.com/kontakt")[ALL-INKL-Support] diese Anfrage:

  #hinweis[
    Wir möchten eine zweite, statische Website in unserem bestehenden Tarif testen. Gibt es dafür eine separate Übergangsdomain mit gültigem HTTPS-Zertifikat, die nur auf `/ghse-prototyp/` zeigt? Wie richten wir sie im KAS ohne Zusatzkosten, Domainbestellung oder Änderungen an der Live-Website und am externen DNS ein?
  ]

  *Falls das nicht möglich ist:* Für die Ansicht der Website nutzen wir die bereits vorhandene #link("https://maximilianhertenstein.github.io/ghse_website_prototyp/")[GitHub-Pages-Vorschau]. Sie ist öffentlich und testet nicht den ALL-INKL-Server.

  == Nur bei bestätigter Testadresse: Zugang einrichten

  + Legen Sie in *WebFTP* den leeren Ordner `/ghse-prototyp/` außerhalb von WordPress an. Ordnen Sie ihm nur die separate Testadresse nach Auskunft von ALL-INKL zu.
  + Erstellen Sie dort `probe.txt` mit dem Text *GHSE-Prototyp*. Öffnen Sie die Datei über die Testadresse mit HTTPS. Der Text muss ohne Zertifikatswarnung erscheinen.
  + Für einen internen Test: Richten Sie unter *Tools → Verzeichnisschutz* für diesen Ordner ein eigenes Passwort ein. Prüfen Sie die Abfrage im privaten Browserfenster.
  + Unter *FTP → Neuen FTP-Nutzer anlegen* beschränken Sie den Pfad auf `/ghse-prototyp/`. Prüfen Sie per FTPS (explizites TLS, Port 21), dass `probe.txt` direkt sichtbar ist und andere Website-Ordner nicht erreichbar sind.

  Für den Upload die HTTPS-Testadresse, den FTP-Server und die neuen FTP-Zugangsdaten über einen Passwortmanager übermitteln. Beim Hochladen den Verzeichnisschutz beibehalten und anschließend die Prüfdatei entfernen.

  #hilfelinks[#link(hilfe + "kas/domain/einstellungen-bearbeiten/einstellungen-uebersicht_503.html")[Übergangsdomain] #h(4mm) #link(schutz)[Verzeichnisschutz] #h(4mm) #link(ftps)[WinSCP mit FTPS]]
] else if unterricht [
  = Prototyp der Schulwebsite testen

  Für den internen Test erhält der Prototyp eine eigene, passwortgeschützte Adresse. Die Schulwebsite auf `www.ghse.de` bleibt in Betrieb. Ob der Prototyp sie ablöst, ist offen.

  Testadresse: #link(url)

  == Subdomain und Testordner einrichten

  Im #link(kas)[ALL-INKL-KAS] unter *Subdomain* nach #raw(host) suchen. Bei einem vorhandenen Eintrag zuerst prüfen, wofür der Zielordner genutzt wird. Nur einen eigenen Testordner verwenden. Bei IServ ist keine Änderung nötig.

  Fehlt der Eintrag, in *WebFTP* den Ordner `/ghse-prototyp/` außerhalb der bestehenden Websites anlegen. Im KAS *Subdomain → Neue Subdomain anlegen* wählen:

  #table(
    columns: (40mm, 1fr),
    [*Domain*], [`ghse-unterricht.de`],
    [*Subdomain*], [`prototyp`],
    [*Ziel*], [*Webspace* → `/ghse-prototyp/`],
  )

  Im Testordner die Datei `probe.txt` mit dem Text „GHSE-Prototyp“ speichern.

  == HTTPS und Passwortschutz aktivieren

  Bei der Subdomain unter *Bearbeiten → SSL-Schutz → bearbeiten* ein Zertifikat von #box[*Let’s Encrypt*] einbinden. Nach etwa zehn Minuten #link(url + "probe.txt") öffnen. Erscheint „GHSE-Prototyp“ ohne Zertifikatswarnung, *SSL erzwingen* aktivieren und speichern.

  Unter *Tools → Verzeichnisschutz* für den Testordner Benutzername und Passwort festlegen. Nach 5–15 Minuten die Prüfdatei in einem privaten Browserfenster öffnen. Der Text darf erst nach der Anmeldung erscheinen.

  == FTPS-Zugang für den Upload anlegen

  Unter *FTP → Neuen FTP-Nutzer anlegen* den Zugriff auf den Testordner beschränken. Ein anderes Passwort als für den Browserzugang wählen. Beim Anmelden per FTPS muss `probe.txt` direkt im Startordner sichtbar sein.

  Für den Upload weitergeben: *FTP-Servername, FTP-Benutzername und FTP-Passwort.* \
  Dafür einen Passwortmanager oder einen sicheren Einmallink verwenden.

  #table(
    columns: (40mm, 1fr),
    [*Verbindung*], [FTPS mit explizitem TLS, Port `21`],
    [*Zielordner*], [`.` (ein Punkt für den Startordner des FTP-Kontos)],
  )

  == Testversion hochladen und prüfen

  Nur die für die Testadresse erstellten Dateien hochladen. Automatisches Löschen deaktivieren, `.htaccess` beibehalten und anschließend `probe.txt` entfernen.

  Die Testadresse in einem neuen privaten Fenster öffnen. Passwortabfrage, Menü und Downloads am Computer und auf dem Smartphone prüfen.

  #hilfelinks[#link(ssl)[Let’s Encrypt] #h(4mm) #link(schutz)[Verzeichnisschutz] #h(4mm) #link(ftps)[WinSCP mit FTPS]]
] else [
= Prototyp der Schulwebsite testen

#zweck

Testadresse: #link(url)

Für diese Testadresse ist ein DNS-Eintrag bei IServ erforderlich. Die Einstellungen für `www.ghse.de`, `ghse.de` und E-Mail bleiben unverändert.

== Eigenen Ordner und Subdomain anlegen

Legen Sie über *WebFTP* im Hauptverzeichnis des Webspace den Ordner `ghse-prototyp` an. Er muss leer sein und außerhalb des WordPress-Ordners liegen. Erstellen Sie darin eine Datei `probe.txt` mit dem Text *GHSE-Prototyp*.

Öffnen Sie die technische Verwaltung unter #link(kas)[kas.all-inkl.com/login]. Wählen Sie *Subdomain → Neue Subdomain anlegen* und speichern Sie diese Angaben:

#table(
  columns: (40mm, 1fr),
  [*Domain*], [`ghse.de`],
  [*Name davor*], [`www.prototyp` (mit Punkt, ohne `https://`)],
  [*Ziel*], [*Webspace* → `/ghse-prototyp/`],
)

*Prüfen:* Steht dort genau `www.prototyp.ghse.de`? Wenn die Domain fehlt, der Name schon belegt ist oder das KAS den Punkt ablehnt, klären Sie die Zuordnung mit dem ALL-INKL-Support. Bearbeiten Sie dafür nicht den Eintrag der Live-Website.

== Schul-IT um den DNS-Eintrag bitten

Die Testadresse verweist bei IServ derzeit auf `ghse.de` (Stand: #stand). Lassen Sie sich die aktuelle IPv4-Adresse des Webservers von ALL-INKL bestätigen. Passen Sie die IP-Adresse in der Nachricht bei Bedarf an und senden Sie diese an die Schul-IT:

#hinweis[
  Bitte richten Sie für `www.prototyp.ghse.de` einen *A-Eintrag* auf `85.13.130.100` ein (Zone `ghse.de`, Name `www.prototyp`). Ersetzen Sie den bisherigen CNAME mit Ziel `ghse.de` nur, wenn er ausdrücklich für diesen Testnamen gesetzt ist. Stammt er aus einer Wildcard, genügt der zusätzliche A-Eintrag. Bitte die Wildcard und alle anderen Einträge unverändert lassen.
]

*Erst weiter, wenn die Schul-IT bestätigt:* `www.prototyp.ghse.de` zeigt auf den richtigen Webserver. Ein vorhandener IPv6-Eintrag (AAAA) muss ebenfalls dorthin führen.

*Optionale Kontrolle:* Geben Sie in der Eingabeaufforderung oder im Terminal `nslookup www.prototyp.ghse.de` ein. Vergleichen Sie die Adresse in der Antwort mit der bestätigten IP-Adresse des Webservers.

#hilfelinks[#link("https://all-inkl.com/login/zugang")[KAS und WebFTP] #h(4mm) #link("https://all-inkl.com/kontakt")[Support kontaktieren]]

#pagebreak()
= Zugriff und Dateiübertragung

#https-anleitung

== Testseite mit einem Passwort schützen

Im KAS *Tools → Verzeichnisschutz → Verzeichnisschutz anlegen* öffnen. Als Verzeichnis `/ghse-prototyp/` angeben. Für den Zugriff im Browser einen Benutzernamen und ein eigenes Passwort festlegen und speichern.

Nach 5–15 Minuten #link(url + "probe.txt") in einem privaten Browserfenster aufrufen. Der Text der Prüfdatei darf erst nach der Anmeldung erscheinen.

== FTPS-Zugang auf den Testordner beschränken

Unter *FTP → Neuen FTP-Nutzer anlegen* den Pfad auf `/ghse-prototyp/` beschränken. Für die Dateiübertragung ein anderes Passwort als für den Browserzugang verwenden.

In WinSCP *FTP*, *Explizites TLS/SSL* und Port *21* wählen. Mit dem Servernamen aus dem KAS und dem neuen FTP-Konto anmelden. Die Datei `probe.txt` muss direkt im Startordner sichtbar sein. Bei einer Zertifikatswarnung oder Zugriff auf andere Website-Ordner die Verbindung trennen und die Einstellungen prüfen.

== Zugangsdaten für den Upload

Für den Upload genügen die folgenden Angaben. Die Zugangsdaten über einen Passwortmanager oder einen sicheren Einmallink übermitteln.

#table(
  columns: (46mm, 1fr),
  [*Testadresse*], [#url],
  [`FTP_HOST`], [FTP-Servername aus dem KAS, ohne `ftp://`],
  [`FTP_USER`], [Benutzername des neuen, eingeschränkten Zugangs],
  [`FTP_PASSWORD`], [Passwort nur für diesen FTP-Nutzer],
  [`FTP_PORT`], [`21` (FTPS mit explizitem TLS)],
  [`FTP_DIR`], [`.` (ein Punkt für den Startordner, kein Serverpfad)],
)

#hinweis(gelb: true)[
  Testversion für #raw(host) bauen und separat per FTPS hochladen. Den Produktionsworkflow für `www.ghse.de` nicht starten. Keine automatische Löschung; Schutzdateien wie `.htaccess` erhalten. Danach `probe.txt` entfernen und Startseite, Passwortschutz und einen Download prüfen.
]

#hilfelinks[#link(ssl)[Let’s Encrypt] #h(4mm) #link(schutz)[Verzeichnisschutz] #h(4mm) #link(ftps)[WinSCP mit FTPS]]
]

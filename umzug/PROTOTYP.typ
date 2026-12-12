// Im Projektordner: typst compile --root . umzug/PROTOTYP.typ
// Ohne DNS-Änderung: typst compile --root . --input adresse=kas umzug/PROTOTYP.typ umzug/PROTOTYP-KAS.pdf
// Test auf ghse-unterricht.de: typst compile --root . --input adresse=unterricht umzug/PROTOTYP.typ umzug/PROTOTYP-UNTERRICHT.pdf
#let adresse = sys.inputs.at("adresse", default: "iserv")
#assert(("iserv", "kas", "unterricht").contains(adresse), message: "Unbekannte Testadresse")
#let nur-kas = adresse == "kas"
#let unterricht = adresse == "unterricht"
#let host = if unterricht { "prototyp.ghse-unterricht.de" } else { "www.prototyp.ghse.de" }
#set document(
  title: "GHSE – Testwebsite bei ALL-INKL einrichten",
  description: if nur-kas { "Übergangsdomain ohne Domainkauf und ohne DNS-Änderung prüfen" } else { "Anleitung für die Abteilungsleitung zur Einrichtung von " + host },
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

  Öffnen Sie im KAS *Subdomain → #host → Bearbeiten → SSL-Schutz → bearbeiten*. Wählen Sie *SSL Zertifikat (Let’s Encrypt)*, prüfen und akzeptieren Sie die Bedingungen und lassen Sie das Zertifikat beziehen und einbinden.

  Öffnen Sie nach etwa zehn Minuten #link(url + "probe.txt"). Erscheint #box[*GHSE-Prototyp*] ohne Zertifikatswarnung, aktivieren Sie *SSL erzwingen* und speichern Sie. #if unterricht [
    Bei einer Warnung oder einem falschen Inhalt prüfen Sie Zertifikat und Zielordner, bevor Sie fortfahren.
  ] else [Bei einer Warnung oder Weiterleitung zu IServ zuerst DNS und Zielordner prüfen lassen.]
]

#if nur-kas [
  = Website ohne Domainkauf testen

  *Ziel für die Abteilungsleitung:* Eine eigene Testadresse bei ALL-INKL nutzen, ohne die Schul-IT einzubinden. Die bestehende Website, das DNS bei IServ und die E-Mail-Einstellungen bleiben unverändert.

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

  *Übergabe:* Teilen Sie der Website-Betreuung die vollständige HTTPS-Testadresse, den FTP-Server und die neuen FTP-Zugangsdaten über einen Passwortmanager mit. Der KAS-Zugang bleibt bei Ihnen. Die Betreuung lädt den Teststand separat hoch, erhält den Verzeichnisschutz und entfernt die Prüfdatei.

  #hilfelinks[#link(hilfe + "kas/domain/einstellungen-bearbeiten/einstellungen-uebersicht_503.html")[Übergangsdomain] #h(4mm) #link(schutz)[Verzeichnisschutz] #h(4mm) #link(ftps)[WinSCP mit FTPS]]
] else [
= Testwebsite bei ALL-INKL einrichten

#text(size: 15pt, weight: "semibold")[#link(url)]

#if unterricht [
  *Sie als ALL-INKL-Administrator* richten die Subdomain, den Passwortschutz und einen eingeschränkten Zugang ein. Die Website-Betreuung übernimmt den Upload aus dem Git-Repository. Sie benötigen dafür keinen GitHub-Zugang.

  #hinweis[
    *Vorab geprüft am #stand:* ALL-INKL verwaltet die DNS-Einträge von `ghse-unterricht.de`. Die Testadresse zeigt bereits auf `85.13.130.100`. Der Server meldete „404 – nicht gefunden“ und lieferte noch kein passendes HTTPS-Zertifikat. Ein Domainkauf oder eine Änderung bei IServ ist nicht nötig.
  ]

  == Prüfen, ob die Testadresse schon vergeben ist

  Melden Sie sich unter #link(kas)[kas.all-inkl.com/login] an. Öffnen Sie *Subdomain* und suchen Sie nach #raw(host). Eine allgemeine DNS-Regel für alle Subdomains kann die Adresse bereits zum Server führen, auch wenn sie hier noch fehlt.

  *Eintrag vorhanden?* Prüfen Sie unter *Bearbeiten* das Webspace-Ziel. Gibt es bereits einen eigenen Testordner, verwenden Sie dessen Pfad in allen Schritten anstelle von `/ghse-prototyp/`. Bei unklarer Nutzung klären Sie zuerst, wem der Ordner gehört.

  == Testordner und Subdomain zuordnen

  Falls noch kein Testordner existiert, legen Sie in *WebFTP* den leeren Ordner `/ghse-prototyp/` außerhalb der bestehenden Websites an. Erstellen Sie im Testordner die Datei `probe.txt` mit dem Text *GHSE-Prototyp*.

  Fehlt die Subdomain, wählen Sie *Subdomain → Neue Subdomain anlegen*. Tragen Sie die folgenden Werte ein und speichern Sie:

  #table(
    columns: (40mm, 1fr),
    [*Domain*], [`ghse-unterricht.de`],
    [*Name davor*], [`prototyp` (ohne `www`, ohne Punkt und ohne `https://`)],
    [*Ziel*], [*Webspace* → `/ghse-prototyp/` (keine Weiterleitung)],
  )

  #https-anleitung
  #hilfelinks[#link("https://all-inkl.com/login/zugang")[KAS und WebFTP] #h(4mm) #link(ssl)[Let’s Encrypt] #h(4mm) #link("https://all-inkl.com/kontakt")[Support kontaktieren]]
] else [
*Sie als Abteilungsleitung* richten die Testadresse und den Zugang bei ALL-INKL ein.
Die Schul-IT verbindet die Adresse mit dem Server. Die Website-Betreuung übernimmt anschließend den Upload aus dem Git-Repository.

#hinweis(gelb: true)[
  *Nur für den Test:* Bitte lassen Sie die Einstellungen für `www.ghse.de` (WordPress), `ghse.de` (IServ) und E-Mail unverändert. Sie benötigen keinen GitHub-Zugang.
]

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
]

#pagebreak()
= Zugang einrichten und übergeben

#if not unterricht { https-anleitung }

== Für einen internen Test: Passwortschutz einrichten

Ohne Passwort ist die Testadresse öffentlich erreichbar. Wählen Sie für einen internen Test *Tools → Verzeichnisschutz → Verzeichnisschutz anlegen*. Geben Sie `/ghse-prototyp/` an und vergeben Sie einen Benutzernamen und ein eigenes Passwort für die Testgruppe. Speichern Sie.

Öffnen Sie die Prüfdatei nach 5–15 Minuten in einem privaten Browserfenster. Sie darf erst nach der Anmeldung lesbar sein. Die Testgruppe erhält nur diesen Browserzugang.

== Upload auf den Testordner beschränken

Wählen Sie im KAS *FTP → Neuen FTP-Nutzer anlegen*. Beschränken Sie den *Pfad* auf `/ghse-prototyp/`, vergeben Sie ein eigenes zufälliges Passwort und speichern Sie.

*Test in WinSCP:* Wählen Sie *FTP*, *Explizites TLS/SSL* und Port *21*. Melden Sie sich mit dem FTP-Server aus dem KAS und dem neuen Nutzer an. Sie müssen `probe.txt` direkt sehen. Bei Zertifikatswarnungen oder Zugriff auf andere Website-Ordner bitte abbrechen und die Einstellungen prüfen.

== An die Website-Betreuung übergeben

Teilen Sie die folgenden Angaben über den schulischen Passwortmanager oder einen sicheren Einmallink. KAS-Zugang, Hauptpasswort und SSH-Schlüssel bleiben bei Ihnen.

#table(
  columns: (46mm, 1fr),
  [*Testadresse*], [#url],
  [`FTP_HOST`], [FTP-Servername aus dem KAS, ohne `ftp://`],
  [`FTP_USER`], [Benutzername des neuen, eingeschränkten Zugangs],
  [`FTP_PASSWORD`], [Passwort nur für diesen FTP-Nutzer],
  [`FTP_PORT`], [`21` (FTPS mit explizitem TLS)],
  [`FTP_DIR`], [`.` (ein Punkt für den Startordner, kein Serverpfad)],
)

#if unterricht [
  #hinweis(gelb: true)[
    *Für die Website-Betreuung:* Bauen Sie die Website für #link(url) und übertragen Sie nur den Inhalt des neuen Ausgabeordners per FTPS. Erhalten Sie die Schutzdateien im Ziel, insbesondere `.htaccess`. Verwenden Sie weder die automatische Löschfunktion noch den Produktionsworkflow für `www.ghse.de`.
  ]

  == Gemeinsam testen

  + Entfernen Sie `probe.txt` nach dem Upload. Öffnen Sie die Testadresse in einem neuen privaten Fenster. Vor der Anmeldung dürfen keine Inhalte sichtbar sein.
  + Melden Sie sich mit dem Browserzugang an. Öffnen Sie eine Schulart, eine Meldung und einen Download. Prüfen Sie die Menüführung auch auf einem Smartphone.
  + Prüfen Sie, ob `ghse-unterricht.de` und `www.ghse.de` weiterhin ihre bisherigen Seiten zeigen. Melden Sie Fehler mit der betroffenen Adresse an die Website-Betreuung.
] else [#hinweis(gelb: true)[
  *Für die Website-Betreuung:* Testversion für #raw(host) bauen und separat per FTPS hochladen. Den Produktionsworkflow für `www.ghse.de` nicht starten. Keine automatische Löschung; Schutzdateien wie `.htaccess` erhalten. Danach `probe.txt` entfernen und Startseite, Passwortschutz und einen Download prüfen.
]]

#hilfelinks[#link(ssl)[Let’s Encrypt] #h(4mm) #link(schutz)[Verzeichnisschutz] #h(4mm) #link(ftps)[WinSCP mit FTPS]]
]

# SEO für den Begriff „Sicherheitsfirma“ (03.12.2026)

Auftrag des Kunden: Alle Inhaltsseiten und die Hauptseite von provision-infra.de sollen bei Google auch für
„Sicherheitsfirma“ und die dazu passenden Begriffe gefunden werden, immer mit Bezug auf die üblichen Standorte.

> **Nachtrag 06.12.2026:** Die Seitentitel aus Abschnitt 1 wurden am 06.12.2026 durch die Runde „Sicherheitstechnik“ ersetzt
> (Entscheidung des Kunden gegenüber der Parallelsitzung, in dieser Sitzung von ihm bestätigt): „Sicherheitstechnik {Ort}“ vorn,
> „Sicherheitsfirma“ bleibt in Meta-Beschreibung und Strukturdaten. Dazu kamen je Unterseite ein bis zwei Sätze im sichtbaren
> Text, die Fußzeilen-Korrektur „ProVision“ und erweiterte Strukturdaten. Stand der Felder: `elementor/seo/sicherheitstechnik-2026-12-06.json`;
> Ablauf und Prüfung: `TECHNIK-CHECK.md`, Abschnitt „SEO-Runde „Sicherheitstechnik“ eingespielt (06.12.2026)“. Alt-Texte,
> `description` im LocalBusiness-Knoten und der Entwurf `/sicherheitsfirma/` (5797) gelten unverändert.

## Entscheidungen des Kunden (Rückfragen vom 03.12.2026)

| Frage | Entscheidung |
|---|---|
| Wie weit dürfen die Seiten verändert werden? | **Nur unsichtbare Felder:** Seitentitel, Meta-Beschreibungen, Alt-Texte, strukturierte Daten. Kein sichtbarer Text wird geändert. |
| Welche Begriffe? | **Technik-Cluster mit Abgrenzung:** Sicherheitsfirma, Sicherheitsunternehmen, Sicherheitstechnik, Sicherheitslösungen und Sicherheitssysteme für Unternehmen. Dazu je Seite ein Satz, dass ProVision Infra Technik plant und installiert und kein Wachdienst ist (auf bestehenden Seiten nur in unsichtbaren Feldern). |
| Welche Seite trägt den Begriff hauptsächlich? | **Neue Seite /sicherheitsfirma/** („Sicherheitsfirma in Norddeutschland“) mit Abschnitten je Standort. Bestehende Seiten bekommen den Begriff nur als Ergänzung. |
| Welche Seiten? | **Alle Inhaltsseiten**, aber Überschriften und Headlines bleiben unverändert, Texte nur minimal. Nicht betroffen: Impressum, Datenschutz, AGB, Karriere, Kontakt, Termin, Danke. |

Inhaltsseiten (27): Startseite, Zutrittssystem, Kamerasysteme, Schlachthöfe, Standorte, Mechanische Schließanlagen,
Schließsysteme, Schließanlage Hausverwaltung, Ratgeber und die drei Ratgeber-Artikel sowie die 15 Ortsseiten.

## 1. Seitentitel und Meta-Beschreibungen (Yoast)

Stand 03.12.2026; die Titel wurden am 06.12.2026 ersetzt (siehe Nachtrag oben), die Tabelle bleibt als Protokoll.

Muster: Die bisherigen Hauptbegriffe bleiben (Schließanlagen, Videoüberwachung, Ort). „Sicherheitsfirma“ kommt dazu,
bei den Ortsseiten vorn als „Sicherheitsfirma {Ort}“, bei den Leistungsseiten als Zusatz. Der Firmenname steht in der
Meta-Beschreibung; Google zeigt den Seitennamen ohnehin neben dem Titel an. Titel bleiben unter rund 600 Pixel
(gemessen), Meta-Beschreibungen unter 155 Zeichen. Bei fünf Ortsseiten mit langem Ortsnamen (Bad Bevensen,
Bad Bodenteich, Bienenbüttel, Dannenberg, Winsen (Luhe)) steht im Titel „Schließanlagen & Kameras“, damit er nicht
abgeschnitten wird; „Videoüberwachung“ steht dort in Meta-Beschreibung, H1 und Text. Die drei Ratgeber-Artikel behalten
ihren Titel (sie sind Informationsseiten); dort steht der Begriff nur in der Meta-Beschreibung. Die Social-Felder
(Facebook-Titel und -Beschreibung) wurden auf dieselben Werte gesetzt, damit nirgends der alte Titel stehen bleibt.
Fokus-Keyphrasen blieben unverändert.

Schreibweg: Yoast 28.7 speichert die Massenbearbeitung über die REST-Routen `yoast/v1/bulk_editor/update_search`
und `update_social` (Cookie-Anmeldung plus REST-Nonce, Body `{"items":[{"id":…, "seo_title":…, "meta_description":…}]}`).
Kein Elementor-Save nötig, danach WP Rocket und Varnish leeren.

| Seite | Seitentitel (vorher → nachher) | Meta-Beschreibung (nachher) |
|---|---|---|
| `/` | „Digitale Schließanlage für Unternehmen in Norddeutschland“ → „Sicherheitsfirma in Norddeutschland: Digitale Schließanlage“ | Sicherheitsfirma zwischen Hamburg und Hannover: ProVision Infra plant, installiert und betreut digitale Schließanlagen für dein Unternehmen vor Ort. |
| `/zutrittssystem/` | „Elektronische Schließanlage & Zutrittskontrolle mit Service“ → „Elektronische Schließanlage: Sicherheitsfirma in Norddeutschland“ | Elektronische Schließanlage mit Rundum-Service: Sicherheitsfirma ProVision Infra plant, installiert und betreut deine Zutrittskontrolle in Norddeutschland. |
| `/kamerasysteme/` | „Kamera- & Videosicherheit: Videoüberwachung für Unternehmen“ → „Videoüberwachung für Unternehmen: Sicherheitsfirma im Norden“ | Videoüberwachung für Unternehmen von der Sicherheitsfirma ProVision Infra: DSGVO-konforme Kameras, Alarm aufs Handy, Montage von Hamburg bis Hannover. |
| `/videoueberwachung-schlachthoefe/` | „Videoüberwachung Schlachthof: Kamerapflicht § 4d TierSchG“ → „Videoüberwachung Schlachthof (§ 4d TierSchG) | Sicherheitsfirma“ | Kamerapflicht ab 2027: Sicherheitsfirma ProVision Infra installiert Videoüberwachung nach § 4d TierSchG mit Zeitstempel, 30 Tagen Speicherung, bundesweit. |
| `/standorte/` | „Standorte: Schließanlagen & Videoüberwachung im Norden“ → „Standorte der Sicherheitsfirma: Schließanlagen Norddeutschland“ | Sicherheitsfirma aus Bad Bevensen: Schließanlagen und Videoüberwachung in Lüneburg, Uelzen, Celle, Winsen, im Wendland und ganz Norddeutschland. Alle Orte. |
| `/ratgeber/` | „Ratgeber Schließanlagen & Videoüberwachung | ProVision Infra“ → „Ratgeber Schließanlagen & Videoüberwachung | Sicherheitsfirma“ | Ratgeber der Sicherheitsfirma ProVision Infra im Norden: Antworten zu Schließanlagen, elektronischen Zylindern, Videoüberwachung, Recht und Kosten. |
| `/ratgeber/videoueberwachung-firmengelaende/` | „Videoüberwachung Firmengelände: Was ist erlaubt? (DSGVO)“ (unverändert) | Darf ich mein Firmengelände per Kamera überwachen? Rechtsgrundlage, Hinweisschild, Betriebsrat: der Leitfaden der Sicherheitsfirma ProVision Infra. |
| `/ratgeber/schluessel-verloren-unternehmen/` | „Schlüssel verloren in der Firma: Wer haftet, was tun?“ (unverändert) | Firmenschlüssel verloren? Was zu tun ist, wer haftet, was der Austausch kostet und wie du vorbeugst. Ratgeber der Sicherheitsfirma ProVision Infra. |
| `/ratgeber/elektronischen-schliesszylinder-nachruesten/` | „Elektronischen Schließzylinder nachrüsten: So geht’s“ (unverändert) | Elektronischen Zylinder nachrüsten: Was du prüfen musst, welche Varianten es gibt und wie die Umrüstung abläuft. Von der Sicherheitsfirma ProVision Infra. |
| `/mechanische-schliessanlagen/` | „Mechanische Schließanlage für Unternehmen | ProVision Infra“ → „Mechanische Schließanlage für Unternehmen | Sicherheitsfirma“ | Mechanische Schließanlagen von EVVA mit Sicherungskarte: Sicherheitsfirma ProVision Infra plant, montiert und betreut sie für Betriebe in Norddeutschland. |
| `/schliesssysteme/` | „Schließsysteme für Firmen im Vergleich | ProVision Infra“ → „Schließsysteme für Firmen im Vergleich | Sicherheitsfirma“ | EVVA AirKey, Xesar, SimonsVoss, NUKI, Keyota und Keyrent im Vergleich der Sicherheitsfirma ProVision Infra im Norden: Welches Schließsystem passt zu dir? |
| `/schliessanlage-hausverwaltung/` | „Schließanlage Mehrfamilienhaus & Hausverwaltung | ProVision“ → „Schließanlage Mehrfamilienhaus | Sicherheitsfirma für Verwalter“ | Schließanlage fürs Mehrfamilienhaus: Sicherheitsfirma ProVision Infra aus Norddeutschland plant Schließplan, Mieterwechsel ohne Zylindertausch, Umrüstung. |
| `/lueneburg/` | „Schließanlagen & Videoüberwachung Lüneburg | ProVision Infra“ → „Sicherheitsfirma Lüneburg: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Lüneburg: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung für Betriebe in Hansestadt und Landkreis. |
| `/uelzen/` | „Schließanlagen & Videoüberwachung Uelzen | ProVision Infra“ → „Sicherheitsfirma Uelzen: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Uelzen: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung in der Kreisstadt, direkt vor unserer Haustür. |
| `/bad-bevensen/` | „Schließanlagen & Videoüberwachung Bad Bevensen | ProVision“ → „Sicherheitsfirma Bad Bevensen: Schließanlagen & Kameras“ | Sicherheitsfirma in Bad Bevensen: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung direkt vom Firmensitz in der Kurstadt. |
| `/bad-bodenteich/` | „Schließanlagen & Videoüberwachung Bad Bodenteich | ProVision“ → „Sicherheitsfirma Bad Bodenteich: Schließanlagen & Kameras“ | Sicherheitsfirma in Bad Bodenteich: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung im Süden des Landkreises Uelzen. |
| `/bienenbuettel/` | „Schließanlagen & Videoüberwachung Bienenbüttel | ProVision“ → „Sicherheitsfirma Bienenbüttel: Schließanlagen & Kameras“ | Sicherheitsfirma in Bienenbüttel: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung aus dem Nachbarort Bad Bevensen. |
| `/bleckede/` | „Schließanlagen & Videoüberwachung Bleckede | ProVision Infra“ → „Sicherheitsfirma Bleckede: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Bleckede: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung an der Elbe, für Ferienhaus, Hof und Halle. |
| `/celle/` | „Schließanlagen & Videoüberwachung Celle | ProVision Infra“ → „Sicherheitsfirma Celle: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Celle: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung vom Fachwerkhaus bis zur Produktionshalle. |
| `/dannenberg/` | „Schließanlagen & Videoüberwachung Dannenberg | ProVision“ → „Sicherheitsfirma Dannenberg: Schließanlagen & Kameras“ | Sicherheitsfirma in Dannenberg: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung in Dannenberg (Elbe) und der Elbtalaue. |
| `/ebstorf/` | „Schließanlagen & Videoüberwachung Ebstorf | ProVision Infra“ → „Sicherheitsfirma Ebstorf: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Ebstorf: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung für Betriebe und Vereine im Klosterflecken. |
| `/gifhorn/` | „Schließanlagen & Videoüberwachung Gifhorn | ProVision Infra“ → „Sicherheitsfirma Gifhorn: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Gifhorn: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung im ganzen Landkreis Gifhorn. |
| `/hitzacker/` | „Schließanlagen & Videoüberwachung Hitzacker | ProVision“ → „Sicherheitsfirma Hitzacker: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Hitzacker: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung für Hotel, Ferienwohnung und Praxis. |
| `/luechow/` | „Schließanlagen & Videoüberwachung Lüchow | ProVision Infra“ → „Sicherheitsfirma Lüchow: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Lüchow: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung in der Kreisstadt und im ganzen Wendland. |
| `/wieren/` | „Schließanlagen & Videoüberwachung Wieren | ProVision Infra“ → „Sicherheitsfirma Wieren: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Wieren: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung in Wieren und der Gemeinde Wrestedt. |
| `/winsen-luhe/` | „Schließanlagen & Videoüberwachung Winsen (Luhe) | ProVision“ → „Sicherheitsfirma Winsen (Luhe): Schließanlagen & Kameras“ | Sicherheitsfirma in Winsen (Luhe): ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung für Logistik und Gewerbe bei Hamburg. |
| `/wittingen/` | „Schließanlagen & Videoüberwachung Wittingen | ProVision“ → „Sicherheitsfirma Wittingen: Schließanlagen & Videoüberwachung“ | Sicherheitsfirma in Wittingen: ProVision Infra plant, montiert und betreut Schließanlagen und Videoüberwachung im Nordkreis Gifhorn für Hof und Gewerbe. |
| `/sicherheitsfirma/ (neu, Entwurf)` | „–“ → „Sicherheitsfirma in Norddeutschland: Schließanlagen & Kameras“ | Sicherheitsfirma aus Bad Bevensen: Wir planen und betreuen Schließanlagen und Videoüberwachung zwischen Hamburg und Hannover. Technik statt Wachdienst. |

## 2. Alt-Texte

Von 66 Bilddateien der Inhaltsseiten hatten 38 keinen Alt-Text; die meisten davon sind Hintergründe, Leuchtflächen und
Linien (dekorativ, bleiben leer). Die Kamerafotos tragen ihren Alt-Text bereits im Elementor-Widget. Gesetzt wurden die
Alt-Texte der acht Inhaltsfotos in der Mediathek (REST `wp/v2/media/{id}`, Feld `alt_text`; Elementor nimmt beim
Rendern den Mediathek-Text, wenn im Widget keiner steht):

| Medien-ID | Datei | Alt-Text (neu) |
|---|---|---|
| 5186 | zutritt-handy-bild-q96.webp | Servicemitarbeiter von ProVision Infra betreut eine elektronische Schließanlage am Laptop |
| 5205 | tuergriff-1875-q90.webp | Elektronischer Türbeschlag und digitaler Schließzylinder einer elektronischen Schließanlage, montiert von der Sicherheitsfirma ProVision Infra |
| 5226 | karte-deutschland-558-q95.webp | Karte: Einsatzgebiet der Sicherheitsfirma ProVision Infra zwischen Hamburg und Hannover, Sitz in Bad Bevensen |
| 5213 | kamera-1-1600-q90.webp | TP-Link VIGI Bullet-Kamera mit WLAN-Antennen und Flutlicht für die Videoüberwachung von Firmengeländen in Norddeutschland |
| 5216 | kamera-2-1600-q90.webp | TP-Link VIGI Bullet-Kamera für die Videoüberwachung von Betriebsgelände und Halle |
| 5219 | kamera-3-1600-q90.webp | TP-Link VIGI Schwenk-Neige-Kamera mit WLAN-Antennen für große Außenflächen |
| 5220 | kamera-4-1600-q90.webp | TP-Link VIGI Bullet-Kamera mit vier Weißlicht-LEDs für Einfahrt, Tor und Parkplatz |
| 5223 | kamera-5-1600-q90.webp | TP-Link VIGI Dome-Kamera für die Videoüberwachung in Innenräumen |

## 3. Strukturierte Daten

Jede Inhaltsseite hat ein eigenes JSON-LD im HTML-Widget „Strukturierte Daten“ (Startseite Widget 9796600,
Zutrittssystem d55fe01, Kamera/Schlachthöfe dca37dc, sonst f058554). Dort bekam der Knoten `LocalBusiness` zwei
Ergänzungen:

- `description`: „Sicherheitsfirma für Sicherheitstechnik in {Ort} und Umgebung (bzw. in Norddeutschland): ProVision Infra
  plant, installiert und betreut mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung
  für Unternehmen. Kein Wachdienst, sondern Technik vom eigenen Team aus Bad Bevensen.“
- `knowsAbout`: Sicherheitstechnik, Sicherheitslösungen für Unternehmen, Sicherheitssysteme für Unternehmen,
  Schließanlagen, Zutrittskontrolle, Videoüberwachung (vorhandene Einträge bleiben davor).

Werkzeug `tools/schema_sicherheitsfirma.py` (idempotent), strenge Prüfung vor jedem Save (nur dieses Widget, nur diese
zwei Felder), Sperre über `modified_gmt`, Elementor-Save über den Editor, danach Cache-Leerung. Die Yoast-eigene
Graph-Ausgabe (WebPage, Organization) läuft unverändert daneben.

## 4. Neue Seite /sicherheitsfirma/ (Entwurf, ID 5797)

Gebaut aus einem frischen Export der Standorte-Seite (5368): gleicher Aufbau, gleiches Design, Kopf 192a273 und Footer
9fafb57 unverändert. Geändert sind nur Texte, FAQ und das JSON-LD (`tools/sicherheitsfirma_seite.py`).

- **Hero (H1):** „Sicherheitsfirma in Norddeutschland – für Schließanlagen & Videoüberwachung“, darunter die Einordnung
  (Sicherheitsfirma aus Bad Bevensen, Sicherheitstechnik für Unternehmen) und fett die Abgrenzung: „Keine Wachleute,
  keine Streifen: Wir sichern dein Gebäude mit Technik, die rund um die Uhr läuft. Von der Lüneburger Heide bis vor die
  Tore von Hamburg und Hannover.“
- **Video-Block:** „Sicherheitstechnik statt Wachdienst: ein Team aus Bad Bevensen.“ mit zwei Absätzen (Unterschied
  Wachdienst/Sicherheitstechnik, eigenes Team, fester Ansprechpartner).
- **Kundenstimmen, Ablauf, Gründer, Presse, Partner, Einsatzgebiet:** unverändert von der Standorte-Seite übernommen.
- **Abschnitte je Standort:** vier Landkreis-Blöcke wie auf der Standorte-Seite; jede Karte beginnt mit dem Link
  „Sicherheitsfirma {Ort}“ auf die Ortsseite und einem Satz zum Ort.
- **FAQ „Häufige Fragen an unsere Sicherheitsfirma“:** sechs Fragen (Was macht ProVision Infra als Sicherheitsfirma
  genau? Seid ihr ein Wachdienst oder Sicherheitsdienst? In welchen Regionen seid ihr unterwegs? Für welche Unternehmen
  arbeitet ihr? Was kostet Sicherheitstechnik? Betreut ihr die Anlage weiter?).
- **Yoast:** Titel „Sicherheitsfirma in Norddeutschland: Schließanlagen & Kameras“, Meta-Beschreibung „Sicherheitsfirma
  aus Bad Bevensen: Wir planen und betreuen Schließanlagen und Videoüberwachung zwischen Hamburg und Hannover. Technik
  statt Wachdienst.“, Fokus „Sicherheitsfirma Norddeutschland“.
- **JSON-LD:** LocalBusiness (mit Beschreibung und Fachgebieten), WebPage, drei Service-Knoten (mechanische
  Schließanlagen, elektronische Schließanlagen/Zutrittskontrolle, Videoüberwachung) und die Ortsliste. Die FAQ-Daten gibt
  das Akkordeon-Widget selbst aus (kein doppelter FAQPage-Knoten).

Die Seite ist **nicht veröffentlicht** und in keinem Menü. Offen (Entscheidung des Kunden): Freigabe der Texte,
Veröffentlichung, und wo sie verlinkt wird (Vorschlag: Footer-Liste „Leistungen“ und auf der Standorte-Seite).

## 5. Prüfung

Stand 03.12.2026, 23:30 UTC (abgeschlossen):

- **Yoast-Felder:** alle 27 Seiten über den Massenbearbeitungs-Editor geschrieben (Titel, Meta-Beschreibung, Fokus-Keyphrase,
  Social-Titel und -Beschreibung). Im ausgelieferten HTML geprüft (Startseite, Lüneburg, Bad Bodenteich, Kamerasysteme, ein
  Ratgeber-Artikel): `<title>`, Meta-Beschreibung und og:title wie geplant, Caches geleert. Bestandsaufnahme danach
  (`seo/seo_bestand.py`, 31 Sitemap-Seiten): 24 von 27 Inhaltsseiten haben „Sicherheitsfirma“ im Seitentitel (die drei
  Ratgeber-Artikel behalten absichtlich ihre Frage-Titel), 27 von 27 in der Meta-Beschreibung. Alle H1 unverändert; die
  Wortzahlen des Inventars weichen um 1–2 ab, weil es `<title>` und Alt-Texte mitzählt, der sichtbare Text ist unberührt.
- **Alt-Texte:** 8 Mediendateien per REST gesetzt; Türgriff und Deutschlandkarte auf der Startseite im HTML geprüft.
- **Schema-Runde** (`wp/schema_runde.sh`, 22:02–23:06 UTC): je Seite frischer Export → `tools/schema_sicherheitsfirma.py`
  → strenge Prüfung (nur ein HTML-Widget geändert, darin nur `description`/`knowsAbout` des LocalBusiness-Knotens) →
  Sperre auf `modified_gmt` → Speichern → WP Rocket (type=all) und Varnish leeren. 27/27 gespeichert, 0 Seitenfehler.
  Live-Prüfung (`seo/schema_live_check.py`): 27/27 Seiten liefern den LocalBusiness-Knoten mit `description` und
  `knowsAbout`, JSON gültig, je drei JSON-LD-Blöcke (Yoast-Graph, Widget, Akkordeon-FAQ; `/ratgeber/` ohne Akkordeon zwei).
- **Cache-404-Prüfung** nach den Speicherläufen (`seo/cache_css_404.py`, 31 Sitemap-Seiten mit Desktop- und Handy-UA):
  186 verlinkte Cache-/Seiten-CSS-Dateien, alle HTTP 200, keine Fehler.
- **Entwurf 5797:** Vorschau als Desktop (1440 px) und Handy (390 px) fotografiert; drei JSON-LD-Blöcke (Yoast-Graph, Widget,
  Akkordeon-FAQ) gültig, `<title>` und Meta-Beschreibung wie geplant, robots „index, follow“ (greift erst nach Veröffentlichung).

## Werkzeuge

- `tools/schema_sicherheitsfirma.py export.json ziel.json [Ort]` – ergänzt description/knowsAbout im LocalBusiness-Knoten.
- `tools/sicherheitsfirma_seite.py vorlage.json ziel.json` – baut die neue Seite aus dem Export der Standorte-Seite.
- Hilfsskripte außerhalb des Repos (Sitzungs-Arbeitsordner, brauchen die WordPress-Anmeldung): `yoast_schreiben.mjs`
  (Yoast-Felder über den Massenbearbeitungs-Editor), `media_alt.mjs` (Alt-Texte), `seite_anlegen.mjs` (Entwurf anlegen),
  `schema_runde.sh` mit `schema_pruefung.py` (Export, Werkzeug, Prüfung, Sperre, Save, Cache-Leerung je Seite),
  `entwurf_shots.mjs` (Vorschau-Bildschirmfotos eines Entwurfs), `entwurf_schema_check.mjs` (JSON-LD der Vorschau).

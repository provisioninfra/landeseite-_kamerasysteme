# Anleitung: Die Kamera-Landingpage in WordPress fertigstellen und veröffentlichen

Diese Anleitung ist für Menschen ohne Technik-Vorkenntnisse geschrieben. Die Seite liegt fertig
aufgebaut in deinem WordPress und ist inzwischen unter `https://www.provision-infra.de/kamerasysteme/`
veröffentlicht. Es bleibt: Produktbilder einsetzen, Texte prüfen, Suchmaschinen-Angaben eintragen.

---

## Wo die Seite liegt

1. Im Backend `https://www.provision-infra.de/wp-admin` anmelden.
2. Links auf **Seiten → Alle Seiten** klicken. Oben den Filter **Entwürfe** wählen.
3. Die Seite heißt **„Kamera- & Videoüberwachung“**. Die spätere Adresse lautet
   `https://www.provision-infra.de/kamera-videoueberwachung/`.

Die Seite ist aus den Original-Bausteinen deiner Startseite aufgebaut. Header, Hero, Slider,
Icon-Zeilen, Kundenstimmen, Ablauf-Timeline, Gründer, Partner, Standort, FAQ und Footer sind
dieselben Elementor-Elemente wie auf der Startseite, nur mit Kamera-Texten, dem neuen Video und
Platzhaltern für deine Produktbilder.

---

## Schritt 1: Vorschau ansehen (2 Minuten)

1. In der Seitenliste mit der Maus über die Seite fahren → **Vorschau** klicken.
2. Die Seite öffnet sich so, wie Besucher sie später sehen. Für andere ist sie noch unsichtbar.
3. Am Handy prüfen: Den Vorschau-Link kopieren und am Handy öffnen. Dafür musst du am Handy im
   WordPress-Backend eingeloggt sein, sonst wird die Vorschau nicht angezeigt.

Auf dem Handy liegt das Video als eigener Block unter dem Button, der Text steht auf einfarbigem
Hintergrund. Auf dem Desktop läuft das Video (4K-Fassung) hinter dem Text einmal ab und bleibt auf dem
letzten Bild stehen. Scrollst du weg und wieder zurück, startet es erneut.

---

## Schritt 2: Produktbilder prüfen (2 Minuten)

Der Abschnitt **„Technik, die wir verbauen“** zeigt fünf freigestellte TP-Link-VIGI-Kameras aus deinen Fotos
(Mediathek: `kamera-1.png` bis `kamera-5.png`, 1600 × 1200 Pixel mit transparentem Hintergrund). Die sechs
alten Platzhalter `kamera-produktbild-1.jpg` bis `-6.jpg` werden nicht mehr benutzt und können in der
Mediathek gelöscht werden.

So tauschst oder ergänzt du Bilder:

1. Seite öffnen → **Mit Elementor bearbeiten**.
2. Zum Slider scrollen und auf das Bild klicken, das du tauschen willst.
3. Links im Bedienfeld unter **Bild** auf das Bild klicken → **Bild wählen** → eigenes Foto hochladen
   oder aus der Mediathek wählen → **Medien auswählen**.
4. Weitere Kamera: Im **Struktur-Fenster** (Symbol mit den Ebenen) einen Slide markieren → Rechtsklick →
   **Duplizieren**, dann das Bild tauschen. Weniger Kameras: Slide markieren → Rechtsklick → **Löschen**.
5. Neue Bilder am besten freigestellt als PNG im Querformat 4:3 (1600 × 900 bis 1600 × 1200 Pixel), damit
   sie zu den vorhandenen passen.
6. Unten links auf **Aktualisieren** klicken.

---

## Schritt 3: Texte prüfen und anpassen (10 Minuten)

Jeder Text ist ein eigenes Elementor-Element. Im Editor auf einen Text klicken, links im Bedienfeld
schreiben, fertig. Diese Stellen lohnen einen Blick:

- **Hero:** Überschrift und Einleitung. In der Überschrift steht nach „Unternehmen“ ein `<br>` (fester
  Zeilenumbruch), damit „mit Kamera- & Videoüberwachung“ auf jedem Bildschirm in der zweiten Zeile beginnt.
  Beim Ändern des Textes das `<br>` stehen lassen. Die Schriftgröße steht unter **Stil → Typografie → Größe**;
  für Tablet und Handy ist dort eine Formel wie `min(28px, 5.9vw - 2px)` hinterlegt. Die erste Zahl ist die
  größte erlaubte Größe, der Rest hält die Zeilen bei schmalen Bildschirmen zusammen. Wer es größer möchte,
  erhöht nur die erste Zahl.
- **Logo-Rahmen und drei Punkte** (direkt unter dem Hero, wie auf der Startseite): links der gelb umrandete Rahmen
  mit dem Logo, das auf die Startseite verlinkt (Bild-Element, Link unter **Inhalt → Link**; Datei kamera-logo-provision-infra-1032.png, eine hochgerechnete Version des Header-Logos; die Breite steht im Element unter **Erweitert → Eigenes CSS**), rechts drei Zeilen mit
  Icon und Text (Ausgangslage, Folgen, Lösung). Jede Zeile ist ein eigenes Textelement.
- **Was ohne Kameras auf deinem Gelände passiert?** Am Computer zweispaltig wie der Startseiten-Abschnitt „Warum immer
  mehr KMUs …“: links Überschrift und Einleitung (bleiben beim Scrollen stehen, bis die Karten rechts zu Ende sind),
  rechts fünf Karten mit X-Symbol (Rahmen, beim Überfahren mit der Maus gelb). Jede Karte: Situation („… wenn“),
  Verlauf und eine fette Box mit der Folge; die letzte Karte zusätzlich mit einer Hinweiszeile (Glühbirne).
  Karte anklicken, dann die Textelemente darin einzeln bearbeiten. Auf Tablet und Handy stehen Text und Karten
  untereinander, am Handy mit dem Glas-Logo oben wie auf der Startseite (Bild der Startseite, Mediathek-ID 516).
- **So arbeiten wir:** drei schwebende Kästen mit Haken (wie „ProVision Infra installiert dir genau das …“ auf der
  Startseite). Überschrift und die drei Texte sind einzelne Elemente.
- **Stell dir mal vor …:** acht Kästen um die schwenkende Kamera. Am Computer und Tablet stehen die Kästen links und
  rechts der Kamera; der erste Kasten leuchtet, beim Überfahren leuchtet der jeweilige Kasten und eine gelbe Linie
  läuft zur Kamera (Element „Leuchtlinie zur Kamera“, bitte nicht löschen). Am Handy stehen die acht Kästen
  untereinander, darunter die Kamera. Texte und Icons gibt es deshalb zweimal (Abschnitt „Computer/Tablet“ und
  Abschnitt „Handy“), Änderungen bitte an beiden Stellen. Die Kamera ist eine Lottie-Animation aus Produktbild 3
  (Mediathek: kamera-schwenk-scharf.json); sie schwenkt, schwebt leicht, die rote LED blinkt. Der gelbe Lichtschein um die
  Kamera ist ein CSS-Schatten des Elements (Erweitert → Eigenes CSS).
- **Und genau das wird möglich mit ProVision Infra:** Überschriften und Textkasten links, rechts die Szene der
  Startseite (Flur mit Tür) als Hintergrundbild, die Person darauf als dunkle Kapuzen-Silhouette (Einbrecher).
  Das Hintergrundbild wechselst du unter **Stil → Hintergrund** (Computer und Handy haben je ein eigenes Bild:
  kamera-szene-einbrecher-4800.webp und kamera-szene-einbrecher-mobil-2552.webp).
- **Icons:** Alle Icon-Kacheln sind dunkel mit gelbem Symbol (wie auf der Startseite). Die fünf Kamera-Icons liegen als
  SVG in der Mediathek (kamera-icon-…-dunkel.svg); ein Icon tauschst du im Icon-Element unter **Inhalt → Icon → SVG
  hochladen**.
- **Erstgespräch-Button** unter den Karten: nur der Button, ohne Text davor. Alle Buttons der Seite öffnen
  die eigene Kontaktseite /kontakt-kamerasysteme/ (wie die Startseite /kontakt öffnet).
- **Kontaktseite:** eigene Seite „Kontakt Kamerasysteme“ (ID 4371, /kontakt-kamerasysteme/), Kopie der Seite
  /kontakt, wie diese ohne Suchmaschinen-Indexierung. Darauf das Gravity-Forms-Formular „Anfrageformular
  Kamerasysteme“ (ID 4), eine Kopie von
  „Anfrageformular (1)“ mit den Feldern Name, Bereich, Mitarbeitende, Anzahl Gebäude (1, 2, 3, >3), E-Mail,
  Telefon. Felder und Texte änderst du unter **Formulare → Anfrageformular Kamerasysteme**. Die beiden
  bestehenden Formulare sind unverändert. Einträge des neuen Formulars findest du unter **Formulare →
  Einträge** (Formular auswählen). Das Schritt-für-Schritt-Design (eine Frage pro Schritt, Button „Weiter“)
  steuert der Eintrag **Landeseiten Forms → Kontakt Kamerasysteme**; dort lassen sich Farben, Schriftgrößen und
  Button-Texte ändern.
- **Terminbuchung:** Nach dem Absenden landet der Besucher bei „Geschäftlich“ auf /termin-gebucht-kamerasysteme/,
  bei „Privat“ auf /termin-kamerasysteme/ (Stand der Bestätigungen am 12.11.2026). Beide Seiten zeigen den Calendly-Termintyp „Telefonisches
  Erstgespräch Kamerasysteme“. Nach der Buchung leitet Calendly wie beim Schließsysteme-Termin auf /danke/ weiter
  (in Calendly unter dem Termintyp → Weitere Optionen → Bestätigungsseite hinterlegt). Den Termintyp selbst (Dauer,
  Fragen, Erinnerungen, Weiterleitung) pflegst du in Calendly. Die Seiten „Termin“ und „Termin Gebucht“ der
  Startseite bleiben beim Schließsysteme-Termin.
- **Ablauf der Zusammenarbeit:** Die fünf Schritte gibt es zweimal, einmal für Desktop (Texte über
  und unter dem Zeitstrahl) und einmal für das Handy (Timeline-Element). Änderungen bitte an beiden Stellen.
- **FAQ:** Auf das Akkordeon klicken → links unter **Inhalt** die Fragen aufklappen und bearbeiten.
  Die Antwort zur Rechtslage ist allgemein gehalten. Wenn du einen Datenschutz-Berater hast, lass sie gegenlesen.

Reihenfolge der Seite: Hero, Logo-Rahmen mit drei Punkten, Was ohne Kameras passiert, Kundenstimmen, Stell dir mal vor,
Und genau das wird möglich, So arbeiten wir, Ablauf der Zusammenarbeit, Gründer, Technik (Produktslider), Standort mit
Erstgespräch, FAQ, Partner, Footer. Kundenstimmen, Gründer, Standort und Partner sind unverändert von der Startseite
übernommen.

---

## Schritt 4: Menü oben (Stand 27.10.2026)

Die Kopfleiste ist die der Startseite, zeigt auf der Kamera-Seite aber ein eigenes Menü: unter **Design → Menüs**
heißt es „Menü Kamerasysteme (Header)“. Aufbau wie im Hauptmenü „Main“:

- „Durch Videoüberwachung teure Schäden verhindern“ → Abschnitt „Und genau das wird möglich mit ProVision Infra“
- „Mehr“ (Aufklappmenü) mit „So arbeiten wir zusammen“, „Über uns“, „FAQ“ und zuletzt „Komm in unser Team“ (Karriere-Seite)

Am Bildschirm erscheint „Mehr“ als Aufklappmenü. Auf dem Handy wird die Zeile „Mehr“ ausgeblendet, ihre Unterpunkte stehen
direkt in der Liste und „Komm in unser Team“ ganz unten. Das erledigt das Seiten-CSS von selbst, auch wenn du Einträge
änderst: Was unter „Mehr“ hängt, ist am Bildschirm aufklappbar und auf dem Handy sofort sichtbar. Dasselbe gilt für die
Startseite. Einträge ändern: **Design → Menüs**, oben das Menü auswählen, Text oder Link anpassen, „Menü speichern“.
Die Links der Kamera-Seite beginnen mit `/kamerasysteme/#…`, damit sie auch von anderen Seiten aus funktionieren.

---

## Link-Vorschau (WhatsApp, LinkedIn, Facebook)

Die Seite hat in Yoast ein eigenes Vorschaubild (Schlussbild des Hero-Videos, 1200 × 630 Pixel, Mediathek
`kamera-vorschau-1200x630-1.jpg`), einen Vorschau-Titel („Wir schützen dein Unternehmen mit Kamera- &
Videoüberwachung“) und als Beschreibung die Meta-Beschreibung aus Schritt 5. Ändern: Seite bearbeiten → Yoast-Box → Reiter **Social** → Bild,
Titel, Beschreibung. WhatsApp merkt sich eine Vorschau pro Link; nach Änderungen hilft ein Zusatz wie
`?v=2` am Link, bis WhatsApp die neue Vorschau lädt. Ein Video kann in keiner Link-Vorschau laufen, nur ein Bild.

---

## Schritt 5: Suchmaschinen-Angaben prüfen (2 Minuten)

Die Angaben sind bereits eingetragen (Stand 20.10.2026, Werte in `elementor/seo.json`). Falls sie einmal
verloren gehen: unter **Seiten → Alle Seiten** die Seite normal bearbeiten (nicht mit Elementor) und im
**Yoast SEO**-Kasten unterhalb des Inhalts eintragen:

- **Fokus-Keyphrase:** `Videoüberwachung für Unternehmen`
- **SEO-Titel:** `Videoüberwachung für Unternehmen | ProVision Infra`
- **Meta-Beschreibung:** `Videoüberwachung für Unternehmen im Raum Hamburg und Lüneburg, DSGVO-konform geplant. ProVision Infra installiert dein Kamerasystem mit Alarm aufs Handy.`
- Reiter **Social**: Bild `kamera-vorschau-1200x630-1.jpg`, Titel `Wir schützen dein Unternehmen mit Kamera- & Videoüberwachung`,
  Beschreibung wie die Meta-Beschreibung (Facebook und X/Twitter).
- Reiter **Erweitert**: „Cornerstone-Inhalt“ ist eingeschaltet, „Erlaube Suchmaschinen, diese Seite anzuzeigen“ steht auf Ja.

Dann **Aktualisieren** klicken. Was sonst noch für Suchmaschinen eingebaut ist (Überschriften, Strukturdaten,
FAQ-Daten), steht in `TECHNIK-CHECK.md` unter „SEO-Optimierung“ und braucht keine Pflege von Hand.

### Google Search Console (erledigt am 26.10.2026)

Im Google-Konto hey@provision-infra.de gibt es jetzt die Property `https://provision-infra.de/`. Google hat die
Inhaberschaft automatisch über den Tag Manager bestätigt (der Container auf der Website muss dafür bleiben). Die Sitemap
`sitemap_index.xml` ist eingereicht und erfolgreich gelesen, die Kameraseite ist laut URL-Prüfung „auf Google“ und
indexiert, Produkt-, Rezensions- und Navigationspfad-Daten werden als gültig erkannt. Eine erneute Indexierung nach den
SEO-Änderungen ist beantragt.

Nach größeren Änderungen an der Seite: [search.google.com/search-console](https://search.google.com/search-console)
öffnen, oben `https://provision-infra.de/kamerasysteme/` in die Suchleiste eingeben, **Indexierung beantragen** klicken.

---

## Schritt 6: Veröffentlichen (1 Minute)

1. Seite öffnen → **Mit Elementor bearbeiten**.
2. Unten links auf den grünen Button **Veröffentlichen** klicken.
3. Die Seite ist jetzt unter `https://www.provision-infra.de/kamera-videoueberwachung/` erreichbar.
4. Anschließend oben in der Admin-Leiste **WP Rocket → Cache leeren** klicken, damit die Seite
   überall aktuell ausgeliefert wird.

---

## Schritt 7: Verlinken, damit Besucher die Seite finden (erledigt bis auf einen Handgriff)

Seit 27.10.2026 verlinkt die Startseite die Kamera-Seite an zwei Stellen (so freigegeben):

- **Teaser „Videoüberwachung aus einer Hand“** zwischen „So kommst du zu deinem digitalen Zutrittssystem“ und
  „Der Gründer von ProVision Infra“, mit dem Button „Videoüberwachung für Unternehmen“.
- **Footer-Zeile** „Leistungen: Schließsysteme | Videoüberwachung“ neben Datenschutz, Impressum, AGB.

Text oder Button des Teasers ändern: Startseite mit Elementor bearbeiten, im Navigator den Abschnitt
„Videoüberwachung aus einer Hand (Teaser)“ aufklappen. Die Footer-Menüs der Startseite stehen seitdem fest auf „Main“
(vorher zeigten sie per Fallback ein anderes Menü).

**Noch zu tun (eine Minute): Hauptmenü.** Die seitenweite Navigation durfte ich nicht ändern. So geht es:
**Design → Menüs**, oben das Menü „Main“ wählen → links „Individuelle Links“ → URL `https://provision-infra.de/kamerasysteme/`,
Link-Text „Videoüberwachung“ → „Zum Menü hinzufügen“ → den neuen Eintrag an die zweite Stelle ziehen (hinter „Mit digitalen
Schlüsseln Kosten sparen“, vor „Komm in unser Team“) → „Menü speichern“. Der Eintrag erscheint dann im Header aller Seiten
außer der Kamera-Seite, die ihr eigenes Menü hat (Schritt 4).

**Google:** Die Startseite steht mit neuem Änderungsdatum in der Sitemap, Google übernimmt die Links von selbst. Schneller
geht es über die Search Console: Startseite in die „URL-Prüfung“ eintragen und **Indexierung beantragen**.

---

## Handgriffe nach dem SEO-Audit vom 02.11.2026 (nur in deinen Konten möglich)

1. **Bewertungssiegel ohne Product-Schema:** Der Shortcode `[provenexpert]` gibt ein JSON-LD vom Typ „Product“ mit
   Sternen für das Unternehmen aus; Google wertet das als irreführende Strukturdaten. Entweder im ProvenExpert-Konto
   das Siegel ohne „Rich Snippets“ erzeugen und den Code des Shortcodes austauschen, oder in dessen Code den Block
   `<script type="application/ld+json">…"@type": "Product"…</script>` entfernen. Bis dahin nimmt ein Skript auf den
   Seiten den Block aus dem gerenderten DOM; die Sterne bleiben sichtbar.
2. **BugHerd abschalten:** Elementor → Custom Code → Eintrag „Bugherd“ → als Entwurf speichern oder löschen. Das
   Feedback-Tool lädt sonst für alle Besucher. (Ich durfte diesen seitenweiten Eintrag nicht ändern.)
3. **Yoast → Einstellungen → Website-Repräsentation:** „Organisation“ wählen, Name „ProVision Infra GmbH“, Logo
   hochladen. Dann hängt Google alle Seiten an dieselbe Organisation (Kennung `#organization`, auf den Seiten bereits
   so gesetzt).
4. **Yoast → Einstellungen → Website-Funktionen → IndexNow** einschalten, damit Bing und KI-Suchen Änderungen sofort
   bekommen.
5. **Google-Unternehmensprofil** pflegen und Google-Bewertungen sammeln (Details in `SEO-GESAMTSEITE.md`).
6. **Sichtbare Änderungen aus dem Audit, die deine Freigabe brauchen:** Footer-Zeile „Leistungen“ um Zutrittssystem und
   eine Zeile „Einsatzgebiet“ mit den Stadtseiten ergänzen, klickbare Telefonnummer auf Start-, Zutritts- und
   Kameraseite, Kosten-Abschnitt, Ratgeber- und Referenzseiten.

## Drei Handgriffe für dich (je eine Minute)

1. **Spam-Schutz des Formulars:** Formulare → „Anfrageformular Kamerasysteme“ → Einstellungen → Formulareinstellungen →
   „Anti-Spam-Honeypot“ einschalten → speichern. Das Feld ist unsichtbar, Besucher merken nichts. Ich durfte diese Einstellung
   nicht selbst ändern.
2. **Hauptmenü-Eintrag „Videoüberwachung“** an zweiter Stelle im Menü „Main“ (Anleitung in Schritt 7).
3. **Testbenutzer löschen:** Benutzer → „claude-test“ → Löschen, Inhalte deinem eigenen Benutzer zuordnen.

---

## Handy-Darstellung (02.11.2026): ein Element, das bleiben muss

Ganz unten auf Startseite, Kamera-Seite, Lüneburg, Uelzen und Zutrittssystem liegt im Steuerungs-Abschnitt ein
unsichtbares HTML-Element „Steuerung Handy-Darstellung“. Es enthält nur Gestaltungsregeln für Smartphones (Footer-„Mehr“
flach, Griff/Zylinder mittig, Video links und Text rechts im Querformat, mitlaufende Textspalte, Türfoto ohne Beschnitt,
kleineres Siegel). Am Bildschirm und Tablet wirkt es nicht. Bitte nicht löschen und nicht verschieben; wer einen der
betroffenen Abschnitte duplizierst oder neu anlegt, bekommt neue Element-IDs, dann greifen die Regeln dort nicht mehr
(Rückmeldung genügt, die ID-Tabelle in `tools/handy_darstellung.py` wird dann ergänzt).

## Umlaut-Adressen (07./08.11.2026): sechs Weiterleitungsseiten, die bleiben müssen

Unter **Seiten** stehen drei Einträge „Videoüberwachung Schlachthöfe (Weiterleitung)“ (IDs 4891, 4893, 4894). Sie
sorgen dafür, dass `/videoüberwachung-schlachthöfe`, `/videoüberwachung-schlachthoefe` und
`/videoueberwachung-schlachthöfe` sofort auf die eigentliche Seite `/videoueberwachung-schlachthoefe/` führen, und
sind für Suchmaschinen gesperrt (noindex). Bitte nicht löschen, nicht umbenennen und nicht in ein Menü aufnehmen.
Wer später ein Weiterleitungs-Plugin (z. B. „Redirection“ oder Yoast SEO Premium) einrichtet, legt dort echte
301-Weiterleitungen auf dieselbe Zieladresse an und kann die drei Seiten danach löschen.

Dasselbe gilt für die drei Einträge „Schließanlagen & Videoüberwachung … (Weiterleitung)“ (IDs 4986, 4987, 4988):
Sie führen `/lüneburg/`, `/bienenbüttel/` und `/lüchow/` auf die Ortsseiten `/lueneburg/`, `/bienenbuettel/` und
`/luechow/` und sind ebenfalls für Suchmaschinen gesperrt.

## AGB-Seite (15.11.2026): Wortlaut liegt im Repo

Die AGB auf `/agb/` stammen aus `inhalte/agb-2026-01.txt` (Stand Januar 2026, Kontakt hey@provision-infra.de). Kleine
Korrekturen kannst du direkt im Elementor-Editor im Text-Widget machen; bei größeren Änderungen die Textdatei
anpassen und das Werkzeug `tools/agb_seite.py` neu laufen lassen, dann bleiben Inhaltsverzeichnis und Sprungmarken
automatisch stimmig.

## Leuchtflächen und Verläufe (17./18.11.2026): worauf du beim Bilder-Hochladen achten musst

Die blauen und goldenen Leuchtflächen im Hintergrund waren seit Mai auf 12–15 Farbstufen reduziert – nicht vom
Designer, sondern von Imagify beim Hochladen („Automatisch optimieren“ steht auf verlustbehaftet). Weiche Verläufe
mit Transparenz vertragen das nicht; es entstehen Ringe und harte Kanten. Die unberührten Originale liegen in
`wp-content/uploads/backup/`, die jetzt genutzten glatten Fassungen heißen `hintergrund-…-glatt.webp`,
`hintergrund-haze-2554-q95.webp`, `header-foto-1305-q92.webp`, `kamera-1…5-1600-q90.webp` usw. (Mediathek, November).

Wenn du künftig ein Bild mit weichem Verlauf oder Transparenz hochlädst: In Imagify vorher „Automatisch optimieren
beim Hochladen“ ausschalten (Einstellungen → Imagify), hochladen, danach wieder einschalten. Fotos ohne Verlauf
dürfen optimiert werden.

Zwei Overlays je Seite (Regions-Abschnitt mit Karte, Footer-Box) ragen bewusst über den Abschnitt hinaus; sie
werden per Element-CSS zum Rand hin ausgeblendet (Kennung `pv-weich` im Feld „Benutzerdefiniertes CSS“ des
Containers). Bitte dieses CSS nicht löschen, sonst kommen die harten Kanten zurück.

## Footer der Zutrittssystem-Seite (18.11.2026): eine Breite, die bleiben muss

Die Zeile mit den ProvenExpert-Sternen und den drei Social-Icons im Footer der Seite „Zutrittssystem“ hat am
Desktop eine feste Breite von 1400 px (Designer-Einstellung). Damit sie auf Laptops bis 1440 px, Tablets und Handys im
Querformat nicht seitlich aus dem Bild ragt, steht beim Container dieser Zeile unter *Layout → Breite* für den
Breakpoint **Laptop** der Wert **100 %**. Wenn du diesen Footer einmal bearbeitest: den Wert nicht löschen; am
Desktop ab 1441 px ändert er nichts, auf dem Handy hochkant war die Zeile schon vorher korrekt.

## Türgriff-Block der Zutrittssystem-Seite (18.11.2026): ein CSS-Block, der bleiben muss

Im Block „Zusätzlich bekommst du“ zeichnen fünf Lottie-Animationen die Kästchen, Icons und Linien um den Türgriff; sie
wachsen mit der Fensterbreite. Die fünf Texte liegen in eigenen, fest positionierten Containern. Damit Text und Kästchen
auf Tablets quer und Laptops (1024–1511 px) zusammenbleiben, steht am Block (Container „cb32d04“, Reiter *Erweitert →
Benutzerdefiniertes CSS*) ein Abschnitt mit der Kennung `pv-griff`. Bitte nicht löschen. Wenn der Block einmal neu
gestaltet wird (andere Lottie-Dateien, andere Spaltenbreiten, andere Abstände), passt dieser Abschnitt nicht mehr und
muss neu gemessen werden – im Zweifel vorher Bescheid geben. Ab 1512 px Fensterbreite gelten weiterhin nur die
Einstellungen des Designers.

## Kopfmenü (20.11.2026): ein Menü-Set, das zusammengehört

Das Kopfmenü ist auf allen Seiten gleich aufgebaut (Schließanlagen ▾, Videoüberwachung ▾, Standorte, Ratgeber, Über uns,
Komm in unser Team, FAQ), kommt aber aus fünf WordPress-Menüs, weil „Über uns“ und „FAQ“ je Seite auf den eigenen
Abschnitt zeigen: „Main“ (Startseite, zusätzlich „Mit digitalen Schlüsseln Kosten sparen“ und „So arbeiten wir zusammen“
in der Gruppe Schließanlagen), „Menü Kamerasysteme (Header)“ (Kamera- und Schlachthofseite, eigene Punkte in der Gruppe
Videoüberwachung), „Secandary Menu“ (Zutrittssystem), „Menü Leistungsseiten“ (Ortsseiten und alle neuen Seiten) und
„Menü Karriere“. Wenn du einen Punkt änderst oder eine neue Seite aufnimmst: in allen fünf Menüs gleich machen
(Design → Menüs), sonst weichen die Seiten wieder voneinander ab. Die Menüs „Menü Lüneburg“, „Menü Uelzen“ und „Menü
Leistungsseiten Footer“ gehören zu den Footer-Zeilen, nicht zur Kopfzeile.

Zwei Maße der Kopfzeile bitte nicht zurückstellen: Menüpunkt-Abstand 20 px und Pillen-Innenabstand 60 px links/rechts.
Mit den alten Werten (30 px/80 px) passen die sieben Punkte ab 1441 px Fensterbreite nicht mehr in eine Zeile.

Die Footer-Menüzeile zeigt auf allen Seiten (außer Karriere mit eigenem Footer und den Rechtsseiten ohne Menüzeile)
dasselbe Menü wie die Kopfzeile – ein Menü ändern heißt also Kopf und Footer zugleich. In der Gruppe „Schließanlagen“
gibt es absichtlich keinen Punkt „Digitale Schließanlagen“: die Gruppe selbst führt zur Startseite.

Wichtig beim Speichern in Elementor: Nach jedem Speichern einer Seite einmal in der Admin-Leiste „Cache leeren und
vorladen“ (WP Rocket) und „Purge Varnish cache (All Pages)“ anklicken. Sonst zeigen andere Seiten kurzzeitig alte
Verweise auf CSS-Dateien, die es nicht mehr gibt, und erscheinen ohne Gestaltung (20.11.2026 passiert).

**Wenn Seiten plötzlich weiß und ohne Gestaltung erscheinen (22.12.2026 passiert, ohne dass jemand gespeichert hatte):**
WP Rocket legt für jede Seite eine umgeschriebene Kopie ihres Seiten-Stylesheets unter `wp-content/cache/background-css/…/post-<ID>.css`
an (Funktion „LazyLoad für CSS-Hintergrundbilder“) und verlinkt im HTML nur diese Kopie. Bei seiner automatischen
Cache-Leerung alle 10 Stunden löscht WP Rocket diese Kopien mit, Varnish liefert aber weiter das alte HTML mit dem Verweis
auf die gelöschte Datei aus → 404 → die Seite verliert ihr komplettes Seiten-Stylesheet (Hintergründe, Spalten, Abstände),
nicht nur die Hintergrundbilder. Sofortmaßnahme: in der Admin-Leiste „Cache leeren und vorladen“ (WP Rocket) **und**
„Purge Varnish cache (All Pages)“ anklicken, danach zwei oder drei Seiten im privaten Fenster prüfen. Seit dem 22.12.2026,
21:05 UTC, ist die Funktion abgeschaltet, die Seiten verlinken wieder ihr Original-Stylesheet.

**WP-Rocket-Umstellung vom 22.12.2026 rückgängig machen:** Geändert sind genau zwei Schalter, beide standen vorher auf „an“.
1. WordPress → Einstellungen → WP Rocket öffnen.
2. Unter „Medien“ „LazyLoad für CSS-Hintergrundbilder“ und bei den Schriften „Schriften automatisch vorladen“ wieder einschalten.
3. „Änderungen speichern“, danach „Cache leeren und vorladen“ (WP Rocket) und „Purge Varnish cache (All Pages)“ anklicken.
Mit dem Wiedereinschalten kann auch der Fehler mit den weißen Seiten zurückkommen. Alternativ die Sicherungsdatei von vor der
Umstellung unter WP Rocket → Werkzeuge importieren; sie setzt alle WP-Rocket-Einstellungen auf den Stand vom 22.12.2026, unmittelbar vor 21:05 UTC.
Die Datei hat der Kunde im Chat bekommen; sie enthält Lizenzschlüssel und liegt deshalb nicht in diesem Repository.

**Zweite Umstellung vom 23.12.2026 rückgängig machen:** Unter WP Rocket → Dateioptimierung „CSS-Dateien verkleinern“ und „JavaScript-Dateien
verkleinern“ wieder einschalten, speichern und beide Caches leeren. Dann können Schriften und Grundgestaltung aber wieder fehlen, sobald
nur WP Rocket geleert wird. Das Varnish-Add-on von WP Rocket hilft auf diesem Server nicht (getestet am 23.12.2026).

## Suchmaschinen-Felder (03.12.2026): Titel, Meta-Beschreibungen, Alt-Texte, Strukturdaten

Seit dem 03.12.2026 sind alle Inhaltsseiten auf den Begriff „Sicherheitsfirma“ mit Ortsbezug ausgerichtet, ohne dass sich
ein sichtbarer Text geändert hat (Einzelheiten und alle Werte in `SEO-SICHERHEITSFIRMA.md`).

**Nachtrag 06.12.2026:** Die Seitentitel wurden auf „Sicherheitstechnik“ umgestellt (Ortsseiten „Sicherheitstechnik {Ort}: …“,
Leistungsseiten mit dem Zusatz „| Sicherheitstechnik“), „Sicherheitsfirma“ steht weiter in den Meta-Beschreibungen und
Strukturdaten. Dazu kamen je Unterseite ein bis zwei Sätze mit „Sicherheitstechnik“ in bestehenden Absätzen (Überschriften
unverändert, Startseite ohne Textänderung), die Fußzeile „© 2026 ProVision Infra GmbH“ (vorher mit kleinem v; auf der
Startseite auf Wunsch des Kunden belassen), sechs weitere `knowsAbout`-Einträge und auf den Ortsseiten ein Service-Knoten
„Sicherheitstechnik in {Ort}“. Die gesetzten Werte stehen in `elementor/seo/sicherheitstechnik-2026-12-06.json`, das
Änderungspaket der Parallelsitzung auf dem Branch `claude/kind-mendel-syekxj` unter `neue-seiten/seo-sicherheitstechnik/`.

Worauf du achten musst:

- **Seitentitel und Meta-Beschreibung** stehen in Yoast (Seite bearbeiten, Kasten „Yoast SEO“, oder Yoast → Werkzeuge →
  Massenbearbeitung). Wenn du eine Seite im Elementor-Editor speicherst, bleiben sie erhalten. Wenn du sie änderst: Titel
  unter rund 60 Zeichen, Meta-Beschreibung unter 155 Zeichen, „Sicherheitstechnik“ (Titel) bzw. „Sicherheitsfirma“
  (Beschreibung) und den Ort drinlassen, danach WP Rocket
  und Varnish leeren (sonst bleibt der alte Titel im Zwischenspeicher).
- **Alt-Texte** der Inhaltsfotos (Türgriff, Deutschlandkarte, Zutritt-Foto, Kamerafotos) stehen in der Mediathek. Beim
  Austausch eines Bildes den Alt-Text mitnehmen. Hintergründe, Leuchtflächen und Linien bleiben ohne Alt-Text.
- **Strukturdaten:** Das HTML-Widget „Strukturierte Daten“ am Seitenende (vor der Handy-Steuerung) enthält je Seite ein
  JSON-LD mit dem Knoten LocalBusiness; dort stehen jetzt `description` (Sicherheitsfirma für Sicherheitstechnik, kein
  Wachdienst) und `knowsAbout` (seit 06.12. um sechs Einträge erweitert); die Ortsseiten haben zusätzlich einen Service-Knoten
  „Sicherheitstechnik in {Ort}“. Nicht löschen und nicht von Hand umformatieren; bei Bedarf `tools/schema_sicherheitsfirma.py`
  auf einen frischen Export anwenden.
- **Neue Seite `/sicherheitsfirma/` (ID 5797)** ist als Entwurf gespeichert und in keinem Menü. Vor der Veröffentlichung:
  Texte freigeben, Status auf „Veröffentlicht“, danach in der Footer-Liste „Leistungen“ (alle Seiten) verlinken, Cache leeren.
  Ihr FAQ-Akkordeon gibt die FAQ-Strukturdaten selbst aus; im Widget „Strukturierte Daten“ steht deshalb kein FAQPage-Knoten.

## Video auf der Kamera-Seite (22.12.2026): so tauschst du es aus

Auf „Kamera- & Videosicherheit“ steht oben im gelb umrandeten Kasten (Abschnitt „Video und drei Punkte“, Container
„Video-Rahmen“) das Widget „Video Kameraüberwachung“: Quelle „Selbst gehostet“, Datei `kamera-hook-720p-ton.mp4` aus der
Mediathek, dazu als Vorschaubild das Anfangsbild des Videos `kamera-hook-anfang.jpg` unter „Bild-Overlay“ und „Poster“. Es startet erst auf Klick,
mit Ton und Steuerelementen, genau wie das Video auf der Startseite. Zum Austauschen: neues Video als MP4 (H.264, 1280×720,
möglichst unter 15 MB) in die Mediathek laden, im Widget unter „Video auswählen“ einsetzen und das Vorschaubild an beiden
Stellen ersetzen; danach wie immer beide Caches leeren. Das alte Logo liegt weiter in der Mediathek (ID 4479).

Damit die Videos auf dem Handy im Rahmen abspielen und nicht im Vollbild aufgehen, steht am Ende der Seite der Container
„Steuerung Video (Handy im Rahmen)“ mit einem HTML-Widget. Bitte nicht löschen; auf einer neuen Seite mit Video einfach
diesen Container kopieren (Rechtsklick → Kopieren → auf der anderen Seite Einfügen). Auf der Ratgeber-Seite ist das zweite
Video („Einbruchschutz Tier-Ranking“, Standbild aus dem S-Tier-Abschnitt) im gleichen Rahmen live.

## Nach der Veröffentlichung: Kurzer Check

- Seite im **privaten Browserfenster** öffnen: Wird alles angezeigt, läuft das Video?
- **Am Handy** öffnen: Liegt das Video unter dem Button? Lässt sich der Slider wischen?
- **Buttons klicken:** Alle führen auf die Kontaktseite.
- **Testbenutzer löschen:** Unter **Benutzer** den Benutzer `technik@provision-infra.de` entfernen.

---

## Falls die Seite einmal verloren geht

Im Projekt liegt die Seite als Elementor-Vorlage: `elementor/landingpage-kamerasysteme.json`.
Import über **Vorlagen → Gespeicherte Vorlagen → Vorlagen importieren**, dann auf einer neuen Seite
über **Vorlage hinzufügen → Meine Vorlagen** einfügen. Hinweis: Beim Vorlagen-Import legt Elementor
Kopien der verwendeten Bilder in der Mediathek an. Die Datei lässt sich mit
`python3 tools/build_from_homepage.py` jederzeit neu erzeugen.

---

## Wenn etwas nicht klappt

| Problem | Lösung |
|---|---|
| Vorschau zeigt nicht die neue Seite | Browser-Cache leeren oder privates Fenster. Zusätzlich **WP Rocket → Cache leeren**. |
| Video läuft am Desktop nicht | Hero-Container anklicken → Stil → Hintergrund → Video-Link prüfen (`kamera-hero-video.mp4`). |
| Ein Produktbild ist verzerrt | Foto im Querformat 4:3 verwenden oder im Bild-Element unter Stil → Breite anpassen. |
| Timeline im Ablauf fehlt | Lottie-Element anklicken → Quelle prüfen. Es verweist auf die Animationsdatei der Startseite. |
| Slider lässt sich nicht wischen | Nach dem Speichern die Seite neu laden. Im Editor selbst ist der Slider nicht wischbar. |

Bei allem anderen: Screenshot und kurze Beschreibung reichen, dann kümmere ich mich darum.

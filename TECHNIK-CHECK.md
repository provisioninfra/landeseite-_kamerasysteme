# Technik- und Skalierungs-Check vor dem Livegang

Stand: 15.10.2026, zwei Prüfdurchgänge · Geprüft wurde die statische Version (`index.html`) mit
Chromium (Playwright), axe-core 4.10 (Barrierefreiheit), html-validate 9.5 (HTML-Validität) und
css-tree 3.1 (CSS-Syntax).

## Ergebnis in Kürze

Die Seite ist technisch bereit für den Livegang. Alle gefundenen Punkte aus beiden Durchgängen
wurden behoben. Offen bleiben nur zwei inhaltliche Entscheidungen (siehe „Offene Punkte“).

| Bereich | Ergebnis |
|---|---|
| Responsives Layout | 13 Bildschirmbreiten von 320 bis 1920 px geprüft, kein horizontaler Überlauf, keine Textüberlappung |
| JavaScript / Konsole | 0 Fehler, 0 Warnungen auf allen Breiten |
| Ladefehler | 0 fehlgeschlagene Requests |
| Barrierefreiheit (WCAG 2.1 AA + Best Practice) | 0 Verstöße auf Desktop und Mobil |
| HTML-Validität | 1 Hinweis zu `autoplay` am Hintergrundvideo (beabsichtigt, stumm) |
| Layoutverschiebung (CLS) | 0,00 |
| Seitengewicht beim ersten Aufruf | ca. 0,55 MB (Video 360 KB, Standbild 39 KB, CSS 17 KB, Schriften 31 KB); Timeline-Bibliothek und Animation (282 KB) laden erst kurz vor der Sektion |
| CSS-Syntax | fehlerfrei (beide Stylesheets) |
| Fehlerpfade (Animation, Video, Netz) | alle mit sichtbarem Fallback, keine JavaScript-Fehler |
| Externe Abrufe | nur das ProvenExpert-Siegel (wie auf der Startseite) |
| Schriften | Poppins lokal ausgeliefert, kein Abruf bei Google Fonts |

## Was geprüft wurde und was korrigiert wurde

### 1. Skalierung über alle Geräteklassen

Geprüfte Breiten: 320, 360, 390, 414, 600, 768, 834, 1024, 1180, 1280, 1366, 1440, 1920 px.

- **Korrigiert: Tablet (768 bis 1023 px).** Der Hero-Text lag über Tür und Schloss im Video und war
  schlecht lesbar. Tablet nutzt jetzt wie das Handy das gestapelte Layout: Text auf einfarbigem Navy,
  Video als eigener Block unter dem Button.
- **Korrigiert: Navigation zwischen 1100 und 1200 px.** Die Menüpunkte konnten in zwei Zeilen
  umbrechen. Das Burger-Menü greift jetzt bereits unter 1200 px.
- Kleinste Schriftgröße auf der Seite: 13 px (Nummerierung der Karten), alle Lesetexte 14 px oder größer.
- Der Lottie-Zeitstrahl skaliert mit der Containerbreite; die Textspalten bleiben auf allen Breiten
  ab 768 px exakt über den Kreisen.
- Sehr breite Monitore (1920 px): Inhalt bleibt auf 1400 px begrenzt, das Video füllt die volle Breite.

### 2. Video

- MP4 (H.264) als Hauptquelle, WebM (VP9) als Fallback, Poster-Standbild bis zum ersten Frame.
- Autoplay funktioniert auf iOS und Android nur stumm und mit `playsinline`, beides ist gesetzt.
  Wird Autoplay vom Gerät blockiert (z. B. Energiesparmodus), bleibt das Standbild sichtbar.
- Spielt einmal ab und bleibt auf dem letzten Bild stehen, wie auf der Startseite.
- Bei „Bewegung reduzieren“ in den Systemeinstellungen werden alle Animationen übersprungen.

### 3. Barrierefreiheit

- **Korrigiert:** Fehlende Landmarken. Inhalt liegt jetzt in `<main>`, es gibt einen `<footer>` und
  einen Sprunglink „Zum Inhalt springen“ für Tastaturnutzer.
- **Korrigiert:** Die mobile Timeline hatte ein ungültiges Element innerhalb der Liste. Die gelbe
  Fülllinie wird jetzt per CSS gezeichnet.
- Kontraste: Weiß auf Navy, Gelb auf Navy und dunkler Text auf Gelb liegen alle weit über dem
  geforderten Verhältnis von 4,5:1.
- Überschriftenstruktur: eine H1, danach H2 je Sektion, H3 für Karten und Schritte.
- Burger-Menü mit `aria-expanded`, dekorative Grafiken mit `aria-hidden`.

### 4. Datenschutz (DSGVO)

- **Korrigiert:** Die Schrift Poppins wurde von Google Fonts geladen. Das übermittelt die IP-Adresse
  der Besucher an Google und ist in Deutschland abmahngefährdet. Die vier Schriftdateien liegen jetzt
  im Projekt (`assets/fonts/`), es werden dieselben Dateien verwendet, die auch die Startseite lokal ausliefert.
- Verbleibender externer Abruf: das ProvenExpert-Siegel (Bild von images.provenexpert.com). Die
  Startseite lädt es genauso. Wer das vermeiden will, ersetzt es durch ein lokal gespeichertes Bild.
- Keine Cookies, keine Tracker, kein eingebettetes Fremdvideo in der statischen Version.
  In WordPress übernehmen Borlabs Cookie und Google Tag Manager der Hauptseite diese Themen automatisch.
- **Ergänzt:** Footer mit Links auf Impressum, Datenschutz und AGB der Hauptseite (Pflichtangaben).

### 5. Suchmaschinen und Teilen

- **Ergänzt:** Favicon (dieselben Dateien wie die Startseite), Theme-Color für mobile Browser,
  Open-Graph- und Twitter-Angaben mit dem Video-Standbild als Vorschaubild.
- Seitentitel und Meta-Beschreibung sind gesetzt. Die Canonical-URL wird nach Veröffentlichung
  eingetragen (in WordPress erledigt das Yoast SEO automatisch).

### 6. Ladezeit

- **Verbessert:** Beide Skripte laden jetzt nachrangig (`defer`), sie blockieren den Seitenaufbau nicht mehr.
- **Verbessert:** Lottie-Bibliothek von 298 KB auf 168 KB (Light-Build) reduziert, Rendering geprüft.
- Das ProvenExpert-Bild lädt verzögert (`loading="lazy"`).
- Bilder haben feste Breiten und Höhen, dadurch keine Layoutsprünge (CLS 0,00).
- Empfehlung für den Server: Gzip/Brotli-Komprimierung aktiv lassen (bei WordPress-Hostern Standard),
  dann liegt die Bibliothek bei rund 45 KB übertragen.

### 7. HTML-Validität

- Markup ist valide. Einziger Hinweis des Validators: `autoplay` am Video. Das ist für ein stummes
  Hintergrundvideo gängige Praxis und beabsichtigt.

## Zweiter Durchgang: Debugging und Härtung

Geprüft wurden gezielt Fehlerfälle und Randbedingungen, die beim normalen Betrachten nicht auffallen.

| Szenario | Ergebnis |
|---|---|
| Timeline-Bibliothek lädt nicht (z. B. Adblocker, Netzfehler) | Fallback: schlichte Linie mit fünf Punkten, keine Fehler |
| Animationsdaten laden nicht | gleicher Fallback, keine Fehler |
| Video blockiert oder nicht abspielbar | animierte SVG-Szene erscheint, Seite bleibt vollständig |
| Systemeinstellung „Bewegung reduzieren“ | alle Texte sofort sichtbar, Timeline im Endzustand |
| Nur Tastatur | Sprunglink als erstes Ziel, Burger-Menü per Enter, Escape schließt und setzt Fokus zurück |
| Seite per Doppelklick geöffnet (ohne Server, `file://`) | läuft inklusive Animation; nur Chrome blockiert lokale Schriftdateien und zeigt Ersatzschrift (Browser-Einschränkung, betrifft den Livebetrieb nicht) |
| Langsames Netz (simuliertes 3G) | Überschrift und Standbild nach 2,3 s sichtbar, keine Fehler |
| Fenstergröße mehrfach ändern und scrollen | keine Fehler, Zustand bleibt konsistent |

**Gefunden und behoben im zweiten Durchgang**

- **Bug im Stylesheet (schwerwiegend):** Ein nachträglich eingefügter Media-Block für sehr schmale Geräte
  hatte den 767-px-Block vorzeitig geschlossen. Folge: Zwischen 390 und 767 px wurde das Desktop-Raster
  der Ablauf-Sektion statt der mobilen Timeline angezeigt. Blockreihenfolge korrigiert, alle 13 Breiten erneut geprüft.
- **Überschrift bei 320 px:** „Videoüberwachung“ ragte aus dem Textblock. Bis 360 px greifen jetzt
  28 px Schriftgröße und automatische Silbentrennung; auf größeren Bildschirmen bleibt der Umbruch wie bisher.
- **Hero zwischen 1024 und 1199 px:** Text lag noch über der Tür im Video. Das gestapelte Layout gilt jetzt
  bis 1199 px, ab 1200 px ist der Fließtext auf die halbe Bildschirmbreite begrenzt und endet vor der Tür.
- **Animation ohne Server:** Die Timeline-Daten lagen als JSON und wurden per Fetch geladen, was beim
  Öffnen der Datei ohne Server scheitert. Die Daten liegen jetzt als Skriptdatei vor; Bibliothek und Daten
  werden erst nachgeladen, wenn die Sektion in die Nähe kommt. Das spart beim ersten Aufruf rund 280 KB.
- **Inline-Styles entfernt:** Die Spaltenzuordnung der Schritte läuft über Klassen, damit auch eine strenge
  Content-Security-Policy nichts blockiert.
- **Fokus-Darstellung:** Sichtbarer gelber Fokusring für Tastaturnutzer auf allen Links und Buttons.
- **Fallback für ältere Safari-Versionen (vor 15):** `aspect-ratio` hat eine Ersatzlösung.
- **Open-Graph-Bild:** Muss eine absolute Adresse sein, Platzhalter mit Hinweis eingetragen (in WordPress
  übernimmt Yoast SEO das Vorschaubild).
- **Elementor-Vorlage:** Die Website nutzt die zusätzlichen Breakpoints „Tablet extra“ (1280 px) und
  „Laptop“ (1440 px). Die Sichtbarkeitsregeln der Vorlage berücksichtigen jetzt alle Stufen, sonst wäre der
  mobile Video-Block auch auf Laptops erschienen.

**Nicht prüfbar in dieser Umgebung**

- Firefox und Safari (WebKit) sind hier nicht installiert. Verwendete Techniken sind in beiden seit
  mehreren Jahren unterstützt (Flex, Grid, `aspect-ratio` mit Fallback, IntersectionObserver, CSS-Variablen).
  Vor dem Livegang einmal auf einem iPhone in Safari und auf einem Android-Gerät in Chrome öffnen.

## Offene Punkte (inhaltlich, keine Technik)

1. Die Sektionen „Über uns“ und „FAQ“ aus dem Menü sind noch nicht gebaut. Die Menüpunkte zeigen
   derzeit ins Leere. Entweder Sektionen ergänzen oder Menüpunkte entfernen.
2. Die Texte ab „Unser Anspruch“ wurden gekürzt und auf Kameras angepasst (Stand 15.10.2026);
   die Ablauf-Texte weichen damit bewusst vom Original der Startseite ab.

## Elementor-Vorlage

Die Vorlage (`elementor/landingpage-kamerasysteme.json`) wurde entsprechend angepasst: Auf Tablet
und Handy wird kein Hintergrundvideo hinter dem Text gezeigt, der Video-Block erscheint unter dem Button.
In WordPress kommen Favicon, Schriften, Cookie-Banner, Header und Footer von der Hauptseite.

**Nachbesserung nach erstem Import (Design fehlte):** Das Styling lag zunächst nur im
„Benutzerdefinierten CSS“ der Seiteneinstellungen, das beim Einfügen einer Vorlage nur nach
Bestätigung übernommen wird. Jetzt sind Farben, Schriften, Größen, Rahmen und Abstände als native
Elementor-Einstellungen an jedem Widget und Container hinterlegt (54 Text-Widgets mit eigener
Typografie), das ergänzende CSS hängt zusätzlich an jedem Sektions-Container. Außerdem korrigiert:
Rahmen-Einstellungen von Widgets mit dem richtigen Präfix, Icon-Form „square“ statt eines
ungültigen Werts, Lottie-Animation per URL statt über den Medien-Import, leere Video-URL im
mobilen Video-Widget (eine nicht erreichbare URL würde beim Import durch ein Platzhalterbild ersetzt),
Seitenlayout „Volle Breite“ in den Vorlagen-Einstellungen.
Der Import konnte ohne Zugang zum WordPress nicht live getestet werden.

## WordPress-Seite (Stand 15.10.2026, dritter Durchgang)

Mit Testzugang direkt in WordPress gebaut und geprüft:

- Seite 4313 „Kamera- & Videoüberwachung“ als Entwurf, zusammengesetzt aus den Original-Elementen der
  Startseite (Header, Hero, Glas-Box, Kundenstimmen-Slider als Produkt-Slider, Icon-Zeilen, Ablauf mit
  Lottie und EA-Timeline, Gründer, Partner, Standort, FAQ-Akkordeon, Footer).
- Gespeichert über den Speicherweg des Elementor-Editors (kein Vorlagen-Import, keine doppelten Medien).
- Geprüft in der Vorschau bei 1920, 1440, 1024, 768 und 390 px: kein horizontaler Überlauf, keine
  JavaScript-Fehler, alle Widgets gerendert (2 Nested-Carousels, Lottie, EA-Timeline, Akkordeon).
- Mobil: Text auf einfarbigem Hintergrund, Video als Block unter dem Button, Slider mit gelbem Rahmen
  des aktiven Slides wie bei den Kundenstimmen.
- Medien in der Mediathek: Hero-Video (ID 4305), Standbild (4306), sechs Platzhalter-Produktbilder
  (4307–4312), fünf Icons im Stil der Startseiten-Kacheln (4318–4322).
- Nicht verändert: Startseite, andere Seiten, Menüs, Einstellungen. Nichts veröffentlicht.

## Hero-Video in höherer Auflösung (15.10.2026)

- Quelle: 1280×720, 9,2 s, KI-generiert. Im Hero auf 1440 bis 1920 Pixel gedehnt, auf Retina-Bildschirmen auf das Doppelte.
- Alle 221 Frames mit Real-ESRGAN (Modell „animevideov3“, CPU) vierfach hochskaliert und auf 3840×2160 heruntergerechnet.
  Verglichen wurde mit reinem Lanczos-Upscaling und dem Modell „general-x4v3“; die gewählte Fassung liefert die
  saubersten Kanten ohne Rauschen auf den Flächen.
- Desktop-Hero: 4K (3,7 MB). Handy-Block: 2560×1440 (1,5 MB). Die Startseite liefert ihr Hero-Video ebenfalls in 4K aus.
- Verhalten: Video läuft einmal, das letzte Bild bleibt stehen. Verlässt der Bereich den Bildschirm und kommt zurück,
  startet es erneut (Hero und Handy-Block). Umgesetzt mit einem HTML-Widget am Seitenende plus CSS, weil Elementor ein
  einmal abgespieltes Video nach dem Ende ausblendet.
- Handy: Videoblock 330 px hoch, Bildausschnitt rechts (object-position), damit Kameras und Tür komplett sichtbar sind.

---

## Überschrift im Hero (16.10.2026)

- Wunsch: Überschrift größer, „mit Kamera- & Videoüberwachung“ immer in der zweiten Zeile.
- Umsetzung: fester Zeilenumbruch (`<br>`) nach „Gebäude“. Die zweite Zeile ist in Poppins (400) etwa 18,4-mal so
  breit wie die Schriftgröße, die erste (fett) etwa 14,1-mal. Daraus ergeben sich die Grenzen je Breakpoint:

| Breite | Größe | Textbox | Zweite Zeile |
|---|---|---|---|
| ab 1441 px | 52 px (seit 16.10., damit die Zeile vor dem Schloss im Video endet) | 88 % von 1400 px = 1232 px | ca. 914 px, einzeilig |
| 1281 bis 1440 px | 50 px | 940 px | ca. 920 px, einzeilig |
| 1025 bis 1280 px | 44 px | 940 px | ca. 810 px, einzeilig |
| 768 bis 1024 px | `min(36px, 4vw - 1.5px)` (29 px bei 768, 36 px ab 938) | 75 % der Breite | einzeilig |
| bis 767 px | `min(28px, 7vw - 2px)` (25,5 px bei 393, 28 px ab 429) | volle Breite minus 20 px | bricht nach „&“ um |

- Auf dem Handy ist die erste Zeile (fett) das Maß: Sie füllt bei 26 px auf einem 390-px-Bildschirm bereits die
  Breite. Die Formel hält sie bis 320 px einzeilig, die zweite Zeile wird zu „mit Kamera- &“ / „Videoüberwachung“.
- Elementor rendert die Einheit „custom“ unverändert als CSS (`font-size: min(...)`), Zeilenhöhe in em, damit sie
  mitskaliert. Geprüft auf der Live-Seite bei 1920, 1600, 1441, 1440, 1366, 1281, 1280, 1100, 1025, 1024, 900, 768,
  430, 393, 375, 360 und 320 px: Zeile 2 beginnt überall mit „mit Kamera-“.

---

## „Fünf Unterschiede“ als Hover-Karten (16.10.2026)

- Die fünf Zeilen sind jetzt Klone der Karten aus dem Startseiten-Abschnitt „Warum immer mehr KMUs …“: 4 % weiße
  Fläche, 2-px-Rahmen in Weiß (40 %), Radius 24 px; beim Hover gelber Rahmen, dunkler Hintergrund, gelber Glow und
  Vergrößerung auf 105 % (Elementor-Container-Einstellungen, kein eigenes CSS).
- Aufbau je Karte wie auf der Startseite: Icon-Kachel, Überschrift, Text und darunter die fette Box mit dem
  Schmerzpunkt. Die gelbe Versprechen-Zeile ist dafür entfallen. Texte gekürzt (Text ca. 20 bis 27 Wörter,
  Box ein Satz).
- Kartenspalte 900 px breit, mittig; Tablet und Handy volle Breite. Auf dem Handy stapelt sich die Karte wie auf der
  Startseite: Kachel zentriert oben, Text zentriert darunter.

---

## Produktbilder: Kameras freigestellt (16.10.2026)

- Quelle: fünf Produktfotos (TP-Link VIGI) auf weißem Grund, 447 bis 1000 Pixel Kantenlänge. Ein sechstes Bild war
  ein Handy-Screenshot derselben Bullet-Kamera und wurde nicht verwendet.
- Ablauf: vierfach hochskaliert (Real-ESRGAN „general-x4v3“, CPU), dann freigestellt mit rembg. Die Maske ist die
  Vereinigung aus u2net und isnet-general-use: isnet schneidet weiße Halterungen weg, u2net hält sie, zusammen
  bleiben Antennen und Halterungen vollständig. Reinweiße Pixel außerhalb der Kante werden zusätzlich transparent
  gesetzt, Kante leicht geglättet.
- Ausgabe: 1600 × 1200 PNG mit Transparenz, Kamera mittig mit 8 % Rand, 0,3 bis 0,9 MB je Datei
  (`assets/img/produkte/kamera-1.png` bis `-5.png`). WordPress liefert im Slider die Größe „large“ (1024 px).
- Live geprüft: fünf Slides, alle Bilder geladen, keine JS-Fehler, Alt-Texte gesetzt. Werkzeuge:
  `tools/upscale_sr.py` (Modell „general“), Freistell-Skript `tools/produkt_freistellen.py`.

---

## „Fünf Unterschiede“ zweispaltig mit Sticky-Text und Glas-Logo (16.10.2026)

- Aufbau exakt wie der Startseiten-Abschnitt „Warum immer mehr KMUs …“: Zeile mit zwei Spalten (40 % Text, 60 %
  Karten, `align-items: flex-start`), linke Spalte mit Elementor-Pro-Sticky „oben“, „an Eltern-Container“ (Sticky
  endet mit der Zeile, also mit der letzten Karte und dem Button), aktiv für Widescreen, Desktop und Laptop wie auf
  der Startseite. Zwischen 1025 und 1280 px zwei Spalten ohne Sticky (wie dort), ab 1024 px abwärts untereinander
  mit zentriertem Text.
- Glas-Logo: Hintergrund-Overlay der Zeile (Bild `Frame-2147224855.png`, Mediathek-ID 516, links, 50 % Breite,
  Maus-Effekt), Deckkraft 50 % wie auf der Startseite. Auf Tablet und Handy Deckkraft 0, da nur für den Computer
  gewünscht.
- Nicht übernommen: Das gelbe Lichtschein-Overlay des Startseiten-Abschnitts (`2.png`) ist dort nicht sichtbar, weil
  die Klasse `shadeup` das Overlay-Pseudo-Element auf einen 30-px-Streifen reduziert. Auf dieser Seite würde es
  voll durchscheinen und vom Original abweichen.
- Prüfung in der Vorschau und live, ausgeloggt: 1920 und 1440 px: Textspalte wird beim Scrollen `position: fixed`
  (oben bündig, wie auf der Startseite) und am Ende der Zeile `absolute`, Unterkante gleich Unterkante der Zeile;
  keine Überlappung mit den Karten. 1280 px: zwei Spalten, kein Sticky. 1024, 768, 393 px: untereinander,
  Überschrift zentriert, Overlay aus, keine Überbreite, keine JS-Fehler.

---

## Kontaktformular auf der Seite (16.10.2026)

- Neues Gravity-Forms-Formular „Anfrageformular Kamerasysteme“ (ID 4), erzeugt als Export von „Anfrageformular (1)“
  (ID 2), angepasst und über **Import/Export → Formulare importieren** als neues Formular eingespielt. Die Formulare
  1 und 2 wurden danach erneut exportiert und mit dem Stand davor verglichen: identisch.
- Änderungen gegenüber dem Original: ein Feld „Wie lautet dein Name?“ statt Vor- und Nachname (volle Breite),
  „Wie viele Gebäude sollen überwacht werden?“ mit 1 / 2 / 3 / >3 statt der Türen-Frage, die Frage „Wie organisierst
  du deine Zugänge aktuell?“ entfällt. Versteckte UTM-Felder, Bereich (Privat/Geschäftlich) und Mitarbeitende mit
  ihrer Bedingung bleiben.
- Bestätigungen wie im Original (Standard → Seite „Termin“ 3617, „LQ form“ → Seite „Termin Gebucht“ 823). Im
  Query-String wird `first_name` jetzt mit dem ganzen Namen gefüllt, `last_name` entfällt. Die LQ-Regeln zum
  Türen-Feld (1–5, 6–15, Noch unsicher) entfallen, weil es das Feld nicht mehr gibt; Privat und Mitarbeitende
  1–10 / 11–50 wirken weiter. Benachrichtigung unverändert an anfragen@provision-infra.de, Betreff enthält den
  neuen Formulartitel.
- Einbindung: eigene Seite „Kontakt Kamerasysteme“ (ID 4371, /kontakt-kamerasysteme/), angelegt per REST als
  Entwurf, Inhalt über den Elementor-Editor gespeichert, dann veröffentlicht. Inhalt ist der Abschnitt der Seite
  /kontakt (Elementor-Daten in `elementor/quelle-kontakt.json`, nur gelesen): Überschrift, Text (kameraspezifisch),
  Essential-Addons-Widget „Gravity Form“ mit Formular 4 und der Klasse `cs-landeseiten-form`, Mindesthöhe 100 vh.
  Template „default“ wie /kontakt, Yoast noindex/nofollow wie /kontakt. Alle vier Buttons der Kamera-Seite
  verlinken auf diese Seite. Weil die URL „kontakt“ enthält, feuern dort dieselben Tag-Manager-Events wie auf
  /kontakt (Google-Ads-Conversion d6XM…, Meta „ViewContent“).
- Schritt-für-Schritt-Darstellung: Die Kontaktseite nutzt das Website-Modul „Landeseiten Forms“ (Eintrag „Kontakt
  test“, ID 2459, für Formular 2). Für Formular 4 wurde dieser Eintrag mit der Duplizieren-Funktion kopiert
  (Eintrag „Kontakt Kamerasysteme“, ID 4368) und nur das Formular umgestellt; alle 38 übrigen Einstellungen
  (Übergang „Reveal“, 800 px, Farben, Schriftgrößen, Button-Texte) sind identisch. Die Einträge 2459 und 828
  wurden vorher und nachher ausgelesen und sind unverändert.

---

## Link-Vorschau / Open Graph (16.10.2026)

- Befund: Yoast gab als `og:image` das erste Bild im Inhalt aus, das Header-Logo mit 258 × 60 Pixel. Messenger
  ignorieren so kleine Bilder, deshalb zeigte WhatsApp nur den Link. Die `og:description` war ein Textauszug der Seite.
- Lösung: Schlussbild des Hero-Videos (Tür und Kameras) als 1200 × 630 JPEG (`assets/img/og-kamerasysteme.jpg`,
  46 KB, Mediathek-ID 4376) in Yoast als Facebook- und X-Bild der Seite hinterlegt, dazu Vorschau-Titel und
  -Beschreibung sowie die Meta-Description. Gesetzt über den Yoast-Datenspeicher des Block-Editors
  (`setFacebookPreviewImage`, `setFacebookPreviewTitle`, `setFacebookPreviewDescription`, `updateData`), danach
  Seite gespeichert; Werte nach Neuladen bestätigt.
- Live geprüft, auch ohne Cache-Umgehung: `og:image` 1200 × 630 mit `og:image:width/height`, `twitter:image`,
  Bild per HTTP 200 als image/jpeg (26 KB nach Imagify). Ein Video lässt sich in Link-Vorschauen nicht abspielen;
  `og:video` würde WhatsApp ignorieren und wurde nicht gesetzt.

---

## Hero: Kameras über der Headline, Produktslider, Glas-V am Handy (16.10.2026)

- Kameras: Elementor skaliert das Hintergrundvideo immer auf die Hero-Höhe (16:9, mittig). Die Kameras liegen im Bild
  bei 16 bis 27 % der Höhe und standen damit hinter der ersten Headline-Zeile. Lösung: Hero-Innenabstand oben 280 px
  statt 200 px, unten 20 px statt 100 px, damit die Hero-Höhe am Desktop gleich bleibt (1025 px) und der
  Videoausschnitt sich nicht verschiebt. Laptop und Tablet: oben 220 px statt 150 px. Gemessen bei 1920, 1600, 1536,
  1441, 1440, 1366, 1280, 1100, 1024 und 768 px: Unterkante der Kameras liegt überall über der Headline (Abstand
  2 bis 40 px), Oberkante unter der Menüleiste.
- Produktslider: `pause_on_hover` und `pause_on_interaction` auf „nein“, damit die Bilder am Computer auch dann
  weiterlaufen, wenn die Maus darüber steht oder ein Pfeil geklickt wurde. Autoplay (5 s) und Endlosschleife waren
  bereits wie bei den Kundenstimmen gesetzt; die Kundenstimmen bleiben unverändert.
- Glas-V am Handy: Overlay der Karten-Zeile wie auf der Startseite oben mittig, „contain“, Deckkraft 0,64. Tablet
  weiterhin ohne.

---

## Hero: Schloss neben statt hinter der Headline (16.10.2026)

- Befund: Seit die Headline größer ist und „mit Kamera- & Videoüberwachung“ in einer Zeile steht, endete die zweite
  Zeile am Desktop hinter dem leuchtenden Schloss im Video (bei 1920 px Text bis 1385 px, Schloss ab 1210 px).
- Warum „Schloss unter der Headline“ nicht geht: Im Videobild liegen Kameras und Schloss nur 7 % der Bildhöhe
  auseinander (bei 1920 px etwa 75 px), die zweizeilige Headline ist 130 bis 160 px hoch. Beides passt nicht zwischen
  Kameras (oben) und Schloss (unten), bei keiner Videogröße.
- Erster Versuch (verworfen): Video ab 1441 px um 200 px nach rechts verschoben. Dadurch rückte die Tür zu weit nach
  rechts, Rückmeldung des Kunden. Zurückgenommen.
- Lösung ab 1441 px: Headline 52 px statt 64 px (bei 1536 px endet die Zeile sonst hinter dem Schloss; 52 px ist das
  Maximum). Video unverändert an seinem Platz.
- Lösung 1025 bis 1440 px: kleine Verschiebung des Videobilds per Custom-CSS des Hero, linke Kante per Maske weich
  ausgeblendet. 1281 bis 1440 px `746px - 50vw` (26 bis 106 px), 1025 bis 1280 px `max(0, 645px - 50vw)`
  (5 bis 132 px). Elementor zentriert das Video mit `translate(-50%, -50%)`, die Regel ergänzt nur den Versatz.
  Tablet und Handy unverändert.
- Live gemessen: Schloss beginnt 14 bis 36 px rechts vom Textende (1281 bis 1920 px), Kameras zwischen Menüleiste
  und Headline, Tür bei 1441 bis 1920 px komplett im Bild (rechte Kante 1467 bis 1766 px).

---

## Terminbuchung Kamerasysteme über Calendly (16.10.2026)

- Calendly-Termintyp „Telefonisches Erstgespräch Kamerasysteme“ (30 Minuten) existiert im Konto provision-infra,
  Slug `telefonisches-erstgesprach-kamerasysteme` (ohne ä). Über die öffentliche Profil-Schnittstelle von Calendly
  ermittelt, Buchungsseite liefert HTTP 200.
- Zwei neue Seiten als Kopien der bestehenden Terminseiten, nur der Calendly-Link ist getauscht (Elementor-Daten der
  Originale in `elementor/quelle-termin.json` und `quelle-termin-gebucht.json`, Ausgabe des Composers in
  `termin-kamerasysteme.elements.json` und `termin-gebucht-kamerasysteme.elements.json`, Link in `medien.json`):
  „Termin Kamerasysteme“ (ID 4391, /termin-kamerasysteme/) und „Termin Gebucht Kamerasysteme“ (ID 4392,
  /termin-gebucht-kamerasysteme/). Template „default“, Yoast noindex/nofollow wie die Originale. Das Widget übernimmt
  wie bisher `first_name` und `email` aus der URL in Calendly.
- Formular 4 „Anfrageformular Kamerasysteme“: Standard-Bestätigung → Seite 4391, „LQ form“ → Seite 4392 (über die
  Bestätigungs-Einstellungen im Formular-Editor). Formulare 1 und 2 erneut per Export verglichen: unverändert. Die
  Seiten „Termin“ (3617) und „Termin Gebucht“ (823) sind unverändert.
- Tracking: Beide neuen URLs enthalten „termin“ bzw. „termin-gebucht“, die Tag-Manager-Auslöser (Google-Ads-Conversion,
  Meta „Lead“, Meta „SubmitApplication“) greifen also wie beim Original.
- Weiterleitung nach der Buchung (18.10.2026 im Calendly-Konto nachgesehen, nur gelesen, nichts gespeichert): Beide
  Termintypen stehen unter „Bestätigungsseite“ auf „An externe Site weiterleiten“ mit der URL
  `https://provision-infra.de/danke/`, „Ereignisdetails an die weitergeleitete Seite übergeben“ ist bei beiden aus.
  Der Kamera-Termin ist damit identisch zum Schließsysteme-Termin eingestellt, es war keine Änderung nötig. Die Seite
  /danke/ ist allgemein formuliert („Wir freuen uns darauf, dich im Gespräch kennenzulernen“), der Tag-Manager-Auslöser
  „URL enthält danke“ (Meta „Schedule“) greift für beide Termine gleich.
- Einziger Unterschied zwischen den beiden Termintypen (nicht geändert): Beim Schließsysteme-Termin sind
  E-Mail-Erinnerungen „1 Stunde vor dem Ereignis“ aktiv, beim Kamera-Termin stehen sie auf „Aus“. SMS-Erinnerung
  (10 Minuten vorher), E-Mail-Bestätigung, Absage-E-Mail und der Workflow „Terminbestaetigung“ sind bei beiden gleich.


## Neuer Seitenaufbau nach dem Vorbild der Startseite (20.10.2026)

Reihenfolge jetzt (Stand 20.10. abends): Hero, Logo-Rahmen mit drei Punkten, Was ohne Kameras passiert (Glas-Logo,
Pain-Karten), Kundenstimmen, Stell dir mal vor, Und genau das wird möglich, So arbeiten wir, Ablauf, Gründer, Technik,
Standort, FAQ, Partner, Footer.
Alle Texte überarbeitet (kürzer, ohne Gedankenstriche, ohne Dreiergruppen und Floskeln); Kundenstimmen, Gründer, Standort
und Partner bleiben wörtlich die Startseiten-Bausteine.

- **Logo-Rahmen + drei Punkte:** Kopie des Startseiten-Abschnitts unter dem Hero (Zeile mit Rahmen und drei Icon-Zeilen).
  Im Rahmen statt des Vimeo-Films das Header-Logo (Mediathek-ID 407) mit Link zur Startseite; Rahmen mindestens 320/240/190 px
  hoch (Computer/Tablet/Handy). Anker `digitalen` liegt auf diesem Abschnitt, damit der erste Menüpunkt weiter funktioniert.
- **Pain-Karten:** fünf Karten im Format der Startseite („… wenn“, Verlauf, Folge-Box), X-Symbol der Startseite, letzte Karte
  mit Hinweiszeile (Vorlage: fünfte Startseiten-Karte, Rahmen und Hintergrund an die anderen angeglichen). Einleitung 20 px
  (Laptop 19, Tablet 18, Handy 17). Sticky-Text, Hover-Rahmen und Glas-V unverändert, erneut gemessen (1920/1440 sticky,
  Hover: Rahmen rgb(251,201,27), Glow 24 px).
- **So arbeiten wir:** Kopie des schwebenden Teils („… installiert dir genau das, damit du“) als eigener Abschnitt.
- **Stell dir mal vor:** Die Startseite zeichnet Rahmen, Icons und Leuchtlinie der acht Kästen in acht Lottie-Dateien
  (je 1,2 MB, Schloss und Griff als eingebettete Bilder) an festen Positionen; Text und Rahmen laufen dort je nach Breite
  und Textlänge auseinander (auf der Startseite bei 1440 px bis zu 76 px). Für die Kameraseite bekommen die Kästen Rahmen,
  Icon und Aufleuchten selbst (Vorlage: Handy-Kasten der Startseite), die gelbe Linie zum Kamerakopf zeichnet ein Skript
  (`tools/kamera-linien.html`) als SVG-Pfad von der tatsächlichen Kastenkante zur Kamera: erster Kasten leuchtet beim
  Erscheinen, Hover wechselt Kasten und Linie, Verlassen schaltet nach 120 ms zurück; Resize und Größenänderung der
  Kamera (ResizeObserver) ziehen die Linie nach. Das Hover-Skript der Website im Footer findet auf der Kameraseite keine
  `data-lottie-target`-Elemente und bleibt untätig. Die Kamera in der Mitte ist eine selbst erzeugte Lottie-Datei
  (tools/kamera_lottie_erzeugen.py: Produktbild 3 als eingebettetes PNG, Schwenk ±6°, Schweben, blinkende LED,
  Lichtschein; 210 KB, Mediathek-ID 4449), Trigger „im Sichtbereich“, Endlosschleife; außerhalb des Sichtbereichs pausiert
  Elementor sie. Gemessen (Linie, Kamera, Kästen in Spaltenbreite): 1920, 1440, 1280, 1024, 768; Handy: acht Kästen
  untereinander, Kamera 280 px breit darunter.
- **Und genau das wird möglich:** Kopie des Startseiten-Abschnitts mit neuen Hintergrundbildern: Startseiten-Grafik, die
  Person per Freisteller (rembg u2net) in eine dunkle Kapuzen-Silhouette mit schwachem grünem Lichtsaum umgesetzt
  (tools/einbrecher_silhouette.py; Mediathek-IDs 4450 Computer, 4451 Handy, je 240 KB JPEG). Darüber ein HTML-Element, das die
  Hintergrund-Geometrie nachbildet (Computer/Tablet: cover, mittig; Handy: contain, unten) und zwei Bullet-Kameras aus
  den Produktbildern (IDs 4446/4447) über der Tür und über der Silhouette platziert: Schwenk ±4° (7 s bzw. 8 s), rote
  LED blinkt (1,3 s). Textkasten liegt über der Kamera-Ebene (z-index). Gemessen in allen Breiten; bei 585 bis 768 px
  greift die Mindesthöhe 1000 px der Startseite.
- **Partner** stehen jetzt nach dem FAQ, Standort mit Erstgespräch vor dem FAQ.
- **Headline:** „Wir schützen dein Unternehmen“; Handy-Formel `min(28px, 5.9vw - 2px)`, damit die fette Zeile bei 360 bis
  430 px einzeilig bleibt (bei 393 px: 21,2 px, zwei Zeilen insgesamt).
- **Aufräumen:** acht testweise hochgeladene Linien-Lotties und eine Testdatei wieder aus der Mediathek gelöscht
  (IDs 4437 bis 4445). Neu in der Mediathek: 4446 bis 4451 (Kameras, Kamera-Animation, zwei Szenenbilder).
- Prüfung auf der Live-Seite (Playwright, Chromium): keine horizontale Verschiebung bei 1920/1440/1280/1024/768/393 px,
  keine JavaScript-Fehler, Reihenfolge der 22 Abschnitte wie geplant, Logo-Link auf die Startseite, Animationen laufen
  (Kamera-Lottie im Sichtbereich, Szene-Kameras per CSS), Hover-Zusammenspiel der Kästen in allen Desktop-Breiten.

## Zweite Runde nach Rückmeldung am Handy (20.10.2026)

- **Icons:** Alle Icon-Kacheln dunkel mit gelbem Symbol wie die Startseiten-Icons. Die fünf Kamera-Icons neu als SVG mit
  dunkler Kachel (Verlauf, gelber Schein unten, feiner Rand, Strich 5 px) erzeugt und hochgeladen (IDs 4461 bis 4465,
  `elementor/icons.json`); die gelben Vorgänger (4318 bis 4322) gelöscht. Elementor bettet die SVGs inline ein; die
  Verlaufsdefinitionen tragen in allen fünf Dateien dieselben IDs und sind identisch, deshalb stört die Mehrfachdefinition nicht.
- **Einleitung des Glas-Abschnitts:** „Fünf Situationen, die jeden Betrieb treffen können. Ohne Kameras passiert Folgendes,
  wenn …“ (konkreter, führt weiter in die Karten „… nachts jemand über den Zaun steigt, …“).
- **„So arbeiten wir“ am Handy grau:** Ursache war die aus dem Startseiten-Abschnitt übernommene Zusatzregel, die bei
  höchstens 767 px die oberen 100 px mit einem Verlauf abdunkelt (dort Übergang vom Hero). Die Überschrift stand darunter.
  Regel für diesen Abschnitt entfernt, zusätzlich 30 px Abstand oben auf Tablet und Handy. Geprüft bei 393, 768, 1440 px.
- **Lichtschein um die Kamera:** Der in die Lottie-Datei eingebettete Schein wurde an der Bühnenkante (360 x 520) abgeschnitten
  und wirkte kantig. Jetzt ohne Schein in der Datei (109 KB statt 210 KB, Mediathek-ID 4460, alte Datei 4449 gelöscht); der
  Schein ist ein weicher CSS-Schatten auf dem SVG (`drop-shadow` 26 px und 70 px, gelb), der der Kamerakontur folgt und
  nicht beschnitten wird. Gilt am Computer und am Handy.
- **Szene „Und genau das wird möglich“:** die beiden eingefügten Bullet-Kameras entfernt (Wunsch), Silhouette bleibt.
  Zugehörige Mediendateien 4446/4447 gelöscht.
- **Animationen gegen die Startseite geprüft** (Playwright, 393 und 1440 px, langsames Durchscrollen): Einblend-Animationen
  der Elementor-Elemente laufen (übrig bleiben nur Elemente in ausgeblendeten Varianten, genau wie auf der Startseite),
  `floating`-Animation (3 s) und Glas-Optik (`backdrop-filter: blur(20px)`) der schwebenden Kästen kommen aus dem
  seitenweiten CSS und greifen auch hier, Sticky-Text (Computer), Zähler, beide Slider mit Autoplay, Ablauf-Lottie
  (scrollgebunden, Computer), Hover-Rahmen der Karten, Kamera-Lottie (läuft im Sichtbereich, pausiert außerhalb),
  Leuchtlinie und Aufleuchten der Kästen (Computer/Tablet). Keine JavaScript-Fehler, keine horizontale Verschiebung.

## Dritte Runde nach Rückmeldung am Handy (20.10.2026)

- **Box „Genau daraus ist ProVision Infra entstanden“ unten abgeschnitten:** Der Abschnitt der Startseite hat am Handy kein
  Polster nach unten; auf der Kameraseite folgt der Technik-Slider mit dem Verlaufsstreifen (`shadeup`), der den unteren Rand
  und den gelben Schein der Box verdeckte (auf der Startseite folgt der Partner-Abschnitt ohne Streifen). Jetzt 40 px Abstand
  am Handy, 60 px am Tablet. Rest des Abschnitts unverändert.
- **Leuchtlinie begann mitten im ersten Kasten:** Die Linie wurde beim Erscheinen des Abschnitts gezeichnet, während der erste
  Kasten noch mit `fadeInLeft` hereinglitt; gemessen wurde seine Zwischenposition (bei 1536 px 54 px zu weit links). Das
  Skript wartet jetzt, bis die Einblend-Animation des Standard-Kastens beendet ist (`getAnimations`, Rückfall nach 5 s), und
  legt die aktuelle Linie nach jedem `animationend` eines Kastens neu. Geprüft: Linienstart exakt an der Kastenkante bei
  1920, 1536, 1440, 1366, 1024 und 768 px (Abweichung 0 px); keine Linie kreuzt einen anderen Kasten (zwölf Breiten von
  768 bis 1920 px, alle acht Kästen).
- **Logo im Rahmen:** 88 % der Rahmenbreite (Tablet 72 %, Handy 86 %). Zwei Hürden: Das Bild-Element steckt wegen des Links in
  einem `<a>` und schrumpft als Flex-Kind des zentrierten Rahmens auf die natürliche Bildbreite, die Breite wird deshalb per
  eigenem CSS auf dem Element gesetzt. Und die einzige Logodatei der Website (Header, Mediathek-ID 407) ist nur 258 x 60 px
  groß; ein größeres Logo wäre unscharf. Deshalb mit Real-ESRGAN (`realesr-animevideov3`, gut für flächige Grafik) auf
  1032 x 240 px vervierfacht, Alpha getrennt skaliert, als PNG hochgeladen (ID 4479). Kein größeres Logo in der Mediathek
  vorhanden (Suche nach „logo“, „ProVision-Infra-GmbH“; nur Partnerlogos).
- **Schärfe:** Szenenbild (Computer) mit Real-ESRGAN `realesr-general-x4v3` in Kacheln vervierfacht, auf 4800 x 2208
  verkleinert und leicht nachgeschärft, als WebP (106 KB, Mediathek-ID 4473; WordPress legt zusätzlich eine 2560-px-Kopie
  „-scaled“ an, die Seite nutzt die volle Datei). Handy-Variante 2552 x 2208 (90 KB, ID 4474). Kamera-Ausschnitt des
  Produktbilds 3 ebenso auf 880 x 1511 hochgerechnet und als WebP mit Transparenz (60 KB) in die Lottie-Datei eingebettet
  (ID 4472, 80 KB); die Ebene ist auf 30,68 % skaliert, Geometrie und LED-Position unverändert. Alte Dateien (4450, 4451,
  4460) gelöscht. Hochrechnen: `tools/kamera_lottie_erzeugen.py` liest `assets/img/produkte/kamera-3-scharf.webp`.

## SEO-Optimierung (20.10.2026)

Texte unverändert bis auf kleine Ergänzungen, alles am 20.10. abends geprüft (Lighthouse 12 lokal, Playwright 1440/393 px).

- **Titel und Beschreibung (Yoast):** Titel `Kamera- & Videoüberwachung für Unternehmen | ProVision Infra` (60 Zeichen, vorher
  „Kamera- & Videoüberwachung - ProVision“), Meta-Beschreibung mit Region (151 Zeichen, vorher 180 und damit abgeschnitten),
  Fokus-Keyphrase „Videoüberwachung für Unternehmen“, Seite als Cornerstone markiert. Vorschau-Titel für Facebook/X trugen noch
  „dein Gebäude“ (alte H1), jetzt „Wir schützen dein Unternehmen mit Kamera- & Videoüberwachung“ mit der neuen Beschreibung.
  Werte: `elementor/seo.json`. Canonical, `index, follow`, Sitemap-Eintrag, Weiterleitungen (http, www, ohne Schrägstrich →
  301 auf die Seite) und robots.txt waren bereits in Ordnung; Kontakt- und Terminseiten bleiben `noindex`.
- **Überschriften:** Die Startseite setzt Abschnittsüberschriften als `<div>`; hier sind es jetzt echte Überschriften:
  h2 für „Solange nichts passiert …“, „Stell dir mal vor …“, „Mit Kamera- und Videoüberwachung … teure Schäden verhindern“,
  „So arbeiten wir“, „Ablauf der Zusammenarbeit“, „Hier findest du ProVision Infra“, „Unsere Partner“; h3 für die fünf Schritte
  (vorher h6), „Genau daraus ist ProVision Infra entstanden“ und die FAQ-Fragen (vorher `<p>`); Fließtext in
  Überschriften-Widgets (Vorzeile, Kästen „So arbeiten wir“, Bewertungszeile) als `<p>`. Aussehen identisch: alle
  berechneten Stile (Größe, Gewicht, Zeilenhöhe, Farbe, Abstände) vor und nach der Umstellung verglichen, bei 1440 und 393 px
  keine Abweichung. Lighthouse „Reihenfolge der Überschriften“ besteht jetzt.
- **Kleine Textergänzungen (Suchbegriffe):** FAQ „Wie lange dauert die Installation einer Videoüberwachung?“, „Kann ich die
  Kamerabilder auf dem Handy sehen?“, „Was kostet eine Videoüberwachung für mein Unternehmen?“, neue siebte Frage zur Region
  (Bad Bevensen, Hamburg, Hannover, Niedersachsen, bundesweit); Schritt 3 heißt „Planung deines Kamerasystems“ (das Wort
  „Kamerasystem“ kam trotz der Adresse /kamerasysteme/ nicht vor).
- **Strukturierte Daten:** Yoast liefert WebPage, Breadcrumb, WebSite. Dazu kommen jetzt `LocalBusiness` (Firmendaten aus dem
  Impressum: Adresse, Telefon, Öffnungszeiten, Einsatzgebiet, Social-Profile) und `Service` (Kamera- und Videoüberwachung für
  Unternehmen, Anbieter, Einsatzgebiet) als JSON-LD im Abschnitt „Steuerung Hintergrundvideo“, sowie `FAQPage` mit den sieben
  Fragen, die das FAQ-Akkordeon selbst ausgibt (Option „FAQ Schema“ des Widgets; Antworten ohne den überflüssigen `span`).
  Alle vier JSON-LD-Blöcke sind gültig. Der `Product`-Block mit der Bewertung stammt vom ProvenExpert-Siegel (seitenweit).
- **Bilder:** Eigene Medien haben Alt-Texte (Logo, Produktbilder). Das Footer-Logo (Startseiten-Datei ohne Alt-Text) hatte als
  Link keinen Namen; jetzt eigene Kopie der Datei mit Alt-Text (Mediathek-ID 4492, `medien.json: footer_logo`).
- **Ladezeit:** Am Computer wurde auch das ausgeblendete Handy-Video (1,5 MB) geladen; das Steuerskript nimmt dem Block
  Autoplay und Vorladen, solange er unsichtbar ist (bei Größenänderung startet das Video nach). Am Handy ist das größte
  sichtbare Element das Standbild hinter dem Videoblock; ein Preload-Hinweis am Seitenanfang (nur bis 767 px) lässt den
  Browser es sofort laden (Start nach 0,7 s statt 1,8 s, als „erkennbar und priorisiert“ gewertet). Lighthouse (lokal, gedrosselt,
  Schwankung einige Punkte): Handy 39 → 47 Punkte, blockierende Zeit 1,6 s → 0,8 s; Computer 78 → 82; SEO 100, Barrierefreiheit
  94 → 95. Der große Rest kommt aus seitenweiten Teilen (Tag Manager, Meta-Pixel, ProvenExpert, BugHerd-Skript mit Fehlermeldung,
  Startseiten-Hintergrundbilder als PNG, Hero-Video als größtes Element am Handy) und wurde nicht angefasst.
- **Geprüft nach dem Speichern:** Titel, Meta, OG/Twitter, Canonical, Überschriftenfolge, JSON-LD, Preload-Link, Videos
  (Computer: nur 4k-Video, Handy: nur Handy-Video), keine JavaScript-Fehler, Seiteneinstellungen unverändert.

## Eigenes Header-Menü (24.10.2026)

- Die Kopfleiste nutzte das seitenweite Menü „Main“ (erster Eintrag „Mit digitalen Schlüsseln Kosten sparen“, alle Links auf
  die Startseite). Da das Menü auch die Startseite bedient, wurde es nicht geändert, sondern ein eigenes WordPress-Menü
  „Kamerasysteme Header“ angelegt (ID 17, Slug `kamerasysteme-header`, per REST `wp/v2/menus` und `wp/v2/menu-items`;
  `medien.json: menue_header`). Das Nav-Menü-Widget der Kopfleiste (2a487ab) zeigt auf dieses Menü; Aussehen, Abstände und
  Handy-Menü (Hamburger) bleiben die der Startseite, weil es dasselbe Widget mit denselben Einstellungen ist.
- Einträge: „Durch Videoüberwachung teure Schäden verhindern“ → `/kamerasysteme/#moeglich`, „So arbeiten wir zusammen“ →
  `/kamerasysteme/#arbeitsweise`, „Über uns“ → `/kamerasysteme/#Über`, „FAQ“ → `/kamerasysteme/#FAQ`. Absolute Pfade wie beim
  Original (`/#digitalen`), damit Elementors sanftes Scrollen greift und die Links auch von anderen Seiten funktionieren.
- Geprüft bei 1024, 1280, 1440, 1920 und 393 px: alle vier Einträge in einer Zeile, keine horizontale Verschiebung; Klick auf
  jeden Eintrag scrollt zum richtigen Abschnitt (Abschnittsoberkante am oberen Rand, bei 1280/1440 um die 25 px des
  Verlaufsstreifens darüber, wie beim Original); am Handy öffnet der Hamburger das Menü mit den neuen Einträgen. Keine
  JavaScript-Fehler. Die Startseite zeigt weiterhin ihr Menü „Main“ mit den alten Einträgen (HTML verglichen).

## Debugging in drei Runden (24.10.2026)

Geprüft wurden die Kameraseite und ihre drei Unterseiten (Kontakt, Termin, Termin gebucht): Optik auf zwölf Breiten
(320, 360, 393, 768, 834, 1024, 1280, 1366, 1440, 1536, 1920, 2560 px), Bedienung (Menü, FAQ, Slider, Hover, Leuchtlinie,
Tastatur), Inhalte (Rechtschreibung, Schreibregeln, Links), Sicherheit (nur lesende Prüfungen) und Ladezeit (Lighthouse 12).
Runde 1: Bestandsaufnahme mit Skripten und Sichtprüfung aller Abschnitte. Runde 2: Korrekturen, danach alles erneut.
Runde 3: fünf weitere Breiten, Abschnitts-Screenshots bei 360 und 1536 px, Endkontrolle von Reihenfolge, SEO-Kopf und Menüs.

### Behoben

- **Erzwungene Zeilenumbrüche** im Text unter „Und genau das wird möglich“ (aus der Startseitenvorlage übernommen) erzeugten
  am Handy und Tablet abgehackte Zeilen; Text läuft jetzt frei.
- **Hero-Button am Handy:** Schrift 11 px, jetzt 12 px (ab 360 px Breite einzeilig, bei 320 px zwei zentrierte Zeilen).
- **Gedankenstriche** im Gründertext (Startseitentext, hier Kopie): zwei Stellen umformuliert, Inhalt gleich.
- **FAQ-Überschrift** am Computer brach mit „Infra“ allein in der dritten Zeile; „ProVision Infra“ bleibt jetzt zusammen.
- **Footer-Menü am Handy:** der lange erste Eintrag brach linksbündig um, jetzt zentriert.
- **Slider-Punkte** (6 px) als Tap-Ziel zu klein: unsichtbare Trefferfläche 24 px, Aussehen gleich.
- **Unscharfe Kleinbilder** auf Handys mit hoher Pixeldichte: Google-Logo (68 px) und Sternenleiste (83 px) der Startseite durch
  vierfach hochgerechnete Kopien mit Alt-Text ersetzt (Mediathek 4525, 4526; Transparenz getrennt skaliert).
- **Footer-Menü ausdrücklich gesetzt:** Die Footer-Menü-Widgets der Startseite verweisen auf ein nicht vorhandenes Menü
  („karriere-menu“); WordPress zeigt dann das alphabetisch erste Menü mit Einträgen. Auf der Kameraseite ist jetzt das
  Kamera-Menü fest eingetragen, und das Menü heißt „Menü Kamerasysteme (Header)“, damit es hinter „Main“ einsortiert wird und
  die Startseite nicht beeinflusst (Slug `menue-kamerasysteme-header`).

### Geprüft und in Ordnung

- Keine horizontale Verschiebung, keine abgeschnittenen Texte, keine fehlenden Bilder, keine JavaScript-Fehler aus eigenem
  Code auf allen Breiten; Rechtschreibprüfung (Deutsch) ohne Fehler, keine Platzhalter; alle Links erreichbar (Facebook
  antwortet nur echten Browsern, im Browser geprüft: Firmenseite); Anker der Menüs vorhanden; Menü, FAQ, beide Slider,
  Karten-Hover, Leuchtlinie und Tastaturreihenfolge funktionieren; Kontaktformular rendert (ohne Testversand), Calendly lädt.
- Sicherheit: HSTS mit Preload, nosniff, TLS 1.0/1.1 aus, XML-RPC, debug.log, .env und .git gesperrt, keine
  Verzeichnislisten, Nutzerliste über REST und ?author= gesperrt, Formular-REST nur mit Anmeldung, keine Cookies vor Einwilligung,
  kein Mixed Content, keine Inline-Event-Handler, eigene SVG- und Lottie-Dateien ohne Skripte, eigene Skripte verarbeiten keine
  Nutzereingaben; Kontakt- und Terminseiten `noindex`.
- Lighthouse nach den Korrekturen: Handy 43 Punkte (LCP 6,4 s statt 11 s), Barrierefreiheit 99 (vorher 94), SEO 100;
  Computer 94 (vorher 78), Barrierefreiheit 99.

### Offen, nur mit Zugriff auf die ganze Website zu lösen (Empfehlungen)

- **Footer der Startseite zeigt ein fremdes Menü:** Seit heute gibt es ein Menü „Lüneburg“ (nicht von mir angelegt). Weil die
  Footer-Widgets der Startseite auf das fehlende „karriere-menu“ verweisen, zeigt der Startseiten-Footer jetzt dieses Menü
  (Schließanlagen, Videoüberwachung, …) statt „Main“. Abhilfe: in den Footer-Widgets der Startseite das Menü „Main“ fest
  auswählen, oder das Menü „Lüneburg“ so umbenennen, dass es hinter „Main“ steht.
- **BugHerd-Skript** (Feedback-Werkzeug) lädt auf allen Seiten mit öffentlichem API-Schlüssel und wirft einen Konsolenfehler;
  für den Livebetrieb entfernen.
- **Spam-Schutz:** Honeypot des Kamera-Formulars einschalten (Anleitung, „Zwei Handgriffe“); Captcha nur bei Bedarf.
- **HTTP-Header:** Content-Security-Policy, X-Frame-Options (oder frame-ancestors), Referrer-Policy und Permissions-Policy
  fehlen seitenweit; `readme.html` und `license.txt` sind abrufbar, der Generator-Tag nennt WordPress- und Elementor-Version.
- **Benutzer:** Testbenutzer „claude-test“ (Administrator) löschen; für alle Administratoren Zwei-Faktor-Anmeldung.
- **Kleinigkeiten der Startseitenvorlage:** Sprungmarke „Zum Inhalt springen“ und der ProvenExpert-Link mit geringem Kontrast,
  ProvenExpert-Siegel als Tap-Ziel nur 20 px hoch, Hintergrund-PNGs der Startseite (1,6 MB), Kontakt- und Terminseiten ohne h1.

## SEO, zweite Stufe (24.10.2026)

Grundlage: die Yoast-Analyse der Seite (Fokus-Keyphrase „Videoüberwachung für Unternehmen“) und die Lighthouse-Messung.
Alle Texte bleiben inhaltlich gleich; es sind gezielte Ergänzungen.

- **Keyphrase an den Stellen, die zählen:** SEO-Titel beginnt jetzt damit (`Videoüberwachung für Unternehmen | ProVision Infra`,
  50 Zeichen, vorher wurde die Breite überschritten), Meta-Beschreibung gekürzt (141 Zeichen), Hero-Einleitung („… installiert
  Kamera- und Videoüberwachung für Unternehmen“), Fließtext unter „Und genau das wird möglich“, FAQ-Antwort zur Region, Alt-Text
  des Logos (Mediathek 4479). Yoast: Keyphrase-Dichte von 2 auf 8 Treffer bei 1562 Wörtern (grün), Titel grün.
- **Zwischenüberschriften:** FAQ heißt „Häufige Fragen zur Videoüberwachung für Unternehmen“; der Standort-Abschnitt trägt die
  Region als H2 („Videoüberwachung in Hamburg, Hannover und Niedersachsen“, lokale Suche) statt „Hier findest du ProVision Infra“.
- **Synonyme:** neuer kurzer Absatz unter „Technik, die wir verbauen“ (Überwachungskameras, Bullet-/Dome-/schwenkbare Kamera,
  Nachtsicht, Bewegungserkennung, Rekorder, App) und „Kameraüberwachung“ in der ersten FAQ-Antwort.
- **Ladezeit am Handy:** Hero-Video des Handy-Blocks neu kodiert (1920 x 1080, CRF 24, 504 KB statt 2560 x 1440 mit 1,5 MB;
  SSIM zur 4k-Quelle 0,999, Bildvergleich ohne sichtbaren Unterschied; Mediathek 4549, alte Datei 4342 gelöscht). Overlay-Bild des
  Gründer-Abschnitts als WebP (182 KB statt 696 KB, Mediathek 4545). Die drei Lichtschein-PNGs der Startseite bleiben: verkleinerte
  Kopien zeigten Streifen im Verlauf. Übertragene Datenmenge am Handy 4,6 MB → 3,1 MB, am Computer 6,7 MB → 3,5 MB.
- **Nicht umgesetzt, bewusst:** Keyphrase im Permalink (die Adresse /kamerasysteme/ bleibt), Keyphrase in mehr als zwei
  Zwischenüberschriften (wäre Schlüsselwort-Stopfen), Yoasts „Bindewörter“-Hinweis (für deutsche Texte wenig aussagekräftig).
- **Geprüft nach dem Speichern:** Titel, Beschreibung, OG, vier gültige JSON-LD-Blöcke, 13 H2, keine JavaScript-Fehler,
  Handy lädt nur das neue 1080p-Video, Gründer-Overlay aus dem WebP; Lighthouse SEO 100, Barrierefreiheit 99 (Handy und Computer).
- **Was nur du tun kannst, mit größter Wirkung:** Property in der Search Console und „Indexierung beantragen“; ein Link von der
  Startseite auf /kamerasysteme/ (Menü „Main“ oder ein Textlink, Ankertext „Videoüberwachung für Unternehmen“); Honeypot des
  Formulars einschalten.

## Google-Indexierung (26.10.2026)

- Search-Console-Property `https://provision-infra.de/` im Konto hey@provision-infra.de angelegt (URL-Präfix, nicht Domain:
  die Domain-Variante bräuchte einen DNS-Eintrag). Inhaberschaft automatisch über Google Tag Manager bestätigt; eine zweite
  Bestätigungsmethode (HTML-Tag in Yoast oder DNS) wäre sinnvoll, damit die Bestätigung nicht am Tag-Manager-Container hängt.
- Sitemap `sitemap_index.xml` eingereicht, Status „Erfolgreich“, 7 erkannte Seiten.
- URL-Prüfung der Kameraseite: „URL ist auf Google“, Seite indexiert; Verbesserungen erkannt: Produkt-Snippets (ProvenExpert),
  Rezensions-Snippets, Navigationspfade (Yoast), HTTPS. „Indexierung beantragen“ ausgelöst: „URL wurde einer bevorzugten
  Crawling-Warteschlange hinzugefügt“, damit Google den neuen Titel und die SEO-Änderungen zügig übernimmt.
- Ablauf technisch: echter Browser mit Google-Anmeldung (2-Faktor-Freigabe durch den Kunden), Steuerung über Befehlsdatei;
  der Direktlink zur URL-Prüfung liefert 404, der Weg über das Suchfeld der Property funktioniert. Browserprofil danach gelöscht.

## SEO, dritte Stufe: Suchabsichten (26.10.2026)

Grundlage: Google-Suggest-Auswertung zu 20 Ausgangsbegriffen (Datei `SEO-KEYWORDS.md`). Ergebnis: Wer nach Videoüberwachung
für Firmen sucht, fragt vor allem nach der Rechtslage (erlaubt, DSGVO, Hinweisschild, Mitarbeiter, Betriebsrat), nach Orten
(Betriebsgelände, Firmengelände, Gewerbegrundstück, Betriebshof, Lagerhalle, Eingangsbereich) und lokal (Lüneburg, Hamburg,
Hannover, „in der Nähe“).

- **Vier neue FAQ-Einträge** decken genau diese Absichten ab: Betriebsgelände und Mitarbeiter (berechtigtes Interesse,
  Hinweisschild, Mitarbeiterinformation, Betriebsvereinbarung, kamerafreie Räume), Speicherdauer (in der Regel 72 Stunden,
  länger nur mit Anlass), typische Bereiche (Einfahrt, Eingangsbereich, Parkplatz, Betriebshof, Lagerhalle, Gewerbegrundstück;
  Gehweg und Nachbargrundstück bleiben außen vor), Nachrüsten vorhandener Anlagen. Die Rechtsangaben sind allgemein
  gehalten und verweisen auf die Prüfung im Einzelfall. Das FAQ-Schema wächst automatisch mit (11 Fragen, gültig).
- **Lokal:** Standort-Text nennt den Sitz „Bad Bevensen bei Lüneburg“ (Impressum-Angabe), Lüneburg im Einsatzgebiet der
  Strukturdaten; LocalBusiness jetzt mit Geokoordinaten und Kartenlink (`elementor/geo.json`, Gebäudetreffer bei OpenStreetMap).
- **Meta-Beschreibung** mit „DSGVO-konform geplant“ und Lüneburg (153 Zeichen).
- **Geprüft nach dem Speichern:** Titel, Beschreibung, vier gültige JSON-LD-Blöcke, 11 FAQ-Fragen im Schema, keine
  JavaScript-Fehler; FAQ und Standort bei 393, 768 und 1440 px sauber.
- **Offen, nur mit Zutun des Kunden:** Preisrahmen für die Kosten-Frage, Hauptmenü-Eintrag „Videoüberwachung“ (Teaser und Footer-Link der Startseite sind seit
  27.10. gesetzt, siehe unten), Google Unternehmensprofil,
  Backlinks, zweite Bestätigungsmethode in der Search Console (Liste in `SEO-KEYWORDS.md`).

## Link von der Startseite (27.10.2026)

Freigabe des Kunden für genau drei Änderungen an der Startseite (ID 31); alles andere blieb unangetastet. Sicherung vorher
aus dem Elementor-Editor exportiert: `elementor/startseite-sicherung-2026-10-26.json` (23 Abschnitte, Seiteneinstellungen).

- **Teaser-Abschnitt „Videoüberwachung aus einer Hand“** zwischen „So kommst du zu deinem digitalen Zutrittssystem“ und
  „Der Gründer von ProVision Infra“: Kasten nach dem Vorbild des Standort-Kastens (Rahmen, Radius, Einblendung), Überschrift
  als h2, die zwei Sätze des Kunden, Button „Videoüberwachung für Unternehmen“ (Keyphrase als Linktext) auf `/kamerasysteme/`.
  Breite 820 px, auf Tablet und Handy volle Breite, Abstand 60/50/40 px nach oben und unten, Anker `#videoueberwachung`.
- **Footer-Zeile „Leistungen: Schließsysteme | Videoüberwachung“** neben Datenschutz, Impressum, AGB (Kopie der
  Rechtsliste). Auf dem Handy steht „Leistungen:“ in eigener Zeile (Custom CSS am Widget), sonst brach die Zeile mitten im
  Linktext um.
- **Footer-Menüs der Startseite** zeigten auf ein nicht vorhandenes Menü („karriere-menu“) und damit per WordPress-Fallback
  auf das alphabetisch erste Menü; beide Nav-Widgets stehen jetzt fest auf „Main“. Damit entfällt der Grund für die
  Namenswahl „Menü Kamerasysteme (Header)“ (bleibt so, schadet nicht).
- **Hauptmenü:** Der Eintrag „Videoüberwachung“ an zweiter Stelle im Menü „Main“ wurde vom Freigabesystem dieser Sitzung
  zweimal blockiert (Änderung an der seitenweiten Navigation; einmal per REST, einmal über den Menüeditor). Nicht umgangen;
  der Handgriff steht in `ANLEITUNG-WORDPRESS.md`, Schritt 7.
- **Vorgehen:** `tools/startseite_link.py` liest die Sicherung, setzt die drei Änderungen und schreibt
  `elementor/startseite-mit-link.elements.json` (24 Abschnitte); gespeichert über den Speicherweg des Elementor-Editors
  mit Status „publish“. Vorher per Vergleich geprüft: unter den bestehenden Abschnitten ändert sich nur der Footer,
  die Seiteneinstellungen sind identisch.
- **Geprüft nach dem Speichern** bei 393, 768, 1024, 1440 und 1920 px: zwei Links auf `/kamerasysteme/` (Teaser-Button,
  Footer), Teaser als 17. von 24 Abschnitten, kein horizontaler Überlauf, keine JavaScript-Fehler, Header unverändert,
  Footer-Menüs zeigen „Main“, Einblend-Animation des Teasers wie bei den Nachbarabschnitten.

## Kopfleisten-Menü: „Mehr“ nur am Bildschirm, Handy flach (27.10.2026)

Vorgabe des Kunden: Am Bildschirm bleibt „Mehr“ als Aufklappmenü, auf dem Handy sollen nach dem Ausklappen sofort alle
Einträge sichtbar sein, „Komm in unser Team“ steht überall zuletzt. Gilt für alle Seiten außer der Karriere-Seite.

- **Menüs:** Der Kunde hat „Komm in unser Team“ im Hauptmenü „Main“ selbst als letzten Unterpunkt von „Mehr“ angelegt
  (Design → Menüs). Im Kamera-Menü stand es an zweiter Stelle; über die REST-Schnittstelle als letzter Unterpunkt von „Mehr“
  eingeordnet. Reihenfolge dort jetzt: „Durch Videoüberwachung teure Schäden verhindern“, „Mehr“ mit „So arbeiten wir
  zusammen“, „Über uns“, „FAQ“, „Komm in unser Team“ (die Verschachtelung von „So arbeiten wir zusammen“ stammt vom Kunden).
- **Befund Handy:** Elementors Aufklappmenü zeigt „Mehr“ als Zeile mit Pfeil; die Unterpunkte sind eingeklappt (display none,
  aria-hidden) und erscheinen erst nach einem Tipp auf den Pfeil.
- **Lösung (`tools/menue_handy.py`, von beiden Build-Skripten genutzt):** Custom CSS am Menü-Widget der Kopfleiste: unter
  768 px wird die Zeile „Mehr“ ausgeblendet und ihre Unterliste dauerhaft eingeblendet. Die Unterpunkte bekommen die
  Typografie der Hauptpunkte (Poppins 400, Größe aus den Widget-Einstellungen, normale Zeilenhöhe), denn Elementor gibt
  ihnen sonst die globale Aufklapp-Typografie (Roboto 500, 20 px Zeilenhöhe) und einen unsichtbaren 8-px-Rahmen links
  (`border-inline-start`, für die Hervorhebung des aktiven Punkts), der wie ein Einzug wirkt. Dazu ein kleines Skript (HTML-Widget im Steuerungsabschnitt), das die Markierung aria-hidden der nun
  sichtbaren Unterpunkte zurücknimmt, damit Vorlesehilfen sie erreichen; Elementors Menüskript setzt sie bei jeder
  Initialisierung, deshalb mit MutationObserver. Ein einziges Menü genügt für beide Darstellungen: Ändert der Kunde das Menü,
  folgen Bildschirm und Handy automatisch.
- **Seiten:** Startseite (ID 31, `tools/startseite_link.py`, Schritt 4) und Kameraseite (ID 4313, Composer) umgesetzt.
  Zutrittssystem-Seite (ID 3316): zwei Einträge, „Komm in unser Team“ bereits zuletzt, kein „Mehr“, nichts zu tun.
  Karriere-Seite: ausgenommen, hat ohnehin kein solches Menü. Die neuen Seiten „Lüneburg“ (ID 4496) und „Uelzen“ (ID 4605,
  beide am 27.10. von anderer Hand angelegt bzw. geändert) nutzen eigene Menüs ohne „Mehr“ und ohne „Komm in unser Team“;
  nicht angefasst, Rückfrage an den Kunden.
- **Footer-Menüs** zeigen weiterhin „Mehr“ als Aufklappmenü (am Bildschirm per Hover, auf dem Handy per Tipp). Nicht Teil der
  Vorgabe, die die Kopfleiste betrifft; mit demselben CSS gleich umsetzbar.
- **Geprüft nach dem Speichern (Startseite und Kameraseite):** Handy 393 px, Menü ausgeklappt: Zeile „Mehr“ ausgeblendet,
  alle Einträge sichtbar, Haupt- und Unterpunkte mit gleicher Schrift (Poppins 400, 12 px), gleicher Zeilenhöhe und gleicher
  Textposition, „Komm in unser Team“ zuletzt, keine aria-hidden-Markierung mehr, kein Überlauf, keine JavaScript-Fehler.
  Bildschirm 1440 px und Tablet 1024 px: „Mehr“ als Aufklappmenü (öffnet in diesem Elementor-Menü per Klick, wie zuvor),
  darin „Komm in unser Team“ als letzter Punkt.
- **Nebenbefund Hoster:** Viele Anfragen kurz hintereinander (mehrere Browser parallel) beantwortet der Server mit 429, dann
  fehlen Stylesheets und Seiten sehen „kaputt“ aus. Prüfungen deshalb nacheinander mit Pausen; echte Besucher sind nicht
  betroffen.

## Unsichtbare Änderungen auf allen Seiten (02.11.2026)

Freigabe des Kunden: alles aus dem Audit (`SEO-GESAMTSEITE.md`) umsetzen, aber in der Ansicht am Endgerät darf sich
nichts ändern. Umgesetzt wurde deshalb nur, was für Besucher unsichtbar ist, mit Vorher-Nachher-Screenshots aller
sechs indexierbaren Seiten bei 393, 768 und 1440 px als Beleg. Alle Seiten wurden am 29.10.2026 von anderer Hand
bearbeitet; Grundlage sind deshalb frische Exporte aus dem Editor (`elementor/sicherung-2026-11-02/`), nicht die
Build-Skripte dieses Repos.

- **Lottie-Dateien pixelidentisch verkleinert** (`tools/lottie_webp.py`): Die Kästen der Startseite (acht Dateien mit
  je 1,18 MB) und der Zutrittssystem-Seite (sechs Dateien mit je 1,1 MB) bestehen fast nur aus eingebetteten PNG-Bildern.
  Diese sind jetzt verlustfreies WebP (Prüfung Bild für Bild: keine abweichenden Pixel, auch unter voll transparenten
  Flächen). Ergebnis: 15 MB auf 9,5 MB, als neue Medien hochgeladen (`elementor/lottie-uploads-2026-11-02.json`), die
  Widgets zeigen auf die neuen Dateien. Das Hover-Skript der Kästen (Custom Code „Animation Hover“) ist unberührt.
- **Ausgeblendete Lotties und Videos laden nicht mehr** (`tools/ladeverhalten.py`, Steuerungs-Widget je Seite): Elementor
  lud die Desktop-Kästen auch am Handy (rund 7 MB auf der Startseite) und ausgeblendete Hintergrundvideos auf jedem
  Gerät. Das Skript läuft vor Elementors Initialisierung, nimmt auf dem jeweils ausgeblendeten Gerät Lottie-Widgets den
  Widget-Typ und Videos den Videolink, und stellt beides bei einer Größenänderung in eine sichtbare Breite wieder her
  (Elementor initialisiert nach). Lazy-Load der Lotties kam nicht in Frage, weil das Hover-Skript die geladenen Grafiken
  sofort vermisst und nur zwölf Sekunden lang wartet.
- **Product-Schema des Bewertungssiegels:** Der Shortcode `[provenexpert]` (Code außerhalb der Seiten, mit lebendem
  Bewertungszähler) gibt ein JSON-LD vom Typ Product mit Sternen aus. Das Steuerungs-Widget entfernt diesen Block aus
  dem gerenderten DOM, das Google für Strukturdaten auswertet. Dauerhafte Lösung bleibt das Abschalten im Shortcode
  oder im ProvenExpert-Konto (Handgriff des Kunden, `ANLEITUNG-WORDPRESS.md`).
- **Eine Organisation-Kennung:** Die LocalBusiness-Blöcke nutzten `#organisation`, die Karriere-Seite `#organization`;
  jetzt überall `#organization`, damit Google eine Entität sieht.
- **Yoast:** Startseite neu auf „Digitale Schließanlage für Unternehmen | ProVision Infra“ mit Keyphrase „digitale
  Schließanlage“ (Cornerstone), Zutrittssystem-Seite auf „Elektronische Schließanlage mit Service | ProVision Infra“
  mit Keyphrase „elektronische Schließanlage“; neue Beschreibungen (`elementor/seo/`). Damit konkurrieren die beiden
  Seiten nicht mehr um denselben Begriff. Seitentexte unverändert.
- **Bewusst nicht geändert:** doppelte H2 aus Desktop/Handy-Varianten (nutzen die Kit-Typografie, ein Tag-Wechsel wäre
  nicht garantiert pixelgleich, Ranking-Wirkung praktisch null); Alt-Texte (alle Bilder ohne Alt sind dekorativ:
  Leuchtflächen, Linien, Videoposter, Icons; leerer Alt-Text ist dort korrekt); Karriere-Seite (ausgenommen);
  Footer-Links, Telefonnummer, Texte (sichtbar, liegen beim Kunden); Tag-Manager-Verzögerung (verändert Messdaten).
- **Schwebendes ProvenExpert-Siegel am Handy (Rückmeldung des Kunden nach der Veröffentlichung):** Das Siegel unten
  rechts ist ein HTML-Widget mit Elementors fester Positionierung. Auf Start-, Kamera- und beiden Stadtseiten trug es
  „auf Handy ausblenden“ (nachweislich schon in der Sicherung vom 26.10. und in allen Exporten), besaß aber eigene
  Handy-Werte (Abstand 5 px, Bild 80 px); auf der Zutrittssystem-Seite fehlt die Ausblendung, dort war es am Handy
  sichtbar. Markup und Stylesheets vor und nach der Speicherung sind identisch; warum der Kunde das Siegel vorher am
  Handy sah, ließ sich nicht belegen (vermutlich eine ältere Cache- oder CSS-Fassung). Lösung auf Wunsch des Kunden:
  `tools/siegel_handy.py` entfernt die Ausblendung auf den vier Seiten, das Siegel läuft am Handy unten rechts mit.
- **Parallelsitzung „Uelzen Unterseite“ (gleicher Zugang):** Sie speicherte am 02.11. zwischen 09:44 und 09:53 Uhr auf
  4605, 4496 und 3316 einen Container „Querformat + Hero-Video (Steuerung)“ und tauschte auf den Stadtseiten die
  Hero-Videos (startseite-hero-tuer-desktop-2160.mp4, -handy-1440.mp4). Mein Speicherlauf überschrieb 4496 um 09:56 mit
  einem Export von 09:20; `tools/lueneburg_wiederherstellen.py` übernahm Container und Videoeinstellungen aus dem
  frischen 4605-Export zurück. Regel seitdem: vor jedem Speichern frisch exportieren, beide Sitzungen per Nachricht
  abstimmen, Steuerungs-Container getrennt halten (eigene Titel beginnen mit „Steuerung“). Das Siegel wird zusätzlich im
  Handy-Querformat (max-height 520 px) ausgeblendet, weil es dort laut Kunde Texte verdeckte; die Regel sitzt am Widget.
- **Geprüft nach dem Speichern (02.11., alle fünf Seiten):** im gerenderten DOM kein Product-Schema mehr, alle
  LocalBusiness-Blöcke mit `#organization`; am Handy (393 px) laden die ausgeblendeten Lotties nicht mehr (Startseite 0
  statt 9 Dateien, Zutrittssystem 1 statt 6), am Bildschirm wie zuvor; je Gerät nur das sichtbare Hero-Video; keine
  JavaScript-Fehler, kein Überlauf. Siegel: Hochformat auf allen Seiten fest unten rechts (80 px), Querformat 956×440
  ausgeblendet. Pixelvergleich der Ganzseiten-Screenshots (393/768/1440 px, Karriere als Kontrolle): Abweichungen 0,0
  bis 0,7 % in schmalen Bändern, optisch geprüft identisch (Siegel, Animationen, Bewertungszähler, Antialiasing);
  Karriere 0,0 %. Lighthouse Handy Startseite: Leistung 44 → 60, Übertragung 15,4 → 5,2 MB, Blockierzeit 3,9 s → 0,8 s,
  LCP 4,5 → 4,0 s; Zutrittssystem: Übertragung 8,7 → 4,5 MB, Blockierzeit 1,3 → 1,0 s (Layout-Sprung 0,24 bleibt,
  Ursache Hintergrundvideo-Container, nicht ohne sichtbare Änderung lösbar). Korrektur nach dem Vergleich: Das
  Steuerungs-Widget erzeugte in bestehenden Steuerungs-Containern 20 px Flex-Abstand am Seitenende; es ist jetzt per
  CSS ausgeblendet (Skripte laufen weiter).
- **Nicht möglich aus dieser Sitzung:** Custom Code „Bugherd“ auf Entwurf setzen (vom Freigabesystem als Änderung
  an gemeinsamen Ressourcen abgelehnt), Shortcode-Code, ProvenExpert-Konto, Hosting, Weiterleitungskette.

## Handy-Darstellung: sechs Punkte des Kunden (02.11.2026)

Rückmeldung mit sechs Screenshots vom iPhone (393 × 852 px, hochkant und quer): 1. Animation nicht mittig, 2. Schrift
abgeschnitten, 3. Video zu groß (soll wie am PC links stehen, rechts die Texte), 4. die Schrift läuft im Querformat
nicht mit, 5. Bild nicht passend skaliert, 6. „Mehr“ wird hochkant links angezeigt. Alle sechs Punkte auf der
Startseite nachgestellt (Playwright, iPhone-Profil, 393/430 px hochkant, 852×393 und 932×430 quer) und auf die
Ursache zurückgeführt; danach dieselbe Prüfung auf den Unterseiten.

- **Ursachen auf der Startseite:**
  1. „Stell dir mal vor“, Handy-Variante: Das Bild mit Griff und Zylinder (ein PNG, 1875 × 2445) ist absolut
     positioniert mit festen Versätzen für 375 px Breite; auf breiteren Handys steht es links. Die blaue Leuchtfläche
     dahinter (SVG-Kreis, Mittelpunkt links außerhalb) rutscht mit.
  2. „Stell dir mal vor“, Computer-Variante im Querformat: Querformat-Handys fallen in Elementors Tablet-Bereich
     (768–1024 px). Die acht Lottie-Kästen sind absolut positioniert mit Tablet-Versatz −490 px und ohne Tablet-Breite,
     dehnen sich auf volle Breite und verdecken die Überschrift „Stell dir mal vor …“.
  3. Erklärvideo: Die Zeile Video/Text steht ab Tablet untereinander, das Video wird 778 px breit.
  4. „Warum immer mehr KMUs …“: Der Sticky-Effekt der linken Spalte ist nur für Computer eingeschaltet
     (sticky_on ohne Tablet), im Querformat scrollt der Text weg.
  5. Abschnitt mit Türfoto („Und genau das wird möglich …“): Mindesthöhe 950 px gilt auch im Querformat; das
     Hintergrundbild (2400 × 1104, cover) wird seitlich so stark beschnitten, dass die Person im Bild fehlt.
  6. Footer-Menü: „Mehr“ ist dort ein senkrechtes Menü ohne Aufklapp-Modus; SmartMenus öffnet die Unterliste als
     absolut positioniertes Fenster mit negativem Rand (x = −206 px), also links außerhalb des Bildes.
  Dazu verdeckte das schwebende ProvenExpert-Siegel (80 px) am rechten Rand Überschriften („… mit Pro[Siegel]“).
- **Lösung (`tools/handy_darstellung.py`, eingesetzt mit `tools/handy_patch.py`):** Ein HTML-Widget „Steuerung
  Handy-Darstellung“ mit reinem CSS im eigenen Steuerungs-Container jeder Seite, Regeln an Element-IDs gebunden, je
  Seite aus einer ID-Tabelle erzeugt (Startseite 31, Kamera 4313, Lüneburg 4496, Uelzen 4605, Zutrittssystem 3316;
  Karriere ausgenommen). Am Bildschirm und Tablet ändert sich nichts. Hochformat (bis 767 px): Footer-„Mehr“
  ausgeblendet, Unterpunkte fest in der Liste mit der Optik der Hauptpunkte (wie das Kopfleisten-Menü vom 27.10.);
  Griff/Zylinder-Bild im Fluss unter den Karten (62 %, max. 300 px), per Auto-Rand zentriert und um 24 % seiner Breite
  nach rechts versetzt, weil Platte und Zylinder bei 23–29 % der Bildbreite liegen und der Hebel bis zum rechten Rand
  reicht (so steht das Symbol mittig wie am PC); die Schwebe-Animation der Klasse „floating“ (translateY ±10 px, 3 s)
  bleibt erhalten, deshalb keine transform-Regel; Leuchtfläche ausgeblendet; Siegel 60 statt 80 px.
  Querformat (Höhe bis 520 px), Anordnung wie am PC: Video links 46 %, Text rechts, darin die drei Zeilen mit Icon
  links und Text rechts (Elementor bricht sie ab Tablet um, Icon über Text); linke Textspalte neben den Karten und
  mitlaufend: CSS `position: sticky` haftet auf dieser Seite nicht (html und body tragen `overflow-x: clip`, Test mit
  Scrollmessung), deshalb ergänzt ein kleines Skript im Widget Elementors eigene Sticky-Einstellung der Spalte
  (`sticky_on`) um „tablet“, nur auf Handys (kurze Bildschirmseite bis 520 px; echte Tablets und Computer unverändert);
  die Spalte verhält sich dann wie am PC (fest mit 16 px Abstand, bis die Karten enden); Computer-Variante von „Stell
  dir mal vor“ ausgeblendet (ihre Kästen zeigen Texte nur
  beim Überfahren mit der Maus, am Touch-Gerät gäbe es sie nicht), stattdessen die Handy-Variante in PC-Anordnung:
  Karten links, Griff und Zylinder in der Mitte (max. 260 px), Karten rechts; Türfoto-Abschnitt ohne Mindesthöhe und
  ohne den negativen Abstand nach oben (−150 px, am PC für die Überlappung mit der Lottie-Komposition gedacht, im
  Querformat verdeckte er die letzten Karten).
- **Zweite Rückmeldung (Querformat „passt noch nicht wie am PC“):** Die erste Fassung zeigte im Querformat die
  Handy-Anordnung (Karten zweispaltig, Bild rechts) und die Videozeilen mit Icon über Text; beides jetzt wie oben
  beschrieben auf die PC-Anordnung gebracht, vorher ohne Speichern per eingeschleustem CSS auf der Live-Seite
  geprüft (852×393 und 932×430), dann veröffentlicht.
- **Dritte Rückmeldung („Symbol wieder mittig und frei schwebend“, Hochformat):** Die erste Fassung zentrierte das
  ganze Bild (dadurch stand die Platte links, der Hebel mittig) und unterband mit `transform: none` die
  Schwebe-Animation. Jetzt Platte mittig per Versatz und Animation wieder aktiv (siehe oben). Beim Test fiel auf, dass
  eingeschleustes CSS im `<head>` gegen das Widget-CSS im `<body>` verliert (gleiche Spezifität, beide `!important`,
  spätere Regel gewinnt); der Test entfernt deshalb erst das vorhandene Widget-CSS. Zutrittssystem-Seite: die Platte
  der Lottie-Animation liegt bei 52 % der Elementbreite, dort reicht die Zentrierung ohne Versatz.
- **Unterseiten:** Kamera-Seite (4313): Footer-„Mehr“ hochkant ebenfalls außerhalb (x = −206 px), Leuchtfläche über
  einem Kartentext, Logo-Rahmen statt Video im Querformat voll breit, Textspalte „Was ohne Kameras passiert“ nicht
  mitlaufend, Türfoto 950 px hoch: dieselben Regeln mit den IDs dieser Seite; die Computer-Variante von „Stell dir mal
  vor“ ist dort eine normale Zeile ohne absolute Lotties und bleibt im Querformat. Lüneburg (4496) und Uelzen (4605):
  Video, Textspalte, Leuchtfläche, Siegel wie Startseite (gleiche Element-IDs für den Film-Abschnitt); ihre Menüs
  haben kein „Mehr“. Zutrittssystem (3316): fünf absolute Lotties in der Computer-Variante (Versatz −490 px im
  Tablet-Bereich) wie auf der Startseite, dazu verrutschte Kartentexte; im Querformat deshalb die Handy-Variante in
  PC-Anordnung (vier Karten links, Griff in der Mitte, eine Karte rechts), hochkant der Griff zentriert (stand links);
  Türfoto-Abschnitt mit 850 px Mindesthöhe; Textspalte dort bereits mit Sticky auf Tablet eingestellt, Menü ohne
  „Mehr“. Nachbefund dort: Die Handy-Variante ist für Tablet ausgeblendet, deshalb hatte das Ladeverhalten-Skript
  (02.11.) ihre Griff-Lottie im Querformat abgeschaltet, die Mitte blieb leer; das Widget-Skript gibt die Lottie in
  dieser Lage wieder frei (bei DOMContentLoaded nach dem Ladeverhalten-Skript, nach einer Drehung nachträglich mit
  Elementors runReadyTrigger).
- **Geprüft nach dem Speichern (02.11., 23:40 UTC, alle fünf Seiten, Playwright mit iPhone-Profil, Lottie-Dateien aus
  einem lokalen Zwischenspeicher, weil der Hoster Bursts mit 429 beantwortet):** Hochformat 393×852 und 430×932:
  Footer-„Mehr“ ausgeblendet, Unterpunkte in der Liste; Griff/Zylinder-Bild der Startseite mit Plattenmitte exakt auf
  Bildschirmmitte (197/197 px bzw. 215/215 px), Schwebe-Animation aktiv; Siegel 60 × 72 px unten rechts; keine
  Überläufe außer den bekannten Slidern. Querformat 852×393 und 932×430: Erklärvideo links (46 %), Text rechts mit
  Icon-links-Zeilen (kein Umbruch); „Stell dir mal vor“ mit Karten links, Griff mittig (Plattenmitte 466/466 bzw.
  422/422 px), Karten rechts, Überschrift frei, Computer-Variante ausgeblendet; Türfoto-Abschnitt 440 px hoch statt
  950 px, Person im Bild sichtbar, kein Überlappen mehr mit den Karten; Textspalten haften beim Scrollen auf allen
  Seiten (Scrollmessung: Spaltenoberkante bleibt bei 16 px, bis die Karten enden; Zutrittssystem mit eigener
  Einstellung bei 0 px). Zutrittssystem-Seite: Griff-Lottie im Querformat sichtbar und mittig, Türfoto-Abschnitt 628
  statt 850 px. Kamera-Seite: Logo-Rahmen links, drei Punkte rechts. Unverändert und bewusst nicht angefasst: der
  Abschnitt „Das heißt für dich“ (Karten erscheinen auch am PC erst beim Überfahren), der Tablet-Footer im Querformat
  (waagerechtes Menü mit Aufklapp-„Mehr“ wie am PC, auf der Kamera-Seite ragt das Aufklappfenster 5 px über den
  rechten Rand), das dekorative „V“ hinter den Texten. Speicherstände: 31 um 23:38, 4313 23:29, 4496 23:32, 4605
  23:34, 3316 23:36 UTC; Nachbarsitzung informiert. Auf allen Seiten im Querformat: das Footer-Menü ist dort das waagerechte Tablet-Menü, „Mehr“ klappt wie am
  PC nach unten auf (nicht Teil der Rückmeldung, unverändert).

## Startseiten-Hero: Abstand und fetter Absatz (07.11.2026)

Rückmeldung des Kunden am Handy: unter der Überschrift etwas mehr Platz, der zweite Absatz der Unterzeile leicht
gekürzt und fett, nur das Nötige, auf allen Geräteklassen verträglich. Umgesetzt mit `tools/hero_text.py` auf einem
frischen Export (seit dem 02.11. hatte niemand sonst die Seite geändert).

- **Abstand:** Die Überschrift (Widget 9dcea29) trägt den Abstand als Innenabstand unten je Geräteklasse (Computer
  35 px, Laptop 15, Tablet 20, Handy 10). Nur der Handy-Wert wurde auf 18 px erhöht; Tablet und Computer blieben, weil
  dort der Abstand zur Schriftgröße passt. Das Handy-Querformat nutzt den Tablet-Wert (20 px) und ist damit abgedeckt.
- **Absatz:** Unterzeile und Absatz sind ein Überschrift-Widget (e429076, Tag p) mit doppeltem Zeilenumbruch. Der
  zweite Teil lautet jetzt „ProVision Infra plant & installiert in Norddeutschland dein digitales Zutrittssystem:
  Zugänge per Chip, KeyCard oder App in Sekunden vergeben und entziehen – das spart dir Zeit und Aufwand im Alltag.“
  (30 statt 33 Wörter, Kernbegriffe und Du-Ansprache erhalten) und steht in einem span mit font-weight 700, derselben
  Technik wie der fette Teil der Überschrift; Schriftgrößen je Gerät unverändert (18/16/15/13/12 px).
- **Geprüft (Vorher/Nachher in neun Größen: 1920, 1440, 1280, 1024, 768 px, Handy 393 und 430 px, Querformat 852×393
  und 932×430):** Abstand Überschrift → Unterzeile am Handy 10 → 18 px, auf Computer (55/15/20 px), Tablet (20 px) und
  im Querformat (20 px) unverändert; Hero-Höhe nur am Handy um 8 px größer, sonst identisch; der gekürzte Absatz
  braucht überall dieselbe Zeilenzahl wie zuvor und steht mit Schriftgewicht 700; keine weiteren Änderungen auf der
  Seite (Export-Vergleich: nur die zwei Einstellungen).

## Karriere-Seite: gleiches Prinzip im Hero (07.11.2026)

Die Karriere-Seite (ID 4408, `/karriere/`) ist eine einzige HTML-Widget-Seite mit eigenem CSS (kein Elementor-Aufbau),
eine Quelle dafür liegt nicht im Repo. `tools/karriere_hero.py` nimmt deshalb drei exakte Ersetzungen im Widget-HTML
eines frischen Exports vor (jede Stelle genau einmal vorhanden, sonst bricht das Skript ab):

- **Abstand:** Handy-Regel (max-width 767 px) der Überschrift `.hero__title` von `padding-bottom: 18px` auf 26 px
  (+8 px wie auf der Startseite). Tablet (`padding-bottom` 24 px ab 1440, 40 px darüber) und die eigene
  Querformat-Regel der Seite (10 px bei max-height 520 px) bleiben.
- **Absatz:** Der zweite Absatz der Unterzeile lautet jetzt „Elektrohandwerk, IT, Vertrieb oder Büro: Du bekommst früh
  eigene Aufgaben und siehst abends, was du geschafft hast.“ (nur „Bei uns bekommst du“ → „Du bekommst“, der Satz war
  schon knapp) und steht in `<strong>`; dazu eine Regel `.hero__sub strong{font-weight:700}` neben der bestehenden
  Regel für den fetten Teil der Überschrift (die Seite setzt `strong` ohnehin auf 700, die Regel sichert es ab).
- **Geprüft:** Handy 393 px: Innenabstand unter der Überschrift 26 px (vorher 18), Absatz fett (700) bei 13 px;
  Tablet 768/1024 px: 24 px wie zuvor, Absatz fett; Querformat 852×393: die eigene Regel der Seite (10 px) greift wie
  zuvor, Absatz fett; Computer 1280/1440/1920 px: Abstände (24/24/40 px) und Hero-Höhen unverändert, Absatz fett.
  Hinweis zur Prüfung: Der Hoster beantwortete die Handy-Aufrufe dieser Seite zeitweise mit 429; Messungen deshalb
  mit Ladeprüfung auf die Hero-Überschrift und 60-s-Pausen wiederholt. Nachbarsitzung über beide Speicherungen
  informiert.

## Kamera-Seite: gleiches Prinzip im Hero (07.11.2026)

Auftrag des Kunden mit dem Bildschirmfoto der Startseite: auf `/kamerasysteme/` (ID 4313) dieselben zwei Handgriffe
wie auf der Startseite, nur das Nötige, auf allen Geräteklassen verträglich. Die Kamera-Seite ist eine Kopie der
Startseite mit denselben Element-IDs, deshalb reicht `tools/hero_text.py` mit dem Seitenargument 4313 (Absatztexte je
Seite in `TEXTE`; Aufruf für die Startseite unverändert). Frischer Export unmittelbar vor dem Speichern (seit dem
Export um 17:20 UTC unverändert), gespeichert 18:50 UTC, Parallelsitzung vorher und nachher informiert.

- **Abstand:** Überschrift 9dcea29, Innenabstand unten am Handy 10 → 18 px; Computer 35/15, Tablet und Querformat 20 px
  unverändert.
- **Absatz:** zweiter Teil der Unterzeile e429076 jetzt „ProVision Infra plant und installiert Kamera- und
  Videoüberwachung für Unternehmen: Du siehst per App jederzeit, was auf deinem Gelände passiert – und hast im
  Ernstfall Aufnahmen, die etwas beweisen.“ (28 statt 33 Wörter, Aussage, Kernbegriffe und Du-Ansprache erhalten) in
  einem span mit font-weight 700; erster Satz „Ein einziger Einbruch kostet dich …“ unverändert. Export-Vergleich: nur
  diese zwei Einstellungen, alle 346 Elemente und Seiteneinstellungen sonst identisch.
- **Geprüft (Vorher/Nachher in neun Größen: 1920, 1440, 1280, 1024, 768 px, Handy 393 und 430 px, Querformat 852×393
  und 932×430, öffentliche Seite):** Abstand Überschrift → Unterzeile am Handy 10 → 18 px, auf Computer (55/15/20 px),
  Tablet (20 px) und im Querformat (20 px) unverändert; die Unterzeile braucht überall dieselbe Höhe wie vorher
  (Handy 154 px, Querformat 101 px, Tablet 81/122 px, Computer 118/105/123 px), also dieselbe Zeilenzahl; der zweite
  Absatz steht überall mit Schriftgewicht 700, Schriftgrößen je Gerät unverändert (18/16/15/13/12 px). Bildschirmfotos
  393 px hochkant und 852×393 quer gesichtet: Überschrift, Unterzeile, fetter Absatz und Button sauber untereinander,
  kein Überlauf.

## Unterseite „Videoüberwachung für Schlachthöfe“ (07.11.2026)

Auftrag: eine Unterseite zur Kamerapflicht in Schlachthöfen nach dem neuen Gesetz der Bundesregierung, für
Norddeutschland und bundesweit, mit der Kamera-Seite `/kamerasysteme/` als Vorlage und eigener Recherche der
Rechtsgrundlage. Adresse: `/videoueberwachung-schlachthoefe/` (WordPress schreibt Umlaute in Adressen als „ue“ und
„oe“, wie bei `/lueneburg/`), Seiten-ID 4870.

- **Rechtsgrundlage (Stand 07.11.2026, Quellen und Auswertung in `recherche/schlachthoefe-quellen.md`, Primärquellen
  als PDF in `recherche/quellen-pdf/`):** Der Bundestag hat am 05.11.2026 den Regierungsentwurf (BT-Drs. 21/6809) in
  der Fassung des Agrarausschusses (BT-Drs. 21/8974) beschlossen. Neuer § 4d Tierschutzgesetz: Pflicht zu
  Videoaufzeichnungen für Schlachteinrichtungen, die einen Tierschutzbeauftragten benennen müssen (ab 1.000
  Großvieheinheiten Säugetiere oder 150.000 Stück Geflügel/Kaninchen im Jahr; 232 Betriebe, rund 90 % der
  Schlachttiere); Anordnungsbefugnis für kleinere Betriebe bei konkreten Anhaltspunkten; Erfassung von der Entladung
  bis zu den ersten Schlachtarbeiten; Datum und Uhrzeit lesbar; 30 Schlachttage Speicherung, arbeitstäglicher Abruf
  je Kamera in üblichem Dateiformat; Protokollierung der Abrufe; automatische Löschung; Kontrolle der Installation
  durch die Behörde; Bußgeldtatbestand § 18 Abs. 1 Nr. 6b. gilt ab 01.01.2027 mit einjähriger Übergangsfrist für die Umsetzung (§ 4d anzuwenden ab 01.01.2028);
  Bundesrat und Verkündung standen am 07.11. noch aus. Für Norddeutschland: Niedersachsens Vereinbarung von 2019 und
  der Datenschutz-Leitfaden 2020 (Art. 6 Abs. 1 lit. f DSGVO, keine Beschäftigten-Einwilligung, keine Tonaufnahmen,
  Hinweisschilder, DSFA-Prüfung, Betriebsrat).
- **Aufbau (`tools/schlachthof_seite.py`):** Export der Kamera-Seite als Vorlage, Element-IDs bleiben (wie bei den
  Stadtseiten, dadurch greifen Ladeverhalten- und Handy-Darstellungs-Regeln mit der ID-Tabelle der Kamera-Seite).
  Ersetzt wurden 17 Überschriften und 37 Fließtexte je Element-ID: Hero (Beschluss, Pflicht ab 2028, Leistung),
  „Ab 1. Januar 2028 …“ mit Schwellenwerten, fünf Karten „Was § 4d Tierschutzgesetz verlangt“ (Pflichtbereiche,
  Zeitstempel und Sortierung, 30 Schlachttage, Protokollierung, Beschäftigtendatenschutz, dazu Anordnung für kleine
  Betriebe und Bußgeld), acht „Stell dir mal vor“-Karten in beiden Varianten, Leistungsabschnitt, „So arbeiten wir“,
  fünf Ablaufschritte, Technik (TP-Link VIGI, IP67, Zeitstempel, Speicher für 30 Schlachttage, Export), Region
  (Niedersachsen als Vorreiter, Norddeutschland, bundesweit, Links zur Kamera- und Startseite), zwölf FAQ-Einträge
  (Essential-Addons-Akkordeon, neue Einträge aus der Struktur des ersten). Unverändert: Hero-Video, Kundenstimmen,
  Gründer, Partner, Footer, Kamera-Lottie. Strukturdaten: LocalBusiness aus der Vorlage, neuer Service mit
  areaServed Norddeutschland und Deutschland, FAQPage aus den zwölf Fragen. Ladeverhalten-Skript und
  Handy-Darstellung aus dem Repo eingesetzt.
- **Vorsicht im Text:** keine Bußgeldhöhe, keine Kostenschätzung der Bundesregierung (3.500 Euro je Betrieb gilt in
  der Fachwelt als zu niedrig), technische Details als eigene Praxis und nicht als Gesetzesvorgabe, Fristen durchgängig als „gilt ab 1. Januar 2027,
  Übergangsfrist ein Jahr“ formuliert (Vorgabe des Kunden), mit Hinweis auf den ausstehenden Bundesratsdurchgang in der FAQ.
- **Veröffentlichung:** Seite per REST als Entwurf angelegt (Slug `videoueberwachung-schlachthoefe`), Inhalte über den
  Speicherweg des Elementor-Editors gesetzt, Vorschau angemeldet in 1440, 393 und 852×393 px geprüft, dann
  veröffentlicht (07.11.2026, 15:20 UTC); Yoast-Titel, -Beschreibung und Keyphrase „Videoüberwachung Schlachthof“
  aus `elementor/seo/seite-schlachthoefe.json`, Social-Vorschau mit demselben Text.
- **Strukturdaten-Korrektur:** Das Essential-Addons-Akkordeon gibt selbst ein FAQPage-Schema mit allen zwölf Fragen
  aus; der eigene Block aus dem Build hatte es verdoppelt und enthält jetzt nur Organisation und Service. Das
  Product-Schema des ProvenExpert-Shortcodes steht wie auf den anderen Seiten im Quelltext und wird vom
  Ladeverhalten-Skript im gerenderten DOM entfernt.
- **Geprüft:** Vorschau angemeldet in 1440, 393 und 852×393 px: H1, 17 Überschriften, zwölf FAQ-Einträge, keine
  Überläufe, keine JavaScript-Fehler; Hero, Pflicht-Karten, FAQ und „Stell dir mal vor“ (Kamera-Lottie mittig, Karten
  links und rechts) visuell geprüft. Live nach Veröffentlichung: HTTP 200, Titel und Beschreibung aus Yoast, kein
  noindex, Canonical auf die neue Adresse, JSON-LD LocalBusiness/Service/FAQPage je einmal, Fristen durchgängig
  „1. Januar 2027 … Übergangsfrist ein Jahr“. Handy-Prüfung wie bei den anderen Seiten: hochkant Footer-„Mehr“ flach,
  Siegel 60 px, kein Überlauf; quer Textspalte neben den Karten und haftend (Elementor-Sticky aktiv, Oberkante bleibt
  bei 16 px), Logo-Rahmen links und drei Punkte rechts, Kamera-Lottie der Computer-Variante sichtbar.
- **Zweite Rückmeldung (07.11., 16:33 Uhr):** Texte überall deutlich kürzer (Hero, Pflichtkarten, „Stell dir mal
  vor“, Leistungsabschnitt, Ablauf, Technik, Region, FAQ; Inhalt unverändert, rund ein Viertel weniger Wörter), damit
  der Textkasten im Türfoto-Abschnitt hochkant nicht mehr über die Person im Bild reicht. Dazu ein Fehler der
  mitlaufenden Textspalte: Dreht man das Handy vom Quer- ins Hochformat, lässt Elementor die im Querformat fixierte
  Spalte fixiert (nachgestellt: position fixed, Gerätemodus bereits „mobile“), sie legt sich hochkant über die Karten.
  Das Widget-Skript hebt die Fixierung im Hochformat jetzt über Elementors Sticky-Plugin auf (`sticky('destroy')`,
  Spacer entfernt), beim Zurückdrehen startet Elementor sie wieder. Mit demselben Widget auf allen fünf anderen Seiten
  neu gespeichert. Außerdem Türfoto-Abschnitt am Handy von 750 auf 800 px Mindesthöhe: Das Handy-Bild (2552 × 2208,
  unten, contain) ist bei 393 bzw. 430 px Breite 340 bzw. 372 px hoch; der Textkasten endet jetzt 58 bzw. 38 px über
  der Bildoberkante, die Person bleibt frei.
- **Geprüft nach der zweiten Runde (öffentliche Seite, neun Größen 1920/1440/1280/1024/768, Handy 393/430,
  Querformat 852×393/932×430):** keine Überläufe, keine JavaScript-Fehler, mitlaufende Spalte im Querformat aktiv und
  hochkant inaktiv; Drehtest Querformat → Hochformat: Spalte wieder im Fluss (vorher fixiert). Abschnitte visuell
  geprüft: Hero (gekürzte Unterzeile, fett), Pflichtkarten, Türfoto mit freier Person, Region, FAQ. Animationen und
  Effekte wie auf der Kamera-Seite: Hintergrundvideo im Hero, Einblendungen der Karten, Leuchtlinie und Kamera-Lottie
  in „Stell dir mal vor“, Produkt-Slider, Akkordeon; nichts davon wurde verändert, alle greifen über dieselben
  Element-IDs.
- **Offen für den Kunden:** Verlinkung der neuen Seite (Hauptmenü „Main“ und Kamera-Menü sind vom Freigabesystem
  gesperrt, Vorschlag: Unterpunkt „Schlachthöfe“ unter „Mehr“ bzw. ein Teaser auf `/kamerasysteme/`); Hero-Video und
  Produktbilder sind die der Kamera-Seite, ein Schlachthof-Motiv wäre passender; Rechtslage nach dem
  Bundesratsdurchgang und einer möglichen Rechtsverordnung zu technischen Anforderungen nachziehen.

## Umlaut-Adressen der Schlachthof-Seite (07.11.2026)

Frage des Kunden: Kommt man auch über `/videoüberwachung-schlachthöfe` auf die Seite? Vorher nicht: Die Seite liegt
unter `/videoueberwachung-schlachthoefe/` (WordPress schreibt Umlaute als „ue“/„oe“), die Umlaut-Adresse lieferte
HTTP 404. Es ist kein Weiterleitungs-Plugin installiert (Yoast SEO frei hat keinen Redirect-Manager), und die
eingebaute Weiterleitung alter Adressen (`wp_old_slug_redirect`) gilt nur für Beiträge, nicht für Seiten
(hierarchischer Inhaltstyp); drei Versuche mit alten Slugs auf der Seite 4870 blieben wirkungslos und wurden
zurückgenommen (die drei `_wp_old_slug`-Einträge an 4870 sind harmlos).

- **Lösung ohne Plugin:** drei kleine Weiterleitungsseiten, deren Adresse die jeweilige Umlaut-Schreibweise ist
  (WordPress speichert den Slug prozentkodiert, z. B. `video%c3%bcberwachung-schlachth%c3%b6fe`, und findet ihn beim
  Aufruf der Umlaut-Adresse). Jede Seite nutzt die Elementor-Canvas-Vorlage (kein Kopf, kein Footer) und enthält
  nur `<meta http-equiv="refresh" content="0; url=…">`, `window.location.replace(…)` als Skript und einen
  Textlink „Weiter zur Seite Videoüberwachung für Schlachthöfe“ als Rückfall. Ziel ist immer
  `https://provision-infra.de/videoueberwachung-schlachthoefe/`.

  | ID | Adresse | Titel |
  |---|---|---|
  | 4891 | `/videoüberwachung-schlachthöfe/` | Videoüberwachung Schlachthöfe (Weiterleitung) |
  | 4893 | `/videoüberwachung-schlachthoefe/` | Videoüberwachung Schlachthöfe (Weiterleitung) |
  | 4894 | `/videoueberwachung-schlachthöfe/` | Videoüberwachung Schlachthöfe (Weiterleitung) |

- **Suchmaschinen:** Alle drei Seiten stehen in Yoast auf noindex und nofollow (`<meta name='robots'
  content='noindex, nofollow' />` im Quelltext, Yoast-REST `get_head` bestätigt es) und fehlen in der
  `page-sitemap.xml`; dort steht nur `/videoueberwachung-schlachthoefe/`. Die Hauptseite 4870 bleibt index/follow mit
  Canonical auf sich selbst.
- **Geprüft (öffentlich, Chromium ohne Anmeldung):** `/videoüberwachung-schlachthöfe/`, dasselbe ohne Schrägstrich
  (WordPress leitet erst per 301 auf die prozentkodierte Adresse), die prozentkodierte Adresse, die beiden gemischten
  Schreibweisen und `/Videoüberwachung-Schlachthöfe` mit Großbuchstaben (die Datenbank vergleicht Slugs ohne
  Groß-/Kleinschreibung) landen alle auf `https://provision-infra.de/videoueberwachung-schlachthoefe/` mit der H1
  „Videoüberwachung für Schlachthöfe nach dem neuen Tierschutzgesetz“, nach 1 bis 5 Sekunden je nach Cache.
- **Grenze:** Das ist eine Weiterleitung im Browser (Meta-Refresh und Skript), kein HTTP-301 des Servers. Für
  Besucher ist der Unterschied nicht spürbar; für Suchmaschinen zählt die Hauptadresse ohnehin, weil die drei Seiten
  noindex sind und nirgends verlinkt werden. Ein echter 301 bräuchte ein Weiterleitungs-Plugin (z. B. „Redirection“
  oder Yoast SEO Premium) oder eine Regel in der Serverkonfiguration; sobald es das gibt, können die drei Seiten
  gelöscht werden. Bis dahin bitte nicht löschen, umbenennen oder in ein Menü aufnehmen.

## Prüfung nach der SEO-Überarbeitung durch die Parallelsitzung (07.11.2026, 16:50 UTC)

Die Parallelsitzung hat die Schlachthof-Seite 4870 nach eigener Angabe im Kundenauftrag überarbeitet und um 16:22 UTC
gespeichert (Yoast 16:24 UTC). Vergleich des frischen Exports mit dem zuletzt von hier gespeicherten Stand
(`wp/schlachthoefe/seite.json`, 346 Elemente in beiden Fassungen, nichts hinzugefügt oder entfernt):

- **Geändert:** H1 „… nach § 4d Tierschutzgesetz“ (statt „nach dem neuen Tierschutzgesetz“); Yoast-Titel
  „Videoüberwachung Schlachthof: Kamerapflicht § 4d TierSchG“ und neue Beschreibung; vier Fließtexte länger
  (Einleitung 30→35 und 29→32 Wörter, § 18-Absatz mit Quellenlink 21→35, Standort-Text mit Telefon/E-Mail 70→95);
  FAQ von 12 auf 17 Einträge (kleine Betriebe, Betriebsrat, Speicherbedarf, Nassbereich-Kameras,
  Niedersachsen-Vereinbarung), die zwölf bestehenden Antworten unverändert; Strukturdaten-Widget mit
  Legislation-Knoten. Textwörter in Überschriften, Fließtexten und FAQ: 1.525 → 1.921 (rund ein Viertel mehr). Auf
  den Hinweis auf die Kürzungsvorgabe des Kunden hat die Parallelsitzung um 16:50 UTC nachgekürzt: Einleitungssätze
  wieder auf 31 und 30 Wörter, Quellenangabe als „Quelle: Bundestag, Drucksache 21/8974“ (§ 18-Absatz 26 Wörter), die
  fünf neuen FAQ-Antworten auf 32 bis 40 Wörter; Stand danach 1.791 Wörter (rund ein Sechstel mehr als mein Stand,
  davon etwa 240 durch die fünf neuen FAQ-Einträge und 25 durch Telefon und E-Mail im Standort-Text). Die zwölf
  bisherigen FAQ-Antworten, die Türfoto-Texte und die übrigen Hero-Texte sind unverändert; dem Kunden gemeldet.
  Fehlende Standardwerte im Export (`header_size`, `image_size`, Lottie-`trigger`) sind nur weggelassene
  Voreinstellungen: Live rendern alle betroffenen Überschriften weiter als H2 (19 H2, 32 H3, eine H1).
- **Unverändert und geprüft:** Container „Steuerung Handy-Darstellung“ und Ladeverhalten-Widget Byte für Byte gleich,
  Türfoto-Abschnitt 800 px Mindesthöhe am Handy (Abstand Textkasten→Bild 58 px bei 393, 38 px bei 430 px), Fristen
  weiterhin „1. Januar 2027 … Übergangsfrist ein Jahr … spätestens 1. Januar 2028“, FAQPage-Schema nur einmal (vom
  Akkordeon), robots index/follow, Canonical auf die Seite. Live-Messung 393×852, 852×393, 1440×900 und 1024×768:
  keine Überläufe, keine JavaScript-Fehler, mitlaufende Spalte im Querformat aktiv und hochkant inaktiv, Siegel 60 px.
  Nach der Nachkürzung erneut 393×852 gemessen: unverändert ohne Überlauf, Abschnittshöhen gleich (Hero 484 px,
  Türfoto 800 px), H1 bricht sauber um.

## Ortsseiten: gleiches Prinzip im Hero (08.11.2026)

Auftrag des Kunden (mit Bildschirmfotos der Startseite und der Uelzen-Seite): dieselben zwei Handgriffe wie auf
Start- und Kamera-Seite auf allen Orts-Unterseiten. Das sind 15 Seiten: Lüneburg 4496, Uelzen 4605, Bad Bevensen
4735, Bad Bodenteich 4739, Bienenbüttel 4743, Bleckede 4747, Celle 4751, Dannenberg 4755, Ebstorf 4759, Gifhorn 4763,
Hitzacker 4767, Lüchow 4771, Wieren 4775, Winsen (Luhe) 4779, Wittingen 4783. Alle sind Kopien der Startseite mit
denselben Element-IDs, deshalb reicht `tools/hero_text.py` mit der Seiten-ID; die Absatztexte je Seite stehen in
`TEXTE`.

- **Abstand:** Überschrift 9dcea29, Innenabstand unten am Handy 10 → 18 px auf allen 15 Seiten; Computer 35/15,
  Tablet und Querformat 20 px unverändert.
- **Absatz:** zweiter Teil der Unterzeile e429076 je Seite leicht gekürzt (Aussagen, Ortsbezug, Anfahrtszeit und
  Du-Ansprache erhalten; meist die beiden Sätze mit Doppelpunkt und Gedankenstrich zusammengezogen, „beides
  zusammen“ → „kombiniert“, auf Celle und Winsen der Nachsatz „das Erstgespräch ist unverbindlich“ entfernt, weil der
  Button direkt darunter genau das sagt) und in einem span mit font-weight 700. Wörter vorher → nachher: Lüneburg
  37 → 33, Uelzen 35 → 34, Bad Bevensen 32 → 30, Bad Bodenteich 33 → 31, Bienenbüttel 29 → 27, Bleckede 32 → 30,
  Celle 36 → 30, Dannenberg 32 → 30, Ebstorf 29 → 28, Gifhorn 35 → 33, Hitzacker 31 → 29, Lüchow 33 → 31, Wieren
  31 → 30, Winsen 40 → 34, Wittingen 32 → 30. Erster Absatz und Überschrift unverändert.
- **Speichern:** je Seite frischer Export unmittelbar davor, Werkzeug, Export-Vergleich (genau die zwei Einstellungen,
  349 bzw. 350 Elemente sonst identisch), dann Speichern (`wp/hero_runde.sh` im Arbeitsordner), 17:46 bis 18:30 UTC;
  Parallelsitzung vorher und nachher informiert, ihre Steuer-Container auf Lüneburg und Uelzen unverändert enthalten.
- **Geprüft (öffentliche Seiten, vorher 393 px auf allen 15, nachher 1440, 1024, 393 und 852×393 px auf allen 15, 60
  Messungen):** Abstand Überschrift → Unterzeile am Handy überall 10 → 18 px, Computer 15, Tablet 20 und Querformat
  20 px unverändert; Höhe der Unterzeile am Handy wie vorher (198 oder 220 px), nur Celle eine Zeile kürzer
  (220 → 198 px); zweiter Absatz überall mit Schriftgewicht 700, Schriftgrößen unverändert. Bildschirmfotos Uelzen
  und Celle hochkant sowie Lüneburg quer gesichtet: Überschrift, Unterzeile, fetter Absatz und Button sauber
  untereinander, kein Überlauf. Der Hoster drosselte die Messläufe mehrfach (HTTP 429), alle Seiten wurden nach
  Wiederholung geladen.

## ProvenExpert-Siegel ohne Sterne (08.11.2026)

Frage des Kunden: Auf allen Seiten zeigen beide Siegel (Siegel im Hero, schwebendes Siegel unten rechts) nur noch
„Kundenbewertungen – 130 Bewertungen“ statt fünf Sterne, „Sehr gut“ und 100 % Empfehlungen; es solle wieder das
ursprüngliche Siegel genutzt werden.

- **Befund Website:** Der Einbettungscode ist auf allen Seiten unverändert seit Oktober (Vergleich mit den Sicherungen
  vom 26.10. und 02.11.: HTML-Widgets f20eb37 und 5acddce mit `widget_landscape_300_de_0.png`, schwebendes Widget
  86d54af mit `widget_portrait_140_de_0.png`, dazu der Shortcode `[provenexpert]`, der die Sterne-Zeile weiterhin
  mit Sternen ausgibt). Die Siegel sind Bilder, die ProvenExpert unter diesen festen Adressen erzeugt; ihr Aussehen
  bestimmt ProvenExpert, nicht die Seite. Bildschirmfoto vom 24.10. zeigt noch das Siegel mit „100 % Empfehlungen“.
- **Ursache (ProvenExpert-Regel):** Laut ProvenExpert-Hilfe („Why are stars, overall rating, recommendation rate and
  awards missing on my seal?“) zeigt das Siegel nur die Anzahl der veröffentlichten Bewertungen und das Datum der
  neuesten, sobald nicht alle Bewertungen veröffentlicht sind (nicht innerhalb von 72 Stunden freigegeben, im
  Schlichtungsverfahren oder über dem Limit des Tarifs); sind alle veröffentlicht, schaltet es automatisch zurück.
  Das öffentliche Profil weist am 08.11. „130 Bewertungen … von insgesamt 131“ aus, also eine unveröffentlichte
  Bewertung, neueste veröffentlichte vom 03.11.2026 (dieses Datum steht auch im Siegel).
- **Lösung:** im ProvenExpert-Konto die offene Bewertung freigeben (bzw. das Schlichtungsverfahren abschließen);
  danach erscheinen Sterne, „Sehr gut“ und Empfehlungsquote auf allen Seiten in beiden Siegeln von selbst, ein neuer
  Einbettungscode ist nicht nötig und würde denselben Stand zeigen. Auf der Website ist nichts zu ändern.
- **Nachprüfung 08.11.2026, 09:08 UTC:** Nach der Freigabe im ProvenExpert-Konto hat ProvenExpert beide Siegelbilder um
  09:07 UTC neu erzeugt (Last-Modified der Bilddateien). Sie zeigen wieder fünf Sterne, „SEHR GUT“, „100 %
  Empfehlungen“ und jetzt „131 Kundenbewertungen“. Im Browser auf der öffentlichen Startseite (1440 px) und der
  Kamera-Seite (393 px) geladen: Siegel im Hero und schwebendes Siegel zeigen das neue Motiv, ohne Änderung an der
  Website. Die Bilder liefern `cache-control: max-age=86400, no-cache`, Browser fragen also vor jeder Anzeige nach und
  zeigen das aktuelle Bild sofort.

## Umlaut-Adressen der Ortsseiten (08.11.2026)

Auftrag des Kunden: für alle Unterseiten, deren Adresse Umlaute umschreibt (ue/oe/ae), eine Weiterleitung bzw.
Seite unter der Umlaut-Schreibweise. Betroffen sind drei Ortsseiten: `/lueneburg/` (ID 4496), `/bienenbuettel/`
(4743) und `/luechow/` (4771); alle anderen Adressen (Uelzen, Celle, Gifhorn, Wittingen …) enthalten keine
umschriebenen Umlaute, die Schlachthof-Seite hat ihre Weiterleitungsseiten seit dem 07.11.

- **Umsetzung** wie bei der Schlachthof-Seite (kein Weiterleitungs-Plugin vorhanden, Alt-Slug-Weiterleitung gilt
  nicht für Seiten): je eine Weiterleitungsseite mit prozentkodiertem Slug, Canvas-Vorlage, Meta-Refresh, Skript
  `location.replace` und Textlink als Rückfall; Yoast noindex/nofollow.

  | ID | Adresse | Ziel |
  |---|---|---|
  | 4986 | `/lüneburg/` | `/lueneburg/` |
  | 4987 | `/bienenbüttel/` | `/bienenbuettel/` |
  | 4988 | `/lüchow/` | `/luechow/` |

- **Geprüft (Chromium ohne Anmeldung):** `/lüneburg/`, `/lüneburg` ohne Schrägstrich, `/Lüneburg/` mit
  Großbuchstaben, `/bienenbüttel/`, `/lüchow/` und die prozentkodierte Form landen auf der jeweiligen Ortsseite mit
  der richtigen H1 (1 bis 4 Sekunden). Quelltext der drei Seiten: `<meta name='robots' content='noindex, nofollow'>`,
  in der `page-sitemap.xml` stehen nur die Hauptadressen.
- **Grenze wie zuvor:** Weiterleitung im Browser, kein Server-301; mit einem Weiterleitungs-Plugin wären echte 301
  möglich, dann können die Seiten gelöscht werden. Bis dahin nicht löschen, umbenennen oder ins Menü aufnehmen.

## Kontaktformulare und Terminweiterleitungen auf allen Seiten geprüft (12.11.2026)

Auftrag des Kunden: auf allen Haupt- und Unterseiten prüfen, ob die richtigen Kontaktformulare hinterlegt sind und
ob auf die jeweils passenden Terminbuchungsseiten weitergeleitet wird. Nur gelesen: Quelltext aller 37
veröffentlichten Seiten (ohne die sechs Weiterleitungsseiten), Gravity-Forms-Definitionen über die
Formular-Schnittstelle (Felder, Bestätigungen mit Bedingungen, Benachrichtigungen), Calendly-Termintypen über die
öffentliche Buchungsabfrage. Keine Testsendung, keine Testbuchung.

- **Buttons und Links → Kontaktseite:** Startseite (5 ×) und Zutrittssystem (9 ×) → `/kontakt/`; Kamera-Seite (3 ×)
  und Schlachthof-Seite (3 ×) → `/kontakt-kamerasysteme/`; alle 15 Ortsseiten (je 3 ×) → `/anfrage-auswahl/`
  (Funnel). Karriere: keine Kontaktbuttons, Bewerbungen per Mail an bewerbung@provision-infra.de (gewollt). Keine Seite
  verlinkt `/kontakt-test/`, `/kontakt-kombiniert/` wird nur über den Funnel erreicht.
- **Formulare auf den Kontaktseiten:** `/kontakt/` Formular 2 „Anfrageformular (1)“ (Vorname, Nachname, Bereich,
  Mitarbeitende, Türen/Zugänge, Organisation der Zugänge, E-Mail, Telefon); `/kontakt-kamerasysteme/` Formular 4
  „Anfrageformular Kamerasysteme“ (Name, Bereich, Mitarbeitende, Gebäude, E-Mail, Telefon); `/kontakt-kombiniert/`
  Formular 6 „Anfrageformular Schließ- & Kamerasysteme“ (Felder beider Themen); `/anfrage-auswahl/` Formular 5 „Funnel
  Auswahl“ (eine Frage „Wofür suchst du eine Lösung?“). Alle vier aktiv, alle mit versteckten utm-/gclid-/fbclid-Feldern,
  die aus der Adresse befüllt werden. Formular 1 „Anfrageformular“ ist auf keiner Seite eingebunden (Altbestand).
- **Weiterleitung nach dem Absenden (Bestätigungen in Gravity Forms):**
  - Funnel (5): „Kamerasysteme“ → `/kontakt-kamerasysteme/`, „Beides“ → `/kontakt-kombiniert/`, „Schließsystem“
    (Standard) → `/kontakt/`; utm-Werte und die Auswahl werden als Parameter mitgegeben.
  - Formular 2 (`/kontakt/`): Geschäftlich und nicht „1–5“/„Noch unsicher“ → `/termin-gebucht/`; Privat ab 16 Türen →
    `/termin-gebucht/`; alles andere (Standard) → `/termin/`.
  - Formular 4 (`/kontakt-kamerasysteme/`): Geschäftlich → `/termin-gebucht-kamerasysteme/`; Privat (Standard) →
    `/termin-kamerasysteme/`.
  - Formular 6 (`/kontakt-kombiniert/`): Geschäftlich → `/termin-gebucht/`; Privat (Standard) → `/termin/`.
  - Alle Bestätigungen geben Vorname, Nachname (soweit vorhanden) und E-Mail als Parameter weiter.
- **Terminseiten:** `/termin/` und `/termin-gebucht/` betten „Telefonisches Erstgespräch Schließsysteme“ ein
  (`calendly.com/provision-infra/erstgespraech`), `/termin-kamerasysteme/` und `/termin-gebucht-kamerasysteme/`
  „Telefonisches Erstgespräch Kamerasysteme“ (`…/telefonisches-erstgesprach-kamerasysteme`); die Einbettung übernimmt
  first_name, last_name und email aus der Adresse in Calendly. Beide Termintypen sind öffentlich, 30 Minuten, und
  leiten nach der Buchung auf `https://provision-infra.de/danke/` (Bestätigungsseite „extern“, Stand 12.11.2026).
  `/danke/` ist vorhanden und passt zu beiden Themen. Kontakt-, Termin- und Danke-Seiten stehen auf noindex.
- **Benachrichtigungen:** Formulare 2, 4 und 6 melden jede Sendung an anfragen@provision-infra.de; der Funnel (5)
  verschickt nichts (nur Verteilung, gewollt).
- **Ergebnis:** Kette auf allen Seiten stimmig, nichts zu ändern. Nebenbefunde: `/kontakt-test/` (ID 2457) ist eine
  veröffentlichte Testkopie mit dem echten Formular 2 (noindex, nirgends verlinkt; Sendungen würden als echte Anfrage
  ankommen); `/danke-seite/` (2465), `/opt-2/` (1606) und `/elementor-3524/` (3524) werden von keiner Bestätigung und
  keiner Seite genutzt; der Honeypot-Spamschutz ist bei allen Formularen weiterhin aus (Empfehlung aus dem Audit vom
  02.11.). Die Anleitung beschrieb die Kamera-Weiterleitung noch mit einer alten Regel („bei Privat oder bis 50
  Mitarbeitenden“); korrigiert auf den tatsächlichen Stand (Geschäftlich → Termin gebucht, Privat → Termin).

## AGB-Seite: neue Fassung eingebaut (15.11.2026)

Auftrag des Kunden: die gelieferten AGB-Textbausteine (Abschnitte A bis F, Ziffern 1 bis 23, Preisliste,
Widerrufsbelehrung mit Muster-Widerrufsformular) sinnvoll in die Seite `/agb/` (ID 782) einbauen; Nachtrag: E-Mail
hey@provision-infra.de statt der Info-Adresse und Stand „Januar 2026“ statt „November 2026“ (drei Stellen: Kopf,
Ziffer 22, Schlusszeile).

- **Quelle im Repo:** `inhalte/agb-2026-01.txt` (Wortlaut des Kunden mit den beiden Nachträgen). Einbau mit
  `tools/agb_seite.py` auf einem frischen Export: nur Überschrift 5ed217e (H1 jetzt „Allgemeine Geschäftsbedingungen
  der ProVision Infra GmbH“) und das Text-Widget d3d6ae8 (Inhalt und Widget-CSS) geändert; Logo-Kopf, Footer und die
  Widget-Einstellungen (globale Schrift und Textfarbe) unverändert. Vorher stand dort die Fassung „Stand: Dezember 2025“
  als unformatierter Textblock (1.655 Wörter) in einem fremden Rahmen-DIV.
- **Aufbau wie die Datenschutzerklärung** (Überschriften und Absätze im Text-Widget): Vorspann mit Anschrift,
  Registerangaben und Stand; Inhaltsverzeichnis mit Sprungmarken zu den sechs Abschnitten und 23 Ziffern; Abschnitte
  als h2, Ziffern als h3, Absätze (1)…(n) als p; der Hinweis „(Ziffern 3 bis 15 gelten ergänzend.)“ kursiv; in Ziffer
  23 die Vorspannwörter Widerrufsrecht, Folgen des Widerrufs und Vorzeitiges Erlöschen fett, das
  Muster-Widerrufsformular als Kasten mit einer Zeile je Angabe; Schlusszeile mit Stand. Gerade Anführungszeichen
  wurden zu „…“, Datenschutzerklärung, OS-Plattform, E-Mail und Telefon sind Links. Der Wortlaut ist unverändert
  (Prüfung: jeder Satz der Quelldatei kommt im sichtbaren Text vor).
- **Gespeichert** 15.11.2026, 23:55 UTC (frischer Export unmittelbar davor, Export-Vergleich: 18 Elemente, nur die drei
  genannten Einstellungen), Parallelsitzung vorher und nachher informiert.
- **Geprüft live (1440, 1024, 393 und 852×393 px):** eine H1, sechs h2, 23 h3, 29 Sprungmarken mit vorhandenem Ziel,
  kein Überlauf, keine JavaScript-Fehler, 4.077 Wörter; „Januar 2026“ viermal (Kopf, Inhaltsverzeichnis, Ziffer 22,
  Schlusszeile), „November 2026“ und die Info-Adresse nicht mehr vorhanden, hey@provision-infra.de zweimal.
  Bildschirmfotos am Computer und am Handy (Kopf, Inhaltsverzeichnis, Ziffer 23) gesichtet.
- **Pflege:** Künftige Änderungen in `inhalte/agb-2026-01.txt` (oder einer neuen Datei) eintragen, Werkzeug auf einen
  frischen Export anwenden, speichern; Regeln für Überschriften und Absätze stehen im Werkzeug.

## Kamera-Seite: Wording „Kamera- & Videosicherheitssysteme“ (17.11.2026)

Vorgabe des Kunden (Bildschirmfoto des Heros am Handy): das Wording „Kamera- & Videosicherheitssysteme“ nutzen.
Umgesetzt mit `tools/kamera_wording.py` auf einem frischen Export der Kamera-Seite (ID 4313), gespeichert 18:06 UTC,
Parallelsitzung vorher und nachher informiert.

- **Geändert (drei Überschriften, Grammatik nach dem Satz):** H1 „Wir schützen dein Unternehmen mit Kamera- &
  Videosicherheitssystemen“ (vorher „… Videoüberwachung“); fetter Absatz der Unterzeile „ProVision Infra plant und
  installiert Kamera- & Videosicherheitssysteme für Unternehmen: …“; Leistungsüberschrift „Mit Kamera- &
  Videosicherheitssystemen von ProVision Infra teure Schäden verhindern“. Export-Vergleich: nur diese drei Titel,
  alle 346 Elemente sonst identisch.
- **Bewusst nicht geändert:** einzelne Nennungen von „Videoüberwachung“ in Fließtexten, FAQ-Überschriften, Tagline und
  Akkordeon (keine Wortverbindung mit „Kamera-“); Yoast-Titel „Kamera- & Videoüberwachung für Unternehmen | ProVision
  Infra“, Meta-Beschreibung und Strukturdaten (Suchbegriff „Videoüberwachung“, dem Kunden zur Entscheidung gemeldet);
  andere Seiten (Ortsseiten, Schlachthof) nicht betroffen.
- **Geprüft live (1440, 1024, 393 und 852×393 px):** Seitenbreite ohne Überlauf, Überschriftenzahl unverändert (1/14/11),
  keine JavaScript-Fehler; am Handy bricht die H1 jetzt in vier Zeilen („mit Kamera- & / Videosicherheitssystemen“),
  Seite 26 px länger, Bildschirmfotos Handy und Computer gesichtet.
- **Nachtrag (17.11., 19:00 UTC), Google-Eintrag „Kamera- & Videosicherheit“:** Der Kunde will den Eintrag der
  Kamera-Seite in der Google-Ergebnisliste (Sitelink „Kamera- & Videoüberwachung“ unter dem Treffer provision-infra.de)
  als „Kamera- & Videosicherheit“. Google bildet solche Einträge aus Seitentitel und Titel-Tag; daher gesetzt:
  Yoast-Titel „Kamera- & Videosicherheit für Unternehmen | ProVision Infra“, Meta-Beschreibung „Kamera- &
  Videosicherheit für Unternehmen zwischen Hamburg und Hannover: …“ (Rest unverändert), Social-Titel (Facebook,
  X) gleichlautend, WordPress-Seitentitel „Kamera- & Videosicherheit“ (vorher „Kamera- & Videoüberwachung“), dazu im
  Strukturdaten-Widget dca37dc Service-Name und -Beschreibung (`tools/kamera_wording.py`, Modus `seo`, der auch den
  Seitentitel in den Seiteneinstellungen setzt, damit ein späteres Elementor-Speichern ihn nicht zurückdreht).
  Elementor gespeichert 18:58 UTC (frischer Export, nur dca37dc.html und post_title), Yoast über den Editor 18:59 UTC;
  Parallelsitzung informiert. Die Adresse `/kamerasysteme/` bleibt. Hinweis: Google übernimmt die neue Bezeichnung
  erst beim nächsten Crawl (Tage bis Wochen); in der Search Console lässt sich die Seite unter „URL-Prüfung →
  Indexierung beantragen“ vorziehen. SEO-Hinweis der Parallelsitzung (Suchbegriff „Videoüberwachung“ fehlt nun in
  Titel, H1 und H2) dem Kunden mitgeteilt; Entscheidung des Kunden.
- **Nachtrag (17.11., 19:10 UTC), Variante mit Suchbegriff:** Auf Wunsch des Kunden Yoast-Titel „Kamera- &
  Videosicherheit: Videoüberwachung für Unternehmen“ (59 Zeichen, Marke in der Beschreibung) und Meta-Beschreibung
  „Kamera- & Videosicherheit für Unternehmen: DSGVO-konforme Videoüberwachung von Hamburg bis Hannover, Alarm aufs
  Handy. ProVision Infra installiert vor Ort.“ (155 Zeichen); Social-Titel bleiben „Kamera- & Videosicherheit für
  Unternehmen | ProVision Infra“, WordPress-Seitentitel bleibt „Kamera- & Videosicherheit“. Nur über den Editor
  gesetzt (keine Elementor-Speicherung), live geprüft; Yoast-Titelbewertung wieder 83 (vorher 61 ohne Suchbegriff).

## SEO-Check, Stufe A umgesetzt (17.11.2026, Freigabe des Kunden: „nichts Gravierendes ändern“)

Antworten des Kunden und Plan stehen in `SEO-CHECK-2026-11.md`. Umgesetzt, jeweils nur lesend geprüft und ohne
Änderung an Wording, Aufbau oder Animationen:

- **A1 Product-Schema entfernt:** Das Siegel kommt aus `provenexpert.php` im Child-Theme „Landeseiten Design Child“
  (ProvenExpert-Skript, gibt `aggregateRating` der ProvenExpert-API aus, darin das JSON-LD „Product“ mit
  Eigenbewertung). Über den Theme-Datei-Editor wurde nur die Ausgabezeile geändert: `preg_replace` entfernt den
  `<script type="application/ld+json">`-Block, Sterne und Link bleiben (Kopie der alten Datei im Arbeitsordner).
  Live: kein Product-Knoten mehr auf allen Seiten, Sterne-Widget unverändert, keine PHP-Warnung.
- **A6 BugHerd:** Elementor-Custom-Code „Bugherd“ (ID 1598, global, Kopf) auf Entwurf gesetzt; das Skript lädt nicht
  mehr (zwei Anfragen weniger je Seite).
- **A2 Yoast-Organisation:** Website-Repräsentation „Organisation“, Name „ProVision Infra GmbH“, Alternativname
  „ProVision Infra“, Logo Mediathek 4479 (1032×240), Profile Facebook, Instagram, LinkedIn. Beschreibung, E-Mail,
  Telefon, Rechtsname und USt-ID sind in Yoast Free gesperrt (Premium). Live: Organization-Knoten im Schema aller
  Seiten.
- **A9 Titel:** Startseite „Digitale Schließanlage für Unternehmen in Norddeutschland“ (Yoast-Bewertung 100, Marke
  erscheint bei Google als Website-Name), Zutrittssystem „Elektronische Schließanlage & Zutrittskontrolle mit Service“;
  Beschreibungen unverändert.
- **A8 WP Rocket:** CSS minifizieren, JavaScript minifizieren, CSS-Hintergrundbilder lazy laden, iframes lazy laden,
  WebP-Cache (Imagify hat für 27 von 40 Bildern der Kamera-Seite WebP-Dateien; WP Rocket tauscht nur, wo die Datei
  existiert) aktiviert; Zusammenfassen, Defer und Delay JS bewusst aus (Animationen, Lotties, Sticky). Danach beide
  Caches geleert (WP Rocket und Varnish des Hosters über die Admin-Leiste; der Varnish-Cache hält Seiten sonst bis
  zu einer Stunde). Funktionsprüfung Start-, Kamera- und Lüneburg-Seite am PC und Handy: Lotties, Hero-Videos,
  Zähler, Akkordeon, Sticky-Spalte in Ordnung, keine JavaScript-Fehler. Messung Startseite mobil: LCP 3,46 → 2,0 bis
  2,3 s. Nebenbefund: vier dekorative Bilddateien liefern 404 (zwei SVG, `image-111111722.png`), vorher schon.
- **A7 Hintergrundbilder:** sechs dekorative PNGs (1,9 MB) als verkleinerte Dateien in die Mediathek geladen
  (IDs 5066–5071, 0,8 MB; optischer Vergleich der Abschnitte: mittlere Abweichung unter 3/255), Tausch der Verweise
  mit `tools/bilder_tausch.py` je Seite (frischer Export, nur Bildfelder geändert) auf allen 23 Seiten; Zeiten im
  Arbeitsprotokoll des Werkzeugs.
- **A3 Footer:** `tools/footer_block.py` ergänzt je Seite im bestehenden Footer eine Zeile „Leistungen“ (Schließanlagen,
  Zutrittssystem, Kamera- & Videosicherheit, Schlachthöfe, Karriere) und „Standorte“ (15 Ortsseiten) im Stil der
  Datenschutz-Liste sowie unter dem Copyright die Firmendaten (Anschrift, Telefon, E-Mail als Links). Vorschau auf
  `/zutrittssystem/` (21:18 UTC), Bildschirmfotos PC und Handy dem Kunden gezeigt; Ausrollen auf die übrigen Seiten
  nach dem Bildertausch. Die Karriere-Seite hat keinen Standard-Footer (eigenes HTML) und bleibt außen vor.
- **Nicht möglich aus dieser Umgebung:** Google-Anmeldung (Captcha), Bing/Qwant-Abfragen (Bot-Sperre),
  PageSpeed-Schnittstelle (Kontingent). Kunde liefert Search-Console-Export und Google-Bildschirmfotos nach.
- **Weitere Antworten des Kunden:** Google-Profil 5,0 mit 24 Bewertungen, Kategorie „Anbieter von Sicherheitssystemen“
  (öffentlich nachgesehen); Hersteller-Partner EVVA, SimonsVoss, Keyota, NUKI, Keyrent, TP-Link, Omada (für Stufe C);
  drei Presseartikel (Unternehmerjournal, Arbeitgebermagazin, Gewinnermagazin, April 2026) verlinken die Seite nur
  mit nofollow.
- **A7 Hero-Videos (Hinweis der Parallelsitzung, Lighthouse mobil 17.11.: `/zutrittssystem/` lud 9,9 MB Video, LCP
  16 s):** Die Zutrittssystem-Seite nutzte eigene Originale (3840×2160 mit Tonspur 6,2 MB, 2026×2160 3,7 MB) und in
  zwei Handy-/Tablet-Containern das 15-MB-Video `Main-Banner-Video-6.mp4` (2880×2880, 29 Mbit/s), eines davon noch
  vom alten Entwicklungs-Host; dasselbe 15-MB-Video steckte im Handy-Container 67b8213 der Kamera- und der
  Schlachthof-Seite. Mit ffmpeg ohne Tonspur neu gerechnet (H.264, CRF 24, faststart): 1920×1080 319 KB,
  1014×1080 268 KB, 1080×1080 294 KB; Ähnlichkeit zum Original (SSIM) 0,99. In die Mediathek geladen (IDs 5086, 5087,
  5090) und mit `tools/video_tausch.py` getauscht (nur `background_video_link`): 3316 um 21:29 UTC (4 Verweise),
  4313 um 21:31 UTC und 4870 um 21:33 UTC (je 1 Verweis). Funktionsprüfung und Messung im Anschluss (siehe unten).
- **A7 Bildertausch, Ergebnis:** 22 Seiten gespeichert (21:11 bis 21:55 UTC, je frischer Export, 1 bis 14 Bildfelder je
  Seite, 0 Fehler; Karriere übersprungen, nutzt die Bilder nicht). Nachtrag Zutrittssystem (21:38 UTC): eigene
  Juli-Kopien von Ellipse-3 und Rahmen auf die neuen Dateien, dazu das Handybild `Untitled-design-3.png` (1378×1325,
  2,2 MB) als WebP 46 KB (Mediathek 5105); Darstellung geprüft (scharf, Seitenverhältnis gleich). Zutrittssystem mobil:
  4,9 → 2,3 MB Übertragung.
- **A3 Footer, Ergebnis:** mit `tools/footer_block.py` auf 21 Seiten gespeichert (21:57 bis 22:36 UTC, je frischer
  Export, Prüfung: nur die drei neuen Container-IDs und die Felder `editor`/`icon_list` geändert, 0 Fehler); Karriere-
  Seite hat keinen Standard-Footer und blieb unverändert. Die Startseite hatte schon eine „Leistungen:“-Zeile (um
  Zutrittssystem und Schlachthöfe ergänzt), deshalb dort nur die Zeile „Standorte“ neu.
- **A4 Menü:** Die Seiten nutzen eigene WordPress-Menüs (Start „Main“, Kamera/Schlachthof „Menü Kamerasysteme
  (Header)“, Ortsseiten „Menü Lüneburg“/„Menü Uelzen“, Zutrittssystem „Secandary Menu“), die Kopfzeile ist Teil jeder
  Seite. Über die REST-Schnittstelle (`wp/v2/menu-items`, Anmelde-Cookie + Nonce) im Aufklappmenü „Mehr“ ergänzt:
  Startseite → Zutrittssystem, Kamera- & Videosicherheit, Videoüberwachung Schlachthöfe (vor „Komm in unser Team“);
  Kamera-Menü → Digitale Schließanlagen, Zutrittssystem, Videoüberwachung Schlachthöfe. Keine neuen Punkte in der
  obersten Ebene, damit die Kopfzeile auf keiner Breite umbricht; Ortsseiten- und Zutritt-Menü unverändert (die
  Ortsseiten verlinken beide Leistungsseiten im Text, der Footer trägt jetzt alle Standorte und Leistungen).
  Live geprüft 22:46 UTC.
- **A5 Interne Links:** Bestand geprüft (Exporte): jede Ortsseite verlinkt Zutrittssystem und Kamera-Seite im Text,
  Start verlinkt beide, Kamera ↔ Zutritt beidseitig. Gefehlt hat nur Schlachthof → Zutritt: im Regions-Absatz der
  Schlachthof-Seite (Widget 5c65e03) wurde „digitale Zutrittskontrolle“ mit `tools/text_link.py` verlinkt (nur
  dieses Feld geändert, gespeichert 22:41 UTC). Kamera → Schlachthof läuft über den neuen Footer-Block (der
  Kamera-Text nennt Schlachthöfe nicht; kein neuer Text laut Vorgabe).

## Harte Farbstufen und abgeschnittene Leuchtflächen (17./18.11.2026, Kundenhinweis mit Bildschirmfotos)

Befund nach Messung an Originaldateien, Live-CSS und Bildschirmfotos bei 2560 px:

1. **Ringe in den Leuchtflächen.** Die blauen und goldenen Leuchtflächen (Ellipse-3/-4, Overlay 1/2, Ellipse-5 und die
   Kopien der Karriere-Seite) lagen seit Mai als Palette-PNG mit nur 12–15 Alphastufen vor – Imagify hatte die
   Uploads des Designers verlustbehaftet quantisiert (die unberührten Originale liegen noch unter
   `uploads/backup/`, z. B. Ellipse-3 mit 907 Farben, 3,9 MB). Die erste Runde des SEO-Checks (A7) hatte die Stufen
   auf 6–7 reduziert und Imagify hat die neuen Dateien auf dem Server nochmals komprimiert (z. B. 302 → 130 KB) –
   deshalb nach der Umstellung deutlich sichtbare Ringe und getönte Rechtecke. Lösung: Alphakanal der Originale mit
   Gauß-Filter (σ 40 px) geglättet, Farbe und Ausdehnung unverändert, verlustfreies WebP (45–85 KB, 141–148
   Stufen, kein Schritt über 1 Stufe); Imagify-Automatik während der Uploads aus, Live-Dateien byteidentisch geprüft.
2. **Weitere quantisierte Dateien** (Hero-Hintergrund `Untitled-design-13`, Kopffoto, Türgriff, drei Fotos,
   fünf Kamerabilder, Deutschlandkarte, Rahmen): aus den Sicherungen als WebP q88–q95 (PSNR auf Seitenblau
   40–53 dB) neu erzeugt.
3. **Abgeschnittene Leuchtflächen an Abschnittsgrenzen.** Zwei Overlays je Seite sind bewusst größer als ihr
   Abschnitt (Element 55b8573 bzw. 9a7495a: 40 % Breite, 25 px nach oben versetzt, unten abgeschnitten mit bis zu
   15 Stufen Sprung; Element ddbba36 bzw. 772b72df: 94 % Breite, −472/−6xx px versetzt, oben und unten
   abgeschnitten). Gemessen mit `seo/cuts.mjs` (Bildkasten aus background-size/-position wie im Browser, Alpha an der
   Elementkante aus der Bilddatei) bei 2560, 1366 und 390 px auf allen Seiten. Lösung ohne Eingriff in Größe oder
   Position: `mask-image` auf dem Overlay (`::before`) blendet zum betroffenen Rand über 18 % der Höhe aus
   (`tools/hintergrund_runde3.py`, Kennung `pv-weich` im Element-CSS).
4. **Videos:** geprüft, keine Verschlechterung durch die Neukodierung (PSNR in dunklen Flächen ~50 dB, gleiche
   Zahl Helligkeitsstufen, ein Keyframe, kein Pulsieren). Für große Bildschirme zusätzlich 2560×1440 (1,3 MB).
5. **Pulsieren:** Auf den Seiten laufen nur die schwebenden Karten (`floating`, 3 s) und der Play-Button
   (`play-pulse`); keine Animation auf Hintergründen. Die wahrgenommenen Pulsierungen sind die bei Bewegung
   auffälligen Ringe der Leuchtflächen.

**Umsetzung in drei Speicherrunden** (je Seite frischer Export, Werkzeug, strenge Diff-Prüfung, Veröffentlichen):

- Runde 2 (`tools/bilder_glatt.py`, 23:02–23:34 UTC): glatte Leuchtflächen, Rahmen und Gründerfoto aus den Originalen,
  Handybild q96, Zutritts-Hero-Video 2560 px – 15 Seiten (3316, 31, 4313, 4870, 4496–4767), dann zugunsten von Runde 3
  gestoppt.
- Runde 3 (`tools/hintergrund_runde3.py`, ab 23:35 UTC, alle 37 veröffentlichten Seiten inkl. Karriere, Kontakt-,
  Termin- und Danke-Seiten): restliche Dateien (Hero-Hintergrund, Kopffoto, Türgriff, Fotos, Kamerabilder, Karte,
  Ellipse-5, Karriere-Kopien), weiche Ausblendung der sieben gemessenen Overlays, Footer-Block auf 1400 px zentriert
  (neuer innerer Container a1f0074 trägt Linie und Abstand). Zeiten im Arbeitsprotokoll; Imagify-Automatik nach den
  Uploads wieder eingeschaltet (23:35 UTC).

**Nachträge Handy/Tablet (18.11.2026, 00:00 UTC, Kundenhinweis „gelbe Farbpulsierungen“ auf Mobilgeräten):**

- **Handy-Hero-Videos:** Die erste Neukodierung (CRF 24) war in den goldenen Leuchtbereichen des Banner-Videos
  (Schlüsselloch-Glanz) messbar grob: PSNR im Gold 34 dB, mittlere Abweichung 3,6 Stufen – das flackert beim
  Abspielen als gelbes Pulsieren. Neu: Banner 1080×1080 CRF 14 (2,5 MB statt 15 MB; Gold 40 dB, 1,8 Stufen),
  Zutritt-Handy 1014×1080 CRF 17 (1,2 MB). Außerdem hing auf 14 Ortsseiten im Handy-Container 67b8213 noch das
  15-MB-Original `Main-Banner-Video-6.mp4` – wird in Runde 3 mit getauscht.
- **Handy-Fotoausschnitte der Startseite** (`Untitled-design-14-1-e…`, `-15-1-e…`, mit dem WordPress-Bildeditor
  zugeschnitten, daher ohne Imagify-Sicherung, 97–131 Farben): Ausschnitt per Bildvergleich in den Originalen
  bestimmt (x = 1124 bzw. 1068, Abweichung 3,2 Stufen zur quantisierten Fassung) und neu als WebP q88 geschnitten.
- **Nachladen von Hintergründen:** Elementor setzt Hintergrundbilder ab dem vierten Abschnitt erst, wenn der
  Abschnitt bis etwa 100 px an das Sichtfenster heranrückt (Klasse `e-lazyloaded`); Overlays (::before) sind nicht
  betroffen. Gemessen auf dem Handy: Hintergrund gesetzt, sobald die Oberkante 50 px unter dem Sichtfenster liegt.
  Nicht geändert (Sichtbarkeit erst nach der Endprüfung beurteilen).
- **Anmeldesitzung** lief um 23:47 UTC ab (Runde 3 war bei 5 von 37 Seiten); neu angemeldet, Runde 3 ab 23:58 UTC
  vollständig neu gestartet (Werkzeug wiederholbar: bereits fertige Seiten erhalten nur die noch fehlenden Änderungen).

**Ergebnis Runde 3 (18.11.2026, 00:49 UTC):** alle 37 veröffentlichten Seiten durchlaufen. 24 Seiten geändert
(Startseite 00:04 nach einmaligem „403 Forbidden“ des Servers beim ersten Versuch; Impressum, Datenschutz, AGB,
Karriere, opt-2, Uelzen 00:01–00:12; Zutrittssystem, Kamera, Schlachthof und 14 Ortsseiten 00:32–00:48 – dort war
die erste Prüfung an der Rückabbildung mehrerer alter Video-URLs auf eine neue Datei gescheitert, die bereits
geprüften Speicherdateien wurden nach Korrektur der Prüfung mit Sperre gegen zwischenzeitliche Änderungen
(REST `modified_gmt` gegen Exportzeit) gespeichert). 13 Seiten ohne Treffer (Kontakt-, Termin-, Danke-, Test- und
Wartungsseiten). Danach beide Caches geleert und Gesamtprüfung gestartet (Matrix 32 Seiten × 6 Größen, Kernseiten
× 8 Größen mit Ganzseitenfotos, Schnittkanten-Messung, Handy-/Tablet-Fotos von acht Seiten).
- **Nachprüfung Handy-Videos (00:55 UTC):** Die Container mit dem Banner-Video (67b8213 auf Kamera-, Schlachthof- und
  Ortsseiten, 64ae7342/10797c0 auf Zutrittssystem) haben Hintergrundtyp „classic“ – ihr `background_video_link` ist
  wirkungslos, dort lief also weder das 15-MB-Original noch die CRF-24-Fassung. Tatsächlich abgespielt werden auf dem
  Handy: Start- und Ortsseiten `startseite-hero-tuer-handy-1440.mp4` (Parallelsitzung, 1,55 Mbit/s; gemessen gegen das
  2880²-Original: PSNR gesamt 42,7 dB, in den goldenen Leuchtbereichen 37–40 dB), Kamera/Schlachthof
  `kamera-hero-video-mobil-1080.mp4` (44 dB, dunkle Szene), Zutrittssystem die neue CRF-17-Fassung. Das Türvideo wird
  auf 16 Seiten gegen eine CRF-18-Fassung (2,0 MB, Gold 39–41 dB) getauscht; Kamera-Handyvideo bleibt (nur +2 dB
  erreichbar bei vierfacher Größe).
- **Runde 4 (ab 01:00 UTC, 22 Footer-Seiten):** Handy-Türvideo auf Start- und Ortsseiten gegen die CRF-18-Fassung
  (Mediathek 5296) getauscht; Footer-Listen barrierefrei nach Hinweis der Parallelsitzung (Lighthouse-Barrierefreiheit
  war durch den Footer-Block von 94 auf 83 gefallen): Listenlinks mit 5 px Innenabstand oben/unten (Tippfläche
  ≥ 24 px), Beschriftungen „Leistungen:“/„Standorte:“ in gedämpftem Blaugrau #8A94B0 (Kontrast zu den weißen Links
  ≥ 3:1, zum Hintergrund ≥ 5:1), per Element-CSS (Kennung `pv-a11y`). Die vier Ortsseiten-Stichproben vorher
  (Karriere, Zutrittssystem, Kamera, Schlachthof, Impressum auf Handy hoch/quer und Tablet hoch/quer): goldene
  Leuchtflächen ohne Ringe, größter Helligkeitsschritt zwischen Nachbarpixeln 1 Stufe (8-Bit-Grenze).
- **Nicht umgesetzt (bewusst):** Poster-Bild/nur eine Videofassung mobil auf /zutrittssystem/ (der Desktop-Container
  spielt per Steuerung auch im Handy-Querformat, siehe Handy-Darstellung vom 02.11.), Render-Blocking von jQuery/GTM/
  Facebook, Lottie-JSON 502 KB – wären Eingriffe in Abläufe bzw. Tracking (Freigabe nötig).
- **Runde 4 abgeschlossen (01:44 UTC):** 22 Seiten gespeichert (31, 3316, 4313, 4870, 4605, 4496 01:01–01:09; nach
  einem Neustart der Arbeitsumgebung 4735–4783, 50, 52, 782 01:13–01:44), 0 Fehler. Damit stehen alle 37
  veröffentlichten Seiten auf dem Endstand; anschließend beide Caches geleert und Gesamtprüfung gestartet.
- **Zutrittssystem, doppeltes Hero-Video (Hinweis der Parallelsitzung, 01:49 UTC):** Der Handy-Hero 601d5d0 liegt
  hier als Kind im Desktop-Hero 74da297c; im Hochformat liefen beide Videos (1,3 + 1,2 MB). `tools/zutritt_hero_handy.py`
  entfernt beim Desktop-Hero „Auf Mobilgeräten abspielen“ (einzige Änderung, gespeichert 01:52 UTC). Geprüft: 390×844
  lädt nur `zutritt-hero-handy-1080-q17.mp4`, 844×390 und 1366×768 nur `zutritt-hero-desktop-2560.mp4`; Aufbau und
  Querformat-Verhalten unverändert.
- **Gesamtprüfung nach Runde 4 (18.11.2026, 01:45–02:56 UTC) und Nachträge bis 03:30 UTC:**
  - Matrix: 32 Seiten × 6 Größen (390×844, 844×390, 820×1180, 1180×820, 1366×768, 2560×1440) = 192 Messungen,
    Kernseiten (Start, Kamera, Zutrittssystem, Lüneburg) zusätzlich 1920×1080 und 3440×1440 mit Ganzseitenfotos:
    kein seitlicher Überlauf (einzige Meldung: Danke-Seite bei 844/820/1180 px – Scheinbreite des versteckten
    Karussells, kein echter Überlauf), keine JavaScript-Fehler, Footer-Block auf allen Footer-Seiten vorhanden, Listen
    ohne Überlappung, Blockhöhe je Größe auf allen Seiten identisch (178 px Desktop, 169 px Tablet und Handy quer,
    334 px Handy hoch).
  - Schnittkanten: gerenderte Messung der maskierten Unterkanten (55b8573 auf Start-, Kamera-, Lüneburg- und
    Schlachthof-Seite, 9a7495a auf Zutrittssystem) bei 1920, 2560 und 3440 px: Helligkeitssprung an der Kante
    höchstens 0,7 Stufen, also unter der Sichtbarkeitsgrenze von einer Stufe. Die Geometrie-Tabelle von
    `cuts_auswertung.py` meldet diese Overlays weiterhin als „Schnitt“, weil sie die CSS-Maske nicht kennt.
  - Handy- und Tablet-Fotos (acht Seiten × 390×844, 844×390, 820×1180, 1180×820): in den goldenen Leuchtflächen
    größter Nachbarpixel-Schritt 1 Stufe; alle großen Sprünge der Messung liegen auf Textkanten, gelben Buttons und
    goldenen Kartenrahmen (per Bildausschnitt geprüft).
  - Hinweis zu den automatischen Ganzseitenfotos: Die Beschriftungen der Zeitleiste „Ablauf der Zusammenarbeit“
    (Start- und Ortsseiten) fehlen darauf, weil Elementor sie erst beim Scrollen einblendet (`fadeInUp`/`fadeInDown`,
    Designer-Einstellung); mit langsamem Scrollen wie beim Nutzer sind alle fünf Beschriftungen sichtbar (2560, 1180
    und 820 px geprüft). Chromium rendert Ganzseitenfotos nur bis 16.384 px Höhe, darunter bleibt das Foto weiß –
    beides keine Seitenfehler.
  - **Befund und Korrektur, Footer der Zutrittssystem-Seite:** Die Zeile mit ProvenExpert-Bewertung und Social-Icons
    (Container 6ad6b91, Designer-Einstellung feste Breite 1400 px) ragte auf Laptops bis 1440 px, Tablets und Handys im
    Querformat seitlich aus dem Bildschirm: bei 844×390 war von der Bewertung nur „xpert.com“ zu sehen, die drei Icons
    lagen außerhalb (gemessen: Zeile von −278 bis 1122 px bei 844 px Breite; 1366 px: letztes Icon 7 px abgeschnitten).
    Handy hochkant war korrekt (Elementor setzt dort 100 %). `tools/zutritt_footer_zeile.py` setzt für den
    Elementor-Breakpoint „Laptop“ (≤ 1440 px) die Breite auf 100 % – einzige Änderung, gespeichert 03:23 UTC über die
    Kette `footer_zeile_runde.sh` (Prüfung: nur `width_laptop` von 6ad6b91 weicht ab, Desktop-Breite 1400 px bleibt).
    Vorher per eingeblendetem CSS getestet, nachher live gemessen: Zeile bei 1440, 1366, 1280, 1180, 1024, 844 und
    820 px vollständig im Sichtfenster, Bewertung links, Icons rechts wie am Desktop; Caches geleert.
  - Seitlich abgeschnittene Inhalte (eigene Prüfung der 24 Sitemap-Seiten × 844×390, 820×1180, 1180×820, 1366×768 auf
    Text, Bilder und Icons, die über den Rand des Sichtfensters ragen; der Überlauf-Test sieht so etwas nicht, weil die
    Seite seitlich abschneidet): außer der Zutritt-Footer-Zeile nur Textboxen in den Karten „Stell dir mal vor“/
    Leistungen (Kamera-, Schlachthof- und Ortsseiten bei 820 px, die vergrößerte aktive Karte bei 1366 px) mit 6–30 px
    über dem Rand – der Text selbst bricht innerhalb der Karte um und ist vollständig lesbar (Fotos und Textmaße
    geprüft, z. B. Ebstorf 844×390: Textbreite 127–772 px bei 844 px); dazu das dekorative Lottie-Element der
    Zutrittssystem-Seite (10 px). Designer-Layout, nicht geändert.
  - Fotos für den Kundenbericht: Ganzseitenfotos aus Sichtfenster-Kacheln nach nutzerähnlichem Scrollen
    (`seo/ganzseite_kacheln.mjs` im Arbeitsordner), damit Einblend-Animationen so erscheinen wie beim Nutzer.
- **Durchsicht aller Unterseiten (18.11.2026, 08:00–09:00 UTC, Kundenfrage „passen auch alle einzelnen Unterseiten?“):**
  alle 32 veröffentlichten Seiten als Ganzseitenfoto aus Sichtfenster-Kacheln bei 390×844 (Handy hochkant) und
  1366×768 (Laptop) erzeugt (`seo/alle_kacheln.sh` im Arbeitsordner) und Seite für Seite als Übersichtsblatt angesehen:
  Hero, Leuchtflächen, Karten, Karussells, Zeitleiste, Karte, FAQ, Partnerlogos, Footer-Block mit Leistungen und
  Standorten – auf allen Seiten vollständig und einheitlich; die Zutritt-Footer-Zeile sitzt nach der Korrektur auch am
  Laptop im Bild. Zwei scheinbare Auffälligkeiten waren Artefakte der Kachel-Montage (Nahtstellen in einer Karte der
  Ortsseiten, doppelt wirkende Sterne der Lüchow-Bewertungskarte) – direkt auf der Live-Seite fotografiert: korrekt.
  Wiederholte Überschriften auf den Blättern stammen von mitlaufenden (sticky) Überschriften, die in jeder Kachel
  erscheinen. Der Vimeo-Platzhalter auf den Ortsseiten ist der Consent-Platzhalter (nur essenzielle Cookies im Test).
- **Tablet-Durchsicht (18.11.2026, 09:00 UTC; elf Vorlagen bei 820×1180, fünf bei 1024×768) – Befund und Korrektur,
  Zutrittssystem, Block „Zusätzlich bekommst du“ (Türgriff):** Fünf Lottie-Ebenen (`lottie-1` bis `lottie-5`, je
  100 % der Blockbreite, Seitenverhältnis 0,4818) zeichnen die Kästchen (22,39 % × 14,70 % der Ebene), Icons und
  Verbindungslinien; die fünf Beschriftungen liegen in absolut positionierten Containern (08fd7c8, b76492c, 4d000ef,
  d20cee8, 38aacf7) mit festen Pixel-Offsets je Breakpoint (Designer-Einstellung). Gemessen per DOM-Geometrie der
  Lottie-Bilder gegen die Container bei 768–1920 px: Deckung nur ab 1512 px (dort ist der Block fest 1512 px breit);
  bei 1024, 1180, 1280 und 1440 px standen die Texte 25–86 px über der Kästchenmitte, teils über den Icons oder ganz
  außerhalb. Korrektur ohne Strukturänderung: `tools/zutritt_griff_beschriftung.py` ergänzt das Element-CSS des
  Blocks (Kennung `pv-griff`) um vier Media-Bereiche (768–1024, 1025–1280, 1281–1440, 1441–1511 px), die `top`,
  `left`, `--width` und `--min-height` der fünf Container als `calc(vw, px)` genau auf die Kästchen setzen (Ebenen-
  Versatz, Spalten-Ursprung 30 px bzw. 65 % der Fensterbreite und Rand je Breakpoint eingerechnet). Schrift, Einblend-
  Animation, Hover-Vergrößerung und Lottie-Hover unverändert; ab 1512 px greift nichts davon. Gespeichert 09:41 UTC
  über die Kette `griff_runde.sh` (Prüfung: nur `custom_css` von cb32d04, nur angehängt, 273 Elemente sonst
  identisch); Caches geleert. Live nachgemessen bei 820, 1024, 1180, 1280, 1366, 1440, 1512 und 1920 px: alle 40
  Platzierungen innerhalb der Kästchen, Textmitte −18 bis +6 px zur Kästchenmitte, Abstand zum Icon 10–37 px;
  Desktop-Werte identisch mit vorher. Bildschirmfotos 820/1024/1180/1366/1440 geprüft.

## Einheitliches Kopfmenü auf allen Seiten (20.11.2026)

**Auftrag des Kunden** (Screenshot des Handy-Menüs der neuen Seiten): das Kopfmenü auf allen Seiten so wie dort, „FAQ“
ganz unten, darüber „Komm in unser Team“; Start- und Kamera-Seite zusätzlich mit ihren eigenen Punkten („Mit digitalen
Schlüsseln Kosten sparen“ bzw. „Durch Videoüberwachung teure Schäden verhindern“, „So arbeiten wir zusammen“, „Über uns“);
Design des Menüs überall angleichen. Rückfragen beantwortet: eigene Punkte „sinnvoll, aber überall gleich“ einbauen;
Karriere-Seite bekommt dieselbe Kopfzeile; Impressum/Datenschutz/AGB behalten nur das Logo; Kontakt-, Termin- und
Danke-Seiten bleiben ohne Menü.

**Ausgangslage:** sechs verschiedene Menüs (Start „Main“ mit „Mehr“-Aufklappmenü, Kamera/Schlachthöfe „Menü
Kamerasysteme (Header)“ mit „Mehr“, Zutrittssystem „Secandary Menu“, Ortsseiten „Menü Lüneburg“/„Menü Uelzen“ mit
Sprungmarken, neue Seiten „Menü Leistungsseiten“ (Parallelsitzung, 20.11.)), die Karriere-Seite mit eigener HTML-Kopfzeile,
die Rechtsseiten nur mit Logo. Die Kopfzeile ist auf jeder Seite Teil des Inhalts (Container 192a273, auf Zutrittssystem
20a7a089) mit einem Elementor-Nav-Menü-Widget (2a487ab bzw. 35b5dc02).

**Zielstruktur (überall gleich, sieben Punkte):** Schließanlagen ▾ (Digitale Schließanlagen → Startseite, Elektronische
Schließanlagen → Zutrittssystem, Mechanische Schließanlagen, Schließsysteme im Vergleich, Für Hausverwaltungen),
Videoüberwachung ▾ (Kamera- & Videosicherheit, Videoüberwachung Schlachthöfe), Standorte, Ratgeber, Über uns, Komm in
unser Team, FAQ. Auf der Startseite stehen „Mit digitalen Schlüsseln Kosten sparen“ und „So arbeiten wir zusammen“ als
erste Einträge der Gruppe „Schließanlagen“, auf Kamera-/Schlachthofseite „Durch Videoüberwachung teure Schäden verhindern“
und „So arbeiten wir zusammen“ als erste Einträge der Gruppe „Videoüberwachung“; „Über uns“ und „FAQ“ zeigen jeweils auf
den eigenen Abschnitt (Start `/#Über`, `/#FAQ`; Kamera `/kamerasysteme/#Über`, `#FAQ`; Ortsseiten und neue Seiten
`#ueber`, `#FAQ`; Karriere `#ueber-uns`, `#faq`; Zutrittssystem ohne eigenen „Über uns“-Abschnitt → Startseite).
Kein „Mehr“ mehr – damit entfällt auch das Handy-Sonderverhalten vom 27.10.; die Gruppen sind auf dem Handy wie auf den
neuen Seiten auf- und zuklappbar.

**Menüs (WordPress, REST `wp/v2/menu-items`, Werkzeuge `wp/menu_edit.mjs` + `wp/menu_sync.py` im Arbeitsordner):**
Menü 20 „Menü Leistungsseiten“ um „Komm in unser Team“ und „FAQ“ ergänzt (Basis für Ortsseiten und neue Seiten); Menü 6
„Main“ und Menü 17 „Menü Kamerasysteme (Header)“ in die Zielstruktur umgebaut („Mehr“ gelöscht, Gruppen angelegt,
vorhandene Punkte umgehängt); Menü 15 „Secandary Menu“ (Zutrittssystem) neu aufgebaut („Zur Startseite“ entfällt, das
Logo und „Digitale Schließanlagen“ führen zur Startseite); neues Menü 22 „Menü Karriere“. Unverändert: Menüs 18/19
(Ortsseiten, nur noch im Footer in Verwendung) und 21 (Footer der neuen Seiten). Der Hoster drosselt die
Schnittstelle stark (429 nach fast jeder Anfrage, auch GET), deshalb liefen die Umbauten mit Wartezeiten über etwa
anderthalb Stunden; ein Fehler im eigenen Skript (Verweise auf neu angelegte Gruppen in Umhäng-Aktionen) ließ beim ersten
Durchgang einige Punkte als Waisen zurück, zweiter Durchgang nach Ist-Abgleich (`menu_sync.py`) korrigiert.

**Seiten (`tools/kopfmenue.py`, Kette `wp/kopf_runde.sh`: frischer Export → Werkzeug → Prüfung „nur Nav-Widget und
Pillen-Zeile geändert“ → Sperre über `modified_gmt` → Speichern):**
- 15 Ortsseiten (4496, 4735–4783, 4605) und 8 neue Seiten (5364–5395): Nav-Widget auf Menü 20; Start (31) bleibt auf
  Menü 6, Kamera (4313) und Schlachthöfe (4870) auf Menü 17, Zutrittssystem (3316) auf Menü 15. Überall gleiches
  Element-CSS (`handy_css_einheitlich`: Unterpunkte auf dem Handy in Poppins 400, 12 px, ohne 8-px-Rahmen links) und
  gleiche Maße: Menüpunkt-Abstand 20 px (vorher 30 px) und Pillen-Innenabstand 60 px links/rechts (vorher 80 px) –
  mit sieben Punkten brach das Menü ab 1441 px sonst in zwei Zeilen um (gemessen: 1032 px Bedarf bei 974 px Platz).
- Karriere (4408): Pillen-Kopfzeile als Kopie der Uelzen-Kopfzeile (Menü 22) als erster Abschnitt eingefügt, die eigene
  HTML-Kopfzeile `.pk-header` per CSS am neuen Container ausgeblendet; der Hero reserviert ohnehin 200/150/110/96 px
  nach oben, Abstand bleibt. Die früheren Sprungmarken „Offene Stellen“, „Warum wir“, „Bewerbung“ stehen weiter im
  Seiteninhalt (Buttons), nur nicht mehr im Menü.
- Gespeichert 18:56–19:46 UTC (27 Seiten) und 20:14 UTC (Karriere), alle „publish“, jede Prüfung bestanden.

**Prüfung (20:30–20:45 UTC, nach Cache-Leerung, `seo/kopf_check.mjs` im Arbeitsordner):** 14 Seiten (Start, Kamera,
Schlachthöfe, Zutrittssystem, Lüneburg, Celle, Karriere, Standorte, Ratgeber, Mechanische Schließanlagen,
Hausverwaltungen, ein Ratgeber-Artikel, Impressum, Kontakt) bei 1920, 1366, 1180, 1024 und 390 px: auf allen
Menüseiten dieselben sieben Punkte in einer Zeile (Höhe 53/51/47/44 px, kein Umbruch, keine JavaScript-Fehler); Handy:
Burger-Menü mit sieben Zeilen in Poppins 12 px, Gruppen per Tipp auf- und zuklappbar (Startseite: Gruppe
„Schließanlagen“ zeigt zuerst „Mit digitalen Schlüsseln Kosten sparen“ und „So arbeiten wir zusammen“, Kamera-Seite
entsprechend in „Videoüberwachung“); Impressum weiter nur Logo, Kontakt ohne Kopfzeile. Am Bildschirm öffnen die
Gruppen per Maus-Hover (Elementor/SmartMenus, `showOnClick` aus); im Prüf-Browser ohne echte Maus – und auf
Touch-Geräten – öffnet der erste Tipp das Aufklappmenü, der zweite folgt dem Link. Aufklappmenü weiß mit der globalen
Aufklapp-Typografie, wie auf den neuen Seiten des Vortags.

**Nebenbefund Footer:** Die Footer-Menüs (Widgets a430424/59b27e3) spiegeln je Seite dasselbe WordPress-Menü wie die
Kopfzeile; auf Startseite, Kamera-/Schlachthof- und Zutrittsseite zeigen sie jetzt die Gruppenstruktur (am Bildschirm mit
Aufklapp-Pfeilen, auf dem Handy flach, weil das Footer-CSS vom 27.10. Gruppenüberschriften ausblendet und Unterpunkte
zeigt), die Ortsseiten weiter ihre alten Sprungmarken-Menüs 18/19 und die neuen Seiten das flache Menü 21. Nicht Teil des
Auftrags (Kopfmenü); Vereinheitlichung der Footer-Menüs (z. B. alle auf das flache Menü 21) als Vorschlag offen.

## Footer-Menüzeile wie die Kopfzeile (20.11.2026, Entscheidung des Kunden)

**Entscheidung** (Rückfragen 21:00 UTC): Footer-Menüzeile überall so wie auf der Startseite (dieselbe Gruppenstruktur wie
das Kopfmenü, am Bildschirm mit Aufklappen, auf dem Handy flach); in der Gruppe „Schließanlagen“ entfällt überall der
Unterpunkt „Digitale Schließanlagen“ (die Gruppe selbst führt zur Startseite); Karriere behält ihren eigenen HTML-Footer;
Impressum/Datenschutz/AGB bleiben ohne Footer-Menüzeile.

**Menüs:** „Digitale Schließanlagen“ aus allen fünf Kopfmenüs gelöscht (6, 17, 15, 20, 22; REST, 21:18 UTC). Endstand
je Menü: Schließanlagen ▾ (Elektronische, Mechanische, Schließsysteme im Vergleich, Für Hausverwaltungen; Startseite
zusätzlich vorn „Mit digitalen Schlüsseln Kosten sparen“ und „So arbeiten wir zusammen“), Videoüberwachung ▾ (Kamera- &
Videosicherheit, Schlachthöfe; Kamera-Menü zusätzlich vorn „Durch Videoüberwachung teure Schäden verhindern“ und „So
arbeiten wir zusammen“), Standorte, Ratgeber, Über uns, Komm in unser Team, FAQ.

**Seiten (`tools/footer_menue.py`, Kette `wp/footer_runde.sh`):** Footer-Nav-Widgets (59b27e3 Handy senkrecht, a430424
Bildschirm waagerecht) auf den 15 Ortsseiten (bisher Menü 18/19) und den 8 neuen Seiten (bisher Menü 21) auf das Menü
der Kopfzeile „menue-leistungsseiten“ gestellt; Start, Kamera, Schlachthöfe und Zutrittssystem zeigten im Footer schon das
Menü der Kopfzeile. Nebenbefund dabei: Die 13 Ortsseiten-Kopien 4735–4783 (08.11.) hatten das Steuerungs-Widget
„Handy-Darstellung“ vom 02.11. (b1ab0ce, `tools/handy_darstellung.py`) nie bekommen – also weder das flache
Footer-Menü noch die Querformat-Regeln (Erklärvideo nebeneinander, mitlaufende Textspalte, Türfoto ohne Mindesthöhe).
Die Kette ergänzt es dort aus der Lüneburg-ID-Tabelle (gleiche Element-IDs, Prüfung je Seite; das erzeugte Widget ist
byteidentisch mit dem von Lüneburg). Gespeichert: neue Seiten 21:20–21:36 UTC, Ortsseiten 21:36–22:10 UTC, 23/23 OK.

**Zwischenfall WP Rocket (21:58 UTC, Meldung der Parallelsitzung):** Jedes Elementor-Speichern lässt WP Rocket seine
Minify-/Background-CSS-Dateien (`/wp-content/cache/min/…/eael-<ID>.css`, `/wp-content/cache/background-css/…/post-<ID>.css`)
neu erzeugen, das gecachte HTML der *anderen* Seiten verwies aber weiter auf die alten Dateinamen → 404, Seiten ohne
Stylesheet (u. a. 5364, 4313, 3316, 4605, 5375, 5368). Sofortmaßnahme: Kette gestoppt, beide Caches geleert, Kette so
umgebaut, dass nach jedem Speichern WP Rocket (type=all) und Varnish geleert werden; Rest der Kette damit gefahren.
Abschlussprüfung 22:12 UTC (`seo/cache_css_404.py`): alle 31 Sitemap-Seiten mit Desktop- und Handy-UA, 186 verlinkte
Cache-/Seiten-CSS-Dateien, alle HTTP 200, keine Fehler. **Regel für alle weiteren Speicherläufe:** nach jedem
Elementor-Speichern beide Caches leeren (die Kettenskripte tun das jetzt), danach die 404-Prüfung.

**Prüfung Footer (22:15 UTC):** Lüneburg, Celle (Kopie mit neuem Steuerungs-Widget), Standorte und Startseite am
Bildschirm 1920 px: Footer-Zeile mit den sieben Punkten und Aufklapp-Pfeilen; Handy 390 px: flache Liste (Gruppen-
überschriften ausgeblendet, Unterpunkte als Zeilen) wie auf der Startseite; Kopfmenü auf Celle ohne JavaScript-Fehler,
Gruppen klappbar.

## SEO „Sicherheitsfirma“: unsichtbare Felder auf 27 Seiten, Entwurf /sicherheitsfirma/ (03.12.2026)

**Auftrag und Entscheidungen** (Rückfragen 03.12.): Alle Inhaltsseiten auf „Sicherheitsfirma“ und das Technik-Umfeld
(Sicherheitsunternehmen, Sicherheitstechnik, Sicherheitslösungen/-systeme für Unternehmen) ausrichten, immer mit Bezug auf die
üblichen Standorte. Nur unsichtbare Felder (Seitentitel, Meta-Beschreibungen, Alt-Texte, Strukturdaten), keine Überschrift
und kein sichtbarer Text geändert; Abgrenzung „Technik, kein Wachdienst“; für die Suchabsicht eine neue Seite
`/sicherheitsfirma/` als Entwurf. Einzelheiten und alle Alt/Neu-Werte in `SEO-SICHERHEITSFIRMA.md`.

**Yoast (REST des Massenbearbeitungs-Editors):** 27 Seiten (Start, Zutritt, Kamera, Schlachthöfe, Standorte, mechanische
Schließanlagen, Schließsysteme, Hausverwaltung, Ratgeber, drei Artikel, 15 Ortsseiten): Titel, Meta-Beschreibung,
Fokus-Keyphrase, Social-Titel/-Beschreibung. Titelbreite mit Schriftmessung (~600 px) und Meta-Länge (≤ 155 Zeichen) vor dem
Schreiben geprüft. Die drei Ratgeber-Artikel behalten ihre Frage-Titel, der Begriff steht dort in der Meta-Beschreibung.
Live geprüft: `<title>`, Meta-Beschreibung, og:title. Inventar danach: 24/27 Titel und 27/27 Meta-Beschreibungen mit dem
Begriff, alle H1 unverändert. Alt-Texte: 8 Mediendateien (u. a. Türgriff und Deutschlandkarte der Startseite).

**Strukturdaten (`tools/schema_sicherheitsfirma.py`, Kette `wp/schema_runde.sh`):** Der LocalBusiness-Knoten im
JSON-LD-HTML-Widget jeder Seite bekommt `description` (Sicherheitsfirma für Sicherheitstechnik in {Ort} und Umgebung …, kein
Wachdienst) und `knowsAbout` (sechs Fachgebiete). Je Seite frischer Export → Werkzeug → strenge Prüfung (nur ein Widget, darin
nur diese zwei Felder) → Sperre auf `modified_gmt` → Speichern → WP Rocket (type=all) und Varnish leeren (Regel vom 20.11.).
27/27 gespeichert 22:02–23:06 UTC, 0 Seitenfehler; Live-Prüfung 27/27 (Knoten mit beiden Feldern, JSON gültig). Befund dabei:
Das Essential-Addons-Akkordeon gibt auf den Seiten mit FAQ bereits einen eigenen FAQPage-Block aus – die neue Seite bekommt
deshalb keinen zweiten FAQPage-Knoten im Widget (Doppelung wäre ein Fehler in der Rich-Result-Prüfung).

**Neue Seite 5797 `/sicherheitsfirma/` (Entwurf, `tools/sicherheitsfirma_seite.py`):** aus dem Export der Standorte-Seite
gebaut (gleiche Abschnitte, Animationen, Formatierungen), Texte in den vorhandenen Widgets getauscht, 15 Ortszeilen mit
Link „Sicherheitsfirma {Ort}“, FAQ-Akkordeon mit sechs Fragen, Schema (LocalBusiness, WebPage, drei Service-Knoten,
ItemList der Ortsseiten), Yoast-Felder gesetzt. Nicht veröffentlicht, in keinem Menü; Vorschau als Desktop und Handy
fotografiert und dem Kunden zur Freigabe geschickt. Offen: Freigabe der Texte, Veröffentlichung, Verlinkung (Vorschlag:
Footer-Liste „Leistungen“ und Standorte-Seite).

**Cache-404-Prüfung 23:15 UTC** (`seo/cache_css_404.py`, 31 Sitemap-Seiten, Desktop- und Handy-UA): 186 verlinkte
Cache-/Seiten-CSS-Dateien, alle HTTP 200, keine Fehler. **Abstimmung:** Die Parallelsitzung hat während der Speicherläufe
nicht gespeichert und den Entwurf 5797 nicht angefasst; ihr wurde (nur gelesen, REST) ein Befund zu den Gravity-Forms-
Bestätigungen übergeben: Die HQ-Bestätigungen der Formulare 2, 4 und 6 leiten auf die Seiten „Termin Gebucht“ (823/4392),
die Standard-Bestätigungen auf die Terminseiten (3617/4391) – zu prüfen, ob das so gewollt ist; keine Test-Absendungen.

## SEO-Runde „Sicherheitstechnik“ eingespielt (06.12.2026)

**Auftrag:** Die Parallelsitzung (Branch `claude/kind-mendel-syekxj`, Commit c20b1e5, Ordner `neue-seiten/seo-sicherheitstechnik/`)
hat ein geprüftes Änderungspaket für 31 Seiten übergeben und um das Einspielen gebeten, weil sie in ihrem neuen Container keinen
WordPress-Zugang mehr hat. Weil das Paket die Entscheidung des Kunden vom 03.12. an diese Sitzung umkehrt („Sicherheitsfirma“
vorn im Titel, nur unsichtbare Felder) und sichtbaren Text ändert, wurde es nicht auf Zuruf der Parallelsitzung eingespielt,
sondern dem Kunden hier vorgelegt. **Entscheidung des Kunden (20:00 UTC):** „komplett einspielen, aber nicht auf der
Startseite die sichtbaren Texte ändern“. Inhalt: Yoast-Titel „Sicherheitstechnik {Ort}“ vorn (28 Seiten, Ratgeber-Artikel
behalten ihre Titel), „Sicherheitsfirma“ bleibt in Meta-Beschreibung und Strukturdaten; Meta-Beschreibungen für 31 Seiten
(auch Karriere, Impressum, Datenschutz, AGB); je Unterseite ein bis zwei Sätze mit „Sicherheitstechnik“ bzw. „Zutrittskontrolle
mit Transponder“ in bestehenden Textabsätzen (Ortsseiten: Widgets 7df04ae und 88e4e41; nie Überschriften); Fußzeile
„© 2026 Provision Infra GmbH“ → „ProVision“ (Widget 11e9a72; laut Impressum die richtige Schreibweise; auf der Startseite
nach Kundenwunsch belassen); `knowsAbout` + 6 Einträge auf 27 Seiten; Service-Knoten `{url}#sicherheitstechnik` auf den
15 Ortsseiten. Begründung der Parallelsitzung aus Google-Vorschlägen: „sicherheitsfirma lüneburg“ wird zu „sicherheitsdienst
lüneburg“ (Wachdienst) umgebogen, „sicherheitstechnik lüneburg/uelzen/celle/gifhorn/winsen luhe“ existieren als Vorschläge.

**Vorprüfung vor dem ersten Speichern:** Trockenlauf von `seo_anwenden.py` gegen die 27 Save-Exporte vom 03.12.: 27/27 ohne
Abbruch (jede Fundstelle genau einmal). Titelbreiten gemessen: alle unter 600 px (längster Lüchow 587 px). Eigene strenge
Prüfung `tools/pruefung_sicherheitstechnik.py` je Seite: Seiteneinstellungen und Elementbaum (IDs, Reihenfolge) unverändert,
Überschriften nie, jedes geänderte Textfeld durch genau eine Operation erklärt (Fußzeile mindestens eine), im JSON-LD nur
`knowsAbout`-Erweiterung im LocalBusiness-Knoten und höchstens ein angehängter Knoten, der der Operation gleicht, HTML
außerhalb des JSON identisch; an den 27 Trockenlauf-Ausgaben 27/27 bestanden. WordPress-Sitzung vom 03.12. war abgelaufen,
20:02 UTC erneuert.

**Einspielen (Kette `st_runde.sh` im Sitzungs-Arbeitsordner, Regel vom 20.11.):** je Seite frischer Export → `seo_anwenden.py`
→ `pruefung_sicherheitstechnik.py` → Sperre auf `modified_gmt` → Elementor-Save → WP Rocket (type=all) und Varnish leeren.
Pilot Celle (4751): Export 20:06:32, Save 20:07:39 UTC, Live-Kontrolle und Handy-Fotos der beiden Absätze und der Fußzeile
in Ordnung. Rest (14 Ortsseiten, 11 Leistungs-/Ratgeberseiten, Startseite, Impressum, Datenschutz, AGB): 20:10–21:15 UTC,
29/29 gespeichert, 29/29 Prüfungen bestanden, 0 Abbrüche, alle 58 Cache-Leerungen HTTP 200. Nebenbefund: Auf Bad Bodenteich
(4739) und Wittingen (4783) meldete die Editor-Konsole „Client creation request timed out after 15000ms“ (Browser-seitig im
Elementor-Editor); beide Speicherungen waren erfolgreich und die Seiten sind live geprüft. **Yoast (21:15–21:16 UTC):**
31/31 Titel/Beschreibungen und 31/31 Social-Felder über die REST-Routen des Massenbearbeitungs-Editors; die Social-Felder
wurden auf dieselben Werte gesetzt, weil sie seit dem 03.12. explizit gesetzt sind und sonst „Sicherheitsfirma“ in og:title
geblieben wäre; Fokus-Keyphrasen bleiben wie zuvor leer; Impressum/Datenschutz/AGB nur Beschreibung, ihre Titel blieben
(„Impressum - ProVision Infra“ usw.). Gesetzte Werte: `elementor/seo/sicherheitstechnik-2026-12-06.json`.

**Live-Kontrolle 21:17 UTC (`live_check_st.py`, 31 Seiten, Desktop-UA):** `<title>` und Meta-Beschreibung wie im Paket,
jeder eingefügte Satz im sichtbaren Text vorhanden, Fußzeile „© 2026 ProVision Infra GmbH“ und alte Schreibweise weg (Startseite
wie gewünscht unverändert), `knowsAbout` enthält die sechs neuen Einträge, Service-Knoten auf allen 15 Ortsseiten identisch mit
der Operation, alle JSON-LD-Blöcke gültig, alle H1 gleich dem Inventar vom 03.12. (31/31, 0 Abweichungen).

**Cache-404-Prüfung 21:24 UTC** (`seo/cache_css_404.py`, 31 Sitemap-Seiten mit Desktop- und Handy-UA): 186 verlinkte
Cache-/Seiten-CSS-Dateien, alle HTTP 200, keine Fehler.

**Nicht gemacht:** Indexierungsanfragen in der Search Console (Google-Zugang vom Kunden nur lesend freigegeben, automatische
Anmeldung scheitert am Captcha) – der Kunde stellt sie selbst oder wartet auf den normalen Crawl. **Abstimmung:** Die
Parallelsitzung hat während des Laufs nicht gespeichert und den Entwurf `/sicherheitsfirma/` (5797) nicht angefasst; sie bekam
Speicherzeiten und Ergebnis.

## Weiße Unterseiten ohne Gestaltung: WP-Rocket-Kopie des Seiten-Stylesheets fehlte (22.12.2026)

**Meldung des Kunden:** /zutrittssystem/ und viele Unterseiten mit optischen Fehlern und viel weißem Hintergrund.

**Befund (17:00 UTC, nur lesend):** Jede Seite verlinkt statt ihres Elementor-Stylesheets `uploads/elementor/css/post-<ID>.css`
die von WP Rocket umgeschriebene Kopie `cache/background-css/1/…/post-<ID>.css` (Funktion „LazyLoad für CSS-Hintergrundbilder“,
Einstellung `lazyload_css_bg_img` = an). Diese Kopie antwortete auf 33 von 37 geprüften Seitenansichten mit 404 (Desktop- und
Handy-UA); nur Startseite und Kamera-Seite waren intakt. Damit fehlte den Seiten das komplette Seiten-Stylesheet: keine
Abschnittshintergründe, keine Spalten, keine Abstände, Überlauf 8 px (Desktop) bzw. 139 px (Handy), 72–90 % weiße Fläche im
Ganzseiten-Foto gegenüber 0,2 % auf intakten Seiten. Das ausgelieferte HTML stammte vom 18.12.2026 09:25 UTC
(`wpr_t`-Stempel), seit dem 06.12. hatte niemand eine Seite gespeichert (REST `modified_gmt` aller Seiten geprüft). Ursache ist
also nicht eine Bearbeitung wie am 20.11., sondern das Zusammenspiel der Cache-Schichten: WP Rocket leert seinen Cache
automatisch alle 10 Stunden (`purge_cron_interval` = 10) und löscht dabei die background-css-Kopien; Varnish liefert aber
weiter das alte HTML mit dem Verweis auf die gelöschte Datei aus, weil das WP-Rocket-Add-on für Varnish aus ist
(`varnish_auto_purge` = aus) und der Preload von WP Rocket die Seiten aus Varnish statt aus WordPress bekommt. Die Datei
wird deshalb nicht neu erzeugt, bis jemand Varnish leert. Weitere Einstellungen zur Einordnung: `minify_css` an,
`manual_preload` an, `cache_mobile` nicht gesetzt, Cloudflare aus. Als „fehlgeschlagen“ gemeldete Bilder im ersten
Browser-Durchlauf waren abgebrochene Lazy-Load-Anfragen beim Schließen des Browsers; alle elf Dateien liefern HTTP 200.

**Sofortmaßnahme 17:09 UTC:** WP Rocket (type=all) und Varnish über die Admin-Leisten-Links geleert (beide 200). Danach
Prüfung aller 31 Sitemap-Seiten mit Desktop- und Handy-UA: 714 verlinkte Cache-/Seiten-CSS-Dateien, alle HTTP 200, 0 defekt;
/zutrittssystem/ liefert frisches HTML mit allen elf Stylesheets.

**Bildschirmfotos aller 31 Seiten nach der Leerung (17:10–17:27 UTC, Desktop 1440 px und Handy 390 px, Ganzseite):** weiße
Fläche auf allen Inhaltsseiten 0,1–0,3 % (vorher 72–90 % auf den defekten Seiten), kein horizontaler Überlauf mehr, keine
Konsolenfehler außer auf den vier unten genannten Seiten. Impressum, Datenschutz und AGB sind planmäßig weiße Textseiten
(49–76 %). Die mobile Startseite zeigt im Ganzseitenfoto ab 16 384 px eine weiße Fläche; das ist eine Grenze des
Foto-Werkzeugs (Chromium), im echten Handy-Fenster sind FAQ und Fußzeile vorhanden (gesondert geprüft). Als „fehlgeschlagen“
gezählte Bildanfragen sind beim Schließen des Browsers abgebrochene Lazy-Load-Anfragen (Stichprobe: alle liefern 200) und
der Google-Tag-Manager-Aufruf, den das Prüf-Netz blockiert.

**Fremde Schrift-Verweise auf vier Seiten (Befund 17:20 UTC):** /bienenbuettel/, /bleckede/, /winsen-luhe/ (je acht) und
/agb/ (zwei) enthielten im `<head>` Zeilen der Form
`<link crossorigin data-rocket-preload as="font" rel="preload" href="https://195-201-59-44.nip.io////fonts.googleapis.com/css2/xmlrc.php.mu.woff2">`
(weitere Namen: `xmlrc.php.pub`, `xmlrc.php.up`, `xmlrc.php.th__hello-elementor`, `xmlrc.phtml.*`, `xmlrc.txt.*`) bzw.
`https://localhot.lhr.rocks/tcc87e686//fonts.googleapis.com/css2/roboto.woff2`. Das Attribut `data-rocket-preload` stammt von
WP Rockets „Schriften automatisch vorladen“ (`auto_preload_fonts` = an): Die Schriftadressen kommen aus den „vorrangigen
Elementen“, die ein Beacon-Skript aus Besucher-Browsern an die Website meldet, und werden als Preload-Links ausgegeben. Diese
Adressen sind keine Schriften, sondern sehen nach gezielten Versuchen aus, WP Rocket zum Abrufen fremder Dateien mit PHP-Namen
zu bringen (Zielorte laut Namen: Webroot „pub“, mu-plugins „mu“, uploads „up“, Theme „hello-elementor“). Folge auf der
Website: je vier bis fünf fehlgeschlagene Anfragen an fremde Hosts und ebenso viele Konsolenfehler pro Seitenaufruf; die
echten Schriften luden normal. Keine der Dateien ist auf der Website vorhanden (HEAD auf `/xmlrc.php`,
`/wp-content/mu-plugins/xmlrc.php`, `/wp-content/uploads/xmlrc.php` und `.phtml`, `/wp-content/themes/hello-elementor/xmlrc.php`
→ 404; PHP unter uploads liefert grundsätzlich 403). Der Wordfence-Scan vom 22.12. 05:34 meldet keine unbekannten oder
veränderten Dateien (25 Hinweise: 24 ausstehende Updates, eine Datei, siehe unten).

**Zusammenhang mit WP Rocket 3.23.5.1:** Für WP Rocket vor 3.24.2 ist eine kritische, aktiv ausgenutzte Lücke veröffentlicht
(CVE-2026-125812, Codeausführung ohne Anmeldung), die greift, wenn „LazyLoad für CSS-Hintergrundbilder“ oder „Schriften lokal
hosten“ aktiv ist; hier war die erste Option an, die zweite aus. Vor 3.24.4 ist zusätzlich eine Inhaltseinschleusung gemeldet,
zu der die obigen Preload-Links passen. Wordfence listet das Update 3.23.5.1 → 3.24.4 als ausstehend. Quellen: Patchstack-
Datenbank zu WP Rocket (`patchstack.com/database/wordpress/plugin/wp-rocket/vulnerabilities`), Bleeping Computer „Hackers exploit
critical WordPress WP Rocket flaw to breach sites“.

**Maßnahmen 17:33 UTC:** „Vorrangige Elemente bereinigen“ (WP Rocket, löscht die gemeldeten Beacon-Daten), danach WP Rocket und
Varnish geleert; alle vier Seiten enthalten mit Desktop- und Handy-UA keine fremden Verweise mehr. Solange „Schriften
automatisch vorladen“ an bleibt, kann das Beacon die Daten erneut liefern; die Links kämen dann wieder.

**Empfohlene Einstellungsänderungen (offen, Entscheidung des Kunden; die Umstellung durch die Sitzung wurde vom
Freigabe-Filter gestoppt und ist nicht erfolgt):** 1. WP Rocket → Medien → „LazyLoad für CSS-Hintergrundbilder“ ausschalten
(`lazyload_css_bg_img`): beseitigt die Ursache der weißen Seiten vom 20.11. und 22.12. (die Seiten verlinken dann wieder ihr
festes `uploads/elementor/css/post-<ID>.css`) und schließt zugleich die Voraussetzung der kritischen Lücke in WP Rocket vor
3.24.2. 2. WP Rocket → Vorladen → „Schriften automatisch vorladen“ ausschalten (`auto_preload_fonts`), bis das Update
eingespielt ist: verhindert, dass fremde Beacon-Daten als Preload-Links ausgegeben werden. 3. WP Rocket auf 3.24.4 (oder neuer)
aktualisieren. 4. Optional WP Rocket → Add-ons → Varnish einschalten (`varnish_auto_purge`), damit jede WP-Rocket-Leerung
auch Varnish leert; bis dahin gilt der Handgriff aus der Anleitung (beide Caches leeren). Nach jeder dieser Änderungen: beide
Caches leeren und `tools/css404_alle.py` laufen lassen.

**Wordfence-Hinweis zu `provenexpert.php`:** Wordfence stuft `wp-content/themes/Landeseiten-Child-Theme-main/provenexpert.php`
als „scheint bösartig oder unsicher“ ein (gefunden beim Scan am 21.12. 17:29). Lesende Prüfung über den Theme-Editor: 157
Zeilen, der offizielle ProvenExpert-PHP-Schnipsel (Kopfkommentar von ProvenExpert, Abruf von `api_rating_v3.json` per cURL,
Zwischenspeicher-JSON und Fehlerdatei per `file_put_contents`, Anpassung vom 17.11.2026 zum Entfernen des Product-Schemas). Kein
`eval`, `base64_decode`, `gzinflate` oder `system`, keine Auswertung von GET/POST. Einstufung: Fehlalarm wegen cURL plus
Dateischreiben plus Zugangsdaten im Theme. Schönheitsfehler: Zwischenspeicher- und Fehlerdatei landen über
`dirname($_SERVER['SCRIPT_FILENAME'])` im Webroot (`/provenexpert_….json`, `/provenexpert_error.txt`). Nicht geändert.

**Video auf /kamerasysteme/ (Auftrag vom 22.12.):** hochgeladene Datei „AD1 Kameraüberwachung_Hook 2 _16x9.MP4“ (1920×1080,
25 fps, 71 s, 80 MB, H.264/AAC) mit ffmpeg nach 1280×720 gewandelt (H.264 CRF 23, AAC 128 kbit/s stereo, faststart):
`kamera-hook-720p-ton.mp4`, 13,6 MB, 1,5 Mbit/s, Mediathek-ID 5920. Vorschaubild: auf Wunsch des Kunden („zeige das Anfangsbild des Videos auch als Standbild“) das erste Bild des Videos
(Sekunde 0, Handy mit Kameraaufnahme): `kamera-hook-anfang.jpg` (1280×720), ID 5926, am 22.12. gegen 17:46 UTC veröffentlicht;
zwei zuvor hochgeladene Standbilder (ID 5919 aus Sekunde 1,5, ID 5921 aus Sekunde 12,5) wurden nach dem jeweiligen Austausch
endgültig gelöscht. Einbau nach
dem Muster des Startseiten-Videos (Widget 25dcfcf: Vorschaubild mit gelbem Play-Symbol 50 px, Eckenradius 24, Rahmen-Innenabstand
5 px): im Abschnitt „Video und drei Punkte“ (371b95f) im Rahmen-Container a80975c das Logo-Bild d12f060 durch das Video-Widget
72047ad ersetzt (`video_type` hosted, `hosted_url` ID 5920, `poster` und `image_overlay` ID 5926, `show_image_overlay` yes,
Steuerelemente an, kein Autoplay, Ton an beim Abspielen); Rahmen: Innenabstand 40/24 → 5 px rundum, Mindesthöhen 320/240/190 px
entfernt, Bezeichnung „Logo-Rahmen“ → „Video-Rahmen“. Alles andere unverändert (strenge Prüfung
`tools/pruefung_video_kamera.py`: nur a80975c und das ersetzte Kind; im Nachexport zusätzlich nur Elementors `htmlCache` des
Shortcode-Widgets 58f5076 neu erzeugt). Ablauf: Export aus dem Editor 17:18 UTC → Autosave mit Vorschau 17:30 (Desktop: Video
664×374 px im Rahmen, Handy: 316×178 px) → Veröffentlichung gegen 17:39 UTC → beide Caches geleert → Live-HTML mit Desktop- und
Handy-UA enthält das Video-Widget, MP4 (`video/mp4`, 13 622 471 Byte, Accept-Ranges) und Vorschaubild liefern 200. Das Logo
bleibt in der Mediathek (ID 4479) und im LocalBusiness-Schema. Werkzeuge: `tools/video_kamera_einbauen.py`,
`tools/pruefung_video_kamera.py`; aktueller Export in `elementor/kamera-seite.elements.json`.

**Videos auf dem Handy im Rahmen statt im Vollbild (Auftrag vom 22.12., 17:54 UTC):** iOS Safari öffnet ein `<video>` ohne das
Attribut `playsinline` im Vollbild-Player. Elementors Video-Widget setzt `playsinline` nur über „Auf Mobilgeräten abspielen“, und
dieser Schalter ist an „Autoplay“ gebunden (inaktive Schalter werden beim Rendern verworfen), Autoplay ist hier unerwünscht.
Lösung wie bei den übrigen Steuerungen der Seiten: ein Container „Steuerung Video (Handy im Rahmen)“ am Seitenende mit einem
HTML-Widget, dessen Skript allen `.elementor-widget-video video` die Attribute `playsinline` und `webkit-playsinline` gibt (beim
Laden und vor jedem Klick auf ein Video-Widget). Kamera-Seite 4313: Container 5fd3afb, Widget 36da560, veröffentlicht 17:54 UTC,
beide Caches geleert. Prüfung im iPhone-Profil (Playwright, Cookie-Fenster ausgeblendet): Attribut vor dem Klick gesetzt, nach
dem Klick auf das Vorschaubild läuft das Video im Rahmen weiter (`paused` false, kein `fullscreenElement`, Overlay entfernt,
Ton an), keine Seitenfehler. Werkzeug: `tools/video_inline_handy.py` (hängt den Steuerungs-Container an einen Export an).

**Video auf /ratgeber/ (Auftrag vom 22.12., Vorschau 17:58 UTC, veröffentlicht 19:52 UTC):** hochgeladene Datei
„AD2 Kameraüberwachung_Hook 1 _16x9.MP4“ (1920×1080, 25 fps, 80 s, 69 MB) → `ratgeber-hook-720p-ton.mp4` (1280×720, H.264
CRF 23, AAC 128 kbit/s, 10,8 MB, 1,1 Mbit/s), Mediathek-ID 5934. Standbild auf Kundenwunsch aus dem Abschnitt „S-Tier“ des
Videos (Sekunde 46,0: Sprecher mit der Karte „S-Tier Videoüberwachung + Live-Alarm & Zentrale 5/5“): `stier_46.0.jpg` →
Mediathek-ID 5938 (Alternative wäre Sekunde 49,2: Monitor mit Kamerabildern und derselben Karte mit drei Häkchen). Die
Ratgeber-Seite 5383 hat denselben Rahmen wie die Startseite (Abschnitt „Einleitung + Film“ 34dc7fa → 0a52747 mit Video-Widget
25dcfcf, bisher Vimeo-Film mit Overlay `image-51.png`). Änderung im Widget 25dcfcf: `video_type` vimeo → hosted, `hosted_url`
ID 5934, `poster` und `image_overlay` ID 5938, Bezeichnung „Film Einbruchschutz Tier-Ranking (selbst gehostet)“; Play-Symbol,
Eckenradius und Rahmen unverändert; dazu der Steuerungs-Container für die Handy-Wiedergabe (Container 86e89f7, Widget ef26a27).
Nach Freigabe des Kunden 19:52 UTC veröffentlicht, beide Caches geleert. Live geprüft: Rahmen an derselben Stelle wie auf der
Kamera-Seite, Standbild da, Handy spielt im Rahmen mit Ton, 37 Seiten ohne fehlende Dateien (19:55 UTC). Werkzeug:
`tools/video_ratgeber_einbauen.py`.

## Plugin- und Theme-Updates nach Freigabe des Kunden (22.12.2026)

**Auftrag:** „updates bestätigen“ (22.12., nach dem Hinweis auf 24 ausstehende Updates im Wordfence-Scan). Vorgehen: WP Rocket
zuerst (schließt CVE-2026-125812), dann Elementor + Elementor Pro gemeinsam, dann die übrigen Plugins, zuletzt die Themes;
nach jedem Schritt beide Caches geleert, `tools/css404_alle.py` über alle 31 Seiten und Stichproben-Fotos von sechs Seiten
(Startseite, Zutrittssystem, Kamerasysteme, Lüneburg, Ratgeber, Mechanische Schließanlagen; Desktop und Handy) mit der
Ausgangslage von 17:57–18:08 UTC verglichen (714/714 CSS-Dateien, weiße Fläche 0,1–0,3 %, Seitenhöhen notiert). Die
Sammelaktualisierung lief über WordPress → Aktualisierungen (update-core.php), Skript `updates.mjs` in der Sitzung.

**Schritt 1, WP Rocket 3.23.5.1 → 3.24.4 (gegen 18:10 UTC):** Update erfolgreich (Plugin-Liste zeigt 3.24.4). Einstellungen
unverändert übernommen (`lazyload_css_bg_img` an, `auto_preload_fonts` an, `host_fonts_locally` aus, `varnish_auto_purge`
aus, Lebensdauer 10 h). Nach Cache-Leerung 18:19 UTC: 714/714 CSS-Dateien laden, Stichproben identisch zur Ausgangslage
(gleiche Seitenhöhen, weiße Fläche gleich). Hinweis für künftige Läufe: die Fertigmeldung des WordPress-Updaters steht im
eingebetteten Rahmen; das Skript erkennt sie seit diesem Lauf an „abgeschlossen“/„Zurück zur …“.

**Schritt 2, Elementor 4.3.5 → 4.4.4 und Elementor Pro 4.1.1 → 4.4.4 (18:31–18:43 UTC):** Update erfolgreich, kein
Datenbank-Update-Hinweis von Elementor, nur Werbehinweise (RocketCDN, „AI agents“). Nach Cache-Leerung: 714/714 CSS-Dateien,
Stichproben identisch zur Ausgangslage. Export der Kamera-Seite 4313 danach mit dem zuletzt gespeicherten Stand verglichen:
gleiche Elemente und Seiteneinstellungen, Unterschiede nur im `htmlCache` von Shortcode-/Video-Widgets (unkritisch).

**Schritt 3, die übrigen 13 Plugins in einem Durchgang (18:56–18:57 UTC):** All-in-One WP Migration 7.112 → 7.114 und
Unlimited Extension → 2.90, Angie 1.1.19 → 1.1.20, Borlabs Cookie 3.4.6 → 3.5.0, Essential Addons 6.8.5 → 6.8.14 und Pro
7.0.5 → 7.1.2, Gravity Forms 3.1.3 → 3.3.0, Gravity SMTP 2.3.4 → 2.3.7, GTM4WP 2.0.6 → 2.1.2, Imagify 2.3.4 → 2.3.6,
Landeseiten Form for Gravity Forms 2.3.7 → 2.5.0, Wordfence 9.0.2 → 9.2.1, Yoast SEO 28.7 → 29.1. Alle 21 Plugins der Seite
sind danach aktiv (die frühere Zählung „37 Plugins“ in diesem Dokument war zu hoch: das Zählskript hatte die 16 Update-Zeilen
der Plugin-Liste mitgezählt; es sind 21 Plugins, dazu 3 Must-Use-Plugins und 1 Drop-in). Nach Cache-Leerung: 714/714
CSS-Dateien, Stichproben wie zuvor, keine Konsolenfehler.

**Auffälligkeit bei der Prüfung nach Schritt 3, keine Folge der Updates:** /zutrittssystem/ ist 63 px (Desktop) bzw. 175 px
(Handy) höher als in der Ausgangslage. Bildvergleich: der Abschnitt „Such dir das passende Paket aus“ hat neue Texte
(„Mindestbetrag für 10 Türen“, „Berechtigungen ändern in 24 Stunden“, „2x Vor-Ort-Wartung pro Jahr, zzgl. Anfahrt“,
„10 % Nachlass auf Erweiterungen“ statt 20 %, längerer Hinweistext unter den Paketen). Das ist eine inhaltliche Bearbeitung der
Seite, von dieser Sitzung nicht angefasst: Revisionen 5949–5951 vom 22.12. 18:54 UTC, gespeichert mit dem Konto `claude-test`
(ebenso 5931–5933 um 17:49 UTC). Laut Wordfence-Anmeldeprotokoll kam die passende Anmeldung um 17:45 UTC aus der Claude-Desktop-App auf einem
Mac im Raum Hamburg, also sehr wahrscheinlich vom Kunden selbst; Bestätigung steht aus. Daneben im Protokoll: am 18.12. zwei
angeforderte Passwortzurücksetzungen (08:16 und 08:17 UTC) und eine fehlgeschlagene Anmeldung für „hey“ (08:39 UTC) aus München,
Linux-Rechner; Herkunft beim Kunden erfragt.

**Schritt 4, Borlabs Cookie 3.5.0 → 3.5.2 und sieben Themes (19:11 UTC):** Extendable 2.2.3, Hello Elementor 3.5.2 (Eltern-Theme des
aktiven Child-Themes), Twenty Twenty 3.3, Twenty Twenty-One 2.9, -Two 2.2, -Three 1.7, -Four 1.6. Das aktive Theme ist unverändert
„Landeseiten Design Child“. Vor den Updates wurde von dieser Sitzung kein eigenes Backup gezogen.

**Ausfall der Gestaltung nach Schritt 4 (Befund ab etwa 19:15 UTC, behoben 19:35 UTC):** Die Prüfung meldete 96 fehlende Dateien
auf 19 Seiten, danach waren auch alle sechs Stichproben-Seiten zu 77–93 % weiß. Ursache wie am Nachmittag: WP Rocket hatte seine
seitenbezogenen Kopien (`background-css/…/post-<ID>.css`, `min/…/eael-<ID>.css`) nach der Cache-Leerung von 19:12 noch einmal
gelöscht, Varnish lieferte weiter HTML mit Verweisen darauf. Was die zweite Löschung ausgelöst hat, ist nicht belegt. Ohne Cache
waren alle Stylesheets vorhanden, die Updates selbst haben also nichts zerstört. Nach Leerung beider Caches um 19:35 UTC: drei volle
Prüfungen (19:37, 19:41, 19:45 UTC) ohne Defekt, Stichproben mit denselben Seitenhöhen wie vorher. Solange „LazyLoad für
CSS-Hintergrundbilder“ an ist und Varnish nicht mitgeleert wird, kann der Fehler jederzeit wieder auftreten.

**Funktionsprüfung nach allen Updates (19:37–19:46 UTC):** Titel, Beschreibung, Canonical und JSON-LD auf acht Seiten vorhanden,
keine Skriptfehler. Formulare 2, 4 und 6 lassen sich bis zum Absende-Knopf durchklicken, Formular 5 zeigt Schritt 1; ein echter
Versand wurde nicht getestet (`tools/formulare_durchklicken.mjs`, POSTs an die Seite blockiert). Kamera-Video spielt auf dem Handy im
Rahmen. Cookie-Fenster erscheint nach der ersten Bewegung (Einstellung „nach Benutzerinteraktion“). Die Kontakt- und Terminseiten
fehlten bisher in `tools/css404_alle.py` und sind ergänzt (jetzt 37 Seiten); `tools/css404_schnell.py` prüft dasselbe in etwa zwei Minuten.

**Offener Befund, Datenschutz:** Google Tag Manager lädt ohne Einwilligung; `_gcl_au` (Google Ads) und `_fbp` (Meta) werden vor der
Auswahl gesetzt und bleiben nach „Nur essenzielle Cookies“ bestehen. Der Google-Ads-Aufruf ohne Einwilligung steht schon in den
Protokollen vor den Updates (17:57 UTC), für Meta gibt es keinen Vorher-Vergleich. Nicht geändert.

**WP Rocket umgestellt (Freigabe des Kunden, 22.12.2026, 21:05 UTC):** `lazyload_css_bg_img` und `auto_preload_fonts` von an auf aus. Vorher alle
89 Einstellungsfelder und die Exportdatei von WP Rocket gesichert, Vergleich danach: genau diese zwei Felder geändert. Beide Caches
geleert; 21:08 UTC: 37 Seiten × 2 Geräte ohne fehlende Datei, sechs Stichproben mit unveränderten Seitenhöhen, keine Verweise mehr auf
`background-css`, keine automatischen Schrift-Vorladungen. `post-<ID>.css` wird jetzt aus `uploads/elementor/css/` geladen.
Rückweg: `ANLEITUNG-WORDPRESS.md` oder `AN=lazyload_css_bg_img,auto_preload_fonts node tools/rocket_einstellen.mjs` mit gültiger Sitzung.
Restrisiko: die verkleinerten Kopien der Essential-Addons-Dateien (`cache/min/1/…/eael-<ID>.css` und `.js`) und `global.css` können
bei altem Varnish-HTML weiterhin fehlen (Umfang am 23.12. gemessen, siehe nächster Absatz).

**Varnish-Add-on von WP Rocket getestet und wieder ausgeschaltet (Freigabe des Kunden, 23.12.2026, 07:35–07:38 UTC):** Vorher: 74 Seitenabrufe
mit über 10 Stunden altem Varnish-HTML ohne fehlende Datei; die Umstellung vom 22.12. hat die Nacht überstanden. Test: `varnish_auto_purge` an,
dann nur WP Rocket geleert → alle fünf Testseiten kamen weiter als alter Varnish-Treffer (Alter über 37 700 s), auch nach 20 Sekunden.
Das Add-on erreicht den Varnish dieses Servers also nicht; der Grund ist nicht geklärt. In diesem Zustand fehlten je Seite 12 von 38
Stylesheets, alle unter `cache/min/1/…`: Grundgestaltung des Themes, Schriften, Cookie-Fenster, `global.css`, Slider. Die Einschätzung vom 22.12.,
es gehe nur um einzelne Bausteine, war zu günstig. Die Seiten waren dadurch rund eine Minute betroffen, danach beide Caches geleert.
Add-on wieder aus, Einstellungen gleich dem Stand vor dem Test. Folge: Wird NUR WP Rocket geleert (von Hand oder etwa nach
Plugin-Updates), muss Varnish sofort mitgeleert werden. Dauerhafte Abhilfe wäre, in WP Rocket die Verkleinerung von CSS und JavaScript
auszuschalten (`minify_css`, `minify_js`), dann verlinken die Seiten nur Originaldateien; umgesetzt, siehe nächster Absatz.

**Verkleinerung von CSS und JavaScript in WP Rocket abgeschaltet (Freigabe des Kunden, 23.12.2026, 07:53 UTC):** `minify_css` und `minify_js` von
an auf aus, sonst nichts geändert (Feldvergleich). Größe der betroffenen 14 Dateien je Seite komprimiert 52 KB → 54 KB. Test: nach dem
Aufwärmen nur WP Rocket geleert, Varnish lieferte weiter seine gespeicherten Seiten → 37 Seiten × 2 Geräte, 120 Dateien, keine fehlt.
Eine einzelne Abfrage von /dannenberg/ blieb im ersten Lauf ohne Antwort, dreimal wiederholt je 200 in 0,9 s. Damit hängen die Seiten von
keiner WP-Rocket-Kopie mehr ab. Nach Änderungen weiter beide Caches leeren, sonst zeigt Varnish noch die alte Fassung.
Rückweg: `AN=minify_css,minify_js node tools/rocket_einstellen.mjs` oder die Anleitung; danach beide Caches leeren.

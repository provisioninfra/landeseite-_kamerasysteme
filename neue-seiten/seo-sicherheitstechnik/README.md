# SEO-Runde „Sicherheitstechnik“ (06.12.2026)

Kundenvorgaben: nur Dinge, die man nicht direkt sieht, plus behutsame Textergänzungen auf Unterseiten.
Startseite: Texte unverändert (nur Yoast und JSON-LD). Überschriften überall unverändert. Testseiten bleiben, wie sie sind.
Titel: „Sicherheitstechnik“ vorn, „Sicherheitsfirma“ bleibt in Meta-Beschreibung, JSON-LD und Text (Kundenentscheidung).

Grundlage (Audit, öffentliches HTML vom 06.12.):
- Google-Vorschläge: „sicherheitstechnik lüneburg / uelzen / celle / gifhorn / winsen luhe“ existieren, „sicherheitsfirma lüneburg“
  wird zu „sicherheitsdienst lüneburg“ umgebogen (Wachdienst). Weitere: „Zutrittskontrolle mit Transponder / RFID / Tür nachrüsten“.
- „Sicherheitstechnik“ stand in keinem Titel und keiner Meta-Beschreibung, im Fließtext 0 bis 2 Mal.
- JSON-LD hatte Sicherheitstechnik bereits in description/knowsAbout (Runde der Parallelsitzung vom 03.12.).
- Bilder ohne Alt sind dekorativ (Linien, Icons, Lichtschein 257, Icon 3324): leerer Alt ist korrekt, keine Änderung.
- Fußzeile „© 2026 Provision Infra GmbH“ auf allen Unterseiten falsch geschrieben (wird korrigiert, Startseite bleibt).

## Inhalt von `aenderungen.json` (erzeugt mit `erzeugen.py`)
Je Seiten-ID:
- `yoast`: `title` (≤ 60 Zeichen, `null` = unverändert) und `description` (≤ 158).
- `elementor`: Operationen für `../werkzeuge/seo_anwenden.py`
  - Ortsseiten: ein Satz „Sicherheitstechnik in <Ort>“ am Ende der Einleitung 7df04ae, ein Satz zu Zutrittskontrolle mit
    Transponder vor dem Link-Satz in 88e4e41, Fußzeile, knowsAbout-Ergänzung, neuer Service-Knoten `<url>#sicherheitstechnik`.
  - Leistungs- und Ratgeberseiten: ein Halbsatz/Satz mit „Sicherheitstechnik“ in einem festen Element, Fußzeile, knowsAbout.
  - Startseite 31: nur knowsAbout. Karriere 4408: nur Yoast. Impressum/Datenschutz/AGB: Meta-Beschreibung und Fußzeile.

## Einspielen (je Seite)
1. Frischer Elementor-Export der Seite.
2. `python3 -I neue-seiten/werkzeuge/seo_anwenden.py export.json neue-seiten/seo-sicherheitstechnik/aenderungen.json <ID> neu.json`
   (bricht ab, wenn eine Fundstelle nicht genau einmal vorkommt, auch bei einem zweiten Lauf auf eine schon geänderte Seite; dann Seite auslassen und melden).
3. Elementor-Save von `neu.json` (Kopf und Footer stammen ja aus dem frischen Export), danach WP Rocket (type=all) und Varnish leeren.
4. Yoast-Titel/Beschreibung setzen (`null` beim Titel überspringen).
5. Am Ende: 404-Prüfung der Cache-CSS (`werkzeuge/css404.sh`), JSON-LD einer Ortsseite im Rich-Results-Test prüfen, Search Console „Indexierung beantragen“.

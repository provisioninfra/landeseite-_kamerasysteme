#!/usr/bin/env python3
"""Baut die neue Seite /sicherheitsfirma/ („Sicherheitsfirma in Norddeutschland“) aus einem frischen Export
der Standorte-Seite (5368). Aufbau, Design, Kopf 192a273 und Footer 9fafb57 bleiben; nur Texte, FAQ und das
JSON-LD-Widget werden ersetzt. Aufruf:
  python3 -I tools/sicherheitsfirma_seite.py vorlage_export.json ziel.json
Die Zieldatei wird mit wp/save_page.mjs (PAGE_ID=neue Seite, SAVE_STATUS=draft) gespeichert."""
import hashlib, json, re, sys

TITEL = "Sicherheitsfirma in Norddeutschland"
URL = "https://provision-infra.de/sicherheitsfirma/"
GELB = 'style="color: #FBC91B;"'

def link(pfad, text):
    return f'<a href="{pfad}" {GELB}>{text}</a>'

# Element-ID -> (Feld, neuer Inhalt). Überschriften ohne <p>, Text-Editoren mit <p>.
TEXTE = {
    "9dcea29": ("title", '<span style="font-weight: 700;">Sicherheitsfirma in Norddeutschland</span><br>für Schließanlagen &amp; Videoüberwachung'),
    "e429076": ("title", 'ProVision Infra ist eine Sicherheitsfirma aus Bad Bevensen. Wir planen, installieren und betreuen Sicherheitstechnik für Unternehmen: mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung.<br><br><span style="font-weight: 700;">Keine Wachleute, keine Streifen: Wir sichern dein Gebäude mit Technik, die rund um die Uhr läuft. Von der Lüneburger Heide bis vor die Tore von Hamburg und Hannover.</span>'),
    "d05eab3": ("title", "Sicherheitstechnik statt Wachdienst: ein Team aus Bad Bevensen."),
    "7df04ae": ("editor", "<p>Wer eine Sicherheitsfirma sucht, meint oft zwei verschiedene Dinge: einen Wachdienst mit Personal oder ein Unternehmen für Sicherheitstechnik. ProVision Infra gehört zur zweiten Gruppe. Wir bauen Schließanlagen, Zutrittskontrolle und Kamerasysteme ein und betreuen sie danach.</p>"),
    "d38dec5": ("editor", "<p>Unser eigenes Team fährt von Bad Bevensen im Landkreis Uelzen zu dir, ob nach Lüneburg, Celle, Winsen oder ins Wendland. Montage und Service übernimmt keine fremde Firma, und du hast einen festen Ansprechpartner.</p>"),
    # Landkreis Uelzen
    "4967d0c": ("title", link("/uelzen/", "Sicherheitsfirma Uelzen") + ": In der Kreisstadt sichern wir Gewerbebetriebe und Arztpraxen mit Schließanlagen und Kameras, oft in 20 Minuten vor Ort."),
    "99ee72d": ("title", link("/bad-bevensen/", "Sicherheitsfirma Bad Bevensen") + ": Unser Firmensitz. Hotels, Praxen und Handel in der Kurstadt betreuen wir direkt von hier."),
    "8754a23": ("editor", "<p>" + link("/ebstorf/", "Sicherheitsfirma Ebstorf") + ": Für Betriebe und Vereine im Klosterflecken planen wir Schließplan und Kamerastandorte.</p>"),
    "58a7fcb": ("title", link("/bienenbuettel/", "Sicherheitsfirma Bienenbüttel") + ": Im Nachbarort an der Ilmenau hängen Werkstatt und Büro oft an einer gemeinsamen Anlage."),
    "2ea63fc": ("title", link("/wieren/", "Sicherheitsfirma Wieren") + ": In Wieren und der Gemeinde Wrestedt sichern wir vor allem Höfe und Hallen ab."),
    "fb9e362": ("editor", "<p>" + link("/bad-bodenteich/", "Sicherheitsfirma Bad Bodenteich") + ": Im Süden des Landkreises verbinden wir Zutritt und Videoüberwachung für Gewerbe und Tourismus.</p>"),
    # Landkreise Lüneburg und Harburg
    "6bc452b": ("title", link("/lueneburg/", "Sicherheitsfirma Lüneburg") + ": In der Hansestadt arbeiten wir in der Altstadt genauso wie in den Gewerbegebieten am Stadtrand."),
    "228d550": ("title", link("/bleckede/", "Sicherheitsfirma Bleckede") + ": An der Elbe sichern wir Ferienhäuser mit Schließanlagen und Hof und Halle mit Kameras."),
    "00e80cf": ("editor", "<p>" + link("/winsen-luhe/", "Sicherheitsfirma Winsen (Luhe)") + ": Zwischen Lüneburg und Hamburg schützen wir Logistikflächen mit Zutrittskontrolle und Kameras.</p>"),
    # Wendland
    "4aa6e5c": ("title", link("/dannenberg/", "Sicherheitsfirma Dannenberg (Elbe)") + ": In Dannenberg und der Elbtalaue sichern wir Arztpraxen und landwirtschaftliche Betriebe ab."),
    "bac655b": ("title", link("/hitzacker/", "Sicherheitsfirma Hitzacker (Elbe)") + ": Ferienwohnungen öffnen hier per App, und Gäste brauchen keine Schlüsselübergabe mehr."),
    "a58f913": ("editor", "<p>" + link("/luechow/", "Sicherheitsfirma Lüchow (Wendland)") + ": In der Kreisstadt des Wendlands rüsten wir Büros und Handwerksbetriebe mit Schließanlagen und Kameras aus.</p>"),
    # Celle und Gifhorn
    "9e0bed8": ("title", link("/celle/", "Sicherheitsfirma Celle") + ": Fachwerkhäuser der Altstadt bekommen moderne Schließtechnik, am Stadtrand sichern wir Produktionshallen."),
    "c23b110": ("title", link("/gifhorn/", "Sicherheitsfirma Gifhorn") + ": Zwischen Heide und Wolfsburg sichern wir Betriebe mit Schließanlagen und Videoüberwachung."),
    "dc338e4": ("editor", "<p>" + link("/wittingen/", "Sicherheitsfirma Wittingen") + ": Im Nordkreis Gifhorn arbeiten wir vor allem für Gewerbe und Landwirtschaft.</p>"),
    # FAQ-Überschriften
    "7983242": ("title", "Häufige Fragen an <b>unsere Sicherheitsfirma</b>"),
    "45eaf1f": ("title", "Häufige Fragen an <br><b>unsere Sicherheitsfirma</b>"),
}

FAQ = [
    ("Was macht ProVision Infra als Sicherheitsfirma genau?",
     "Wir sind ein Unternehmen für Sicherheitstechnik. Wir planen, montieren und betreuen mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung für Unternehmen. Wachpersonal, Streifen oder Pförtnerdienste bieten wir nicht an."),
    ("Seid ihr ein Wachdienst oder Sicherheitsdienst?",
     "Nein. Ein Wachdienst stellt Personal, wir stellen Technik: Schließanlagen, Zutrittskontrolle und Kameras, die rund um die Uhr laufen. Wenn du beides brauchst, ergänzt unsere Technik den Wachdienst, zum Beispiel mit Alarm aufs Handy."),
    ("In welchen Regionen ist eure Sicherheitsfirma unterwegs?",
     "Unser Sitz ist Bad Bevensen im Landkreis Uelzen. Von hier aus arbeiten wir in den Landkreisen Uelzen, Lüneburg, Lüchow-Dannenberg, Celle, Gifhorn und Harburg sowie im gesamten Raum zwischen Hamburg und Hannover. Größere Projekte setzen wir in ganz Norddeutschland um."),
    ("Für welche Unternehmen arbeitet ihr?",
     "Für Gewerbe, Handwerk, Praxen, Hotels, Hausverwaltungen, Logistik, Landwirtschaft und Vereine. Vom Einzelbüro bis zum Betrieb mit mehreren Standorten planen wir die Sicherheitstechnik passend zu Größe und Budget."),
    ("Was kostet Sicherheitstechnik von eurer Firma?",
     "Das hängt von Türen, Flächen und der gewünschten Technik ab. Nach einem kurzen Telefonat und einer Begehung vor Ort nennen wir dir einen klaren Kostenrahmen. Das Erstgespräch ist unverbindlich."),
    ("Betreut ihr die Anlage nach der Montage weiter?",
     "Ja. Wir bleiben dein fester Ansprechpartner für Service, Wartung, Erweiterungen und neue Nutzer, egal ob in Uelzen, Lüneburg, Celle oder im Wendland."),
]

ORTE = [("Lüneburg", "lueneburg"), ("Uelzen", "uelzen"), ("Bad Bevensen", "bad-bevensen"), ("Ebstorf", "ebstorf"), ("Bienenbüttel", "bienenbuettel"),
        ("Wieren", "wieren"), ("Bad Bodenteich", "bad-bodenteich"), ("Bleckede", "bleckede"), ("Winsen (Luhe)", "winsen-luhe"), ("Dannenberg (Elbe)", "dannenberg"),
        ("Hitzacker (Elbe)", "hitzacker"), ("Lüchow (Wendland)", "luechow"), ("Celle", "celle"), ("Gifhorn", "gifhorn"), ("Wittingen", "wittingen")]

MUSTER = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)

def kurz_id(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest()[:7]

def finde(elements, wid):
    for e in elements:
        if e["id"] == wid:
            return e
        r = finde(e.get("elements", []), wid)
        if r:
            return r
    return None

def schema(vorlage_knoten):
    """Neues JSON-LD: LocalBusiness aus der Vorlage (plus Beschreibung/Fachgebiete), Seite, drei Leistungen und Ortsliste."""
    lb = json.loads(json.dumps(vorlage_knoten))
    lb["description"] = ("Sicherheitsfirma für Sicherheitstechnik in Norddeutschland: ProVision Infra plant, installiert und betreut "
                         "mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung für Unternehmen zwischen "
                         "Hamburg und Hannover. Kein Wachdienst, sondern Technik vom eigenen Team aus Bad Bevensen.")
    lb["knowsAbout"] = ["Sicherheitstechnik", "Sicherheitslösungen für Unternehmen", "Sicherheitssysteme für Unternehmen",
                        "Schließanlagen", "Zutrittskontrolle", "Videoüberwachung"]
    gebiet = [{"@type": "State", "name": "Niedersachsen"}, {"@type": "City", "name": "Hamburg"}, {"@type": "City", "name": "Hannover"}]
    publikum = {"@type": "BusinessAudience", "name": "Unternehmen, Betriebe und Gewerbe"}
    def leistung(anker, name, typ, url, text):
        return {"@type": "Service", "@id": URL + "#" + anker, "name": name, "serviceType": typ, "url": url, "description": text,
                "provider": {"@id": "https://provision-infra.de/#organization"}, "areaServed": gebiet, "audience": publikum}
    leistungen = [
        leistung("mechanisch", "Mechanische Schließanlagen", "Schließanlagen", "https://provision-infra.de/mechanische-schliessanlagen/",
                 "Planung, Schließplan, Montage und Nachschlüssel-Service für mechanische Schließanlagen von EVVA mit Sicherungskarte."),
        leistung("elektronisch", "Elektronische Schließanlagen und Zutrittskontrolle", "Zutrittskontrolle", "https://provision-infra.de/zutrittssystem/",
                 "Planung, Installation und Betreuung elektronischer Schließanlagen (EVVA, SimonsVoss, Keyota, Keyrent, NUKI) mit App und Zutrittsverwaltung."),
        leistung("video", "Videoüberwachung für Unternehmen", "Videoüberwachung", "https://provision-infra.de/kamerasysteme/",
                 "Planung und Installation DSGVO-konformer Kamerasysteme mit Alarm aufs Handy und lokaler Aufzeichnung."),
    ]
    # Kein eigener FAQPage-Knoten: das Akkordeon-Widget (Essential Addons) gibt die FAQ-Strukturdaten bereits selbst aus.
    orte = {"@type": "ItemList", "@id": URL + "#orte", "name": "Standorte der Sicherheitsfirma ProVision Infra",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": "Sicherheitsfirma " + n, "url": f"https://provision-infra.de/{s}/"} for i, (n, s) in enumerate(ORTE)]}
    seite = {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": TITEL + ": Schließanlagen & Videoüberwachung",
             "about": {"@id": "https://provision-infra.de/#organization"}, "inLanguage": "de-DE"}
    return {"@context": "https://schema.org", "@graph": [lb, seite] + leistungen + [orte]}

def bauen(data):
    protokoll = []
    for wid, (feld, wert) in TEXTE.items():
        e = finde(data["elements"], wid)
        assert e is not None, f"Element {wid} fehlt in der Vorlage"
        assert feld in e["settings"], f"Feld {feld} fehlt in {wid}"
        e["settings"][feld] = wert
        protokoll.append(wid)
    akk = finde(data["elements"], "ed852c3")
    assert akk and akk.get("widgetType") == "eael-adv-accordion"
    vorlage_tab = akk["settings"]["eael_adv_accordion_tab"][0]
    tabs = []
    for frage, antwort in FAQ:
        t = json.loads(json.dumps(vorlage_tab))
        t["eael_adv_accordion_tab_title"] = frage
        t["eael_adv_accordion_tab_content"] = "<p>" + antwort + "</p>"
        t["_id"] = kurz_id(frage)
        tabs.append(t)
    akk["settings"]["eael_adv_accordion_tab"] = tabs
    w = finde(data["elements"], "f058554")
    assert w and w.get("widgetType") == "html"
    m = MUSTER.search(w["settings"]["html"])
    alt = json.loads(m.group(2))
    lb = [k for k in alt["@graph"] if "LocalBusiness" in str(k.get("@type"))][0]
    neu = json.dumps(schema(lb), ensure_ascii=False)
    w["settings"]["html"] = w["settings"]["html"][:m.start(2)] + neu + w["settings"]["html"][m.end(2):]
    data["settings"]["post_title"] = TITEL
    data["title"] = TITEL
    data["status"] = "draft"
    return protokoll

if __name__ == "__main__":
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    p = bauen(data)
    json.dump(data, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
    print(f"{len(p)} Texte ersetzt, {len(FAQ)} FAQ-Einträge, Schema neu, Titel „{TITEL}“")

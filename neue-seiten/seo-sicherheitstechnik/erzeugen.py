"""Erzeugt aenderungen.json: Yoast-Titel/Beschreibungen und Elementor-Operationen (seo_anwenden.py) für die SEO-Runde „Sicherheitstechnik“."""
import json
BASE = 'https://provision-infra.de'
ORG = {"@id": BASE + "/#organization"}
FUSS = {"op": "text", "find": "© 2026 Provision Infra GmbH", "replace": "© 2026 ProVision Infra GmbH", "alle": True}
KNOWS = {"op": "schema_knows", "add": ["Sicherheitstechnik für Unternehmen", "Schließtechnik", "Zutrittskontrollsysteme",
                                         "Zutrittskontrolle mit Transponder", "RFID-Zutrittskontrolle", "Sicherheitstechnik für Türen"]}

# Ortsseiten: ID, Name im Titel, Ende der bisherigen Beschreibung, Satz für die Einleitung (7df04ae), Variante Zutritt (88e4e41)
ORTE = [
 (4496, 'lueneburg', 'Lüneburg', 'für Betriebe in Hansestadt und Landkreis.',
  'Wer in Lüneburg Sicherheitstechnik für Büro oder Lager sucht, bekommt bei uns Schließanlage und Videoüberwachung aus einer Hand.', 0),
 (4605, 'uelzen', 'Uelzen', 'in der Kreisstadt, direkt vor unserer Haustür.',
  'Für Sicherheitstechnik in Uelzen und im ganzen Landkreis sind wir deshalb schnell vor Ort.', 1),
 (4735, 'bad-bevensen', 'Bad Bevensen', 'direkt vom Firmensitz in der Kurstadt.',
  'Sicherheitstechnik in Bad Bevensen planen wir direkt vor der eigenen Haustür, ob für die Pension oder den Handwerksbetrieb.', 2),
 (4739, 'bad-bodenteich', 'Bad Bodenteich', 'im Süden des Landkreises Uelzen.',
  'Moderne Sicherheitstechnik für Bad Bodenteich bekommst du so von einem Betrieb aus dem eigenen Landkreis.', 0),
 (4743, 'bienenbuettel', 'Bienenbüttel', 'aus dem Nachbarort Bad Bevensen.',
  'Für Sicherheitstechnik in Bienenbüttel kommen wir aus dem Nachbarort und sind schnell bei dir.', 1),
 (4747, 'bleckede', 'Bleckede', 'an der Elbe, für Ferienhaus, Hof und Halle.',
  'Für Sicherheitstechnik in Bleckede und drüben im Amt Neuhaus planen wir die Fahrt über die Elbe gleich mit ein.', 2),
 (4751, 'celle', 'Celle', 'vom Fachwerkhaus bis zur Produktionshalle.',
  'Wer in Celle Sicherheitstechnik sucht, bekommt bei uns Schließanlage und Videoüberwachung aus einer Hand.', 0),
 (4755, 'dannenberg', 'Dannenberg', 'in Dannenberg (Elbe) und der Elbtalaue.',
  'Damit bekommst du Sicherheitstechnik in Dannenberg von einer Sicherheitsfirma, die das Wendland regelmäßig anfährt.', 1),
 (4759, 'ebstorf', 'Ebstorf', 'für Betriebe und Vereine im Klosterflecken.',
  'Bei Sicherheitstechnik in Ebstorf sind wir damit Nachbarn aus derselben Samtgemeinde.', 2),
 (4763, 'gifhorn', 'Gifhorn', 'im ganzen Landkreis Gifhorn.',
  'So bekommst du Sicherheitstechnik in Gifhorn aus einer Hand, von der Schließanlage bis zur Kamera am Hallentor.', 0),
 (4767, 'hitzacker', 'Hitzacker', 'für Hotel, Ferienwohnung und Praxis.',
  'Sicherheitstechnik in Hitzacker richten wir so ein, dass Gäste und Personal jeweils nur die Türen öffnen, die sie brauchen.', 1),
 (4771, 'luechow', 'Lüchow', 'in der Kreisstadt und im ganzen Wendland.',
  'So kommt Sicherheitstechnik in Lüchow auch zu Höfen und Lagern weit draußen im Wendland.', 2),
 (4775, 'wieren', 'Wieren', 'in Wieren und der Gemeinde Wrestedt.',
  'Für Sicherheitstechnik in Wieren und der Gemeinde Wrestedt brauchst du deshalb keinen Anbieter aus der Großstadt.', 0),
 (4779, 'winsen-luhe', 'Winsen (Luhe)', 'für Logistik und Gewerbe bei Hamburg.',
  'Für Sicherheitstechnik in Winsen (Luhe) planen wir Schließanlage und Kameras gemeinsam, damit Hallentor und Büro zusammenpassen.', 1),
 (4783, 'wittingen', 'Wittingen', 'im Nordkreis Gifhorn für Hof und Gewerbe.',
  'So kommt Sicherheitstechnik in Wittingen aus einer Hand, von der Schließanlage im Büro bis zur Kamera am Werkstor.', 2),
]
ZUTRITT = ['Diese Form der Zutrittskontrolle mit Transponder lässt sich in bestehende Türen nachrüsten.',
           'Zutrittskontrolle per Transponder oder RFID-Karte kommt dabei in die vorhandenen Türen, Kabel braucht es meist keine.',
           'So funktioniert Zutrittskontrolle mit Transponder, auch nachgerüstet an älteren Türen.']
LINKSATZ = [' Mehr dazu auf unserer Seite zum', ' Wie das im Detail funktioniert', ' Wie das funktioniert']

ZU_LANG = []
def kurz(t, n):
    if len(t) > n: ZU_LANG.append((len(t), n, t))
    return t

P = {}
for pid, slug, ort, ende, satz, v in ORTE:
    titel = f'Sicherheitstechnik {ort}: Schließanlagen & Videoüberwachung'
    if len(titel) > 60: titel = f'Sicherheitstechnik {ort}: Schließanlagen & Kameras'
    desc = f'Sicherheitstechnik in {ort} von der Sicherheitsfirma ProVision Infra: Schließanlagen mit Zutrittskontrolle und Videoüberwachung {ende}'
    if len(desc) > 158: desc = f'Sicherheitstechnik in {ort} von der Sicherheitsfirma ProVision Infra: Schließanlagen und Videoüberwachung {ende}'
    if len(desc) > 158: desc = f'Sicherheitstechnik in {ort}: Sicherheitsfirma ProVision Infra für Schließanlagen und Videoüberwachung {ende}'
    url = f'{BASE}/{slug}/'
    alt = json.load(open(f'../bestand/{pid}-nachher.json'))
    t7 = alt['7df04ae|editor']; assert t7.endswith('</p>'); ende7 = t7[t7.rstrip('</p>').rfind('. ') + 1:] if False else t7[-70:]
    assert t7.count(ende7) == 1
    t8 = alt['88e4e41|editor']; link = next(l for l in LINKSATZ if l in t8); assert t8.count(link) == 1
    P[str(pid)] = {'slug': slug, 'yoast': {'title': kurz(titel, 60), 'description': kurz(desc, 158)}, 'elementor': [
        {'op': 'text', 'id': '7df04ae', 'find': ende7, 'replace': ende7[:-4] + ' ' + satz + '</p>'},
        {'op': 'text', 'id': '88e4e41', 'find': link, 'replace': ' ' + ZUTRITT[v] + link},
        FUSS, KNOWS,
        {'op': 'schema_node', 'node': {
            "@type": "Service", "@id": url + "#sicherheitstechnik", "name": f"Sicherheitstechnik in {ort}",
            "serviceType": "Sicherheitstechnik", "url": url, "provider": ORG,
            "description": f"Sicherheitstechnik für Unternehmen in {ort}: Planung, Montage und Betreuung von Schließanlagen, Zutrittskontrolle und Videoüberwachung durch ProVision Infra.",
            "areaServed": {"@type": "City", "name": ort.replace(' (Luhe)', '')},
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": f"Sicherheitstechnik in {ort}", "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
                ["Mechanische und elektronische Schließanlagen", "Zutrittskontrolle mit Transponder und Smartphone", "Videoüberwachung mit App-Zugriff"]]}}}]}

def text(pid, find, replace, eid=None):
    o = {'op': 'text', 'find': find, 'replace': replace}
    if eid: o['id'] = eid
    return o

WEITERE = {
 '31': ('', {'title': 'Sicherheitstechnik Norddeutschland: Digitale Schließanlagen',
             'description': 'Sicherheitstechnik zwischen Hamburg und Hannover: ProVision Infra plant, installiert und betreut digitale Schließanlagen für dein Unternehmen vor Ort.'},
        [KNOWS]),
 '3316': ('zutrittssystem', {'title': 'Zutrittskontrolle & elektronische Schließanlage für Firmen',
             'description': 'Elektronische Schließanlage mit Zutrittskontrolle per Transponder oder App: ProVision Infra plant, installiert und betreut deine Sicherheitstechnik im Norden.'},
        [text(3316, '<a href="/kamerasysteme/">Kamera- und Videoüberwachung</a> ab.</p>',
              '<a href="/kamerasysteme/">Kamera- und Videoüberwachung</a> ab. So kommt deine Sicherheitstechnik komplett aus einer Hand.</p>', '0e7151f'), FUSS, KNOWS]),
 '4313': ('kamerasysteme', {'title': 'Videoüberwachung für Unternehmen | Sicherheitstechnik Nord',
             'description': 'Videoüberwachung für Unternehmen vom Fachbetrieb für Sicherheitstechnik ProVision Infra: DSGVO-konforme Kameras mit Alarm aufs Handy, Montage im Norden.'},
        [text(4313, 'eine Videoüberwachung, die zu deinem Betrieb passt.</p>',
              'eine Videoüberwachung, die zu deinem Betrieb passt. Als Fachbetrieb für Sicherheitstechnik planen wir Kameras und Zutrittskontrolle auf Wunsch gemeinsam.</p>', '8080300'), FUSS, KNOWS]),
 '4870': ('videoueberwachung-schlachthoefe', {'title': 'Videoüberwachung Schlachthof nach § 4d TierSchG',
             'description': 'Kamerapflicht ab 2027: Sicherheitstechnik nach § 4d TierSchG. ProVision Infra installiert Videoüberwachung mit Zeitstempel und 30 Tagen Speicherung.'},
        [text(4870, 'exportiert für die Behörde in gängigen Dateiformaten.</p>',
              'exportiert für die Behörde in gängigen Dateiformaten. Planung und Montage übernimmt unser eigenes Team für Sicherheitstechnik, in Niedersachsen und bundesweit.</p>', '8080300'), FUSS, KNOWS]),
 '5364': ('mechanische-schliessanlagen', {'title': 'Mechanische Schließanlagen für Firmen | Sicherheitstechnik',
             'description': 'Mechanische Schließanlagen von EVVA mit Sicherungskarte: ProVision Infra plant, montiert und betreut deine Sicherheitstechnik für Betriebe in Norddeutschland.'},
        [text(5364, 'Von dort aus planen und montieren wir Schließanlagen in', 'Von dort aus planen und montieren wir als Fachbetrieb für Sicherheitstechnik Schließanlagen in', '5c65e03'), FUSS, KNOWS]),
 '5375': ('schliesssysteme', {'title': 'Schließsysteme für Firmen im Vergleich | Sicherheitstechnik',
             'description': 'EVVA AirKey, Xesar, SimonsVoss, NUKI, Keyota und Keyrent im Vergleich: Welche Sicherheitstechnik zu deinem Betrieb passt, erklärt ProVision Infra.'},
        [text(5375, 'Weil wir mehrere Hersteller verbauen,', 'Weil wir als Spezialist für Sicherheitstechnik mehrere Hersteller verbauen,', 'd38dec5'), FUSS, KNOWS]),
 '5379': ('schliessanlage-hausverwaltung', {'title': 'Schließanlage Mehrfamilienhaus | Sicherheitstechnik',
             'description': 'Schließanlage fürs Mehrfamilienhaus: Der Fachbetrieb für Sicherheitstechnik ProVision Infra plant Schließplan und Umbau, Mieterwechsel ohne Zylindertausch.'},
        [text(5379, 'Wir nehmen das Objekt auf und entwerfen den Schließplan gemeinsam mit dir.',
              'Als Fachbetrieb für Sicherheitstechnik nehmen wir das Objekt auf und entwerfen den Schließplan gemeinsam mit dir.', 'd38dec5'), FUSS, KNOWS]),
 '5368': ('standorte', {'title': 'Sicherheitstechnik in Norddeutschland: Alle Standorte',
             'description': 'Sicherheitstechnik aus Bad Bevensen: Schließanlagen und Videoüberwachung in Lüneburg, Uelzen, Celle, Winsen, im Wendland und ganz Norddeutschland. Alle Orte.'},
        [text(5368, 'ProVision Infra sitzt in Bad Bevensen im Landkreis Uelzen.',
              'ProVision Infra ist dein Fachbetrieb für Sicherheitstechnik mit Sitz in Bad Bevensen im Landkreis Uelzen.', '7df04ae'), FUSS, KNOWS]),
 '5383': ('ratgeber', {'title': 'Ratgeber Sicherheitstechnik für Unternehmen',
             'description': 'Ratgeber Sicherheitstechnik von ProVision Infra: Antworten zu Schließanlagen, elektronischen Zylindern, Zutrittskontrolle, Videoüberwachung, Recht und Kosten.'},
        [text(5383, 'Wir planen und betreuen Schließanlagen und Videoüberwachung in ganz Norddeutschland.',
              'Als Fachbetrieb für Sicherheitstechnik planen und betreuen wir Schließanlagen und Videoüberwachung in ganz Norddeutschland.', '7df04ae'), FUSS, KNOWS]),
 '5387': ('ratgeber/videoueberwachung-firmengelaende', {'title': 'Videoüberwachung Firmengelände: Was ist erlaubt? (DSGVO)',
             'description': 'Darf ich mein Firmengelände per Kamera überwachen? Rechtsgrundlage, Hinweisschild und Betriebsrat im Leitfaden des Fachbetriebs für Sicherheitstechnik.'},
        [text(5387, 'Dafür nehmen wir uns bei der Begehung Zeit', 'Als Betrieb für Sicherheitstechnik nehmen wir uns dafür bei der Begehung Zeit', '5c65e03'), FUSS, KNOWS]),
 '5391': ('ratgeber/schluessel-verloren-unternehmen', {'title': 'Schlüssel verloren in der Firma: Wer haftet, was tun?',
             'description': 'Firmenschlüssel verloren? Was zu tun ist, wer haftet und was der Austausch kostet. Mit Tipps zur Vorbeugung vom Fachbetrieb für Sicherheitstechnik.'},
        [text(5391, 'Wir prüfen mit dir, welche Türen betroffen sind,', 'Als Fachbetrieb für Sicherheitstechnik prüfen wir mit dir, welche Türen betroffen sind,', '5c65e03'), FUSS, KNOWS]),
 '5395': ('ratgeber/elektronischen-schliesszylinder-nachruesten', {'title': 'Elektronischen Schließzylinder nachrüsten: So geht’s',
             'description': 'Elektronischen Zylinder nachrüsten und Zutrittskontrolle an der Tür einrichten: was du prüfen musst, welche Varianten es gibt und wie die Umrüstung abläuft.'},
        [text(5395, 'Wir rüsten Tür für Tür um, dein Betrieb läuft dabei weiter.',
              'Wir rüsten Tür für Tür auf Zutrittskontrolle mit Transponder oder Smartphone um, dein Betrieb läuft dabei weiter.', '5c65e03'), FUSS, KNOWS]),
 '4408': ('karriere', {'title': 'Jobs in der Sicherheitstechnik in Bad Bevensen | ProVision',
             'description': 'Jobs in der Sicherheitstechnik in Bad Bevensen: Servicetechniker, IT, Vertrieb und Büro (m/w/d) bei ProVision Infra. Ein Lebenslauf genügt.'}, []),
 '52': ('impressum', {'title': None, 'description': 'Impressum der ProVision Infra GmbH, Fachbetrieb für Sicherheitstechnik in Bad Bevensen: Anschrift, Kontakt und Registerangaben.'}, [FUSS]),
 '50': ('datenschutz', {'title': None, 'description': 'Datenschutzerklärung der ProVision Infra GmbH: welche Daten wir auf provision-infra.de verarbeiten und welche Rechte du hast.'}, [FUSS]),
 '782': ('agb', {'title': None, 'description': 'Allgemeine Geschäftsbedingungen der ProVision Infra GmbH für Planung, Montage und Service von Schließanlagen und Videoüberwachung.'}, [FUSS]),
}
for pid, (slug, y, ops) in WEITERE.items():
    for k in ('title', 'description'):
        if y.get(k): kurz(y[k], 60 if k == 'title' else 158)
    P[pid] = {'slug': slug, 'yoast': y, 'elementor': ops}
assert not ZU_LANG, "\n".join(f"{a}>{b}: {t}" for a, b, t in ZU_LANG)
json.dump(P, open('aenderungen.json', 'w'), ensure_ascii=False, indent=1)
print(len(P), 'Seiten')
for pid, v in P.items(): print(pid, v['slug'][:28], '|', (v['yoast'].get('title') or '(Titel bleibt)'), '|', len(v['yoast']['description']))

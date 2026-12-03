#!/usr/bin/env python3
"""Ergänzt im seitenspezifischen JSON-LD (HTML-Widget „Strukturierte Daten“) den Eintrag LocalBusiness
um eine Beschreibung als Sicherheitsfirma (Technik, kein Wachdienst) und um Fachgebiete (knowsAbout).
Sichtbar ändert sich nichts. Aufruf:
  python3 -I tools/schema_sicherheitsfirma.py export.json ziel.json [Ort]
Gibt die Zahl der geänderten Widgets aus (0 = nichts zu tun, idempotent)."""
import json, re, sys

FACHGEBIETE = ["Sicherheitstechnik", "Sicherheitslösungen für Unternehmen", "Sicherheitssysteme für Unternehmen",
               "Schließanlagen", "Zutrittskontrolle", "Videoüberwachung"]

def beschreibung(ort=None):
    if ort:
        return (f"Sicherheitsfirma für Sicherheitstechnik in {ort} und Umgebung: ProVision Infra plant, installiert und betreut "
                "mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung für Unternehmen. "
                "Kein Wachdienst, sondern Technik vom eigenen Team aus Bad Bevensen im Landkreis Uelzen.")
    return ("Sicherheitsfirma für Sicherheitstechnik in Norddeutschland: ProVision Infra plant, installiert und betreut "
            "mechanische und elektronische Schließanlagen, Zutrittskontrolle und Videoüberwachung für Unternehmen zwischen "
            "Hamburg und Hannover. Kein Wachdienst, sondern Technik vom eigenen Team aus Bad Bevensen.")

MUSTER = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)

def schema_widgets(elements):
    for e in elements:
        h = (e.get("settings") or {}).get("html")
        if e.get("widgetType") == "html" and isinstance(h, str) and "ld+json" in h:
            yield e
        yield from schema_widgets(e.get("elements", []))

def ergaenzen(data, ort=None):
    n = 0
    for w in schema_widgets(data["elements"]):
        h = w["settings"]["html"]
        m = MUSTER.search(h)
        if not m:
            continue
        s = json.loads(m.group(2))
        knoten = s.get("@graph", [s])
        geaendert = False
        for k in knoten:
            typ = k.get("@type")
            typen = typ if isinstance(typ, list) else [typ]
            if "LocalBusiness" not in typen:
                continue
            text = beschreibung(ort)
            if k.get("description") != text:
                k["description"] = text; geaendert = True
            vorhanden = list(k.get("knowsAbout") or [])
            for f in FACHGEBIETE:
                if f not in vorhanden:
                    vorhanden.append(f); geaendert = True
            if vorhanden != k.get("knowsAbout"):
                k["knowsAbout"] = vorhanden; geaendert = True
        if geaendert:
            neu = json.dumps(s, ensure_ascii=False)
            w["settings"]["html"] = h[:m.start(2)] + neu + h[m.end(2):]
            n += 1
    return n

if __name__ == "__main__":
    quelle, ziel = sys.argv[1], sys.argv[2]
    ort = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None
    data = json.load(open(quelle, encoding="utf-8"))
    n = ergaenzen(data, ort)
    json.dump(data, open(ziel, "w", encoding="utf-8"), ensure_ascii=False)
    print(n)

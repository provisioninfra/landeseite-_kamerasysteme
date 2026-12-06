"""Wendet ein SEO-Änderungspaket auf einen frischen Elementor-Export an (nur Textfelder und JSON-LD, nie Überschriften).

  python3 -I seo_anwenden.py <export.json> <aenderungen.json> <seiten-id> <ausgabe.json>

Operationen je Seite (Liste unter "elementor"):
  {"op": "text", "find": "...", "replace": "...", "id": "<element-id, optional>"}
      ersetzt eine Zeichenfolge in einem Textfeld (mit "alle": true jedes Vorkommen, mindestens eins) (editor, title nur bei Text-Widgets, description_text,
      Akkordeon-Inhalt); die Zeichenfolge muss auf der Seite genau einmal vorkommen, sonst Abbruch.
  {"op": "schema_knows", "add": ["...", ...]}
      ergänzt knowsAbout aller LocalBusiness-Knoten in den JSON-LD-Blöcken der HTML-Widgets.
  {"op": "schema_node", "node": {...}}
      hängt einen Knoten an den @graph an, der den LocalBusiness-Knoten enthält (überspringt, wenn die @id schon da ist).
Überschriften (Widget heading) werden nie verändert.
"""
import json, re, sys

TEXTFELDER = {'editor', 'description_text', 'eael_adv_accordion_tab_content', 'inner_text', 'testimonial_content'}
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)


def walk(els):
    for e in els:
        yield e
        yield from walk(e.get('elements', []))


def textstellen(els, eid=None):
    for e in walk(els):
        if e.get('widgetType') == 'heading' or (eid and e['id'] != eid):
            continue
        s = e.get('settings') or {}
        for k, v in s.items():
            if isinstance(v, str) and (k in TEXTFELDER or (k == 'title' and e.get('widgetType') in ('icon-box', 'image-box'))):
                yield s, k
            elif isinstance(v, list):
                for item in v:
                    if isinstance(item, dict):
                        for k2, v2 in item.items():
                            if isinstance(v2, str) and k2 in TEXTFELDER:
                                yield item, k2


def ld_bloecke(els):
    for e in walk(els):
        if e.get('widgetType') == 'html' and 'application/ld+json' in (e.get('settings') or {}).get('html', ''):
            yield e


def ist_lb(x):
    t = x.get('@type')
    return 'LocalBusiness' in (t if isinstance(t, list) else [t])


def json_aendern(e, fn):
    html = e['settings']['html']; n = [0]

    def ersetze(m):
        try:
            j = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        if fn(j):
            n[0] += 1
            return m.group(1) + json.dumps(j, ensure_ascii=False, indent=1) + m.group(3)
        return m.group(0)
    e['settings']['html'] = LD.sub(ersetze, html)
    return n[0]


def main():
    exp = json.load(open(sys.argv[1])); paket = json.load(open(sys.argv[2])); pid = sys.argv[3]
    ops = paket[pid].get('elementor', [])
    els = exp['elements']; log = []
    for op in ops:
        if op['op'] == 'text':
            treffer = [(o, k) for o, k in textstellen(els, op.get('id')) if op['find'] in o[k]]
            anzahl = sum(o[k].count(op['find']) for o, k in treffer)
            if op.get('alle'):
                assert anzahl >= 1, f"{pid}: '{op['find'][:60]}' nicht gefunden"
                for o, k in treffer: o[k] = o[k].replace(op['find'], op['replace'])
            else:
                assert anzahl == 1, f"{pid}: '{op['find'][:60]}' kommt {anzahl}x vor"
                o, k = treffer[0]; o[k] = o[k].replace(op['find'], op['replace'])
            log.append('text ok: ' + op['find'][:50])
        elif op['op'] == 'schema_knows':
            def f(j):
                hit = False
                for x in (j.get('@graph', [j]) if isinstance(j, dict) else j):
                    if isinstance(x, dict) and ist_lb(x):
                        ka = x.setdefault('knowsAbout', [])
                        for a in op['add']:
                            if a not in ka: ka.append(a); hit = True
                return hit
            log.append(f"knowsAbout: {sum(json_aendern(e, f) for e in ld_bloecke(els))} Block/Blöcke")
        elif op['op'] == 'schema_node':
            def f(j):
                if not isinstance(j, dict) or '@graph' not in j or not any(isinstance(x, dict) and ist_lb(x) for x in j['@graph']):
                    return False
                if any(isinstance(x, dict) and x.get('@id') == op['node'].get('@id') for x in j['@graph']):
                    return False
                j['@graph'].append(op['node']); return True
            n = sum(json_aendern(e, f) for e in ld_bloecke(els))
            assert n <= 1, f'{pid}: Knoten {n}x eingefügt'
            log.append(f"Knoten {op['node'].get('@id')}: {'eingefügt' if n else 'schon vorhanden/kein Ziel'}")
    json.dump(exp, open(sys.argv[4], 'w'), ensure_ascii=False)
    print(pid, '|', ' · '.join(log))


if __name__ == '__main__':
    main()

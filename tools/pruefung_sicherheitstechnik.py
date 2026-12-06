# Strenge Prüfung für die Runde „Sicherheitstechnik“ (06.12.2026): zwischen frischem Export (a) und Werkzeug-Ausgabe (b)
# dürfen sich nur die Stellen ändern, die die Operationen in aenderungen.json für diese Seite vorsehen.
# Aufruf: pruefung_sicherheitstechnik.py frisch.json neu.json aenderungen.json <id>   (aenderungen.json: Paket aus neue-seiten/seo-sicherheitstechnik/ auf Branch claude/kind-mendel-syekxj)
import json, re, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
ops = json.load(open(sys.argv[3]))[sys.argv[4]].get('elementor', [])
assert a['settings'] == b['settings'], 'Seiteneinstellungen verändert'
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)

def flach(els, out):
    for e in els:
        out[e['id']] = e; flach(e.get('elements', []), out)
fa, fb = {}, {}; flach(a['elements'], fa); flach(b['elements'], fb)
assert list(fa) == list(fb), 'Elementliste verändert'

def blaetter(x, pfad=()):
    if isinstance(x, dict):
        for k, v in x.items(): yield from blaetter(v, pfad + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from blaetter(v, pfad + (i,))
    else:
        yield pfad, x

def ohne_json(s, ms):
    out, pos = [], 0
    for m in ms: out.append(s[pos:m.start(2)]); pos = m.end(2)
    out.append(s[pos:]); return ''.join(out)

text_ops = [o for o in ops if o['op'] == 'text']
knows = [o for o in ops if o['op'] == 'schema_knows']
nodes = [o for o in ops if o['op'] == 'schema_node']
assert len(knows) <= 1 and len(nodes) <= 1, 'mehr als eine Schema-Operation je Art'
erklaert = {i: 0 for i in range(len(text_ops))}
knoten_eingefuegt = 0; knows_erweitert = 0; geaendert = []
for k in fa:
    ea, eb = fa[k], fb[k]
    sa = {kk: v for kk, v in ea.items() if kk != 'elements'}; sb = {kk: v for kk, v in eb.items() if kk != 'elements'}
    if sa == sb: continue
    geaendert.append(k)
    assert ea.get('widgetType') != 'heading', f'Überschrift {k} verändert'
    assert set(sa) == set(sb) and all(sa[x] == sb[x] for x in sa if x != 'settings'), f'Element {k}: andere Felder als settings verändert'
    da = dict(blaetter(sa['settings'])); db = dict(blaetter(sb['settings']))
    assert set(da) == set(db), f'Element {k}: Struktur der Einstellungen verändert'
    for pfad in da:
        va, vb = da[pfad], db[pfad]
        if va == vb: continue
        assert isinstance(va, str) and isinstance(vb, str), f'Element {k} {pfad}: Nicht-Text verändert'
        if pfad == ('html',) and ea.get('widgetType') == 'html' and 'application/ld+json' in va:
            ba, bb = list(LD.finditer(va)), list(LD.finditer(vb))
            assert len(ba) == len(bb) >= 1, f'Element {k}: Anzahl JSON-LD-Blöcke verändert'
            assert ohne_json(va, ba) == ohne_json(vb, bb), f'Element {k}: HTML außerhalb des JSON verändert'
            for ma, mb in zip(ba, bb):
                ja, jb = json.loads(ma.group(2)), json.loads(mb.group(2))
                if ja == jb: continue
                assert isinstance(ja, dict) and isinstance(jb, dict), f'Element {k}: JSON-LD ist kein Objekt'
                assert {x: y for x, y in ja.items() if x != '@graph'} == {x: y for x, y in jb.items() if x != '@graph'}, f'Element {k}: JSON-LD-Hülle verändert'
                ga, gb = ja.get('@graph', [ja]), jb.get('@graph', [jb])
                assert len(gb) in (len(ga), len(ga) + 1), f'Element {k}: Knotenanzahl {len(ga)} -> {len(gb)}'
                for na, nb in zip(ga, gb):
                    if na == nb: continue
                    ra = {x: y for x, y in na.items() if x != 'knowsAbout'}; rb = {x: y for x, y in nb.items() if x != 'knowsAbout'}
                    assert ra == rb, f'Element {k}: Knoten {na.get("@type")} anders als knowsAbout verändert'
                    typen = na.get('@type') if isinstance(na.get('@type'), list) else [na.get('@type')]
                    assert 'LocalBusiness' in typen, f'Element {k}: knowsAbout außerhalb LocalBusiness verändert'
                    assert knows, f'Element {k}: knowsAbout verändert ohne Operation'
                    alt = na.get('knowsAbout', []); neu = nb.get('knowsAbout', [])
                    assert neu[:len(alt)] == alt and all(x in knows[0]['add'] for x in neu[len(alt):]) and len(neu) == len(set(neu)), f'Element {k}: knowsAbout anders als erlaubt'
                    knows_erweitert += 1
                if len(gb) == len(ga) + 1:
                    assert nodes, f'Element {k}: Knoten angehängt ohne Operation'
                    assert gb[-1] == nodes[0]['node'], f'Element {k}: angehängter Knoten weicht von der Operation ab'
                    knoten_eingefuegt += 1
            continue
        passend = [i for i, o in enumerate(text_ops) if o['find'] in va and va.replace(o['find'], o['replace']) == vb and (not o.get('id') or o['id'] == k)]
        assert len(passend) == 1, f'Element {k} {pfad}: Änderung nicht durch genau eine Operation erklärt ({len(passend)})'
        erklaert[passend[0]] += 1
for i, o in enumerate(text_ops):
    if o.get('alle'): assert erklaert[i] >= 1, f"Operation '{o['find'][:40]}' hat nichts geändert"
    else: assert erklaert[i] == 1, f"Operation '{o['find'][:40]}' erklärt {erklaert[i]} Felder statt 1"
if nodes: assert knoten_eingefuegt == 1, f'Service-Knoten {knoten_eingefuegt}x statt 1x eingefügt'
print(f'Prüfung ok: {len(geaendert)} Elemente geändert ({", ".join(geaendert)}), {len(text_ops)} Text-Operationen, knowsAbout in {knows_erweitert} Knoten, Service-Knoten {knoten_eingefuegt}')

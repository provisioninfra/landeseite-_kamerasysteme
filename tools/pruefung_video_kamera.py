# Strenge Prüfung: zwischen Export (a) und Ziel (b) darf sich nur der Rahmen a80975c ändern (Innenabstand, entfernte Mindesthöhen,
# Bezeichnung) und darin das Logo-Widget durch genau ein Video-Widget ersetzt sein. Aufruf: pruefung_video.py export.json ziel.json
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
assert a['settings'] == b['settings'], 'Seiteneinstellungen verändert'
def flach(els, out, eltern=None):
    for e in els: out[e['id']] = (e, eltern); flach(e.get('elements', []), out, e['id'])
fa, fb = {}, {}; flach(a['elements'], fa); flach(b['elements'], fb)
assert set(fa) - set(fb) == {'d12f060'}, f'entfernte Elemente: {set(fa) - set(fb)}'
neu = set(fb) - set(fa); assert len(neu) == 1, f'neue Elemente: {neu}'
nid = neu.pop(); assert fb[nid][1] == 'a80975c' and fb[nid][0]['widgetType'] == 'video', 'neues Element ist kein Video im Rahmen'
reihenfolge_a = [k for k in fa if k != 'd12f060']; reihenfolge_b = [k for k in fb if k != nid]
assert reihenfolge_a == reihenfolge_b, 'Reihenfolge der übrigen Elemente verändert'
for k in reihenfolge_a:
    ea, eb = fa[k][0], fb[k][0]
    sa = {x: y for x, y in ea.items() if x != 'elements'}; sb = {x: y for x, y in eb.items() if x != 'elements'}
    if k == 'a80975c':
        da, db = dict(sa['settings']), dict(sb['settings'])
        for x in ('padding', 'padding_tablet', 'padding_mobile', 'min_height', 'min_height_tablet', 'min_height_mobile', '_title'): da.pop(x, None); db.pop(x, None)
        assert da == db, 'Rahmen: andere Einstellungen als erlaubt verändert'
        assert {x: y for x, y in sa.items() if x != 'settings'} == {x: y for x, y in sb.items() if x != 'settings'}, 'Rahmen: Struktur verändert'
        assert [c['id'] for c in eb['elements']] == [nid], 'Rahmen: Kinder nicht genau das Video'
    else:
        assert sa == sb, f'Element {k} verändert'
        assert [c['id'] for c in ea.get('elements', [])] == [c['id'] for c in eb.get('elements', [])], f'Kinder von {k} verändert'
v = fb[nid][0]['settings']
assert v['video_type'] == 'hosted' and v['hosted_url']['url'].endswith('.mp4') and v['show_image_overlay'] == 'yes' and v['image_overlay']['url'], 'Video-Einstellungen unvollständig'
print('Prüfung ok: nur Rahmen a80975c angepasst, Logo d12f060 durch Video', nid, 'ersetzt')

# Ratgeber-Seite 5383: Video-Widget 25dcfcf (bisher Vimeo-Film) auf das selbst gehostete Video mit S-Tier-Standbild umstellen; sonst nichts.
# Aufruf: ratgeber_video.py quelle.json ziel.json <video-id> <video-url> <poster-id> <poster-url>
import json, sys
d = json.load(open(sys.argv[1])); vid, vurl, pid, purl = int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), sys.argv[6]
def finde(els, i):
    for e in els:
        if e['id'] == i: return e
        r = finde(e.get('elements', []), i)
        if r: return r
w = finde(d['elements'], '25dcfcf'); assert w and w['widgetType'] == 'video' and w['settings'].get('video_type') == 'vimeo', 'Vimeo-Widget 25dcfcf fehlt'
s = w['settings']
s['video_type'] = 'hosted'
s['insert_url'] = ''
s['hosted_url'] = {"url": vurl, "id": vid, "size": "", "alt": "", "source": "library"}
s['poster'] = {"url": purl, "id": pid, "size": "", "alt": "", "source": "library"}
s['image_overlay'] = {"url": purl, "id": pid, "size": "", "alt": "", "source": "library"}
s['_title'] = 'Film Einbruchschutz Tier-Ranking (selbst gehostet)'
json.dump({'elements': d['elements'], 'settings': d['settings']}, open(sys.argv[2], 'w'), ensure_ascii=False)
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
def flach(els, out):
    for e in els: out[e['id']] = {k: v for k, v in e.items() if k != 'elements'}; flach(e.get('elements', []), out)
fa, fb = {}, {}; flach(a['elements'], fa); flach(b['elements'], fb)
assert list(fa) == list(fb) and a['settings'] == b['settings'], 'Struktur oder Seiteneinstellungen verändert'
for k in fa:
    if k == '25dcfcf':
        sa, sb = dict(fa[k]['settings']), dict(fb[k]['settings'])
        for f in ('video_type', 'insert_url', 'hosted_url', 'poster', 'image_overlay', '_title'): sa.pop(f, None); sb.pop(f, None)
        assert sa == sb, 'Video-Widget: andere Felder verändert'
    else:
        assert fa[k] == fb[k], f'Element {k} verändert'
print('Widget 25dcfcf: Vimeo → selbst gehostet (Video', vid, ', Standbild', pid, '); sonst nichts verändert')

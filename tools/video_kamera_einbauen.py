# Kamera-Seite 4313, 22.12.2026: ersetzt im Logo-Rahmen (Container a80975c) der Kamera-Seite das Logo-Bild (d12f060) durch ein Video-Widget nach dem
# Muster des Startseiten-Videos (Widget 25dcfcf: Vorschaubild, Play-Symbol 50 px, Eckenradius 24, Rahmen-Innenabstand 5 px).
# Aufruf: video_einbauen.py export.json ziel.json <video-id> <video-url> <poster-id> <poster-url>
import json, sys, hashlib
exp = json.load(open(sys.argv[1])); vid_id, vid_url, pos_id, pos_url = int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), sys.argv[6]
def finde(els, i):
    for e in els:
        if e['id'] == i: return e
        r = finde(e.get('elements', []), i)
        if r: return r
rahmen = finde(exp['elements'], 'a80975c'); assert rahmen and rahmen['elType'] == 'container', 'Rahmen a80975c fehlt'
assert [k['id'] for k in rahmen['elements']] == ['d12f060'], 'Rahmen enthält nicht genau das Logo-Widget'
logo = rahmen['elements'][0]
s = rahmen['settings']
s['padding'] = {"unit": "px", "top": "5", "right": "5", "bottom": "5", "left": "5", "isLinked": True}
for k in ('padding_tablet', 'padding_mobile', 'min_height', 'min_height_tablet', 'min_height_mobile'): s.pop(k, None)
s['_title'] = 'Video-Rahmen'
neu_id = hashlib.md5(f'video-{vid_id}'.encode()).hexdigest()[:7]
video = {k: v for k, v in logo.items() if k not in ('id', 'widgetType', 'settings', 'elements')}
video.update({"id": neu_id, "elType": "widget", "widgetType": "video", "elements": [], "settings": {
    "video_type": "hosted",
    "insert_url": "",
    "hosted_url": {"url": vid_url, "id": vid_id, "size": "", "alt": "", "source": "library"},
    "poster": {"url": pos_url, "id": pos_id, "size": "", "alt": "", "source": "library"},
    "show_image_overlay": "yes",
    "image_overlay": {"url": pos_url, "id": pos_id, "size": "", "alt": "", "source": "library"},
    "play_icon": {"value": "fas fa-play", "library": "fa-solid"},
    "play_icon_size": {"unit": "px", "size": 50, "sizes": []},
    "_border_radius": {"unit": "px", "top": "24", "right": "24", "bottom": "24", "left": "24", "isLinked": True},
    "__globals__": {"play_icon_color": "globals/colors?id=6d0b659", "color": "globals/colors?id=6d0b659"},
    "_title": "Video Kameraüberwachung"}})
rahmen['elements'] = [video]
json.dump(exp, open(sys.argv[2], 'w'), ensure_ascii=False)
print('Video-Widget', neu_id, 'eingesetzt, Logo-Widget d12f060 ersetzt; Rahmen-Innenabstand 5 px, Mindesthöhen entfernt')

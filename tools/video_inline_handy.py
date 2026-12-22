# Hängt an das Ende der obersten Elemente einer Seite ein HTML-Widget an, das Video-Widgets auf dem Handy im Rahmen abspielen lässt
# (Attribute playsinline/webkit-playsinline), statt sie im Vollbild zu öffnen. Aufruf: inline_video.py quelle.json ziel.json
import json, sys, hashlib
d = json.load(open(sys.argv[1]))
SNIPPET = '''<!-- ProVision 22.12.2026: Videos auf dem Handy im Rahmen abspielen (kein Vollbild), gilt für alle Video-Widgets der Seite -->
<script>
(function () {
  function inline() {
    document.querySelectorAll('.elementor-widget-video video').forEach(function (v) {
      if (!v.hasAttribute('playsinline')) { v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', ''); }
    });
  }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', inline); } else { inline(); }
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.elementor-widget-video')) { inline(); } }, true);
})();
</script>'''
ids = set()
def walk(els):
    for e in els: ids.add(e['id']); walk(e.get('elements', []))
walk(d['elements'])
assert not any((e.get('widgetType') == 'html' and 'Videos auf dem Handy im Rahmen' in (e.get('settings') or {}).get('html', '')) for e in d['elements']), 'Snippet schon vorhanden'
pid = int(sys.argv[3]) if len(sys.argv) > 3 else 0
cid = hashlib.md5(f'inline-container-{pid}'.encode()).hexdigest()[:7]; wid = hashlib.md5(f'inline-widget-{pid}'.encode()).hexdigest()[:7]
assert cid not in ids and wid not in ids
d['elements'].append({"id": cid, "elType": "container", "isInner": False, "settings": {"content_width": "full", "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}, "_title": "Steuerung Video (Handy im Rahmen)"},
    "elements": [{"id": wid, "elType": "widget", "widgetType": "html", "isInner": False, "settings": {"html": SNIPPET, "_title": "Video inline auf dem Handy"}, "elements": []}]})
json.dump({'elements': d['elements'], 'settings': d['settings']}, open(sys.argv[2], 'w'), ensure_ascii=False)
print('Steuerungs-Widget', wid, 'in Container', cid, 'angehängt; Vorlage für die anderen Steuerungs-Container:', [ (e['id'], (e.get('settings') or {}).get('_title')) for e in d['elements'] if 'Steuerung' in str((e.get('settings') or {}).get('_title'))][:3])

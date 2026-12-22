# Prüft für alle Seiten, ob die im HTML verlinkten Cache-/Seiten-CSS-Dateien laden (Desktop- und Handy-UA) und wann das HTML gecacht wurde.
import re, sys, time, urllib.request, urllib.error
SEITEN = ['/', '/zutrittssystem/', '/kamerasysteme/', '/videoueberwachung-schlachthoefe/', '/standorte/', '/ratgeber/',
 '/ratgeber/videoueberwachung-firmengelaende/', '/ratgeber/schluessel-verloren-unternehmen/', '/ratgeber/elektronischen-schliesszylinder-nachruesten/',
 '/mechanische-schliessanlagen/', '/schliesssysteme/', '/schliessanlage-hausverwaltung/', '/lueneburg/', '/uelzen/', '/bad-bevensen/', '/bad-bodenteich/',
 '/bienenbuettel/', '/bleckede/', '/celle/', '/dannenberg/', '/ebstorf/', '/gifhorn/', '/hitzacker/', '/luechow/', '/wieren/', '/winsen-luhe/', '/wittingen/',
 '/karriere/', '/kontakt/', '/kontakt-kamerasysteme/', '/kontakt-kombiniert/', '/anfrage-auswahl/', '/termin/', '/termin-kamerasysteme/', '/impressum/', '/datenschutz/', '/agb/']
UAS = {'desktop': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36',
       'handy': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1'}
def hole(url, ua, nur_status=False):
    for v in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': ua}), timeout=60)
            return r.status, (b'' if nur_status else r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(20); continue
            return e.code, b''
        except Exception:
            time.sleep(5)
    return 0, b''
statistik = {}; defekt_gesamt = 0; geprueft = 0
for p in SEITEN:
    for tag, ua in UAS.items():
        code, body = hole('https://provision-infra.de' + p, ua); h = body.decode('utf-8', 'replace')
        css = sorted(set(re.findall(r'(?:https?://provision-infra\.de)?(/wp-content/cache/[^"\' )]*\.css[^"\' )]*)', h)))
        m = re.search(r'Debug: cached@(\d+)', h); cached = time.strftime('%d.%m. %H:%M', time.gmtime(int(m.group(1)))) if m else 'nicht gecacht'
        defekt = []
        for c in css:
            s, _ = hole('https://provision-infra.de' + c, ua, True); geprueft += 1; statistik[s] = statistik.get(s, 0) + 1
            if s != 200: defekt.append(f'{s}:{c.rsplit("/", 1)[-1].split("?")[0][:40]}')
        defekt_gesamt += len(defekt)
        print(f'{p:52} {tag:7} HTTP {code} Cache-CSS {len(css):2d} HTML gecacht {cached:14} defekt: {", ".join(defekt) or "keine"}', flush=True)
        time.sleep(1)
print(f'\nGeprueft {geprueft} CSS-Dateien, Status {statistik}, defekt gesamt {defekt_gesamt}')

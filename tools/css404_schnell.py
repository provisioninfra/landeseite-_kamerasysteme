# Wie css404_alle.py (31 Seiten x 2 Geräte), aber jede Cache-Datei (CSS und JS) nur einmal und mit max. 4 gleichzeitigen Abrufen
import os,re,time,html
from concurrent.futures import ThreadPoolExecutor
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'css404_alle.py')).read().split('statistik = {}')[0]; exec(src)
B='https://provision-infra.de'
def seite(a):
    p,tag=a; c,b=hole(B+p,UAS[tag]); h=b.decode('utf-8','replace')
    fs=set(html.unescape(x) for x in re.findall(r'(?:https?://provision-infra\.de)?(/wp-content/(?:cache|uploads)/[^"\' )]*\.(?:css|js)[^"\' )]*)',h))
    return p,tag,c,fs,re.findall(r'https?://[^"\']*(?:nip\.io|lhr\.rocks)[^"\']*',h)
t=time.time()
with ThreadPoolExecutor(4) as ex:
    S=list(ex.map(seite,[(p,t_) for p in SEITEN for t_ in UAS]))
    alle=sorted(set().union(*[s[3] for s in S])); st=dict(zip(alle,ex.map(lambda u:hole(B+u,UAS['desktop'],True)[0],alle)))
bad=0
for p,tag,c,fs,fremd in S:
    d=[f'{st[f]}:{f.rsplit("/",1)[-1].split("?")[0]}' for f in fs if st[f]!=200]; bad+=len(d)
    if c!=200 or d or fremd or len(fs)<8: print('DEFEKT',p,tag,c,len(fs),d[:4],fremd[:2])
v=list(st.values()); print(time.strftime('%H:%M:%S',time.gmtime()),'Seitenabrufe',len(S),'| Dateien',len(alle),{x:v.count(x) for x in set(v)},'| defekte Verweise',bad,'| Dauer',round(time.time()-t),'s')

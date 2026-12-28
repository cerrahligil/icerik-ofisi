"""Kullanım: python3 commons_indir.py <klasor> "Dosya adı.jpg" ["Diğer.jpg" ...]"""
import json, os, re, sys, time, urllib.request, urllib.parse
UA={'User-Agent':'MediaSearchScript/1.0 (generic client)'}
IZIN=re.compile(r'^(public domain|cc0|cc by(-sa)? [\d.]+|pd)',re.I)
def get(url):
    try: return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60).read()
    except urllib.error.HTTPError as e:
        if e.code==429: raise SystemExit(f"Site bekletiyor. {e.headers.get('Retry-After','600')} sn sonra tekrar dene.")
        raise
K=sys.argv[1]; os.makedirs(K,exist_ok=True); cr=[]
for f in sys.argv[2:]:
    q=urllib.parse.urlencode({'action':'query','format':'json','titles':'File:'+f,'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':1280,'iiextmetadatafilter':'LicenseShortName|Artist'})
    p=list(json.loads(get('https://commons.wikimedia.org/w/api.php?'+q))['query']['pages'].values())[0]
    if 'imageinfo' not in p: print('bulunamadı:',f); continue
    ii=p['imageinfo'][0]; m=ii.get('extmetadata',{}); lis=m.get('LicenseShortName',{}).get('value','?')
    if not IZIN.match(lis): print('ATLANDI, lisans uygun değil:',f,'|',lis); continue
    ad=re.sub(r'[^A-Za-z0-9]+','_',f.rsplit('.',1)[0])[:50]+'.jpg'; time.sleep(1.5)
    open(os.path.join(K,ad),'wb').write(get(ii.get('thumburl') or ii['url']))
    art=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()
    cr.append(f"{ad}\n  Fotoğraf: {art}, {lis}, Wikimedia Commons\n  {ii.get('descriptionurl','')}\n"); time.sleep(1.5)
open(os.path.join(K,'LISANSLAR.txt'),'a',encoding='utf-8').write('\n'.join(cr)); print('\n'.join(cr))

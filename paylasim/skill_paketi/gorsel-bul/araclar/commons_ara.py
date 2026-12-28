import json, re, sys, time, urllib.request, urllib.parse
UA={'User-Agent':'MediaSearchScript/1.0 (generic client)'}
def get(url):
    for i in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(8); continue
            raise
    raise SystemExit('rate limited')
for q in sys.argv[1:]:
    url='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrnamespace':6,'gsrsearch':q,'gsrlimit':6,'prop':'imageinfo','iiprop':'url|size|extmetadata','iiextmetadatafilter':'LicenseShortName|Artist'})
    d=json.loads(get(url)); print('##',q)
    for p in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p['index']):
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        art=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:30].strip()
        print(' ',p['title'][5:70],'|',f"{ii['width']}x{ii['height']}",'|',m.get('LicenseShortName',{}).get('value'),'|',art)
    time.sleep(2)

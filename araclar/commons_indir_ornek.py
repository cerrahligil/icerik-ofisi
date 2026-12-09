import json, re, time, urllib.request, urllib.parse
UA={'User-Agent':'MediaSearchScript/1.0 (generic client)'}
def get(url):
    for i in range(12):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(10); continue
            raise
FILES=[('gun1','Knight and Bowerman.jpg'),('gun1','Track runners 1958 - Phil Knight second from right.jpg'),('gun1','Philknightfootball.jpg'),
 ('gun2','Bradley Wiggins, 2012 Tour de France finish.jpg'),('gun2','BRAILSFORD Dave.jpg'),
 ('gun4','Sara Blakely 2012 Shankbone.JPG'),('gun5','Ray Kroc 1976.jpg'),('gun6','James Dyson in February 2013.jpg')]
credits=[]
for day,f in FILES:
    q=urllib.parse.urlencode({'action':'query','format':'json','titles':'File:'+f,'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':1280,'iiextmetadatafilter':'LicenseShortName|Artist'})
    d=json.loads(get('https://commons.wikimedia.org/w/api.php?'+q))
    p=list(d['query']['pages'].values())[0]; ii=p['imageinfo'][0]; m=ii['extmetadata']
    url=ii.get('thumburl') or ii['url']
    name=day+'_'+re.sub(r'[^A-Za-z0-9]+','_',f.rsplit('.',1)[0])[:40]+'.jpg'
    open(name,'wb').write(get(url))
    art=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()
    credits.append(f"{name}\n  Kaynak: {ii['descriptionurl'] if 'descriptionurl' in ii else 'https://commons.wikimedia.org/wiki/File:'+f.replace(' ','_')}\n  Lisans: {m['LicenseShortName']['value']}\n  Yazar: {art}\n")
    time.sleep(1.5)
open('LISANSLAR.txt','w').write('\n'.join(credits))
print('\n'.join(credits))

"""Esra'yi arka plandan ayirir. python3 maske.py <calisma> <v30.mp4>: yalniz kurguda kullanilan kareler, <calisma>/maske/00000.png"""
import sys,os,re,cv2,numpy as np
from rembg import remove,new_session
W,V=sys.argv[1:3];os.makedirs(W+'/maske',exist_ok=True)
src=open(os.path.dirname(os.path.abspath(__file__))+'/kurgu.py').read();src=src[:src.index('# Giris (v4)')]
sys.argv=['kurgu.py',W,V,'/dev/null'];g={'__file__':'kurgu.py'};exec(src,g)
K=set()
for i in range(int(g['m'](6.62)*30)-1,round(g['T']*30)):
    t=i/30
    if g['m'](29.15)+.05<t<g['m'](33.2)-.05:continue
    f=int(min(round(g['kaynak'](t)[0]*30),len(g['F'])-1));K|={max(0,f-1),f,min(f+1,len(g['F'])-1)}
K=sorted(K);print('kare',len(K),flush=True)
if len(sys.argv)>9:sys.exit()
se=new_session('isnet-general-use')
for f in K:
    y=f'{W}/maske/{f:05d}.png'
    if os.path.exists(y):continue
    a=np.array(remove(g['F'][f],session=se,only_mask=True));_,l,st,_=cv2.connectedComponentsWithStats((a>90).astype(np.uint8))
    if len(st)>1:a[cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((9,9)))==0]=0   # yalniz en buyuk parca (Esra)
    cv2.imwrite(y,a)

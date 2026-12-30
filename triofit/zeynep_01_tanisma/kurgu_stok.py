"""ZIHIN 1 v3: Zeynep Gokcen Duzova, STOK GORUNTU + fon muzigi. python3 kurgu_stok.py <calisma: ses.json, final.wav, kapak, tel> <klip klasoru> <cikti.mp4> [onizleme saniyeleri]"""
import sys,os,json,subprocess
Bu=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Bu+'/../ortak');from stok import *   # Ferhat: Zeynep'in fotografi KULLANILMAZ
W,KL,O=sys.argv[1:4];D=json.load(open(W+'/ses.json'));T=D['T'];TK0=T-D['kap']
def m(s):
    if s<0:return 0.
    o=D['on']
    for a,b,e in D['keep']:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
YY=np.arange(1920,dtype=np.float32)[:,None,None];_s=open(Bu+'/kurgu.py').read();exec(_s[_s.index('GOL2='):_s.index('B=[m(')])   # telefon + TrioFit24 takip ekrani
al=Klip(KL);KR=kart('Zeynep Gökçen Düzova');ET=etiket();GN=m(42.35)
# (kayit bitisi, klip, klip basi, hiz, odak x bas, son, odak y, yakinlik)
C=[(5.64,'agiz',0,1,.50,.60,.45,1.),(10.61,'dusun',10.4,1,.5,.5,.45,1.),(11.82,'tepsi',1.,1,.40,.45,.5,1.),(14.98,'el',1.2,1.15,.45,.42,.5,1.),(18.99,'kumanda',2.,1,.66,.63,.5,1.),(23.08,'dalgin',3.0,1,.55,.60,.4,1.),(26.23,'oda',.5,1,.62,.70,.5,1.),(29.04,'salata',.3,1,.52,.50,.5,1.),(31.98,'huzur',9.,1,.72,.72,.45,1.),(33.32,'yorgun',.4,1,.45,.45,.5,1.),(36.95,'adam',1.35,.85,.50,.47,.5,1.),(39.37,'cikolata',6.,1,.35,.6,.5,1.),(41.88,'agiz',11.2,1,.60,.72,.5,1.),(42.98,'TEL',0,1,0,0,0,1),(99,'dusun',2.4,1,.5,.5,.45,1.)]
B=[0]+[m(c[0]) for c in C[:-1]]+[TK0]
def sahne(t):
    i=max(k for k in range(len(C)) if t>=B[k]);_,ad,s,v,x0,x1,y,z=C[i];u=t-B[i];p=u/(B[i+1]-B[i])
    if ad=='TEL':return telefon(takip_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.05*u,t)
    if i==0:   # "Dur": goruntu gercekten durur
        a,b=m(.77)+.12,m(2.84);c=1.25-(a-t)*1.6 if t<a else 1.25 if t<b else 1.25+(t-b)*1.0;g=kes(al(ad,c),x0+(x1-x0)*yum((c-1.1)/1.6),y,1.+.06*yum((t-a)/(b-a)));q=min(1,max(0,(t-a)*12))*min(1,max(0,(b-t)*5))
        if q>0:
            k=cv2.cvtColor(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);g=cv2.addWeighted(g,1-.75*q,k,.75*q,0)
            l=g.copy();[cv2.rectangle(l,(540+e*42-15,560),(540+e*42+15,680),(255,255,255),-1,cv2.LINE_AA) for e in(-1,1)];g=cv2.addWeighted(g,1-.9*q,l,.9*q,0)
        return g
    return kes(al(ad,s+u*v),x0+(x1-x0)*yum(p),y,z+.05*p)
Y=[([('Dur,',-9,1),('bir',1.64,0),('saniye.',1.98,0)],2.84),([('Şimdi',2.88,0),('ağzına',3.22,1)],3.68),([('ne',3.7,1),('atıyorsun?',3.92,1)],5.64),([('Bırakmana',5.66,0),('gerek',6.2,0),('yok.',6.54,1)],7.18),([('Sadece',7.2,0),('fark',7.7,1),('et.',8.0,1)],8.78),([('Tadı',8.8,1),('nasıl?',9.24,0)],10.61),
([('Acıktın',10.65,1),('mı,',11.36,0)],11.82),([('yoksa',11.86,0),('elin',12.38,1)],12.8),([('kendiliğinden',12.82,1),('mi',13.58,0),('gitti?',13.84,0)],14.98),([('Biliyor',15.0,0),('musun,',15.38,0)],16.28),([('çoğu',16.3,0),('zaman',16.62,0)],16.9),([('bunu',16.92,0),('düşünmeyiz',17.32,1),('bile.',17.92,0)],18.99),
([('Oysa',19.0,0)],19.95),([('o',19.98,0),('küçük',20.2,1),('an',20.46,1)],20.72),([('bize',20.74,0),('bir',20.96,0),('şey',21.16,0),('anlatıyor.',21.32,1)],23.08),([('Ben',23.1,0),('Zeynep.',23.46,1)],24.29),([('Theta',24.3,1),('Healing',24.62,1)],25.0),([('eğitmeniyim.',25.02,0)],26.23),
([("TrioFit24'te",26.25,1)],27.89),([('beslenmeyle',27.9,1),('ilgili',28.58,0)],29.04),([('farkındalık',29.06,1),('ve',29.72,0),('dönüşüm',29.88,1)],30.28),([('desteği',30.3,0),('sunuyorum.',30.7,0)],31.98),([('Burada',32.0,0),('yaşadığımız',32.64,0)],33.32),([('o',33.34,0),('küçük',33.56,0),('kriz',33.86,1),('anlarına',34.1,1)],35.09),([('birlikte',35.1,1),('bakacağız.',35.46,0)],36.95),
([('Suçlamadan,',36.97,1)],38.08),([('yasaklamadan,',38.1,1)],39.37),([('sadece',39.4,0),('merak',39.96,1),('ederek.',40.4,1)],41.88),([('Takip',41.9,1),('et.',42.3,0)],42.98),([('Yarın',43.0,1)],43.74),([('tabağındaki',43.76,0),('duygularınla',44.44,1)],45.14),([('tanışıyoruz.',45.16,0)],99)]
YZ=Yazi(Y,m,TK0)
def kare(t):
    if t>=TK0+.35:return KR.copy()
    if t>=TK0:q=yum((t-TK0)/.35);return cv2.addWeighted(kes(al('dusun',2.4+t-B[-2]),.5,.45,1.05),1-q,KR,q,0)
    g=sahne(t);i=max(k for k in range(len(C)) if t>=B[k]);oz=C[i][1]=='TEL'
    if not oz:g=(g*GR).astype('u1');bas(g,ET,60,1500)
    elif C[i][1]=='TEL':g=g.copy();bas(g,ET,60,1500)
    o=YZ(t)
    if o is not None:bas(g,o,0,205 if oz else 1190)
    return g
if len(sys.argv)>4:cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack([cv2.resize(kare(float(q)),(270,480),interpolation=cv2.INTER_AREA) for q in r.split(',')]) for r in sys.argv[4].split('/')]));sys.exit()
n=round(T*30);P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
for i in range(n):P.stdin.write(kare(i/30).tobytes())
P.stdin.close();P.wait();print('kare',n,round(T,2))

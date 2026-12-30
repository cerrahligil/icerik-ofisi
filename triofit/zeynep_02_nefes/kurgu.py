"""ZIHIN: Zeynep 2, nefes molasi (stok goruntu + nefes halkasi). python3 kurgu.py <calisma: ses.json, final.wav> <klip klasoru> <cikti.mp4> [onizleme sn] | kapak: cikti .png ise"""
import sys,os,json,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak'));from stok import *   # Zeynep'in fotografi KULLANILMAZ
W,KL,O=sys.argv[1:4];_al=Klip(KL);AC=(255*(np.arange(256)/255.)**.72).clip(0,255).astype('u1')
def al(ad,t):g=_al(ad,t);return cv2.LUT(g,AC) if ad in('masa','yazan') else g   # karanlik klipler aydinlatilir
if O.endswith('.png'):kapak(kes(al('masa',3.2),.31,.5,1.),[('OMUZLARIN',142,985,(255,217,122)),('şu an kulaklarına',92,1125,(255,255,255)),('mı yapışık?',92,1235,(255,255,255))],O);sys.exit()
D=json.load(open(W+'/ses.json'));T=D['T'];TK0=T-D['kap']
def m(s):
    if s<0:return 0.
    o=D['on']
    for a,b,e in D['keep']:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
KR=kart('Zeynep Gökçen Düzova');ET=etiket()
# (kayit bitisi, klip, klip basi, hiz, odak x bas, son, odak y, yakinlik)
C=[(4.0,'masa',2.6,1,.31,.31,.5,1.),(8.1,'esneme',6.,1,.55,.55,.5,1.),(12.2,'nefes',6.,1,.48,.48,.5,1.),(16.6,'gol',0,1,.5,.5,.5,1.),(25.9,'deniz',1.,1,.40,.46,.5,1.),(29.6,'gol',5.5,1,.5,.5,.5,1.12),(32.95,'kosan',3.0,1,.38,.5,.5,1.),(35.85,'oturan',1.,1,.70,.70,.5,1.),(99,'yazan',2.,1,.55,.6,.5,1.)]
B=[0]+[m(c[0]) for c in C[:-1]]+[TK0]
def sahne(t):
    i=max(k for k in range(len(C)) if t>=B[k]);_,ad,s,v,x0,x1,y,z=C[i];u=t-B[i];p=u/(B[i+1]-B[i]);return kes(al(ad,s+u*v),x0+(x1-x0)*yum(p),y,z+.05*p)
# --- nefes halkasi: alirken buyur, verirken kuculur
SAY=[(12.7,'1'),(13.57,'2'),(14.64,'3'),(15.59,'4'),(16.6,''),(20.1,'1'),(21.16,'2'),(22.33,'3'),(23.42,'4'),(24.54,'5'),(25.6,'')];K0,K1=m(27.05),m(28.95)
def halka(g,t):
    a,b,c,d=m(12.45),m(16.5),m(20.0),m(25.5);n=''
    if a<=t<d+.3:
        r=yum((t-a)/(b-a)) if t<c else 1-yum((t-c)/(d-c));o=min(1,(t-a)/.4,(d+.3-t)/.3)
        for q,s in SAY:
            if t>=m(q):n=s;tq=m(q)
    elif K0<=t<K1+1.95:r=yum((t-K0)/(K1-K0)) if t<K1 else 1-yum((t-K1)/1.8);o=min(1,(t-K0)/.4,(K1+1.95-t)/.3)
    else:return g
    R=int(165+165*r);x,y=540,720;l=g.copy();cv2.circle(l,(x,y),R,(255,255,255),-1,cv2.LINE_AA);g=cv2.addWeighted(g,1-.24*o,l,.24*o,0);l=g.copy();cv2.circle(l,(x,y),R,(255,255,255),9,cv2.LINE_AA);cv2.circle(l,(x,y),338,(255,255,255),2,cv2.LINE_AA);g=cv2.addWeighted(g,1-o*.95,l,o*.95,0)
    if n:
        if n not in SY:
            i=Image.new('RGBA',(300,300));e=ImageDraw.Draw(i);e.text((150,154),n,font=FT(210),fill=(0,0,0,170),anchor='mm');i=i.filter(ImageFilter.GaussianBlur(10));ImageDraw.Draw(i).text((150,150),n,font=FT(210),fill='white',anchor='mm');SY[n]=np.array(i)
        bas(g,SY[n],x-150,y-150,min(1,(t-tq)/.12)*o)
    return g
SY={}
def kaydet():
    g=Image.new('RGBA',(350,104));d=ImageDraw.Draw(g);d.rounded_rectangle((0,0,349,103),52,fill=(255,255,255,242));d.polygon([(46,24),(88,24),(88,82),(67,64),(46,82)],fill=(28,110,65));d.text((112,52),'Kaydet',font=FT(50),fill=(22,40,32),anchor='lm');return np.array(g)
KY=kaydet()
Y=[([('Omuzların',.55,1),('şu',1.35,0),('an',1.61,0)],1.83),([('kulaklarına',1.85,1),('mı',2.71,0),('yapışık?',2.93,1)],4.1),([('İndir.',4.11,1)],5.36),([('Bak,',5.38,0),('onları',5.71,0),('orada',6.15,0),('unutmuşsun.',6.49,1)],8.2),([('Şimdi',8.3,0),('burnundan',8.65,1)],9.71),([('yavaşça',9.73,0),('nefes',10.27,1),('al.',10.79,1)],12.6),([('Nefes',12.7,0),('al',12.7,1)],16.7),([('Ağzından',17.02,1),('uzun',17.83,0),('uzun',18.29,0),('ver.',18.77,1)],20.0),([('Nefes',20.1,0),('ver',20.1,1)],25.6),([('Bir',26.0,0),('kez',26.33,0),('daha,',26.63,1)],27.4),([('ama',27.45,0),('kendi',27.87,1),('hızında.',28.27,1)],29.6),([('Bazen',29.69,0),('aradığın',30.53,0),('fikir',31.07,1)],31.45),([('koşarken',31.46,0),('değil,',32.19,0)],33.0),([('durunca',33.05,1),('gelir.',33.51,0)],34.35),([('Bunu',34.4,0),('kaydet.',34.6,1)],35.85),([('Günün',35.95,0),('sıkıştığı',36.39,1)],37.03),([('yerde',37.04,0),('aç.',37.35,1)],99)]
YZ=Yazi(Y,m,TK0)
def kare(t):
    if t>=TK0+.35:return KR.copy()
    if t>=TK0:q=yum((t-TK0)/.35);return cv2.addWeighted(kes(al('yazan',2.+t-B[-2]),.6,.5,1.05),1-q,KR,q,0)
    g=halka((sahne(t)*GR).astype('u1'),t);bas(g,ET,60,1500);o=YZ(t)
    if o is not None:bas(g,o,0,1190)
    q=yum((t-m(34.9))/.25) if t<m(35.85) else 0
    if q>0:bas(g,KY,365,int(1340+30*(1-q)),q)
    return g
if len(sys.argv)>4:cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack([cv2.resize(kare(float(q)),(270,480),interpolation=cv2.INTER_AREA) for q in r.split(',')]) for r in sys.argv[4].split('/')]));sys.exit()
n=round(T*30);P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
for i in range(n):P.stdin.write(kare(i/30).tobytes())
P.stdin.close();P.wait();print('kare',n,round(T,2))

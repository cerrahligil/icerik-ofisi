"""TrioFit24 Zihin: "Buzdolabi seninle konusabilseydi" (stok goruntu, erkek ses). python3 kurgu.py <ses.m4a> <klip klasoru> <calisma> <cikti.mp4> [onizleme saniyeleri]"""
import sys,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SES,KL,W,OUT=sys.argv[1:5];ON=[float(q) for q in sys.argv[5].split(',')] if len(sys.argv)>5 else None;os.makedirs(W,exist_ok=True)
FPS=30;w,h=1080,1920;m=lambda s:s-1.75 if s>2.5 else s-1.05   # kayit saniyesi -> video saniyesi
SON=35.15-1.75;KART=2.3;T=SON+KART
yum=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)));FT=lambda b,k='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{k}.otf',b)
# --- ses: uzun bosluk kisalir, hafif temizlik, -15 LUFS; efektler numpy ile uretilir
def ses():
    R=48000;f="[0]atrim=1.05:1.80,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=0.70:d=0.05[a];[0]atrim=2.50:35.15,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=32.55:d=0.1[b];[a][b]concat=n=2:v=0:a=1,highpass=f=70,afftdn=nr=8:nf=-50,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1.5"
    r=subprocess.run(['ffmpeg','-v','error','-i',SES,'-filter_complex',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout;v=np.frombuffer(r,'f4').copy();v=np.pad(v,(0,int(T*R)-len(v)));fx=np.zeros_like(v);rn=np.random.default_rng(2)
    def koy(t,x,g):i=int(t*R);n=min(len(x),len(fx)-i);fx[i:i+n]+=x[:n]*g
    def hisir(d):
        n=int(d*R);x=rn.standard_normal(n);y=np.convolve(x,np.hanning(90)/45,'same');return y*np.sin(np.pi*np.arange(n)/n)**2
    def kapak():t=np.arange(int(.28*R))/R;return np.sin(2*np.pi*(62+50*np.exp(-t*30))*t)*np.exp(-t*16)+.25*np.convolve(rn.standard_normal(len(t)),np.hanning(60)/30,'same')*np.exp(-t*40)
    koy(.02,kapak(),.13);koy(m(25.62),kapak(),.13)
    for t in(m(9.2),m(13.0),m(15.6),m(17.62),m(20.1),m(28.75),SON):koy(max(0,t-.2),hisir(.42),.035)
    (v+fx).astype('f4').tofile(W+'/s.raw');subprocess.run(f'ffmpeg -y -v error -f f32le -ar {R} -ac 1 -i {W}/s.raw -af "volume=$(ffmpeg -hide_banner -f f32le -ar {R} -ac 1 -i {W}/s.raw -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk \'{{print -13.8-$2}}\')dB,alimiter=limit=0.7:level=0" -ar {R} {W}/ses.wav',shell=True,check=True)
# --- goruntu
KP={}
def al(ad,s):
    if ad not in KP:KP[ad]=[cv2.VideoCapture(f'{KL}/{ad}.mp4'),-1,None]
    k=KP[ad];f=max(0,int(s*k[0].get(cv2.CAP_PROP_FPS)))
    if f<k[1] or f>k[1]+60:k[0].set(cv2.CAP_PROP_POS_FRAMES,f);k[1]=f-1
    while k[1]<f:
        ok,g=k[0].read()
        if not ok:break
        k[1]+=1;k[2]=g
    return k[2]
def kes(g,x,y,z,W_=w,H_=h):   # x,y: odak (0-1), z: yakinlik
    H,B=g.shape[:2];s=max(W_/B,H_/H)*z;a,b=W_/s,H_/s;x0=min(max(x*B-a/2,0),B-a);y0=min(max(y*H-b/2,0),H-b);return cv2.warpAffine(g,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(W_,H_),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA)
# (bitis, klip, klip basi, hiz, odak x bas, odak x son, odak y)
C=[(m(6.85),'adam',.95,.86,.50,.47,.5),(m(9.2),'dusun',.6,1,.5,.5,.45),(m(13.0),'salata',.3,1,.52,.50,.5),(m(15.6),'sohbet',7.2,1,.30,.72,.5),(m(17.62),'saril',.2,.9,.36,.42,.5),(m(20.1),'cay',1.,1,.60,.58,.20),(m(25.62),'raf',0,1,0,0,0),(m(28.75),'adam',.25,1.05,.58,.47,.5),(m(30.85),'dusun',10.6,1,.5,.5,.42),(SON+.3,'yavas',1.75,.5,.48,.46,.5)]
B0=[0]+[c[0] for c in C]
def raflar(u):
    g=np.zeros((h,w,3),'u1');y=948;g[:y]=kes(al('salata',3.5+u),.5,.5,1.04+.012*u,w,y);d=m(22.2)-m(20.1)
    g[y+24:]=kes(al('sohbet',9.5+u),.52,.5,1.02,w,h-y-24) if u<d else kes(al('saril',2.3+u-d),.45,.45,1.02,w,h-y-24)
    a=yum(u/.45);g[y:y+24]=(238,240,236);g[y:y+5]=(255,255,255);g[y+17:y+24]=(196,202,196)   # cam raf
    s=(g[y+24:y+64].astype('f4')*np.linspace(.62,1,40)[:,None,None]).astype('u1');g[y+24:y+64]=s
    if a<1:c=int((1-a)*w);g[:y]=np.roll(g[:y],-c,1);g[:y,w-c:]=30;g[y+24:]=np.roll(g[y+24:],c,1);g[y+24:,:c]=30
    return g
def sahne(t):
    i=min(len(C)-1,int(np.searchsorted(B0[1:],t,'right')));e,ad,s,v,x0,x1,y=C[i];u=t-B0[i]
    if ad=='raf':return raflar(u)
    p=u/(e-B0[i])
    if ad=='yavas':q=(s+u*v)*24;a=int(q);g=al('adam',(a+.01)/24);b=al('adam',(a+1.01)/24);g=cv2.addWeighted(g,1-(q-a),b,q-a,0)   # yavas cekim: ara kare
    else:g=al(ad,s+u*v)
    return kes(g,x0+(x1-x0)*yum(p),y,(1.32 if ad=='cay' else 1.0)+.05*p)
# --- yazilar: sade, onemli kelime acik sari
Y=[([('Hey!',1.2,1)],2.6),([('Buzdolabı',2.85,1),('seninle',3.44,0),('konuşabilseydi,',3.8,0)],4.95),([('sana',4.96,0),('neler',5.34,0),('sorardı?',5.78,1)],6.85),([('Hoş',7.0,0),('geldin.',7.24,0)],7.85),([('Bugün',7.9,0),('neye',8.2,0),('açsın?',8.62,1)],9.2),([('Yemeğe',9.25,1),('mi?',9.76,0)],10.2),([('O',10.25,0),('zaman',10.46,0),('buyur.',10.82,0)],11.55),([('Güzelce',11.6,0),('ye.',12.34,0)],13.0),([('Belki',13.18,0),('de',14.3,0),('sohbete',14.5,1),('açsın.',14.86,0)],15.6),([('Belki',15.75,0),('sımsıkı',16.1,0),('bir',16.62,0),('sarılmaya.',16.74,1)],17.62),([('Belki',17.8,0),('birazcık',18.52,0),('sessizliğe.',19.02,1)],20.1),([('İkisi',20.3,0),('de',20.68,0),('gerçek',21.1,1),('açlık.',21.5,1)],22.3),([('Sadece',22.36,0),('birazcık',23.2,0),('rafları',24.1,1),('farklı.',24.48,1)],25.62),([('Bir',25.72,0),('dahaki',25.98,0),('sefere',26.26,0)],26.8),([('kapağı',26.82,0),('açınca',27.28,0),('kendine',27.9,1),('sor.',28.3,1)],28.75),([('Bugün',28.95,0),('neye',29.48,0),('açsın?',29.9,1)],30.85),([('Bu',30.9,0),('videoyu',31.06,0),('dolabı',31.54,0),('açıp',31.92,0)],32.33),([('uzun',32.36,1),('uzun',32.86,1),('bakan',33.16,0)],33.4),([('birine',33.42,0),('göndermeyi',33.9,1),('unutma.',34.5,0)],99)]
HAZ={}
def yazi(t):
    for i,(L,b) in enumerate(Y):
        if m(L[0][1])<=t<(m(b) if b<99 else SON):
            n=sum(m(q[1])<=t for q in L)
            if(i,n) not in HAZ:
                f=FT(80);S=[];sat=[];gen=0;bos=20
                for k,(s,_,v) in enumerate(L):
                    q=f.getlength(s)
                    if gen+q+(bos if sat else 0)>800:S.append((sat,gen));sat=[];gen=0
                    sat.append((s,v,k,gen+(bos if sat else 0)));gen=sat[-1][3]+q
                S.append((sat,gen));g=Image.new('RGBA',(w,260));l=Image.new('RGBA',(w,260));a,b_=ImageDraw.Draw(l),ImageDraw.Draw(g)
                for r,(sat,gen) in enumerate(S):
                    for s,v,k,x in sat:
                        if k<n:p=(540-gen/2+x,20+r*100);a.text((p[0],p[1]+5),s,font=f,fill=(0,0,0,235),stroke_width=5,stroke_fill=(0,0,0,200));b_.text(p,s,font=f,fill=(255,217,122,255) if v else (255,255,255,255))
                HAZ[i,n]=np.array(Image.alpha_composite(l.filter(ImageFilter.GaussianBlur(9)),g))
            return HAZ[i,n]
def bas(g,o,x,y,op=1):a=o[...,3:]/255.*op;H,B=o.shape[:2];r=g[y:y+H,x:x+B];r[:]=(r*(1-a)+o[...,2::-1]*a).astype('u1')
def etiket(b,p=(22,10)):
    f=FT(b);a,c=f.getlength('TrioFit'),f.getlength('24');g=Image.new('RGBA',(int(a+c+2*p[0]),int(b*1.2+2*p[1])));d=ImageDraw.Draw(g);d.rounded_rectangle((0,0,g.width-1,g.height-1),g.height//2,fill=(28,110,65,245));d.text((p[0],g.height/2),'TrioFit',font=f,fill='white',anchor='lm');d.text((p[0]+a,g.height/2),'24',font=f,fill=(255,210,31),anchor='lm');return np.array(g)
ET=etiket(42)
def gonder():
    g=Image.new('RGBA',(340,104));d=ImageDraw.Draw(g);d.rounded_rectangle((0,0,339,103),52,fill=(255,255,255,240));d.polygon([(34,48),(92,24),(72,82),(58,60)],fill=(28,110,65));d.line([(58,60),(92,24)],fill='white',width=4);d.text((116,52),'Gönder',font=FT(50),fill=(22,40,32),anchor='lm');return np.array(g)
GN=gonder()
def kart():
    g=Image.new('RGB',(w,h),(20,86,50));d=ImageDraw.Draw(g);f=FT(168);a,b=f.getlength('TrioFit'),f.getlength('24');x=540-(a+b)/2;d.text((x,860),'TrioFit',font=f,fill='white',anchor='lm');d.text((x+a,860),'24',font=f,fill=(255,210,31),anchor='lm');d.rounded_rectangle((430,980,650,988),4,fill=(255,210,31));d.text((540,1060),'Spor · Beslenme · Zihin',font=FT(56,'Medium'),fill=(222,238,228),anchor='mm');return np.array(g)[...,::-1].copy()
KR=kart();GR=np.ones((h,1,1),'f4');GR[1050:1700,0,0]=1-.34*np.sin(np.pi*np.arange(650)/650)
def kare(t):
    if t>=SON+.3:return KR.copy()
    g=(sahne(t)*GR).astype('u1');bas(g,ET,60,1500);o=yazi(t)
    if o is not None:bas(g,o,0,1190)
    q=yum((t-m(33.9))/.25)
    if q>0:bas(g,GN,370,int(1424+30*(1-q)),q)
    if t>SON:g=cv2.addWeighted(g,1-yum((t-SON)/.3),KR,yum((t-SON)/.3),0)
    return g
if ON:cv2.imwrite(W+'/on.jpg',np.hstack([cv2.resize(kare(t),(270,480),interpolation=cv2.INTER_AREA) for t in ON]))
else:
    ses();N=int(T*FPS);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-i',W+'/ses.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for i in range(N):P.stdin.write(kare(i/FPS).tobytes())
    P.stdin.close();P.wait();print('kare',N,round(T,2))

import subprocess, json, math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K=os.environ.get('PROJE','.')  # proje klasörü: scenes.json, words.json, g/, ses.wav
SRC=os.environ['KAYNAK']  # ham video yolu
OUT=sys.argv[1] if len(sys.argv)>1 else 'cikti.mp4'
ONLY=[float(x) for x in sys.argv[2:]]
FPS=30;W,H=1080,1920;TOT=float(os.environ.get('TOT','72.13'));N=round(TOT*FPS)
G="null"  # kaynak zaten renklendirildi (cut.py)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def pr(t,a,b): return cl((t-a)/(b-a))
def back(k): c=1.7; return 1+(c+1)*(k-1)**3+c*(k-1)**2
SC=json.load(open(K+'/scenes.json'))
def scene(t):
    for a,b,m,n in SC:
        if a<=t<b: return a,b,m,n
    return SC[-1]
# ---- words ----
WD=json.load(open(K+'/words.json'))
KEYI={1,8,19,21,23,28,33,38,40,43,50,54,57,61,66,67,68,70,72,84,88,91,97,102,105,110,112,115,119,125,128,132,135,138,141,142,144,151,154,155,159,161,162,164}
KEY={WD[i][0] for i in KEYI}
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',78)
cache={}
def wordimg(i,style):
    key=(i,style)
    if key in cache: return cache[key]
    s,e,w=WD[i]; w=w.strip('.,!?“”')
    hl=s in KEY
    bb=F.getbbox(w); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    pad=60; im=Image.new('RGBA',(tw+2*pad,th+2*pad))
    d=ImageDraw.Draw(im); x,y=pad-bb[0],pad-bb[1]
    if hl:
        d.rounded_rectangle((pad-22,pad-16,pad+tw+22,pad+th+20),12,fill=(200,22,31,255))
        d.text((x,y),w,font=F,fill='white')
    elif style=='light':
        d.text((x,y),w,font=F,fill=(17,17,17,255))
    else:
        if style=='face':
            sh=Image.new('RGBA',im.size); ImageDraw.Draw(sh).text((x,y+4),w,font=F,fill=(0,0,0,200))
            im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
        d.text((x,y),w,font=F,fill='white')
    cache[key]=im; return im
def curword(t):
    for i,(s,e,w) in enumerate(WD):
        nxt=WD[i+1][0] if i+1<len(WD) else e+.6
        if s<=t<min(nxt,e+.45): return i,s
    return None
# ---- card ----
CX,CY,CW,CH=80,1010,920,885
cm=Image.new('L',(CW,CH),0); ImageDraw.Draw(cm).rounded_rectangle((0,0,CW-1,CH-1),40,fill=255)
shadow=Image.new('RGBA',(CW+120,CH+120)); ImageDraw.Draw(shadow).rounded_rectangle((60,70,60+CW,70+CH),40,fill=(0,0,0,110)); shadow=shadow.filter(ImageFilter.GaussianBlur(22))
# ---- punch-ins (face mode) ----
PUNCH=[1.5]
def facezoom(t,a):
    z=1.14 if a>0 else 1.0   # kanca: başlığa yer kalsın
    for p in PUNCH:
        if a<=p<=t: z=1.10
    return z
def crop(fr,cx,cy,z,ow,oh,fy=.40):
    cw=1080/z; ch=cw*oh/ow
    l=cl(cx-cw/2,0,fr.width-cw); tp=cl(cy-ch*fy,0,fr.height-ch)
    return fr.resize((ow,oh),Image.BILINEAR,box=(l,tp,l+cw,tp+ch))
def gimg(i):
    for j in (i,i-1,i+1,i-2,i+2):
        f=f'{K}/g3/{j:05d}.jpg'
        if os.path.exists(f): return Image.open(f).convert('RGBA')
    raise FileNotFoundError(i)
# ---- kanca başlığı (ilk kareden itibaren, göğüs hizasında; yüzü kapatmaz) ----
HF=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',104)
def headline(L):
    im=Image.new('RGBA',(W,330)); d=ImageDraw.Draw(im)
    for w,y,bg,fg,fs in L:
        f=HF.font_variant(size=fs); bb=f.getbbox(w); tw=bb[2]-bb[0]; x=(W-tw)//2; h=f.getbbox('H')
        d.rounded_rectangle((x-28,y,x+tw+28,y+136),16,fill=bg); d.text((x-bb[0],y+68-(h[1]+h[3])/2),w,font=f,fill=fg)
    sh=Image.new('RGBA',im.size); sh.paste((0,0,0,150),(0,8),im.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(im); return sh
SARI,KIR,SIY=(255,210,31,255),(200,22,31,255),(17,17,17,255)
HL={'kanca':headline([('FİKRİNİ HEMEN',14,SIY,SARI,92),('ANLATMA',160,KIR,'white',108)]),'cevrem':headline([('ÇEVREM',14,SIY,SARI,108),('NE DER?',160,KIR,'white',108)])}
def frame(i,src):
    T=i/FPS; a,b,m,n=scene(T); intro=pr(T,a,a+.12)   # cut-in push
    if m=='split':
        can=gimg(i)
        zc=1.0+.06*(1-intro)
        card=crop(src,540,470,zc*1.05,CW,CH,fy=.40).convert('RGBA')
        card.putalpha(cm)
        can.alpha_composite(shadow,(CX-60,CY-60)); can.alpha_composite(card,(CX,CY))
        style='light'; cy=938
    elif m=='full':
        can=gimg(i)
        style='light'; cy=1465
    else:
        z=facezoom(T,a)*(1+.07*(1-intro))
        can=crop(src,540,500,z,W,H,fy=.38).convert('RGBA'); style='face'; cy=1505
    if n in HL: can.alpha_composite(HL[n],(0,1085))
    c=curword(T)
    if c and T<TOT-.05:
        wi,s=c; im=wordimg(wi,style); k=pr(T,s,s+.1); sc=.82+.18*back(k)
        im2=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
        can.alpha_composite(im2,(int(540-im2.width/2),int(cy-im2.height/2)))
    return can.convert('RGB')
I0=int(os.environ.get('I0','0')); I1=int(os.environ.get('I1',str(N))); FS=W*H*3
if ONLY:
    for t in ONLY:
        b=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(min(t,13.8)),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
        frame(round(t*FPS),Image.frombytes('RGB',(W,H),b)).save(f'{K}/pv_{t}.jpg',quality=88)
    sys.exit()
dec=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',f'{max(0,I0/FPS-.001):.4f}','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
 '-c:v','libx264','-threads','2','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
last=None
# Açılış: Ferhat ilk 0,3 sn kadraja giriyor; 0,4. sn'den yarı hızda başla, 0,8. sn'de ses ile eşitlen
ILK=[dec.stdout.read(FS) for _ in range(24)] if I0==0 else []
for i in range(I0,I1):
    buf=ILK[12+i//2] if I0==0 and i<24 else dec.stdout.read(FS)
    if len(buf)==FS: last=Image.frombytes('RGB',(W,H),buf)
    enc.stdin.write(frame(i,last).tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print('done',I0,I1)

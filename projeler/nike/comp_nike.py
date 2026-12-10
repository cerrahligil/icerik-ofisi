import subprocess, json, math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K=os.environ.get('PROJE','.')  # proje klasörü: scenes.json, words.json, g/, ses.wav
SRC=os.environ['KAYNAK']  # ham video yolu
OUT=sys.argv[1] if len(sys.argv)>1 else 'cikti.mp4'
ONLY=[float(x) for x in sys.argv[2:]]
FPS=30;W,H=1080,1920;TOT=float(os.environ.get('TOT','79.0'));N=round(TOT*FPS)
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
KEYW={'muhasebeci',"500'er",'bagajında','8.000','imkansızdı.','akşamları','35','maaşı','tekrar','acele','etmedi.','sabırla','akşam','PLAN'}
KEY={s for s,e,w in WD if w in KEYW}|{WD[24][0]}
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',78)
cache={}
def wordimg(i,style):
    key=(i,style)
    if key in cache: return cache[key]
    s,e,w=WD[i]; w=w.strip('.,!?')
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
CX,CY,CW,CH=80,960,920,935
cm=Image.new('L',(CW,CH),0); ImageDraw.Draw(cm).rounded_rectangle((0,0,CW-1,CH-1),40,fill=255)
shadow=Image.new('RGBA',(CW+120,CH+120)); ImageDraw.Draw(shadow).rounded_rectangle((60,70,60+CW,70+CH),40,fill=(0,0,0,110)); shadow=shadow.filter(ImageFilter.GaussianBlur(22))
# ---- punch-ins (face mode) ----
PUNCH=[6.547,11.81,19.493,33.52,39.8,47.207,54.247,61.257,66.547]
def facezoom(t,a):
    z=1.30
    for p in PUNCH:
        if a<=p<=t: z=1.48
    return z
def crop(fr,cx,cy,z,ow,oh,fy=.40):
    cw=1080/z; ch=cw*oh/ow
    l=cl(cx-cw/2,0,fr.width-cw); tp=cl(cy-ch*fy,0,fr.height-ch)
    return fr.resize((ow,oh),Image.BILINEAR,box=(l,tp,l+cw,tp+ch))
def gimg(i):
    for j in (i,i-1,i+1,i-2,i+2):
        f=f'{K}/g2/{j:05d}.jpg'
        if os.path.exists(f): return Image.open(f).convert('RGBA')
    raise FileNotFoundError(i)
def frame(i,src):
    T=i/FPS; a,b,m,n=scene(T); intro=pr(T,a,a+.12)   # cut-in push
    if m=='split':
        can=gimg(i)
        zc=1.0+.06*(1-intro)
        card=crop(src,540,460,zc*1.12,CW,CH,fy=.36).convert('RGBA')
        card.putalpha(cm)
        can.alpha_composite(shadow,(CX-60,CY-60)); can.alpha_composite(card,(CX,CY))
        style='face'; cy=1525
    elif m=='full':
        can=gimg(i)
        style='face' if n=='satis' else 'light'; cy=1420
    else:
        z=facezoom(T,a)*(1+.07*(1-intro))
        can=crop(src,540,460,z,W,H,fy=.36).convert('RGBA'); style='face'; cy=1330
    c=curword(T)
    if c and T<TOT-.05:
        wi,s=c; im=wordimg(wi,style); k=pr(T,s,s+.1); sc=.82+.18*back(k)
        im2=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
        can.alpha_composite(im2,(int(540-im2.width/2),int(cy-im2.height/2)))
    return can.convert('RGB')
dec=subprocess.Popen(['ffmpeg','-loglevel','error','-i',SRC,'-vf',G+',fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
FS=W*H*3
if ONLY:
    want={round(t*FPS):t for t in ONLY}; last=None
    for i in range(N):
        buf=dec.stdout.read(FS)
        if len(buf)==FS: last=Image.frombytes('RGB',(W,H),buf)
        if i in want: frame(i,last).save(f'{K}/pv_{want[i]}.jpg',quality=85)
        if i>=max(want): break
    dec.kill(); sys.exit()
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',os.environ.get('SES',K+'/mix.wav'),'-map','0:v','-map','1:a',
 '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-t',str(TOT)]+(['-af',f'afade=t=out:st={TOT-.3:.2f}:d=0.3'] if os.environ.get('FADE') else [])+[OUT],stdin=subprocess.PIPE)
last=None
for i in range(N):
    buf=dec.stdout.read(FS)
    if len(buf)==FS: last=Image.frombytes('RGB',(W,H),buf)
    enc.stdin.write(frame(i,last).tobytes())
    if i%300==0: print(i,flush=True)
enc.stdin.close(); enc.wait(); dec.kill(); print('done')

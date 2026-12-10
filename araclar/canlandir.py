"""Durağan sahne görselini TV için kusursuz döngü videosuna çevirir.
Kullanım: python3 canlandir.py girdi.jpg cikti_adi [sicaklik=amber|mavi]
- Yavaş nefes alan yakınlaşma (1.00 -> 1.035 -> 1.00, kosinüs: döngü kesintisiz)
- Lamba/en parlak bölgede hafif ışık titreşimi
- Işık huzmesinde süzülen toz zerreleri (periyodik, döngü kesintisiz)
- Hafif ön bulanıklık (TV'de moiré olmasın, alan derinliği hissi)
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageFilter
src, name = sys.argv[1], sys.argv[2]
W,H,FPS,T = 1920,1080,25,20; N=FPS*T
im = Image.open(src).convert('RGB')
r = max(W*1.06/im.width, H*1.06/im.height)
im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
im = im.filter(ImageFilter.GaussianBlur(1.2))
base = np.asarray(im).astype(np.float32)*0.88          # TV'de yüzden parlak olmasın
BH,BW = base.shape[:2]
L = base.mean(2); Ls = np.asarray(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
ly,lx = np.unravel_index(Ls.argmax(), Ls.shape)          # lamba merkezi
yy,xx = np.mgrid[0:BH,0:BW].astype(np.float32)
lampmask = np.exp(-(((xx-lx)**2+(yy-ly)**2)/(2*(0.16*BW)**2)))[...,None]
rng = np.random.default_rng(7); P=70
px = rng.uniform(lx-0.22*BW, lx+0.22*BW, P); py = rng.uniform(ly-0.25*BH, ly+0.35*BH, P)
ax = rng.uniform(8,30,P); ay = rng.uniform(10,40,P); ph = rng.uniform(0,2*np.pi,P); k = rng.integers(1,3,P)
sz = rng.uniform(1.2,3.0,P); al = rng.uniform(.25,.7,P)
def frame(i):
    t = 2*np.pi*i/N
    f = base*(1+0.035*lampmask*(0.6*np.sin(3*t)+0.4*np.sin(7*t+1)))
    # dust
    dust = np.zeros((BH,BW),np.float32)
    for j in range(P):
        cx = px[j]+ax[j]*np.sin(k[j]*t+ph[j]); cy = py[j]+ay[j]*np.cos(k[j]*t+ph[j]*1.3)
        x0,x1 = int(max(cx-8,0)),int(min(cx+9,BW)); y0,y1 = int(max(cy-8,0)),int(min(cy+9,BH))
        if x1<=x0 or y1<=y0: continue
        g = np.exp(-(((xx[y0:y1,x0:x1]-cx)**2+(yy[y0:y1,x0:x1]-cy)**2)/(2*sz[j]**2)))
        dust[y0:y1,x0:x1] += g*al[j]*(0.6+0.4*np.sin(k[j]*t*2+ph[j]))
    f = f + dust[...,None]*np.array([255,225,180],np.float32)*0.55*lampmask[...,0][...,None]*1.8
    s = 1.0+0.0175*(1-np.cos(t))                         # 1.00 -> 1.035 -> 1.00
    cw,ch = W*1.03/s, H*1.03/s
    cx,cy = BW/2, BH/2
    crop = Image.fromarray(np.clip(f,0,255).astype(np.uint8)).crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2)))
    return np.asarray(crop.resize((W,H),Image.BICUBIC))
out20 = f'/home/user/Cekim_Seti/{name}_20sn.mp4'
p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-vf','noise=alls=3:allf=t,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-crf','19','-maxrate','10M','-bufsize','20M',
   '-preset','slow','-movflags','+faststart','-an',out20],stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait()
subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','29','-i',out20,'-c','copy','-movflags','+faststart',out20.replace('_20sn','_10dk')],check=True)
print('lamba', lx, ly, 'ok', out20)

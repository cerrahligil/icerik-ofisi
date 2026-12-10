import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H=480,270; FPS=25; T=20; N=FPS*T
y,x=np.mgrid[0:H,0:W].astype(np.float32)
blobs=[ # (cx,cy,ax,ay,r,color,strength,phase,speed-multiple)
 (0.22,0.72,0.10,0.08,0.42,(224,34,43),0.24,0.0,1),
 (0.80,0.25,0.09,0.10,0.45,(164,59,255),0.25,1.7,1),
 (0.55,0.55,0.18,0.12,0.60,(70,20,110),0.16,3.1,1),
 (0.35,0.20,0.12,0.06,0.30,(140,40,170),0.10,4.4,2),
]
base=np.array([10,9,15],np.float32)
def frame(i):
    t=2*np.pi*i/N
    img=np.zeros((H,W,3),np.float32)+base
    for cx,cy,ax,ay,r,c,k,ph,m in blobs:
        px=(cx+ax*np.sin(m*t+ph))*W; py=(cy+ay*np.cos(m*t+ph*1.3))*H
        rr=r*W*(1+0.08*np.sin(m*t+ph*0.7))
        d=np.exp(-((x-px)**2+(y-py)**2)/(2*rr*rr))*k*(0.85+0.15*np.sin(m*t+ph))
        img+=d[...,None]*np.array(c,np.float32)
    v=np.exp(-(((x-W/2)/(W*0.75))**2+((y-H/2)/(H*0.75))**2)*0.6)  # vignette
    img*=v[...,None]
    return np.clip(img,0,255).astype(np.uint8)
def overlay(path,title):
    o=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(o)
    fb=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',40)
    d.text((1830,1010),'@ferhat.cerrahligil',font=fb,fill=(255,255,255,70),anchor='rs')
    if title:
        ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',52)
        fi=ImageFont.truetype('/home/user/icerik-ofisi/araclar/InstrumentSerif-Italic.ttf',72)
        d.text((90,1010),'İşini Bırakmadan',font=ft,fill=(255,255,255,60),anchor='ls')
        w=d.textlength('İşini Bırakmadan ',font=ft)
        d.text((90+w,1010),'Başla',font=fi,fill=(255,120,130,80),anchor='ls')
    o.save(path)
overlay('ov_sade.png',False); overlay('ov_seri.png',True)
for name,ov in [('TV_Dongu_Sade','ov_sade.png'),('TV_Dongu_Seri','ov_seri.png')]:
    out=f'/home/user/Cekim_Seti/{name}_20sn.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',ov,
      '-filter_complex','[0:v]scale=1920:1080:flags=bicubic,noise=alls=2:allf=t[b];[b][1:v]overlay=0:0,format=yuv420p',
      '-c:v','libx264','-profile:v','high','-level','4.0','-crf','20','-maxrate','8M','-bufsize','16M','-preset','slow','-r',str(FPS),'-movflags','+faststart','-an',out],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print('ok',out)

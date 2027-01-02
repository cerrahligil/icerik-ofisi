"""Bos telefon ekranina arama arayuzunu oturtur. python3 ekran_yerlestir.py <on.png> <kose.json> <cikti.png>"""
import sys,json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=lambda b,w='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',b);UW,UH=760,1700
a=np.linspace(0,1,UH)[:,None,None];im=Image.fromarray((np.array((255,252,247))*(1-a)+np.array((255,232,218))*a).repeat(UW,1).astype(np.uint8));d=ImageDraw.Draw(im)
d.ellipse((230,190,530,490),fill=(240,74,16));d.ellipse((330,235,430,335),fill='white');d.pieslice((290,350,470,530),180,360,fill='white')
d.text((380,590),'Arkadaşım',font=F(92),fill=(40,22,16),anchor='mm');d.text((380,790),'20:00',font=F(190,'Black'),fill=(240,74,16),anchor='mm');d.text((380,935),'ve hâlâ konuşuyor…',font=F(56,'SemiBold'),fill=(120,88,76),anchor='mm')
d.ellipse((255,1170,505,1420),fill=(226,44,40));e=Image.new('RGBA',(300,300));q=ImageDraw.Draw(e);q.arc((70,105,230,265),205,335,fill='white',width=36)
for x in(82,218):q.rounded_rectangle((x-26,138,x+26,190),12,fill='white')
im.paste(e,(230,1130),e);d.text((380,1500),'Kapat',font=F(62,'Bold'),fill=(40,22,16),anchor='mm')
o=cv2.imread(sys.argv[1],-1).astype(np.float32);h,w=o.shape[:2];K=np.float32(json.load(open(sys.argv[2])))*[w,h];H=cv2.getPerspectiveTransform(np.float32([[0,0],[UW,0],[UW,UH],[0,UH]]),np.float32(K))
mk=Image.new('L',(UW,UH));ImageDraw.Draw(mk).rounded_rectangle((0,0,UW-1,UH-1),66,fill=255);S=3;HS=np.diag([S,S,1.])@H
wr=lambda g:cv2.resize(cv2.warpPerspective(g,HS,(w*S,h*S),flags=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
m=wr(np.array(mk))[...,None]/255;u=wr(np.array(im)[...,::-1].copy());r=o[...,:3];o[...,:3]=r*(1-m)+m*(255-(255-u)*(255-r*.35)/255);o[...,3]=np.maximum(o[...,3],m[...,0]*255);cv2.imwrite(sys.argv[3],o.clip(0,255).astype(np.uint8))

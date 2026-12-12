import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=1080,1920
y,x=np.mgrid[0:H,0:W].astype(np.float32)
# duvar: soldan pencere ışığı (soğuk-beyaz), sağ alttan amber çubuk ışık yıkaması
base=np.zeros((H,W,3),np.float32)+np.array([70,66,62])
win=np.exp(-((x+200)/900)**2)[...,None]*np.array([95,98,105])
amb=np.exp(-(((x-900)/520)**2+((y-1500)/700)**2))[...,None]*np.array([150,80,20])
img=np.clip(base+win+amb,0,255)
im=Image.fromarray(img.astype(np.uint8)).convert('RGBA')
# siluet
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
d.ellipse((540-125,470,540+125,790),fill=255)            # baş
d.rounded_rectangle((540-55,740,540+55,880),30,fill=255) # boyun
d.rounded_rectangle((150,860,930,2100),260,fill=255)     # omuz/gövde
m=m.filter(ImageFilter.GaussianBlur(3))
sil=Image.new('RGBA',(W,H),(38,36,40,255))
# pencere tarafında kenar ışığı
rim=Image.new('L',(W,H),0); rim.paste(m,(0,0)); 
edge=Image.fromarray((np.clip(np.array(m,np.float32)-np.array(m.filter(ImageFilter.GaussianBlur(14)).transform((W,H),Image.AFFINE,(1,0,10,0,1,0)),np.float32),0,255)*1.6).clip(0,255).astype(np.uint8))
im.paste(sil,(0,0),m)
im.paste(Image.new('RGBA',(W,H),(205,200,190,255)),(0,0),edge.filter(ImageFilter.GaussianBlur(2)))
d=ImageDraw.Draw(im)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',54)
F2=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',36)
for t,f,yy,c in [('SEN BURADASIN',F,300,(255,255,255,235)),('(demo · gerçek çekimin gelecek)',F2,375,(220,215,205,200))]:
    w=d.textlength(t,font=f); d.text((540-w/2,yy),t,font=f,fill=c)
im.convert('RGB').save('standin.png')

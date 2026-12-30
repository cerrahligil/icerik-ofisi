"""Zihin 1 kapagi, fotografsiz. python3 kapak_zihin_01_stok.py <klip klasoru> <cikti.png>"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak'));from stok import *
g=kes(Klip(sys.argv[1])('agiz',1.75),.60,.45,1.0).astype('f4');y=np.arange(h)[:,None,None]/h;g*=1-.55*np.clip((y-.42)/.25,0,1);g[:]*=1-.25*np.clip((.12-y)/.12,0,1)
im=Image.fromarray(g.clip(0,255).astype('u1')[...,::-1]).convert('RGBA');gl=Image.new('RGBA',im.size);a=ImageDraw.Draw(gl);L=[('ACIKTIN MI,',150,1010,(255,217,122)),('yoksa elin',112,1165,(255,255,255)),('kendiliğinden mi gitti?',76,1285,(255,255,255))]
for t,b,Y,c in L:a.text((540,Y+6),t,font=FT(b),fill=(0,0,0,210),anchor='mm',stroke_width=4,stroke_fill=(0,0,0,160))
im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(12)));d=ImageDraw.Draw(im)
for t,b,Y,c in L:d.text((540,Y),t,font=FT(b),fill=c,anchor='mm')
e=Image.fromarray(etiket(58,(30,14)));im.alpha_composite(e,(540-e.width//2,1380));im.convert('RGB').save(sys.argv[2])

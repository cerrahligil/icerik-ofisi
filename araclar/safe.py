import sys
from PIL import Image, ImageDraw
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGBA'); o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o)
    for r in [(0,0,1080,200),(0,1590,1080,1920),(960,1170,1080,1590)]: d.rectangle(r,fill=(255,210,0,90))
    Image.alpha_composite(im,o).convert('RGB').save(f.replace('pv_','sz_'))

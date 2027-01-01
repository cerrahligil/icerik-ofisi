import sys
from rembg import remove,new_session
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB');im=im.resize((im.width*3,im.height*3),3);remove(im,session=new_session('u2net_human_seg')).save('av.png')

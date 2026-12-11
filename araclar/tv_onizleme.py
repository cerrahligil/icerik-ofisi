# Sahne görselini, Ferhat'ın dikey çekimindeki TV alanına yerleştirip önizleme üretir.
import sys, numpy as np, mediapipe as mp, subprocess
from PIL import Image, ImageFilter, ImageEnhance
S='/tmp/claude-0/-home-user/a8d2a959-30ac-5935-af63-593df2e90082/scratchpad'
scene, out = sys.argv[1], sys.argv[2]
subprocess.run(['ffmpeg','-v','error','-y','-ss','30','-i',f'{S}/nk/src.mp4','-frames:v','1',f'{S}/tvsim/frame.png'],check=True)
fr = Image.open(f'{S}/tvsim/frame.png').convert('RGB'); W,H = fr.size
y0,y1 = 270,960; th=y1-y0; tw=round(th*16/9)
sc = Image.open(scene).convert('RGB').resize((tw,th),Image.LANCZOS)
sc = sc.crop(((tw-W)//2,0,(tw-W)//2+W,th))
sc = sc.filter(ImageFilter.GaussianBlur(4)); sc = ImageEnhance.Contrast(sc).enhance(0.8); sc = ImageEnhance.Brightness(sc).enhance(0.85)
bg = fr.copy(); bg.paste(sc,(0,y0))
base = mp.tasks.BaseOptions(model_asset_path=f'{S}/models/selfie_multiclass.tflite')
seg = mp.tasks.vision.ImageSegmenter.create_from_options(mp.tasks.vision.ImageSegmenterOptions(base_options=base,output_category_mask=True))
m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.asarray(fr))).category_mask.numpy_view()
person = (np.squeeze(m)!=0).astype(np.uint8)*255
mask = Image.fromarray(person).filter(ImageFilter.GaussianBlur(2))
res = Image.composite(fr,bg,mask)
res.resize((540,960)).save(out,quality=90)

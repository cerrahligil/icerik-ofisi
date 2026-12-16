"""Tek kişilik acı dürüm videosunu (2:34) 60 sn'ye indirir. Yazı/efekt yok.
Kullanım: python3 kisalt_60sn.py <ham.mp4> <calisma> <cikti.mp4>"""
import os, sys, subprocess
HAM, CAL, OUT = sys.argv[1:4]; os.makedirs(CAL, exist_ok=True)
W, H, FPS = 1080, 1920, 30
VF = (f'hqdn3d=4:3:6:4.5,scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H},'
      'cas=0.55,eq=contrast=1.05:saturation=1.10:gamma=0.98')
# (başla, bitir, hız): giriş normal, orta kısım 1.5x atlamalı, final normal
S = [(0.0, 5.6, 1.0),
     (5.6, 12.6, 1.5), (21.0, 27.0, 1.5), (37.0, 43.0, 1.5), (53.5, 59.5, 1.5), (68.0, 74.0, 1.5),
     (84.0, 90.0, 1.5), (99.5, 105.5, 1.5), (108.0, 114.0, 1.5), (121.0, 127.0, 1.5), (131.0, 136.0, 1.5),
     (139.0, 153.8, 1.0)]
L = open(f'{CAL}/liste.txt', 'w'); top = 0
for i, (a, b, h) in enumerate(S):
    n = round((b - a) / h * FPS); d = n / FPS; top += d
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a + 0.2), '-i', HAM,
        '-vf', f'{VF},setpts=(PTS-STARTPTS)/{h},fps={FPS}',
        '-af', (f'atempo={h},' if h != 1 else '') + f'aresample=48000,afade=t=in:d=0.03,afade=t=out:st={d - 0.05:.3f}:d=0.05,apad,atrim=0:{d:.4f}',
        '-frames:v', str(n), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p',
        '-c:a', 'pcm_s16le', '-ac', '2', f'{CAL}/s{i}.mov'], check=True)
    L.write(f"file '{CAL}/s{i}.mov'\n")
L.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{CAL}/liste.txt',
    '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '192k',
    '-movflags', '+faststart', OUT], check=True)
print('tamam', OUT, round(top, 1), 'sn')

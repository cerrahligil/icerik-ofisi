# Dönerci hazırlık videosu: 4 ham klipten tek dikey kurgu (aslına uygun, sade).
# Kullanım: python3 kurgu.py <ham_klasoru> <calisma_klasoru> <cikti.mp4>
# ham klasöründe: 1_sac.mp4, 2_harc.mp4, 3_sos_usta.mp4, 4_kulah.mp4
import subprocess, sys, os
HAM, CAL, OUT = sys.argv[1:4]; os.makedirs(CAL, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
# (klip, başla, bitir, hız, yazı)
S = [
 ('4_kulah', 18.8, 21.2, 1.0, 'Bu dürüm\nböyle hazırlanıyor'),   # kanca: mayonez dokunuşu
 ('1_sac', 0.0, 3.6, 1.0, None),      # sacta lavaşa sos
 ('1_sac', 4.0, 5.6, 1.0, None),      # yakın: sos
 ('1_sac', 6.0, 11.6, 1.6, None),     # katlama, çevirme
 ('1_sac', 16.0, 17.6, 1.0, None),    # doku yakın
 ('1_sac', 20.0, 23.2, 1.6, None),    # kare kat
 ('2_harc', 4.0, 5.6, 1.0, None),     # acı ezme kâsesi
 ('2_harc', 7.0, 12.0, 1.6, None),    # ezmeyi sürme
 ('2_harc', 25.0, 29.4, 1.6, None),   # patates
 ('2_harc', 32.0, 36.4, 1.6, None),   # yeşillik
 ('2_harc', 38.0, 41.2, 1.0, None),   # mayonez
 ('2_harc', 45.0, 50.4, 1.6, None),   # döner
 ('2_harc', 56.6, 59.8, 1.0, None),   # sos, buhar
 ('3_sos_usta', 3.6, 7.0, 1.0, None), # kepçeyle sos
 ('4_kulah', 0.0, 5.0, 1.3, None),    # külaha sarma
 ('4_kulah', 9.0, 14.4, 1.6, None),   # üstüne baharat
 ('4_kulah', 17.6, 22.2, 1.0, None),  # mayonez
 ('4_kulah', 22.2, 25.6, 1.0, None),  # son hâli
 ('3_sos_usta', 7.8, 12.26, 1.0, None),  # usta, kapanış
]
liste = open(f'{CAL}/liste.txt', 'w')
for i, (k, a, b, h, yazi) in enumerate(S):
    d = b - a; od = d / h
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"eq=contrast=1.06:saturation=1.10:gamma=0.98,unsharp=5:5:0.6,setpts=PTS/{h},fps={FPS},setsar=1")
    if yazi:
        open(f'{CAL}/yazi{i}.txt', 'w').write(yazi)
        vf += (f",drawtext=fontfile={FONT}:textfile={CAL}/yazi{i}.txt:fontsize=88:fontcolor=white:borderw=8:line_spacing=12:text_align=center:bordercolor=black@0.85:"
               f"x=(w-text_w)/2:y=300:alpha='min(1,t/0.15)'")
    af = (f"atempo={h}," if h != 1 else "") + f"aresample=48000,afade=t=in:d=0.04,afade=t=out:st={od-0.06:.3f}:d=0.06"
    o = f'{CAL}/p{i:02d}.mkv'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', f'{d:.3f}', '-i', f'{HAM}/{k}.mp4',
                    '-vf', vf, '-af', af, '-t', f'{od:.3f}', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-threads', '2',
                    '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ac', '2', o], check=True)
    liste.write(f"file '{os.path.abspath(o)}'\n")
liste.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{CAL}/liste.txt', '-c:v', 'copy',
                '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
print('tamam', OUT, round(sum((b - a) / h for _, a, b, h, _ in S), 1), 'sn')

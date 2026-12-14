"""Acı dürüm VS kurgusu: yarışma formatı, kızaran yüz + kulaktan duman + tren düdüğü.
Kullanım: python3 vs_kurgu.py <ham_klasoru> <calisma> <sfx_klasoru> <landmarker.task> <cikti.mp4>
Ham klasörde: v1 (su, konuşma), v2 (su içme), v3/v4 (külah dürüm), v5 (dürüm hazırlığı), v6 (yarışma) .mp4
Çıktı: 1080x1920, 30 fps. Gren için hqdn3d, netlik için lanczos + cas."""
import os, sys, subprocess, json
import numpy as np, cv2

HAM, CAL, SFX, MODEL, OUT = sys.argv[1:6]
os.makedirs(CAL, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
GORUNTU = ('hqdn3d=4:3:6:4.5,scale={w}:{h}:flags=lanczos:force_original_aspect_ratio=increase,'
           'crop={w}:{h},cas=0.55,eq=contrast=1.05:saturation=1.10:gamma=0.98').format(w=W, h=H)

# (klip, başla, bitir, hız, efekt)  efekt: None ya da {'kirmizi': [(t, k)...], 'duman': (t0, t1)} (segment içi çıktı saniyesi)
S = [
    ('v6', 0.5, 3.1, 1.0, None),                      # "Evet, şampiyonları yarıştırıyoruz"
    ('VS', 0, 2.0, 1.0, None),                        # VS kartı
    ('v6', 3.8, 7.3, 1.0, None),                      # "Acı dürümü kim önce bitirirse özel dürümümüz var"
    # hazırlık (tekrarsız, her adım bir kez)
    ('v5', 6.0, 9.4, 1.6, None),                      # lavaşa sos
    ('v5', 12.6, 18.6, 2.0, None),                    # acı ezme
    ('v5', 33.0, 39.0, 2.0, None),                    # yeşillik
    ('v5', 51.0, 55.0, 1.6, None),                    # döner
    ('v5', 66.0, 72.0, 2.0, None),                    # mayonez
    ('v5', 88.5, 92.5, 1.6, None),                    # sacda
    ('v5', 140.0, 146.0, 2.0, None),                  # baharat
    # yarışma
    ('v6', 7.0, 8.4, 1.0, None),                      # "Başlayın" + zil
    ('v6', 8.4, 13.2, 1.6, None),                     # ikisi birden yiyor
    ('v6', 31.0, 33.6, 1.0, None),                    # sarı: büyük ısırık
    ('v6', 36.0, 40.4, 1.3, None),                    # lacivert yiyor
    ('v6', 52.6, 56.2, 1.0, None),                    # sarı yakın plan
    ('v6', 58.0, 62.4, 1.2, None),                    # lacivert ağzını siliyor
    ('v6', 83.3, 91.6, 1.0, {'kirmizi': [(0.0, 0.0), (1.2, 0.15), (4.7, 0.85)], 'duman': (4.5, 8.3)}),  # "Ağzım yandı... çok acı"
    ('v6', 95.4, 100.0, 1.0, {'kirmizi': [(0.0, 0.75), (2.5, 0.45), (4.6, 0.2)], 'duman': None}),        # arkaya yaslanıyor
    ('v6', 103.6, 114.4, 1.0, None),                  # ayran, "kaybetti", "başım dönüyor", ambulans
    ('v1', 0.6, 4.4, 1.0, None),                      # içeride: su şişesiyle konuşuyor
    ('v2', 0.6, 4.2, 0.75, {'kirmizi': [(0.0, 0.05), (2.6, 0.85)], 'duman': (2.3, 4.8)}),                 # su içiyor (ağır çekim)
    # kazanan ve ödül
    ('v6', 117.0, 123.6, 1.0, None),                  # lacivert: kazanan
    ('v4', 2.6, 13.2, 2.0, None),                     # özel külah dürüm hazırlanıyor
    ('v3', 11.0, 13.0, 1.0, None),                    # külah yakın
    ('v4', 14.4, 17.26, 1.0, None),                   # usta ödülü gösteriyor
]


def sh(cmd):
    subprocess.run(cmd, check=True)


def nkare(a, b, h):
    return int(round((b - a) / h * FPS))


def ses_parca(i, k, a, b, h, n):
    d = n / FPS
    af = f'atrim={a}:{b},asetpts=PTS-STARTPTS' + (f',atempo={h}' if h != 1 else '') + \
         f',aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.03)}:d=0.03,apad,atrim=0:{d}'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{HAM}/{k}.mp4', '-af', af, '-ac', '2', '-c:a', 'pcm_s16le', f'{CAL}/a{i}.wav'])


def vf_kaynak(a, h):
    return f'{GORUNTU},setpts=(PTS-STARTPTS)/{h},fps={FPS}'


def kodla_args(cikti):
    return ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), cikti]


# ---------------- VS kartı ----------------
def vs_karti(i, n):
    d = n / FPS
    ust = f'{CAL}/vs_ust.mp4'; alt = f'{CAL}/vs_alt.mp4'
    # sarı (üst) ve lacivert (alt): kurguda başka yerde görünmeyen birer dondurulmuş yakın plan
    for kaynak, cik, y in [(56.3, ust, 0.30), (40.5, alt, 0.14)]:
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', str(kaynak), '-i', f'{HAM}/v6.mp4', '-an', '-vf',
            f"select=eq(n\\,0),loop=loop={n}:size=1:start=0,setpts=N/{FPS}/TB,{GORUNTU},crop={W}:{H // 2}:0:{int(H * y)}",
            '-frames:v', str(n), *kodla_args(cik)])
    fc = (f'color=c=black:s={W}x{H}:r={FPS}:d={d}[bg];'
          f'[0]colorbalance=rm=.12:gm=.04:bm=-.1[u];[1]colorbalance=rm=-.08:bm=.14[l];'
          f"[bg][u]overlay=x='-{W}*max(0,1-t/0.28)':y=0[b1];"
          f"[b1][l]overlay=x='{W}*max(0,1-t/0.28)':y={H // 2}[b2];"
          f"[b2]drawbox=x=0:y={H // 2 - 14}:w={W}:h=28:color=white@1:t=fill:enable='gte(t,0.28)',"
          f"drawtext=fontfile={FONT}:text=VS:fontcolor=white:bordercolor=0xD41E1E:borderw=18:"
          f"fontsize='if(lt(t,0.42),520-190*(t-0.30)/0.12,330+8*sin(t*9))':enable='gte(t,0.30)':"
          f"x=(w-text_w)/2:y=(h-text_h)/2-12:shadowcolor=black@0.7:shadowx=8:shadowy=10,"
          f"drawbox=x=0:y=0:w={W}:h={H}:color=white@0.55:t=fill:enable='between(t,0.30,0.37)',"
          f"zoompan=z='1+0.03*on/{n}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS}[v]")
    sh(['ffmpeg', '-v', 'error', '-y', '-i', ust, '-i', alt, '-filter_complex', fc, '-map', '[v]',
        '-frames:v', str(n), *kodla_args(f'{CAL}/s{i}.mp4')])
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo', '-t', str(d),
        '-c:a', 'pcm_s16le', f'{CAL}/a{i}.wav'])


# ---------------- efekt: kızaran yüz + kulaktan duman ----------------
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176,
        149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]


def yuzleri_bul(kareler):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=MODEL), running_mode=vision.RunningMode.VIDEO, num_faces=2,
        min_face_detection_confidence=0.3, min_face_presence_confidence=0.3, min_tracking_confidence=0.3))
    sonuc = []
    for j, fr in enumerate(kareler):
        kucuk = cv2.resize(fr, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
        r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=kucuk), int(j * 1000 / FPS))
        if not r.face_landmarks:
            sonuc.append(None); continue
        en = max(r.face_landmarks, key=lambda p: abs(p[454].x - p[234].x))   # en büyük yüz
        sonuc.append(np.array([[en[q].x * W, en[q].y * H] for q in OVAL + [1]], np.float32))
    # boşlukları doldur (doğrusal), sonra titremeyi yumuşat
    idx = [j for j, s in enumerate(sonuc) if s is not None]
    if not idx:
        return None
    A = np.zeros((len(sonuc),) + sonuc[idx[0]].shape, np.float32)
    for j in range(len(sonuc)):
        if sonuc[j] is not None:
            A[j] = sonuc[j]; continue
        onc = [q for q in idx if q < j]; son = [q for q in idx if q > j]
        if onc and son:
            p, s = onc[-1], son[0]; w = (j - p) / (s - p); A[j] = sonuc[p] * (1 - w) + sonuc[s] * w
        else:
            A[j] = sonuc[onc[-1] if onc else son[0]]
    K = 5; pad = np.concatenate([A[:1].repeat(K // 2, 0), A, A[-1:].repeat(K // 2, 0)])
    return np.stack([pad[j:j + K].mean(0) for j in range(len(A))])


def anahtar(kf, t):
    ts = [x for x, _ in kf]; vs = [y for _, y in kf]
    v = float(np.interp(t, ts, vs))
    return v


rng = np.random.default_rng(3)


def bulut_dokulari():
    out = []
    yy, xx = np.mgrid[-64:64, -64:64].astype(np.float32) / 64
    for _ in range(6):
        a = np.zeros((128, 128), np.float32)
        for _ in range(7):
            cx, cy, r = rng.uniform(-.3, .3), rng.uniform(-.3, .3), rng.uniform(.4, .65)
            a = np.maximum(a, np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (r / 2) ** 2)))
        a *= np.clip(1 - np.sqrt(xx ** 2 + yy ** 2), 0, 1) ** 0.8
        a = cv2.GaussianBlur(a, (0, 0), 9); a /= a.max()
        golge = np.clip(0.88 + 0.12 * (-yy), 0.75, 1.0)               # üstü açık, altı hafif koyu
        out.append((a, golge))
    return out


DOKU = bulut_dokulari()


def efekt_uygula(kareler, ef, hiz):
    noktalar = yuzleri_bul(kareler)
    if noktalar is None:
        print('  uyarı: yüz bulunamadı, efekt atlandı'); return kareler
    parcaciklar = []
    dt = 1 / FPS
    for j, fr in enumerate(kareler):
        t = j / FPS
        oval, burun = noktalar[j][:-1], noktalar[j][-1]
        sol, sag = noktalar[j][OVAL.index(234)], noktalar[j][OVAL.index(454)]
        gen = max(40.0, float(np.linalg.norm(sag - sol)))
        img = fr.astype(np.float32)
        # 1) kızarma: yüz ovali içinde, yumuşak kenarlı
        k = anahtar(ef['kirmizi'], t)
        if ef.get('duman') and ef['duman'][0] <= t:
            k = min(1.0, k + 0.06 * np.sin(t * 14))                    # tepe noktasında nabız gibi
        if k > 0.01:
            m = np.zeros((H, W), np.float32)
            cv2.fillPoly(m, [oval.astype(np.int32)], 1.0)
            hsv = cv2.cvtColor(fr, cv2.COLOR_RGB2HSV)
            cilt = 1 - (((hsv[..., 1] < 40) & (hsv[..., 2] > 165)) | (hsv[..., 2] < 50)).astype(np.float32)
            m *= cv2.GaussianBlur(cilt, (0, 0), 3)                     # peçete, saç, göz akı boyanmaz
            ks = int(gen * 0.14) | 1
            m = cv2.GaussianBlur(m, (ks, ks), 0)[..., None] * k
            parlak = img.mean(2, keepdims=True)
            kirmizi = np.concatenate([np.minimum(255, parlak * 1.30 + 60), parlak * 0.50, parlak * 0.46], 2)
            kirmizi = img * 0.22 + kirmizi * 0.78
            img = img + (kirmizi - img) * m
        # 2) duman: kulaklardan dışarı ve yukarı, buharlı tren gibi puf puf
        if ef.get('duman'):
            t0, t1 = ef['duman']
            if t0 <= t <= t1:
                puf = 0.55 + 0.45 * max(0.0, np.sin(2 * np.pi * 3.2 * (t - t0)))
                for kulak in (sol, sag):
                    yon = np.array([np.sign(kulak[0] - burun[0]) or 1.0, -0.2]); yon = yon / np.linalg.norm(yon)   # çizgi film gibi yana fışkırır
                    cikis = kulak + yon * gen * 0.06
                    for _ in range(rng.poisson(4.5 * puf)):
                        v = (yon * rng.uniform(1.4, 2.4) + np.array([0, -0.35]) + rng.normal(0, .32, 2)) * gen * 0.95
                        parcaciklar.append(dict(p=cikis.copy() + rng.normal(0, gen * .02, 2), v=v, yas=0.0,
                                                omur=rng.uniform(1.1, 1.8), s0=gen * rng.uniform(.28, .40),
                                                s1=gen * rng.uniform(0.9, 1.3), d=rng.integers(len(DOKU))))
        yeni = []
        for q in parcaciklar:
            q['yas'] += dt
            if q['yas'] > q['omur']:
                continue
            q['v'] = q['v'] * 0.90 + np.array([0, -gen * 0.55]) * dt
            q['p'] = q['p'] + q['v'] * dt
            u = q['yas'] / q['omur']
            s = int(q['s0'] + (q['s1'] - q['s0']) * (1 - (1 - u) ** 2))
            al = 0.42 * min(1, q['yas'] / 0.10) * (1 - u) ** 1.4
            a, golge = DOKU[q['d']]
            a = cv2.resize(a, (s, s)); golge = cv2.resize(golge, (s, s))
            x0, y0 = int(q['p'][0] - s / 2), int(q['p'][1] - s / 2)
            xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + s), min(H, y0 + s)
            if xa < xb and ya < yb:
                aa = (a[ya - y0:yb - y0, xa - x0:xb - x0] * al)[..., None]
                renk = (236 * golge[ya - y0:yb - y0, xa - x0:xb - x0])[..., None]
                img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - aa) + renk * aa
            yeni.append(q)
        parcaciklar = yeni
        kareler[j] = np.clip(img, 0, 255).astype(np.uint8)
    return kareler


def efektli_segment(i, k, a, b, h, ef, n):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a + 0.2), '-i', f'{HAM}/{k}.mp4', '-an',
                        '-vf', vf_kaynak(a, h), '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       check=True, capture_output=True).stdout
    kareler = list(np.frombuffer(p, np.uint8).reshape(-1, H, W, 3).copy())
    while len(kareler) < n:
        kareler.append(kareler[-1].copy())
    kareler = efekt_uygula(kareler, ef, h)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', *kodla_args(f'{CAL}/s{i}.mp4')], stdin=subprocess.PIPE)
    for fr in kareler:
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()


# ---------------- ana akış ----------------
zaman, t = [], 0.0
for i, (k, a, b, h, ef) in enumerate(S):
    n = nkare(a, b, h)
    zaman.append(t); t += n / FPS
    if os.path.exists(f'{CAL}/s{i}.mp4') and os.path.exists(f'{CAL}/a{i}.wav') and not os.environ.get('YENIDEN'):
        continue
    print(f'segment {i}: {k} {a}-{b} x{h} {"EFEKT" if ef else ""}', flush=True)
    if k == 'VS':
        vs_karti(i, n); continue
    ses_parca(i, k, a, b, h, n)
    if ef:
        efektli_segment(i, k, a, b, h, ef, n)
    else:
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a + 0.2), '-i', f'{HAM}/{k}.mp4', '-an',
            '-vf', vf_kaynak(a, h), '-frames:v', str(n), *kodla_args(f'{CAL}/s{i}.mp4')])

with open(f'{CAL}/liste.txt', 'w') as f:
    for i in range(len(S)):
        f.write(f"file '{CAL}/s{i}.mp4'\n")
with open(f'{CAL}/aliste.txt', 'w') as f:
    for i in range(len(S)):
        f.write(f"file '{CAL}/a{i}.wav'\n")
sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{CAL}/liste.txt', '-c', 'copy', f'{CAL}/video.mp4'])
sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{CAL}/aliste.txt', '-c', 'copy', f'{CAL}/ses.wav'])

# efektler: (dosya, mutlak saniye, kazanç)
def seg_t(k, a, ic=0.0):
    j = next(j for j, s in enumerate(S) if s[0] == k and s[1] == a)
    return zaman[j] + ic


SFX_L = [('whoosh', seg_t('VS', 0) - 0.05, 0.7), ('boom', seg_t('VS', 0) + 0.28, 0.8),
         ('zil', seg_t('v6', 7.0, 0.95), 0.55),
         ('buhar', seg_t('v6', 83.3, 4.5), 0.5), ('tren_duduk', seg_t('v6', 83.3, 6.75), 0.75),
         ('buhar', seg_t('v2', 0.6, 2.3), 0.5), ('tren_duduk', seg_t('v2', 0.6, 2.5), 0.8)]
girdiler = ['-i', f'{CAL}/ses.wav'] + sum((['-i', f'{SFX}/{ad}.wav'] for ad, _, _ in SFX_L), [])
# giriş 0 video, 1 konuşma sesi, 2.. efektler
fc2 = [f'[{j + 2}]aresample=48000,volume={g},adelay={int(ts * 1000)}:all=1[e{j}]' for j, (ad, ts, g) in enumerate(SFX_L)]
fc2.append('[1:a]' + ''.join(f'[e{j}]' for j in range(len(SFX_L))) +
           f'amix=inputs={len(SFX_L) + 1}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[a]')
sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{CAL}/video.mp4', *girdiler, '-filter_complex', ';'.join(fc2),
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT])
json.dump({'zaman': zaman, 'sure': t}, open(f'{CAL}/zaman.json', 'w'))
print('tamam', OUT, round(t, 1), 'sn')

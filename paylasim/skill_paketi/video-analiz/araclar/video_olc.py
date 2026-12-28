"""Video analizi için ölçüm: teknik bilgi, kesimler, sessizlikler, ses seviyesi, kare sayfaları.
Kullanım: python3 -I araclar/video_olc.py <video> <bos_cikti_klasoru> [words.json]
Çıktı: olcum.json, ilk3sn.jpg, kareler_1.jpg..., ses.wav
Not: Kesim sayısı yaklaşıktır. Yakınlaşma ve hızlı hareket de sayılır; kare sayfasıyla doğrula.
"""
import sys, os, re, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

ESIK = 0.10          # 10 fps/270 px üzerinde; Gün 3 videosunda 16 gerçek geçişin 16'sını buldu
SUTUN, SATIR = 6, 5  # kare sayfası düzeni


def calistir(*a):
    return subprocess.run(a, capture_output=True, text=True, errors="replace")


def ff(*a):
    r = calistir("ffmpeg", "-hide_banner", "-nostdin", *a)
    if r.returncode:
        sys.exit("ffmpeg hatası: " + r.stderr[-600:])
    return r.stderr


def kare(video, t, hedef, en):
    ff("-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
       "-vf", f"scale={en}:-2", hedef)
    return Image.open(hedef).convert("RGB") if os.path.exists(hedef) else None


def sayfa(video, zamanlar, hedef, sutun, en, cikti):
    def al(t):
        gecici = os.path.join(cikti, f"_k_{t:.3f}.png")
        im = kare(video, t, gecici, en)
        if im:
            os.remove(gecici)
        return t, im
    with ThreadPoolExecutor(4) as havuz:
        kareler = [(t, im) for t, im in havuz.map(al, zamanlar) if im]
    if not kareler:
        return
    w, h = kareler[0][1].size
    satir = -(-len(kareler) // sutun)
    tuval = Image.new("RGB", (sutun * (w + 6), satir * (h + 30)), "white")
    d = ImageDraw.Draw(tuval)
    font = ImageFont.load_default(20)
    for i, (t, im) in enumerate(kareler):
        x, y = (i % sutun) * (w + 6), (i // sutun) * (h + 30)
        d.text((x + 4, y + 2), f"{t:.2f} sn", fill="black", font=font)
        tuval.paste(im, (x, y + 28))
    tuval.save(hedef, quality=88)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, cikti = os.path.abspath(sys.argv[1]), sys.argv[2]
    os.makedirs(cikti, exist_ok=True)
    p = json.loads(calistir("ffprobe", "-v", "error", "-show_format", "-show_streams",
                            "-of", "json", video).stdout or "{}")
    v = next((s for s in p.get("streams", []) if s["codec_type"] == "video"), None)
    if not v:
        sys.exit("Görüntü akışı bulunamadı")
    ses_var = any(s["codec_type"] == "audio" for s in p["streams"])
    sure = float(p["format"]["duration"])
    pay, payda = map(int, v["avg_frame_rate"].split("/"))
    fps = pay / payda if payda else 0
    o = {"sure_sn": round(sure, 2), "en": v["width"], "boy": v["height"], "fps": round(fps, 2),
         "bit_hizi_kbps": round(int(p["format"].get("bit_rate", 0)) / 1000), "ses_var": ses_var}

    log = ff("-i", video, "-an", "-vf", f"fps=10,scale=270:-2,select='gt(scene,{ESIK})',showinfo", "-f", "null", "-")
    kesim = []
    for t in map(float, re.findall(r"pts_time:([\d.]+)", log)):
        if not kesim or t - kesim[-1] > 0.3:   # aynı geçişin art arda kareleri tek sayılır
            kesim.append(round(t, 2))
    sinir = [0.0] + kesim + [sure]
    plan = [b - a for a, b in zip(sinir, sinir[1:])]
    o["kesimler_yaklasik"] = kesim
    o["kesim_dakikada"] = round(len(kesim) / sure * 60, 1)
    o["ortalama_plan_sn"] = round(sum(plan) / len(plan), 2)
    o["en_uzun_plan_sn"] = round(max(plan), 2)
    o["ilk_kesim_sn"] = kesim[0] if kesim else None

    if ses_var:
        log = ff("-i", video, "-vn", "-af", "silencedetect=n=-35dB:d=0.4,ebur128=peak=true",
                 "-f", "null", "-")
        ozet = log[log.rfind("Summary:"):]
        for ad, desen in (("ses_lufs", r"I:\s+(-?[\d.]+) LUFS"), ("tepe_dbfs", r"Peak:\s+(-?[\d.]+) dBFS")):
            m = re.search(desen, ozet)
            o[ad] = float(m.group(1)) if m else None
        bas = [round(float(x), 2) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
        son = [round(float(x), 2) for x in re.findall(r"silence_end: ([\d.]+)", log)]
        o["sessizlikler"] = [[a, son[i] if i < len(son) else round(sure, 2)] for i, a in enumerate(bas)]
        ff("-y", "-loglevel", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000",
           os.path.join(cikti, "ses.wav"))

    if len(sys.argv) > 3:
        k = json.load(open(sys.argv[3], encoding="utf-8"))
        if k:
            o["kelime"] = len(k)
            o["ilk_kelime_sn"] = k[0][0]
            o["kelime_saniyede"] = round(len(k) / max(0.1, k[-1][1] - k[0][0]), 2)
            o["ilk_2sn_sozleri"] = " ".join(x[2] for x in k if x[0] < 2)
            o["ilk_5sn_sozleri"] = " ".join(x[2] for x in k if x[0] < 5)

    son_t = max(0.0, sure - 0.15)
    ilk = [t / 4 for t in range(13) if t / 4 <= son_t]
    sayfa(video, ilk, os.path.join(cikti, "ilk3sn.jpg"), 7, 270, cikti)
    adim = 1.0 if sure <= 90 else sure / 90
    zaman, t = [], 0.0
    while t <= son_t:
        zaman.append(t)
        t += adim
    if son_t - zaman[-1] > 0.2:
        zaman.append(son_t)
    boy = SUTUN * SATIR
    for i in range(0, len(zaman), boy):
        sayfa(video, zaman[i:i + boy], os.path.join(cikti, f"kareler_{i // boy + 1}.jpg"), SUTUN, 270, cikti)
    json.dump(o, open(os.path.join(cikti, "olcum.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(o, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

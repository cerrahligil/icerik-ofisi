"""Uğultu temizleme (standart).
Kullanım: python3 hum_temizle.py ham_video.mp4 temiz_ses.wav
1) Videodan 48 kHz mono ses çıkarır.
2) En sessiz 50 ms parçalardan (alt %6, komşuları da sessiz) gürültü profili çıkarır.
3) noisereduce (stationary) ile temizler.
4) highpass 80 Hz + hafif parlaklık EQ + loudnorm -15 LUFS.
Sonuç: Kaplumbağa videosunda gürültü tabanı -42 dB -> -57.9 dB.
"""
import sys, wave, subprocess, tempfile, os
import numpy as np, noisereduce as nr
src, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp()
raw, mid = os.path.join(tmp, 'raw.wav'), os.path.join(tmp, 'nr.wav')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-vn','-ac','1','-ar','48000','-c:a','pcm_s16le',raw], check=True)
w = wave.open(raw); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
n = int(.05*sr); fr = x[:len(x)//n*n].reshape(-1, n)
db = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
thr = np.percentile(db, 6)
idx = [i for i in np.where(db <= thr)[0] if 0 < i < len(db)-1 and db[i-1] < thr+4 and db[i+1] < thr+4]
print(f'gürültü tabanı ~{thr:.1f} dB, profil parçası: {len(idx)}')
noise = np.concatenate([fr[i] for i in idx])
y = nr.reduce_noise(y=x, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.92, n_fft=4096,
                    freq_mask_smooth_hz=150, time_mask_smooth_ms=50, n_std_thresh_stationary=1.5)
o = (np.clip(y, -1, 1)*32767).astype(np.int16)
w = wave.open(mid, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(o.tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mid,'-af',
  'highpass=f=80,equalizer=f=4500:t=q:w=1:g=2.5,equalizer=f=9000:t=q:w=1:g=1.5,loudnorm=I=-15:TP=-1.5:LRA=11',
  '-ar','48000',out], check=True)
print('yazıldı:', out)

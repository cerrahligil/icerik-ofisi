"""Kelime zamanlı Türkçe transkript -> words.json ([başla, bitir, kelime] listesi).
Kullanım: python3 transkript.py temiz_ses.wav words.json [dil]   (dil: tr varsayılan, en, auto = kendisi bulur)
Not: Whisper bazen kelimeleri yanlış yazar; words.json'u senaryo metniyle karşılaştırıp düzelt.
"""
import sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
def yukle(path):
    # PyAV sürüm uyumsuzluklarına karşı sesi ffmpeg ile 16 kHz mono float32 olarak oku
    raw = subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32)/32768
DIL = sys.argv[3] if len(sys.argv) > 3 else "tr"
DIL = None if DIL == "auto" else DIL
m = WhisperModel("medium", device="cpu", compute_type="int8")
segs, info = m.transcribe(yukle(sys.argv[1]), language=DIL, word_timestamps=True, vad_filter=False, beam_size=5)
words = []
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
    words += [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in s.words]
json.dump(words, open(sys.argv[2], 'w'), ensure_ascii=False)

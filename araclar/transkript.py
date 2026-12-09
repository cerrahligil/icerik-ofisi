"""Kelime zamanlı Türkçe transkript -> words.json ([başla, bitir, kelime] listesi).
Kullanım: python3 transkript.py temiz_ses.wav words.json
Not: Whisper bazen kelimeleri yanlış yazar; words.json'u senaryo metniyle karşılaştırıp düzelt.
"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
segs, info = m.transcribe(sys.argv[1], language="tr", word_timestamps=True, vad_filter=False, beam_size=5)
words = []
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
    words += [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in s.words]
json.dump(words, open(sys.argv[2], 'w'), ensure_ascii=False)

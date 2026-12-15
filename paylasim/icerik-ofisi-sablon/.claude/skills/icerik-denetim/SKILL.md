---
name: icerik-denetim
description: Yayından önce videoyu, kapağı ve metinleri uyum ve kalite açısından denetler. Her teslimden önce son adım.
---
# Denetim kontrol listesi (✅/❌; ❌ olanları düzelt)
## Uyum
- [ ] Kazanç/sağlık vaadi yok. Bilgiler kaynaklı ve doğru.
- [ ] Logo, uydurma belge, telifli müzik yok. Fotoğraflar lisanslı ve kaynaklı.
- [ ] CLAUDE.md'deki kişisel kurallara uyuyor (zorunlu ibare vb.).
## Teknik
- [ ] **Mix ses süresi = video süresi; son 5 sn'de ses var** (ölç: volumedetect).
- [ ] Kameraya bakılan bölümlerde göz kayması örtülmüş (gaze/away + kareleri gözle kontrol).
- [ ] Altyazı yüzün üstünde değil; güvenli alanlar korunmuş (`araclar/safe.py`, en az 5 kare).
- [ ] Ses temiz, -15 LUFS. Altyazı senaryoyla eşleşiyor, Türkçe karakterler doğru.
- [ ] YouTube sürümünde CTA yok, son kesik değil. 1080x1920, 30 fps, H.264 + AAC.
- [ ] Video baştan sona bir kez izlendi.
Sonuç tek satır: "Denetim: N/N ✅". Bir şey kontrol edilmediyse "kontrol edilmedi" yaz, ✅ verme.

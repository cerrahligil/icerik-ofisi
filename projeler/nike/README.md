# Nike Hikâyesi (Gün 1) · kurgu projesi (v2)

Ham video, ses ve kareler repoda yok. Buradakiler yeniden üretmek için gereken ayarlar.

## v2'de değişenler (Ferhat'ın geri bildirimi)
- **Metne bakılan anlar gizlendi.** `gaze.py` (MediaPipe yüz yönü + göz bakışı) her 0,1 sn'yi puanlar,
  `away2.py` kurguda kalan bakışları listeler. Sessizliğe denk gelenler kesilir, konuşurken olanlar
  tam ekran slaytla (`full` modu) örtülür.
- **Duraksamalar kısaldı.** 0,26 sn üstü sessizlik 0,18 sn'ye iner (`edl2.py`, MAXGAP).
- **Vurgu efektleri güçlendi.** Yakınlaşmalarda doygun "boom" (telefon hoparlöründe de duyulur),
  sesin ~4-5 dB altında.

## Sıra
1. `edl2.py` → `edl.json` (en iyi çekimler, sıkı duraksamalar).
2. `cut.py` (v1 ile aynı) → `cut.mp4`, `cut.wav`: gren temizliği, renk notu, TV oynatıcı çubuğu yaması.
3. `gaze.py` → `gaze.json`; `away2.py` → örtülecek aralıklar.
4. `rebuild.py`: v1 altyazı/sahne zamanlarını yeni kesime taşır (`remap.py`), örtüleri ekler → `scenes.json`, `tasks.json`.
5. `node gshot2.js tasks.json` → slayt kareleri (`g2/`).
6. `sfx_nike2.py` → `sfx.wav`; ses + efekt ≈ -14,5 LUFS.
7. `comp_nike.py` (IG: TOT=79.0 · YT: TOT=75.7 FADE=1).

Renk notu: `hqdn3d=2.5:2:5:5,unsharp=5:5:0.35:5:5:0,eq=contrast=1.07:saturation=1.12,vibrance=intensity=0.25,curves=all='0/0 0.06/0.035 0.5/0.5 0.94/0.97 1/1'`

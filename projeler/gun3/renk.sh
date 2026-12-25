# Gün 3 renk: yeşilimsi cildi düzelt, yüzü aç, kırmızı fonu yatıştır -> hald.png
ffmpeg -loglevel error -y -f lavfi -i haldclutsrc=8 -vf "colorbalance=rs=0.015:gs=-0.015:rm=0.07:gm=-0.055:bm=-0.015:rh=0.03:gh=-0.025,eq=contrast=1.06:saturation=1.06:gamma=1.13,selectivecolor=reds=0.15 0 0 0.12:yellows=0 0.06 0 0" -frames:v 1 hald.png

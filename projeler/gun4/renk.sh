# Gün 4 renk: pazar sabahı; hafif sıcak, aydınlık; sarı kıyafeti yatıştır -> hald.png
ffmpeg -loglevel error -y -f lavfi -i haldclutsrc=8 -vf "colorbalance=rs=0.01:rm=0.025:bm=-0.03:rh=0.02:bh=-0.03,eq=contrast=1.05:saturation=1.0:gamma=1.10,selectivecolor=yellows=0 0.05 -0.18 0.04" -frames:v 1 hald.png

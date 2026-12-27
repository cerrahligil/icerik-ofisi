#!/bin/bash
# cut.wav + sfx.wav -> mix.wav (-15,6 LUFS, tepe -1,5 dBTP altı)
ffmpeg -v error -y -i cut.wav -i sfx.wav -filter_complex "[0]highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=1[v];[v]loudnorm=I=-15.6:TP=-3:LRA=9,aresample=48000[vn];[1]volume=0.8[s];[vn][s]amix=inputs=2:normalize=0,alimiter=limit=0.8:level=0,atrim=0:72.1333[o]" -map "[o]" -ac 2 -ar 48000 mix.wav

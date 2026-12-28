"""Takılma ve tekrarları görünür yapar: sesi duraklamalardan böler, her parçayı ayrı yazar.
Kullanım: python3 tekrar_bul.py temiz_ses.wav [dil=tr] [model=medium]"""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
src=sys.argv[1]; dil=sys.argv[2] if len(sys.argv)>2 else 'tr'; ad=sys.argv[3] if len(sys.argv)>3 else 'medium'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
n=len(x)//160; db=20*np.log10(np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))+1e-9)
SP=db>max(-50,np.percentile(db,90)-26); P=[]; i=0
while i<n:
    if not SP[i]: i+=1; continue
    j=i
    while j<n and SP[j:j+13].any(): j+=1
    if j-i>8: P.append((i/100,j/100))
    i=j
m=WhisperModel(ad,device='cpu',compute_type='int8')
for a,b in P:
    y=np.concatenate([np.zeros(4000,np.float32),x[int(max(0,a-.05)*16000):int((b+.05)*16000)],np.zeros(6000,np.float32)])
    g,_=m.transcribe(y,language=dil,beam_size=1,temperature=0,condition_on_previous_text=False,without_timestamps=True,max_new_tokens=60)
    print(f'{a:7.2f}-{b:7.2f}',''.join(s.text for s in g),flush=True)

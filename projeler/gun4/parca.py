import sys,numpy as np,subprocess,json
from faster_whisper import WhisperModel
k=int(sys.argv[1]); m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','ses_temiz.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
db=np.load('db.npy');SP=db>-42;r=[];i=0
while i<8570:
    if SP[i]:
        j=i
        while j<8570 and SP[j:j+13].any(): j+=1
        if j-i>8: r.append((i/100,j/100))
        i=j
    else:i+=1
for a,b in r[k::2]:
    y=np.concatenate([np.zeros(4000,np.float32),x[int((a-.05)*16000) if a>.05 else 0:int((b+.05)*16000)],np.zeros(6000,np.float32)])
    g,_=m.transcribe(y,language='tr',beam_size=1,temperature=0,condition_on_previous_text=False,without_timestamps=True,max_new_tokens=30)
    print(f'{a:6.2f}-{b:6.2f}',''.join(s.text for s in g),flush=True)

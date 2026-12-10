import json, subprocess, numpy as np, wave, os
E=json.load(open('edl.json'))
PATCH="split[m][s];[s]crop=130:20:950:880,scale=130:82,gblur=sigma=6,format=rgba[p0];movie=mask.png,format=gray[mk];[p0][mk]alphamerge[p];[m][p]overlay=950:880"
GR="hqdn3d=2.5:2:5:5,unsharp=5:5:0.35:5:5:0,eq=contrast=1.07:saturation=1.12,vibrance=intensity=0.25,curves=all='0/0 0.06/0.035 0.5/0.5 0.94/0.97 1/1'"
os.makedirs('pc',exist_ok=True); L=open('pc/list.txt','w')
for i,e in enumerate(E):
    n=round((e['b']-e['a'])*30)
    f=f'pc/{i:02d}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f"{e['a']:.4f}",'-i','src.mp4','-an','-filter_complex',f"[0:v]{PATCH},{GR},format=yuv420p",'-frames:v',str(n),'-r','30','-c:v','libx264','-preset','fast','-crf','12',f],check=True)
    L.write(f"file '{i:02d}.mp4'\n")
L.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','pc/list.txt','-c','copy','cut.mp4'],check=True)
# audio
r=subprocess.run(['ffmpeg','-loglevel','error','-i','ses.wav','-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
x=np.frombuffer(r,np.int16).astype(np.float32)
out=[]; fd=int(.006*48000)
for e in E:
    n=round((e['b']-e['a'])*30)*1600
    a=int(round(e['a']*48000)); y=x[a:a+n].copy()
    y[:fd]*=np.linspace(0,1,fd); y[-fd:]*=np.linspace(1,0,fd); out.append(y)
o=np.concatenate(out).astype(np.int16)
w=wave.open('cut.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(o.tobytes());w.close()
print('audio s',len(o)/48000)

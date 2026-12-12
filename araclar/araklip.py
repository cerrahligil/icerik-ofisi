# Ara-klip kurgusu: ana videoya PD/CC komik kesitleri bindirir (cutaway), ana sesi kısar, SFX ve klip sesi ekler, -15 LUFS.
# Kullanım: CALISMA=calisma/ python3 araclar/araklip.py projeler/<video>/ayar.json cikti.mp4
# ayar.json: araklip[] = basla/bitir (ana video sn), klip (dl/<klip>.mp4), kaynak_bas, yazi, punto, mod='sigdir' (bulanık zemin), fz, ses (klip sesi kazancı)
import json,subprocess,sys,os
A=json.load(open(sys.argv[1])); OUT=sys.argv[2]; W,H,FPS=1080,1920,30
D=os.environ.get('CALISMA','./')  # dl/ (klipler), sfx/, seg/ bu klasörde; os.makedirs(D+'seg',exist_ok=True)
FONT='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf' if os.path.exists('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf') else '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def run(c): subprocess.run(c,check=True)
segs=[]
for i,x in enumerate(A['araklip']):
    tf=D+f'seg/t{i}.txt'; open(tf,'w').write(x['yazi'])
    d=x['bitir']-x['basla']; z=x.get('zoom',1.0)
    pre=(f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.15[bg];[b]scale={W}*{x.get('fz',1.25)}:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2+120," if x.get('mod')=='sigdir' else
         f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},")
    vf=(pre+
        f"scale=w='trunc({W}*({z}+0.06*t/{d})/2)*2':h=-2:eval=frame,crop={W}:{H},"   # yavaş yakınlaşma
        + (x.get('ek','')) +
        f"drawtext=fontfile={FONT}:textfile={tf}:fontsize={x.get('punto',78)}:fontcolor=white:borderw=8:bordercolor=black:"
        f"line_spacing=14:x=(w-text_w)/2:y=290:text_align=center,fps={FPS},format=yuv420p")
    o=D+f'seg/s{i}.mp4'
    run(['ffmpeg','-v','error','-y','-ss',str(x['kaynak_bas']),'-t',f'{d:.3f}','-i',D+'dl/'+x['klip']+'.mp4','-filter_complex',vf,'-an','-c:v','libx264','-crf','16','-preset','fast',o])
    segs.append((o,x))
cmd=['ffmpeg','-v','error','-y','-i',A['ana']]
for o,_ in segs: cmd+=['-i',o]
sfx=[(D+f"sfx/{s['ad']}.wav",s['t'],s.get('g',1.0)) for s in A['sfx']]
for i,(o,x) in enumerate(segs):
    if x.get('ses'):
        w=D+f'seg/a{i}.wav'; run(['ffmpeg','-v','error','-y','-ss',str(x['kaynak_bas']),'-t',str(x['bitir']-x['basla']),'-i',D+'dl/'+x['klip']+'.mp4','-ac','1','-ar','48000','-af','afade=t=out:st=%.2f:d=0.25'%(x['bitir']-x['basla']-0.25),w])
        sfx.append((w,x['basla'],x['ses']))
for n,_,_ in sfx: cmd+=['-i',n]
fc=[f"[0:v]scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1[v0]"]; last='v0'
for i,(o,x) in enumerate(segs):
    fc.append(f"[{i+1}:v]setpts=PTS-STARTPTS+{x['basla']}/TB[o{i}]")
    fc.append(f"[{last}][o{i}]overlay=eof_action=pass:enable='between(t,{x['basla']},{x['bitir']})'[v{i+1}]"); last=f'v{i+1}'
duck='*'.join([f"(1-0.6*between(t,{x['basla']},{x['bitir']}))" for _,x in segs])
fc.append(f"[0:a]aresample=48000,volume='{duck}':eval=frame[a0]")
mix=['[a0]']
for j,(n,t,g) in enumerate(sfx):
    k=1+len(segs)+j; ms=int(t*1000)
    fc.append(f"[{k}:a]aresample=48000,volume={g},adelay={ms}:all=1[s{j}]"); mix.append(f'[s{j}]')
fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=11[aout]")
cmd+=['-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','[aout]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT]
run(cmd); print('tamam',OUT)

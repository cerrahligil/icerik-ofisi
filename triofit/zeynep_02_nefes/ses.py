"""Zihin 2, nefes: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(.55,7.45,.45),(8.22,28.95,1.7),(29.62,33.9,.45),(34.35,35.25,.5),(35.92,37.85,0)]; KAP=2.4; TAIL=.55+KAP; ON=.3
SON=KEEP[-1][1]
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b: return o+max(0,s-a)
        o+=b-a+e
    return o
def oku(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-af','highpass=f=75,afftdn=nr=8:nf=-60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
x=oku(A); v=[np.zeros(int(ON*SR),np.float32)]
for a,b,e in KEEP:
    s=x[int(a*SR):int(b*SR)].copy(); f=int(.02*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); v.append(np.concatenate([s,np.zeros(int(e*SR),np.float32)]))
v=np.concatenate(v+[np.zeros(int(TAIL*SR),np.float32)]); N=len(v); T=N/SR
env=[float(np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(T*30))]; mx=max(env); env=[round(min(1,e/mx*1.4),3) for e in env]
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak'));from fon import fon
rng=np.random.default_rng(4);fx=np.zeros(N+SR*2);mus=fon(T,SR,56,11)[:N];mus=np.pad(mus,(0,N-len(mus)))
def put(b,s,t,g):i=int(t*SR);s=s[:max(0,len(b)-i)];b[i:i+len(s)]+=s*g
def whoosh(L=.4):n=int(L*SR);s=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same');return s*np.sin(np.linspace(0,np.pi,n))**2
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(15)/15,'same'));mus*=.040*(1-.38*np.clip(e*2,0,1))   # konusurken biraz kisilir
def can(f,L=1.6):t=np.arange(int(L*SR))/SR;return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5))*np.exp(-t*3)*np.minimum(1,t/.01)
for q,f in zip((12.7,13.57,14.64,15.59),(440,494,554,659)):put(fx,can(f),m(q),.022)   # nefes al: yukselen
for q,f in zip((20.1,21.16,22.33,23.42,24.54),(659,554,494,440,330)):put(fx,can(f),m(q),.022)   # nefes ver: inen
for q in(4.0,8.1,12.2,16.6,25.9,29.6,32.95,35.85):put(fx,whoosh(),max(0,m(q)-.2),.035)
put(fx,can(880,.6),m(34.9),.05);put(fx,whoosh(.5),T-KAP-.2,.04)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'kap':KAP,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

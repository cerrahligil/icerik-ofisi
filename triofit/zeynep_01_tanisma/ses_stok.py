"""Stok surum sesi (v3): boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(.77,1.14,.22),(1.64,2.52,.22),(2.84,4.60,.35),(5.64,6.89,.2),(7.18,8.25,.3),(8.78,9.65,.4),(10.61,11.59,.15),(11.82,14.22,.35),(14.98,15.90,.22),(16.28,18.30,.4),(18.99,19.72,.18),(19.95,21.89,.4),(23.08,23.98,.22),(24.29,25.80,.3),(26.23,27.68,.18),(27.89,31.30,.4),(31.98,34.65,.25),(35.09,36.21,.35),(36.95,39.11,.2),(39.37,40.90,.4),(41.88,42.62,.25),(42.98,45.95,0)]; KAP=2.4; TAIL=.55+KAP; ON=.3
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
rng=np.random.default_rng(4);fx=np.zeros(N+SR*2);mus=fon(T,SR)[:N];mus=np.pad(mus,(0,N-len(mus)))
def put(b,s,t,g):i=int(t*SR);s=s[:max(0,len(b)-i)];b[i:i+len(s)]+=s*g
def whoosh(L=.4):n=int(L*SR);s=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same');return s*np.sin(np.linspace(0,np.pi,n))**2
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(15)/15,'same'));mus*=.040*(1-.38*np.clip(e*2,0,1))   # konusurken biraz kisilir
q=m(.77);mus[:N]*=1-.8*np.clip(np.minimum((np.arange(N)/SR-q)/.05,(m(2.7)-np.arange(N)/SR)/.35),0,1)   # "Dur": muzik de durur
t_=np.arange(int(.3*SR))/SR;put(fx,np.sin(2*np.pi*(58+60*np.exp(-t_*28))*t_)*np.exp(-t_*14),m(.77),.12)
for q in(5.64,11.82,14.98,18.99,26.23,31.98,33.32,36.95,39.37,41.88,42.98):put(fx,whoosh(),max(0,m(q)-.2),.05)
t_=np.arange(int(.08*SR))/SR;put(fx,np.sin(2*np.pi*np.cumsum(600+9000*t_)/SR)*np.exp(-t_*45)*np.minimum(1,t_/.003),m(42.35),.16);put(fx,whoosh(.5),T-KAP-.2,.05)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'kap':KAP,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

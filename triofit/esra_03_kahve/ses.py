"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.55,4.6,0),(5.1,10.35,0),(11.2,14.0,0),(14.1,18.2,0),(18.45,21.5,0),(22.2,23.35,3.5),(23.8,24.85,0),(25.3,26.4,2.6),(27.25,28.85,0),(29.15,32.65,0),(33.2,35.65,0),(36.2,39.85,0)]; TAIL=.6
if os.environ.get('KISA'):  # Ferhat: hareket olmayan konusmalar cikar ("Peki o sirada..." ve "Iste kahven hazir" sonrasi)
    KEEP=[(1.55,4.6,0),(5.1,6.68,0)]+KEEP[2:]
    if os.environ['KISA']=='1': KEEP=KEEP[:-2]; TAIL=.2  # KISA=2: kapanis cumleleri kalir
SON=KEEP[-1][1]
def m(s):
    o=0
    for a,b,e in KEEP:
        if s<=b: return o+max(0,s-a)
        o+=b-a+e
    return o
def oku(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-af','highpass=f=75,afftdn=nr=8:nf=-60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
x=oku(A); v=[]
for a,b,e in KEEP:
    s=x[int(a*SR):int(b*SR)].copy(); f=int(.02*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); v.append(np.concatenate([s,np.zeros(int(e*SR),np.float32)]))
v=np.concatenate(v+[np.zeros(int(TAIL*SR),np.float32)]); N=len(v); T=N/SR
env=[float(np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(T*30))]; mx=max(env); env=[round(min(1,e/mx*1.4),3) for e in env]
rng=np.random.default_rng(4); mus=np.zeros(N+SR*2); fx=np.zeros(N+SR*2)
def put(b,s,t,g):
    i=int(t*SR); s=s[:max(0,len(b)-i)]; b[i:i+len(s)]+=s*g
def pl(f,L=.6,d=6):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*d)*np.minimum(1,t/.004)
def kick():
    t=np.arange(int(.25*SR))/SR; return np.sin(2*np.pi*np.cumsum(95*np.exp(-t*22)+48)/SR)*np.exp(-t*14)
def hat():
    n=int(.05*SR); s=np.diff(rng.standard_normal(n+1)); return s*np.exp(-np.arange(n)/SR*90)/3
def clap():
    n=int(.14*SR); return np.diff(rng.standard_normal(n+1))*np.exp(-np.arange(n)/SR*32)/3
def whoosh(L=.4):
    n=int(L*SR); s=np.convolve(rng.standard_normal(n),np.ones(9)/9,'same'); return s*np.sin(np.linspace(0,np.pi,n))**2
def pop():
    t=np.arange(int(.08*SR))/SR; return np.sin(2*np.pi*np.cumsum(600+9000*t)/SR)*np.exp(-t*45)*np.minimum(1,t/.003)
bt=60/112; d0,d1=m(23.35),m(27.25); ch=[[261.6,329.6,392,440],[220,261.6,329.6,392],[174.6,220,261.6,349.2],[196,246.9,293.7,392]]
k=0
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; dance=d0<=t<d1; b=k%8
    if b in(0,3,4,6): put(mus,pl(c[[0,0,0,2,3,0,1][b]]*2),t,.10)
    if b in(0,5): put(mus,pl(c[0]/2,.7,4),t,.20)
    if b in(1,3,5,7) or dance: put(mus,hat(),t,.05+.05*dance)
    if dance:
        if b%2==0: put(mus,kick(),t,.40)
        if b in(2,6): put(mus,clap(),t,.16)
        put(mus,pl(c[k%4]*4,.25,14),t,.07)
    k+=1
mus=mus[:N]; g=np.where((np.arange(N)/SR>=d0)&(np.arange(N)/SR<d1),1.25,1.); 
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for s in (5.1,11.2,14.1,18.45,22.2,23.8,25.3,27.25,29.15,33.2,36.2):
    if s<SON: put(fx,whoosh(),max(0,m(s)-.2),.16)
for s in (18.8,20.1,22.4,25.5,33.6,36.8):
    if s<SON: put(fx,pop(),m(s),.12)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
for s,a,b in ((16.0,660,330),(17.3,330,660)): put(fx,ton(a,b,.5),m(s),.07)
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T,'dans',d0,d1)

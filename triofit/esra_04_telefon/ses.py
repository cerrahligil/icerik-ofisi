"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.3,3.62,0),(3.82,6.55,0),(7.0,10.28,0),(10.62,16.62,0),(17.68,21.8,0),(22.14,25.52,0),(26.0,30.85,0),(31.66,35.75,0)]; TAIL=.7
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
bt=60/108; d0,d1=m(10.72),m(16.5); ch=[[293.7,349.2,440,523.3],[233.1,293.7,349.2,440],[174.6,220,261.6,349.2],[261.6,329.6,392,466.2]]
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
for s in (3.82,7.0,10.62,17.68,26.0,31.66): put(fx,whoosh(),max(0,m(s)-.2),.16)
for s in (7.2,9.1,18.5,26.1,34.5): put(fx,pop(),m(s),.12)
def titres(L):  # telefon titresimi
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*155*t)+.4*np.sin(2*np.pi*310*t))*(.6+.4*np.sin(2*np.pi*27*t))*np.minimum(1,np.minimum(t/.02,(L-t)/.05))
def zil(f):
    t=np.arange(int(.16*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*16)*np.minimum(1,t/.003)
for q in range(4): put(fx,zil((784,988,1175,988)[q]),.0+q*.11,.05)
put(fx,titres(.45),.0,.05)
for q in range(10): put(fx,zil(1400),m(4.62)+q*.075,.03)   # sayac
put(fx,pop(),m(28.62),.22); put(fx,zil(520),m(28.62)+.05,.06); put(fx,zil(392),m(28.62)+.2,.06)   # kapatma
put(fx,zil(784),m(35.25),.07); put(fx,zil(1175),m(35.25)+.12,.07)   # gonderildi
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T,'dans',d0,d1)

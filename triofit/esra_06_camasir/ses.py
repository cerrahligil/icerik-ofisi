"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.72,3.1,.12),(3.6,5.35,.3),(6.2,9.55,.2),(10.2,11.98,.12),(12.4,13.95,.12),(14.25,16.5,.35),(17.55,19.4,.1),(19.75,20.9,.25),(21.5,24.02,.1),(24.25,26.0,.3),(26.6,28.1,.1),(28.15,29.25,.45),(30.1,33.75,0)]; TAIL=1.1; ON=.35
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
bt=60/104; ch=[[293.7,370,440,587.3],[246.9,293.7,370,493.9],[196,246.9,293.7,392],[220,277.2,329.6,440]]
k=0   # gunesli, neseli: tel sesleri + hafif el cirpma
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b in(0,2,3,5,6): put(mus,pl(c[[0,0,2,1,0,3,2,0][b]]*2,.7,6),t,.12)
    if b in(0,4): put(mus,pl(c[0]/2,.8,4),t,.18)
    if b in(2,6): put(mus,clap(),t,.055)
    if b%2: put(mus,hat(),t,.035)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (6.2,10.2,12.4,14.25,17.55,19.75,21.5,26.6,28.15,30.1): put(fx,whoosh(.4),max(0,m(q)-.2),.10)
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
L_=m(6.2); n_=int(L_*SR); t_=np.arange(n_)/SR   # makine ugultusu + su
su=np.convolve(rng.standard_normal(n_),np.ones(60)/60,'same')*(.6+.4*np.sin(2*np.pi*1.25*t_)); put(fx,(su*1.6+.22*np.sin(2*np.pi*92*t_))*np.minimum(1,np.minimum(t_/.1,(L_-t_)/.3)),0,.07)
for q in range(20): put(fx,zil(900+q*28,.09,40),m(6.35)+q*.052,.035)   # 20 parca
def tik():   # mandal
    t=np.arange(int(.05*SR))/SR; return np.sin(2*np.pi*1900*t)*np.exp(-t*160)+.6*np.sin(2*np.pi*760*t)*np.exp(-t*90)
for q in (16.2,16.36): put(fx,tik(),m(q),.16)
put(fx,pop(),m(8.2),.14); put(fx,pop(),m(20.0),.14); put(fx,zil(988,.4,9),m(23.0),.05); put(fx,zil(330,.3,10),m(24.4),.07)
put(fx,zil(784,.5,7),m(27.4),.05); put(fx,zil(1175,.5,7),m(27.4)+.12,.05)
put(fx,pop(),m(33.15),.2); put(fx,zil(784),m(33.15)+.05,.07); put(fx,zil(1175),m(33.15)+.17,.07)   # gonderildi
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

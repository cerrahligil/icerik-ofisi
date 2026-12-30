"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.65,4.9,.25),(5.65,6.6,.2),(6.87,9.8,.2),(10.3,11.9,.1),(12.1,12.95,.2),(13.53,19.25,.2),(20.05,23.05,.1),(23.25,24.7,.2),(25.08,25.7,.35),(26.42,27.85,.1),(27.95,28.7,.35),(29.75,32.3,.1),(32.54,33.65,0)]; TAIL=1.2; ON=.35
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
bt=60/116; ch=[[261.6,329.6,392,523.3],[349.2,440,523.3,698.5],[196,246.9,293.7,392],[261.6,329.6,392,523.3]]
k=0   # oyuncak piyano: neseli, ziplayan
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b in(0,1,3,4,6): put(mus,pl(c[[0,2,0,3,1,0,2,0][b]]*2,.35,11),t,.12)
    if b in(0,4): put(mus,pl(c[0]/2,.5,7),t,.18)
    if b in(2,6): put(mus,clap(),t,.055); put(mus,pl(c[1],.2,16),t,.06)
    if b%2: put(mus,hat(),t,.03)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (6.87,10.3,12.1,13.53,15.0,16.75,20.05,22.1,23.25,26.42,27.95,29.75): put(fx,whoosh(.4),max(0,m(q)-.2),.10)
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def yay(f0=300,f1=720,L=.2):   # ziplama
    t=np.arange(int(L*SR))/SR; return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/L)/SR)*np.exp(-t*13)*np.minimum(1,t/.006)
def duduk():   # kisa oyuncak duduk
    t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(2350*t+7*np.sin(2*np.pi*34*t)/6.28))*np.minimum(1,np.minimum(t/.02,(.32-t)/.06))
def pat():   # balona dokunma
    t=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*np.cumsum(190+170*np.exp(-t*50))/SR)*np.exp(-t*42)
put(fx,duduk(),.04,.035); put(fx,duduk(),m(12.1)-.1,.03)
q=.15
while q<m(10.3):   # cocuk ziplamalari (24 karede bir)
    put(fx,yay(),q,.035); q+=.8
put(fx,pop(),m(5.73),.2)
put(fx,yay(420,900,.25),m(13.75),.06)
for i in range(4): put(fx,yay(280+50*i,700+60*i),m(15.0)+.05+i*.42,.05)
for a,b in((12.1,13.4),(16.75,20.0),(23.25,26.3)):
    q=m(a)
    while q<m(b): put(fx,pat(),q,.16); q+=1.
for i in range(4): put(fx,yay(300+50*i,760+60*i,.15),m(22.1)+.03+i*.24,.05)
put(fx,zil(330,.3,10),m(23.65),.06); put(fx,zil(988,.4,8),m(25.18),.08); put(fx,zil(1318,.4,8),m(25.18)+.1,.07)
for q in (26.5,28.03): put(fx,pop(),m(q),.18)
for i in range(16): put(fx,zil(1500+(i*37)%200,.03,120),m(29.95)+i*.115,.03)   # yazma
put(fx,pop(),m(33.2),.2); put(fx,zil(784),m(33.2)+.05,.07); put(fx,zil(1175),m(33.2)+.17,.07)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

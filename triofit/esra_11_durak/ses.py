"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.66,2.42,.12),(2.72,4.62,.3),(5.77,6.50,.12),(6.70,8.42,.3),(9.18,10.42,.2),(10.79,12.06,.1),(12.22,13.30,.3),(13.96,15.18,.12),(15.54,16.56,.3),(17.32,18.16,.15),(18.45,19.42,.3),(19.74,21.88,.3),(22.77,24.58,.1),(24.78,25.82,.35),(26.65,28.24,.2),(28.66,29.94,.2),(30.24,30.62,0)]; KAP=2.3; TAIL=1.75+KAP; ON=.15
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
bt=60/112; ch=[[293.7,370,440,554.4],[246.9,293.7,370,493.9],[196,246.9,293.7,392],[220,277.2,329.6,440]]
k=0   # yol muzigi: hafif, neseli
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b in(0,3,4,6,7): put(mus,pl(c[[0,0,0,2,3,0,1,2][b]]*2,.45,9),t,.10)
    if b in(1,5): put(mus,pl(c[1],.4,8),t,.07); put(mus,pl(c[2],.4,8),t,.06)
    if b in(0,4): put(mus,kick(),t,.13); put(mus,pl(c[0]/2,.5,6),t,.15)
    if b in(2,6): put(mus,clap(),t,.04)
    if b%2: put(mus,hat(),t,.03)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (5.77,9.18,10.79,13.96,17.32,18.45,19.74,22.77,26.65,28.66,30.24): put(fx,whoosh(.35),max(0,m(q)-.18),.08)
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def kalem():   # tik atma
    n=int(.13*SR); e=np.exp(-((np.arange(n)/SR-.03)/.02)**2)+np.exp(-((np.arange(n)/SR-.09)/.025)**2); return np.convolve(rng.standard_normal(n),np.ones(5)/5,'same')*e
def tok(f=170):
    t=np.arange(int(.16*SR))/SR; return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*60)))/SR)*np.exp(-t*26)
def motor(L,f0,f1):   # uzaklasan motor ugultusu
    n=int(L*SR); t=np.arange(n)/SR; p=2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR; s=np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p)+.35*np.convolve(rng.standard_normal(n),np.ones(60)/60,'same')*4; return s*np.minimum(1,t/.15)*np.linspace(1,0,n)**1.3
put(fx,motor(2.0,62,120),0,.10); put(fx,np.convolve(rng.standard_normal(int(.35*SR)),np.ones(3)/3,'same')*np.exp(-np.arange(int(.35*SR))/SR*9),.02,.03)   # kapi/hava
for a_,b_,f_ in((9.18,10.6,85),(26.65,28.4,66),(28.66,30.1,85)): put(fx,motor(m(b_)-m(a_),f_,f_*1.15),m(a_),.06)
put(fx,motor(m(13.2)-m(10.79),80,60),m(10.79),.045)
put(fx,zil(294,.35,8),m(11.3),.06); put(fx,zil(247,.45,7),m(11.3)+.14,.06)   # dolu
put(fx,pop(),m(12.6),.14); put(fx,zil(784,.35,9),m(12.6)+.03,.05)
for i in range(7): put(fx,tok(150+i*8),m(14.1)+i*.24,.07)   # haritada adimlar
put(fx,zil(988,.35,9),m(16.1),.05)
for a_,b_ in((5.77,8.9),(17.32,18.3),(18.45,19.6),(22.77,26.3)):   # adim: 12 karede bir
    q=m(a_)
    while q<m(b_)-.1: put(fx,tok(105),(int(q*30/12)+1)*12/30,.09); q+=12/30
for q,f in((20.45,659),(21.1,784)): put(fx,kalem(),m(q),.10); put(fx,zil(f,.3,9),m(q)+.05,.06)
for i in range(9): put(fx,tok(700),m(30.24)+.18+i*.06,.04)   # yazma
q=m(30.24)+1.0; put(fx,pop(),q,.2); put(fx,ton(500,1300,.3),q+.02,.05); put(fx,zil(1175),q+.2,.07)
q=T-KAP; put(fx,whoosh(.4),q-.18,.09); put(fx,pop(),q+.16,.14)   # kapanis karti
for i,f in enumerate((587,740,880)): put(fx,zil(f,.6,6),q+.16+i*.09,.05)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'kap':KAP,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

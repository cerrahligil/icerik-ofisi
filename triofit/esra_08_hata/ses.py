"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.50,3.35,.15),(3.92,4.72,.05),(4.80,6.15,.3),(6.65,8.35,.1),(8.65,10.6,.3),(11.45,11.9,.05),(12.13,13.5,.2),(13.9,16.3,.1),(16.4,17.6,.3),(18.1,18.65,.05),(18.87,21.1,.2),(21.58,23.8,.3),(24.42,24.95,.05),(25.07,26.2,.2),(26.58,30.5,.3),(31.2,32.65,.15),(32.95,33.5,.1),(33.7,34.25,.1),(34.38,34.9,.35),(35.76,36.5,.2),(36.77,38.0,.1),(38.36,39.4,0)]; TAIL=1.2; ON=.35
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
bt=60/100; ch=[[220,261.6,329.6,440],[174.6,220,261.6,349.2],[261.6,329.6,392,523.3],[196,246.9,293.7,392]]
k=0   # sakin, kararli: yumusak tel + hafif davul
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b in(0,3,4,6,7): put(mus,pl(c[[0,0,0,2,1,0,3,2][b]]*2,.6,7),t,.11)
    if b in(0,5): put(mus,kick(),t,.13); put(mus,pl(c[0]/2,.7,5),t,.15)
    if b in(2,6): put(mus,clap(),t,.045)
    if b%2: put(mus,hat(),t,.03)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (6.65,9.32,11.45,12.13,18.1,18.87,21.58,24.42,25.07,31.2,35.76,36.77,38.36): put(fx,whoosh(.4),max(0,m(q)-.2),.09)
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def kalem():   # tik atma
    n=int(.13*SR); e=np.exp(-((np.arange(n)/SR-.03)/.02)**2)+np.exp(-((np.arange(n)/SR-.09)/.025)**2); return np.convolve(rng.standard_normal(n),np.ones(5)/5,'same')*e
def tok(f=170):
    t=np.arange(int(.16*SR))/SR; return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*60)))/SR)*np.exp(-t*26)
for i in range(4): put(fx,kalem(),m(1.6)+i*.38,.13)
put(fx,zil(294,.4,8),m(5.55),.07); put(fx,zil(247,.5,7),m(5.55)+.16,.07)
for q in (.33,.57,.80): put(fx,tok(),m(9.42)+q,.24)   # 1-2-3 duser
for q in (11.5,18.2,24.5): put(fx,tok(140),m(q),.26); put(fx,zil(880,.3,10),m(q)+.03,.05)
for i in range(5): put(fx,zil(620+90*i,.2,16),m(16.45)+i*.2,.04)
q=m(21.58)
while q<m(24.2): put(fx,tok(95),q,.07); q+=.4   # adim
q=m(18.87)
while q+1.05<m(21.58): put(fx,tok(70),q+1.03,.34); put(fx,tok(120),q+1.05,.12); q+=1.2   # halter yere duser
for z_ in (26.58,27.22,28.42): put(fx,whoosh(.3),m(z_)-.15,.09)
put(fx,pop(),m(28.8),.14)
for q in (33.0,33.75,34.42): put(fx,tok(),m(q),.22)
put(fx,pop(),m(36.0),.2); put(fx,zil(784),m(36.0)+.05,.07); put(fx,zil(1175),m(36.0)+.17,.07)   # kaydedildi
for i in range(9): put(fx,kalem(),m(38.42)+i*.15,.09)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

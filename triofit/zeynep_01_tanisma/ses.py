"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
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
bt=60/72; ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,220,261.6,329.6],[196,246.9,293.7,392]]
def ped(f,L):   # yumusak dolgu
    t=np.arange(int(L*SR))/SR; return sum(np.sin(2*np.pi*f*q*t+q)*g_ for q,g_ in((1,1),(1.003,.7),(2,.18)))*np.minimum(1,t/.9)*np.minimum(1,(L-t)/.9)
k=0   # zihin: sakin, yavas
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b==0: [put(mus,ped(f_,bt*4+.8),t,.030) for f_ in c[:3]]; put(mus,pl(c[0]/2,1.4,2.2),t,.13)
    if b in(1,3,4,6): put(mus,pl(c[{1:2,3:3,4:1,6:2}[b]]*2,1.1,3.2),t,.06)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (7.18,10.61,11.82,14.98,18.99,23.08,26.23,31.98,36.95,39.37,41.88,42.98): put(fx,whoosh(.4),max(0,m(q)-.2),.06)
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def kalem():   # tik atma
    n=int(.13*SR); e=np.exp(-((np.arange(n)/SR-.03)/.02)**2)+np.exp(-((np.arange(n)/SR-.09)/.025)**2); return np.convolve(rng.standard_normal(n),np.ones(5)/5,'same')*e
def tok(f=170):
    t=np.arange(int(.16*SR))/SR; return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*60)))/SR)*np.exp(-t*26)
put(fx,zil(523,.9,4),m(.77),.10); put(fx,zil(392,.9,4),m(.77)+.10,.08)   # dur
put(fx,tok(260),m(2.95),.08)   # kurabiyeyi alir
for q in(8.80,9.30):   # isirik citirtisi
    for i in range(5): put(fx,np.diff(rng.standard_normal(int(.03*SR)+1))*np.exp(-np.arange(int(.03*SR))/SR*120),m(q)+i*.022,.07)
for i in range(4): put(fx,tok(520),m(10.7)+i*.2,.04)
for i in range(3): put(fx,tok(200),m(12.1)+i*.72,.08)
for i in range(7): put(fx,pop(),m(15.1)+i*.36,.08)
for i,q in enumerate((20.1,20.65,21.25)): put(fx,pop(),m(q),.14)
for i,f in enumerate((523,659,784,1047)): put(fx,zil(f,.7,5),m(26.5)+i*.75,.04)   # filiz buyur
put(fx,tok(90),m(31.98)+.05,.16); put(fx,ton(110,112,3.6),m(31.98)+.2,.03)   # dolap
for q in(37.35,38.55): put(fx,kalem(),m(q),.12); put(fx,tok(140),m(q)+.05,.10)
put(fx,zil(880,.7,5),m(39.37)+.8,.05)
q=m(42.35); put(fx,pop(),q,.2); put(fx,zil(1175,.4,8),q+.06,.06)
for i in range(4): put(fx,tok(240+40*(i%3)),m(43.1)+i*.62,.06)
q=T-KAP; put(fx,whoosh(.4),q-.18,.09); put(fx,pop(),q+.16,.14)   # kapanis karti
for i,f in enumerate((587,740,880)): put(fx,zil(f,.6,6),q+.16+i*.09,.05)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'kap':KAP,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

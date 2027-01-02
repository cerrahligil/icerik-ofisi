"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(1.70,3.32,.15),(3.75,4.80,.3),(5.77,6.80,.1),(6.98,8.34,.35),(9.33,11.76,.2),(12.05,13.02,.1),(13.3,14.38,.35),(15.06,16.5,.2),(16.92,18.17,.35),(18.86,19.58,.15),(19.89,20.62,.15),(20.81,22.17,.3),(22.89,26.42,.35),(27.08,28.51,.2),(28.88,30.05,0)]; TAIL=1.7; ON=.3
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
bt=60/104; ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,440],[293.7,349.2,440,523.3],[196,246.9,349.2,392]]
k=0   # ogle molasi: rahat, yuruyus temposunda
while k*bt/2<T:
    t=k*bt/2; c=ch[(k//8)%4]; b=k%8
    if b in(1,2,4,6,7): put(mus,pl(c[[0,3,2,0,1,0,2,3][b]]*2,.5,8),t,.10)
    if b in(0,3): put(mus,pl(c[1],.5,7),t,.08)
    if b in(0,5): put(mus,kick(),t,.13); put(mus,pl(c[0]/2,.55,6),t,.15)
    if b in(2,6): put(mus,clap(),t,.04)
    if b%2: put(mus,hat(),t,.03)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (5.77,6.98,9.33,13.3,15.06,16.92,18.86,22.89,24.35,27.08,28.88): put(fx,whoosh(.35),max(0,m(q)-.18),.08)
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def kalem():   # tik atma
    n=int(.13*SR); e=np.exp(-((np.arange(n)/SR-.03)/.02)**2)+np.exp(-((np.arange(n)/SR-.09)/.025)**2); return np.convolve(rng.standard_normal(n),np.ones(5)/5,'same')*e
def tok(f=170):
    t=np.arange(int(.16*SR))/SR; return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*60)))/SR)*np.exp(-t*26)
q=.15
while q<m(4.6): put(fx,tok(900),q,.05); q+=.13   # hizla akan saat
put(fx,zil(294,.4,8),m(4.72),.06); put(fx,zil(247,.5,7),m(4.72)+.16,.06)
for i in range(4): put(fx,tok(600),m(5.77)+.04+i*.09,.04)   # klavye
put(fx,tok(110),m(6.98)+.55,.16)   # oturma
for i in range(10): put(fx,zil(523*2**(i/12),.16,16),m(9.65)+i*.09,.035)   # 10 dakika dolar
put(fx,pop(),m(13.9),.16); put(fx,tok(200),m(13.9),.12)
for a_,b_ in((15.06,16.85),(16.92,18.8),(27.08,28.8)):   # adim: 12 karede bir
    q=m(a_)
    while q<m(b_)-.1: put(fx,tok(105),(int(q*30/12)+1)*12/30,.10); q+=12/30
for q,f in((18.95,659),(19.95,784)): put(fx,pop(),m(q),.13); put(fx,zil(f,.3,9),m(q)+.03,.05)
q=m(29.55)+.15; put(fx,pop(),q,.2); put(fx,ton(500,1300,.3),q+.02,.05); put(fx,zil(1175),q+.2,.07)   # gonderildi
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

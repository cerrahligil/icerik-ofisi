"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru>"""
import sys,os,subprocess,json,numpy as np,wave
A,W=sys.argv[1:3]; SR=48000
# (bas, bit, sonuna eklenen sessizlik): tekrarlar yapilirken yalniz muzik calar
KEEP=[(2.97,4.3,.1),(4.72,6.5,.15),(7.36,10.3,.1),(10.65,20.1,.15),(20.6,24.7,.2),(24.95,27.4,.1),(27.5,29.8,.5),(30.5,34.75,0)]; TAIL=1.2; ON=.8   # ON: konusmadan once calan alarm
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
bt=60/84; ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,220,261.6,329.6],[196,246.9,293.7,392]]
k=0; t0=m(4.8)+.25   # muzik alarm susunca baslar: sakin sabah
while t0+k*bt/2<T:
    t=t0+k*bt/2; c=ch[(k//8)%4]; b=k%8
    put(mus,pl(c[[0,2,3,2,1,2,3,1][b]]*2,1.4,3),t,.10)
    if b==0: [put(mus,pl(q,2.6,1.3),t,.09) for q in c]; put(mus,pl(c[0]/2,2.2,1.6),t,.16)
    if b==4: put(mus,pl(c[3]*4,1.2,5),t,.03)
    k+=1
mus=mus[:N]; g=1.
e=np.interp(np.arange(N)/SR,np.arange(len(env))/30,np.convolve(env,np.ones(9)/9,'same')); mus*=g*(1-.45*np.clip(e*2,0,1)); f=int(.7*SR); mus[-f:]*=np.linspace(1,0,f)
for q in (7.36,10.65,20.6,24.95,30.5): put(fx,whoosh(.5),max(0,m(q)-.25),.11)
def zil(f,L=.16,d=16):
    t=np.arange(int(L*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*d)*np.minimum(1,t/.003)
def alarm(L):   # zilli saat: iki canin tokmakla sirayla vurulmasi
    s=np.zeros(int((L+.5)*SR))
    for i in range(int(L*22)):
        f=(2130,2390)[i%2];t=np.arange(int(.22*SR))/SR;p=sum(a*np.sin(2*np.pi*f*q*t+i) for q,a in((1,1),(1.51,.5),(2.32,.35),(2.9,.2)))*np.exp(-t*26)*np.minimum(1,t/.001);j=int(i/22*SR);s[j:j+len(p)]+=p*(.9+.1*rng.random())
    return s
a0=alarm(m(4.8)); a0*=np.interp(np.arange(len(a0))/SR,[0,ON-.1,ON+.1,9],[1,1,.42,.42]); put(fx,a0,0,.085)
put(fx,alarm(T-m(32.55)-.35),m(32.55),.034)
put(fx,zil(988,.5,7),m(9.1),.05); put(fx,zil(1319,.5,7),m(9.1)+.12,.05)      # gunaydin
for q in (17.45,18.95,28.15): put(fx,pop(),m(q),.12)
put(fx,pop(),m(31.25),.22); put(fx,zil(784),m(31.25)+.05,.07); put(fx,zil(1175),m(31.25)+.17,.07)   # kaydet
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def ton(a,b,L):  # yuksel / in sesi
    n=int(L*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,n))/SR)*np.sin(np.linspace(0,np.pi,n))
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'on':ON,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T)

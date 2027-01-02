"""Ses: boşlukları kısaltır, temizler; özgün fon müziği + efekt üretir. python3 ses.py <kayit.m4a> <calisma_klasoru> <tanitim_revize.m4a>"""
import sys,subprocess,json,numpy as np,wave
A,W,A2=sys.argv[1:4]; SR=48000
Y0,Y1=1.0,7.5  # tanitim cumlesi (22.3-28.35) ikinci kayittan gelir; ucuncu deger = cikti suresi
KEEP=[(1.45,4.75,3.3),(5.35,9.72,4.37),(10.12,22.3,12.18),(22.3,28.35,Y1-Y0),(28.35,38.75,10.4)]; TAIL=.75
def m(s):
    o=0
    for a,b,L in KEEP:
        if s<=b: return o+max(0,s-a)*L/(b-a)
        o+=L
    return o
def oku(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-af','highpass=f=75,afftdn=nr=8:nf=-60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
x=oku(A); y=oku(A2); v=[]
FR=np.fft.rfftfreq(4096,1/SR)
def tayf(z):
    k=np.array([np.abs(np.fft.rfft(z[i:i+4096]*np.hanning(4096)))**2 for i in range(0,len(z)-4096,2048)]); e=k.sum(1); return k[e>np.percentile(e,50)].mean(0)
BN=[90,180,350,700,1400,2800,5600,9000]; bant=lambda t:np.array([10*np.log10(t[(FR>=f/1.41)&(FR<f*1.41)].mean()) for f in BN])
ref=x[int(10.12*SR):int(27.8*SR)]; fark=bant(tayf(ref))-bant(tayf(y[int(1.2*SR):int(7.2*SR)])); ort=fark[1:6].mean(); eq=np.clip(fark-ort,-6,6)
print('ses farki dB',ort.round(1),'EQ',dict(zip(BN,eq.round(1))))
F=np.fft.rfftfreq(len(y),1/SR); y=np.fft.irfft(np.fft.rfft(y)*10**((ort+np.interp(np.log(np.maximum(F,20)),np.log(BN),eq))/20),len(y)).astype(np.float32)
for a,b,L in KEEP:
    s=(y[int(Y0*SR):int(Y1*SR)] if a==22.3 else x[int(a*SR):int(b*SR)]).copy(); f=int(.02*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); v.append(s)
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
bt=60/112; d0,d1=m(15.8),m(22.25); ch=[[261.6,329.6,392,440],[220,261.6,329.6,392],[174.6,220,261.6,349.2],[196,246.9,293.7,392]]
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
for s in (5.62,7.1,8.1,10.2,15.7,22.3,28.4,34.35,35.6): put(fx,whoosh(),max(0,m(s)-.2),.16)
for s in (11.6,12.4,13.3,14.45,14.6,14.75,22.95,24.3,25.75,27.15,29.6,30.3,31.2,32.0,34.95,37.3): put(fx,pop(),m(s),.12)
v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
def w(p,s):
    with wave.open(p,'wb') as h: h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(s,-1,1)*32767).astype(np.int16).tobytes())
w(W+'/mix.wav',v+mus*.55+fx[:N])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',W+'/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-ac','2',W+'/final.wav'],check=True)
json.dump({'T':T,'keep':KEEP,'env':env},open(W+'/ses.json','w')); print('sure',T,'dans',d0,d1)

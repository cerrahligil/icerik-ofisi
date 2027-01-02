"""python3 ses.py <ham.mp4> <cikti.wav> : ses (gurultu alinmis) + uretilmis fon muzigi + efektler. Telifsiz."""
import sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from fon import fon
from zaman import KEEP,ON,m as hm,SON,T
SR=48000;m=lambda s:s;rn=np.random.default_rng(3)   # put() zamanlari VIDEO saniyesi
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=75,afftdn=nr=8:nf=-60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
b=np.zeros(int(T*SR));o=ON
for x,y,e in KEEP:
    d=v[int(x*SR):int(y*SR)].copy();k=int(.02*SR);d[:k]*=np.linspace(0,1,k);d[-k:]*=np.linspace(1,0,k);i=int(o*SR);d=d[:len(b)-i];b[i:i+len(d)]+=d;o+=y-x+e
R=np.sqrt((b[np.abs(b)>.01]**2).mean())
fx=np.zeros(len(b));t_=lambda L:np.arange(int(L*SR))/SR
def put(s,t,g):i=max(0,int(m(t)*SR));s=s[:max(0,len(fx)-i)];fx[i:i+len(s)]+=s/np.abs(s).max()*g*R
def whoosh(L=.34):n=int(L*SR);s=np.convolve(rn.standard_normal(n),np.hanning(16)/8,'same');return s*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=600):t=t_(.09);return np.sin(2*np.pi*(f*t+f*4*t*t))*np.exp(-t*45)*np.minimum(1,t/.003)
def klik():t=t_(.03);return rn.standard_normal(len(t))*np.exp(-t*260)+.5*np.sin(2*np.pi*1900*t)*np.exp(-t*160)
def bum():t=t_(.5);return np.tanh(2*np.sin(2*np.pi*(52*t+9*(1-np.exp(-t*18)))))*np.exp(-t*8)*np.minimum(1,t/.004)
def ding(f=1175):t=t_(1.1);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*4.5)*np.minimum(1,t/.004)
put(bum(),hm(1.68),.8);put(bum(),hm(5.28),.7);put(bum(),hm(27.01),.7)
for q in(3.24,4.94,6.88,9.82,11.08,12.3,13.9,17.64,22.56,26.02,31.6,34.74,37.6):put(whoosh(),hm(q)-.17,.26)
for q,f in((1.2,520),(1.74,580),(2.26,640),(4.0,560),(7.36,520),(8.14,600),(14.0,480),(14.2,540),(14.4,600),(20.3,620),(22.7,560),(23.74,620),(27.98,640),(38.3,700)):put(pop(f),hm(q),.3)
for q in(16.05,16.3,23.24,24.28,33.55,35.9,37.2):put(klik(),hm(q),.4)
for i in range(10):put(pop(440+i*36),hm(17.94)+(i+1)*.09,.13)
for i in range(5):put(klik(),hm(36.75)+i*.07,.22)
for q in(10.6,11.6):put(whoosh(.6),hm(q),.2)
def zil():t=t_(.5);return (np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*(np.sin(2*np.pi*9*t)>0)*np.minimum(1,t/.01)*np.minimum(1,(.5-t)/.05)
put(zil(),hm(31.7)-.05,.13);put(zil(),hm(32.6),.1)
put(ding(),hm(9.0),.24);put(ding(),hm(16.05)+.02,.2);put(ding(880),hm(38.32),.26);put(whoosh(),SON-.17,.34);put(klik(),SON+.95,.42);put(ding(),SON+.98,.34)
mz=fon(T,SR,84,37)*R*.085;n=int(SON*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

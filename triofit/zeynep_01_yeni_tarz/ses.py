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
put(bum(),hm(.77),.9);put(bum(),hm(7.5),.7);put(ding(880),hm(23.3),.24)
for q in(2.84,5.64,8.78,10.61,14.98,18.99,23.08,26.23,27.89,31.98,33.32,35.09,36.95,41.88,42.98):put(whoosh(),hm(q)-.17,.3)
put(whoosh(),SON-.17,.34)
for q,f in((8.95,520),(9.24,640),(21.05,520),(21.35,600),(21.65,680),(28.9,560),(29.84,680),(44.3,520),(44.55,600),(44.8,680)):put(pop(f),hm(q),.3)
for q in(6.54,10.95,12.3,37.5,38.6,40.05,42.35):put(klik(),hm(q),.4)
put(ding(),hm(40.05)+.02,.26);put(klik(),SON+.9,.42);put(ding(),SON+.93,.34)
mz=fon(T,SR,92,11)*R*.085;n=int(SON*SR);z=np.ones(len(mz));q=int(hm(.77)*SR);z[q:int(hm(2.75)*SR)]=.15;z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

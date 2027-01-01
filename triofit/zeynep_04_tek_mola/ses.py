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
put(bum(),hm(1.2),.8);put(bum(),hm(2.48),.7);put(bum(),hm(17.52),.55)
for q in(2.38,4.6,7.26,13.26,17.0,21.94,24.2,27.5,29.94,33.4,36.52):put(whoosh(),hm(q)-.17,.26)
for q,f in((7.98,520),(9.46,580),(11.29,640),(13.35,520),(14.93,420),(24.68,560),(26.0,700),(33.95,520),(34.3,580),(34.65,640),(35.0,700)):put(pop(f),hm(q),.3)
for q in(6.0,14.3,16.15,37.72):put(klik(),hm(q),.4)
for i in range(4):put(klik(),hm(36.95)+i*.08,.22)
put(ding(),hm(14.3)+.02,.24);put(ding(880),hm(26.05),.24);put(whoosh(),SON-.17,.34);put(klik(),SON+.9,.42);put(ding(),SON+.93,.34)
mz=fon(T,SR,84,37)*R*.085;n=int(SON*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

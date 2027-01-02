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
def nefes(L,al):n=int(L*SR);s=np.convolve(rn.standard_normal(n),np.hanning(60)/30,'same');x=np.linspace(0,1,n);return s*(x**1.3*np.minimum(1,(1-x)/.08) if al else (1-x)**1.2*np.minimum(1,x/.06))
put(bum(),.08,.5);put(bum(),hm(4.11),.7);put(ding(660),hm(4.3),.2);put(bum(),hm(33.05),.5)
for q in(5.34,8.22,12.64,16.95,19.95,25.9,29.63,33.05,34.26,35.9):put(whoosh(),hm(q)-.17,.22)
put(nefes(3.6,1),hm(12.66),.16);put(nefes(5.2,0),hm(20.0),.16);put(nefes(1.9,1),hm(27.05),.14);put(nefes(1.9,0),hm(28.95),.14)
for q,f in((12.7,520),(13.57,560),(14.64,600),(15.59,660),(20.1,660),(21.16,620),(22.33,580),(23.42,540),(24.54,500),(35.95,520),(36.3,580),(36.65,680)):put(pop(f),hm(q),.16)
put(klik(),hm(34.72),.4);put(ding(),hm(34.74),.24);put(whoosh(),SON-.17,.3);put(klik(),SON+.9,.4);put(ding(),SON+.93,.32)
mz=fon(T,SR,72,31)*R*.085;n=int(SON*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

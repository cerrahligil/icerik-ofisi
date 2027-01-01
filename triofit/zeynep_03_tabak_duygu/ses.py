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
put(bum(),.08,.7);put(bum(),hm(3.66),.8);put(bum(),hm(28.04),.5)
for q in(3.1,5.16,6.92,9.76,11.56,13.92,15.9,17.9,20.2,21.7,23.74,25.48,27.8,30.64,31.66):put(whoosh(),hm(q)-.17,.28)
for q,f in((5.3,520),(5.5,620),(7.5,520),(7.7,600),(7.9,680),(8.1,760),(10.2,560),(16.0,520),(16.45,680),(25.5,520),(25.75,600),(26.0,680)):put(pop(f),hm(q),.3)
for q in(18.0,18.3,18.6,21.08,22.4,30.95):put(klik(),hm(q),.4)
for i in range(6):put(klik(),hm(24.02)+i*.075,.22);put(klik(),hm(32.45)+i*.09,.2)
put(ding(),hm(22.4)+.02,.24);put(ding(880),hm(29.0),.26);put(ding(),hm(30.95)+.02,.26);put(whoosh(),SON-.17,.34);put(klik(),SON+.9,.42);put(ding(),SON+.93,.34)
mz=fon(T,SR,84,23)*R*.085;n=int(SON*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

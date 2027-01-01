"""python3 ses.py <ham.mp4> <cikti.wav> : ses (gurultu alinmis) + uretilmis fon muzigi + efektler. Telifsiz."""
import sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from fon import fon
from zaman import SEG,m as hm,SON,T
SR=48000;m=lambda s:s;rn=np.random.default_rng(3)   # put() zamanlari CIKTI saniyesi
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=75,afftdn=nr=8:nf=-58','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
b=np.zeros(int(T*SR));o=0
for x,y in SEG:
    d=v[int(x*SR):int(y*SR)].copy();k=int(.02*SR);d[:k]*=np.linspace(0,1,k);d[-k:]*=np.linspace(1,0,k);i=int(o*SR);b[i:i+len(d)]+=d;o+=y-x
R=np.sqrt((b[np.abs(b)>.01]**2).mean())
fx=np.zeros(len(b));t_=lambda L:np.arange(int(L*SR))/SR
def put(s,t,g):i=max(0,int(m(t)*SR));s=s[:max(0,len(fx)-i)];fx[i:i+len(s)]+=s/np.abs(s).max()*g*R
def whoosh(L=.34):n=int(L*SR);s=np.convolve(rn.standard_normal(n),np.hanning(16)/8,'same');return s*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=600):t=t_(.09);return np.sin(2*np.pi*(f*t+f*4*t*t))*np.exp(-t*45)*np.minimum(1,t/.003)
def klik():t=t_(.03);return rn.standard_normal(len(t))*np.exp(-t*260)+.5*np.sin(2*np.pi*1900*t)*np.exp(-t*160)
def bum():t=t_(.5);return np.tanh(2*np.sin(2*np.pi*(52*t+9*(1-np.exp(-t*18)))))*np.exp(-t*8)*np.minimum(1,t/.004)
def ding(f=1175):t=t_(1.1);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*4.5)*np.minimum(1,t/.004)
put(bum(),hm(.94),.85);put(bum(),hm(12.24),.7);put(bum(),hm(17.02),.85);put(bum(),hm(34.05),.8);put(ding(880),hm(13.74),.34)
for q in(2.05,4.05,13.65,14.44,16.7,19.3,20.68,23.78,25.84,27.28,29.32,33.12,35.32,38.7,40.48):put(whoosh(),hm(q)-.17,.32)
for q,f in((7.66,520),(8.84,400),(9.92,520),(11.05,400),(14.6,560),(15.95,620),(28.44,700),(29.45,560),(30.37,680),(35.5,520),(36.02,600),(36.3,680)):put(pop(f),hm(q),.32)
for q in(15.4,16.3,39.65):put(klik(),hm(q),.42)
for i in range(3):put(klik(),hm(19.5)+i*.22,.4)
for i in range(10):put(klik(),hm(12.3)+i*.085,.22);put(klik(),hm(23.84)+i*.07,.2)
for i in range(5):put(klik(),hm(40.6)+i*.07,.26)
put(whoosh(),SON-.17,.36);put(klik(),SON+1.25,.42);put(ding(),SON+1.28,.34)
mz=fon(T,SR,92,11)*R*.085;n=int(SON*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

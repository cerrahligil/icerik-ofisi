"""python3 ses.py <ham.mp4> <cikti.wav> : ses (gurultu alinmis) + uretilmis fon muzigi + efektler. Telifsiz."""
import sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from fon import fon
SR=48000;A=11/30;T=396/30;m=lambda s:s-A;rn=np.random.default_rng(3)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=75,afftdn=nr=8:nf=-58','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)[int(A*SR):]
b=np.zeros(int(T*SR));k=int(.05*SR);v[:k]*=np.linspace(0,1,k);k=int(.03*SR);v[-k:]*=np.linspace(1,0,k);b[:len(v)]=v;R=np.sqrt((v[np.abs(v)>.01]**2).mean())
fx=np.zeros(len(b));t_=lambda L:np.arange(int(L*SR))/SR
def put(s,t,g):i=max(0,int(m(t)*SR));s=s[:max(0,len(fx)-i)];fx[i:i+len(s)]+=s/np.abs(s).max()*g*R
def whoosh(L=.34):n=int(L*SR);s=np.convolve(rn.standard_normal(n),np.hanning(16)/8,'same');return s*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=600):t=t_(.09);return np.sin(2*np.pi*(f*t+f*4*t*t))*np.exp(-t*45)*np.minimum(1,t/.003)
def klik():t=t_(.03);return rn.standard_normal(len(t))*np.exp(-t*260)+.5*np.sin(2*np.pi*1900*t)*np.exp(-t*160)
def bum():t=t_(.5);return np.tanh(2*np.sin(2*np.pi*(52*t+9*(1-np.exp(-t*18)))))*np.exp(-t*8)*np.minimum(1,t/.004)
def ding(f=1175):t=t_(1.1);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*4.5)*np.minimum(1,t/.004)
put(bum(),.42,.9)
for q in(1.42,3.05,5.0,6.55,7.66,8.42,10.42,11.667):put(whoosh(),q-.17,.36)
for q,f in((1.5,520),(1.83,600),(2.15,690),(2.8,520),(2.9,580),(3.0,650)):put(pop(f),q,.34)
put(ding(880),3.64,.24);put(bum(),5.55,.85);put(bum(),9.12,.7)
for q in(6.7,6.94,7.18):put(pop(740),q,.3)
for q in(10.68,10.95,11.25,12.587):put(klik(),q,.42)
put(ding(),12.62,.34)
mz=fon(T,SR,92,11)*R*.085;n=int(m(11.6)*SR);z=np.ones(len(mz));z[n:]=np.interp(np.arange(len(mz)-n)/SR,[0,.3],[1,1.9]);x=b+fx+mz*z
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','alimiter=limit=0.7:level=0','-ac','2',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(x.astype('f4').tobytes())

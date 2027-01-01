"""python3 ses.py <out.wav> <hiz> <sure> : ses imzasi. uc konu = uc nota, sonra birlikte akor. Hepsi burada uretilir."""
import sys,numpy as np;from scipy.signal import butter,sosfilt,fftconvolve;from scipy.io import wavfile
sr=48000;hz=float(sys.argv[2]);n=int(float(sys.argv[3])*sr);y=np.zeros((n,2));g=np.random.default_rng(24)
def koy(s,t,v=1,pan=0):
    i=int(t/hz*sr);s=s[:max(0,n-i)];y[i:i+len(s),0]+=s*v*(1-max(0,pan));y[i:i+len(s),1]+=s*v*(1+min(0,pan))
T=lambda d:np.arange(int(d*sr))/sr
def nota(f,d=1.5):   # tahta-can arasi sicak vurus
    t=T(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,3.2),(2,.35,5),(3.99,.16,11),(.5,.25,3)))*np.minimum(1,t/.004)
def ruzgar(d,f0,f1):
    t=T(d);x=g.standard_normal(len(t));o=np.zeros_like(x);m=24;b=len(t)//m+1
    for i in range(m):
        f=f0*(f1/f0)**(i/m);z=sosfilt(butter(2,[f*.7,f*1.4],'bp',fs=sr,output='sos'),x);w=np.clip(1-abs(np.arange(len(t))-(i+.5)*b)/b,0,1);o+=z*w
    return o*np.sin(np.pi*t/d)**1.5
tik=lambda f:np.sin(2*np.pi*f*T(.05))*np.exp(-T(.05)*120)
koy(ruzgar(.55/hz,500,2600),0,.5,-.3);koy(nota(392),.10,.34,-.3)            # yaprak: sol
koy(ruzgar(.5/hz,900,2200),.5,.3,.3);koy(nota(493.9),.62,.34,.3)             # labirent: si
for i in range(7):koy(tik(1500+i*130),.76+i*.085,.07,.3)
koy(ruzgar(.42/hz,250,1800),1.1,.55)
t=T(.7);vur=np.sin(2*np.pi*(52*t+34/22*(1-np.exp(-t*22))*1.6))*np.exp(-t*7)*np.minimum(1,t/.002);koy(np.tanh(vur*1.6),1.49,.75)
c=T(.12);koy(sosfilt(butter(2,[300,2400],'bp',fs=sr,output='sos'),g.standard_normal(len(c)))*np.exp(-c*55),1.49,.5);koy(nota(587.3),1.49,.34)   # girya: re
for i,f in enumerate((196,293.7,392,493.9,587.3,784)):koy(nota(f,2.2),1.98+i*.022*hz,.20,(-.3,.3)[i%2])   # uc nota birlikte
t=T(2.0);ped=sum(np.sin(2*np.pi*f*t+i) for i,f in enumerate((98,196,246.9,293.7)))*np.minimum(1,t/.25)*np.exp(-t*1.3);koy(ped,1.9,.07)
r=T(1.3);imp=g.standard_normal((len(r),2))*np.exp(-r*4.5)[:,None];imp/=np.sqrt((imp**2).sum(0))
y+=.16*np.stack([fftconvolve(y[:,i],imp[:,i])[:n] for i in(0,1)],1)
y[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None]**1.5;y*=.7/abs(y).max();wavfile.write(sys.argv[1],sr,(y*32767).astype(np.int16))

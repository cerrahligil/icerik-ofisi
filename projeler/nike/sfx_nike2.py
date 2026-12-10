exec(open('remap.py').read())
import numpy as np, wave, json, sys
sys.path.insert(0,'.')
SR=48000; TOT=79.0; rng=np.random.default_rng(11)
out=np.zeros(int((TOT+1)*SR))
def put(x,T,g):
    i=max(0,int(T*SR)); out[i:i+len(x)]+=x[:len(out)-i]*g
def whoosh(L=.45):
    n=int(L*SR);x=rng.standard_normal(n);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);o=np.zeros(n);seg=8
    for i in range(seg):
        c=300*(12**(i/seg));m=np.exp(-((np.log(f+1)-np.log(c))**2)/.5);y=np.fft.irfft(X*m,n)
        w=np.exp(-((np.arange(n)/n-(i+.5)/seg)**2)/(2*(.6/seg)**2));o+=y*w
    o*=np.sin(np.linspace(0,np.pi,n))**1.5;return o/np.abs(o).max()
def click():
    n=int(.04*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*2400*t)*np.exp(-t*220)+.5*rng.standard_normal(n)*np.exp(-t*500)
    return x/np.abs(x).max()
def pop(f0=650,f1=1400,L=.08):
    n=int(L*SR);t=np.arange(n)/SR;ph=2*np.pi*np.cumsum(f0+(f1-f0)*t/L)/SR;e=np.exp(-t*45);e[:150]*=np.linspace(0,1,150);return np.sin(ph)*e
def thump():
    n=int(.35*SR);t=np.arange(n)/SR;f=110*np.exp(-t*12)+45;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*12);x[:80]*=np.linspace(0,1,80);return x
def ding(f0=1320,L=1.1):
    n=int(L*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f0*t)+.4*np.sin(2*np.pi*f0*2.76*t)*np.exp(-t*6))*np.exp(-t*4)/1.4
def draw(L):  # soft pencil/line draw texture
    n=int(L*SR);x=rng.standard_normal(n);x=np.convolve(x,np.ones(3)/3,'same');x*=np.sin(np.linspace(0,np.pi,n))**.5;return x/np.abs(x).max()
def putm(x,T,g): put(x,M(T),g)
def boom():
    n=int(.6*SR);t=np.arange(n)/SR;f=110*np.exp(-t*10)+48
    ph=2*np.pi*np.cumsum(f)/SR; env=np.exp(-t*6.5)
    x=np.tanh(3.2*np.sin(ph))*env            # doygun alt ton: telefonda da duyulur
    x+=0.45*np.sin(2*ph)*np.exp(-t*12)
    hit=rng.standard_normal(n)*np.exp(-t*70); hit=np.convolve(hit,np.ones(10)/10,'same')
    x=x+0.5*hit/np.abs(hit).max(); x[:48]*=np.linspace(0,1,48); return x/np.abs(x).max()
SC=json.load(open('scenes.json'))
for k in range(1,len(SC)):
    if not (SC[k][2]=='face' and SC[k-1][2]=='face'): put(whoosh(),SC[k][0]-.22,.18)   # every cut
for a in [2.0,10.68,16.26,16.55,17.75,28.02,35.9,37.5,47.32,61.99,76.69]: putm(pop(),a,.16)  # labels
for a in [7.45,7.75,8.06,29.84,31.44,42.94,50.55,54.45]: putm(click(),a,.20); putm(pop(500,1100),a+.02,.10)  # boxes/cards
putm(boom(),8.96,.45); putm(thump(),2.6,.22); putm(boom(),3.66,.40); putm(boom(),57.10,.40)
for i in range(14): putm(click(),24.0+i*0.085*(1+i*0.04),.07)          # counter ticks
putm(ding(1568,.9),25.2,.10); putm(ding(1320,1.0),38.04,.10); putm(ding(1568,1.0),57.10,.12)
for a in [6.547,11.81,19.493,33.52,39.8,47.207,54.247,61.257,66.547]: put(boom(),a,.42)  # punch-ins (daha baskın)
putm(ding(),78.8,.14)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())

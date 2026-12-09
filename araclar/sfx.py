import numpy as np, wave, json, sys
sys.path.insert(0,'.')
SR=48000; TOT=49.87; rng=np.random.default_rng(11)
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
SC=json.load(open('scenes.json'))
for a,b,m,nm in SC[1:]: put(whoosh(),a-.22,.20)          # every cut
put(whoosh(.5),0.0,.12)
for a in [8.22,9.44,10.84,11.38,15.38,23.28,26.18,37.76,39.34,40.68]: put(pop(),a,.13)   # labels
for a in [28.98,31.34,33.52]: put(click(),a,.20); put(pop(500,1100),a+.02,.10)            # cards
for a in [16.9]: put(ding(1568,.9),a,.10)                                                   # target
for a in [5.72,18.98,27.64,36.58,43.70]: put(thump(),a,.22)                                 # punch-ins
put(draw(5.0),6.8,.025); put(draw(5.0),12.2,.02); put(draw(1.2),40.7,.02)                   # line drawing
put(ding(),45.8,.14)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())

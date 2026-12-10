import numpy as np, wave, json, sys
sys.path.insert(0,'.')
SR=48000; TOT=82.2; rng=np.random.default_rng(11)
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
for a,b,m,nm in SC[1:]:
    if not (nm=='' and SC[[x[0] for x in SC].index(a)-1][3]==''): put(whoosh(),a-.22,.18)   # every cut
for a in [2.0,10.68,16.26,16.55,17.75,28.02,35.9,37.5,47.32,61.99,76.69]: put(pop(),a,.13)  # labels
for a in [7.45,7.75,8.06,29.84,31.44,42.94,50.55,54.45]: put(click(),a,.20); put(pop(500,1100),a+.02,.10)  # boxes/cards
put(thump(),8.96,.25); put(thump(),2.6,.15); put(thump(),3.66,.18)
for i in range(14): put(click(),24.0+i*0.085*(1+i*0.04),.07)          # counter ticks
put(ding(1568,.9),25.2,.10); put(ding(1320,1.0),38.04,.10); put(ding(1568,1.0),57.10,.12)
for a in [6.88,12.41,20.16,34.52,41.10,49.04,56.28,63.79,69.28]: put(thump(),a,.20)  # punch-ins
put(ding(),78.8,.14)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())

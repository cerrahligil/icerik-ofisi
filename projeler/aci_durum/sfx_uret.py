# Döner videosu ara-klip efektleri (sentez, telifsiz). Çıktı: sfx/<ad>.wav (48k mono)
import numpy as np, wave
SR=48000; rng=np.random.default_rng(7)
def save(n,x):
    x=x/np.abs(x).max()*0.9; w=wave.open(f'sfx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def env(n,a=.01,r=.3):
    e=np.ones(n); ia=int(a*SR); ir=int(r*SR); e[:ia]=np.linspace(0,1,ia); e[-ir:]*=np.linspace(1,0,ir); return e
def whoosh(L=.45):
    n=int(L*SR); x=rng.standard_normal(n); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); o=np.zeros(n); seg=8
    for i in range(seg):
        c=300*(12**(i/seg)); m=np.exp(-((np.log(f+1)-np.log(c))**2)/.5); y=np.fft.irfft(X*m,n)
        w=np.exp(-((np.arange(n)/n-(i+.5)/seg)**2)/(2*(.6/seg)**2)); o+=y*w
    return o*np.sin(np.linspace(0,np.pi,n))**1.5
save('whoosh',whoosh())
# siren: iki tonlu (itfaiye)
L=3.0; t=np.arange(int(L*SR))/SR; f=np.where((t*2.2)%1<.5,660,880); ph=2*np.pi*np.cumsum(f)/SR
x=np.sign(np.sin(ph))*.35+np.sin(ph)*.65; x=bp(x,300,4000); save('siren',x*env(len(x),.05,.4))
# gürleme (lav / alev): kahverengi gürültü + düşük kükreme
def roar(L,lo=30,hi=900):
    n=int(L*SR); x=np.cumsum(rng.standard_normal(n)); x-=np.convolve(x,np.ones(4800)/4800,'same'); x=bp(x,lo,hi)
    am=1+.4*np.sin(2*np.pi*3*np.arange(n)/SR+rng.random()*6); return x*am*env(n,.03,.6)
save('gurleme',roar(3.2))
# boom: patlama başı
n=int(1.2*SR); t=np.arange(n)/SR; b=np.sin(2*np.pi*np.cumsum(70*np.exp(-t*3)+30)/SR)*np.exp(-t*3.5)+.6*bp(rng.standard_normal(n),40,2500)*np.exp(-t*7)
save('boom',b)
# su sıçraması + akış
n=int(3.0*SR); t=np.arange(n)/SR; s=bp(rng.standard_normal(n),500,9000)*(np.exp(-t*4)+.35)*env(n,.005,.6)
bub=np.zeros(n)
for k in range(40):
    i=rng.integers(0,n-4000); fr=rng.uniform(500,1400); tt=np.arange(3000)/SR; bub[i:i+3000]+=np.sin(2*np.pi*(fr+fr*3*tt)*tt)*np.exp(-tt*60)*.5
save('su',s+bub)
# boing (özgüven / kas)
n=int(.9*SR); t=np.arange(n)/SR; f=220+120*np.sin(2*np.pi*9*t)*np.exp(-t*2.5)+t*90
save('boing',np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2))
# alkış + havai fişek çıtırtısı
n=int(2.5*SR); x=np.zeros(n)
for k in range(260):
    i=rng.integers(0,n-1500); c=bp(rng.standard_normal(1500),800,6000)*np.exp(-np.arange(1500)/SR*120); x[i:i+1500]+=c*rng.uniform(.3,1)
save('alkis',x*env(n,.05,.6))
print('ok')

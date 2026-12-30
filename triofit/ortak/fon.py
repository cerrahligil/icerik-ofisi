"""Ozgun fon muzigi (telifsiz, tamamen uretilir): sicak dolgu + yumusak piyano + yanki. fon(sure, sr) -> tek kanal, rms 1'e olcekli."""
import numpy as np
def fon(T,SR=48000,bpm=66,tohum=7):
    N=int((T+4)*SR);y=np.zeros(N);rn=np.random.default_rng(tohum);bt=60/bpm;F=lambda n:440*2**((n-69)/12)
    AK=[(45,[57,60,64,71]),(41,[57,60,65,67]),(48,[55,60,64,71]),(43,[55,59,62,69])];MZ=[[76,None,72,71],[72,None,69,None],[71,67,None,64],[67,None,71,74],[76,79,None,71],[72,None,76,None],[74,71,None,67],[71,None,67,None]]
    def koy(t,s,g):i=int(t*SR);s=s[:max(0,N-i)];y[i:i+len(s)]+=s*g
    def piyano(n,L=3.2):
        f=F(n);t=np.arange(int(L*SR))/SR;s=sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*t)*a*np.exp(-t*(1.1+.75*k)) for k,a in((1,1),(2,.38),(3,.14),(4,.05)));return s*np.minimum(1,t/.012)*np.minimum(1,(L-t)/.3)
    def dolgu(n,L):t=np.arange(int(L*SR))/SR;f=F(n);return sum(np.sin(2*np.pi*f*q*t+rn.uniform(0,6))*a for q,a in((.997,.5),(1,.6),(1.003,.5),(2.001,.12)))*np.sin(np.clip(np.minimum(t/1.4,(L-t)/1.4),0,1)*np.pi/2)**2
    o=0
    while o*4*bt<T:
        t=o*4*bt;b,A=AK[o%4]
        for n in A[:3]:koy(t,dolgu(n,4*bt+1.4),.055)
        koy(t,dolgu(b,4*bt+1.2),.11);koy(t,piyano(b,4),.16)
        for i,n in enumerate((A[0],A[1],A[2],A[3],A[2],A[1])):koy(t+(i+1)*bt*.5+rn.uniform(-.012,.012),piyano(n),.085*rn.uniform(.8,1.1))
        if o>=1:
            for i,n in enumerate(MZ[o%8]):
                if n:koy(t+i*bt+rn.uniform(0,.018),piyano(n,3.6),.13*rn.uniform(.85,1.1))
        o+=1
    n=int(2.2*SR);ir=rn.standard_normal(n)*np.exp(-np.arange(n)/SR*2.6);ir=np.convolve(ir,np.hanning(24)/12,'same');ir[:int(.018*SR)]=0;K=1<<int(np.ceil(np.log2(N+n)));R=np.fft.irfft(np.fft.rfft(y,K)*np.fft.rfft(ir,K),K)[:N];y=y+R/R.std()*y.std()*.42;y=y[:int(T*SR)]
    f=int(1.2*SR);y[:f]*=np.linspace(0,1,f)**.6;f=int(1.6*SR);y[-f:]*=np.linspace(1,0,f)**1.4;return y/np.sqrt((y**2).mean())

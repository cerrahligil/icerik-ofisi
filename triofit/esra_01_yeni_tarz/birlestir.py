import sys,subprocess,numpy as np
SR=48000;rd=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4').astype(float)
x,y=rd(sys.argv[1]),rd(sys.argv[2]);FR=np.fft.rfftfreq(4096,1/SR)
def T(z):
    k=np.array([np.abs(np.fft.rfft(z[i:i+4096]*np.hanning(4096)))**2 for i in range(0,len(z)-4096,2048)]);e=k.sum(1);return k[e>np.percentile(e,50)].mean(0)
B=[90,180,350,700,1400,2800,5600,9000];b=lambda t:np.array([10*np.log10(t[(FR>=f/1.41)&(FR<f*1.41)].mean()) for f in B])
d=b(T(x[int(10.12*SR):int(27.8*SR)]))-b(T(y[int(1.2*SR):int(7.2*SR)]));o=d[1:6].mean();eq=np.clip(d-o,-6,6);F=np.fft.rfftfreq(len(y),1/SR)
y=np.fft.irfft(np.fft.rfft(y)*10**((o+np.interp(np.log(np.maximum(F,20)),np.log(B),eq))/20),len(y))
z=np.concatenate([x[:int(22.3*SR)],y[int(1.0*SR):int(7.5*SR)],x[int(28.35*SR):]])
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-',sys.argv[3]],input=z.astype('f4').tobytes());print(len(z)/SR)

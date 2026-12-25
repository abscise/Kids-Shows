# room tone for the pause after "respira", built from the quiet part of clip B
import subprocess,numpy as np,wave
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','1.93','-t','0.2','-i','clip-B.mp4','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
rng=np.random.default_rng(3); n=2400; w=np.hanning(n); o=np.zeros(48000)
for p in range(0,len(o)-n,n//2): i=rng.integers(0,len(x)-n); o[p:p+n]+=x[i:i+n]*w
o*=np.sqrt((x**2).mean()/(o[n:-2*n]**2).mean())
f=wave.open('m-room.wav','wb'); f.setparams((1,2,48000,0,'NONE','')); f.writeframes((o*32767).astype(np.int16).tobytes()); f.close()

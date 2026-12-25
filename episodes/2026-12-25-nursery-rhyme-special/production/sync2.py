# careful sync: compares the loudness changes of the clip sound and the song, within 0.45 s
import subprocess,numpy as np
S={1:0,2:5.58,3:10.63,4:16.83,5:21.52,6:24.45,7:27.6,8:35.06,9:43.28,11:53.24,12:60.28,13:69.6,14:76.4}
def L(f,*a):
    r=subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(r,'<i2').astype(float)
def F(x):
    n=512;h=160; w=np.hanning(n); m=np.array([np.abs(np.fft.rfft(x[i:i+n]*w))[:200] for i in range(0,len(x)-n,h)])
    m=np.log1p(m); d=np.maximum(np.diff(m,axis=0),0); d=d.reshape(len(d),20,10).sum(2); return d-d.mean(0)
song=F(L('song.wav'))
import sys
ks=[int(k) for k in sys.argv[1:]] or S
S[10]=47.37
for k in ks:
    a=F(L(f'c{k}.mp4')); s=int(round(S[k]*100)); R=[]
    for o in range(-45,46):
        i0=max(0,-(s+o)); b=song[s+o+i0:s+o+len(a)]; c=a[i0:i0+len(b)]
        R.append((float((b*c).sum()/np.sqrt((b*b).sum()*(c*c).sum())),o/100))
    R.sort(reverse=True); top=R[0]; second=next(r for r in R if abs(r[1]-top[1])>.05)
    print(k,'offset %.2f  match %.2f   next best %.2f at %.2f'%(top[1],top[0],second[0],second[1]))

import subprocess,numpy as np,sys
def L(f,*a):
    r=subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(r,'<i2').astype(float)
clip,start,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
a=L(clip); b=L('song.wav','-ss',str(max(0,start-1)),'-t',str(dur+2))
pre=min(1,start)
n=len(a)+len(b); c=np.fft.irfft(np.fft.rfft(b,n)*np.conj(np.fft.rfft(a,n)),n)
i=int(np.argmax(np.abs(c))); i=i-n if i>n/2 else i
print(clip,'offset vs song %.3fs'%(i/8000-pre),'strength %.2f'%(abs(c).max()/np.linalg.norm(a)/np.linalg.norm(b[max(0,i):max(0,i)+len(a)])))

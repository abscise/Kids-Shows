import numpy as np, wave
SR=44100; rng=np.random.default_rng(7)
def hz(n): return 440*2**((n-69)/12)
def env(n,a,r,s=.8,d=.08):
    e=np.ones(n)*s; A=min(int(a*SR),n); e[:A]=np.linspace(0,1,A); D=min(int(d*SR),n-A); e[A:A+D]=np.linspace(1,s,D); R=min(int(r*SR),n); e[-R:]*=np.linspace(1,0,R)**1.3; return e
def tone(f,d,amps,a,r,vib=0,bend=0,s=.8):
    n=int(d*SR); t=np.arange(n)/SR; fr=f*(1+vib*np.sin(2*np.pi*5.4*t)*np.clip(t/.25,0,1))*(1+bend*np.sin(2*np.pi*3*t)); ph=2*np.pi*np.cumsum(fr)/SR
    o=sum(A*np.sin((k+1)*ph+k*.3) for k,A in enumerate(amps) if f*(k+1)<15000); return o*env(n,a,r,s)/sum(amps)
def trumpet(m,d,v=1): 
    f=hz(m); x=tone(f,d,[1,.95,.85,.65,.5,.36,.25,.17,.11,.07],.03,.07,.005); y=tone(f*1.004,d,[1,.8,.5,.25],.04,.07,.005); return v*(x*.75+y*.35)
def tuba(m,d,v=1,bend=0): return v*tone(hz(m),d,[1,.75,.42,.22,.12,.06],.025,.1,.002,bend,.75)
def accord(m,d,v=1):
    f=hz(m); return v*.5*(tone(f*.997,d,[1,.5,.6,.3,.35,.2,.15],.02,.05,0,0,.9)+tone(f*1.004,d,[1,.5,.6,.3,.35,.2,.15],.02,.05,0,0,.9))
def pluck(m,d,v=1):
    f=hz(m); N=int(SR/f); n=int(d*SR); b=rng.uniform(-1,1,N); b=(b+np.roll(b,1)+np.roll(b,2))/3; o=np.empty(n)
    for i in range(0,n,N):
        k=min(N,n-i); o[i:i+k]=b[:k]; b=.994*.5*(b+np.roll(b,1))
    o[-400:]*=np.linspace(1,0,400); return v*o*1.6
def shaker(d,v=1): n=int(d*SR); x=np.diff(rng.normal(size=n+1)); return v*.25*x*np.exp(-np.arange(n)/(.02*SR))
def clap(v=1): n=int(.12*SR); return v*.5*rng.normal(size=n)*np.exp(-np.arange(n)/(.018*SR))
def click(v=1,big=False):
    n=int((.5 if big else .09)*SR); t=np.arange(n)/SR
    if big: o=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in[(180,1,.05),(620,.7,.09),(1430,.6,.14),(2710,.5,.1),(4180,.35,.07)])+rng.normal(size=n)*np.exp(-t/.006)*1.5; o2=np.zeros(n);s=int(.07*SR);o2[s:]=o[:-s]*.45; return v*(o+o2)*.4
    return v*.35*(np.sin(2*np.pi*1150*t)*np.exp(-t/.012)+.7*np.sin(2*np.pi*420*t)*np.exp(-t/.02)+rng.normal(size=n)*np.exp(-t/.003))
class Mix:
    def __init__(s,d): s.b=np.zeros(int((d+1.5)*SR)); s.d=d
    def add(s,t,x):
        i=int(t*SR); 
        if i>=len(s.b): return
        x=x[:len(s.b)-i]; s.b[i:i+len(x)]+=x
    def out(s,name,rev=.18,peak=.7,tail=0):
        n=int(1.1*SR); ir=rng.normal(size=n)*np.exp(-np.arange(n)/(.28*SR)); ir/=np.sqrt((ir**2).sum())
        L=len(s.b)+n; w=np.fft.irfft(np.fft.rfft(s.b,L)*np.fft.rfft(ir,L),L)[:len(s.b)]
        ir2=np.roll(ir,173); w2=np.fft.irfft(np.fft.rfft(s.b,L)*np.fft.rfft(ir2,L),L)[:len(s.b)]
        st=np.stack([s.b+rev*w,s.b+rev*w2],1)[:int((s.d+tail)*SR)]; f=int(.03*SR); st[-f:]*=np.linspace(1,0,f)[:,None]
        st=np.tanh(st/np.abs(st).max()*1.2); st*=peak/np.abs(st).max()
        with wave.open(name,'wb') as h: h.setnchannels(2);h.setsampwidth(2);h.setframerate(SR);h.writeframes((st*32767).astype('<i2').tobytes())
# melody shared by both versions (G major, original), in beats of 3/4
MEL=[(0,1.5,74),(1.5,.5,71),(2,1,67),(3,2,69),(5,1,72),(6,1.5,71),(7.5,.5,74),(8,1,79),(9,2,76),(11,1,74),
     (12,1,72),(13,1,76),(14,1,72),(15,1.5,71),(16.5,.5,67),(17,1,74),(18,1,69),(19,1,71),(20,1,66),(21,2.5,67)]
CH=[(43,(59,62,67)),(38,(57,60,66)),(43,(59,62,67)),(36,(60,64,67)),(36,(60,64,69)),(43,(59,62,67)),(38,(57,60,66)),(43,(59,62,67))]
def waltz(name,d,bpm=168):
    q=60/bpm; m=Mix(d)
    for b,l,n in MEL: m.add(b*q,accord(n,l*q*.95,.55)); m.add(b*q,pluck(n+12 if n<72 else n,.5,.18))
    for i,(r,c) in enumerate(CH):
        m.add(i*3*q,tuba(r,q*.85,.8))
        for k in(1,2):
            for n in c: m.add((i*3+k)*q,pluck(n,q*1.1,.2))
            m.add((i*3+k)*q,shaker(.08,.5))
    m.out(name,tail=.5)
def chase(name,d,bpm=276):
    q=60/bpm; m=Mix(d); n8=int(d/q)+1
    for rep in range(3):
        o=rep*24
        for b,l,n in MEL:
            m.add((o+b)*q,trumpet(n+(2 if rep==1 else 0),l*q*.92,.6)); m.add((o+b)*q,trumpet(n-(3 if n%12 in(7,2) else 4)+(2 if rep==1 else 0),l*q*.92,.3))
        for i,(r,c) in enumerate(CH):
            s=2 if rep==1 else 0; m.add((o+i*3)*q,tuba(r+s,q*1.1,.9))
            for k in(1,2):
                for n in c: m.add((o+i*3+k)*q,pluck(n+s,q,.22))
                m.add((o+i*3+k)*q,shaker(.08,.9)); 
            m.add((o+i*3+2)*q,clap(.35))
    m.out(name,tail=0)
def note(name):
    m=Mix(1.1); m.add(0,trumpet(67,.12,.7)); m.add(.13,trumpet(74,.75,.9)); m.add(.13,trumpet(71,.75,.4)); m.add(.13,tuba(43,.6,.5)); m.out(name)
def steps(name,times,d):
    P=[43,45,42,44,40,43,41,44,39,42,40,38,43,37]; m=Mix(d)
    for i,t in enumerate(times): m.add(t,tuba(P[i%len(P)],.3,.9,.03))
    m.out(name,rev=.1)
def ratchet(name,times,d,v=1):
    m=Mix(d)
    for t in times: m.add(t,click(v)); m.add(t+.045,click(v*.5))
    m.out(name,rev=.12,peak=.6)
def bar(name): m=Mix(.8); m.add(0,click(1,True)); m.out(name,rev=.1,peak=.95)
if __name__=='__main__':
    waltz('m-waltz.wav',8.4); chase('m-chase.wav',7.6); note('m-note.wav'); steps('m-steps.wav',np.arange(0,5.5,.42),5.6); ratchet('m-ratchet.wav',np.arange(0,6,.36),6); bar('m-bar.wav')

import subprocess,sys,os,json
D=sys.argv[1] if len(sys.argv)>1 else 'clip-D3.mp4'; Dend=float(sys.argv[2]) if len(sys.argv)>2 else 6.4
FULL=None
GA,GB,GG,GW,GE=[float(x) for x in os.environ['G'].split(',')]  # clip G: start, end, gain, speech start, speech end
# name, source, start, end, crop(w,h,x,y as fractions), gain dB
SEG=[('hook','clip-C.mp4',0,2.8,FULL,-2),('card',None,0,1.15,None,0),
('brag','clip-A.mp4',0,2.767,FULL,3),('calm','clip-A.mp4',2.767,4.6,FULL,3),('ask','clip-A.mp4',4.6,6.067,FULL,3),('por','clip-G.mp4',GA,GB,FULL,GG),
('rule1','clip-B.mp4',0,2.04,FULL,6),('rule2','clip-B.mp4',3.28,4.5,(.74,.74,.05,.2),6),('look','clip-B.mp4',4.5,8,FULL,4),
('face','clip-C.mp4',1.8,2.95,FULL,-2),('drop','clip-C.mp4',3.5,10,FULL,-2),
('exit',D,.6,Dend,FULL,6),
('sit','clip-E.mp4',0,1.98,(.575,.575,.2,.0),3),('bar','clip-F.mp4',.25,1.75,FULL,-4),('brave','clip-E.mp4',2.9,6.97,FULL,3)]
# extra quiet time after a line: the picture after `from` plays slower, the voice is untouched
EXT={'calm':(4.52,.2),'ask':(5.76,.15),'rule1':(1.85,.45)}
HOLD=1.0
os.makedirs('seg',exist_ok=True); T={}; t=0
FMT='setsar=1,fps=30,format=yuv420p'
procs=[]
for n,src,a,b,c,g in SEG:
    d=round((b-a)*30)/30; T[n]=(t,a,d)
    out=f'seg/{n}.mkv'; enc=['-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le','-ar','48000','-ac','2']
    if src is None:
        cmd=['ffmpeg','-v','error','-y','-ss','0.2','-i','clip-A.mp4','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-vf',"select='eq(n,0)',loop=-1:1,setpts=N/30/TB,scale=1080:1920,gblur=sigma=28,eq=brightness=-0.22:saturation=0.9,"+FMT,'-t',f'{d:.4f}',*enc,out]
    else:
        v=''
        if c: v=f'crop=iw*{c[0]}:ih*{c[1]}:iw*{c[2]}:ih*{c[3]},'
        hold=HOLD if n=='brave' else 0
        x=0
        if n in EXT:
            f,x=EXT[n]; f-=a; k=(d-f+x)/(d-f); v+=f"setpts='if(lt(T,{f:.3f}),PTS,({f:.3f}+(T-{f:.3f})*{k:.4f})/TB)',"
        v+='scale=1080:1920:flags=lanczos,unsharp=5:5:0.45:5:5:0,'
        if hold: v+=f'tpad=stop_mode=clone:stop_duration={hold},'
        d2=round((d+hold+x)*30)/30
        cmd=['ffmpeg','-v','error','-y','-ss',f'{a}','-t',f'{d:.4f}','-i',src,'-vf',v+FMT,'-af',f'aresample=48000,volume={g}dB,afade=t=in:d=0.015,afade=t=out:st={d-.03:.3f}:d=0.03,apad','-t',f'{d2:.4f}',*enc,out]; d=d2
    procs.append(subprocess.Popen(cmd)); t+=d
assert all(p.wait()==0 for p in procs)
TOTAL=t
open('seg/list.txt','w').write(''.join(f"file '{n}.mkv'\n" for n,*_ in SEG))
def at(n,src): return T[n][0]+src-T[n][1]
S=lambda n:T[n][0]
CAP=[(at('brag',.3),at('brag',2.75),'Está... muy alto.',"It's... really high."),
(at('calm',2.85),at('ask',4.6)-.05,"Tranquilo. I'll take care of you.",'Tranquilo. Yo te cuido.'),
(at('ask',4.65),at('por',GA)-.05,'¿Y si te mareas?','What if you get dizzy?'),
(at('por',GW-.05),at('por',GE+.35),'¿Mareada, yo? Por favor.','Dizzy? Me? Please.'),
(at('rule1',.0),at('rule1',2.35),'Rule number one: respira.','Regla número uno: respira.'),
(at('rule2',3.3),at('look',5.1),'Never look d...','Nunca mires ab...'),
(at('drop',5.1),at('drop',6.8),'¡Wuuujuuu!','Woohoo!'),
(at('exit',1.2),at('exit',2.4),'Easy.','Fácil.'),
(at('sit',.2),at('sit',1.96),'¿Ves? Perfect.','See? Perfect.'),
(at('brave',3.0),at('brave',5.35),'¿Otra vez? ¡Qué valiente!',"Again? You're so brave!"),
(at('brave',5.95),TOTAL-.25,'Ay, no.','Oh, no.')]
POS=lambda x: '{\\an5\\pos(540,1010)}' if x.startswith('¿Ves') else ''
def ts(x): x=max(x,0); return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,FeriaCap,82,&H00FFFFFF,&H00201018,&H80000000,0,1,6,2,2,165,165,440,1
Style: Card,FeriaCap,104,&H00FFFFFF,&H00201018,&H80000000,0,1,6,3,5,150,150,0,1
[Events]
Format: Layer,Start,End,Style,MarginL,MarginR,MarginV,Text
"""
ass+=f"Dialogue: 0,{ts(S('card'))},{ts(S('card')+1.15)},Card,0,0,0,Cinco minutos antes\\N{{\\fs72\\c&H66D9FF&}}Five minutes earlier\n"
for a,b,x,y in CAP: ass+=f'Dialogue: 0,{ts(a)},{ts(b)},Cap,0,0,0,{POS(x)}{x}\\N{{\\fs62\\c&H66D9FF&}}{y}\n'
open('caps.ass','w').write(ass)
bar=S('bar')+float(os.environ.get('BAR','.55'))
# music and effects: file, start, gain dB, length, fadeout
MUS=[('m-room.wav',S('rule1')+1.98,8,.55,.05),('m-note.wav',S('card')+.02,-5,1.2,.1),('m-waltz.wav',S('brag')+.05,-15,S('rule1')-S('brag')+.3,.6),
('m-chase.wav',S('drop')-.02,-7.5,6.5,.12),('m-steps.wav',at('exit',float(os.environ.get('STEP','1.5'))),-9,Dend-float(os.environ.get('STEP','1.5')),.1),
('m-bar.wav',bar,-3,1.2,.2),('m-ratchet.wav',TOTAL-1.5,-9,1.5,.05)]
inp=[];fc=[];lab=[]
for i,(f,s,g,l,fo) in enumerate(MUS):
    inp+=['-i',f]; fc.append(f"[{i+1}:a]aresample=48000,atrim=0:{l:.3f},afade=t=out:st={l-fo:.3f}:d={fo},volume={g}dB,adelay={int(s*1000)}:all=1[m{i}]"); lab.append(f'[m{i}]')
fc.append('[0:a]acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5[nat]')
fc.append('[nat]'+''.join(lab)+f'amix=inputs={len(MUS)+1}:normalize=0,alimiter=limit=0.9[mix]')
fc.append('[0:v]ass=caps.ass:fontsdir=font[v]')
base=['ffmpeg','-v','error','-y','-f','concat','-i','seg/list.txt',*inp,'-filter_complex']
subprocess.run(base+[';'.join(fc[:-1]),'-map','[mix]','mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):r.rindex('}')+1]); print({k:j[k] for k in('input_i','input_tp','input_lra')})
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','seg/list.txt','-i','mix.wav','-filter_complex',f'[0:v]ass=caps.ass:fontsdir=font[v];[1:a]{ln},aresample=48000[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','18','-profile:v','high','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{TOTAL:.3f}','la-feria.mp4'],check=True)
print('total',TOTAL,{k:round(v[0],2) for k,v in T.items()})

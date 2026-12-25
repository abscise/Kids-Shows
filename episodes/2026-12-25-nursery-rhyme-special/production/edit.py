"""Builds the film: python3 edit.py OUT.mp4 (run in the folder with c*.mp4, song.wav)"""
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
OFF8=float(sys.argv[2]) if len(sys.argv)>2 else 0
FPS=24; END=82.4
# start in film, clip, position inside the clip
T=[(0,'c1',0),(5.58,'c2',0),(11.46,'c3',.87),(16.83,'c4',0),(21.44,'c5',.06),(24.42,'c6',0),(27.84,'c7',.24),(35.06,'c1',.05),
(36.24,'c8',max(0,-OFF8)),(43.28,'c9',.03),(47.85,'c10',.36),(52.55,'c11',0),(60.50,'c12',.26),(69.72,'c13',.39),(77.15,'c14',.62)]
fr=[round(t[0]*FPS) for t in T]+[round(END*FPS)]
def cut(i):
    _,c,p=T[i]; n=fr[i+1]-fr[i]; v=f'trim=start={p},setpts=PTS-STARTPTS'
    if i==7: v=f'trim=start={p},setpts=1.35*(PTS-STARTPTS)'  # stay on his sleeping face
    if c=='c11':  # slower waking, so his mouth opens on "Cuatro"
        v='split[a][b];[a]trim=0:1.32,setpts=1.5*(PTS-STARTPTS),minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc[a1];[b]trim=start=1.32,setpts=PTS-STARTPTS[b1];[a1][b1]concat=n=2'
    v+=f',fps={FPS},scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p'
    subprocess.run(['ffmpeg','-v','error','-y','-i',c+'.mp4','-filter_complex',f'[0:v]{v}[o]','-map','[o]','-an','-c:v','libx264','-preset','veryfast','-crf','14','-frames:v',str(n),f'p{i:02d}.mp4'],check=True)
# sing-along words: (word, start) ... end of line
L=[
("¡Uno,|3.15 dos,|3.82 tres,|4.36 cuatro!|4.92",5.55),("¡Despierta,|7.78 Piloncito!|9.72",11.3),
("Good|11.70 morning,|12.0 sun!|12.57 /¡Buenos|13.21 días!|13.73",14.25),("The|14.29 band|14.43 is|14.77 /here|14.94 to|15.56 play!|15.82",16.7),
("But|17.12 Piloncito's|17.33 /sleeping,|18.33",19.08),("he|19.13 could|19.39 sleep|19.59 /all|20.31 day!|20.87",21.4),
("¡Uno!|21.47 One!|22.03 /I|22.47 clap|22.65 my|22.93 paws!|23.16",23.5),("Clap,|23.55 clap!|24.0",24.42),
("¡Dos!|24.47 Two!|24.97 /I|25.42 jump|25.58 up|25.84 high!|26.04",26.42),("Jump,|26.47 jump!|26.93",27.7),
("¡Despierta,|27.88 Piloncito!|28.58",29.9),("Wake|29.98 up,|30.36 wake|30.86 up!|31.33",32.4),
("¡Despierta,|32.59 Piloncito!|33.29",34.6),("Wake|34.69 up,|35.08 wake|35.58 up!|36.05",36.4),
("Clap,|36.45 clap!|36.80 /Jump,|37.05 jump!|37.35",37.62),("¡Buenos|37.65 días!|38.05 /Hi,|38.40 hi,|38.65 hi!|38.94",39.5),
("¡Despierta,|39.63 Piloncito!|40.33",41.65),("Wake|41.74 up,|42.12 wake|42.62 up!|43.10",44.0),
("¡Tres!|44.39 Three!|44.98 /I|45.36 wiggle,|45.60 wiggle!|46.03",46.7),("Wiggle,|46.76 wiggle!|47.22",47.8),
("Shhh...|47.89 look!|49.0",49.75),("His|49.88 tail|50.14 is|50.51 tapping!|50.82",51.45),("Tap,|51.52 tap,|52.0 tap!|52.34",52.52),
("¡Cuatro!|52.57 Four!|53.10",54.4),("I|54.62 stretch|54.83 up|55.26 tall...|55.52",57.0),("Good|57.30 morning!|57.78",59.2),("I|59.28 love|59.57 you|59.89 all!|60.19",60.55),
("¡Ya|60.61 despertó|60.98 Piloncito!|62.01",63.3),("He's|63.38 up,|63.80 he's|64.33 up!|64.77",65.15),
("¡Ya|65.24 despertó|65.70 Piloncito!|66.65",67.95),("He's|68.04 up,|68.45 he's|68.97 up!|69.41",69.75),
("Clap,|69.80 clap!|70.17 /Jump,|70.42 jump!|70.72",70.98),("Wiggle,|71.02 wiggle!|71.34 /Stretch!|71.60",72.2),
("¡Ya|72.27 despertó|72.66 Piloncito!|73.69",74.9),("He's|75.0 up,|75.41 he's|75.94 up!|76.44",77.1),
("¡Otra|77.31 vez!|77.61",78.7),("One|78.83 more|79.13 time?|79.43",79.92),("Shhh...|79.98 buenas|80.88 noches.|81.27",82.35)]
ts=lambda s:f"{int(s//3600)}:{int(s//60%60):02d}:{s%60:05.2f}"
def ass():
    o="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: S,FeriaCap,94,&H0032D7FF,&H00FFFFFF,&H00381428,&H80000000,0,0,0,0,100,100,0,0,1,9,3,2,165,165,415,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    first=lambda l:max(0,float(l.split(' ')[0].split('|')[1])-.08)
    for k,(line,e) in enumerate(L):
        if k+1<len(L): e=min(e,first(L[k+1][0]))  # never two lines at once
        w=[x.split('|') for x in line.split(' ')]; w=[(a,float(b)) for a,b in w]; s=max(0,w[0][1]-.08); t='{\\k8}'
        for i,(a,b) in enumerate(w):
            n=w[i+1][1] if i+1<len(w) else e
            t+=f"{{\\k{round((n-b)*100)}}}{a.lstrip('/')} " if a[0]!="/" else f"\\N{{\\k{round((n-b)*100)}}}{a[1:]} "
        o+=f"Dialogue: 0,{ts(s)},{ts(e)},S,,0,0,0,,{t.strip()}\n"
    open('lyrics.ass','w').write(o)
if __name__=='__main__':
    ass()
    with ThreadPoolExecutor(4) as x: list(x.map(cut,[i for i in range(len(T)) if '--join' not in sys.argv]))
    open('list.txt','w').write(''.join(f"file 'p{i:02d}.mp4'\n" for i in range(len(T))))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i','song.wav','-vf','ass=lyrics.ass:fontsdir=../feria/font','-af','volume=2.4dB,alimiter=limit=0.82:level=disabled','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',str(END),'-movflags','+faststart',sys.argv[1]],check=True)

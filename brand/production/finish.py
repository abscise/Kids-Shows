"""Final files: avatar crop, banner with the name, and previews of how the apps show them."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
F='../feria/font/FeriaCap.ttf'
a=Image.open('avatar-a5.png').convert('RGB'); k=a.width/800
av=a.crop([round(v*k) for v in (28,33,752,757)]).resize((1600,1600),Image.LANCZOS); av.save('Patitas-Del-Rancho-avatar.jpg',quality=95)
b=Image.open('banner-w2.png').convert('RGB').resize((2560,1440),Image.LANCZOS)
src=Image.open('banner-a3.png').convert('RGB').resize((1290,720),Image.LANCZOS)
# put the sharp friends back exactly where they were
x0,y0,x1,y1=225,128,1085,425
best=None; g=np.asarray(b.convert('L'),float); s=np.asarray(src.convert('L'),float)[y0:y1:3,x0:x1:3]
for dy in range(-14,15):
    for dx in range(-14,15):
        e=np.abs(g[377+y0+dy:377+y1+dy:3,635+x0+dx:635+x1+dx:3]-s).mean()
        if best is None or e<best[0]: best=(e,dx,dy)
print('match',best)
m=Image.new('L',(1290,720),0); ImageDraw.Draw(m).rectangle((x0+14,y0+14,x1-14,y1-14),fill=255); m=m.filter(ImageFilter.GaussianBlur(9))
b.paste(src,(635+best[1],377+best[2]),m)
d=ImageDraw.Draw(b); f=ImageFont.truetype(F,96); t='Patitas Del Rancho'
bb=d.textbbox((1280,0),t,font=f,anchor='mt'); print('name width',bb[2]-bb[0])
d.text((1280,869),t,font=f,anchor='mm',fill='#B3176B',stroke_width=8,stroke_fill='#FFF6E0')
b.save('Patitas-Del-Rancho-youtube-banner.jpg',quality=93)
# previews
p=Image.new('RGB',(1600,1350),'white')
p.paste(b.crop((0,509,2560,932)).resize((1600,264)),(0,0))      # computer
p.paste(b.crop((507,509,2053,932)).resize((800,219)),(0,290))   # phone
p.paste(b.resize((1600*50//100,450)),(800,290))                 # TV
x=0
for n in (500,196,98,48):
    c=av.resize((n,n),Image.LANCZOS); mm=Image.new('L',(n*4,n*4),0); ImageDraw.Draw(mm).ellipse((0,0,n*4,n*4),fill=255); p.paste(c,(x+20,780),mm.resize((n,n))); x+=n+30
p.save('preview.png')

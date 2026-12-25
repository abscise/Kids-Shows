"""Cover: a frame of shot 7 with the title. python3 cover.py FRAME OUT FONT"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
f,o,ft=sys.argv[1:]
im=ImageEnhance.Color(Image.open(f).convert('RGB').resize((1080,1920),Image.LANCZOS)).enhance(1.08)
d=ImageDraw.Draw(im)
def line(t,y,s,c):
    F=ImageFont.truetype(ft,s)
    for dx,dy in ((0,8),(0,0)): d.text((540+dx,y+dy),t,font=F,anchor='mm',fill='#381428' if dy else c,stroke_width=16,stroke_fill='#381428')
    d.text((540,y),t,font=F,anchor='mm',fill=c)
line('¡Despierta,',305,140,'#FFFFFF'); line('Piloncito!',450,160,'#FFD732')
line('Wake up, wake up!',1600,82,'#FFFFFF')
im.save(o,quality=92)

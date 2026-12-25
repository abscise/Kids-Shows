"""Puts the 3D lettering onto the finished banner. Run after finish.py."""
from PIL import Image,ImageDraw,ImageFilter
b=Image.open('Patitas-Del-Rancho-youtube-banner.jpg').convert('RGB')
s=Image.open('sign3d.png').convert('RGB').resize((1280,720),Image.LANCZOS)
m=Image.new('L',(1280,720),0); ImageDraw.Draw(m).rectangle((118,335,1168,470),fill=255); m=m.filter(ImageFilter.GaussianBlur(4))
b.paste(s,(640,480),m); b.save('Patitas-Del-Rancho-youtube-banner-3d.jpg',quality=94)
o=Image.new('RGB',(1546,1130),'white'); o.paste(b.crop((507,509,2053,932)),(0,0)); o.paste(b.crop((640,740,1920,1060)).resize((1546,386)),(0,440)); o.paste(b.crop((0,509,2560,932)).resize((1546,255)),(0,850)); o.save('preview-3d.jpg',quality=92)

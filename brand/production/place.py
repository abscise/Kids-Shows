"""Places each 3D sign style into the banner and builds a comparison sheet."""
from PIL import Image,ImageDraw,ImageFilter,ImageFont
b0=Image.open('Patitas-Del-Rancho-youtube-banner.jpg').convert('RGB'); F='../feria/font/FeriaCap.ttf'
o=Image.new('RGB',(1546,1500),'white'); d=ImageDraw.Draw(o); f=ImageFont.truetype(F,40)
for i,(k,n) in enumerate([('fiesta','A. Fiesta'),('rustic','B. Rustic'),('gold','C. Golden glow')]):
    s=Image.open(f'sign-{k}.png').convert('RGB').resize((1280,720),Image.LANCZOS)
    m=Image.new('L',(1280,720),0); ImageDraw.Draw(m).rectangle((60,300,1220,640),fill=255); m=m.filter(ImageFilter.GaussianBlur(5))
    b=b0.copy(); b.paste(s,(640,480),m); b.save(f'banner-{k}.jpg',quality=94)
    d.text((10,i*500+8),n,font=f,fill='#381428'); o.paste(b.crop((507,509,2053,932)),(0,i*500+62))
o.save('sign-options.jpg',quality=92)

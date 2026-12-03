from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
W,H=1080,1350
BG='#4B1F68'; Y='#FFD15D'; P='#F19B70'; L='#D0B7EF'; FB='#413080'
im=Image.new('RGB',(W,H),BG)
# soft glow layer
glow=Image.new('RGB',(W,H),(0,0,0))
g=ImageDraw.Draw(glow)
n=8; gap=96; x0=W//2-gap*(n-1)//2
base=560; ch=150; cw=34; fy=base-ch
for i in range(n):
    cx=x0+i*gap
    g.ellipse([cx-70,fy-110,cx+70,fy+30],fill=(120,90,40))
glow=glow.filter(ImageFilter.GaussianBlur(40))
im=Image.blend(im,Image.new('RGB',(W,H),BG),0)
from PIL import ImageChops
im=ImageChops.add(im,glow)
d=ImageDraw.Draw(im)
# small sparkle dots
import random; random.seed(4)
for _ in range(40):
    x=random.randint(40,W-40); yy=random.randint(60,330)
    r=random.choice([2,2,3,4]); d.ellipse([x-r,yy-r,x+r,yy+r],fill=random.choice([L,Y,'#8E6BB5']))
for i in range(n):
    cx=x0+i*gap
    col=L if i%2==0 else P
    d.rounded_rectangle([cx-cw//2,fy,cx+cw//2,base],radius=8,fill=col)
    d.line([cx,fy-4,cx,fy-14],fill='#2A1240',width=4)
    # flame: outer teardrop
    d.ellipse([cx-17,fy-62,cx+17,fy-14],fill=P)
    d.polygon([(cx-15,fy-44),(cx,fy-92),(cx+15,fy-44)],fill=P)
    d.ellipse([cx-11,fy-50,cx+11,fy-18],fill=Y)
    d.polygon([(cx-9,fy-38),(cx,fy-72),(cx+9,fy-38)],fill=Y)
    d.ellipse([cx-5,fy-34,cx+5,fy-20],fill='#FFF3C4')
# base line
d.rounded_rectangle([x0-60,base,x0+gap*(n-1)+60,base+14],radius=7,fill=Y)
def ft(n,s): return ImageFont.truetype(F+n,s)
def ctext(t,f,y,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
ctext('Happy',ft('InterDisplay-ExtraBold.otf',120),640,'white')
ctext('Hanukkah',ft('InterDisplay-ExtraBold.otf',150),770,Y)
ctext('Wishing you light, warmth and joy',ft('Inter-Medium.otf',42),970,L)
ctext('with family and friends.',ft('Inter-Medium.otf',42),1022,L)
ctext('From all of us at Creditt',ft('Inter-SemiBold.otf',34),1100,P)
# footer
d.rectangle([0,1190,W,H],fill=FB)
logo=Image.open('brand/creditt/creditt-logo-light-text.png').convert('RGBA')
lh=70; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
im.paste(logo,(60,1190+(160-lh)//2),logo)
f1=ft('Inter-Bold.otf',34); f2=ft('Inter-Medium.otf',24)
t='creditt.com.au'; d.text((W-60-d.textlength(t,font=f1),1222),t,font=f1,fill='white')
t='Sydney-based · Helping Australians nationwide'; d.text((W-60-d.textlength(t,font=f2),1276),t,font=f2,fill=L)
im.save('posts/2026-12/04-hanukkah-holiday.jpg',quality=92)

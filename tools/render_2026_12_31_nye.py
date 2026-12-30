from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, random
F='/usr/share/fonts/opentype/inter/'
W,H=1080,1350
BG='#4B1F68'; Y='#FFD15D'; P='#F19B70'; L='#D0B7EF'; FB='#413080'
im=Image.new('RGB',(W,H),BG)
# fireworks bursts: (cx, cy, radius, colour, rays)
bursts=[(250,230,150,Y,16),(800,190,130,P,14),(560,420,105,L,12),(110,500,70,P,10),(980,480,80,Y,10)]
glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
for x,y,r,c,n in bursts: g.ellipse([x-r*0.7,y-r*0.7,x+r*0.7,y+r*0.7],fill=(55,40,40))
glow=glow.filter(ImageFilter.GaussianBlur(50)); im=ImageChops.add(im,glow)
d=ImageDraw.Draw(im)
random.seed(31)
for _ in range(50):
    x=random.randint(20,W-20); yy=random.randint(20,580)
    r=random.choice([2,2,3]); d.ellipse([x-r,yy-r,x+r,yy+r],fill=random.choice([L,'#8E6BB5',Y]))
for x,y,r,c,n in bursts:
    for i in range(n):
        a=i*2*math.pi/n + 0.2
        r0=r*0.28; r1=r*0.82
        d.line([x+r0*math.cos(a),y+r0*math.sin(a),x+r1*math.cos(a),y+r1*math.sin(a)],fill=c,width=5)
        dx,dy=x+r*math.cos(a),y+r*math.sin(a); d.ellipse([dx-6,dy-6,dx+6,dy+6],fill=c)
        a2=a+math.pi/n; dx,dy=x+r*0.6*math.cos(a2),y+r*0.6*math.sin(a2); d.ellipse([dx-3,dy-3,dx+3,dy+3],fill='white')
    d.ellipse([x-7,y-7,x+7,y+7],fill='white')
# rising trail under the big burst
for k in range(8):
    yy=580-k*30; d.ellipse([250-3,yy-3+0,250+3,yy+3],fill=Y if k%2 else L) if yy>400 else None
def ft(n,s): return ImageFont.truetype(F+n,s)
def ctext(t,f,y,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
ctext('Happy',ft('InterDisplay-ExtraBold.otf',120),610,'white')
ctext("New Year's Eve",ft('InterDisplay-ExtraBold.otf',124),745,Y)
ctext('Thank you for a wonderful 2026.',ft('Inter-Medium.otf',42),950,L)
ctext('Wishing you a safe and happy night.',ft('Inter-Medium.otf',42),1002,L)
ctext('From all of us at Creditt',ft('Inter-SemiBold.otf',34),1095,P)
d.rectangle([0,1190,W,H],fill=FB)
logo=Image.open('brand/creditt/creditt-logo-light-text.png').convert('RGBA')
lh=70; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
im.paste(logo,(60,1190+(160-lh)//2),logo)
f1=ft('Inter-Bold.otf',34); f2=ft('Inter-Medium.otf',24)
t='creditt.com.au'; d.text((W-60-d.textlength(t,font=f1),1222),t,font=f1,fill='white')
t='Sydney-based · Helping Australians nationwide'; d.text((W-60-d.textlength(t,font=f2),1276),t,font=f2,fill=L)
print(d.textlength("New Year's Eve",font=ft('InterDisplay-ExtraBold.otf',124)))
im.save('posts/2026-12/31-new-years-eve-holiday.jpg',quality=92)

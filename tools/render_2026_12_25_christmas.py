from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, random
F='/usr/share/fonts/opentype/inter/'
W,H=1080,1350
BG='#4B1F68'; Y='#FFD15D'; P='#F19B70'; L='#D0B7EF'; FB='#413080'
im=Image.new('RGB',(W,H),BG)
# baubles hanging from top: (x, string length, radius, colour)
baubles=[(170,200,62,P),(360,300,74,Y),(540,170,58,L),(720,280,70,P),(905,210,64,Y)]
glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
for x,sl,r,c in baubles:
    cy=sl+r; g.ellipse([x-r-40,cy-r-40,x+r+40,cy+r+40],fill=(70,50,35))
glow=glow.filter(ImageFilter.GaussianBlur(40))
im=ImageChops.add(im,glow)
d=ImageDraw.Draw(im)
random.seed(25)
for _ in range(45):
    x=random.randint(30,W-30); yy=random.randint(30,560)
    r=random.choice([2,2,3]); d.ellipse([x-r,yy-r,x+r,yy+r],fill=random.choice([L,'#8E6BB5',Y]))
def star(cx,cy,R,fill,pts=5,inner=0.45):
    p=[]
    for i in range(pts*2):
        a=-math.pi/2+i*math.pi/pts; rr=R if i%2==0 else R*inner
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(p,fill=fill)
for x,y,R in [(265,95,26),(630,80,20),(815,110,24),(70,330,18),(1010,360,20),(450,500,16)]:
    star(x,y,R,Y)
for x,sl,r,c in baubles:
    d.line([x,0,x,sl-14],fill=L,width=3)
    d.rounded_rectangle([x-14,sl-16,x+14,sl+4],radius=4,fill='#B79AD9')
    cy=sl+r
    d.ellipse([x-r,cy-r,x+r,cy+r],fill=c)
    # decorative band clipped to the bauble, plus a soft highlight
    m=Image.new('L',(W,H),0); md=ImageDraw.Draw(m); md.ellipse([x-r,cy-r,x+r,cy+r],fill=255)
    band=Image.new('L',(W,H),0); bd=ImageDraw.Draw(band)
    bd.rectangle([x-r,cy-r*0.18,x+r,cy+r*0.18],fill=255)
    band=ImageChops.multiply(band,m)
    im.paste(Image.new('RGB',(W,H),'#FFFFFF' if c!=Y else P),(0,0),band.point(lambda v:int(v*0.55)))
    d2=ImageDraw.Draw(im)
    for k in range(-2,3):
        dx=x+k*r*0.38; d2.ellipse([dx-4,cy-4,dx+4,cy+4],fill=BG)
    hl=Image.new('L',(W,H),0); hd=ImageDraw.Draw(hl)
    hd.arc([x-r*0.72,cy-r*0.72,x+r*0.72,cy+r*0.72],200,250,fill=255,width=max(6,r//8))
    im.paste(Image.new('RGB',(W,H),'#FFFFFF'),(0,0),hl.point(lambda v:int(v*0.8)))
d=ImageDraw.Draw(im)
def ft(n,s): return ImageFont.truetype(F+n,s)
def ctext(t,f,y,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
ctext('Merry',ft('InterDisplay-ExtraBold.otf',130),600,'white')
ctext('Christmas',ft('InterDisplay-ExtraBold.otf',150),740,Y)
ctext('Wishing you a safe and happy',ft('Inter-Medium.otf',42),955,L)
ctext('festive season with those you love.',ft('Inter-Medium.otf',42),1007,L)
ctext('From all of us at Creditt',ft('Inter-SemiBold.otf',34),1095,P)
d.rectangle([0,1190,W,H],fill=FB)
logo=Image.open('brand/creditt/creditt-logo-light-text.png').convert('RGBA')
lh=70; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
im.paste(logo,(60,1190+(160-lh)//2),logo)
f1=ft('Inter-Bold.otf',34); f2=ft('Inter-Medium.otf',24)
t='creditt.com.au'; d.text((W-60-d.textlength(t,font=f1),1222),t,font=f1,fill='white')
t='Sydney-based · Helping Australians nationwide'; d.text((W-60-d.textlength(t,font=f2),1276),t,font=f2,fill=L)
im.save('posts/2026-12/25-christmas-holiday.jpg',quality=92)

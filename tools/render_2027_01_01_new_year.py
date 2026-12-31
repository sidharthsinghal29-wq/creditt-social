from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, random
F='/usr/share/fonts/opentype/inter/'
W,H=1080,1350
BG='#4B1F68'; Y='#FFD15D'; P='#F19B70'; L='#D0B7EF'; FB='#413080'
im=Image.new('RGB',(W,H),BG)
glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
g.ellipse([290,380,790,780],fill=(60,45,35))
glow=glow.filter(ImageFilter.GaussianBlur(90)); im=ImageChops.add(im,glow)
d=ImageDraw.Draw(im)
random.seed(2027)
cols=[Y,P,L,'white']
# keep-out box for text
def free(x,y): return not (90<x<990 and 330<y<1150)
def confetti(x,y):
    c=random.choice(cols); k=random.random(); a=random.uniform(0,math.pi)
    if k<0.4:
        l=random.randint(14,24); w=7
        pts=[(-l,-w/2),(l,-w/2),(l,w/2),(-l,w/2)]
        d.polygon([(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pts],fill=c)
    elif k<0.65:
        r=random.randint(4,8); d.ellipse([x-r,y-r,x+r,y+r],fill=c)
    elif k<0.85:
        r=random.randint(9,14)
        d.polygon([(x+r*math.cos(a+i*2*math.pi/3),y+r*math.sin(a+i*2*math.pi/3)) for i in range(3)],fill=c)
    else:
        # small curl
        r=random.randint(10,16); d.arc([x-r,y-r,x+r,y+r],start=math.degrees(a),end=math.degrees(a)+200,fill=c,width=4)
n=0
while n<120:
    x=random.randint(25,W-25); y=random.randint(25,1165)
    if free(x,y): confetti(x,y); n+=1
# small sparkle stars
def star(x,y,r,c):
    pts=[]
    for i in range(8):
        rr=r if i%2==0 else r*0.32; a=i*math.pi/4-math.pi/2
        pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    d.polygon(pts,fill=c)
for x,y,r,c in [(180,170,30,Y),(900,140,26,'white'),(540,95,22,L),(960,300,18,Y),(110,330,18,'white')]:
    star(x,y,r,c)
def ft(n,s): return ImageFont.truetype(F+n,s)
def ctext(t,f,y,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill); return w
ctext('Happy',ft('InterDisplay-ExtraBold.otf',120),360,'white')
ctext('New Year',ft('InterDisplay-ExtraBold.otf',132),495,'white')
ctext('2027',ft('InterDisplay-ExtraBold.otf',210),640,Y)
ctext('Wishing you health, happiness and',ft('Inter-Medium.otf',42),930,L)
ctext('good things in the year ahead.',ft('Inter-Medium.otf',42),982,L)
ctext('From all of us at Creditt',ft('Inter-SemiBold.otf',34),1075,P)
d.rectangle([0,1190,W,H],fill=FB)
logo=Image.open('brand/creditt/creditt-logo-light-text.png').convert('RGBA')
lh=70; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
im.paste(logo,(60,1190+(160-lh)//2),logo)
f1=ft('Inter-Bold.otf',34); f2=ft('Inter-Medium.otf',24)
t='creditt.com.au'; d.text((W-60-d.textlength(t,font=f1),1222),t,font=f1,fill='white')
t='Sydney-based · Helping Australians nationwide'; d.text((W-60-d.textlength(t,font=f2),1276),t,font=f2,fill=L)
im.save('posts/2027-01/01-new-year-holiday.jpg',quality=92)

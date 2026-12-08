from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
W,H,M=1080,1350,72
im=Image.new('RGB',(W,H),'#4B1F68'); d=ImageDraw.Draw(im)
d.text((M,70),'RBA DECISION · 8 DECEMBER 2026',font=f('Inter-Bold.otf',26),fill='#F19B70')
hf=f('InterDisplay-ExtraBold.otf',88)
d.text((M,116),'RBA: rates on hold',font=hf,fill='white')
d.text((M,216),'at 4.85%',font=hf,fill='#FFD15D')
cy,ch=360,310
d.rounded_rectangle((M,cy,W-M,cy+ch),28,fill='#5E2E80')
d.text((M+40,cy+20),'4.85%',font=f('InterDisplay-ExtraBold.otf',180),fill='#FFD15D')
d.text((M+44,cy+240),'Cash rate unchanged, after five rises in 2026',font=f('Inter-SemiBold.otf',32),fill='white')
y=720
d.text((M,y),"What I'm telling clients",font=f('Inter-Bold.otf',38),fill='white'); y+=78
for a,b in [('On a variable rate?','Ask your lender for a rate review'),('Coming off fixed?','Compare your options early'),('Buying?','Re-check your pre-approval before you bid')]:
    d.ellipse((M,y+10,M+20,y+30),fill='#F19B70')
    d.text((M+44,y),a,font=f('Inter-Bold.otf',32),fill='#FFD15D')
    d.text((M+44,y+42),b,font=f('Inter-Medium.otf',32),fill='white'); y+=112
fy=1150
d.rectangle((0,fy,W,H),fill='#413080')
lg=Image.open('brand/creditt/creditt-logo-light-text.png').convert('RGBA')
lg=lg.resize((int(lg.width*66/lg.height),66),Image.LANCZOS); im.paste(lg,(M,fy+34),lg)
d.text((W-M,fy+36),'creditt.com.au',font=f('Inter-Bold.otf',30),fill='#FFD15D',anchor='ra')
d.text((W-M,fy+78),'Sydney-based · Helping Australians nationwide',font=f('Inter-Medium.otf',22),fill='white',anchor='ra')
d.text((M,fy+148),'Source: RBA, 8 Dec 2026. General information only.',font=f('Inter-Regular.otf',19),fill='#D0B7EF')
im.save('posts/2026-12/08-rba-decision-recap.jpg',quality=92)

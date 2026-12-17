"""Original artwork generator (Pillow, local use). Renders entry_preview.png;
main.py embeds a palette-optimised copy for the stdlib-only grader run."""
from PIL import Image, ImageDraw, ImageFont
import math, random
S=2; W=1024*S; C=W//2
NAVY=(5,14,36); NAVY2=(9,35,78); CREAM=(255,241,214); ORANGE=(255,107,26); TEAL=(25,211,197); RED=(230,57,70); YELLOW=(255,196,0); INK=(4,10,28)
img=Image.new('RGB',(W,W),NAVY); d=ImageDraw.Draw(img,'RGBA')
random.seed(7)
# stars outside / bg
for _ in range(140):
    x,y=random.randrange(W),random.randrange(W)
    if math.hypot(x-C,y-C)<500*S: continue
    r=random.choice([2,3,3,4])*S//2
    col=random.choice([CREAM,TEAL,(140,170,220)])
    d.ellipse([x-r,y-r,x+r,y+r],fill=col+(180,))
def circ(r,fill=None,outline=None,width=1):
    d.ellipse([C-r*S,C-r*S,C+r*S,C+r*S],fill=fill,outline=outline,width=width*S)
circ(492,CREAM); circ(478,ORANGE); circ(462,NAVY2)
# stitch dashed
for a in range(0,360,6):
    a1,a2=math.radians(a),math.radians(a+3.2); r=470*S
    d.line([C+r*math.cos(a1),C+r*math.sin(a1),C+r*math.cos(a2),C+r*math.sin(a2)],fill=NAVY,width=4*S)
# inner field clipped
inner=Image.new('RGBA',(W,W),(0,0,0,0)); di=ImageDraw.Draw(inner)
di.ellipse([C-356*S,C-356*S,C+356*S,C+356*S],fill=(10,42,96,255))
# retro sky bands inside (clipped later by mask)
bands=[(610,ORANGE),(650,RED),(692,(255,140,0)),(736,YELLOW)]
# sunset disc behind robot
di.ellipse([C-250*S,190*S,C+250*S,690*S],fill=(255,140,0,255))
di.ellipse([C-250*S,190*S,C+250*S,690*S],outline=CREAM+(255,),width=6*S)
# horizontal screen-print cuts across sun
for yy,hh in [(470,10),(510,14),(555,18),(605,22)]:
    di.rectangle([C-260*S,yy*S,C+260*S,(yy+hh)*S],fill=(10,42,96,255))
# stars in inner sky
for _ in range(70):
    x,y=random.randrange(180*S,844*S),random.randrange(170*S,650*S)
    if math.hypot(x-C,y-C)>345*S: continue
    r=random.choice([2,3,4])
    di.ellipse([x-r,y-r,x+r,y+r],fill=CREAM+(230,))
# crescent moon top-left of inner
di.ellipse([205*S,235*S,325*S,355*S],fill=CREAM+(255,))
di.ellipse([242*S,218*S,362*S,338*S],fill=(10,42,96,255))
# ground stripes bottom inner
for i,(yy,col) in enumerate([(700,TEAL),(735,ORANGE),(775,RED),(820,YELLOW)]):
    di.rectangle([150*S,yy*S,874*S,(yy+18)*S],fill=col+(255,))
mask=Image.new('L',(W,W),0); ImageDraw.Draw(mask).ellipse([C-356*S,C-356*S,C+356*S,C+356*S],fill=255)
img.paste(Image.alpha_composite(img.convert('RGBA'),inner).convert('RGB'),(0,0),mask)
d=ImageDraw.Draw(img,'RGBA')
circ(356,None,CREAM,7); circ(462,None,CREAM,3)
# orbit ring around head (behind? draw before robot, tilted ellipse arcs)
# robot torso / shoulders
# torso trapezoid
d.polygon([(330*S,820*S),(380*S,665*S),(644*S,665*S),(694*S,820*S)],fill=INK,outline=CREAM,width=8*S)
# chest panel
d.rounded_rectangle([435*S,700*S,589*S,800*S],radius=22*S,fill=NAVY2,outline=TEAL,width=5*S)
# chest gauge
d.ellipse([478*S,712*S,546*S,780*S],fill=CREAM,outline=ORANGE,width=6*S)
d.line([512*S,746*S,535*S,725*S],fill=RED,width=7*S)
d.ellipse([503*S,737*S,521*S,755*S],fill=INK)
for ang in [200,250,300,340]:
    a=math.radians(ang); d.line([512*S+24*S*math.cos(a),746*S+24*S*math.sin(a),512*S+30*S*math.cos(a),746*S+30*S*math.sin(a)],fill=INK,width=4*S)
# shoulder stripes
d.line([365*S,730*S,425*S,710*S],fill=ORANGE,width=14*S)
d.line([659*S,730*S,599*S,710*S],fill=ORANGE,width=14*S)
# neck
d.rectangle([472*S,620*S,552*S,685*S],fill=TEAL,outline=INK,width=5*S)
for yy in [638,656]:
    d.line([472*S,yy*S,552*S,yy*S],fill=INK,width=5*S)
# ear cups / headphones
d.rounded_rectangle([318*S,455*S,378*S,590*S],radius=28*S,fill=ORANGE,outline=CREAM,width=7*S)
d.rounded_rectangle([646*S,455*S,706*S,590*S],radius=28*S,fill=ORANGE,outline=CREAM,width=7*S)
d.ellipse([333*S,495*S,363*S,550*S],fill=NAVY)
d.ellipse([661*S,495*S,691*S,550*S],fill=NAVY)
# head dome
d.rounded_rectangle([360*S,330*S,664*S,640*S],radius=150*S,fill=CREAM,outline=INK,width=9*S)
# head top stripe
d.pieslice([360*S,330*S,664*S,560*S],180,360,fill=ORANGE)
d.rounded_rectangle([360*S,330*S,664*S,640*S],radius=150*S,outline=INK,width=9*S)
# antenna
d.line([512*S,335*S,512*S,255*S],fill=CREAM,width=12*S)
# star at antenna tip
def star(cx,cy,r,col):
    pts=[]
    for i in range(10):
        rr=r if i%2==0 else r*0.45; a=-math.pi/2+i*math.pi/5
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=col,outline=INK,width=4*S)
star(512*S,235*S,42*S,YELLOW)
# visor
d.rounded_rectangle([400*S,435*S,624*S,565*S],radius=65*S,fill=INK,outline=TEAL,width=7*S)
# big eyes: two glowing, very readable
for cx in [462,562]:
    d.ellipse([(cx-30)*S,472*S,(cx+30)*S,532*S],fill=TEAL)
    d.ellipse([(cx-11)*S,488*S,(cx+11)*S,510*S],fill=CREAM)
# mouth grille / voice bars
for i,hh in enumerate([18,30,42,30,18]):
    x=512+(i-2)*26
    d.rounded_rectangle([(x-7)*S,(590-hh//2)*S,(x+7)*S,(590+hh//2)*S],radius=7*S,fill=ORANGE)
# cheek bolts
for cx in [392,632]:
    d.ellipse([(cx-10)*S,585*S,(cx+10)*S,605*S],fill=RED,outline=INK,width=3*S)
# orbit swoosh over shoulder (front, lower arc only)
d.arc([250*S,360*S,774*S,700*S],start=15,end=165,fill=TEAL,width=10*S)
star(748*S,545*S,26*S,CREAM)
# curved text
FONT='/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf'
def curved(text,radius,center_angle,spread,flip=False,size=64,col=CREAM):
    font=ImageFont.truetype(FONT,size*S)
    n=len(text)
    for i,ch in enumerate(text):
        if ch==' ': continue
        t=0 if n==1 else i/(n-1)-0.5
        ang=center_angle + (-t*spread if flip else t*spread)
        a=math.radians(ang)
        x=C+radius*S*math.cos(a); y=C+radius*S*math.sin(a)
        tile=Image.new('RGBA',(140*S,140*S),(0,0,0,0)); td=ImageDraw.Draw(tile)
        td.text((70*S,70*S),ch,font=font,fill=col,anchor='mm',stroke_width=2*S,stroke_fill=INK)
        rot=-(ang+90) if not flip else -(ang-90)
        tile=tile.rotate(rot,expand=False,resample=Image.BICUBIC)
        img.paste(tile,(int(x-70*S),int(y-70*S)),tile)
curved('NIGHT SHIFT',408,-90,104,size=66)
curved('OPERATOR',408,90,88,flip=True,size=66)
# side separators stars on band
star((512-408)*S,512*S,24*S,ORANGE); star((512+408)*S,512*S,24*S,ORANGE)
# pill badge on torso, clear of OPERATOR lettering
d.rounded_rectangle([372*S,788*S,652*S,844*S],radius=28*S,fill=YELLOW,outline=CREAM,width=6*S)
font=ImageFont.truetype(FONT,36*S)
d.text((512*S,817*S),'AI  •  03:00',font=font,fill=NAVY,anchor='mm')
out=img.resize((1024,1024),Image.LANCZOS)
out.save('entry_preview.png',optimize=True)
print(out.size)
import os; print(os.path.getsize('entry_preview.png'))

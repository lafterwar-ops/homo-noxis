"""Print Paul's three-wheel model from Shadow as a single A4 vector plate."""
import math
from pathlib import Path
from contextlib import contextmanager
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = Path(__file__).resolve().parents[1] / 'pdf' / 'Pauls-Gear-Clock.pdf'
for face, filename in [('regular','arial'), ('bold','arialbd'), ('heavy','ariblk'), ('hand','segoeprb')]:
    pdfmetrics.registerFont(TTFont(face, 'C:/Windows/Fonts/'+filename+'.ttf'))
C = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1, invariant=1)
C.setTitle("Paul's gear clock | The 1,600-turn gong")
C.setAuthor("Homo Noxius | Shadow")
W=840
s=A4[0]/W
H=A4[1]/s
C.translate(0,A4[1])
C.scale(s,-s)
C.setLineJoin(1)
C.setLineCap(1)
INK='#121B27'
NIGHT='#163754'
BLUE='#0969B8'
PAPER='#DCEFFA'
WHITE='#FFFFFF'
LINE='#789AB4'
LT='#F4FBFF'
RED='#EE322E'
DRED='#9D1421'
YEL='#FFCF18'
GOLD='#E69609'
AZ='#1089F0'
STEEL='#B9C7D3'
DARK='#596A7B'
MID='#8699AC'
BLACK='#283749'
TEETH=40
TAU=math.tau

@contextmanager
def at(x=0,y=0,k=1,a=0):
    C.saveState()
    C.translate(x,y)
    C.rotate(a)
    C.scale(k,k)
    try: yield
    finally: C.restoreState()

def pen(fill,stroke,lw):
    if fill: C.setFillColor(HexColor(fill))
    if stroke: C.setStrokeColor(HexColor(stroke))
    C.setLineWidth(lw)

def box(x,y,w,h,f,st=None,lw=1,r=0):
    pen(f,st,lw)
    C.roundRect(x,y,w,h,r,stroke=int(bool(st)),fill=int(bool(f)))

def dot(x,y,r,f,st=None,lw=1):
    pen(f,st,lw)
    C.circle(x,y,r,stroke=int(bool(st)),fill=int(bool(f)))

def shape(pts,f=None,st=INK,lw=1,closed=True):
    p=C.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]: p.lineTo(*pt)
    if closed: p.close()
    pen(f,st,lw)
    C.drawPath(p, fill=int(bool(f)),stroke=int(bool(st)))

def line(pts,st=INK,lw=1):
    shape(pts,None,st,lw,False)

def text(x,y,msg,sz=14,face='regular',col=INK,align='left'):
    with at(x,y):
        C.scale(1,-1)
        C.setFillColor(HexColor(col))
        C.setFont(face,sz)
        {'left':C.drawString,'center':C.drawCentredString,'right':C.drawRightString}[align](0,0,msg)

def polar(x,y,r,t):
    return (x+r*math.cos(t), y+r*math.sin(t))

def arc(x,y,r,a,b,n=55):
    return [polar(x,y,r,math.radians(a+(b-a)*j/n)) for j in range(n+1)]

def head(x,y,theta,size,col,outline):
    with at(x,y,1,theta):
        shape([(0,0),(-size,size*.53),(-size*.8,0),(-size,-size*.53)], col,outline,size*.08)

def arrow(x1,y1,x2,y2,col=INK,sz=12,w=3,outline=WHITE):
    t=math.atan2(y2-y1,x2-x1)
    v=polar(x2,y2,-sz*.73,t)
    if outline: line([(x1,y1),v],outline,w*1.56)
    line([(x1,y1),v],col,w)
    head(x2,y2,math.degrees(t),sz,col,outline)

def sweep(x,y,r,a,b,color=RED,sz=13,w=4):
    pts=arc(x,y,r,a,b)
    line(pts,WHITE,w*1.52)
    line(pts,color,w)
    ang=b+(90 if b>a else -90)
    tx,ty=polar(*pts[-1],sz*.7,math.radians(ang))
    head(tx,ty,ang,sz,color,WHITE)

def step(n,x,y,heading):
    text(x,y,str(n),39,'heavy')
    text(x+39,y-6,heading,18,'bold')

def tag(x,y,msg,col=NIGHT):
    size=pdfmetrics.stringWidth(msg,'bold',13)+18
    box(x,y-14,size,20,col,None,r=4)
    text(x+size*.5,y+1,msg,13,'bold',WHITE,'center')

# All model coordinates are in stud pitches. Oblique front projection.
def cross(x,y,r,f,st=INK,lw=.039):
    u=r*.40
    pts=[(-u,-r),(u,-r),(u,-u),(r,-u),(r,u),(u,u),(u,r),(-u,r),(-u,u),(-r,u),(-r,-u),(-u,-u)]
    shape([(x+i,y+j) for i,j in pts],f,st,lw)

def hole(x,y,r=.30,filled=False):
    dot(x,y,r,'#ECD187' if not filled else MID,INK,.032)
    dot(x,y,r*.78,BLACK,INK,.027)
    line(arc(x,y,r*.9,30,135),WHITE,.023)

def rail():
    box(-.30,-.82,15,.98,GOLD,INK,.055,.15)
    for i in range(15):
        dot(i+.19,-.82,.217,GOLD,INK,.033)
        box(i-.027,-.99,.434,.17,YEL,INK,.029,.024)
        line([(i+.016,-.955),(i+.346,-.955)],'#FFF5A4',.035)
    shape([(-.48,-.42),(-.30,-.82),(14.63,-.82),(14.47,-.42)],'#FFE55A',INK,.038)
    box(-.5,-.50,15,1,YEL,INK,.055,.10)
    line([(-.38,-.414),(14.34,-.414)],'#FFF8A5',.055)
    for i in range(15): hole(i,0,.331)

def axle(x,y,length=1.04):
    # Far end is in the beam. Near cross accepts a keyed hub.
    dx,dy=-.40*length,.62*length
    dot(x,y,.29,BLACK,INK,.046)
    shape([(x-.28,y-.09),(x+.02,y-.29),(x+.28,y+.06),(x+dx+.26,y+dy+.10),
           (x+dx-.11,y+dy+.25),(x+dx-.29,y+dy-.04)],BLACK,INK,.042)
    line([(x-.22,y-.10),(x+dx-.23,y+dy-.06)],MID,.06)
    dot(x+dx,y+dy,.277,BLACK,INK,.048)
    cross(x+dx,y+dy,.22,DARK,INK,.032)

def chassis():
    rail()
    for x in (1,7,13): axle(x,0)

def gear_outline():
    pts=[]
    for i in range(TEETH):
        for q,r in [(-.50,2.353),(-.32,2.353),(-.20,2.56),(-.14,2.62),(.14,2.62),(.20,2.56),(.32,2.353)]:
            pts.append(polar(0,0,r,(i+q)*TAU/TEETH))
    return pts

TEETH_EDGE=gear_outline()

def gear(x,y,marked=False,mounted=False):
    with at(x,y):
        dx,dy=.22,-.32
        shape([(u+dx,v+dy) for u,v in TEETH_EDGE],DARK,INK,.052)
        for i,p in enumerate(TEETH_EDGE):
            q=TEETH_EDGE[(i+1)%len(TEETH_EDGE)]
            if (q[0]-p[0])*dy-(q[1]-p[1])*dx<0:
                side=[p,(p[0]+dx,p[1]+dy),(q[0]+dx,q[1]+dy),q]
                shape(side,[MID,DARK,MID,STEEL,DARK,DARK,MID][i%7],INK,.019)
        shape(TEETH_EDGE,'#D6DFE7',INK,.052)
        dot(0,0,2.223,STEEL,INK,.035)
        dot(0,0,2.094,'#8A9CAA',DARK,.037)
        dot(-.016,.038,2.003,'#C3D0DB',INK,.03)
        # Circular lightening holes and the sockets for the eccentric pins
        for i in range(8):
            with at(0,0,1,i*45):
                box(.57,-.13,1.45,.26,'#DCE5ED',DARK,.029,.05)
                dot(1.54,0,.463,'#E6ECF1',INK,.032)
                hole(1.54,0,.341,True)
                dot(.95,.393,.168,STEEL,DARK,.023)
                dot(.95,.393,.122,DARK,INK,.016)
        dot(0,0,.75,MID,INK,.032)
        dot(0,0,.626,'#E1E8EF',INK,.038)
        dot(0,0,.418,STEEL,INK,.03)
        cross(0,0,.321,BLACK if not mounted else DARK,INK,.035)
        for a in [192,283,12,100]: line(arc(0,0,2.15,a,a+66),WHITE,.036)
        if marked:
            line([(-.08,-2.54),(-.06,-2.29),(-.086,-1.98)],'#143F73',.165)
            line([(.060,-2.44),(.044,-2.18),(.057,-2.05)],'#143F73',.074)

def stud(x,y,r,h,f,side,edge=INK):
    dx,dy=-.4*h,.62*h
    dot(x,y,r,side,edge,.035)
    shape([(x-.84*r,y-.54*r),(x+.84*r,y+.54*r),
           (x+dx+.84*r,y+dy+.54*r),(x+dx-.84*r,y+dy-.54*r)],side,None)
    for i in [-1,1]:
        line([(x+i*.84*r,y+i*.54*r),(x+dx+i*.84*r,y+dy+i*.54*r)],edge,.034)
    dot(x+dx,y+dy,r,f,edge,.038)
    line(arc(x+dx,y+dy,r*.74,197,277),WHITE,.027)

def peg(x,y):
    stud(x,y,.32,.21,AZ,'#105498')
    stud(x-.08,y+.13,.20,.57,'#47ADFF',BLUE)
    dot(x-.31,y+.485,.085,NIGHT,INK,.022)

def trigger(x,y):
    # One-piece sprung indexing clip: cam nose, pivot and advancing tip.
    with at(x,y):
        p=[(-1.62,.39),(-1.41,.005),(-.34,-.18),(-.12,-.30),(.20,-.24),
           (.47,-.15),(.83,-.05),(.62,.125),(.27,.16),(.04,.30),
           (-.34,.20),(-1.26,.33),(-1.42,.52)]
        shape([(i+.08,j-.16) for i,j in p],DRED,INK,.046)
        shape(p,RED,INK,.046)
        line([(-1.39,.133),(-.43,-.036)],'#FF9081',.045)
        dot(0,0,.32,RED,INK,.038)
        dot(0,0,.212,'#842137',INK,.034)
        dot(0,0,.132,BLACK,INK,.025)
        line([(-.06,.06),(.06,-.06)],'#E3EEF8',.046)
        line([(-.16,-.27),(-.25,-.51),(-.08,-.63),(.12,-.52),(.008,-.38)],INK,.062)
        line([(.12,-.52),(.35,-.46),(.40,-.27)],DRED,.061)

def crank(x,y):
    with at(x,y,1,129):
        box(-.42,-.60,2.59,.82,DRED,INK,.047,.39)
        box(-.55,-.40,2.59,.82,RED,INK,.055,.396)
        line([(-.19,-.293),(1.65,-.293)],'#FF9884',.055)
        dot(-.11,0,.291,'#B01C26',INK,.03)
        cross(-.11,0,.21,BLACK)
        hole(.75,0,.256)
        with at(1.63,0,1,-129):
            stud(0,0,.282,1.44,DARK,BLACK)
            dot(-.574,.896,.155,INK,INK,.024)

def gong(x,y,ring=False):
    with at(x,y):
        box(-.23,-.18,2.43,.51,BLACK,INK,.038,.17)
        dot(0,0,.414,STEEL,INK,.052)
        dot(0,0,.274,DARK,INK,.044)
        cross(0,0,.212,BLACK)
        with at(1.52,0):
            dot(.09,-.18,1.071,'#B5650F',INK,.053)
            dot(0,0,1.081,GOLD,INK,.049)
            dot(0,0,.961,'#FFD551',INK,.042)
            dot(0,0,.746,'#F4AC1B','#BE7411',.036)
            dot(-.04,-.04,.647,'#FFCA2C')
            line(arc(0,0,.846,203,295),'#FFF4AB',.103)
            line(arc(0,0,.554,209,264),'#FFEFA1',.063)
            dot(0,0,.25,'#BF6F0F',INK,.043)
            dot(-.03,-.03,.17,'#FFE367',INK,.027)
            if ring:
                for a in [-47,-22,2]:
                    line([polar(0,0,1.25,math.radians(a)),polar(0,0,1.62,math.radians(a))],INK,.092)
        line([(.04,.22),(.03,.59),(.44,.90),(.84,1.0)],INK,.136)
        line([(.04,.22),(.03,.59),(.44,.90),(.84,1.0)],STEEL,.069)
        dot(.84,.965,.19,RED,INK,.04)

def layout(wheels=True,trips=True,finish=False):
    chassis()
    if wheels:
        for i,x in enumerate((1,7,13)):
            gear(x-.40,.62,i==2 and finish,True)
            if i!=2: peg(x+1.14,.62)
    if trips:
        for x in (4,10):
            stud(x,0,.252,1.43,DARK,BLACK)
            trigger(x-.57,.89)
    if finish:
        crank(.60,.62)
        gong(12.60,.62,True)

# One page. All dependencies and steps read from left to right.
box(0,0,W,H,PAPER)
box(0,0,W,103,WHITE)
text(33,31,"PAUL’S GEAR CLOCK",14,'heavy',BLUE)
text(31,78,"The 1,600-turn gong",41,'heavy')
# A studded lesson number in the corner.
with at(703,22):
    for x in (14,47,80):
        box(x-7,-4,17,10,YEL,INK,1.6,2)
    shape([(0,7),(7,1),(102,1),(95,7)],'#FFE869',INK,1.6)
    shape([(95,7),(102,1),(102,57),(95,63)],GOLD,INK,1.6)
    box(0,7,95,56,YEL,INK,1.6,1)
    text(47,49,'05',36,'heavy',INK,'center')
line([(0,103),(840,103)],INK,2.4)
for y in (402,707): line([(30,y),(810,y)],LINE,1.4)
line([(410,124),(410,382)],LINE,1.3)
line([(503,422),(503,686)],LINE,1.3)

# 1. Marked holes are the second, eighth and fourteenth of fifteen.
step(1,30,157,'Fit three axles')
box(36,175,237,42,LT,NIGHT,1.25,7)
text(46,201,'1×',14,'bold')
with at(79,198,7.16): rail()
text(209,201,'3×',14,'bold')
with at(251,190,16): axle(0,0,1.3)
with at(55,276,22,-5):
    rail()
    for i in (1,7,13):
        dot(i,0,.402,None,RED,.094)
        arrow(i-1.19,1.86,i-.30,.46,INK,.62,.159)
        axle(i-1.39,2.16,1.5)
        text(i,-1.29,str(i+1),.66,'bold',NIGHT,'center')
text(36,379,'Count holes from the left: 2, 8 and 14.',15,'bold',NIGHT)

# 2. Fit one eccentric per driving wheel, with the release on its reverse.
step(2,430,157,'Add one pin to each driver')
tag(438,186,'2×')
text(432,210,'40 teeth',12,'bold',NIGHT)
with at(546,253,24):
    gear(0,0)
    dot(1.54,0,.43,None,RED,.085)
    arrow(.13,2.17,1.21,.5,INK,.65,.16)
    peg(0,2.44)
text(546,359,'Use the outer hole',14,'bold',NIGHT,'center')
text(546,377,'at three o’clock.',14,'bold',NIGHT,'center')
dot(722,251,64,LT,NIGHT,1.4)
sweep(722,251,69,182,293,BLUE,13,3.4)
with at(722,250,43):
    dot(0,0,1.16,STEEL,INK,.04)
    dot(0,0,.964,'#DCE5ED',DARK,.03)
    dot(0,0,.71,BLACK,INK,.048)
    for sign in (-1,1):
        with at(0,0,1,0 if sign==1 else 180):
            shape([(.053,-.497),(.31,-.46),(.54,-.20),(.54,.20),(.31,.46),(.053,.497)],AZ,INK,.04)
            line([(.11,-.34),(.26,-.30),(.37,-.15)],'#9EDCFF',.05)
    arrow(-1.35,0,-.67,0,RED,.37,.102)
    arrow(1.35,0,.67,0,RED,.37,.102)
text(722,335,'TURN IT OVER',12,'heavy',BLUE,'center')
text(722,359,'Pin stuck? Press',14,'bold',NIGHT,'center')
text(722,377,'the blue catch.',14,'bold',NIGHT,'center')

# 3. The third wheel has no drive pin.
step(3,31,457,'Slide the wheels onto the axles')
box(389,411,90,44,LT,NIGHT,1.15,6)
text(400,438,'1×',14,'bold')
with at(448,434,6.4): gear(0,0)
with at(129,501,20.65,-3):
    chassis()
    for i,x in enumerate((1,7,13)):
        arrow(x-2.95,4.57,x-.65,1.05,INK,.72,.165)
        with at(x-3.41,5.26):
            gear(0,0)
            if i<2: peg(1.54,0)
text(38,689,'Fit the two pinned wheels on the left. Aim the pins right.',14.5,'bold',NIGHT)

# 4. One step at a time. The paired lever modules contain a return spring and stop.
step(4,522,457,'Clip in the levers')
tag(530,487,'2×')
with at(615,482,21): trigger(0,0)
box(529,508,277,118,LT,NIGHT,1.4,7)
with at(0,0):
    p=C.beginPath()
    p.roundRect(530,509,275,116,7)
    C.clipPath(p,stroke=0,fill=0)
    with at(684,557,46):
        box(-5,-.91,10,1.02,YEL,INK,.048)
        gear(-3,0)
        gear(3,0)
        peg(-1.46,0)
        trigger(-.11,.25)
    arrow(574,534,574,595,RED,16,4)
    arrow(749,597,749,536,RED,16,4)
text(530,650,'Use holes 5 and 11. Each pin trips',14.5,'bold',NIGHT)
text(530,670,'a lever once per turn, moving the',14.5,'bold',NIGHT)
text(530,690,'next wheel forward one tooth.',14.5,'bold',NIGHT)

# 5. Crank and gong assembly. The reader can count every tooth.
step(5,30,763,'Fit the handle and gong')
box(595,717,216,56,LT,NIGHT,1.3,7)
text(607,751,'1×',14,'bold')
with at(670,730,14): crank(0,0)
text(698,751,'1×',14,'bold')
with at(740,746,18): gong(0,0)
with at(143,948,38,-8.5):
    layout(finish=True)
    sweep(.6,.62,3.23,151,306,RED,.44,.117)
    sweep(6.6,.62,3.21,238,285,RED,.36,.094)
# One ink stroke: the test Kailan makes three nights running.
with at(294,801,1,-4):
    text(0,0,'Mark one tooth in ink.',18,'hand','#194B85')
line([(503,789),(531,782),(564,783),(580,790)],'#194B85',1.65)
arrow(580,790,598,799,'#194B85',9,1.65,None)

# The two successive 40:1 steps compound, not three.
line([(30,1087),(810,1087)],NIGHT,1.5)
for x in (288,545): line([(x,1099),(x,1151)],LINE,1.25)
for x,num,subtitle in [(153,'1 turn','Middle wheel: one tooth'),(417,'40 turns','Last wheel: one tooth'),(677,'1,600 turns','Last wheel: one turn. Gong!')]:
    text(x,1121,num,23,'heavy',INK,'center')
    text(x,1146,subtitle,14.5,'bold',NIGHT,'center')
text(33,1176,'Count turns of the handle.',12,'bold',NIGHT)
text(807,1176,'Unofficial concept model  /  Custom lever and gong units',11,'regular',NIGHT,'right')
assert TEETH**2 == 1600 and len(TEETH_EDGE)==280
C.showPage()
C.save()

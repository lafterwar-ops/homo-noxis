from pathlib import Path
from random import Random
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import sys

for n, face in [('EB','Regular'),('EBI','Italic')]:
    pdfmetrics.registerFont(TTFont(n,'E:/Writting/EB_Garamond/static/EBGaramond-'+face+'.ttf'))
pdf = canvas.Canvas(sys.argv[1], pagesize=(432,648),pageCompression=1)
pdf.setTitle('Ravar | Three settings of the erased verse')
pdf.setAuthor('Homo Noxius | Typographic proof')
col=HexColor('#1e1b18')
warm=HexColor('#815e27')
left=50.4
lineskip=14.634
stanza=64.04
base=582.5
def pos(i,j): return base-i*stanza-j*lineskip
def name(x,y,label,align=False):
    sz=8.25
    tracking=1.15
    if align: x-=pdfmetrics.stringWidth(label,'EB',sz)+tracking*(len(label)-1)
    pdf.saveState()
    t=pdf.beginText(x,y)
    t.setFont('EB',sz)
    t.setCharSpace(tracking)
    t.textOut(label)
    t.setCharSpace(0)
    pdf.drawText(t)
    pdf.restoreState()
def poly(coords,g):
    path=pdf.beginPath()
    path.moveTo(*coords[0])
    for pt in coords[1:]: path.lineTo(*pt)
    path.close()
    pdf.setFillGray(g)
    pdf.drawPath(path,stroke=0,fill=1)

# An impression of facets at the depth of the cut. Only marks, never words.
def cut(x,y,width,seed):
    rng=Random(seed+314)
    u=rng.uniform
    end=x+width
    # A rough, shallow trough with a dark broken edge and scattered tool strikes.
    def edge(p,q,h,a):
        v=[]
        while p<q:
            v.append((p,h+u(-a,a)))
            p+=u(.5,2.9)
        return v+[(q,h)]
    p=x
    while p<end-3:
        w=min(u(13,48),end-p)
        q=p+w
        h=y+u(.9,2)
        b=y-u(1.1,2)
        poly(edge(p,q,h,.70)+edge(p-1.8,q-2,b,.83)[::-1],u(.83,.91))
        p=q+u(-3,2)
    for k in range(2):
        p=x+u(-.9,4)
        while p<end-2:
            q=min(end,p+u(3,23))
            h=y+u(1.55,2.44) if k==0 else y-u(1.7,2.42)
            a=edge(p,q,h,.62)
            poly(a+[(t-.36,z+u(-.91,-.10)) for t,z in reversed(a)],u(.37,.73) if k==0 else u(.60,.80))
            p=q+u(.2,5.1)
    p=x
    while p<end:
        tilt=u(1,6.3)
        h=y+u(.6,3.7)
        b=y-u(.8,3.7)
        w=u(.62,3.3)
        poly([(p,b),(p+tilt,h),(p+tilt+w,h+u(-.72,.7)),(p+w*.38,b+.5)],u(.80,1))
        if rng.random()<.82:
            poly([(p,b),(p+tilt,h),(p+tilt+u(.15,.91),h-.17)],u(.35,.76))
        for _ in range(rng.randint(1,4)):
            a=p+u(-2,2.1)
            m=y+u(1.7,4.2) if rng.random()<.55 else y-u(1.2,3.4)
            poly([(a,m),(a+u(.2,2.25),m+.22),(a+u(.03,.9),m+u(.3,1.2))],u(.28,.78))
        p+=u(1.5,6.5)
widths=[224,244,214,207,230,218,248,191,214,236,210,223,242,216,201,228,209,251,226,216]
def transcript(x,y,w):
    pdf.setFillGray(.37)
    pdf.setFont('EB',10.91)
    pdf.drawString(x,y,'[')
    pdf.drawRightString(x+w,y,']')
    count=round(w/8)
    pdf.setFillGray(.48)
    for n in range(count):
        pdf.circle(x+10+(w-20)*n/(count-1),y+2.18,.59,fill=1,stroke=0)
def void(x,y,w):
    pdf.setLineWidth(.54)
    pdf.setStrokeGray(.47)
    for edge,sign in [(x,1),(x+w,-1)]:
        top=y+5.7
        bottom=y-3*lineskip-2.2
        pdf.line(edge,top,edge,bottom)
        for h in (bottom,top):
            pdf.line(edge,h,edge+4.8*sign,h)
        for j in range(4):
            h=y-j*lineskip
            pdf.line(edge,h,edge+sign*1.75,h)

lines=["I gave them only this: the Mountain had no birth;","the world beyond had killed us; labour kept us whole.","The rest they built around me while I still drew breath.","A lie once given children does not need its author.","A boy once asked where his dead father’s father lay.","His mother pointed to a wall I had not opened,","and answered, Underneath; she had been six when brought.","I heard the past begin in one unnecessary mercy.","One actor I had paid to bless the measured grain","forgot my words, and spoke of mercy in the stone.","The mothers kept his phrase; within a year I heard","my hired liar pray it when he thought himself alone."]

for idx, title in enumerate(['I     THE CHISEL','II     THE COPYIST','III     THE SILENCE'],1):
    pdf.bookmarkPage('edition'+str(idx))
    pdf.addOutlineEntry(title.replace('     ','   '),'edition'+str(idx))
    pdf.setFillColor(col)
    name(left,615.6,'RAVAR')
    pdf.setFillColor(warm)
    name(432-left,615.6,title,True)
    pdf.setFillColor(col)
    pdf.setFont('EB',10.91)
    for k,line in enumerate(lines):
        pdf.drawString(left,pos(0 if k<4 else 5+k//4,k%4),line)
    for s in range(1,6):
        for j in range(4):
            k=(s-1)*4+j
            y=pos(s,j)
            if idx==1: cut(left,y+1,widths[k],k)
            if idx==2: transcript(left,y,widths[k])
        if idx==3: void(left,pos(s,0),236)
    pdf.setFillColor(warm)
    pdf.setLineWidth(.35)
    pdf.setStrokeColor(warm)
    pdf.line(left,61,432-left,61)
    pdf.setFont('EBI',9.8)
    pdf.setFillColor(col)
    note=['Twenty cuts in the stone. The shadows follow the edge of the tool.',
          'One dotted line for each line Paul could not read.',
          'One empty space per quatrain. Four small ticks keep the measure.'][idx-1]
    pdf.drawString(left,42,note)
    pdf.setFont('EB',10.91)
    pdf.drawRightString(432-left,42,str(idx))
    pdf.showPage()
pdf.save()

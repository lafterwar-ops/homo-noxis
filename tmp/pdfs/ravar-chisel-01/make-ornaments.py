from random import Random
from reportlab import rl_config
from reportlab.pdfgen import canvas
import sys

rl_config.useA85 = 0
pdf = canvas.Canvas(sys.argv[1], pagesize=(268,12),pageCompression=1,invariant=1)
pdf.setTitle('Ravar | The Chisel | verse-line ornaments')
pdf.setAuthor('Homo Noxius')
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

# Seven optional quatrains, then the two printed groups of five.
# The first printed group repeats the approved setting; all other lines
# use the same dimensions and technique but distinct tool impressions.
for line in range(-28,40):
    w = widths[line % 20] if 0 <= line < 20 else Random(761+line).randint(191,251)
    cut(4,6,w,line)
    pdf.showPage()
pdf.save()

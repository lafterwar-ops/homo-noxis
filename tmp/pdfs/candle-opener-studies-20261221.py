from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader, PdfWriter, Transformation
from io import BytesIO
from pathlib import Path
stem=Path("tmp/pdfs/candle-opener-studies-20261221")
proof=PdfReader(stem.with_suffix('.pdf'))
assert len(proof.pages)==3
board=BytesIO()
w,h=432,648
margin,gap=29,20
c=Canvas(board,pagesize=(w*3+2*gap+2*margin,h+margin*2))
c.setFillColorRGB(.868,.861,.84)
c.rect(0,0,*c._pagesize,fill=1,stroke=0)
for i in range(3):
    c.setFillColorRGB(.78,.772,.75)
    c.rect(margin+i*(w+gap)+1,margin-2,w,h,fill=1,stroke=0)
    c.setFillColorRGB(1,1,1)
    c.rect(margin+i*(w+gap),margin,w,h,fill=1,stroke=0)
c.showPage()
c.save()
page=PdfReader(board).pages[0]
for i,p in enumerate(proof.pages):
    assert int(p.mediabox.width)==w and int(p.mediabox.height)==h
    page.merge_transformed_page(p,Transformation().translate(margin+i*(w+gap),margin))
out=PdfWriter()
out.add_page(page)
out.write(str(stem)+'-board.pdf')

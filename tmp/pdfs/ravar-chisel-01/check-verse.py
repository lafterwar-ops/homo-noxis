from pathlib import Path
from pypdf import PdfReader, PdfWriter
import pdfplumber

base = Path('tmp/pdfs/ravar-chisel-01')
src = PdfReader(base/'binary-ornaments.pdf')
asset = base/'cut.pdf'
orn = PdfWriter()
orn.add_metadata({'/Title':'Ravar | The Chisel'})
for pg in src.pages:
    orn.add_page(pg)
orn.write(asset)
orig = PdfReader('output/gravures/Ravar-Chisel.pdf')
repacked = PdfReader(asset)
assert len(orig.pages)==len(repacked.pages)==68
assert all(p.get_contents().get_data()==q.get_contents().get_data() and p.mediabox==q.mediabox for p,q in zip(orig.pages,repacked.pages))
print("First binary marker:",asset.read_bytes().find(bytes(1)))

after = base/'Chisel-proof.pdf'
pages = list(range(345,358))
oldpath = 'tmp/pdfs/ravar-two-quatrains-01/Ravar-proof.pdf'
def words(p):
    return ''.join(c['text'] for c in p.chars if abs(c['size']-7.97)>.2)
with pdfplumber.open(oldpath, pages=pages) as old, pdfplumber.open(after,pages=pages) as now:
    for p,q in zip(old.pages,now.pages):
        print(q.page_number,len(q.chars), words(p)==words(q),sum(abs(c['size']-7.97)<.2 for c in q.chars))
doc=PdfReader(after)
assert len(doc.pages)==391
chapter=PdfWriter()
chapter.add_metadata({'/Title':'The Veil of Light | Chapter 23 — Ravar'})
for pg in pages:
    chapter.add_page(doc.pages[pg-1])
chapter.write('output/pdf/Ravar-The-Chisel.pdf')

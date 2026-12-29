from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path
import json,sys
P=Path(__file__).parent
W,H=522,740
L=39;R=W-L;B=R-L
for tag,fn in [('Ser','georgia'),('It','georgiai'),('Sb','georgiab'),('Sans','calibri'),('Bold','calibrib'),('Num','consola')]:
 pdfmetrics.registerFont(TTFont(tag,'C:/Windows/Fonts/'+fn+'.ttf'))
pdfmetrics.registerFontFamily('Ser',normal='Ser',bold='Sb',italic='It',boldItalic='It')
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='Bold',italic='Sans',boldItalic='Bold')
d=json.loads(Path('E:/Writting/HomoNoxisGithub/output/documents/Homo-Noxius-AI-Footprint.json').read_text('utf8'))
s=[Path('E:/Writting/HomoNoxisGithub/output/documents/Homo-Noxius-The-Making-of-The-Veil-of-Light.md').read_text('utf-8-sig').strip().split('\n\n')]
c=canvas.Canvas(str(P/'Homo-Noxius-AI-Footprint.pdf') if len(sys.argv)==1 else 'E:/Writting/HomoNoxisGithub/output/pdf/Homo-Noxius-AI-Footprint.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('Homo Noxius | AI footprint and first conversation')
c.setAuthor('Homo Noxius | Project archive')
ink='#152D35'; sub='#435963'; sea='#12655E'; rust='#984925'; light='#D3DEDA';pale='#EFF4F1';ivory='#FCFBF7'; grey='#65767B'
def box(x,t,w,h,fill):
 c.setFillColor(colors.HexColor(fill));c.rect(x,H-t-h,w,h,fill=1,stroke=0)
def line(x,t,x2,y=None,col=light,width=.55):
 c.setLineWidth(width);c.setStrokeColor(colors.HexColor(col));c.line(x,H-t,x2,H-(t if y==None else y))
def txt(x,t,text,font='Sans',size=10,col=ink,align='left'):
 text=str(text);c.setFont(font,size);c.setFillColor(colors.HexColor(col))
 fn={'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align]
 fn(x,H-t,text)
 if (x+pdfmetrics.stringWidth(text,font,size)>R+1 and align=='left'):print('wide',n,t,text[:40])
def para(text,y,x=L,w=B,size=11.3,lead=16.8,font='Ser',color=ink):
 p=Paragraph(text,ParagraphStyle('p',fontName=font,fontSize=size,leading=lead,textColor=colors.HexColor(color),splitLongWords=0,spaceAfter=0,spaceBefore=0))
 _,h=p.wrap(w,900)
 p.drawOn(c,x,H-y-h);return y+h
def label(x,y,a,col=sea):
 txt(x,y,a.upper(),'Bold',9.2,col)
def start(section,heading,subhead=None):
 global n
 if n:c.showPage()
 n+=1;box(0,0,W,H,ivory)
 c.bookmarkPage('p'+str(n));c.addOutlineEntry(heading,'p'+str(n))
 txt(L,30,'HOMO NOXIUS    /    THE VEIL OF LIGHT','Bold',9.1,sea)
 txt(R,30,section.upper(),'Bold',9.1,rust,'right')
 line(L,41,R,col=ink,width=.75)
 line(L,696,R);txt(L,713,'PROJECT ARCHIVE      /      29 JAN 2025   –   28 DEC 2026','Bold',8.4,grey)
 txt(R,714,'%02d'%n,'Num',10,sea,'right')
 if n>=1:
  size=min(24,23.5*B/pdfmetrics.stringWidth(heading,'Ser',23.5))
  txt(L,83,heading,'Ser',size)
  if subhead:return para(subhead,99,size=11.5,lead=15.4,font='Sans',color=sub)+17
 return 108
def fact(title,body,y):
 label(L,y+8,title,rust)
 return para(body,y+14,size=11.1,lead=14.3,font='Sans',color=ink)+14
def quote(text,y,size=14.7):
 line(L,y,L,y+22,sea,1.9)
 return para(text,y-1,L+14,B-17,size,size*1.31,'It',sea)+14
def table(y,labels,rows,ends,ht=22,s=9.6,accent=False):
 box(L,y,B,19,ink)
 for i,t in enumerate(labels):txt(ends[i],y+13,t,'Bold',8.8,ivory,'right' if i else 'left')
 y+=19
 for a,row in enumerate(rows):
  emph=accent and a==len(rows)-1
  if emph or a%2==0:box(L,y,B,ht,'#DFECE7' if emph else pale)
  for i,t in enumerate(row):
   txt(ends[i],y+ht*.67,t,'Bold' if emph or i==0 else 'Num',s+.8 if i==0 else s,sea if emph else ink,'right' if i else 'left')
  y+=ht
 line(L,y,R);return y
def check(y): print('end',n,round(y),'space',round(692-y))
def article(i,y,size=11.3,ld=16.15):
 for seg in s[i][1:]:
  if seg.startswith('“Ok I'):y=quote(seg,y+3,15)-2
  else:y=para(seg.replace('*The Oasis*','<i>The Oasis</i>'),y,size=size,lead=ld)+9
 return y
fmt=lambda v:f'{v:,}'
n=0
a=d['claude'];x=d['codex'];ar=d['archive'];joint=d['broadTotal']



y=start('AI footprint   /   29 January 2025','Before there was a Mountain')
y=article(0,y,11.55,16.45)
line(L,y+3,R)
label(L,y+22,'Project figures    /    through 28 December 2026')
for xx,num,descr in [(L,'698','Days elapsed'),(L+125,'129','Dates with activity'),(L+270,'6.305 billion','Recorded tokens')]:
 txt(xx,y+54,num,'Ser',21,sea);txt(xx,y+71,descr,'Bold',10.5,sub)
check(y+71)
y=start('Evidence   /   usage','Token use by model','Claude Cowork and the main Codex thread recorded 6,305,050,254 tokens. The original ChatGPT conversations and separately run evaluations are outside this total.')
rows=[]
for key,labelx in [('claude-opus-4-8','Claude Opus 4.8'),('claude-opus-5','Claude Opus 5'),('claude-haiku-4-5-20251001','Claude Haiku 4.5'),('gpt-5.6-sol','GPT-5.6 Sol'),('gpt-6-astra','GPT-6 Astra'),('gpt-6.2-sol','GPT-6.2 Sol'),('gpt-6.3-astra','GPT-6.3 Astra'),('','Combined')]:
 vals=a.get(key) or x.get(key) or joint
 rows.append([labelx]+[fmt(vals[k]) for k in ('read','fresh','out','total')])
y=table(y,['Model','Cache reads','Other input','Output','All tokens'],rows,[45,225,306,385,477],20.2,9.0,True)+19
for i,(k,t) in enumerate([('read','Cache reads'),('fresh','Other input'),('out','Output')]):
 w=joint[k]/joint['total'];startx=L+B*sum(joint[j]/joint['total'] for j in ('read','fresh','out')[:i])
 col=[sea,'#C28146',ink][i];box(startx,y,B*w,10,col)
 xx=L+i*148;box(xx,y+22,6,6,col);txt(xx+11,y+28,t+'   '+f'{100*w:.2f}%','Bold',10.5)
y+=50
y=fact('Of 6,266,594,642 input tokens, 96.03% were cache reads','Other input includes cache writes when counted separately. It can include the same passage read again without a cache hit. Output includes tool instructions and reasoning where metered, as well as visible answers.',y)
y=fact('Why two totals are possible','Claude’s per-model fields give 3,741,752,154 tokens; the main Codex log adds 2,563,298,100. Using Claude’s narrower result field instead gives 5,912,680,524 combined. The 392,369,730 difference comes from 101 result records. These are alternative counts, not subtotals.',y)
y=fact('Cost   /   Claude Cowork','$4,208.94 is the sum of Claude’s logged USD cost fields, reconciled to the model entries. It does not establish what François paid. No comparable project invoice was available for ChatGPT or Codex. Energy, water and emissions cannot be derived responsibly from these counters alone.',y)
y=fact('Codex counter check','Four counter resets on 9–10 September were reconciled against individual usage records. The tally excludes 772 unchanged readings, two unrelated turns and separate branch totals that can repeat earlier work.',y)
check(y)
y=start('Evidence   /   time','Time and activity','The sample covers 129 distinct dates over 698 elapsed days. Dates count once even when several tools were in use. The cutoff is 28 December 2026 at 19:42 UTC.')
rows=[]
for mo,name in zip(range(7,13),['July','August','September','October','November','December']):
 k='2026-%02d'%mo;cl=a.get(k,{});cx=x.get(k,{});tm=d['codexMonthsByTurnStart'].get(k,{})
 rows.append([name,fmt(cl['total']) if cl else '–',fmt(cx['total']) if cx else '–',str(tm.get('turns','–')),str(d['git']['datesByMonth'][k])])
y=table(y,['2026','Cowork tokens','Codex tokens','Codex turns','Commits'],rows,[45,210,315,405,477],19.5,9.5)+8
y=para('Git also records 36 June commits. A dash means no records in that stream for the month. Each token increment uses its event month; turns use their start date.',y,size=9.8,lead=12.7,font='Sans',color=sub)+20

y=table(y,['Workflow','Active dates','Records','Time','Measure'],[['First three chats','22','760 turns','–','Chat history'],['Claude Cowork','44','1,493 results','126.18 h','API duration'],['Main Codex thread','68','1,254 turns','137.35 h','Turn duration']],[45,219,303,375,477],19.0,9.15)+9
y=para('API time can overlap; Codex turn durations include waiting. Neither measures human writing time. Capping gaps between events within a Codex turn at five minutes gives 108.08 hours.',y,size=10.6,lead=13.7,font='Sans',color=sub)+21
label(L,y,'Claude Cowork   /   4 July to 26 August 2026')
y+=9;y=table(y,['Cowork group','Sessions','Results','Output tokens','Logged USD'],[[name,k,fmt(a[g]['results']),fmt(a[g]['out']),f"{a[g]['costUSD']:,.2f}"] for name,g,k in [('Main conversation','Work',1),('Next chapter','chapter',44),('Bookwide rewrite','rewrite',98)]],[45,233,292,384,477],19,9.5)

y=para('The three groups comprise 143 sessions. All 1,493 result IDs were distinct. Thirty-eight results were marked as errors; any recorded usage is included.',y+8,size=10.3,lead=13.6,font='Sans',color=sub)+19
y=fact('Main Codex thread   /   12 August to 28 December 2026','1,232 turns completed, 15 were interrupted and seven failed. Median duration: 108 seconds. The log lists 11,360 commands, 1,695 file changes, 398 searches and 221 context compactions.',y)
check(y)

y=start('Evidence   /   editorial work','Conversations and revisions','The PASSES project lists 178 ChatGPT conversations. The text counts below cover only the first three. Each unit is a string separated by whitespace, not a model token.')
y=table(y,['First three conversations','Turns','User units','AI units'],[[v['title'],fmt(v['turns']),fmt(v['counts']['user_words']),fmt(v['counts']['assistant_words'])] for v in d['chatgpt']['firstThree']]+[['Sample total','760','118,757','542,994']],[45,307,389,477],19.5,9.8,True)
y=para('The figures include pasted text and markup. The export capped 62 messages at 20,000 characters. The main Codex thread separately contains 1,428 user messages and 1,267 final-answer records.',y+9,size=10.4,lead=13.6,font='Sans',color=sub)+22
label(L,y,'September   /   four complete alternatives per chapter')
y+=10;y=table(y,['Chapter','Start','4 proposals','Assembly','Still exact'],[[t,fmt(k['baseline']),fmt(k['draftWords']),fmt(k['assembly']),f"{k['preserved']} / {k['lines']}"] for t,k in zip(['16   Horizon','17   Mock','18   Return'],ar['kingJames'])]+[['Three chapters','16,873','65,264','17,413','63 / 396']],[45,223,318,401,477],20,9.7,True)
y=para('The first three columns count TeX source units separated by whitespace. The twelve proposals yielded a net increase of 540 units across the three assembled chapters.',y+8,size=10.1,lead=12.9,font='Sans',color=sub)+19

y=fact('Exact matches   /   September to December','Of 396 assembled lines of at least 80 characters, 174 matched a proposal but not the starting chapter. Of those, 28 still matched on 28 December. The last column above covers all 396 lines. A punctuation change breaks the match; these figures do not measure authorship.',y)
y=fact('Evaluation and revision records','Passes 100 and 101 each contain 13 PDFs, all 26 distinct. One reading could produce multiple papers. The 4 November questionnaire led to edits in 22 of 24 chapters. The 15 December sentence review recorded 506 passages in 23 chapters and an estimated 1,003 of 12,171 original sentences affected (8.24%).',y)
y=fact('Illustration archive','The main thread records 85 completed image generations. The engraving folder holds 68 distinct PNG studies, of which 21 are used. Files and generation events are separate measures.',y)
check(y)
y=start('Working archive   /   chapter record','The manuscript by chapter','The 28 December reading copy runs to 395 pages. The 24 chapters contain approximately 129,600 words and 69 interview-room openings, excluding the framing leaves and eight loose papers. Bars count saved chapter patches.')
y=table(y,['Chapter','Words, approx.','Rooms','Patches',''],[[f"{k['n']:02d}   "+k['title'],fmt(k['approxWords']),str(k['interviews']),str(k['patches']),''] for k in ar['chapters']],[45,234,291,351,475],16.15,9.4)
for i,k in enumerate(ar['chapters']):box(364,y-(24-i)*16.15+6,109*k['patches']/54,5,rust if k['patches']>=35 else sea)
y+=13
y=para('Of 792 nonempty review diffs, 570 matched the chapter naming rule. They span 219 review folders; 141 cover just one chapter. The five most frequently patched chapters account for 204 of the 570. The figures describe the saved September–December review trail, not chapter quality or the entire drafting history.',y,size=10.8,lead=14.1,font='Sans',color=sub)
y=para('Git history through a7a1261: 441 commits on 71 dates. Of those, 398 non-merge commits touched chapter TeX files, adding 58,253 lines and removing 48,771. Imports and renumbering count.',y+8,size=10.8,lead=14.1,font='Sans',color=sub)
check(y)


c.save()

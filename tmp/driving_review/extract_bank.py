from pathlib import Path
import sys,re,json
sys.path.insert(0,'tmp/pdf_reader')
from pypdf import PdfReader
from pypdf.generic import ContentStream
r=PdfReader('tmp/driving_review/source.pdf')
events=[]
for pn,p in enumerate(r.pages):
    if pn<4: continue
    rects=[]
    for args,op in ContentStream(p.get_contents(),r).operations:
        if op==b're' and 0<float(args[3])<2:
            rects.append(tuple(float(v) for v in args))
    chunks=[]
    def collect(t,cm,tm,font,size):
        if t.strip():
            x,y=float(tm[4]),float(tm[5])
            underline=any(0<y-ry<4 and rx-1<=x<=rx+rw+1 for rx,ry,rw,rh in rects)
            chunks.append((t.strip('\r\n'),x,y,underline))
    p.extract_text(visitor_text=collect)
    last_y=None
    for t,x,y,u in chunks:
        if last_y is not None and abs(y-last_y)>1: events.append(('\n',False,pn+1))
        events.append((t,u,pn+1));last_y=y
    events.append(('\n',False,pn+1))
text='';mask=[];pages=[]
for t,u,pn in events:
    text+=t;mask.extend([u]*len(t));pages.extend([pn]*len(t))
matches=list(re.finditer(r'Câu\s+([\d ]{1,7})\s*[.:]',text))
bank=[]
for i,m in enumerate(matches):
    n=int(m[1].replace(' ','')); end=matches[i+1].start() if i+1<len(matches) else len(text)
    section=text[m.end():end]
    answers=list(re.finditer(r'(?:^|\n| {2,})([1-4])\.(?!\d)\s*',section))
    # A true answer must contain an underlined number or body on its line.
    correct=[];options=[]
    for ai,a in enumerate(answers):
        ae=answers[ai+1].start() if ai+1<len(answers) else len(section)
        absolute=m.end()+a.start(1)
        body=section[a.end():ae]
        options.append((int(a[1]),' '.join(body.split())))
        if any(mask[absolute:absolute+2]): correct.append(int(a[1]))
    bank.append(dict(n=n,page=pages[m.start()],stem=' '.join(section[:answers[0].start() if answers else len(section)].split()),answer=correct,options=options))
Path('tmp/driving_review/bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2),encoding='utf-8')
Path('tmp/driving_review/audit.txt').write_text('\n'.join(f"{b['n']}: {b['stem']} => {b['answer']} "+' / '.join(v for k,v in b['options'] if k in b['answer']) for b in bank),encoding='utf-8')
print('Questions:',len(bank),'IDs complete:',[b['n'] for b in bank]==list(range(1,601)))
print('Uncertain:',[(b['n'],b['answer']) for b in bank if len(b['answer'])!=1])

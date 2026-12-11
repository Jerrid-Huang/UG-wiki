import os, re, html
from html.parser import HTMLParser
SRC='/home/uker/my/wiki/tmp/textbooks/Goodfellow_DeepLearning_html/contents'
OUT='/home/uker/my/wiki/_src/new/goodfellow'
os.makedirs(OUT, exist_ok=True)
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.buf=[]; self.skip=False
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.skip=True
        if tag in ('p','div','br','h1','h2','h3','h4','li','tr'): self.buf.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip=False
    def handle_data(self, d):
        if not self.skip: self.buf.append(d)
files=sorted([f for f in os.listdir(SRC) if f.endswith('.html')])
idx=0
lines=[]
for f in files:
    p=P(); p.feed(open(os.path.join(SRC,f), encoding='iso-8859-1', errors='replace').read())
    txt=''.join(p.buf)
    txt=re.sub(r'[ \t]+',' ',txt); txt=re.sub(r'\n\s*\n+','\n\n',txt).strip()
    idx+=1
    open(os.path.join(OUT,'ch%02d.txt'%idx),'w',encoding='utf-8').write('# %s\n\n'%f+txt)
    lines.append('- ch%02d  %s  (%d chars)'%(idx,f,len(txt)))
open(os.path.join(OUT,'outline.md'),'w',encoding='utf-8').write('# Goodfellow Deep Learning (HTML)\n\n'+'\n'.join(lines)+'\n')
open(os.path.join(OUT,'full.txt'),'w',encoding='utf-8').write('\n'.join(open(os.path.join(OUT,'ch%02d.txt'%i),encoding='utf-8').read() for i in range(1,idx+1)))
print('\n'.join(lines))

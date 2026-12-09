import re
from html.parser import HTMLParser
h=open('/tmp/norms.html',encoding='utf-8').read()
art=h.split('<article',1)[1].split('</article>',1)[0]
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.errs=[]
    def handle_starttag(self, tag, attrs):
        if tag in ('br','img','hr','input','meta','link','source'): return
        self.stack.append((tag, dict(attrs).get('class')))
    def handle_endtag(self, tag):
        if not self.stack: self.errs.append(('extra close', tag)); return
        t,c=self.stack.pop()
        if t!=tag:
            self.errs.append(('mismatch', t, tag, c))
p=P(); p.feed(art)
print('unclosed:', [(t,c) for t,c in p.stack][:10])
print('errors:', p.errs[:10])
# 关键结构
for key in ['admonition abstract','<details','arithmatex','md-typeset__table','<table']:
    print(key, art.count(key))

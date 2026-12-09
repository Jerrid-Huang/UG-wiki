import re, html
h=open('/tmp/norms.html',encoding='utf-8').read()
spans=re.findall(r'<span class="arithmatex">(.*?)</span>', h, re.S)
divs=re.findall(r'<div class="arithmatex">(.*?)</div>', h, re.S)
print('inline spans', len(spans), 'block divs', len(divs))
def check(s, kind):
    out=[]
    if s.count('\\left')!=s.count('\\right'): out.append('left/right')
    if s.count('\\begin')!=s.count('\\end'): out.append('begin/end')
    if s.count('{')!=s.count('}'): out.append('braces')
    if '_' in s and re.search(r'[^\\]_[^\\A-Za-z0-9{ ]', s): out.append('underscore?')
    if '%' in s: out.append('percent')
    if '\\\\' in s and 'begin' not in s: out.append('double-backslash')
    if out: print(kind, out, repr(s[:150]))
bad=0
for s in spans+divs:
    t=html.unescape(s)
    bad+=1
    check(t, 'X')
print('checked', bad)
# 打印所有块级公式开头
for d in divs[:8]: print('DIV:', html.unescape(d)[:100])

import re, html
h=open('/home/uker/my/wiki/site/math/numerical-linear-algebra/norms/index.html',encoding='utf-8').read()
art=h.split('<article',1)[1].split('</article>',1)[0]
# 去掉脚本与样式
art=re.sub(r'<script[\s\S]*?</script>','',art)
txt=re.sub(r'<[^>]+>','',art)
txt=html.unescape(txt)
txt=re.sub(r'\n{2,}','\n',txt)
print(txt[:1800])
print('==== 可疑片段 ====')
for pat in ['\\((', '\\]\\)', '$$', '&lt;', '&amp;', '\\\\(', 'undefined', 'None']:
    if pat in txt: print('FOUND', repr(pat), txt.count(pat))

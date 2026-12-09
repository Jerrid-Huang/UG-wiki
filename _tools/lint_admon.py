import os, re, glob
DOCS='/home/uker/my/wiki/docs'
bad=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    lines=open(f,encoding='utf-8').read().split('\n')
    for i,l in enumerate(lines):
        if re.match(r'^(!{3}|\?{3})\s+\S', l):
            # 前一行必须为空，或本块是列表/缩进内的嵌套块
            if i>0 and lines[i-1].strip()!='' and not lines[i-1].startswith('    '):
                bad.append((rel,i+1,l[:60]))
print('admonitions not preceded by blank line:', len(bad))
for b in bad[:20]: print(b)

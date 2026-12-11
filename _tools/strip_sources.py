import re, os, glob
DOCS='/home/uker/my/wiki/docs'
changed=0; removed=0
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if rel in ('appendix/sources.md','about.md'): continue
    lines=open(f,encoding='utf-8').read().split('\n')
    out=[]; i=0; ch=False
    while i < len(lines):
        if re.match(r'^##\s*(教材出处|教材来源|参考教材|教材)$', lines[i]):
            j=i+1
            while j < len(lines) and not re.match(r'^##\s', lines[j]): j+=1
            removed+=1; ch=True; i=j; continue
        out.append(lines[i]); i+=1
    if ch:
        while out and out[-1].strip()=='' : out.pop()
        open(f,'w',encoding='utf-8').write('\n'.join(out)+'\n')
        changed+=1
print('files changed', changed, 'sections removed', removed)

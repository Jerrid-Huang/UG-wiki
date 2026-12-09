import os, re, glob
DOCS='/home/uker/my/wiki/docs'
BT=chr(96)
issues=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    lines=open(f,encoding='utf-8').read().split('\n')
    for i,l in enumerate(lines):
        if l.startswith(BT) or l.startswith('    '): continue
        if '\(' in l or '\[' in l:
            issues.append((rel,i+1,'delim',l[:70]))
        if '$$' in l and l.strip()!='$$' and not l.strip().startswith('$$'):
            issues.append((rel,i+1,'dollar not alone',l[:70]))
        if l.count('$$')==1 and l.strip()!='$$':
            issues.append((rel,i+1,'dollar odd',l[:70]))
print(len(issues),'issues')
for x in issues[:40]: print(x)

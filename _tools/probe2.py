import re
p='/home/uker/my/wiki/docs/physics/quantum/light.md'
lines=open(p,encoding='utf-8').read().split('\n')
hdr=re.compile(r'^(!!!|\?\?\?)\s+\S')
i=0;n=0
while i<len(lines):
    if hdr.match(lines[i]):
        j=i+1
        while j<len(lines):
            l=lines[j]
            if l=='':
                k=j+1
                while k<len(lines) and lines[k].strip()=='': k+=1
                if k<len(lines) and lines[k].startswith('    '):
                    n+=1
                    print('--- truly empty at line',j+1,'(header',i+1,')')
                    for t in range(max(0,j-2),min(len(lines),j+3)):
                        print(('E' if lines[t]=='' else ' '), repr(lines[t])[:100])
                    if n>=2: raise SystemExit
                else: break
            elif l.startswith('    '): pass
            else: break
            j+=1
    i+=1

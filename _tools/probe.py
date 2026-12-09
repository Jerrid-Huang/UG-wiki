import re
p='/home/uker/my/wiki/docs/systems/os/process.md'
lines=open(p,encoding='utf-8').read().split('\n')
hdr=re.compile(r'^(!!!|\?\?\?)\s+\S')
i=0;n=0
while i<len(lines):
    if hdr.match(lines[i]):
        j=i+1
        while j<len(lines):
            l=lines[j]
            if l.strip()=='':
                k=j+1
                while k<len(lines) and lines[k].strip()=='': k+=1
                if k<len(lines) and lines[k].startswith('    '):
                    n+=1
                    print('--- line',j+1,'header line',i+1)
                    for t in range(max(0,j-3),min(len(lines),j+4)):
                        print(repr(lines[t])[:90])
                    if n>=3: raise SystemExit
                else: break
            elif l.startswith('    '): pass
            else: break
            j+=1
    i+=1

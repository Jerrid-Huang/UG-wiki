import os, re, glob
DOCS='/home/uker/my/wiki/docs'
FENCE=chr(96)*3
def analyze(path):
    lines=open(path,encoding='utf-8').read().split('\n')
    infence=False; out=[]
    for i,l in enumerate(lines):
        st=l.strip()
        if st.startswith(FENCE) or st.startswith('~~~'):
            infence = not infence; out.append(l); continue
        out.append(l)
    return out
tot={'before':0,'after':0}; files={}
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    lines=open(f,encoding='utf-8').read().split('\n')
    infence=False; b=a=0
    i=0
    while i < len(lines):
        st=lines[i].strip()
        if st.startswith(FENCE) or st.startswith('~~~'):
            infence = not infence; i+=1; continue
        if infence: i+=1; continue
        if st.startswith('$$'):
            one = st.endswith('$$') and len(st)>2
            if one: j=i
            else:
                j=i+1
                while j < len(lines) and not lines[j].strip().endswith('$$'): j+=1
            if i>0 and lines[i-1].strip()!='' and not lines[i-1].strip().startswith('$$'): b+=1
            if j+1 < len(lines) and lines[j+1].strip()!='': a+=1
            i=j+1; continue
        i+=1
    if b or a: files[rel]=(b,a); tot['before']+=b; tot['after']+=a
print('violations before/after:', tot, 'files:', len(files))
for k,v in sorted(files.items(), key=lambda x:-(x[1][0]+x[1][1]))[:12]: print(v,k)

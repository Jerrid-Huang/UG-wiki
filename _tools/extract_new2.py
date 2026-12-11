import fitz, os, json, re
SRC='/home/uker/my/wiki/tmp/textbooks'; OUT='/home/uker/my/wiki/_src/new2'
BOOKS=[('grimmett','redirection'),('clrs3','redirection(1)'),('clrs4','redirection(2)'),('folland','redirection(4)'),
       ('mechanics2','redirection(14)'),('em','redirection(15)'),('griffiths','redirection(6)'),('jackson','redirection(3)'),
       ('circuits2','redirection(16)'),('dirac','redirection(10)')]
os.makedirs(OUT,exist_ok=True)
summ=[]
for slug,fn in BOOKS:
    d=fitz.open(os.path.join(SRC,fn)); n=d.page_count
    pages=[]
    for i in range(n):
        try: pages.append(d[i].get_text())
        except Exception: pages.append('')
    toc=d.get_toc()
    sel=[(t[1].strip(), t[2]-1) for t in toc if t[0]==1]
    if len(sel)<3:
        sel=[]
        step=max(15, n//8)
        for k in range(0,n,step): sel.append(('chunk-%02d'%(k//step+1), k))
    od=os.path.join(OUT,slug); os.makedirs(od,exist_ok=True)
    full=[]
    for i,t in enumerate(pages): full.append('===== PAGE %d =====\n%s'%(i+1,t))
    open(os.path.join(od,'full.txt'),'w',encoding='utf-8').write('\n'.join(full))
    marks=[]
    for k,(title,st) in enumerate(sel):
        en = sel[k+1][1] if k+1<len(sel) else n
        chunk='\n'.join(full[st:en])
        open(os.path.join(od,'ch%02d.txt'%k),'w',encoding='utf-8').write(chunk)
        marks.append({'n':k,'title':title,'pages':[st+1,en],'chars':len(chunk)})
    open(os.path.join(od,'outline.md'),'w',encoding='utf-8').write(
      '# %s\n\n'+'\n'.join('- %02d %s（p.%d–%d，%d 字符）'%(m['n'],m['title'],m['pages'][0],m['pages'][1],m['chars']) for m in marks))
    json.dump({'slug':slug,'file':fn,'pages':n,'chapters':marks}, open(os.path.join(od,'meta.json'),'w'), ensure_ascii=False, indent=1)
    textlen=sum(len(p) for p in pages)
    summ.append((slug,n,len(marks),textlen))
for s in summ: print('%-12s pages=%-5d chapters=%-3d textchars=%d'%s)

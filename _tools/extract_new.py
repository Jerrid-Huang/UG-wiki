import fitz, os, json, re
SRC='/home/uker/my/wiki/tmp/textbooks'
OUT='/home/uker/my/wiki/_src/new'
BOOKS=[
 ('axler','Axler_Linear_Algebra_Done_Right_4e.pdf'),
 ('roman','Roman_Advanced_Linear_Algebra_3e.pdf'),
 ('lebl-analysis','Lebl_Basic_Analysis_Real_Analysis.pdf'),
 ('hunter','Hunter_Introduction_to_Analysis.pdf'),
 ('lebl-ode','Lebl_Notes_on_Diffy_Qs.pdf'),
 ('forallx','forallx_An_Open_Introduction_to_Formal_Logic.pdf'),
 ('boyd','Boyd_Vandenberghe_Convex_Optimization_2004.pdf'),
 ('erickson','Erickson_Algorithms.pdf'),
 ('morin','Morin_Open_Data_Structures.pdf'),
 ('bailis','Bailis_Red_Book_Readings_in_Database_Systems_5e.pdf'),
 ('bishop','Bishop_Deep_Learning_Foundations_and_Concepts.pdf'),
 ('prince','Prince_Understanding_Deep_Learning.pdf'),
 ('d2l','Zhang_Dive_Into_Deep_Learning_zh.pdf'),
 ('gottfried','Gottfried_Yan_Quantum_Mechanics_Fundamentals_2e.pdf'),
 ('cohen','redirection(7)'),
]
os.makedirs(OUT,exist_ok=True)
summary={}
for slug,fn in BOOKS:
    p=os.path.join(SRC,fn)
    d=fitz.open(p); n=d.page_count
    pages=[]
    for i in range(n):
        try: pages.append(d[i].get_text())
        except Exception: pages.append('')
    toc=d.get_toc()
    chapters=[]
    lvl=None
    for cand in (1,2):
        got=[e for e in toc if e[0]==cand and 1<=e[2]<=n]
        if len(got)>=4: lvl=cand; break
    if lvl:
        chs=[]; seen=set()
        for l,t,pg in toc:
            if l!=lvl or not (1<=pg<=n): continue
            key=(t.strip(),pg)
            if key in seen: continue
            seen.add(key); chs.append((t.strip(),pg))
        chs.sort(key=lambda x:x[1])
        for idx,(t,pg) in enumerate(chs):
            end=chs[idx+1][1]-1 if idx+1<len(chs) else n
            if end<pg: end=pg
            chapters.append({'no':idx+1,'title':t,'start':pg,'end':end})
    if not chapters:
        step=max(1,(n+9)//10); s=1; k=1
        while s<=n:
            e=min(n,s+step-1); chapters.append({'no':k,'title':'p.%d-%d'%(s,e),'start':s,'end':e}); k+=1; s=e+1
    bdir=os.path.join(OUT,slug); os.makedirs(bdir,exist_ok=True)
    with open(os.path.join(bdir,'full.txt'),'w',encoding='utf-8') as f:
        f.write('# %s  (%d pages)\n'%(fn,n))
        for i,t in enumerate(pages):
            f.write('\n===== PAGE %d =====\n'%i)
            f.write(t)
    for c in chapters:
        body=''.join('\n===== PAGE %d =====\n'%i + pages[i-1] for i in range(c['start'],c['end']+1))
        fnc='ch%02d.txt'%c['no']
        with open(os.path.join(bdir,fnc),'w',encoding='utf-8') as f:
            f.write('# %s — %s (PDF p.%d-%d)\n'%(fn,c['title'],c['start'],c['end']))
            f.write(body)
        c['file']=fnc; c['chars']=len(body)
    total=sum(len(t) for t in pages)
    json.dump({'slug':slug,'file':fn,'pages':n,'chars':total,'toc_level':lvl,'chapters':chapters},
              open(os.path.join(bdir,'meta.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    summary[slug]={'pages':n,'chars':total,'chapters':len(chapters),'toc':lvl}
    d.close()
    print(slug, n, total, len(chapters), lvl, flush=True)
json.dump(summary, open(os.path.join(OUT,'_summary.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)

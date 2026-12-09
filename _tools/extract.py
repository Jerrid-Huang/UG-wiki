import fitz, os, json, re, unicodedata

SRC='/home/uker/my/textbooks'
OUT='/home/uker/my/wiki/_src'
BOOKS = [
 ('算法导论.pdf','clrs-zh','算法导论（CLRS 中文版）'),
 ('Introduction to Algorithms.pdf','clrs-en','Introduction to Algorithms (CLRS)'),
 ('Introduction to Computing Systems.pdf','ics','计算机系统概论 (Patt & Patel)'),
 ('图论导引.pdf','graph-west','图论导引 (West)'),
 ('操作系统.pdf','os','操作系统'),
 ('数值分析.pdf','num-analysis','数值分析'),
 ('数值线性代数.pdf','num-linalg','数值线性代数'),
 ('数学物理方法.pdf','math-physics','数学物理方法'),
 ('数理逻辑.pdf','logic','数理逻辑'),
 ('数字电路.pdf','digital-circuits','数字电路 / 电子技术基础'),
 ('模拟电路.pdf','analog-circuits','模拟电路'),
 ('算法心得：高效算法的奥秘（第2版）.pdf','hackers-delight','算法心得：高效算法的奥秘'),
 ('编译原理 (清华大学出版社).pdf','compilers-tsinghua','编译原理（清华大学出版社）'),
 ('编译原理.pdf','compilers','编译原理'),
 ('计算机网络  自顶向下方法（第七版）.pdf','networking','计算机网络：自顶向下方法（第七版）'),
 ('量子物理.pdf','quantum','量子物理'),
 ('随机过程.pdf','stochastic','随机过程'),
 ('随机过程_答案.pdf','stochastic-solutions','随机过程习题解答'),
]

def slugify(s):
    return s

os.makedirs(OUT, exist_ok=True)
summary={}
for fn, slug, title in BOOKS:
    p=os.path.join(SRC,fn)
    d=fitz.open(p)
    n=d.page_count
    pages=[]
    for i in range(n):
        try:
            t=d[i].get_text()
        except Exception:
            t=''
        pages.append(t)
    toc=d.get_toc()
    # chapter boundaries from level-1 toc entries (fallback level 2/3)
    entries=[(l,t,pg) for l,t,pg in toc if pg and 1<=pg<=n]
    lvl=None
    for cand in (1,2,3):
        got=[e for e in entries if e[0]==cand]
        if len(got)>=3:
            lvl=cand; break
    chapters=[]
    if lvl is not None:
        ch=[e for e in entries if e[0]==lvl]
        # dedupe and sort by page
        seen=set(); chs=[]
        for l,t,pg in ch:
            key=(t.strip(),pg)
            if key in seen: continue
            seen.add(key); chs.append((t.strip(),pg))
        chs.sort(key=lambda x:x[1])
        for idx,(t,pg) in enumerate(chs):
            start=pg
            end=(chs[idx+1][1]-1) if idx+1<len(chs) else n
            if end<start: end=start
            chapters.append({'no':idx+1,'title':t,'start':start,'end':end})
    if not chapters:
        # fallback: equal page blocks of ~40 pages
        step=40; k=1; s=1
        while s<=n:
            e=min(n,s+step-1)
            chapters.append({'no':k,'title':f'第 {s}-{e} 页','start':s,'end':e})
            k+=1; s=e+1
    bdir=os.path.join(OUT,slug)
    os.makedirs(bdir, exist_ok=True)
    # full text
    with open(os.path.join(bdir,'full.txt'),'w',encoding='utf-8') as f:
        f.write(f'# {title}\n# source: {fn}  pages={n}\n')
        for i,t in enumerate(pages):
            f.write(f'\n===== PAGE {i+1} =====\n')
            f.write(t)
    # chapter files
    for c in chapters:
        txt=[]
        for i in range(c['start'], c['end']+1):
            txt.append(f'\n===== PAGE {i} =====\n')
            txt.append(pages[i-1])
        body=''.join(txt)
        fnc=os.path.join(bdir, 'ch%02d.txt'%c['no'])
        with open(fnc,'w',encoding='utf-8') as f:
            f.write(f'# {title} — {c["title"]}  (PDF p.{c["start"]}-{c["end"]})\n')
            f.write(body)
        c['file']='ch%02d.txt'%c['no']
        c['chars']=len(body)
    total_chars=sum(len(t) for t in pages)
    meta={'slug':slug,'title':title,'file':fn,'pages':n,'total_chars':total_chars,'toc_level':lvl,'chapters':chapters}
    with open(os.path.join(bdir,'meta.json'),'w',encoding='utf-8') as f:
        json.dump(meta,f,ensure_ascii=False,indent=1)
    summary[slug]={'title':title,'pages':n,'chars':total_chars,'chapters':len(chapters),'toc_level':lvl}
    d.close()
    print('OK', slug, n, total_chars, len(chapters), 'toc_lvl', lvl)
with open(os.path.join(OUT,'_summary.json'),'w',encoding='utf-8') as f:
    json.dump(summary,f,ensure_ascii=False,indent=1)

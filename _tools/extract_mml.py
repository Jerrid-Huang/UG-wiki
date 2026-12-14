import fitz, os, json
src='/tmp/mml-book.pdf'; out='/home/uker/my/wiki/_src/new2/deisenroth'
os.makedirs(out, exist_ok=True)
d=fitz.open(src)
chs=[(t,p) for l,t,p in d.get_toc() if l==2 and not t.strip().lower().startswith(('exercises','references','index','bibliography'))]
print('chapters:', len(chs))
for t,p in chs: print('  ',p,t[:55])
pages=[d[i].get_text() for i in range(d.page_count)]
open(os.path.join(out,'full.txt'),'w',encoding='utf-8').write('\n'.join('===== PAGE %d =====\n%s'%(i+1,t) for i,t in enumerate(pages)))
for k,(t,start) in enumerate(chs):
    end = chs[k+1][1]-1 if k+1 < len(chs) else d.page_count
    body='\n'.join('===== PAGE %d =====\n%s'%(i+1,pages[i]) for i in range(start-1, min(end,d.page_count)))
    fn=os.path.join(out,'ch%02d.txt'%(k+1)); open(fn,'w',encoding='utf-8').write(body)
    print('  wrote', os.path.basename(fn), len(body), 'chars', '|', t[:40])
json.dump({'title':'Mathematics for Machine Learning','authors':'Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong','pages':d.page_count,
 'chapters':[{'n':k+1,'title':t,'start':p} for k,(t,p) in enumerate(chs)]},
 open(os.path.join(out,'meta.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)

import fitz, os, glob, re
src='/home/uker/my/courses/最优化理论/courseware'
out='/home/uker/my/wiki/_src/opt'
os.makedirs(out, exist_ok=True)
names={}
for f in sorted(glob.glob(src+'/*.pdf')):
    base=os.path.basename(f)[:-4]
    doc=fitz.open(f)
    parts=[]
    for i,page in enumerate(doc, start=1):
        parts.append('\n===== PAGE %d =====\n'%i)
        parts.append(page.get_text())
    open(os.path.join(out, base+'.txt'),'w',encoding='utf-8').write('\n'.join(parts))
    toc=doc.get_toc()
    with open(os.path.join(out, base+'.outline.md'),'w',encoding='utf-8') as g:
        g.write('# %s (TOC)\n\n'%base)
        for lvl,title,pg in toc:
            g.write('%s- [p.%d] %s\n'%('  '*(lvl-1), pg, title))
    names[base]=(doc.page_count, len(toc))
print(names)
print('sizes:', {k:os.path.getsize(os.path.join(out,k+'.txt')) for k in names})

import fitz, os, json
src='/home/uker/my/textbooks'
for fn in sorted(os.listdir(src)):
    if not fn.lower().endswith('.pdf'): continue
    d=fitz.open(os.path.join(src,fn))
    m=d.metadata or {}
    print('##', fn, '| pages', d.page_count)
    for k in ('title','author','subject','creator','producer'):
        v=(m.get(k) or '').strip()
        if v: print('   ',k,':',v[:120])
    d.close()

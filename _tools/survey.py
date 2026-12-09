import fitz, os, json
src='/home/uker/my/textbooks'
rows=[]
for fn in sorted(os.listdir(src)):
    if not fn.lower().endswith('.pdf'): continue
    p=os.path.join(src,fn)
    try:
        d=fitz.open(p)
    except Exception as e:
        rows.append((fn,'ERR',str(e)[:80],0,0)); continue
    n=d.page_count
    chars=0; sample=0
    step=max(1,n//25)
    for i in range(0, n, step):
        try: t=d[i].get_text()
        except Exception: t=''
        chars+=len(t); sample+=1
    toc=d.get_toc()
    rows.append((fn, n, round(chars/max(1,sample)), len(toc)))
    d.close()
for r in rows: print(r)

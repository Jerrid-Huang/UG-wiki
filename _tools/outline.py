import fitz, os, json
SRC='/home/uker/my/textbooks'
OUT='/home/uker/my/wiki/_src'
BOOKS=[('操作系统.pdf','os'),('数理逻辑.pdf','logic'),('编译原理 (清华大学出版社).pdf','compilers-tsinghua'),('计算机网络  自顶向下方法（第七版）.pdf','networking'),('图论导引.pdf','graph-west'),('随机过程.pdf','stochastic'),('Introduction to Computing Systems.pdf','ics'),('算法导论.pdf','clrs-zh'),('Introduction to Algorithms.pdf','clrs-en'),('量子物理.pdf','quantum'),('数学物理方法.pdf','math-physics'),('算法心得：高效算法的奥秘（第2版）.pdf','hackers-delight')]
for fn,slug in BOOKS:
    d=fitz.open(os.path.join(SRC,fn)); t=d.get_toc(); n=d.page_count
    lines=[f'# {fn} 目录（PDF 页码，共 {n} 页）','']
    for l,ti,pg in t:
        if l>3: continue
        lines.append('  '*(l-1)+f'- p.{pg}  {ti}')
    with open(os.path.join(OUT,slug,'outline.md'),'w',encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(slug,'toc',len(t),'lines',len(lines))

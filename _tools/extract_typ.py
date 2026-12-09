import re, os, glob
src='/home/uker/my/courses/最优化理论/slides'
out='/home/uker/my/wiki/_src/opt_typ'
os.makedirs(out, exist_ok=True)
# 去掉 Typst 结构性指令，保留文字与数学
pat_wrap = re.compile(r'#(text|align|block|blank|box|grid|table|figure|image|v|h)\([^()]*(?:\([^()]*\)[^()]*)*\)\[')
for f in sorted(glob.glob(src+'/ch*.typ')):
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'^#(?:import|show|set).*$', '', t, flags=re.M)
    t=pat_wrap.sub('', t)
    t=t.replace(']]', '')
    t=re.sub(r'(?m)^(?!.*\[).*\]\s*
    t=re.sub(r'\n{3,}', '\n\n', t)
    name=os.path.basename(f).replace('.typ','.txt')
    open(os.path.join(out,name),'w',encoding='utf-8').write(t)
    print(name, len(t))
# 复习课件也清洗一份
t=open(src+'/review.typ',encoding='utf-8').read()
t=re.sub(r'^#(?:import|show|set).*$', '', t, flags=re.M)
t=pat_wrap.sub('', t)
t=re.sub(r'^\s*\]\s*$', '', t, flags=re.M)
open(os.path.join(out,'review.txt'),'w',encoding='utf-8').write(t)
print('review.txt', len(t))
, lambda m: m.group(0)[:-1], t)
    t=re.sub(r'\n{3,}', '\n\n', t)
    name=os.path.basename(f).replace('.typ','.txt')
    open(os.path.join(out,name),'w',encoding='utf-8').write(t)
    print(name, len(t))
# 复习课件也清洗一份
t=open(src+'/review.typ',encoding='utf-8').read()
t=re.sub(r'^#(?:import|show|set).*$', '', t, flags=re.M)
t=pat_wrap.sub('', t)
t=re.sub(r'^\s*\]\s*$', '', t, flags=re.M)
open(os.path.join(out,'review.txt'),'w',encoding='utf-8').write(t)
print('review.txt', len(t))

import os, re, json
DOCS='/home/uker/my/wiki/docs'
DS='ds'; ALGO='algo'; GRAPH='graph'; MISC='misc'
moves={}
for f in ['elementary-ds','hash','bst','red-black','btree','heap-ds','dsu']:
    moves['algorithm/%s.md'%f] = '%s/%s.md'%(DS,f)
for f in ['asymptotics','recurrences','probabilistic','amortized','elementary-sorting','quicksort','heapsort','linear-sorting','order-statistics','divide-conquer','dp','greedy']:
    moves['algorithm/%s.md'%f] = '%s/%s.md'%(ALGO,f)
for f in ['graph-basic','mst','sssp','apsp','maxflow']:
    moves['algorithm/%s.md'%f] = '%s/%s.md'%(GRAPH,f)
for f in ['number-theory','string','geometry','np','approximation','bit-tricks']:
    moves['algorithm/%s.md'%f] = '%s/%s.md'%(MISC,f)
moves['algorithm/index.md'] = '%s/index.md'%ALGO
# 图论整体迁移
for fn in os.listdir(os.path.join(DOCS,'math/graph-theory')):
    if fn.endswith('.md'):
        moves['math/graph-theory/'+fn] = 'graph/'+fn
print('moves:', len(moves))
# 读取内容（移动前）
content={}
for old in list(moves)+[p for p in [] ]:
    p=os.path.join(DOCS,old)
    if os.path.exists(p): content[old]=open(p,encoding='utf-8').read()
# 重写链接
link_re=re.compile(r'\]\(([^)\s]+?)(#[^)]*)?\)')
def rewrite(text, old_dir, new_dir):
    def rep(m):
        tgt, anchor = m.group(1), (m.group(2) or '')
        if tgt.startswith(('http://','https://','mailto:','#')): return m.group(0)
        if '.md' not in tgt: return m.group(0)
        abs_old=os.path.normpath(os.path.join(old_dir, tgt))
        abs_new=moves.get(abs_old, abs_old)
        rel=os.path.relpath(abs_new, new_dir).replace(os.sep,'/')
        return '](%s%s)'%(rel, anchor)
    return link_re.sub(rep, text)
# 移动并写回
for old,new in moves.items():
    src=os.path.join(DOCS,old); dst=os.path.join(DOCS,new)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if old in content:
        open(dst,'w',encoding='utf-8').write(rewrite(content[old], os.path.dirname(old), os.path.dirname(new)))
        os.remove(src)
# 其余未移动文件：只需按新路径修正链接
allmd=[]
for root, dirs, files in os.walk(DOCS):
    for fn in files:
        if fn.endswith('.md'):
            allmd.append(os.path.relpath(os.path.join(root,fn), DOCS))
newpos={v:k for k,v in moves.items()}
changed=0
for rel in sorted(allmd):
    p=os.path.join(DOCS,rel)
    old_place = newpos.get(rel, rel)
    if old_place != rel:   # 已经处理过移动文件
        continue
    t=open(p,encoding='utf-8').read()
    t2=rewrite(t, os.path.dirname(old_place), os.path.dirname(rel))
    if t2!=t:
        open(p,'w',encoding='utf-8').write(t2); changed+=1
print('unmoved files with rewritten links:', changed)
# 清理空目录
for d in ['algorithm','math/graph-theory']:
    dp=os.path.join(DOCS,d)
    if os.path.isdir(dp) and not os.listdir(dp): os.rmdir(dp)
print('remaining top dirs:', sorted(os.listdir(DOCS)))

import os, re, yaml
DOCS='/home/uker/my/wiki/docs'
raw=open('/home/uker/my/wiki/mkdocs.yml',encoding='utf-8').read()
start=raw.index('nav:')
end=raw.index('markdown_extensions:')
cfg=yaml.safe_load(raw[start:end])
ap=os.path.join(DOCS,'appendix/all-pages.md')
txt=open(ap,encoding='utf-8').read()
desc={}
for line in txt.split('\n'):
    m=re.match(r'\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*([^|]+?)\s*\|', line)
    if m:
        rel=os.path.relpath(os.path.normpath(os.path.join(DOCS+'/appendix', m.group(2))), DOCS).replace(os.sep,'/')
        desc[rel]=m.group(3).strip()
def walk(node, tab, group, out):
    if isinstance(node, str):
        out.append((tab, group, node)); return
    if isinstance(node, list):
        for it in node: walk(it, tab, group, out)
        return
    for k, v in node.items():
        if isinstance(v, str): out.append((tab, group, v))
        else: walk(v, k if tab is None else tab, k, out)
items=[]
for entry in cfg['nav']:
    walk(entry, None, None, items)
rows=[]
seen=set()
for tab, group, path in items:
    if not path.endswith('.md') or os.path.basename(path) == 'index.md': continue
    if path in ('guide.md','about.md','index.md'): continue
    if path in seen: continue
    seen.add(path)
    p=os.path.join(DOCS,path)
    title=''
    for line in open(p,encoding='utf-8'):
        if line.startswith('# '): title=line[2:].strip(); break
    rows.append((tab, group or tab, path, title, desc.get(path,'')))
refs = sum(1 for r in rows if r[0] == '附录')
knowledge = len(rows) - refs
out=['# 全部页面索引','',
 f'全站 {knowledge} 个知识点页面与 {refs} 个参考页的一览表，按数学 / 物理 / 电子与信息 / 计算机四大模块及其方向的顺序排列。适合用来快速定位“某个知识点在哪一页”。','',
 '!!! tip "怎么用"',
 '    - 想按主题浏览：从顶部导航进入对应栏目；',
 '    - 想找某个名词：用右上角搜索（支持中文分词）；',
 '    - 想按先修顺序阅读：看[学习路线图](roadmap.md)。','']
curtab=None
for tab, group, path, title, d in rows:
    if tab != curtab:
        out.append('## '+tab); out.append('')
        out.append('| 页面 | 主要内容 | 小节 |'); out.append('| :--- | :--- | :--- |')
        curtab=tab
    target=os.path.relpath(os.path.join(DOCS,path), DOCS+'/appendix').replace(os.sep,'/')
    g = group if group!=tab else '—'
    out.append('| [%s](%s) | %s | %s |'%(title, target, d or '—', g))
    nextrow = rows[rows.index((tab,group,path,title,d))+1] if rows.index((tab,group,path,title,d))+1 < len(rows) else None
    if nextrow and nextrow[0]!=tab: out.append('')
out.append('')
out.append('共 %d 个页面。'%len(rows))
open(ap,'w',encoding='utf-8').write('\n'.join(out)+'\n')
print('rows:', len(rows))
for r in rows[:3]: print(r[:2], r[2])

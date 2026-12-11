import re, os
DOCS='/home/uker/my/wiki/docs'
# 1) 删除来源页
p=os.path.join(DOCS,'appendix/sources.md')
if os.path.exists(p): os.remove(p); print('deleted sources.md')
def edit(rel, fn):
    p=os.path.join(DOCS,rel); s=open(p,encoding='utf-8').read(); o=s
    s=fn(s)
    if s!=o: open(p,'w',encoding='utf-8').write(s)
# 2) 清理各处链接与句子
edit('guide.md', lambda s: s.replace('18 部教材与 1 套讲义的完整书目、章节结构与页面映射见 [教材索引](appendix/sources.md)。',
                                     '页面的组织方式与写作约定见[阅读指南](guide.md)本身，站点的整体说明见[关于本站](about.md)。'))
def f_about(s):
    s=s.replace('完整书目、页数与章节对照见 [教材索引](appendix/sources.md)。','页面如何组织见本节末尾的「如何继续维护」。')
    s=s.replace('- [教材索引与页码对照](appendix/sources.md)\n','')
    s=s.replace('本页为制作说明，不引用具体教材章节；全部教材书目见 [教材索引](appendix/sources.md)。','本页为制作说明，不对应任何具体书目。')
    return s
edit('about.md', f_about)
for rel in ['appendix/glossary.md','appendix/roadmap.md','appendix/notation.md']:
    def f(s):
        s=re.sub(r'^-\s*\[出处索引\]\(sources\.md\).*\n','',s,flags=re.M)
        s=s.replace('、[出处索引](sources.md)','')
        s=s.replace('，各页的来源见[出处索引](sources.md)','')
        s=s.replace('后续：与[术语表（中英对照）](glossary.md)、[出处索引](sources.md)配合使用','后续：与[术语表（中英对照）](glossary.md)配合使用')
        return s
    edit(rel, f)
edit('appendix/index.md', lambda s: re.sub(r'^\|.*sources\.md.*\n','',s,flags=re.M).replace('；想知道某一页出自哪本书哪一章查[教材索引](sources.md)',''))
edit('index.md', lambda s: s.replace('与[关于本站](about.md)','与[关于本站](about.md)'))
print('done')

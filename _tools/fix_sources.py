import re
p='/home/uker/my/wiki/docs/appendix/sources.md'
t=open(p,encoding='utf-8').read()
# 1. 分区列
m={
'algorithm':'算法、数据结构、图论、专题',
'algorithm（术语与习题对照）':'同上（英文术语对照）',
'algorithm（位运算技巧）':'专题（位运算技巧）',
'math/graph-theory':'图论',
'math/logic':'数学（数理逻辑）',
'math/math-physics':'数学（数学物理方法）',
'math/numerical-analysis':'数学（数值分析）',
'math/numerical-linear-algebra':'数学（数值线性代数）',
'math/probability':'数学（概率与随机过程）',
'math/probability（习题来源）':'数学（概率与随机过程，习题来源）',
'systems/os':'计算机系统（操作系统）',
'systems/network':'计算机系统（计算机网络）',
'systems/ics':'计算机系统（ICS）',
'compiler':'编译原理',
'electronics/digital':'电子电路（数字电路）',
'electronics/analog':'电子电路（模拟电路）',
'physics/quantum':'量子物理',
}
for k,v in m.items():
    t=t.replace('| %s |'%k, '| %s |'%v)
# 2. 分区—页面数表
new2='''## 2. 栏目—教材—页面数

| 栏目 | 小节 | 知识点页面数 |
| :--- | :--- | ---: |
| [数学](../math/index.md) | 数值线性代数 | 8 |
| | 数值分析 | 7 |
| | 概率与随机过程 | 7 |
| | 数理逻辑 | 5 |
| | 数学物理方法 | 11 |
| [数据结构](../ds/index.md) | — | 7 |
| [算法](../algo/index.md) | — | 12 |
| [图论](../graph/index.md) | 理论 11 + 算法 5 | 16 |
| [专题](../misc/index.md) | — | 6 |
| [计算机系统](../systems/index.md) | ICS 9 / 操作系统 12 / 计算机网络 10 | 31 |
| [编译原理](../compiler/index.md) | — | 8 |
| [电子电路](../electronics/index.md) | 数字 9 / 模拟 10 | 19 |
| [量子物理](../physics/index.md) | — | 10 |
| **合计** | 10 个栏目 | **147** |

'''
t=re.sub(r'## 2\. 分区—教材—页面数[\s\S]*?(?=\n## 3\.)', new2, t, count=1)
open(p,'w',encoding='utf-8').write(t)
print('ok')

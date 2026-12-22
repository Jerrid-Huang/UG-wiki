# 图论

本区收录 11 个知识点页面，讲图的结构理论：图与树、连通性、匹配、平面性、着色、有向图、图矩阵与复杂网络。最短路径、最小生成树、网络流与最大流等算法统一放在[计算机·算法](../../cs/algo/index.md)的「图算法」组。

## 阅读顺序

[图的基本概念](basics.md) → [树与生成树](trees.md) → [图的表示与遍历](graph-basic.md) → [图的连通性](connectivity.md) → [匹配理论](matching.md)

以上是结构主干。专题部分可按需选读：[Euler 图与 Hamilton 图](euler-hamilton.md)、[图的着色](coloring.md)、[平面图](planar.md)、[有向图](digraph.md)、[图矩阵与图空间](graph-matrix.md)、[无标度图与图计算](scale-free.md)。

图上的算法（最小生成树、最短路、网络流）见[算法](../../cs/algo/index.md)，图的存储与遍历实现见[数据结构](../../cs/ds/graph-storage-traversal.md)。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [图的基本概念](basics.md) | 图与子图、度数与握手定理、同构、路与圈、二部图、矩阵表示 |
| [树与生成树](trees.md) | 树的等价刻画、割边与生成树、Cayley 公式与 Prüfer 编码、Kruskal/Prim 最小生成树 |
| [图的表示与遍历](graph-basic.md) | 邻接矩阵/邻接表/链式前向星、DFS 与 BFS、拓扑排序、连通分量 |
| [图的连通性](connectivity.md) | 割点与块、点/边连通度、Menger 定理、2-连通与 ear 分解 |
| [匹配理论](matching.md) | 匹配与覆盖、Hall 定理、König 定理、Tutte 定理、匈牙利算法、稳定匹配 |
| [Euler 图与 Hamilton 图](euler-hamilton.md) | Euler 回路判定、Fleury/Hierholzer、Hamilton 圈与 Dirac/Ore 条件、TSP 初步 |
| [图的着色](coloring.md) | 顶点着色与色数、Brooks 定理、边着色与 Vizing 定理、色多项式、完美图 |
| [平面图](planar.md) | 平面嵌入与 Euler 公式、围长上界与极大平面图、Kuratowski 定理、对偶图、外平面图 |
| [有向图](digraph.md) | 强连通与竞赛图、传递性、无环性、网络建模 |
| [图矩阵与图空间](graph-matrix.md) | 邻接矩阵与谱、Laplacian、关联矩阵与圈空间、矩阵树定理 |
| [无标度图与图计算](scale-free.md) | 幂律度分布、BA 模型、小世界网络、图计算的存储与并行模型 |

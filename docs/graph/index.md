# 图论

本区收录 16 个知识点页面：11 页图论理论（结构、匹配、着色、平面性、谱与复杂网络）与 5 页图算法（遍历、最小生成树、最短路、最大流）。按「结构 → 算法 → 专题」排列。

## 阅读顺序

[图的基本概念](basics.md) → [树与生成树](trees.md) → [图的表示与遍历](graph-basic.md) → [最小生成树](mst.md) → [单源最短路径](sssp.md) → [全源最短路径](apsp.md) → [图的连通性](connectivity.md) → [匹配理论](matching.md) → [网络流理论](network-flow.md) → [最大流与最小割](maxflow.md)

以上是主干（结构与算法交替）。专题部分可按需选读：[Euler 图与 Hamilton 图](euler-hamilton.md)、[图的着色](coloring.md)、[平面图](planar.md)、[有向图](digraph.md)、[图矩阵与图空间](graph-matrix.md)、[无标度图与图计算](scale-free.md)。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [图的基本概念](basics.md) | 图与子图、度数与握手定理、同构、路与圈、二部图、矩阵表示 |
| [树与生成树](trees.md) | 树的等价刻画、割边与生成树、Cayley 公式与 Prüfer 编码 |
| [图的表示与遍历](graph-basic.md) | 邻接矩阵/邻接表/链式前向星、DFS 与 BFS、拓扑排序、连通分量 |
| [最小生成树](mst.md) | 割性质与环性质、Kruskal、Prim、Borůvka、正确性证明与复杂度 |
| [单源最短路径](sssp.md) | Dijkstra、Bellman–Ford、SPFA、DAG 最短路、负环检测 |
| [全源最短路径](apsp.md) | Floyd–Warshall、Johnson 重赋权、矩阵乘法与 min-plus 闭包 |
| [图的连通性](connectivity.md) | 割点与块、点/边连通度、Menger 定理、2-连通与 ear 分解 |
| [匹配理论](matching.md) | 匹配与覆盖、Hall 定理、König 定理、Tutte 定理、匈牙利算法、稳定匹配 |
| [网络流理论](network-flow.md) | 最大流最小割定理、Ford–Fulkerson、Dinic、最小费用流、匹配建模 |
| [最大流与最小割](maxflow.md) | 残量网络与增广路、Dinic 与 ISAP 实现、割的构造、常见建模 |
| [Euler 图与 Hamilton 图](euler-hamilton.md) | Euler 回路判定、Fleury/Hierholzer、Hamilton 圈与 Dirac/Ore 条件、TSP 初步 |
| [图的着色](coloring.md) | 顶点着色与色数、Brooks 定理、边着色与 Vizing 定理、色多项式、完美图 |
| [平面图](planar.md) | 平面嵌入与 Euler 公式、Kuratowski 定理、对偶图、外平面图、平面性判定 |
| [有向图](digraph.md) | 强连通与竞赛图、传递性、无环性、网络建模 |
| [图矩阵与图空间](graph-matrix.md) | 邻接矩阵与谱、Laplacian、关联矩阵与圈空间、矩阵树定理 |
| [无标度图与图计算](scale-free.md) | 幂律度分布、BA 模型、小世界网络、图计算的存储与并行模型 |

## 教材来源

图论导引（West，中文版，第 1–12 章，302 页）；算法导论（第 3 版）第 22–26 章。

# Euler 图与 Hamilton 图

Euler 图回答“能否一笔画遍所有边”，Hamilton 图回答“能否一次走遍所有顶点”。Euler 性有简洁的度数条件与线性算法，Hamilton 性至今没有已知有效的充要条件。本页先判定 Euler 图并给出 Fleury 与 Hierholzer 算法，再讨论 Hamilton 图的必要与充分条件，最后介绍旅行商问题的近似方法。

!!! tip "前置与后续"
    前置：[图的基本概念](basics.md) 中的度、连通、路与圈。后续：[图矩阵与图空间](graph-matrix.md) 中的圈空间与[网络流理论](../../cs/algo/graph/network-flow.md) 中的路分解；算法实现见[图的表示与遍历](graph-basic.md)。

## 1. Euler 回路与 Euler 迹

本页记 $\nu=|V(G)|$、$\varepsilon=|E(G)|$；所论图除特别说明外为无向图。

!!! abstract "定义 1.1（Euler 迹与 Euler 图）"
    设 $G$ 连通。经过每条边恰好一次的**迹**（trail）称为 **Euler 迹**（Euler trail）；经过每条边恰好一次的**闭迹**称为 **Euler 回路**（Euler circuit）。含有 Euler 回路的图称为 **Euler 图**（Eulerian graph）。

Euler 图的原型是 Königsberg 七桥问题：把四块陆地看作顶点、七座桥看作边，问能否不重复地走遍七座桥后回到出发点；Euler 指出答案取决于各顶点度数的奇偶。这里“恰好一次”是关键：若只要求每条边至少经过一次，问题变为中国邮递员问题，判定不再是简单的度数条件。

!!! abstract "定理 1.1（Euler 图判定）"
    设 $G$ 连通，则下列命题等价：

    (1) $G$ 是 Euler 图；

    (2) $G$ 的每个顶点度数都是偶数；

    (3) $G$ 的边集可分解为若干条边互不相同的圈之并。

??? note "证明"
    **要证**：连通图 $G$ 的三个命题 (1)–(3) 等价。

    (1)$\Rightarrow$(2)：设 $W$ 是 Euler 回路。顶点 $v$ 每在 $W$ 中出现一次就贡献两条关联边，而 $W$ 经过全部边一次，故 $\deg(v)$ 为偶数。

    (2)$\Rightarrow$(3)：由连通性且各点度数为偶，$G$ 不能是树（树有 1 度顶点），故含圈 $C_1$。删去 $C_1$ 的边后各点度数仍为偶；对含边的连通片重复取圈并删除，有限步后得到边不交的圈之并。

    (3)$\Rightarrow$(1)：设 $G=\bigcup_i C_i$。由连通性，可从 $C_1$ 出发，每次把一个与当前闭迹有公共顶点的圈插入，逐步得到经过全部边的闭迹，即 Euler 回路。$\square$

该定理把 Euler 图的存在性转化为可逐点检查的度数条件，并给出边集按圈分解的结构刻画。

!!! abstract "推论 1.2（一笔画判定）"
    设 $G$ 连通。则 $G$ 有 Euler 迹当且仅当 $G$ 的奇度顶点个数为 $0$ 或 $2$。

??? note "推导"
    **要证**：连通图 $G$ 有 Euler 迹 $\iff$ 奇度顶点个数为 $0$ 或 $2$。

    若没有奇度顶点，由定理 1.1，$G$ 有 Euler 回路，从而是 Euler 迹。若恰有两个奇度顶点 $u,v$，在 $G$ 中添加一条 $uv$ 的新边（允许重边），所得图各点度数为偶，故有 Euler 回路；删去新边即得 $G$ 的 Euler 迹。

    反之，若 Euler 迹是闭迹，由定理 1.1 各点度数为偶，奇度顶点为 $0$ 个；若迹非闭，则起点与终点度数为奇、其余点为偶，奇度顶点恰为 $2$ 个。$\square$

于是 Euler 迹的判定只需统计奇度顶点个数；具体构造 Euler 回路见下一节。

特别地，若奇度顶点恰有两个，Euler 迹必从一个出发并在另一个结束；若没有奇度顶点，则可从任一顶点出发并回到该点。

## 2. 求 Euler 回路的算法

Fleury 算法每步避开桥，Hierholzer 算法逐步插入闭迹；两者都依赖剩余图的 Euler 性。

### 2.1 Fleury 算法

Fleury 算法从任一顶点出发，沿未使用的边前进，并遵守一条原则：**除非无路可走，否则不走剩余图的桥**（即删去后使图不连通的边）。

1. 任取起点 $v_0$，令当前迹 $P=v_0$。
2. 设当前位于 $v$；在剩余图中，若 $v$ 有非桥的关联边就选一条，否则选桥。
3. 沿选中的边走到另一端并加入 $P$，重复第 2 步直到无路可走。
4. 若 $G$ 为 Euler 图，停止时 $P$ 即为 Euler 回路。

一次判桥需 $O(\varepsilon)$，每步至多检查 $O(\nu)$ 条候选边，共 $O(\varepsilon)$ 步，朴素实现为 $O(\varepsilon^2\nu)$，只适合教学。

第 2 步判断当前边是否为桥，是 Fleury 算法唯一的额外开销。

!!! abstract "定理 2.1（Fleury 算法的正确性）"
    设 $G$ 是无向 Euler 图，则 Fleury 算法终止时得到的迹是 $G$ 的 Euler 回路。

??? note "证明"
    **要证**：$G$ 为无向 Euler 图时，Fleury 算法终止所得迹 $P_m=v_0e_1v_1\cdots e_mv_m$ 经过全部边且 $v_m=v_0$。

    终止时剩余图 $G_m=G-E(P_m)$ 中没有与 $v_m$ 关联的边。原图各点度数为偶；删去迹后只有起点与终点的度数奇偶性可能改变，故 $v_m\ne v_0$ 时 $v_m$ 应为奇度，与 $\deg_{G_m}(v_m)=0$ 矛盾，于是 $v_m=v_0$。

    若 $G_m$ 仍有边，令 $S$ 为 $G_m$ 中度为正的顶点集，则 $v_0\notin S$。由 $G$ 连通，$S$ 中必有 $P_m$ 上的顶点；取其中最后一个 $v_r$，则 $v_{r+1}\notin S$。这是因为 $v_{r+1}$ 之后的轨迹顶点都不在 $S$，而 $G_m$ 的每条边两端都在 $S$ 中，所以在删去前 $r$ 条边后，$e_{r+1}$ 是 $S$ 与补集间唯一的边，从而是桥。

    $v_r$ 在 $G_m$ 中度数为正偶数，故仍有另一条未用边 $e$；算法选了桥 $e_{r+1}$，说明 $e$ 也是桥，否则按避桥规则应优先选 $e$。但 $e$ 的两端都在 $S$ 中，且 $S$ 内边集与 $G_m$ 相同，故 $G_m$ 含桥。偶度图不含桥（桥的一侧顶点度数和为内部边数的两倍加 $1$，必为奇数），矛盾。$\square$

### 2.2 Hierholzer 算法

1. 从任一顶点出发，沿未使用边一直走到回到起点，得到闭迹 $C$。
2. 若还有未使用边，在 $C$ 上取一个仍有未使用边的顶点，从该点重复第 1 步得到闭迹 $C_H$，把 $C_H$ 插入 $C$。
3. 重复第 2 步直到所有边都被使用，输出 $C$。

用栈实现时每条边至多入栈、出栈一次，时间 $O(\varepsilon)$；普通结构描述为 $O(\varepsilon+\nu^2)$。

!!! abstract "定理 2.2（Hierholzer 算法的正确性）"
    设 $G$ 是连通 Euler 图，则 Hierholzer 算法终止时输出 $G$ 的一条 Euler 回路。

??? note "证明"
    **要证**：连通 Euler 图 $G$ 经 Hierholzer 算法得到的最终闭迹经过全部边。

    算法每轮得到边不重复的闭迹。删去该闭迹的边后，各顶点度数减少偶数，故每个含边连通片仍全为偶度；由定理 1.1，它有 Euler 回路。因 $G$ 连通，含未使用边的连通片 $H$ 与当前闭迹 $C$ 有公共顶点 $x$；把 $H$ 的 Euler 回路在 $x$ 处插入 $C$，得到边数更多的闭迹。

    边数有限，重复直到无未使用边；此时最终闭迹包含 $G$ 的全部边，即为 Euler 回路。$\square$

与 Fleury 每步判桥相比，Hierholzer 只沿未用边前进并在必要时插入闭迹，栈实现只需线性时间，是实际计算的标准方法。两种算法都要求图连通且各点度数为偶；非 Euler 图需先按推论 1.2 处理奇度顶点。

由定理 2.1，Fleury 的避桥规则从任意起点出发都得到 Euler 回路。

## 3. Hamilton 图

!!! abstract "定义 3.1（Hamilton 路与 Hamilton 图）"
    设 $G=(V,E)$。经过每个顶点恰好一次的**路**称为 **Hamilton 路**（Hamilton path），经过每个顶点恰好一次的**圈**称为 **Hamilton 圈**（Hamilton cycle）；含 Hamilton 圈的图称为 **Hamilton 图**（Hamiltonian graph）。规定平凡图（只有一个顶点）是 Hamilton 图。

Hamilton 圈只要求顶点恰好一次、不要求边，这与 Euler 回路只要求边恰好一次形成对照。Hamilton 路存在不蕴含 Hamilton 圈，例如一条路本身有 Hamilton 路而无 Hamilton 圈；本页的判定围绕 Hamilton 圈。

不连通图不可能含 Hamilton 圈，因此判定 Hamilton 性时可先假设图连通。

判定 Hamilton 圈是否存在比判定 Euler 性困难得多：目前没有已知的多项式时间充要条件，该判定问题是 NP 完全的（见[NP 完全性](../../cs/algo/topics/np.md)）。

!!! abstract "定理 3.1（Hamilton 图的必要条件）"
    设 $G$ 是 Hamilton 图，则对 $V(G)$ 的任意非空真子集 $S$，都有 $\omega(G-S)\leqslant |S|$，其中 $\omega(\cdot)$ 表示图的连通片个数。

??? note "证明"
    **要证**：Hamilton 图 $G$ 对任意非空真子集 $S\subseteq V(G)$ 满足 $\omega(G-S)\leqslant|S|$。

    设 $H$ 是 $G$ 的 Hamilton 圈。在 $H$ 上删去 $|S|$ 个顶点，每删一个顶点至多把一段弧分成两段，故 $\omega(H-S)\leqslant|S|$。$H-S$ 是 $G-S$ 的生成子图，生成子图的连通分量数不少于原图的连通分量数，故 $\omega(G-S)\leqslant\omega(H-S)\leqslant|S|$。$\square$

定理 3.1 给出快速否定 Hamilton 性的常用方法：只要找到一个 $S$ 使 $\omega(G-S)>|S|$，就可知 $G$ 不是 Hamilton 图。

!!! example "例 3.1（风车图不是 Hamilton 图）"
    取 4 个两两不交的三角形，让它们共用一个顶点 $x$，其余顶点互不重合。这个图有 $1+4\times2=9$ 个顶点，问它是否为 Hamilton 图？

??? note "解答"
    取 $S=\{x\}$。删去 $x$ 后每个三角形各剩一条边，形成 4 个连通片，故 $\omega(G-\{x\})=4>1=|S|$，不满足定理 3.1。因此该图不是 Hamilton 图：Hamilton 圈经过 $x$ 时只能进入并离开一次，无法兼顾 4 个彼此独立的三角形。

## 4. Hamilton 图的充分条件

Dirac 与 Ore 定理都用“边极大的非 Hamilton 图 + 不相邻顶点”的反证，证明中只需比较 Hamilton 路两端的度数和，而不必直接构造圈。

!!! abstract "定理 4.1（Dirac 1952）"
    设 $G$ 是 $\nu\geqslant3$ 阶简单图，最小度 $\delta(G)=\min_{v\in V(G)}\deg(v)$。若 $\delta(G)\geqslant\nu/2$，则 $G$ 是 Hamilton 图。

??? note "证明"
    **要证**：$\nu\ge3$ 阶简单图 $G$ 若 $\delta(G)\ge\nu/2$，则 $G$ 含 Hamilton 圈。

    反设 $G$ 非 Hamilton，逐步添加边直到得到边极大的非 Hamilton 图 $G'$（再添任一条非边即成为 Hamilton 图）；$G'$ 不是完全图，取不相邻顶点 $u,v$。由极大性，$G'+uv$ 有 Hamilton 圈，该圈必经过新边 $uv$，删去 $uv$ 得 $G'$ 中的 Hamilton 路 $P=u=v_1,v_2,\ldots,v_\nu=v$。

    令 $S=\{v_i\mid 1\le i\le\nu-1,\ uv_{i+1}\in E(G')\}$、$T=\{v_i\mid 2\le i\le\nu-1,\ v_iv\in E(G')\}$。若 $S\cap T\ne\varnothing$，取 $v_i\in S\cap T$，则 $uv_2\cdots v_ivv_{\nu-1}\cdots v_{i+1}u$ 是 Hamilton 圈，矛盾；故 $S\cap T=\varnothing$。又 $S,T\subseteq\{v_1,\ldots,v_{\nu-1}\}$，于是 $\deg_{G'}(u)+\deg_{G'}(v)=|S|+|T|\le\nu-1$。但 $\delta(G')\ge\delta(G)\ge\nu/2$，故左侧 $\ge\nu$，矛盾。$\square$

!!! abstract "定理 4.2（Ore 1960）"
    设 $G$ 是 $\nu\ge3$ 阶简单图。若每一对不相邻顶点 $u,v$ 都满足 $\deg(u)+\deg(v)\ge\nu$，则 $G$ 是 Hamilton 图。

??? note "证明"
    **要证**：Ore 条件下 $G$ 是 Hamilton 图。

    与定理 4.1 同理，反设 $G$ 非 Hamilton，取边极大的非 Hamilton 图 $G'$ 及其中不相邻顶点 $u,v$，得 $\deg_{G'}(u)+\deg_{G'}(v)\le\nu-1$。添加边不使度数下降，故 $\deg_{G'}(u)+\deg_{G'}(v)\ge\deg_G(u)+\deg_G(v)\ge\nu$，矛盾。$\square$

Dirac 条件是 Ore 条件的特例：$\delta(G)\ge\nu/2$ 时任意两顶点度数和至少为 $\nu$。两者都是充分不必要的：$\nu>4$ 的圈 $C_\nu$ 是 Hamilton 图，但 $\delta(C_\nu)=2<\nu/2$，且任取不相邻顶点有 $\deg(u)+\deg(v)=4<\nu$。

Dirac 定理中 $\nu\ge3$ 不可去掉：$K_2$ 的 $\delta=1=\nu/2$，但它没有 Hamilton 圈。

## 5. 旅行商问题初步

**旅行商问题**（traveling salesman problem，TSP）要求在非负加权完全图 $K_\nu$ 中求总权最小的 Hamilton 圈。不同的 Hamilton 圈共有 $(\nu-1)!/2$ 条（不计起点与方向），枚举不可行；TSP 是 NP 难的。

### 5.1 最近邻法

从任一顶点出发，每次走到最近的未访问顶点，最后回到起点。时间复杂度 $O(\nu^2)$；一般边权下近似比无界，满足三角不等式时最坏为 $O(\log\nu)$。每一步都是局部最优，早期选择可能锁死最后一条回边，因此该法只能作为快速启发式。

例如取 $ab=1$、$ac=2$、$ad=10$、$bc=1$、$bd=2$、$cd=1$，从 $a$ 出发最近邻法得到权 $13$ 的圈 $abcda$，而最优圈 $acdba$ 的权为 $6$。

### 5.2 最小生成树法

当边权满足**三角不等式** $w(uv)+w(vw)\ge w(uw)$ 时，先求最小生成树 $T$（见[树与生成树](trees.md)），把 $T$ 的每条边复制一条得到 Euler 图 $G^*$，在 $G^*$ 上求 Euler 回路，再沿回路跳过已访问顶点（抄近路），得到 Hamilton 圈。

!!! abstract "定理 5.1（最小生成树法的近似比）"
    设完全加权图 $G$ 的边权为正且满足三角不等式，$d_0$ 是最短 Hamilton 圈的权，$d$ 是上述方法所得 Hamilton 圈的权，则 $d<2d_0$。

??? note "证明"
    **要证**：$d<2d_0$。

    设 $T$ 为最小生成树，$G^*$ 为 $T$ 的每条边复制一条所得的 Euler 图，$C$ 为 $G^*$ 的 Euler 回路，则 $w(C)=2w(T)$。沿 $C$ 抄近路得到 Hamilton 圈 $H$，每次用直边替代一段路，由三角不等式权不增，故 $d=w(H)\le w(C)=2w(T)$。

    设 $H_0$ 为最短 Hamilton 圈，删去 $H_0$ 的一条边得到生成树 $T'$，因边权为正，$w(T)\le w(T')<w(H_0)=d_0$。合并得 $d\le2w(T)<2d_0$。$\square$

最小权匹配法只给 $T$ 的奇度顶点两两配对，补上总权最小的一种配对，近似比改进到 $3/2$，复杂度为 $O(\nu^3)$。

其界来自：最短 Hamilton 圈在 $T$ 的奇度顶点上诱导出两种配对，其中较小者的权不超过 $d_0/2$，结合 $w(T)<d_0$ 即得 $3d_0/2$。

在三角不等式条件下，近似比以最优圈权 $d_0$ 为基准；最小生成树法给常数 $2$，最小权匹配法给 $3/2$。

## 例题

!!! example "例 6.1（多米诺骨牌环链）"
    一套双六多米诺骨牌中，只取两端点数不同的牌（点数取自 $\{0,1,\ldots,6\}$）。最多能选出多少张，使它们首尾相接排成一个环，且相邻牌接触处的点数相同？

??? note "解答"
    以 $0,1,\ldots,6$ 为顶点，每张牌 $\{i,j\}$ 为边 $ij$，得到完全图 $K_7$。只取两端不同的牌时共有 $\binom72=21$ 张，即 $K_7$ 的 21 条边。$K_7$ 每个顶点度数为 $6$，是 Euler 图，其一条 Euler 回路恰好给出 21 张牌的环链，故最多为 21 张。$\square$

## 习题

1. 设 $G$ 是恰有 $2k$ 个奇度顶点（$k\ge1$）的连通图。证明：$G$ 的边集可以划分成 $k$ 条边不重的迹。
2. 四个城市 $a,b,c,d$ 的距离为 $ab=1$，$ac=2$，$ad=3$，$bc=1$，$bd=2$，$cd=1$。验证三角不等式，并用最小生成树法求一条 Hamilton 圈。

??? note "习题答案"
    **1.** 把 $2k$ 个奇度顶点两两配对，在每对之间添加一条虚拟边，所得连通图全为偶度，故有 Euler 回路（定理 1.1）。沿回路走，每遇到一条虚拟边就断成一段，得到 $k$ 条边不重的迹，覆盖原图全部边。

    **2.** 检查：$ab+bc=2\ge ac$，$ab+bd=3\ge ad$，$ac+cd=3\ge ad$，$bc+cd=2\ge bd$，其余由对称性成立，故满足三角不等式。最小生成树可取 $ab=1$、$bc=1$、$cd=1$；复制边得 Euler 图，一条 Euler 回路为 $a\,b\,c\,d\,c\,b\,a$，抄近路得 $a\,b\,c\,d\,a$，权为 $1+1+1+3=6$。

## 相关页面

- 先修：[图的基本概念](basics.md)、[树与生成树](trees.md)
- 后续：[有向图](digraph.md)、[图矩阵与图空间](graph-matrix.md)、[网络流理论](../../cs/algo/graph/network-flow.md)
- 算法实现：[图的表示与遍历](graph-basic.md)、[最小生成树](../../cs/algo/graph/mst.md)

# 图矩阵与图空间

图可以用矩阵表示，于是图的问题可以转化为矩阵与线性空间的问题：邻接矩阵的幂计数途径，Laplacian 矩阵的特征值刻画连通性，关联矩阵的秩给出圈空间与断集空间的维数，矩阵树定理则用行列式计算生成树数目。本页介绍这些表示及其主要结论，它们共同把图的结构问题转化为矩阵运算与计数问题。

!!! tip "前置与后续"
    前置：[图的基本概念](basics.md) 中的矩阵表示、[树与生成树](trees.md) 中的 Cayley 公式。后续：[无标度图与图计算](scale-free.md) 中的大规模图存储、[网络流理论](../../cs/algo/graph/network-flow.md) 中的关联矩阵。

## 1. 邻接矩阵与途径计数

以下记顶点数 $\nu=|V|$、边数 $\varepsilon=|E|$；除特别说明外只讨论简单无向图。

!!! abstract "定义 1.1（邻接矩阵）"
    设图 $G$ 的顶点为 $v_1,\dots,v_\nu$。**邻接矩阵**（adjacency matrix）$A(G)=(a_{ij})$ 定义为 $a_{ij}=$ 连接 $v_i$ 与 $v_j$ 的边数。

    对简单图，$A$ 是主对角线为 $0$ 的 $0$-$1$ 对称矩阵，且 $\deg(v_i)=\sum_j a_{ij}$。对有向图，$a_{ij}$ 是以 $v_i$ 为尾、$v_j$ 为头的弧数，行和为出度、列和为入度。

邻接矩阵把“相邻”这一局部关系编码成代数对象。它的幂则记录了长度更长的途径。

!!! abstract "定理 1.1（邻接矩阵的幂计数途径）"
    设 $A$ 是图 $G$ 的邻接矩阵，则 $(A^k)_{ij}$ 等于 $G$ 中从 $v_i$ 到 $v_j$ 长度为 $k$ 的途径数。

??? note "证明"
    **要证**：对每个 $k\geqslant1$，$(A^k)_{ij}$ 等于 $G$ 中从 $v_i$ 到 $v_j$ 长度为 $k$ 的途径数。

    对 $k$ 归纳。$k=1$ 时 $(A)_{ij}=a_{ij}$ 正是两点间长度为 1 的途径数。

    设结论对 $k-1$ 成立。由矩阵乘法，$(A^k)_{ij}=\sum_l(A^{k-1})_{il}a_{lj}$。右端按“长度为 $k$ 的途径的倒数第二个顶点 $v_l$”分类：前 $k-1$ 步从 $v_i$ 到 $v_l$ 的途径有 $(A^{k-1})_{il}$ 条，最后一步从 $v_l$ 到 $v_j$ 有 $a_{lj}$ 条，相乘再对 $l$ 求和，恰为所有长度为 $k$ 的途径数。$\square$

由此可判断连通性：无向图 $G$ 连通，当且仅当对任意两个不同顶点 $v_i,v_j$，矩阵 $A+A^2+\cdots+A^{\nu-1}$ 的 $(i,j)$ 元为正。有向图则用 $A+A^2+\cdots+A^{\nu-1}$ 判断可达。但矩阵乘法代价高，实际中更常用广度优先搜索（breadth-first search，BFS）与深度优先搜索（depth-first search，DFS）。

## 2. 谱与谱半径

邻接矩阵的特征值称为图的**谱**（spectrum），全体特征值（含重数）记作 $\lambda_1\geqslant\lambda_2\geqslant\cdots\geqslant\lambda_\nu$。由于 $A$ 是实对称矩阵，所有特征值都是实数，且存在正交特征向量基。

!!! abstract "定理 2.1（谱半径与最大度）"
    设 $G$ 的最大度为 $\Delta(G)$，则其谱半径 $\rho(G)=\max_i|\lambda_i|$ 满足 $\rho(G)\leqslant\Delta(G)$，且等号成立当且仅当 $G$ 的某个连通片是 $\Delta(G)$-正则图。

??? note "证明"
    **要证**：$\rho(G)=\max_i|\lambda_i|\leqslant\Delta(G)$，并且等号成立当且仅当 $G$ 的某个连通片是 $\Delta(G)$-正则图。

    取实特征值 $\lambda$ 与实特征向量 $x\neq0$，令 $v$ 为使 $|x_v|$ 最大的顶点。由 $\lambda x_v=\sum_{uv\in E}x_u$ 得

    $$|\lambda||x_v|\leqslant\sum_{uv\in E}|x_u|\leqslant\deg(v)|x_v|\leqslant\Delta(G)|x_v|,$$

    故 $|\lambda|\leqslant\Delta(G)$。若等号成立，则每个与 $v$ 相邻的 $u$ 都满足 $|x_u|=|x_v|$，且 $\deg(v)=\Delta(G)$；沿边传播即得整个连通片是 $\Delta(G)$-正则图。反之，若某个连通片是 $\Delta(G)$-正则图，则其上的全 1 向量是 $A$ 的特征向量、对应特征值 $\Delta(G)$，故 $\rho(G)\geqslant\Delta(G)$，与上面的不等式合起来即得 $\rho(G)=\Delta(G)$。$\square$

特别地，$d$-正则图的谱半径为 $d$。

谱还有以下常用事实：

- 二部图的谱关于 0 对称：$\lambda$ 是特征值时 $-\lambda$ 也是特征值（重数相同），这来自邻接矩阵可写成 $\begin{pmatrix}0&M\\M^T&0\end{pmatrix}$（$M$ 记录两部之间的边）；
- 若 $H$ 是 $G$ 的诱导子图，则对 $1\le i\le |V(H)|$，有 $\lambda_i(G)\geqslant\lambda_i(H)\geqslant\lambda_{i+\nu-|V(H)|}(G)$；
- 完全图 $K_\nu$ 的邻接矩阵为 $J-I$（$I$ 为单位矩阵，$J$ 为全 1 矩阵），其谱为 $\nu-1$（重数 1）与 $-1$（重数 $\nu-1$）。

## 3. Laplacian 矩阵

!!! abstract "定义 3.1（Laplacian 矩阵）"
    设 $D=\operatorname{diag}(\deg(v_1),\dots,\deg(v_\nu))$ 为度对角矩阵。称

    $$L(G)=D-A(G)$$

    为 $G$ 的 **Laplacian 矩阵**（Laplacian matrix），也称调和矩阵。对无向图，$L$ 是对称矩阵，每行、每列元素之和均为 0。

!!! abstract "定理 3.1（Laplacian 的二次型与零特征值）"
    对任意实向量 $x=(x_1,\dots,x_\nu)^T$，

    $$x^T L x=\sum_{uv\in E}(x_u-x_v)^2.$$

    从而 $L$ 的特征值非负，零特征值的重数等于 $G$ 的连通片数 $c(G)$。

??? note "证明"
    **要证**：对任意实向量 $x$，$x^T Lx=\sum_{uv\in E}(x_u-x_v)^2$，由此得 $L$ 的特征值非负、零特征值的重数等于 $G$ 的连通片数 $c(G)$。

    展开二次型：$x^T Lx=x^T Dx-x^T Ax=\sum_v\deg(v)x_v^2-2\sum_{uv\in E}x_ux_v$。而 $\sum_{uv\in E}(x_u-x_v)^2=\sum_{uv}(x_u^2+x_v^2)-2\sum_{uv}x_ux_v=\sum_v\deg(v)x_v^2-2\sum_{uv}x_ux_v$，二者相等，故 $x^TLx\geqslant0$。

    若 $Lx=0$，则 $x^TLx=0$，故每条边两端 $x_u=x_v$；即 $x$ 在每个连通片上为常数。连通片数决定了这样的向量构成 $c(G)$ 维空间，故零特征值重数为 $c(G)$。$\square$

因此对 $\nu\geqslant2$，$G$ 连通当且仅当 $L$ 的第二小特征值 $\lambda_2(L)>0$。$\lambda_2$ 称为**代数连通度**（algebraic connectivity），它越大，图越“难”被切成两块。

!!! example "例 3.1（$K_4$ 的 Laplacian）"
    求完全图 $K_4$ 的邻接矩阵与 Laplacian 矩阵及其特征值。

??? note "解答"
    $K_4$ 的邻接矩阵为 $J-I$，每个顶点度数为 3，故 $L=3I-(J-I)=4I-J$。$J$ 的特征值为 4（重数 1）与 0（重数 3），所以 $L$ 的特征值为 0（重数 1）与 4（重数 3）。

## 4. 关联矩阵、圈空间与断集空间

!!! abstract "定义 4.1（关联矩阵、圈空间与断集空间）"
    设无向图 $G$ 的顶点为 $v_1,\dots,v_\nu$、边为 $e_1,\dots,e_\varepsilon$。**关联矩阵**（incidence matrix）$B=(b_{ij})$ 定义为 $b_{ij}=1$ 当且仅当 $v_i$ 与 $e_j$ 关联。

    对 $S\subseteq V$，记 $(S,V\setminus S)$ 为两端分属 $S$ 与 $V\setminus S$ 的边集。

    把边子集等同于二元域 $\mathbb{F}_2=\{0,1\}$（模 2 运算）上的 $\varepsilon$ 维向量（分量为 1 表示该边被选中；向量加法即边集的对称差）。所有在每个顶点处关联的选中边数为偶数的边子集（等价于边不重的圈之并）对应的向量构成 $G$ 的**圈空间**（cycle space）$\mathcal C(G)$；所有断集对应的向量构成**断集空间**（cut space）$\mathcal S(G)$。

!!! abstract "定理 4.1（圈空间与断集空间的维数）"
    设 $G$ 有 $c(G)$ 个连通片、$\nu$ 个顶点、$\varepsilon$ 条边，则

    $$\dim\mathcal C(G)=\varepsilon-\nu+c(G),\qquad \dim\mathcal S(G)=\nu-c(G).$$

??? note "证明"
    **要证**：$\dim\mathcal C(G)=\varepsilon-\nu+c(G)$ 与 $\dim\mathcal S(G)=\nu-c(G)$；关键是先求出关联矩阵的秩 $\operatorname{rank}(B)=\nu-c(G)$。

    在 $\mathbb{F}_2$ 上，$B$ 的每一列恰有两个 1，故同一连通片内所有行向量之和为 0，从而 $\operatorname{rank}(B)\leqslant\nu-c(G)$。

    反过来，设若干行的线性组合为 0，令 $S$ 为系数为 1 的顶点集。对任意边 $uv$，其对应列在这组行中的系数和为 0（模 2）当且仅当 $u,v$ 同时属于 $S$ 或同时不属于 $S$。于是 $S$ 是若干连通片的并；这样的系数向量构成 $c(G)$ 维空间。故 $\operatorname{rank}(B)=\nu-c(G)$。

    圈空间是 $B$ 的零空间：一个边向量是圈向量当且仅当每个顶点处关联的选中边数为偶数，即 $Bx=0$。由秩-零化度定理，$\dim\mathcal C=\varepsilon-\operatorname{rank}(B)=\varepsilon-\nu+c(G)$。

    断集空间由 $B$ 的行向量张成（$(S,V\setminus S)$ 的向量等于 $S$ 中各顶点对应行之和），故维数为 $\nu-c(G)$。并且圈空间与断集空间在标准内积下正交：每个圈与每个断集交于偶数条边。$\square$

在每个连通片中各取一棵生成树（合称**生成森林**（spanning forest））：每条非树边与树中连接其两端点的唯一路组成一个**基本圈**（fundamental cycle），共 $\varepsilon-\nu+c(G)$ 个，构成圈空间的一组基；每条树边对应的割集称为**基本割集**（fundamental cut），共 $\nu-c(G)$ 个，构成断集空间的一组基。

两者维数之和为 $\varepsilon$，与标准内积下的正交性一致。

有向图的关联矩阵把列中的 1 改为“尾为 1、头为 $-1$”。此时矩阵的秩仍为顶点数减去把弧视为无向边后的连通片数，但运算在实数域中进行。

## 5. 矩阵树定理

矩阵树定理的证明借助有向图的关联矩阵。

!!! abstract "定理 5.1（矩阵树定理）"
    设 $G$ 是连通无向图，$L$ 为其 Laplacian 矩阵，$L_i$ 表示删去 $L$ 的第 $i$ 行与第 $i$ 列所得的主子矩阵。则 $G$ 的生成树数目 $\tau(G)=\det L_i$，且 $\det L_i$ 与 $i$ 无关。

??? note "证明"
    **要证**：对连通无向图 $G$，$\tau(G)=\det L_i$，且该值与 $i$ 无关；按有向图关联矩阵与 Binet–Cauchy 展开证明。

    给 $G$ 的每条边任意定向，得到有向图 $G'$，取 $G'$ 删去第 $i$ 行后的基本关联矩阵 $B_f$（列为边，尾处为 $1$、头处为 $-1$）。可以验证 $L_i=B_fB_f^T$：对角元为对应顶点的度数，非对角元为两顶点间边数的相反数。

    由 Binet–Cauchy 定理，$\det(L_i)=\sum_{S}\det(B_f[:,S])^2$，其中 $S$ 取遍 $\nu-1$ 条边的子集，$B_f[:,S]$ 表示保留 $S$ 中各列的子矩阵。每个 $B_f[:,S]$ 的行列式为 $0$ 或 $\pm1$；它非零当且仅当 $S$ 中的边构成 $G$ 的一棵生成树——因为 $S$ 恰有 $\nu-1$ 条边，若含圈则对应列线性相关，无圈则为生成树。

    因此求和恰好对每棵生成树贡献 $1$，其余项贡献 $0$，故 $\det(L_i)=\tau(G)$。$\square$

!!! abstract "推论 5.2（Cayley 公式）"
    设 $\nu\ge2$。完全图 $K_\nu$ 的生成树数目为 $\tau(K_\nu)=\nu^{\nu-2}$，这是定理 5.1 在 $G=K_\nu$ 上的直接推论。

??? note "证明"
    **要证**：$\tau(K_\nu)=\nu^{\nu-2}$，即 $K_\nu$ 的 Laplacian 的任一主子矩阵的行列式等于 $\nu^{\nu-2}$。
    $K_\nu$ 的邻接矩阵为 $J-I$，Laplacian 为 $\nu I-J$；由 $J$ 的特征值为 $\nu$（重数 1）与 $0$（重数 $\nu-1$），得 $L$ 的特征值为 $0$（重数 1）与 $\nu$（重数 $\nu-1$）。

    任取一个主子矩阵，它是 $(\nu-1)\times(\nu-1)$ 矩阵 $\nu I_{\nu-1}-J_{\nu-1}$：对角元为 $\nu-1$、非对角元为 $-1$。由 $J_{\nu-1}$ 的特征值为 $\nu-1$（重数 1）与 $0$（重数 $\nu-2$），可知该主子矩阵的特征值为 $\nu$（重数 $\nu-2$）与 $1$（重数 1），故行列式为 $\nu^{\nu-2}$。由定理 5.1，$\tau(K_\nu)=\nu^{\nu-2}$。$\square$

由矩阵树定理还得到谱形式：对连通图 $G$，$\tau(G)=\frac{1}{\nu}\prod_{i=2}^{\nu}\lambda_i(L)$，其中 $\lambda_i(L)$ 为 $L$ 的特征值，$0=\lambda_1(L)\le\lambda_2(L)\le\cdots\le\lambda_\nu(L)$。这是因为 $L$ 的 $\nu-1$ 个非零特征值之积等于 $\nu\det L_i$。若不连通，则 $L$ 的零特征值重数至少为 2，从而所有 $\det L_i=0$、$\tau(G)=0$。

矩阵树定理的应用包括：

- 用行列式在多项式时间内计算生成树数；
- 通过 Laplacian 的谱形式把计数与特征值联系起来；
- 生成均匀随机生成树（与行列式点过程 determinantal point process 相关）。

## 6. 特征值与图不变量

谱与一些图不变量有定量关系。最直接的是迹公式，其中 $\operatorname{tr}(X)$ 表示矩阵 $X$ 的迹。

!!! abstract "命题 6.1（迹公式）"
    设 $A$ 的谱为 $\lambda_1,\dots,\lambda_\nu$，$t_3$ 为 $G$ 中三角形的个数，则

    $$\sum_i\lambda_i^2=2\varepsilon,\qquad \sum_i\lambda_i^3=6t_3.$$

??? note "证明"
    **要证**：$\sum_i\lambda_i^2=2\varepsilon$，且 $\sum_i\lambda_i^3=6t_3$，即谱的二次与三次幂和分别为边数的 $2$ 倍与三角形数的 $6$ 倍。
    $\sum_i\lambda_i^k=\operatorname{tr}(A^k)$。当 $k=2$ 时，$\operatorname{tr}(A^2)=\sum_i(A^2)_{ii}=\sum_{i,j}a_{ij}a_{ji}=\sum_{i,j}a_{ij}^2=2\varepsilon$（无向图每条边贡献两个方向）。

    当 $k=3$ 时，$\operatorname{tr}(A^3)$ 计数长度为 3 的闭途径。简单图中每个长度为 3 的闭途径的顶点互不相同，恰为一个三角形；每个三角形给出 6 条这样的途径（3 个起点 × 2 个方向），故总和为 $6$ 倍三角形数。$\square$

另一个重要不变量是**独立数**（independence number）$\alpha(G)$。对 $d$-正则图，Hoffman 给出了界

$$\alpha(G)\leqslant \frac{\nu\cdot(-\lambda_{\min})}{d-\lambda_{\min}},$$

其中 $\lambda_{\min}$ 是最小特征值。该界在 Petersen 图上可以达到。

谱还控制着扩张性质：对 $d$-正则图，记 $\eta=\max\{|\lambda_2|,\dots,|\lambda_\nu|\}$。$\eta$ 越小，图的边扩张越好（这类图称为**扩张图**（expander）），信息传播越快、直径越小。

更定量地，若 $\eta<d$（二部图的 $\lambda_\nu=-d$ 不满足此条件），则 $G$ 的直径 $\operatorname{diam}(G)$（顶点对的最大距离）满足

$$\operatorname{diam}(G)\le\lfloor\log_{d/\eta}\nu\rfloor+1.$$

## 例题

!!! example "例 7.1（$C_4$ 的谱与生成树）"
    某系统的 4 个站点按环状连接，以站点为顶点、连接为边得到 $C_4$（长度为 4 的圈）。求 $C_4$ 的邻接矩阵的特征值，并用迹公式验证边数与三角形数；再用矩阵树定理求 $C_4$ 的生成树数目。

??? note "解答"
    $C_4$ 的邻接矩阵为循环矩阵，特征值为 $2,0,-2,0$。平方和 $4+0+4+0=8=2\varepsilon$，符合；立方和 $8+0-8+0=0$，说明没有三角形。

    $C_4$ 的 Laplacian 为

    $$L=\begin{pmatrix}2&-1&0&-1\\-1&2&-1&0\\0&-1&2&-1\\-1&0&-1&2\end{pmatrix}.$$

    删去第 4 行、第 4 列得 $\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}$，其行列式为 $2(4-1)+1(-2-0)=4$。故 $\tau(C_4)=4$，与直接观察一致（删去任意一条边即得生成树）。

    也可由谱形式验证：$L$ 的特征值为 $0,2,2,4$，故 $\tau(C_4)=\frac14\cdot2\cdot2\cdot4=4$。

## 习题

1. 证明：二部图的谱关于 0 对称。
2. 求 $K_{3,3}$ 的 Laplacian 特征值，并计算生成树数目。

??? note "习题答案"
    **1.** 二部图的邻接矩阵可写为 $\begin{pmatrix}0&M\\M^T&0\end{pmatrix}$。若 $\begin{pmatrix}x\\y\end{pmatrix}$ 是特征值 $\lambda$ 的特征向量，则 $\begin{pmatrix}x\\-y\end{pmatrix}$ 是特征值 $-\lambda$ 的特征向量，故谱对称。

    **2.** $K_{3,3}$ 的 Laplacian 为 $\begin{pmatrix}3I_3&-J_3\\-J_3&3I_3\end{pmatrix}$。特征值为 $0$、$3$（重数 4）、$6$（重数 1）。生成树数为 $\frac{1}{6}\cdot3^4\cdot6=81$。

## 相关页面

- 先修：[图的基本概念](basics.md)、[树与生成树](trees.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[图的着色](coloring.md)、[无标度图与图计算](scale-free.md)、[网络流理论](../../cs/algo/graph/network-flow.md)
- 算法：[最小生成树](../../cs/algo/graph/mst.md)、[全源最短路径](../../cs/algo/graph/apsp.md)

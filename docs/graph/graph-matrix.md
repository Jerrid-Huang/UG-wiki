# 图矩阵与图空间

图可以用矩阵表示，于是图的问题可以转化为矩阵与线性空间的问题：邻接矩阵的幂计数途径，Laplacian 矩阵的特征值刻画连通性，关联矩阵的秩给出圈空间与断集空间的维数，矩阵树定理则用行列式计算生成树数目。本页介绍这些表示及其主要结论。

!!! tip "前置与后续"
    前置：[图的基本概念](basics.md) 中的邻接矩阵与 [树与生成树](trees.md) 中的 Cayley 公式。后续：[无标度图与图计算](scale-free.md) 中的谱方法、[网络流理论](network-flow.md) 中的关联矩阵；线性代数基础见 [向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)。

## 1. 邻接矩阵与途径计数

!!! abstract "定义 1.1（邻接矩阵）"
    设图 $G$ 的顶点为 $v_1,\ldots,v_\nu$。**邻接矩阵**（adjacency matrix）$A(G)=(a_{ij})$ 定义为 $a_{ij}=$ 连接 $v_i$ 与 $v_j$ 的边数。
    
    对简单图，$A$ 是主对角线为 0 的 $0$-$1$ 对称矩阵，且 $\deg(v_i)=\sum_{j}a_{ij}$。对有向图，$a_{ij}$ 是以 $v_i$ 为尾、$v_j$ 为头的弧数，行和为出度、列和为入度。

邻接矩阵把“相邻”这一局部关系编码成代数对象。它的幂则记录了长度更长的途径。

!!! abstract "定理 1.1（邻接矩阵的幂计数途径）"
    设 $A$ 是图 $G$ 的邻接矩阵，则 $(A^k)_{ij}$ 等于 $G$ 中从 $v_i$ 到 $v_j$ 长度为 $k$ 的途径数。

??? note "证明"
    **要证**：对每个 $k\geqslant1$，$(A^k)_{ij}$ 等于 $G$ 中从 $v_i$ 到 $v_j$ 长度为 $k$ 的途径数。
    对 $k$ 归纳。$k=1$ 时 $(A)_{ij}=a_{ij}$ 正是两点间长度为 1 的途径数。
    
    设结论对 $k-1$ 成立。由矩阵乘法，$(A^k)_{ij}=\sum_{l}(A^{k-1})_{il}a_{lj}$。右端按“长度为 $k$ 的途径的倒数第二个顶点 $v_l$”分类：前 $k-1$ 步从 $v_i$ 到 $v_l$ 的途径有 $(A^{k-1})_{il}$ 条，最后一步从 $v_l$ 到 $v_j$ 有 $a_{lj}$ 条，相乘再对 $l$ 求和，恰为所有长度为 $k$ 的途径数。$\square$

由此可判断连通性：无向图 $G$ 连通，当且仅当对任意两个不同顶点 $v_i,v_j$，矩阵 $A+A^2+\cdots+A^{\nu-1}$ 的 $(i,j)$ 元为正（有向图需用 $A+\cdots+A^\nu$ 判断可达）。但矩阵乘法代价高，实际中更常用 BFS/DFS。

!!! example "例 1.1（长度为 2 的途径）"
    设 $G$ 的顶点为 $1,2,3$，边为 $12,13,23$（即 $K_3$）。写出 $A$ 与 $A^2$，并解释 $(A^2)_{11}$ 与 $(A^2)_{23}$。

??? note "解答"
    
    $$A=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},\qquad A^2=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}.$$
    
    $(A^2)_{11}=2$ 对应两条从 1 回到 1 的长度 2 途径：$1\to2\to1$ 与 $1\to3\to1$。$(A^2)_{23}=1$ 对应 $2\to1\to3$（$2\to3\to2$ 不是到 3 的途径），也说明 $K_3$ 中两点间长度为 2 的途径数为 1。

## 2. 谱与谱半径

邻接矩阵的特征值称为图的**谱**（spectrum），全体特征值（含重数）记作 $\lambda_1\geqslant\lambda_2\geqslant\cdots\geqslant\lambda_\nu$。由于 $A$ 是实对称矩阵，所有特征值都是实数，且存在正交特征向量基。

!!! abstract "定理 2.1（谱半径与最大度）"
    设 $G$ 的最大度为 $\Delta$，则其谱半径 $\rho(G)=\max_i|\lambda_i|$ 满足 $\rho(G)\leqslant\Delta$，且等号成立当且仅当 $G$ 的某个连通片是 $\Delta$-正则图。

??? note "证明"
    **要证**：$\rho(G)=\max_i|\lambda_i|\leqslant\Delta(G)$，并且等号成立当且仅当 $G$ 的某个连通片是 $\Delta(G)$-正则图。
    取特征值 $\lambda$ 与特征向量 $x\neq0$，令 $v$ 为使 $|x_v|$ 最大的顶点。由 $\lambda x_v=\sum_{u\sim v}x_u$ 得
    
    $$|\lambda||x_v|\leqslant\sum_{u\sim v}|x_u|\leqslant\deg(v)|x_v|\leqslant\Delta|x_v|,$$
    
    故 $|\lambda|\leqslant\Delta$。若等号成立，则每个与 $v$ 相邻的 $u$ 都满足 $|x_u|=|x_v|$，且 $\deg(v)=\Delta$；由连通性沿边传播，整个连通片 $\Delta$-正则，且 $x$ 在其上绝对值恒定。反之，若 $G$ 的某个连通片 $H$ 是 $\Delta$-正则的，则 $H$ 上的全 1 向量是 $A$ 的特征向量、对应特征值 $\Delta$，故 $\rho(G)\geqslant\Delta$，与上面的不等式合起来即得 $\rho(G)=\Delta$。$\square$

另一个常用事实是：$G$ 为二分图当且仅当其谱关于 0 对称，即 $\lambda$ 是特征值时 $-\lambda$ 也是特征值（重数相同）。这来自二分图的邻接矩阵可分块写成 $\begin{pmatrix}0&B\\B^T&0\end{pmatrix}$。

谱还有两个常用性质：

- 若 $H$ 是 $G$ 的诱导子图，则 $G$ 的第 $i$ 个特征值与 $H$ 的第 $i$ 个特征值满足交错不等式 $\lambda_i(G)\geqslant\lambda_i(H)\geqslant\lambda_{i+\nu(G)-\nu(H)}(G)$；
- 完全图 $K_\nu$ 的谱为 $\nu-1$（重数 1）与 $-1$（重数 $\nu-1$），这可由 $J-I$ 直接得到。

## 3. Laplacian 矩阵

!!! abstract "定义 3.1（Laplacian 矩阵）"
    设 $D=\operatorname{diag}(\deg(v_1),\ldots,\deg(v_\nu))$ 为度对角矩阵。称
    
    $$L(G)=D-A(G)$$
    
    为 $G$ 的 **Laplacian 矩阵**（Laplacian matrix），也称调和矩阵。对无向图，$L$ 是对称半正定矩阵，每行、每列元素之和均为 0。

!!! abstract "定理 3.1（Laplacian 的二次型与零特征值）"
    对任意实向量 $x=(x_1,\ldots,x_\nu)^T$，
    
    $$x^T L x=\sum_{uv\in E}(x_u-x_v)^2.$$
    
    从而 $L$ 的特征值非负，零特征值的重数等于 $G$ 的连通片数 $\omega(G)$。

??? note "证明"
    **要证**：对任意实向量 $x$，$x^T Lx=\sum_{uv\in E}(x_u-x_v)^2$，由此得 $L$ 的特征值非负、零特征值的重数等于 $G$ 的连通片数 $\omega(G)$。
    展开二次型：$x^T Lx=x^T Dx-x^T Ax=\sum_v\deg(v)x_v^2-2\sum_{uv\in E}x_ux_v$。而 $\sum_{uv\in E}(x_u-x_v)^2=\sum_{uv}(x_u^2+x_v^2)-2\sum_{uv}x_ux_v=\sum_v\deg(v)x_v^2-2\sum_{uv}x_ux_v$，二者相等，故 $x^TLx\geqslant0$。
    
    若 $Lx=0$，则 $x^TLx=0$，故每条边两端 $x_u=x_v$；即 $x$ 在每个连通片上为常数。连通片数决定了这样的向量构成 $\omega(G)$ 维空间，故零特征值重数为 $\omega(G)$。$\square$

因此 $G$ 连通当且仅当 $L$ 的第二小特征值 $\lambda_2(L)>0$。$\lambda_2$ 称为**代数连通度**（algebraic connectivity），它越大，图越“难”被切成两块。

!!! example "例 3.1（$K_4$ 的 Laplacian）"
    求 $K_4$ 的 Laplacian 矩阵及其特征值，并由此求生成树数目。

??? note "解答"
    $K_4$ 的邻接矩阵为 $J-I$，每个顶点度数为 3，故 $L=3I-(J-I)=4I-J$。$J$ 的特征值为 4（重数 1）与 0（重数 3），所以 $L$ 的特征值为 $0$（重数 1）与 $4$（重数 3）。
    
    删去一行一列后，余子式为 $4I_3-J_3$，其特征值为 $4$（重数 2）与 $1$（重数 1），行列式为 $4^2\cdot1=16$。故 $\tau(K_4)=16$，与 Cayley 公式 $4^{4-2}=16$ 一致。
    
    也可用谱形式：$\tau(G)=\frac{1}{\nu}\prod_{i=2}^{\nu}\lambda_i(L)=\frac{4^3}{4}=16$。两种算法一致。

## 4. 关联矩阵、圈空间与断集空间

!!! abstract "定义 4.1（关联矩阵与圈空间）"
    设无向图 $G$ 的顶点为 $v_1,\ldots,v_\nu$、边为 $e_1,\ldots,e_\varepsilon$。**关联矩阵**（incidence matrix）$B=(b_{ij})$ 定义为 $b_{ij}=1$ 当且仅当 $v_i$ 与 $e_j$ 关联。
    
    把边子集等同于 $\mathbb{F}_2$ 上的 $\varepsilon$ 维向量（分量为 1 表示该边被选中），所有“无公共边的圈之并”对应的向量构成 $G$ 的**圈空间**（cycle space）$\mathcal{C}(G)$；所有断集 $(S,\bar S)$ 对应的向量构成**断集空间**（cut space）$\mathcal{S}(G)$。

!!! abstract "定理 4.1（圈空间与断集空间的维数）"
    设 $G$ 有 $\omega$ 个连通片、$\nu$ 个顶点、$\varepsilon$ 条边，则
    
    $$\dim\mathcal{C}(G)=\varepsilon-\nu+\omega,\qquad \dim\mathcal{S}(G)=\nu-\omega.$$

??? note "证明"
    **要证**：$\dim\mathcal{C}(G)=\varepsilon-\nu+\omega$ 与 $\dim\mathcal{S}(G)=\nu-\omega$；关键一步是先求出关联矩阵的秩 $\operatorname{rank}(B)=\nu-\omega$。
    在 $\mathbb{F}_2$ 上，$B$ 的每一列恰有两个 1，故同一连通片内所有行向量之和为 0，从而 $\operatorname{rank}(B)\leqslant\nu-\omega$。
    
    反过来，设若干行的线性组合为 0，令 $S$ 为系数为 1 的顶点集。对任意边 $uv$，其对应列在这组行中的系数和为 $\mathbf{1}_{u\in S}+\mathbf{1}_{v\in S}$（$\mathbf{1}_{u\in S}$ 在 $u\in S$ 时取 1、否则取 0），必须为 $0$（模 2），故 $u,v$ 同时属于 $S$ 或同时不属于 $S$。于是 $S$ 是若干连通片的并，即每个连通片只能整体选入或整体不选；这样的系数向量共有 $2^\omega$ 个，构成 $\omega$ 维空间。故 $\operatorname{rank}(B)=\nu-\omega$。
    
    圈空间是 $B$ 的零空间：一个边向量是圈向量当且仅当每个顶点处关联的选中边数为偶数，即 $Bx=0$。由秩-零化度定理，$\dim\mathcal{C}=\varepsilon-\operatorname{rank}(B)=\varepsilon-\nu+\omega$。
    
    断集空间由 $B$ 的行向量张成，故维数为 $\nu-\omega$。并且圈空间与断集空间在标准内积下正交：每个圈与每个断集交于偶数条边。$\square$

取一棵生成树，每条非树边对应一个基本圈，共 $\varepsilon-\nu+\omega$ 个，构成圈空间的一组基；每条树边对应一个基本割集，共 $\nu-\omega$ 个，构成断集空间的一组基。

有向图的关联矩阵把列中的 1 改为“尾为 1、头为 $-1$”，此时矩阵的秩仍为 $\nu-\omega$，但运算在实数域中进行。矩阵树定理的证明正是借助有向图的这个关联矩阵完成的：$L_i=B_fB_f^T$，再用 Binet–Cauchy 定理展开。

## 5. 矩阵树定理

!!! abstract "定理 5.1（矩阵树定理）"
    设 $G$ 是连通无向图，$L$ 为其 Laplacian 矩阵，$L_i$ 表示删去 $L$ 的第 $i$ 行与第 $i$ 列所得的主子矩阵。则 $G$ 的生成树数目 $\tau(G)$ 等于 $L$ 的任意一个代数余子式（特别地，$\det L_i$ 与 $i$ 无关）：
    
    $$\tau(G)=\det L_i,$$
    
    其中 $L_i$ 是删去 $L$ 的第 $i$ 行与第 $i$ 列所得的子矩阵。

??? note "证明"
    **要证**：$\tau(G)=\det L_i$，即 $L$ 的任一余子式都等于 $G$ 的生成树数目。
    给 $G$ 的每条边任意定向，得到有向图 $D$，取 $D$ 的基本关联矩阵 $B_f$（即删去关联矩阵某一行后得到的 $\nu-1$ 行矩阵，列上尾为 $1$、头为 $-1$）。可以验证 $L_i=B_fB_f^T$：对角元为对应顶点的度数，非对角元为两顶点间边数的相反数。
    
    由 Binet–Cauchy 定理，$\det(L_i)=\sum_{S}\det(B_f[:,S])^2$，其中 $S$ 取遍 $\nu-1$ 条边的子集。每个 $\det(B_f[:,S])$ 的值为 $0$ 或 $\pm1$；由关联矩阵的秩判别，它非零当且仅当 $S$ 中的边构成 $G$ 的一棵生成树。
    
    因此求和恰好对每棵生成树贡献 $1$，其余项贡献 $0$，故 $\det(L_i)=\tau(G)$。$\square$

!!! abstract "推论 5.2（Cayley 公式）"
    完全图 $K_\nu$ 的生成树数目为 $\tau(K_\nu)=\nu^{\nu-2}$，这是矩阵树定理（定理 5.1）在 $G=K_\nu$ 上的直接推论。

??? note "证明"
    **要证**：$\tau(K_\nu)=\nu^{\nu-2}$，即 $K_\nu$ 的 Laplacian 的任一余子式的行列式等于 $\nu^{\nu-2}$。
    $K_\nu$ 的邻接矩阵为 $J-I$，Laplacian 为 $\nu I-J$，特征值为 $0$（重数 1）与 $\nu$（重数 $\nu-1$）。
    
    任取一个余子式，它是 $(\nu-1)\times(\nu-1)$ 矩阵 $\nu I_{\nu-1}-J_{\nu-1}$：对角元为 $\nu-1$、非对角元为 $-1$。其特征值为 $\nu$（重数 $\nu-2$）与 $1$（重数 1），故行列式为 $\nu^{\nu-2}$。由矩阵树定理，$\tau(K_\nu)=\nu^{\nu-2}$。$\square$

矩阵树定理的应用包括：

- 用行列式在多项式时间内计算稀疏图的生成树数；
- 通过 Laplacian 的谱形式 $\tau=\frac{1}{\nu}\prod_{i=2}^{\nu}\lambda_i$ 把计数与特征值联系起来；
- 生成均匀随机生成树（与行列式点过程相关）。

!!! example "例 5.1（四圈的生成树）"
    用矩阵树定理求 $C_4$ 的生成树数目。

??? note "解答"
    $C_4$ 的 Laplacian 为
    
    $$L=\begin{pmatrix}2&-1&0&-1\\-1&2&-1&0\\0&-1&2&-1\\-1&0&-1&2\end{pmatrix}.$$
    
    删去第 4 行、第 4 列得 $\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}$，其行列式为 $2(4-1)+1(-2-0)=6-2=4$。故 $\tau(C_4)=4$，与直接观察一致（删去任意一条边即得生成树）。

## 6. 特征值与图不变量

谱与许多图不变量有定量关系。最直接的是迹公式。

!!! abstract "命题 6.1（迹公式）"
    设 $A$ 的谱为 $\lambda_1,\ldots,\lambda_\nu$，$t_3$ 为 $G$ 中三角形的个数，则

    $$\sum_i\lambda_i^2=2|E|,\qquad \sum_i\lambda_i^3=6t_3.$$

??? note "证明"
    **要证**：$\sum_i\lambda_i^2=2|E|$，且 $\sum_i\lambda_i^3=6t_3$，即谱的二次与三次幂和分别为边数的 $2$ 倍与三角形数的 $6$ 倍。
    $\sum_i\lambda_i^k=\operatorname{tr}(A^k)$。当 $k=2$ 时，$\operatorname{tr}(A^2)=\sum_i(A^2)_{ii}=\sum_{i,j}a_{ij}a_{ji}=\sum_{i,j}a_{ij}^2=2|E|$（无向图每条边贡献两个方向）。
    
    当 $k=3$ 时，$\operatorname{tr}(A^3)$ 计数长度为 3 的闭途径。每条三角形 $uvw$ 给出 6 条这样的途径（3 个起点 × 2 个方向），而其他长度为 3 的闭途径必然重复顶点，不构成三角形，故总和为 $6$ 倍三角形数。$\square$

另一个重要不变量是**独立数** $\alpha(G)$。对 $d$-正则图，Hoffman 给出了界

$$\alpha(G)\leqslant \frac{\nu\cdot(-\lambda_{\min})}{d-\lambda_{\min}},$$

其中 $\lambda_{\min}$ 是最小特征值。该界在 Petersen 图等强正则图上可以达到，是谱组合学中的经典结果。

谱还控制着扩张性质：$\lambda_2$ 与 $\lambda_\nu$ 之间的差距越大，图的边扩张越好，这类图称为**扩张图**（expander），在稀疏图上的随机游走与网络设计中有重要应用。

谱与直径也有联系：对 $d$-正则图，记 $\lambda=\max\{|\lambda_2|,|\lambda_\nu|\}$，若 $\lambda<d$（二分图的 $\lambda_\nu=-d$ 不满足此条件），则直径 $D$ 满足 $D\leqslant\lceil\log_{d/\lambda}\nu\rceil$。直观上，$\lambda$ 越接近 $d$，图越接近随机图，信息传播越快、直径越小。

## 例题

!!! example "例 7.1（$C_4$ 的谱）"
    求 $C_4$ 的邻接矩阵的特征值，并用迹公式验证边数与三角形数。

??? note "解答"
    $C_4$ 的邻接矩阵为循环矩阵，特征值为 $2,0,-2,0$。
    
    平方和 $4+0+4+0=8=2|E|=2\times4$，符合；立方和 $8+0-8+0=0$，说明没有三角形，也符合。

## 习题

1. 证明：二分图的谱关于 0 对称。
2. 求 $K_{3,3}$ 的 Laplacian 特征值，并计算生成树数目。
3. 证明：$\operatorname{tr}(A^2)=2|E|$，并说明为什么无向图邻接矩阵的迹为 0。
4. 设 $G$ 是 $d$-正则图，证明 $d$ 一定是 $A$ 的特征值，且全 1 向量是对应特征向量。

??? note "习题答案"
    **1.** 二分图的邻接矩阵可写为 $\begin{pmatrix}0&B\\B^T&0\end{pmatrix}$。若 $\begin{pmatrix}x\\y\end{pmatrix}$ 是特征值 $\lambda$ 的特征向量，则 $\begin{pmatrix}x\\-y\end{pmatrix}$ 是特征值 $-\lambda$ 的特征向量，故谱对称。
    
    **2.** $K_{3,3}$ 的 Laplacian 为 $\begin{pmatrix}3I_3&-J\\-J&3I_3\end{pmatrix}$。特征值为 $0$、$3$（重数 4）、$6$（重数 1）。生成树数为 $\frac{1}{6}\cdot3^4\cdot6=81$，也可由公式 $m^{n-1}n^{m-1}=3^{2}\cdot3^{2}=81$ 得到。
    
    **3.** $\operatorname{tr}(A^2)=\sum_i\sum_j a_{ij}a_{ji}=\sum_{i,j}a_{ij}^2=2|E|$。无向简单图对角元为 0，故 $\operatorname{tr}(A)=0$。
    
    **4.** $A\mathbf{1}$ 的第 $i$ 个分量为 $\sum_j a_{ij}=\deg(v_i)=d$，故 $A\mathbf{1}=d\mathbf{1}$。

## 相关页面

- 先修：[图的基本概念](basics.md)、[树与生成树](trees.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[无标度图与图计算](scale-free.md)、[网络流理论](network-flow.md)、[图的着色](coloring.md)
- 算法：[最小生成树](mst.md)、[全源最短路径](apsp.md)

## 教材出处

教材：*图论导引*（West，中文版），第 10 章“图矩阵与图空间”，PDF p.224–259；Laplacian 谱与 Hoffman 界为标准补充内容。

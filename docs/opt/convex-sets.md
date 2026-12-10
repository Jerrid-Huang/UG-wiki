# 凸集

优化的许多好性质——局部最优即全局最优、对偶间隙为零、线性判决面足以分开两类样本——都源自可行域的凸性。本页从范数与 Cauchy 不等式出发，给出凸集、凸组合与凸包的定义与基本运算，列举超平面、半空间、多面体、椭球、范数锥与半正定锥等标准凸集，整理保凸运算，最后用广义不等式、对偶锥与分离超平面定理刻画“用平面切开凸集”这一核心几何事实。

!!! tip "前置与后续"
    前置：范数公理、$p$ 范数与算子范数见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)，集合的交、映射的原像与二元关系见[预备知识：集合、Peano 公理与可数集](../math/logic/preliminaries.md)。后续：[凸函数](./convex-functions.md)用本页的凸集定义一阶与二阶判别，[对偶理论](./duality.md)把适当锥诱导的广义不等式变成 Lagrange 乘子的比较；凸包的算法实现可参看[计算几何](../misc/geometry.md)。

## 1. 范数复习与 Cauchy 不等式

凸集的一切几何论证——分离、支撑、包含——都要先能度量远近，因此本节复述范数并证明一个反复使用的估计。

!!! abstract "定义 1.1（向量范数）"
    函数 $\|\cdot\|:\mathbb{R}^n\to\mathbb{R}_{+}\cup\{0\}$ 若满足下面三条，则称为 $\mathbb{R}^n$ 上的**范数**（norm）：
    
    - **正定性**：$\|\boldsymbol{v}\|\ge 0$，且 $\|\boldsymbol{v}\|=0$ 当且仅当 $\boldsymbol{v}=\boldsymbol{0}$；
    - **齐次性**：对任意 $\alpha\in\mathbb{R}$，有 $\|\alpha\boldsymbol{v}\|=|\alpha|\,\|\boldsymbol{v}\|$；
    - **三角不等式**：对任意 $\boldsymbol{v},\boldsymbol{w}\in\mathbb{R}^n$，有 $\|\boldsymbol{v}+\boldsymbol{w}\|\le\|\boldsymbol{v}\|+\|\boldsymbol{w}\|$。

最常用的是 $\ell_p$ 范数（$p\ge1$），$p=1,2,\infty$ 三种分别刻画折线距离、Euclid 距离与最大坐标差：

$$\|\boldsymbol{v}\|_p=\left(\sum_{i=1}^{n}|v_i|^p\right)^{1/p},\qquad \|\boldsymbol{v}\|_\infty=\max_{1\le j\le n}|v_j|.$$

三者的单位球分别是菱形、圆与正方形。$p$ 越大对单个大分量的惩罚越轻，这正是后面用不同范数定义不同形状的凸集（球、椭球、范数锥）的原因。

!!! abstract "定义 1.2（矩阵内积与核范数）"
    对 $A,B\in\mathbb{R}^{m\times n}$ 定义内积 $\langle A,B\rangle=\operatorname{Tr}(AB^{T})=\sum_{i,j}a_{ij}b_{ij}$，它诱导的 **Frobenius 范数**（Frobenius norm）为 $\|A\|_F=\sqrt{\langle A,A\rangle}$；若 $\sigma_1,\dots,\sigma_r$ 是 $A$ 的非零奇异值，$r=\operatorname{rank}A$，则 $\|A\|_*=\sum_{i=1}^{r}\sigma_i$ 称为**核范数**（nuclear norm）。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    设 $\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^n$，则 $|\boldsymbol{a}^{T}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$，且等号成立当且仅当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 线性相关。

??? note "证明"
    **要证**：$|\boldsymbol{a}^{T}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$ 对一切 $\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^n$ 成立，且等号当且仅当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 线性相关。
    
    **已知**：范数的正定性 $\|\boldsymbol{v}\|_2^2=0$ 当且仅当 $\boldsymbol{v}=\boldsymbol{0}$，以及齐次性（定义 1.1）；内积的展开式 $\|\boldsymbol{a}+t\boldsymbol{b}\|_2^2=\|\boldsymbol{a}\|_2^2+2t\,\boldsymbol{a}^{T}\boldsymbol{b}+t^2\|\boldsymbol{b}\|_2^2$；二次函数 $\alpha t^2+\beta t+\gamma$（$\alpha>0$）在 $\mathbb{R}$ 上非负当且仅当判别式 $\beta^2-4\alpha\gamma\le0$。
    
    **第一步（把不等式变成一个二次函数非负）**：范数非负给出一个对一切 $t$ 成立的二次约束，于是把要证的不等式交给判别式去判。令
    
    $$\varphi(t)=\|\boldsymbol{a}+t\boldsymbol{b}\|_2^2=\|\boldsymbol{a}\|_2^2+2t\,\boldsymbol{a}^{T}\boldsymbol{b}+t^2\|\boldsymbol{b}\|_2^2,$$
    
    由正定性 $\varphi(t)\ge0$ 对一切 $t\in\mathbb{R}$ 成立。
    
    **第二步（用判别式非正导出不等式）**：$\boldsymbol{b}=\boldsymbol{0}$ 时 $\boldsymbol{a}^{T}\boldsymbol{b}=0$ 且 $\|\boldsymbol{b}\|_2=0$，两端都是 $0$，结论成立；下面设 $\boldsymbol{b}\neq\boldsymbol{0}$，则二次项系数 $\|\boldsymbol{b}\|_2^2>0$，$\varphi\ge0$ 恒成立等价于判别式非正：
    
    $$(2\boldsymbol{a}^{T}\boldsymbol{b})^2-4\|\boldsymbol{a}\|_2^2\|\boldsymbol{b}\|_2^2\le0,$$
    
    移项得 $4(\boldsymbol{a}^{T}\boldsymbol{b})^2\le4\|\boldsymbol{a}\|_2^2\|\boldsymbol{b}\|_2^2$，两边除以 $4$ 再开平方，得 $|\boldsymbol{a}^{T}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$；这一步只用了「两边除以正数不改变不等号方向」。
    
    **第三步（等号）**：等号即判别式为零，此时 $\varphi$ 只有唯一零点 $t_0=-(\boldsymbol{a}^{T}\boldsymbol{b})/\|\boldsymbol{b}\|_2^2$，而 $\varphi(t_0)=\|\boldsymbol{a}+t_0\boldsymbol{b}\|_2^2=0$，由正定性得 $\boldsymbol{a}+t_0\boldsymbol{b}=\boldsymbol{0}$，即 $\boldsymbol{a}=-t_0\boldsymbol{b}$；反之若 $\boldsymbol{a}=\lambda\boldsymbol{b}$，则 $|\boldsymbol{a}^{T}\boldsymbol{b}|=|\lambda|\,\|\boldsymbol{b}\|_2^2=\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$，等号成立（$\boldsymbol{b}=\boldsymbol{0}$ 时 $\boldsymbol{a}=\lambda\boldsymbol{b}$ 自动成立，两端为零）。
    
    **结论**：$|\boldsymbol{a}^{T}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$，且等号当且仅当 $\boldsymbol{a},\boldsymbol{b}$ 线性相关。$\square$

矩阵版本完全平行：把 $m\times n$ 矩阵展成 $mn$ 维向量即得 $|\langle A,B\rangle|\le\|A\|_F\|B\|_F$，等号同样当且仅当 $A,B$ 线性相关。习题 3 与习题 4 都要用到它。

## 2. 凸集、凸组合与凸包

本节把“线段都在集合里”这一定义展开，并给出判定凸集最常用的两条工具：取交与凸包。

!!! abstract "定义 2.1（仿射集）"
    若过集合 $C$ 中任意两点的整条直线都在 $C$ 内，即对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与任意 $\theta\in\mathbb{R}$ 都有 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**仿射集**（affine set）。线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的解集是仿射集，因为 $\theta A\boldsymbol{x}_1+(1-\theta)A\boldsymbol{x}_2=\boldsymbol{b}$；反之每个仿射集都是某个线性方程组的解集。

把 $\theta$ 从整个实数轴收缩到 $[0,1]$，直线退化为线段，仿射集就变成凸集——这是本页的核心定义。

!!! abstract "定义 2.2（凸集）"
    若连接集合 $C$ 中任意两点的线段都在 $C$ 内，即对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与 $0\le\theta\le1$ 都有 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**凸集**（convex set）。仿射集当然都是凸集，反之不然。

凸集为什么重要：它保证局部信息可以外推为全局信息。在凸集上任意两点的中点仍可行，于是沿线段的一切凸组合都可行，这正是把一阶最优性条件升级为全局最优的几何基础。实际判定时很少直接套定义，而是把集合写成已知凸集的交或仿射原像。

!!! abstract "定理 2.1（凸集对常用运算的封闭性）"
    - 若 $C$ 是凸集，$k\in\mathbb{R}$，则 $kC=\{k\boldsymbol{x}\mid \boldsymbol{x}\in C\}$ 是凸集；
    - 若 $C,D$ 是凸集，则 $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid \boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集；
    - 若 $\{C_{\alpha}\}_{\alpha\in\mathcal{A}}$ 是任意一族凸集（指标集 $\mathcal{A}$ 可以无限），则 $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集；
    - 凸集的内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 都是凸集。
    
    下面只对第三条（任意多凸集的交）给出证明：它是后面所有“不等式约束给出凸可行域”论证的基础；前两条与第四条同型，留作习题。

??? note "证明（任意多凸集的交）"
    **要证**：若每个 $C_{\alpha}$（$\alpha\in\mathcal{A}$）是凸集，则 $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集，并且论证不依赖 $\mathcal{A}$ 是否有限。
    
    **已知**：凸集的定义 2.2（任意两点的线段在集合内）；交集的定义：$\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 当且仅当对**每个** $\alpha\in\mathcal{A}$ 都有 $\boldsymbol{z}\in C_{\alpha}$——这是全证明中唯一用到指标集的地方。
    
    **第一步（写出待验证的对象）**：要证交集凸，按定义只需任取交集中的两点与 $\theta\in[0,1]$，验证它的凸组合仍在交集中。取 $\boldsymbol{x},\boldsymbol{y}\in\bigcap_{\alpha}C_{\alpha}$ 与 $\theta\in[0,1]$，令 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$。
    
    **第二步（逐个指标验证）**：$\boldsymbol{z}$ 是否属于交集，要逐个 $\alpha$ 检查。固定任一 $\alpha\in\mathcal{A}$：由交集的定义有 $\boldsymbol{x},\boldsymbol{y}\in C_{\alpha}$，再由 $C_{\alpha}$ 的凸性与定义 2.2 得 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C_{\alpha}$。
    
    **第三步（把「每个 $\alpha$」收回到交集）**：第二步对任意取定的 $\alpha$ 都成立，故
    
    $$\boldsymbol{z}\in C_{\alpha}\ \text{对一切}\ \alpha\in\mathcal{A},\quad\text{即}\quad\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}.$$
    
    全程没有用到 $\mathcal{A}$ 有限或可数，所以无穷多个（乃至不可数多个）凸集的交仍凸。
    
    **结论**：任意多个凸集的交仍凸；这条性质是把半空间、超平面、半正定锥拼装成复杂凸集的主要依据（见定义 3.2 与第 3 节）。$\square$

第三条是判定复杂集合的主力：只要能把集合写成若干半空间、超平面或半正定锥的交，凸性就自动成立。

!!! abstract "定义 2.3（凸组合）"
    给定有限个点 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$，形如 $\boldsymbol{x}=\theta_1\boldsymbol{x}_1+\dots+\theta_k\boldsymbol{x}_k$、其中 $\theta_i\ge0$ 且 $\sum_{i=1}^{k}\theta_i=1$ 的点称为这组点的**凸组合**（convex combination）。系数非负保证只往前不后退，系数和为一保证既不放大也不缩小。

!!! abstract "定义 2.4（凸包）"
    集合 $S$ 的所有有限凸组合构成的点集称为 $S$ 的**凸包**（convex hull），记作 $\operatorname{conv}S$。平面上它就是“用橡皮筋把 $S$ 箍起来”得到的区域，也是包含 $S$ 的最小凸集（定理 2.3）。

!!! abstract "定理 2.2（凸集与凸包的相互刻画）"
    设 $S\subseteq\mathbb{R}^n$，则 $\operatorname{conv}S\subseteq S$（即 $\operatorname{conv}S=S$）当且仅当 $S$ 是凸集。

??? note "证明"
    **要证**：$\operatorname{conv}S\subseteq S$（等价于 $\operatorname{conv}S=S$）当且仅当 $S$ 是凸集。
    
    **已知**：定义 2.3 与定义 2.4（$\operatorname{conv}S$ 是 $S$ 中有限个点的全体凸组合之集，组合系数非负且和为一）；凸集的定义 2.2；$k=1$ 的凸组合就是该点本身，故 $S\subseteq\operatorname{conv}S$ 恒成立。
    
    **第一步（看清两个包含的方向）**：因为 $S\subseteq\operatorname{conv}S$ 恒成立，「$\operatorname{conv}S\subseteq S$」与「$\operatorname{conv}S=S$」是同一件事，于是只需证「$S$ 凸 $\iff$ 每个有限凸组合都落在 $S$ 内」。$S=\varnothing$ 时两侧都是空集，结论平凡，以下设 $S\neq\varnothing$。
    
    **第二步（$S$ 凸 $\Rightarrow$ $\operatorname{conv}S\subseteq S$）**：对凸组合所含的点数 $k$ 归纳。$k=1$：$\boldsymbol{x}=\boldsymbol{x}_1\in S$。设 $k-1$ 个点的凸组合都在 $S$ 内，取 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$；若 $\sum_{i<k}\theta_i=0$，则 $\theta_k=1$（系数和为 $1$）且 $\boldsymbol{x}=\boldsymbol{x}_k\in S$，否则 $1-\theta_k=\sum_{i<k}\theta_i>0$，除法合法，可把 $\boldsymbol{x}$ 拆成两层：
    
    $$\boldsymbol{x}=(1-\theta_k)\underbrace{\sum_{i<k}\frac{\theta_i}{1-\theta_k}\boldsymbol{x}_i}_{\in S}+\theta_k\boldsymbol{x}_k\in S,$$
    
    下划线上是 $k-1$ 个点的凸组合：系数 $\frac{\theta_i}{1-\theta_k}\ge0$ 且 $\sum_{i<k}\frac{\theta_i}{1-\theta_k}=1$，按归纳假设属于 $S$；再由 $S$ 的凸性与定义 2.2 得 $\boldsymbol{x}\in S$。
    
    **第三步（$\operatorname{conv}S\subseteq S\Rightarrow S$ 凸）**：两点凸组合是点数最少的一类凸组合，直接代入即可。取 $\boldsymbol{x},\boldsymbol{y}\in S$ 与 $\theta\in[0,1]$，则 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$ 是 $S$ 中两点的凸组合，属于 $\operatorname{conv}S\subseteq S$，故 $S$ 凸。
    
    **结论**：$S$ 是凸集当且仅当它对有限凸组合封闭，即 $\operatorname{conv}S=S$。$\square$

!!! abstract "定理 2.3（凸包是包含 $S$ 的最小凸集）"
    对任意 $S\subseteq\mathbb{R}^n$，$\operatorname{conv}S$ 等于包含 $S$ 的一切凸集之交，也是按包含关系最小的含 $S$ 的凸集。

??? note "证明"
    **要证**：记 $X=\bigcap\{C\supseteq S\mid C\ \text{是凸集}\}$，则 $X=\operatorname{conv}S$；即凸包等于含 $S$ 的一切凸集之交，也是含 $S$ 的最小凸集。
    
    **已知**：定理 2.1 第三条（任意多个凸集的交仍凸）；定理 2.2（$C$ 凸 $\iff\operatorname{conv}C=C$）；定义 2.4（$\operatorname{conv}S$ 由 $S$ 中点的有限凸组合组成，故 $S\subseteq T$ 蕴含 $\operatorname{conv}S\subseteq\operatorname{conv}T$）；$k=1$ 的凸组合给出 $S\subseteq\operatorname{conv}S$。
    
    **第一步（确认 $X$ 本身是含 $S$ 的凸集）**：只有 $X$ 合规，才有资格参与「最小」的比较。$X$ 是被交的那一族之交集，而族中每个集合都含 $S$，故 $S\subseteq X$；由定理 2.1 第三条，任意多个凸集的交仍凸，故 $X$ 凸。
    
    **第二步（$X\subseteq\operatorname{conv}S$）**：用 $X$ 是「一切」含 $S$ 的凸集之交，而 $\operatorname{conv}S$ 恰好是这样一个集合。$\operatorname{conv}S$ 含 $S$（见「已知」末条），且它凸：取它的两个元素 $\sum_i\theta_i\boldsymbol{x}_i$、$\sum_j\theta'_j\boldsymbol{y}_j$，则 $\theta$ 混合 $\sum_i\theta\theta_i\boldsymbol{x}_i+\sum_j(1-\theta)\theta'_j\boldsymbol{y}_j$ 的系数非负且和为 $\theta+(1-\theta)=1$，仍是 $S$ 中点的有限凸组合。于是 $\operatorname{conv}S$ 属于被交的那一族，交集不超过族中任一成员：$X\subseteq\operatorname{conv}S$。
    
    **第三步（$\operatorname{conv}S\subseteq X$）**：反方向用定义 2.4 的单调性加定理 2.2。$S\subseteq X$ 时 $S$ 的每个有限凸组合也是 $X$ 中点的有限凸组合，故 $\operatorname{conv}S\subseteq\operatorname{conv}X$；而第一步已证 $X$ 凸，由定理 2.2 得 $\operatorname{conv}X=X$，故 $\operatorname{conv}S\subseteq X$。
    
    **结论**：两向包含合并得 $X=\operatorname{conv}S$，即凸包是包含 $S$ 的最小凸集。$\square$

!!! abstract "定义 2.5（仿射组合与仿射包）"
    把凸组合的系数条件 $\theta_i\ge0$ 放宽为 $\theta_i\in\mathbb{R}$（仍要求 $\sum_i\theta_i=1$），所得的点称为**仿射组合**（affine combination）；$S$ 的全体仿射组合构成 $S$ 的**仿射包**（affine hull），记作 $\operatorname{aff}S$，它是包含 $S$ 的最小仿射集。$\mathbb{R}^3$ 中一个圆盘的仿射包就是它所在的整张平面。

!!! abstract "定义 2.6（锥、凸锥与锥组合）"
    若集合 $K$ 满足 $\boldsymbol{x}\in K$、$t\ge0$ 蕴含 $t\boldsymbol{x}\in K$，则称 $K$ 为**锥**（cone）；锥同时是凸集时称**凸锥**（convex cone）。形如 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$ 的点（系数 $\theta_i\ge0$；讲义取严格的 $\theta_i>0$，因此锥组合一般不含原点）称为 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$ 的**锥组合**（conic combination），$K$ 是凸锥当且仅当它对一切锥组合封闭。与凸组合不同，锥组合不要求系数和为一，所以它刻画的是一族从原点出发的射线，$\mathbb{R}^2$ 中两个不共线的非零向量生成的凸锥是一个角域。

## 3. 重要的凸集

判定凸集的标准流程是：先认出一批公理级的凸集，再用第 4 节的保凸运算拼装。本节交出这批基本块。

!!! abstract "定义 3.1（超平面与半空间）"
    设 $\boldsymbol{a}\in\mathbb{R}^n$ 非零、$b\in\mathbb{R}$。集合 $H=\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=b\}$ 称为**超平面**（hyperplane），$\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}\le b\}$ 称为**半空间**（halfspace）；$\boldsymbol{a}$ 是它们的法向量。超平面是 $n-1$ 维仿射集，半空间是凸集但不是仿射集。

!!! abstract "定义 3.2（多面体与单纯形）"
    形如 $\{\boldsymbol{x}\mid A\boldsymbol{x}\le\boldsymbol{b},\ C\boldsymbol{x}=\boldsymbol{d}\}$ 的集合称为**多面体**（polyhedron），其中 $A\in\mathbb{R}^{m\times n}$、$C\in\mathbb{R}^{p\times n}$，向量不等式按分量理解。多面体是有限个半空间与超平面的交，故为凸集；由 $k+1$ 个仿射无关点生成的**单纯形**（simplex）——即这 $k+1$ 个点的凸包——是最简单的有界多面体。

!!! abstract "定义 3.3（范数球与椭球）"
    设中心 $\boldsymbol{x}_c\in\mathbb{R}^n$、半径 $r>0$，则 $\{\boldsymbol{x}\mid\|\boldsymbol{x}-\boldsymbol{x}_c\|\le r\}=\{\boldsymbol{x}_c+r\boldsymbol{u}\mid\|\boldsymbol{u}\|\le1\}$ 称为（范数）**球**（norm ball）；设 $P\in\mathbb{S}^n_{++}$、$A$ 非奇异且 $P=AA^{T}$，则
    
    $$\{\boldsymbol{x}\mid(\boldsymbol{x}-\boldsymbol{x}_c)^{T}P^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\le1\}=\{\boldsymbol{x}_c+A\boldsymbol{u}\mid\|\boldsymbol{u}\|_2\le1\}$$
    
    称为**椭球**（ellipsoid）。球与椭球都是凸集，但球面 $\{\boldsymbol{x}\mid\|\boldsymbol{x}\|_2=1\}$ 不是凸集：它上面的两点连线除端点外全部落在球内。

!!! abstract "定义 3.4（范数锥与二次锥）"
    集合 $\{(\boldsymbol{x},t)\in\mathbb{R}^{n+1}\mid\|\boldsymbol{x}\|\le t\}$ 称为**范数锥**（norm cone）；用 $\|\cdot\|_2$ 度量所得的特例 $\{(\boldsymbol{x},t)\mid\|\boldsymbol{x}\|_2\le t\}$ 称为**二次锥**（second-order cone），因其截面呈冰淇淋状而又名冰淇淋锥。

!!! abstract "定义 3.5（半正定锥）"
    记 $\mathbb{S}^n=\{X\in\mathbb{R}^{n\times n}\mid X^{T}=X\}$ 为对称矩阵空间，$\mathbb{S}^n_+=\{X\in\mathbb{S}^n\mid X\succeq0\}$ 为半正定矩阵集合，$\mathbb{S}^n_{++}=\{X\in\mathbb{S}^n\mid X\succ0\}$ 为正定矩阵集合。$\mathbb{S}^n_+$ 是凸锥，称为**半正定锥**（positive semidefinite cone）。

!!! abstract "命题 3.1（二维半正定锥的刻画）"
    对 $x,y,z\in\mathbb{R}$，$\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$。

??? note "证明"
    **要证**：$X=\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$。
    
    **已知**：$\mathbb{S}^2_+$ 的定义（定义 3.5）：$X\succeq0$ 即 $\boldsymbol{v}^{T}X\boldsymbol{v}\ge0$ 对一切 $\boldsymbol{v}\in\mathbb{R}^2$ 成立；实对称矩阵半正定当且仅当两个特征值都非负（谱定理：$X=Q\Lambda Q^{T}$，正交阵 $Q$，于是 $\boldsymbol{v}^{T}X\boldsymbol{v}=\lambda_1(Q^{T}\boldsymbol{v})_1^{2}+\lambda_2(Q^{T}\boldsymbol{v})_2^{2}$，两个方向的等价性都由这个式子读出）；二阶矩阵的 $\lambda_1+\lambda_2=\operatorname{tr}X=x+z$、$\lambda_1\lambda_2=\det X=xz-y^{2}$。
    
    **第一步（把「半正定」翻译成特征值的条件）**：$\mathbb{S}^2_+$ 的定义是二次型非负，但二次型不便直接计算；二维时特征值被迹与行列式唯一确定，故先把判据换成「$\lambda_1,\lambda_2\ge0$」，再换成 $x,y,z$ 的代数条件。
    
    **第二步（必要性）**：设 $X\succeq0$，则 $\lambda_1,\lambda_2\ge0$。于是 $x+z=\lambda_1+\lambda_2\ge0$，且 $xz-y^{2}=\lambda_1\lambda_2\ge0$，后者即 $xz\ge y^{2}$，特别地 $xz\ge0$。由 $xz\ge0$ 知 $x,z$ 同号或有一个为零；若同为负则 $x+z<0$，与 $x+z\ge0$ 矛盾；故 $x\ge0$、$z\ge0$。
    
    **第三步（充分性）**：设 $x,z\ge0$ 且 $xz\ge y^{2}$，则 $\operatorname{tr}X=x+z\ge0$、$\det X=xz-y^{2}\ge0$。$\det\ge0$ 说明 $\lambda_1,\lambda_2$ 同号或有一个为零；若同为负，则 $\lambda_1+\lambda_2<0$，与 $\operatorname{tr}X\ge0$ 矛盾；故 $\lambda_1,\lambda_2\ge0$，即 $X\succeq0$。
    
    **结论**：$\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$，三个条件缺一不可（如 $x=z=0$、$y=1$ 时前两条成立而第三条不成立）。$\square$

所以二维半正定锥在 $(x,y,z)$ 坐标下的范围是 $\{(x,y,z)\mid x\ge0,\ z\ge0,\ xz\ge y^{2}\}$：它的边界是锥面 $xz=y^{2}$，而截面 $\operatorname{tr}X=x+z=1$ 恰是以 $(1/2,0,1/2)$ 为心、半径 $1/2$ 的圆盘（因为 $xz\le((x+z)/2)^{2}=1/4$），故整体是一个实心圆锥。

## 4. 保凸的运算

已知一批凸集后，判定新集合不必回到定义：只要说明它由已知凸集经保凸运算得到。

!!! abstract "定理 4.1（仿射映射的保凸性）"
    设 $f:\mathbb{R}^n\to\mathbb{R}^m$，$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$。
    
    - 若 $S\subseteq\mathbb{R}^n$ 是凸集，则像 $f(S)=\{f(\boldsymbol{x})\mid\boldsymbol{x}\in S\}$ 是凸集；
    - 若 $C\subseteq\mathbb{R}^m$ 是凸集，则原像 $f^{-1}(C)=\{\boldsymbol{x}\mid f(\boldsymbol{x})\in C\}$ 是凸集。

??? note "证明"
    **要证**：$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 把凸集 $S$ 的像 $f(S)$ 映成凸集，并把凸集 $C$ 的原像 $f^{-1}(C)$ 拉回成凸集。
    
    **已知**：凸集的定义 2.2；$f$ 保持凸组合——这一步不是自动的，要写出计算：
    
    $$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=A\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)+\boldsymbol{b}=\theta(A\boldsymbol{x}+\boldsymbol{b})+(1-\theta)(A\boldsymbol{y}+\boldsymbol{b})=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}),$$
    
    其中关键的一步是 $\theta+(1-\theta)=1$ 让 $\boldsymbol{b}=\theta\boldsymbol{b}+(1-\theta)\boldsymbol{b}$ 并能并入两个括号。
    
    **第一步（像集：把 $f(S)$ 中的两点拉回 $S$）**：要证 $f(S)$ 凸，按定义取其中两点的凸组合，关键是把它们写成 $S$ 中两点之像。设 $\boldsymbol{u},\boldsymbol{v}\in f(S)$，取 $\boldsymbol{x},\boldsymbol{y}\in S$ 使 $\boldsymbol{u}=f(\boldsymbol{x})$、$\boldsymbol{v}=f(\boldsymbol{y})$。对 $\theta\in[0,1]$，由上面的恒等式
    
    $$\theta\boldsymbol{u}+(1-\theta)\boldsymbol{v}=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})=f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big).$$
    
    **第二步（回到 $S$ 的凸性）**：右边括号里的点落在 $S$ 中，这是唯一用到 $S$ 凸的地方：由定义 2.2，$\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in S$，故第一步算出的点属于 $f(S)$，像集凸。
    
    **第三步（原像：把 $f^{-1}(C)$ 中的两点送进 $C$）**：方向反过来，先把凸组合送进 $C$。设 $\boldsymbol{x},\boldsymbol{y}\in f^{-1}(C)$，即 $f(\boldsymbol{x}),f(\boldsymbol{y})\in C$；由 $C$ 凸与上面的恒等式，
    
    $$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})\in C,$$
    
    即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in f^{-1}(C)$，原像凸。
    
    **结论**：仿射映射的像与原像都保凸；原像形式的论证只用到「$f$ 保持凸组合」与「$C$ 凸」，故它比像形式更好用（见下一段对椭球、线性矩阵不等式与双曲锥的拼装）。$\square$

原像形式比像形式更好用，因为椭球、线性矩阵不等式解集、双曲锥都是“某个仿射映射在半正定锥或二次锥下的原像”：椭球是 $\boldsymbol{x}\mapsto A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)$ 在单位球下的原像；$\{\boldsymbol{x}\mid x_1A_1+\dots+x_mA_m\preceq B\}$ 是 $\boldsymbol{x}\mapsto B-\sum_i x_iA_i$ 在半正定锥下的原像；双曲锥 $\{\boldsymbol{x}\mid\boldsymbol{x}^{T}P\boldsymbol{x}\le(c^{T}\boldsymbol{x})^{2},\ c^{T}\boldsymbol{x}\ge0,\ P\in\mathbb{S}^n_+\}$ 是 $\boldsymbol{x}\mapsto(A\boldsymbol{x},c^{T}\boldsymbol{x})$ 在二次锥下的原像（$A^{T}A=P$）。

!!! abstract "定理 4.2（透视变换与分式线性变换）"
    透视变换 $P(\boldsymbol{x},t)=\boldsymbol{x}/t$，$\operatorname{dom}P=\{(\boldsymbol{x},t)\mid t>0\}$，它把凸集映成凸集、把凸集的原像拉回成凸集；更一般地，分式线性函数 $f(\boldsymbol{x})=(A\boldsymbol{x}+\boldsymbol{b})/(c^{T}\boldsymbol{x}+d)$ 在 $\operatorname{dom}f=\{\boldsymbol{x}\mid c^{T}\boldsymbol{x}+d>0\}$ 上同样保凸（像与原像都凸）。

透视变换在证明中的作用是把齐次坐标下的凸集投影成仿射空间中的凸集：凡能写成 $(\boldsymbol{x},t)$ 的凸集且 $t>0$，其“归一化”$\boldsymbol{x}/t$ 仍是凸的。

## 5. 广义不等式与对偶锥

实数上的大小由正半轴 $\mathbb{R}_+$ 决定：$x\le y$ 就是 $y-x\in\mathbb{R}_+$。把 $\mathbb{R}_+$ 换成别的锥，就得到能比较向量乃至矩阵的不等式。

!!! abstract "定义 5.1（适当锥）"
    凸锥 $K\subseteq\mathbb{R}^n$ 若还满足
    
    - $K$ 是闭集；
    - $K$ 是实心的：$\operatorname{int}K\ne\varnothing$；
    - $K$ 是尖的：若 $\boldsymbol{x}\in K$ 且 $-\boldsymbol{x}\in K$，则 $\boldsymbol{x}=\boldsymbol{0}$，
    
    则称为**适当锥**（proper cone）。非负卦限 $\mathbb{R}^n_+$、半正定锥 $\mathbb{S}^n_+$、$[0,1]$ 上非负多项式构成的锥都是适当锥。

!!! abstract "定义 5.2（广义不等式）"
    设 $K$ 是适当锥。定义**广义不等式**（generalized inequality）$\boldsymbol{x}\preceq_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K$，及其严格形式 $\boldsymbol{x}\prec_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in\operatorname{int}K$。取 $K=\mathbb{R}^n_+$ 得分量不等式，取 $K=\mathbb{S}^n_+$ 得矩阵不等式 $Y-X\succeq0$。

与 $\le$ 不同，$\preceq_K$ 只是**偏序**：两个元素可以不可比较，例如 $(1,-1)$ 与 $(-1,1)$ 在 $\mathbb{R}^2_+$ 下互不占优。

!!! abstract "定理 5.1（广义不等式的基本性质）"
    设 $K$ 是适当锥，则 $\preceq_K$ 满足自反性、反对称性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 且 $\boldsymbol{y}\preceq_K\boldsymbol{x}$ 时 $\boldsymbol{x}=\boldsymbol{y}$）、传递性、可加性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\boldsymbol{u}\preceq_K\boldsymbol{v}$ 时 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$）与非负缩放性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\alpha\ge0$ 时 $\alpha\boldsymbol{x}\preceq_K\alpha\boldsymbol{y}$）。

??? note "证明（传递性、可加性与反对称性）"
    **要证**：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 与 $\boldsymbol{y}\preceq_K\boldsymbol{z}$ 蕴含 $\boldsymbol{x}\preceq_K\boldsymbol{z}$；$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\boldsymbol{u}\preceq_K\boldsymbol{v}$ 蕴含 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$；$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 与 $\boldsymbol{y}\preceq_K\boldsymbol{x}$ 同时成立时 $\boldsymbol{x}=\boldsymbol{y}$。
    
    **已知**：定义 5.2：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 当且仅当 $\boldsymbol{y}-\boldsymbol{x}\in K$；定义 5.1：适当锥 $K$ 是凸锥（对加法与非负数乘封闭，见定义 2.6）且是尖的（$\boldsymbol{h}\in K$ 与 $-\boldsymbol{h}\in K$ 同时成立蕴含 $\boldsymbol{h}=\boldsymbol{0}$）。
    
    **第一步（把三个关系式统一翻译成「差落在 $K$ 中」）**：$\preceq_K$ 只用差向量定义，所以三条性质都应化归为 $K$ 的封闭性，而不是回到坐标逐个验证。按定义 5.2，三个前提依次读作 $\boldsymbol{y}-\boldsymbol{x}\in K$、$\boldsymbol{z}-\boldsymbol{y}\in K$，$\boldsymbol{y}-\boldsymbol{x}\in K$、$\boldsymbol{v}-\boldsymbol{u}\in K$，以及 $\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}$ 满足 $\boldsymbol{h}\in K$、$-\boldsymbol{h}=\boldsymbol{x}-\boldsymbol{y}\in K$。
    
    **第二步（传递性与可加性：只用加法封闭）**：这两条都是把 $K$ 中的两个向量相加，只需 $K$ 是凸锥。传递性：
    
    $$\boldsymbol{z}-\boldsymbol{x}=(\boldsymbol{z}-\boldsymbol{y})+(\boldsymbol{y}-\boldsymbol{x})\in K\quad\Longrightarrow\quad\boldsymbol{x}\preceq_K\boldsymbol{z}.$$
    
    可加性：
    
    $$(\boldsymbol{y}+\boldsymbol{v})-(\boldsymbol{x}+\boldsymbol{u})=(\boldsymbol{y}-\boldsymbol{x})+(\boldsymbol{v}-\boldsymbol{u})\in K\quad\Longrightarrow\quad\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}.$$
    
    **第三步（反对称性：必须用尖性）**：前两条与「偏序」无关，反对称性才需要 $K$ 不含过原点的直线。$\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}$ 同时满足 $\boldsymbol{h}\in K$ 与 $-\boldsymbol{h}\in K$，由 $K$ 的尖性（定义 5.1）得 $\boldsymbol{h}=\boldsymbol{0}$，即 $\boldsymbol{x}=\boldsymbol{y}$。
    
    **结论**：$\preceq_K$ 满足传递性、可加性与反对称性；补上自反性（$\boldsymbol{x}-\boldsymbol{x}=\boldsymbol{0}\in K$）与非负缩放性（$K$ 对非负数乘封闭），即知 $\preceq_K$ 是由锥诱导的偏序。$\square$

!!! abstract "定义 5.3（对偶锥与自对偶锥）"
    设 $K\subseteq\mathbb{R}^n$ 是锥，则 $K^{*}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0,\ \forall\boldsymbol{x}\in K\}$ 称为 $K$ 的**对偶锥**（dual cone）；若 $K^{*}=K$，则称 $K$ 为**自对偶锥**（self-dual cone）。$K^{*}$ 由所有与 $K$ 中向量成锐角或直角的向量组成。$\mathbb{R}^n_+$、$\mathbb{S}^n_+$ 与二次锥都是自对偶的（$\mathbb{R}^n_+$ 与二次锥见习题 3）。

!!! abstract "定理 5.2（对偶锥的性质）"
    设 $K\subseteq\mathbb{R}^n$ 是任意集合（不要求是锥），$K^{*}$ 是它的对偶锥，则
    
    - 无论 $K$ 是否为锥，$K^{*}$ 总是闭凸锥；
    - 若 $K$ 是锥且 $\operatorname{int}K\ne\varnothing$，则 $K^{*}$ 是尖的；
    - 若 $K$ 是适当锥，则 $K^{*}$ 也是适当锥，故 $K^{*}$ 同样能诱导广义不等式；
    - （二次对偶）$K^{**}$ 是 $K$ 的凸包的闭包，特别地当 $K$ 凸且闭时 $K^{**}=K$。

??? note "证明（对偶锥是闭凸锥）"
    **要证**：$K^{*}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0,\ \forall\boldsymbol{x}\in K\}$ 对非负数乘封闭、对加法与凸组合封闭，并且是闭集。
    
    **已知**：对偶锥的定义 5.3；内积对第二个变量线性，$\langle\boldsymbol{x},t\boldsymbol{y}\rangle=t\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 与 $\langle\boldsymbol{x},\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\rangle=\theta\langle\boldsymbol{x},\boldsymbol{y}_1\rangle+(1-\theta)\langle\boldsymbol{x},\boldsymbol{y}_2\rangle$；$H_{\boldsymbol{x}}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0\}$ 是闭半空间（它是连续映射 $\boldsymbol{y}\mapsto\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 把闭集 $[0,\infty)$ 拉回的原像）；闭集的任意交仍闭（一般拓扑事实，凸性的交则由定理 2.1 第三条给出）。
    
    **第一步（锥性）**：设 $\boldsymbol{y}\in K^{*}$、$t\ge0$。要证 $t\boldsymbol{y}\in K^{*}$，就要对一切 $\boldsymbol{x}\in K$ 验证内积非负，而这只用线性性与 $t\ge0$：
    
    $$\langle\boldsymbol{x},t\boldsymbol{y}\rangle=t\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0.$$
    
    这里必须 $t\ge0$：$t<0$ 时不等号翻转，$t\boldsymbol{y}$ 会落到 $K^{*}$ 之外——这正是「锥」而非「线性空间」的含义。
    
    **第二步（凸性）**：设 $\boldsymbol{y}_1,\boldsymbol{y}_2\in K^{*}$、$\theta\in[0,1]$，则对每个 $\boldsymbol{x}\in K$ 有 $\langle\boldsymbol{x},\boldsymbol{y}_i\rangle\ge0$，于是
    
    $$\langle\boldsymbol{x},\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\rangle=\theta\langle\boldsymbol{x},\boldsymbol{y}_1\rangle+(1-\theta)\langle\boldsymbol{x},\boldsymbol{y}_2\rangle\ge0,$$
    
    即 $\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\in K^{*}$。
    
    **第三步（闭性）**：把 $K^{*}$ 写成闭集之交，再用「闭集之交仍闭」。一方面每个满足 $\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0$（$\forall\boldsymbol{x}\in K$）的 $\boldsymbol{y}$ 都落在每个 $H_{\boldsymbol{x}}$ 中，故 $K^{*}\subseteq\bigcap_{\boldsymbol{x}\in K}H_{\boldsymbol{x}}$；另一方面落在每个 $H_{\boldsymbol{x}}$ 中就是同一个条件的重述，故反向包含也成立。每个 $H_{\boldsymbol{x}}$ 闭，故交集闭。
    
    **结论**：$K^{*}$ 对非负数乘、加法与凸组合封闭且为闭集，即它总是闭凸锥——即使 $K$ 只是任意集合而非锥；定理 5.2 的其余三条（尖性、适当性、二次对偶）另作论证。$\square$

用对偶锥也能诱导广义不等式，记 $\boldsymbol{x}\preceq_{K^{*}}\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K^{*}$。它把偏序问题化成全序问题：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 当且仅当对一切 $\boldsymbol{\lambda}\succeq_{K^{*}}\boldsymbol{0}$ 都有 $\boldsymbol{\lambda}^{T}\boldsymbol{x}\le\boldsymbol{\lambda}^{T}\boldsymbol{y}$，右端是普通的实数比较，正是第 6 节分离超平面的代数形式。

## 6. 分离超平面与支撑超平面

凸性最有力的几何结论是可以用超平面把凸集切开。在分类问题里，若两类样本的取值范围都是凸集，则总存在线性判决面把二者分开；只要有一类不是凸的，线性判决就不够用。

!!! abstract "定理 6.1（分离超平面定理）"
    设 $C,D\subseteq\mathbb{R}^n$ 是**非空**的不相交凸集，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使得
    
    $$\boldsymbol{a}^{T}\boldsymbol{x}\le b\ (\forall\boldsymbol{x}\in C),\qquad \boldsymbol{a}^{T}\boldsymbol{x}\ge b\ (\forall\boldsymbol{x}\in D),$$
    
    即超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=b\}$ 分离了 $C$ 与 $D$。

??? note "证明（距离可达的情形）"
    **要证**：若存在 $\boldsymbol{c}\in C$、$\boldsymbol{d}\in D$ 使 $\|\boldsymbol{c}-\boldsymbol{d}\|_2=\operatorname{dist}(C,D)>0$，则取 $\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}$、$b=(\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2)/2$，有 $\boldsymbol{a}^{T}\boldsymbol{x}\le b$（$\boldsymbol{x}\in C$）与 $\boldsymbol{a}^{T}\boldsymbol{x}\ge b$（$\boldsymbol{x}\in D$）。
    
    **已知**：$C,D$ 是凸集（定义 2.2）；$\operatorname{dist}(C,D)=\inf\{\|\boldsymbol{x}-\boldsymbol{y}\|_2\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 且 $\boldsymbol{c},\boldsymbol{d}$ 使该下确界可达、其值 $>0$，故 $\boldsymbol{c}\neq\boldsymbol{d}$；$C\cap D=\varnothing$。
    
    **第一步（把分离改写成一个函数的符号问题）**：记 $f(\boldsymbol{u})=\boldsymbol{a}^{T}\boldsymbol{u}-b$，则分离等价于 $f\ge0$ 在 $D$ 上、$f\le0$ 在 $C$ 上。先把 $f$ 改写成以中点 $(\boldsymbol{c}+\boldsymbol{d})/2$ 为基准的形式，这一步只是加减同一个常数：
    
    $$f(\boldsymbol{u})=(\boldsymbol{d}-\boldsymbol{c})^{T}\boldsymbol{u}-\frac{\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2}{2}=(\boldsymbol{d}-\boldsymbol{c})^{T}\Big(\boldsymbol{u}-\frac{\boldsymbol{d}+\boldsymbol{c}}{2}\Big),$$
    
    其中用到 $(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{d}+\boldsymbol{c})=\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2$；再把 $\boldsymbol{u}-\frac{\boldsymbol{d}+\boldsymbol{c}}{2}=(\boldsymbol{u}-\boldsymbol{d})+\frac{\boldsymbol{d}-\boldsymbol{c}}{2}$ 代入，得
    
    $$f(\boldsymbol{u})=(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})+\frac{\|\boldsymbol{d}-\boldsymbol{c}\|_2^2}{2}.$$
    
    **第二步（$D$ 上 $f\ge0$）**：第一项度量 $\boldsymbol{u}$ 相对 $\boldsymbol{d}$ 朝哪个方向偏离，若它为负，$\boldsymbol{u}$ 就比 $\boldsymbol{d}$ 更靠近 $\boldsymbol{c}$，与 $\boldsymbol{d}$ 是最近点矛盾。反设存在 $\boldsymbol{u}\in D$ 使 $f(\boldsymbol{u})<0$，即 $(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})<0$。令 $\boldsymbol{z}(t)=\boldsymbol{d}+t(\boldsymbol{u}-\boldsymbol{d})$（$t\in[0,1]$），由 $D$ 凸知 $\boldsymbol{z}(t)\in D$；对到 $\boldsymbol{c}$ 的距离平方求导（链式法则，且 $\boldsymbol{z}(0)=\boldsymbol{d}$）：
    
    $$\left.\frac{\mathrm{d}}{\mathrm{d}t}\|\boldsymbol{z}(t)-\boldsymbol{c}\|_2^2\right|_{t=0}=2(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})<0,$$
    
    故存在充分小的 $t_1\in(0,1]$ 使 $\|\boldsymbol{z}(t_1)-\boldsymbol{c}\|_2<\|\boldsymbol{d}-\boldsymbol{c}\|_2=\operatorname{dist}(C,D)$；而 $\boldsymbol{c}\in C$、$\boldsymbol{z}(t_1)\in D$，这一对点的距离小于下确界，与下确界的定义矛盾。故 $f\ge0$ 在 $D$ 上成立。
    
    **第三步（$C$ 上 $f\le0$）**：这里不能只写「同理」，要指出交换角色后得到的正是原函数的相反数。交换 $C$ 与 $D$ 后，第一步到第二步给出：以 $\boldsymbol{a}'=\boldsymbol{c}-\boldsymbol{d}=-\boldsymbol{a}$、$b'=(\|\boldsymbol{c}\|_2^2-\|\boldsymbol{d}\|_2^2)/2=-b$ 构造的 $f'(\boldsymbol{u})=\boldsymbol{a}'^{T}\boldsymbol{u}-b'=-f(\boldsymbol{u})$ 在新的 $D$（即原来的 $C$）上 $\ge0$；于是 $-f\ge0$ 在 $C$ 上，即 $f\le0$ 在 $C$ 上。
    
    **结论**：超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=b\}$ 分离 $C$ 与 $D$，这是定理 6.1 在「距离可达、$\operatorname{dist}(C,D)>0$」这一情形下的完整论证；$\operatorname{dist}(C,D)=0$ 时最近点对 $\boldsymbol{c},\boldsymbol{d}$ 不存在、本论证失效，$C$ 闭且 $D$ 紧的情形由定理 6.2 另行处理。$\square$

!!! abstract "定理 6.2（严格分离定理）"
    若 $C,D$ 是不相交的凸集，且 $C$ 闭、$D$ 紧，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使 $\boldsymbol{a}^{T}\boldsymbol{x}<b$（$\forall\boldsymbol{x}\in C$）且 $\boldsymbol{a}^{T}\boldsymbol{x}>b$（$\forall\boldsymbol{x}\in D$），即该超平面严格分离二者。

定理 6.1 只保证软分离，等号可能被取到，凸集可以贴在超平面上；定理 6.2 借用紧性把等号排除。紧性条件不可省，习题 4 给出两个闭凸集无法严格分离的例子。

!!! abstract "定义 6.1（支撑超平面）"
    设 $C\subseteq\mathbb{R}^n$，$\boldsymbol{x}_0\in\partial C$（边界点）。若非零向量 $\boldsymbol{a}$ 满足 $\boldsymbol{a}^{T}\boldsymbol{x}\le\boldsymbol{a}^{T}\boldsymbol{x}_0$ 对一切 $\boldsymbol{x}\in C$ 成立，则称超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=\boldsymbol{a}^{T}\boldsymbol{x}_0\}$ 为 $C$ 在 $\boldsymbol{x}_0$ 处的**支撑超平面**（supporting hyperplane）。

!!! abstract "定理 6.3（支撑超平面定理）"
    若 $C$ 是凸集，则 $C$ 的每个边界点处都存在支撑超平面。

几何图像是把凸集“放”在一张桌面上：桌面是支撑超平面，接触点是 $\boldsymbol{x}_0$，整个凸集都位于桌面一侧并在 $\boldsymbol{x}_0$ 处与桌面相切。一般集合做不到这一点，这正是凸集的特权，也是凸分析中切平面概念的来源。

## 例题

!!! example "例 1（判断点是否在凸包里）"
    设 $S=\{(0,0),(2,0),(1,2),(1,1)\}$，求 $\operatorname{conv}S$，并判断 $\boldsymbol{p}=(1,1)$ 与 $\boldsymbol{q}=(1,0.5)$ 是否属于 $\operatorname{conv}S$。

??? note "解答"
    $\boldsymbol{p}=\frac14(0,0)+\frac14(2,0)+\frac12(1,2)$ 是其余三点的凸组合，故它不扩大凸包，$\operatorname{conv}S$ 就是这三点围成的三角形。
    
    对 $\boldsymbol{q}$ 解线性方程组 $\alpha(0,0)+\beta(2,0)+\gamma(1,2)=(1,0.5)$，得 $\gamma=0.25$、$\beta=0.375$、$\alpha=0.375$，三者非负且和为 $1$，故 $\boldsymbol{q}\in\operatorname{conv}S$。
    
    一般做法：写上“非负且和为一”的系数方程，解出系数后检查非负性即可。

!!! example "例 2（线性矩阵不等式的解集）"
    设 $A_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$B=I_2$。求 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid x_1A_1+x_2A_2\preceq B\}$，并说明它为什么是凸集。

??? note "解答"
    $B-(x_1A_1+x_2A_2)=\begin{pmatrix}1-x_1&-x_2\\-x_2&1\end{pmatrix}$。由命题 3.1 的判据（对角元非负、行列式非负），它半正定当且仅当 $x_1\le1$ 且 $1-x_1\ge x_2^{2}$，即
    
    $$C=\{\boldsymbol{x}\mid x_1+x_2^{2}\le1\}.$$
    
    这是抛物线 $x_1=1-x_2^{2}$ 左侧的区域，边界是弯曲的却仍是凸集。凸性也可由定理 4.1 直接看出：$C$ 是仿射映射 $\boldsymbol{x}\mapsto B-(x_1A_1+x_2A_2)$ 在半正定锥 $\mathbb{S}^2_+$ 下的原像。

!!! example "例 3（分离与支撑的具体构造）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid\|\boldsymbol{x}\|_2\le1\}$，$D=\{(2,0)\}$。构造分离二者的超平面，并求 $C$ 在 $\boldsymbol{x}_0=(0,1)$ 处的支撑超平面。

??? note "解答"
    $\boldsymbol{c}=(1,0)\in C$ 到 $\boldsymbol{d}=(2,0)\in D$ 的距离为 $1=\operatorname{dist}(C,D)$。按定理 6.1 的构造，$\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}=(1,0)$，$b=(\|\boldsymbol{d}\|_2^{2}-\|\boldsymbol{c}\|_2^{2})/2=(4-1)/2=1.5$，故超平面 $x_1=1.5$ 分离二者：$C$ 上 $x_1\le1<1.5$，$D$ 上 $x_1=2>1.5$，实际上是严格分离。
    
    在 $\boldsymbol{x}_0=(0,1)$ 处取 $\boldsymbol{a}=(0,1)$，则对一切 $\boldsymbol{x}\in C$ 有 $x_2\le\|\boldsymbol{x}\|_2\le1=\boldsymbol{a}^{T}\boldsymbol{x}_0$，故 $x_2=1$ 是支撑超平面。一般地，单位球在边界点 $\boldsymbol{x}_0$ 处的支撑超平面正是 $\boldsymbol{x}_0^{T}\boldsymbol{x}=\boldsymbol{x}_0^{T}\boldsymbol{x}_0$。

## 习题

1. 设 $C,D\subseteq\mathbb{R}^n$ 是凸集，用定义直接证明 $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集。
2. 设 $P\in\mathbb{S}^n_{++}$，证明椭球 $E=\{\boldsymbol{x}\mid(\boldsymbol{x}-\boldsymbol{x}_c)^{T}P^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\le1\}$ 是凸集。
3. 证明 $\mathbb{R}^n_+$ 是自对偶锥，并证明二次锥 $K=\{(\boldsymbol{x},t)\mid\|\boldsymbol{x}\|_2\le t\}$ 也是自对偶锥。
4. 设 $C=\{(\xi,\eta)\mid\xi>0,\ \xi\eta\ge1\}$，$D=\{(0,\eta)\mid\eta\in\mathbb{R}\}$，验证 $C,D$ 是不相交的闭凸集却无法被严格分离，说明定理 6.2 中“$D$ 紧”不可去掉。

??? note "习题答案"
    **1.** 设 $\boldsymbol{z}_1=\boldsymbol{x}_1+\boldsymbol{y}_1$、$\boldsymbol{z}_2=\boldsymbol{x}_2+\boldsymbol{y}_2$ 属于 $C+D$，$\theta\in[0,1]$，则 $\theta\boldsymbol{z}_1+(1-\theta)\boldsymbol{z}_2=\big(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\big)+\big(\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\big)$，两个括号分别属于 $C$ 与 $D$，故凸组合仍在 $C+D$ 中。
    
    **2.** 令 $A=P^{1/2}$（正定矩阵存在唯一的正定平方根），则 $P^{-1}=A^{-2}$ 且 $E=\{\boldsymbol{x}\mid\|A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\|_2\le1\}$，即单位球在仿射映射 $f(\boldsymbol{x})=A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)$ 下的原像，由定理 4.1 得凸性。
    
    **3.** $\boldsymbol{y}\in(\mathbb{R}^n_+)^{*}$ 当且仅当 $\boldsymbol{y}^{T}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，取 $\boldsymbol{x}=\boldsymbol{e}_i$ 得 $y_i\ge0$，故 $(\mathbb{R}^n_+)^{*}\subseteq\mathbb{R}^n_+$；反向地，若 $\boldsymbol{y}\ge\boldsymbol{0}$，则 $\boldsymbol{y}^{T}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，故 $\mathbb{R}^n_+\subseteq(\mathbb{R}^n_+)^{*}$。对二次锥：若 $(\boldsymbol{y},s)\in K^{*}$，则对一切 $\|\boldsymbol{x}\|_2\le t$ 有 $\boldsymbol{y}^{T}\boldsymbol{x}+st\ge0$，取 $\boldsymbol{x}=-t\boldsymbol{y}/\|\boldsymbol{y}\|_2$ 得 $s\ge\|\boldsymbol{y}\|_2$；反之由定理 1.1，$\|\boldsymbol{y}\|_2\le s$ 时 $\boldsymbol{y}^{T}\boldsymbol{x}+st\ge-\|\boldsymbol{y}\|_2\|\boldsymbol{x}\|_2+st\ge0$，故 $K=K^{*}$。
    
    **4.** $C$ 是双曲线 $\xi\eta=1$ 右上方区域，凸性可由定理 1.1 得到：对 $\boldsymbol{z}_1,\boldsymbol{z}_2\in C$ 有 $\big(\theta\xi_1+(1-\theta)\xi_2\big)\big(\theta\eta_1+(1-\theta)\eta_2\big)\ge\big(\theta\sqrt{\xi_1\eta_1}+(1-\theta)\sqrt{\xi_2\eta_2}\big)^{2}\ge1$；$D$ 是过原点的直线，两者不相交且 $\operatorname{dist}(C,D)=0$。若 $\boldsymbol{a}^{T}\boldsymbol{z}=b$ 严格分离，则 $\boldsymbol{a}^{T}(0,\eta)=a_2\eta$ 在 $D$ 上取遍整个 $\mathbb{R}$，故必须 $a_2=0$ 且 $b<0$。此时 $C$ 上 $\boldsymbol{a}^{T}\boldsymbol{z}=a_1\xi$：$a_1>0$ 时取大 $\xi$ 即越过 $b$；$a_1=0$ 时得 $0<b$ 与 $b<0$ 矛盾；$a_1<0$ 时 $a_1\xi$ 在 $\xi\to0^{+}$ 时趋于 $0$，要它对一切 $\xi>0$ 都小于 $b$ 须 $b\ge0$，仍矛盾。故严格分离不存在。

## 相关页面

- 先修：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 先修：[预备知识：集合、Peano 公理与可数集](../math/logic/preliminaries.md)
- 后续：[凸函数](./convex-functions.md)（凸集上的一阶与二阶判别、Jensen 不等式）
- 后续：[对偶理论](./duality.md)（广义不等式、Slater 条件与强对偶）
- 相关：[计算几何](../misc/geometry.md)（凸包与凸多边形算法）
- 相关：[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)（核范数与矩阵内积）
- 相关：[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)（半正定锥与特征值判据）
- 本区索引：[最优化](./index.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 2 讲「凸集」，PDF p.1–46。

# 保凸运算与分离超平面

本页回答两个问题：怎样由已知凸集拼出新的凸集，以及怎样用一张平面把凸集切开。前者给出仿射映射与透视变换这两类保凸运算，后者先把实数上的大小关系推广成锥诱导的广义不等式、引入对偶锥，再证明分离超平面定理与支撑超平面定理。

!!! tip "前置与后续"
    前置：凸集、凸组合与凸包的定义见[凸集、凸组合与凸包](convex-sets-basics.md)，半空间、椭球、二次锥与半正定锥见[常见凸集与范数](convex-sets-common.md)。后续：[凸函数](./convex-functions.md)用本页的保凸运算推出 Jensen 不等式，[对偶理论](./duality.md)把本页的广义不等式与对偶锥写成 Lagrange 乘子的比较与 Slater 条件。

## 1. 仿射映射的保凸性

已知一批凸集之后，判定新集合不必回到定义：只要说明它由已知凸集经保凸运算得到。

!!! abstract "定理 1.1（仿射映射的保凸性）"
    设 $f:\mathbb{R}^n\to\mathbb{R}^m$，$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$。

    - 若 $S\subseteq\mathbb{R}^n$ 是凸集，则像 $f(S)=\{f(\boldsymbol{x})\mid\boldsymbol{x}\in S\}$ 是凸集；
    - 若 $C\subseteq\mathbb{R}^m$ 是凸集，则原像 $f^{-1}(C)=\{\boldsymbol{x}\mid f(\boldsymbol{x})\in C\}$ 是凸集。

??? note "证明"
    **要证**：$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 把凸集 $S$ 的像 $f(S)$ 映成凸集，并把凸集 $C$ 的原像 $f^{-1}(C)$ 拉回成凸集。

    **已知**：凸集的定义（[凸集、凸组合与凸包](convex-sets-basics.md)的定义 1.2）；$f$ 保持凸组合——这一步不是自动的，要写出计算：

    $$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=A\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)+\boldsymbol{b}=\theta(A\boldsymbol{x}+\boldsymbol{b})+(1-\theta)(A\boldsymbol{y}+\boldsymbol{b})=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}),$$

    其中关键的一步是 $\theta+(1-\theta)=1$ 让 $\boldsymbol{b}=\theta\boldsymbol{b}+(1-\theta)\boldsymbol{b}$ 并能并入两个括号。

    **第一步（像集：把 $f(S)$ 中的两点拉回 $S$）**：设 $\boldsymbol{u},\boldsymbol{v}\in f(S)$，取 $\boldsymbol{x},\boldsymbol{y}\in S$ 使 $\boldsymbol{u}=f(\boldsymbol{x})$、$\boldsymbol{v}=f(\boldsymbol{y})$。对 $\theta\in[0,1]$，由上面的恒等式

    $$\theta\boldsymbol{u}+(1-\theta)\boldsymbol{v}=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})=f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big).$$

    **第二步（回到 $S$ 的凸性）**：括号里的点落在 $S$ 中，这是唯一用到 $S$ 凸的地方：由定义 1.2，$\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in S$，故第一步算出的点属于 $f(S)$，像集凸。

    **第三步（原像：把 $f^{-1}(C)$ 中的两点送进 $C$）**：设 $\boldsymbol{x},\boldsymbol{y}\in f^{-1}(C)$，即 $f(\boldsymbol{x}),f(\boldsymbol{y})\in C$；由 $C$ 凸与上面的恒等式，$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})\in C$，即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in f^{-1}(C)$，原像凸。

    **结论**：仿射映射的像与原像都保凸；原像形式的论证只用到「$f$ 保持凸组合」与「$C$ 凸」，故它比像形式更好用。$\square$

原像形式比像形式更好用，因为椭球、线性矩阵不等式解集、双曲锥都是“某个仿射映射在半正定锥或二次锥下的原像”：椭球是 $\boldsymbol{x}\mapsto A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)$ 在单位球下的原像；$\{\boldsymbol{x}\mid x_1A_1+\dots+x_mA_m\preceq B\}$ 是 $\boldsymbol{x}\mapsto B-\sum_i x_iA_i$ 在半正定锥下的原像；双曲锥 $\{\boldsymbol{x}\mid\boldsymbol{x}^{T}P\boldsymbol{x}\le(c^{T}\boldsymbol{x})^{2},\ c^{T}\boldsymbol{x}\ge0,\ P\in\mathbb{S}^n_+\}$ 是 $\boldsymbol{x}\mapsto(A\boldsymbol{x},c^{T}\boldsymbol{x})$ 在二次锥下的原像（$A^{T}A=P$）。

## 2. 透视变换与分式线性变换

!!! abstract "定理 2.1（透视变换与分式线性变换）"
    透视变换 $P(\boldsymbol{x},t)=\boldsymbol{x}/t$，$\operatorname{dom}P=\{(\boldsymbol{x},t)\mid t>0\}$，它把凸集映成凸集、把凸集的原像拉回成凸集；更一般地，分式线性函数 $f(\boldsymbol{x})=(A\boldsymbol{x}+\boldsymbol{b})/(c^{T}\boldsymbol{x}+d)$ 在 $\operatorname{dom}f=\{\boldsymbol{x}\mid c^{T}\boldsymbol{x}+d>0\}$ 上同样保凸（像与原像都凸）。

透视变换在证明中的作用，是把齐次坐标下的凸集投影成仿射空间中的凸集：凡能写成 $(\boldsymbol{x},t)$ 的凸集且 $t>0$，其“归一化”$\boldsymbol{x}/t$ 仍是凸的。它与定理 1.1 的差别在于除以的是一个变量而不是常数（透视除以 $t$，分式线性除以 $c^{T}\boldsymbol{x}+d$），所以它比仿射映射多覆盖一类集合，例如下面例题里二次锥的截面。

## 3. 适当锥与广义不等式

实数上的大小由正半轴 $\mathbb{R}_+$ 决定：$x\le y$ 就是 $y-x\in\mathbb{R}_+$。把 $\mathbb{R}_+$ 换成别的锥，就得到能比较向量乃至矩阵的不等式。

!!! abstract "定义 3.1（适当锥）"
    凸锥 $K\subseteq\mathbb{R}^n$ 若还满足

    - $K$ 是闭集；
    - $K$ 是实心的：$\operatorname{int}K\ne\varnothing$；
    - $K$ 是尖的：若 $\boldsymbol{x}\in K$ 且 $-\boldsymbol{x}\in K$，则 $\boldsymbol{x}=\boldsymbol{0}$，

    则称为**适当锥**（proper cone）。非负卦限 $\mathbb{R}^n_+$、半正定锥 $\mathbb{S}^n_+$、$[0,1]$ 上非负多项式构成的锥都是适当锥。

!!! abstract "定义 3.2（广义不等式）"
    设 $K$ 是适当锥。定义**广义不等式**（generalized inequality）$\boldsymbol{x}\preceq_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K$，及其严格形式 $\boldsymbol{x}\prec_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in\operatorname{int}K$。取 $K=\mathbb{R}^n_+$ 得分量不等式，取 $K=\mathbb{S}^n_+$ 得矩阵不等式 $Y-X\succeq0$。

与 $\le$ 不同，$\preceq_K$ 只是**偏序**：两个元素可以不可比较，例如 $(1,-1)$ 与 $(-1,1)$ 在 $\mathbb{R}^2_+$ 下互不占优。

!!! abstract "定理 3.1（广义不等式的基本性质）"
    设 $K$ 是适当锥，则 $\preceq_K$ 满足自反性、反对称性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 且 $\boldsymbol{y}\preceq_K\boldsymbol{x}$ 时 $\boldsymbol{x}=\boldsymbol{y}$）、传递性、可加性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\boldsymbol{u}\preceq_K\boldsymbol{v}$ 时 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$）与非负缩放性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\alpha\ge0$ 时 $\alpha\boldsymbol{x}\preceq_K\alpha\boldsymbol{y}$）。

??? note "证明"
    **要证**：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 与 $\boldsymbol{y}\preceq_K\boldsymbol{z}$ 蕴含 $\boldsymbol{x}\preceq_K\boldsymbol{z}$；$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\boldsymbol{u}\preceq_K\boldsymbol{v}$ 蕴含 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$；$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 与 $\boldsymbol{y}\preceq_K\boldsymbol{x}$ 同时成立时 $\boldsymbol{x}=\boldsymbol{y}$。

    **已知**：定义 3.2：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 当且仅当 $\boldsymbol{y}-\boldsymbol{x}\in K$；定义 3.1：适当锥 $K$ 是凸锥（对加法与非负数乘封闭，见[凸集、凸组合与凸包](convex-sets-basics.md)的定义 4.2）且是尖的（$\boldsymbol{h}\in K$ 与 $-\boldsymbol{h}\in K$ 同时成立蕴含 $\boldsymbol{h}=\boldsymbol{0}$）。

    **第一步（把三个关系式统一翻译成「差落在 $K$ 中」）**：$\preceq_K$ 只用差向量定义，所以三条性质都应化归为 $K$ 的封闭性，而不是回到坐标逐个验证。按定义 3.2，三个前提依次读作 $\boldsymbol{y}-\boldsymbol{x}\in K$、$\boldsymbol{z}-\boldsymbol{y}\in K$，$\boldsymbol{y}-\boldsymbol{x}\in K$、$\boldsymbol{v}-\boldsymbol{u}\in K$，以及 $\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}$ 满足 $\boldsymbol{h}\in K$、$-\boldsymbol{h}=\boldsymbol{x}-\boldsymbol{y}\in K$。

    **第二步（传递性与可加性：只用加法封闭）**：这两条都是把 $K$ 中的两个向量相加，只需 $K$ 是凸锥。传递性：$\boldsymbol{z}-\boldsymbol{x}=(\boldsymbol{z}-\boldsymbol{y})+(\boldsymbol{y}-\boldsymbol{x})\in K$，故 $\boldsymbol{x}\preceq_K\boldsymbol{z}$。可加性：$(\boldsymbol{y}+\boldsymbol{v})-(\boldsymbol{x}+\boldsymbol{u})=(\boldsymbol{y}-\boldsymbol{x})+(\boldsymbol{v}-\boldsymbol{u})\in K$，故 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$。

    **第三步（反对称性：必须用尖性）**：前两条与「偏序」无关，反对称性才需要 $K$ 不含过原点的直线。$\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}$ 同时满足 $\boldsymbol{h}\in K$ 与 $-\boldsymbol{h}\in K$，由 $K$ 的尖性（定义 3.1）得 $\boldsymbol{h}=\boldsymbol{0}$，即 $\boldsymbol{x}=\boldsymbol{y}$。

    **结论**：$\preceq_K$ 满足传递性、可加性与反对称性；补上自反性（$\boldsymbol{x}-\boldsymbol{x}=\boldsymbol{0}\in K$）与非负缩放性（$K$ 对非负数乘封闭），即知 $\preceq_K$ 是由锥诱导的偏序。$\square$

## 4. 对偶锥与二次对偶

!!! abstract "定义 4.1（对偶锥与自对偶锥）"
    设 $K\subseteq\mathbb{R}^n$ 是锥，则 $K^{*}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0,\ \forall\boldsymbol{x}\in K\}$ 称为 $K$ 的**对偶锥**（dual cone）；若 $K^{*}=K$，则称 $K$ 为**自对偶锥**（self-dual cone）。$K^{*}$ 由所有与 $K$ 中向量成锐角或直角的向量组成。$\mathbb{R}^n_+$、$\mathbb{S}^n_+$ 与二次锥都是自对偶的（$\mathbb{R}^n_+$ 与二次锥见习题 1）。

!!! abstract "定理 4.1（对偶锥的性质）"
    设 $K\subseteq\mathbb{R}^n$ 是任意集合（不要求是锥），$K^{*}$ 是它的对偶锥，则

    - 无论 $K$ 是否为锥，$K^{*}$ 总是闭凸锥；
    - 若 $K$ 是锥且 $\operatorname{int}K\ne\varnothing$，则 $K^{*}$ 是尖的；
    - 若 $K$ 是适当锥，则 $K^{*}$ 也是适当锥，故 $K^{*}$ 同样能诱导广义不等式；
    - （二次对偶）$K^{**}$ 是 $K$ 的凸包的闭包，特别地当 $K$ 凸且闭时 $K^{**}=K$。

??? note "证明"
    **要证**：$K^{*}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0,\ \forall\boldsymbol{x}\in K\}$ 对非负数乘封闭、对加法与凸组合封闭，并且是闭集。

    **已知**：对偶锥的定义 4.1；内积对第二个变量线性，$\langle\boldsymbol{x},t\boldsymbol{y}\rangle=t\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 与 $\langle\boldsymbol{x},\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\rangle=\theta\langle\boldsymbol{x},\boldsymbol{y}_1\rangle+(1-\theta)\langle\boldsymbol{x},\boldsymbol{y}_2\rangle$；$H_{\boldsymbol{x}}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0\}$ 是闭半空间（它是连续映射 $\boldsymbol{y}\mapsto\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 把闭集 $[0,\infty)$ 拉回的原像）；闭集的任意交仍闭（凸性的交则由[凸集、凸组合与凸包](convex-sets-basics.md)的定理 2.1 给出）。

    **第一步（锥性）**：设 $\boldsymbol{y}\in K^{*}$、$t\ge0$。要证 $t\boldsymbol{y}\in K^{*}$，就要对一切 $\boldsymbol{x}\in K$ 验证内积非负，而这只用线性性与 $t\ge0$：

    $$\langle\boldsymbol{x},t\boldsymbol{y}\rangle=t\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0.$$

    这里必须 $t\ge0$：$t<0$ 时不等号翻转，$t\boldsymbol{y}$ 会落到 $K^{*}$ 之外——这正是「锥」而非「线性空间」的含义。

    **第二步（凸性）**：设 $\boldsymbol{y}_1,\boldsymbol{y}_2\in K^{*}$、$\theta\in[0,1]$，则对每个 $\boldsymbol{x}\in K$ 有 $\langle\boldsymbol{x},\boldsymbol{y}_i\rangle\ge0$，于是 $\langle\boldsymbol{x},\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\rangle=\theta\langle\boldsymbol{x},\boldsymbol{y}_1\rangle+(1-\theta)\langle\boldsymbol{x},\boldsymbol{y}_2\rangle\ge0$，即 $\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\in K^{*}$。

    **第三步（闭性）**：把 $K^{*}$ 写成闭集之交。一方面每个满足 $\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0$（$\forall\boldsymbol{x}\in K$）的 $\boldsymbol{y}$ 都落在每个 $H_{\boldsymbol{x}}$ 中，故 $K^{*}\subseteq\bigcap_{\boldsymbol{x}\in K}H_{\boldsymbol{x}}$；另一方面落在每个 $H_{\boldsymbol{x}}$ 中就是同一个条件的重述，故反向包含也成立。每个 $H_{\boldsymbol{x}}$ 闭，故交集闭。

    **结论**：$K^{*}$ 对非负数乘、加法与凸组合封闭且为闭集，即它总是闭凸锥——即使 $K$ 只是任意集合而非锥；定理 4.1 的其余三条（尖性、适当性、二次对偶）另作论证。$\square$

用对偶锥也能诱导广义不等式，记 $\boldsymbol{x}\preceq_{K^{*}}\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K^{*}$。它把偏序问题化成全序问题：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 当且仅当对一切 $\boldsymbol{\lambda}\succeq_{K^{*}}\boldsymbol{0}$ 都有 $\boldsymbol{\lambda}^{T}\boldsymbol{x}\le\boldsymbol{\lambda}^{T}\boldsymbol{y}$，右端是普通的实数比较，正是分离超平面的代数形式（习题 3）。

## 5. 分离超平面与支撑超平面

凸性最有力的几何结论是可以用超平面把凸集切开。在分类问题里，若两类样本的取值范围都是凸集，则总存在线性判决面把二者分开；只要有一类不是凸的，线性判决就不够用。

!!! abstract "定理 5.1（分离超平面定理）"
    设 $C,D\subseteq\mathbb{R}^n$ 是**非空**的不相交凸集，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使得

    $$\boldsymbol{a}^{T}\boldsymbol{x}\le b\ (\forall\boldsymbol{x}\in C),\qquad \boldsymbol{a}^{T}\boldsymbol{x}\ge b\ (\forall\boldsymbol{x}\in D),$$

    即超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=b\}$ 分离了 $C$ 与 $D$。

??? note "证明"
    **要证**：若存在 $\boldsymbol{c}\in C$、$\boldsymbol{d}\in D$ 使 $\|\boldsymbol{c}-\boldsymbol{d}\|_2=\operatorname{dist}(C,D)>0$，则取 $\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}$、$b=(\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2)/2$，有 $\boldsymbol{a}^{T}\boldsymbol{x}\le b$（$\boldsymbol{x}\in C$）与 $\boldsymbol{a}^{T}\boldsymbol{x}\ge b$（$\boldsymbol{x}\in D$）。

    **已知**：$C,D$ 是凸集（[凸集、凸组合与凸包](convex-sets-basics.md)的定义 1.2）；$\operatorname{dist}(C,D)=\inf\{\|\boldsymbol{x}-\boldsymbol{y}\|_2\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 且 $\boldsymbol{c},\boldsymbol{d}$ 使该下确界可达、其值 $>0$，故 $\boldsymbol{c}\neq\boldsymbol{d}$；$C\cap D=\varnothing$。

    **第一步（把分离改写成一个函数的符号问题）**：记 $f(\boldsymbol{u})=\boldsymbol{a}^{T}\boldsymbol{u}-b$，则分离等价于 $f\ge0$ 在 $D$ 上、$f\le0$ 在 $C$ 上。先把 $f$ 改写成以中点 $(\boldsymbol{c}+\boldsymbol{d})/2$ 为基准的形式，这一步只是加减同一个常数：

    $$f(\boldsymbol{u})=(\boldsymbol{d}-\boldsymbol{c})^{T}\boldsymbol{u}-\frac{\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2}{2}=(\boldsymbol{d}-\boldsymbol{c})^{T}\Big(\boldsymbol{u}-\frac{\boldsymbol{d}+\boldsymbol{c}}{2}\Big),$$

    其中用到 $(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{d}+\boldsymbol{c})=\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2$；再把 $\boldsymbol{u}-\frac{\boldsymbol{d}+\boldsymbol{c}}{2}=(\boldsymbol{u}-\boldsymbol{d})+\frac{\boldsymbol{d}-\boldsymbol{c}}{2}$ 代入，得

    $$f(\boldsymbol{u})=(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})+\frac{\|\boldsymbol{d}-\boldsymbol{c}\|_2^2}{2}.$$

    **第二步（$D$ 上 $f\ge0$）**：第一项度量 $\boldsymbol{u}$ 相对 $\boldsymbol{d}$ 朝哪个方向偏离，若它为负，$\boldsymbol{u}$ 就比 $\boldsymbol{d}$ 更靠近 $\boldsymbol{c}$，与 $\boldsymbol{d}$ 是最近点矛盾。反设存在 $\boldsymbol{u}\in D$ 使 $f(\boldsymbol{u})<0$，即 $(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})<0$。令 $\boldsymbol{z}(t)=\boldsymbol{d}+t(\boldsymbol{u}-\boldsymbol{d})$（$t\in[0,1]$），由 $D$ 凸知 $\boldsymbol{z}(t)\in D$；对到 $\boldsymbol{c}$ 的距离平方在 $t=0$ 处求导（链式法则，且 $\boldsymbol{z}(0)=\boldsymbol{d}$）：

    $$\left.\frac{\mathrm{d}}{\mathrm{d}t}\|\boldsymbol{z}(t)-\boldsymbol{c}\|_2^2\right|_{t=0}=2(\boldsymbol{d}-\boldsymbol{c})^{T}(\boldsymbol{u}-\boldsymbol{d})<0,$$

    故存在充分小的 $t_1\in(0,1]$ 使 $\|\boldsymbol{z}(t_1)-\boldsymbol{c}\|_2<\|\boldsymbol{d}-\boldsymbol{c}\|_2=\operatorname{dist}(C,D)$；而 $\boldsymbol{c}\in C$、$\boldsymbol{z}(t_1)\in D$，这一对点的距离小于下确界，与下确界的定义矛盾。故 $f\ge0$ 在 $D$ 上成立。

    **第三步（$C$ 上 $f\le0$）**：这里要把交换角色后的结果写出来，而不能只说「对称可得」。交换 $C$ 与 $D$ 后，第一步到第二步给出：以 $\boldsymbol{a}'=\boldsymbol{c}-\boldsymbol{d}=-\boldsymbol{a}$、$b'=(\|\boldsymbol{c}\|_2^2-\|\boldsymbol{d}\|_2^2)/2=-b$ 构造的 $f'(\boldsymbol{u})=\boldsymbol{a}'^{T}\boldsymbol{u}-b'=-f(\boldsymbol{u})$ 在新的 $D$（即原来的 $C$）上 $\ge0$；于是 $-f\ge0$ 在 $C$ 上，即 $f\le0$ 在 $C$ 上。

    **结论**：超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=b\}$ 分离 $C$ 与 $D$，这是定理 5.1 在「距离可达、$\operatorname{dist}(C,D)>0$」这一情形下的完整论证；$\operatorname{dist}(C,D)=0$ 时最近点对 $\boldsymbol{c},\boldsymbol{d}$ 不存在、本论证失效，$C$ 闭且 $D$ 紧的情形由定理 5.2 另行处理。$\square$

!!! abstract "定理 5.2（严格分离定理）"
    若 $C,D$ 是不相交的凸集，且 $C$ 闭、$D$ 紧，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使 $\boldsymbol{a}^{T}\boldsymbol{x}<b$（$\forall\boldsymbol{x}\in C$）且 $\boldsymbol{a}^{T}\boldsymbol{x}>b$（$\forall\boldsymbol{x}\in D$），即该超平面严格分离二者。

定理 5.1 只保证软分离，等号可能被取到，凸集可以贴在超平面上；定理 5.2 借用紧性把等号排除。紧性条件不可省，习题 2 给出两个闭凸集无法严格分离的例子。

!!! abstract "定义 5.1（支撑超平面）"
    设 $C\subseteq\mathbb{R}^n$，$\boldsymbol{x}_0\in\partial C$（边界点）。若非零向量 $\boldsymbol{a}$ 满足 $\boldsymbol{a}^{T}\boldsymbol{x}\le\boldsymbol{a}^{T}\boldsymbol{x}_0$ 对一切 $\boldsymbol{x}\in C$ 成立，则称超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{T}\boldsymbol{x}=\boldsymbol{a}^{T}\boldsymbol{x}_0\}$ 为 $C$ 在 $\boldsymbol{x}_0$ 处的**支撑超平面**（supporting hyperplane）。

!!! abstract "定理 5.3（支撑超平面定理）"
    若 $C$ 是凸集，则 $C$ 的每个边界点处都存在支撑超平面。

几何图像是把凸集“放”在一张桌面上：桌面是支撑超平面，接触点是 $\boldsymbol{x}_0$，整个凸集都位于桌面一侧并在 $\boldsymbol{x}_0$ 处与桌面相切。一般集合做不到这一点，这正是凸集的特权，也是凸分析中切平面概念的来源。

## 例题

!!! example "例 1（分离与支撑的具体构造）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid\|\boldsymbol{x}\|_2\le1\}$，$D=\{(2,0)\}$。构造分离二者的超平面，并求 $C$ 在 $\boldsymbol{x}_0=(0,1)$ 处的支撑超平面。

??? note "解答"
    $\boldsymbol{c}=(1,0)\in C$ 到 $\boldsymbol{d}=(2,0)\in D$ 的距离为 $1=\operatorname{dist}(C,D)$。按定理 5.1 的构造，$\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}=(1,0)$，$b=(\|\boldsymbol{d}\|_2^{2}-\|\boldsymbol{c}\|_2^{2})/2=(4-1)/2=1.5$，故超平面 $x_1=1.5$ 分离二者：$C$ 上 $x_1\le1<1.5$，$D$ 上 $x_1=2>1.5$，实际上是严格分离。

    在 $\boldsymbol{x}_0=(0,1)$ 处取 $\boldsymbol{a}=(0,1)$，则对一切 $\boldsymbol{x}\in C$ 有 $x_2\le\|\boldsymbol{x}\|_2\le1=\boldsymbol{a}^{T}\boldsymbol{x}_0$，故 $x_2=1$ 是支撑超平面。一般地，单位球在边界点 $\boldsymbol{x}_0\neq\boldsymbol{0}$ 处的支撑超平面正是 $\boldsymbol{x}_0^{T}\boldsymbol{x}=\boldsymbol{x}_0^{T}\boldsymbol{x}_0$。

!!! example "例 2（透视变换的用武之地）"
    设 $K=\{(\boldsymbol{x},t)\in\mathbb{R}^3\mid\|\boldsymbol{x}\|_2\le t\}$ 是二次锥，求它在透视变换 $P(\boldsymbol{x},t)=\boldsymbol{x}/t$ 下的像。

??? note "解答"
    定义域是 $\{t>0\}$，故只需对 $t>0$ 计算。把 $\|\boldsymbol{x}\|_2\le t$ 两边除以 $t>0$ 得 $\|\boldsymbol{x}/t\|_2\le1$，故像集含于闭单位球；反向地，对任意满足 $\|\boldsymbol{u}\|_2\le1$ 的 $\boldsymbol{u}$ 取 $(\boldsymbol{u},1)\in K$，得 $P(\boldsymbol{u},1)=\boldsymbol{u}$，故像集恰为闭单位球。由定理 2.1，透视变换保凸，这与单位球凸一致；反过来，任何只含 $t>0$ 的齐次凸集都可以这样“归一化”。

## 习题

1. 证明 $\mathbb{R}^n_+$ 是自对偶锥，并证明二次锥 $K=\{(\boldsymbol{x},t)\mid\|\boldsymbol{x}\|_2\le t\}$ 也是自对偶锥。
2. 设 $C=\{(\xi,\eta)\mid\xi>0,\ \xi\eta\ge1\}$，$D=\{(0,\eta)\mid\eta\in\mathbb{R}\}$，验证 $C,D$ 是不相交的闭凸集却无法被严格分离，说明定理 5.2 中“$D$ 紧”不可去掉。
3. 设 $K$ 是适当锥。证明：若 $\boldsymbol{x}\preceq_K\boldsymbol{y}$，则对一切 $\boldsymbol{\lambda}\succeq_{K^{*}}\boldsymbol{0}$ 都有 $\boldsymbol{\lambda}^{T}\boldsymbol{x}\le\boldsymbol{\lambda}^{T}\boldsymbol{y}$；反之，若对所有这样的 $\boldsymbol{\lambda}$ 该式成立，则 $\boldsymbol{x}\preceq_K\boldsymbol{y}$。

??? note "习题答案"
    **1.** $\boldsymbol{y}\in(\mathbb{R}^n_+)^{*}$ 当且仅当 $\boldsymbol{y}^{T}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，取 $\boldsymbol{x}=\boldsymbol{e}_i$ 得 $y_i\ge0$，故 $(\mathbb{R}^n_+)^{*}\subseteq\mathbb{R}^n_+$；反向地，若 $\boldsymbol{y}\ge\boldsymbol{0}$，则 $\boldsymbol{y}^{T}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，故 $\mathbb{R}^n_+\subseteq(\mathbb{R}^n_+)^{*}$。对二次锥：若 $(\boldsymbol{y},s)\in K^{*}$，则对一切 $\|\boldsymbol{x}\|_2\le t$ 有 $\boldsymbol{y}^{T}\boldsymbol{x}+st\ge0$，取 $t=1$、$\boldsymbol{x}=-\boldsymbol{y}/\|\boldsymbol{y}\|_2$ 得 $s\ge\|\boldsymbol{y}\|_2$（$\boldsymbol{y}=\boldsymbol{0}$ 时取 $t=1$、$\boldsymbol{x}=\boldsymbol{0}$ 得 $s\ge0=\|\boldsymbol{y}\|_2$）；反之由[常见凸集与范数](convex-sets-common.md)的定理 1.1，$\|\boldsymbol{y}\|_2\le s$ 时 $\boldsymbol{y}^{T}\boldsymbol{x}+st\ge-\|\boldsymbol{y}\|_2\|\boldsymbol{x}\|_2+st\ge0$，故 $K=K^{*}$。

    **2.** $C$ 是双曲线 $\xi\eta=1$ 右上方区域，凸性可由 Cauchy–Schwarz 得到：对 $\boldsymbol{z}_1,\boldsymbol{z}_2\in C$ 有 $\big(\theta\xi_1+(1-\theta)\xi_2\big)\big(\theta\eta_1+(1-\theta)\eta_2\big)\ge\big(\theta\sqrt{\xi_1\eta_1}+(1-\theta)\sqrt{\xi_2\eta_2}\big)^{2}\ge1$，故凸组合仍在 $C$ 中（$\theta\xi_1+(1-\theta)\xi_2>0$，它是两个正数的凸组合）；$D$ 是过原点的直线，两者不相交且 $\operatorname{dist}(C,D)=0$。若 $\boldsymbol{a}^{T}\boldsymbol{z}=b$ 严格分离，则 $\boldsymbol{a}^{T}(0,\eta)=a_2\eta$ 在 $D$ 上取遍整个 $\mathbb{R}$，故必须 $a_2=0$ 且 $b<0$。此时 $C$ 上 $\boldsymbol{a}^{T}\boldsymbol{z}=a_1\xi$：$a_1>0$ 时取足够大的 $\xi$ 就有 $a_1\xi>b$；$a_1=0$ 时得 $0<b$ 与 $b<0$ 矛盾；$a_1<0$ 时 $a_1\xi$ 在 $\xi\to0^{+}$ 时趋于 $0$，要它对一切 $\xi>0$ 都小于 $b$ 须 $b\ge0$，仍矛盾。故严格分离不存在。

    **3.** 若 $\boldsymbol{x}\preceq_K\boldsymbol{y}$，则 $\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}\in K$，而 $\boldsymbol{\lambda}\in K^{*}$ 的定义就是 $\boldsymbol{\lambda}^{T}\boldsymbol{h}\ge0$ 对一切 $\boldsymbol{h}\in K$ 成立，故 $\boldsymbol{\lambda}^{T}\boldsymbol{x}\le\boldsymbol{\lambda}^{T}\boldsymbol{y}$。反向用定理 4.1 的二次对偶：$K$ 是适当锥，故凸且闭，$K^{**}=K$。若 $\boldsymbol{y}-\boldsymbol{x}\notin K$，即 $\boldsymbol{y}-\boldsymbol{x}\notin K^{**}$，则存在 $\boldsymbol{\lambda}\in K^{*}$ 使 $\boldsymbol{\lambda}^{T}(\boldsymbol{y}-\boldsymbol{x})<0$，即 $\boldsymbol{\lambda}^{T}\boldsymbol{x}>\boldsymbol{\lambda}^{T}\boldsymbol{y}$，与假设矛盾；故 $\boldsymbol{y}-\boldsymbol{x}\in K$，即 $\boldsymbol{x}\preceq_K\boldsymbol{y}$。

## 相关页面

- 前置：[凸集、凸组合与凸包](convex-sets-basics.md)（仿射集与凸集的定义、凸包、交与和的封闭性）
- 前置：[常见凸集与范数](convex-sets-common.md)（范数与 Cauchy 不等式、半空间与多面体、椭球、二次锥、半正定锥）
- 前置：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[凸函数](./convex-functions.md)（凸集上的一阶与二阶判别、Jensen 不等式）
- 后续：[对偶理论](./duality.md)（广义不等式、Lagrange 乘子、Slater 条件与强对偶）
- 本区索引：[最优化](./index.md)

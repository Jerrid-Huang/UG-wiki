# 保凸运算与分离超平面

本页回答两个问题：怎样由已知凸集拼出新的凸集，以及怎样用一张平面把凸集切开。前者归结为仿射映射与透视变换的保凸性，后者先把实数上的大小关系推广成锥诱导的广义不等式并引入对偶锥，再给出分离超平面定理与支撑超平面定理；这些结论在[凸函数](convex-functions.md)与[对偶理论](duality.md)中反复使用。

!!! tip "前置与后续"
    前置：凸集、凸组合与凸包见[凸集、凸组合与凸包](convex-sets-basics.md)，半空间、椭球、二次锥与半正定锥见[常见凸集与范数](convex-sets-common.md)。
    后续：[凸函数](convex-functions.md)用本页的保凸运算推出 Jensen 不等式，[对偶理论](duality.md)把本页的广义不等式与对偶锥接到 Lagrange 乘子与 Slater 条件。

## 1. 仿射映射的保凸性

已知一批凸集之后，判定新集合不必回到定义：只要说明它由已知凸集经保凸运算得到。

!!! abstract "定理 1.1（仿射映射的保凸性）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$，$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$。若 $S\subseteq\mathbb{R}^n$ 是凸集，则像 $f(S)=\{f(\boldsymbol{x})\mid\boldsymbol{x}\in S\}$ 是凸集；若 $C\subseteq\mathbb{R}^m$ 是凸集，则原像 $f^{-1}(C)=\{\boldsymbol{x}\mid f(\boldsymbol{x})\in C\}$ 是凸集。

??? note "证明"
    **要证**：$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 把凸集 $S$ 的像 $f(S)$ 映成凸集，并把凸集 $C$ 的原像 $f^{-1}(C)$ 拉回成凸集。

    **已知**：凸集的定义（[凸集、凸组合与凸包](convex-sets-basics.md)的定义 1.2）；对 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$ 与 $\theta\in[0,1]$，由 $\theta+(1-\theta)=1$ 有

    $$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=\theta(A\boldsymbol{x}+\boldsymbol{b})+(1-\theta)(A\boldsymbol{y}+\boldsymbol{b})=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}).$$

    **第一步（像集）**：设 $\boldsymbol{u},\boldsymbol{v}\in f(S)$，取 $\boldsymbol{x},\boldsymbol{y}\in S$ 使 $\boldsymbol{u}=f(\boldsymbol{x})$、$\boldsymbol{v}=f(\boldsymbol{y})$。由上式，$\theta\boldsymbol{u}+(1-\theta)\boldsymbol{v}=f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)$；由 $S$ 凸，括号内的点属于 $S$，故该凸组合属于 $f(S)$。

    **第二步（原像）**：设 $\boldsymbol{x},\boldsymbol{y}\in f^{-1}(C)$，即 $f(\boldsymbol{x}),f(\boldsymbol{y})\in C$；由 $C$ 凸与上式，$f\big(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\big)=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})\in C$，即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in f^{-1}(C)$。

    **结论**：仿射映射的像与原像都保凸。$\square$

原像形式更常用：椭球是单位球在仿射映射下的原像，线性矩阵不等式的解集也是某个仿射映射在半正定锥下的原像。

## 2. 透视变换与分式线性变换

仿射映射只除以常数；透视变换还允许除以一个变量，因而能描述齐次坐标下的凸性。

!!! abstract "定理 2.1（透视变换与分式线性变换）"
    设 $P(\boldsymbol{x},t)=\boldsymbol{x}/t$，$\operatorname{dom}P=\{(\boldsymbol{x},t)\in\mathbb{R}^m\times\mathbb{R}\mid t>0\}$。若 $S\subseteq\operatorname{dom}P$ 是凸集，则 $P(S)$ 是凸集；若 $C\subseteq\mathbb{R}^m$ 是凸集，则 $P^{-1}(C)$ 是凸集。更一般地，分式线性函数

    $$f(\boldsymbol{x})=\frac{A\boldsymbol{x}+\boldsymbol{b}}{c^{\top}\boldsymbol{x}+d},\qquad A\in\mathbb{R}^{m\times n},\ \boldsymbol{b}\in\mathbb{R}^m,\ c\in\mathbb{R}^n,\ d\in\mathbb{R},$$

    在 $\operatorname{dom}f=\{\boldsymbol{x}\mid c^{\top}\boldsymbol{x}+d>0\}$ 上保凸：定义域内凸集的像与原像都凸。

??? note "证明"
    **要证**：透视变换把定义域内的凸集映成凸集、把凸集拉回成凸集；分式线性函数在 $\{c^{\top}\boldsymbol{x}+d>0\}$ 上保凸。

    **已知**：定理 1.1；对 $t,s>0$、$\theta\in[0,1]$，令 $\alpha=\frac{\theta t}{\theta t+(1-\theta)s}\in[0,1]$，通分得

    $$\frac{\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}}{\theta t+(1-\theta)s}=\alpha\frac{\boldsymbol{x}}{t}+(1-\alpha)\frac{\boldsymbol{y}}{s}.$$

    **第一步（透视的像）**：设 $(\boldsymbol{x},t),(\boldsymbol{y},s)\in S$，则 $t,s>0$；由 $S$ 凸，$(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y},\theta t+(1-\theta)s)\in S\subseteq\operatorname{dom}P$。由上式，该点的像等于 $P(\boldsymbol{x},t)$ 与 $P(\boldsymbol{y},s)$ 的凸组合，故 $P(S)$ 凸。

    **第二步（透视的原像）**：设 $(\boldsymbol{x},t),(\boldsymbol{y},s)\in P^{-1}(C)$，即 $\boldsymbol{x}/t,\boldsymbol{y}/s\in C$；同一恒等式给出 $P(\boldsymbol{x},t)$ 与 $P(\boldsymbol{y},s)$ 的凸组合落在 $C$ 中，故 $\theta(\boldsymbol{x},t)+(1-\theta)(\boldsymbol{y},s)\in P^{-1}(C)$，原像凸。

    **结论**：透视保凸。若 $g(\boldsymbol{x})=(A\boldsymbol{x}+\boldsymbol{b},c^{\top}\boldsymbol{x}+d)$，则 $g$ 仿射、$\operatorname{dom}f=g^{-1}(\operatorname{dom}P)$ 且 $f=P\circ g$；于是 $f(S)=P(g(S))$、$f^{-1}(C)=g^{-1}(P^{-1}(C))$，由定理 1.1 与透视的像、原像保凸得证。$\square$

透视变换把齐次坐标下 $t>0$ 的凸集“归一化”成仿射空间中的凸集；它比仿射映射多覆盖二次锥的截面（例 2）。

## 3. 适当锥与广义不等式

实数上的大小由正半轴 $\mathbb{R}_+$ 决定：$x\le y$ 就是 $y-x\in\mathbb{R}_+$。把 $\mathbb{R}_+$ 换成别的锥，就得到能比较向量乃至矩阵的不等式。

!!! abstract "定义 3.1（适当锥）"
    凸锥 $K\subseteq\mathbb{R}^n$ 若还满足 $K$ 是闭集、$\operatorname{int}K\ne\varnothing$（实心）与尖性（$\boldsymbol{x}\in K$ 且 $-\boldsymbol{x}\in K$ 蕴含 $\boldsymbol{x}=\boldsymbol{0}$），则称为**适当锥**（proper cone）。非负卦限 $\mathbb{R}^n_+$、半正定锥 $\mathbb{S}^n_+$（[常见凸集与范数](convex-sets-common.md)的定义 5.1）与 $[0,1]$ 上非负多项式构成的锥都是适当锥。

!!! abstract "定义 3.2（广义不等式）"
    设 $K$ 是适当锥。定义**广义不等式**（generalized inequality）$\boldsymbol{x}\preceq_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K$，及其严格形式 $\boldsymbol{x}\prec_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in\operatorname{int}K$。取 $K=\mathbb{R}^n_+$ 得分量不等式，取 $K=\mathbb{S}^n_+$ 得矩阵不等式 $Y-X\succeq0$。

与 $\le$ 不同，$\preceq_K$ 只是**偏序**：两个元素可以不可比较，例如 $(1,-1)$ 与 $(-1,1)$ 在 $\mathbb{R}^2_+$ 下互不占优。

!!! abstract "定理 3.1（广义不等式的基本性质）"
    设 $K$ 是适当锥，则 $\preceq_K$ 满足自反性、反对称性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 且 $\boldsymbol{y}\preceq_K\boldsymbol{x}$ 时 $\boldsymbol{x}=\boldsymbol{y}$）、传递性、可加性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\boldsymbol{u}\preceq_K\boldsymbol{v}$ 时 $\boldsymbol{x}+\boldsymbol{u}\preceq_K\boldsymbol{y}+\boldsymbol{v}$）与非负缩放性（$\boldsymbol{x}\preceq_K\boldsymbol{y}$、$\alpha\ge0$ 时 $\alpha\boldsymbol{x}\preceq_K\alpha\boldsymbol{y}$）。

??? note "证明"
    **要证**：$\preceq_K$ 满足自反性、反对称性、传递性、可加性与非负缩放性。

    **已知**：定义 3.2；适当锥 $K$ 是闭、实心、尖的凸锥（定义 3.1）；由锥的定义（[凸集、凸组合与凸包](convex-sets-basics.md)的定义 4.2）与凸性，$K$ 对非负数乘封闭且对加法封闭：$\boldsymbol{u},\boldsymbol{v}\in K$ 时 $\frac12(\boldsymbol{u}+\boldsymbol{v})\in K$，再乘以 $2$ 得 $\boldsymbol{u}+\boldsymbol{v}\in K$。

    **第一步（自反性与非负缩放性）**：锥含 $\boldsymbol{0}$，故 $\boldsymbol{x}-\boldsymbol{x}=\boldsymbol{0}\in K$；若 $\boldsymbol{y}-\boldsymbol{x}\in K$、$\alpha\ge0$，则由 $\alpha(\boldsymbol{y}-\boldsymbol{x})=\alpha\boldsymbol{y}-\alpha\boldsymbol{x}\in K$ 得 $\alpha\boldsymbol{x}\preceq_K\alpha\boldsymbol{y}$。

    **第二步（传递性与可加性）**：若 $\boldsymbol{y}-\boldsymbol{x}\in K$、$\boldsymbol{z}-\boldsymbol{y}\in K$，则 $\boldsymbol{z}-\boldsymbol{x}=(\boldsymbol{z}-\boldsymbol{y})+(\boldsymbol{y}-\boldsymbol{x})\in K$；若另有 $\boldsymbol{v}-\boldsymbol{u}\in K$，则 $(\boldsymbol{y}+\boldsymbol{v})-(\boldsymbol{x}+\boldsymbol{u})=(\boldsymbol{y}-\boldsymbol{x})+(\boldsymbol{v}-\boldsymbol{u})\in K$。

    **第三步（反对称性）**：若 $\boldsymbol{x}\preceq_K\boldsymbol{y}$ 且 $\boldsymbol{y}\preceq_K\boldsymbol{x}$，则 $\boldsymbol{h}=\boldsymbol{y}-\boldsymbol{x}$ 与 $-\boldsymbol{h}$ 都在 $K$ 中；由 $K$ 的尖性得 $\boldsymbol{h}=\boldsymbol{0}$，即 $\boldsymbol{x}=\boldsymbol{y}$。

    **结论**：五条性质都只依赖 $K$ 是尖的凸锥，故 $\preceq_K$ 是由锥诱导的偏序。$\square$

## 4. 对偶锥与自对偶锥

对偶锥用内积记录一个锥的全部“锐角方向”，从而把 $K$-比较翻译成实数比较。

!!! abstract "定义 4.1（对偶锥与自对偶锥）"
    设 $K\subseteq\mathbb{R}^n$ 是锥，则 $K^{*}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0,\ \forall\boldsymbol{x}\in K\}$ 称为 $K$ 的**对偶锥**（dual cone）；若 $K^{*}=K$，则称 $K$ 为**自对偶锥**（self-dual cone）。$\mathbb{R}^n_+$、$\mathbb{S}^n_+$ 与二次锥都是自对偶的（$\mathbb{R}^n_+$ 与二次锥见习题 1）。

!!! abstract "定理 4.1（对偶锥的基本性质）"
    设 $K\subseteq\mathbb{R}^n$ 是任意集合（不要求是锥），则 $K^{*}$ 总是闭凸锥；若 $K$ 还是实心锥，则 $K^{*}$ 是尖的。

??? note "证明"
    **要证**：$K^{*}$ 对非负数乘、加法与凸组合封闭且为闭集；当 $K$ 是实心锥时，$K^{*}\cap(-K^{*})=\{\boldsymbol{0}\}$。

    **已知**：定义 4.1；内积对两个变量线性；$H_{\boldsymbol{x}}=\{\boldsymbol{y}\mid\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0\}$ 是闭半空间（它是连续映射 $\boldsymbol{y}\mapsto\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 把闭集 $[0,\infty)$ 拉回的原像）；闭集的任意交仍闭；任意多个凸集的交仍凸（[凸集、凸组合与凸包](convex-sets-basics.md)的定理 2.1）。

    **第一步（锥性与凸性）**：若 $\boldsymbol{y}\in K^{*}$、$t\ge0$，则对一切 $\boldsymbol{x}\in K$ 有 $\langle\boldsymbol{x},t\boldsymbol{y}\rangle=t\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0$，故 $t\boldsymbol{y}\in K^{*}$；若 $\boldsymbol{y}_1,\boldsymbol{y}_2\in K^{*}$、$\theta\in[0,1]$，则 $\langle\boldsymbol{x},\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\rangle=\theta\langle\boldsymbol{x},\boldsymbol{y}_1\rangle+(1-\theta)\langle\boldsymbol{x},\boldsymbol{y}_2\rangle\ge0$，故 $\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\in K^{*}$。

    **第二步（闭性）**：按定义 $K^{*}=\bigcap_{\boldsymbol{x}\in K}H_{\boldsymbol{x}}$，而每个 $H_{\boldsymbol{x}}$ 闭，故 $K^{*}$ 闭。

    **第三步（尖性）**：设 $K$ 是实心锥，$\boldsymbol{y}\in K^{*}\cap(-K^{*})$。对每个 $\boldsymbol{x}\in K$，$\boldsymbol{y}\in K^{*}$ 与 $-\boldsymbol{y}\in K^{*}$ 分别给出 $\langle\boldsymbol{x},\boldsymbol{y}\rangle\ge0$ 与 $\langle\boldsymbol{x},-\boldsymbol{y}\rangle\ge0$，故 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=0$ 在 $K$ 上恒为零。取 $\boldsymbol{x}_0\in\operatorname{int}K$ 与任意方向 $\boldsymbol{d}\in\mathbb{R}^n$，充分小的 $\varepsilon>0$ 使 $\boldsymbol{x}_0+\varepsilon\boldsymbol{d}\in K$；由内积为零得 $\langle\boldsymbol{x}_0,\boldsymbol{y}\rangle+\varepsilon\langle\boldsymbol{d},\boldsymbol{y}\rangle=0$，而 $\langle\boldsymbol{x}_0,\boldsymbol{y}\rangle=0$，故 $\langle\boldsymbol{d},\boldsymbol{y}\rangle=0$；$\boldsymbol{d}$ 任意，故 $\boldsymbol{y}=\boldsymbol{0}$。

    **结论**：$K^{*}$ 是闭凸锥；若 $K$ 实心，则 $K^{*}$ 尖。$\square$

对偶锥本身仍是闭凸锥；由定义直接有：$\boldsymbol{x}\preceq_K\boldsymbol{y}$ 时，对一切 $\boldsymbol{\lambda}\in K^{*}$ 成立 $\boldsymbol{\lambda}^{\top}\boldsymbol{x}\le\boldsymbol{\lambda}^{\top}\boldsymbol{y}$。

## 5. 分离超平面与支撑超平面

凸性最有力的几何结论是可以用超平面把凸集切开；在分类问题里，若两类样本的取值范围都是凸集，则总存在线性判决面把二者分开。

!!! abstract "定理 5.1（分离超平面定理）"
    设 $C,D\subseteq\mathbb{R}^n$ 是**非空**的不相交凸集，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使

    $$\boldsymbol{a}^{\top}\boldsymbol{x}\le b\ (\forall\boldsymbol{x}\in C),\qquad \boldsymbol{a}^{\top}\boldsymbol{x}\ge b\ (\forall\boldsymbol{x}\in D).$$

    即超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}=b\}$ 分离 $C$ 与 $D$。

??? note "证明"
    **要证**：存在非零 $\boldsymbol{a}$ 与 $b$ 使 $\boldsymbol{a}^{\top}\boldsymbol{x}\le b$（$\forall\boldsymbol{x}\in C$）、$\boldsymbol{a}^{\top}\boldsymbol{x}\ge b$（$\forall\boldsymbol{x}\in D$）。

    **已知**：$C,D$ 凸且非空不交；非空闭凸集 $B$ 上到定点 $\boldsymbol{z}$ 的最近点 $\boldsymbol{p}$ 存在（把 $B$ 与以 $\boldsymbol{z}$ 为心、足够大的闭球相交，连续函数 $\boldsymbol{w}\mapsto\|\boldsymbol{z}-\boldsymbol{w}\|_2$ 在有界闭集上取到极小值），且当 $\boldsymbol{z}\notin B$ 时 $(\boldsymbol{z}-\boldsymbol{p})^{\top}(\boldsymbol{w}-\boldsymbol{p})\le0$ 对一切 $\boldsymbol{w}\in B$ 成立；对凸集 $A$ 有 $\operatorname{int}(\operatorname{cl}A)=\operatorname{int}A$（闭包不产生新的内点）。

    **第一步（把分离问题化成差集问题）**：令 $A=C-D=\{\boldsymbol{x}-\boldsymbol{y}\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$。$A$ 是凸集，且 $\boldsymbol{0}\notin A$（否则 $C\cap D\ne\varnothing$）。要证 $\boldsymbol{a}^{\top}\boldsymbol{x}\le\boldsymbol{a}^{\top}\boldsymbol{y}$ 对一切 $\boldsymbol{x}\in C,\boldsymbol{y}\in D$ 成立，等价于证 $\boldsymbol{a}^{\top}\boldsymbol{z}\le0$ 对一切 $\boldsymbol{z}\in A$ 成立；一旦得到这样的非零 $\boldsymbol{a}$，取 $b=\sup_{\boldsymbol{x}\in C}\boldsymbol{a}^{\top}\boldsymbol{x}$ 即可（由 $\boldsymbol{a}^{\top}\boldsymbol{x}\le\boldsymbol{a}^{\top}\boldsymbol{y}$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立，$b\le\boldsymbol{a}^{\top}\boldsymbol{y}$ 对一切 $\boldsymbol{y}\in D$ 成立）。

    **第二步（$\boldsymbol{0}\notin\operatorname{cl}A$）**：令 $B=\operatorname{cl}A$，取 $B$ 上离 $\boldsymbol{0}$ 最近的点 $\boldsymbol{p}$。由 $\boldsymbol{0}\notin B$ 得 $\boldsymbol{p}\ne\boldsymbol{0}$；最近点性质给出 $(0-\boldsymbol{p})^{\top}(\boldsymbol{z}-\boldsymbol{p})\le0$，即 $\boldsymbol{p}^{\top}\boldsymbol{z}\ge\|\boldsymbol{p}\|_2^2$ 对一切 $\boldsymbol{z}\in B$ 成立。取 $\boldsymbol{a}=-\boldsymbol{p}$，则 $\boldsymbol{a}^{\top}\boldsymbol{z}\le-\|\boldsymbol{p}\|_2^2<0$ 对一切 $\boldsymbol{z}\in B$，特别地对一切 $\boldsymbol{z}\in A$ 成立。

    **第三步（$\boldsymbol{0}\in\operatorname{cl}A$）**：令 $B=\operatorname{cl}A$。由 $\boldsymbol{0}\notin A$ 与 $\operatorname{int}B=\operatorname{int}A$ 得 $\boldsymbol{0}\notin\operatorname{int}B$，故 $\boldsymbol{0}$ 是闭凸集 $B$ 的边界点。于是存在点列 $\boldsymbol{z}_k\notin B$ 使 $\boldsymbol{z}_k\to\boldsymbol{0}$。令 $\boldsymbol{p}_k$ 为 $\boldsymbol{z}_k$ 在 $B$ 上的最近点，则 $\boldsymbol{p}_k\to\boldsymbol{0}$（因 $\|\boldsymbol{p}_k-\boldsymbol{z}_k\|_2\le\|\boldsymbol{z}_k\|_2\to0$），且 $\boldsymbol{a}_k=(\boldsymbol{z}_k-\boldsymbol{p}_k)/\|\boldsymbol{z}_k-\boldsymbol{p}_k\|_2$ 满足 $\|\boldsymbol{a}_k\|_2=1$ 与 $\boldsymbol{a}_k^{\top}\boldsymbol{w}\le\boldsymbol{a}_k^{\top}\boldsymbol{p}_k$（$\forall\boldsymbol{w}\in B$）。取收敛子列使 $\boldsymbol{a}_k\to\boldsymbol{a}$，则 $\|\boldsymbol{a}\|_2=1$，且对一切 $\boldsymbol{w}\in A$ 有 $\boldsymbol{a}^{\top}\boldsymbol{w}\le0$。

    **结论**：两种情形都给出非零 $\boldsymbol{a}$ 使 $\boldsymbol{a}^{\top}\boldsymbol{z}\le0$（$\forall\boldsymbol{z}\in A$），故定理 5.1 成立。$\square$

弱分离只要求 $C,D$ 不交，不要求闭或有界；等号可能被取到。

!!! abstract "定理 5.2（严格分离定理）"
    若 $C,D$ 是不相交的凸集，且 $C$ 闭、$D$ 紧，则存在非零向量 $\boldsymbol{a}$ 与常数 $b$，使 $\boldsymbol{a}^{\top}\boldsymbol{x}<b$（$\forall\boldsymbol{x}\in C$）且 $\boldsymbol{a}^{\top}\boldsymbol{x}>b$（$\forall\boldsymbol{x}\in D$），即该超平面严格分离二者。

??? note "证明"
    **要证**：存在非零 $\boldsymbol{a}$ 与 $b$，使 $\boldsymbol{a}^{\top}\boldsymbol{x}<b$（$\forall\boldsymbol{x}\in C$）、$\boldsymbol{a}^{\top}\boldsymbol{x}>b$（$\forall\boldsymbol{x}\in D$）。

    **已知**：$C,D$ 非空凸且不交，$C$ 闭、$D$ 紧；距离下确界 $\rho=\inf\{\|\boldsymbol{x}-\boldsymbol{y}\|_2\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 由某一对 $\boldsymbol{c}\in C$、$\boldsymbol{d}\in D$ 达到且 $\rho>0$（若 $\rho=0$，取 $\boldsymbol{x}_k\in C$、$\boldsymbol{y}_k\in D$ 使 $\boldsymbol{x}_k-\boldsymbol{y}_k\to\boldsymbol{0}$，$D$ 紧给出子列 $\boldsymbol{y}_k\to\boldsymbol{y}^*\in D$，于是 $\boldsymbol{x}_k\to\boldsymbol{y}^*$，$C$ 闭得 $\boldsymbol{y}^*\in C$，与 $C\cap D=\varnothing$ 矛盾）；最近性给出 $(\boldsymbol{d}-\boldsymbol{c})^{\top}(\boldsymbol{x}-\boldsymbol{c})\le0$（$\boldsymbol{x}\in C$）与 $(\boldsymbol{d}-\boldsymbol{c})^{\top}(\boldsymbol{y}-\boldsymbol{d})\ge0$（$\boldsymbol{y}\in D$）。

    **第一步（取最近点连线作分离超平面）**：令 $\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}\ne\boldsymbol{0}$，$b=\frac{\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2}{2}$。对 $\boldsymbol{x}\in C$，

    $$\boldsymbol{a}^{\top}\boldsymbol{x}-b=(\boldsymbol{d}-\boldsymbol{c})^{\top}(\boldsymbol{x}-\boldsymbol{c})-\frac{\rho^2}{2}\le-\frac{\rho^2}{2}<0,$$

    故 $\boldsymbol{a}^{\top}\boldsymbol{x}<b$；对 $\boldsymbol{y}\in D$，

    $$\boldsymbol{a}^{\top}\boldsymbol{y}-b=(\boldsymbol{d}-\boldsymbol{c})^{\top}(\boldsymbol{y}-\boldsymbol{d})+\frac{\rho^2}{2}\ge\frac{\rho^2}{2}>0,$$

    故 $\boldsymbol{a}^{\top}\boldsymbol{y}>b$。

    **结论**：$\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}$ 与上述 $b$ 给出严格分离；紧性用于保证最近点对存在且 $\rho>0$。$\square$

定理 5.2 用紧性把等号排除；紧性条件不可省，习题 2 给出两个闭凸集无法严格分离的例子。

!!! abstract "定义 5.1（支撑超平面）"
    设 $C\subseteq\mathbb{R}^n$，$\boldsymbol{x}_0\in\partial C$（边界点，即 $\operatorname{cl}C\setminus\operatorname{int}C$ 中的点）。若非零向量 $\boldsymbol{a}$ 满足 $\boldsymbol{a}^{\top}\boldsymbol{x}\le\boldsymbol{a}^{\top}\boldsymbol{x}_0$ 对一切 $\boldsymbol{x}\in C$ 成立，则称超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}=\boldsymbol{a}^{\top}\boldsymbol{x}_0\}$ 为 $C$ 在 $\boldsymbol{x}_0$ 处的**支撑超平面**（supporting hyperplane）。

!!! abstract "定理 5.3（支撑超平面定理）"
    若 $C$ 是凸集，则 $C$ 的每个边界点处都存在支撑超平面。

??? note "证明"
    **要证**：对任意凸集 $C$ 与边界点 $\boldsymbol{x}_0\in\partial C$，存在非零 $\boldsymbol{a}$ 使 $\boldsymbol{a}^{\top}\boldsymbol{x}\le\boldsymbol{a}^{\top}\boldsymbol{x}_0$（$\forall\boldsymbol{x}\in C$）。

    **已知**：分离超平面定理（定理 5.1）；$\operatorname{int}C$ 是凸集，且当 $\operatorname{int}C\ne\varnothing$ 时在 $C$ 中稠密（对 $\boldsymbol{z}\in\operatorname{int}C$、$\boldsymbol{y}\in C$，点 $(1-t)\boldsymbol{z}+t\boldsymbol{y}$ 在 $t<1$ 时属于 $\operatorname{int}C$，令 $t\uparrow1$ 即得）；$\partial C=\operatorname{cl}C\setminus\operatorname{int}C$；仿射包 $\operatorname{aff}C$ 见[凸集、凸组合与凸包](convex-sets-basics.md)的定义 4.1。

    **第一步（$\boldsymbol{x}_0\notin C$）**：此时 $\{\boldsymbol{x}_0\}$ 与 $C$ 是非空不交凸集，由定理 5.1，存在非零 $\boldsymbol{a}$ 与 $b$ 使 $\boldsymbol{a}^{\top}\boldsymbol{x}_0\le b\le\boldsymbol{a}^{\top}\boldsymbol{y}$（$\boldsymbol{y}\in C$）。取 $\boldsymbol{a}'=-\boldsymbol{a}$，得 $\boldsymbol{a}'^{\top}\boldsymbol{y}\le-b\le\boldsymbol{a}'^{\top}\boldsymbol{x}_0$，即 $\boldsymbol{a}'$ 给出所需的支撑超平面。

    **第二步（$\boldsymbol{x}_0\in C$ 且 $\operatorname{int}C\ne\varnothing$）**：此时 $\boldsymbol{x}_0\notin\operatorname{int}C$，故 $\{\boldsymbol{x}_0\}$ 与 $\operatorname{int}C$ 是非空不交凸集。对它们用定理 5.1，存在非零 $\boldsymbol{a}$ 与 $b$ 使 $\boldsymbol{a}^{\top}\boldsymbol{x}_0\le b\le\boldsymbol{a}^{\top}\boldsymbol{y}$（$\boldsymbol{y}\in\operatorname{int}C$）；取 $\boldsymbol{a}'=-\boldsymbol{a}$ 得 $\boldsymbol{a}'^{\top}\boldsymbol{y}\le\boldsymbol{a}'^{\top}\boldsymbol{x}_0$ 对一切 $\boldsymbol{y}\in\operatorname{int}C$。由 $\operatorname{int}C$ 在 $C$ 中稠密，令 $\boldsymbol{y}\to\boldsymbol{x}$ 得该式对一切 $\boldsymbol{x}\in C$ 成立。

    **第三步（$\operatorname{int}C=\varnothing$）**：此时 $\operatorname{aff}C$ 是 $\mathbb{R}^n$ 的真仿射子空间（否则 $C$ 在 $\operatorname{aff}C$ 内有内点，与 $\operatorname{int}C=\varnothing$ 矛盾）。取非零向量 $\boldsymbol{a}$ 垂直于 $\operatorname{aff}C$ 的方向子空间；由于 $\boldsymbol{x}_0\in\operatorname{cl}C\subseteq\operatorname{aff}C$，对一切 $\boldsymbol{x}\in C$ 有 $\boldsymbol{a}^{\top}\boldsymbol{x}=\boldsymbol{a}^{\top}\boldsymbol{x}_0$，取等号的不等式自动成立。

    **结论**：三种情形都给出非零 $\boldsymbol{a}$ 使 $\boldsymbol{a}^{\top}\boldsymbol{x}\le\boldsymbol{a}^{\top}\boldsymbol{x}_0$（$\forall\boldsymbol{x}\in C$），故 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}=\boldsymbol{a}^{\top}\boldsymbol{x}_0\}$ 是 $C$ 在 $\boldsymbol{x}_0$ 处的支撑超平面。$\square$

几何上，支撑超平面是托住凸集的桌面，接触点为 $\boldsymbol{x}_0$。分离定理还给出二次对偶：闭凸锥满足 $K^{**}=K$，故对适当锥 $K$ 有 $\boldsymbol{x}\preceq_K\boldsymbol{y}\iff\boldsymbol{\lambda}^{\top}\boldsymbol{x}\le\boldsymbol{\lambda}^{\top}\boldsymbol{y}$（$\forall\boldsymbol{\lambda}\in K^{*}$）。

## 例题

!!! example "例 1（分离与支撑的具体构造）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid\|\boldsymbol{x}\|_2\le1\}$，$D=\{(2,0)\}$。构造分离二者的超平面，并求 $C$ 在 $\boldsymbol{x}_0=(0,1)$ 处的支撑超平面。

??? note "解答"
    取 $\boldsymbol{c}=(1,0)\in C$、$\boldsymbol{d}=(2,0)\in D$，它们相距 $1$。取 $\boldsymbol{a}=\boldsymbol{d}-\boldsymbol{c}=(1,0)$、$b=\frac{\|\boldsymbol{d}\|_2^2-\|\boldsymbol{c}\|_2^2}{2}=\frac32$，则对 $\boldsymbol{x}\in C$ 有 $x_1\le1<\frac32$，对 $\boldsymbol{x}\in D$ 有 $x_1=2>\frac32$，故超平面 $x_1=\frac32$ 分离二者（事实上是严格分离）。

    在 $\boldsymbol{x}_0=(0,1)$ 处取 $\boldsymbol{a}=(0,1)$，则对一切 $\boldsymbol{x}\in C$ 有 $x_2\le\|\boldsymbol{x}\|_2\le1=\boldsymbol{a}^{\top}\boldsymbol{x}_0$，故 $x_2=1$ 是支撑超平面；一般地，单位球在边界点 $\boldsymbol{x}_0\ne\boldsymbol{0}$ 处的支撑超平面正是 $\boldsymbol{x}_0^{\top}\boldsymbol{x}=\boldsymbol{x}_0^{\top}\boldsymbol{x}_0$。

!!! example "例 2（透视变换的用武之地）"
    设 $K=\{(\boldsymbol{x},t)\in\mathbb{R}^3\mid\|\boldsymbol{x}\|_2\le t\}$ 是二次锥，求它在透视变换 $P(\boldsymbol{x},t)=\boldsymbol{x}/t$ 下的像。

??? note "解答"
    $\operatorname{dom}P$ 要求 $t>0$，故只需对 $t>0$ 计算。把 $\|\boldsymbol{x}\|_2\le t$ 两边除以 $t$ 得 $\|\boldsymbol{x}/t\|_2\le1$，故像集含于闭单位球；反向地，对任意满足 $\|\boldsymbol{u}\|_2\le1$ 的 $\boldsymbol{u}$ 取 $(\boldsymbol{u},1)\in K$，得 $P(\boldsymbol{u},1)=\boldsymbol{u}$，故像集恰为闭单位球。由定理 2.1，透视变换保凸，这与单位球凸一致。

## 习题

1. 证明 $\mathbb{R}^n_+$ 是自对偶锥，并证明二次锥 $K=\{(\boldsymbol{x},t)\mid\|\boldsymbol{x}\|_2\le t\}$ 也是自对偶锥。
2. 设 $C=\{(\xi,\eta)\mid\xi>0,\ \xi\eta\ge1\}$，$D=\{(0,\eta)\mid\eta\in\mathbb{R}\}$，验证 $C,D$ 是不相交的闭凸集却无法被严格分离，说明定理 5.2 中“$D$ 紧”不可去掉。

??? note "习题答案"
    **1.** $\boldsymbol{y}\in(\mathbb{R}^n_+)^{*}$ 当且仅当 $\boldsymbol{y}^{\top}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，取 $\boldsymbol{x}=\boldsymbol{e}_i$ 得 $y_i\ge0$，故 $(\mathbb{R}^n_+)^{*}\subseteq\mathbb{R}^n_+$；反向地，若 $\boldsymbol{y}\ge\boldsymbol{0}$，则 $\boldsymbol{y}^{\top}\boldsymbol{x}\ge0$ 对一切 $\boldsymbol{x}\ge\boldsymbol{0}$ 成立，故 $\mathbb{R}^n_+\subseteq(\mathbb{R}^n_+)^{*}$。对二次锥：若 $(\boldsymbol{y},s)\in K^{*}$，则对一切 $\|\boldsymbol{x}\|_2\le t$ 有 $\boldsymbol{y}^{\top}\boldsymbol{x}+st\ge0$；取 $t=1$、$\boldsymbol{x}=-\boldsymbol{y}/\|\boldsymbol{y}\|_2$（$\boldsymbol{y}=\boldsymbol{0}$ 时直接得 $s\ge0$）得 $s\ge\|\boldsymbol{y}\|_2$。反之，若 $\|\boldsymbol{y}\|_2\le s$，由[常见凸集与范数](convex-sets-common.md)的定理 1.1（Cauchy–Schwarz）有 $\boldsymbol{y}^{\top}\boldsymbol{x}+st\ge-\|\boldsymbol{y}\|_2\|\boldsymbol{x}\|_2+st\ge0$，故 $K=K^{*}$。

    **2.** $C$ 是双曲线 $\xi\eta=1$ 右上方的区域，它是闭凸集：凸性由 Cauchy–Schwarz 得
    $$\big(\theta\xi_1+(1-\theta)\xi_2\big)\big(\theta\eta_1+(1-\theta)\eta_2\big)\ge\big(\theta\sqrt{\xi_1\eta_1}+(1-\theta)\sqrt{\xi_2\eta_2}\big)^2\ge1;$$
    $D$ 是过原点的直线，与 $C$ 不相交且 $\inf\|\boldsymbol{x}-\boldsymbol{y}\|_2=0$（$\boldsymbol{x}\in C$、$\boldsymbol{y}\in D$）。若存在严格分离不等式 $\boldsymbol{a}^{\top}\boldsymbol{z}<b$（$\boldsymbol{z}\in C$）、$\boldsymbol{a}^{\top}\boldsymbol{z}>b$（$\boldsymbol{z}\in D$），则 $\boldsymbol{a}^{\top}(0,\eta)=a_2\eta$ 在 $D$ 上取遍 $\mathbb{R}$，故 $a_2=0$ 且 $b<0$。此时 $C$ 上 $\boldsymbol{a}^{\top}\boldsymbol{z}=a_1\xi$：$a_1>0$ 时取充分大的 $\xi$ 得 $a_1\xi>b$；$a_1=0$ 时 $0<b$ 与 $b<0$ 矛盾；$a_1<0$ 时 $a_1\xi\to0$（$\xi\to0^{+}$），要对一切 $\xi>0$ 有 $a_1\xi<b$ 须 $b\ge0$，仍矛盾。故严格分离不存在。

## 相关页面

- 概览与索引：[凸集](convex-sets.md)、[最优化](index.md)
- 前置：[凸集、凸组合与凸包](convex-sets-basics.md)、[常见凸集与范数](convex-sets-common.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[凸函数](convex-functions.md)、[对偶理论](duality.md)

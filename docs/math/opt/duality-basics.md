# Lagrange 函数与弱对偶

把约束乘上乘子并入目标，就得到关于 $x$ 的无约束极小；它对每个取定的乘子给出原问题最优值的一个下界。

本页定义 Lagrange 函数与对偶函数，证明对偶函数恒为凹函数，再取这族下界的上确界定义对偶问题并证明弱对偶原理，最后用扰动集合上的支撑函数说明对偶值的几何含义。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 的分离超平面定理与[凸函数](convex-functions.md) 的一阶判别。
    后续：兄弟页[Slater 条件与鞍点](duality-strong.md) 讨论这些下界何时能顶到 $p^*$，兄弟页[互补松弛与敏感性](duality-sensitivity.md) 在强对偶成立时读最优乘子的含义；[对偶算法](dual-algorithms.md) 直接把对偶问题当作迭代对象。

## 1. 约束问题与 Lagrange 函数

本页考虑一般的约束优化问题（不假设凸性）：

$$\begin{aligned}\min_{x\in\mathbb{R}^n}\ & f(x)\\ \text{s.t.}\ & c_i(x)\le 0,\ i\in I;\qquad c_i(x)=0,\ i\in E.\end{aligned}$$

其中 $|I|=m$、$|E|=p$，$f$ 与各 $c_i$ 是 $\mathbb{R}^n$ 上的实值函数，$X$ 为可行域，$p^*$ 为最优值（允许 $p^*=\pm\infty$；$p^*=+\infty$ 表示不可行，$p^*=-\infty$ 表示可行但无界）。

把可行域的示性函数并入目标，所得函数在可行域外取 $+\infty$，既不连续也不可微；对偶理论改用乘子把约束线性化进目标。

!!! abstract "定义 1.1（Lagrange 函数）"
    设 $|I|=m$、$|E|=p$。称

    $$L(x,\lambda,\nu)=f(x)+\sum_{i\in I}\lambda_i c_i(x)+\sum_{i\in E}\nu_i c_i(x)$$

    为问题的 **Lagrange 函数**（Lagrangian），其中 $\lambda=(\lambda_i)_{i\in I}\in\mathbb{R}^m$、$\lambda_i\ge0$ 是第 $i$ 个不等式约束的 **Lagrange 乘子**（Lagrange multiplier），$\nu=(\nu_i)_{i\in E}\in\mathbb{R}^p$ 是等式约束的乘子。

    称 $x$ 为**原始变量**，$(\lambda,\nu)$ 为**对偶变量**。

$\lambda_i\ge0$ 的符号约定贯穿全页；更一般的约束形式见[保凸运算与分离超平面](convex-sets-operations.md)。

## 2. 对偶函数与其凹性

固定乘子 $(\lambda,\nu)$ 后，$L(x,\lambda,\nu)$ 只是 $x$ 的函数；对 $x$ 取下确界，就得到一个只含乘子的函数。

!!! abstract "定义 2.1（Lagrange 对偶函数）"
    称

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为问题的 **Lagrange 对偶函数**，它取值于 $[-\infty,+\infty)$。

    记 $\operatorname{dom}g=\{(\lambda,\nu):\lambda\ge0,\ g(\lambda,\nu)>-\infty\}$，其中的点称为**对偶可行解**（dual feasible point）。

对偶函数是仿射函数族 $\{L(x,\cdot,\cdot)\}_{x\in\mathbb{R}^n}$ 的逐点下确界，因此恒为凹；下面的证明只用 $L$ 关于 $(\lambda,\nu)$ 的仿射性，完全不需要 $f$ 与 $c_i$ 的凸性。

!!! abstract "定理 2.1（对偶函数的凹性）"
    对偶函数 $g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$ 在其定义域上恒为凹函数，不论原问题是否凸，也不论 $f$、$c_i$ 是否凸。

??? note "证明"
    **要证**：对任意两个对偶可行点 $(\lambda_1,\nu_1)$、$(\lambda_2,\nu_2)$ 与 $\theta\in[0,1]$，有

    $$g(\theta\lambda_1+(1-\theta)\lambda_2,\ \theta\nu_1+(1-\theta)\nu_2)\ge\theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2).$$

    **已知**：$L(x,\lambda,\nu)$ 关于 $(\lambda,\nu)$ 是仿射函数（定义 1.1）；$g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$（定义 2.1）。

    **第一步（把仿射性写成等式）**：固定 $x$，映射 $(\lambda,\nu)\mapsto L(x,\lambda,\nu)$ 是仿射的，故

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\theta L(x,\lambda_1,\nu_1)+(1-\theta)L(x,\lambda_2,\nu_2).$$

    **第二步（用 $g\le L$ 换成不等式）**：对 $j=1,2$ 及一切 $x$ 有 $g(\lambda_j,\nu_j)\le L(x,\lambda_j,\nu_j)$，分别乘以 $\theta$ 与 $1-\theta$ 后相加，再代入第一步，得

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2)\qquad(\forall x).$$

    **第三步（对 $x$ 取下确界）**：右端与 $x$ 无关，故它是左端关于 $x$ 的下界；取下确界即得要证不等式。

    若某个 $g(\lambda_j,\nu_j)=-\infty$，右端为 $-\infty$，不等式自动成立。

    **结论**：$g$ 是凹函数。$\square$

凹性只保证极大化 $g$ 是凸优化问题，并不保证这个最大值贴近 $p^*$。

## 3. 对偶问题与弱对偶

每个对偶可行点都给出 $p^*$ 的一个下界；把这族下界取上确界，就得到对偶问题。

!!! abstract "定义 3.1（对偶问题与对偶间隙）"
    称

    $$\max_{\lambda\ge0,\ \nu\in\mathbb{R}^p}\ g(\lambda,\nu)=\max_{\lambda\ge0,\ \nu}\ \inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为原问题的 **Lagrange 对偶问题**，其最优值记为 $q^*$（允许 $q^*=\pm\infty$）。

    称 $p^*-q^*\ge0$ 为**对偶间隙**（duality gap）；若 $p^*=q^*$，称**强对偶**（strong duality）成立。

下界能否顶到 $p^*$ 是强对偶的问题；但无论原问题是否凸，下面这条结论都成立。

!!! abstract "定理 3.1（弱对偶原理）"
    对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，有 $g(\lambda,\nu)\le p^*$；从而 $q^*\le p^*$，对偶间隙非负。

    该结论对凸问题与非凸问题一律成立。

??? note "证明"
    **要证**：$g(\lambda,\nu)\le p^*$ 对一切 $\lambda\ge0$、$\nu\in\mathbb{R}^p$ 成立；于是取上确界得 $q^*\le p^*$。

    **已知**：可行域 $X$ 与 $p^*=\inf_{x\in X}f(x)$ 的定义；$L$ 的表达式（定义 1.1）；$g$ 与 $q^*$ 的定义（定义 2.1、定义 3.1）；$\lambda_i\ge0$。

    **第一步（在可行点上把乘子项压成非正）**：任取 $\tilde{x}\in X$。

    对 $i\in I$，$\lambda_i\ge0$ 与 $c_i(\tilde{x})\le0$ 给出 $\lambda_ic_i(\tilde{x})\le0$；对 $i\in E$，$c_i(\tilde{x})=0$。

    相加得

    $$L(\tilde{x},\lambda,\nu)=f(\tilde{x})+\sum_{i\in I}\lambda_ic_i(\tilde{x})+\sum_{i\in E}\nu_ic_i(\tilde{x})\ \le\ f(\tilde{x}).$$

    **第二步（下确界不超过任一点处的值）**：$\tilde{x}$ 是全体 $x\in\mathbb{R}^n$ 中的一个点，故

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)\ \le\ L(\tilde{x},\lambda,\nu).$$

    **第三步（对可行点取下确界）**：两步合起来给出 $g(\lambda,\nu)\le f(\tilde{x})$ 对每个 $\tilde{x}\in X$ 成立；而 $p^*=\inf_{\tilde{x}\in X}f(\tilde{x})$ 是最大的下界，故 $g(\lambda,\nu)\le p^*$。

    若 $X=\varnothing$，则 $p^*=+\infty$，不等式自动成立。

    对一切 $(\lambda,\nu)$ 取上确界得 $q^*\le p^*$。

    **结论**：每个对偶可行点都给出 $p^*$ 的下界，取上确界得 $q^*\le p^*$，故对偶间隙非负。$\square$

证明只用到 $\lambda_i\ge0$ 与可行性，所以它对非凸问题也成立；强对偶所需的附加条件见兄弟页[Slater 条件与鞍点](duality-strong.md)。

## 4. 对偶间隙与两种退化情形

把弱对偶反过来用，立刻得到原问题与对偶问题的两种极端情形：

1. 若 $p^*=-\infty$（原问题可行但无界），则 $q^*\le p^*=-\infty$，对偶问题没有可行解；
2. 若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，于是 $p^*=+\infty$，原问题没有可行点。

这正是弱对偶给出的两条结论：原问题无界则对偶不可行，对偶无界则原问题不可行。

强对偶对一般问题并不自动成立，对凸问题也需附加**约束品性条件**（constraint qualification condition），这条主线见[Slater 条件与鞍点](duality-strong.md)；间隙非零时，$p^*$ 与 $q^*$ 之间的距离就是需要额外条件才能消掉的那一段。

## 5. 几何解释

把约束的右端看成可以松动的量，对偶值就有一个直接的图形含义：它等于用某个斜率的超平面从下方支撑扰动后的可行图形所能达到的最大高度。令

$$A=\left\{(u,v,t)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}\ \middle|\ \exists x\in\mathbb{R}^n,\ c_i(x)\le u_i\ (i\in I),\ c_i(x)=v_i\ (i\in E),\ f(x)\le t\right\}.$$

!!! abstract "命题 5.1（对偶函数是扰动集合上的支撑函数）"
    对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，

    $$g(\lambda,\nu)=\inf_{(u,v,t)\in A}\left\{\lambda^Tu+\nu^Tv+t\right\}\ \le\ p^*.$$

??? note "证明"
    **要证**：$g(\lambda,\nu)$ 等于仿射函数 $(u,v,t)\mapsto\lambda^Tu+\nu^Tv+t$ 在扰动集 $A$ 上的下确界，且这个下确界不超过 $p^*$。

    **已知**：$A$ 的定义（本节）；$g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$（定义 2.1）；$\lambda\ge0$；可行域 $X$ 与最优值 $p^*$ 的定义。

    **第一步（证 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le g(\lambda,\nu)$）**：对任意 $x\in\mathbb{R}^n$，取 $u_i=c_i(x)$、$v_i=c_i(x)$、$t=f(x)$，则 $(u,v,t)\in A$ 且

    $$\lambda^Tu+\nu^Tv+t=\sum_{i\in I}\lambda_i c_i(x)+\sum_{i\in E}\nu_i c_i(x)+f(x)=L(x,\lambda,\nu).$$

    于是 $\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}\le\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)=g(\lambda,\nu)$。

    **第二步（证反向不等式）**：任取 $(u,v,t)\in A$，存在 $x\in\mathbb{R}^n$ 使 $c_i(x)\le u_i\ (i\in I)$、$c_i(x)=v_i\ (i\in E)$、$f(x)\le t$。由 $\lambda_i\ge0$ 得 $\lambda_ic_i(x)\le\lambda_iu_i$，故

    $$\lambda^Tu+\nu^Tv+t\ \ge\ \sum_{i\in I}\lambda_i c_i(x)+\sum_{i\in E}\nu_i c_i(x)+f(x)=L(x,\lambda,\nu)\ \ge\ g(\lambda,\nu),$$

    最后一个不等号来自 $g$ 是 $L$ 的下确界。

    对 $A$ 中一切点取下确界得 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\ge g(\lambda,\nu)$，与第一步合并即为等号。

    **第三步（接上 $p^*$）**：取任意可行点 $x\in X$，则 $u=0$、$v=0$、$t=f(x)$ 满足 $c_i(x)\le0\ (i\in I)$、$c_i(x)=0\ (i\in E)$、$f(x)\le f(x)$，故 $(0,0,f(x))\in A$，从而 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le f(x)$；对可行点取下确界得 $\le p^*$（$X=\varnothing$ 时 $p^*=+\infty$，自动成立）。

    **结论**：$g(\lambda,\nu)$ 是沿方向 $(-\lambda,-\nu,-1)$ 从下方支撑 $A$ 的超平面高度，而弱对偶保证这个高度不超过 $p^*$。$\square$

几何上，$A$ 是约束右端被放松后的「可行图形」，$g(\lambda,\nu)$ 是其上某张支撑超平面的高度。

对偶间隙因此有了图形含义：最优的支撑超平面够不到 $(0,0,p^*)$。

兄弟页[Slater 条件与鞍点](duality-strong.md) 的强对偶证明正是此事的逆命题——用分离超平面定理把 $A$ 与 $B=\{(0,0,s):s<p^*\}$ 分开，若所得分离超平面在 $t$ 方向有非零系数，除以它归一化便得到高度恰为 $p^*$ 的支撑超平面。

## 例题

!!! example "例 1（最小范数解的 Lagrange 对偶）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$、$b=(2,1)^T$，求 $\min\{x^Tx:\ Ax=b\}$ 的对偶函数与对偶最优解，并验证强对偶。

??? note "解答"
    对等式约束取乘子 $\nu\in\mathbb{R}^2$，$L(x,\nu)=x^Tx+\nu^T(Ax-b)$。

    由一阶条件 $\nabla_xL=2x+A^T\nu=0$ 得 $x=-\tfrac12A^T\nu$，代回得

    $$g(\nu)=L\left(-\tfrac12A^T\nu,\nu\right)=-\tfrac14\nu^TAA^T\nu-b^T\nu.$$

    这里 $AA^T=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，令 $\nabla_\nu g=-\tfrac12AA^T\nu-b=0$，即 $AA^T\nu^*=-2b$，展开为 $2\nu_1+\nu_2=-4$、$\nu_1+2\nu_2=-2$，解得 $\nu^*=(-2,0)^T$。

    于是 $x^*=-\tfrac12A^T\nu^*=(1,0,1)^T$，它满足 $Ax^*=(2,1)^T=b$ 且 $x^{*T}x^*=2$；对偶值 $g(\nu^*)=-\tfrac14\cdot8-(-4)=2$。

    故 $p^*=q^*=2$，强对偶成立且对偶最优解可达。

    这个例子走完了本页主线：写 $L$ → 用一阶条件把 $x$ 消掉得到 $g$ → 解对偶问题，得到的 $g(\nu^*)$ 正好等于可行点 $x^*$ 的目标值。

!!! example "例 2（不等式约束的对偶函数）"
    求 $\min\{x_1+x_2:\ x_1^2+x_2^2\le1\}$ 的对偶函数与对偶最优值，并验证 $p^*=q^*$。

??? note "解答"
    把约束写成 $c(x)=x_1^2+x_2^2-1\le0$，取 $\lambda\ge0$，则 $L(x,\lambda)=x_1+x_2+\lambda(x_1^2+x_2^2-1)$。

    当 $\lambda>0$ 时由 $\nabla_xL=0$ 得 $x_1=x_2=-\frac{1}{2\lambda}$，代回得

    $$g(\lambda)=-\frac{1}{2\lambda}-\lambda;$$

    当 $\lambda=0$ 时 $\inf_x(x_1+x_2)=-\infty$。由

    $$g'(\lambda)=\frac{1}{2\lambda^2}-1=0$$

    得 $\lambda^*=1/\sqrt2$、$q^*=g(\lambda^*)=-\sqrt2$。

    原问题可行域为单位圆盘，由 $x_1+x_2\ge-\sqrt2$ 且在 $x^*=(-1/\sqrt2,-1/\sqrt2)$ 处取等号得 $p^*=-\sqrt2$，故 $p^*=q^*$。

    这个例子说明哪怕只有一条非线性不等式约束，也能按本页主线算对偶问题，并用弱对偶核对数值。

## 习题

1. 设 $A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$，$\|\cdot\|$ 是 $\mathbb{R}^m$ 上的范数，$\|\cdot\|_*$ 是其对偶范数。求范数逼近问题 $\min\{\|Ax-b\|:\ x\in\mathbb{R}^n\}$ 的对偶问题。
2. 设 $c\in\mathbb{R}^n$、$A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$。求带边界约束的线性规划 $\min\{c^Tx:\ Ax=b,\ -1\le x\le1\}$ 的对偶问题（提示：把边界约束隐式化，即把 $-1\le x\le1$ 移入目标函数）。

??? note "习题答案"
    **1.** 引入 $y=Ax-b$，即 $\min_{x,y}\{\|y\|:\ y-Ax+b=0\}$，$L(x,y,\nu)=\|y\|+\nu^Ty-\nu^TAx+b^T\nu$。由 $\inf_y\{\|y\|+\nu^Ty\}$ 当 $\|\nu\|_*\le1$ 时为零、否则为 $-\infty$，且 $\inf_x\{-\nu^TAx\}$ 当 $A^T\nu=0$ 时为零，得 $g(\nu)=b^T\nu$（$A^T\nu=0$、$\|\nu\|_*\le1$）或 $-\infty$。故对偶问题为 $\max\{b^T\nu:\ A^T\nu=0,\ \|\nu\|_*\le1\}$。

    **2.** 令 $f_0(x)=c^Tx$（当 $-1\le x\le1$）或 $+\infty$（否则），问题化为 $\min\{f_0(x):\ Ax=b\}$，$L(x,\nu)=f_0(x)+\nu^T(Ax-b)$。在箱约束上对 $x$ 极小线性项 $(A^T\nu+c)^Tx$：$\inf_{-1\le x\le1}(A^T\nu+c)^Tx=-\|A^T\nu+c\|_1$，故 $g(\nu)=-b^T\nu-\|A^T\nu+c\|_1$，对偶问题为 $\max\{-b^T\nu-\|A^T\nu+c\|_1\}$。

## 相关页面

- 上级与兄弟页：[对偶理论](duality.md)、[Slater 条件与鞍点](duality-strong.md)、[互补松弛与敏感性](duality-sensitivity.md)
- 先修与后续：[凸集](convex-sets.md)、[凸函数](convex-functions.md)、[最优性条件](optimality.md)、[对偶算法](dual-algorithms.md)
- 栏目索引：[最优化](index.md)

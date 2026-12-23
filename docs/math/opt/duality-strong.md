# Slater 条件与鞍点

弱对偶无条件成立，但下界未必顶到 $p^*$：即使原问题凸，对偶间隙也可能非零。本页给出凸性之外所需的可行性条件——Slater 约束品性，证明它足以保证强对偶，并在 $q^*>-\infty$ 时保证对偶最优值可达，再把同一结论改写为无约束的鞍点刻画。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 的概念与[凸函数](convex-functions.md) 的凸性判别，兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 的弱对偶原理与扰动集。后续：[互补松弛与敏感性](duality-sensitivity.md) 读最优乘子的含义，[最优性条件](optimality.md) 用强对偶补全 KKT 条件。

## 1. 强对偶的缺口

沿用[Lagrange 函数与弱对偶](duality-basics.md) 的记号：$f$ 是目标，$c_i(x)\le0\ (i=1,\dots,m)$ 是不等式约束，$Ax=b$ 是等式约束（$A\in\mathbb{R}^{p\times n}$、$b\in\mathbb{R}^p$），$X$ 为可行域，$L(x,\lambda,\nu)=f(x)+\sum_i\lambda_ic_i(x)+\nu^T(Ax-b)$ 为 Lagrange 函数，$g$ 为对偶函数，$p^*$、$q^*$ 为原、对偶最优值。弱对偶只用到 $\lambda_i\ge0$ 与可行性，因此对一切问题成立，但 $p^*=q^*$ 并不自动为真，凸问题也可能有正的对偶间隙。

几何来源见同页命题 5.1：对偶值是用超平面从下方托住扰动集 $\mathcal{A}$（该页记作 $A$）的高度，而 $p^*$ 是射线 $B=\{(0,0,s):s<p^*\}$ 的顶点高度。把 $\mathcal{A}$ 与 $B$ 分开的超平面若在 $t$ 方向系数为零，它只说明原问题不可行或可行域退化；只有系数非零时，除以该系数才得到高度恰为 $p^*$ 的支撑超平面。排除这一分支需要一条只涉及可行性、不涉及最优性的假设，即**约束品性条件**（constraint qualification condition）。

## 2. Slater 约束品性

第 1 节缺少的可行性假设，最常用的一条只要求严格可行点存在。

!!! abstract "定义 2.1（Slater 约束品性）"
    考虑凸优化问题

    $$\min_{x\in D}\ f(x),\qquad\text{s.t.}\ \ c_i(x)\le0\ (i=1,\dots,m),\ \ Ax=b,$$

    其中 $f$ 与各 $c_i$ 凸，$D=\operatorname{dom}f\cap\bigcap_{i=1}^m\operatorname{dom}c_i$ 是公共定义域，$A\in\mathbb{R}^{p\times n}$、$b\in\mathbb{R}^p$。若存在 $x\in\operatorname{relint}D$ 使 $c_i(x)<0\ (i=1,\dots,m)$ 且 $Ax=b$，则称该问题满足 **Slater 约束品性**（Slater constraint qualification），也称 **Slater 条件**。这里 $\operatorname{aff}D$ 是 $D$ 的仿射包，$\operatorname{relint}D=\{x\in D:\exists r>0,\ \mathbb{B}(x,r)\cap\operatorname{aff}D\subseteq D\}$ 是 $D$ 的**相对内点集**（relative interior），$\mathbb{B}(x,r)=\{y:\|y-x\|_2<r\}$。若前 $k$ 个不等式约束是仿射的，条件可放宽为 $c_i(x)\le0\ (i\le k)$、$c_i(x)<0\ (i>k)$。

相对内点是内点在仿射包中的推广：维数不足的集合（如 $\mathbb{R}^3$ 中的一张平面片）没有内点，但在自己的仿射包里仍有相对内点。Slater 条件只要求存在一个相对内点严格可行；仿射不等式不作严格性要求，因为成对的 $a^Tx\le b$ 与 $a^Tx\ge b$ 本来就没有严格可行点。

## 3. Slater 强对偶定理

满足 Slater 条件时，第 1 节缺失的那条可行性假设已经补上，分离超平面在 $t$ 方向必有非零系数。

!!! abstract "定理 3.1（Slater 强对偶定理）"
    设 $f$ 与各 $c_i$ 凸，$D$ 为公共定义域，且存在 $x_S\in\operatorname{relint}D$ 使 $c_i(x_S)<0\ (i=1,\dots,m)$、$Ax_S=b$。则强对偶成立：$p^*=q^*$。进一步，若 $q^*>-\infty$，则对偶最优值可达：存在 $\lambda^*\ge0$、$\nu^*\in\mathbb{R}^p$ 使 $g(\lambda^*,\nu^*)=p^*$。

??? note "证明"
    **要证**：$p^*=q^*$；且当 $q^*>-\infty$ 时存在对偶可行点 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=p^*$。

    **已知**：分离超平面定理（[保凸运算与分离超平面](convex-sets-operations.md) 定理 5.1）；扰动集 $\mathcal{A}=\{(u,v,t)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}:\exists x\in D,\ c_i(x)\le u_i,\ Ax-b=v,\ f(x)\le t\}$ 与等式 $g(\lambda,\nu)=\inf_{(u,v,t)\in\mathcal{A}}\{\lambda^Tu+\nu^Tv+t\}$（兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 命题 5.1）；弱对偶 $q^*\le p^*$（同页定理 3.1）；$f$ 与各 $c_i$ 凸。若 $p^*=-\infty$，则由弱对偶得 $q^*=p^*=-\infty$，第一句已证且第二句的条件不成立；以下设 $p^*$ 有限，并把 $x\notin D$ 时 $L$ 视为 $+\infty$。为记号简洁再设 $\operatorname{relint}D=\operatorname{int}D$（一般情形在 $\operatorname{aff}D$ 上重做），并设 $A$ 行满秩。

    **第一步（构造两个不相交的凸集）**：令 $B=\{(0,0,s):s<p^*\}$。先证 $\mathcal{A}$ 凸：若 $(u_j,v_j,t_j)$ 由 $x_j\in D$ 实现（$j=1,2$），取 $\theta\in[0,1]$、$x_\theta=\theta x_1+(1-\theta)x_2\in D$，由凸性

    $$c_i(x_\theta)\le\theta u_{1i}+(1-\theta)u_{2i},\quad Ax_\theta-b=\theta v_1+(1-\theta)v_2,\quad f(x_\theta)\le\theta t_1+(1-\theta)t_2,$$

    故凸组合仍由 $x_\theta$ 实现，属于 $\mathcal{A}$。若 $(0,0,t)\in\mathcal{A}\cap B$，则存在可行 $x$ 使 $f(x)\le t<p^*$，与 $p^*$ 的最优性矛盾；故 $\mathcal{A}\cap B=\varnothing$。

    **第二步（分离并定出系数的符号）**：由分离超平面定理，存在 $(\lambda,\nu,\mu)\ne0$ 与实数 $\alpha$ 使

    $$\lambda^Tu+\nu^Tv+\mu t\ge\alpha\ \big((u,v,t)\in\mathcal{A}\big),\qquad \lambda^Tu+\nu^Tv+\mu t\le\alpha\ \big((u,v,t)\in B\big).$$

    - $\mu\ge0$：$B$ 中 $t$ 可取任意小于 $p^*$ 的值，若 $\mu<0$，令 $t\to-\infty$ 则左端 $\to+\infty$，矛盾。
    - $\lambda_i\ge0$：$\mathcal{A}$ 对 $u_i$ 向上封闭，若 $\lambda_i<0$，令 $u_i\to+\infty$ 则左端 $\to-\infty$，矛盾。
    - $\mu p^*\le\alpha$：在 $B$ 的不等式中令 $t\uparrow p^*$ 并注意 $\mu\ge0$ 即得。

    **第三步（$\mu>0$ 时归一化）**：对任意 $x\in D$，$(c(x),Ax-b,f(x))\in\mathcal{A}$，故

    $$\lambda^Tc(x)+\nu^T(Ax-b)+\mu f(x)\ge\alpha\ge\mu p^*.$$

    除以 $\mu$ 并记 $\lambda^*=\lambda/\mu$、$\nu^*=\nu/\mu$，得 $L(x,\lambda^*,\nu^*)\ge p^*$ 对一切 $x\in D$ 成立，故 $g(\lambda^*,\nu^*)\ge p^*$；弱对偶给出反向不等式，于是 $g(\lambda^*,\nu^*)=p^*$。因此 $q^*\ge p^*$，与弱对偶合并得 $p^*=q^*$，且 $(\lambda^*,\nu^*)$ 取到对偶最优值。

    **第四步（$\mu=0$ 被 Slater 点排除）**：若 $\mu=0$，则 $\alpha\ge0$，且对一切 $x\in D$ 有 $\lambda^Tc(x)+\nu^T(Ax-b)\ge\alpha\ge0$。取 Slater 点 $x_S$，由 $Ax_S=b$、$\lambda_i\ge0$、$c_i(x_S)<0$ 得 $0\ge\lambda^Tc(x_S)\ge0$，故 $\lambda_i=0$ 对一切 $i$；于是 $\nu^T(Ax-b)\ge0$ 对一切 $x\in D$。由 $(\lambda,\nu,\mu)\ne0$ 得 $\nu\ne0$；$A$ 行满秩故 $A^T\nu\ne0$。取 $e=-\varepsilon A^T\nu$，则

    $$\nu^T\big(A(x_S+e)-b\big)=-\varepsilon\|A^T\nu\|_2^2<0.$$

    因 $x_S\in\operatorname{int}D$，$\varepsilon$ 充分小时 $x_S+e\in D$，与上式矛盾。故 $\mu>0$。

    **结论**：分离超平面必有 $\mu>0$，归一化后得到高度恰为 $p^*$ 的支撑超平面，强对偶成立且对偶最优值可达。$\square$

证明只在第四步用到 Slater 条件：它排除 $\mu=0$，保证分离超平面在 $t$ 方向有非零系数；条件本身是充分而非必要的。定义 2.1 中仿射不等式的放宽版本同样成立，其论证只需把仿射约束单独处理，这里不再展开。

## 4. 分离超平面的两种出路

定理 3.1 的证明产出一张分离 $\mathcal{A}$ 与 $B$ 的超平面，系数 $(\lambda,\nu,\mu)$ 只有两种出路：

- $\mu>0$：除以 $\mu$ 归一化，得到高度恰为 $p^*$ 的支撑超平面，强对偶成立且对偶最优值可达；
- $\mu=0$：法向在 $t$ 方向没有分量，归一化无从进行，只能说明原问题不可行或可行域退化。

Slater 点只被用了两次：$c_i(x_S)<0$ 配上 $\lambda_i\ge0$ 把 $\lambda^Tc(x_S)$ 压成非正，$Ax_S=b$ 把等式项消掉；再用 $A$ 行满秩沿 $-A^T\nu$ 把 $x_S$ 挪动一点，就与 $\nu^T(Ax-b)\ge0$ 矛盾。所以 Slater 条件的作用可以一句话概括：**它保证 $\mu\ne0$**。反过来，Slater 条件不满足时，凸问题的最优解处也可能没有乘子（例 1），强对偶也可能成立而对偶最优不可达。

## 5. 鞍点刻画

强对偶还可以写成无约束的极小极大问题。下面的定义与定理中，$X$、$p^*$、$g$、$q^*$ 与[Lagrange 函数与弱对偶](duality-basics.md) 相同。

!!! abstract "定义 5.1（鞍点）"
    设 $x^*\in X$、$\lambda^*\ge0$、$\nu^*\in\mathbb{R}^p$。若对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$ 有

    $$L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*),$$

    则称 $(x^*,\lambda^*,\nu^*)$ 为 $L$ 的**鞍点**（saddle point）。

!!! abstract "定理 5.2（鞍点与强对偶的等价）"
    设 $x^*\in X$、$\lambda^*\ge0$、$\nu^*\in\mathbb{R}^p$。则以下两条等价：

    (i) 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$，有 $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$；

    (ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且强对偶 $p^*=q^*$ 成立。

??? note "证明"
    **要证**：条件 (i) 与 (ii) 等价，其中 (i) 是定义 5.1 的鞍点不等式。

    **已知**：$g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$（兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 定义 2.1）；弱对偶 $q^*\le p^*$（同页定理 3.1）；$x^*$ 可行时 $c_i(x^*)\le0$、$Ax^*=b$，且 $\lambda\ge0$ 使乘子项非正。

    **第一步（(i) ⇒ (ii)：右半给极小、左半给可行）**：右半即 $L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$ 对一切 $x$ 成立，故 $g(\lambda^*,\nu^*)=L(x^*,\lambda^*,\nu^*)$。左半写成 $f(x^*)+\sum_i\lambda_ic_i(x^*)+\nu^T(Ax^*-b)\le L(x^*,\lambda^*,\nu^*)$，右端与 $\lambda,\nu$ 无关，故左端必须有上界：若某 $c_i(x^*)>0$，令 $\lambda_i\to+\infty$ 即矛盾；若 $Ax^*-b\ne0$，取 $\nu=s(Ax^*-b)$、$s\to+\infty$ 也矛盾。故 $x^*\in X$。

    **第二步（(i) ⇒ (ii)：夹成一条链）**：由可行性得 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)$；左半在 $(\lambda,\nu)=(0,0)$ 处给出 $f(x^*)\le L(x^*,\lambda^*,\nu^*)$，故两者相等。于是

    $$p^*\le f(x^*)=g(\lambda^*,\nu^*)\le q^*\le p^*,$$

    首尾相等说明四个量全部相等，(ii) 成立。

    **第三步（(ii) ⇒ (i)）**：由 $g(\lambda^*,\nu^*)=q^*=p^*$ 得 $L(x,\lambda^*,\nu^*)\ge p^*$ 对一切 $x$ 成立；又可行性给出 $L(x^*,\lambda^*,\nu^*)\le f(x^*)=p^*$，故 $L(x^*,\lambda^*,\nu^*)=p^*$，右半不等式成立。对任意 $\lambda\ge0$、$\nu$，用 $x^*$ 可行把乘子项压成非正，得 $L(x^*,\lambda,\nu)\le f(x^*)=L(x^*,\lambda^*,\nu^*)$，左半也成立。

    **结论**：鞍点、原问题与对偶问题同时取到最优、强对偶成立三者是同一件事。$\square$

鞍点把强对偶改写成无约束的极小极大问题：$x$ 一侧做极小，$(\lambda,\nu)$ 一侧做极大。这正是[对偶算法](dual-algorithms.md) 与[增广拉格朗日函数法](alm.md) 的出发点——交替地极小化、极大化 $L$，或在 $L$ 上加二次罚改善条件数。

## 例题

!!! example "例 1（Slater 条件失效时乘子可以不存在）"
    考虑 $\min_x\ x$，$\text{s.t.}\ \ x^2\le0$。验证它不满足 Slater 条件，并说明最优解处不存在 Lagrange 乘子。

??? note "解答"
    约束 $c(x)=x^2\le0$ 的可行集只有 $x=0$：$x\ne0$ 时 $x^2>0$。故 $p^*=0$，且 $f(x)=x$、$c(x)=x^2$ 都凸。Slater 条件要求存在 $x$ 使 $x^2<0$，无解，故 Slater 条件失效。在 $x^*=0$ 处 $\nabla c(0)=0$，稳定性条件 $\nabla f(0)+\lambda\nabla c(0)=1$ 对任何 $\lambda\ge0$ 都不等于零，故最优解处不存在 Lagrange 乘子。

    这个例子还说明强对偶成立不等于对偶最优可达：$g(\lambda)=\inf_x(x+\lambda x^2)$ 在 $\lambda>0$ 时为 $-1/(4\lambda)$，在 $\lambda=0$ 时为 $-\infty$，故 $q^*=0=p^*$，但 $\lambda$ 取不到使 $g=0$ 的有限值。凸性保证局部最优即全局最优，却保证不了乘子的存在。

!!! example "例 2（$\ell_1$ 正则化问题的对偶与强对偶）"
    取 $b=(2,1/2)^T$、$\tau=1$，求 $\min_x\{\tfrac12\|x-b\|^2+\tau\|x\|_1\}$ 的对偶问题、对偶最优解与最优值，并验证 Slater 条件。

??? note "解答"
    令 $r=x-b$，问题等价于 $\min_{x,r}\{\tfrac12\|r\|^2+\tau\|x\|_1\}$，$\text{s.t.}\ r-x+b=0$。取乘子 $\nu\in\mathbb{R}^2$，

    $$L(x,r,\nu)=\tfrac12\|r\|^2+\tau\|x\|_1+\nu^T(r-x+b)=\tfrac12\|r\|^2+\nu^Tr+\tau\|x\|_1-\nu^Tx+b^T\nu.$$

    关于 $r$ 的极小为 $-\tfrac12\|\nu\|^2$；关于 $x$ 的极小当 $\|\nu\|_\infty\le\tau$ 时为零，否则为 $-\infty$。故对偶问题为

    $$\max_{\nu}\ \left\{b^T\nu-\tfrac12\|\nu\|^2\right\}\qquad\text{s.t.}\ \ \|\nu\|_\infty\le\tau.$$

    取 $\tau=1$、$b=(2,1/2)^T$，最优解为 $\nu^*=(1,1/2)^T$（把 $b$ 逐分量截断到 $[-1,1]$），$q^*=b^T\nu^*-\tfrac12\|\nu^*\|^2=\tfrac94-\tfrac58=\tfrac{13}{8}$。原问题解为软阈值 $x^*=(1,0)^T$，此时 $\tfrac12\|x^*-b\|^2+\|x^*\|_1=\tfrac12\cdot\tfrac54+1=\tfrac{13}{8}=q^*$，强对偶成立。

    改造后的问题没有不等式约束，Slater 条件空真；取 $x=b$、$r=0$ 即满足等式，故定理 3.1 也保证这个强对偶。

## 习题

1. 对 $\min\{x^2:\ 1-x\le0\}$ 写出对偶函数与对偶问题，验证 Slater 条件与强对偶，并求出最优乘子。
2. 说明定义 2.1 中仿射不等式的放宽条款是必要的：取 $a\in\mathbb{R}^n\setminus\{0\}$、$b\in\mathbb{R}$，说明 $a^Tx\le b$ 与 $-a^Tx\le-b$ 同时出现时严格可行点不存在，但问题仍满足放宽后的 Slater 条件。

??? note "习题答案"
    **1.** $L(x,\lambda)=x^2+\lambda(1-x)$，$\lambda\ge0$，$\inf_xL(x,\lambda)=\inf_x(x^2-\lambda x+\lambda)=\lambda-\lambda^2/4$，对偶问题 $\max_{\lambda\ge0}\{\lambda-\lambda^2/4\}$，最优 $\lambda^*=2$、$q^*=1$。原问题 $p^*=1$（$x^*=1$），故强对偶成立；Slater 条件成立（取 $x=2$ 得 $1-2=-1<0$），故定理 3.1 保证对偶最优值可达，最大值点即 $\lambda^*=2$。

    **2.** 两个不等式同时成立等价于 $a^Tx=b$。严格版本要求 $a^Tx<b$ 且 $a^Tx>b$，矛盾，故不存在严格可行点；放宽条款把这两个仿射约束排除在严格性要求之外，只要求 $a^Tx\le b$ 与 $-a^Tx\le-b$，即 $a^Tx=b$。取 $D=\mathbb{R}^n$ 且 $a\ne0$，$x=ba/\|a\|^2$ 满足 $a^Tx=b$，故放宽后的 Slater 条件成立。这条放宽使「用两个不等式表示等式约束」的改写不被误判为病态。

## 相关页面

- 上级：[对偶理论](duality.md)（三页分工与阅读路线）
- 兄弟页：[Lagrange 函数与弱对偶](duality-basics.md)、[互补松弛与敏感性](duality-sensitivity.md)
- 后续：[最优性条件](optimality.md)（KKT 条件）
- 本区索引：[最优化](index.md)

# Slater 条件与鞍点

弱对偶无条件成立，但「下界能否顶到 $p^*$」并不自动为真：即便原问题是凸的，也可能出现对偶间隙。本页说明强对偶需要什么附加条件，给出最常用的 Slater 约束品性及其强对偶定理（用分离超平面定理写成完整证明），再把这套结论翻译成一个无约束的极小极大问题——鞍点刻画。

!!! tip "前置与后续"
    前置：兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 的 Lagrange 函数、对偶函数、弱对偶原理与支撑函数，[凸集](convex-sets.md) 的分离超平面定理，[凸函数](convex-functions.md) 的凸性判别。后续：兄弟页[互补松弛与敏感性](duality-sensitivity.md) 在强对偶成立时读最优解与乘子；[最优性条件](optimality.md) 用本页的结论推出 KKT 条件，[对偶算法](dual-algorithms.md) 与[增广拉格朗日函数法](alm.md) 直接迭代对偶问题。

## 1. 强对偶为什么需要额外条件

强对偶 $p^*=q^*$ 对一般问题通常不成立，对凸问题也可能失效。失效的机理在[Lagrange 函数与弱对偶](duality-basics.md) 的命题 5.1 里已经露出来：对偶值是支撑扰动集 $A$ 的超平面高度，而 $p^*$ 是射线 $B=\{(0,0,s):s<p^*\}$ 的顶点高度，两者只有在分离超平面于 $t$ 方向有非零系数时才相等。

系数为零的情形被称作「可行域退化」：约束把可行集压成低维集合，任何从严格可行点出发的移动都被约束卡死，于是分离超平面的法向在 $t$ 方向没有分量（超平面与 $t$ 轴平行），归一化无从进行。要排除这种病态，需要在凸性之外补一个**约束品性条件**（constraint qualification condition）：一条只涉及可行性、不涉及最优性的可验证假设。

## 2. Slater 约束品性

!!! abstract "定义 2.1（Slater 约束品性）"
    考虑凸优化问题

    $$\min_{x\in D}f(x),\qquad \text{s.t.}\ \ c_i(x)\le0\ (i=1,\dots,m),\ \ Ax=b.$$

    若存在 $x\in\operatorname{relint}D$ 满足 $c_i(x)<0\ (i=1,\dots,m)$ 且 $Ax=b$，则称此问题满足 **Slater 约束品性**（Slater constraint qualification），也称 **Slater 条件**。这里 $\operatorname{aff}D$ 是 $D$ 的仿射包，$\operatorname{relint}D=\{x\in D:\exists r>0,\ B(x,r)\cap\operatorname{aff}D\subseteq D\}$ 是 $D$ 的**相对内点集**。若前 $k$ 个不等式约束是仿射的，条件可放宽为 $c_i(x)\le0\ (i\le k)$、$c_i(x)<0\ (i>k)$。

相对内点是内点的推广：维数不足的集合（如 $\mathbb{R}^3$ 中的一张平面片）没有内点，但在自己的仿射包里可以有相对内点。Slater 条件只要求存在一个严格可行的相对内点；对仿射不等式不作严格性要求，因为「两个方向都取等号」的约束组合（如 $a^Tx\le b$ 与 $a^Tx\ge b$ 同时出现）本来就没有严格可行点。

## 3. Slater 强对偶定理

!!! abstract "定理 3.1（Slater 强对偶定理）"
    若凸优化问题满足 Slater 条件，则强对偶成立，即 $p^*=q^*$。进一步，若 $q^*>-\infty$，则对偶最优值可达：存在对偶可行点 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=p^*$。

??? note "证明"
    **要证**：Slater 条件下 $p^*=q^*$；且当 $q^*>-\infty$ 时存在对偶可行点 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=p^*$。

    **已知**：分离超平面定理（[保凸运算与分离超平面](convex-sets-operations.md) 定理 5.1）：两个不相交的凸集可被一张超平面分离——本页的两个集合只有相对内点，故用的是它的相对内部形式；兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 命题 5.1 的扰动集 $A$ 与恒等式 $g(\lambda,\nu)=\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}$；弱对偶（同页定理 3.1）；$f$ 与各 $c_i$ 凸，即问题凸；Slater 条件给出 $x_S\in\operatorname{int}D$ 满足 $c_i(x_S)<0$、$Ax_S=b$。为简化记号，设 $\operatorname{relint}D=\operatorname{int}D$、$A$ 行满秩、$p^*$ 有限。

    **第一步：构造两个不相交的凸集。** 取 $B=\{(0,0,s)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}:s<p^*\}$，即第三坐标轴上一段向下的半射线。先说明 $A$ 凸：设 $(u_j,v_j,t_j)\in A$ 由 $x_j\in D$ 实现（$j=1,2$），取 $x=\theta x_1+(1-\theta)x_2$，则由 $c_i$ 凸、$f$ 凸与 $A$ 的线性性，

    $$c_i(x)\le\theta c_i(x_1)+(1-\theta)c_i(x_2)\le\theta u_{1i}+(1-\theta)u_{2i},\quad Ax-b=\theta(Ax_1-b)+(1-\theta)(Ax_2-b),\quad f(x)\le\theta t_1+(1-\theta)t_2,$$

    故 $\theta(u_1,v_1,t_1)+(1-\theta)(u_2,v_2,t_2)$ 由同一个 $x$ 实现，仍属于 $A$。$B$ 显然凸（一条直线上的一段，对凸组合封闭）。再说明 $A\cap B=\varnothing$：若 $(0,0,t)\in A\cap B$，则存在 $x\in D$ 使 $c_i(x)\le0$、$Ax=b$、$f(x)\le t<p^*$，即 $x$ 可行而目标值小于最优值，矛盾。

    **第二步：分离，并把三个系数的符号定下来。** 由第一步与分离超平面定理，存在 $(\lambda,\nu,\mu)\ne0$ 与实数 $\alpha$ 使

    $$\lambda^Tu+\nu^Tv+\mu t\ge\alpha\ \ \big((u,v,t)\in A\big),\qquad \lambda^Tu+\nu^Tv+\mu t\le\alpha\ \ \big((u,v,t)\in B\big).$$

    下面三个符号的定法都用“某个集合在该方向上无界”。(i) $\mu\ge0$：$B$ 中的点形如 $(0,0,t)$ 而 $t$ 可取任意小于 $p^*$ 的值；若 $\mu<0$，令 $t\to-\infty$ 则左端 $\mu t\to+\infty$，与“$\le\alpha$”矛盾。(ii) $\lambda_i\ge0$：$A$ 对 $u_i$ 单调——若 $(u,v,t)$ 由 $x$ 实现，则把 $u_i$ 换成更大的值后同一个 $x$ 仍是实现者，故仍属 $A$；若某 $\lambda_i<0$，令 $u_i\to+\infty$ 则左端 $\to-\infty$，与“$\ge\alpha$”矛盾。(iii) $\mu p^*\le\alpha$：由分离不等式中关于 $B$ 的那一半，$\mu t\le\alpha$ 对一切 $t<p^*$ 成立，令 $t\uparrow p^*$ 即得。

    **第三步：$\mu>0$ 时归一化，得到强对偶与可达性。** 对任意 $x\in D$，向量 $(c(x),Ax-b,f(x))$ 按定义属于 $A$（三条要求都取等号），代入分离不等式，得 $\lambda^Tc(x)+\nu^T(Ax-b)+\mu f(x)\ge\alpha\ge\mu p^*$；两边除以正数 $\mu$，记 $\lambda^*=\lambda/\mu$、$\nu^*=\nu/\mu$，则 $\lambda^*\ge0$ 且

    $$L(x,\lambda^*,\nu^*)=f(x)+\lambda^{*T}c(x)+\nu^{*T}(Ax-b)\ \ge\ p^*\qquad(\forall x\in D),$$

    而 $x\notin D$ 时 $L(x,\lambda^*,\nu^*)=+\infty$，不等式自动成立，故 $g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)\ge p^*$。另一方面弱对偶（兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 定理 3.1）给出 $g(\lambda^*,\nu^*)\le p^*$，两式合并得 $g(\lambda^*,\nu^*)=p^*$。于是 $q^*\ge g(\lambda^*,\nu^*)=p^*$，再与弱对偶的 $q^*\le p^*$ 合并得 $p^*=q^*$；又 $p^*$ 有限，故 $q^*=p^*>-\infty$，定理第二句的条件自动满足，且 $(\lambda^*,\nu^*)$ 就是取到它的对偶可行点。

    **第四步：$\mu=0$ 时用 Slater 条件导出矛盾，故必有 $\mu>0$。** 由 $\mu=0$ 与 $\mu p^*\le\alpha$ 得 $\alpha\ge0$；把 $(c(x),Ax-b,f(x))\in A$ 代入第二步第一个不等式，并去掉乘零的 $\mu f(x)$，得

    $$\lambda^Tc(x)+\nu^T(Ax-b)\ \ge\ \alpha\ \ge\ 0\qquad(\forall x\in D).$$

    取 Slater 点 $x_S$：由 $Ax_S=b$ 代入上式得 $\lambda^Tc(x_S)\ge0$；另一方面 $c_i(x_S)<0$ 与 $\lambda_i\ge0$ 给出逐项 $\lambda_ic_i(x_S)\le0$，求和得 $\lambda^Tc(x_S)\le0$。两者推出 $\lambda^Tc(x_S)=0$，而每一项都 $\le0$，故 $\lambda_i=0\ (i\in I)$。此时上式化为

    $$\nu^T(Ax-b)\ \ge\ 0\qquad(\forall x\in D).$$

    又 $(\lambda,\nu,\mu)\ne0$ 而 $\lambda=0$、$\mu=0$，故 $\nu\ne0$；$A$ 行满秩等价于 $A^T$ 列满秩，故 $A^T\nu\ne0$。取 $e=-\epsilon A^T\nu$（$\epsilon>0$），则 $Ae=-\epsilon AA^T\nu$，从而

    $$\nu^T\big(A(x_S+e)-b\big)=\nu^T(Ax_S-b)-\epsilon\|A^T\nu\|_2^2=-\epsilon\|A^T\nu\|_2^2<0.$$

    而 $x_S\in\operatorname{int}D$，故 $\epsilon$ 充分小时 $x_S+e\in D$，这与 $\nu^T(Ax-b)\ge0$ 对一切 $x\in D$ 成立矛盾。故 $\mu>0$。

    **结论**：Slater 条件的作用是排除 $\mu=0$；$\mu>0$ 时归一化的分离超平面就是高度恰为 $p^*$ 的支撑超平面，故强对偶成立且对偶最优值可达。$\square$

## 4. 证明骨架：Slater 条件排除了什么

第三步与第四步的分工值得单独记一遍：整条证明的产物是一张分离超平面，它的系数 $(\lambda,\nu,\mu)$ 只有两条出路。

- $\mu>0$：除以 $\mu$ 归一化，超平面就是高度恰为 $p^*$ 的支撑超平面，强对偶成立且对偶最优值可达；这就是第三、四步最终得到的 $(\lambda^*,\nu^*)=(\lambda/\mu,\nu/\mu)$。
- $\mu=0$：归一化无从进行，分离超平面的法向在 $t$ 方向没有分量，只能说明原问题不可行或可行域退化；Slater 条件恰恰排除了这条出路。

第四步只用到 Slater 点的两件事：$c_i(x_S)<0$ 配上 $\lambda_i\ge0$ 把 $\lambda^Tc(x_S)$ 压成 $\le0$，$Ax_S=b$ 把等式项消掉。结论是 $\lambda=0$，再用 $A$ 行满秩沿方向 $-A^T\nu$ 把 $x_S$ 挪动一点点，就与「$\nu^T(Ax-b)\ge0$ 对一切 $x\in D$」矛盾。所以 Slater 条件的作用可以一句话概括：**它保证 $\mu\ne0$**。

反过来，Slater 条件不满足时，即使凸问题有全局最优解，也可能不存在任何乘子使 KKT 条件成立；例 1 给出一个这样的问题。

## 5. 鞍点刻画

对偶关系还可以用“零和博弈的平衡点”来刻画。若点 $(x^*,\lambda^*,\nu^*)$ 使 $L$ 关于 $x$ 取极小、关于 $(\lambda,\nu)$ 取极大，就称它为 $L$ 的**鞍点**（saddle point）。下面的定理说明：鞍点、强对偶、原问题与对偶问题同时取到最优，三者是一回事。记号沿用兄弟页[Lagrange 函数与弱对偶](duality-basics.md)：$X$、$p^*$、$g$、$q^*$ 如那里的定义。

!!! abstract "定理 5.1（鞍点与强对偶的等价）"
    设 $x^*\in X$，$\lambda^*\ge0$，$\nu^*\in\mathbb{R}^p$。则以下两条等价：

    (i) 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$，有 $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$；

    (ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且强对偶成立 $p^*=q^*$。

??? note "证明"
    **要证**：两条断言等价：(i) $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$ 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$ 成立；(ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且 $p^*=q^*$。

    **已知**：$x^*\in X$、$\lambda^*\ge0$、$\nu^*\in\mathbb{R}^p$；$g$ 与 $q^*$ 的定义（兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 定义 2.1、定义 3.1）；弱对偶 $q^*\le p^*$（同页定理 3.1）。两个方向都要用同一件事：$x^*$ 可行时乘子项非正。

    **第一步（(i) ⇒ (ii)：右半不等式给出极小点）。** (i) 的右半正是 $L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$ 对一切 $x\in\mathbb{R}^n$ 成立，即 $x^*$ 取到了 $L(\cdot,\lambda^*,\nu^*)$ 的下确界，故

    $$g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)=L(x^*,\lambda^*,\nu^*).$$

    **第二步（(i) ⇒ (ii)：左半不等式给出可行性）。** 左半写成显式形式（注意 $\nu$ 无符号限制，可正可负）：

    $$L(x^*,\lambda,\nu)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)+\nu^T(Ax^*-b)\ \le\ L(x^*,\lambda^*,\nu^*)\qquad(\forall\lambda\ge0,\ \forall\nu).$$

    右端是与 $\lambda,\nu$ 无关的实数，故左端必须有上界。若某个 $c_i(x^*)>0$，令对应 $\lambda_i\to+\infty$ 则左端 $\to+\infty$，矛盾；若 $Ax^*-b\ne0$，取 $\nu=s(Ax^*-b)$，左端含 $s\|Ax^*-b\|_2^2\to+\infty$（$s\to+\infty$），同样矛盾。故 $x^*\in X$。

    **第三步（(i) ⇒ (ii)：算出 $f(x^*)=L(x^*,\lambda^*,\nu^*)$）。** 由可行性（$c_i(x^*)\le0$、$\lambda^*\ge0$、$Ax^*=b$），上侧 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)$；反向取自左半在 $(\lambda,\nu)=(0,0)$ 处的取值 $f(x^*)=L(x^*,0,0)\le L(x^*,\lambda^*,\nu^*)$。两式合并得 $f(x^*)=L(x^*,\lambda^*,\nu^*)$。

    **第四步（(i) ⇒ (ii)：串成一条链，两端夹住）。** $x^*$ 可行给出 $p^*\le f(x^*)$；第一步给出 $f(x^*)=g(\lambda^*,\nu^*)$；上确界的定义给出 $g(\lambda^*,\nu^*)\le q^*$；弱对偶（兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 定理 3.1）给出 $q^*\le p^*$。合起来

    $$p^*\ \le\ f(x^*)=g(\lambda^*,\nu^*)\ \le\ q^*\ \le\ p^*,$$

    首尾相等，故四个量全部相等，对偶间隙为零，(ii) 成立。

    **第五步（(ii) ⇒ (i)：右侧不等式）。** 由 $g(\lambda^*,\nu^*)=p^*$ 与下确界的含义，$L(x,\lambda^*,\nu^*)\ge p^*$ 对一切 $x$ 成立；另一方面可行性给出 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)=p^*$。两式比较得 $L(x^*,\lambda^*,\nu^*)=p^*$，于是 $L(x,\lambda^*,\nu^*)\ge L(x^*,\lambda^*,\nu^*)$。

    **第六步（(ii) ⇒ (i)：左侧不等式）。** 对任意 $\lambda\ge0$ 与 $\nu$，用 $x^*$ 可行（$c_i(x^*)\le0$、$Ax^*=b$）把乘子项压成非正：

    $$L(x^*,\lambda,\nu)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)+\nu^T(Ax^*-b)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)\ \le\ f(x^*)=L(x^*,\lambda^*,\nu^*).$$

    **结论**：两个方向合起来给出 (i) $\iff$ (ii)，即鞍点、两端同时最优、强对偶三者是同一件事。$\square$

鞍点刻画把强对偶翻译成一个无约束的极小极大问题：$x^*$ 使 $L(\cdot,\lambda^*,\nu^*)$ 取极小，$(\lambda^*,\nu^*)$ 使 $L(x^*,\cdot,\cdot)$ 取极大，因而 $L(x^*,\lambda^*,\nu^*)$ 同时是两侧的最优值。这正是[对偶算法](dual-algorithms.md) 的出发点：交替地对 $x$ 做极小、对 $(\lambda,\nu)$ 做极大，把带约束问题拆成两个容易求解的子问题；[增广拉格朗日函数法](alm.md) 则在 $L$ 上再加一项二次罚，改善对偶问题的条件数。

## 例题

!!! example "例 1（Slater 条件失效：最优解处没有乘子）"
    考虑 $\min_x\ x$，$\text{s.t.}\ \ x^2\le0$。说明它不满足 Slater 条件，并解释为什么最优解处不存在 Lagrange 乘子。

??? note "解答"
    约束 $c(x)=x^2\le0$ 的可行集只有 $x=0$ 一个点（$x\ne0$ 时 $x^2>0$），唯一可行点就是 $x=0$，而此处 $\nabla c(0)=0$，稳定性条件 $\nabla f(0)+\lambda\nabla c(0)=1$ 无法取零，故 $x=0$ 处不存在 Lagrange 乘子。

    再验证 Slater 条件：目标 $f(x)=x$ 与约束 $c(x)=x^2$ 都凸，$D=\mathbb{R}$，$\operatorname{relint}D=\mathbb{R}$；条件要求存在 $x$ 使 $x^2<0$，无解，故 Slater 条件不成立，与定理 3.1 的前提不符，乘子不存在并不矛盾。

    这也说明为什么约束品性不能省：凸性只保证局部最优即全局最优，保证不了乘子的存在，而后者要靠可行域在某点附近「动得开」。

!!! example "例 2（$\ell_1$ 正则化问题的对偶与强对偶）"
    取 $A=I$、$b=(2,1/2)^T$、$\mu=1$，求 $\min_x\{\tfrac12\|x-b\|^2+\mu\|x\|_1\}$ 的对偶问题、对偶最优解与最优值。

??? note "解答"
    令 $r=x-b$，问题等价于 $\min_{x,r}\{\tfrac12\|r\|^2+\mu\|x\|_1\}$，$\text{s.t.}\ r=x-b$。取乘子 $\lambda\in\mathbb{R}^2$，

    $$L(x,r,\lambda)=\tfrac12\|r\|^2+\mu\|x\|_1-\lambda^T(x-b-r)=\tfrac12\|r\|^2+\lambda^Tr+\mu\|x\|_1-\lambda^Tx+b^T\lambda.$$

    关于 $r$ 的极小为 $-\tfrac12\|\lambda\|^2$；关于 $x$ 的极小当 $\|\lambda\|_\infty\le\mu$ 时为零，否则为 $-\infty$。故对偶问题为

    $$\max_{\lambda}\ \left\{b^T\lambda-\tfrac12\|\lambda\|^2\right\}\qquad \text{s.t.}\ \ \|\lambda\|_\infty\le\mu,$$

    这是箱约束下的强凹二次规划。取 $\mu=1$、$b=(2,1/2)^T$，最优解为 $\lambda^*=(1,1/2)^T$（即把 $b$ 逐分量截断到 $[-1,1]$），$q^*=b^T\lambda^*-\tfrac12\|\lambda^*\|^2=\tfrac94-\tfrac58=\tfrac{13}{8}$。

    原问题的解为软阈值 $x^*=(1,0)^T$，此时 $\tfrac12\|x^*-b\|^2+\|x^*\|_1=\tfrac12\cdot\tfrac54+1=\tfrac{13}{8}=q^*$，强对偶成立。

    这个问题的约束只有线性等式，Slater 条件取 $x=(2,1/2)^T$（目标有定义、等式成立）即满足，故强对偶也由定理 3.1 保证。

## 习题

1. 对 $\min\{x^2:\ 1-x\le0\}$ 写出对偶函数与对偶问题，验证 Slater 条件与强对偶，并说明互补松弛的含义。
2. 证明定义 2.1 中「前 $k$ 个仿射不等式不作严格性要求」这一放宽条款是必要的：取 $a\in\mathbb{R}^n$、$b\in\mathbb{R}$，说明 $a^Tx\le b$ 与 $-a^Tx\le-b$ 同时出现时严格可行点不存在，但问题仍满足放宽后的 Slater 条件。

??? note "习题答案"
    **1.** $L(x,\lambda)=x^2+\lambda(1-x)$，$\lambda\ge0$，$\inf_x L(x,\lambda)=\inf_x(x^2-\lambda x+\lambda)=\lambda-\lambda^2/4$，对偶问题 $\max_{\lambda\ge0}\{\lambda-\lambda^2/4\}$，最优 $\lambda^*=2$，$q^*=1$。原问题 $p^*=1$（$x^*=1$），故强对偶成立；Slater 条件成立（取 $x=2$ 得 $1-2=-1<0$）。互补松弛 $\lambda^*(1-x^*)=2\cdot0=0$ 自动满足，且 $\lambda^*>0$ 表明约束 $1-x\le0$ 是紧约束。

    **2.** 两个不等式同时成立等价于 $a^Tx=b$。严格版本要求某点使两式同时严格成立，即 $a^Tx<b$ 且 $a^Tx>b$，矛盾，故不存在严格可行点，问题不满足严格形式的 Slater 条件。放宽条款把这两个仿射约束排除在严格性要求之外，只要求 $a^Tx\le b$ 与 $-a^Tx\le-b$，即 $a^Tx=b$；取 $D=\mathbb{R}^n$ 且 $a\ne0$ 时 $x=ba/\|a\|^2$ 就是这样的点（$a^Ta/\|a\|^2=1$），故放宽后的 Slater 条件成立。这条放宽正是为了让「等式约束写成两个不等式」的等价改写不被误判为病态。

## 相关页面

- 兄弟页：[Lagrange 函数与弱对偶](duality-basics.md)（$L$、$g$、对偶问题、弱对偶、支撑函数）
- 兄弟页：[互补松弛与敏感性](duality-sensitivity.md)（互补松弛、扰动问题、影子价格）
- 上级：[对偶理论](duality.md)（本主题的入口与三页分工）
- 先修：[凸集](convex-sets.md)（分离超平面定理）、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)（KKT 条件）、[对偶算法](dual-algorithms.md)、[增广拉格朗日函数法](alm.md)
- 本区索引：[最优化](index.md)

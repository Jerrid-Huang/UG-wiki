# ADMM 的推导与迭代格式

本页回答三个问题：ADMM 与增广拉格朗日函数法的差别只有一行，为什么这一行值得单独写出来；交替之后每一步的子问题到底在解什么，什么时候退化成邻近算子、什么时候退化成线性方程组；以及实践中通用的缩放形式怎样把乘子吸收进平方。最后从 Douglas–Rachford 分裂给出 ADMM 的来源：在拉格朗日对偶问题上做 DR 迭代，逐字得到原问题的 ADMM。

!!! tip "前置与后续"
    前置：[增广拉格朗日函数法](alm.md) 中的增广拉格朗日函数与乘子更新、[对偶理论](duality.md) 中的共轭函数与 Slater 条件、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 中的投影算子、[梯度类方法与加速](gradient-accelerated.md) 中的邻近算子。本页属于[交替方向乘子法](admm.md) 这一组：[ADMM 的收敛性](admm-convergence.md) 论证残差为什么趋于零，[ADMM 的应用与变体](admm-applications.md) 把子问题化简到能算。

## 1. 从增广拉格朗日到 ADMM

本页讨论**两块可分**的等式约束凸问题

$$\min_{x_1,x_2}\ f_1(x_1)+f_2(x_2)\quad\text{s.t.}\quad A_1x_1+A_2x_2=b, \tag{1}$$

其中 $f_i:\mathbb{R}^{n_i}\to\mathbb{R}\cup\{+\infty\}$ 是闭凸真函数（可以不光滑），$A_i\in\mathbb{R}^{m\times n_i}$，$b\in\mathbb{R}^m$。变量分裂的意义在于把“数据拟合项”与“正则项”分到两块：$f_1$ 光滑而 $f_2$ 非光滑时，两者所需的解法完全不同。

!!! abstract "定义 1.1（增广拉格朗日函数）"
    设罚因子 $\rho>0$、乘子 $y\in\mathbb{R}^m$，称

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+y^\top(A_1x_1+A_2x_2-b)+\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2 \tag{2}$$

    为问题 (1) 的**增广拉格朗日函数**。它与普通拉格朗日函数只差二次罚项；对等式约束问题，加入罚项不改变极小点，只改变子问题的条件数。

增广拉格朗日函数法的更新是“联合极小 + 乘子上升”：

$$(x_1^{k+1},x_2^{k+1})=\arg\min_{x_1,x_2}L_\rho(x_1,x_2,y^k),\qquad y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{3}$$

其中 $\tau$ 为步长。困难在于 (2) 中的二次项 $\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|^2$ 把两块耦合在一起，只有当 $A_1^\top A_2=0$ 时联合子问题才自动分离；而一般情形下联合求极小与直接解原问题一样难。

ADMM 的思路是：既然联合极小难，就轮流固定一块、只极小化另一块——这正是 Gauss–Seidel 式的做法。

!!! abstract "定义 1.2（交替方向乘子法）"
    给定初始点 $x_2^0$ 与乘子 $y^0$。对 $k=0,1,2,\dots$ 依次计算

    $$x_1^{k+1}=\arg\min_{x_1}L_\rho(x_1,x_2^k,y^k),\qquad x_2^{k+1}=\arg\min_{x_2}L_\rho(x_1^{k+1},x_2,y^k), \tag{4}$$

    $$y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{5}$$

    其中 $\rho>0$ 为罚因子，步长 $\tau$ 通常取值于 $(0,(1+\sqrt5)/2)$。

与 (3) 的唯一差别是 $x_2$ 步用的是刚算出的 $x_1^{k+1}$ 而不是 $x_1^{k}$。这个“用新信息”的细节让两个子问题各自只含一块变量，代价是 (3) 作为整体极小不再成立，收敛性必须另行论证，见 [ADMM 的收敛性](admm-convergence.md)。

## 2. 三个子问题

把 (4)(5) 写开，$x_1$ 步是“光滑项 + 线性项 + 二次项”的极小：

$$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2\Big\}, \tag{6}$$

$$x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+(y^k)^\top A_2x_2+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b\|_2^2\Big\}. \tag{7}$$

两式的共同结构是 $f_i$ 加一个关于 $A_ix_i$ 的二次函数。当 $f_i$ 非光滑时它写成邻近算子，当 $f_i$ 是二次函数时它写成线性方程组；若 $A_i=I$，则第一块就是对 $f_1$ 的邻近算子。

## 3. 缩放形式

记缩放乘子 $u=y/\rho$，可以把乘子与罚项合并成一个完整的平方，这是实践中更常用的写法。

!!! abstract "命题 3.1（缩放形式）"
    设 $u=y/\rho$，$w=A_1x_1+A_2x_2-b$，$w^{k+1}=A_1x_1^{k+1}+A_2x_2^{k+1}-b$。则

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+\frac{\rho}{2}\|w+u\|_2^2-\frac{\rho}{2}\|u\|_2^2,$$

    且当 $\tau=1$ 时 ADMM 迭代 (4)(5) 等价于

    $$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b+u^k\|_2^2\Big\},\qquad x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b+u^k\|_2^2\Big\},$$

    $$u^{k+1}=u^k+w^{k+1},\qquad y^k=\rho u^k.$$

??? note "推导"
    **目标**：把 $y^\top w+\frac{\rho}{2}\|w\|_2^2$ 配成关于 $w+u$ 的完整平方，由此读出缩放形式的三步迭代。

    **已知**：$u=y/\rho$；$w=A_1x_1+A_2x_2-b$，$w^{k+1}=A_1x_1^{k+1}+A_2x_2^{k+1}-b$；ADMM 迭代 (4)(5)，且 $\tau=1$。

    **第一步（展开平方并代入 $y=\rho u$）。** 这一步只是代数的“展开再合拢”，目的是让乘子项 $y^\top w$ 与二次项被同一个平方吸收。按定义逐项展开

    $$\frac{\rho}{2}\|w+u\|_2^2=\frac{\rho}{2}\|w\|_2^2+\rho\,w^\top u+\frac{\rho}{2}\|u\|_2^2=\frac{\rho}{2}\|w\|_2^2+y^\top w+\frac{1}{2\rho}\|y\|_2^2,$$

    最后一步用了 $\rho u=y$ 推出的两个等式 $\rho w^\top u=w^\top y$ 与 $\frac{\rho}{2}\|u\|_2^2=\frac{1}{2\rho}\|y\|_2^2$。

    **第二步（移项，得 $L_\rho$ 的缩放写法）。** 把 $\frac{1}{2\rho}\|y\|_2^2=\frac{\rho}{2}\|u\|_2^2$ 移到左边：$y^\top w+\frac{\rho}{2}\|w\|_2^2=\frac{\rho}{2}\|w+u\|_2^2-\frac{\rho}{2}\|u\|_2^2$。乘子项被吸收进平方，而末尾的 $-\frac{\rho}{2}\|u^k\|_2^2$ 只含 $u^k$，与 $(x_1,x_2)$ 无关，故不影响 (4) 的极小点。

    **第三步（读出三个子问题）。** 这一步把配方结果逐项对照 (6)(7)。把 $w=A_1x_1+A_2x_2-b$ 代回，$(x_1,x_2)$ 部分只剩 $f_1+f_2+\frac{\rho}{2}\|A_1x_1+A_2x_2-b+u^k\|_2^2$，于是 (6)(7) 变成两次“带偏置 $u^k$”的极小；再把 $y^{k+1}=y^k+\rho\,w^{k+1}$ 两边除以 $\rho>0$ 得 $u^{k+1}=u^k+w^{k+1}$，初值取 $u^0=y^0/\rho$ 后归纳即得 $y^k=\rho u^k$。

    **结论**：$L_\rho$ 的乘子项被吸收进平方，$\tau=1$ 时 ADMM 变为“两次带偏置 $u^k$ 的极小 + 累加残差 $u^{k+1}=u^k+r^{k+1}$”，且 $y^k=\rho u^k$。$\square$

缩放形式的好处是：$u^k$ 就是“原始残差的累积量”，$u^{k+1}=u^k+r^{k+1}$，停止判据与乘子尺度无关，程序里也不容易被 $\rho$ 的量纲干扰。

## 4. 与增广拉格朗日函数法的关系

三个算法是同一族方法的不同拆法。ALM 每步做一次**联合**极小，等价于在对偶问题上做一步邻近点算法；ADMM 把这次联合极小换成 Gauss–Seidel 式的两次单块极小，因而每步更便宜，但失去了联合极小的单调性；Douglas–Rachford 分裂是对偶侧视角，在对偶问题上做 DR 迭代就逐字得到原问题的 ADMM（下一节给出等价性证明）。因此 ADMM 的收敛理论、收敛率都可以由 DR 的非扩张性推出，这条路线与 [ADMM 的收敛性](admm-convergence.md) 里的 Lyapunov 论证互为印证。

## 5. Douglas–Rachford 分裂与等价性

考虑复合问题 $\min_x\ g(x)+h(x)$，$g,h$ 闭凸。取 $t>0$，**Douglas–Rachford 迭代**为

$$x^k=\mathrm{prox}_{th}(z^{k-1}),\qquad y^k=\mathrm{prox}_{tg}(2x^k-z^{k-1}),\qquad z^k=z^{k-1}+y^k-x^k. \tag{8}$$

把它写成不动点迭代 $z^k=F(z^{k-1})$，其中

$$F(z)=z+\mathrm{prox}_{tg}\big(2\,\mathrm{prox}_{th}(z)-z\big)-\mathrm{prox}_{th}(z),\qquad G(z)=z-F(z). \tag{9}$$

$F$ 与 $G$ 都是固定非扩张的（即 $(F(z)-F(\hat z))^\top(z-\hat z)\ge\|F(z)-F(\hat z)\|^2$），这一点由 $\mathrm{prox}_{th}$、$\mathrm{prox}_{tg}$ 的固定非扩张性直接推出。于是松弛迭代 $z^k=(1-\rho_k)z^{k-1}+\rho_kF(z^{k-1})$ 在 $\rho_k\in[\rho_{\min},\rho_{\max}]\subset(0,2)$ 时收敛到 $F$ 的不动点 $z^*$，再由 $\mathrm{prox}_{th}$ 的连续性得 $x^k\to x^*=\mathrm{prox}_{th}(z^*)$ 是 $g+h$ 的极小点：若 $z$ 是 $F$ 的不动点，则 $\mathrm{prox}_{tg}(2x-z)=x=\mathrm{prox}_{th}(z)$ 给出 $x-z\in t\partial g(x)$、$z-x\in t\partial h(x)$，相加得 $0\in\partial(g+h)(x)$。

!!! abstract "定理 5.1（DR 与 ADMM 的等价性）"
    对两块问题 (1)，取其拉格朗日对偶 $\max_z\ -b^\top z-f_1^*(-A_1^\top z)-f_2^*(-A_2^\top z)$，并令 $g(z)=b^\top z+f_1^*(-A_1^\top z)$、$h(z)=f_2^*(-A_2^\top z)$。则以步长 $t=\rho$ 对 $g+h$ 做 DR 迭代（取自变量替换 $w=z-x$ 后的等价形式）与问题 (1) 的 ADMM 迭代逐项一致：DR 的 $x^k$ 即 ADMM 的乘子 $y^{k-1}$，且不变式 $w^k=-\rho A_2x_2^{k-1}$ 成立。

??? note "证明"
    **要证**：在“DR 的 $x^k$ 即 ADMM 的乘子 $y^{k-1}$、不变式 $w^k=-\rho A_2x_2^{k-1}$”的对应下，DR 的三步与 ADMM 的三步逐项一致，即每步由同一个最优性条件刻画。

    **已知**：DR 迭代 (8)（步长 $t$）及其换元形式；对偶问题 $\max_z\big[-b^\top z-f_1^\ast(-A_1^\top z)-f_2^\ast(-A_2^\top z)\big]$ 与 $g(z)=b^\top z+f_1^\ast(-A_1^\top z)$、$h(z)=f_2^\ast(-A_2^\top z)$；ADMM 的三步 (6)(7)(5)（$\tau=1$）；[ADMM 的收敛性](admm-convergence.md) 中假设 2.1(i) 的子问题解唯一；$t=\rho$。

    **第一步（换元：把 DR 写成便于对照的形式）。** 这一步只做变量替换，目的是让 DR 的第一步看起来像“对 $x_1$ 求极小”。把 (8) 的中心点 $z^{k-1}$ 换成它相对 $x^k$ 的偏移 $w^k=z^{k-1}-x^k$：先是 $y^k=\mathrm{prox}_{tg}(2x^k-z^{k-1})=\mathrm{prox}_{tg}(x^k-w^k)$；随后 $z^k=z^{k-1}+y^k-x^k=y^k+w^k$，故 $x^{k+1}=\mathrm{prox}_{th}(z^k)=\mathrm{prox}_{th}(y^k+w^k)$，$w^{k+1}=z^k-x^{k+1}=y^k+w^k-x^{k+1}$。把 $y^k$ 改记作 $y^{k+1}$（纯为配合 ADMM 的指标），即得命题里写的三步。

    **第二步（第一式对应 $x_1$ 步）。** 这一步把“prox 的最优性条件”与“(6) 的一阶条件”对上。$y^{k+1}=\mathrm{prox}_{tg}(x^k-w^k)$ 的最优性条件是 $0\in t\partial g(y^{k+1})+(y^{k+1}-x^k+w^k)$；由 $g(z)=b^\top z+f_1^\ast(-A_1^\top z)$ 得 $\partial g(z)=b-A_1\partial f_1^\ast(-A_1^\top z)$（链式法则，$z\mapsto-A_1^\top z$ 线性），故存在 $x_1^k\in\partial f_1^\ast(-A_1^\top y^{k+1})$ 使 $y^{k+1}=x^k-w^k+t(A_1x_1^k-b)$。代入 $t=\rho$ 与 $x^k-w^k=y^{k-1}+\rho A_2x_2^{k-1}$，得 $y^{k+1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)$；而 (6) 的一阶条件恰是 $0\in\partial f_1(x_1^k)+A_1^\top\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)\big]$，即 $-A_1^\top y^{k+1}\in\partial f_1(x_1^k)$，由 Fenchel 恒等式 $v\in\partial f(x)\iff x\in\partial f^\ast(v)$ 化为同一个条件 $x_1^k\in\partial f_1^\ast(-A_1^\top y^{k+1})$。两边是同一个方程，加上子问题解唯一，这里的 $x_1^k$ 就是 ADMM 的那一个。

    **第三步（第二式对应 $x_2$ 步与乘子更新）。** 同样从 prox 的最优性条件出发：$x^{k+1}=\mathrm{prox}_{th}(y^{k+1}+w^k)$ 给出 $0\in t\partial h(x^{k+1})+(x^{k+1}-y^{k+1}-w^k)$，而 $\partial h(z)=-A_2\partial f_2^\ast(-A_2^\top z)$，故存在 $x_2^k\in\partial f_2^\ast(-A_2^\top x^{k+1})$ 使 $x^{k+1}=y^{k+1}+w^k+tA_2x_2^k$。把前两步的值代入：

    $$x^{k+1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)+\rho A_2x_2^k-\rho A_2x_2^{k-1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)=x^k+\rho(A_1x_1^k+A_2x_2^k-b),$$

    最后一步用了 $x^k=y^{k-1}$，式子正是 (5)（$\tau=1$），故 $x^{k+1}=y^k$。(7) 的一阶条件（即 [ADMM 的收敛性](admm-convergence.md) 中命题 1.1 的第一式）与 $-A_2^\top x^{k+1}\in\partial f_2(x_2^k)$ 是同一件事，再由 Fenchel 恒等式仍给出 $x_2^k\in\partial f_2^\ast(-A_2^\top x^{k+1})$：又是同一个方程。

    **第四步（恢复不变式，归纳成整条轨道）。** 把前几步的值代回 $w^{k+1}=y^{k+1}+w^k-x^{k+1}$：

    $$w^{k+1}=\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)\big]-\rho A_2x_2^{k-1}-\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)\big]=-\rho A_2x_2^k,$$

    不变式在下一步仍成立。DR 的起点 $z^0$ 本可任取，取成使 $x^1=y^0$、$w^1=-\rho A_2x_2^0$ 的那一个即可对齐初值；从这个对齐点出发，上述三段推导逐步保持对应关系。

    **结论**：DR 作用于对偶问题 $g+h$ 与 ADMM 作用于原问题 (1) 给出同一组迭代点——DR 的 $x^k$ 是 ADMM 的 $y^{k-1}$，DR 的 $x^{k+1}$ 是 ADMM 的 $y^{k}$。故 ADMM 的收敛性可归约到 $F$ 的固定非扩张性与 DR 的松弛收敛定理，与 [ADMM 的收敛性](admm-convergence.md) 的 Lyapunov 论证互为印证。$\square$

这条等价性解释了两件事：其一，(2) 中的罚因子 $\rho$ 与 DR 的步长 $t$ 是同一个量；其二，ADMM 的收敛性证明本质上是在证 $F$ 的迭代收敛，因此 Lyapunov 不等式里出现的 $\tau$ 上界 $(1+\sqrt5)/2$ 与 DR 的松弛参数区间 $(0,2)$ 是同源的。

## 例题

!!! example "例题 1.1（缩放乘子就是累积残差）"
    取 $\rho=2$、$\tau=1$、$u^0=0$。设前三步的原始残差依次为 $r^1=(1,0)^\top$、$r^2=(-0.5,0.25)^\top$、$r^3=(0.25,0.25)^\top$。求 $u^1,u^2,u^3$ 与 $y^3$。

??? note "解答"
    由命题 3.1 的 $u^{k+1}=u^k+r^{k+1}$ 递推：$u^1=(1,0)^\top$，$u^2=(0.5,0.25)^\top$，$u^3=(0.75,0.5)^\top$。

    又 $y^k=\rho u^k$ 且 $\rho=2$，故 $y^3=(1.5,1.0)^\top$。若改用 (5) 的 $y^{k+1}=y^k+\rho r^{k+1}$ 从 $y^0=0$ 直接累加，得到的就是这个结果——两种写法只差一个常数因子 $\rho$。

    $u^k$ 只记录累积了多少违反度，与 $\rho$ 的量纲无关；换一个 $\rho$ 重跑时 $u$ 的数值不变，$y$ 才随之缩放。这正是缩放形式在程序里更稳妥的原因。

## 习题

1. 证明：若 $A_1^\top A_2=0$，则 (3) 的联合极小与 (4) 的交替极小给出同一对 $(x_1^{k+1},x_2^{k+1})$，从而 ADMM 与 ALM 的原始变量序列完全相同。
2. 由 $u^{k+1}=u^k+r^{k+1}$（$\tau=1$）证明 $u^k=u^0+\sum_{j=1}^k r^j$，并说明若某一步之后 $r^j\equiv0$，则 $u$ 与乘子都停止变化。
3. 证明 $\mathrm{prox}_{th}$ 是固定非扩张的：设 $u=\mathrm{prox}_{th}(x)$、$v=\mathrm{prox}_{th}(y)$，用次梯度单调性证明 $(u-v)^\top(x-y)\ge\|u-v\|^2$，并由此推出 $\|\mathrm{prox}_{th}(x)-\mathrm{prox}_{th}(y)\|\le\|x-y\|$。

??? note "习题答案"
    **1.** 把 (2) 的二次项按定义展开：$\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2=\frac{\rho}{2}\|A_1x_1-b\|_2^2+\rho(A_1x_1-b)^\top A_2x_2+\frac{\rho}{2}\|A_2x_2\|_2^2$，其中耦合部分 $\rho(A_1x_1-b)^\top A_2x_2=\rho\,(A_1x_1)^\top A_2x_2-\rho\,b^\top A_2x_2$。当 $A_1^\top A_2=0$ 时 $(A_1x_1)^\top A_2x_2=(x_1)^\top A_1^\top A_2x_2=0$，剩下的 $-\rho\,b^\top A_2x_2$ 只含 $x_2$，于是目标写成只含 $x_1$ 的部分加只含 $x_2$ 的部分。可分的极小等于各自极小，故联合极小与两次交替极小给出同一点；乘子按 (5) 更新，用的是同一个残差，迭代逐字相同。

    **2.** 逐次代入：$u^k=u^{k-1}+r^k=u^{k-2}+r^{k-1}+r^k=\cdots=u^0+\sum_{j=1}^k r^j$。若 $r^j=0$ 对一切 $j>k_0$ 成立，则和式在 $k\ge k_0$ 后不再增长，$u$ 固定；由 $y^k=\rho u^k$，乘子也固定，且 (5) 的更新量为 $\tau\rho r^{k+1}=0$。

    **3.** 由邻近算子的定义，$x-u\in t\partial h(u)$、$y-v\in t\partial h(v)$；由极大单调算子的单调性，$(x-u-y+v)^\top(u-v)\ge0$，即 $(u-v)^\top(x-y)\ge\|u-v\|^2$。再用 Cauchy–Schwarz：$\|u-v\|^2\le(x-y)^\top(u-v)\le\|x-y\|\cdot\|u-v\|$，$u\neq v$ 时约去 $\|u-v\|$ 得 $\|u-v\|\le\|x-y\|$。这同时给出固定非扩张与非扩张性，是第 5 节 DR 收敛论证的起点。

## 相关页面

- 本组：[交替方向乘子法](admm.md)（概览）、[ADMM 的收敛性](admm-convergence.md)、[ADMM 的应用与变体](admm-applications.md)
- 前身：[增广拉格朗日函数法](alm.md)、[对偶算法](dual-algorithms.md)
- 工具：[梯度类方法与加速](gradient-accelerated.md) 的邻近算子、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子、[对偶理论](duality.md) 的共轭函数
- 子问题：[最小二乘](../numerical-linear-algebra/least-squares.md) 的正规方程

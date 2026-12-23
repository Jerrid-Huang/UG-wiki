# ADMM 的推导与迭代格式

本页回答三个问题：交替方向乘子法（alternating direction method of multipliers，ADMM）与增广拉格朗日函数法（augmented Lagrangian method，ALM）只差一行，为什么这一行值得单独写出来；交替之后每个子问题到底在解什么，什么时候退化成邻近算子（proximal operator）、什么时候退化成线性方程组；以及实践中通用的缩放形式怎样把乘子吸收进平方。最后从 Douglas–Rachford 分裂（Douglas–Rachford splitting，DR）给出 ADMM 的来源：在拉格朗日对偶问题上做 DR 迭代，逐字得到原问题的 ADMM。

!!! tip "前置与后续"
    前置：[增广拉格朗日函数法](alm.md) 的增广拉格朗日函数与乘子更新、[对偶理论](duality.md) 的共轭函数与 Slater 条件、[梯度类方法与加速](gradient-accelerated.md) 的邻近算子。
    后续：本组读[ADMM 的收敛性](admm-convergence.md) 的残差论证与[ADMM 的应用与变体](admm-applications.md) 的子问题化简；对偶侧的同一迭代见[对偶算法](dual-algorithms.md)。

## 1. 从增广拉格朗日到 ADMM

本节先限定问题形状，再写出 ALM 的更新，最后看 ADMM 只改动了哪一步。考虑**两块可分**的等式约束凸问题

$$\min_{x_1,x_2}\ f_1(x_1)+f_2(x_2)\quad\text{s.t.}\quad A_1x_1+A_2x_2=b, \tag{1}$$

其中 $i=1,2$，$f_i:\mathbb{R}^{n_i}\to\mathbb{R}\cup\{+\infty\}$ 是闭凸真函数（可以不光滑），$A_i\in\mathbb{R}^{m\times n_i}$，$b\in\mathbb{R}^m$。**变量分裂**（variable splitting）把“数据拟合项”与“正则项”分到两块：$f_1$ 光滑而 $f_2$ 非光滑时，两者所需的解法完全不同。

!!! abstract "定义 1.1（增广拉格朗日函数）"
    设罚因子 $\rho>0$、乘子 $y\in\mathbb{R}^m$，称

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+y^\top(A_1x_1+A_2x_2-b)+\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2 \tag{2}$$

    为问题 (1) 的**增广拉格朗日函数**（augmented Lagrangian function）。

当 $y$ 取最优乘子 $y^^*$ 时，$x^^*$ 仍是它的极小点；罚项对约束违反度加二次代价，并改变子问题的条件数。ALM 的更新是“联合极小 + 乘子上升”：

$$(x_1^{k+1},x_2^{k+1})=\arg\min_{x_1,x_2}L_\rho(x_1,x_2,y^k),\qquad y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{3}$$

其中 $\tau$ 为步长。困难在于 (2) 中的二次项 $\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|^2$ 把两块耦合在一起，只有当 $A_1^\top A_2=0$ 时联合子问题才自动分离；一般情形下联合求极小与直接解原问题一样难。

ADMM 的思路是：既然联合极小难，就轮流固定一块、只极小化另一块——这正是 Gauss–Seidel 式的做法。

!!! abstract "定义 1.2（交替方向乘子法）"
    给定初始点 $x_2^0$ 与乘子 $y^0$。对 $k=0,1,2,\dots$ 依次计算

    $$x_1^{k+1}=\arg\min_{x_1}L_\rho(x_1,x_2^k,y^k),\qquad x_2^{k+1}=\arg\min_{x_2}L_\rho(x_1^{k+1},x_2,y^k), \tag{4}$$

    $$y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{5}$$

    其中 $\rho>0$ 为罚因子，步长 $\tau$ 通常取值于 $(0,(1+\sqrt5)/2)$。

与 (3) 的唯一差别是 $x_2$ 步用的是刚算出的 $x_1^{k+1}$ 而不是 $x_1^{k}$。这个“用新信息”的细节让两个子问题各自只含一块变量，代价是 (3) 作为整体极小不再成立，收敛性必须另行论证，见 [ADMM 的收敛性](admm-convergence.md)。

## 2. 三个子问题

把 (4)(5) 写开，两块子问题分别是“光滑项 + 线性项 + 二次项”的极小：

$$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2\Big\}, \tag{6}$$

$$x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+(y^k)^\top A_2x_2+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b\|_2^2\Big\}. \tag{7}$$

记邻近算子为 $\mathrm{prox}_{tf}(v)=\arg\min_u\{f(u)+\frac{1}{2t}\|u-v\|_2^2\}$；它把“$f$ 小”与“离 $v$ 近”折中。下面的命题把两种常见出口写成闭式。

!!! abstract "命题 2.1（子问题的两种闭式）"
    其中 $i=1,2$，$j$ 是另一块的指标；把另一块固定在 $x_j^\#$（$x_1$ 步取 $x_2^k$，$x_2$ 步取 $x_1^{k+1}$），$i$ 块的子问题为

    $$\min_{x_i}\Big\{f_i(x_i)+(y^k)^\top A_ix_i+\frac{\rho}{2}\|A_ix_i+A_jx_j^\#-b\|_2^2\Big\}.$$

    (i) 若 $A_i=I$，则 $x_i^{k+1}=\mathrm{prox}_{\frac1\rho f_i}\big(b-A_jx_j^\#-\frac1\rho y^k\big)$，子问题是一次邻近算子。

    (ii) 若 $f_i(x_i)=\frac12x_i^\top Q_ix_i+q_i^\top x_i$、$Q_i$ 对称半正定且 $Q_i+\rho A_i^\top A_i$ 可逆，则 $x_i^{k+1}$ 是线性方程组的唯一解

    $$(Q_i+\rho A_i^\top A_i)x_i^{k+1}=\rho A_i^\top(b-A_jx_j^\#)-q_i-A_i^\top y^k.$$

??? note "证明"
    **目标**：证明 (i) 的子问题可以写成一次邻近算子，(ii) 的子问题等价于所给的线性方程组。

    **已知**：子问题 (6)(7)；邻近算子定义；$Q_i$ 对称半正定，$Q_i+\rho A_i^\top A_i$ 可逆。

    **第一步（配方，把线性项并入平方）**：对 (i) 取 $A_i=I$，记 $c=A_jx_j^\#-b$，则目标为 $f_i(x)+\frac\rho2\|x+c\|_2^2+(y^k)^\top x$。配方得

    $$\frac\rho2\|x+c\|_2^2+(y^k)^\top x=\frac\rho2\Big\|x-\Big(b-A_jx_j^\#-\frac1\rho y^k\Big)\Big\|_2^2-\frac{1}{2\rho}\|y^k\|_2^2,$$

    常数项与 $x$ 无关，故极小点由 $\arg\min_x\{f_i(x)+\frac{1}{2(1/\rho)}\|x-v\|_2^2\}$ 给出，$v=b-A_jx_j^\#-\frac1\rho y^k$，即 $\mathrm{prox}_{\frac1\rho f_i}(v)$。

    **第二步（二次函数求梯度并令其为零）**：对 (ii)，把 $\frac\rho2\|A_ix_i+A_jx_j^\#-b\|_2^2$ 展开后，子问题的梯度是

    $$(Q_i+\rho A_i^\top A_i)x_i+q_i+A_i^\top y^k+\rho A_i^\top(A_jx_j^\#-b).$$

    令其为零并移项，正是所给方程组；矩阵可逆且目标凸，故解存在唯一。

    **结论**：$A_i=I$ 时子问题退化为邻近算子，$f_i$ 为二次函数时退化为线性方程组。$\square$

命题 2.1 给出两条出口：$A_i=I$ 时调用一次邻近算子，$f_i$ 二次时解一次线性方程组；当两者都不满足时，通常把二次项线性化后再解，见 [ADMM 的应用与变体](admm-applications.md)。

## 3. 缩放形式

实际程序里几乎都用缩放形式：它把乘子吸收进平方，迭代中只需维护一个与 $\rho$ 无关的状态量。记**缩放乘子**（scaled dual variable）$u=y/\rho$，$w=A_1x_1+A_2x_2-b$，$w^{k+1}=A_1x_1^{k+1}+A_2x_2^{k+1}-b$，并记原始残差 $r^k=w^k$。

!!! abstract "命题 3.1（缩放形式）"
    设 $u=y/\rho$，则

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+\frac{\rho}{2}\|w+u\|_2^2-\frac{\rho}{2}\|u\|_2^2,$$

    且当 $\tau=1$ 时 ADMM 迭代 (4)(5) 等价于

    $$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b+u^k\|_2^2\Big\},\qquad x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b+u^k\|_2^2\Big\},$$

    $$u^{k+1}=u^k+w^{k+1},\qquad y^k=\rho u^k.$$

??? note "推导"
    **目标**：把 $y^\top w+\frac{\rho}{2}\|w\|_2^2$ 配成关于 $w+u$ 的完整平方，由此读出缩放形式的三步迭代。

    **已知**：$u=y/\rho$；$w=A_1x_1+A_2x_2-b$，$w^{k+1}=A_1x_1^{k+1}+A_2x_2^{k+1}-b$；ADMM 迭代 (4)(5)，且 $\tau=1$。

    **第一步（展开平方并代入 $y=\rho u$）**：按定义逐项展开

    $$\frac{\rho}{2}\|w+u\|_2^2=\frac{\rho}{2}\|w\|_2^2+\rho\,w^\top u+\frac{\rho}{2}\|u\|_2^2=\frac{\rho}{2}\|w\|_2^2+y^\top w+\frac{1}{2\rho}\|y\|_2^2,$$

    最后一步用了 $\rho u=y$ 推出的 $\rho w^\top u=w^\top y$ 与 $\frac{\rho}{2}\|u\|_2^2=\frac{1}{2\rho}\|y\|_2^2$。

    **第二步（移项，得 $L_\rho$ 的缩放写法）**：把 $\frac{1}{2\rho}\|y\|_2^2=\frac{\rho}{2}\|u\|_2^2$ 移到左边，得 $y^\top w+\frac{\rho}{2}\|w\|_2^2=\frac{\rho}{2}\|w+u\|_2^2-\frac{\rho}{2}\|u\|_2^2$。乘子项被吸收进平方，末尾的 $-\frac{\rho}{2}\|u^k\|_2^2$ 只含 $u^k$，与 $(x_1,x_2)$ 无关，故不影响 (4) 的极小点。

    **第三步（读出三步迭代）**：把 $w=A_1x_1+A_2x_2-b$ 代回，$(x_1,x_2)$ 部分只剩 $f_1+f_2+\frac{\rho}{2}\|A_1x_1+A_2x_2-b+u^k\|_2^2$，于是 (6)(7) 变成两次“带偏置 $u^k$”的极小；再把 $y^{k+1}=y^k+\rho\,w^{k+1}$ 两边除以 $\rho>0$ 得 $u^{k+1}=u^k+w^{k+1}$，初值取 $u^0=y^0/\rho$ 后归纳即得 $y^k=\rho u^k$。

    **结论**：$L_\rho$ 的乘子项被吸收进平方，$\tau=1$ 时 ADMM 变为“两次带偏置 $u^k$ 的极小 + 累加残差 $u^{k+1}=u^k+w^{k+1}$”，且 $y^k=\rho u^k$。$\square$

缩放形式的好处是：$u^k$ 是原始残差 $w$ 的累积量，$u^{k+1}=u^k+w^{k+1}$，停止判据与乘子尺度无关，程序里也不容易被 $\rho$ 的量纲干扰。

## 4. 与增广拉格朗日函数法的关系

ALM 每步做一次**联合**极小，等价于在对偶问题上做一步邻近点算法；ADMM 把这次联合极小换成 Gauss–Seidel 式的两次单块极小，因而每步更便宜，但失去了联合极小的单调性。DR 是同一件事的对偶侧视角：在对偶问题上做 DR 迭代就逐字得到原问题的 ADMM（下一节证明）。因此 ADMM 的收敛理论、收敛率都可以由 DR 的非扩张性推出，这条路线与 [ADMM 的收敛性](admm-convergence.md) 里的 Lyapunov 论证互为印证。

## 5. Douglas–Rachford 分裂与等价性

考虑复合问题 $\min_x\ g(x)+h(x)$，$g,h$ 为闭凸真函数。取 $t>0$，DR 迭代为

$$x^k=\mathrm{prox}_{th}(z^{k-1}),\qquad v^k=\mathrm{prox}_{tg}(2x^k-z^{k-1}),\qquad z^k=z^{k-1}+v^k-x^k. \tag{8}$$

把它写成不动点迭代 $z^k=F(z^{k-1})$，其中

$$F(z)=z+\mathrm{prox}_{tg}\big(2\,\mathrm{prox}_{th}(z)-z\big)-\mathrm{prox}_{th}(z),\qquad G(z)=z-F(z). \tag{9}$$

$F$ 与 $G$ 都是固定非扩张的（对一切 $z,\hat z$，$(F(z)-F(\hat z))^\top(z-\hat z)\ge\|F(z)-F(\hat z)\|^2$），这由 $\mathrm{prox}_{th}$、$\mathrm{prox}_{tg}$ 的固定非扩张性直接推出。于是对 $\alpha_k\in(0,2)$ 的松弛迭代 $z^k=(1-\alpha_k)z^{k-1}+\alpha_kF(z^{k-1})$ 收敛到 $F$ 的不动点（若不动点存在）；由 $\mathrm{prox}_{th}$ 的连续性，$x^k$ 也随之收敛，且在不动点处 $\mathrm{prox}_{tg}(2x-z)=x=\mathrm{prox}_{th}(z)$ 给出 $x-z\in t\partial g(x)$、$z-x\in t\partial h(x)$，相加得 $0\in\partial(g+h)(x)$，于是 $x$ 是 $g+h$ 的极小点。这正是 ADMM 收敛性可归约到 DR 的原因。

!!! abstract "定理 5.1（DR 与 ADMM 的等价性）"
    设 $f_1,f_2$ 为闭凸真函数，问题 (1) 可行，相关邻近算子取唯一值。取其拉格朗日对偶 $\max_z\big[-b^\top z-f_1^^*(-A_1^\top z)-f_2^^*(-A_2^\top z)\big]$，令 $g(z)=b^\top z+f_1^^*(-A_1^\top z)$、$h(z)=f_2^^*(-A_2^\top z)$，并以步长 $t=\rho$ 对 $g+h$ 做 DR 迭代（取自变量替换 $d=z-x$ 后的等价形式）。若初值按 $x^1=y^0$、$d^1=-\rho A_2x_2^0$ 对齐，则 DR 的 $x^k$ 即 ADMM 的乘子 $y^{k-1}$，且以 $d^k=z^{k-1}-x^k$ 记偏移时不变式 $d^k=-\rho A_2x_2^{k-1}$ 成立。

??? note "证明"
    **要证**：在“DR 的 $x^k$ 即 ADMM 的 $y^{k-1}$、不变式 $d^k=-\rho A_2x_2^{k-1}$”的对应下，DR 的三步与 ADMM 的三步逐项一致，即每步由同一个最优性条件刻画。

    **已知**：DR 迭代 (8)（步长 $t$）及偏移 $d^k=z^{k-1}-x^k$；对偶问题与 $g(z)=b^\top z+f_1^^*(-A_1^\top z)$、$h(z)=f_2^^*(-A_2^\top z)$；ADMM 的三步 (6)(7)(5)（$\tau=1$）；定理条件中的子问题解唯一；$t=\rho$；初值按 $x^1=y^0$、$d^1=-\rho A_2x_2^0$ 对齐；共轭函数满足 $v\in\partial f(x)\iff x\in\partial f^^*(v)$。

    **第一步（换元：把 DR 写成便于对照的形式）**：把 (8) 的中心点 $z^{k-1}$ 换成它相对 $x^k$ 的偏移 $d^k=z^{k-1}-x^k$。先是 $v^k=\mathrm{prox}_{tg}(2x^k-z^{k-1})=\mathrm{prox}_{tg}(x^k-d^k)$；随后 $z^k=z^{k-1}+v^k-x^k=v^k+d^k$，故 $x^{k+1}=\mathrm{prox}_{th}(z^k)=\mathrm{prox}_{th}(v^k+d^k)$，$d^{k+1}=z^k-x^{k+1}=v^k+d^k-x^{k+1}$。把 $v^k$ 记作 $y^{k+1}$（配合 ADMM 的指标），即得命题里写的三步。

    **第二步（第一式对应 $x_1$ 步）**：由归纳假设 $x^k=y^{k-1}$、$d^k=-\rho A_2x_2^{k-1}$（$k=1$ 时即初值对齐），这一步把 prox 的最优性条件与 (6) 的一阶条件对上。$y^{k+1}=\mathrm{prox}_{tg}(x^k-d^k)$ 的最优性条件是 $0\in t\partial g(y^{k+1})+(y^{k+1}-x^k+d^k)$；由 $g(z)=b^\top z+f_1^^*(-A_1^\top z)$ 得 $\partial g(z)=b-A_1\partial f_1^^*(-A_1^\top z)$（链式法则，$z\mapsto-A_1^\top z$ 线性），故存在 $x_1^k\in\partial f_1^^*(-A_1^\top y^{k+1})$ 使 $y^{k+1}=x^k-d^k+t(A_1x_1^k-b)$。代入 $t=\rho$ 与 $x^k-d^k=y^{k-1}+\rho A_2x_2^{k-1}$，得 $y^{k+1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)$；而 (6) 的一阶条件恰是 $0\in\partial f_1(x_1^k)+A_1^\top\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)\big]$，即 $-A_1^\top y^{k+1}\in\partial f_1(x_1^k)$，由共轭的次微分关系化为同一个条件 $x_1^k\in\partial f_1^^*(-A_1^\top y^{k+1})$。两边是同一个方程，加上子问题解唯一，这里的 $x_1^k$ 就是 ADMM 的那一个。

    **第三步（第二式对应 $x_2$ 步与乘子更新）**：同样从 prox 的最优性条件出发：$x^{k+1}=\mathrm{prox}_{th}(y^{k+1}+d^k)$ 给出 $0\in t\partial h(x^{k+1})+(x^{k+1}-y^{k+1}-d^k)$，而 $\partial h(z)=-A_2\partial f_2^^*(-A_2^\top z)$，故存在 $x_2^k\in\partial f_2^^*(-A_2^\top x^{k+1})$ 使 $x^{k+1}=y^{k+1}+d^k+tA_2x_2^k$。把前两步的值代入：

    $$x^{k+1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)+\rho A_2x_2^k-\rho A_2x_2^{k-1}=y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)=x^k+\rho(A_1x_1^k+A_2x_2^k-b),$$

    最后一步用了归纳假设 $x^k=y^{k-1}$，式子正是 (5)（$\tau=1$），故 $x^{k+1}=y^k$。(7) 的一阶条件与 $-A_2^\top x^{k+1}\in\partial f_2(x_2^k)$ 是同一件事，再由共轭的次微分关系给出 $x_2^k\in\partial f_2^^*(-A_2^\top x^{k+1})$：又是同一个方程。

    **第四步（恢复不变式，归纳成整条轨道）**：把前几步的值代回 $d^{k+1}=y^{k+1}+d^k-x^{k+1}$：

    $$d^{k+1}=\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)\big]-\rho A_2x_2^{k-1}-\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)\big]=-\rho A_2x_2^k,$$

    初值按 $x^1=y^0$、$d^1=-\rho A_2x_2^0$ 选取时两个对应式在 $k=1$ 成立；第二步到这一步的计算说明它们在 $k$ 成立会推出 $k+1$ 成立，故对整个轨道成立。

    **结论**：DR 作用于对偶问题 $g+h$ 与 ADMM 作用于原问题 (1) 给出同一组迭代点——DR 的 $x^k$ 是 ADMM 的 $y^{k-1}$，DR 的 $x^{k+1}$ 是 ADMM 的 $y^{k}$。故 ADMM 的收敛性可归约到 $F$ 的固定非扩张性与 DR 的松弛收敛定理，与 [ADMM 的收敛性](admm-convergence.md) 的 Lyapunov 论证互为印证。$\square$

这条等价性解释了两件事：其一，(2) 中的罚因子 $\rho$ 与 DR 的步长 $t$ 是同一个量；其二，ADMM 的收敛性证明可以转化为 $F$ 的迭代收敛，这与 [ADMM 的收敛性](admm-convergence.md) 的 Lyapunov 论证是两条相互印证的路线。

## 例题

!!! example "例 1（缩放乘子就是累积残差）"
    取 $\rho=2$、$\tau=1$、$u^0=0$。设前三步的原始残差依次为 $r^1=(1,0)^\top$、$r^2=(-0.5,0.25)^\top$、$r^3=(0.25,0.25)^\top$。求 $u^1,u^2,u^3$ 与 $y^3$。

??? note "解答"
    由命题 3.1 的 $u^{k+1}=u^k+w^{k+1}$（$w^{k+1}=r^{k+1}$）递推：$u^1=(1,0)^\top$，$u^2=(0.5,0.25)^\top$，$u^3=(0.75,0.5)^\top$。

    又 $y^k=\rho u^k$ 且 $\rho=2$，故 $y^3=(1.5,1.0)^\top$。若改用 (5) 的 $y^{k+1}=y^k+\rho r^{k+1}$ 从 $y^0=0$ 直接累加，得到的就是这个结果——两种写法只差一个常数因子 $\rho$。

    $u^k$ 只记录累积了多少违反度，与 $\rho$ 的量纲无关；换一个 $\rho$ 重跑时 $u$ 的数值不变，$y$ 才随之缩放。这正是缩放形式在程序里更稳妥的原因。

!!! example "例 2（一步迭代：线性方程组与邻近算子各用一次）"
    取 $A_1=A_2=1$、$b=0$、$f_1(x_1)=\frac12(x_1-2)^2$、$f_2(x_2)=|x_2|$，即

    $$\min_{x_1,x_2}\ \frac12(x_1-2)^2+|x_2|\quad\text{s.t.}\quad x_1+x_2=0.$$

    取 $\rho=1$、$\tau=1$、$x_2^0=0$、$y^0=0$，算前三步并核对极限点。

??? note "解答"
    $x_1$ 步是二次子问题：由命题 2.1(ii)，

    $$x_1^{k+1}=\frac{2-y^k-x_2^k}{2}.$$

    $x_2$ 步是 $\ell_1$ 的邻近算子：由命题 2.1(i) 与 [ADMM 的应用与变体](admm-applications.md) 的命题 3.1，阈值为 $1/\rho=1$，

    $$x_2^{k+1}=\operatorname{sign}(-x_1^{k+1}-y^k)\max\{|x_1^{k+1}+y^k|-1,0\}.$$

    逐步代入得

    | $k$ | $x_1^k$ | $x_2^k$ | $y^k$ |
    | :--- | ---: | ---: | ---: |
    | 0 | — | 0 | 0 |
    | 1 | 1 | 0 | 1 |
    | 2 | 0.5 | -0.5 | 1 |
    | 3 | 0.75 | -0.75 | 1 |

    迭代趋于 $(x_1^^*,x_2^^*,y^^*)=(1,-1,1)$：在这一点 $x_1$ 步给出 $x_1=(2-1+1)/2=1$，$x_2$ 步把 $-2$ 收缩为 $-1$，残差 $x_1+x_2=0$，故 $y$ 不再变化。这正是一阶最优性条件 $0\in\partial f_1(1)+A_1^\top y$ 与 $-A_2^\top y\in\partial f_2(-1)$ 的体现。

## 习题

1. 证明：若 $A_1^\top A_2=0$，则 (3) 的联合极小与 (4) 的交替极小给出同一对 $(x_1^{k+1},x_2^{k+1})$，从而 ADMM 与 ALM 的原始变量序列完全相同。

2. 证明 $\mathrm{prox}_{th}$ 是固定非扩张的：设 $u=\mathrm{prox}_{th}(x)$、$v=\mathrm{prox}_{th}(y)$，用次微分单调性证明 $(u-v)^\top(x-y)\ge\|u-v\|^2$，并由此推出 $\|\mathrm{prox}_{th}(x)-\mathrm{prox}_{th}(y)\|\le\|x-y\|$。

??? note "习题答案"
    **1.** 把 (2) 的二次项按定义展开：$\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2=\frac{\rho}{2}\|A_1x_1-b\|_2^2+\rho(A_1x_1-b)^\top A_2x_2+\frac{\rho}{2}\|A_2x_2\|_2^2$，其中耦合部分 $\rho(A_1x_1-b)^\top A_2x_2=\rho\,(A_1x_1)^\top A_2x_2-\rho\,b^\top A_2x_2$。当 $A_1^\top A_2=0$ 时 $(A_1x_1)^\top A_2x_2=(x_1)^\top A_1^\top A_2x_2=0$，剩下的 $-\rho\,b^\top A_2x_2$ 只含 $x_2$，于是目标写成只含 $x_1$ 的部分加只含 $x_2$ 的部分。可分的极小等于各自极小，故联合极小与两次交替极小给出同一点；乘子按 (5) 更新，用的是同一个残差，迭代逐字相同。

    **2.** 由邻近算子的定义，$x-u\in t\partial h(u)$、$y-v\in t\partial h(v)$；由 $\partial h$ 的单调性，$(x-u-y+v)^\top(u-v)\ge0$，即 $(u-v)^\top(x-y)\ge\|u-v\|^2$。再用 Cauchy–Schwarz：$\|u-v\|^2\le(x-y)^\top(u-v)\le\|x-y\|\cdot\|u-v\|$，$u\neq v$ 时约去 $\|u-v\|$ 得 $\|u-v\|\le\|x-y\|$。这同时给出固定非扩张与非扩张性，是第 5 节 DR 论证的起点。

## 相关页面

- 本组：[交替方向乘子法](admm.md)（概览）、[ADMM 的收敛性](admm-convergence.md)、[ADMM 的应用与变体](admm-applications.md)
- 前身：[增广拉格朗日函数法](alm.md)、[对偶算法](dual-algorithms.md)
- 工具：[梯度类方法与加速](gradient-accelerated.md) 的邻近算子、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子、[对偶理论](duality.md) 的共轭函数
- 子问题：[最小二乘问题](../numerical-linear-algebra/least-squares.md) 的正规方程

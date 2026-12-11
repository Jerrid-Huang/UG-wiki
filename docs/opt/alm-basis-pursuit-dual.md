# 基追踪与对偶视角

前两页给出 ALM 的格式与收敛性，本页看两个具体出口。一是基追踪问题：ALM 在这里有少见的有限步终止结论，罚因子固定就够，而乘子被解的次微分刻画。二是复合凸问题的对偶视角：ALM 的一步恰好是对偶问题的一步近似点迭代，这既解释了为什么子问题可以解得粗糙，也解释了为什么能对偶加速。

!!! tip "前置与后续"
    前置：[二次罚函数与乘子更新](alm-penalty-multiplier.md) 中的等式约束格式、[一般约束与收敛性](alm-general-constraints.md) 中的紧凑形式与收敛性、[对偶理论](./duality.md) 中的共轭函数与对偶函数。本页属于[增广拉格朗日函数法](alm.md) 这一组；后续可看[对偶算法](./dual-algorithms.md) 中的近似点方法、[交替方向乘子法](./admm.md) 的变量分裂，$\ell_1$ 范数与软阈值的背景见[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)。

## 1. 基追踪问题及其对偶

!!! abstract "定义 1.1（基追踪问题及其对偶）"
    设 $A\in\mathbb{R}^{m\times n}$（$m\le n$）、$b\in\mathbb{R}^m$。**基追踪问题**（basis pursuit）为 $\min\|x\|_1$ s.t. $Ax=b$；它的对偶问题是 $\min b^\top y$ s.t. $\|A^\top y\|_\infty\le1$，引入 $s\in\mathbb{R}^n$ 后可写成 $\min b^\top y$ s.t. $A^\top y-s=0$，$\|s\|_\infty\le1$。

## 2. 增广拉格朗日函数与迭代格式

!!! abstract "定义 2.1（基追踪问题的增广拉格朗日函数与迭代格式）"

    $$L_\sigma(x,\lambda)=\|x\|_1+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|_2^2,$$

    固定 $\sigma$ 时第 $k$ 步的更新为 $x^{k+1}=\arg\min_x\big\{\|x\|_1+\frac{\sigma}{2}\|Ax-b+\lambda^k/\sigma\|_2^2\big\}$，$\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$。

## 3. 乘子的次梯度刻画

!!! abstract "命题 3.1（乘子的次梯度刻画）"
    设 $x^{k+1}$ 是 $L_\sigma(\cdot,\lambda^k)$ 的全局极小点，则

    $$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1.$$

??? note "推导"
    **目标**：由子问题的全局极小性条件，推出 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$（即 $\lambda^{k+1}$ 落在 $\|x^{k+1}\|_1$ 的次微分的负像上）。

    **已知**：定义 2.1 的增广拉格朗日函数与更新式 $x^{k+1}=\arg\min_x\big\{\|x\|_1+\frac{\sigma}{2}\|Ax-b+\lambda^k/\sigma\|_2^2\big\}$、$\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$；$x^{k+1}$ 是该子问题的**全局**极小点；$\sigma>0$。

    **第一步（写出子问题的一阶条件）。** 这一步把“极小”换成次微分条件：$\|x\|_1$ 与二次项都是闭凸真函数，故全局极小点满足 $0\in\partial\|x\|_1\big|_{x^{k+1}}+\sigma A^\top\big(Ax^{k+1}-b+\lambda^k/\sigma\big)$（二次项的梯度是 $\sigma A^\top(Ax-b+\lambda^k/\sigma)$）。

    **第二步（认出括号就是新乘子除以 $\sigma$）。** 这一步是纯代入：把定义 2.1 的更新式移项得 $Ax^{k+1}-b=(\lambda^{k+1}-\lambda^k)/\sigma$，于是 $Ax^{k+1}-b+\lambda^k/\sigma=\lambda^{k+1}/\sigma$；乘上 $\sigma>0$ 后，第一步的 $\sigma A^\top(\cdot)$ 变成 $A^\top\lambda^{k+1}$。

    **第三步（移项成所需的包含式）。** 第一步的条件于是写成 $0\in\partial\|x^{k+1}\|_1+A^\top\lambda^{k+1}$，移项就得到 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$。这一步没有用到 $A$ 的任何性质，$A^\top\lambda^{k+1}$ 只是一个给定的向量。

    **结论**：$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$；又 $\partial|x_i|$ 在 $x_i\ne0$ 时只含 $\operatorname{sign}(x_i)$，故在 $x^{k+1}$ 的非零分量上这个包含退化为等式 $-A^\top\lambda^{k+1}=\operatorname{sign}(x^{k+1})$——乘子恰是“非零分量的符号”，这是定理 4.1 有限步终止论证的出发点。$\square$

## 4. 简单基追踪问题的有限步终止

!!! abstract "定理 4.1（简单基追踪问题的有限步终止）"
    设基追踪问题的可行域非空，$\{x^k\}$、$\{\lambda^k\}$ 由定义 2.1 的格式从 $x^0=\lambda^0=0$ 生成，则存在正整数 $K$，使一切 $k\ge K$ 的 $x^k$ 都是该问题的最优解。

这是 ALM 少见的强结论：罚因子固定、迭代有限步后即可停机。数值实验（$512\times1024$ 的随机 $A$、稀疏度 $r=0.1$ 与 $0.2$、$\eta_k=10^{-k}$、BB 步长）也显示，固定 $\sigma$ 时约束违反度与到最优解的距离都能降到 $10^{-8}$ 以下。

## 5. 复合凸问题与对偶近似点算法

!!! abstract "定义 5.1（复合凸问题及其对偶函数）"
    设 $f,h$ 是适当闭凸函数，$A\in\mathbb{R}^{m\times n}$，考虑 $\min_x f(x)+h(Ax)$。引入 $y$ 后拉格朗日函数为 $L(x,y,z)=f(x)+h(y)+z^\top(Ax-y)$，对偶函数为

    $$\psi(z)=\inf_{x,y}L(x,y,z)=-f^\ast(-A^\top z)-h^\ast(z),$$

    其中 $f^\ast,h^\ast$ 为共轭函数。取 $h$ 为单点集 $\{b\}$ 的示性函数就得线性约束问题 $\min f(x)$ s.t. $Ax=b$。

!!! abstract "定理 5.1（增广拉格朗日函数法与对偶近似点算法的等价性）"
    对任意 $t>0$ 与 $z$，设 $(\hat x,\hat y)$ 是增广拉格朗日函数 $f(x)+h(y)+z^\top(Ax-y)+\frac{t}{2}\|Ax-y\|_2^2$ 的极小点，则

    $$z+t(A\hat x-\hat y)=\arg\min_u\Big\{f^\ast(-A^\top u)+h^\ast(u)+\frac{1}{2t}\|u-z\|_2^2\Big\}.$$

    右端是 $-\psi$ 的近似点步（因为 $f^\ast(-A^\top u)+h^\ast(u)=-\psi(u)$），即对偶问题的一步**近似点算法**（proximal point algorithm，PPA）。也就是说，ALM 的“极小化增广拉格朗日函数 + 更新乘子”一步，恰是对偶问题的一步近似点迭代。

??? note "证明"
    **要证**：$u=z+t(A\hat x-\hat y)$ 当且仅当 $u$ 使右端关于 $u$ 的凸函数取极小；也就是“增广拉格朗日函数的一步极小”与“对偶函数的一步近似点迭代”是同一件事。

    **已知**：定义 5.1 的对偶函数 $\psi(z)=-f^\ast(-A^\top z)-h^\ast(z)$；$f,h$ 为适当闭凸函数，故可用共轭函数的次微分逆关系 $v\in\partial f(x)\iff x\in\partial f^\ast(v)$；$(\hat x,\hat y)$ 是 $f(x)+h(y)+z^\top(Ax-y)+\frac{t}{2}\|Ax-y\|_2^2$ 的极小点，$t>0$。

    **第一步（引入 $w$ 与乘子，把无约束问题写成带线性约束的问题）。** 直接对 $x,y$ 求导会让 $A\hat x-\hat y$ 同时出现在两处，无法单独解出；把残差提成独立变量 $w$ 后，一阶条件变成四条线性可消的方程。两种写法有同一个极小点（$w$ 被约束唯一确定，两者只差常数 $\frac{1}{2t}\|z\|_2^2$），故改写不改变问题：

    $$\min_{x,y,w}\ f(x)+h(y)+\frac{t}{2}\|w\|_2^2\quad\text{s.t.}\quad Ax-y+z/t=w .$$

    **第二步（写出四条一阶条件并消去 $w$）。** 这一步把“极小点”翻译成方程组，$u$ 就是约束的乘子。拉格朗日函数为 $f(x)+h(y)+\frac{t}{2}\|w\|_2^2+u^\top(Ax-y+z/t-w)$，最优性条件是

    $$A\hat x-\hat y+z/t=\hat w,\qquad -A^\top u\in\partial f(\hat x),\qquad u\in\partial h(\hat y),\qquad t\hat w=u,$$

    最后一条来自对 $w$ 的偏导 $t\hat w-u=0$。把它代入第一条得 $u=t(A\hat x-\hat y+z/t)=z+t(A\hat x-\hat y)$——乘子的表达式到此已经确定。

    **第三步（用共轭的次微分逆关系改写前两条）。** 这一步把“关于 $f,h$”的条件换成“关于 $f^\ast,h^\ast$”的条件，因为后者才是右端函数的组成部分：$-A^\top u\in\partial f(\hat x)$ 等价于 $\hat x\in\partial f^\ast(-A^\top u)$，$u\in\partial h(\hat y)$ 等价于 $\hat y\in\partial h^\ast(u)$；再代入 $A\hat x-\hat y=(u-z)/t$。

    **第四步（拼成右端问题的次微分条件）。** 链式法则给出 $\partial_u\big[f^\ast(-A^\top u)\big]=-A\,\partial f^\ast(-A^\top u)$（$u\mapsto-A^\top u$ 是线性映射），于是把第三步的两条与 $(u-z)/t$ 相加得

    $$0\in\partial\Big[f^\ast(-A^\top u)+h^\ast(u)+\frac{1}{t}(u-z)\Big],$$

    其中 $(u-z)/t=A\hat x-\hat y$，两项正好相消。这就是 $u$ 为 $f^\ast(-A^\top\cdot)+h^\ast(\cdot)+\frac{1}{2t}\|\cdot-z\|_2^2$ 极小点的条件；该函数是闭凸真函数之和，次微分条件既必要又充分。

    **结论**：$u=z+t(A\hat x-\hat y)$ 恰使右端取到最小，所以 ALM 的“极小化增广拉格朗日函数 + 更新乘子”一步，就是 $f^\ast(-A^\top\cdot)+h^\ast(\cdot)$ 上的（亦即 $-\psi$ 上的）一步近似点迭代。$\square$

这条等价关系很有用：对偶问题可以直接套加速近似点算法来加速；而 ALM 允许子问题只求到不精确的极小点，也正好对应 PPA 的容错性——子问题的误差在这一步里等价于对偶变量的一个摄动。

## 6. 盒投影与软阈值

在对偶视角下，子问题为什么容易解也说清楚了：对偶的可行域是一个盒，原始目标的不可微只来自 $\ell_1$ 范数，两者各对应一个闭式算子。

对基追踪的对偶问题，关于 $s$ 的子问题就是到 $\|\cdot\|_\infty$ 单位球的投影：记 $z=A^\top y+\lambda/\sigma$，则 $s$ 逐分量取 $\max\{\min\{z_i,1\},-1\}$。消元后乘子更新写成 $\lambda^{k+1}=\sigma_k\mathcal{T}(A^\top y^{k+1}+\lambda^k/\sigma_k)$，其中 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{\lvert z\rvert-1,0\}$ 是 $\ell_1$ 范数的邻近算子。投影把违反盒约束的分量压回 $[-1,1]$，阈值把 $\lvert z_i\rvert\le1$ 的分量清零：乘子只记录被推开的那一部分，正是命题 3.1 说的事。

## 例题

!!! example "例 1.1（投影与软阈值的一步）"
    设 $\sigma_k=2$、$\lambda^k=0$、$A^\top y^{k+1}=(0.4,-1.5,2.2,-0.3)^\top$，按基追踪对偶问题的 ALM 求 $s^{k+1}$ 与 $\lambda^{k+1}$。

??? note "解答"
    记 $z=A^\top y+\lambda/\sigma=(0.4,-1.5,2.2,-0.3)^\top$。投影 $s=P_{\|\cdot\|_\infty\le1}(z)$ 逐分量裁剪得 $s^{k+1}=(0.4,-1,1,-0.3)^\top$，故

    $$\lambda^{k+1}=\lambda^k+\sigma_k(A^\top y^{k+1}-s^{k+1})=2(0,-0.5,1.2,0)^\top=(0,-1,2.4,0)^\top.$$

    只有被压回盒子的两个分量产生了非零乘子，它们正好是 $|z_i|>1$ 的分量，也即 $\mathcal{T}(z)$ 的非零分量。乘子记录的是“把违反度推出可行集”的那部分。

    **结论**：$\lambda^{k+1}=(0,-1,2.4,0)^\top=\sigma_k\mathcal{T}(z)$，$\|s^{k+1}\|_\infty=1$。$\square$

!!! example "例 1.2（定理 5.1 的两端各算一遍）"
    取 $A=I$、$b=(1,2)^\top$、$f(x)=\frac12\|x\|_2^2$、$h=\delta_{\{b\}}$、$t=2$、$z=(1,-1)^\top$，验证定理 5.1 的两端给出同一个 $u$。

??? note "解答"
    $h=\delta_{\{b\}}$ 强制 $\hat y=b=(1,2)^\top$。增广拉格朗日函数关于 $x$ 的梯度条件为 $x+z+t(x-\hat y)=0$，即 $\hat x=\frac{tb-z}{t+1}=\frac{(2,4)-(1,-1)}{3}=(1/3,5/3)^\top$。

    左端：$z+t(A\hat x-\hat y)=(1,-1)+2\big((1/3,5/3)-(1,2)\big)=(1,-1)+(-4/3,-2/3)=(-1/3,-5/3)^\top$。

    右端：$f^\ast(v)=\frac12\|v\|_2^2$ 给出 $f^\ast(-u)=\frac12\|u\|_2^2$，$h^\ast(u)=u^\top b$，故右端的目标是 $\frac12\|u\|_2^2+u^\top b+\frac{1}{4}\|u-z\|_2^2$，梯度条件 $u+b+\frac12(u-z)=0$ 给出 $u=\frac{z-2b}{3}=(-1/3,-5/3)^\top$，与左端相同。

    **结论**：两端都是 $(-1/3,-5/3)^\top$，且它满足 $-\psi$ 的近似点条件 $u+b+\frac{1}{2}(u-z)=0$。$\square$

## 习题

1. 用命题 3.1 证明 $\|A^\top\lambda^{k+1}\|_\infty\le1$，并说明 $x_i^{k+1}\ne0$ 时必有 $\lvert(A^\top\lambda^{k+1})_i\rvert=1$；再举例说明反过来不成立。
2. 设 $A=I$、$h=\delta_{\{b\}}$、$f(x)=\frac12\|x\|_2^2$。由定理 5.1 推出 $u=(z-tb)/(t+1)$，并从 $z^0=0$ 出发说明迭代 $z^{n+1}=(z^n-tb)/(t+1)$ 按比 $\frac{1}{t+1}$ 收敛到对偶最优解 $-b$。
3. 证明 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{|z|-1,0\}$ 是 $\|\cdot\|_1$ 的邻近算子，即 $\mathcal{T}(z)=\arg\min_u\big\{\frac12(u-z)^2+|u|\big\}$。

??? note "习题答案"
    **1.** 由命题 3.1 有 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$，而 $\partial\|x\|_1$ 是各分量次微分的乘积、每个 $\partial\lvert x_i\rvert\subseteq[-1,1]$，其中 $x_i\ne0$ 时 $\partial\lvert x_i\rvert=\{\operatorname{sign}(x_i)\}$、$x_i=0$ 时 $\partial\lvert 0\rvert=[-1,1]$。故 $\|A^\top\lambda^{k+1}\|_\infty\le1$，且 $x_i^{k+1}\ne0$ 给出 $\lvert(A^\top\lambda^{k+1})_i\rvert=1$。反过来不成立：取 $A^\top\lambda^{k+1}=(1,-1)^\top$、$x^{k+1}=(0,1)^\top$，则 $-A^\top\lambda^{k+1}=(-1,1)^\top\in\partial\|x^{k+1}\|_1$（第一个分量落在 $\partial\lvert 0\rvert=[-1,1]$ 里），此时 $\lvert(A^\top\lambda^{k+1})_1\rvert=1$ 而 $x_1^{k+1}=0$。

    **2.** $h=\delta_{\{b\}}$ 给出 $\hat y=b$，梯度条件 $x+z+t(x-b)=0$ 解出 $\hat x=(tb-z)/(t+1)$，故 $u=z+t(\hat x-b)=(z-tb)/(t+1)$。于是迭代为 $z^{n+1}=(z^n-tb)/(t+1)$，与不动点 $-b$ 相减得 $z^{n+1}+b=(z^n+b)/(t+1)$，即按比 $\frac{1}{t+1}$ 收敛到 $-b$；而对偶问题 $\max\psi$、$\psi(z)=-\frac12\|z\|_2^2-z^\top b$ 的梯度条件 $-z-b=0$ 也给出最优解 $-b$。

    **3.** 目标关于 $u$ 可分且凸。$u>0$ 时导数为 $u-z+1=0$ 给出 $u=z-1$（要求 $z>1$）；$u<0$ 时给出 $u=z+1$（要求 $z<-1$）；$|z|\le1$ 时 $u=0$。合起来正是 $\mathcal{T}(z)$。

## 相关页面

- 概览：[增广拉格朗日函数法](alm.md)
- 兄弟页：[二次罚函数与乘子更新](alm-penalty-multiplier.md)、[一般约束与收敛性](alm-general-constraints.md)
- 先修：[对偶理论](./duality.md)、[梯度类方法与加速](./gradient-accelerated.md)
- 后续：[对偶算法](./dual-algorithms.md)、[交替方向乘子法](./admm.md)
- 具体问题：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)、[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)

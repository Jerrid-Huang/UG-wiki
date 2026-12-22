# 边值问题与 Sturm–Liouville

初值问题在一端给足数据，解就被唯一确定；把条件分到区间两端各给一半，解是否还存在就不再自动。多数参数下只有零解，少数参数下出现非零解——这些特殊参数与对应的非零解正是本页的研究对象。本页按「问题提法 → Sturm 比较 → 特征值分布 → 带权正交展开 → Green 函数与可解性 → 周期边值」推进，并说明参数取特征值时非齐次问题如何失去唯一解。

!!! tip "前置与后续"
    前置：[高阶线性方程](ode-higher-order.md) 的通解结构与 Wronskian、[解的存在唯一性](ode-existence.md) 的参数连续依赖。后续：[分离变量法](../math-physics/separation.md) 把 S–L 特征值问题用于偏微分方程；本区目录是[常微分方程](index.md)。

## 1. 边值问题与 Sturm–Liouville 问题

二阶线性方程的通解含两个任意常数，两个端点条件形式上也给两个方程；但齐次线性方程组可能退化，参数取某些值时只有零解，另一些值却出现非零解。参数进入方程的二阶问题因此天然是一个特征值问题。

!!! abstract "定义 1.1（Sturm–Liouville 边值问题）"
    设 $p\in C^1[a,b]$，$q,r\in C^0[a,b]$，$p(x)>0$，$r(x)>0$，$\lambda$ 为实参数，常数 $K,L,M,N$ 满足 $K^2+L^2>0$、$M^2+N^2>0$。称

    $$(p(x)y')'+\bigl(\lambda r(x)+q(x)\bigr)y=0$$

    连同分离的边值条件

    $$Ky(a)+Ly'(a)=0,\qquad My(b)+Ny'(b)=0$$

    为 **Sturm–Liouville 边值问题**（Sturm–Liouville boundary value problem，简称 S–L 问题）。$L=0$ 或 $N=0$ 时称为第一类（Dirichlet）条件，$K=0$ 或 $M=0$ 时称为第二类（Neumann）条件，其余为第三类（混合）条件。

!!! abstract "定义 1.2（特征值与特征函数）"
    若对某个 $\lambda=\lambda_0$，S–L 问题有非零解 $y=\varphi_0(x)$，则称 $\lambda_0$ 为**特征值**（eigenvalue），$\varphi_0$ 为对应的**特征函数**（eigenfunction）。

作变量变换

$$t=\frac1{c_0}\int_a^x\frac{\mathrm{d}s}{p(s)},\qquad c_0=\int_a^b\frac{\mathrm{d}s}{p(s)}>0,$$

则 $t(a)=0$、$t(b)=1$，方程化为 $y_{tt}+(\lambda\tilde r+\tilde q)y=0$，其中 $\tilde r=c_0^2pr$、$\tilde q=c_0^2pq$；边值条件化为 $y(0)\cos\alpha-y'(0)\sin\alpha=0$ 与 $y(1)\cos\beta-y'(1)\sin\beta=0$，其中 $0\le\alpha<\pi$、$0<\beta\le\pi$。以下把新变量仍记为 $x$、$'$ 表示对它的导数，并把 $\tilde r,\tilde q$ 记回 $r,q$；第 2–4 节在 $[0,1]$ 上 $p\equiv1$ 的标准形中论证，第 5 节回到定义 1.1 的一般形式。

## 2. Sturm 比较定理

为了数清特征值的个数与零点，关键是「振荡次数」这个整数不变量：系数越大，解摆动越快、零点越密。比较定理把这句话变成严格结论。

!!! abstract "定理 2.1（Sturm 比较定理）"
    设 $J$ 为区间，$Q,R$ 在 $J$ 上连续，且 $R(x)\ge Q(x)$（$x\in J$）。设 $y=\varphi(x)$ 是

    $$y''+Q(x)y=0$$

    的非零解，$x_1<x_2$ 是它的两个相邻零点。则方程

    $$y''+R(x)y=0$$

    的任何非零解在 $[x_1,x_2]$ 上至少有一个零点。

??? note "证明"
    **要证**：第二个方程的任一非零解 $\psi$ 在 $[x_1,x_2]$ 上有零点。

    **已知**：$\varphi$ 为第一个方程的解，$\varphi(x_1)=\varphi(x_2)=0$，在 $(x_1,x_2)$ 上 $\varphi>0$；$R\ge Q$。

    **第一步（构造 Wronskian 型量）**：令 $v=\psi\varphi'-\varphi\psi'$。把两方程分别乘以 $\psi$、$\varphi$ 相减，得

    $$v'=(R-Q)\varphi\psi .$$

    **第二步（反设无零点）**：若 $\psi$ 在 $[x_1,x_2]$ 上无零点，换号后可设 $\psi>0$。于是 $\varphi'(x_1)>0$、$\varphi'(x_2)<0$，故 $v(x_1)>0$、$v(x_2)<0$。

    **第三步（单调性矛盾）**：由 $v'=(R-Q)\varphi\psi\ge0$，$v$ 单调不减，故 $v(x_2)\ge v(x_1)>0$，与 $v(x_2)<0$ 矛盾。

    **结论**：$\psi$ 必在 $[x_1,x_2]$ 上取零。$\square$

## 3. Sturm–Liouville 问题的特征值

把 S–L 问题写成「$\lambda$ 使某个解恰好满足右端条件」，特征值的计数就归结为零点计数；极坐标下的角度变量把这变成一个单调性问题。

!!! abstract "特征值的分布与零点计数"
    考虑标准形 S–L 问题

    $$y''+(\lambda r+q)y=0,\qquad y(0)\cos\alpha-y'(0)\sin\alpha=0,\quad y(1)\cos\beta-y'(1)\sin\beta=0,$$

    其中 $r,q\in C^0[0,1]$，$r>0$，$0\le\alpha<\pi$，$0<\beta\le\pi$。则它有可数个特征值 $\lambda_0<\lambda_1<\cdots<\lambda_n<\cdots$，$\lambda_n\to+\infty$；对应于 $\lambda_n$ 的特征函数在 $(0,1)$ 内恰有 $n$ 个零点。

!!! abstract "命题 3.1（相位函数的单调性）"
    设 $\theta(x,\lambda)$ 由初值问题

    $$\theta'=\cos^2\theta+(\lambda r+q)\sin^2\theta,\qquad \theta(0,\lambda)=\alpha$$

    确定，称为**相位函数**（phase function）。则对每个固定的 $x\in(0,1]$，$\theta(x,\lambda)$ 关于 $\lambda$ 连续、严格单调递增，且 $\lambda\to-\infty$ 时趋于 $0$，$\lambda\to+\infty$ 时趋于 $+\infty$。

??? note "推导"
    **目标**：证明 $\theta(x,\lambda)$ 关于 $\lambda$ 连续、严格递增，且 $\theta(1,\lambda)$ 在 $\lambda\to\pm\infty$ 时分别趋于 $0,+\infty$。

    **已知**：$\theta$ 满足相位方程；令 $\varphi$ 为原方程满足 $\varphi(0)=\sin\alpha$、$\varphi'(0)=\cos\alpha$ 的解。

    **第一步（极坐标替换）**：写 $\varphi=\rho\sin\theta$、$\varphi'=\rho\cos\theta$（$\rho>0$）。代入方程消去 $\rho$，即得相位方程与 $\theta(0)=\alpha$；$\varphi$ 的零点正是 $\theta=k\pi$（$k$ 为整数）的点，而右端条件等价于 $\theta(1,\lambda)=\beta+k\pi$。

    **第二步（对 $\lambda$ 求导）**：记 $w=\partial\theta/\partial\lambda$。对相位方程求导得

    $$w'=2(\lambda r+q-1)\sin\theta\cos\theta\,w+r\sin^2\theta,\qquad w(0)=0 .$$

    **第三步（解出 $w$）**：这是一阶线性方程，其解为

    $$w(x)=\int_0^x r(s)\sin^2\theta(s,\lambda)\,\exp\Bigl(\int_s^x2(\lambda r+q-1)\sin\theta\cos\theta\,\mathrm{d}t\Bigr)\mathrm{d}s\ge0,$$

    且 $\varphi\not\equiv0$ 保证 $\sin\theta$ 不恒为零，故 $w(x)>0$（$x>0$），即 $\theta$ 关于 $\lambda$ 严格递增；由解对参数的连续依赖，$\theta$ 关于 $\lambda$ 连续。

    **第四步（两个极限）**：$\lambda\to-\infty$ 时右端被 $-\infty\cdot\sin^2\theta$ 主导，$\theta$ 被压向 $\sin\theta=0$ 的值，由 $\alpha\in[0,\pi)$ 得 $\theta(x,\lambda)\to0$；$\lambda\to+\infty$ 时右端由 $\lambda r\sin^2\theta$ 主导，$\theta$ 以速度 $\sim\sqrt{\lambda r}$ 增长，故 $\theta(1,\lambda)\to+\infty$。

    **结论**：命题成立；结合右端条件即得特征值的相位刻画。$\square$

## 4. 特征函数系的正交性与展开

S–L 问题的特征函数系像三角函数系一样正交，只是权为 $r(x)$；正交性的来源是方程的对称性。

!!! abstract "引理 4.1（特征值的单重性）"
    对应于每个特征值 $\lambda_n$，标准形 S–L 问题只有一个线性无关的特征函数。

??? note "证明"
    **要证**：若 $\varphi_1,\varphi_2$ 都是 $\lambda_n$ 的特征函数，则二者线性相关。

    **已知**：二者都满足左端条件 $y(0)\cos\alpha-y'(0)\sin\alpha=0$。

    **第一步（左端条件给出退化方程组）**：$\cos\alpha,\sin\alpha$ 不同时为零，且

    $$\varphi_1(0)\cos\alpha-\varphi_1'(0)\sin\alpha=0,\qquad \varphi_2(0)\cos\alpha-\varphi_2'(0)\sin\alpha=0,$$

    故 $(\varphi_1(0),\varphi_1'(0))$ 与 $(\varphi_2(0),\varphi_2'(0))$ 都与同一非零向量 $(\cos\alpha,-\sin\alpha)$ 正交，从而线性相关，行列式为零。

    **第二步（行列式即 Wronskian）**：该行列式为 $\varphi_1(0)\varphi_2'(0)-\varphi_1'(0)\varphi_2(0)$，即 Wronskian 在 $x=0$ 的值。

    **结论**：Wronskian 在一点为零，故 $\varphi_1,\varphi_2$ 线性相关。$\square$

!!! abstract "定理 4.1（带权正交性）"
    设 $\varphi_n$ 是对应于 $\lambda_n$ 的特征函数（$n=0,1,2,\dots$）。则当 $m\ne n$ 时

    $$\int_0^1r(x)\varphi_m(x)\varphi_n(x)\,\mathrm{d}x=0,$$

    且 $\int_0^1r(x)\varphi_n(x)^2\,\mathrm{d}x>0$。

??? note "证明"
    **要证**：$m\ne n$ 时 $\int_0^1r\varphi_m\varphi_n\,\mathrm{d}x=0$，且平方积分为正。

    **已知**：$\varphi_m,\varphi_n$ 都满足标准形方程与两端的边值条件。

    **第一步（Lagrange 恒等式）**：把两方程分别乘以 $\varphi_n$ 与 $\varphi_m$ 相减，得

    $$\bigl(\varphi_m'\varphi_n-\varphi_m\varphi_n'\bigr)'+(\lambda_m-\lambda_n)r\varphi_m\varphi_n=0 .$$

    **第二步（积分并消去边界项）**：从 $0$ 积到 $1$，边界项 $\bigl[\varphi_m'\varphi_n-\varphi_m\varphi_n'\bigr]_0^1$ 由两端边值条件为零。

    **第三步（除以特征值差）**：当 $m\ne n$ 时 $\lambda_m\ne\lambda_n$，故 $\int_0^1r\varphi_m\varphi_n\,\mathrm{d}x=0$。

    **结论**：特征函数系关于权 $r$ 正交；又 $\varphi_n\not\equiv0$、$r>0$，故平方积分为正。$\square$

令 $\delta_n=\int_0^1r\varphi_n^2\,\mathrm{d}x$。归一化后的 $\hat\varphi_n=\varphi_n/\sqrt{\delta_n}$ 构成带权平方可积函数空间中的规范正交系，并且该系完备：满足相应边值条件的函数 $f$ 可展开为

$$f(x)=\sum_{n=0}^{\infty}a_n\varphi_n(x),\qquad a_n=\frac1{\delta_n}\int_0^1r(x)f(x)\varphi_n(x)\,\mathrm{d}x .$$

取 $r\equiv1$、$q\equiv0$ 并取第一类边值条件，就退化为正弦级数；取第二类条件则退化为余弦级数。

## 5. Green 函数与非齐次问题

本节回到定义 1.1 的一般 $p$。由第 1 节的变量变换，标准形中得到的特征值分布与正交展开对一般形式同样成立。记

$$\mathcal{L}_\lambda[y]=-(p(x)y')'-(q(x)+\lambda r(x))y,$$

它与定义 1.1 的方程相差一个符号，故 $\mathcal{L}_\lambda[y]=0$ 就是原齐次方程，边值条件仍取定义 1.1 的两条。下面先处理 $\lambda$ 不是特征值的情形，把方程的解写成积分形式；再讨论 $\lambda$ 为特征值时的相容性条件。

!!! abstract "定义 5.1（Green 函数）"
    设 $\lambda$ 不是特征值。若 $G(x,\xi)$（$a\le x,\xi\le b$）满足：（i）$G$ 连续；（ii）$x\ne\xi$ 时 $\mathcal{L}_\lambda[G(\cdot,\xi)]=0$；（iii）在 $x=\xi$ 处有跳跃

    $$\frac{\partial G}{\partial x}(\xi+,\xi)-\frac{\partial G}{\partial x}(\xi-,\xi)=-\frac1{p(\xi)};$$

    （iv）作为 $x$ 的函数满足两条边值条件，则称 $G$ 为该问题的 **Green 函数**（Green's function）。

!!! abstract "定理 5.1（Green 函数的存在与表示）"
    设 $f\in C[a,b]$。当 $\lambda$ 不是特征值时，Green 函数存在且唯一，且 $\mathcal{L}_\lambda[y]=f$ 连同齐次边值条件的唯一解为

    $$y(x)=\int_a^bG(x,\xi)f(\xi)\,\mathrm{d}\xi .$$

??? note "证明"
    **要证**：构造满足（i）–（iv）的 $G$，验证 $y=\int_a^bG(x,\xi)f(\xi)\,\mathrm{d}\xi$ 是唯一解。

    **已知**：$\lambda$ 不是特征值；设 $u$ 是 $\mathcal{L}_\lambda[y]=0$ 满足左端条件的非零解，$v$ 是满足右端条件的非零解（单个齐次条件在二维解空间中必有非零解）。

    **第一步（构造）**：令 $W=u'v-uv'$，$\Delta=pW$。把 $u,v$ 的方程分别乘以 $v,u$ 相减，得 $(pW)'=0$，故 $\Delta$ 为常数。若 $\Delta=0$，则 $u,v$ 线性相关，其公共解同时满足两端条件，$\lambda$ 就是特征值，矛盾。故 $\Delta\ne0$，定义

    $$G(x,\xi)=\frac{1}{\Delta}\,u\bigl(\min(x,\xi)\bigr)\,v\bigl(\max(x,\xi)\bigr).$$

    **第二步（验证（i）–（iv））**：$G$ 连续，$x\ne\xi$ 时 $\mathcal{L}_\lambda[G]=0$，且

    $$\frac{\partial G}{\partial x}(\xi+)-\frac{\partial G}{\partial x}(\xi-)=\frac{u(\xi)v'(\xi)-u'(\xi)v(\xi)}{\Delta}=-\frac1{p(\xi)};$$

    边值条件由 $u,v$ 的取法得到。

    **第三步（代入并验证解）**：令 $y=\int_a^bGf$。因 $G$ 连续，$y'=\int_a^bG_xf$；因 $G_x$ 在对角线上有跳跃 $-1/p$，

    $$y''=\int_a^bG_{xx}f\,\mathrm{d}x-\frac{f(x)}{p(x)} .$$

    代入 $\mathcal{L}_\lambda$ 得 $\mathcal{L}_\lambda[y]=f+\int_a^b\mathcal{L}_\lambda[G]f=f$，边值条件由 $G$ 满足。若有两个解，其差满足齐次方程与齐次边值条件；$\lambda$ 不是特征值，故差为零。同理 $G$ 唯一。

    **结论**：Green 函数存在且唯一，方程的解由积分算子给出。$\square$

!!! abstract "定理 5.2（Fredholm 二择一，Fredholm alternative）"
    设 $f\in C[a,b]$，$\varphi_m$ 是对应于特征值 $\lambda_m$ 的特征函数。则 $\mathcal{L}_\lambda[y]=f$ 连同齐次边值条件：当 $\lambda$ 不是特征值时有唯一解；当 $\lambda=\lambda_m$ 时有解的充要条件是

    $$\int_a^bf(x)\varphi_m(x)\,\mathrm{d}x=0,$$

    此时解不唯一，任意两个解之差为 $c\varphi_m$（$c$ 为常数）；若积分不为零则无解。

??? note "证明"
    **要证**：$\lambda=\lambda_m$ 时可解当且仅当 $\int_a^bf\varphi_m\,\mathrm{d}x=0$，且此时解不唯一。

    **已知**：$\lambda_m$ 是特征值，$\varphi_m$ 为对应特征函数；$\lambda\ne\lambda_m$ 的情形已由定理 5.1 给出。设 $\{\lambda_k,\varphi_k\}$ 为该问题的全部特征值与特征函数。

    **第一步（必要性）**：把 $\mathcal{L}_{\lambda_m}[y]=f$ 与 $\mathcal{L}_{\lambda_m}[\varphi_m]=0$ 分别乘以 $\varphi_m$ 与 $y$ 相减并在 $[a,b]$ 上积分：

    $$\int_a^b\Bigl(\varphi_m\mathcal{L}_{\lambda_m}[y]-y\mathcal{L}_{\lambda_m}[\varphi_m]\Bigr)\mathrm{d}x=\int_a^bf\varphi_m\,\mathrm{d}x .$$

    左端等于 $\bigl[p(y\varphi_m'-y'\varphi_m)\bigr]_a^b=0$（由两端边值条件），故条件必要。

    **第二步（充分性）**：令 $g=f/r$，把它按带权正交系展开 $g=\sum_ka_k\varphi_k$，其中 $a_k=\frac1{\delta_k}\int_a^bf\varphi_k\,\mathrm{d}x$、$\delta_k=\int_a^br\varphi_k^2\,\mathrm{d}x$。条件即 $a_m=0$，于是

    $$y=\sum_{k\ne m}\frac{a_k}{\lambda_k-\lambda_m}\varphi_k$$

    逐项满足 $\mathcal{L}_{\lambda_m}[y]=f$ 与边值条件；由 $\lambda_k\to+\infty$，级数收敛。加上任意 $c\varphi_m$ 仍是解。

    **结论**：可解性被积分正交条件完全刻画；特征值处方程不一定有解，有解时也不唯一。$\square$

## 6. 周期边值问题

把区间端点粘合，就得到周期条件；此时特征值不再保证单重。以下取周期为 $1$ 的系数，区间为 $[0,1]$。

!!! abstract "定义 6.1（周期边值问题）"
    设 $p,r,q$ 是周期为 $1$ 的连续函数，$p,r>0$。称

    $$(p(x)y')'+(\lambda r(x)+q(x))y=0,\qquad y(0)=y(1),\quad y'(0)=y'(1)$$

    为**周期边值问题**（periodic boundary value problem），后两式称为周期边值条件；使方程有非零解的 $\lambda$ 称为特征值。

!!! abstract "周期问题的特征值结构"
    上述问题的特征值可按

    $$\lambda_0<\lambda_1\le\lambda_2<\lambda_3\le\cdots,\qquad \lambda_n\to+\infty$$

    排列，其中 $\lambda_0$ 单重；其余每个特征值至多二重，等号对应两个线性无关的特征函数，严格不等时各为单重。

例如常系数情形：$\lambda=0$ 只给出 $y\equiv$ 常数（单重）；$\lambda>0$ 时周期条件要求 $\sqrt\lambda=2n\pi$（$n\ge1$），每个 $\lambda=(2n\pi)^2$ 同时对应 $\cos2n\pi x$ 与 $\sin2n\pi x$（二重）。

## 例题

!!! example "例 7.1（用 Green 函数解非齐次问题）"
    设 $\lambda>0$ 且不是 $y''+\lambda y=0$、$y(0)=y(1)=0$ 的特征值。写出该边值问题的 Green 函数，并求解 $y''+\lambda y=1$、$y(0)=y(1)=0$。

??? note "解答"
    **解**：取 $p\equiv1$、$q\equiv0$、$r\equiv1$，则 $\mathcal{L}_\lambda[y]=-y''-\lambda y$。左端条件的解 $u(x)=\sin\sqrt\lambda x$，右端条件的解 $v(x)=\sin\sqrt\lambda(1-x)$，

    $$\Delta=u'v-uv'=\sqrt\lambda\sin\sqrt\lambda ,$$

    故 $\Delta\ne0$ 等价于 $\sin\sqrt\lambda\ne0$，即 $\lambda\ne(n\pi)^2$，正是「不是特征值」。于是

    $$G(x,\xi)=\frac{\sin\bigl(\sqrt\lambda\min(x,\xi)\bigr)\sin\bigl(\sqrt\lambda(1-\max(x,\xi))\bigr)}{\sqrt\lambda\sin\sqrt\lambda}.$$

    方程 $y''+\lambda y=1$ 即 $\mathcal{L}_\lambda[y]=-1$，故 $y=-\int_0^1G(x,\xi)\,\mathrm{d}\xi$，算出

    $$y(x)=\frac{\sin\sqrt\lambda-\sin\sqrt\lambda x-\sin\sqrt\lambda(1-x)}{\lambda\sin\sqrt\lambda}.$$

    代回得 $y''+\lambda y=\dfrac{\sin\sqrt\lambda x+\sin\sqrt\lambda(1-x)+\sin\sqrt\lambda-\sin\sqrt\lambda x-\sin\sqrt\lambda(1-x)}{\sin\sqrt\lambda}=1$，且 $y(0)=y(1)=0$。$\square$

!!! example "例 7.2（共振：特征值处的相容条件）"
    证明 $y''+\lambda y=1$、$y(0)=y(1)=0$ 在 $\lambda=(n\pi)^2$（$n$ 为奇数）时无解；当 $n$ 为偶数时解不唯一。

??? note "解答"
    **解**：当 $\lambda=(n\pi)^2$ 时，$\varphi(x)=\sin n\pi x$ 是对应特征函数。由定理 5.2，有解当且仅当

    $$\int_0^1\sin n\pi x\,\mathrm{d}x=0,\qquad\text{即}\qquad \frac{1-\cos n\pi}{n\pi}=0.$$

    当 $n$ 为奇数时右端为 $2/(n\pi)\ne0$，故无解；当 $n$ 为偶数时右端为零，由定理 5.2 方程有解且解不唯一：任意解加上 $c\sin n\pi x$ 仍是解。$\square$

## 习题

1. 求边值问题 $y''+\lambda y=0$、$y'(0)=0$、$y(1)=0$ 的特征值与特征函数。
2. 在定理 2.1 中，若进一步设 $R(x)>Q(x)$，证明第二个方程的任何非零解 $\psi$ 在 $(x_1,x_2)$ 内有零点。

??? note "习题答案"
    **1.** 当 $\lambda=a^2>0$ 时通解为 $A\cos ax+B\sin ax$，$y'(0)=0$ 给出 $B=0$，$y(1)=0$ 给出 $\cos a=0$，故 $a=(n+\tfrac12)\pi$（$n=0,1,2,\dots$）。当 $\lambda\le0$ 时只有零解。因此

    $$\lambda_n=\Bigl(\bigl(n+\tfrac12\bigr)\pi\Bigr)^2,\qquad \varphi_n(x)=\cos\Bigl(\bigl(n+\tfrac12\bigr)\pi x\Bigr)\quad(n=0,1,2,\dots).$$

    **2.** 反设在 $(x_1,x_2)$ 内 $\psi$ 无零点，换号后可设 $\psi>0$。在定理 2.1 的证明中，$v'=(R-Q)\varphi\psi>0$，故 $v$ 严格递增；但 $v(x_1)=\psi(x_1)\varphi'(x_1)\ge0$、$v(x_2)=\psi(x_2)\varphi'(x_2)\le0$，与严格递增矛盾。故 $\psi$ 在 $(x_1,x_2)$ 内有零点。

## 相关页面

- 先修：[高阶线性方程](ode-higher-order.md) 的通解与 Wronskian、[线性方程组](ode-systems.md) 的基本解矩阵，是本页比较定理与特征函数展开的计算基础。
- 对照：[Fourier 级数与偏微分方程](ode-fourier-pde.md) 的三角正交性是本页理论在 $p=r=1$、$q=0$ 时的特例；[稳定性与相平面](ode-stability.md) 的周期解与周期边值问题互补。
- 后续与目录：[分离变量法](../math-physics/separation.md) 用 S–L 特征值解偏微分方程，[特殊函数](../math-physics/special-functions.md) 处理变系数情形，[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md) 承接离散计算；本区目录是[常微分方程](index.md)。

# 边值问题与 Sturm–Liouville

初值问题在一端给足数据，解就被唯一确定；把条件分到区间两端各给一半，解是否还存在就不再自动。多数参数下只有零解，少数参数下出现非零解——这些参数就是特征值，对应的解就是特征函数。本页把这套理论讲清楚：先给出 Sturm–Liouville 问题的提法，用 Sturm 比较定理刻画解的振动性，证明特征值可数、单重、趋于无穷，建立带权正交展开，用 Green 函数把非齐次问题化成积分算子，最后讨论周期边值问题。

!!! tip "前置与后续"
    前置：[高阶线性方程](ode-higher-order.md) 中的常系数情形的通解与线性无关解、[线性方程组](ode-systems.md) 中的基本解矩阵与 Wronsky 行列式、[Fourier 级数与偏微分方程](ode-fourier-pde.md) 中的三角函数正交性（本页结论的特例），以及[解的存在唯一性](ode-existence.md) 中的参数连续依赖。后续：分离变量法中的特征值问题见[数学物理方法](../math-physics/separation.md)，Bessel、Legendre 等特殊函数是变系数情形下的具体特征函数，见[特殊函数](../math-physics/special-functions.md)；对称矩阵与离散化的特征值问题见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)。

## 1. 边值问题与 Sturm–Liouville 问题

二阶线性方程的通解含两个任意常数，两个端点条件恰好也给两个方程，形式上看「未知数个数等于方程个数」。但齐次线性方程组可能退化：参数取某些值时，微分方程本身看起来正常，边值条件却只能被零函数满足，或者反之出现一整族解。参数进入系数的二阶问题因此天然是一个特征值问题。

!!! abstract "定义 1.1（Sturm–Liouville 边值问题）"
    设 $p\in C^1[a,b]$，$q,r\in C^0[a,b]$，$p(x)>0$，$r(x)>0$，$\lambda$ 为实参数，常数 $K,L,M,N$ 满足 $K^2+L^2>0$、$M^2+N^2>0$。称

    $$(p(x)y')'+\bigl(\lambda r(x)+q(x)\bigr)y=0$$

    连同两端分离的边值条件

    $$Ky(a)+Ly'(a)=0,\qquad My(b)+Ny'(b)=0$$

    为 **Sturm–Liouville 边值问题**（简称 S–L 问题）。$L=0$ 或 $N=0$ 时条件只含函数值，称为第一类（Dirichlet）条件；$K=0$ 或 $M=0$ 时只含导数值，称为第二类（Neumann）条件；两者都非零则为第三类（混合）条件。

!!! abstract "定义 1.2（特征值与特征函数）"
    若对某个 $\lambda=\lambda_0$，S–L 问题有非零解 $y=\varphi_0(x)$，则称 $\lambda_0$ 为该问题的**特征值**，$\varphi_0$ 为对应于 $\lambda_0$ 的**特征函数**。

$p,r$ 的作用是把一般的二阶自伴方程化到标准形。作自变量变换 $t$ 与常数 $c_0$：

$$t=\frac1{c_0}\int_a^x\frac{\mathrm{d}s}{p(s)},\qquad c_0=\int_a^b\frac{\mathrm{d}s}{p(s)}>0,$$

则 $t(a)=0$、$t(b)=1$，方程变为 $y_{tt}+(\lambda\tilde r+\tilde q)y=0$，其中 $\tilde r=c_0^2pr$、$\tilde q=c_0^2pq$ 是重新定义后的系数；边值条件变为 $y(0)\cos\alpha-y'(0)\sin\alpha=0$ 与 $y(1)\cos\beta-y'(1)\sin\beta=0$，其中 $0\le\alpha<\pi$、$0<\beta<\pi$。于是只需讨论区间 $[0,1]$ 上 $p\equiv1$ 的标准形。

## 2. Sturm 比较定理

特征值都是实数、可以按大小排成一列，靠的是「振荡次数」这个整数不变量。系数越大，解摆动得越快，零点越密。比较定理把这句话变成严格结论。

!!! abstract "定理 2.1（Sturm 比较定理）"
    设 $p,Q,R$ 在区间 $J$ 上连续，且 $R(x)\ge Q(x)$（$x\in J$）。设 $y=\varphi(x)$ 是

    $$y''+p(x)y'+Q(x)y=0$$

    的非零解，$x_1<x_2$ 是它的两个相邻零点。则方程

    $$y''+p(x)y'+R(x)y=0$$

    的任何非零解在 $[x_1,x_2]$ 上至少有一个零点。

??? note "证明"
    **要证**：若 $\psi$ 是第二个方程的非零解，则 $\psi$ 在 $[x_1,x_2]$ 上有零点。

    **已知**：$\varphi,\psi$ 分别满足两方程；$\varphi(x_1)=\varphi(x_2)=0$，$\varphi$ 在 $(x_1,x_2)$ 上不为零（取 $\varphi>0$）；$R\ge Q$。

    **第一步（Wronsky 型量满足微分不等式）**：令 $v=\psi\varphi'-\varphi\psi'$。把两方程分别乘以 $\psi$ 与 $\varphi$ 相减，得

    $$v'(x)+p(x)v(x)=\bigl(R(x)-Q(x)\bigr)\varphi(x)\psi(x).$$

    **第二步（反设 $\psi$ 无零点）**：设 $\psi>0$ 于 $[x_1,x_2]$。则 $\varphi'(x_1)>0$、$\varphi'(x_2)<0$，于是 $v(x_1)=\psi(x_1)\varphi'(x_1)>0$、$v(x_2)=\psi(x_2)\varphi'(x_2)<0$。

    **第三步（单调性给出矛盾）**：由第一步，$\bigl(\mathrm{e}^{\int p}v\bigr)'=\mathrm{e}^{\int p}(R-Q)\varphi\psi\ge0$，故 $\mathrm{e}^{\int p}v$ 单调不减，$v(x_2)\ge v(x_1)>0$，与 $v(x_2)<0$ 矛盾。

    **结论**：$\psi$ 必在 $[x_1,x_2]$ 上取零。 $\square$

由此得到两个常用的推论，它们把「系数的大小」翻译成「零点的疏密」。

!!! abstract "推论 2.1（$q\le0$ 时非振动）"
    设 $y=\varphi$ 是 $y''+p(x)y'+q(x)y=0$ 的非零解，$q(x)\le0$ 于 $J$。则 $\varphi$ 在 $J$ 上至多有一个零点，即一切非零解都是非振动的。

??? note "证明"
    **要证**：$\varphi$ 不能有两个零点。

    **已知**：$q\le0$；比较方程 $y''+p(x)y'=0$ 有一个不取零值的解 $y\equiv1$。

    **第一步（套用比较定理）**：若 $\varphi$ 有相邻零点 $x_1<x_2$，则在定理 2.1 中取 $Q=q$、$R=0$（因 $0\ge q$），得方程 $y''+py'=0$ 的任何非零解在 $[x_1,x_2]$ 上有零点。

    **第二步（矛盾）**：取该方程的非零解 $y\equiv1$，它在整个区间上恒为 $1$，矛盾。

    **结论**：$\varphi$ 至多一个零点。 $\square$

!!! abstract "推论 2.2（$q\ge m>0$ 时无限振动）"
    设 $q(x)\ge m>0$ 于 $J$。则方程 $y''+p(x)y'+q(x)y=0$ 的每个非零解在 $J$ 上都有无穷多个零点，且相邻零点之差小于 $\pi/\sqrt{m}$。

??? note "证明"
    **要证**：每个长度 $\ge\pi/\sqrt{m}$ 的区间内都有零点，从而零点无限且间距受限。

    **已知**：$q\ge m$；常系数方程 $y''+my=0$ 的解 $\sin\bigl(\sqrt{m}(x-x_0)\bigr)$ 的相邻零点相距 $\pi/\sqrt{m}$。

    **第一步（套用比较定理）**：取 $Q=m$、$R=q$（$R\ge Q$），$\varphi=\sin\bigl(\sqrt{m}(x-x_0)\bigr)$，其相邻零点为 $x_0$ 与 $x_0+\pi/\sqrt{m}$。于是所给方程的任何非零解在该区间上取零。

    **第二步（逐段推进）**：对 $x_0=a,a+\pi/\sqrt{m},a+2\pi/\sqrt{m},\dots$ 逐段使用，得到无穷多个零点，且每两个相邻零点之间必夹在一个长度为 $\pi/\sqrt{m}$ 的区间之内。

    **结论**：解在 $J$ 上无限振动，间距 $<\pi/\sqrt{m}$。 $\square$

## 3. Sturm–Liouville 问题的特征值

把 S–L 问题写成「$\lambda$ 使某个解恰好满足右端条件」，就能把特征值的计数归结为零点计数。关键是用极坐标代替 $y$ 与 $y'$。

!!! abstract "定理 3.1（特征值的分布与零点计数）"
    考虑标准形 S–L 问题

    $$y''+(\lambda r+q)y=0,\qquad y(0)\cos\alpha-y'(0)\sin\alpha=0,\quad y(1)\cos\beta-y'(1)\sin\beta=0,$$

    其中 $r,q\in C^0[0,1]$，$r(x)>0$，$0\le\alpha<\pi$，$0<\beta<\pi$。则它有无穷多个特征值 $\lambda_0<\lambda_1<\cdots<\lambda_n<\cdots$，$\lambda_n\to+\infty$；对应于 $\lambda_n$ 的特征函数在 $(0,1)$ 中恰有 $n$ 个零点，且除一个常数因子外唯一。

!!! abstract "命题 3.1（相位函数的单调性）"
    设 $\theta(x,\lambda)$ 由初值问题

    $$\theta'=\cos^2\theta+(\lambda r+q)\sin^2\theta,\qquad \theta(0,\lambda)=\alpha$$

    确定。则对每个固定的 $x\in(0,1]$，$\theta(x,\lambda)$ 关于 $\lambda$ 连续、严格单调递增，且 $\lambda\to-\infty$ 时趋于 $0$，$\lambda\to+\infty$ 时趋于 $+\infty$。

??? note "推导"
    **要证**：$\theta(1,\lambda)$ 取遍 $[\alpha,+\infty)$ 且每步严格增，于是每个值 $\beta+k\pi$ 恰被取到一次。

    **已知**：$\theta$ 满足上式；令 $\varphi$ 为方程满足 $\varphi(0)=\sin\alpha$、$\varphi'(0)=\cos\alpha$ 的解。

    **第一步（极坐标替换）**：写 $\varphi=\rho\sin\theta$、$\varphi'=\rho\cos\theta$（$\rho>0$）。代入方程消去 $\rho$，即得上式的相位方程与初值 $\theta(0)=\alpha$；并且 $\varphi$ 的零点正是 $\theta$ 取 $k\pi$ 的点。

    **第二步（对 $\lambda$ 求导）**：记 $w=\partial\theta/\partial\lambda$。对相位方程求导得

    $$w'=2(\lambda r+q-1)\sin\theta\cos\theta\,w+r\sin^2\theta,\qquad w(0)=0 .$$

    **第三步（解出 $w$）**：这是一阶线性方程，其解为

    $$w(x)=\int_0^x r(s)\sin^2\theta(s,\lambda)\,\exp\Bigl(\int_s^x2(\lambda r+q-1)\sin\theta\cos\theta\,\mathrm{d}t\Bigr)\mathrm{d}s\ge0,$$

    且当 $\sin\theta$ 不恒为零时严格为正，故 $\theta(1,\lambda)$ 关于 $\lambda$ 严格递增。

    **第四步（两个极限）**：$\lambda\to-\infty$ 时相位方程右端趋于 $\cos^2\theta-\infty\cdot\sin^2\theta$，解被逼向使 $\sin\theta=0$ 的值，从 $\alpha\in[0,\pi)$ 出发即 $\theta\to0$；$\lambda\to+\infty$ 时右端被 $\lambda r\sin^2\theta$ 主导，$\theta$ 以速度 $\sim\sqrt{\lambda r}$ 增长，故 $\theta(1,\lambda)\to+\infty$。

    **结论**：$\theta(1,\lambda)$ 从 $0$ 严格单调地增到 $+\infty$，每个 $\beta+k\pi$ 恰对应一个特征值，零点个数由 $k$ 计数。 $\square$

## 4. 特征函数系的正交性与展开

S–L 问题的特征函数系像三角函数系一样正交，只是权是 $r(x)$ 而不是 $1$。正交性的来源是方程的对称性，与具体的系数无关。

!!! abstract "引理 4.1（特征值的单重性）"
    对应于每个特征值 $\lambda_n$，S–L 问题 $y''+(\lambda r+q)y=0$ 只有一个线性无关的特征函数。

??? note "证明"
    **要证**：若 $\varphi_1,\varphi_2$ 都是 $\lambda_n$ 的特征函数，则二者线性相关。

    **已知**：二者都满足左端条件 $y(0)\cos\alpha-y'(0)\sin\alpha=0$。

    **第一步（把左端条件看成线性方程组）**：$\sin\alpha,\cos\alpha$ 不同时为零，而

    $$\varphi_1(0)\cos\alpha-\varphi_1'(0)\sin\alpha=0,\qquad \varphi_2(0)\cos\alpha-\varphi_2'(0)\sin\alpha=0,$$

    即 $(\cos\alpha,\,-\sin\alpha)$ 是系数矩阵的零向量，故该 $2\times2$ 行列式为零。

    **第二步（行列式就是 Wronsky 在 $0$ 处的值）**：该行列式等于 $\varphi_1(0)\varphi_2'(0)-\varphi_1'(0)\varphi_2(0)$，即 Wronsky 行列式在 $x=0$ 的值。

    **结论**：Wronsky 在一点为零，故 $\varphi_1,\varphi_2$ 线性相关。 $\square$

!!! abstract "定理 4.1（带权正交性）"
    设 $\varphi_n$ 是对应于 $\lambda_n$ 的特征函数，$n=0,1,2,\dots$。则

    $$\int_0^1r(x)\varphi_m(x)\varphi_n(x)\,\mathrm{d}x=\begin{cases}0, & m\ne n,\\ \delta_n>0, & m=n .\end{cases}$$

??? note "证明"
    **要证**：$m\ne n$ 时上述积分为零。

    **已知**：$\varphi_m,\varphi_n$ 满足 $\varphi''+(\lambda r+q)\varphi=0$，且都满足两端边值条件。

    **第一步（Lagrange 恒等式）**：把两式分别乘以 $\varphi_n$ 与 $\varphi_m$ 相减，得

    $$\bigl(\varphi_m'\varphi_n-\varphi_m\varphi_n'\bigr)'+(\lambda_m-\lambda_n)r\,\varphi_m\varphi_n=0 .$$

    **第二步（积分并消去边界项）**：从 $0$ 到 $1$ 积分，边界项为 $\bigl[\varphi_m'\varphi_n-\varphi_m\varphi_n'\bigr]_0^1$。由两端的边值条件，$\varphi_m(0)\varphi_n'(0)-\varphi_m'(0)\varphi_n(0)=0$，在 $x=1$ 处同理，故边界项为零。

    **第三步（除以特征值之差）**：当 $m\ne n$ 时 $\lambda_m\ne\lambda_n$，于是

    $$(\lambda_m-\lambda_n)\int_0^1r\,\varphi_m\varphi_n\,\mathrm{d}x=0\ \Longrightarrow\ \int_0^1r\,\varphi_m\varphi_n\,\mathrm{d}x=0 .$$

    **结论**：特征函数系关于权 $r$ 正交；$\delta_n=\int_0^1r\varphi_n^2>0$ 因 $\varphi_n\not\equiv0$、$r>0$。 $\square$

归一化后 $\hat\varphi_n=\varphi_n/\sqrt{\delta_n}$ 构成 $L^2_r(0,1)$ 的规范正交系。特征值问题的自伴性使得它还是完备的：任何满足 Dirichlet 条件的函数 $f$ 可以展开为

$$f(x)=\sum_{n=0}^{\infty}a_n\varphi_n(x),\qquad a_n=\frac{1}{\delta_n}\int_0^1r(x)f(x)\varphi_n(x)\,\mathrm{d}x .$$

取 $r\equiv1$、$q\equiv0$、$p\equiv1$ 并取第一类边值条件，就退化为正弦级数；取第二类条件则退化为余弦级数。Fourier 级数因此是 S–L 理论最古老的特例，而展开之所以可能，根本原因正是这里的正交性与完备性。

## 5. Green 函数与非齐次问题

特征值决定了非齐次问题 $\mathcal{L}[y]=f$ 的可解性：不是特征值时算子可逆，解由积分算子给出；是特征值时出现相容性条件。把逆算子写成积分核，就是 Green 函数。为记号方便，本节的算子取为 $\mathcal{L}_\lambda[y]=-(py')'-(q+\lambda r)y$（与第 1 节的方程整体差一个符号，故 $\mathcal{L}_\lambda[y]=0$ 与它是同一个方程），边值条件仍为定义 1.1 的两条。

!!! abstract "定义 5.1（Green 函数）"
    若 $G(x,\xi)$（$a\le x,\xi\le b$）满足：（i）$G$ 连续；（ii）$x\ne\xi$ 时 $\mathcal{L}_\lambda[G(\cdot,\xi)]=0$；（iii）在 $x=\xi$ 处有跳跃

    $$\frac{\partial G}{\partial x}(\xi+,\xi)-\frac{\partial G}{\partial x}(\xi-,\xi)=-\frac{1}{p(\xi)},$$

    （iv）作为 $x$ 的函数满足两条边值条件，则称之为该问题的 **Green 函数**。

!!! abstract "定理 5.1（Green 函数的存在与表示）"
    $\lambda$ 不是特征值时，Green 函数存在且唯一，并且 $\mathcal{L}_\lambda[y]=f$ 连同齐次边值条件的唯一解可写成

    $$y(x)=\int_a^bG(x,\xi)f(\xi)\,\mathrm{d}\xi .$$

??? note "证明"
    **要证**：构造出满足（i）–（iv）的 $G$，并验证上述积分给出所求解。

    **已知**：$\lambda$ 不是特征值；设 $u$ 是 $\mathcal{L}_\lambda[y]=0$ 满足左端条件的非零解，$v$ 是满足右端条件的非零解。

    **第一步（构造）**：令 $\Delta(x)=p(x)\bigl(u'(x)v(x)-u(x)v'(x)\bigr)$。由 Liouville 公式 $\Delta$ 为常数；若 $\Delta=0$，则 $u,v$ 线性相关，其公共解同时满足两端条件，$\lambda$ 就是特征值，矛盾。故 $\Delta\ne0$，定义

    $$G(x,\xi)=\frac{1}{\Delta}\,u\bigl(\min(x,\xi)\bigr)\,v\bigl(\max(x,\xi)\bigr).$$

    **第二步（验证）**：$G$ 连续，在对角线外满足 $\mathcal{L}_\lambda G=0$，且

    $$\frac{\partial G}{\partial x}(\xi+)-\frac{\partial G}{\partial x}(\xi-)=\frac{u(\xi)v'(\xi)-u'(\xi)v(\xi)}{\Delta}=-\frac1{p(\xi)},$$

    边值条件由 $u,v$ 的取法得到，故（i）–（iv）成立。

    **第三步（求导两次）**：令 $y=\int Gf$。因 $G$ 连续，$y'=\int G_xf$；因 $G_x$ 在对角线上有跳跃 $-1/p$，

    $$y''=\int_a^bG_{xx}f\,\mathrm{d}x+\Bigl(\frac{\partial G}{\partial x}(\xi+)-\frac{\partial G}{\partial x}(\xi-)\Bigr)f(x)=\int_a^bG_{xx}f\,\mathrm{d}x-\frac{f(x)}{p(x)} .$$

    代入 $\mathcal{L}_\lambda$ 得 $\mathcal{L}_\lambda[y]=f+\int_a^b\mathcal{L}_\lambda[G]f=f$，边界项由 $G$ 满足边值条件而消失。唯一性由齐次问题只有零解给出。

    **结论**：Green 函数存在，且把逆算子写成积分算子。 $\square$

!!! abstract "定理 5.2（Fredholm 二择一）"
    设 $\varphi_m$ 是对应于特征值 $\lambda_m$ 的特征函数。非齐次问题 $\mathcal{L}_\lambda[y]=f$ 在 $\lambda$ 不是特征值时有唯一解；在 $\lambda=\lambda_m$ 时有解的充要条件是

    $$\int_a^bf(x)\varphi_m(x)\,\mathrm{d}x=0,$$

    此时解构成一族 $y_p+c\varphi_m$。

??? note "证明"
    **要证**：特征值情形下，相容性条件是积分正交条件。

    **已知**：$\varphi_m$ 满足齐次方程与齐次边值条件；$\mathcal{L}_\lambda$ 与边值条件对称。

    **第一步（乘以特征函数并积分）**：把 $\mathcal{L}_{\lambda_m}[y]=f$ 与 $\mathcal{L}_{\lambda_m}[\varphi_m]=0$ 分别乘以 $\varphi_m$ 与 $y$ 相减并在 $[a,b]$ 上积分，得

    $$\int_a^b\Bigl(\varphi_m\mathcal{L}[y]-y\mathcal{L}[\varphi_m]\Bigr)\mathrm{d}x=\int_a^bf\varphi_m\,\mathrm{d}x .$$

    **第二步（左端为零）**：左端是 $\bigl[p(y\varphi_m'-y'\varphi_m)\bigr]_a^b$，由两端边值条件为零。故 $\int_a^bf\varphi_m=0$ 是必要条件。

    **第三步（充分性）**：把 $f$ 按特征函数展开 $f=\sum_ka_k\varphi_k$。若 $a_m=0$，则

    $$y=\sum_{k\ne m}\frac{a_k}{\lambda_k-\lambda_m}\varphi_k$$

    逐项满足方程与边值条件（级数由 Sturm 比较定理给出的特征值增长估计一致收敛），即为一个解；再加上任意 $c\varphi_m$ 仍是解。

    **结论**：可解性被一个积分正交条件完全刻画。 $\square$

## 6. 周期边值问题

把区间端点粘起来，就得到周期条件。这时 $-y''$ 的「边界」消失，但在常数附近又多出自由度，特征值的重数结构也随之变化：单特征值与二重特征值交替出现。

!!! abstract "定义 6.1（周期边值问题）"
    设 $f(t,x)$ 连续、对 $x$ 满足局部 Lipschitz 条件且关于 $t$ 以 $1$ 为周期。称方程 $\dot x=f(t,x)$ 连同条件

    $$x(0)=x(1),\qquad \dot x(0)=\dot x(1)$$

    为**周期边值问题**，条件称为周期边值条件。若某个 $\lambda$ 使其线性问题有非零解，则称 $\lambda$ 为特征值。

!!! abstract "引理 6.1（满足周期条件即为周期解）"
    若方程 $\dot x=f(t,x)$ 的解 $x=\varphi(t)$ 满足周期边值条件，则 $\varphi$ 是 $1$-周期的。

??? note "证明"
    **要证**：$\varphi(t+1)\equiv\varphi(t)$。

    **已知**：$f(t+1,x)=f(t,x)$；$\varphi(0)=\varphi(1)$、$\varphi'(0)=\varphi'(1)$；解唯一。

    **第一步（平移仍是解）**：令 $\psi(t)=\varphi(t+1)$，由 $f$ 关于 $t$ 的周期性，$\psi$ 也满足方程。

    **第二步（初值相同）**：$\psi(0)=\varphi(1)=\varphi(0)$，$\psi'(0)=\varphi'(1)=\varphi'(0)$。

    **结论**：由唯一性 $\psi\equiv\varphi$，即 $\varphi$ 以 $1$ 为周期。 $\square$

!!! abstract "定理 6.1（周期问题的特征值结构）"
    考虑 $(p x')'+(\lambda r+q)x=0$ 带以 $1$ 为周期的系数 $p,r,q$（$p,r>0$）与周期边值条件。则存在特征值

    $$\lambda_0<\lambda_1\le\lambda_2<\lambda_3\le\lambda_4<\cdots\le\lambda_{2j+1}\le\lambda_{2j+2}<\cdots,\qquad \lambda_n\to+\infty,$$

    且 $\lambda_0$ 与相邻的一对 $\lambda_{2j+1}\le\lambda_{2j+2}$ 分别对应：单重时一个线性无关特征函数，二重时两个；$\varphi(t,\lambda_0)$ 在 $[0,1]$ 上无零点，而 $\varphi(t,\lambda_{2j+1})$、$\varphi(t,\lambda_{2j+2})$ 在 $[0,1)$ 上恰有 $2j+2$ 个零点。

常系数情形最能说明重数的来源：$x''+\lambda x=0$ 的周期条件要求 $\sqrt\lambda\in2\pi\mathbb{Z}$，每个非零特征值 $\lambda=(2n\pi)^2$ 都给出 $\cos2n\pi t$ 与 $\sin 2n\pi t$ 两个特征函数（二重），而 $\lambda_0=0$ 只给出常数（单重）。这与定理 6.1 的 $\lambda_{2j+1}=\lambda_{2j+2}$ 情形吻合。

## 例题

!!! example "例 7.1（Neumann 问题的特征值）"
    求边值问题 $y''+\lambda y=0$、$y'(0)=0$、$y'(l)=0$ 的特征值与特征函数。

??? note "解答"
    按 $\lambda$ 的符号分三种情形。当 $\lambda=-a^2<0$ 时通解为 $c_1\mathrm{e}^{ax}+c_2\mathrm{e}^{-ax}$，由边值条件得 $ac_1-ac_2=0$ 与 $ac_1\mathrm{e}^{al}-ac_2\mathrm{e}^{-al}=0$，行列式不为零，故 $c_1=c_2=0$，无非零解。当 $\lambda=0$ 时通解为 $c_1+c_2x$，条件给出 $c_2=0$，故 $y\equiv1$ 是解，$\lambda_0=0$ 是特征值。当 $\lambda=a^2>0$ 时通解为 $c_1\cos ax+c_2\sin ax$，条件给出 $ac_2=0$ 与 $-ac_1\sin al+ac_2\cos al=0$，要求 $\sin al=0$，即 $a=n\pi/l$。

    于是特征值为 $\lambda_n=(n\pi/l)^2$（$n=0,1,2,\dots$），特征函数为 $\varphi_0\equiv1$ 与 $\varphi_n(x)=\cos\dfrac{n\pi x}{l}$（$n\ge1$）。它们关于权 $1$ 正交，这正是余弦级数的正交性。

!!! example "例 7.2（用 Green 函数解非齐次问题）"
    设 $\lambda>0$ 且不是 $y''+\lambda y=0$、$y(0)=y(1)=0$ 的特征值。写出该边值问题的 Green 函数，并求解 $y''+\lambda y=1$、$y(0)=y(1)=0$。

??? note "解答"
    取 $p\equiv1$、$q\equiv0$、$r\equiv1$，则 $\mathcal{L}_\lambda[y]=-y''-\lambda y$。左端条件的解 $u(x)=\sin\sqrt\lambda x$，右端条件的解 $v(x)=\sin\sqrt\lambda(1-x)$，

    $$\Delta=u'v-uv'=\sqrt\lambda\sin\sqrt\lambda ,$$

    故 $\Delta\ne0$ 等价于 $\sin\sqrt\lambda\ne0$，即 $\lambda\ne(n\pi)^2$，正是「不是特征值」。于是

    $$G(x,\xi)=\frac{\sin\bigl(\sqrt\lambda\min(x,\xi)\bigr)\sin\bigl(\sqrt\lambda(1-\max(x,\xi))\bigr)}{\sqrt\lambda\sin\sqrt\lambda}.$$

    方程 $y''+\lambda y=1$ 即 $\mathcal{L}_\lambda[y]=-1$，故 $y=-\int_0^1G(x,\xi)\,\mathrm{d}\xi$，算出

    $$y(x)=\frac{\sin\sqrt\lambda-\sin\sqrt\lambda x-\sin\sqrt\lambda(1-x)}{\lambda\sin\sqrt\lambda}.$$

    代入验证：$y''+\lambda y=\dfrac{\sin\sqrt\lambda x+\sin\sqrt\lambda(1-x)+\sin\sqrt\lambda-\sin\sqrt\lambda x-\sin\sqrt\lambda(1-x)}{\sin\sqrt\lambda}=1$，且 $y(0)=y(1)=0$。

!!! example "例 7.3（共振：特征值处无解）"
    证明 $y''+\lambda y=1$、$y(0)=y(1)=0$ 在 $\lambda=(n\pi)^2$（$n\ge1$）时无解。

??? note "解答"
    此时 $\varphi_n(x)=\sin n\pi x$ 是对应特征值 $\lambda_n=(n\pi)^2$ 的特征函数。由定理 5.2，有解的必要条件是

    $$\int_0^1\sin n\pi x\,\mathrm{d}x=\frac{1-\cos n\pi}{n\pi}\ne0,$$

    故无解。直观上，把方程乘以 $\varphi_n$ 并在 $[0,1]$ 上分部积分，左端的 $\bigl[y'\varphi_n-y\varphi_n'\bigr]_0^1=0$，右端却必须是 $\int_0^1\varphi_n\ne0$，矛盾。这也说明例 7.2 中「$\lambda$ 不是特征值」的条件不可省去。

## 习题

1. 设 $Q$ 在 $\mathbb{R}$ 上连续，且存在 $m>0$ 使 $Q(x)>m$。证明 $y''+Q(x)y=0$ 的每个非零解无限振动，且相邻零点之差小于 $\pi/\sqrt m$。
2. 在 Sturm 比较定理中，若进一步设 $R(x)>Q(x)$，证明零点可以取在开区间内：存在 $x_0\in(x_1,x_2)$ 使 $\psi(x_0)=0$。
3. 设 $p$ 是 $2\pi$-周期的连续函数，$\omega>0$ 且 $\omega\notin\mathbb{Z}$。证明 $x''+\omega^2x=p(t)$ 有唯一的 $2\pi$-周期解，并且该方程的所有解都在 $(-\infty,+\infty)$ 上有界。

??? note "习题答案"
    **1.** 在定理 2.1 中把比较方程取为 $y''+my=0$，它的解 $\sin\bigl(\sqrt m(x-x_0)\bigr)$ 的相邻零点为 $x_0$ 与 $x_0+\pi/\sqrt m$；所给方程的系数 $Q(x)>m$ 扮演 $R$ 的角色，故所给方程的任一非零解在该区间上取零。逐段推进即得无限多个零点，且相邻零点之差小于 $\pi/\sqrt m$。

    **2.** 用定理 2.1 证明中的记号，$\bigl(\mathrm{e}^{\int p}v\bigr)'=\mathrm{e}^{\int p}(R-Q)\varphi\psi>0$ 严格成立，故 $\mathrm{e}^{\int p}v$ 严格递增。若 $\psi(x_1)=0$，则 $v(x_1)=0$，于是 $v(x_2)>0$；但 $x_1,x_2$ 是 $\varphi$ 的零点，$v(x_2)=\psi(x_2)\varphi'(x_2)$，而 $\varphi'(x_2)<0$，故 $\psi(x_2)<0$，与 $\psi(x_2)\ge0$ 矛盾。同理 $\psi(x_2)\ne0$。所以零点只能在开区间内部。

    **3.** 把解展成 Fourier 级数 $x=\sum x_ne^{\mathrm{i}nt}$、$p=\sum p_ne^{\mathrm{i}nt}$，代入得 $(\omega^2-n^2)x_n=p_n$。因 $\omega\notin\mathbb{Z}$，$\omega^2-n^2\ne0$，故 $x_n=p_n/(\omega^2-n^2)$ 唯一确定；$n$ 充分大时 $|x_n|\le2|p_n|/n^2$，故 $\sum|x_n|<\infty$，级数一致收敛，给出一个 $2\pi$-周期解。齐次方程 $x''+\omega^2x=0$ 没有非零的 $2\pi$-周期解（否则 $\omega\in\mathbb{Z}$），故这个周期解唯一；任一解与它之差满足齐次方程，等于 $c_1\cos\omega t+c_2\sin\omega t$，在 $\mathbb{R}$ 上有界。于是方程的所有解都有界。

## 相关页面

- [高阶线性方程](ode-higher-order.md)：常系数方程的通解与线性无关解组是本节比较定理的计算基础。
- [Fourier 级数与偏微分方程](ode-fourier-pde.md)：三角函数的正交性是 S–L 理论在 $p=r=1$、$q=0$ 时的特例。
- [线性方程组](ode-systems.md)：Wronsky 行列式与基本解矩阵给出特征值单重性的判据。
- [解的存在唯一性](ode-existence.md)：特征值随参数连续变化，靠的是解对参数的连续依赖。
- [稳定性与相平面](ode-stability.md)：稳定极限环就是周期解，与周期边值问题的视角互补。
- [数学物理方法](../math-physics/separation.md)：分离变量法把偏微分方程化为这里的特征值问题。

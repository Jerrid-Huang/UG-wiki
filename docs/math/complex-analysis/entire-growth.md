# 整函数的增长、Jensen 公式与 Hadamard 分解

整函数的零点密度与它在无穷远处的增长速度互相制约：零点越多，函数必须增长得越快。Jensen 公式把这一直观写成精确的积分恒等式；对有限阶整函数，它给出零点计数估计，再配合典型因子的下界估计，就能把整个函数按零点分解为只差一个指数多项式因子的无穷乘积，这就是 Hadamard 分解定理。

!!! tip "前置与后续"
    前置：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)，以及由[全纯函数的积分表示](cauchy-integral.md)中 Cauchy 积分公式导出的平均值性质。后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 把 Hadamard 分解用于 $1/\Gamma$，[Zeta 函数的零点与素数定理](prime-number-theorem.md)用 Jensen 型估计控制 zeta 的零点密度。

## 1. Jensen 公式

对多项式，零点的模与首项系数、边界增长之间有简单关系；Jensen 公式是这一关系对全纯函数的精确版本。

!!! abstract "定义 1.1（零点计数函数）"
    设 $f$ 在包含闭圆盘 $\overline{D_R}$ 的域上全纯，$f\not\equiv0$。记 $n_f(r)$ 为 $f$ 在 $D_r=\{|z|<r\}$ 内的零点个数（计重数），其中 $0<r<R$。$n_f(r)$ 关于 $r$ 单调不减。

!!! abstract "定理 1.1（Jensen 公式）"
    设 $f$ 在包含 $\overline{D_R}$ 的域上全纯，$f(0)\ne0$，$f$ 在圆周 $C_R=\{|z|=R\}$ 上无零点，$z_1,\dots,z_N$ 是 $f$ 在 $D_R$ 内的全部零点（计重数）。则

    $$\log|f(0)|=\sum_{k=1}^{N}\log\frac{|z_k|}{R}+\frac{1}{2\pi}\int_0^{2\pi}\log|f(Re^{i\theta})|\,d\theta.$$

??? note "证明"
    **要证**：上式成立。
    **已知**：$f$ 在 $\overline{D_R}$ 的邻域上全纯且 $f(0)\ne0$，$C_R$ 上无零点；平均值公式；无零点全纯函数在单连通域上可写成指数。
    **第一步**：若公式对 $f_1,f_2$ 成立，则对 $f_1f_2$ 也成立，因为 $\log|f_1f_2|=\log|f_1|+\log|f_2|$ 且零点集合并。
    **第二步**：写出 $f(z)=(z-z_1)\cdots(z-z_N)g(z)$，其中 $g$ 在 $\overline{D_R}$ 的邻域上全纯且无零点。故只需分别对无零点的 $g$ 与线性因子 $z-z_j$ 证明公式。
    **第三步**：对无零点的 $g$，在略大的圆盘上取 $g=e^h$，则 $\log|g|=\operatorname{Re}h$ 调和；由平均值公式得 $\log|g(0)|=\frac1{2\pi}\int_0^{2\pi}\log|g(Re^{i\theta})|\,d\theta$。
    **第四步**：对线性因子 $z-w$（$|w|<R$），公式化为 $\log|w|=\log(|w|/R)+\log R+\frac1{2\pi}\int_0^{2\pi}\log|e^{i\theta}-w/R|\,d\theta$，即需证 $\int_0^{2\pi}\log|1-ae^{i\theta}|\,d\theta=0$（$|a|<1$）。若 $a=0$ 显然；若 $a\ne0$，取圆盘上无零点的 $1-az$ 的对数分支 $G$，则 $G(0)=0$ 且 $\log|1-az|=\operatorname{Re}G$，再用平均值公式。
    **结论**：三步合成即得 Jensen 公式。$\square$

!!! abstract "定理 1.2（Jensen 公式的积分形式）"
    在定理 1.1 的条件下，

    $$\int_0^R n_f(r)\frac{dr}{r}=\frac{1}{2\pi}\int_0^{2\pi}\log|f(Re^{i\theta})|\,d\theta-\log|f(0)|.$$

??? note "推导"
    **要证**：积分形式。
    **已知**：定理 1.1；$n_f(r)$ 是模小于 $r$ 的零点个数（计重数）。
    **第一步**：把定理 1.1 右端的和改写为 $-\sum_k\log(R/|z_k|)=-\sum_k\int_{|z_k|}^{R}dr/r$，交换有限求和与积分。
    **第二步**：$\sum_k\int_{|z_k|}^{R}dr/r=\int_0^R n_f(r)\,dr/r$，移项即得积分形式。
    **结论**：积分形式成立。$\square$

## 2. 有限阶整函数

为了用 Jensen 公式估计零点数，需要对 $|f|$ 在无穷远处的增长速度加一个确切的上界。

!!! abstract "定义 2.1（整函数的阶）"
    设 $f$ 为整函数。若存在 $\rho>0$ 与 $A,B>0$ 使 $|f(z)|\le Ae^{B|z|^\rho}$ 对一切 $z\in\mathbb C$ 成立，则称 $f$ 的**增长阶不超过** $\rho$。称

    $$\rho_f=\inf\{\rho>0:\ |f(z)|\le Ae^{B|z|^\rho}\ \text{对某 }A,B>0\}$$

    为 $f$ 的**阶**。例如 $e^{z^2}$ 的阶为 $2$，$\sin\pi z$ 的阶为 $1$，$\cos\sqrt z$ 的阶为 $1/2$。

!!! abstract "定理 2.1（阶与零点密度）"
    设整函数 $f$ 的阶不超过 $\rho$。则：
    (i) 存在 $C>0$ 使 $n_f(r)\le Cr^\rho$ 对一切充分大的 $r$ 成立；
    (ii) 若 $a_1,a_2,\dots$ 是 $f$ 的非零零点（计重数），则对任意 $s>\rho$ 有 $\sum_{k=1}^{\infty}|a_k|^{-s}<\infty$。

??? note "证明"
    **要证**：上述两条估计。
    **已知**：$|f(z)|\le Ae^{B|z|^\rho}$；定理 1.2。
    **第一步**：先设 $f(0)\ne0$。由定理 1.2 并取 $R=2r$，

    $$\int_r^{2r}n_f(x)\frac{dx}{x}\le\frac1{2\pi}\int_0^{2\pi}\log|f(2re^{i\theta})|\,d\theta-\log|f(0)|\le C r^\rho.$$

    左边由 $n_f$ 单调不减有下界 $n_f(r)\log2$，故 $n_f(r)\le Cr^\rho$。若 $f(0)=0$，把 $f$ 除以 $z^m$（$m$ 为原点零点阶）即化到此情形，零点数只差常数 $m$。
    **第二步**：对 (ii)，按二进环带分组：

    $$\sum_{|a_k|\ge1}|a_k|^{-s}=\sum_{j=0}^{\infty}\sum_{2^j\le|a_k|<2^{j+1}}|a_k|^{-s}\le\sum_{j=0}^{\infty}2^{-js}n_f(2^{j+1})\le c\sum_{j=0}^{\infty}2^{(\rho-s)j}<\infty,$$

    最后一步因为 $s>\rho$。
    **结论**：两条估计都成立。$\square$

## 3. 典型因子与乘积下界

无穷乘积 $\prod(1-z/a_n)$ 只有在 $\sum|a_n|^{-1}<\infty$ 时才内部一致收敛；对一般的有限阶整函数，需要在每个因子上添加指数因子来抵消前若干阶对数项。

!!! abstract "定义 3.1（典型因子）"
    沿用 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)中的记号，令 $E_1(w)=1-w$，并对 $n\ge2$ 令

    $$E_n(w)=(1-w)\exp\left(w+\frac{w^2}{2}+\cdots+\frac{w^{n-1}}{n-1}\right).$$

    $E_n$ 是 $n-1$ 次典型因子。若整函数 $f$ 的阶为 $\rho_0$，$k=\lfloor\rho_0\rfloor$，则取 $E_{k+1}$ 作乘积因子。

!!! abstract "引理 3.1（典型因子的估计）"
    对 $n\ge1$ 存在与 $n$ 无关的常数 $c>0$，使：当 $|w|\le1/2$ 时 $|1-E_n(w)|\le2e|w|^n$ 且 $|E_n(w)|\ge e^{-2|w|^n}$；当 $|w|\ge1/2$ 时 $|E_n(w)|\ge|1-w|e^{-c|w|^{n-1}}$。

??? note "证明"
    **要证**：三条估计。
    **已知**：$E_n(w)=(1-w)\exp(\sum_{j=1}^{n-1}w^j/j)$；$|w|<1$ 时 $\log(1-w)=-\sum_{j=1}^{\infty}w^j/j$；$|u|\le1$ 时 $|1-e^u|\le e|u|$。
    **第一步**：当 $|w|\le1/2$ 时 $\log E_n(w)=-\sum_{j=n}^{\infty}w^j/j$，故 $|\log E_n(w)|\le|w|^n\sum_{j=0}^{\infty}2^{-j}=2|w|^n$。于是 $|E_n(w)|\ge e^{-2|w|^n}$；又 $|1-e^{\log E_n(w)}|\le e|\log E_n(w)|\le2e|w|^n$。
    **第二步**：当 $|w|\ge1/2$ 时，$|\sum_{j=1}^{n-1}w^j/j|\le|w|^{n-1}\sum_{k=0}^{\infty}2^{-k}=2|w|^{n-1}$，故 $|E_n(w)|\ge|1-w|e^{-2|w|^{n-1}}$。
    **结论**：三条估计成立。$\square$

!!! abstract "引理 3.2（乘积的下界）"
    设 $f$ 为阶 $\rho_0$ 的整函数，$k=\lfloor\rho_0\rfloor$，非零零点为 $a_1,a_2,\dots$，令 $P(z)=\prod_{n=1}^{\infty}E_{k+1}(z/a_n)$。对任意 $s$ 满足 $\rho_0<s<k+1$，存在 $c>0$ 使

    $$|P(z)|\ge e^{-c|z|^s}$$

    对所有不在圆盘 $B(a_n,|a_n|^{-k-1})$（$n=1,2,\dots$）中的 $z$ 成立。

??? note "证明"
    **要证**：$|P(z)|\ge e^{-c|z|^s}$ 在坏圆盘之外成立。
    **已知**：引理 3.1；定理 2.1(i)(ii)；$\rho_0<s<k+1$。
    **第一步**：把 $P(z)$ 分成两部分：$P_1$ 对应 $|a_n|\le2|z|$，$P_2$ 对应 $|a_n|>2|z|$。对 $P_2$，有 $|z/a_n|\le1/2$，故由引理 3.1

    $$|E_{k+1}(z/a_n)|\ge e^{-2|z/a_n|^{k+1}}\ge\exp\left(-C|z|^{k+1}|a_n|^{-(k+1)}\right).$$

    由 $|a_n|>2|z|$ 与 $s<k+1$ 得 $|a_n|^{-(k+1)}\le C|a_n|^{-s}|z|^{s-k-1}$，再用 $\sum|a_n|^{-s}<\infty$，得 $|P_2|\ge e^{-c|z|^s}$。
    **第二步**：对 $P_1$ 用引理 3.1 的第二个估计：$|E_{k+1}(z/a_n)|\ge|1-z/a_n|e^{-c'|z/a_n|^k}$。指数部分由 $n_f(2|z|)\le C|z|^s$ 与 $\sum_{|a_n|\le2|z|}|a_n|^{-k}\le C|z|^s$ 控制，其乘积不小于 $e^{-c|z|^s}$。
    **第三步**：在坏圆盘之外，$|1-z/a_n|=|a_n-z|/|a_n|\ge|a_n|^{-k-2}$，故 $\prod_{|a_n|\le2|z|}|1-z/a_n|\ge\prod_{|a_n|\le2|z|}|a_n|^{-k-2}$。取对数得

    $$(k+2)\sum_{|a_n|\le2|z|}\log|a_n|\le(k+2)n_f(2|z|)\log(2|z|)\le C|z|^s\log(2|z|)\le C'|z|^{s'},$$

    其中 $s'>s$ 且 $s'<k+1$；因 $s'>s$，所得下界也给出原来的 $s$ 的下界。
    **结论**：把 $P_1$、$P_2$ 的估计相乘即得引理。$\square$

!!! abstract "推论 3.1（存在避开坏圆盘的半径）"
    存在趋于无穷的半径 $r_m$，使 $|P(z)|\ge e^{-c|z|^s}$ 对所有 $|z|=r_m$ 成立（这里 $s$ 与 $c$ 如引理 3.2）。

??? note "证明"
    **要证**：存在 $r_m\to\infty$ 使圆周 $|z|=r_m$ 避开所有坏圆盘。
    **已知**：由定理 2.1(ii)，$\sum_n|a_n|^{-k-1}<\infty$；引理 3.2。
    **第一步**：取 $N$ 使 $\sum_{n>N}|a_n|^{-k-1}<1/10$。对充分大的整数 $L$，坏圆盘在径向的投影区间 $I_n=[|a_n|-|a_n|^{-k-1},|a_n|+|a_n|^{-k-1}]$（$n>N$）的总长度小于 $1$，故不能覆盖 $[L,L+1]$。
    **第二步**：取 $r_m\in[L,L+1]$ 落在所有 $I_n$ 之外，则圆周 $|z|=r_m$ 不交任何坏圆盘，由引理 3.2 得所需下界。
    **结论**：这样的半径序列存在。$\square$

## 4. Hadamard 分解定理

Weierstrass 乘积中的因子次数 $n$ 随零点变化，指数部分 $e^{g(z)}$ 中的 $g$ 也只是整函数。对有限阶整函数，情况大大简化：典型因子的次数可以取得一致，而 $g$ 必为低次多项式。

!!! abstract "定理 4.1（Hadamard 分解定理）"
    设整函数 $f\not\equiv0$ 的阶为 $\rho_0$，$k=\lfloor\rho_0\rfloor$；$m$ 是 $f$ 在 $0$ 处的零点阶，$a_1,a_2,\dots$ 是全部非零零点（计重数）。则存在次数不超过 $k$ 的多项式 $P$，使

    $$f(z)=e^{P(z)}z^m\prod_{n=1}^{\infty}E_{k+1}\!\left(\frac{z}{a_n}\right).$$

??? note "证明"
    **要证**：$f$ 可写成上述乘积与 $e^{P}$ 之积，且 $\deg P\le k$。
    **已知**：定理 2.1；引理 3.1；推论 3.1；$f$ 的阶为 $\rho_0$；$k=\lfloor\rho_0\rfloor$。
    **第一步**：由定理 2.1(ii)，$\sum|a_n|^{-(k+1)}<\infty$；又由引理 3.1，$|1-E_{k+1}(z/a_n)|\le2e|z/a_n|^{k+1}$。故 $E(z)=z^m\prod_nE_{k+1}(z/a_n)$ 内闭一致收敛，且与 $f$ 有相同的零点（计重数）。
    **第二步**：$f/E$ 是全纯无零点函数，故 $f/E=e^g$，$g$ 为整函数。取任意 $s$ 满足 $\rho_0<s<k+1$，则 $|f(z)|\le Ae^{B|z|^s}$。在推论 3.1 的圆周上，

    $$\operatorname{Re}g(z)=\log|f(z)|-\log|E(z)|\le C|z|^s,$$

    其中 $|z|=r_m\to\infty$。
    **第三步**：下面的引理 4.2 说明，满足这种边界实部估计的整函数 $g$ 必是次数不超过 $s$ 的多项式；因为 $s$ 可取得任意接近 $\rho_0$ 且小于 $k+1$，整数次数必不超过 $k$。
    **结论**：$f=e^{P}E$，其中 $\deg P\le k$。$\square$

!!! abstract "引理 4.2（边界实部估计推出多项式）"
    设 $g$ 为整函数，$u=\operatorname{Re}g$，且存在 $r_m\to\infty$ 使 $u(z)\le C|z|^s$ 对所有 $|z|=r_m$ 成立。则 $g$ 是次数不超过 $\lfloor s\rfloor$ 的多项式。

??? note "证明"
    **要证**：$g$ 是多项式且次数不超过 $\lfloor s\rfloor$。
    **已知**：$g(z)=\sum_{n=0}^{\infty}a_nz^n$；$2u=g+\bar g$；$u\le C|z|^s$ 在 $|z|=r_m$ 上成立。
    **第一步**：在圆周 $|z|=r$ 上比较 $g+\bar g$ 的 Fourier 系数（$n>0$）：

    $$a_nr^n=\frac1\pi\int_0^{2\pi}u(re^{i\theta})e^{-in\theta}\,d\theta.$$

    **第二步**：取 $r=r_m$，得 $|a_n|r_m^n\le2Cr_m^s$；令 $m\to\infty$。若 $n>s$，则 $r_m^{n-s}\to\infty$，故 $a_n=0$。
    **结论**：$g$ 只有不超过 $\lfloor s\rfloor$ 次的项。$\square$

## 例题

!!! example "例 5.1"
    用 Hadamard 分解定理导出 $\sin\pi z=\pi z\prod_{n=1}^{\infty}(1-z^2/n^2)$。

??? note "解答"
    $\sin\pi z$ 是整函数，$|\sin\pi z|\le e^{\pi|z|}$，故阶不超过 $1$；沿虚轴 $\sin(\pi iy)=i\sinh(\pi y)$ 表明阶不小于 $1$，故阶为 $1$。其零点为全体整数（均为单零点），$k=\lfloor1\rfloor=1$。Hadamard 分解给出

    $$\sin\pi z=e^{P(z)}z\prod_{n=1}^{\infty}E_2\!\left(\frac{z}{n}\right)E_2\!\left(-\frac{z}{n}\right),\qquad \deg P\le1.$$

    由 $E_2(w)=(1-w)e^w$，有 $E_2(z/n)E_2(-z/n)=(1-z^2/n^2)$。两边除以 $z$ 并令 $z\to0$，与 $\sin\pi z/z$ 在 $z=0$ 的极限 $\pi$ 比较，得 $e^{P(z)}\equiv\pi$，即 $P\equiv\log\pi$。

!!! example "例 5.2"
    求整函数 $\cos\sqrt z=\sum_{n=0}^{\infty}(-1)^nz^n/(2n)!$ 的阶与 Hadamard 分解。

??? note "解答"
    由定义 $\cos\sqrt z$ 是整函数，且直接由级数估计 $|\cos\sqrt z|\le e^{\sqrt{|z|}}$，故阶不超过 $1/2$；它在 $z_n=((n+1/2)\pi)^2$（$n\ge0$）处有单零点，故阶恰为 $1/2$，$k=\lfloor1/2\rfloor=0$。于是 Hadamard 分解为

    $$\cos\sqrt z=\prod_{n=0}^{\infty}E_1\!\left(\frac{z}{z_n}\right)=\prod_{n=0}^{\infty}\left(1-\frac{z}{z_n}\right),$$

    其中 $z_n=(2n+1)^2\pi^2/4$。常数因子由 $z=0$ 时左边为 $1$、右边为 $1$ 确定。

!!! example "例 5.3"
    确定 $e^{z^2}$ 的阶，并用 Hadamard 分解说明其无零点形式。

??? note "解答"
    $|e^{z^2}|=e^{\operatorname{Re}z^2}\le e^{|z|^2}$，故阶不超过 $2$；沿正实轴 $e^{x^2}$ 的增长表明阶不能小于 $2$，故阶为 $2$。它没有零点，$m=0$，Hadamard 分解为 $e^{z^2}=e^{P(z)}$，$\deg P\le\lfloor2\rfloor=2$，确实取 $P(z)=z^2$。

## 习题

1. 对 $f(z)=z-w$（$|w|<R$）写出 Jensen 公式，并证明 $\int_0^{2\pi}\log|Re^{i\theta}-w|\,d\theta=2\pi\log R$。
2. 设整函数 $f$ 有限阶 $\rho$ 且无零点。用 Hadamard 分解证明 $f=e^{P}$，$P$ 为次数不超过 $\lfloor\rho\rfloor$ 的多项式。
3. 证明 $\prod_{n=1}^{\infty}(1-z/n^2)$ 定义整函数，其零点为 $n^2$，并求其阶。

??? note "习题答案"
    **1.** Jensen 公式给出 $\log|w|=\log(|w|/R)+\frac1{2\pi}\int_0^{2\pi}\log|Re^{i\theta}-w|\,d\theta$（$|w|<R$，$w\ne0$），整理即得 $\int_0^{2\pi}\log|Re^{i\theta}-w|d\theta=2\pi(\log|w|+\log R-\log|w|)=2\pi\log R$。$w=0$ 时也由直接积分得到。
    **2.** 无零点使 $m=0$ 且乘积为空；Hadamard 分解直接给出 $f=e^{P}$，其中 $P$ 的次数不超过 $\lfloor\rho\rfloor$。
    **3.** 由 $\sum1/n^2<\infty$ 与无穷乘积判别法，乘积在 $\mathbb C$ 上内闭一致收敛，故为整函数；零点恰为 $z=n^2$（$n\ge1$），均为一阶。另一方面 $\sin(\pi\sqrt z)/(\pi\sqrt z)=\prod_{n=1}^{\infty}(1-z/n^2)$，后者是阶 $1/2$ 的整函数，故该乘积的阶为 $1/2$。

## 相关页面

- 先修：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 后续：[全纯开拓与整函数构造](continuation.md)、[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)
- 对照：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[Picard 定理与微分几何方法](picard-theorems.md)
- 目录：[复变函数目录](index.md)

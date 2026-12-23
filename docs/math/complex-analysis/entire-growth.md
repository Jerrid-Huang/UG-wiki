# 整函数的增长、Jensen 公式与 Hadamard 分解

整函数的零点密度与它在无穷远处的增长速度相互制约：零点越多，函数增长得越快。Jensen 公式把这一直观写成精确的积分恒等式；对有限阶整函数，它给出零点计数估计，再配合典型因子的下界估计，便得到按零点展开的 Hadamard 分解。

!!! tip "前置与后续"
    前置：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)，以及从[全纯函数的积分表示](cauchy-integral.md)中 Cauchy 积分公式导出的平均值性质。后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)把 Hadamard 分解用于 $1/\Gamma$，[Zeta 函数的零点与素数定理](prime-number-theorem.md)用 Jensen 型估计控制 $\zeta$ 的零点密度。

!!! info "页面分工"
    本页证明 Jensen 公式，并对有限阶整函数建立零点密度估计与 Hadamard 分解；[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)对一般整函数使用随零点变化的因子次数建立 Weierstrass 乘积，[全纯开拓与整函数构造](continuation.md)把构造定理推广到一般域。两页的典型因子 $E_n$ 记号一致，可按需对照。

## 1. Jensen 公式

对多项式，零点的模与边界增长之间有简单关系；Jensen 公式是这一关系对全纯函数的精确版本。

!!! abstract "定义 1.1（零点计数函数）"
    设 $f$ 在包含闭圆盘 $\overline{D_R}$ 的域上全纯，$f\not\equiv0$，$0<r<R$，其中 $D_r=\{z:|z|<r\}$。记 $n_f(r)$ 为 $f$ 在 $D_r$ 内的零点个数（计重数；由零点孤立性，个数有限）。则 $n_f(r)$ 关于 $r$ 单调不减。

!!! abstract "定理 1.1（Jensen 公式）"
    设 $f$ 在包含 $\overline{D_R}$ 的域上全纯，$f(0)\ne0$，$f$ 在圆周 $C_R=\{|z|=R\}$ 上无零点；$z_1,\dots,z_N$ 是 $f$ 在 $D_R$ 内的全部零点（计重数）。则

    $$\log|f(0)|=\sum_{k=1}^{N}\log\frac{|z_k|}{R}+\frac{1}{2\pi}\int_0^{2\pi}\log|f(R\mathrm e^{\mathrm i\theta})|\,d\theta.$$

??? note "证明"
    **要证**：上式成立。

    **已知**：$f$ 在 $\overline{D_R}$ 的邻域上全纯，$f(0)\ne0$，$C_R$ 上无零点；平均值公式；单连通圆盘上无零点全纯函数可取对数。

    **第一步**（化归为零因子与线性因子）：写 $f(z)=\prod_{k=1}^N(z-z_k)\,g(z)$，其中 $g$ 在 $\overline{D_R}$ 的邻域上全纯且无零点。$\log|f|$ 的积分与零点和都关于乘积可加，故只需对无零点的 $g$ 与线性因子 $z-w$（$|w|<R$）验证公式。

    **第二步**（无零点情形）：在略大的圆盘上取全纯 $h$ 使 $g=\mathrm e^h$。$u=\operatorname{Re}h$ 调和，由平均值公式得 $\log|g(0)|=\frac{1}{2\pi}\int_0^{2\pi}\log|g(R\mathrm e^{\mathrm i\theta})|\,d\theta$。

    **第三步**（线性因子）：设 $|w|<R$，$a=w/R$。由 $\log|R\mathrm e^{\mathrm i\theta}-w|=\log R+\log|\mathrm e^{\mathrm i\theta}-a|$，线性因子的 Jensen 公式等价于 $\int_0^{2\pi}\log|1-a\mathrm e^{\mathrm i\theta}|\,d\theta=0$。若 $a=0$ 显然；若 $a\ne0$，在单位圆盘上取 $1-az$ 的对数分支 $G$，则 $G(0)=0$ 且 $\log|1-a\mathrm e^{\mathrm i\theta}|=\operatorname{Re}G(\mathrm e^{\mathrm i\theta})$，再由平均值公式即得。

    **结论**：乘积可加性把上述两种情形合成为一般的 Jensen 公式。$\square$

!!! abstract "定理 1.2（Jensen 公式的积分形式）"
    在定理 1.1 的条件下，

    $$\int_0^R n_f(r)\frac{dr}{r}=\frac{1}{2\pi}\int_0^{2\pi}\log|f(R\mathrm e^{\mathrm i\theta})|\,d\theta-\log|f(0)|.$$

??? note "推导"
    **要证**：积分形式成立。

    **已知**：定理 1.1 及 $n_f$ 的定义。

    **第一步**：由定理 1.1，
    $$\frac{1}{2\pi}\int_0^{2\pi}\log|f(R\mathrm e^{\mathrm i\theta})|\,d\theta-\log|f(0)|=\sum_{k=1}^N\log\frac{R}{|z_k|}.$$

    **第二步**：$\log(R/|z_k|)=\int_{|z_k|}^R\frac{dr}{r}$；由 $f(0)\ne0$，$n_f(r)=0$ 于充分小的 $r$，交换有限求和与积分得 $\sum_k\int_{|z_k|}^R\frac{dr}{r}=\int_0^R n_f(r)\frac{dr}{r}$。

    **结论**：积分形式成立。$\square$

## 2. 有限阶整函数

为了用 Jensen 公式估计零点数，需要对 $|f|$ 在无穷远处的增长速度加一个确切的上界。

!!! abstract "定义 2.1（整函数的阶）"
    设 $f$ 为非零整函数。若存在 $\rho>0$ 与 $A,B>0$ 使 $|f(z)|\le A\mathrm e^{B|z|^\rho}$ 对一切 $z\in\mathbb C$ 成立，则称 $f$ 的**增长阶**不超过 $\rho$。称

    $$\rho_f=\inf\{\rho>0:\ |f(z)|\le A\mathrm e^{B|z|^\rho}\ \text{对某 }A,B>0\}$$

    为 $f$ 的**阶**；以下记 $\rho=\rho_f$。例如 $\mathrm e^{z^2}$ 的阶为 $2$，$\sin\pi z$ 的阶为 $1$。

!!! abstract "定理 2.1（阶与零点密度）"
    设非零整函数 $f$ 的阶为 $\rho$。则：

    (i) 存在 $C>0$ 使 $n_f(r)\le Cr^\rho$ 对一切充分大的 $r$ 成立；

    (ii) 若 $a_1,a_2,\dots$ 是 $f$ 的非零零点（计重数），则对任意 $s>\rho$ 有 $\sum_{k=1}^{\infty}|a_k|^{-s}<\infty$。

??? note "证明"
    **要证**：两条估计 (i)(ii)。

    **已知**：$|f(z)|\le A\mathrm e^{B|z|^\rho}$；定理 1.2；$n_f$ 单调不减。

    **第一步**（(i) 且 $f(0)\ne0$）：取 $R=2r$，由定理 1.2 得
    $$\int_r^{2r}n_f(x)\frac{dx}{x}\le\frac{1}{2\pi}\int_0^{2\pi}\log|f(2r\mathrm e^{\mathrm i\theta})|\,d\theta-\log|f(0)|\le Cr^\rho,$$
    末步把常数项并入 $C$。左边由 $n_f$ 单调不减有下界 $n_f(r)\log2$，故 $n_f(r)\le Cr^\rho$。若 $f(0)=0$，设原点零点阶为 $m$，用 $f/z^m$ 化到此情形，非零零点不变、$n_f$ 只差 $m$。

    **第二步**（(ii)）：$|a_k|<1$ 的零点只有有限个，故只需估计 $|a_k|\ge1$ 的部分。按二进环带分组：
    $$\sum_{|a_k|\ge1}|a_k|^{-s}\le\sum_{j=0}^{\infty}2^{-js}n_f(2^{j+1})\le C\sum_{j=0}^{\infty}2^{(\rho-s)j}<\infty,$$
    最后一步因 $s>\rho$。

    **结论**：(i)(ii) 成立。$\square$

## 3. 典型因子与乘积下界

无穷乘积 $\prod(1-z/a_n)$ 只有在 $\sum|a_n|^{-1}<\infty$ 时内闭一致收敛；对一般的有限阶整函数，需要在每个因子上添加指数因子来抵消前若干阶对数项。

!!! abstract "定义 3.1（典型因子）"
    沿用 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md) 的记号，对 $n\ge1$ 令

    $$E_n(w)=(1-w)\exp\left(\sum_{j=1}^{n-1}\frac{w^j}{j}\right),$$

    空和理解为 $0$（故 $E_1(w)=1-w$）。称 $E_n$ 为**典型因子**；指数部分的次数为 $n-1$。若非零整函数 $f$ 的阶为 $\rho$，$k=\lfloor\rho\rfloor$，则取 $E_{k+1}$ 作乘积因子。

!!! abstract "引理 3.1（典型因子的估计）"
    对每个 $n\ge1$，存在仅依赖 $n$ 的常数 $c_n>0$，使：当 $|w|\le1/2$ 时
    $$|1-E_n(w)|\le2\mathrm e|w|^n,\qquad |E_n(w)|\ge\mathrm e^{-2|w|^n};$$
    当 $|w|\ge1/2$ 时
    $$|E_n(w)|\ge|1-w|\mathrm e^{-c_n(1+|w|^{n-1})}.$$

??? note "证明"
    **要证**：上述三条估计。

    **已知**：$E_n(w)=(1-w)\exp(\sum_{j=1}^{n-1}w^j/j)$；$|w|<1$ 时 $\log(1-w)=-\sum_{j=1}^{\infty}w^j/j$；$|u|\le1$ 时 $|1-\mathrm e^u|\le\mathrm e|u|$。

    **第一步**（$|w|\le1/2$）：由 $\log E_n(w)=-\sum_{j=n}^{\infty}w^j/j$ 得
    $$|\log E_n(w)|\le|w|^n\sum_{j=0}^{\infty}2^{-j}=2|w|^n.$$
    于是 $|E_n(w)|\ge\mathrm e^{-2|w|^n}$；又 $|\log E_n(w)|\le1$，故 $|1-E_n(w)|=|1-\mathrm e^{\log E_n(w)}|\le\mathrm e|\log E_n(w)|\le2\mathrm e|w|^n$。

    **第二步**（$|w|\ge1/2$）：记 $H_{n-1}=\sum_{j=1}^{n-1}1/j$。若 $1/2\le|w|\le1$，则 $\sum_{j=1}^{n-1}|w|^j/j\le H_{n-1}$；若 $|w|\ge1$，则同式 $\le H_{n-1}|w|^{n-1}$。两情形合并得
    $$\sum_{j=1}^{n-1}\frac{|w|^j}{j}\le(1+H_{n-1})(1+|w|^{n-1}),$$
    取 $c_n=1+H_{n-1}$ 即得所断言的 $|E_n(w)|$ 下界。

    **结论**：三条估计成立。$\square$

!!! abstract "引理 3.2（乘积的下界）"
    设非零整函数 $f$ 的阶为 $\rho$，$k=\lfloor\rho\rfloor$，$a_1,a_2,\dots$ 是其全部非零零点（计重数），$P(z)=\prod_{n=1}^{\infty}E_{k+1}(z/a_n)$。对任意 $s$ 满足 $\rho<s<k+1$，存在 $c>0$ 使

    $$|P(z)|\ge\mathrm e^{-c|z|^s}$$

    对所有不在圆盘 $B(a_n,|a_n|^{-k-1})$（$n=1,2,\dots$）中的 $z$ 成立。

??? note "证明"
    **要证**：$|P(z)|\ge\mathrm e^{-c|z|^s}$ 在所述圆盘之外成立。

    **已知**：引理 3.1；定理 2.1(i)(ii)；$\rho<s<k+1$。

    **第一步**（收敛与拆分）：由 $\sum|a_n|^{-(k+1)}<\infty$，在 $|z|\le R$ 上当 $n$ 充分大时 $|z/a_n|\le1/2$，且由引理 3.1
    $$\left|1-E_{k+1}\!\left(\frac{z}{a_n}\right)\right|\le2\mathrm e\left(\frac{R}{|a_n|}\right)^{k+1},$$
    故 $P$ 内闭一致收敛。固定 $z$，令 $P_1=\prod_{|a_n|\le2|z|}E_{k+1}(z/a_n)$，$P_2=\prod_{|a_n|>2|z|}E_{k+1}(z/a_n)$。

    **第二步**（$P_2$ 的估计）：以下设 $|z|\ge1$；若 $|z|\le1$ 且避开坏圆盘，则 $P$ 在紧集上连续且无零点，其正下界可在最后直接并入常数 $c$。对 $P_2$ 的因子有 $|z/a_n|\le1/2$，由引理 3.1 得 $|E_{k+1}(z/a_n)|\ge\mathrm e^{-2|z/a_n|^{k+1}}$。又 $|z/a_n|\le1/2$ 与 $s<k+1$ 给出 $|z|^{k+1}|a_n|^{-(k+1)}\le2^{-(k+1-s)}|z|^s|a_n|^{-s}$，用 $\sum|a_n|^{-s}<\infty$ 得 $|P_2|\ge\mathrm e^{-c|z|^s}$。

    **第三步**（$P_1$ 的指数部分）：对 $P_1$ 的因子有 $|z/a_n|\ge1/2$，引理 3.1 给出 $|E_{k+1}(z/a_n)|\ge|1-z/a_n|\mathrm e^{-c_{k+1}(1+|z/a_n|^k)}$。而
    $$\sum_{|a_n|\le2|z|}\bigl(1+|z/a_n|^k\bigr)\le n_f(2|z|)+|z|^k\sum_{|a_n|\le2|z|}|a_n|^{-k}\le C|z|^s,$$
    第一项由定理 2.1(i) 与 $s>\rho$ 控制；第二项由 $|a_n|\le2|z|$ 得 $|z|^k|a_n|^{-k}=|z|^s|a_n|^{-s}(|a_n|/|z|)^{s-k}\le2^{s-k}|z|^s|a_n|^{-s}$，再用 $\sum|a_n|^{-s}<\infty$ 控制。故指数部分之积不小于 $\mathrm e^{-c|z|^s}$。

    **第四步**（$P_1$ 的零点因子）：在坏圆盘之外，
    $$|1-z/a_n|=\frac{|a_n-z|}{|a_n|}\ge|a_n|^{-k-2},$$
    故 $\prod_{|a_n|\le2|z|}|1-z/a_n|\ge\prod_{|a_n|\le2|z|}|a_n|^{-k-2}$。取对数并用 $|a_n|\le2|z|$，
    $$(k+2)\sum_{|a_n|\le2|z|}\log|a_n|\le(k+2)n_f(2|z|)\log(2|z|)\le C|z|^s,$$
    末步因 $s>\rho$ 且 $\log$ 可并入任意正的幂增量。

    **结论**：合并 $P_1$、$P_2$ 的下界即得引理。$\square$

## 4. Hadamard 分解定理

Weierstrass 乘积中的因子次数随零点变化，指数部分也只是整函数。对有限阶整函数，因子次数可以取成一致，指数部分必为低次多项式。

!!! abstract "引理 4.1（边界实部估计推出多项式）"
    设 $g$ 为整函数，$u=\operatorname{Re}g$。若存在 $r_m\to\infty$ 使 $u(z)\le C|z|^s$ 对所有 $|z|=r_m$ 成立（$C>0$，$s\ge0$），则 $g$ 是次数不超过 $\lfloor s\rfloor$ 的多项式。

??? note "证明"
    **要证**：$g$ 是次数不超过 $\lfloor s\rfloor$ 的多项式。

    **已知**：$g$ 为整函数，$u(z)\le C|z|^s$ 于 $|z|=r_m$，$r_m\to\infty$；Schwarz 引理。

    **第一步**（Borel–Carathéodory 估计）：设 $F$ 在 $|z|\le R$ 上全纯，$F(0)=0$，且 $\operatorname{Re}F\le A$。因 $w\mapsto w/(2A-w)$ 把半平面 $\operatorname{Re}w\le A$ 映入单位圆盘，对 $F/(2A-F)$ 用 Schwarz 引理得
    $$|F(z)|\le\frac{2A|z|}{R-|z|}\qquad(|z|<R).$$

    **第二步**（应用估计）：取 $F=g-g(0)$，$R=r_m$，$A=2(C+|\operatorname{Re}g(0)|)r_m^s$。由 $u$ 调和及最大值原理，$\operatorname{Re}F\le A$ 在整个闭圆盘上成立。于是由第一步在 $|z|=r_m/2$ 上 $|g(z)-g(0)|\le2A=4(C+|\operatorname{Re}g(0)|)r_m^s$。由 Cauchy 系数估计，对 $n\ge1$ 有 $|a_n|(r_m/2)^n\le C'r_m^s$，即 $|a_n|\le C''r_m^{s-n}$。

    **第三步**（取极限）：若 $n>s$，则 $r_m^{s-n}\to0$，故 $a_n=0$。因此 $g$ 至多为 $\lfloor s\rfloor$ 次多项式。

    **结论**：$g$ 是次数不超过 $\lfloor s\rfloor$ 的多项式。$\square$

!!! abstract "定理 4.1（Hadamard 分解定理）"
    设整函数 $f\not\equiv0$ 的阶为 $\rho$，$k=\lfloor\rho\rfloor$；$m$ 是 $f$ 在 $0$ 处的零点阶，$a_1,a_2,\dots$ 是全部非零零点（计重数）。则存在次数不超过 $k$ 的多项式 $P$，使

    $$f(z)=\mathrm e^{P(z)}z^m\prod_{n=1}^{\infty}E_{k+1}\!\left(\frac{z}{a_n}\right)$$

    （乘积为空时理解为 $1$）。

??? note "证明"
    **要证**：$f$ 可写成上述乘积与 $\mathrm e^P$ 之积，且 $\deg P\le k$。

    **已知**：定理 2.1；引理 3.1；引理 3.2；引理 4.1；$f$ 的阶为 $\rho$，$k=\lfloor\rho\rfloor$。

    **第一步**（构造与 $f$ 同零点的乘积）：由定理 2.1(ii)（取 $s=k+1>\rho$）有 $\sum|a_n|^{-(k+1)}<\infty$。在任意 $|z|\le R$ 上，当 $n$ 充分大时 $|z/a_n|\le1/2$，由引理 3.1 得
    $$\left|1-E_{k+1}\!\left(\frac{z}{a_n}\right)\right|\le2\mathrm e\left(\frac{R}{|a_n|}\right)^{k+1},$$
    故 $E(z):=z^m\prod_nE_{k+1}(z/a_n)$ 内闭一致收敛且与 $f$ 有相同的零点（计重数）。

    **第二步**（取对数并估计实部）：$f/E$ 是全纯无零点函数，故 $f/E=\mathrm e^g$，$g$ 为整函数。取 $s$ 满足 $\rho<s<k+1$。由 $\sum|a_n|^{-(k+1)}<\infty$ 及 $|a_n|\to\infty$，可选 $r_m\to\infty$ 使圆周 $|z|=r_m$ 不交任何坏圆盘 $B(a_n,|a_n|^{-k-1})$：先取 $N$ 足够大，使 $\sum_{n>N}|a_n|^{-k-1}<1/10$ 且 $|a_n|^{-k-1}<|a_n|$，则 $n>N$ 的坏圆盘径向投影总长小于 $1$；再取 $L\to\infty$ 使 $[L,L+1]$ 避开有限个 $n\le N$ 的投影，在其中选出 $r_m$ 即可。于是引理 3.2 给出 $\left|\prod_nE_{k+1}(z/a_n)\right|\ge\mathrm e^{-c|z|^s}$，故 $|E(z)|\ge r_m^m\mathrm e^{-c r_m^s}$；由阶的定义，$|f(z)|\le A\mathrm e^{B|z|^s}$，从而
    $$\operatorname{Re}g(z)=\log|f(z)|-\log|E(z)|\le Cr_m^s.$$

    **第三步**（定出指数部分）：由引理 4.1，$g$ 是次数不超过 $\lfloor s\rfloor$ 的多项式。因 $s$ 可取在 $(\rho,k+1)$ 内，$\lfloor s\rfloor=k$，记此多项式为 $P$。

    **结论**：$f=\mathrm e^Pz^m\prod_nE_{k+1}(z/a_n)$，$\deg P\le k$。$\square$

## 例题

!!! example "例 5.1"
    用 Hadamard 分解定理导出 $\sin\pi z=\pi z\prod_{n=1}^{\infty}\left(1-\frac{z^2}{n^2}\right)$。

??? note "解答"
    $|\sin\pi z|\le\mathrm e^{\pi|z|}$，故阶不超过 $1$；又 $\sin(\pi\mathrm i y)=\mathrm i\sinh(\pi y)$ 沿虚轴指数增长，故阶恰为 $1$。零点为全体整数（均为单零点），$k=\lfloor1\rfloor=1$。Hadamard 分解给出
    $$\sin\pi z=\mathrm e^{P(z)}z\prod_{n=1}^{\infty}E_2\!\left(\frac{z}{n}\right)E_2\!\left(-\frac{z}{n}\right),\qquad \deg P\le1.$$
    由 $E_2(w)=(1-w)\mathrm e^w$，有 $E_2(z/n)E_2(-z/n)=1-z^2/n^2$。两边除以 $z$，均为偶函数，故 $\mathrm e^{P(z)}$ 为偶函数；$\deg P\le1$ 迫使 $P$ 为常数。令 $z\to0$，比较极限 $\pi$ 得 $\mathrm e^P\equiv\pi$。

!!! example "例 5.2"
    求整函数 $\cos\sqrt z:=\sum_{n=0}^{\infty}(-1)^nz^n/(2n)!$ 的阶与 Hadamard 分解。

??? note "解答"
    由级数定义，$\cos\sqrt z$ 是整函数，且 $\cos\sqrt z=\cos w$（$w^2=z$），与平方根选取无关。由 $|\cos w|\le\mathrm e^{|w|}$ 得 $|\cos\sqrt z|\le\mathrm e^{|z|^{1/2}}$，故阶不超过 $1/2$；沿负实轴 $z=-r$（$r>0$）取 $w=\mathrm i\sqrt r$，则 $\cos\sqrt{-r}=\cosh\sqrt r$ 指数增长，故阶恰为 $1/2$，$k=\lfloor1/2\rfloor=0$。零点为
    $$z_n=\left(n+\frac12\right)^2\pi^2,\qquad n=0,1,2,\dots,$$
    均为单零点，$f(0)=1\ne0$，故 $m=0$。Hadamard 分解中 $E_{k+1}=E_1(w)=1-w$，且 $P$ 为次数不超过 $0$ 的多项式，于是
    $$\cos\sqrt z=\mathrm e^{P}\prod_{n=0}^{\infty}\left(1-\frac{z}{z_n}\right).$$
    令 $z=0$，左边为 $1$、右边为 $\mathrm e^{P}$，故 $\mathrm e^{P}\equiv1$，取 $P=0$ 即得。

## 习题

1. 对 $f(z)=z-w$（$|w|<R$）写出 Jensen 公式，并证明 $\int_0^{2\pi}\log|R\mathrm e^{\mathrm i\theta}-w|\,d\theta=2\pi\log R$。
2. 证明 $\prod_{n=1}^{\infty}(1-z/n^2)$ 定义整函数，零点为 $n^2$，并求其阶。

??? note "习题答案"
    **1.** 当 $w\ne0$ 时，$f$ 在 $D_R$ 内只有一个零点 $w$，且 $f(0)=-w$。定理 1.1 给出
    $$\log|w|=\log\frac{|w|}{R}+\frac{1}{2\pi}\int_0^{2\pi}\log|R\mathrm e^{\mathrm i\theta}-w|\,d\theta,$$
    整理即得 $\int_0^{2\pi}\log|R\mathrm e^{\mathrm i\theta}-w|\,d\theta=2\pi\log R$。$w=0$ 时被积函数恒为 $\log R$，结论同样成立。

    **2.** 由 $\sum n^{-2}<\infty$，无穷乘积在 $\mathbb C$ 上内闭一致收敛，故为整函数；每个因子在 $z=n^2$ 处有单零点，且零点无聚点，故零点恰为 $n^2$。由例 5.1，
    $$\frac{\sin(\pi\sqrt z)}{\pi\sqrt z}=\prod_{n=1}^{\infty}\left(1-\frac{z}{n^2}\right),$$
    左式是由 $\sin$ 的幂级数得到的关于 $z$ 的整函数，且 $|\sin(\pi\sqrt z)|\le\mathrm e^{\pi|z|^{1/2}}$，故乘积的阶不超过 $1/2$。另一方面零点 $n^2$ 给出 $n_f(r)\ge\sqrt r/2$ 对充分大的 $r$ 成立；若其阶 $\rho<1/2$，定理 2.1(i) 给出 $n_f(r)\le Cr^\rho$，令 $r\to\infty$ 矛盾。故阶为 $1/2$。

## 相关页面

- 先修：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 后续：[全纯开拓与整函数构造](continuation.md)、[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)
- 对照：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[Picard 定理与微分几何方法](picard-theorems.md)
- 返回：[复变函数](index.md)

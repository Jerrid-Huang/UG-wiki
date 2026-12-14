# 度量空间与完备化

距离把「靠近」变成一个数，收敛、Cauchy、连续、紧性随即可以用同一套语言讨论。本页的主线是补漏：完备性不是集合的性质而是距离的性质，用 Cauchy 列的等价类可以把任何度量空间补成完备空间；再把有界加强为完全有界，得到列紧性的 Hausdorff 判据；最后在连续函数空间 $C(M)$ 上把判据翻译成一致有界与等度连续，即 Arzelà–Ascoli 定理。

!!! tip "前置与后续"
    前置：[度量空间上的连续函数](../analysis/metric-spaces.md) 的度量、开球与紧性入门，[实数、绝对值与上确界](../real-analysis/lebl-reals-sequences-supremum.md) 的 $\varepsilon$-$N$ 语言。后续：完备性与列紧性在 [Hilbert 空间](hilbert.md) 与 [Banach 空间三大定理](banach-theorems.md) 中反复使用，$L^1$、$L^2$ 的完备性见 [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，数值上的逼近与迭代见 [函数逼近与最小二乘拟合](../numerical-analysis/approximation.md) 与 [非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 距离、收敛与基本列

距离公理只有三条，却足以支撑本页的全部估计：前两条让 $d(x,y)$ 可以读作差距，第三条让差距沿路径累加。在 $C[a,b]$ 上取一致距离

$$d(f,g)=\max_{t\in[a,b]}|f(t)-g(t)|,$$

则 $d(f_n,f)\to0$ 就是 $f_n$ 一致收敛到 $f$。

!!! abstract "定义 1.1（度量空间）"
    设 $X$ 是非空集。若 $d:X\times X\to\mathbb{R}$ 满足 $d(x,y)\ge0$、$d(x,y)=0$ 当且仅当 $x=y$、$d(x,y)=d(y,x)$，以及三角不等式

    $$d(x,z)\le d(x,y)+d(y,z)\qquad(x,y,z\in X),$$

    则称 $d$ 为 $X$ 上的**距离**，$(X,d)$ 为**度量空间**。完备性、紧性这些性质都是相对于 $d$ 说的。

!!! abstract "定义 1.2（收敛、闭集、基本列与完备）"
    设 $(X,d)$ 是度量空间。(i) 点列 $\{x_n\}$ **收敛**到 $x_0$，是指 $d(x_n,x_0)\to0$，记作 $x_n\to x_0$；(ii) 子集 $E\subset X$ 是**闭集**，是指 $E$ 中任何收敛点列的极限仍属于 $E$；(iii) $\{x_n\}$ 是**基本列**，是指对每个 $\varepsilon>0$ 存在 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon$；(iv) 若 $X$ 中每个基本列都收敛于 $X$ 中的点，称 $(X,d)$ **完备**。

完备性是集合连同距离的性质。同一个 $C[a,b]$，若改配

$$d_1(f,g)=\int_a^b|f(t)-g(t)|\,dt,$$

就不再完备：一列连续函数可以在 $d_1$ 下逼近阶跃函数，而阶跃函数不在 $C[a,b]$ 中。完备化就是把这些漏掉的极限补进来。

!!! abstract "定理 1.1（$C[a,b]$ 完备）"
    连续函数空间 $C[a,b]$ 在一致距离下完备。

??? note "证明"
    **要证**：$C[a,b]$ 中任一基本列在一致距离下收敛于 $C[a,b]$ 中的函数。

    **已知**：$\mathbb{R}$ 完备；$|f(t)-g(t)|\le d(f,g)$ 对一切 $t\in[a,b]$ 成立。

    **第一步（逐点造极限）**：设 $\{f_n\}$ 是基本列。固定 $t$，由 $|f_m(t)-f_n(t)|\le d(f_m,f_n)$ 知 $\{f_n(t)\}$ 是实基本列，故收敛；定义 $f(t)=\lim_n f_n(t)$。

    **第二步（一致收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $d(f_m,f_n)<\varepsilon/2$。固定 $m\ge N$ 与 $t$，令 $n\to\infty$ 得 $|f_m(t)-f(t)|\le\varepsilon/2$，对 $t$ 取上确界得 $d(f_m,f)\le\varepsilon/2<\varepsilon$。

    **第三步（极限连续）**：给定 $\varepsilon>0$，取 $m$ 使 $d(f_m,f)<\varepsilon/3$；由 $f_m$ 在 $t$ 连续取 $\delta>0$，使 $|s-t|<\delta$ 时 $|f_m(s)-f_m(t)|<\varepsilon/3$。于是 $|f(s)-f(t)|<\varepsilon$。

    **结论**：$f\in C[a,b]$ 且 $d(f_n,f)\to0$，故 $C[a,b]$ 完备。$\square$

## 2. 压缩映射原理

求 $\varphi(x)=0$ 的根等价于求 $T(x)=x-\varphi(x)$ 的不动点。若 $T$ 把每段距离按同一比例 $a<1$ 缩短，迭代就像等比数列一样收敛；完备性保证极限不跑出空间。

!!! abstract "定义 2.1（压缩映射）"
    设 $(X,d)$ 是度量空间。若存在常数 $0<a<1$，使

    $$d(Tx,Ty)\le a\,d(x,y)\qquad(x,y\in X),$$

    则称 $T:X\to X$ 为**压缩映射**，$a$ 称为压缩常数。

!!! abstract "定理 2.1（Banach 不动点定理）"
    设 $(X,d)$ 完备，$T:X\to X$ 是压缩映射，则 $T$ 在 $X$ 中存在唯一不动点 $x^*$；对任意 $x_0\in X$，迭代 $x_{n+1}=Tx_n$ 收敛到 $x^*$，且 $d(x_n,x^*)\le\frac{a^n}{1-a}d(x_1,x_0)$。

??? note "证明"
    **要证**：迭代序列有极限、极限是不动点、不动点唯一。

    **已知**：$d(Tx,Ty)\le a d(x,y)$，$0<a<1$；$X$ 完备；$\sum_{k=0}^{\infty}a^k=\frac1{1-a}$。

    **第一步（相邻项按几何级数缩小）**：对 $n\ge1$，

    $$d(x_{n+1},x_n)=d(Tx_n,Tx_{n-1})\le a\,d(x_n,x_{n-1})\le\cdots\le a^n d(x_1,x_0).$$

    **第二步（基本列）**：对 $p\ge1$，

    $$d(x_{n+p},x_n)\le\sum_{i=1}^{p}d(x_{n+i},x_{n+i-1})\le\frac{a^n}{1-a}d(x_1,x_0)\to0,$$

    故 $\{x_n\}$ 是基本列；由完备性，$x_n\to x^*\in X$。

    **第三步（极限是不动点）**：由 $d(Tx,Ty)\le a d(x,y)$ 知 $T$ 连续，故 $Tx^*=T(\lim_n x_n)=\lim_n Tx_n=\lim_n x_{n+1}=x^*$。

    **第四步（唯一）**：若 $Tx^*=x^*$、$Ty^*=y^*$，则 $d(x^*,y^*)=d(Tx^*,Ty^*)\le a\,d(x^*,y^*)$，故 $d(x^*,y^*)=0$。

    **结论**：$x^*$ 存在且唯一；在第二步中令 $p\to\infty$ 即得误差估计。$\square$

误差估计说明收敛速度由 $a$ 控制，$a$ 越接近 $1$ 迭代越慢。定理中的完备性不能省：在 $[0,1]\setminus\{x_0\}$ 上，$T$ 仍可能是压缩的，却因挖掉了唯一不动点而没有极限。常微分方程初值问题与隐函数定理都归约为在某个闭球上验证压缩性（见例 1.1）。

## 3. 完备化：把 Cauchy 列当作点

实数由有理数的 Cauchy 列补出来：两个列若差趋于零就看作同一个数。这个构造对任何度量空间都有效，得到的空间叫完备化，它把「基本列必有极限」从假设变成构造。

!!! abstract "定义 3.1（等距同构）"
    设 $(X,d)$、$(Y,\rho)$ 是度量空间。若存在满射 $\varphi:X\to Y$，使 $\rho(\varphi x,\varphi y)=d(x,y)$ 对一切 $x,y\in X$ 成立，则称 $X$ 与 $Y$ **等距同构**，$\varphi$ 为等距同构映射。

!!! abstract "定义 3.2（稠密子集）"
    设 $E\subset X$。若对每个 $x\in X$ 与 $\varepsilon>0$ 存在 $z\in E$ 使 $d(x,z)<\varepsilon$，称 $E$ 在 $X$ 中**稠密**。例如 $[a,b]$ 上的多项式全体 $P[a,b]$ 在 $C[a,b]$ 中稠密。

!!! abstract "定义 3.3（完备化）"
    包含 $(X,d)$ 为其子空间的最小完备度量空间称为 $(X,d)$ 的**完备化空间**；「最小」指任何以 $(X,d)$ 为子空间的完备空间都包含它。

!!! abstract "定理 3.1（完备化存在且唯一）"
    每个度量空间 $(X,d)$ 都有完备化空间；两个完备化空间等距同构，且 $(X,d)$ 在其中稠密。

??? note "证明"
    **要证**：用 Cauchy 列的等价类构造完备空间 $\tilde X$，再把 $X$ 稠密地嵌入；并证明唯一性。

    **已知**：若 $\{x_n\}$、$\{y_n\}$ 是基本列，则 $d(x_n,y_n)$ 有极限，且极限只依赖两个等价类；三角不等式。

    **第一步（造点与距离）**：称两基本列等价，若 $d(x_n,y_n)\to0$；把等价类记为 $\xi,\eta$，令

    $$\tilde d(\xi,\eta)=\lim_{n\to\infty}d(x_n,y_n).$$

    极限存在，因为 $|d(x_n,y_n)-d(x_m,y_m)|\le d(x_n,x_m)+d(y_n,y_m)$。由三角不等式取极限知 $\tilde d$ 满足三条距离公理。

    **第二步（嵌入与稠密）**：把 $x\in X$ 对应到常数列 $(x,x,\dots)$ 的等价类 $\hat x$，则 $\tilde d(\hat x,\hat y)=d(x,y)$。任取 $\xi=[\{x_n\}]$，有 $\tilde d(\hat x_n,\xi)\le\sup_{m\ge n}d(x_n,x_m)\to0$，故 $\hat X$ 在 $\tilde X$ 中稠密。

    **第三步（完备）**：设 $\{\xi_n\}$ 是 $\tilde X$ 的基本列，取 $\hat x_n\in\hat X$ 使 $\tilde d(\xi_n,\hat x_n)<1/n$，则 $\{\hat x_n\}$ 也是基本列，即 $\{x_n\}$ 是 $X$ 的基本列；令 $\xi=[\{x_n\}]$，则 $\tilde d(\xi_n,\xi)\to0$。

    **第四步（唯一）**：若完备空间 $(Y,\rho)$ 也以 $(X,d)$ 为稠密子空间，对 $y\in Y$ 取 $x_n\in X$ 使 $\rho(x_n,y)\to0$；$\{x_n\}$ 是基本列，对应 $\xi\in\tilde X$。映射 $y\mapsto\xi$ 保距且满，故 $Y$ 与 $\tilde X$ 等距同构。

    **结论**：完备化存在，且在同构意义下唯一。$\square$

两个标准例子：$P[a,b]$ 按一致距离的完备化是 $C[a,b]$；$C[a,b]$ 按 $d_1$ 的完备化是 $L^1[a,b]$。同一个集合换距离会补进不同的点，这正是「完备化属于距离对」的含义。

## 4. 列紧性与完全有界

在 $\mathbb{R}^n$ 中，有界无穷集必有收敛子列；在 $C[0,1]$ 中不然。点列 $x_n(t)=1-nt$（$0\le t\le1/n$）、$x_n(t)=0$（$t>1/n$）全在单位球内，极限却是阶跃函数，故没有收敛子列。有界不够，需要「能被有限个任意小的球盖住」。

!!! abstract "定义 4.1（列紧与自列紧）"
    设 $A\subset X$。若 $A$ 中任意点列都有在 $X$ 中收敛的子列，称 $A$ **列紧**；若子列的极限还属于 $A$，称 $A$ **自列紧**。

!!! abstract "命题 4.1（列紧空间完备）"
    列紧空间必完备。

??? note "证明"
    **要证**：列紧空间中任一基本列收敛。

    **已知**：列紧性；基本列若有收敛子列，则整个序列收敛到同一极限。

    **第一步**：设 $\{x_n\}$ 是基本列。若它只有有限个不同项，则从某项起为常数列，已收敛。

    **第二步**：否则它是无穷点列，由列紧性有子列 $x_{n_k}\to x_0$。

    **第三步**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon/2$；取 $k$ 使 $n_k\ge N$ 且 $d(x_{n_k},x_0)<\varepsilon/2$，则 $n\ge N$ 时 $d(x_n,x_0)<\varepsilon$。

    **结论**：$x_n\to x_0$，故空间完备。$\square$

!!! abstract "定义 4.2（$\varepsilon$-网与完全有界）"
    设 $M\subset X$，$\varepsilon>0$。若对每个 $x\in M$ 存在 $y\in N$ 使 $d(x,y)<\varepsilon$，称 $N$ 是 $M$ 的 $\varepsilon$-网；若 $N$ 还是有穷集，称为有穷 $\varepsilon$-网。若对每个 $\varepsilon>0$，$M$ 都有有穷 $\varepsilon$-网，称 $M$ **完全有界**。

!!! abstract "定理 4.1（Hausdorff 列紧判据）"
    设 $(X,d)$ 完备，$M\subset X$。则 $M$ 列紧当且仅当 $M$ 完全有界。

??? note "证明"
    **要证**：在完备空间中，列紧与完全有界互相蕴含。

    **已知**：列紧性、完备性与三角不等式。

    **第一步（列紧推出完全有界）**：若某个 $\varepsilon_0>0$ 没有有穷 $\varepsilon_0$-网，归纳取 $x_{k+1}\in M\setminus\bigcup_{i=1}^{k}B(x_i,\varepsilon_0)$。则 $d(x_i,x_j)\ge\varepsilon_0$（$i\ne j$），此点列无收敛子列，矛盾。

    **第二步（完全有界推出列紧）**：取 $M$ 的有穷 $1/k$-网。对 $\{x_n\}$ 用对角线法：第 $k$ 次从已选子列中再取子列，使它落在某个半径 $1/k$ 的球内，最后取对角线子列 $\{z_n\}$。

    **第三步（对角线列是基本列）**：给定 $\varepsilon>0$，取 $k>2/\varepsilon$。当 $m,n\ge k$ 时，$z_m$ 与 $z_n$ 同属于第 $k$ 次选出的子列，该子列落在半径 $1/k$ 的球内，故 $d(z_m,z_n)<2/k<\varepsilon$。

    **结论**：由完备性，$\{z_n\}$ 收敛，故 $M$ 列紧。$\square$

度量空间中「紧」（每个开覆盖有有限子覆盖）与「自列紧」等价；完全有界又推出可分（取 $1/n$-网之并即可数稠密）。这三条把 $\mathbb{R}^n$ 中的「有界闭」拆成了可分别验证的部件。

## 5. Arzelà–Ascoli 定理

$C(M)$ 中的列紧性不能只靠一致有界：函数族还不能抖得太快。把每个函数的连续性对整族统一起来，就是等度连续。

!!! abstract "定义 5.1（一致有界与等度连续）"
    设 $M$ 是紧度量空间，$F\subset C(M)$。若存在 $M_1>0$ 使 $|\varphi(x)|\le M_1$（$x\in M$，$\varphi\in F$），称 $F$ **一致有界**；若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $d(x_1,x_2)<\delta$ 时 $|\varphi(x_1)-\varphi(x_2)|<\varepsilon$ 对一切 $\varphi\in F$ 成立，称 $F$ **等度连续**。

!!! abstract "定理 5.1（Arzelà–Ascoli）"
    设 $M$ 是紧度量空间，$F\subset C(M)$。则 $F$ 列紧当且仅当 $F$ 一致有界且等度连续。

??? note "证明"
    **要证**：在 $C(M)$ 的一致距离下，列紧与「一致有界加等度连续」等价。

    **已知**：$C(M)$ 完备；定理 4.1（列紧等价于完全有界）。

    **第一步（必要性：一致有界）**：完全有界集有界，故 $F$ 一致有界。

    **第二步（必要性：等度连续）**：给定 $\varepsilon>0$，取 $F$ 的有穷 $\varepsilon/3$-网 $\varphi_1,\dots,\varphi_n$。每个 $\varphi_i$ 连续，取 $\delta>0$ 使 $d(x_1,x_2)<\delta$ 时 $|\varphi_i(x_1)-\varphi_i(x_2)|<\varepsilon/3$。对 $\varphi\in F$ 取 $\varphi_i$ 使 $\|\varphi-\varphi_i\|<\varepsilon/3$，则

    $$|\varphi(x_1)-\varphi(x_2)|\le 2\|\varphi-\varphi_i\|+|\varphi_i(x_1)-\varphi_i(x_2)|<\varepsilon.$$

    **第三步（充分性：造有穷网）**：设 $F$ 一致有界、等度连续。给定 $\varepsilon>0$，取 $\delta>0$ 使 $d(x,x')<\delta$ 时 $|\varphi(x)-\varphi(x')|<\varepsilon/3$ 对一切 $\varphi\in F$ 成立；取 $M$ 的有穷 $\delta$-网 $\{x_1,\dots,x_m\}$。令 $T\varphi=(\varphi(x_1),\dots,\varphi(x_m))\in\mathbb{R}^m$。由一致有界，$T(F)$ 有界，故有有穷 $\varepsilon/3$-网 $\{T\varphi_1,\dots,T\varphi_k\}$。

    **第四步（$\varepsilon$-网）**：任取 $\varphi\in F$，取 $\varphi_j$ 使 $\|T\varphi-T\varphi_j\|<\varepsilon/3$。对任意 $x\in M$ 取 $x_i$ 使 $d(x,x_i)<\delta$，则

    $$|\varphi(x)-\varphi_j(x)|\le|\varphi(x)-\varphi(x_i)|+|\varphi(x_i)-\varphi_j(x_i)|+|\varphi_j(x_i)-\varphi_j(x)|<\varepsilon.$$

    故 $\{\varphi_1,\dots,\varphi_k\}$ 是 $F$ 的 $\varepsilon$-网。

    **结论**：$F$ 完全有界；由 $C(M)$ 完备与定理 4.1 得 $F$ 列紧。$\square$

一个常用推论：$\bar\Omega$ 上有界且梯度有界的 $C^1$ 函数族在 $C(\bar\Omega)$ 中列紧（例 1.2）；积分把有界函数族变成等度连续族，故 $\{F(x)=\int_a^x f(t)\,dt:\|f\|\le1\}$ 也列紧。

## 例题

!!! example "例 1.1（积分方程：压缩映射原理）"
    设 $F(t,x)$ 在 $[-h,h]\times[\xi-\delta,\xi+\delta]$ 上连续，对 $x$ 满足 Lipschitz 条件 $|F(t,x_1)-F(t,x_2)|\le L|x_1-x_2|$，且 $M=\max|F|$。求证：当 $h<\min\{\delta/M,1/L\}$ 时，初值问题 $\dot x=F(t,x)$、$x(0)=\xi$ 在 $[-h,h]$ 上有唯一解。

??? note "解答"
    把问题写成积分方程

    $$x(t)=\xi+\int_0^t F(\tau,x(\tau))\,d\tau=(Tx)(t).$$

    在闭球 $B(\xi,\delta)=\{x\in C[-h,h]:\|x-\xi\|\le\delta\}$ 上考察 $T$；它是完备空间 $C[-h,h]$ 的闭子集，故完备。对 $x,y\in B(\xi,\delta)$，

    $$\|Tx-Ty\|\le\max_{|t|\le h}\int_0^{|t|}|F(\tau,x(\tau))-F(\tau,y(\tau))|\,d\tau\le Lh\,\|x-y\|,$$

    且 $\|Tx-\xi\|\le Mh\le\delta$，故 $T$ 是 $B(\xi,\delta)$ 到自身的压缩映射，压缩常数 $Lh<1$。由定理 2.1，$T$ 有唯一不动点，它就是唯一解。$\square$

!!! example "例 1.2（有界 $C^1$ 族在 $C(\bar\Omega)$ 中列紧）"
    设有界开凸集 $\Omega\subset\mathbb{R}^n$，$M_1,M_2>0$，$F=\{\varphi\in C^1(\bar\Omega):|\varphi(x)|\le M_1,\ |\nabla\varphi(x)|\le M_2\}$。求证：$F$ 在 $C(\bar\Omega)$ 中列紧。

??? note "解答"
    $F$ 显然一致有界。对 $x_1,x_2\in\bar\Omega$，由中值定理存在 $\theta\in(0,1)$，使

    $$\varphi(x_1)-\varphi(x_2)=\nabla\varphi(\theta x_1+(1-\theta)x_2)\cdot(x_1-x_2),$$

    故 $|\varphi(x_1)-\varphi(x_2)|\le M_2|x_1-x_2|$，取 $\delta=\varepsilon/M_2$ 即得等度连续。由定理 5.1，$F$ 列紧。$\square$

## 习题

1. 证明：完备空间的闭子集是完备子空间；度量空间中的完备子空间必是闭集。
2. 证明完全有界的集合有界；并说明 $\ell^2$ 中的标准基 $e_k=(0,\dots,0,1,0,\dots)$（第 $k$ 位为 $1$）有界但不完全有界。
3. 设 $F$ 是只有有限项非零的实数列全体，$d(x,y)=\sup_k|x_k-y_k|$。证明 $(F,d)$ 不完备，并指出它的完备化空间。

??? note "习题答案"
    **1.** 设 $E\subset X$ 闭，$\{x_n\}\subset E$ 是 $E$ 中的基本列。它也是 $X$ 中的基本列，由 $X$ 完备收敛到 $x\in X$；由 $E$ 闭得 $x\in E$，故 $E$ 完备。反之，若 $E$ 完备，$\{x_n\}\subset E$ 且 $x_n\to x\in X$，则 $\{x_n\}$ 是 $E$ 中的基本列，在 $E$ 中收敛到某 $y\in E$；极限唯一，故 $x=y\in E$，$E$ 闭。

    **2.** 若 $N$ 是 $M$ 的有穷 $1$-网，则 $M\subset\bigcup_{y\in N}B(y,1)$，故 $M$ 有界。对 $\ell^2$ 的标准基，$d(e_k,e_j)=\sqrt2$（$k\ne j$）。若 $N$ 是 $\varepsilon$-网且 $\varepsilon<\sqrt2/2$，则每个球 $B(y,\varepsilon)$ 至多含一个 $e_k$，而有穷个球只能盖住有穷个 $e_k$，矛盾；故 $\{e_k\}$ 有界但不完全有界。

    **3.** 令 $x_n=(1,1/2,\dots,1/n,0,\dots)$。当 $m>n$ 时 $d(x_m,x_n)=1/(n+1)\to0$，故 $\{x_n\}$ 是基本列。若 $x_n\to x\in F$，则逐坐标 $x_k=1/k$，而 $(1/k)$ 不是有限支撑数列，矛盾，故 $F$ 不完备。完备化是 $c_0=\{x:\lim_k x_k=0\}$（配一致距离）：有限支撑列在 $c_0$ 中稠密，且 $c_0$ 完备。

## 相关页面

- 先修：[度量空间上的连续函数](../analysis/metric-spaces.md)——度量、开球、紧性与压缩映射的入门版本。
- 先修：[数列极限与完备性](../real-analysis/lebl-reals-sequences-limits.md)——$\mathbb{R}$ 的 Cauchy 判据是本页完备化构造的原型。
- 延伸：[Hilbert 空间](hilbert.md)——完备内积空间是完备化最常用的产物，正交投影依赖闭凸集的完备性。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——纲推理与开映射定理都在完备度量空间上做。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^2$ 是 $C$ 类空间按平方平均距离完备化的结果。
- 延伸：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)——压缩映射与 Newton 迭代的数值实现。
- 上级：[数学](../index.md)。

# 度量空间与完备化

在 $\mathbb{R}^n$ 中，有界闭集是紧集，收敛可以逐坐标检验；到了无穷维，坐标不再可用，完备性与紧性只能在距离中重新表述。本页先建立度量空间上的收敛、基本列（Cauchy 列）与完备性，用基本列的等价类构造完备化，再把有界加强为完全有界，证明列紧性的 Hausdorff 判据，最后在紧度量空间上的连续函数空间把判据翻译成一致有界与等度连续，即 Arzelà–Ascoli 定理。

!!! tip "前置与后续"
    前置：[度量空间上的连续函数](../analysis/metric-spaces.md) 的度量、开球与紧性，[实数、绝对值与上确界](../real-analysis/lebl-reals-sequences-supremum.md) 的 $\varepsilon$-$N$ 语言与上确界。后续：[赋范线性空间与 Banach 空间](banach-spaces.md) 把本页的完备性与列紧性搬到范数语言，[Hilbert 空间](hilbert.md) 的闭凸集投影依赖完备性。

## 1. 距离、收敛与基本列

距离公理只有三条：正定、对称与三角不等式；它们使「靠近」可以比较、沿路径估计，收敛、闭集与基本列因此有统一写法。以下 $C[a,b]$ 指实值连续函数空间。

!!! abstract "定义 1.1（度量空间）"
    设 $X$ 是非空集。若 $d:X\times X\to\mathbb{R}$ 满足 (i) $d(x,y)\ge0$，且 $d(x,y)=0$ 当且仅当 $x=y$；(ii) $d(x,y)=d(y,x)$；(iii) $d(x,z)\le d(x,y)+d(y,z)$（$x,y,z\in X$），则称 $d$ 为 $X$ 上的**距离**，$(X,d)$ 为**度量空间**。

以 $B(x,r)=\{y\in X:d(x,y)<r\}$ 记开球。在 $C[a,b]$ 上取一致距离

$$d(f,g)=\max_{t\in[a,b]}|f(t)-g(t)|,$$

则 $d(f_n,f)\to0$ 就是 $f_n$ 一致收敛于 $f$。

!!! abstract "定义 1.2（收敛、闭集、基本列与完备）"
    设 $(X,d)$ 是度量空间。(i) 点列 $\{x_n\}$ **收敛**到 $x_0$，是指 $d(x_n,x_0)\to0$，记作 $x_n\to x_0$；(ii) 子集 $E\subset X$ 是**闭集**，是指 $E$ 中任何收敛点列的极限仍属于 $E$；(iii) $\{x_n\}$ 是**基本列**，是指对每个 $\varepsilon>0$ 存在 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon$；(iv) 若 $X$ 中每个基本列都收敛于 $X$ 中的点，称 $(X,d)$ **完备**。

完备性属于距离而不属于集合：同一个 $C[a,b]$ 改配

$$d_1(f,g)=\int_a^b|f(t)-g(t)|\,dt,$$

后就不完备，连续函数可在 $d_1$ 下逼近跳函数，而跳函数不在 $C[a,b]$ 中；补上这些极限正是完备化要做的。

!!! abstract "定理 1.1（$C[a,b]$ 的完备性）"
    连续函数空间 $C[a,b]$ 在一致距离下完备。

??? note "证明"
    **要证**：$C[a,b]$ 中任一基本列在一致距离下收敛于 $C[a,b]$ 中的函数。
    
    **已知**：$\mathbb{R}$ 完备；$|f(t)-g(t)|\le d(f,g)$ 对一切 $t\in[a,b]$ 成立。
    
    **第一步（逐点造极限）**：设 $\{f_n\}$ 是基本列。固定 $t$，由 $|f_m(t)-f_n(t)|\le d(f_m,f_n)$ 知 $\{f_n(t)\}$ 是实基本列，故收敛；定义 $f(t)=\lim_n f_n(t)$。
    
    **第二步（一致收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $d(f_m,f_n)<\varepsilon/2$。固定 $m\ge N$ 与 $t$，令 $n\to\infty$ 得 $|f_m(t)-f(t)|\le\varepsilon/2$，对 $t$ 取上确界得 $d(f_m,f)\le\varepsilon/2<\varepsilon$。
    
    **第三步（极限连续）**：给定 $\varepsilon>0$，取 $m$ 使 $d(f_m,f)<\varepsilon/3$；由 $f_m$ 在 $t$ 连续取 $\delta>0$，使 $|s-t|<\delta$ 时 $|f_m(s)-f_m(t)|<\varepsilon/3$。于是 $|f(s)-f(t)|\le d(f,f_m)+|f_m(s)-f_m(t)|+d(f_m,f)<\varepsilon$。
    
    **结论**：$f\in C[a,b]$ 且 $d(f_n,f)\to0$，故 $C[a,b]$ 完备。$\square$

一致距离直接控制每个点值，这是逐点极限能升级为一致收敛的原因。

## 2. 压缩映射原理

求 $\varphi(x)=0$ 的根可改写为求不动点 $T(x)=x-\varphi(x)$。若 $T$ 把距离按同一比例 $a<1$ 缩短，迭代的相邻项就像等比数列一样衰减；完备性保证极限留在空间中。这一原理在积分方程与[非线性方程求根](../numerical-analysis/nonlinear-equations.md)的迭代法中反复使用。

!!! abstract "定义 2.1（压缩映射）"
    设 $(X,d)$ 是度量空间。若存在常数 $0<a<1$，使 $d(Tx,Ty)\le a\,d(x,y)$ 对一切 $x,y\in X$ 成立，则称 $T:X\to X$ 为**压缩映射**，$a$ 称为压缩常数。

!!! abstract "定理 2.1（Banach 不动点定理）"
    设 $(X,d)$ 完备，$T:X\to X$ 是压缩映射。则 $T$ 在 $X$ 中有唯一不动点 $x^*$；对任意 $x_0\in X$，迭代 $x_{n+1}=Tx_n$ 收敛到 $x^*$，且对 $n\ge1$，
    
    $$d(x_n,x^*)\le\frac{a^n}{1-a}d(x_1,x_0).$$

??? note "证明"
    **要证**：迭代列有极限、极限为不动点、不动点唯一，并给出误差估计。
    
    **已知**：$d(Tx,Ty)\le a\,d(x,y)$，$0<a<1$；$X$ 完备；$\sum_{k=0}^{\infty}a^k=\frac1{1-a}$。
    
    **第一步（相邻项几何衰减）**：由压缩条件反复使用，对 $n\ge1$ 有
    
    $$d(x_{n+1},x_n)\le a^n d(x_1,x_0).$$
    
    **第二步（基本列）**：对 $n\ge1$ 与 $p\ge1$，
    
    $$d(x_{n+p},x_n)\le\sum_{i=1}^{p}a^{n+i-1}d(x_1,x_0)\le\frac{a^n}{1-a}d(x_1,x_0)\to0,$$
    
    故 $\{x_n\}$ 是基本列；由完备性，$x_n\to x^*\in X$。
    
    **第三步（不动点与唯一性）**：由压缩条件知 $T$ 连续，故 $Tx^*=T(\lim_nx_n)=\lim_nTx_n=x^*$。若 $Tx^*=x^*$、$Ty^*=y^*$，则 $d(x^*,y^*)\le a\,d(x^*,y^*)$，故 $d(x^*,y^*)=0$，即 $x^*=y^*$。
    
    **结论**：不动点存在且唯一；在第二步令 $p\to\infty$ 得误差估计。$\square$

误差上界由 $a$ 与首步距离控制，$a$ 越接近 $1$ 收敛越慢。完备性不可省：在 $(0,1)$ 上 $Tx=x/2$ 是压缩映射，却没有不动点。

## 3. 完备化：把基本列当作点

实数由有理数的基本列补出来：两个基本列若差趋于零就看作同一个数。把这一操作搬到任意度量空间，得到的就是完备化，它把「基本列必有极限」从假设变成构造。

!!! abstract "定义 3.1（等距同构与稠密集）"
    设 $(X,d)$、$(Y,\rho)$ 是度量空间。(i) 若存在满射 $\varphi:X\to Y$ 使 $\rho(\varphi x,\varphi y)=d(x,y)$ 对一切 $x,y\in X$ 成立，则称 $X$ 与 $Y$ **等距同构**，$\varphi$ 称为等距同构映射；(ii) 若 $E\subset X$ 满足对每个 $x\in X$ 与 $\varepsilon>0$ 存在 $z\in E$ 使 $d(x,z)<\varepsilon$，则称 $E$ 在 $X$ 中**稠密**。

等距同构保持距离，稠密性允许用 $E$ 中的点逼近 $X$ 中的每一点。

!!! abstract "定义 3.2（完备化）"
    设 $(X,d)$ 是度量空间。若完备度量空间 $(Y,\rho)$ 含有一个与 $(X,d)$ 等距同构的稠密子空间，则称 $(Y,\rho)$ 为 $(X,d)$ 的**完备化空间**。

也就是说，可以等距地把 $X$ 看成 $Y$ 的稠密子空间。

!!! abstract "定理 3.1（完备化存在且唯一）"
    每个度量空间 $(X,d)$ 都有完备化空间，且在等距同构意义下唯一。

??? note "证明"
    **要证**：基本列的等价类构成完备空间 $\tilde X$，$X$ 等距嵌入为稠密子空间，且完备化在等距同构意义下唯一。
    
    **已知**：$\mathbb{R}$ 完备；$X$ 的度量 $d$ 与三角不等式。
    
    **第一步（造点与距离）**：称两个基本列等价，若 $d(x_n,y_n)\to0$；以 $\xi=[\{x_n\}]$ 记等价类，定义
    
    $$\tilde d(\xi,\eta)=\lim_{n\to\infty}d(x_n,y_n).$$
    
    由 $|d(x_n,y_n)-d(x_m,y_m)|\le d(x_n,x_m)+d(y_n,y_m)$，右端极限存在；若 $x_n\sim x_n'$、$y_n\sim y_n'$，则 $|d(x_n,y_n)-d(x_n',y_n')|\le d(x_n,x_n')+d(y_n,y_n')\to0$，故极限与代表元无关。$\tilde d=0$ 恰表示等价，对称性与三角不等式取极限即得，故 $\tilde d$ 是距离。
    
    **第二步（嵌入与稠密）**：令 $\hat x=[(x,x,\dots)]$，则 $\tilde d(\hat x,\hat y)=d(x,y)$。任取 $\xi=[\{x_n\}]$，由 $\tilde d(\hat x_n,\xi)\le\sup_{m\ge n}d(x_n,x_m)\to0$ 知 $\hat X$ 在 $\tilde X$ 中稠密。
    
    **第三步（完备）**：设 $\{\xi_n\}$ 是 $\tilde X$ 的基本列，取 $\hat x_n$ 使 $\tilde d(\xi_n,\hat x_n)<1/n$。结合 $1/n\to0$ 与三角不等式知 $\{\hat x_n\}$ 是基本列，即 $\{x_n\}$ 是 $X$ 的基本列。令 $\xi=[\{x_n\}]$，则
    
    $$\tilde d(\xi_n,\xi)\le\frac1n+\sup_{m\ge n}d(x_n,x_m)\to0.$$
    
    **第四步（唯一性）**：若 $(Y,\rho)$ 也是完备化空间，把 $X$ 等距看作 $Y$ 的稠密子空间。对 $y\in Y$ 取 $x_n\in X$ 使 $\rho(x_n,y)\to0$，则 $\{x_n\}$ 是基本列，对应 $\xi\in\tilde X$。由 $\rho(y,z)=\lim_nd(x_n,z_n)$ 知 $y\mapsto\xi$ 保距；对任意 $\xi=[\{x_n\}]$，$\{x_n\}$ 在 $Y$ 中收敛到某个 $y$，故 $y\mapsto\xi$ 为满射。于是 $Y$ 与 $\tilde X$ 等距同构。
    
    **结论**：完备化存在，且在同构意义下唯一。$\square$

例如，多项式全体 $P[a,b]$ 按一致距离的完备化是 $C[a,b]$（一致逼近见 [函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)）；$C[a,b]$ 按 $d_1$ 的完备化是可积函数空间 $L^1[a,b]$。同一个集合换距离会补进不同的点，这正是「完备化属于距离对」的含义。

## 4. 列紧性与完全有界

称 $A\subset X$ 有界，若存在 $x_0\in X$ 与 $R>0$ 使 $A\subset B(x_0,R)$。在 $\mathbb{R}^n$ 中，有界闭集就是紧集；在 $C[0,1]$ 的一致距离下却有有界而不列紧的集合：$f_n(t)=t^n$（$0\le t\le1$）一致有界，其逐点极限在 $[0,1)$ 上为 $0$、在 $t=1$ 处为 $1$，而一致收敛的极限应连续，故 $\{f_n\}$ 没有一致收敛子列。有界不够，需要能被有穷个任意小的球覆盖。

!!! abstract "定义 4.1（列紧与自列紧）"
    设 $(X,d)$ 是度量空间，$A\subset X$。若 $A$ 中任意点列都有在 $X$ 中收敛的子列，称 $A$ **列紧**（等价于相对紧）；若 $A$ 中任意点列都有在 $A$ 中收敛的子列，称 $A$ **自列紧**（在度量空间中即紧，紧指每个开覆盖有有穷子覆盖）。

列紧允许极限落在 $A$ 外，自列紧则要求极限仍属于 $A$。

!!! abstract "命题 4.1（自列紧空间完备）"
    自列紧度量空间必完备。

??? note "证明"
    **要证**：自列紧空间中任一基本列收敛。
    
    **已知**：自列紧性（定义 4.1）。
    
    **第一步（取收敛子列）**：设 $\{x_n\}$ 是基本列；由自列紧性，有子列 $x_{n_k}\to x_0\in X$。
    
    **第二步（整列收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon/2$；再取 $k$ 使 $n_k\ge N$ 且 $d(x_{n_k},x_0)<\varepsilon/2$，则 $n\ge N$ 时
    
    $$d(x_n,x_0)\le d(x_n,x_{n_k})+d(x_{n_k},x_0)<\varepsilon.$$
    
    **结论**：$x_n\to x_0$，故空间完备。$\square$

!!! abstract "定义 4.2（$\varepsilon$-网与完全有界）"
    设 $(X,d)$ 是度量空间，$A\subset X$，$\varepsilon>0$，$N\subset X$。若对每个 $x\in A$ 存在 $y\in N$ 使 $d(x,y)<\varepsilon$，称 $N$ 为 $A$ 的 $\varepsilon$-网；若 $N$ 还是有穷集，则称为有穷 $\varepsilon$-网。若对每个 $\varepsilon>0$，$A$ 都有有穷 $\varepsilon$-网，称 $A$ **完全有界**。

有界是一个大球盖住 $A$，完全有界是有穷个任意小半径的球盖住 $A$，后者更强。

!!! abstract "定理 4.1（Hausdorff 列紧判据）"
    设 $(X,d)$ 完备，$A\subset X$。则 $A$ 列紧当且仅当 $A$ 完全有界。

??? note "证明"
    **要证**：在完备空间中，列紧与完全有界互相蕴含。
    
    **已知**：$(X,d)$ 完备；列紧与完全有界的定义（定义 4.1、4.2）。
    
    **第一步（列紧推出完全有界）**：若某个 $\varepsilon_0>0$ 使 $A$ 没有有穷 $\varepsilon_0$-网，归纳取 $x_{k+1}\in A\setminus\bigcup_{i=1}^{k}B(x_i,\varepsilon_0)$；则 $d(x_i,x_j)\ge\varepsilon_0$（$i\ne j$），此点列没有收敛子列，与 $A$ 列紧矛盾。
    
    **第二步（取对角线子列）**：设 $A$ 完全有界、$\{x_n\}\subset A$。对每个 $k$，取 $A$ 的有穷 $(1/k)$-网。因为有穷个球覆盖无穷多项，某个球含无穷多项：先取子列 $\{x_n^{(1)}\}$ 落在某个 $1$-网球内，再从 $\{x_n^{(1)}\}$ 取子列 $\{x_n^{(2)}\}$ 落在某个 $(1/2)$-网球内，如此继续，第 $k$ 次所得子列落在某个半径 $1/k$ 的球内。取 $z_n=x_n^{(n)}$。
    
    **第三步（对角线列是基本列）**：给定 $\varepsilon>0$，取 $k>2/\varepsilon$。当 $m,n\ge k$ 时，第 $m$ 次与第 $n$ 次子列都是第 $k$ 次子列的子列，故 $z_m,z_n$ 同在那个半径 $1/k$ 的球内，于是 $d(z_m,z_n)<2/k<\varepsilon$。
    
    **结论**：$\{z_n\}$ 是基本列，由完备性收敛，故 $A$ 列紧。$\square$

在完备空间中，列紧性只需检验完全有界；完全有界集又有可数稠密子集（取各 $1/n$-网的并）。

## 5. Arzelà–Ascoli 定理

函数空间的列紧性不能只靠一致有界：函数族还不能抖得太快。把每个函数的连续性对整族统一，就得到等度连续。以下 $M$ 是紧度量空间，记其距离为 $d$；$C(M)$ 指 $M$ 上的实值连续函数全体，配一致距离

$$d_\infty(\varphi,\psi)=\max_{x\in M}|\varphi(x)-\psi(x)|.$$

!!! abstract "定义 5.1（一致有界与等度连续）"
    设 $M$ 是紧度量空间，$F\subset C(M)$。若存在 $M_1>0$ 使 $|\varphi(x)|\le M_1$（$x\in M$，$\varphi\in F$），称 $F$ **一致有界**；若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $d(x_1,x_2)<\delta$ 时 $|\varphi(x_1)-\varphi(x_2)|<\varepsilon$ 对一切 $\varphi\in F$ 成立，称 $F$ **等度连续**。

一致有界控制函数的高度，等度连续控制整族函数的振荡。

!!! abstract "定理 5.1（Arzelà–Ascoli）"
    设 $M$ 是紧度量空间，$F\subset C(M)$。则 $F$ 列紧当且仅当 $F$ 一致有界且等度连续。

??? note "证明"
    **要证**：在 $C(M)$ 的一致距离下，列紧与「一致有界且等度连续」等价。
    
    **已知**：$C(M)$ 按一致距离完备（同定理 1.1 的证明）；定理 4.1（列紧等价于完全有界）；紧集上连续函数一致连续；紧度量空间完全有界；$\mathbb{R}^m$ 中有界集完全有界。
    
    **第一步（必要性：一致有界）**：若 $F$ 列紧，由定理 4.1 取 $F$ 的有穷 $1$-网 $\varphi_1,\dots,\varphi_k$。每个 $\varphi_i$ 在紧集 $M$ 上连续，故有界；令 $M_1=1+\max_i\max_{x\in M}|\varphi_i(x)|$。对 $\varphi\in F$ 取 $\varphi_i$ 使 $d_\infty(\varphi,\varphi_i)<1$，则 $|\varphi(x)|\le|\varphi_i(x)|+1\le M_1$，故 $F$ 一致有界。
    
    **第二步（必要性：等度连续）**：给定 $\varepsilon>0$，取 $F$ 的有穷 $\varepsilon/3$-网 $\varphi_1,\dots,\varphi_n$。因 $M$ 紧，每个 $\varphi_i$ 在 $M$ 上一致连续，取 $\delta_i>0$ 使 $d(x_1,x_2)<\delta_i$ 时 $|\varphi_i(x_1)-\varphi_i(x_2)|<\varepsilon/3$；令 $\delta=\min_i\delta_i$。对 $\varphi\in F$ 取 $\varphi_i$ 使 $d_\infty(\varphi,\varphi_i)<\varepsilon/3$，则 $d(x_1,x_2)<\delta$ 时
    
    $$|\varphi(x_1)-\varphi(x_2)|\le 2d_\infty(\varphi,\varphi_i)+|\varphi_i(x_1)-\varphi_i(x_2)|<\varepsilon.$$
    
    **第三步（充分性：造有穷网）**：设 $F$ 一致有界、等度连续。给定 $\varepsilon>0$，取 $\delta>0$ 使 $d(x,x')<\delta$ 时 $|\varphi(x)-\varphi(x')|<\varepsilon/3$ 对一切 $\varphi\in F$ 成立；由 $M$ 紧，取 $M$ 的有穷 $\delta$-网 $\{x_1,\dots,x_m\}$。令 $T\varphi=(\varphi(x_1),\dots,\varphi(x_m))\in\mathbb{R}^m$（配最大距离）。由一致有界，$T(F)$ 有界，故有有穷 $\varepsilon/3$-网 $\{T\varphi_1,\dots,T\varphi_k\}$。
    
    **第四步（$\varepsilon$-网）**：任取 $\varphi\in F$，取 $\varphi_j$ 使 $|\varphi(x_i)-\varphi_j(x_i)|<\varepsilon/3$（$i=1,\dots,m$）。对任意 $x\in M$ 取 $x_i$ 使 $d(x,x_i)<\delta$，则
    
    $$|\varphi(x)-\varphi_j(x)|\le|\varphi(x)-\varphi(x_i)|+|\varphi(x_i)-\varphi_j(x_i)|+|\varphi_j(x_i)-\varphi_j(x)|<\varepsilon,$$
    
    最后一项小于 $\varepsilon/3$ 是因为 $\varphi_j\in F$。故 $\{\varphi_1,\dots,\varphi_k\}$ 是 $F$ 的 $\varepsilon$-网。
    
    **结论**：$F$ 完全有界；由 $C(M)$ 完备与定理 4.1 得 $F$ 列紧。$\square$

一致有界只控制高度，等度连续才控制整族函数的振荡；两者缺一不可。

## 例题

!!! example "例 6.1（积分方程与压缩映射）"
    设 $F(t,x)$ 在 $[-h,h]\times[\xi-\delta,\xi+\delta]$ 上连续，对 $x$ 满足 Lipschitz 条件 $|F(t,x_1)-F(t,x_2)|\le L|x_1-x_2|$（$L>0$），且 $M=\max|F|>0$。证明：当 $h<\min\{\delta/M,1/L\}$ 时，初值问题 $x'=F(t,x)$、$x(0)=\xi$ 在 $[-h,h]$ 上有唯一解。

??? note "解答"
    把问题写成积分方程
    
    $$x(t)=\xi+\int_0^tF(\tau,x(\tau))\,d\tau=(Tx)(t).$$
    
    在 $C[-h,h]$（配一致距离）中考察闭球 $\bar B(\xi,\delta)=\{x:d(x,\xi)\le\delta\}$（$\xi$ 同时记常值函数）。它是完备空间 $C[-h,h]$ 的闭子集，故完备：基本列的极限由 $d(\cdot,\xi)$ 的连续性仍在球内。对 $x,y\in\bar B(\xi,\delta)$，
    
    $$d(Tx,Ty)\le\sup_{|t|\le h}\left|\int_0^t\big(F(\tau,x(\tau))-F(\tau,y(\tau))\big)\,d\tau\right|\le Lh\,d(x,y),$$
    
    且 $d(Tx,\xi)\le Mh\le\delta$，故 $T$ 是 $\bar B(\xi,\delta)$ 到自身的压缩映射，压缩常数 $Lh<1$。由定理 2.1，$T$ 有唯一不动点 $x^*$。由微积分基本定理，$x^{*\prime}(t)=F(t,x^*(t))$ 且 $x^*(0)=\xi$；反之，任一解满足 $|x(t)-\xi|\le M|t|\le Mh<\delta$，故落在 $\bar B(\xi,\delta)$ 中并满足积分方程，就是 $x^*$。$\square$

!!! example "例 6.2（有界 $C^1$ 函数族的列紧性）"
    设有界开凸集 $\Omega\subset\mathbb{R}^n$，$M_1,M_2>0$。令
    
    $$F=\{\varphi\in C^1(\bar\Omega):|\varphi(x)|\le M_1,\ |\nabla\varphi(x)|\le M_2\ (x\in\bar\Omega)\}.$$
    
    证明：$F$ 在 $C(\bar\Omega)$ 中列紧（$C^1(\bar\Omega)$ 指 $\bar\Omega$ 上连续可微的函数全体）。

??? note "解答"
    $\bar\Omega$ 是有界闭集，故紧；$F$ 的一致有界性由 $M_1$ 给出。对 $x_1,x_2\in\bar\Omega$，由 $\Omega$ 的凸性与中值定理，存在 $\theta\in(0,1)$ 使
    
    $$\varphi(x_1)-\varphi(x_2)=\nabla\varphi\big(\theta x_1+(1-\theta)x_2\big)\cdot(x_1-x_2),$$
    
    故 $|\varphi(x_1)-\varphi(x_2)|\le M_2|x_1-x_2|$，取 $\delta=\varepsilon/M_2$ 即得等度连续。由定理 5.1，$F$ 列紧。$\square$

## 习题

1. 证明完全有界的集合有界；并在 $\ell^2=\{x=(x_k):\sum_k|x_k|^2<\infty\}$（$d(x,y)=(\sum_k|x_k-y_k|^2)^{1/2}$）中说明标准基 $e_k$（第 $k$ 位为 $1$，其余为 $0$）有界但不完全有界。
2. 设 $F$ 是只有有限项非零的实数列全体，$d(x,y)=\sup_k|x_k-y_k|$。证明 $(F,d)$ 不完备，并指出它的完备化空间。

??? note "习题答案"
    **1.** 若 $N$ 是 $M$ 的有穷 $1$-网，则 $M\subset\bigcup_{y\in N}B(y,1)$；取 $x_0\in X$ 与 $R=1+\max_{y\in N}d(y,x_0)$，则 $M\subset B(x_0,R)$，故 $M$ 有界。对 $\ell^2$ 的标准基，$d(e_k,e_j)=\sqrt2$（$k\ne j$），且 $d(e_k,0)=1$，故 $\{e_k\}$ 有界。若它有有穷 $\varepsilon$-网 $N$ 且 $\varepsilon<\sqrt2/2$，则每个球 $B(y,\varepsilon)$ 至多含一个 $e_k$，而有穷个球只能盖住有穷个 $e_k$，矛盾；故 $\{e_k\}$ 不完全有界。
    
    **2.** 令 $x_n=(1,1/2,\dots,1/n,0,\dots)$。当 $m>n$ 时 $d(x_m,x_n)=1/(n+1)\to0$，故 $\{x_n\}$ 是基本列。若 $x_n\to x\in F$，则逐坐标 $x_k=1/k$，而 $(1/k)$ 不是有限支撑数列，矛盾，故 $F$ 不完备。完备化是 $c_0=\{x:\lim_kx_k=0\}$（配一致距离）：对 $x\in c_0$ 与 $\varepsilon>0$，取 $K$ 使 $k>K$ 时 $|x_k|<\varepsilon$，截断到前 $K$ 项即得有限支撑列与 $x$ 的距离 $\le\varepsilon$，故有限支撑列在 $c_0$ 中稠密；且 $c_0$ 完备。后一事实如下：若 $\{x^{(n)}\}$ 是 $c_0$ 的基本列，则逐坐标收敛到某 $x=(x_k)$；给 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $d(x^{(m)},x^{(n)})<\varepsilon/2$，再取 $K$ 使 $k>K$ 时 $|x^{(N)}_k|<\varepsilon/2$，则 $k>K$ 时 $|x_k|\le|x_k-x^{(N)}_k|+|x^{(N)}_k|<\varepsilon$，故 $x\in c_0$。又对 $m\ge N$ 与任意 $k$，令 $n\to\infty$ 得 $|x_k-x^{(m)}_k|=\lim_n|x^{(n)}_k-x^{(m)}_k|\le\varepsilon/2$，故 $d(x^{(m)},x)\le\varepsilon/2$，即 $d(x^{(n)},x)\to0$。由定理 3.1，$c_0$ 就是 $F$ 的完备化。

## 相关页面

- 先修：[数列极限、Cauchy 列与完备性](../real-analysis/lebl-reals-sequences-limits.md)——$\mathbb{R}$ 的 Cauchy 判据是完备化构造的原型。
- 延伸：[赋范线性空间与 Banach 空间](banach-spaces.md)——把本页的完备性与列紧性搬到范数语言。
- 延伸：[Hilbert 空间](hilbert.md)——完备内积空间；闭凸集投影依赖本页的完备性。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——以本页完备性为假设的纲推理与开映射。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——从本页的完备化构造到 $L^p$ 与 $L^2$ 上的 Fourier 分析。
- 上级：[数学](../index.md)。

# 函数列与度量空间

数列的极限只比较数，函数列的极限要比较整条曲线；把「对每个 $x$」与「存在 $N$」的次序对调，就分出逐点收敛与一致收敛。两者的差别决定连续性、积分与求导能否同极限交换；本页先建立两种收敛的判别与幂级数的逐项运算，再把 $\mathbb{R}^n$ 与 $C[a,b]$ 放进度量空间，讨论完备性与紧性，并由完备性说明一致收敛为什么是函数空间上合适的收敛。

以下记 $\mathbb{N}=\{1,2,\ldots\}$，$\varepsilon$ 总表示正实数。

!!! tip "前置与后续"
    - 前置：[实数、序列与级数](lebl-reals-sequences.md) 的 $\varepsilon$-$N$ 语言与级数判别；具体用到 [连续与导数](lebl-continuity-derivative.md) 的定义 1.2 与 [Riemann 积分](lebl-integral.md) 的定理 2.1、定理 3.1。
    - 后续：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md) 的范数公理，[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md) 的最佳一致逼近。

## 1. 逐点收敛与一致收敛

对每个固定的 $x$，$f_n(x)$ 是一列实数，可以按定义取极限；真正的分歧在于 $\varepsilon$-$N$ 里的 $N$ 是否允许依赖 $x$。量词次序一旦写反，极限就可能不再保持连续或积分。

!!! abstract "定义 1.1（逐点收敛与一致收敛）"
    设 $S\subset\mathbb{R}$ 非空，$f_n,f:S\to\mathbb{R}$（$n\in\mathbb{N}$）。
    
    (i) 若对每个 $x\in S$ 有 $f_n(x)\to f(x)$，即对每个 $x\in S$ 与 $\varepsilon>0$ 存在 $N=N(x,\varepsilon)$，使 $n\ge N$ 时 $|f_n(x)-f(x)|<\varepsilon$，则称 $f_n$ **逐点收敛**（pointwise convergence）到 $f$；
    
    (ii) 若对每个 $\varepsilon>0$ 存在与 $x$ 无关的 $N$，使 $n\ge N$ 与一切 $x\in S$ 都有 $|f_n(x)-f(x)|<\varepsilon$，则称 $f_n$ **一致收敛**（uniform convergence）到 $f$，记作 $f_n\rightrightarrows f$。

!!! abstract "定义 1.2（一致范数）"
    设有界函数 $f:S\to\mathbb{R}$，定义
    
    $$\|f\|_S=\sup_{x\in S}|f(x)|,$$
    
    称为 $f$ 在 $S$ 上的**一致范数**（uniform norm）；当 $S=[a,b]$ 时写作 $\|f\|_{[a,b]}$。

逐点收敛只保证每条竖线上的点最终落进 $f\pm\varepsilon$ 的带子，允许带子外的鼓包随 $x$ 移动。例如 $f_n(x)=x^n$ 在 $[0,1]$ 上逐点收敛到 $f$（$x<1$ 时 $f(x)=0$，$f(1)=1$），但 $\|f_n-f\|_{[0,1]}=1$，故不一致收敛。

!!! abstract "定理 1.1（一致收敛的范数刻画）"
    设有界函数 $f_n,f:S\to\mathbb{R}$。则 $f_n\rightrightarrows f$ 当且仅当 $\lim_{n\to\infty}\|f_n-f\|_S=0$。

??? note "证明"
    **要证**：$\|f_n-f\|_S\to0$ 与定义 1.1(ii) 等价。
    
    **已知**：$\|f_n-f\|_S$ 是集合 $\{|f_n(x)-f(x)|:x\in S\}$ 的上确界，因而它是上界且是最小的上界。
    
    **第一步（范数趋于零推出一致收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $n\ge N$ 时 $\|f_n-f\|_S<\varepsilon$。由上界性，对一切 $x\in S$ 有 $|f_n(x)-f(x)|\le\|f_n-f\|_S<\varepsilon$。
    
    **第二步（一致收敛推出范数趋于零）**：设 $f_n\rightrightarrows f$，给定 $\varepsilon>0$，取定义 1.1(ii) 中的 $N$。则 $n\ge N$ 时 $\varepsilon$ 是该集合的上界，故 $\|f_n-f\|_S\le\varepsilon$。
    
    **结论**：两种说法等价。$\square$

!!! abstract "定理 1.2（一致 Cauchy 判据）"
    设有界函数 $f_n:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $N$，使 $m,k\ge N$ 时 $\|f_m-f_k\|_S<\varepsilon$，则存在有界函数 $f:S\to\mathbb{R}$ 使 $f_n\rightrightarrows f$；反之，一致收敛的函数列必满足该条件。

??? note "证明"
    **要证**：一致 Cauchy 列有有界的一致极限，且一致收敛列是一致 Cauchy 列。
    
    **已知**：$\mathbb{R}$ 的完备性（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 4.1）；$|f_m(x)-f_k(x)|\le\|f_m-f_k\|_S$。
    
    **第一步（逐点造极限）**：固定 $x\in S$。由上式，$\{f_n(x)\}$ 是实 Cauchy 列，故收敛；定义 $f(x)=\lim_{n\to\infty}f_n(x)$。
    
    **第二步（极限一致）**：给定 $\varepsilon>0$，取 $N$ 使 $m,k\ge N$ 时 $\|f_m-f_k\|_S<\varepsilon/2$。固定 $m\ge N$ 与 $x$，令 $k\to\infty$ 得 $|f_m(x)-f(x)|\le\varepsilon/2$；对 $x$ 取上确界得 $\|f_m-f\|_S\le\varepsilon/2<\varepsilon$。
    
    **第三步（有界与反向）**：由 $|f(x)|\le|f_N(x)|+\varepsilon/2$ 知 $f$ 有界；反向由 $\|f_m-f_k\|_S\le\|f_m-f\|_S+\|f-f_k\|_S\to0$ 得到。
    
    **结论**：有界函数空间对一致 Cauchy 列封闭。$\square$

## 2. 一致收敛与极限交换

两个极限不能随意交换：$\lim_{n\to\infty}\lim_{k\to\infty}\frac{n}{n+k}=0$，而 $\lim_{k\to\infty}\lim_{n\to\infty}\frac{n}{n+k}=1$。一致收敛给「先对 $n$ 取极限、再对 $x$ 取极限」提供通行证；下面三条定理说明连续性、积分与求导各自需要什么条件。

!!! abstract "定理 2.1（一致极限保持连续）"
    设 $f_n:S\to\mathbb{R}$ 在 $S\subset\mathbb{R}$ 上连续（$n\in\mathbb{N}$），且 $f_n\rightrightarrows f$ 于 $S$。则 $f$ 在 $S$ 上连续。

??? note "证明"
    **要证**：对每个 $c\in S$ 与 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$。
    
    **已知**：$f_n\rightrightarrows f$；每个 $f_n$ 在 $c$ 连续（[连续与导数](lebl-continuity-derivative.md) 的定义 1.2）；三角不等式。
    
    **第一步（拆成三段）**：对任意 $n$ 与 $x\in S$，
    
    $$|f(x)-f(c)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(c)|+|f_n(c)-f(c)|.$$
    
    **第二步（压小外包项）**：给定 $\varepsilon>0$，取 $n$ 使 $\|f_n-f\|_S<\varepsilon/3$，则第一、三项对一切 $x$ 都小于 $\varepsilon/3$。
    
    **第三步（压小中项）**：固定这个 $n$，由 $f_n$ 在 $c$ 连续取 $\delta>0$，使 $|x-c|<\delta$ 时中间项小于 $\varepsilon/3$。
    
    **结论**：三段相加得 $|f(x)-f(c)|<\varepsilon$，故 $f$ 连续。$\square$

注：逐点收敛没有这条性质：$f_n(x)=x^n$ 在 $[0,1]$ 上的逐点极限在 $x=1$ 处间断，而每个 $f_n$ 都连续。

!!! abstract "定理 2.2（积分与极限交换）"
    设 $a<b$，$f_n:[a,b]\to\mathbb{R}$ Riemann 可积且 $f_n\rightrightarrows f$ 于 $[a,b]$。则 $f$ Riemann 可积，且
    
    $$\lim_{n\to\infty}\int_a^b f_n=\int_a^b f.$$

??? note "证明"
    **要证**：$f$ Riemann 可积，且 $\big|\int_a^b f_n-\int_a^b f\big|\to0$。
    
    **已知**：可积的 $\varepsilon$ 判据（[Riemann 积分](lebl-integral.md) 的定理 2.1）；由 [Riemann 积分](lebl-integral.md) 的定义 1.1 的 Darboux 和可得积分的线性与 $\big|\int_a^b g\big|\le\int_a^b|g|$。
    
    **第一步（$f$ 可积）**：取 $n$ 使 $\|f_n-f\|_{[a,b]}<\varepsilon/(3(b-a))$，取分割 $P$ 使 $U(f_n,P)-L(f_n,P)<\varepsilon/3$。记 $\varepsilon'=\varepsilon/(3(b-a))$。由 $f_n-\varepsilon'\le f\le f_n+\varepsilon'$ 得 $U(f,P)\le U(f_n,P)+\varepsilon/3$、$L(f,P)\ge L(f_n,P)-\varepsilon/3$，故 $U(f,P)-L(f,P)<\varepsilon$。由 [Riemann 积分](lebl-integral.md) 的定理 2.1，$f$ 可积。
    
    **第二步（积分收敛）**：
    
    $$\left|\int_a^b f_n-\int_a^b f\right|=\left|\int_a^b(f_n-f)\right|\le\int_a^b|f_n-f|\le(b-a)\|f_n-f\|_{[a,b]}\to0.$$
    
    **结论**：极限与积分可交换。$\square$

注：若只有逐点收敛，结论不成立。令 $f_n$ 在 $(1-1/n,1)$ 上取 $n$、其余取 $0$，则 $f_n$ 逐点收敛于 $0$，但 $\int_0^1 f_n=1$ 对一切 $n$ 成立。

!!! abstract "定理 2.3（导数与极限交换）"
    设 $a<b$，$f_n:[a,b]\to\mathbb{R}$ 可微、$f_n'$ 连续，$f_n'\rightrightarrows g$ 于 $[a,b]$，且存在 $x_0\in[a,b]$ 使 $\{f_n(x_0)\}$ 收敛。则 $f_n\rightrightarrows f$ 于 $[a,b]$，$f$ 在 $(a,b)$ 上可微且 $f'=g$。

??? note "证明"
    **要证**：$f_n$ 一致收敛到某可微函数 $f$，且 $f'=g$。
    
    **已知**：微积分基本定理（[Riemann 积分](lebl-integral.md) 的定理 3.1）给出 $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'$；连续函数 Riemann 可积（[Riemann 积分](lebl-integral.md) 的定理 2.2）；定理 1.2、定理 2.1、定理 2.2。
    
    **第一步（一致 Cauchy）**：对任意 $m,k$ 与 $x\in[a,b]$，
    
    $$|f_m(x)-f_k(x)|\le|f_m(x_0)-f_k(x_0)|+\left|\int_{x_0}^x(f_m'-f_k')\right|\le|f_m(x_0)-f_k(x_0)|+(b-a)\|f_m'-f_k'\|_{[a,b]},$$
    
    右端与 $x$ 无关且随 $m,k\to\infty$ 趋于 $0$，故 $\{f_n\}$ 一致 Cauchy。
    
    **第二步（写出极限）**：由定理 1.2 得 $f_n\rightrightarrows f$；由定理 2.1，$g$ 连续；对连续函数列 $f_n'$ 用定理 2.2 交换积分，得 $f(x)=f(x_0)+\int_{x_0}^x g$。
    
    **第三步（求导）**：$g$ 连续，由微积分基本定理（[Riemann 积分](lebl-integral.md) 的定理 3.2）得 $f'(x)=g(x)$。
    
    **结论**：$(\lim_n f_n)'=\lim_n f_n'$。$\square$

注：导数序列的一致收敛不能去掉：$f_n(x)=\sin(nx)/n$ 在 $[0,1]$ 上一致收敛于 $0$，但 $f_n'(x)=\cos(nx)$ 不一致收敛。

## 3. 幂级数

幂级数的部分和是多项式，收敛性由收敛半径控制；在半径内每个紧子区间上一致收敛，上一节的交换定理因此可以逐项使用。

!!! abstract "定义 3.1（幂级数与收敛半径）"
    设 $a,c_k\in\mathbb{R}$。称 $\sum_{k=0}^\infty c_k(x-a)^k$ 为以 $a$ 为中心的**幂级数**（power series）。令
    
    $$R=\limsup_{k\to\infty}|c_k|^{1/k},\qquad \rho=\frac1R,$$
    
    并约定 $R=0$ 时 $\rho=\infty$、$R=\infty$ 时 $\rho=0$；称 $\rho$ 为**收敛半径**（radius of convergence）。由根值判别法（[级数与收敛判别](lebl-reals-sequences-series.md) 的命题 4.1，其证明对 $\limsup$ 同样适用），$|x-a|<\rho$ 时级数绝对收敛，$|x-a|>\rho$ 时通项不趋于 $0$、级数发散。

!!! abstract "定理 3.1（紧子区间上一致收敛）"
    设 $\sum c_k(x-a)^k$ 的收敛半径为 $\rho>0$，$S_n(x)=\sum_{k=0}^n c_k(x-a)^k$，$S(x)=\sum_{k=0}^\infty c_k(x-a)^k$。则对每个 $0<r<\rho$，$S_n\rightrightarrows S$ 于 $[a-r,a+r]$。

??? note "证明"
    **要证**：$S_n$ 在 $[a-r,a+r]$ 上一致收敛到 $S$。
    
    **已知**：由定义 3.1，$r<\rho$ 时 $\sum|c_k|r^k$ 收敛；定理 1.2 的一致 Cauchy 判据。
    
    **第一步（逐项控制）**：对 $|x-a|\le r$ 有 $|c_k(x-a)^k|\le|c_k|r^k=:M_k$，且 $\sum M_k<\infty$。
    
    **第二步（一致 Cauchy）**：对 $n>m$ 与 $|x-a|\le r$，
    
    $$\Big|\sum_{k=m+1}^n c_k(x-a)^k\Big|\le\sum_{k=m+1}^n M_k,$$
    
    右端是收敛级数的尾段，随 $m,n\to\infty$ 一致趋于 $0$。
    
    **结论**：由定理 1.2，$S_n\rightrightarrows S$。$\square$

!!! abstract "定理 3.2（逐项求导与逐项积分）"
    设 $f(x)=\sum_{k=0}^\infty c_k(x-a)^k$ 的收敛半径为 $\rho>0$。则 $f$ 在 $(a-\rho,a+\rho)$ 上可微，且
    
    $$f'(x)=\sum_{k=1}^\infty k c_k(x-a)^{k-1},\qquad \int_a^x f(t)\,\mathrm{d}t=\sum_{k=0}^\infty\frac{c_k}{k+1}(x-a)^{k+1},$$
    
    两个新幂级数的收敛半径都是 $\rho$。

??? note "证明"
    **要证**：两个新级数的半径仍为 $\rho$，且 $f'$ 等于导数级数。
    
    **已知**：定理 2.3（导数交换）、定理 3.1（紧子区间一致收敛）、定理 2.2（积分交换）；$k^{1/k}\to1$。
    
    **第一步（半径不变）**：由定义 3.1，导数级数的系数为 $k c_k$，$k^{1/k}\to1$ 给出 $\limsup |k c_k|^{1/k}=1/\rho$；积分级数把系数 $c_k/(k+1)$ 配在 $(x-a)^{k+1}$ 上，下标平移与因子 $(k+1)^{-1/(k+1)}\to1$ 都不改变根值上极限，故半径仍为 $\rho$。
    
    **第二步（导数交换）**：固定 $0<r<\rho$。部分和 $S_n$ 是多项式，$S_n'$ 在 $[a-r,a+r]$ 上一致收敛（由第一步与定理 3.1），且 $S_n(a)\to f(a)$，故定理 2.3 给出 $f'=\lim_n S_n'$ 于 $(a-r,a+r)$。
    
    **第三步（积分交换）**：固定 $0<r<\rho$ 使 $|x-a|<r$，对 $[a,x]\subset[a-r,a+r]$ 用定理 2.2 即得积分公式。
    
    **结论**：幂级数可逐项求导、逐项积分且半径不变，反复求导知 $f$ 在收敛区间内无穷次可微。$\square$

例如 $\sum_{k=0}^\infty x^k$ 的收敛半径为 $1$、和函数为 $1/(1-x)$，逐项求导得 $\sum_{k=1}^\infty kx^{k-1}=1/(1-x)^2$（$|x|<1$），与直接求导一致。

## 4. 度量空间

前面各节的收敛都可以写成 $d(x_n,x)\to0$ 的形式；把距离的基本性质抽出来，就得到同时容纳 $\mathbb{R}^n$、离散空间与 $C[a,b]$ 的度量空间。

!!! abstract "定义 4.1（度量空间）"
    设 $X$ 非空，$d:X\times X\to\mathbb{R}$ 对一切 $x,y,z\in X$ 满足：(i) $d(x,y)\ge0$；(ii) $d(x,y)=0$ 当且仅当 $x=y$；(iii) $d(x,y)=d(y,x)$；(iv) $d(x,z)\le d(x,y)+d(y,z)$（三角不等式）。则称 $(X,d)$ 为**度量空间**（metric space），$d$ 为**度量**（metric），$d(x,y)$ 为 $x,y$ 的**距离**。

三个例子：$\mathbb{R}$ 上 $d(x,y)=|x-y|$；任意集合上的**离散度量** $d(x,y)=1$（$x\ne y$）、$d(x,x)=0$；$C[a,b]$（$[a,b]$ 上连续函数全体）上 $d(f,g)=\|f-g\|_{[a,b]}$，按此度量收敛就是一致收敛。

$\mathbb{R}^n$ 配欧氏距离 $d(x,y)=\big(\sum_{k=1}^n(x_k-y_k)^2\big)^{1/2}$ 也是度量空间，其三角不等式即 Cauchy–Schwarz 不等式。

## 5. 完备性与紧性

度量空间中的「越来越近」不一定收敛：在 $(0,1)$ 内，$1/n$ 越来越接近却没有任何极限。完备性补上这个缺口；紧性则抓住「每个序列都有收敛子列」这一性质。

!!! abstract "定义 5.1（Cauchy 列与完备）"
    设 $(X,d)$ 为度量空间。若对每个 $\varepsilon>0$ 存在 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon$，则称 $\{x_n\}$ 为**Cauchy 列**（Cauchy sequence）。若 $X$ 中每个 Cauchy 列都收敛于 $X$ 中的点，则称 $(X,d)$ **完备**（complete）。称 $B(x,r)=\{y\in X:d(x,y)<r\}$ 为以 $x$ 为心、$r$ 为半径的**开球**（open ball）。

例如 $\mathbb{R}^n$ 在欧氏度量下完备：Cauchy 列的每个坐标都是实 Cauchy 列，由 [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 4.1 收敛，故原列收敛。

!!! abstract "定理 5.1（$C[a,b]$ 完备）"
    设 $C[a,b]$ 为 $[a,b]$ 上连续函数全体，$d(f,g)=\|f-g\|_{[a,b]}$。则 $(C[a,b],d)$ 完备。

??? note "证明"
    **要证**：$C[a,b]$ 中每个 Cauchy 列都收敛到 $C[a,b]$ 中的函数。
    
    **已知**：连续函数在 $[a,b]$ 上有界（[连续与导数](lebl-continuity-derivative.md) 的定理 2.1），故可用定理 1.2；定理 2.1（一致极限保持连续）。
    
    **第一步（一致 Cauchy）**：设 $f_n$ 是 $C[a,b]$ 的 Cauchy 列，则 $d(f_m,f_k)=\|f_m-f_k\|_{[a,b]}\to0$，即 $\{f_n\}$ 一致 Cauchy。
    
    **第二步（极限存在且连续）**：由定理 1.2 得 $f_n\rightrightarrows f$（$f$ 有界）；由定理 2.1，$f$ 连续，故 $f\in C[a,b]$，且 $d(f_n,f)=\|f_n-f\|_{[a,b]}\to0$。
    
    **结论**：$C[a,b]$ 完备。$\square$

注：这解释了为什么一致收敛是 $C[a,b]$ 上合适的收敛——完备性保证极限仍在连续函数之列，逐点收敛没有这个保证。

!!! abstract "定义 5.2（紧集）"
    设 $(X,d)$ 为度量空间，$K\subset X$。若 $K$ 中每个序列都有收敛于 $K$ 中某点的子列，则称 $K$ **紧**（compact）；对度量空间，这与「$K$ 的每个开覆盖有有限子覆盖」等价。称 $K$ **有界**（bounded），若存在 $p\in X$ 与 $r>0$ 使 $K\subset B(p,r)$；称 $K$ **闭**（closed），若 $K$ 中每个收敛序列的极限都属于 $K$。

!!! abstract "定理 5.2（紧集的性质）"
    设 $K\subset X$ 为非空紧集。则 (i) $K$ 有界且闭；(ii) 若 $f:K\to\mathbb{R}$ 连续，则 $f$ 有界，并在 $K$ 上取得最大值与最小值。

??? note "证明"
    **要证**：紧集有界且闭；紧集上的连续函数有界并取到最值。
    
    **已知**：紧的序列刻画（定义 5.2）；$f$ 连续（[连续与导数](lebl-continuity-derivative.md) 的定义 1.2）；极限唯一（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的命题 1.1）。
    
    **第一步（有界）**：固定 $p\in X$。若 $K$ 无界，取 $x_n\in K$ 使 $d(x_n,p)\ge n$。由紧性，有子列 $x_{n_j}\to x\in K$；由三角不等式 $d(x_{n_j},p)\le d(x_{n_j},x)+d(x,p)$，右端有界，与 $d(x_{n_j},p)\ge n_j$ 矛盾。
    
    **第二步（闭）**：设 $x_n\in K$、$x_n\to x$。由紧性，有子列 $x_{n_j}\to y\in K$；又 $x_{n_j}\to x$，由极限唯一，$x=y\in K$，故 $K$ 闭。
    
    **第三步（最值）**：若 $f$ 无界，取 $x_n\in K$ 使 $|f(x_n)|\ge n$。由紧性，有子列 $x_{n_j}\to x\in K$；由 $f$ 连续，$f(x_{n_j})\to f(x)$，与 $|f(x_{n_j})|\ge n_j$ 矛盾，故 $f$ 有界。再取 $y_n\in K$ 使 $f(y_n)\to\sup_K f$，抽子列 $y_{n_j}\to y\in K$，则 $f(y)=\sup_K f$；对 $-f$ 同理得最小值。
    
    **结论**：紧集上的连续函数自动有界并取到最值。$\square$

注：在 $\mathbb{R}^n$ 中，紧集恰为有界闭集——有界序列有收敛子列（逐坐标用 [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1），再由闭性把子列极限留在集合内；一般度量空间中有界闭集未必紧，例如无限集上的离散度量中整个空间有界闭，但取两两不同的点列就没有收敛子列。

## 例题

!!! example "例 1（一致范数的计算）"
    设 $f_n(x)=\dfrac{nx+\sin(nx^2)}{n}$，$x\in[0,1]$，$f(x)=x$。判断 $f_n$ 是否一致收敛于 $f$。

??? note "解答"
    **目标**：判断 $\|f_n-f\|_{[0,1]}\to0$ 是否成立。
    
    **第一步（逐点极限）**：$f_n(x)-f(x)=\sin(nx^2)/n\to0$，故 $f_n$ 逐点收敛于 $f$。
    
    **第二步（范数估计）**：$\|f_n-f\|_{[0,1]}=\sup_{x\in[0,1]}|\sin(nx^2)|/n\le1/n\to0$。
    
    **结论**：由定理 1.1，$f_n\rightrightarrows f$。$\square$

!!! example "例 2（部分和的一致收敛范围）"
    设 $S_n(x)=\sum_{k=0}^n x^k$。证明 $S_n$ 在 $[-c,c]$（$0<c<1$）上一致收敛于 $1/(1-x)$，但在 $(-1,1)$ 上不一致收敛。

??? note "解答"
    **目标**：确定 $S_n$ 的一致收敛范围。
    
    **第一步（尾项）**：对 $x\ne1$，$R_n(x)=\dfrac1{1-x}-S_n(x)=\dfrac{x^{n+1}}{1-x}$。
    
    **第二步（$[-c,c]$ 上一致收敛）**：$|x|\le c<1$ 时 $|R_n(x)|\le c^{n+1}/(1-c)\to0$，由定理 1.1 得一致收敛。
    
    **第三步（$(-1,1)$ 上不一致收敛）**：取 $x_n=1-\dfrac1{n^2}$（$n\ge2$）。由 $(1+t)^m\ge1+mt$（$t>-1$）得 $x_n^{n+1}\ge1-(n+1)/n^2$，而 $1-x_n=1/n^2$，故 $|R_n(x_n)|=n^2x_n^{n+1}\ge n^2-(n+1)\to\infty$，于是 $R_n$ 在 $(-1,1)$ 上无界，不可能一致收敛。
    
    **结论**：$S_n$ 在 $[-c,c]$ 上一致收敛，在 $(-1,1)$ 上不一致收敛。$\square$

## 习题

1. 设 $f_n(x)=\dfrac{nx}{1+n^2x^2}$，$x\in[0,1]$。求 $f_n$ 的逐点极限，并判断 $f_n$ 是否一致收敛于 $0$。
2. 证明任意集合上的离散度量是度量，并证明其中的 Cauchy 列从某一项起为常数列。

??? note "习题答案"
    **1.** 逐点极限为 $0$：$x=0$ 时恒为 $0$；$x>0$ 时 $f_n(x)\le1/(nx)\to0$。但 $f_n(1/n)=1/2$，且由 $(nx-1)^2\ge0$ 得 $f_n(x)\le1/2$ 对一切 $x$ 成立，故 $\|f_n\|_{[0,1]}=1/2$，不一致收敛。
    
    **2.** 非负、同一、对称由定义直接验证；三角不等式分 $x=z$ 与 $x\ne z$：前者左端为 $0$，后者右端至少为 $1$。若 $\{x_n\}$ 是 Cauchy 列，取 $\varepsilon=1$ 得 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<1$，故 $x_m=x_n$，即序列从第 $N$ 项起为常数列，从而收敛。

## 相关页面

- [预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：映射、函数与集合运算，是本页构造的语言。
- [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：本页定理 1.2 与定理 5.1 用到的 $\mathbb{R}$ 完备性、Bolzano–Weierstrass 定理与序列极限性质。
- [R 的拓扑与连续函数](hunter-topology.md)：紧性与连续函数整体性质在 $\mathbb{R}$ 上的展开，可与本页第 5 节对照。
- [解析函数的级数表示](../math-physics/series.md)：幂级数收敛圆与逐项求导的复变版本。
- [数学](../index.md)：上级模块的页面清单与阅读路线。
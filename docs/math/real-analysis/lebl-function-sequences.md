# 函数列与度量空间

数列的极限是数靠近数，函数列的极限则是整条曲线靠近一条曲线；「靠近」的量词顺序一变，极限就不再与连续、积分、求导交换。本页先区分逐点收敛与一致收敛，用一致范数把它们统一成 $\|f_n-f\|_S\to0$，再给出连续性、积分、导数三种极限交换的条件与幂级数的收敛半径理论；后半页把 $\mathbb{R}^n$ 与 $C[a,b]$ 放进度量空间，讨论完备性与紧性。

!!! tip "前置与后续"
    前置：[实数、序列与级数](lebl-reals-sequences.md) 的 $\varepsilon$-$N$ 语言与级数判别，[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 的映射与集合运算。后续：本页的 sup 范数是[向量范数与矩阵范数](../numerical-linear-algebra/norms.md) 的函数版本，最佳一致逼近见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)，幂级数的复变版本见[解析函数的级数表示](../math-physics/series.md)。

## 1. 逐点收敛与一致收敛

函数列 $(f_n)$ 的极限不是数而是一条函数。对每个固定的 $x$ 先取数列极限，得到的收敛叫逐点收敛；把量词 $\forall x\,\exists N$ 换成 $\exists N\,\forall x$，让 $N$ 不许依赖 $x$，就得到一致收敛——本页后面所有结论的分界都在这里。

!!! abstract "定义 1.1（逐点收敛与一致收敛）"
    设 $f_n:S\to\mathbb{R}$（$n\in\mathbb{N}$）与 $f:S\to\mathbb{R}$。
    
    (i) 若对每个 $x\in S$ 都有 $f(x)=\lim_{n\to\infty}f_n(x)$，即对每个 $x\in S$ 与 $\varepsilon>0$ 存在 $N=N(x,\varepsilon)$，使 $n\ge N$ 时 $|f_n(x)-f(x)|<\varepsilon$，则称 $f_n$ **逐点收敛**（pointwise convergence）到 $f$；
    
    (ii) 若对每个 $\varepsilon>0$ 存在只依赖 $\varepsilon$ 的 $N$，使 $n\ge N$ 与一切 $x\in S$ 都有 $|f_n(x)-f(x)|<\varepsilon$，则称 $f_n$ **一致收敛**（uniform convergence）到 $f$，记作 $f_n\rightrightarrows f$。

一致收敛是「整条曲线落进 $f\pm\varepsilon$ 的带子」，逐点收敛只保证每条竖线上的点最终落进带子，允许带子外面永远鼓着一个包。$f_n(x)=x^n$ 在 $[0,1]$ 上逐点收敛到「$x<1$ 时为 $0$、$x=1$ 时为 $1$」的阶梯函数，而 $\|f_n-f\|_{[0,1]}=1$，包始终在 $x\to1^-$ 处。

!!! abstract "定义 1.2（一致范数）"
    设 $f:S\to\mathbb{R}$ 有界，定义
    
    $$\|f\|_S=\sup\{|f(x)|:x\in S\},$$
    
    称为 $f$ 在 $S$ 上的**一致范数**（uniform norm），也称上确界范数；对 $K\subset S$，$\|f\|_K$ 表示在 $K$ 上取上确界。有界函数之差仍有界，故 $d(f,g)=\|f-g\|_S$ 是函数之间的一个距离。

!!! abstract "定理 1.1（一致收敛的范数刻画）"
    设有界函数 $f_n,f:S\to\mathbb{R}$。则 $f_n\rightrightarrows f$ 当且仅当 $\lim_{n\to\infty}\|f_n-f\|_S=0$。

??? note "证明"
    **要证**：$\|f_n-f\|_S\to0$ 与定义 1.1(ii) 的 $\varepsilon$-$N$ 说法互相蕴含。
    
    **已知**：$\|f_n-f\|_S$ 是集合 $\{|f_n(x)-f(x)|:x\in S\}$ 的上确界，故它是该集合的上界，且任何比它小的数都不是上界（确界的最小性）。
    
    **第一步（充分性）**：设 $n\ge N$ 时 $\|f_n-f\|_S<\varepsilon$。由上界性，对一切 $x\in S$ 有 $|f_n(x)-f(x)|\le\|f_n-f\|_S<\varepsilon$，这正是定义 1.1(ii)。
    
    **第二步（必要性）**：设 $f_n\rightrightarrows f$，给定 $\varepsilon>0$，取定义 1.1(ii) 中的 $N$。则对 $n\ge N$，$\varepsilon$ 是集合 $\{|f_n(x)-f(x)|:x\in S\}$ 的上界，故其上确界 $\le\varepsilon$，即 $\|f_n-f\|_S\le\varepsilon$。
    
    **结论**：两种说法等价，此后判断一致收敛一律化为「$\|f_n-f\|_S\to0$」。$\square$

!!! abstract "定理 1.2（一致 Cauchy 判据）"
    设有界函数 $f_n:S\to\mathbb{R}$ 满足：对每个 $\varepsilon>0$ 存在 $N$，使 $m,k\ge N$ 时 $\|f_m-f_k\|_S<\varepsilon$。则存在有界函数 $f:S\to\mathbb{R}$ 使 $f_n\rightrightarrows f$；反之，一致收敛的序列必满足该条件。

??? note "证明"
    **要证**：一致 Cauchy 列有有界的一致极限，且一致收敛序列是一致 Cauchy 列。
    
    **已知**：$\mathbb{R}$ 完备，即实 Cauchy 列必收敛；$|f_m(x)-f_k(x)|\le\|f_m-f_k\|_S$。
    
    **第一步（逐点造极限）**：固定 $x$。由上式，$\{f_n(x)\}$ 是实 Cauchy 列，故收敛；定义 $f(x)=\lim_{n\to\infty}f_n(x)$。
    
    **第二步（极限一致）**：给定 $\varepsilon>0$，取 $N$ 使 $m,k\ge N$ 时 $\|f_m-f_k\|_S<\varepsilon/2$。固定 $m\ge N$ 与 $x$，令 $k\to\infty$ 得 $|f_m(x)-f(x)|\le\varepsilon/2$；对 $x$ 取上确界得 $\|f_m-f\|_S\le\varepsilon/2<\varepsilon$，故 $f_n\rightrightarrows f$。
    
    **第三步（有界与反向）**：由 $|f(x)|\le|f_N(x)|+\varepsilon/2$ 知 $f$ 有界；反向由 $\|f_m-f_k\|_S\le\|f_m-f\|_S+\|f-f_k\|_S\to0$ 得到。
    
    **结论**：一致范数下的有界函数空间对 Cauchy 列封闭，这是后文 $C[a,b]$ 完备的雏形。$\square$

## 2. 一致收敛与极限交换

两个极限不能随便交换：对 $\frac{n}{n+k}$ 先 $k$ 后 $n$ 得 $0$，先 $n$ 后 $k$ 得 $1$。一致收敛的作用是给「先对 $n$ 取极限、再对 $x$ 取极限」发一张通行证；这张通行证对连续、积分、求导三种操作有效，而对求导还要额外假设导数一致收敛。

$$\lim_{n\to\infty}\lim_{k\to\infty}\frac{n}{n+k}=0,\qquad \lim_{k\to\infty}\lim_{n\to\infty}\frac{n}{n+k}=1.$$

!!! abstract "定理 2.1（一致收敛保持连续性）"
    设 $f_n:S\to\mathbb{R}$ 在 $S\subset\mathbb{R}$ 上连续（$n\in\mathbb{N}$），且 $f_n\rightrightarrows f$ 于 $S$，则 $f$ 在 $S$ 上连续。

??? note "证明"
    **要证**：对每个 $c\in S$ 与 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$。
    
    **已知**：$f_n\rightrightarrows f$；每个 $f_n$ 在 $c$ 连续；三角不等式。
    
    **第一步（拆成三段）**：对任意 $n$ 与 $x$，
    
    $$|f(x)-f(c)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(c)|+|f_n(c)-f(c)|.$$
    
    **第二步（压小外包项）**：给定 $\varepsilon>0$，取 $n$ 使 $\|f_n-f\|_S<\varepsilon/3$，则第一、三项对一切 $x$ 都小于 $\varepsilon/3$。
    
    **第三步（压小中项）**：固定这个 $n$，由 $f_n$ 在 $c$ 连续取 $\delta>0$，使 $|x-c|<\delta$ 时中间项 $<\varepsilon/3$。
    
    **结论**：三段相加得 $|f(x)-f(c)|<\varepsilon$，故 $f$ 连续。$\square$

逐点收敛没有这条性质：$f_n(x)=x^n$ 在 $[0,1]$ 上逐点收敛到的阶梯函数在 $x=1$ 处间断，而每个 $f_n$ 都连续。

!!! abstract "定理 2.2（积分与极限交换）"
    设 $f_n:[a,b]\to\mathbb{R}$ Riemann 可积且 $f_n\rightrightarrows f$ 于 $[a,b]$。则 $f$ Riemann 可积，且
    
    $$\lim_{n\to\infty}\int_a^b f_n=\int_a^b f.$$

??? note "证明"
    **要证**：$f$ 可积，且 $\big|\int_a^b(f_n-f)\big|\to0$。
    
    **已知**：Riemann 可积的 $\varepsilon$ 判据——$g$ 可积当且仅当对每个 $\varepsilon>0$ 存在分割 $P$ 使 $U(g,P)-L(g,P)<\varepsilon$；积分保序，且 $\big|\int_a^b g\big|\le\int_a^b|g|$。
    
    **第一步（$f$ 可积）**：取 $n$ 与分割 $P$，使 $\|f_n-f\|_{[a,b]}<\varepsilon/\big(3(b-a)\big)$ 且 $U(f_n,P)-L(f_n,P)<\varepsilon/3$。记 $\varepsilon'=\varepsilon/\big(3(b-a)\big)$，由 $f_n-\varepsilon'\le f\le f_n+\varepsilon'$ 得 $U(f,P)\le U(f_n,P)+\varepsilon/3$、$L(f,P)\ge L(f_n,P)-\varepsilon/3$，故 $U(f,P)-L(f,P)<\varepsilon$。
    
    **第二步（积分收敛）**：
    
    $$\left|\int_a^b f_n-\int_a^b f\right|\le\int_a^b|f_n-f|\le(b-a)\|f_n-f\|_{[a,b]}\to0.$$
    
    **结论**：$\lim_n\int_a^b f_n=\int_a^b\lim_n f_n$。$\square$

!!! abstract "定理 2.3（导数与极限交换）"
    设 $f_n:[a,b]\to\mathbb{R}$ 可微、$f_n'$ 连续，$f_n'\rightrightarrows g$ 于 $[a,b]$，且存在 $x_0\in[a,b]$ 使 $\{f_n(x_0)\}$ 收敛。则 $f_n\rightrightarrows f$ 于 $[a,b]$，$f$ 在 $(a,b)$ 上可微且 $f'=g$。

??? note "证明"
    **要证**：$f_n$ 一致收敛到某个可微函数 $f$，且 $f'=g$。
    
    **已知**：微积分基本定理 $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'$；定理 2.1 与定理 2.2。
    
    **第一步（一致 Cauchy）**：对任意 $m,k$ 与 $x$，
    
    $$|f_m(x)-f_k(x)|\le|f_m(x_0)-f_k(x_0)|+(b-a)\|f_m'-f_k'\|_{[a,b]},$$
    
    右端与 $x$ 无关且随 $m,k\to\infty$ 趋于 $0$，故 $\{f_n\}$ 一致 Cauchy。
    
    **第二步（写出极限）**：由定理 1.2 得 $f_n\rightrightarrows f$；对连续函数 $f_n'$ 用定理 2.2 交换积分，得 $f(x)=f(x_0)+\int_{x_0}^x g$。
    
    **第三步（求导）**：$g$ 连续（定理 2.1），故微积分基本定理给出 $f'(x)=g(x)$。
    
    **结论**：$(\lim_n f_n)'=\lim_n f_n'$，前提是导数序列一致收敛。$\square$

## 3. 幂级数

幂级数是最常见的函数列：部分和是多项式，收敛性完全由收敛半径决定，而半径内部每个紧子区间上都有一致收敛，于是定理 2.2、2.3 可以逐项使用。

!!! abstract "定义 3.1（幂级数与收敛半径）"
    称 $\sum_{k=0}^\infty c_k(x-a)^k$ 为以 $a$ 为中心的**幂级数**（power series）。令 $R=\limsup_{k\to\infty}|c_k|^{1/k}$，则 $\rho=1/R$（$R=0$ 时约定 $\rho=\infty$，$R=\infty$ 时约定 $\rho=0$）称为**收敛半径**：$|x-a|<\rho$ 时级数绝对收敛，$|x-a|>\rho$ 时通项不趋于 $0$、级数发散。

!!! abstract "定理 3.1（紧子区间上一致收敛）"
    设 $\sum c_k(x-a)^k$ 的收敛半径为 $\rho>0$，$S_n(x)=\sum_{k=0}^n c_k(x-a)^k$，$S(x)=\sum_{k=0}^\infty c_k(x-a)^k$。则对每个 $0<r<\rho$，$S_n\rightrightarrows S$ 于 $[a-r,a+r]$。

??? note "证明"
    **要证**：部分和在 $[a-r,a+r]$ 上一致收敛到 $S$。
    
    **已知**：Weierstrass 判别法——若 $|u_k(x)|\le M_k$ 且 $\sum M_k$ 收敛，则 $\sum u_k$ 一致收敛（对部分和用定理 1.2 的 Cauchy 判据即可）；由 $r<\rho$ 与根值判别法，$\sum|c_k|r^k$ 收敛。
    
    **第一步（逐项控住）**：对 $|x-a|\le r$ 有 $|c_k(x-a)^k|\le|c_k|r^k=:M_k$，且 $\sum M_k<\infty$。
    
    **第二步（一致 Cauchy）**：对 $n>m$ 与 $|x-a|\le r$，
    
    $$\Big|\sum_{k=m+1}^n c_k(x-a)^k\Big|\le\sum_{k=m+1}^n M_k,$$
    
    右端是收敛级数的尾段，随 $m,n\to\infty$ 一致趋于 $0$。
    
    **结论**：由定理 1.2，$S_n\rightrightarrows S$。$\square$

!!! abstract "定理 3.2（逐项求导与逐项积分）"
    设 $f(x)=\sum_{k=0}^\infty c_k(x-a)^k$ 的收敛半径为 $\rho>0$。则 $f$ 在 $(a-\rho,a+\rho)$ 上可微，且
    
    $$f'(x)=\sum_{k=1}^\infty k c_k(x-a)^{k-1},\qquad \int_a^x f(t)\,\mathrm{d}t=\sum_{k=0}^\infty\frac{c_k}{k+1}(x-a)^{k+1},$$
    
    两个新幂级数的收敛半径都是 $\rho$。

??? note "证明"
    **要证**：导数级数与积分级数的半径仍为 $\rho$，且 $f'$ 等于导数级数。
    
    **已知**：定理 2.3（导数交换）、定理 3.1（紧子区间一致收敛）；$k^{1/k}\to1$。
    
    **第一步（半径不变）**：$\limsup_k|k c_k|^{1/k}=\limsup_k|c_k|^{1/k}=1/\rho$，因为因子 $k^{1/k}\to1$；积分级数系数为 $c_k/(k+1)$，$(k+1)^{1/k}\to1$，半径同样不变。
    
    **第二步（导数交换）**：固定 $0<r<\rho$。部分和 $S_n$ 是多项式，$S_n'$ 在 $[a-r,a+r]$ 上一致收敛（定理 3.1），且 $S_n(a)\to f(a)$，故定理 2.3 给出 $f'=\lim_n S_n'$ 于 $(a-r,a+r)$。
    
    **第三步（积分交换）**：对 $[a,x]\subset[a-r,a+r]$ 用定理 2.2 即得积分公式。
    
    **结论**：幂级数可逐项求导、逐项积分且半径不变，反复求导知 $f$ 在收敛区间内无穷次可微。$\square$

以 $\sum_{k=0}^\infty x^k$ 为例，$\rho=1$、和函数为 $1/(1-x)$；逐项求导给出

$$\sum_{k=1}^\infty k x^{k-1}=\frac{1}{(1-x)^2},\qquad |x|<1,$$

与对 $1/(1-x)$ 直接求导的结果一致。

## 4. 度量空间

把距离的三条几何性质抽出来就得到度量空间：$\mathbb{R}^n$、任意集合上的离散度量、连续函数空间 $C[a,b]$ 都是它的成员，而前两节的收敛在 $(X,d)$ 中统一写成 $d(x_n,x)\to0$。

!!! abstract "定义 4.1（度量空间）"
    设 $X$ 为非空集合，$d:X\times X\to\mathbb{R}$ 对一切 $x,y,z\in X$ 满足：(i) $d(x,y)\ge0$；(ii) $d(x,y)=0$ 当且仅当 $x=y$；(iii) $d(x,y)=d(y,x)$；(iv) $d(x,z)\le d(x,y)+d(y,z)$（三角不等式）。则称 $(X,d)$ 为**度量空间**（metric space），$d$ 为**度量**，$d(x,y)$ 为 $x,y$ 的**距离**。

三个例子值得记住：$\mathbb{R}$ 上 $d(x,y)=|x-y|$；任意集合上的**离散度量** $d(x,y)=1$（$x\ne y$）、$d(x,x)=0$；$C[a,b]$ 上 $d(f,g)=\|f-g\|_{[a,b]}$，正是定义 1.2 的一致范数——「$C[a,b]$ 中按 $d$ 收敛」就是一致收敛。

!!! abstract "命题 4.1（欧氏度量）"
    对 $x,y\in\mathbb{R}^n$ 定义 $d(x,y)=\big(\sum_{k=1}^n(x_k-y_k)^2\big)^{1/2}$，则 $(\mathbb{R}^n,d)$ 是度量空间。

??? note "证明"
    **要证**：$d$ 满足定义 4.1 的四条，其中只有三角不等式需要 Cauchy–Schwarz 不等式。
    
    **已知**：Cauchy–Schwarz 不等式 $\big(\sum_k a_kb_k\big)^2\le\big(\sum_k a_k^2\big)\big(\sum_k b_k^2\big)$；$t\mapsto t^2$ 在 $[0,\infty)$ 上严格递增。
    
    **第一步（前三条）**：平方和 $\ge0$ 给出 (i)；$d(x,y)=0$ 迫使每个 $(x_k-y_k)^2=0$，即 $x=y$，反之 $x=y$ 时 $d=0$；(iii) 由 $(x_k-y_k)^2=(y_k-x_k)^2$ 得到。
    
    **第二步（三角不等式）**：记 $a_k=x_k-y_k$、$b_k=y_k-z_k$，由 Cauchy–Schwarz，
    
    $$d(x,z)^2=\sum_k(a_k+b_k)^2=d(x,y)^2+d(y,z)^2+2\sum_k a_kb_k\le\big(d(x,y)+d(y,z)\big)^2.$$
    
    **第三步（开方）**：由平方的单调性得 $d(x,z)\le d(x,y)+d(y,z)$。
    
    **结论**：$d$ 是 $\mathbb{R}^n$ 上的度量，称为**欧氏度量**（euclidean metric）。$\square$

## 5. 完备性与紧性

度量空间中「收敛」与「Cauchy」不再等价：$(0,1)$ 里的 $1/n$ 是 Cauchy 列却没有极限。完备性补上这个缺口；紧性把 $\mathbb{R}^n$ 中「有界闭」这一好性质推广为「每个开覆盖有有限子覆盖」，并保证连续函数取到最值。

!!! abstract "定义 5.1（Cauchy 列与完备）"
    设 $(X,d)$ 为度量空间。若对每个 $\varepsilon>0$ 存在 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon$，称 $\{x_n\}$ 为 **Cauchy 列**（Cauchy sequence）。若 $X$ 中每个 Cauchy 列都收敛于 $X$ 中的点，称 $(X,d)$ **完备**（complete）。称 $B(x,r)=\{y\in X:d(x,y)<r\}$ 为以 $x$ 为心、$r$ 为半径的**开球**（open ball）。

!!! abstract "定理 5.1（$\mathbb{R}^n$ 完备）"
    $\mathbb{R}^n$ 在欧氏度量下完备。

??? note "证明"
    **要证**：$\mathbb{R}^n$ 中每个 Cauchy 列都收敛于 $\mathbb{R}^n$ 中的点。
    
    **已知**：$\mathbb{R}$ 完备；$|x_k-y_k|\le d(x,y)\le\sum_{j=1}^n|x_j-y_j|$。
    
    **第一步（坐标 Cauchy）**：设 $\{x^{(m)}\}$ 是 $\mathbb{R}^n$ 的 Cauchy 列。由左边不等式，每个坐标序列 $\{x_k^{(m)}\}_m$ 是实 Cauchy 列。
    
    **第二步（坐标收敛）**：由 $\mathbb{R}$ 完备，$x_k^{(m)}\to y_k$；令 $y=(y_1,\dots,y_n)\in\mathbb{R}^n$。
    
    **第三步（回到整体）**：给定 $\varepsilon>0$，取 $N$ 使 $m\ge N$ 时每个坐标差 $<\varepsilon/n$，则右边不等式给出 $d(x^{(m)},y)<\varepsilon$。
    
    **结论**：$x^{(m)}\to y$，故 $\mathbb{R}^n$ 完备。$\square$

!!! abstract "定理 5.2（$C[a,b]$ 完备）"
    连续函数空间 $C[a,b]$ 在度量 $d(f,g)=\|f-g\|_{[a,b]}$ 下完备。

??? note "证明"
    **要证**：$C[a,b]$ 中每个 Cauchy 列都收敛到 $C[a,b]$ 中的函数。
    
    **已知**：定理 1.2（一致 Cauchy 列有有界的一致极限）、定理 2.1（一致极限保持连续）。
    
    **第一步（一致 Cauchy）**：设 $f_n$ 是 $C[a,b]$ 的 Cauchy 列，则 $\|f_m-f_k\|_{[a,b]}\to0$，即 $\{f_n\}$ 一致 Cauchy。
    
    **第二步（极限存在且连续）**：由定理 1.2 得 $f_n\rightrightarrows f$；每个 $f_n$ 连续，由定理 2.1 得 $f$ 连续，故 $f\in C[a,b]$，且 $d(f_n,f)=\|f_n-f\|_{[a,b]}\to0$。
    
    **结论**：$C[a,b]$ 完备。$\square$

这解释了为什么一致收敛是 $C[a,b]$ 上「正确」的收敛：完备性保证极限不会跑出连续函数之列，而逐点收敛没有这个保证。

!!! abstract "定义 5.2（紧集）"
    设 $(X,d)$ 为度量空间，$K\subset X$。若 $K$ 的每个开覆盖都有有限子覆盖，称 $K$ **紧**（compact）。度量空间中紧与**序列紧**等价：$K$ 中每个序列都有收敛于 $K$ 中某点的子列。

!!! abstract "定理 5.3（紧集的性质）"
    设 $K\subset X$ 紧。则 (i) $K$ 有界且闭；(ii) 若 $f:K\to\mathbb{R}$ 连续，则 $f(K)$ 紧，且 $f$ 在 $K$ 上取得最大值与最小值。特别地，$\mathbb{R}^n$ 中的紧集恰为有界闭集。

??? note "证明"
    **要证**：紧集有界且闭，且连续像紧、能取到极值。
    
    **已知**：紧性的开覆盖定义与序列紧刻画；开球 $B(p,r)=\{y:d(p,y)<r\}$。
    
    **第一步（有界）**：固定 $p\in X$，开球族 $\{B(p,j):j\in\mathbb{N}\}$ 覆盖 $K$，取有限子覆盖 $B(p,j_1),\dots,B(p,j_m)$，令 $J=\max_i j_i$，则 $K\subset B(p,J)$。
    
    **第二步（闭）**：设 $x\notin K$。对每个 $y\in K$ 令 $r_y=d(x,y)/2>0$，$\{B(y,r_y)\}$ 覆盖 $K$，取有限子覆盖 $B(y_1,r_{y_1}),\dots,B(y_m,r_{y_m})$，令 $r=\min_i r_{y_i}>0$。若 $z\in K\cap B(x,r)$，则 $z\in B(y_i,r_{y_i})$ 对某个 $i$ 成立，于是
    
    $$d(x,y_i)\le d(x,z)+d(z,y_i)<r+r_{y_i}\le2r_{y_i}=d(x,y_i),$$
    
    矛盾。故 $B(x,r)\cap K=\varnothing$，即 $x$ 是 $K^c$ 的内点。
    
    **第三步（连续像与极值）**：取 $x_n\in K$ 使 $f(x_n)\to\sup_K f$；由序列紧，有子列 $x_{n_j}\to x\in K$，连续性给出 $f(x)=\sup_K f$，对 $-f$ 用同一论证得最小值。
    
    **结论**：紧集上的连续函数自动有界并取到最值；由闭子集紧与 Bolzano–Weierstrass 定理可得 $\mathbb{R}^n$ 中有界闭集紧。$\square$

## 例题

!!! example "例 1（一致范数的一次计算）"
    设 $f_n(x)=\dfrac{nx+\sin(nx^2)}{n}$，$x\in[0,1]$，$f(x)=x$。判断 $f_n$ 是否一致收敛于 $f$。

??? note "解答"
    逐点极限是 $f$，因为 $f_n(x)-f(x)=\sin(nx^2)/n\to0$。按定理 1.1 估计一致范数：
    
    $$\|f_n-f\|_{[0,1]}=\sup_{x\in[0,1]}\frac{|\sin(nx^2)|}{n}\le\frac1n.$$
    
    于是 $\|f_n-f\|_{[0,1]}\to0$，由定理 1.1 得 $f_n\rightrightarrows f$ 于 $[0,1]$。$\square$

!!! example "例 2（部分和在哪里一致收敛）"
    设 $S_n(x)=\sum_{k=0}^n x^k$。证明 $S_n$ 在 $[-c,c]$（$0<c<1$）上一致收敛于 $1/(1-x)$，但在 $(-1,1)$ 上不一致收敛。

??? note "解答"
    尾项为
    
    $$R_n(x)=\frac{1}{1-x}-S_n(x)=\frac{x^{n+1}}{1-x}.$$
    
    在 $[-c,c]$ 上 $|R_n(x)|\le c^{n+1}/(1-c)\to0$，由定理 1.1 得一致收敛。在 $(-1,1)$ 上取 $x_n=1-\dfrac{1}{n+2}$，则 $x_n^{n+1}\to e^{-1}$ 而 $1-x_n=\dfrac{1}{n+2}$，故
    
    $$|R_n(x_n)|=(n+2)x_n^{n+1}\to\infty,$$
    
    一致范数无界，故不一致收敛。$\square$

## 习题

1. 设 $0<a<1$。证明 $f_n(x)=x^n$ 在 $[0,a]$ 上一致收敛于 $0$，但在 $[0,1]$ 上不一致收敛。
2. 证明离散度量是度量，并证明其中的 Cauchy 列从某一项起为常数列。
3. 用 Weierstrass 判别法（定理 3.1 证明中的工具）证明 $\sum_{k=1}^\infty 2^{-k}\sin(kx)$ 在 $\mathbb{R}$ 上一致收敛。

??? note "习题答案"
    **1.** 在 $[0,a]$ 上 $\|f_n\|_{[0,a]}=a^n\to0$，由定理 1.1 一致收敛。在 $[0,1]$ 上 $f_n(1)=1$，而对 $x<1$ 极限为 $0$；若一致收敛，则 $n\ge N$ 时 $\|f_n\|_{[0,1]}<1/2$，与 $f_n(1)=1$ 矛盾。
    
    **2.** 非负、同一、对称由定义直接验证；三角不等式分 $x=z$ 与 $x\ne z$：前者左端为 $0$，后者右端至少为 $1$，均成立。若 $\{x_n\}$ 是 Cauchy 列，取 $\varepsilon=1$ 得 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<1$，故 $x_m=x_n$，即序列从第 $N$ 项起为常数列，因而收敛。
    
    **3.** 对每个 $k$ 与每个 $x$ 有 $|2^{-k}\sin(kx)|\le2^{-k}$，且 $\sum_{k=1}^\infty 2^{-k}=1$ 收敛，故由 Weierstrass 判别法，该级数在 $\mathbb{R}$ 上一致收敛。

## 相关页面

- 先修：[实数、序列与级数](lebl-reals-sequences.md)——逐点收敛就是对每个 $x$ 用一次 $\varepsilon$-$N$ 定义。
- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)——映射、函数与可数集是全页构造的语言。
- 延伸：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)——$\|\cdot\|_S$ 是函数空间上的范数，矩阵范数用同一套公理。
- 延伸：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)——最佳一致逼近用 sup 范数度量误差，与一致收敛是同一把尺子。
- 延伸：[解析函数的级数表示](../math-physics/series.md)——收敛半径与逐项求导在复变函数中的对应版本。
- 上级：[数学](../index.md)。

## 教材出处

教材：*Basic Analysis I*（Lebl，版本 6.3），第 6 章 “Sequences of Functions”（§6.1 逐点与一致收敛、§6.2 极限交换与幂级数），PDF p.227–254。
同书第 7 章 “Metric Spaces”（§7.1 度量空间、§7.4 完备性与紧性），PDF p.255–300。

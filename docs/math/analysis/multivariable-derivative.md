# 映射的微分

函数可微时，微分是一个数；映射可微时，微分是一个线性映射，在一小段邻域内充当整体的一阶近似。以下 $\langle\cdot,\cdot\rangle$ 与 $\lvert\cdot\rvert$ 分别表示 $\mathbb{R}^n$（或 $\mathbb{R}^m$）的标准内积与欧氏范数，$e_1,\dots,e_n$ 是标准基，$\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$ 表示线性映射全体；本页先给线性映射定出大小，再由链式法则、拟微分中值定理、逆映射与隐映射定理回答微分把映射决定到什么程度，最后落到约束曲面上的 Lagrange 乘子法。

!!! tip "前置与后续"
    前置：$\mathbb{R}^n$ 的范数、开集、紧致性、连通性与压缩映射原理见[度量空间上的连续函数](metric-spaces.md)，一致连续与极限交换见[连续性与收敛性](continuity-convergence.md)，线性映射、矩阵表示与可逆性见[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)。
    后续：重积分的换元公式使用 Jacobi 行列式，见[重积分与场论公式](../calculus/multiple-integrals.md)；把微分当作迭代的线性化来解方程，见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 线性映射与算子范数

余项 $o(\lvert h\rvert)$ 只有在能估计线性映射 $A$ 的大小时才有统一含义。算子范数把 $\lvert Ax\rvert$ 在单位球面上的最大值取出，给出的正是使 $\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 对一切 $x$ 成立的最小常数。

!!! abstract "定义 1.1（算子范数）"
    设 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$，令
    
    $$ \lVert A\rVert=\sup_{\lvert x\rvert=1}\lvert Ax\rvert=\sup_{x\ne0}\frac{\lvert Ax\rvert}{\lvert x\rvert}. $$
    
    称 $\lVert A\rVert$ 为 $A$ 的**算子范数**；它是最小的 $c\ge0$，使 $\lvert Ax\rvert\le c\lvert x\rvert$ 对一切 $x$ 成立。

这个上确界把一个线性映射压成一个常数，也把逐点估计变成了一致估计。

!!! abstract "定理 1.1（范数有限且被取到）"
    设 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$，则 $\lVert A\rVert<+\infty$，且存在单位向量 $u$ 使 $\lVert A\rVert=\lvert Au\rvert$；从而 $\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 对一切 $x$ 成立。

??? note "证明"
    **要证**：$\lvert Ax\rvert$ 在单位球面 $S^{n-1}=\{x:\lvert x\rvert=1\}$ 上取到最大值，且此最大值是诸常数 $c$ 中最小的。
    
    **已知**：$A$ 线性，在标准基下的矩阵元为 $a_{ij}$；$S^{n-1}$ 是 $\mathbb{R}^n$ 的有界闭集，故为紧集；紧集上的连续函数取到最大值（见[度量空间上的连续函数](metric-spaces.md)）。
    
    **第一步（先给出界）**：由 Cauchy–Schwarz，$\lvert(Ax)_i\rvert\le\big(\sum_j a_{ij}^2\big)^{1/2}\lvert x\rvert$，故 $\lvert Ax\rvert\le C\lvert x\rvert$，其中 $C=\big(\sum_{i,j}a_{ij}^2\big)^{1/2}<+\infty$；于是 $x\mapsto\lvert Ax\rvert$ 连续。
    
    **第二步（紧集上取最大）**：$S^{n-1}$ 非空且是紧集，故最大值在某个单位向量 $u$ 处取到；由齐次性，$\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 从单位球面推到一切 $x$。
    
    **第三步（最小性）**：若 $\lvert Ax\rvert\le c\lvert x\rvert$ 对一切 $x$ 成立，则单位球面上也有 $\lvert Ax\rvert\le c$，故 $\lVert A\rVert\le c$。
    
    **结论**：范数有限且被取到，并且是逐点不等式中的最优常数；后续每处 $o(\lvert h\rvert)$ 估计所用的正是这种一致性。$\square$

## 2. 可微映射与链式法则

微分的定义只把一维中「导数乘 $h$」换成线性映射 $A$ 作用在 $h$ 上。改动虽小，问题却分成两半：先要判断这个线性映射是否存在，再要计算复合映射的微分。

!!! abstract "定义 2.1（可微映射与微分）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}^m$，$x_0\in M$。若存在 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$ 使
    
    $$ f(x_0+h)=f(x_0)+Ah+r(h),\qquad \lim_{h\to0}\frac{\lvert r(h)\rvert}{\lvert h\rvert}=0, $$
    
    则称 $f$ 在 $x_0$ **可微**，$A$ 称为 $f$ 在 $x_0$ 的**微分**，记作 $df(x_0)$ 或 $df_{x_0}$；这样的 $A$ 若存在则唯一，且可微映射在 $x_0$ 连续。若 $f$ 在 $M$ 上处处可微且 $x\mapsto df(x)$ 连续，就称 $f$ 是 $C^1$ 映射。

??? note "证明"
    **要证**：满足定义 2.1 的 $A$ 唯一，且 $f$ 在 $x_0$ 连续。
    
    **已知**：定义 2.1；定理 1.1。
    
    **第一步（唯一性）**：若 $A,B$ 都满足定义，则 $(A-B)h=o(\lvert h\rvert)$。取 $h=tu$、$\lvert u\rvert=1$，令 $t\to0^+$，得 $(A-B)u=0$，故 $A=B$。
    
    **第二步（连续性）**：$\lvert f(x_0+h)-f(x_0)\rvert\le\lVert A\rVert\lvert h\rvert+\lvert r(h)\rvert\to0$。
    
    **结论**：微分唯一，可微映射连续。$\square$

这里 $df(x_0)$ 是 $f$ 在 $x_0$ 的最佳线性逼近；一维时它只是乘以一个数，现在它可以是任意线性映射，$C^1$ 则要求这个逼近随基点连续变化。

!!! abstract "定义 2.2（偏导数与梯度）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}$，$x_0\in M$，$j=1,\dots,n$。若极限
    
    $$ \partial_j f(x_0)=\lim_{t\to0}\frac{f(x_0+te_j)-f(x_0)}{t} $$
    
    存在，则称它为 $f$ 在 $x_0$ 的**偏导数**。对 $f=(f_1,\dots,f_m):M\to\mathbb{R}^m$，$\partial_j f_i$ 指分量 $f_i$ 的偏导数；当 $m=1$ 时记 $\nabla f(x_0)=\sum_{j=1}^n\partial_j f(x_0)e_j$，称为 $f$ 在 $x_0$ 的**梯度**。

偏导数只沿坐标轴取极限，不能单独保证可微；梯度则把各坐标方向的变化率合成一个向量。

!!! abstract "定理 2.1（链式法则）"
    设 $M\subseteq\mathbb{R}^n$、$N\subseteq\mathbb{R}^m$ 是开集，$f:M\to N$ 在 $x_0$ 可微，$g:N\to\mathbb{R}^k$ 在 $y_0=f(x_0)$ 可微。则 $g\circ f$ 在 $x_0$ 可微，且 $d(g\circ f)(x_0)=dg(y_0)\circ df(x_0)$。

??? note "证明"
    **要证**：$g\circ f$ 在 $x_0$ 可微，且微分为 $dg(y_0)\circ df(x_0)$。
    
    **已知**：记 $A=df(x_0)$、$B=dg(y_0)$，则 $f(x_0+h)=f(x_0)+Ah+r(h)$ 与 $g(y_0+k)=g(y_0)+Bk+s(k)$，其中 $\lvert r(h)\rvert=o(\lvert h\rvert)$、$\lvert s(k)\rvert=o(\lvert k\rvert)$；定理 1.1。
    
    **第一步（代入复合）**：取 $k=f(x_0+h)-f(x_0)=Ah+r(h)$，得 $g(f(x_0+h))-g(f(x_0))=BAh+Br(h)+s(k)$。
    
    **第二步（估计余项）**：$\lvert Br(h)\rvert\le\lVert B\rVert\lvert r(h)\rvert=o(\lvert h\rvert)$；又 $\lvert k\rvert\le(\lVert A\rVert+1)\lvert h\rvert$（$h$ 充分小时），故 $s(k)=o(\lvert k\rvert)=o(\lvert h\rvert)$。
    
    **结论**：$g\circ f(x_0+h)-g\circ f(x_0)=BAh+o(\lvert h\rvert)$，故 $d(g\circ f)(x_0)=BA$。$\square$

!!! abstract "定理 2.2（分量刻画与 Jacobi 矩阵）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f=(f_1,\dots,f_m):M\to\mathbb{R}^m$，$x_0\in M$。则 $f$ 在 $x_0$ 可微当且仅当每个分量 $f_i$ 在 $x_0$ 可微，此时 $df(x_0)h=(df_1(x_0)h,\dots,df_m(x_0)h)$。若 $f$ 在 $x_0$ 可微，则偏导数 $\partial_j f_i(x_0)$ 都存在，且 $df(x_0)h=J_f(x_0)h$，其中 $J_f(x_0)=\big(\partial_j f_i(x_0)\big)_{m\times n}$ 是 Jacobi 矩阵。若 $f$ 在 $M$ 上处处可微，则 $f$ 是 $C^1$ 映射当且仅当全部偏导数 $\partial_j f_i$ 在 $M$ 上连续。

??? note "证明"
    **要证**：上述分量刻画、Jacobi 表示与 $C^1$ 判据。
    
    **已知**：定义 2.1、定理 1.1、定理 2.1；投影 $\pi_i:\mathbb{R}^m\to\mathbb{R}$ 是线性映射（微分为自身）。
    
    **第一步（分量）**：若 $f$ 可微，则 $f_i=\pi_i\circ f$ 可微，且 $df_i(x_0)=\pi_i\circ df(x_0)$，即 $df(x_0)h$ 的第 $i$ 个分量是 $df_i(x_0)h$。反之，若每个 $f_i$ 可微，令 $A_i=df_i(x_0)$、$Ah=(A_1h,\dots,A_mh)$，则余项 $r(h)=(r_1(h),\dots,r_m(h))$ 满足 $\lvert r(h)\rvert\le\sqrt m\max_i\lvert r_i(h)\rvert=o(\lvert h\rvert)$，故 $f$ 可微且 $df(x_0)=A$。
    
    **第二步（偏导与 Jacobi）**：取 $h=te_j$，由定义 2.1 得 $f_i(x_0+te_j)-f_i(x_0)=t\,df_i(x_0)e_j+o(\lvert t\rvert)$，除以 $t$ 并令 $t\to0$ 得 $\partial_j f_i(x_0)=df_i(x_0)e_j$。于是 $df(x_0)h=\sum_j h_j\,df(x_0)e_j=J_f(x_0)h$。
    
    **第三步（$C^1$ 判据）**：在标准基下，矩阵的算子范数与元素的最大绝对值等价：$\max_{i,j}\lvert a_{ij}\rvert\le\lVert A\rVert\le\sqrt{mn}\max_{i,j}\lvert a_{ij}\rvert$（上界由 Cauchy–Schwarz）。故 $x\mapsto df(x)$ 连续当且仅当每个 $\partial_j f_i$ 连续。
    
    **结论**：分量可微等价于映射可微；Jacobi 矩阵给出微分在标准基下的坐标；$C^1$ 可由偏导数的连续性检验。$\square$

## 3. 方向导数与梯度

偏导数只沿坐标轴取极限，方向导数则对每个单位方向取极限。可微时所有方向导数都由同一个线性映射给出；反过来不成立，方向导数存在并不保证可微。

!!! abstract "定义 3.1（方向导数）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}^m$，$x_0\in M$，$v$ 是单位向量。若极限
    
    $$ \partial_v f(x_0)=\lim_{t\to0}\frac{f(x_0+tv)-f(x_0)}{t} $$
    
    存在，则称它为 $f$ 在 $x_0$ 沿 $v$ 的**方向导数**。

方向导数只看沿一条直线的变化；它比偏导数多覆盖了方向，但仍不要求 $f$ 在邻域内有统一的一阶近似。

!!! abstract "命题 3.1（可微由方向导数读出）"
    若 $f$ 在 $x_0$ 可微，则对每个单位向量 $v$ 有 $\partial_v f(x_0)=df(x_0)v$；特别地 $\partial_{-v}f(x_0)=-\partial_v f(x_0)$。

??? note "证明"
    **要证**：方向导数存在，并且等于 $df(x_0)v$。
    
    **已知**：$f$ 在 $x_0$ 可微；定理 2.1；$\gamma(t)=x_0+tv$ 在 $0$ 的微分为 $d\gamma(0)s=sv$。
    
    **第一步（对复合用链式法则）**：$t\mapsto f(x_0+tv)$ 是 $f\circ\gamma$，由定理 2.1 在 $t=0$ 可微，微分为 $df(x_0)\circ d\gamma(0)$。
    
    **第二步（读出数值）**：$d\gamma(0)s=sv$，故 $\frac{d}{dt}\big|_{t=0}f(x_0+tv)=df(x_0)v$，即 $\partial_v f(x_0)=df(x_0)v$。
    
    **结论**：方向导数由微分唯一决定；若 $\partial_{-v}f(x_0)\ne-\partial_v f(x_0)$，则 $f$ 在该点不可微。$\square$

反过来不成立：$f(x,y)=\dfrac{x^2y}{x^4+y^2}$（$(x,y)\ne(0,0)$，$f(0,0)=0$）在原点沿每个单位方向 $v=(a,b)$ 的方向导数存在（$b\ne0$ 时等于 $a^2/b$，$b=0$ 时为 $0$），但沿 $y=kx^2$（$k\ne0$）有 $f(x,kx^2)=\dfrac{k}{1+k^2}$，它随 $k$ 变化，故 $f$ 在原点不连续、不可微。

!!! abstract "命题 3.2（微分与梯度）"
    设 $f:M\to\mathbb{R}$ 在 $x_0$ 可微，则对一切 $v\in\mathbb{R}^n$ 有 $df(x_0)v=\langle\nabla f(x_0),v\rangle$，且 $\lVert df(x_0)\rVert=\lvert\nabla f(x_0)\rvert$。

??? note "证明"
    **要证**：微分与梯度的内积相等，且微分范数等于梯度长度。
    
    **已知**：定义 2.2、定理 2.2；Cauchy–Schwarz。
    
    **第一步（矩阵表示）**：由定理 2.2，$df(x_0)v=J_f(x_0)v=\sum_{j=1}^n\partial_j f(x_0)v_j=\langle\nabla f(x_0),v\rangle$。
    
    **第二步（范数）**：对单位 $v$，由 Cauchy–Schwarz 有 $\lvert df(x_0)v\rvert\le\lvert\nabla f(x_0)\rvert$；若 $\nabla f(x_0)\ne0$，取 $v=\nabla f(x_0)/\lvert\nabla f(x_0)\rvert$ 得等号，若 $\nabla f(x_0)=0$ 则两边为零。故 $\lVert df(x_0)\rVert=\lvert\nabla f(x_0)\rvert$。
    
    **结论**：微分在 $m=1$ 时是与梯度作内积，其范数就是梯度长度。$\square$

## 4. 拟微分中值定理

一维的中值定理是等式，对映射一般失效；能保留的是用 $\lVert df\rVert$ 控制差的不等式，代价是要求定义域凸。

!!! abstract "定义 4.1（凸集）"
    $C\subseteq\mathbb{R}^n$ 称为**凸集**，是指对任意 $x,y\in C$ 与 $t\in[0,1]$ 都有 $(1-t)x+ty\in C$。

凸性保证任意两点的线段留在定义域内，这是把逐点估计升级为整体估计的几何前提。

!!! abstract "定理 4.1（拟微分中值定理）"
    设 $M\subseteq\mathbb{R}^n$ 是开凸集，$f:M\to\mathbb{R}^m$ 在 $M$ 上可微。则对任意 $x,y\in M$ 有
    
    $$ \lvert f(y)-f(x)\rvert\le\sup_{0\le t\le1}\lVert df((1-t)x+ty)\rVert\cdot\lvert y-x\rvert. $$
    
    特别地，若 $\lVert df(z)\rVert\le L$ 对一切 $z\in M$ 成立，则 $\lvert f(y)-f(x)\rvert\le L\lvert y-x\rvert$，即 $f$ 是以 $L$ 为常数的 Lipschitz 映射。

??? note "证明"
    **要证**：向量值的差被微分范数的上界控制。
    
    **已知**：$M$ 凸，故线段 $[x,y]$ 落在 $M$ 内；$f$ 在 $M$ 上可微；一元中值定理（见[导数与中值定理](../calculus/single-variable-differential-derivative.md)）可用于 $[0,1]$ 上连续、在 $(0,1)$ 可导的实值函数；定理 2.1。
    
    **第一步（投影成一元实值函数）**：设 $z=f(y)-f(x)\ne0$，令 $\varphi(t)=\langle z,f((1-t)x+ty)\rangle$。则 $\varphi$ 在 $[0,1]$ 连续、在 $(0,1)$ 可导，且 $\varphi(1)-\varphi(0)=\langle z,z\rangle=\lvert z\rvert^2$。
    
    **第二步（一元中值定理）**：存在 $\tau\in(0,1)$ 使 $\lvert z\rvert^2=\varphi'(\tau)$，而链式法则给出 $\varphi'(\tau)=\big\langle z,\,df((1-\tau)x+\tau y)(y-x)\big\rangle\le\lvert z\rvert\cdot\lVert df((1-\tau)x+\tau y)\rVert\cdot\lvert y-x\rvert$。
    
    **第三步（约去 $\lvert z\rvert$）**：$z\ne0$ 时两边除以 $\lvert z\rvert$ 并把右端换成上确界，即得所证不等式；$z=0$ 时结论平凡。
    
    **结论**：映射的中值定理只剩下不等式，但它把局部有界变成整体 Lipschitz 控制。$\square$

!!! abstract "推论 4.1（微分恒零则局部常值）"
    设 $M\subseteq\mathbb{R}^n$ 是开集（不必凸），$f:M\to\mathbb{R}^m$ 可微且 $df(z)=0$ 对一切 $z\in M$ 成立。则 $f$ 在 $M$ 的每个连通分支上为常值。

??? note "证明"
    **要证**：$M$ 的任一连通分支上 $f$ 恒为常数。
    
    **已知**：$df\equiv0$；$M$ 开，故每点有含于 $M$ 的开球；球是凸集，定理 4.1 可用；$f$ 可微故连续；连通集合中既开又闭的子集只有空集与自身。
    
    **第一步（球上常值）**：任给 $x_*\in M$，取 $\rho>0$ 使 $B_\rho(x_*)\subseteq M$。球是凸集，$df$ 在其上恒为零，由定理 4.1 得 $f$ 在 $B_\rho(x_*)$ 上是常数。
    
    **第二步（用水平集切连通分支）**：取 $M$ 的连通分支 $C$，固定 $x_*\in C$，令 $E=\{x\in C:f(x)=f(x_*)\}$。它非空；由第一步它在 $C$ 中开；又 $E=f^{-1}\big(\{f(x_*)\}\big)\cap C$ 是闭集与 $C$ 之交，故在 $C$ 中闭。$C$ 连通而 $E$ 既开又闭且非空，故 $E=C$。
    
    **结论**：在 $df\equiv0$ 时，凸性可由「开集 + 连通」代替，代价是逐分支叙述；一般的拟微分中值定理仍需要凸性。$\square$

## 5. 逆映射定理与隐映射定理

线性映射可逆等价于它是双射；对 $C^1$ 映射，$df(x_0)$ 可逆只保证**局部**双射，但这已足够把方程解出来。逆映射定理把压缩映射原理用在解方程上，隐映射定理把它套在补全的映射 $(x,y)\mapsto(x,f(x,y))$ 上。

!!! abstract "定理 5.1（逆映射定理）"
    设 $U\subseteq\mathbb{R}^n$ 是开集，$f:U\to\mathbb{R}^n$ 是 $C^1$ 映射，$x_0\in U$ 且 $df(x_0)$ 可逆。则存在 $x_0$ 的开邻域 $U_0\subseteq U$，使 $V=f(U_0)$ 是开集、$f|_{U_0}:U_0\to V$ 是双射，其逆 $g:V\to U_0$ 是 $C^1$ 映射且
    
    $$ dg(y)=\big(df(g(y))\big)^{-1},\qquad J_g(y)=\big(J_f(g(y))\big)^{-1}. $$

??? note "证明"
    **要证**：$f$ 在 $x_0$ 附近是双射、逆映射 $C^1$，且逆的微分是原微分的逆。
    
    **已知**：$f$ 是 $C^1$，故 $x\mapsto df(x)$ 连续；$df(x_0)$ 可逆；可逆线性映射的集合是开集（[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)）；压缩映射原理（[度量空间上的连续函数](metric-spaces.md)）；定理 4.1。
    
    **第一步（化归到标准形）**：令 $\Phi(y)=\big(df(x_0)\big)^{-1}\big(f(x_0+y)-f(x_0)\big)$，则 $\Phi(0)=0$、$d\Phi(0)=I_n$，且 $f$ 与 $\Phi$ 同时满足或同时不满足结论，故不妨设 $x_0=0$、$f(0)=0$、$df(0)=I_n$。
    
    **第二步（解方程变成求不动点）**：方程 $f(x)=y$ 等价于 $x=T_y(x)$，其中 $T_y(x)=x+y-f(x)$，$dT_y(x)=I_n-df(x)$。由 $df$ 的连续性，取 $r>0$ 足够小，使闭球 $\overline{B_r(0)}$ 含于定义域且 $\lvert x\rvert\le r$ 时 $\lVert I_n-df(x)\rVert\le1/2$ 且 $df(x)$ 可逆；当 $\lvert y\rvert\le r/2$ 时定理 4.1 给出 $\lvert T_y(x)\rvert\le\lvert y\rvert+\frac12\lvert x\rvert\le r$ 与 $\lvert T_y(x)-T_y(x')\rvert\le\frac12\lvert x-x'\rvert$，即 $T_y$ 把闭球 $\overline{B_r(0)}$ 映入自身且是压缩映射。压缩映射原理给出唯一的 $x=g(y)\in\overline{B_r(0)}$ 使 $f(g(y))=y$。
    
    **第三步（单射、开映射与连续性）**：把定理 4.1 用于 $x\mapsto f(x)-x$（它在球上的微分范数不超过 $1/2$），得 $\lvert f(x)-f(x')\rvert\ge\frac12\lvert x-x'\rvert$，故 $f$ 在 $U_0=B_r(0)$ 上单射、$g$ 连续且 $\lvert g(y)-g(y')\rvert\le2\lvert y-y'\rvert$；在每点重复第二步的局部论证即知 $f$ 是开映射，$V=f(U_0)$ 是开集。
    
    **第四步（微分公式）**：由 $f(g(y))=y$ 与 $f$ 可微，$df(g(y))(g(y+k)-g(y))=k+o(\lvert k\rvert)$；$g$ 的 Lipschitz 性保证余项仍为 $o(\lvert k\rvert)$，取逆得 $g(y+k)-g(y)=\big(df(g(y))\big)^{-1}k+o(\lvert k\rvert)$，故 $dg(y)=\big(df(g(y))\big)^{-1}$。又 $y\mapsto df(g(y))$ 连续，可逆映射求逆连续，故 $dg$ 连续，$g$ 是 $C^1$。
    
    **结论**：局部可逆、逆映射 $C^1$，而逆的微分完全由链式法则决定。$\square$

!!! abstract "定理 5.2（隐映射定理）"
    设 $W\subseteq\mathbb{R}^n\times\mathbb{R}^m$ 是开集，$f:W\to\mathbb{R}^m$ 是 $C^1$ 映射，$(x_0,y_0)\in W$，$f(x_0,y_0)=0$，且对第二个变量的偏微分 $d_yf(x_0,y_0)$ 可逆；这里 $d_xf$、$d_yf$ 分别表示对两块变量取的微分。则存在 $x_0$ 的开邻域 $X$ 与唯一的 $C^1$ 映射 $\varphi:X\to\mathbb{R}^m$，使 $\varphi(x_0)=y_0$ 且 $f\big(x,\varphi(x)\big)=0$（$x\in X$）；并且
    
    $$ d\varphi(x)=-\big(d_yf(x,\varphi(x))\big)^{-1}\circ d_xf(x,\varphi(x)). $$

??? note "证明"
    **要证**：方程 $f(x,y)=0$ 局部唯一地解出 $y=\varphi(x)$，并给出 $\varphi$ 的微分。
    
    **已知**：$f$ 是 $C^1$，$d_yf(x_0,y_0)$ 可逆；定理 5.1（逆映射定理）与定理 2.1（链式法则）。
    
    **第一步（补成方阵映射）**：令 $F(x,y)=\big(x,f(x,y)\big)$。则 $F$ 是 $C^1$，且
    
    $$ dF(x_0,y_0)=\begin{pmatrix}I_n&0\\ d_xf&d_yf\end{pmatrix} $$
    
    可逆（分块三角，两个对角块均可逆）；由定理 5.1，$F$ 在 $(x_0,y_0)$ 的某邻域 $U_0$ 上是到开集 $V$ 的双射。记其逆为 $F^{-1}(u,v)=\big(u,\theta(u,v)\big)$，取 $X=\{x:(x,0)\in V\}$，它是 $x_0$ 的开邻域。
    
    **第二步（切一块当解映射）**：令 $\varphi(x)=\theta(x,0)$。由 $F\big(x,\varphi(x)\big)=(x,0)$ 得 $f\big(x,\varphi(x)\big)=0$；又 $F$ 在所论邻域内单射，故满足 $f(x,y)=0$ 的 $y$ 必为 $\varphi(x)$，唯一性成立。$\varphi$ 是 $C^1$ 映射的复合。
    
    **第三步（求微分）**：对 $f\big(x,\varphi(x)\big)=0$ 用链式法则，得 $d_xf+d_yf\circ d\varphi=0$（均在 $(x,\varphi(x))$ 处取值），故 $d\varphi=-\big(d_yf\big)^{-1}d_xf$。
    
    **结论**：隐映射的微分不需要逆映射本身，$-\big(d_yf\big)^{-1}d_xf$ 就是全部信息。$\square$

## 6. 秩定理与条件极值

逆映射定理处理方阵满秩，隐映射定理把方程组的解集局部写成图像。若 $df$ 的秩在邻域内恒为 $r$，二者统一为局部标准形；对隐映射定理给出的解集（即约束曲面），极值条件只需在切空间上写出。

!!! abstract "定理（秩定理）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}^m$ 是 $C^1$ 映射，$df(z)$ 的秩在 $M$ 上恒等于 $r$（$0\le r\le\min(m,n)$），$x_0\in M$。则存在 $x_0$ 的邻域 $U$、$f(x_0)$ 的邻域 $V$，以及 $C^1$ 双射 $\varphi:U\to\varphi(U)$、$\psi:V\to\psi(V)$（其逆也 $C^1$），使 $f(U)\subseteq V$ 且
    
    $$ \psi\circ f\circ\varphi^{-1}(u_1,\dots,u_n)=(u_1,\dots,u_r,0,\dots,0) $$
    
    在 $\varphi(U)$ 上成立。

这是局部标准形：$r=m=n$ 时 $f$ 局部可逆，$r=0$ 时 $f$ 局部常值，居中的情形是到 $\mathbb{R}^r$ 的投影；定理的份量在秩恒定，满秩本身在邻域内自动保持。

!!! abstract "定义 6.1（约束曲面与切空间）"
    设 $W\subseteq\mathbb{R}^n$ 是开集，$G=(g_1,\dots,g_m):W\to\mathbb{R}^m$ 是 $C^1$ 映射，$M=\{x\in W:G(x)=0\}$，$x_0\in M$，且 $dG(x_0)$ 的秩为 $m$（于是 $m\le n$）。称 $M$ 在 $x_0$ 附近是 $n-m$ 维**约束曲面**，它在 $x_0$ 的**切空间**为
    
    $$ T_{x_0}M=\{v\in\mathbb{R}^n:dG(x_0)v=0\}=\{v:\langle\nabla g_i(x_0),v\rangle=0,\ i=1,\dots,m\}. $$
    
    由 $dG(x_0)$ 的秩为 $m$，$\nabla g_1(x_0),\dots,\nabla g_m(x_0)$ 线性无关，故 $T_{x_0}M$ 是 $n-m$ 维子空间。

切空间是对约束作一阶线性化得到的子空间；满秩条件保证它确有维数 $n-m$，并使 $M$ 局部可写成图像（定理 5.2）。

!!! abstract "定理 6.1（Lagrange 乘子法）"
    在定义 6.1 的记号下，设 $f:W\to\mathbb{R}$ 是 $C^1$ 函数，$x_0\in M$ 是 $f|_M$ 的局部极值点。则存在 $\lambda=(\lambda_1,\dots,\lambda_m)\in\mathbb{R}^m$ 使
    
    $$ \nabla f(x_0)=\sum_{i=1}^m\lambda_i\nabla g_i(x_0), $$
    
    即 $x_0$ 是 $L(x,\lambda)=f(x)-\sum_{i=1}^m\lambda_i g_i(x)$ 关于 $x$ 的驻点。

??? note "证明"
    **要证**：极值点处 $\nabla f(x_0)$ 落在约束梯度的张成空间里。
    
    **已知**：$dG(x_0)$ 的秩为 $m$，故 $\nabla g_1(x_0),\dots,\nabla g_m(x_0)$ 线性无关；定理 5.2、定理 2.1、命题 3.2；$x_0$ 是 $f|_M$ 的局部极值点。
    
    **第一步（把曲面局部参数化）**：重排坐标，把 $x_0$ 写成 $(u_0,w_0)\in\mathbb{R}^{n-m}\times\mathbb{R}^m$，使 $G$ 对 $w$ 的偏微分 $d_wG(x_0)$ 可逆。由定理 5.2，存在 $u_0$ 的邻域 $\Omega\subseteq\mathbb{R}^{n-m}$ 与 $C^1$ 映射 $\Phi:\Omega\to\mathbb{R}^n$，满足 $\Phi(u_0)=x_0$ 且 $G(\Phi(u))=0$；对后者求导得 $dG(\Phi(u))d\Phi(u)=0$，故 $d\Phi(u_0)$ 的像含于 $dG(x_0)$ 的核，即 $T_{x_0}M$。由定理 5.2 的构造，$\Phi(u)$ 的前 $n-m$ 个分量就是 $u$，故 $d\Phi(u_0)$ 的秩为 $n-m$，于是像与 $T_{x_0}M$ 相等。
    
    **第二步（限制后取极值）**：$f\circ\Phi$ 在 $u_0$ 取局部极值，故 $d(f\circ\Phi)(u_0)=0$；由链式法则 $df(x_0)d\Phi(u_0)=0$，即 $df(x_0)$ 在 $T_{x_0}M$ 上恒为零。
    
    **第三步（取正交补）**：由命题 3.2，$df(x_0)v=\langle\nabla f(x_0),v\rangle$，故 $\nabla f(x_0)\perp T_{x_0}M$。而 $T_{x_0}M=\bigcap_{i=1}^m\nabla g_i(x_0)^\perp$，其正交补恰为 $\nabla g_1(x_0),\dots,\nabla g_m(x_0)$ 的张成空间，于是 $\nabla f(x_0)=\sum_i\lambda_i\nabla g_i(x_0)$，$L$ 的驻点条件成立。
    
    **结论**：极值点必是 $L$ 的驻点；乘子把约束吸收进目标函数。$\square$

## 例题

!!! example "例 1.1（极坐标的 Jacobi 行列式）"
    设 $f(r,\theta)=(r\cos\theta,r\sin\theta)$，定义域取 $r>0$。求 $df$ 与 Jacobi 行列式，并说明 $(r,\theta)$ 为何在每点附近都能作为坐标。

??? note "解答"
    **解**：$\partial_r f=(\cos\theta,\sin\theta)$，$\partial_\theta f=(-r\sin\theta,r\cos\theta)$，故
    
    $$ J_f(r,\theta)=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix},\qquad \det J_f(r,\theta)=r>0. $$
    
    由定理 5.1，$r>0$ 时每点有开邻域 $U_0$ 使 $f|_{U_0}$ 是到开集 $V$ 的双射，且逆映射 $C^1$；这个逆把直角坐标读回归一化极坐标，所以 $(r,\theta)$ 是 $V$ 上的坐标。在 $r=0$ 处 $\det J_f=0$，微分不可逆，定理失效；几何上 $(0,\theta)$ 都映到 $(0,0)$，且 $\theta$ 的 $2\pi$ 周期性使全平面不能成为坐标域。$\square$

!!! example "例 1.2（球面与平面交线上的极值）"
    求 $f(x,y,z)=xyz$ 在 $M=\{(x,y,z):x^2+y^2+z^2=1,\ x+y+z=0\}$ 上的最大值与最小值。

??? note "解答"
    **解**：$G=(x^2+y^2+z^2-1,x+y+z)$ 的两个梯度 $(2x,2y,2z)$ 与 $(1,1,1)$ 在 $M$ 上线性无关：若相关，则 $(x,y,z)$ 与 $(1,1,1)$ 成比例，代入 $x+y+z=0$ 得 $(x,y,z)=0$，与球面方程矛盾。故定义 6.1 的满秩条件在 $M$ 上成立；$M$ 是 $\mathbb{R}^3$ 中的紧集，$f$ 在其上取到最值，最值点必满足定理 6.1 的驻点方程。
    
    令 $L=xyz-\lambda(x^2+y^2+z^2-1)-\mu(x+y+z)$，驻点满足 $yz=2\lambda x+\mu$、$xz=2\lambda y+\mu$、$xy=2\lambda z+\mu$。三式两两相减得 $(y-x)(z+2\lambda)=0$、$(z-x)(y+2\lambda)=0$、$(z-y)(x+2\lambda)=0$。若 $x,y,z$ 互不相等，则 $2\lambda=-x=-y=-z$，矛盾；若三者全等，由 $x+y+z=0$ 得 $(0,0,0)$，不在球面上。故恰有两个相等，设 $x=y\ne z$，由 $2x+z=0$ 与 $x^2+y^2+z^2=1$ 得 $x=y=\pm1/\sqrt6$、$z=\mp2/\sqrt6$。此时 $xyz=x^2z=\mp\sqrt6/18$，故最大值为 $\sqrt6/18$，最小值为 $-\sqrt6/18$。$\square$

## 习题

1. 设 $A\in\mathcal{L}(\mathbb{R}^2)$ 在标准基下的矩阵为 $\begin{pmatrix}1&1\\ 0&0\end{pmatrix}$。求 $\lVert A\rVert$，并求出使 $\lvert Au\rvert=\lVert A\rVert$ 的单位向量 $u$。
2. Lagrange 乘子法的满秩条件不能去掉：取 $G(x,y)=x^2+y^2$、$M=\{(x,y):G(x,y)=0\}$、$f(x,y)=x$。说明在 $x_0=(0,0)$ 处定理 6.1 的满秩假设失效，且不存在 $\lambda$ 使 $\nabla f(x_0)=\lambda\nabla G(x_0)$。

??? note "习题答案"
    **1.** $A(x,y)=(x+y,0)$，故 $\lVert A\rVert=\sup_{x^2+y^2=1}\lvert x+y\rvert=\sqrt2$，在 $u=(1/\sqrt2,1/\sqrt2)$ 处取到。
    
    **2.** $M=\{(0,0)\}$，$dG(0,0)$ 的秩为 $0$，不满足定义 6.1 中秩为 $1$ 的满秩要求；$\nabla f(0,0)=(1,0)$，$\nabla G(0,0)=(0,0)$，故 $\nabla f(x_0)=\lambda\nabla G(x_0)$ 无解。$x_0$ 虽是 $f|_M$ 的极值点，乘子条件仍失效，说明满秩假设不能去掉。

## 相关页面

- [多元函数微分学](../calculus/multivariable-differential.md)：偏导数、全微分与方向导数的计算版本，本页把这些对象统一成线性映射。
- [Riemann 积分与重积分](riemann-integral.md)：重积分换元公式使用本页的 Jacobi 行列式与局部坐标。
- [本区索引](index.md)：本目录页面与阅读顺序。

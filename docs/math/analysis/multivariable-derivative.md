# 映射的微分

函数可微时，微分是一个数；映射可微时，微分是一个线性映射，它在一小段邻域内充当整体的一阶近似。要说出「近似」二字，就必须能度量线性映射的大小，于是算子范数先行。此后链式法则、拟微分中值定理、逆映射与隐映射定理、秩定理都在回答同一个问题：一个可微映射在局部被它的微分决定到什么程度。最后把这套语言搬到约束曲面上，得到 Lagrange 乘子法，并说明二阶条件为什么只在切空间上检验。

!!! tip "前置与后续"
    前置：$\mathbb{R}^n$ 的范数、开集、紧致性与压缩映射原理见[度量空间](metric-spaces.md)，一致连续与极限交换见[连续性与收敛性](continuity-convergence.md)，线性映射、矩阵表示与可逆性见[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)。
    后续：重积分的换元公式直接使用 Jacobi 行列式，见[重积分与场论公式](../calculus/multiple-integrals.md)；把微分当作迭代时的线性化来解方程，见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 线性映射与算子范数

余项「$o(\lvert h\rvert)$」只有在能给 $A$ 定出大小时才有意义。算子范数把单位球面扫一遍，给出的正是使 $\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 恒成立的最小常数：逐点的逼近由此变成一致的估计。

!!! abstract "定义 1.1（算子范数）"
    设 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$，令 $\lVert A\rVert=\sup_{\lvert x\rvert=1}\lvert Ax\rvert=\sup_{x\ne0}\lvert Ax\rvert/\lvert x\rvert$，称 $\lVert A\rVert$ 为 $A$ 的**算子范数**。它是最小的 $c\ge0$，使 $\lvert Ax\rvert\le c\lvert x\rvert$ 对一切 $x\in\mathbb{R}^n$ 成立。

!!! abstract "定理 1.1（范数有限且被取到）"
    设 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$，则 $\lVert A\rVert<+\infty$，且存在单位向量 $u$ 使 $\lVert A\rVert=\lvert Au\rvert$；从而 $\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 对一切 $x$ 成立。

??? note "证明"
    **要证**：$\lvert Ax\rvert$ 在单位球面 $S^{n-1}=\{x:\lvert x\rvert=1\}$ 上取到最大值，且这个最大值是诸常数 $c$ 中最小的。

    **已知**：$A$ 线性，矩阵元 $a_{ij}$ 有限；$S^{n-1}$ 是 $\mathbb{R}^n$ 的有界闭集，故紧致；紧集上的连续函数取到最大值。

    **第一步（先不用范数估计）**：由 Cauchy–Schwarz，$\lvert(Ax)_i\rvert\le\big(\sum_j a_{ij}^2\big)^{1/2}\lvert x\rvert$，故 $\lvert Ax\rvert\le C\lvert x\rvert$，$C=\big(\sum_{i,j}a_{ij}^2\big)^{1/2}<+\infty$；于是 $x\mapsto\lvert Ax\rvert$ 连续。

    **第二步（紧集上取最大）**：$S^{n-1}$ 非空紧致，连续函数 $x\mapsto\lvert Ax\rvert$ 在其上取到最大值，即 $\lVert A\rVert$ 有限；再由齐次性，$\lvert Ax\rvert\le\lVert A\rVert\lvert x\rvert$ 从单位球面推到一切 $x$。

    **第三步（最小性）**：若 $\lvert Ax\rvert\le c\lvert x\rvert$ 对一切 $x$ 成立，则单位球面上也有 $\lvert Ax\rvert\le c$，故 $\lVert A\rVert\le c$。

    **结论**：范数有限、被某个单位向量取到，并且是逐点不等式中的最优常数；此后每一次写 $o(\lvert h\rvert)$ 都用到的正是这份一致性。$\square$

!!! abstract "命题 1.1（范数与矩阵元）"
    $\lVert\cdot\rVert$ 是 $\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$ 上的范数，满足次可乘性 $\lVert BA\rVert\le\lVert B\rVert\lVert A\rVert$ 与 $\lVert I_n\rVert=1$；又 $\max_{i,j}\lvert a_{ij}\rvert\le\lVert A\rVert\le\big(\sum_{i,j}a_{ij}^2\big)^{1/2}\le\sqrt{mn}\max_{i,j}\lvert a_{ij}\rvert$。因此 $A^{(k)}\to A$ 依算子范数等价于矩阵元逐元收敛，而 $\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$ 在这个范数下完备。

## 2. 可微映射与链式法则

微分的定义只改一个符号：把 $f'(x_0)h$ 换成线性映射 $A$ 作用在 $h$ 上。改动很小，代价却清楚：可微不再是一个数存在，而是一个线性映射存在，于是「链条怎么接」和「怎么算」成了两个独立的问题。

!!! abstract "定义 2.1（可微映射与微分）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}^m$，$x_0\in M$。若存在 $A\in\mathcal{L}(\mathbb{R}^n,\mathbb{R}^m)$ 使
    
    $$f(x_0+h)=f(x_0)+Ah+r(h),\qquad \lim_{h\to0}\lvert r(h)\rvert/\lvert h\rvert=0,$$
    
    则称 $f$ 在 $x_0$ **可微**，$A$ 称为 $f$ 在 $x_0$ 的**微分**，记作 $df(x_0)$ 或 $df_{x_0}$；这样的 $A$ 唯一：若 $A,B$ 都可用，则 $(A-B)h=o(\lvert h\rvert)$，取 $h=tu$、$\lvert u\rvert=1$、$t\to0^+$ 得 $(A-B)u=0$。若 $f$ 在 $M$ 上处处可微且 $x\mapsto df(x)$ 连续，就称 $f$ 是 $C^1$ 映射。可微蕴含连续，因为 $\lvert f(x_0+h)-f(x_0)\rvert\le\lVert A\rVert\lvert h\rvert+\lvert r(h)\rvert\to0$。

!!! abstract "定理 2.1（链式法则）"
    设 $M\subseteq\mathbb{R}^n$、$N\subseteq\mathbb{R}^m$ 是开集，$f:M\to N$ 在 $x_0$ 可微，$g:N\to\mathbb{R}^k$ 在 $y_0=f(x_0)$ 可微。则 $g\circ f$ 在 $x_0$ 可微，且 $d(g\circ f)(x_0)=dg(y_0)\circ df(x_0)$。

??? note "证明"
    **要证**：复合的线性主部等于线性主部的复合。

    **已知**：记 $A=df(x_0)$、$B=dg(y_0)$，即 $f(x_0+h)=f(x_0)+Ah+r(h)$ 与 $g(y_0+k)=g(y_0)+Bk+s(k)$，其中 $\lvert r(h)\rvert=o(\lvert h\rvert)$、$\lvert s(k)\rvert=o(\lvert k\rvert)$。

    **第一步（代入复合）**：取 $k=f(x_0+h)-f(x_0)=Ah+r(h)$，得 $g(f(x_0+h))-g(f(x_0))=BAh+Br(h)+s(k)$。

    **第二步（两个余项都是 $o(\lvert h\rvert)$）**：$\lvert Br(h)\rvert\le\lVert B\rVert\lvert r(h)\rvert=o(\lvert h\rvert)$；又 $\lvert k\rvert\le(\lVert A\rVert+1)\lvert h\rvert$（$h$ 充分小时），故 $\lvert s(k)\rvert\le(\lVert A\rVert+1)\lvert h\rvert\cdot\lvert s(k)\rvert/\lvert k\rvert=o(\lvert h\rvert)$。

    **第三步（读出微分）**：于是 $g\circ f(x_0+h)-g\circ f(x_0)=BAh+o(\lvert h\rvert)$，而 $BA$ 是线性映射，按定义即得 $d(g\circ f)(x_0)=BA$。

    **结论**：链式法则成立；微分可以逐层相乘，而 Jacobi 矩阵的乘法正是它在标准基下的坐标表达。$\square$

!!! abstract "定理 2.2（分量刻画与 Jacobi 矩阵）"
    设 $f=(f_1,\dots,f_m):M\to\mathbb{R}^m$。则 $f$ 在 $x_0$ 可微当且仅当每个分量 $f_i$ 在 $x_0$ 可微，此时 $df(x_0)=(df_1(x_0),\dots,df_m(x_0))$；此时偏导数 $\partial_jf_i(x_0)$ 都存在，$df(x_0)$ 在标准基下的矩阵是 Jacobi 矩阵 $J_f(x_0)=\big(\partial f_i/\partial x_j(x_0)\big)_{m\times n}$，且 $df(x_0)h=J_f(x_0)h$。此外 $f$ 是 $C^1$ 映射当且仅当全部偏导数连续。

## 3. 方向导数与梯度

偏导只沿坐标轴取极限，方向导数则把一切方向都问一遍。两者与微分的关系是单向的：可微推出每个方向导数存在，并且由同一个线性映射给出；反过来不成立，例题里的反例正是靠这一点立足。

!!! abstract "定义 3.1（方向导数）"
    设 $M$ 是开集，$f:M\to\mathbb{R}^m$，$x_0\in M$，$v$ 是单位向量。若极限存在，则称 $\partial_vf(x_0)=\lim_{t\to0}\dfrac{f(x_0+tv)-f(x_0)}{t}$ 为 $f$ 在 $x_0$ 沿 $v$ 的**方向导数**。

!!! abstract "命题 3.1（可微由方向导数读出）"
    若 $f$ 在 $x_0$ 可微，则对每个单位向量 $v$ 有 $\partial_vf(x_0)=df(x_0)v$；于是方向导数关于方向是线性的，特别 $\partial_{-v}f(x_0)=-\partial_vf(x_0)$，且 $\partial_vf$ 在单位球面上有界。

??? note "证明"
    **要证**：方向导数存在，并且等于微分在该方向上的取值。

    **已知**：$f$ 在 $x_0$ 可微；曲线 $\gamma(t)=x_0+tv$ 可微，$d\gamma(0)$ 是把 $s\in\mathbb{R}$ 映成 $sv$ 的线性映射；定理 2.1。

    **第一步（对复合用链式法则）**：$t\mapsto f(x_0+tv)$ 就是 $f\circ\gamma$，它在 $t=0$ 可微，微分为 $df(x_0)\circ d\gamma(0)$。

    **第二步（读出数值）**：$\mathbb{R}$ 上的微分是乘以导数，故 $\frac{d}{dt}\big|_{t=0}f(x_0+tv)=df(x_0)v$，即 $\partial_vf(x_0)=df(x_0)v$。

    **结论**：方向导数被微分唯一决定；若出现 $\partial_{v+w}f(x_0)\ne\partial_vf(x_0)+\partial_wf(x_0)$，那 $f$ 在该点必不可微。$\square$

!!! abstract "定理 3.1（Jacobi 矩阵、梯度与范数）"
    对可微的复合 $g\circ f$ 有 $J_{g\circ f}(x_0)=J_g(f(x_0))J_f(x_0)$。当 $m=1$ 时 $df(x_0)v=\langle\nabla f(x_0),v\rangle$，其中 $\nabla f=\sum_j\partial_jf\,e_j$ 是 Jacobi 矩阵的转置，且 $\lVert df(x_0)\rVert=\lvert\nabla f(x_0)\rvert$。一般地 $\lVert df(x_0)\rVert$ 是 $J_f(x_0)$ 的最大奇异值，$\lvert\det J_f(x_0)\rvert$ 是体积伸缩因子。

## 4. 拟微分中值定理

一维的中值定理是等式，对映射它必然失效：$\gamma(t)=(\cos t,\sin t)$ 在 $[0,2\pi]$ 上绕行一周，$\gamma(2\pi)-\gamma(0)=0$，而 $\lvert\gamma'(t)\rvert\equiv1$，没有哪个 $\xi$ 能让 $\gamma(2\pi)-\gamma(0)=\gamma'(\xi)\cdot2\pi$ 成立。等式丢了，能保住的是不等式：把 $\lvert f'\rvert$ 的上界换成 $\lVert df\rVert$ 的上界，而代价是要求定义域凸。

!!! abstract "定义 4.1（凸集）"
    $C\subseteq\mathbb{R}^n$ 称为**凸集**，是指对任意 $x,y\in C$ 与 $t\in[0,1]$ 都有 $(1-t)x+ty\in C$。对开凸集，任两点的整条线段留在集合内，这是逐点条件能升级为整体估计的几何前提。

!!! abstract "定理 4.1（拟微分中值定理）"
    设 $M\subseteq\mathbb{R}^n$ 是开凸集，$f:M\to\mathbb{R}^m$ 在 $M$ 上可微。则对任意 $x,y\in M$ 有
    
    $$\lvert f(y)-f(x)\rvert\le\sup_{0\le t\le1}\lVert df((1-t)x+ty)\rVert\cdot\lvert y-x\rvert.$$
    
    特别地，若 $\lVert df(z)\rVert\le L$ 对一切 $z\in M$ 成立，则 $\lvert f(y)-f(x)\rvert\le L\lvert y-x\rvert$，即 $f$ 是以 $L$ 为常数的 Lipschitz 映射。

??? note "证明"
    **要证**：向量值的差被微分范数的上界控制。

    **已知**：$M$ 凸，故线段 $[x,y]$ 落在 $M$ 内；$f$ 在 $M$ 上可微；一元中值定理对 $[0,1]$ 上的实值函数成立；定理 2.1。

    **第一步（投影成一元实值函数）**：设 $z=f(y)-f(x)\ne0$，令 $\varphi(t)=\langle z,f((1-t)x+ty)\rangle$。则 $\varphi$ 在 $[0,1]$ 连续、在 $(0,1)$ 可导，且 $\varphi(1)-\varphi(0)=\langle z,z\rangle=\lvert z\rvert^2$。

    **第二步（一元中值定理）**：存在 $\tau\in(0,1)$ 使 $\lvert z\rvert^2=\varphi'(\tau)$，而链式法则给出 $\varphi'(\tau)=\big\langle z,\ df((1-\tau)x+\tau y)(y-x)\big\rangle\le\lvert z\rvert\cdot\lVert df((1-\tau)x+\tau y)\rVert\cdot\lvert y-x\rvert$。

    **第三步（约去 $\lvert z\rvert$）**：$z\ne0$ 时两边除以 $\lvert z\rvert$ 并把右端换成上确界，即得所证不等式；$z=0$ 时结论平凡。

    **结论**：映射的中值定理只剩下不等式，但它把「局部有界」变成「整体 Lipschitz」，这正是逆映射定理里把局部单射推成一致控制的工具。$\square$

!!! abstract "推论 4.1（微分恒零则局部常值）"
    设 $M\subseteq\mathbb{R}^n$ 是开集（不必凸），$f:M\to\mathbb{R}^m$ 可微且 $df(z)=0$ 对一切 $z\in M$ 成立。则 $f$ 在 $M$ 的每个连通分支上为常值。

??? note "证明"
    **要证**：$M$ 的任一连通分支上 $f$ 恒为常数。

    **已知**：$df\equiv0$；$M$ 开，故每点有含于 $M$ 的开球；球是凸集，定理 4.1 可用；$f$ 可微故连续；连通集合中既开又闭的子集只有空集与自身。

    **第一步（球上常值）**：任给 $x_*\in M$，取 $\rho>0$ 使 $B(x_*,\rho)\subseteq M$。球是凸集，$df$ 在其上恒为零，由定理 4.1 得 $f$ 在 $B(x_*,\rho)$ 上是常数；所以 $f$ 局部常值，特别连续。

    **第二步（用一个水平集切连通分支）**：取 $M$ 的连通分支 $C$，固定 $x_*\in C$，令 $E=\{x\in C:f(x)=f(x_*)\}$。它非空；由第一步它在 $C$ 中开；又 $E=f^{-1}\big(\{f(x_*)\}\big)\cap C$ 是闭集与 $C$ 之交，故在 $C$ 中闭。

    **第三步（连通性收尾）**：$C$ 连通而 $E$ 既开又闭且非空，故 $E=C$，即 $f$ 在 $C$ 上恒等于 $f(x_*)$。

    **结论**：定理 4.1 的凸性可以换成「开集 + 连通」，代价是要逐分支叙述；反过来，若线段跑出定义域，绕行的路径能让函数值之差远超过 $\sup\lVert df\rVert\cdot\lvert y-x\rvert$，估计就失效了。$\square$

## 5. 逆映射定理与隐映射定理

线性映射可逆等价于它是双射；对 $C^1$ 映射，$df(x_0)$ 可逆只保证**局部**双射，但这已经足够把方程解出来。逆映射定理是把压缩映射原理用在「解方程」上，隐映射定理则是把它套在补全的映射 $(x,y)\mapsto(x,f(x,y))$ 上。

!!! abstract "定理 5.1（逆映射定理）"
    设 $U\subseteq\mathbb{R}^n$ 是开集，$f:U\to\mathbb{R}^n$ 是 $C^1$ 映射，$x_0\in U$ 且 $df(x_0)$ 可逆。则存在 $x_0$ 的开邻域 $U_0\subseteq U$，使 $V=f(U_0)$ 是开集、$f|_{U_0}:U_0\to V$ 是双射，其逆 $g:V\to U_0$ 是 $C^1$ 映射且
    
    $$dg(y)=\big(df(g(y))\big)^{-1},\qquad J_g(y)=\big(J_f(g(y))\big)^{-1}.$$

??? note "证明"
    **要证**：$f$ 在 $x_0$ 附近是双射、逆映射 $C^1$，且逆的微分是原微分的逆。

    **已知**：$f$ 是 $C^1$，故 $x\mapsto df(x)$ 连续；$df(x_0)$ 可逆；压缩映射原理（完备空间上的压缩映射有唯一不动点）；定理 4.1。

    **第一步（化归到标准形）**：令 $\Phi(y)=\big(df(x_0)\big)^{-1}\big(f(x_0+y)-f(x_0)\big)$，则 $\Phi(0)=0$、$d\Phi(0)=I_n$，且 $f$ 与 $\Phi$ 同时满足或同时不满足结论，故不妨设 $x_0=0$、$f(0)=0$、$df(0)=I_n$。

    **第二步（解方程变成求不动点）**：方程 $f(x)=y$ 等价于 $x=T(x)$，其中 $T(x)=x+y-f(x)$，$dT(x)=I_n-df(x)$。由 $df$ 的连续性取 $r>0$ 使 $\lvert x\rvert\le r$ 时 $\lVert I_n-df(x)\rVert\le1/2$；当 $\lvert y\rvert\le r/2$ 时定理 4.1 给出 $\lvert T(x)\rvert\le\lvert y\rvert+\frac12\lvert x\rvert\le r$ 与 $\lvert T(x)-T(x')\rvert\le\frac12\lvert x-x'\rvert$，即 $T$ 把闭球映入自身且是压缩映射。

    **第三步（唯一解、单射与开映射）**：压缩映射原理给出唯一的 $x=g(y)\in\bar B(0,r)$ 使 $f(g(y))=y$，故 $B(0,r/2)\subseteq f(U_0)$。另一方面把定理 4.1 用于 $x\mapsto f(x)-x$（它在球上的微分范数不超过 $\frac12$）得 $\lvert f(x)-f(x')\rvert\ge\frac12\lvert x-x'\rvert$，故 $f$ 在 $U_0$ 上单射、$g$ 连续且 $\lvert g(y)-g(y')\rvert\le2\lvert y-y'\rvert$；在每点重复上述论证即知 $f$ 是开映射，$V=f(U_0)$ 是开集。

    **第四步（微分公式）**：由 $f(g(y))=y$ 与 $f$ 的可微性，$\big(df(g(y))\big)\big(g(y+k)-g(y)\big)=k+o(\lvert k\rvert)$；代入 Lipschitz 估计并按定义读出线性主部得 $dg(y)=\big(df(g(y))\big)^{-1}$。又 $y\mapsto df(g(y))$ 连续、可逆映射求逆也连续，故 $y\mapsto dg(y)$ 连续，$g$ 是 $C^1$。

    **结论**：局部可逆、逆映射 $C^1$，而逆的微分完全由链式法则决定，无须解任何方程。$\square$

!!! abstract "定理 5.2（隐映射定理）"
    设 $W\subseteq\mathbb{R}^n\times\mathbb{R}^m$ 是开集，$f:W\to\mathbb{R}^m$ 是 $C^1$ 映射，$(x_0,y_0)\in W$，$f(x_0,y_0)=0$，且对第二个变量的偏微分 $d_yf(x_0,y_0)$ 可逆。则存在 $x_0$ 的开邻域 $X$ 与唯一的 $C^1$ 映射 $\varphi:X\to\mathbb{R}^m$，使 $\varphi(x_0)=y_0$ 且 $f\big(x,\varphi(x)\big)=0$（$x\in X$）；并且 $d\varphi(x)=-\big(d_yf(x,\varphi(x))\big)^{-1}\circ d_xf(x,\varphi(x))$。

??? note "证明"
    **要证**：方程 $f(x,y)=0$ 局部唯一地解出 $y=\varphi(x)$，并给出 $\varphi$ 的微分。

    **已知**：$f$ 是 $C^1$，$d_yf(x_0,y_0)$ 可逆；定理 5.1（逆映射定理）与定理 2.1。

    **第一步（补成方阵映射）**：令 $F(x,y)=\big(x,f(x,y)\big)$。则 $F$ 是 $C^1$，且 $dF(x_0,y_0)=\begin{pmatrix}I_n&0\\ d_xf&d_yf\end{pmatrix}$ 是可逆矩阵（分块三角，两个对角块均可逆），故由定理 5.1，$F$ 在 $(x_0,y_0)$ 附近的某个邻域上是到开集的双射。

    **第二步（切一块当解映射）**：把逆写成 $F^{-1}(u,v)=\big(u,\theta(u,v)\big)$，令 $\varphi(x)=\theta(x,0)$。由 $F\big(x,\varphi(x)\big)=(x,0)$ 得 $f\big(x,\varphi(x)\big)=0$；又 $F$ 在邻域内单射，故满足 $f(x,y)=0$ 的 $y$ 必为 $\varphi(x)$，唯一性成立，且 $\varphi$ 是 $C^1$ 映射的复合。

    **第三步（求微分）**：对 $f\big(x,\varphi(x)\big)=0$ 用链式法则得 $d_xf+d_yf\circ d\varphi=0$，于是 $d\varphi=-\big(d_yf\big)^{-1}d_xf$。

    **结论**：隐映射的微分不需要逆映射本身，$-\big(d_yf\big)^{-1}d_xf$ 就是全部信息。$\square$

## 6. 秩定理与条件极值

逆映射定理处理方阵满秩，隐映射定理把方程组的解集看成一个曲面。秩定理把这两句话合成一句：秩恒为 $r$ 的映射在合适的坐标下就是一个投影。而当函数被限制在这样的曲面上时，极值条件只需在切空间上写出。

!!! abstract "定理 6.1（秩定理）"
    设 $M\subseteq\mathbb{R}^n$ 是开集，$f:M\to\mathbb{R}^m$ 是 $C^1$ 映射，$df(z)$ 的秩在 $M$ 上恒等于 $r$，$x_0\in M$。则存在 $x_0$ 的邻域 $U$、$f(x_0)$ 的邻域 $V$ 以及 $C^1$ 微分同胚 $\varphi:U\to\varphi(U)$、$\psi:V\to\psi(V)$，使 $\psi\circ f\circ\varphi^{-1}(u_1,\dots,u_n)=(u_1,\dots,u_r,0,\dots,0)$ 在 $\varphi(U)$ 上成立。

这就是局部标准形：$r=m=n$ 时是微分同胚，$r=0$ 时是常值映射，居中的情形是往子空间上的投影。满秩这一点本身不需要全局假设——行列式连续，满秩在邻域内自动保持；定理的份量全在「秩恒定」上。

!!! abstract "定义 6.1（约束曲面与切空间）"
    设 $G=(g_1,\dots,g_m):W\to\mathbb{R}^m$ 是 $C^1$ 映射，$M=\{x\in W:G(x)=0\}$，$x_0\in M$，且 $dG(x_0)$ 的秩为 $m$。称 $M$ 是 $n-m$ 维**约束曲面**，它在 $x_0$ 的**切空间**是 $T_{x_0}M=\{v\in\mathbb{R}^n:dG(x_0)v=0\}=\{v:\langle\nabla g_i(x_0),v\rangle=0,\ i=1,\dots,m\}$，由 $\nabla g_1(x_0),\dots,\nabla g_m(x_0)$ 线性无关可知它是 $n-m$ 维子空间。

!!! abstract "定理 6.2（Lagrange 乘子法）"
    在上面记号下，设 $f:W\to\mathbb{R}$ 是 $C^1$ 函数，$x_0\in M$ 是 $f|_M$ 的极值点。则存在 $\lambda=(\lambda_1,\dots,\lambda_m)\in\mathbb{R}^m$ 使 $\nabla f(x_0)=\sum_{i=1}^m\lambda_i\nabla g_i(x_0)$，即 $x_0$ 是 $L(x,\lambda)=f(x)+\sum_i\lambda_ig_i(x)$ 关于 $x$ 的驻点。

??? note "证明"
    **要证**：极值点处 $\nabla f(x_0)$ 落在约束梯度的张成空间里。

    **已知**：$\operatorname{rank}dG(x_0)=m$，故 $\nabla g_1(x_0),\dots,\nabla g_m(x_0)$ 线性无关；定理 5.2；$x_0$ 是 $f|_M$ 的极值点；定理 2.1 与定理 3.1。

    **第一步（把曲面局部参数化）**：把坐标重排成 $(u,w)$，使分块 $d_wG(x_0)$ 可逆。由定理 5.2 存在 $u_0$ 的邻域 $\Omega\subseteq\mathbb{R}^{n-m}$ 与 $C^1$ 映射 $\Phi:\Omega\to\mathbb{R}^n$，满足 $\Phi(u_0)=x_0$ 且 $G\big(\Phi(u)\big)=0$；对后者求导得 $dG\big(\Phi(u)\big)d\Phi(u)=0$，故 $d\Phi(u_0)$ 的像含于 $\ker dG(x_0)=T_{x_0}M$，两边维数都是 $n-m$，于是相等。

    **第二步（限制后取极值）**：$f\circ\Phi$ 在 $u_0$ 取极值，故 $d(f\circ\Phi)(u_0)=0$；由链式法则 $df(x_0)d\Phi(u_0)=0$，即 $df(x_0)$ 在 $T_{x_0}M$ 上恒为零。

    **第三步（取正交补）**：$df(x_0)v=\langle\nabla f(x_0),v\rangle$，故 $\nabla f(x_0)\perp T_{x_0}M$；而 $T_{x_0}M=\bigcap_{i=1}^m\{\nabla g_i(x_0)\}^{\perp}$，其正交补恰是 $\operatorname{span}\{\nabla g_1(x_0),\dots,\nabla g_m(x_0)\}$，于是 $\nabla f(x_0)=\sum_i\lambda_i\nabla g_i(x_0)$，$L$ 的驻点条件成立。

    **结论**：极值点必是 $L$ 的驻点，而 $L$ 只是把约束用乘子吸收进目标函数；解出的 $\lambda$ 是约束的灵敏度，与最值本身无关。$\square$

!!! abstract "定理 6.3（二阶充分条件）"
    设 $f$ 与 $G$ 都是 $C^2$，$x_0\in M$ 满足定理 6.2 的驻点条件。若二次型 $Q(v)=\sum_{j,k}\frac{\partial^2L}{\partial x_j\partial x_k}(x_0)v_jv_k$ 对一切非零 $v\in T_{x_0}M$ 取正值，则 $x_0$ 是 $f|_M$ 的严格极小值点；若它在 $T_{x_0}M\setminus\{0\}$ 上恒取负值，则是严格极大值点；若它在 $T_{x_0}M$ 上取到正负两种值，则 $x_0$ 不是极值点。关键在于 $Q$ 只在切空间上检验：约束方向上的二阶信息被 $-L$ 的乘子项抵消，混淆两者会得出错误的判据。

## 例题

!!! example "例 1.1（极坐标：Jacobi 矩阵与局部坐标）"
    设 $f(r,\theta)=(r\cos\theta,r\sin\theta)$，定义域取 $r>0$。求它的微分与 Jacobi 行列式，并用逆映射定理说明 $(r,\theta)$ 为什么在每一点附近都能当坐标，而 $r=0$ 处不能。

??? note "解答"
    **第一步（算微分）**：$\partial_rf=(\cos\theta,\sin\theta)$，$\partial_\theta f=(-r\sin\theta,r\cos\theta)$，故 $J_f(r,\theta)=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}$，$\det J_f=r>0$。

    **第二步（用逆映射定理）**：$f$ 是 $C^1$、$r>0$ 时 $J_f$ 可逆，由定理 5.1，每点有开邻域 $U_0$ 使 $f|_{U_0}$ 是到开集 $V$ 的双射且逆映射 $C^1$；这个逆就是「由直角坐标读回归一化极坐标」，所以 $(r,\theta)$ 是 $V$ 上的坐标，$\det J_f=r$ 恰是面积伸缩因子。

    **第三步（$r=0$ 为什么不行）**：$\det J_f(0,\theta)=0$，微分不可逆，定理失效；几何上 $f(0,\theta)=(0,0)$ 与 $\theta$ 无关，既不是单射，微分也不可逆，极点附近的极角确实无从定义。连带地，全平面上的 $(r,\theta)$ 也不是坐标：$\theta$ 有 $2\pi$ 的周期性，$U_0$ 必须小到不绕圈。$\square$

!!! example "例 2.1（方向导数全存在却不可微）"
    设 $f(x,y)=\dfrac{x^2y}{x^4+y^2}$（$(x,y)\ne(0,0)$），$f(0,0)=0$。证明 $f$ 在原点的每个方向导数都存在且有限，但 $f$ 在原点不连续，因此不可微；并说明这与命题 3.1 不矛盾。

??? note "解答"
    **第一步（算方向导数）**：取单位向量 $v=(a,b)$。$b\ne0$ 时 $t\ne0$ 有 $\dfrac{f(ta,tb)}{t}=\dfrac{a^2b}{t^2a^4+b^2}\to\dfrac{a^2}{b}$；$b=0$ 时 $f(ta,0)=0$，比值为 $0$。故 $\partial_vf(0,0)$ 对一切 $v$ 存在且有限。

    **第二步（不连续）**：沿抛物线 $y=kx^2$（$k\ne0$）有 $f(x,kx^2)=\dfrac{k}{1+k^2}$，它随 $k$ 变化而不趋于 $f(0,0)=0$，故 $f$ 在原点不连续，从而不可微。

    **第三步（与命题 3.1 的关系）**：命题 3.1 是「可微 $\Rightarrow$ 方向导数由微分给出」，逆命题不成立。检验一下它的逆否形式：若可微，$v\mapsto\partial_vf(0,0)$ 必须线性，但这里 $\partial_{(1,1)/\sqrt2}f=\frac{\sqrt2}{2}$ 而 $\partial_{(1,-1)/\sqrt2}f=-\frac{\sqrt2}{2}$，它关于方向既不线性也不有界（$b\to0^+$ 时 $a^2/b\to\infty$），所以不存在可充当微分的线性映射。$\square$

!!! example "例 3.1（Lagrange 乘子：球面与平面的交）"
    求 $f(x,y,z)=xyz$ 在 $M=\{(x,y,z):x^2+y^2+z^2=1,\ x+y+z=0\}$ 上的最大值与最小值。

??? note "解答"
    **第一步（验证条件）**：$G=(x^2+y^2+z^2-1,\ x+y+z)$ 的两行梯度是 $(2x,2y,2z)$ 与 $(1,1,1)$，在 $M$ 上线性无关：若相关则 $(x,y,z)$ 与 $(1,1,1)$ 成比例，代入 $x+y+z=0$ 得 $(x,y,z)=0$，与 $x^2+y^2+z^2=1$ 矛盾。故 $\operatorname{rank}dG=2$，定理 6.2 可用；又 $M$ 是球面与过原点的平面之交，是紧致圆周，$f$ 在其上必取到最值。

    **第二步（列驻点方程）**：$L=xyz+\lambda(x^2+y^2+z^2-1)+\mu(x+y+z)$，驻点满足 $yz=2\lambda x+\mu$、$xz=2\lambda y+\mu$、$xy=2\lambda z+\mu$。三式两两相减得 $(y-x)(z+2\lambda)=0$、$(z-x)(y+2\lambda)=0$、$(z-y)(x+2\lambda)=0$。

    **第三步（解方程）**：若 $x,y,z$ 互不相等，则三式分别给出 $2\lambda=-x=-y=-z$，与互不相等矛盾；若三者全等，则 $x+y+z=0$ 给出 $(0,0,0)$，不在球面上。于是恰有两个相等，设 $x=y\ne z$，由 $2x+z=0$ 得 $z=-2x$，再由 $x^2+y^2+z^2=1$ 得 $6x^2=1$，即 $x=y=\pm\frac{1}{\sqrt6}$。

    **第四步（比较取值）**：此时 $xyz=x^2z=-2x^3=\mp\frac{1}{3\sqrt6}=\mp\frac{\sqrt6}{18}$。故最大值是 $\frac{\sqrt6}{18}$（在 $-\frac{1}{\sqrt6},-\frac{1}{\sqrt6},\frac{2}{\sqrt6}$ 及其置换处取到），最小值是 $-\frac{\sqrt6}{18}$（在 $\frac{1}{\sqrt6},\frac{1}{\sqrt6},-\frac{2}{\sqrt6}$ 及其置换处取到）。$\square$

## 习题

1. 设 $A\in\mathcal{L}(\mathbb{R}^2)$ 在标准基下的矩阵为 $\begin{pmatrix}1&1\\ 0&0\end{pmatrix}$。求 $\lVert A\rVert$，并验证命题 1.1 中的双向估计。
2. 设 $f:\mathbb{R}^n\to\mathbb{R}^n$ 可微且 $\lVert df(z)\rVert\le q<1$ 对一切 $z$ 成立。证明 $F(x)=x+f(x)$ 是 $\mathbb{R}^n$ 到自身的双射。提示：分别用定理 4.1 与压缩映射原理处理单射与满射。
3. 用定理 6.3 判定 $f(x,y)=xy$ 在约束 $x+y=1$ 上的极值性质，并说明为什么不能直接看 $L$ 的 Hessian 在 $\mathbb{R}^2$ 上的正负定性。

??? note "习题答案"
    **1.** $A(x,y)=(x+y,0)$，故 $\lVert A\rVert=\sup_{x^2+y^2=1}\lvert x+y\rvert=\sqrt2$（取 $x=y=1/\sqrt2$），而 Frobenius 范数 $\big(\sum a_{ij}^2\big)^{1/2}=\sqrt2$、$\max\lvert a_{ij}\rvert=1$，于是 $1\le\sqrt2\le\sqrt2$，两端都取到等号。

    **2.** 由定理 4.1，$\lvert f(x)-f(y)\rvert\le q\lvert x-y\rvert$，故 $\lvert F(x)-F(y)\rvert\ge(1-q)\lvert x-y\rvert$，$F$ 是单射。任给 $y$，$x\mapsto y-f(x)$ 是 $\mathbb{R}^n$ 上的压缩映射（压缩比 $q$，空间完备），设不动点为 $x$，则 $x=y-f(x)$，即 $F(x)=y$，故 $F$ 满射。

    **3.** $G=x+y-1$，$\nabla G=(1,1)$，切空间是 $T=\{v_1+v_2=0\}$。驻点给出 $y+\lambda=0$、$x+\lambda=0$，故 $x=y=\frac12$，$f=\frac14$。$L$ 的 Hessian 是 $\begin{pmatrix}0&1\\ 1&0\end{pmatrix}$，它在 $\mathbb{R}^2$ 上不定，但限制在 $T$ 上，取 $v=(1,-1)/\sqrt2$ 得 $2v_1v_2=-1<0$，故在 $T$ 上负定，$\left(\frac12,\frac12\right)$ 是严格极大值点。这说明二阶判据必须在切空间上读，否则会误判为「鞍点」。

## 相关页面

- [多元函数微分学](../calculus/multivariable-differential.md)：偏导数、全微分、方向导数与 Hessian 的计算版本，本页把这些对象统一成 Fréchet 导数。
- [线性映射与矩阵](../linear-algebra/axler-linear-maps.md)：线性映射、矩阵表示与可逆性，算子范数与 Jacobi 矩阵的代数基础。
- [度量空间](metric-spaces.md)：完备性与压缩映射原理，定理 5.1 的证明只用到这一条。
- [连续性与收敛性](continuity-convergence.md)：一致连续、一致收敛与极限交换，与本页的 Lipschitz 估计同源。
- [非线性方程求根](../numerical-analysis/nonlinear-equations.md)：Newton 法与不动点迭代，正是把定理 5.2 的线性化拿来反复求解。
- [重积分与场论公式](../calculus/multiple-integrals.md)：Jacobi 行列式作为重积分换元的伸缩因子。
- [数学分析索引](index.md)：本目录其余页面与阅读顺序。

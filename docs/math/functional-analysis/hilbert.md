# Hilbert 空间

有限维中，内积给出长度与角度，正交投影把向量分成子空间分量与垂直分量，正交基把向量写成坐标。无穷维中这套几何仍然成立，但最佳逼近元的存在依赖完备性，正交展开变成需要收敛性的级数。本页依次建立内积与正交几何、最佳逼近、Riesz 表示，最后刻画正交基并以伴随算子收束。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的完备性与列紧性，[赋范线性空间与 Banach 空间](banach-spaces.md) 的范数与算子语言，[内积空间与谱定理](../linear-algebra/axler-inner-product.md) 的有限维正交投影。后续：[共轭空间、弱收敛与自反空间](weak-convergence.md) 从 Riesz 表示推出自反性，[紧算子与谱](spectral.md) 用本页的伴随算子展开自伴紧算子的谱理论。

## 1. 内积、范数与 Cauchy–Schwarz 不等式

有限维中长度与夹角来自同一个二次型；无穷维中仍可这样定义，但必须固定内积的共轭位置。约定第一变元线性、第二变元共轭线性。

!!! abstract "定义 1.1（内积空间与 Hilbert 空间）"
    设 $X$ 是数域 $\mathbb{K}$（$\mathbb{R}$ 或 $\mathbb{C}$）上的线性空间。二元函数 $(\cdot,\cdot):X\times X\to\mathbb{K}$ 称为**内积**，若对 $x,y,z\in X$、$\alpha,\beta\in\mathbb{K}$ 有

    (i) $(x,\alpha y+\beta z)=\bar\alpha(x,y)+\bar\beta(x,z)$；

    (ii) $(x,y)=\overline{(y,x)}$；

    (iii) $(x,x)\ge0$，且 $(x,x)=0$ 当且仅当 $x=0$。

    由 (i)(ii) 可推出第一变元线性、第二变元共轭线性。称 $(X,(\cdot,\cdot))$ 为**内积空间**，记 $\|x\|=(x,x)^{1/2}$。若 $X$ 在此范数下完备，称 $X$ 为 **Hilbert 空间**。

典型例子是 $L^2(\Omega,\mu)$（平方可积函数空间，内积 $\int_\Omega u\bar v\,d\mu$）与 $\ell^2$（平方可和序列空间，内积 $\sum_{k\ge1}x_k\bar y_k$）；两者都是 Hilbert 空间。

!!! abstract "命题 1.1（Cauchy–Schwarz 不等式）"
    对内积空间中的 $x,y$，有 $|(x,y)|\le\|x\|\,\|y\|$，等号成立当且仅当 $x,y$ 线性相关。

??? note "证明"
    **要证**：$|(x,y)|\le\|x\|\,\|y\|$，并刻画等号。

    **已知**：内积公理；$\|x\|^2=(x,x)$。

    **第一步（二次式非负）**：若 $y=0$ 结论显然；以下设 $y\ne0$。对 $t\in\mathbb{R}$，由正定性

    $$0\le(x+ty,x+ty)=\|x\|^2+2t\operatorname{Re}(x,y)+t^2\|y\|^2.$$

    这是 $t$ 的非负二次式，判别式 $\le0$，故 $\operatorname{Re}(x,y)^2\le\|x\|^2\|y\|^2$。

    **第二步（复情形）**：取 $\theta$ 使 $e^{-i\theta}(x,y)=|(x,y)|$，把第一步用于 $x$ 与 $e^{i\theta}y$，得 $|(x,y)|\le\|x\|\|y\|$。

    **第三步（等号）**：在第二步的实值情形中，等号成立即判别式为零，二次式有实根 $t_0$，故 $x+t_0y=0$；反向由 $x=\lambda y$ 直接计算。$\square$

内积范数还满足**平行四边形等式**

$$\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2.$$

$\mathbb{R}^2$ 上的 $\ell^\infty$ 范数 $\|(x_1,x_2)\|_\infty=\max\{|x_1|,|x_2|\}$ 不满足它，故非内积范数。这个等式不只用于判别范数是否来自内积，也把极小化序列变成基本列（Cauchy 列）。

## 2. 正交、最佳逼近与正交投影

有了角度，可把一点「垂直地」投到集合上。有限维中是初等几何；无穷维中则靠完备性使极小化序列收敛。以下先对闭凸集证明最小范数元存在唯一，再取 $C-y$ 得到最佳逼近元。

!!! abstract "定义 2.1（正交与正交补）"
    若 $(x,y)=0$，称 $x,y$ **正交**，记 $x\perp y$。若 $x$ 与 $M$ 中每个元正交，记 $x\perp M$；称
    $$M^\perp=\{x\in X:x\perp M\}$$
    为 $M$ 的**正交补**。$M^\perp$ 是闭线性子空间。

!!! abstract "定理 2.1（闭凸集上的最小范数元）"
    设 $C$ 是 Hilbert 空间 $X$ 中的非空闭凸集，则存在唯一的 $x_0\in C$ 使
    $$\|x_0\|=\inf_{z\in C}\|z\|.$$

??? note "证明"
    **要证**：极小化序列收敛，极限取到最小范数且唯一。

    **已知**：$C$ 非空闭凸；平行四边形等式；$X$ 完备。

    **第一步（极小化序列）**：令 $d=\inf_{z\in C}\|z\|$，取 $x_n\in C$ 使 $\|x_n\|\to d$。

    **第二步（基本列）**：由 $\frac{x_m+x_n}{2}\in C$ 与平行四边形等式，

    $$\|x_m-x_n\|^2=2\|x_m\|^2+2\|x_n\|^2-4\left\|\frac{x_m+x_n}{2}\right\|^2\le2\|x_m\|^2+2\|x_n\|^2-4d^2\to0.$$

    **第三步（极限与唯一）**：由完备性、闭性与范数连续性得 $x_n\to x_0\in C$、$\|x_0\|=d$。若另有 $x_0'$ 取到 $d$，同一估计给出 $\|x_0-x_0'\|^2\le4d^2-4d^2=0$。$\square$

!!! abstract "定理 2.2（最佳逼近元及其刻画）"
    设 $C$ 是 $X$ 中的非空闭凸集，$y\in X$。则存在唯一的 $x_0\in C$ 使 $\|y-x_0\|=\inf_{x\in C}\|y-x\|$。对任意 $x_0\in C$，$x_0$ 是最佳逼近元当且仅当
    $$\operatorname{Re}(y-x_0,x_0-x)\ge0\qquad(x\in C).$$

??? note "证明"
    **要证**：最佳逼近元存在唯一，且上述变分不等式是充要条件。

    **已知**：定理 2.1；$C$ 非空闭凸。

    **第一步（存在唯一）**：$C-y=\{x-y:x\in C\}$ 非空闭凸，由定理 2.1 有唯一最小范数元 $z_0$。令 $x_0=z_0+y$，则 $\|y-x_0\|=\|z_0\|=\inf_{x\in C}\|y-x\|$；唯一性由 $z_0$ 的唯一性得到。

    **第二步（必要性）**：若 $x_0$ 最佳，对 $x\in C$ 与 $t\in[0,1]$ 有 $x_0+t(x-x_0)\in C$，故
    $$0\le\|y-x_0-t(x-x_0)\|^2-\|y-x_0\|^2=-2t\operatorname{Re}(y-x_0,x-x_0)+t^2\|x-x_0\|^2.$$
    除以 $t>0$ 并令 $t\downarrow0$，得 $\operatorname{Re}(y-x_0,x_0-x)\ge0$。

    **第三步（充分性）**：若不等式成立，则对 $x\in C$，
    $$\|y-x\|^2=\|y-x_0\|^2+2\operatorname{Re}(y-x_0,x_0-x)+\|x_0-x\|^2\ge\|y-x_0\|^2.$$

    **结论**：$x_0$ 是唯一最佳逼近元，且上述不等式刻画它。$\square$

!!! abstract "定理 2.3（正交分解与正交投影）"
    设 $M$ 是 $X$ 的闭线性子空间。则每个 $x\in X$ 有唯一分解 $x=y+z$，其中 $y\in M$、$z\in M^\perp$；映射 $P_M:x\mapsto y$ 是线性投影，且 $\|P_Mx\|\le\|x\|$ 对一切 $x\in X$ 成立、$\|x\|^2=\|y\|^2+\|z\|^2$。

??? note "证明"
    **要证**：正交分解存在唯一，$P_M$ 是线性压缩投影，并给出勾股等式。

    **已知**：定理 2.2；$M$ 是闭线性子空间；$M^\perp$ 是闭线性子空间。

    **第一步（正交性）**：由定理 2.2，令 $y$ 为 $x$ 在 $M$ 上的最佳逼近元，$z=x-y$。对 $m\in M$，有 $\operatorname{Re}(z,y-m)\ge0$。因为 $y-m$ 跑遍 $M$，对 $w=y-m$ 与 $-w$ 使用同一不等式得 $\operatorname{Re}(z,w)=0$；复情形再对 $iw$ 使用得 $\operatorname{Im}(z,w)=0$，故 $z\perp M$。

    **第二步（唯一与投影）**：若 $x=y+z=y'+z'$，则 $y-y'=z'-z\in M\cap M^\perp$；取 $w=y-y'$ 得 $(w,w)=0$，故 $y=y'$、$z=z'$。对 $x=y+z$、$x'=y'+z'$，$P_M(\alpha x+\beta x')=\alpha y+\beta y'$，故 $P_M$ 线性；对 $y\in M$ 有 $P_My=y$，故 $P_M^2=P_M$。

    **第三步（范数）**：由 $y\perp z$，$\|x\|^2=\|y\|^2+\|z\|^2$，于是 $\|P_Mx\|=\|y\|\le\|x\|$。

    **结论**：唯一分解成立，$P_M$ 是线性压缩投影。$\square$

## 3. Riesz 表示定理

记 $X^*$ 为 $X$ 上连续线性泛函全体，称为 $X$ 的**共轭空间**（对偶空间），其中 $\|f\|=\sup_{\|x\|\le1}|f(x)|$。在 $L^2(\Omega,\mu)$ 中，每个 $g$ 给出连续线性泛函 $f_g(u)=\int u\bar g\,d\mu$，且 $\|f_g\|=\|g\|$；Riesz 表示定理说：所有连续线性泛函都如此，且 $g$ 唯一。

!!! abstract "定理 3.1（Riesz 表示定理）"
    设 $f\in X^*$，则存在唯一的 $y_f\in X$，使
    $$f(x)=(x,y_f)\qquad(x\in X),$$
    且 $\|f\|=\|y_f\|$。

??? note "证明"
    **要证**：$f$ 由唯一向量 $y_f$ 经内积表示，且两者范数相等。

    **已知**：定理 2.3 的正交分解；$f$ 连续线性；$X$ 完备。

    **第一步（找单位向量）**：若 $f=0$，取 $y_f=0$。否则 $M=\ker f=\{x:f(x)=0\}$ 是闭真子空间；取 $x_1\notin M$，由定理 2.3 写成 $x_1=m+z$（$m\in M$、$z\in M^\perp$），其中 $z\ne0$。令 $x_0=z/\|z\|$，则 $\|x_0\|=1$ 且 $x_0\perp M$。

    **第二步（分解与表示）**：因 $x_0\notin M$，有 $f(x_0)\ne0$。对 $x\in X$ 令 $\alpha=f(x)/f(x_0)$、$y=x-\alpha x_0$，则 $x=\alpha x_0+y$、$y\in M$，且 $(x,x_0)=\alpha$。于是
    $$f(x)=\alpha f(x_0)=(x,\overline{f(x_0)}x_0),$$
    取 $y_f=\overline{f(x_0)}x_0$。

    **第三步（范数与唯一）**：由 Cauchy–Schwarz，$|f(x)|\le\|y_f\|\|x\|$，故 $\|f\|\le\|y_f\|$；取 $x=y_f$ 得 $\|f\|\ge\|y_f\|$，合得 $\|f\|=\|y_f\|$。若 $(x,y)=(x,y')$ 对一切 $x$ 成立，取 $x=y-y'$ 得 $y=y'$。$\square$

与有限维矩阵的情形一样，表示向量 $y_f$ 出现在第二变元，所以复情形下 $f\mapsto y_f$ 是共轭线性的；定理把 $X^*$ 中的每个泛函变成了 $X$ 中的一个向量。

## 4. 正交基、Bessel 不等式与 Parseval 等式

在 $\mathbb{R}^n$ 中，正交规范基让每个向量写成坐标的线性组合；无穷维中组合变成级数，收敛性由 Bessel 不等式保证，三个等价条件说明坐标不丢信息。

!!! abstract "定义 4.1（正交规范集、完备与正交基）"
    设 $S=\{e_\alpha\}_{\alpha\in A}\subset X$ 两两正交且 $\|e_\alpha\|=1$，称 $S$ 为**正交规范集**。若 $S^\perp=\{0\}$，称 $S$ **完备**；若每个 $x\in X$ 都可写成
    $$x=\sum_{\alpha\in A}(x,e_\alpha)e_\alpha,$$
    其中级数按有限部分和的极限理解，称 $S$ 是 $X$ 的一组**正交基**。

例如 $\ell^2$ 的标准基（第 $k$ 位为 $1$、其余为 $0$）是正交规范集，也是正交基。

!!! abstract "定理 4.1（Bessel 不等式）"
    设 $S=\{e_\alpha\}_{\alpha\in A}$ 是正交规范集，则对每个 $x\in X$，
    $$\sum_{\alpha\in A}|(x,e_\alpha)|^2\le\|x\|^2.$$

??? note "证明"
    **要证**：任意有限子集上的部分和不超过 $\|x\|^2$。

    **已知**：正交规范集；勾股定理。

    **第一步**：对有限个指标 $\alpha_1,\dots,\alpha_n$，令 $y=\sum_{i=1}^n(x,e_{\alpha_i})e_{\alpha_i}$，则 $x-y\perp y$，由勾股定理
    $$\|x\|^2=\|x-y\|^2+\|y\|^2\ge\|y\|^2=\sum_{i=1}^n|(x,e_{\alpha_i})|^2.$$

    **结论**：对一切有限子集取上确界即得。$\square$

!!! abstract "定理 4.2（三个等价条件）"
    设 $S=\{e_\alpha\}_{\alpha\in A}$ 是 Hilbert 空间 $X$ 中的正交规范集。则下列三条等价：

    (i) $S$ 是 $X$ 的正交基（每个 $x=\sum_{\alpha\in A}(x,e_\alpha)e_\alpha$）；

    (ii) $S$ 完备（$S^\perp=\{0\}$）；

    (iii) 对每个 $x\in X$ 有 Parseval 等式 $\|x\|^2=\sum_{\alpha\in A}|(x,e_\alpha)|^2$。

??? note "证明"
    **要证**：(i)$\Rightarrow$(ii)$\Rightarrow$(iii)$\Rightarrow$(i)。

    **已知**：Bessel 不等式；$S$ 正交规范；$X$ 完备。

    **第一步（构造投影）**：Bessel 不等式保证对每个 $x$，至多可数个 $(x,e_\alpha)$ 非零。部分和是 Cauchy 列，由完备性令 $Px=\sum_{\alpha\in A}(x,e_\alpha)e_\alpha$。则 $x-Px\perp S$，且
    $$\|x-Px\|^2=\|x\|^2-\sum_{\alpha\in A}|(x,e_\alpha)|^2.$$

    **第二步（(i) 推出 (ii)）**：若 $x\perp S$，则 $(x,e_\alpha)=0$ 对一切 $\alpha$，故 $Px=0$；由 (i) 得 $x=Px=0$。因此 $S^\perp=\{0\}$。

    **第三步（(ii) 推出 (iii)，再由 (iii) 推出 (i)）**：由 $x-Px\perp S$ 与 (ii) 得 $x-Px=0$，代入恒等式即得 Parseval 等式。反之，(iii) 说明 $\|x-Px\|=0$，故 $x=Px=\sum_\alpha(x,e_\alpha)e_\alpha$，即 (i)。$\square$

## 5. 伴随算子

矩阵的转置由 $(Ax,y)=(x,A^*y)$ 刻画；对固定 $y$，$x\mapsto(Tx,y)$ 是连续线性泛函，Riesz 表示给出 $T^*y$ 使 $(Tx,y)=(x,T^*y)$。这使 Hilbert 空间上的有界算子带有对偶运算。

!!! abstract "定义 5.1（伴随算子）"
    记 $\mathcal{B}(X)$ 为 $X$ 上全体有界线性算子，算子范数 $\|T\|=\sup_{\|x\|\le1}\|Tx\|$。设 $T\in\mathcal{B}(X)$。若 $T^*\in\mathcal{B}(X)$ 满足
    $$(Tx,y)=(x,T^*y)\qquad(x,y\in X),$$
    称 $T^*$ 为 $T$ 的**伴随算子**。

!!! abstract "定理 5.1（伴随算子的存在与性质）"
    设 $T,S\in\mathcal{B}(X)$，则 $T$ 有唯一伴随算子 $T^*\in\mathcal{B}(X)$，且

    (i) $\|T^*\|=\|T\|$，$(T^*)^*=T$；

    (ii) $(\alpha T+\beta S)^*=\bar\alpha T^*+\bar\beta S^*$ 对一切 $\alpha,\beta\in\mathbb{K}$ 成立；

    (iii) $(TS)^*=S^*T^*$。

??? note "证明"
    **要证**：$T^*$ 存在唯一，并满足上述三条。

    **已知**：定理 3.1；$T,S$ 有界线性；内积第一变元线性、第二变元共轭线性。

    **第一步（存在与唯一）**：固定 $y\in X$，$x\mapsto(Tx,y)$ 是连续线性泛函且 $|(Tx,y)|\le\|T\|\|x\|\|y\|$。由定理 3.1，存在唯一 $T^*y\in X$ 使 $(Tx,y)=(x,T^*y)$；各 $y$ 的表示唯一，故映射 $T^*$ 唯一。

    **第二步（线性、范数与对合）**：由第二变元的共轭线性与表示的唯一性，$T^*$ 线性。由
    $$|(x,T^*y)|=|(Tx,y)|\le\|T\|\|x\|\|y\|$$
    得 $\|T^*\|\le\|T\|$；对称地 $\|T\|\le\|T^*\|$，故 $\|T^*\|=\|T\|$。又对一切 $x,y$，
    $$(x,Ty)=\overline{(Ty,x)}=\overline{(y,T^*x)}=(T^*x,y),$$
    故 $(T^*)^*=T$。

    **第三步（运算）**：对 $x,y\in X$，
    $$((\alpha T+\beta S)x,y)=\alpha(Tx,y)+\beta(Sx,y)=\alpha(x,T^*y)+\beta(x,S^*y)=(x,\bar\alpha T^*y+\bar\beta S^*y),$$
    故 (ii) 成立。再由
    $$(TSx,y)=(Sx,T^*y)=(x,S^*T^*y)$$
    得 (iii)。$\square$

自伴算子（$T^*=T$）的谱理论将在 [紧算子与谱](spectral.md) 中展开。

## 例题

!!! example "例 6.1（最小二乘的正规方程）"
    设 $x,x_1,\dots,x_n$ 是 Hilbert 空间中的向量，$x_1,\dots,x_n$ 线性无关。求 $\lambda_1,\dots,\lambda_n$ 使 $\|x-\sum_{i=1}^n\lambda_ix_i\|$ 最小。

??? note "解答"
    令 $M=\operatorname{span}\{x_1,\dots,x_n\}$。$M$ 是有限维子空间，故闭。由定理 2.2，最佳逼近元 $x_0=\sum_i\lambda_ix_i$ 满足 $(x-x_0)\perp M$，即
    $$\sum_{i=1}^n\lambda_i(x_i,x_j)=(x,x_j)\qquad(j=1,\dots,n),$$
    即**正规方程**。系数矩阵 $(x_i,x_j)$ 是共轭对称正定矩阵（因 $x_i$ 线性无关），故解存在唯一。$\square$

!!! example "例 6.2（Parseval 等式与完备性）"
    在 $L^2[0,2\pi]$ 中，$e_n(t)=\frac{1}{\sqrt{2\pi}}e^{int}$（$n\in\mathbb{Z}$）。验证 $\{e_n\}$ 是正交规范集，对 $u(t)=e^{ikt}$ 写出 Parseval 等式，并说明若换成 $S=\{e_{2n}\}$ 会失去什么。

??? note "解答"
    由 $\int_0^{2\pi}e^{ikt}\,dt=0$（$k\ne0$）与 $(e_n,e_n)=1$ 得 $\{e_n\}$ 是正交规范集。对 $u(t)=e^{ikt}$，当 $n=k$ 时 $(u,e_n)=\sqrt{2\pi}$，否则为 $0$，于是
    $$\|u\|^2=2\pi=\sum_{n\in\mathbb{Z}}|(u,e_n)|^2.$$
    若只用 $S=\{e_{2n}\}$，则 $e_1\perp S$，左边 $\sum_n|(e_1,e_{2n})|^2=0$，而 $\|e_1\|^2=2\pi$，Parseval 等式失效；这说明定理 4.2 中的完备性条件不能去掉。$\square$

## 习题

1. 在连续函数空间 $C[a,b]$（配一致范数 $\|f\|_\infty=\max_{t\in[a,b]}|f(t)|$）上，证明不存在内积使 $(f,f)=\|f\|_\infty^2$。
2. 设 $M$ 是 Hilbert 空间 $X$ 的子集，证明 $(M^\perp)^\perp=\overline{\operatorname{span}M}$。
3. 设 $\{e_n\}$、$\{f_n\}$ 是 Hilbert 空间中的两个正交规范集，且 $\sum_{n=1}^\infty\|e_n-f_n\|^2<1$。证明：其中一个完备则另一个也完备。

??? note "习题答案"
    **1.** 若这样的内积存在，其诱导范数 $\|f\|=(f,f)^{1/2}$ 就是 $\|f\|_\infty$，故必满足平行四边形等式。取
    $$f(t)=\frac{t-a}{b-a},\qquad g(t)=1-f(t).$$
    则 $f+g=1$、$\|f+g\|_\infty=1$，$f-g=2f-1$、$\|f-g\|_\infty=1$，且 $\|f\|_\infty=\|g\|_\infty=1$；于是
    $$\|f+g\|_\infty^2+\|f-g\|_\infty^2=2\ne4=2\|f\|_\infty^2+2\|g\|_\infty^2,$$
    与平行四边形等式矛盾。

    **2.** 记 $N=\overline{\operatorname{span}M}$。$N$ 是闭线性子空间。由内积的连续性，$x\perp N$ 当且仅当 $x\perp\operatorname{span}M$ 当且仅当 $x\perp M$，故 $N^\perp=M^\perp$。由定理 2.3，每个 $x\in X$ 唯一分解为 $x=n+z$（$n\in N$、$z\in N^\perp$），且 $(N^\perp)^\perp=N$（若 $x\perp N^\perp$，则 $z\in N^\perp$ 与 $z\perp z$ 给出 $z=0$，故 $x=n\in N$）。于是
    $$(M^\perp)^\perp=(N^\perp)^\perp=N.$$

    **3.** 设 $\{e_n\}$ 完备而 $\{f_n\}$ 不完备，取 $x\ne0$ 使 $x\perp f_n$ 对一切 $n$ 成立。则 $(x,e_n)=(x,e_n-f_n)$，由 Cauchy–Schwarz 不等式，
    $$\sum_n|(x,e_n)|^2=\sum_n|(x,e_n-f_n)|^2\le\|x\|^2\sum_n\|e_n-f_n\|^2<\|x\|^2,$$
    与 $\{e_n\}$ 完备时的 Parseval 等式 $\sum_n|(x,e_n)|^2=\|x\|^2$ 矛盾。故 $\{f_n\}$ 完备。由于假设对两者对称，交换 $\{e_n\}$ 与 $\{f_n\}$ 得另一方向。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——完备性与列紧性。
- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——范数与算子语言。
- 先修：[内积空间与谱定理](../linear-algebra/axler-inner-product.md)——有限维正交投影与谱定理。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——一般 Banach 空间中对偶的替代品。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——自反性与弱收敛。
- 延伸：[紧算子与谱](spectral.md)——自伴紧算子的谱展开。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^2$ 的 Fourier 基与 Plancherel 定理。
- 延伸：[最小二乘问题](../numerical-linear-algebra/least-squares.md)——正规方程的数值求解与条件数。
- 上级：[数学](../index.md)。

# Hilbert 空间

内积在向量之间补上了「角度」，于是正交、投影、Fourier 展开这些几何操作在无穷维也说得通。本页从内积的三条公理与 Cauchy–Schwarz 不等式出发，证明闭凸集上的最佳逼近元存在唯一，得到正交分解与正交投影；再用 Riesz 表示定理把连续线性泛函等同于向量，最后用 Bessel 不等式与 Parseval 等式把「正交基」与「坐标」的关系讲完，并以伴随算子收尾。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的完备性与列紧性，[内积空间与谱定理](../linear-algebra/axler-inner-product.md) 的有限维内积空间与正交化。后续：[Banach 空间三大定理](banach-theorems.md) 把 Riesz 表示推广到对偶空间，[紧算子与谱](spectral.md) 在 Hilbert 空间上展开紧算子的谱理论；Fourier 展开见 [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，最小二乘的计算见 [最小二乘](../numerical-linear-algebra/least-squares.md)。

## 1. 内积、范数与 Cauchy–Schwarz 不等式

内积把「长度」和「夹角」一起编码：$(x,x)$ 给长度的平方，$(x,y)=0$ 给垂直。为了同时容纳实空间与复空间，约定内积对第一个变元线性、对第二个变元共轭线性。

!!! abstract "定义 1.1（内积空间）"
    设 $X$ 是复（或实）线性空间。二元函数 $(\cdot,\cdot):X\times X\to\mathbb{C}$ 称为**内积**，若对 $x,y,z\in X$、$\alpha,\beta\in\mathbb{C}$ 有

    (i) $(x,\alpha y+\beta z)=\bar\alpha(x,y)+\bar\beta(x,z)$；

    (ii) $(x,y)=\overline{(y,x)}$；

    (iii) $(x,x)\ge0$，且 $(x,x)=0$ 当且仅当 $x=0$。

    称 $(X,(\cdot,\cdot))$ 为**内积空间**；由 $\|x\|=(x,x)^{1/2}$ 定义的 $\|\cdot\|$ 是范数。若在此范数下完备，称 $X$ 为 **Hilbert 空间**。

条件 (ii) 与 (iii) 合起来保证 $(x,x)$ 是实数，$\|x\|$ 才有意义。典型例子是 $L^2(\Omega,\mu)$ 与 $\ell^2$，内积分别为 $\int u\bar v\,d\mu$ 与 $\sum_k x_k\bar y_k$。

!!! abstract "命题 1.1（Cauchy–Schwarz 不等式）"
    对内积空间中的 $x,y$，有 $|(x,y)|\le\|x\|\,\|y\|$，等号成立当且仅当 $x,y$ 线性相关。

??? note "证明"
    **要证**：$|(x,y)|\le\|x\|\,\|y\|$，并刻画等号。

    **已知**：内积公理；$\|x\|^2=(x,x)$。

    **第一步（实情形）**：设 $y\ne0$。对 $t\in\mathbb{R}$，由正定性

    $$0\le(x+ty,x+ty)=\|x\|^2+2t\operatorname{Re}(x,y)+t^2\|y\|^2.$$

    这是 $t$ 的非负二次式，判别式 $\le0$，即 $\operatorname{Re}(x,y)^2\le\|x\|^2\|y\|^2$。

    **第二步（复情形）**：取 $\theta$ 使 $e^{-i\theta}(x,y)=|(x,y)|$，把第一步用于 $x$ 与 $e^{i\theta}y$，得 $|(x,y)|\le\|x\|\|y\|$。

    **第三步（等号）**：等号成立即判别式为 $0$，二次式有实根 $t_0$，故 $x+t_0y=0$；反向由 $x=\lambda y$ 直接计算。$\square$

由内积导出的范数还满足**平行四边形等式**

$$\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2,$$

它把内积与一般范数区分开：$\mathbb{R}^2$ 的 $\ell^\infty$ 范数不满足它，故不能由内积导出。反过来，满足平行四边形等式的范数必来自某个内积（极化恒等式）。

## 2. 正交、最佳逼近与正交投影

有了角度，就可以把一点「垂直地」投到一个集合上。有限维中这是初等几何，无穷维中则要靠完备性：闭凸集上的最小距离点之所以存在，是因为极小化序列在平行四边形等式下自动成为基本列。

!!! abstract "定义 2.1（正交与正交补）"
    若 $(x,y)=0$，称 $x$ 与 $y$ **正交**，记 $x\perp y$。若 $x$ 与集合 $M$ 中每个元正交，记 $x\perp M$；称 $M^\perp=\{x:x\perp M\}$ 为 $M$ 的**正交补**。$M^\perp$ 恒为闭线性子空间。

!!! abstract "定理 2.1（闭凸集上的最小范数元）"
    设 $C$ 是 Hilbert 空间 $X$ 中的非空闭凸集，则存在唯一的 $x_0\in C$ 使 $\|x_0\|=\inf_{z\in C}\|z\|$。

??? note "证明"
    **要证**：极小化序列收敛，极限取到最小范数且唯一。

    **已知**：$C$ 闭、凸；平行四边形等式；下确界定义。

    **第一步（极小化序列）**：令 $d=\inf_{z\in C}\|z\|$，取 $x_n\in C$ 使 $\|x_n\|\to d$。

    **第二步（基本列）**：由平行四边形等式与 $\frac{x_m+x_n}{2}\in C$，

    $$\|x_m-x_n\|^2=2\|x_m\|^2+2\|x_n\|^2-4\left\|\frac{x_m+x_n}{2}\right\|^2\le2\|x_m\|^2+2\|x_n\|^2-4d^2\to0.$$

    **第三步（极限在 $C$ 中）**：由完备性 $x_n\to x_0$，由闭性 $x_0\in C$，由范数连续 $\|x_0\|=d$。

    **第四步（唯一）**：若 $\|x_0\|=\|x_0'\|=d$，同样计算得 $\|x_0-x_0'\|^2\le4d^2-4d^2=0$。$\square$

!!! abstract "推论 2.1（最佳逼近元）"
    设 $C$ 是 Hilbert 空间中的非空闭凸集，$y\in X$，则存在唯一的 $x_0\in C$ 使 $\|y-x_0\|=\inf_{x\in C}\|y-x\|$。

把定理 2.1 用于闭凸集 $C-\{y\}$ 即得。仅存在还不够，下面的变分不等式刻画了最佳逼近元。

!!! abstract "定理 2.2（最佳逼近的刻画）"
    设 $C$ 闭凸，$y\in X$。则 $x_0$ 是 $y$ 在 $C$ 上的最佳逼近元当且仅当

    $$\operatorname{Re}(y-x_0,x_0-x)\ge0\qquad(x\in C).$$

??? note "证明"
    **要证**：最佳逼近元等价于上述变分不等式。

    **已知**：对 $x\in C$ 与 $t\in[0,1]$，$x_0+t(x-x_0)\in C$。

    **第一步（必要性）**：令 $\varphi(t)=\|y-x_0-t(x-x_0)\|^2$，则 $\varphi$ 在 $t=0$ 取最小，故 $\varphi'(0)\ge0$；而 $\varphi'(0)=-2\operatorname{Re}(y-x_0,x-x_0)$，即得不等式。

    **第二步（充分性）**：若不等式成立，则对 $x\in C$，

    $$\|y-x\|^2=\|y-x_0\|^2+2\operatorname{Re}(y-x_0,x_0-x)+\|x_0-x\|^2\ge\|y-x_0\|^2.$$

    **结论**：$x_0$ 使距离最小。$\square$

当 $C$ 是闭线性子空间时，$x_0-x$ 跑遍 $C$，用 $-x$ 代替 $x$ 可把 $\ge0$ 加强为 $(y-x_0)\perp C$。

!!! abstract "推论 2.2（正交分解与正交投影）"
    设 $M$ 是 Hilbert 空间 $X$ 的闭线性子空间。则每个 $x\in X$ 有唯一分解 $x=y+z$，其中 $y\in M$、$z\in M^\perp$；映射 $P_M:x\mapsto y$ 是线性压缩投影，$\|x\|^2=\|y\|^2+\|z\|^2$。

$P_M$ 称为 $x$ 在 $M$ 上的**正交投影**，$y$ 就是 $x$ 在 $M$ 中的最佳逼近元。

## 3. Riesz 表示定理

在 $L^2$ 中，每个 $g$ 给出泛函 $f_g(u)=\int u\bar g$，且 $\|f_g\|=\|g\|$。Riesz 表示定理说：$L^2$ 上所有连续线性泛函都是这个样子，而且 $g$ 唯一。

!!! abstract "定理 3.1（Riesz 表示定理）"
    设 $f$ 是 Hilbert 空间 $X$ 上的连续线性泛函，则存在唯一的 $y_f\in X$，使

    $$f(x)=(x,y_f)\qquad(x\in X),$$

    且 $\|f\|=\|y_f\|$。

??? note "证明"
    **要证**：$f$ 由某个向量 $y_f$ 的内积表示，且表示唯一、范数相等。

    **已知**：正交分解（推论 2.2）；$f$ 连续线性。

    **第一步（化到零空间）**：若 $f=0$，取 $y_f=0$。否则 $M=\ker f$ 是闭真子空间，由推论 2.2 存在 $x_0\perp M$，$\|x_0\|=1$。

    **第二步（分解）**：任取 $x\in X$，令 $y=x-\frac{f(x)}{f(x_0)}x_0$，则 $f(y)=0$，故 $y\in M$。于是 $x=\alpha x_0+y$（$\alpha=\frac{f(x)}{f(x_0)}$），且 $(x,x_0)=\alpha$。

    **第三步（写出表示）**：$f(x)=\alpha f(x_0)=(x,x_0)f(x_0)=(x,\overline{f(x_0)}x_0)$，故可取 $y_f=\overline{f(x_0)}x_0$。

    **第四步（范数与唯一）**：由 Cauchy–Schwarz，$|f(x)|\le\|y_f\|\|x\|$，故 $\|f\|\le\|y_f\|$；取 $x=y_f$ 得 $\|f\|\ge\|y_f\|$。若 $(x,y)=(x,y')$ 对一切 $x$ 成立，取 $x=y-y'$ 得 $y=y'$。$\square$

Riesz 表示定理把「对偶空间」具体化为原空间：Hilbert 空间是自反的，$X^*$ 与 $X$ 等距同构。它也解释了为什么 $L^2$ 上的弱收敛就是「与每个 $g$ 的内积收敛」。

## 4. 正交基、Bessel 不等式与 Parseval 等式

在 $\mathbb{R}^n$ 中，一组正交规范基让每个向量写成坐标的线性组合。无穷维中「组合」变成级数，收敛性由 Bessel 不等式保证；三个等价条件说明「坐标不丢信息」。

!!! abstract "定义 4.1（正交规范集、完备与基）"
    设 $S=\{e_\alpha\}_{\alpha\in A}\subset X$，两两正交且 $\|e_\alpha\|=1$，称 $S$ **正交规范集**。若 $S^\perp=\{0\}$，称 $S$ **完备**；若每个 $x\in X$ 都可写成

    $$x=\sum_{\alpha\in A}(x,e_\alpha)e_\alpha,$$

    称 $S$ 是 $X$ 的一组**正交基**（封闭正交规范集）。

!!! abstract "定理 4.1（Bessel 不等式）"
    设 $S=\{e_\alpha\}$ 是正交规范集，则对每个 $x\in X$，

    $$\sum_{\alpha\in A}|(x,e_\alpha)|^2\le\|x\|^2.$$

??? note "证明"
    **要证**：任意有限子集上的部分和不超过 $\|x\|^2$。

    **已知**：正交规范集；勾股定理。

    **第一步**：对有限个指标 $\alpha_1,\dots,\alpha_n$，令 $y=\sum_{i=1}^n(x,e_{\alpha_i})e_{\alpha_i}$，则 $x-y\perp y$。

    **第二步**：由勾股定理 $\|x\|^2=\|x-y\|^2+\|y\|^2\ge\|y\|^2=\sum_{i=1}^n|(x,e_{\alpha_i})|^2$。

    **结论**：对一切有限子集成立，取上确界即得。$\square$

Bessel 不等式说明至多可数个 Fourier 系数非零，且 $\sum(x,e_\alpha)e_\alpha$ 在完备空间中收敛。

!!! abstract "定理 4.2（三个等价条件）"
    设 $S=\{e_\alpha\}$ 是 Hilbert 空间 $X$ 中的正交规范集。则下列三条等价：

    (i) $S$ 是基（每个 $x=\sum(x,e_\alpha)e_\alpha$）；

    (ii) $S$ 完备（$S^\perp=\{0\}$）；

    (iii) 对每个 $x\in X$ 有 Parseval 等式 $\|x\|^2=\sum_\alpha|(x,e_\alpha)|^2$。

??? note "证明"
    **要证**：(i)$\Rightarrow$(ii)$\Rightarrow$(iii)$\Rightarrow$(i)。

    **已知**：Bessel 不等式；$\|x-\sum(x,e_\alpha)e_\alpha\|^2=\|x\|^2-\sum|(x,e_\alpha)|^2$。

    **第一步（(i) 推出 (ii)）**：若 $x\perp S$，则 $x=\sum(x,e_\alpha)e_\alpha=0$。

    **第二步（(ii) 推出 (iii)）**：令 $y=x-\sum(x,e_\alpha)e_\alpha$，则 $y\perp S$；由完备性 $y=0$，代入恒等式即得 Parseval。

    **第三步（(iii) 推出 (i)）**：Parseval 说明 $\|x-\sum(x,e_\alpha)e_\alpha\|=0$，故 $x=\sum(x,e_\alpha)e_\alpha$。

    **结论**：三条等价。$\square$

!!! abstract "定理 4.3（可分 Hilbert 空间的模型）"
    可分 Hilbert 空间有至多可数的正交基。若基有 $N<\infty$ 个元，则 $X$ 同构于 $\mathbb{K}^N$；若基可数，则 $X$ 同构于 $\ell^2$。

证明用 Gram–Schmidt 把可数稠密子集正交化，再把 $x$ 对应到其 Fourier 系数列；Parseval 等式说明这是保内积的线性同构。典型例子：$L^2[0,2\pi]$ 中

$$e_n(t)=\frac{1}{\sqrt{2\pi}}e^{int}\qquad(n=0,\pm1,\pm2,\dots)$$

是正交基，Fourier 系数 $(u,e_n)=\frac{1}{\sqrt{2\pi}}\int_0^{2\pi}u(t)e^{-int}dt$，Parseval 等式就是 Fourier 级数的能量恒等式。

## 5. 伴随算子

矩阵的转置由 $(Ax,y)=(x,A^*y)$ 刻画；在 Hilbert 空间中，对每个固定的 $y$，$x\mapsto(Tx,y)$ 是连续线性泛函，Riesz 表示定理保证它由某个 $T^*y$ 的内积给出。

!!! abstract "定义 5.1（伴随算子）"
    设 $T:X\to X$ 是有界线性算子。若 $T^*:X\to X$ 满足

    $$(Tx,y)=(x,T^*y)\qquad(x,y\in X),$$

    称 $T^*$ 为 $T$ 的**伴随算子**。

!!! abstract "定理 5.1（伴随算子的存在与性质）"
    每个有界线性算子 $T$ 都有唯一伴随算子 $T^*$，且

    (i) $\|T^*\|=\|T\|$，$(T^*)^*=T$；

    (ii) $(\alpha T+\beta S)^*=\bar\alpha T^*+\bar\beta S^*$；

    (iii) $(TS)^*=S^*T^*$。

??? note "证明"
    **要证**：伴随算子存在唯一，并满足四条性质。

    **已知**：Riesz 表示定理；$|(Tx,y)|\le\|T\|\|x\|\|y\|$。

    **第一步（存在）**：固定 $y$，$x\mapsto(Tx,y)$ 是连续线性泛函，故存在唯一 $T^*y$ 使 $(Tx,y)=(x,T^*y)$。

    **第二步（线性与有界）**：由内积对第二变元的共轭线性，$T^*$ 线性；且 $\|T^*y\|\le\|T\|\|y\|$，故 $\|T^*\|\le\|T\|$。

    **第三步（等号与对合）**：由 $(T^*)^*=T$ 得 $\|T\|=\|(T^*)^*\|\le\|T^*\|$，故 $\|T^*\|=\|T\|$。

    **第四步（运算）**：$(\alpha T+\beta S)^*$ 与 $(TS)^*$ 按定义逐点验证，注意标量取共轭。$\square$

自伴算子满足 $T^*=T$，是紧算子谱理论的主角：它们的特征值全为实数，特征向量正交（见[紧算子与谱](spectral.md)）。

## 例题

!!! example "例 1.1（最小二乘的正规方程）"
    设 $x,x_1,\dots,x_n$ 是 Hilbert 空间中的向量且 $x_1,\dots,x_n$ 线性无关。求 $\lambda_1,\dots,\lambda_n$ 使 $\|x-\sum_{i=1}^n\lambda_ix_i\|$ 最小。

??? note "解答"
    令 $M=\operatorname{span}\{x_1,\dots,x_n\}$，它是闭子空间（有限维）。由推论 2.1 与定理 2.2，最佳逼近元 $x_0=\sum_i\lambda_ix_i$ 满足 $(x-x_0)\perp M$，即

    $$\left(x-\sum_{i=1}^n\lambda_ix_i,x_j\right)=0\qquad(j=1,\dots,n).$$

    这正是**正规方程**

    $$\sum_{i=1}^n\lambda_i(x_i,x_j)=(x,x_j)\qquad(j=1,\dots,n).$$

    系数矩阵 $(x_i,x_j)$ 正定（$x_i$ 线性无关），故解存在唯一。$\square$

!!! example "例 1.2（Parseval 等式的验证）"
    在 $L^2[0,2\pi]$ 中，$e_n(t)=\frac{1}{\sqrt{2\pi}}e^{int}$（$n\in\mathbb{Z}$）。验证 $\{e_n\}$ 是正交规范集，并对 $u(t)=e^{ikt}$ 写出 Parseval 等式。

??? note "解答"
    对 $m\ne n$，

    $$(e_n,e_m)=\frac{1}{2\pi}\int_0^{2\pi}e^{i(n-m)t}\,dt=\frac{1}{2\pi}\cdot\frac{e^{2\pi i(n-m)}-1}{i(n-m)}=0,$$

    且 $(e_n,e_n)=\frac{1}{2\pi}\int_0^{2\pi}1\,dt=1$。对 $u(t)=e^{ikt}$，

    $$(u,e_n)=\frac{1}{\sqrt{2\pi}}\int_0^{2\pi}e^{i(k-n)t}\,dt=\begin{cases}\sqrt{2\pi},&n=k,\\0,&n\ne k.\end{cases}$$

    于是 $\|u\|^2=2\pi$，而 $\sum_n|(u,e_n)|^2=2\pi$，Parseval 等式成立。$\square$

!!! example "例 1.3（积分算子的伴随）"
    设 $(\Omega,\mu)$ 是测度空间，$K\in L^2(\Omega\times\Omega)$，在实 $L^2(\Omega,\mu)$ 上定义

    $$(Tu)(x)=\int_\Omega K(x,y)u(y)\,d\mu(y).$$

    则 $T$ 有界，且 $(T^*v)(x)=\int_\Omega K(y,x)v(y)\,d\mu(y)$。

??? note "解答"
    由 Cauchy–Schwarz，

    $$\|Tu\|^2\le\int_\Omega\left(\int_\Omega|K(x,y)|^2d\mu(y)\right)\left(\int_\Omega|u(y)|^2d\mu(y)\right)d\mu(x)=\|K\|_{L^2}^2\|u\|^2,$$

    故 $T$ 有界。对 $u,v\in L^2$，由 Fubini 定理

    $$(Tu,v)=\int_\Omega\int_\Omega K(x,y)u(y)v(x)\,d\mu(y)\,d\mu(x)=\int_\Omega u(y)\left(\int_\Omega K(x,y)v(x)\,d\mu(x)\right)d\mu(y),$$

    故 $T^*v(y)=\int_\Omega K(x,y)v(x)\,d\mu(x)$；在实情形即 $K(y,x)$。$\square$

## 习题

1. 证明在 $C[a,b]$ 中不存在内积使 $(f,f)=\max_{t\in[a,b]}|f(t)|^2$。
2. 设 $M$ 是 Hilbert 空间 $X$ 的子集，证明 $(M^\perp)^\perp=\overline{\operatorname{span}M}$。
3. 设 $\{e_n\}$、$\{f_n\}$ 是 Hilbert 空间中的两个正交规范集，且 $\sum_{n=1}^\infty\|e_n-f_n\|^2<1$。证明：其中一个完备则另一个也完备。

??? note "习题答案"
    **1.** 若这样的内积存在，其范数必满足平行四边形等式。取 $f(t)=\frac{t-a}{b-a}$、$g=1-f$，则 $f+g=1$、$\|f+g\|=1$，$f-g=2f-1$，$\|f-g\|=1$；而 $2\|f\|^2+2\|g\|^2=2(1+1)=4$，与 $\|f+g\|^2+\|f-g\|^2=2$ 矛盾。

    **2.** 记 $N=\overline{\operatorname{span}M}$，它是闭子空间且 $N^\perp=M^\perp$。由正交分解，$X=N\oplus N^\perp$，故 $(M^\perp)^\perp=(N^\perp)^\perp=N$。（若 $M$ 已是闭子空间，右端就是 $M$。）

    **3.** 设 $\{e_n\}$ 完备而 $\{f_n\}$ 不完备，取 $x\ne0$ 使 $x\perp f_n$（$n\in\mathbb{N}$）。则 $(x,e_n)=(x,e_n-f_n)$，由 Bessel 不等式与 Cauchy–Schwarz，

    $$\sum_n|(x,e_n)|^2=\sum_n|(x,e_n-f_n)|^2\le\|x\|^2\sum_n\|e_n-f_n\|^2<\|x\|^2,$$

    与 $\{e_n\}$ 完备时的 Parseval 等式 $\sum_n|(x,e_n)|^2=\|x\|^2$ 矛盾。故 $\{f_n\}$ 完备；对称地，$\{f_n\}$ 完备推出 $\{e_n\}$ 完备。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——Hilbert 空间的定义就是完备内积空间，闭凸集上的极小化依赖完备性。
- 先修：[内积空间与谱定理](../linear-algebra/axler-inner-product.md)——有限维的正交化、正交投影与谱定理是本页的模型。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——Riesz 表示定理在一般 Banach 空间中的替代品是 Hahn–Banach 定理。
- 延伸：[紧算子与谱](spectral.md)——自伴紧算子的特征展开是 Parseval 等式的算子版本。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^2$ 的 Fourier 基与 Plancherel 定理。
- 延伸：[最小二乘](../numerical-linear-algebra/least-squares.md)——正规方程的数值求解与条件数。
- 上级：[数学](../index.md)。

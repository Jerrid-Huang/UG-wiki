# 向量范数与矩阵范数

数值线性代数中的误差估计与迭代法收敛分析都依赖对向量与矩阵大小的度量。本页建立向量 $p$ 范数、诱导矩阵范数与 Frobenius 范数，说明谱半径与范数的单向关系，并用条件数刻画线性方程组对数据扰动的灵敏度。这些度量是后续直接法主线与迭代法主线的共同语言。

!!! tip "前置与后续"
    前置：线性代数中的向量空间、内积与特征值；浮点误差背景见[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)。
    后续：[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)、[古典迭代法](classical-iteration.md)。

## 1. 向量范数

误差向量需要用一个数衡量其大小。范数把“长度”从 Euclid 空间推广到 $\mathbb{R}^n$，三条公理分别保证非负性、齐次性与三角不等式。

!!! abstract "定义 1.1（向量范数）"
    设 $\|\cdot\|:\mathbb{R}^n\to\mathbb{R}$。若它满足以下三条，则称为 $\mathbb{R}^n$ 上的**向量范数**（复向量空间上同样定义）：

    - **正定性**：$\|\boldsymbol{x}\|\ge0$，且 $\|\boldsymbol{x}\|=0$ 当且仅当 $\boldsymbol{x}=\boldsymbol{0}$；
    - **齐次性**：$\|\alpha\boldsymbol{x}\|=|\alpha|\,\|\boldsymbol{x}\|$，对一切 $\alpha\in\mathbb{R}$；
    - **三角不等式**：$\|\boldsymbol{x}+\boldsymbol{y}\|\le\|\boldsymbol{x}\|+\|\boldsymbol{y}\|$。

    由齐次性与三角不等式得反向三角不等式 $|\|\boldsymbol{x}\|-\|\boldsymbol{y}\||\le\|\boldsymbol{x}-\boldsymbol{y}\|$。

!!! abstract "定义 1.2（$p$ 范数）"
    对 $1\le p<\infty$ 定义

    $$\|\boldsymbol{x}\|_p=\left(\sum_{i=1}^n|x_i|^p\right)^{1/p},$$

    并约定 $\|\boldsymbol{x}\|_\infty=\max_{1\le i\le n}|x_i|$。$p=1,2,\infty$ 时分别称为 1 范数、2 范数与 $\infty$ 范数：

    $$\|\boldsymbol{x}\|_1=\sum_{i=1}^n|x_i|,\qquad \|\boldsymbol{x}\|_2=\sqrt{\boldsymbol{x}^T\boldsymbol{x}},\qquad \|\boldsymbol{x}\|_\infty=\max_{1\le i\le n}|x_i|.$$

!!! abstract "定理 1.1（范数的等价性）"
    设 $\|\cdot\|_\alpha$ 与 $\|\cdot\|_\beta$ 是 $\mathbb{R}^n$ 上任意两个范数，则存在只依赖于维数 $n$ 的常数 $c_1,c_2>0$，使

    $$c_1\|\boldsymbol{x}\|_\alpha\le\|\boldsymbol{x}\|_\beta\le c_2\|\boldsymbol{x}\|_\alpha,\qquad \boldsymbol{x}\in\mathbb{R}^n.$$

??? note "证明"
    **要证**：任意范数 $\|\cdot\|$ 与 $\|\cdot\|_2$ 等价。
    **已知**：$\|\cdot\|$ 满足范数公理，$\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 为标准基。
    **第一步**：令 $C=(\sum_{i=1}^n\|\boldsymbol{e}_i\|^2)^{1/2}$。由三角不等式与 Cauchy–Schwarz 不等式，

    $$\|\boldsymbol{x}\|=\left\|\sum_{i=1}^n x_i\boldsymbol{e}_i\right\|\le\sum_{i=1}^n|x_i|\,\|\boldsymbol{e}_i\|\le C\|\boldsymbol{x}\|_2.$$

    **第二步**：单位球面 $S=\{\boldsymbol{x}:\|\boldsymbol{x}\|_2=1\}$ 是紧集，连续函数 $\boldsymbol{x}\mapsto\|\boldsymbol{x}\|$ 在 $S$ 上取得正的最小值 $c$。于是对 $\boldsymbol{x}\ne\boldsymbol{0}$，

    $$\|\boldsymbol{x}\|=\|\boldsymbol{x}\|_2\left\|\frac{\boldsymbol{x}}{\|\boldsymbol{x}\|_2}\right\|\ge c\|\boldsymbol{x}\|_2.$$

    **结论**：任意两个范数等价，等价常数依赖维数 $n$。$\square$

由三角不等式与 Cauchy–Schwarz 不等式还可直接验证常用范数之间满足

$$\|\boldsymbol{x}\|_\infty\le\|\boldsymbol{x}\|_2\le\|\boldsymbol{x}\|_1\le\sqrt n\,\|\boldsymbol{x}\|_2\le n\|\boldsymbol{x}\|_\infty.$$

因此向量序列按任一种范数收敛等价于按分量收敛，迭代法的收敛性可以用最方便的范数检验。

## 2. 矩阵范数

全体 $n$ 阶实矩阵构成 $n^2$ 维向量空间，但直接把矩阵当向量度量会忽略乘法；矩阵范数还需与乘法相容。记 $I=I_n$ 为 $n$ 阶单位阵。

!!! abstract "定义 2.1（矩阵范数）"
    函数 $\|\cdot\|:\mathbb{R}^{n\times n}\to\mathbb{R}$ 若满足以下四条，则称为**矩阵范数**（复矩阵同样定义）：

    - **正定性**：$\|A\|\ge0$，且 $\|A\|=0$ 当且仅当 $A=0$；
    - **齐次性**：$\|\alpha A\|=|\alpha|\,\|A\|$；
    - **三角不等式**：$\|A+B\|\le\|A\|+\|B\|$；
    - **相容性（次乘性）**：$\|AB\|\le\|A\|\,\|B\|$。

    于是任意两个矩阵范数等价，矩阵序列收敛等价于元素收敛。

!!! abstract "定义 2.2（矩阵范数与向量范数相容）"
    若矩阵范数 $\|\cdot\|_M$ 与向量范数 $\|\cdot\|_v$ 满足

    $$\|A\boldsymbol{x}\|_v\le\|A\|_M\|\boldsymbol{x}\|_v,\qquad A\in\mathbb{R}^{n\times n},\ \boldsymbol{x}\in\mathbb{R}^n,$$

    则称二者相容。以下同时涉及两种范数时默认它们相容。

!!! abstract "定理 2.1（算子范数）"
    设 $\|\cdot\|$ 是 $\mathbb{R}^n$ 上的向量范数，定义

    $$\|A\|=\max_{\|\boldsymbol{x}\|=1}\|A\boldsymbol{x}\|,\qquad A\in\mathbb{R}^{n\times n}.$$

    则上式定义的是矩阵范数，且 $\|A\boldsymbol{x}\|\le\|A\|\,\|\boldsymbol{x}\|$；称它为向量范数**诱导的算子范数**。

??? note "证明"
    **要证**：上式定义的 $\|\cdot\|$ 满足矩阵范数的四条公理，并与原向量范数相容。
    **已知**：$\|\cdot\|$ 是 $\mathbb{R}^n$ 上的向量范数，单位球面 $S=\{\boldsymbol{x}:\|\boldsymbol{x}\|=1\}$ 是有界闭集。
    **第一步**：$\|A\boldsymbol{x}\|$ 在 $S$ 上连续，故最大值存在；对 $\boldsymbol{x}\ne\boldsymbol{0}$，$\|A\boldsymbol{x}\|/\|\boldsymbol{x}\|=\|A(\boldsymbol{x}/\|\boldsymbol{x}\|)\|\le\|A\|$，得相容性。
    **第二步**：若 $A\ne0$，取非零列 $\boldsymbol{a}_i=A\boldsymbol{e}_i$，由 $0<\|A\boldsymbol{e}_i\|\le\|A\|\,\|\boldsymbol{e}_i\|$ 得 $\|A\|>0$；齐次性直接由定义得到。
    **第三步**：取 $\|\boldsymbol{x}\|=1$ 使 $\|(A+B)\boldsymbol{x}\|=\|A+B\|$，得三角不等式；再取 $\|\boldsymbol{x}\|=1$ 使 $\|AB\boldsymbol{x}\|=\|AB\|$，得 $\|AB\|\le\|A\|\,\|B\boldsymbol{x}\|\le\|A\|\,\|B\|$。
    **结论**：四条公理成立，故 $\|\cdot\|$ 是算子范数并与原向量范数相容。$\square$

!!! abstract "定理 2.2（$1,2,\infty$ 算子范数）"
    设 $A=[a_{ij}]\in\mathbb{R}^{n\times n}$，记 $\lambda_{\max}(M)$ 为对称矩阵 $M$ 的最大特征值，则

    $$\|A\|_1=\max_{1\le j\le n}\sum_{i=1}^n|a_{ij}|,\qquad \|A\|_\infty=\max_{1\le i\le n}\sum_{j=1}^n|a_{ij}|,\qquad \|A\|_2=\sqrt{\lambda_{\max}(A^TA)}.$$

??? note "证明"
    **要证**：三式分别给出从属于 1、$\infty$、2 范数的算子范数。
    **已知**：$A\ne0$，记 $A=[\boldsymbol{a}_1,\dots,\boldsymbol{a}_n]$；$A^TA$ 的特征值为 $\lambda_1\ge\cdots\ge\lambda_n\ge0$，对应单位正交特征向量 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$。
    **第一步**：设 $\delta=\max_j\|\boldsymbol{a}_j\|_1$。对 $\|\boldsymbol{x}\|_1=1$ 有 $\|A\boldsymbol{x}\|_1\le\sum_j|x_j|\|\boldsymbol{a}_j\|_1\le\delta$，取 $\boldsymbol{x}=\boldsymbol{e}_{j_0}$ 时取等号，故 $\|A\|_1=\delta$。
    **第二步**：设 $\eta=\max_i\sum_j|a_{ij}|$，第 $k$ 行达到最大。对 $\|\boldsymbol{x}\|_\infty=1$ 有 $\|A\boldsymbol{x}\|_\infty\le\eta$；取 $x_j=\operatorname{sgn}(a_{kj})$ 时等号成立，故 $\|A\|_\infty=\eta$。
    **第三步**：$\|A\|_2^2=\max_{\|\boldsymbol{x}\|_2=1}\boldsymbol{x}^TA^TA\boldsymbol{x}$。写 $\boldsymbol{x}=\sum_i\alpha_i\boldsymbol{v}_i$，$\sum_i\alpha_i^2=1$，则 $\boldsymbol{x}^TA^TA\boldsymbol{x}=\sum_i\lambda_i\alpha_i^2\le\lambda_1$，取 $\boldsymbol{x}=\boldsymbol{v}_1$ 时取等号。
    **结论**：$\|A\|_1$、$\|A\|_\infty$、$\|A\|_2$ 分别为最大列和、最大行和与 $\sqrt{\lambda_{\max}(A^TA)}$。$\square$

矩阵 1、$\infty$ 范数分别称为列和范数与行和范数，可直接由 $n^2$ 个元素计算；$\|A\|_2$ 称为谱范数，需计算 $A^TA$ 的最大特征值。Frobenius 范数则把矩阵看成 $\mathbb{R}^{n^2}$ 中的向量，计算它只需 $n^2$ 次平方求和。

!!! abstract "定义 2.3（Frobenius 范数）"
    矩阵的 **Frobenius 范数** 定义为

    $$\|A\|_F=\left(\sum_{i,j=1}^n|a_{ij}|^2\right)^{1/2}=\sqrt{\operatorname{tr}(A^TA)}.$$

    它与向量 2 范数相容，即 $\|A\boldsymbol{x}\|_2\le\|A\|_F\|\boldsymbol{x}\|_2$，且对正交矩阵 $Q$ 有 $\|QA\|_F=\|A\|_F=\|AQ\|_F$。由 $\|I_n\|_F=\sqrt n\ne1$ 知，$n>1$ 时 $\|\cdot\|_F$ 不是算子范数。

## 3. 谱半径与 Neumann 级数

迭代法的收敛性最终由迭代矩阵的谱半径决定；本页的 $\rho$ 专指谱半径，LU 误差分析中的增长因子是另一概念，见[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。本节给出谱半径与矩阵范数的关系及几何级数 $I+A+A^2+\cdots$ 的收敛判据。

!!! abstract "定义 3.1（谱半径）"
    设 $A\in\mathbb{C}^{n\times n}$ 的特征值为 $\lambda_1,\dots,\lambda_n$，称

    $$\rho(A)=\max_{1\le i\le n}|\lambda_i|$$

    为 $A$ 的**谱半径**（spectral radius）。

!!! abstract "定理 3.1（谱半径与矩阵范数）"
    设 $A\in\mathbb{C}^{n\times n}$，则

    1. 对任意矩阵范数 $\|\cdot\|$，有 $\rho(A)\le\|A\|$；
    2. 对任意 $\varepsilon>0$，存在由向量范数诱导的算子范数 $\|\cdot\|_\varepsilon$，使 $\|A\|_\varepsilon\le\rho(A)+\varepsilon$。

??? note "证明"
    **要证**：上述 (1) 与 (2)。
    **已知**：Jordan 标准形 $X^{-1}AX=J$，$J$ 的对角元为 $\lambda_i$，上超对角元 $\delta_i\in\{0,1\}$。
    **第一步**：取对应满足 $|\lambda|=\rho(A)$ 的特征值的特征向量 $\boldsymbol{x}\ne0$。由 $\boldsymbol{x}\boldsymbol{e}_1^T\ne0$ 与次乘性，

    $$\rho(A)\|\boldsymbol{x}\boldsymbol{e}_1^T\|=\|\lambda\boldsymbol{x}\boldsymbol{e}_1^T\|=\|A\boldsymbol{x}\boldsymbol{e}_1^T\|\le\|A\|\|\boldsymbol{x}\boldsymbol{e}_1^T\|,$$

    约去正数得 $\rho(A)\le\|A\|$。
    **第二步**：令 $D_\varepsilon=\operatorname{diag}(1,\varepsilon,\dots,\varepsilon^{n-1})$，则 $D_\varepsilon^{-1}JD_\varepsilon$ 的对角元为 $\lambda_i$、上超对角元为 $\varepsilon\delta_i$。定义 $\|G\|_\varepsilon=\|D_\varepsilon^{-1}X^{-1}GXD_\varepsilon\|_\infty$，它是由向量范数 $\|\boldsymbol{x}\|_{XD_\varepsilon}=\|(XD_\varepsilon)^{-1}\boldsymbol{x}\|_\infty$ 诱导的算子范数。
    **第三步**：

    $$\|A\|_\varepsilon=\|D_\varepsilon^{-1}JD_\varepsilon\|_\infty=\max_{1\le i\le n}\left(|\lambda_i|+\varepsilon|\delta_i|\right)\le\rho(A)+\varepsilon,$$

    其中 $\delta_n=0$。
    **结论**：$\rho(A)\le\|A\|$ 对一切矩阵范数成立，且 $\rho(A)$ 是算子范数的下确界。$\square$

定理 3.1 说明 $\|A\|$ 是 $\rho(A)$ 的上界，但反向不成立：$\rho(A)$ 可以远小于 $\|A\|$，例如 $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 有 $\rho(A)=0$ 而 $\|A\|_2=1$。

!!! abstract "定理 3.2（幂序列与 Neumann 级数）"
    设 $A\in\mathbb{C}^{n\times n}$，则下列命题等价：

    1. $\lim_{k\to\infty}A^k=0$；
    2. $\rho(A)<1$；
    3. $\sum_{k=0}^\infty A^k$ 收敛。

    当它们成立时 $\sum_{k=0}^\infty A^k=(I-A)^{-1}$；且可取算子范数使 $\|A\|<1$，在该范数下对一切 $m\ge0$ 有

    $$\left\|(I-A)^{-1}-\sum_{k=0}^m A^k\right\|\le\frac{\|A\|^{m+1}}{1-\|A\|}.$$

??? note "证明"
    **要证**：$A^k\to0$、$\rho(A)<1$、$\sum A^k$ 收敛三者等价，且成立时和为 $(I-A)^{-1}$ 并给出余项界。
    **已知**：定理 3.1。
    **第一步**：若 $A^k\to0$，取 $|\lambda|=\rho(A)$，则 $\lambda^k$ 是 $A^k$ 的特征值，故 $\rho(A)^k\le\|A^k\|_2\to0$，得 $\rho(A)<1$；反之若 $\rho(A)<1$，由定理 3.1 取算子范数使 $\|A\|<1$，则 $\|A^k\|\le\|A\|^k\to0$，故 $A^k\to0$。
    **第二步**：当 $\rho(A)<1$ 时取上述算子范数。对 $l>m$，

    $$\left\|\sum_{k=m+1}^lA^k\right\|\le\sum_{k=m+1}^l\|A\|^k\le\frac{\|A\|^{m+1}}{1-\|A\|},$$

    故部分和构成 Cauchy 列，级数收敛；若 $\rho(A)\ge1$，则由上一步 $A^k$ 不趋于零，级数发散。
    **第三步**：由 $(I-A)\sum_{k=0}^mA^k=I-A^{m+1}$ 及 $A^{m+1}\to0$ 得级数和为 $(I-A)^{-1}$；上式令 $l\to\infty$ 得余项估计。
    **结论**：三者等价，级数和与余项估计成立。$\square$

!!! abstract "推论 3.1（$I-A$ 的逆的估计）"
    设矩阵范数 $\|\cdot\|$ 满足 $\|I\|=1$，若 $\|A\|<1$，则 $I-A$ 可逆，且

    $$\|(I-A)^{-1}\|\le\frac1{1-\|A\|}.$$

??? note "证明"
    **要证**：$I-A$ 可逆且逆的范数不超过 $1/(1-\|A\|)$。
    **已知**：$\|I\|=1$，$\|A\|<1$，故 $\rho(A)\le\|A\|<1$。
    **第一步**：由 $(I-A)\sum_{k=0}^mA^k=I-A^{m+1}\to I$ 知 $I-A$ 可逆且 $(I-A)^{-1}=\sum_{k=0}^\infty A^k$；对任意 $m$，

    $$\left\|\sum_{k=0}^mA^k\right\|\le\sum_{k=0}^m\|A\|^k\le\frac1{1-\|A\|}.$$

    **第二步**：令 $m\to\infty$ 并利用范数的连续性，得 $\|(I-A)^{-1}\|\le1/(1-\|A\|)$。
    **结论**：$I-A$ 可逆且逆的范数有上界 $1/(1-\|A\|)$。$\square$

## 4. 线性方程组的条件数与灵敏度

实际数据 $A,\boldsymbol{b}$ 总带误差，解的误差不仅取决于扰动大小，更取决于矩阵本身的性质。记 $u$ 为机器精度（单位舍入）。本节引入条件数，给出解的扰动界及其几何意义，并讨论有限精度下的病态放大。

!!! abstract "定义 4.1（条件数）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，称

    $$\kappa(A)=\|A\|\,\|A^{-1}\|$$

    为方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的**条件数**（condition number）。强调范数时记 $\kappa_p(A)=\|A\|_p\|A^{-1}\|_p$；$A$ 奇异时约定 $\kappa(A)=\infty$。$\kappa(A)$ 很大时称问题**病态**，否则称**良态**。

由范数等价性，不同范数下的条件数仅相差与维数 $n$ 有关的常数：

$$\frac1n\kappa_2(A)\le\kappa_1(A)\le n\kappa_2(A),\qquad \frac1n\kappa_\infty(A)\le\kappa_2(A)\le n\kappa_\infty(A).$$

因此一个矩阵在一种范数下病态，在另一种范数下也病态；$\kappa_1$ 与 $\kappa_\infty$ 之间相差至多 $n^2$。

!!! abstract "定理 4.1（解对扰动的灵敏度）"
    设 $\|\cdot\|$ 同时表示相容的矩阵范数与向量范数，且 $\|I\|=1$；$A$ 非奇异，$\boldsymbol{b}\ne0$，且 $\|A^{-1}\|\,\|\delta A\|<1$。若

    $$A\boldsymbol{x}=\boldsymbol{b},\qquad (A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b},$$

    则

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\kappa(A)}{1-\kappa(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta A\|}{\|A\|}+\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}\right).$$

??? note "证明"
    **要证**：上述相对误差上界。
    **已知**：$A\boldsymbol{x}=\boldsymbol{b}$ 与 $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$，且 $\|A^{-1}\|\|\delta A\|<1$。
    **第一步**：两式相减得 $(A+\delta A)\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\boldsymbol{x}$。对 $B=-A^{-1}\delta A$ 有 $\|B\|\le\|A^{-1}\|\|\delta A\|<1$，由推论 3.1，$I-B=I+A^{-1}\delta A$ 可逆且 $\|(I+A^{-1}\delta A)^{-1}\|\le1/(1-\|A^{-1}\|\|\delta A\|)$，故 $A+\delta A$ 可逆。
    **第二步**：于是 $\delta\boldsymbol{x}=(I+A^{-1}\delta A)^{-1}A^{-1}(\delta\boldsymbol{b}-\delta A\boldsymbol{x})$，取范数得

    $$\|\delta\boldsymbol{x}\|\le\frac{\|A^{-1}\|}{1-\|A^{-1}\|\|\delta A\|}(\|\delta\boldsymbol{b}\|+\|\delta A\|\|\boldsymbol{x}\|).$$

    **第三步**：两边除以 $\|\boldsymbol{x}\|$（由 $\boldsymbol{b}\ne0$ 得 $\boldsymbol{x}\ne0$），并用 $\|\boldsymbol{b}\|\le\|A\|\|\boldsymbol{x}\|$ 与 $\kappa(A)=\|A\|\|A^{-1}\|$，即得所证上界。
    **结论**：扰动被因子 $\kappa(A)$ 放大。$\square$

!!! abstract "定理 4.2（条件数的几何意义）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，则

    $$\min\left\{\frac{\|\delta A\|_2}{\|A\|_2}: A+\delta A\text{ 奇异}\right\}=\frac1{\|A\|_2\|A^{-1}\|_2}=\frac1{\kappa_2(A)}.$$

??? note "证明"
    **要证**：$A$ 到全体奇异矩阵的相对距离等于 $1/\kappa_2(A)$。
    **已知**：$\|\cdot\|_2$ 是算子范数且 $\|I\|_2=1$；存在 $\|\boldsymbol{x}\|_2=1$ 使 $\|A^{-1}\boldsymbol{x}\|_2=\|A^{-1}\|_2$。
    **第一步**：$A+\delta A=A(I+A^{-1}\delta A)$。若 $\|A^{-1}\|_2\|\delta A\|_2<1$，由推论 3.1 知 $I+A^{-1}\delta A$ 可逆，故 $A+\delta A$ 非奇异；因此使 $A+\delta A$ 奇异的 $\delta A$ 必满足 $\|\delta A\|_2\ge1/\|A^{-1}\|_2$。
    **第二步**：取上述 $\boldsymbol{x}$，令 $\boldsymbol{y}=A^{-1}\boldsymbol{x}/\|A^{-1}\boldsymbol{x}\|_2$，$\delta A=-\boldsymbol{x}\boldsymbol{y}^T/\|A^{-1}\|_2$，则 $\|\boldsymbol{y}\|_2=1$ 且 $(A+\delta A)\boldsymbol{y}=0$。
    **第三步**：$\|\delta A\|_2=\|\boldsymbol{x}\boldsymbol{y}^T\|_2/\|A^{-1}\|_2=1/\|A^{-1}\|_2$，因 $\|\boldsymbol{x}\|_2=\|\boldsymbol{y}\|_2=1$，故下界可达。
    **结论**：除以 $\|A\|_2$ 即得结论。$\square$

设 $\tilde{\boldsymbol{x}}$ 为近似解，残差 $\boldsymbol{r}=\boldsymbol{b}-A\tilde{\boldsymbol{x}}$，误差 $\boldsymbol{e}=\tilde{\boldsymbol{x}}-\boldsymbol{x}$ 满足 $A\boldsymbol{e}=-\boldsymbol{r}$，故

$$\frac{\|\boldsymbol{e}\|}{\|\boldsymbol{x}\|}\le\kappa(A)\frac{\|\boldsymbol{r}\|}{\|\boldsymbol{b}\|}.$$

小残差不等于小误差：病态矩阵的 $\kappa(A)$ 很大，即使残差在机器精度量级，解的相对误差仍可能达到 $\kappa(A)u$ 量级，需要提高精度或改用更稳定的分解（如列主元 LU、QR）与迭代改进。

## 例题

!!! example "例 5.1（范数计算）"
    设 $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，求 $\|A\|_1$、$\|A\|_\infty$、$\|A\|_F$、$\|A\|_2$ 与 $\rho(A)$，并比较 $\rho(A)$ 与 $\|A\|_2$。

??? note "解答"
    **解**：$\|A\|_1=6$，$\|A\|_\infty=7$，$\|A\|_F=\sqrt{30}\approx5.477$。由 $A^TA=\begin{pmatrix}10&14\\14&20\end{pmatrix}$ 得 $\lambda_{\max}=15+\sqrt{221}\approx29.866$，故 $\|A\|_2\approx5.465$。又 $A$ 的特征值为 $(5\pm\sqrt{33})/2$，故 $\rho(A)\approx5.372\le\|A\|_2$。

!!! example "例 5.2（病态方程组与舍入放大）"
    设

    $$A=\begin{pmatrix}2.0002&1.9998\\1.9998&2.0002\end{pmatrix},\qquad \boldsymbol{b}=(4,4)^T,$$

    $\boldsymbol{x}=(1,1)^T$ 是解。取 $\delta\boldsymbol{b}=(2\times10^{-4},-2\times10^{-4})^T$，求 $\kappa_\infty(A)$，并说明有限精度下右端扰动如何被放大。

??? note "解答"
    **解**：新解为 $\tilde{\boldsymbol{x}}=(1.5,0.5)^T$。由 $\|A\|_\infty=4$ 与

    $$A^{-1}=\frac1{0.0016}\begin{pmatrix}2.0002&-1.9998\\-1.9998&2.0002\end{pmatrix},\qquad \|A^{-1}\|_\infty=2500,$$

    得 $\kappa_\infty(A)=10000$。而 $\|\delta\boldsymbol{b}\|_\infty/\|\boldsymbol{b}\|_\infty=5\times10^{-5}$，$\|\tilde{\boldsymbol{x}}-\boldsymbol{x}\|_\infty/\|\boldsymbol{x}\|_\infty=1/2$，放大倍数为 $10000$。若在 5 位十进制浮点（$u=5\times10^{-5}$）下计算，右端扰动的相对大小恰在一个舍入单位量级，却已导致约 $50\%$ 的解误差；这正是 $\kappa(A)u$ 量级的病态放大。

## 习题

1. 证明 $\|\boldsymbol{x}\|_2\le\|\boldsymbol{x}\|_1\le\sqrt n\|\boldsymbol{x}\|_2$，并说明两个常数不能改进。
2. 设 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，求 $\kappa_1(A)$、$\kappa_\infty(A)$、$\kappa_2(A)$；并证明对任意非奇异矩阵与任意算子范数有 $\kappa(A)\ge1$。

??? note "习题答案"
    **1.** 因 $\sum_i x_i^2\le(\sum_i|x_i|)^2$ 得 $\|\boldsymbol{x}\|_2\le\|\boldsymbol{x}\|_1$；由 Cauchy–Schwarz 不等式得 $\|\boldsymbol{x}\|_1\le\sqrt n\|\boldsymbol{x}\|_2$。取 $\boldsymbol{x}=\boldsymbol{e}_1$ 时第一式取等，取 $\boldsymbol{x}=(1,\dots,1)^T$ 时第二式取等，故常数 $1$ 与 $\sqrt n$ 均不可改进。

    **2.** $\|A\|_1=\|A\|_\infty=3$，$A^{-1}=\frac13\begin{pmatrix}2&1\\1&2\end{pmatrix}$，故 $\|A^{-1}\|_1=\|A^{-1}\|_\infty=1$，得 $\kappa_1(A)=\kappa_\infty(A)=3$。$A$ 的特征值为 $1,3$，故 $\|A\|_2=3$；$A^{-1}$ 的特征值为 $1,1/3$，故 $\|A^{-1}\|_2=1$，得 $\kappa_2(A)=3$。对算子范数有 $\|I\|=1$，由 $I=AA^{-1}$ 得 $1=\|I\|\le\|A\|\|A^{-1}\|=\kappa(A)$。

## 相关页面

- 先修：[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)
- 后续：[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)、[古典迭代法](classical-iteration.md)
- 相关：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)、[最小二乘问题](least-squares.md)

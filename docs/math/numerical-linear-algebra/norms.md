# 向量范数与矩阵范数

数值线性代数中的两个核心问题——误差有多大、迭代是否收敛——都需要用“大小”来度量。本页定义向量范数与矩阵范数，给出 $p$ 范数与算子范数的常用公式，讨论谱半径与范数的关系，并用条件数刻画线性方程组解对扰动的敏感程度。

!!! tip "前置与后续"
    前置：线性代数中的向量空间、内积与特征值。后续阅读：[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)、[古典迭代法](classical-iteration.md)；浮点误差背景见[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)。

## 1. 向量范数

### 1.1 范数的定义

!!! abstract "定义 1.1（向量范数）"
    设 $V$ 是 $\mathbb{R}^n$ 上的实向量空间。若函数 $\|\cdot\|:V\to\mathbb{R}$ 满足以下三条公理：
    
    - **正定性**：$\|\boldsymbol{x}\|\ge 0$，且 $\|\boldsymbol{x}\|=0$ 当且仅当 $\boldsymbol{x}=\boldsymbol{0}$；
    - **齐次性**：对任意 $\alpha\in\mathbb{R}$，$\|\alpha\boldsymbol{x}\|=|\alpha|\,\|\boldsymbol{x}\|$；
    - **三角不等式**：$\|\boldsymbol{x}+\boldsymbol{y}\|\le\|\boldsymbol{x}\|+\|\boldsymbol{y}\|$，
    
    则称 $\|\cdot\|$ 为 $V$ 上的一个**范数**（norm）。

范数把“长度”从 Euclid 空间推广到一般向量空间：三条公理分别保证非负性、缩放一致性与“两点之间直线最短”。在数值分析中，范数给出误差大小的统一度量，也给出迭代收敛的判据。

### 1.2 p 范数

!!! abstract "定义 1.2（p 范数）"
    对 $1\le p<\infty$，定义
    
    $$\|\boldsymbol{x}\|_p=\left(\sum_{i=1}^{n}|x_i|^p\right)^{1/p}.$$
    
    当 $p\to\infty$ 时该式极限为 $\max_i|x_i|$，故约定 $\|\boldsymbol{x}\|_\infty=\max_{1\le i\le n}|x_i|$。$p=1,2,\infty$ 三种情形分别称为 **1 范数**、**2 范数**（Euclid 范数）与 **$\infty$ 范数**（最大范数）。

$p=2$ 的范数由内积 $\boldsymbol{x}^T\boldsymbol{y}=\sum_i x_iy_i$ 诱导：$\|\boldsymbol{x}\|_2=\sqrt{\boldsymbol{x}^T\boldsymbol{x}}$。$p=1$ 与 $p=\infty$ 的几何单位球分别是菱形与正方形，而 2 范数的单位球是圆——这一差别说明不同范数对“大小”的理解并不相同。

!!! example "例 1.1"
    设 $\boldsymbol{x}=(3,-4,0,2)^T$，求 $\|\boldsymbol{x}\|_1$、$\|\boldsymbol{x}\|_2$ 与 $\|\boldsymbol{x}\|_\infty$。

??? note "解答"
    
    $$\|\boldsymbol{x}\|_1=3+4+0+2=9,\qquad \|\boldsymbol{x}\|_2=\sqrt{9+16+0+4}=\sqrt{29},$$
    
    $$\|\boldsymbol{x}\|_\infty=\max\{3,4,0,2\}=4.$$
    
    可见同一向量的不同范数可以相差一个与 $n$ 有关的常数，这正是下一小节要量化的内容。

### 1.3 范数的等价性

!!! abstract "定理 1.1（范数的等价性）"
    设 $\|\cdot\|_\alpha$ 与 $\|\cdot\|_\beta$ 是 $\mathbb{R}^n$ 上的任意两个范数，则存在常数 $c_1,c_2>0$，使得对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 有
    
    $$c_1\|\boldsymbol{x}\|_\alpha\le\|\boldsymbol{x}\|_\beta\le c_2\|\boldsymbol{x}\|_\alpha.$$
    
    特别地，对 $1$、$2$、$\infty$ 范数有
    
    $$\|\boldsymbol{x}\|_\infty\le\|\boldsymbol{x}\|_2\le\|\boldsymbol{x}\|_1\le n\|\boldsymbol{x}\|_\infty,\qquad \|\boldsymbol{x}\|_2\le\sqrt{n}\,\|\boldsymbol{x}\|_\infty.$$

??? note "证明"
    只需证明任意范数 $\|\cdot\|$ 与 $\|\cdot\|_2$ 等价。记 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 为标准基，由三角不等式与 Cauchy–Schwarz 不等式，
    
    $$\|\boldsymbol{x}\|=\left\|\sum_{i=1}^{n}x_i\boldsymbol{e}_i\right\|\le\sum_{i=1}^{n}|x_i|\,\|\boldsymbol{e}_i\|\le\left(\sum_{i=1}^{n}\|\boldsymbol{e}_i\|^2\right)^{1/2}\|\boldsymbol{x}\|_2.$$
    
    记 $C=\left(\sum_{i=1}^{n}\|\boldsymbol{e}_i\|^2\right)^{1/2}$，则 $\|\boldsymbol{x}\|\le C\|\boldsymbol{x}\|_2$。另一方面，单位球面 $S=\{\boldsymbol{x}:\|\boldsymbol{x}\|_2=1\}$ 是紧集，连续函数 $\boldsymbol{x}\mapsto\|\boldsymbol{x}\|$ 在 $S$ 上取得正的最小值 $c$。对任意 $\boldsymbol{x}\ne\boldsymbol{0}$，由齐次性
    
    $$\|\boldsymbol{x}\|=\|\boldsymbol{x}\|_2\left\|\frac{\boldsymbol{x}}{\|\boldsymbol{x}\|_2}\right\|\ge c\|\boldsymbol{x}\|_2.$$
    
    于是 $\|\cdot\|$ 与 $\|\cdot\|_2$ 等价，再由等价关系的传递性得任意两个范数等价。$\square$

等价性的意义在于：讨论收敛性、误差趋于零等极限问题时，可以任选一种方便的范数，结论不受影响；但具体的误差估计式中常数会随范数改变。

## 2. 矩阵范数

### 2.1 算子范数

!!! abstract "定义 2.1（矩阵算子范数）"
    设 $\|\cdot\|_{(m)}$ 与 $\|\cdot\|_{(n)}$ 分别是 $\mathbb{R}^m$ 与 $\mathbb{R}^n$ 上的向量范数。对 $A\in\mathbb{R}^{m\times n}$，定义
    
    $$\|A\|=\max_{\boldsymbol{x}\ne\boldsymbol{0}}\frac{\|A\boldsymbol{x}\|_{(m)}}{\|\boldsymbol{x}\|_{(n)}}=\max_{\|\boldsymbol{x}\|_{(n)}=1}\|A\boldsymbol{x}\|_{(m)},$$
    
    称之为由该对向量范数诱导的**算子范数**（operator norm），也称**从属范数**（subordinate norm）。

由定义立即得到 $\|A\boldsymbol{x}\|\le\|A\|\,\|\boldsymbol{x}\|$，并且算子范数是次乘的：$\|AB\|\le\|A\|\,\|B\|$，同时 $\|I\|=1$。注意 $\|I\|=1$ 只对算子范数成立；一般次乘范数只保证 $\|I\|=\|I\cdot I\|\le\|I\|^2$，即 $\|I\|\ge 1$，例如 Frobenius 范数满足 $\|I_n\|_F=\sqrt{n}$（见 §2.3）。算子范数总是与对应的向量范数相容，这正是它比一般矩阵范数更适合分析误差传播的原因。

### 2.2 常见算子范数公式

!!! abstract "定理 2.1（1、2、$\infty$ 算子范数）"
    设 $A=(a_{ij})\in\mathbb{R}^{m\times n}$，则
    
    $$\|A\|_1=\max_{1\le j\le n}\sum_{i=1}^{m}|a_{ij}|,\qquad \|A\|_\infty=\max_{1\le i\le m}\sum_{j=1}^{n}|a_{ij}|,$$
    
    $$\|A\|_2=\sqrt{\lambda_{\max}(A^TA)}=\sigma_{\max}(A),$$
    
    即 $\|A\|_1$ 是最大列和，$\|A\|_\infty$ 是最大行和，$\|A\|_2$ 是最大奇异值；这里奇异值指 $A^TA$ 的特征值的非负平方根，即 $\sigma_{\max}(A)=\sqrt{\lambda_{\max}(A^TA)}$。

??? note "证明（1 范数与 $\infty$ 范数）"
    **要证**：$\|A\|_1=\max_{1\le j\le n}\sum_{i=1}^{m}|a_{ij}|$ 且 $\|A\|_\infty=\max_{1\le i\le m}\sum_{j=1}^{n}|a_{ij}|$，即这两个量都是 $\|A\boldsymbol{x}\|$ 的上界，又都能被某个满足 $\|\boldsymbol{x}\|=1$ 的 $\boldsymbol{x}$ 取到。

    对 1 范数，
    
    $$\|A\boldsymbol{x}\|_1=\sum_{i=1}^{m}\left|\sum_{j=1}^{n}a_{ij}x_j\right|\le\sum_{j=1}^{n}\left(\sum_{i=1}^{m}|a_{ij}|\right)|x_j|\le\left(\max_{1\le j\le n}\sum_{i=1}^{m}|a_{ij}|\right)\|\boldsymbol{x}\|_1.$$
    
    取 $j_0$ 使第 $j_0$ 列绝对值和最大，令 $\boldsymbol{x}=\boldsymbol{e}_{j_0}$，则 $\|A\boldsymbol{e}_{j_0}\|_1$ 恰为该列绝对值和，故等号可达。
    
    对 $\infty$ 范数，
    
    $$\|A\boldsymbol{x}\|_\infty=\max_{1\le i\le m}\left|\sum_{j=1}^{n}a_{ij}x_j\right|\le\max_{1\le i\le m}\sum_{j=1}^{n}|a_{ij}|\,\|\boldsymbol{x}\|_\infty.$$
    
    取达到最大行和的行 $i_0$，令 $x_j=\operatorname{sgn}(a_{i_0j})$，则 $\|\boldsymbol{x}\|_\infty=1$ 且第 $i_0$ 个分量达到该行绝对值和，故等号可达。$\square$

??? note "证明（2 范数）"
    **要证**：$\|A\|_2=\sqrt{\lambda_{\max}(A^TA)}$，即 $\max_{\|\boldsymbol{x}\|_2=1}\|A\boldsymbol{x}\|_2$ 恰为 $A^TA$ 最大特征值的算术平方根。

    注意 $\|A\boldsymbol{x}\|_2^2=\boldsymbol{x}^TA^TA\boldsymbol{x}$。矩阵 $A^TA$ 对称半正定，设其单位正交特征向量为 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$，对应特征值 $\lambda_1\ge\cdots\ge\lambda_n\ge 0$。把 $\boldsymbol{x}=\sum_i c_i\boldsymbol{v}_i$ 代入，
    
    $$\|A\boldsymbol{x}\|_2^2=\sum_{i=1}^{n}\lambda_i c_i^2\le\lambda_{\max}\sum_{i=1}^{n}c_i^2=\lambda_{\max}\|\boldsymbol{x}\|_2^2.$$
    
    取 $\boldsymbol{x}=\boldsymbol{v}_1$ 时等号成立，故 $\|A\|_2=\sqrt{\lambda_{\max}(A^TA)}$。$\square$

### 2.3 Frobenius 范数

另一类常用的矩阵范数是**Frobenius 范数**（Frobenius norm），定义为

$$\|A\|_F=\left(\sum_{i=1}^{m}\sum_{j=1}^{n}|a_{ij}|^2\right)^{1/2}=\sqrt{\operatorname{tr}(A^TA)}.$$

它**不是**算子范数：当 $n>1$ 时 $\|I_n\|_F=\sqrt{n}\ne 1$。但它仍是相容的矩阵范数，满足 $\|A\boldsymbol{x}\|_2\le\|A\|_F\|\boldsymbol{x}\|_2$ 与 $\|AB\|_F\le\|A\|_F\|B\|_F$。

Frobenius 范数把矩阵当作 $mn$ 维向量来度量，计算方便且对正交变换不变：$\|QA\|_F=\|A\|_F=\|AQ\|_F$。它常用于衡量矩阵整体误差的大小。

!!! example "例 2.1"
    设 $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，求 $\|A\|_1$、$\|A\|_\infty$、$\|A\|_F$ 与 $\|A\|_2$。

??? note "解答"
    $\|A\|_1=\max\{|1|+|3|,\,|2|+|4|\}=\max\{4,6\}=6$，$\|A\|_\infty=\max\{|1|+|2|,\,|3|+|4|\}=\max\{3,7\}=7$。
    
    $\|A\|_F=\sqrt{1+4+9+16}=\sqrt{30}\approx 5.477$。又
    
    $$A^TA=\begin{pmatrix}10&14\\14&20\end{pmatrix},\qquad \lambda_{\max}(A^TA)=15+\sqrt{25+196}=15+\sqrt{221}\approx 29.866,$$
    
    故 $\|A\|_2=\sqrt{29.866}\approx 5.465$。

## 3. 谱半径

设 $A\in\mathbb{C}^{n\times n}$ 的特征值为 $\lambda_1,\dots,\lambda_n$，称

$$\rho(A)=\max_{1\le i\le n}|\lambda_i|$$

为 $A$ 的**谱半径**（spectral radius）。

!!! abstract "定理 3.1（谱半径与范数）"
    设 $A\in\mathbb{C}^{n\times n}$。
    
    1. 对任意相容的矩阵范数 $\|\cdot\|$，有 $\rho(A)\le\|A\|$；
    2. 对任意 $\varepsilon>0$，存在相容的矩阵范数 $\|\cdot\|_\varepsilon$，使得 $\|A\|_\varepsilon\le\rho(A)+\varepsilon$。

??? note "证明"
    **要证**：(1) 对任意相容的矩阵范数 $\|\cdot\|$，$\rho(A)\le\|A\|$；(2) 对任意 $\varepsilon>0$，存在相容的矩阵范数 $\|\cdot\|_\varepsilon$ 使 $\|A\|_\varepsilon\le\rho(A)+\varepsilon$。

    **（1）** 设 $\lambda$ 是 $A$ 的任一特征值，$\boldsymbol{x}\ne\boldsymbol{0}$ 是对应特征向量。由 $A\boldsymbol{x}=\lambda\boldsymbol{x}$ 与矩阵范数的相容性，
    
    $$|\lambda|\,\|\boldsymbol{x}\|=\|A\boldsymbol{x}\|\le\|A\|\,\|\boldsymbol{x}\|,$$
    
    约去 $\|\boldsymbol{x}\|>0$ 得 $|\lambda|\le\|A\|$，对一切特征值成立，故 $\rho(A)\le\|A\|$。
    
    **（2）** 由 Schur 分解（任一复方阵都酉相似于上三角阵），存在酉矩阵 $Q$ 与上三角矩阵 $U$ 使 $A=QUQ^*$，且 $U$ 的对角元为 $A$ 的特征值。令 $D_t=\operatorname{diag}(1,t,\dots,t^{n-1})$，则 $U_t=D_tUD_t^{-1}$ 仍是上三角阵，其对角元不变，而非对角元满足 $(U_t)_{ij}=u_{ij}t^{i-j}$，当 $i<j$ 时随 $t\to\infty$ 指数衰减。于是 $\|U_t\|_\infty\le\rho(A)+\varepsilon$ 对充分大的 $t$ 成立。定义 $\|B\|_\varepsilon=\|D_tQ^*BQD_t^{-1}\|_\infty$，它是相容矩阵范数且 $\|A\|_\varepsilon=\|U_t\|_\infty\le\rho(A)+\varepsilon$。$\square$

定理 3.1 说明谱半径是矩阵所有相容范数的下确界：$\rho(A)=\inf_{\|\cdot\|\text{ 相容}}\|A\|$。这解释了为什么迭代法的收敛性由谱半径而不是某个具体范数决定。

## 4. 条件数与误差放大

!!! abstract "定义 4.1（条件数）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，$\|\cdot\|$ 是矩阵范数，定义
    
    $$\operatorname{cond}(A)=\|A\|\,\|A^{-1}\|.$$
    
    由算子范数诱导的条件数记作 $\operatorname{cond}_p(A)$；若 $A$ 奇异，约定 $\operatorname{cond}(A)=\infty$。

条件数衡量线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的解对数据扰动的敏感程度。对正交矩阵 $Q$ 有 $\operatorname{cond}_2(Q)=1$，这是“数值最理想”的情形；条件数越大，问题越**病态**（ill-conditioned）。

!!! abstract "定理 4.1（解对扰动的敏感度）"
    设 $A$ 非奇异，$A\boldsymbol{x}=\boldsymbol{b}$，且 $\boldsymbol{b}\ne\boldsymbol{0}$（否则 $\boldsymbol{x}=\boldsymbol{0}$，相对误差无意义），$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。若 $\|\delta A\|<1/\|A^{-1}\|$，则
    
    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right).$$

??? note "证明"
    **要证**：在 $\|\delta A\|<1/\|A^{-1}\|$ 下，解的相对误差满足

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right).$$

    两式相减得 $A\,\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\,(\boldsymbol{x}+\delta\boldsymbol{x})$，左乘 $A^{-1}$ 并取范数，
    
    $$\|\delta\boldsymbol{x}\|\le\|A^{-1}\|\,\|\delta\boldsymbol{b}\|+\|A^{-1}\|\,\|\delta A\|\,(\|\boldsymbol{x}\|+\|\delta\boldsymbol{x}\|).$$
    
    把含 $\|\delta\boldsymbol{x}\|$ 的项移到左边，得
    
    $$\left(1-\|A^{-1}\|\,\|\delta A\|\right)\|\delta\boldsymbol{x}\|\le\|A^{-1}\|\left(\|\delta\boldsymbol{b}\|+\|\delta A\|\,\|\boldsymbol{x}\|\right).$$
    
    由假设 $\|\delta A\|<1/\|A^{-1}\|$ 知左端系数 $1-\|A^{-1}\|\,\|\delta A\|>0$。两边同除以 $(1-\|A^{-1}\|\,\|\delta A\|)\|\boldsymbol{x}\|$，并利用 $\|\boldsymbol{b}\|=\|A\boldsymbol{x}\|\le\|A\|\,\|\boldsymbol{x}\|$，即 $1/\|\boldsymbol{x}\|\le\|A\|/\|\boldsymbol{b}\|$，得

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\|A\|\,\|A^{-1}\|}{1-\|A^{-1}\|\,\|\delta A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\|\delta A\|\right),$$

    再代入 $\|A\|\,\|A^{-1}\|=\operatorname{cond}(A)$ 与 $\|A^{-1}\|\,\|\delta A\|=\operatorname{cond}(A)\,\|\delta A\|/\|A\|$，即得

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right),$$

    这正是所要证的不等式。$\square$

## 例题

!!! example "例 5.1（病态方程组）"
    设
    
    $$A=\begin{pmatrix}1&1\\1&1.0001\end{pmatrix},\qquad \boldsymbol{b}=\begin{pmatrix}2\\2.0001\end{pmatrix}.$$
    
    求 $\operatorname{cond}_\infty(A)$，并观察右端微小扰动对解的影响。

??? note "解答"
    精确解为 $\boldsymbol{x}=(1,1)^T$。由 $\|A\|_\infty=2.0001$ 及
    
    $$A^{-1}=\frac{1}{10^{-4}}\begin{pmatrix}1.0001&-1\\-1&1\end{pmatrix},\qquad \|A^{-1}\|_\infty=2.0001\times 10^4,$$
    
    得 $\operatorname{cond}_\infty(A)\approx 4.0004\times 10^4$。若把 $b_2$ 改为 $2.0002$，则新解为 $\boldsymbol{x}'=(0,2)^T$：右端相对变化约 $5\times 10^{-5}$，解却变化了 $100\%$，放大约 $2\times 10^4$ 倍，与条件数同量级。

这说明：条件数只由 $A$ 决定，与算法无关；病态问题即使算法稳定，也无法保证计算解有大量有效数字。

!!! example "例 5.2（正交矩阵的条件数）"
    设 $Q\in\mathbb{R}^{n\times n}$ 满足 $Q^TQ=I$，证明 $\operatorname{cond}_2(Q)=1$。

??? note "解答"
    对任意 $\boldsymbol{x}$ 有 $\|Q\boldsymbol{x}\|_2^2=\boldsymbol{x}^TQ^TQ\boldsymbol{x}=\|\boldsymbol{x}\|_2^2$，故 $\|Q\|_2=1$。又 $Q^{-1}=Q^T$ 也是正交矩阵，故 $\|Q^{-1}\|_2=1$。于是 $\operatorname{cond}_2(Q)=1$。$\square$

## 习题

1. 证明 $\|\boldsymbol{x}\|_2\le\sqrt{n}\,\|\boldsymbol{x}\|_\infty$，并举例说明常数 $\sqrt{n}$ 不能改进。
2. 设 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，求 $\|A\|_1$、$\|A\|_\infty$、$\|A\|_F$ 与 $\operatorname{cond}_2(A)$。
3. 证明：对任意非奇异矩阵 $A$ 与任意矩阵范数，$\operatorname{cond}(A)\ge 1$。
4. 设 $A=\operatorname{diag}(10^{-3},1)$，右端扰动满足 $\|\delta\boldsymbol{b}\|_\infty/\|\boldsymbol{b}\|_\infty=10^{-6}$，用定理 4.1 估计解的相对误差上界。

??? note "习题答案"
    **1.** 设 $|x_k|=\max_i|x_i|=\|\boldsymbol{x}\|_\infty$，则 $\|\boldsymbol{x}\|_2^2=\sum_i x_i^2\le n x_k^2=n\|\boldsymbol{x}\|_\infty^2$。取 $\boldsymbol{x}=(1,1,\dots,1)^T$ 时 $\|\boldsymbol{x}\|_2=\sqrt{n}$、$\|\boldsymbol{x}\|_\infty=1$，等号成立。
    
    **2.** $\|A\|_1=\max\{3,3\}=3$，$\|A\|_\infty=3$，$\|A\|_F=\sqrt{4+1+1+4}=\sqrt{10}$。$A$ 的特征值为 $1,3$，故 $\|A\|_2=3$；$A^{-1}$ 的特征值为 $1,1/3$，$\|A^{-1}\|_2=1$，于是 $\operatorname{cond}_2(A)=3$。
    
    **3.** 由 $I=AA^{-1}$ 与次乘性，$\|I\|=\|AA^{-1}\|\le\|A\|\,\|A^{-1}\|=\operatorname{cond}(A)$。又由 $\|I\|=\|I\cdot I\|\le\|I\|^2$ 得 $\|I\|\ge 1$（对算子范数取等），故 $\operatorname{cond}(A)\ge 1$。
    
    **4.** $\operatorname{cond}_\infty(A)=\|A\|_\infty\|A^{-1}\|_\infty=1\times 10^3=10^3$。由定理 4.1（$\delta A=0$），相对误差上界为 $10^3\times 10^{-6}=10^{-3}$。

## 相关页面

- 先修：[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)
- 后续：[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)、[古典迭代法](classical-iteration.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)
- 相关：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 1 章。

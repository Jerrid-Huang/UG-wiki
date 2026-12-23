# 函数逼近与最小二乘拟合

插值要求曲线穿过每个数据点，但数据带误差时穿点会放大噪声，许多函数也不需要一个点都不差地复现。逼近因此换一个问法：在给定函数类中选一个使误差范数最小的成员；按最大模得到最佳一致逼近，按平方积分或平方和得到最小二乘。本页先给最佳一致逼近与 Chebyshev 多项式，再用正交多项式（Legendre）处理最小二乘，最后介绍有理逼近。

!!! tip "前置与后续"
    前置：[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)（插值余项与节点选择）。后续：[数值积分与数值微分](numerical-integration.md)（Gauss 求积由正交多项式导出）、[常微分方程数值解](ode.md)。

## 1. 最佳一致逼近

记 $\mathcal P_n$ 为次数不超过 $n$ 的多项式全体，$\|g\|_\infty=\max_{x\in[a,b]}|g(x)|$，并设 $f\in C[a,b]$。

!!! abstract "定义 1.1（最佳一致逼近，best uniform approximation）"
    若 $p^*\in\mathcal P_n$ 使

    $$\|f-p^*\|_\infty=\min_{p\in\mathcal P_n}\|f-p\|_\infty=:E,$$

    则称 $p^*$ 为 $f$ 在 $[a,b]$ 上的 **$n$ 次最佳一致逼近**，$E$ 为**最小偏差**。

与插值不同，最佳一致逼近不要求过任何点，只要求最大误差尽可能小。

!!! abstract "定理 1.2（Chebyshev 交错定理）"
    设 $f\in C[a,b]$，$p^*\in\mathcal P_n$。则 $p^*$ 是 $f$ 的最佳一致逼近，当且仅当存在 $n+2$ 个点

    $$a\le t_0<t_1<\cdots<t_{n+1}\le b$$

    及 $\sigma\in\{-1,1\}$，使误差 $e=f-p^*$ 满足

    $$e(t_k)=(-1)^k\sigma E\qquad(k=0,1,\dots,n+1),\quad E=\|e\|_\infty.$$

    这样的点组称为**交错点组**（alternation set）。

??? note "证明"
    **要证**：$p^*$ 最优，当且仅当其误差在 $n+2$ 个点上等幅交错（$E=0$ 时结论显然）。

    **充分性**：设 $e(t_k)=(-1)^k\sigma E$，而 $q\in\mathcal P_n$ 满足 $\|f-q\|_\infty<E$。令 $r=q-p^*\in\mathcal P_n$，则

    $$r(t_k)=e(t_k)-\big[f(t_k)-q(t_k)\big]=(-1)^k\sigma E-\delta_k,\qquad |\delta_k|<E,$$

    故 $r(t_k)$ 与 $(-1)^k\sigma$ 同号且非零。于是 $r$ 在 $t_0,\dots,t_{n+1}$ 上符号交替，相邻两点间各有一个零点，共至少 $n+1$ 个互异零点；但 $\deg r\le n$，只能 $r\equiv0$，与 $r(t_k)\ne0$ 矛盾。故 $\|f-q\|_\infty\ge E$。

    **必要性**：设 $p^*$ 最优且 $E>0$。若极值点 $|e|=E$ 不能按符号选出 $n+2$ 个交错点，则这些点至多分成 $n+1$ 个异号组。在相邻异号组之间各取一点 $s_j$（至多 $n$ 个），令 $q(x)=\pm\prod_j(x-s_j)$ 且取号使 $q$ 与 $e$ 在极值点同号，则 $q\in\mathcal P_n$ 且在这些点 $|q|>0$。取充分小的 $\varepsilon>0$，则 $p^*+\varepsilon q$ 在极值点处的误差 $|e-\varepsilon q|=E-\varepsilon|q|<E$，在其余点处仍有严格余量，与最优性矛盾。$\square$

最佳一致逼近若存在则唯一：两个最优多项式的平均仍最优，它在交错点处迫使两者相等，于是 $p_1-p_2$ 在 $n+2$ 个点为零而次数不超过 $n$，只能恒为零。求它的常用算法是 **Remez 迭代**：先猜交错点组，解 $n+2$ 个线性方程（$n+1$ 个系数与 $E$），再把最大偏差点换入点组。

## 2. Chebyshev 多项式

在 $[-1,1]$ 上把 $\cos n\theta$ 用 $x=\cos\theta$ 写成多项式，就得到最适合逼近的基。

!!! abstract "定义 2.1（Chebyshev 多项式）"
    在 $[-1,1]$ 上定义

    $$T_n(x)=\cos(n\arccos x)\qquad(n=0,1,2,\dots),$$

    它满足递推

    $$T_0(x)=1,\quad T_1(x)=x,\quad T_{n+1}(x)=2xT_n(x)-T_{n-1}(x),$$

    故 $T_n$ 是 $n$ 次多项式，首项系数为 $2^{n-1}$（$n\ge1$），且 $|T_n(x)|\le1$。

$T_n$ 在 $[-1,1]$ 上有 $n$ 个单零点 $x=\cos\frac{(2k-1)\pi}{2n}$，并在 $x_k=\cos\frac{k\pi}{n}$（$k=0,\dots,n$）处取极值 $T_n(x_k)=(-1)^k$：极值等幅交替。

!!! abstract "定理 2.2（Chebyshev 多项式的极小性质）"
    若 $q$ 是首项系数为 $1$ 的 $n$ 次多项式，则

    $$\max_{x\in[-1,1]}|q(x)|\ \ge\ 2^{1-n},$$

    等号当且仅当 $q(x)=2^{1-n}T_n(x)$。

??? note "证明"
    **要证**：任意首一 $n$ 次多项式 $q$ 满足 $\max_{[-1,1]}|q|\ge2^{1-n}$，等号仅在 $q=2^{1-n}T_n$ 时成立。

    记 $\tilde T_n=2^{1-n}T_n$，它首一且 $\max|\tilde T_n|=2^{1-n}$。若首一 $q$ 满足 $\max|q|<2^{1-n}$，令 $r=\tilde T_n-q$，则 $\deg r\le n-1$。在 $x_k=\cos\frac{k\pi}{n}$ 处，$\tilde T_n(x_k)=2^{1-n}(-1)^k$，而 $|q(x_k)|<2^{1-n}$，故 $r(x_k)$ 与 $(-1)^k$ 同号且非零；于是 $r$ 在 $n+1$ 个点上符号交替，至少有 $n$ 个互异零点，与 $\deg r\le n-1$ 矛盾。$\square$

由插值余项含因子 $\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$，取 $\omega_{n+1}=2^{-n}T_{n+1}$，即取节点 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$（**Chebyshev 节点**），可使 $|\omega_{n+1}|$ 在 $[-1,1]$ 上一致最小，从而减小插值误差。

$T_n$ 还是 $[-1,1]$ 上带权 $w=(1-x^2)^{-1/2}$ 的正交族，故任何平方可积的 $f$ 可展开为

$$f(x)=\sum_{k=0}^{\infty}a_kT_k(x),\qquad a_k=\frac{2}{\pi}\int_{-1}^{1}\frac{f(x)T_k(x)}{\sqrt{1-x^2}}\,\mathrm{d}x\ (k\ge1),$$

其中 $a_0=\frac{1}{\pi}\int_{-1}^{1}\frac{f(x)}{\sqrt{1-x^2}}\,\mathrm{d}x$。截断高次项即得逼近；把高次项用 Chebyshev 展开截断（economization），误差不超过被丢弃系数绝对值之和，比 Taylor 截断更均匀。

## 3. 正交多项式与 Legendre 多项式

最佳平方逼近用积分度量误差，其内积结构使最优解可直接用正交基写出，不必解法方程。

!!! abstract "定义 3.1（连续内积与正交多项式族）"
    设权函数 $w(x)\ge0$ 在 $(a,b)$ 上可积，定义

    $$\langle f,g\rangle_w=\int_a^b w(x)f(x)g(x)\,\mathrm{d}x,\qquad \|f\|_w=\sqrt{\langle f,f\rangle_w}.$$

    若 $\langle\phi_j,\phi_k\rangle_w=0$（$j\ne k$）且 $\phi_k$ 的次数恰为 $k$，则称 $\{\phi_k\}$ 为关于 $w$ 的**正交多项式族**（orthogonal polynomials）。

!!! abstract "定理 3.2（最佳平方逼近的系数公式）"
    设 $\{\phi_0,\dots,\phi_n\}$ 是正交多项式族，$\|f\|_w<\infty$。则 $\operatorname{span}\{\phi_0,\dots,\phi_n\}$ 中使 $\|f-S\|_w$ 最小的 $S=\sum_{k=0}^{n}c_k\phi_k$ 由

    $$c_k=\frac{\langle f,\phi_k\rangle_w}{\|\phi_k\|_w^{2}}\qquad(k=0,\dots,n)$$

    给出，此时

    $$\|f-S\|_w^{2}=\|f\|_w^{2}-\sum_{k=0}^{n}c_k^{2}\|\phi_k\|_w^{2}\ \ge 0.$$

??? note "证明"
    **要证**：取 $c_k=\langle f,\phi_k\rangle_w/\|\phi_k\|_w^2$ 的 $S$ 使 $\|f-S\|_w$ 最小，且上述误差公式成立。

    展开 $\|f-S\|_w^2$，利用正交性消去交叉项：

    $$\|f-S\|_w^{2}=\|f\|_w^{2}-2\sum_{k=0}^{n}c_k\langle f,\phi_k\rangle_w+\sum_{k=0}^{n}c_k^{2}\|\phi_k\|_w^{2}.$$

    对每个 $c_k$ 配方得

    $$\|f-S\|_w^{2}=\|f\|_w^{2}-\sum_{k=0}^{n}\frac{\langle f,\phi_k\rangle_w^{2}}{\|\phi_k\|_w^{2}}+\sum_{k=0}^{n}\|\phi_k\|_w^{2}\Big(c_k-\frac{\langle f,\phi_k\rangle_w}{\|\phi_k\|_w^{2}}\Big)^{2}.$$

    末项非负且仅当 $c_k$ 取所述值时为零，故该 $S$ 最小；代入即得误差公式。$\square$

由公式得 Bessel 不等式 $\sum c_k^2\|\phi_k\|_w^2\le\|f\|_w^2$，它保证截断展开在均方意义下收敛。常用的正交族：

- **Legendre 多项式**：$w\equiv1$、$[a,b]=[-1,1]$，$P_0=1$、$P_1=x$，递推 $(n+1)P_{n+1}=(2n+1)xP_n-nP_{n-1}$，且 $\|P_n\|^{2}=\frac{2}{2n+1}$；
- **Chebyshev 多项式**：$w=(1-x^2)^{-1/2}$，$T_n$ 如 §2，$\|T_0\|^2=\pi$、$\|T_n\|^2=\frac{\pi}{2}$（$n\ge1$）。

## 4. 最小二乘拟合

实验中拿到的是一组带误差的数据 $(x_i,y_i)$（$i=0,\dots,m$），拟合要找一个整体趋势函数，既不强制穿点，也不用最大模范数（个别野点会主导结果），而是最小化平方和。

!!! abstract "定义 4.1（最小二乘拟合，least squares fitting）"
    给定基函数 $\phi_0,\dots,\phi_n$（$n<m$），令 $p(x)=\sum_{j=0}^{n}c_j\phi_j(x)$ 与 $A_{ij}=\phi_j(x_i)$（$i=0,\dots,m$，$j=0,\dots,n$），最小化

    $$Q(\boldsymbol c)=\sum_{i=0}^{m}\big[y_i-p(x_i)\big]^{2}=\|\boldsymbol y-A\boldsymbol c\|_2^{2}.$$

    使 $Q$ 最小的 $p$ 称为数据的最小二乘拟合（least squares fitting），对应超定方程组 $A\boldsymbol c\approx\boldsymbol y$ 的最小二乘解。

!!! abstract "定理 4.2（法方程）"
    若 $A$ 列满秩，则 $Q$ 有唯一极小点 $\hat{\boldsymbol c}$，它满足**法方程**（normal equations）

    $$A^{T}A\,\boldsymbol c=A^{T}\boldsymbol y,$$

    且 $A^{T}A$ 对称正定。

??? note "证明"
    **要证**：$A$ 列满秩时法方程有唯一解，它就是 $Q$ 的唯一极小点，且 $A^{T}A$ 对称正定。

    $Q(\boldsymbol c)=\boldsymbol y^{T}\boldsymbol y-2\boldsymbol c^{T}A^{T}\boldsymbol y+\boldsymbol c^{T}A^{T}A\boldsymbol c$，令梯度为零即得 $A^{T}A\boldsymbol c=A^{T}\boldsymbol y$。Hessian 为 $2A^{T}A$；对任意 $\boldsymbol v\ne0$，$\boldsymbol v^{T}A^{T}A\boldsymbol v=\|A\boldsymbol v\|^{2}>0$（列满秩保证 $A\boldsymbol v\ne0$），故 $A^{T}A$ 正定，驻点唯一且为极小点。$\square$

!!! example "例 4.1（直线最小二乘拟合）"
    对数据 $(1,2.1),(2,3.9),(3,6.2),(4,8.1)$ 拟合直线 $y=a+bx$。

??? note "解答"
    **解**：取 $\phi_0=1$、$\phi_1=x$，法方程为

    $$\begin{pmatrix}m+1&\sum x_i\\ \sum x_i&\sum x_i^{2}\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}\sum y_i\\ \sum x_iy_i\end{pmatrix}.$$

    代入 $\sum x_i=10$、$\sum x_i^{2}=30$、$\sum y_i=20.3$、$\sum x_iy_i=60.9$，得

    $$\begin{pmatrix}4&10\\ 10&30\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}20.3\\ 60.9\end{pmatrix},$$

    解得 $a=0$、$b=2.03$，即 $p(x)=2.03x$。残差平方和为 $0.043$，偏差 $0.07,-0.16,0.11,-0.02$ 正负相消。$\square$

拟合的关键陷阱是基的选取。取 $\phi_j=x^j$ 时 $A$ 为 Vandermonde 型，$A^{T}A$ 的条件数 $\kappa$ 随次数迅速恶化，例如 10 次多项式拟合常出现 $\kappa\sim10^{10}$。应改用正交多项式基、先中心化与归一化，或用 QR 分解直接求解而不形成 $A^{T}A$（见[最小二乘问题](../numerical-linear-algebra/least-squares.md)）。

连续情形把求和换成积分、内积取 $\langle f,g\rangle_w$，Gram 矩阵元为

$$G_{ij}=\int_a^b w(x)\phi_i(x)\phi_j(x)\,\mathrm{d}x;$$

正交基使 $G$ 对角，法方程退化为定理 3.2 的系数公式；取幂基时 $G$ 病态，条件数随次数指数增长（$[0,1]$ 上即 Hilbert 矩阵）。离散带权内积 $\langle u,v\rangle_{\boldsymbol w}=\sum_i w_i u(x_i)v(x_i)$（$w_i>0$）与它同构，只是把积分换成求和。

## 5. 有理逼近

多项式在无穷远处发散，也无法模仿有理函数的极点；允许分母带多项式就得到表达能力更强的函数类。

!!! abstract "定义 5.1（有理逼近与 Padé 逼近）"
    称

    $$R_{mn}(x)=\frac{p_m(x)}{q_n(x)}=\frac{a_0+a_1x+\cdots+a_mx^{m}}{1+b_1x+\cdots+b_nx^{n}}$$

    为 $(m,n)$ 型**有理函数**（rational function）。若 $R_{mn}$ 在 $x=0$ 处的 Taylor 展开与 $f$ 的展开重合到 $x^{m+n}$ 项，则称 $R_{mn}$ 为 $f$ 的 **$(m,n)$ 阶 Padé 逼近**（Padé approximation）。

Padé 逼近把匹配条件写成 $q_nf-p_m=\mathcal O(x^{m+n+1})$，比较幂次即得关于 $a_j,b_j$ 的线性方程组。它的价值在于能抓住函数的极点与奇性：例如

$$\mathrm{e}^{x}\approx\frac{12+6x+x^{2}}{12-6x+x^{2}}$$

是 $\mathrm{e}^x$ 的 $(2,2)$ 型 Padé 逼近，在 $x=1$ 处给出 $19/7\approx2.71429$，同阶 Taylor 截断只给 $2.70833$，真值为 $2.71828$。有理函数还用于连分式展开与矩阵函数、Laplace 逆变换；最佳一致有理逼近的误差也要用到与交错定理平行的结论（误差在 $m+n+2$ 个点上交错）。

## 例题

!!! example "例 6.1（Legendre 多项式求最佳平方逼近）"
    求 $f(x)=x^{3}$ 在 $[-1,1]$ 上的一次最佳平方逼近，并算出最小误差；再与一次最佳一致逼近对照。

??? note "解答"
    **解**：取正交基 $P_0=1$、$P_1=x$，由定理 3.2：

    $$c_0=\frac{\langle x^{3},1\rangle}{\langle1,1\rangle}=\frac{1}{2}\int_{-1}^{1}x^{3}\,\mathrm{d}x=0,\qquad c_1=\frac{\langle x^{3},x\rangle}{\langle x,x\rangle}=\frac{\int_{-1}^{1}x^{4}\,\mathrm{d}x}{\int_{-1}^{1}x^{2}\,\mathrm{d}x}=\frac{2/5}{2/3}=\frac35.$$

    故最佳一次平方逼近为 $p(x)=\frac35x$，最小误差为

    $$\|x^{3}-p\|^{2}=\|x^{3}\|^{2}-c_1^{2}\|x\|^{2}=\frac{2}{7}-\frac{9}{25}\cdot\frac{2}{3}=\frac{8}{175}\approx0.0457.$$

    对照最佳一致逼近：$x^3$ 的一次最佳一致逼近为 $p^*=\frac34x$，最小偏差 $\frac14$。两者系数不同（$\frac35$ 对 $\frac34$），说明不同范数导出不同的“最优”。$\square$

## 习题

1. 设 $f(x)=x^{2}$，求它在 $[-1,1]$ 上的零次最佳一致逼近并验证交错条件。
2. 用 Legendre 多项式求 $f(x)=|x|$ 在 $[-1,1]$ 上的二次最佳平方逼近，并给出误差。

??? note "习题答案"
    **1.** 零次逼近是常数 $p\equiv c$，需最小化 $\max_{[-1,1]}|x^{2}-c|$。因 $x^{2}\in[0,1]$，最优取 $c=\frac12$，此时 $e=x^{2}-\frac12$ 在 $x=0$ 为 $-\frac12$、在 $x=1$ 为 $\frac12$，在 $n+2=2$ 个点上等幅反号，符合定理 1.2；$\max|e|=\frac12$。

    **2.** $|x|$ 为偶函数故 $c_1=0$。$c_0=\frac{1}{2}\int_{-1}^{1}|x|\,\mathrm{d}x=\frac12$；取 $P_2=\frac32x^{2}-\frac12$，$\|P_2\|^{2}=\frac25$，$\langle|x|,P_2\rangle=2\int_0^1(\frac32x^{3}-\frac12x)\,\mathrm{d}x=\frac14$，故 $c_2=\frac{1/4}{2/5}=\frac58$。于是 $p=\frac12+\frac58P_2=\frac{15}{16}x^{2}+\frac{3}{16}$。最小误差平方为

    $$\||x|\|^{2}-c_0^{2}\|P_0\|^{2}-c_2^{2}\|P_2\|^{2}=\frac23-\frac14\cdot2-\frac{25}{64}\cdot\frac25=\frac{1}{96}\approx0.0104.$$

## 常见误区

- **“插值、逼近、拟合是一回事”**：插值要求曲线穿过每个节点；逼近是在固定函数类中使某个误差范数最小；拟合从带误差数据出发最小化平方和。数据有噪声时强制穿点反而放大噪声。
- **“最佳一致逼近与最佳平方逼近给出同一多项式”**：不对。$x^{3}$ 的一次最优分别是 $\frac34x$（最大模）与 $\frac35x$（平方积分），范数不同，最优多项式的系数也不同（见例 6.1）。
- **“法方程解不准只是算法不稳定”**：不对。幂基下 $A^{T}A$ 的条件数随次数指数增长，属于基与问题的病态；应先换正交基或缩放，必要时用 QR 而不形成 $A^{T}A$。

## 相关页面

- 先修：[插值法](interpolation.md)、[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)
- 后续：[数值积分与数值微分](numerical-integration.md)、[常微分方程数值解](ode.md)
- 对照：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)

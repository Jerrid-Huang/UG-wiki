# 函数逼近与最小二乘拟合

插值要求曲线**穿过**每个数据点，但数据带误差时穿点反而放大噪声；许多函数又只需在整体上“接近”。逼近问题因此换一个问法：在某个函数类中，选一个使误差**范数**最小的成员。取最大模范数得最佳一致逼近，取平方积分或平方和得最小二乘；本页给出这两条主线的理论核心（Chebyshev 交错定理、正交多项式）与实用算法（法方程、Chebyshev 展开、有理逼近）。

!!! tip "前置与后续"
    前置：[插值法](interpolation.md)（余项、节点选择）与线性代数（内积、最小二乘）。后续：[数值积分与数值微分](numerical-integration.md)（Gauss 求积由正交多项式导出）、[常微分方程数值解](ode.md)。矩阵视角见 [最小二乘问题](../numerical-linear-algebra/least-squares.md) 与 [奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)。
    
## 1. 最佳一致逼近

记 $\mathcal{P}_n$ 为次数不超过 $n$ 的多项式全体，$\|g\|_\infty=\max_{x\in[a,b]}|g(x)|$。

!!! abstract "定义 1.1（最佳一致逼近）"
    设 $f\in C[a,b]$。若 $p^*\in\mathcal{P}_n$ 使
    
    $$\|f-p^*\|_\infty=\min_{p\in\mathcal{P}_n}\|f-p\|_\infty=:E,$$
    
    则称 $p^*$ 为 $f$ 在 $[a,b]$ 上的 **$n$ 次最佳一致逼近**（best uniform approximation），$E$ 为**最小偏差**。
    
与插值不同，最佳一致逼近不要求过任何点，却要求**最大误差**尽可能小。它是最“公平”的逼近：不允许任何一处误差特别大。判断一个多项式是否最优，不必比较所有多项式，只需看误差曲线是否等幅振荡。

!!! abstract "定理 1.2（Chebyshev 交错定理）"
    设 $f\in C[a,b]$，$p^*\in\mathcal{P}_n$。则 $p^*$ 是 $f$ 的最佳一致逼近，当且仅当存在 $n+2$ 个点
    
    $$a\le t_0<t_1<\cdots<t_{n+1}\le b$$
    
    以及符号 $\sigma\in\{-1,1\}$，使误差 $e=f-p^*$ 满足
    
    $$e(t_k)=(-1)^{k}\sigma E\qquad(k=0,1,\dots,n+1),\quad E=\|e\|_\infty.$$
    
    这样的点组称为**交错点组**（alternation set）。
    
??? note "证明"
    **要证**（充分性）：若 $p^*\in\mathcal{P}_n$ 的误差 $e=f-p^*$ 在 $n+2$ 个点 $a\le t_0<\cdots<t_{n+1}\le b$ 上满足 $e(t_k)=(-1)^{k}\sigma E$（$\sigma=\pm1$，$E=\|e\|_\infty$），则对任意 $q\in\mathcal{P}_n$ 都有 $\|f-q\|_\infty\ge E$，即 $p^*$ 是最佳一致逼近。
    
    只证**充分性**（必要性需构造扰动多项式，思路相同）。
    
    设 $p^*$ 满足交错条件，而 $q\in\mathcal{P}_n$ 使 $\|f-q\|_\infty<E$。令 $r=q-p^*\in\mathcal{P}_n$。在交错点 $t_k$ 上，
    
    $$r(t_k)=\big[f(t_k)-p^*(t_k)\big]-\big[f(t_k)-q(t_k)\big]=(-1)^{k}\sigma E-\delta_k,$$
    
    其中 $|\delta_k|<E$（由 $\|f-q\|_\infty<E$ 得来）。故 $r(t_k)$ 与 $(-1)^k\sigma$ 同号且不为零。
    
    于是 $r$ 在 $t_0,t_1,\dots,t_{n+1}$ 这 $n+2$ 个点上符号交替，相邻两点间至少有一个零点，共至少 $n+1$ 个互异零点；但 $\deg r\le n$，次数不超过 $n$ 的非零多项式至多 $n$ 个零点，故 $r\equiv0$，与 $r(t_k)\neq0$ 矛盾。因此不存在误差更小的 $q$，$p^*$ 最优。$\square$
    
!!! abstract "推论 1.3（最佳一致逼近的唯一性）"
    对任意 $f\in C[a,b]$，$\mathcal{P}_n$ 中的最佳一致逼近若存在则唯一。
    
??? note "证明"
    **要证**：$\mathcal{P}_n$ 中使 $\|f-p\|_\infty$ 达到最小偏差 $E$ 的多项式至多一个。
    
    设 $p_1,p_2$ 都达到最小偏差 $E$。则 $\frac12(p_1+p_2)$ 也达到 $E$（由三角不等式与凸性）。记 $e_i=f-p_i$、$\bar e=f-\frac12(p_1+p_2)=\frac12(e_1+e_2)$，则 $|\bar e|\le\frac12(|e_1|+|e_2|)\le E$。
    
    在 $\bar e$ 的某个交错点 $t$ 上 $|\bar e(t)|=E$。由于 $|e_1(t)|,|e_2(t)|\le E$，等式 $E=|\frac12(e_1(t)+e_2(t))|$ 只能当 $e_1(t)=e_2(t)=\pm E$ 时成立。故 $p_1-p_2=e_2-e_1$ 在 $n+2$ 个交错点处为零；又 $\deg(p_1-p_2)\le n$，故 $p_1\equiv p_2$。$\square$
    
实际计算最佳一致逼近常用 **Remez 算法**：先猜一组交错点，解 $n+2$ 个线性方程（$n+1$ 个系数加 $E$），再看误差是否在其余点不超过 $E$，否则把最大偏差点换入点组，重复迭代。它正是交错定理的算法化。

## 2. Chebyshev 多项式

在 $[-1,1]$ 上，把三角恒等式 $\cos(n\theta)$ 搬到多项式空间，就得到最重要的一族逼近工具。

!!! abstract "定义 2.1（Chebyshev 多项式）"
    在 $[-1,1]$ 上定义
    
    $$T_n(x)=\cos(n\arccos x)\qquad(n=0,1,2,\dots),$$
    
    即 $T_n(\cos\theta)=\cos n\theta$。它满足递推
    
    $$T_0(x)=1,\quad T_1(x)=x,\quad T_{n+1}(x)=2xT_n(x)-T_{n-1}(x),$$
    
    故 $T_n$ 是 $n$ 次多项式，首项系数为 $2^{n-1}$（$n\ge1$），且 $|T_n(x)|\le1$。
    
$T_n$ 在 $[-1,1]$ 上有 $n$ 个单零点 $x=\cos\frac{(2k-1)\pi}{2n}$，并在 $x_k=\cos\frac{k\pi}{n}$（$k=0,\dots,n$）处取极值 $T_n(x_k)=(-1)^k$。即：极值**等幅、交替**——这正是交错定理要求的形状。

!!! abstract "定理 2.2（Chebyshev 多项式的极小性质）"
    设 $q$ 是首项系数为 $1$ 的 $n$ 次多项式，则
    
    $$\max_{x\in[-1,1]}|q(x)|\ \ge\ 2^{1-n},$$
    
    等号当且仅当 $q(x)=2^{1-n}T_n(x)$。
    
??? note "证明"
    **要证**：对任意首项系数为 $1$ 的 $n$ 次多项式 $q$，$\max_{[-1,1]}|q|\ge2^{1-n}$，且等号只在 $q=2^{1-n}T_n$ 时成立。
    
    记 $\tilde T_n=2^{1-n}T_n$，它是首一多项式且 $\max|\tilde T_n|=2^{1-n}$。设首一多项式 $q$ 满足 $\max|q|<2^{1-n}$，令 $r=\tilde T_n-q$。由于两者首项系数都是 $1$，相减后首项抵消，$\deg r\le n-1$。
    
    在极值点 $x_k=\cos\frac{k\pi}{n}$ 上，$\tilde T_n(x_k)=2^{1-n}(-1)^{k}$，而 $|q(x_k)|<2^{1-n}$，故 $r(x_k)$ 的符号与 $(-1)^k$ 相同且不为零。于是 $r$ 在 $n+1$ 个点 $x_0,\dots,x_n$ 上符号交替，至少含 $n$ 个互异零点，与 $\deg r\le n-1$ 矛盾。$\square$
    
这条性质直接给出插值节点的最优选择：由插值余项（见 [插值法](interpolation.md)），误差中含因子 $\omega_{n+1}(x)=\prod(x-x_j)$，若取 $\omega_{n+1}=2^{-n}T_{n+1}$，即节点为 $T_{n+1}$ 的零点 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$（**Chebyshev 节点**），则 $|\omega_{n+1}|$ 在 $[-1,1]$ 上一致最小，插值误差随之最小化。

Chebyshev 多项式还是 $[-1,1]$ 上带权 $\frac{1}{\sqrt{1-x^{2}}}$ 的正交族：$\int_{-1}^{1}\frac{T_mT_n}{\sqrt{1-x^{2}}}\mathrm{d}x=\frac{\pi}{2}\delta_{mn}$（$m=n\neq0$）。因此任何 $f$ 都可展开为

$$f(x)=\sum_{k=0}^{\infty}a_kT_k(x),\qquad a_k=\frac{2}{\pi}\int_{-1}^{1}\frac{f(x)T_k(x)}{\sqrt{1-x^{2}}}\mathrm{d}x\ (k\ge1),\qquad a_0=\frac{1}{\pi}\int_{-1}^{1}\frac{f(x)}{\sqrt{1-x^{2}}}\mathrm{d}x .$$

系数的快速衰减使截断展开成为极可靠的逼近，也给出“**多项式降次**”（economization）技巧：把高次项的 Chebyshev 展开截断，用低次多项式代替，最大误差不超过被丢弃系数之和。

## 3. 正交多项式与最佳平方逼近

一致逼近用最大模度量误差，平方逼近用积分度量。后者的最大好处是：内积结构使最优解可以用**正交基**直接写出，无需解方程组。

设权函数 $w(x)\ge0$ 在 $(a,b)$ 上可积，定义内积与范数

$$\langle f,g\rangle_w=\int_{a}^{b}w(x)f(x)g(x)\,\mathrm{d}x,\qquad\|f\|_w=\sqrt{\langle f,f\rangle_w}.$$

若 $\langle\phi_j,\phi_k\rangle_w=0$（$j\neq k$）且各 $\phi_k$ 的次数恰为 $k$，称 $\{\phi_k\}$ 为关于 $w$ 的**正交多项式族**（orthogonal polynomials）。

!!! abstract "定理 3.2（最佳平方逼近的系数公式）"
    设 $\{\phi_0,\dots,\phi_n\}$ 是正交多项式族，$f$ 满足 $\|f\|_w<\infty$。则在 $\operatorname{span}\{\phi_0,\dots,\phi_n\}$ 中使 $\|f-S\|_w$ 最小的 $S=\sum_{k=0}^{n}c_k\phi_k$ 由
    
    $$c_k=\frac{\langle f,\phi_k\rangle_w}{\|\phi_k\|_w^{2}}\qquad(k=0,\dots,n)$$
    
    给出，此时最小误差为
    
    $$\|f-S\|_w^{2}=\|f\|_w^{2}-\sum_{k=0}^{n}c_k^{2}\|\phi_k\|_w^{2}\ \ge 0 .$$
    
??? note "证明"
    **要证**：取 $c_k=\dfrac{\langle f,\phi_k\rangle_w}{\|\phi_k\|_w^{2}}$ 的 $S=\sum_{k=0}^{n}c_k\phi_k$ 使 $\|f-S\|_w$ 在 $\operatorname{span}\{\phi_0,\dots,\phi_n\}$ 中最小，且此时 $\|f-S\|_w^{2}=\|f\|_w^{2}-\sum_{k=0}^{n}c_k^{2}\|\phi_k\|_w^{2}$。
    
    把 $\|f-S\|^2$ 展开，利用正交性消去交叉项：
    
    $$\|f-S\|_w^{2}=\|f\|_w^{2}-2\sum_{k=0}^{n}c_k\langle f,\phi_k\rangle_w+\sum_{k=0}^{n}c_k^{2}\|\phi_k\|_w^{2}.$$
    
    对每个 $c_j$ 配方：
    
    $$\|f-S\|_w^{2}=\|f\|_w^{2}-\sum_{k=0}^{n}\frac{\langle f,\phi_k\rangle_w^{2}}{\|\phi_k\|_w^{2}}+\sum_{k=0}^{n}\|\phi_k\|_w^{2}\Big(c_k-\frac{\langle f,\phi_k\rangle_w}{\|\phi_k\|_w^{2}}\Big)^{2}.$$
    
    第三项非负，且仅当 $c_k$ 取所述值时为零，故该 $c_k$ 给出最小值；代入即得误差表达式。$\square$
    
最常用的两族正交多项式是：

- **Legendre 多项式**：$w\equiv1$，$[a,b]=[-1,1]$，$P_0=1$、$P_1=x$，递推 $(n+1)P_{n+1}=(2n+1)xP_n-nP_{n-1}$，且 $\|P_n\|^{2}=\frac{2}{2n+1}$；
- **Chebyshev 多项式**：$w=(1-x^{2})^{-1/2}$，$T_n$ 如 §2，$\|T_0\|^{2}=\pi$、$\|T_n\|^{2}=\frac{\pi}{2}$（$n\ge1$）。

定理 3.2 的 $\sum c_k^2\|\phi_k\|^2\le\|f\|^2$ 称为 Bessel 不等式，它保证展开系数平方可和，从而截断展开在均方意义下收敛。连续区间上的最佳平方逼近还可继续推广到三角基，得到 Fourier 级数与其离散版 DFT。

## 4. 离散最小二乘拟合

实验中拿到的是一组带误差的数据 $(x_i,y_i)$（$i=0,\dots,m$），要找一个“整体趋势”函数。此时既不该强制穿点（误差会被当成真值），也不需要最大模范数（个别野点会主导结果），最小化平方和是折中。

给定基函数 $\phi_0,\dots,\phi_n$（$n<m$），令 $p(x)=\sum_{j=0}^{n}c_j\phi_j(x)$，最小化

$$Q(\boldsymbol c)=\sum_{i=0}^{m}\big[y_i-p(x_i)\big]^{2}=\|\boldsymbol y-A\boldsymbol c\|_2^{2},\qquad A_{ij}=\phi_j(x_i).$$

这是**超定方程组**（overdetermined system）$A\boldsymbol c\approx\boldsymbol y$ 的最小二乘解。

!!! abstract "定理 4.1（法方程）"
    若 $A$ 列满秩，则 $Q$ 有唯一极小点 $\hat{\boldsymbol c}$，它满足**法方程**（normal equations）
    
    $$A^{T}A\,\boldsymbol c=A^{T}\boldsymbol y,$$
    
    且 $A^{T}A$ 对称正定。
    
??? note "证明"
    **要证**：$A$ 列满秩时法方程 $A^{T}A\boldsymbol c=A^{T}\boldsymbol y$ 有唯一解 $\hat{\boldsymbol c}$，它是 $Q$ 的唯一极小点，并且 $A^{T}A$ 对称正定。
    
    $Q(\boldsymbol c)=\boldsymbol y^{T}\boldsymbol y-2\boldsymbol c^{T}A^{T}\boldsymbol y+\boldsymbol c^{T}A^{T}A\boldsymbol c$。求梯度并令其为零：
    
    $$\nabla Q=-2A^{T}\boldsymbol y+2A^{T}A\boldsymbol c=\boldsymbol 0\ \Longleftrightarrow\ A^{T}A\boldsymbol c=A^{T}\boldsymbol y .$$
    
    再验证它是极小点：Hessian 为 $2A^{T}A$。对任意 $\boldsymbol v\neq\boldsymbol 0$，$\boldsymbol v^{T}A^{T}A\boldsymbol v=\|A\boldsymbol v\|^{2}>0$（$A$ 列满秩保证 $A\boldsymbol v\neq\boldsymbol 0$），故 $A^{T}A$ 正定，驻点唯一且为极小点。$\square$
    
!!! example "例 4.1（直线最小二乘拟合）"
    对数据 $(1,2.1),(2,3.9),(3,6.2),(4,8.1)$ 拟合直线 $y=a+bx$。
    
??? note "解答"
    以 $\phi_0=1$、$\phi_1=x$ 构造，法方程即
    
    $$\begin{pmatrix}m+1&\sum x_i\\ \sum x_i&\sum x_i^{2}\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}\sum y_i\\ \sum x_iy_i\end{pmatrix}.$$
    
    代入 $\sum x_i=10$、$\sum x_i^{2}=30$、$\sum y_i=20.3$、$\sum x_iy_i=60.9$：
    
    $$\begin{pmatrix}4&10\\ 10&30\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}20.3\\ 60.9\end{pmatrix}.$$
    
    解得 $a=0.00$、$b=2.03$，即 $y=2.03x$。残差平方和为 $0.043$，四个点的偏差分别为 $0.07,-0.16,0.11,-0.02$，正负相消符合最小二乘的“均摊误差”特征。$\square$
    
拟合的关键陷阱是基的选取。取 $\phi_j=x^{j}$ 时 $A$ 是 Vandermonde 型矩阵，$A^{T}A$ 的条件数随次数迅速恶化（例如 10 次多项式拟合常出现 $\kappa\sim10^{10}$），法方程的解不可靠。实践中的替代办法是：改用正交多项式基、把数据先中心化与归一化，或直接用 QR 分解求解而不形成 $A^TA$（见 [最小二乘问题](../numerical-linear-algebra/least-squares.md)）。

## 5. 有理逼近

多项式在奇点附近无能为力：$|x|$ 大时它趋于无穷，$f$ 有极点时更无法模仿。允许分母带多项式就得到了表达能力更强的类。

!!! abstract "定义 5.1（有理逼近与 Padé 逼近）"
    如下形式的函数称为 $(m,n)$ 型**有理函数**（rational function）：
    
    $$R_{mn}(x)=\frac{p_m(x)}{q_n(x)}=\frac{a_0+a_1x+\cdots+a_mx^{m}}{1+b_1x+\cdots+b_nx^{n}}$$
    
    若 $R_{mn}$ 在 $x=0$ 处的 Taylor 展开与 $f$ 的展开重合到 $x^{m+n}$ 项，则称 $R_{mn}$ 为 $f$ 的 **$(m,n)$ 阶 Padé 逼近**（Padé approximation）。
    
Padé 逼近把匹配条件写成关于 $a_j,b_j$ 的线性方程组：$q_nf-p_m=\mathcal{O}(x^{m+n+1})$，比较幂次即得。它的价值在于能抓住函数的极点与奇性——例如 $f(x)=\mathrm{e}^{x}$ 的 $(2,2)$ 型 Padé 逼近

$$\mathrm{e}^{x}\approx\frac{12+6x+x^{2}}{12-6x+x^{2}},$$

在 $x=1$ 处给出 $19/7\approx2.71429$，而同阶 Taylor 截断只给 $2.70833$，真值为 $2.71828$。更进一步，有理函数可用于**连分式**展开与矩阵函数、Laplace 逆变换等场景；最佳一致有理逼近的误差估计要用到与交错定理平行的结论（误差在 $m+n+2$ 个点上交错）。

## 例题

!!! example "例 6.1（Legendre 多项式求最佳平方逼近）"
    求 $f(x)=x^{3}$ 在 $[-1,1]$ 上的一次最佳平方逼近，并算出最小误差。
    
??? note "解答"
    取正交基 $P_0=1$、$P_1=x$，由定理 3.2：
    
    $$c_0=\frac{\langle x^{3},1\rangle}{\langle1,1\rangle}=\frac{1}{2}\int_{-1}^{1}x^{3}\mathrm{d}x=0,\qquad c_1=\frac{\langle x^{3},x\rangle}{\langle x,x\rangle}=\frac{\int_{-1}^{1}x^{4}\mathrm{d}x}{\int_{-1}^{1}x^{2}\mathrm{d}x}=\frac{2/5}{2/3}=\frac35 .$$
    
    故最佳一次平方逼近为 $p(x)=\frac35x$。
    
    最小误差由定理 3.2 的公式给出：
    
    $$\|x^{3}-p\|^{2}=\|x^{3}\|^{2}-c_1^{2}\|x\|^{2}=\frac{2}{7}-\frac{9}{25}\cdot\frac{2}{3}=\frac{2}{7}-\frac{6}{25}=\frac{8}{175}\approx0.0457 .$$
    
    对照一致逼近：$x^{3}$ 的一次最佳一致逼近是 $x^{3}-\frac{3}{4}x$ 的误差项，即 $p^*=\frac34x$，最小偏差 $\frac14$。两者系数不同（$\frac35$ 对 $\frac34$），说明不同范数导出不同的“最优”。$\square$
    
!!! example "例 6.2（Chebyshev 降次）"
    用 Chebyshev 展开把 $T_4(x)$ 的主项“降”为三次多项式，并估计最大误差。
    
??? note "解答"
    由递推 $T_4=8x^{4}-8x^{2}+1$，故 $x^{4}=\frac18T_4+x^{2}-\frac18$。用一次项表示：
    
    $$x^{4}=\frac18T_4+\frac12(T_2+1)-\frac18 .$$
    
    丢弃含 $T_4$ 的项，得三次逼近
    
    $$q(x)=\frac12(T_2+1)-\frac18=\frac12(2x^{2}-1)+\frac12-\frac18=x^{2}-\frac18 .$$
    
    最大误差为 $\max|\frac18T_4|=\frac18$，因为 $|T_4|\le1$。若改用 Taylor 截断（丢掉 $x^{4}$），误差为 $\max_{[-1,1]}x^{4}=1$，是最优做法的 8 倍。这就是用 Chebyshev 展开而非 Taylor 展开做函数近似的理由。$\square$
    
## 习题

1. 设 $f(x)=x^{2}$，求它在 $[-1,1]$ 上的零次最佳一致逼近并验证交错条件。
2. 证明 $T_n$ 的零点与极值点互为“交错”，即 $T_n$ 在 $x_k=\cos\frac{k\pi}{n}$ 处取 $\pm1$，并说明这如何解释定理 2.2 中的等号情形。
3. 用 Legendre 多项式求 $f(x)=|x|$ 在 $[-1,1]$ 上的二次最佳平方逼近，并给出误差。
4. 对数据 $(x_i,y_i)=(0,1),(1,2),(2,4)$，用最小二乘拟合 $y=a+bx+cx^{2}$，写出法方程并求系数。

??? note "习题答案"
    **1.** 零次逼近是常数 $p\equiv c$，需最小化 $\max_{[-1,1]}|x^{2}-c|$。因 $x^{2}\in[0,1]$，最优取 $c=\frac12$，此时 $e=x^{2}-\frac12$ 在 $x=0$ 处为 $-\frac12$、在 $x=1$ 处为 $\frac12$，恰在 $n+2=2$ 个点上等幅反号，符合定理 1.2；$\max|e|=\frac12$。
    
    **2.** 由 $T_n(x_k)=\cos(k\pi)=(-1)^{k}$ 得极值交替（$k=0,\dots,n$）。定理 2.2 的证明正依赖这 $n+1$ 个交替符号点：若首一多项式 $q$ 的最大模小于 $2^{1-n}$，则 $r=\tilde T_n-q$ 在每个 $x_k$ 处与 $\tilde T_n(x_k)$ 同号，于是 $r$ 有至少 $n$ 个零点，超出其次数上限。
    
    **3.** $|x|$ 为偶函数故 $c_1=0$。$c_0=\frac{\int_{-1}^{1}|x|\mathrm{d}x}{2}=\frac12$；取 $P_2=\frac32x^{2}-\frac12$，$\|P_2\|^{2}=\frac25$，而 $\langle|x|,P_2\rangle=2\int_0^{1}(\frac32x^{3}-\frac12x)\mathrm{d}x=2(\frac38-\frac14)=\frac14$，故 $c_2=\frac{1/4}{2/5}=\frac58$。于是 $p=\frac12+\frac58P_2=\frac{15}{16}x^{2}+\frac{3}{16}$。最小误差平方为
    
    $$\||x|\|^{2}-c_0^{2}\|P_0\|^{2}-c_2^{2}\|P_2\|^{2}=\frac23-\frac14\cdot2-\frac{25}{64}\cdot\frac25=\frac{1}{96}\approx0.0104 .$$
    
    **4.** 记 $\phi_0=1,\phi_1=x,\phi_2=x^{2}$，则 $\sum1=3$、$\sum x_i=3$、$\sum x_i^{2}=5$、$\sum x_i^{3}=9$、$\sum x_i^{4}=17$，$\sum y_i=7$、$\sum x_iy_i=10$、$\sum x_i^{2}y_i=18$。法方程为
    
    $$\begin{pmatrix}3&3&5\\3&5&9\\5&9&17\end{pmatrix}\begin{pmatrix}c_0\\c_1\\c_2\end{pmatrix}=\begin{pmatrix}7\\10\\18\end{pmatrix},$$
    
    解得 $c_0=1$、$c_1=\frac12$、$c_2=\frac12$，即 $y=1+\frac12x+\frac12x^{2}$。三个数据点上的残差全为 $0$——参数个数等于数据个数时，最小二乘退化为插值。
    
## 相关页面

- 先修：[插值法](interpolation.md)、[误差分析与计算机算术](error-arithmetic.md)
- 后续：[数值积分与数值微分](numerical-integration.md)、[常微分方程数值解](ode.md)
- 线性代数：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 同区：[线性方程组直接解法](linear-systems-direct.md)

## 教材出处

教材：*数值分析*（Kincaid–Cheney，中文版），第 5–6 章“函数逼近”（最佳逼近：最小二乘理论、切比雪夫理论、刻画最佳逼近的特征、正交集与正交多项式、格拉姆–施密特过程、勒让德与切比雪夫多项式、最佳逼近的唯一性、切比雪夫交错定理、有理逼近）。扫描版无文本层，只标注章号。
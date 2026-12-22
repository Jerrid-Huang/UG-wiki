# 插值余项、Runge 现象与插值矩阵

会写出插值多项式只是一半，另一半是回答“它离原函数多远、怎么让误差变小”。本页先给出精确的插值余项，再用 Runge 现象说明加密等距节点为什么是错的方向、节点该怎么选；最后把插值写成线性方程组，用 Vandermonde 行列式与条件数区分“理论上可解”与“数值上可靠”。

!!! tip "前置与后续"
    前置：[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)（Lagrange 基、差商与唯一性定理）、[误差分析与计算机算术](error-arithmetic.md)（条件数与误差传播），以及微积分中的 Rolle 定理与线性代数中的行列式。后续：[Hermite 插值与三次样条](interpolation-hermite-spline.md)（工程上替代高次插值的做法）、[函数逼近与最小二乘拟合](approximation.md)（用正交多项式作基、用 Chebyshev 展开代替高次插值）。总入口[插值法](interpolation.md)。

## 1. 插值余项

插值多项式与原函数的差可以用带导数的公式精确表示，这是所有插值误差估计的出发点。

!!! abstract "定理 1.1（插值余项）"
    设 $f\in C^{n+1}[a,b]$，$p_n$ 是 $f$ 在 $[a,b]$ 内 $n+1$ 个互异节点 $x_0,\dots,x_n$ 上的插值多项式，$\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$。则对任意 $x\in[a,b]$，存在 $\xi=\xi(x)\in(a,b)$ 使

    $$f(x)-p_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega_{n+1}(x).$$

??? note "证明"
    **要证**：对每个 $x\in[a,b]$，存在 $\xi=\xi(x)\in(a,b)$ 使 $f(x)-p_n(x)=\dfrac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega_{n+1}(x)$，其中 $\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$。

    **已知**：$f\in C^{n+1}[a,b]$；$p_n(x_i)=f(x_i)$ 且 $\deg p_n\le n$；$\omega_{n+1}$ 首项系数为 $1$，故 $\omega_{n+1}^{(n+1)}\equiv(n+1)!$；Rolle 定理可反复使用。

    **第一步（节点情形）**：若 $x$ 是节点，则 $\omega_{n+1}(x)=0$ 且 $p_n(x)=f(x)$，两端为零，结论成立。以下设 $x$ 不是节点，于是 $\omega_{n+1}(x)\ne0$。

    **第二步（造辅助函数）**：取

    $$c=\frac{f(x)-p_n(x)}{\omega_{n+1}(x)},\qquad g(t)=f(t)-p_n(t)-c\,\omega_{n+1}(t).$$

    $c$ 使 $g(x)=0$；修正项在每个节点为零，故不破坏 $g$ 在节点处的零点。

    **第三步（数零点）**：对每个 $i$ 有 $g(x_i)=f(x_i)-p_n(x_i)-c\cdot0=0$，再加 $g(x)=0$，且 $x$ 与各节点互异，故 $g$ 在 $[a,b]$ 内有 $n+2$ 个互异零点。

    **第四步（施 $n+1$ 次 Rolle）**：相邻零点配对给 $n+1$ 个区间，每个区间内有 $g'$ 的零点；反复施用 $n+1$ 次后，得 $\xi\in(a,b)$ 使 $g^{(n+1)}(\xi)=0$。

    **第五步（解出 $c$）**：由 $\deg p_n\le n$ 得 $p_n^{(n+1)}\equiv0$，由 $\omega_{n+1}^{(n+1)}\equiv(n+1)!$ 得

    $$0=g^{(n+1)}(\xi)=f^{(n+1)}(\xi)-c\,(n+1)!,$$

    故 $c=f^{(n+1)}(\xi)/(n+1)!$，代回 $c$ 的定义即得所需余项公式。$\square$

由定理 1.1，记 $M_{n+1}=\max_{[a,b]}|f^{(n+1)}|$，则

$$|f(x)-p_n(x)|\le\frac{M_{n+1}}{(n+1)!}\,|\omega_{n+1}(x)|.$$

当节点等距 $x_i=a+ih$（$i=0,\dots,n$，$h=(b-a)/n$，$n\ge1$）时，对 $x\in[a,b]$ 有 $|\omega_{n+1}(x)|\le\frac{n!}{4}h^{n+1}$，于是

$$\max_{[a,b]}|f-p_n|\le\frac{M_{n+1}\,h^{n+1}}{4(n+1)}=\mathcal{O}(h^{n+1}),$$

成立条件为 $f\in C^{n+1}[a,b]$ 且节点互异。误差随步长的 $n+1$ 次方下降，但常数由 $f^{(n+1)}$ 与 $\max|\omega_{n+1}|$ 控制；$n$ 增大时两者可能失衡，下一节正是这种情形。插值余项也是 Newton–Cotes 求积公式误差项的来源，见[数值积分与数值微分](numerical-integration.md)。

## 2. Runge 现象

!!! abstract "定义 2.1（Runge 现象，Runge phenomenon）"
    设 $f(x)=\dfrac{1}{1+25x^{2}}$，在 $[-1,1]$ 上用等距节点 $x_i=-1+\dfrac{2i}{n}$（$i=0,\dots,n$）作插值多项式 $p_n$。当 $n$ 增大时，$p_n$ 在接近区间两端处剧烈振荡，且 $\max_{[-1,1]}|f-p_n|$ 并不趋于 $0$，反而无界增长；这一现象称为 **Runge 现象**（Runge phenomenon）。

原因在定理 1.1 的两个因子。$f$ 的极点为 $z=\pm\mathrm{i}/5$，距实轴只有 $0.2$，故 $|f^{(n+1)}|$ 按 $n!\,5^{n}$ 量级增长；而等距节点的 $\max|\omega_{n+1}|$ 虽随 $n$ 减小，衰减却不够快，无法抵消导数的增长。等距节点加密不是收敛的方向。

## 3. 节点选择与 Lebesgue 常数

余项的两个因子中只有 $\omega_{n+1}$ 可以设计，于是选节点就是极小化 $\max_{[a,b]}|\omega_{n+1}|$。

!!! abstract "命题 3.1（Chebyshev 节点的极小性）"
    设 $n\ge1$，$x_j=\cos\dfrac{(2j+1)\pi}{2(n+1)}$（$j=0,\dots,n$）为 $[-1,1]$ 上的 **Chebyshev 节点**，$\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$，$T_{n+1}(x)=\cos((n+1)\arccos x)$ 为 Chebyshev 多项式。则

    $$\omega_{n+1}(x)=2^{-n}T_{n+1}(x),\qquad \max_{-1\le x\le1}|\omega_{n+1}(x)|=2^{-n},$$

    并且对任意首项系数为 $1$ 的 $n+1$ 次多项式 $q$，有 $\max_{[-1,1]}|q|\ge2^{-n}$。

??? note "证明"
    **要证**：$\omega_{n+1}=2^{-n}T_{n+1}$，且任意首项系数为 $1$ 的 $n+1$ 次多项式 $q$ 满足 $\max_{[-1,1]}|q|\ge2^{-n}$。

    **第一步（识别多项式）**：$T_{n+1}$ 的首项系数为 $2^{n}$，其零点为 $\cos\frac{(2j+1)\pi}{2(n+1)}$（$j=0,\dots,n$）。故 $2^{-n}T_{n+1}$ 首项系数为 $1$ 且零点正是 $x_0,\dots,x_n$，与 $\omega_{n+1}$ 为同一多项式。又 $|T_{n+1}(x)|=|\cos((n+1)\arccos x)|\le1$ 且 $T_{n+1}(1)=1$，故 $\max|\omega_{n+1}|=2^{-n}$。

    **第二步（反证下界）**：若存在首项系数为 $1$ 的 $q$ 使 $\max|q|<2^{-n}$，令 $r=2^{-n}T_{n+1}-q$，则 $\deg r\le n$。在极值点 $\eta_k=\cos\frac{k\pi}{n+1}$（$k=0,\dots,n+1$）处，$T_{n+1}(\eta_k)=(-1)^k$，而 $|q(\eta_k)|<2^{-n}$，故 $r(\eta_k)$ 的符号为 $(-1)^k$。相邻 $\eta_k$ 之间符号相反，$r$ 在 $(-1,1)$ 内至少有 $n+1$ 个零点，与 $\deg r\le n$ 矛盾。故 $\max|q|\ge2^{-n}$，且等号由 $\omega_{n+1}$ 达到。$\square$

对一般区间 $[a,b]$，作变换 $x=\frac{a+b}{2}+\frac{b-a}{2}t$（$t\in[-1,1]$）并用 $t$ 的 Chebyshev 节点，有

$$\max_{[a,b]}|\omega_{n+1}|\le\Big(\frac{b-a}{2}\Big)^{n+1}2^{-n}.$$

另一个刻画插值算子稳定性的量是 **Lebesgue 常数**。

!!! abstract "定义 3.2（Lebesgue 常数，Lebesgue constant）"
    设 $\ell_0,\dots,\ell_n$ 为节点 $x_0,\dots,x_n$ 上的 Lagrange 基函数。称

    $$\Lambda_n=\max_{x\in[a,b]}\sum_{k=0}^{n}|\ell_k(x)|$$

    为这些节点的 **Lebesgue 常数**（Lebesgue constant）。

记 $\mathcal P_n$ 为次数不超过 $n$ 的多项式空间，$E_n(f)=\min_{q\in\mathcal P_n}\max_{[a,b]}|f-q|$。下面的定理把插值误差与最佳逼近误差联系起来，并显示 $\Lambda_n$ 的作用。

!!! abstract "定理 3.3（Lebesgue 常数与插值误差）"
    设节点 $x_0,\dots,x_n$ 互异，$\Lambda_n$ 为其 Lebesgue 常数，$p_n(g)$ 表示 $g$ 在这些节点上的插值多项式，$f\in C[a,b]$。则

    $$\max_{[a,b]}|f-p_n|\le(1+\Lambda_n)E_n(f).$$

??? note "证明"
    **要证**：$\max_{[a,b]}|f-p_n|\le(1+\Lambda_n)E_n(f)$。

    **第一步（插值线性性）**：对任意 $q\in\mathcal P_n$，$p_n(f)-q=p_n(f-q)$，因为 $q$ 在节点上的插值多项式就是 $q$ 本身。

    **第二步（插值算子的范数）**：对 $g=f-q$，由 $p_n(g)(x)=\sum_{k=0}^{n}g(x_k)\ell_k(x)$ 得

    $$|p_n(g)(x)|\le\max_{[a,b]}|g|\sum_{k=0}^{n}|\ell_k(x)|\le\Lambda_n\max_{[a,b]}|g|.$$

    **第三步（三角不等式）**：于是

    $$\max_{[a,b]}|f-p_n|\le\max_{[a,b]}|f-q|+\max_{[a,b]}|p_n(f-q)|\le(1+\Lambda_n)\max_{[a,b]}|f-q|.$$

    对 $q\in\mathcal P_n$ 取最小值即得结论。$\square$

因此 $\Lambda_n$ 是插值映射 $f\mapsto p_n$ 的最大放大倍数：数据扰动最多被放大 $\Lambda_n$ 倍，最佳逼近误差再乘以 $1+\Lambda_n$。

Chebyshev 节点的 $\Lambda_n$ 只按 $\mathcal O(\log n)$ 增长，等距节点的 $\Lambda_n$ 按指数增长；数值对照如下：

| $n$ | 等距节点 $\Lambda_n$ | Chebyshev 节点 $\Lambda_n$ |
| :--- | :--- | :--- |
| 10 | 29.9 | 2.49 |
| 20 | $1.10\times10^{4}$ | 2.90 |

所以等距节点下插值问题本身对数据扰动越来越敏感，单靠提高算术精度或更换求值算法不能解决，必须换节点（Chebyshev）或换形式（分段三次样条，见[Hermite 插值与三次样条](interpolation-hermite-spline.md)）。

## 4. 插值矩阵与 Vandermonde 行列式

把插值条件写成线性方程组。

!!! abstract "定义 4.1（插值矩阵，interpolation matrix）"
    设 $\phi_0,\dots,\phi_n$ 为一组基函数，$x_0,\dots,x_n$ 为节点。称

    $$V=\begin{pmatrix}\phi_0(x_0)&\cdots&\phi_n(x_0)\\ \vdots&&\vdots\\ \phi_0(x_n)&\cdots&\phi_n(x_n)\end{pmatrix}$$

    为**插值矩阵**（interpolation matrix）。记 $\boldsymbol a=(a_0,\dots,a_n)^{\mathsf T}$ 为 $p=\sum_{j=0}^n a_j\phi_j$ 的系数、$\boldsymbol y=(y_0,\dots,y_n)^{\mathsf T}$，则插值条件 $p(x_i)=y_i$ 等价于 $V\boldsymbol a=\boldsymbol y$；它对任意 $\boldsymbol y$ 唯一可解当且仅当 $V$ 可逆。取幂基 $\phi_j(x)=x^{j}$ 时，$V=(x_i^{j})$ 称为 **Vandermonde 矩阵**。

!!! abstract "定理 4.2（Vandermonde 行列式）"
    设 $n\ge1$，$x_0,\dots,x_n$ 互异，$V=(x_i^{j})_{0\le i,j\le n}$，则

    $$\det V=\prod_{0\le i<j\le n}(x_j-x_i)\ne0.$$

??? note "证明"
    **要证**：$\det V=\prod_{0\le i<j\le n}(x_j-x_i)$；节点互异时每个因子非零，故 $\det V\ne0$。

    **已知**：$V=(x_i^{j})_{0\le i,j\le n}$ 是 $n+1$ 阶方阵；只用行列式的三条性质——某行加上另一行的倍数不改变行列式、某行的公因子可提到行列式外、交换两行变号——以及归纳法。

    **第一步（消去第 $0$ 列）**：把第 $i$ 行减去第 $0$ 行（$i=1,\dots,n$），行列式不变；第 $i$ 行变成 $(0,\ x_i-x_0,\ x_i^{2}-x_0^{2},\ \dots,\ x_i^{n}-x_0^{n})$。

    **第二步（提出公因子）**：对 $i=1,\dots,n$、$j\ge1$ 有 $x_i^{j}-x_0^{j}=(x_i-x_0)(x_i^{j-1}+x_i^{j-2}x_0+\cdots+x_0^{j-1})$，故

    $$\det V=\Big(\prod_{i=1}^{n}(x_i-x_0)\Big)\cdot\det\big(q_j(x_i)\big)_{1\le i,j\le n},\qquad q_j(x)=\frac{x^{j}-x_0^{j}}{x-x_0}.$$

    剩下的是第 $1,\dots,n$ 行与第 $1,\dots,n$ 列组成的 $n$ 阶行列式，$q_j$ 是 $j-1$ 次多项式且首项系数为 $1$。

    **第三步（用列变换把 $q_j$ 换成幂函数）**：由恒等式 $q_j-x_0q_{j-1}=x^{j-1}$，从 $j=n$ 递减到 $j=2$，把第 $j-1$ 列的 $x_0$ 倍从第 $j$ 列减去；列变换不改变行列式，做完后第 $j$ 列的元素为 $x_i^{j-1}$。

    **第四步（认出低一阶的 Vandermonde 并归纳）**：所得行列式是节点 $x_1,\dots,x_n$ 的 $n$ 阶 Vandermonde 行列式。$n=1$ 时 $\det\begin{pmatrix}1&x_0\\1&x_1\end{pmatrix}=x_1-x_0$；设 $n-1$ 时公式成立，则该 $n$ 阶行列式等于 $\prod_{1\le i<j\le n}(x_j-x_i)$。与第二步因子相乘得

    $$\det V=\prod_{i=1}^{n}(x_i-x_0)\prod_{1\le i<j\le n}(x_j-x_i)=\prod_{0\le i<j\le n}(x_j-x_i).$$

    节点互异时乘积非零，故 $V$ 可逆，插值方程组对任意数据唯一可解；这与[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)中的唯一性定理一致。$\square$

$\det V\ne0$ 只给出代数上的存在唯一性，数值可靠性由条件数决定。等距节点下 $V$ 的条件数随 $n$ 指数增长：例如 $\kappa_\infty(V)=\|V\|_\infty\|V^{-1}\|_\infty$ 在 $n=10$ 时约为 $6.4\times10^{4}$，$n=12$ 时约为 $5.9\times10^{5}$。这与 $\Lambda_n$ 指数增长相互印证：高次等距插值的问题本身病态，而不只是某个解法不好。

数值求解时，残差小也不能推出系数误差小。记 $\tilde{\boldsymbol a}$ 为近似解、$\boldsymbol r=\boldsymbol y-V\tilde{\boldsymbol a}$ 为残差，则 $V(\tilde{\boldsymbol a}-\boldsymbol a)=-\boldsymbol r$，故

$$\|\tilde{\boldsymbol a}-\boldsymbol a\|_\infty\le\|V^{-1}\|_\infty\|\boldsymbol r\|_\infty,$$

而 $\|V^{-1}\|_\infty$ 可以很大。实际计算插值多项式宜用 Newton 基或稳定的求值公式，不宜先解出单项式系数再逐项求和。

还要区分问题病态与算法失稳。单项式基会放大系数层面的敏感性：对 Chebyshev 节点改用 Chebyshev 基（离散余弦变换）后矩阵条件数很小，而对等距节点即使换基也无法消除 $\Lambda_n$ 指数增长带来的问题病态；正交基的构造与展开见[函数逼近与最小二乘拟合](approximation.md)。另一方面，消元过程中出现小主元、增长因子过大属于算法失稳，采用列主元等策略可以避免这种失稳，但即使采用向后稳定的算法，向前误差仍受条件数 $\kappa_\infty(V)$ 控制。因此 $\det V\ne0$、条件数大与消元不稳定是三个不同层面的结论。

## 5. 多元插值

高维插值分两类。数据落在张量积网格上时，可沿每一维依次作一元插值，代价是节点数随维数指数增长；数据散乱时，常用 Shepard 反距离加权或移动最小二乘，后者在每个求值点重新拟合一个低次多项式，是径向基与无网格方法的基础。

## 例题

!!! example "例 6.1（Runge 现象的量级）"
    对 $f(x)=\dfrac{1}{1+25x^{2}}$ 在 $[-1,1]$ 上分别用等距节点与 Chebyshev 节点作插值，比较 $n=10$ 与 $n=20$ 时的最大误差。

??? note "解答"
    **解**：等距节点取 $x_i=-1+\frac{2i}{n}$，Chebyshev 节点取 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$。在 $[-1,1]$ 的稠密网格上计算最大误差：

    | 节点 | $n=10$ 的最大误差 | $n=20$ 的最大误差 |
    | :--- | :--- | :--- |
    | 等距节点 | 1.92（$x\approx-0.94$） | 59.8（$x\approx0.975$） |
    | Chebyshev 节点 | 0.109（$x\approx0.155$） | 0.015（$x\approx-0.22$） |

    等距节点的误差随 $n$ 增大而爆炸，Chebyshev 节点则稳定下降。余项的机制与前面一致：$f$ 的极点 $z=\pm\mathrm{i}/5$ 使 $|f^{(n+1)}|$ 按 $n!\,5^{n}$ 增长；$n=10$ 时等距节点的 $\max|\omega_{11}|\approx8.5\times10^{-3}$，而 Chebyshev 节点为 $2^{-10}\approx9.8\times10^{-4}$，且它的 Lebesgue 常数只按 $\mathcal O(\log n)$ 增长。

    所以高次插值必须换节点（Chebyshev）或换形式（分段三次样条，见[Hermite 插值与三次样条](interpolation-hermite-spline.md)），加密等距节点适得其反。$\square$

## 习题

1. 在 $[-1,1]$ 上用 5 个等距节点对 $\mathrm{e}^{x}$ 作插值，用定理 1.1 估计误差的上界。
2. 写出 $[0,2]$ 上 5 个 Chebyshev 节点，并求 $\max_{[0,2]}|\omega_5|$。
3. 对 $[-1,1]$ 上的等距节点 $-1,0,1$，求 Lebesgue 常数 $\Lambda_2$。

??? note "习题答案"
    **1.** 5 个节点即 $n=4$，节点为 $-1,-0.5,0,0.5,1$。数值上 $\max_{[-1,1]}|\omega_5(x)|\approx0.1135$（在 $x\approx-0.82$ 处取到）。又 $|f^{(5)}(x)|=\mathrm{e}^{x}\le\mathrm{e}$，故由定理 1.1

    $$|f-p_4|\le\frac{\mathrm{e}}{5!}\times0.1135\approx2.6\times10^{-3}.$$

    **2.** 取 $x_j=1+\cos\frac{(2j+1)\pi}{10}$（$j=0,\dots,4$）。令 $x=1+t$（$t\in[-1,1]$），作变换后为 $[-1,1]$ 上的 Chebyshev 节点，由命题 3.1 得 $\max_{[0,2]}|\omega_5|=2^{-4}=\frac{1}{16}$（在端点取到）。

    **3.** $\ell_0=\frac{x(x-1)}{2}$，$\ell_1=1-x^{2}$，$\ell_2=\frac{x(x+1)}{2}$。由对称性只看 $[0,1]$，有 $|\ell_0|+|\ell_1|+|\ell_2|=x+1-x^{2}$，最大值为 $1+\frac14=\frac54$，在 $x=\pm\frac12$ 取到；故 $\Lambda_2=\frac54=1.25$。

## 常见误区

- **“节点越多越准”**：不对。等距节点加密会触发 Runge 振荡；只有当节点集使 $\Lambda_n$ 增长可控（如 Chebyshev）或改用分段低次插值时，加密才可靠。
- **“$\det V\ne0$ 就数值可靠”**：不对。非奇异只保证唯一可解；条件数随 $n$ 指数增长时，数据的小扰动仍会被放大。
- **“Runge 现象是舍入误差”**：不对。它来自插值余项中 $|f^{(n+1)}|$ 与 $\omega_{n+1}$ 的增长失衡，是方法/问题层面的失败，与浮点舍入无关。

## 相关页面

- 概览：[插值法](interpolation.md)
- 同组：[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)、[Hermite 插值与三次样条](interpolation-hermite-spline.md)
- 先修：[误差分析与计算机算术](error-arithmetic.md)
- 后续：[函数逼近与最小二乘拟合](approximation.md)、[数值积分与数值微分](numerical-integration.md)
- 对照：[线性方程组直接解法](linear-systems-direct.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)

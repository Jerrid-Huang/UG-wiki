# 插值余项、Runge 现象与插值矩阵

会写出插值多项式只是一半，另一半是回答“它离原函数多远、怎么让误差变小”。本页先给出精确的插值余项，再用 Runge 现象说明加密等距节点为什么是错的方向、节点该怎么选；最后把插值写成线性方程组，用 Vandermonde 行列式与条件数区分“理论上可解”与“数值上可靠”，并简述多元插值。

!!! tip "前置与后续"
    前置：[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)（Lagrange 基、差商与唯一性定理）、微积分中的 Rolle 定理、线性代数中的行列式与条件数。后续：[函数逼近与最小二乘拟合](approximation.md)（用正交多项式作基、用 Chebyshev 展开代替高次插值）；工程上真正替代高次插值的做法见[Hermite 插值与三次样条](interpolation-hermite-spline.md)。总入口[插值法](interpolation.md)。

## 1. 插值余项

插值多项式与原函数的差可以用一个带导数的公式精确表示，这是所有插值误差估计的出发点。

!!! abstract "定理 1.1（插值余项）"
    设 $f\in C^{n+1}[a,b]$，$p_n$ 是 $f$ 在 $[a,b]$ 内 $n+1$ 个互异节点上的插值多项式，$\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$。则对任意 $x\in[a,b]$，存在 $\xi=\xi(x)\in(a,b)$ 使
    
    $$f(x)-p_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega_{n+1}(x).$$

??? note "证明"
    **要证**：对每个 $x\in[a,b]$，存在 $\xi=\xi(x)\in(a,b)$ 使 $f(x)-p_n(x)=\dfrac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega_{n+1}(x)$，其中 $\omega_{n+1}(x)=\prod_{j=0}^{n}(x-x_j)$。
    
    **已知**：$f\in C^{n+1}[a,b]$；$p_n$ 满足 $p_n(x_i)=f(x_i)$ 且 $\deg p_n\le n$；$\omega_{n+1}$ 是首项系数为 $1$ 的 $n+1$ 次多项式，故 $\omega_{n+1}^{(n+1)}\equiv(n+1)!$；Rolle 定理可反复使用（每施用一次，互异零点的个数减一）。
    
    **第一步（先处理 $x$ 是节点的平凡情形）**：此时 $\omega_{n+1}(x)=0$，而 $p_n(x)=f(x)$，两端同时为零，结论对任意 $\xi$ 都成立。以下设 $x$ 不是节点，于是 $\omega_{n+1}(x)\ne0$，下面的除法有意义。
    
    **第二步（造辅助函数）**：取
    
    $$c=\frac{f(x)-p_n(x)}{\omega_{n+1}(x)},\qquad g(t)=f(t)-p_n(t)-c\,\omega_{n+1}(t).$$
    
    $c$ 的取法正是为了让 $g(x)=0$：把 $t=x$ 代入得 $g(x)=f(x)-p_n(x)-c\,\omega_{n+1}(x)=0$。之所以选 $\omega_{n+1}$ 作修正项，是因为它在每个节点为零，不会破坏已有的零点。
    
    **第三步（数 $g$ 的零点）**：对每个 $i$ 有 $g(x_i)=f(x_i)-p_n(x_i)-c\cdot0=0$；再计入第二步的 $g(x)=0$，且 $x$ 与各节点互异，故 $g$ 在 $[a,b]$ 内有 $n+2$ 个互异零点。
    
    **第四步（施 $n+1$ 次 Rolle）**：$n+2$ 个零点相邻配对给出 $n+1$ 个区间，每个区间内有一个 $g'$ 的零点；对 $g'$ 再配对得 $n$ 个，……，如此重复 $n+1$ 次后得 $\xi\in(a,b)$ 使 $g^{(n+1)}(\xi)=0$。
    
    **第五步（算出 $g^{(n+1)}$ 并解出 $c$）**：由 $\deg p_n\le n$ 得 $p_n^{(n+1)}\equiv0$，由 $\omega_{n+1}$ 的首项系数为 $1$ 得 $\omega_{n+1}^{(n+1)}\equiv(n+1)!$，故
    
    $$0=g^{(n+1)}(\xi)=f^{(n+1)}(\xi)-c\,(n+1)!,$$
    
    即 $c=f^{(n+1)}(\xi)/(n+1)!$。代回第二步 $c$ 的定义，得 $f(x)-p_n(x)=c\,\omega_{n+1}(x)=\dfrac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega_{n+1}(x)$。
    
    **结论**：对每个 $x\in[a,b]$ 都找到了这样的 $\xi$，余项公式成立；它把误差拆成“函数的光滑度”与“节点的几何布置”两个因子。$\square$

余项由两部分相乘：$f^{(n+1)}(\xi)/(n+1)!$ 是函数本身的“光滑度”，$\omega_{n+1}(x)$ 是节点的几何布置。前者无法控制，后者可以设计——这正是节点选择的意义。

## 2. Runge 现象

**Runge 现象**（Runge phenomenon）：对 $f(x)=\frac{1}{1+25x^{2}}$ 在 $[-1,1]$ 上取等距节点，随着节点数增加，插值多项式在区间两端剧烈振荡，误差不但不减小反而趋于无穷。原因是余项的两个因子在赛跑：$f$ 的极点距实轴只有 $0.2$，$|f^{(n+1)}|$ 按 $n!\,5^{n}$ 量级增长；而等距节点的 $|\omega_{n+1}(x)|$ 随 $n$ 只是缓慢衰减（Chebyshev 节点则把它压到 $2^{-n}$）。增长压倒衰减，等距高次插值便发散。

## 3. 节点选择与 Lebesgue 常数

余项公式里的两个因子中只有 $\omega_{n+1}$ 可以设计，于是“选节点”就是一个明确的极小化问题：在 $[a,b]$ 上让 $\max\lvert\omega_{n+1}(x)\rvert$ 尽量小。等距节点的这个量在区间中部很小、在两端迅速变大，这正是 Runge 现象中插值曲线两头振荡的几何原因。

**Chebyshev 节点**在 $[-1,1]$ 上取 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$（$j=0,\dots,n$），把这同一量压到最小：习题 2 将证明对它们有 $\max\lvert\omega_{n+1}\rvert=2^{-n}$，而首项系数为 $1$ 的 $n+1$ 次多项式在 $[-1,1]$ 上的最大模不能小于 $2^{-n}$，所以这个界已经是最优的。一般区间 $[a,b]$ 上先作变换 $x=\frac{a+b}{2}+\frac{b-a}{2}t$ 再用同样的节点即可。

另一个刻画插值稳定性的量是 **Lebesgue 常数**

$$\Lambda_n=\max_{x\in[a,b]}\sum_{k=0}^{n}\lvert\ell_k(x)\rvert,$$

它是插值算子 $f\mapsto p_n$ 的最大放大倍数：取 $f$ 的任一最佳逼近 $q$（次数不超过 $n$），则 $p_n-q$ 正是 $f-q$ 在同样节点上的插值多项式，故 $|f-p_n|\le|f-q|+|p_n-q|\le(1+\Lambda_n)\max|f-q|$，即插值误差不超过最佳逼近余项的 $1+\Lambda_n$ 倍。Chebyshev 节点的 $\Lambda_n$ 只按 $\log n$ 增长，等距节点的 $\Lambda_n$ 按指数增长——这就是“必须换节点”的定量表述，而“换形式”的做法见[Hermite 插值与三次样条](interpolation-hermite-spline.md)。

## 4. 插值矩阵与 Vandermonde 行列式

把插值问题写成线性方程组，系数矩阵就是**插值矩阵**（interpolation matrix）。设基函数为 $\phi_0,\dots,\phi_n$，节点为 $x_0,\dots,x_n$，则条件 $p(x_i)=y_i$ 等价于 $V\boldsymbol a=\boldsymbol y$，其中

$$V=\begin{pmatrix}\phi_0(x_0)&\phi_1(x_0)&\cdots&\phi_n(x_0)\\ \vdots& &\vdots\\ \phi_0(x_n)&\phi_1(x_n)&\cdots&\phi_n(x_n)\end{pmatrix}.$$

插值问题对任意数据唯一可解，当且仅当 $V$ 非奇异。取基 $\phi_j(x)=x^{j}$ 时 $V$ 就是 Vandermonde 矩阵。

!!! abstract "定理 4.1（Vandermonde 行列式）"
    设 $x_0,\dots,x_n$ 互异，$V=(x_i^{j})_{0\le i,j\le n}$，则
    
    $$\det V=\prod_{0\le i<j\le n}(x_j-x_i)\neq0.$$

??? note "证明"
    **要证**：$\det V=\prod_{0\le i<j\le n}(x_j-x_i)$；节点互异时每个因子非零，故 $\det V\ne0$。
    
    **已知**：$V=(x_i^{j})_{0\le i,j\le n}$ 是 $n+1$ 阶方阵；只用行列式的三条性质——某行加上另一行的倍数不改变行列式、某行的公因子可提到行列式外、交换两行变号；以及归纳法。
    
    **第一步（消去第 $0$ 列）**：把第 $i$ 行减去第 $0$ 行（$i=1,\dots,n$）。“某行加另一行的倍数”不改变行列式，故行列式不变。第 $i$ 行变成 $(0,\ x_i-x_0,\ x_i^{2}-x_0^{2},\ \dots,\ x_i^{n}-x_0^{n})$，而第 $0$ 行仍是 $(1,x_0,\dots,x_0^{n})$。
    
    **第二步（提出公因子）**：对 $i=1,\dots,n$、$j\ge1$ 有 $x_i^{j}-x_0^{j}=(x_i-x_0)(x_i^{j-1}+x_i^{j-2}x_0+\cdots+x_0^{j-1})$，故第 $i$ 行的每个非零元都含因子 $x_i-x_0$，可提到行列式外：
    
    $$\det V=\Big(\prod_{i=1}^{n}(x_i-x_0)\Big)\cdot\det\big(q_j(x_i)\big)_{1\le i,j\le n},\qquad q_j(x)=\frac{x^{j}-x_0^{j}}{x-x_0}.$$
    
    这里剩下的是第 $1,\dots,n$ 行与第 $1,\dots,n$ 列组成的 $n$ 阶行列式（第 $0$ 列已是 $(1,0,\dots,0)^{\mathsf T}$，按它展开即可去掉第 $0$ 行）；$q_j$ 是 $j-1$ 次多项式，首项系数为 $1$。
    
    **第三步（用列变换把 $q_j$ 换成幂函数）**：注意恒等式 $q_j-x_0q_{j-1}=x^{j-1}$——两边乘 $x-x_0$ 后都等于 $x^{j}-x_0^{j}$，展开即可验证。于是从 $j=n$ 递减到 $j=2$，把第 $j-1$ 列的 $x_0$ 倍从第 $j$ 列减去；列变换不改变行列式，且处理第 $j$ 列时第 $j-1$ 列尚未改动，所以代入的确实是 $q_{j-1}$。做完后第 $j$ 列的元素为 $x_i^{j-1}$。
    
    **第四步（认出低一阶的 Vandermonde 并归纳）**：所得行列式是节点 $x_1,\dots,x_n$ 的 $n$ 阶 Vandermonde 行列式 $\det(x_i^{j-1})_{1\le i,j\le n}$，即命题中 $n-1$ 的情形。对 $n$ 归纳：$n=1$ 时 $\det\begin{pmatrix}1&x_0\\1&x_1\end{pmatrix}=x_1-x_0$，成立；设 $n-1$ 时成立，则该 $n$ 阶行列式等于 $\prod_{1\le i<j\le n}(x_j-x_i)$。与第二步的因子相乘，
    
    $$\det V=\prod_{i=1}^{n}(x_i-x_0)\prod_{1\le i<j\le n}(x_j-x_i)=\prod_{0\le i<j\le n}(x_j-x_i),$$
    
    最后一步只是把 $i=0$ 的那些因子 $x_j-x_0$ 补写进乘积。
    
    **结论**：$\det V=\prod_{0\le i<j\le n}(x_j-x_i)$；节点互异时乘积非零，故 $V$ 可逆，插值方程组对任意数据唯一可解——这与[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)中定理 1.1 的结论一致。$\square$

$V$ 非奇异但可能极端病态：等距节点下 $\kappa(V)$ 随 $n$ 指数增长，这正是“高次插值不可靠”的矩阵语言。改用正交基（如 Chebyshev 或 Legendre 多项式）可显著降低条件数，见 [函数逼近与最小二乘拟合](approximation.md)。

## 5. 多元插值

**多元插值**分两类：若数据在张量积网格上，可逐维做一元插值，代价是节点数随维数指数增长；若数据是散乱的，常用 Shepard 反距离加权或移动最小二乘，后者在每个求值点重新拟合一个低次多项式，是径向基与无网格方法的基础。

## 例题

!!! example "例 1（Runge 现象的量级）"
    对 $f(x)=\frac{1}{1+25x^{2}}$ 在 $[-1,1]$ 上分别用等距节点与 Chebyshev 节点插值，比较 $n=10$ 与 $n=20$ 时的最大误差。

??? note "解答"
    $f$ 在 $z=\pm\mathrm{i}/5$ 处有极点，距实轴只有 $0.2$，其高阶导数按 $n!\,5^{n}$ 量级增长，理论上早已预示麻烦。实际计算给出
    
    - 等距节点：$\max|f-p_{10}|\approx1.92$（在 $x\approx-0.94$ 取到），$\max|f-p_{20}|\approx59.8$（在 $x\approx-0.98$ 取到）——误差随 $n$ 增大而爆炸；
    - Chebyshev 节点 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$：$\max|f-p_{10}|\approx0.109$，$\max|f-p_{20}|\approx0.015$，误差稳定下降。
    
    节点集给定时 $|f^{(n+1)}|$ 无法改变，能设计的只有 $\omega_{n+1}$。等距节点下 $\max|\omega_{11}|\approx8.5\times10^{-3}$，Chebyshev 节点把同一量压到 $2^{-10}\approx9.8\times10^{-4}$；更关键的是两个节点集的 Lebesgue 常数：Chebyshev 节点只按 $\log n$ 增长，等距节点按指数增长。
    
    因此高次插值必须换节点或换形式：工程上普遍采用三次样条（见[Hermite 插值与三次样条](interpolation-hermite-spline.md)）或 Chebyshev 展开，而不是加密等距节点。$\square$

## 习题

1. 在 $[-1,1]$ 上用 5 个等距节点对 $\mathrm{e}^{x}$ 作插值，用定理 1.1 估计误差的上界。
2. 设 $x_j=\cos\frac{(2j+1)\pi}{2(n+1)}$（$j=0,\dots,n$），$T_{n+1}(x)=\cos\bigl((n+1)\arccos x\bigr)$。证明 $\omega_{n+1}(x)=2^{-n}T_{n+1}(x)$，从而 $\max_{\lvert x\rvert\le1}\lvert\omega_{n+1}(x)\rvert=2^{-n}$。

??? note "习题答案"
    **1.** 5 个节点即 $n=4$，节点为 $-1,-0.5,0,0.5,1$。数值上 $\max_{[-1,1]}|\omega_5(x)|\approx0.1135$（在 $x\approx-0.82$ 取到）。又 $|f^{(5)}(x)|=\mathrm{e}^{x}\le\mathrm{e}$，故
    
    $$|f-p_4|\le\frac{\mathrm{e}}{5!}\times0.1135\approx2.6\times10^{-3}.$$
    
    **2.** $T_{n+1}$ 的首项系数为 $2^{n}$，其零点恰为 $\cos\frac{(2j+1)\pi}{2(n+1)}$（$j=0,\dots,n$）；于是 $2^{-n}T_{n+1}$ 是首项系数为 $1$、零点正是这些 $x_j$ 的 $n+1$ 次多项式，与 $\omega_{n+1}$ 是同一个多项式。又 $\lvert T_{n+1}(x)\rvert=\lvert\cos((n+1)\arccos x)\rvert\le1$ 且 $x=1$ 处取到 $1$，故 $\max\lvert\omega_{n+1}\rvert=2^{-n}$。与例 1 的数值对照：$n=10$ 时等距节点的 $\max\lvert\omega_{11}\rvert\approx8.5\times10^{-3}$，而 $2^{-10}\approx9.8\times10^{-4}$。

## 相关页面

- 概览：[插值法](interpolation.md)
- 同组：[多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md)、[Hermite 插值与三次样条](interpolation-hermite-spline.md)
- 先修：[误差分析与计算机算术](error-arithmetic.md)（条件数与误差传播）
- 后续：[函数逼近与最小二乘拟合](approximation.md)（正交多项式基、Chebyshev 最佳一致逼近）
- 应用：[数值积分与数值微分](numerical-integration.md)（Newton–Cotes 求积公式的误差项由插值余项给出）
- 线性代数：[线性方程组直接解法](linear-systems-direct.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)

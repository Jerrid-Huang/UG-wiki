# 无穷级数与傅里叶展开

级数把「求和」变成「求极限」：部分和的极限存在就称级数收敛，正项级数的敛散性由部分和的单调性与有界性控制。本页先给出数项级数的判别法，再区分绝对收敛与条件收敛，随后讨论幂级数的收敛半径与 Taylor 级数，最后给出 Fourier 级数的系数、收敛定理与 Parseval 等式。

!!! tip "前置与后续"
    前置：[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)的数列极限与 Cauchy 准则，[Taylor 展开与极值](single-variable-differential-taylor.md)的 Taylor 公式。后续：[解析函数的级数表示](../math-physics/series.md)把幂级数搬到复平面，[Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)用 Fourier 级数解方程。

## 1. 数项级数的收敛与正项判别法

对非负项级数，部分和单调不减，于是「收敛」与「部分和有上界」等价；这把敛散问题化为估值问题，只需找到一个可求和的对照级数。

!!! abstract "定义 1.1（部分和与收敛）"
    设 $\{u_n\}$ 为数列，$S_N=\sum_{n=1}^{N}u_n$ 称为**部分和**（partial sum）。若 $\{S_N\}$ 收敛于有限数 $S$，则称级数 $\sum_{n=1}^{\infty}u_n$ **收敛**（convergent）于 $S$，否则称**发散**（divergent）。由 [实数、序列与级数](../real-analysis/lebl-reals-sequences.md)的 Cauchy 准则，$\sum u_n$ 收敛当且仅当对任意 $\varepsilon>0$ 存在 $N$，使 $n>m>N$ 时 $\left|\sum_{k=m+1}^{n}u_k\right|<\varepsilon$。收敛级数必有 $u_n\to0$。

!!! abstract "定理 1.1（比较判别法）"
    设存在 $N_0$ 使 $0\le u_n\le v_n$ 对一切 $n\ge N_0$ 成立。若 $\sum v_n$ 收敛，则 $\sum u_n$ 收敛；若 $\sum u_n$ 发散，则 $\sum v_n$ 发散。

??? note "证明"
    **要证**：大项级数收敛蕴含小项级数收敛，小项级数发散蕴含大项级数发散。
    
    **已知**：定义 1.1；非负项级数的部分和单调不减，故收敛当且仅当有上界；删去有限项不改变敛散性。
    
    **第一步（削去开头）**：删去前 $N_0-1$ 项，不妨设 $0\le u_n\le v_n$ 对一切 $n\ge1$ 成立；记 $U_N=\sum_{k=1}^{N}u_k$、$V_N=\sum_{k=1}^{N}v_k$，则 $0\le U_N\le V_N$，且两者单调不减。
    
    **第二步（上界传递）**：$\sum v_n$ 收敛时 $V_N$ 有界，故 $U_N$ 有界，$\sum u_n$ 收敛；$\sum u_n$ 发散时 $U_N$ 无界，由 $V_N\ge U_N$ 得 $V_N$ 无界，$\sum v_n$ 发散。
    
    **结论**：比较判别法成立。 $\square$

!!! abstract "定理 1.2（比值判别法与根值判别法）"
    设存在 $N_0$ 使 $u_n>0$ 对一切 $n\ge N_0$ 成立。若 $\lim_{n\to\infty}\frac{u_{n+1}}{u_n}=q$，则 $q<1$ 时 $\sum u_n$ 收敛、$q>1$ 时发散；若 $\limsup_{n\to\infty}\sqrt[n]{u_n}=q$，结论相同。这里 $\limsup_{n\to\infty}u_n=\lim_{N\to\infty}\sup_{n\ge N}u_n$ 表示上极限，允许 $q=0$ 与 $q=+\infty$。

??? note "证明"
    **要证**：两种判别法在 $q<1$ 时推出收敛，在 $q>1$ 时推出通项不趋于零。
    
    **已知**：定义 1.1（收敛必有 $u_n\to0$）；定理 1.1 与几何级数（$0\le r<1$ 时 $\sum r^n$ 收敛）；上极限的刻画：$q<1$ 时对任意 $q<r<1$，当 $n$ 充分大时 $\sqrt[n]{u_n}\le r$；$q>1$（含 $q=+\infty$）时有无穷多个 $n$ 使 $\sqrt[n]{u_n}>1$。
    
    **第一步（比值）**：$q<1$ 时取 $q<r<1$，当 $n\ge N$ 时 $\frac{u_{n+1}}{u_n}\le r$，累乘得 $u_n\le u_N r^{n-N}$，由定理 1.1 与几何级数得收敛；$q>1$ 时当 $n\ge N$ 时 $\frac{u_{n+1}}{u_n}>1$，故 $u_n\ge u_N>0$，通项不趋于零。
    
    **第二步（根值）**：$q<1$ 时取 $q<r<1$，当 $n$ 充分大时 $u_n\le r^n$，由定理 1.1 收敛；$q>1$ 时有无穷多个 $n$ 使 $u_n>1$，通项不趋于零。
    
    **结论**：两种判别法均成立。 $\square$

!!! abstract "定理 1.3（积分判别法与 $p$ 级数）"
    设 $f$ 在 $[1,+\infty)$ 上非负、连续、单调不增，$u_n=f(n)$。则 $\sum_{n=1}^{\infty}u_n$ 与反常积分 $\int_{1}^{+\infty}f(x)\,\mathrm{d}x$ 同敛散。取 $f(x)=x^{-p}$（$p>0$）得 **$p$ 级数** $\sum_{n=1}^{\infty}\frac{1}{n^{p}}$：$p>1$ 时收敛，$0<p\le1$ 时发散；$p\le0$ 时通项不趋于零，亦发散。

??? note "证明"
    **要证**：非负单调不增的 $f$ 使级数与反常积分同敛散，且 $p$ 级数当且仅当 $p>1$ 时收敛。
    
    **已知**：$f$ 单调不增，故在 $[k,k+1]$ 上 $f(k+1)\le f(x)\le f(k)$；积分保序；定义 1.1。
    
    **第一步（阶梯夹逼）**：对 $k=1,\dots,N-1$ 在 $[k,k+1]$ 上积分并相加，得
    
    $$\sum_{k=2}^{N}f(k)\le\int_{1}^{N}f(x)\,\mathrm{d}x\le\sum_{k=1}^{N-1}f(k).$$
    
    **第二步（同敛散）**：积分收敛时左式给部分和上界；级数收敛时右式给 $\int_1^N f$ 上界；取逆否得另一方向。
    
    **第三步（$p$ 级数）**：$p\le0$ 时 $n^{-p}\not\to0$，发散；$p>0$ 时用积分判别法：$p\ne1$ 时 $\int_1^T x^{-p}\,\mathrm{d}x=\frac{T^{1-p}-1}{1-p}$，仅当 $p>1$ 时有界并趋于 $\frac1{p-1}$；$p=1$ 时为 $\ln T\to+\infty$。
    
    **结论**：级数与反常积分同敛散，$p$ 级数当且仅当 $p>1$ 时收敛。 $\square$

比值与根值判别法在 $q=1$ 时失效：调和级数（$p=1$）与 $\sum n^{-2}$（$p=2$）的相应极限都等于 $1$，但前者发散、后者收敛；这也说明 $u_n\to0$ 只是收敛的必要条件。

## 2. 绝对收敛、交错级数与 Dirichlet 判别法

通项变号后部分和不再单调，比较判别法失效。最常见的变号来源是 $(-1)^n$，此时正负抵消可能带来收敛；抵消的强弱正好把收敛分为绝对收敛与条件收敛。

!!! abstract "定义 2.1（绝对收敛与条件收敛）"
    若 $\sum|u_n|$ 收敛，称 $\sum u_n$ **绝对收敛**（absolutely convergent）；若 $\sum u_n$ 收敛而 $\sum|u_n|$ 发散，称**条件收敛**（conditionally convergent）。

!!! abstract "命题 2.1（绝对收敛蕴含收敛）"
    若 $\sum_{n=1}^{\infty}|u_n|$ 收敛，则 $\sum_{n=1}^{\infty}u_n$ 收敛。

??? note "证明"
    **要证**：$\sum u_n$ 满足定义 1.1 的 Cauchy 准则。
    
    **已知**：定义 1.1；$\sum|u_n|$ 收敛；三角不等式。
    
    **第一步（控制尾和）**：对 $n>m>N$，$\left|\sum_{k=m+1}^{n}u_k\right|\le\sum_{k=m+1}^{n}|u_k|$。
    
    **第二步（取极限）**：对任意 $\varepsilon>0$，由 $\sum|u_k|$ 收敛取 $N$ 使 $n>m>N$ 时 $\sum_{k=m+1}^{n}|u_k|<\varepsilon$，于是 $\left|\sum_{k=m+1}^{n}u_k\right|<\varepsilon$，Cauchy 准则成立。
    
    **结论**：$\sum u_n$ 收敛。 $\square$

绝对收敛级数任意重排不改变和，条件收敛级数则可能被重排成任意指定的数（重排定理，见 [数项级数理论](../analysis/series-of-numbers.md)）；因此重排只在绝对收敛时使用。

!!! abstract "定理 2.1（Leibniz 判别法）"
    设 $\{u_n\}$ 单调不增、$u_n>0$ 且 $u_n\to0$，则交错级数 $\sum_{n=1}^{\infty}(-1)^{n+1}u_n$ 收敛，且其部分和 $S_N$ 与和 $S$ 满足 $|S-S_N|\le u_{N+1}$。

??? note "证明"
    **要证**：交错级数的奇、偶子列收敛到同一极限，且截断误差不超过第一个被丢弃的项。
    
    **已知**：$u_n$ 单调不增且趋于零；单调有界数列收敛；定义 1.1。
    
    **第一步（奇偶子列单调）**：由 $S_{2k}-S_{2k-2}=u_{2k-1}-u_{2k}\ge0$ 与 $S_{2k+1}-S_{2k-1}=u_{2k+1}-u_{2k}\le0$，偶子列递增、奇子列递减，且 $S_2\le S_{2k}\le S_{2k+1}\le S_1$。
    
    **第二步（同极限与余项）**：两子列单调有界故收敛；又 $S_{2k+1}-S_{2k}=u_{2k+1}\to0$，故两者极限相同，记为 $S$；相邻两项把 $S$ 夹在中间，故 $|S-S_N|\le|S_{N+1}-S_N|=u_{N+1}$。
    
    **结论**：级数收敛且满足所述余项估计。 $\square$

!!! abstract "定理 2.2（Dirichlet 判别法）"
    设部分和 $\sigma_n=\sum_{k=1}^{n}a_k$ 有界，即存在常数 $M$ 使 $|\sigma_n|\le M$，且 $\{b_n\}$ 单调趋于 $0$，则 $\sum_{n=1}^{\infty}a_nb_n$ 收敛。

??? note "证明"
    **要证**：$\sum a_nb_n$ 满足定义 1.1 的 Cauchy 准则。
    
    **已知**：$|\sigma_n|\le M$；不妨设 $b_n$ 单调递减趋于 $0$（递增时把 $b_n$ 换成 $-b_n$）；$a_k=\sigma_k-\sigma_{k-1}$。
    
    **第一步（分部求和）**：由 $a_k=\sigma_k-\sigma_{k-1}$ 得
    
    $$\sum_{k=m+1}^{n}a_kb_k=\sigma_nb_n-\sigma_mb_{m+1}+\sum_{k=m+1}^{n-1}\sigma_k(b_k-b_{k+1}).$$
    
    **第二步（估值）**：因 $b_k-b_{k+1}\ge0$，取绝对值得
    
    $$\left|\sum_{k=m+1}^{n}a_kb_k\right|\le M\left(b_n+b_{m+1}+\sum_{k=m+1}^{n-1}(b_k-b_{k+1})\right)=2Mb_{m+1}.$$
    
    **第三步（取极限）**：$b_{m+1}\to0$，故 $m$ 充分大时 $2Mb_{m+1}<\varepsilon$，Cauchy 准则成立。
    
    **结论**：$\sum a_nb_n$ 收敛；取 $a_n=(-1)^{n+1}$、$b_n=u_n$ 即得定理 2.1 的收敛部分。 $\square$

## 3. 幂级数与收敛半径

把通项换成 $c_n(x-a)^n$，敛散性依赖于参数 $x$：通常在一个开区间内绝对收敛、在区间外发散，端点要看具体情形。这种结构由 Abel 定理与根值判别法给出。

!!! abstract "定义 3.1（幂级数与收敛半径）"
    称 $\sum_{n=0}^{\infty}c_n(x-a)^n$ 为**幂级数**（power series）。使级数收敛的 $x$ 的全体称为**收敛域**，其中 $|x-a|$ 的上确界记为 $R$，称为**收敛半径**（radius of convergence）；$|x-a|<R$ 为收敛区间，$R<+\infty$ 时端点 $x=a\pm R$ 需单独判断。若只在 $x=a$ 收敛则 $R=0$，若对一切 $x$ 收敛则 $R=+\infty$。

!!! abstract "定理 3.1（Abel 定理与 Cauchy–Hadamard 公式）"
    设 $\sum_{n=0}^{\infty}c_n(x-a)^n$ 的收敛半径为 $R$，则
    
    $$R=\frac{1}{\limsup_{n\to\infty}\sqrt[n]{|c_{n}|}},$$
    
    其中分母为 $0$ 时 $R=+\infty$，为 $+\infty$ 时 $R=0$。级数在 $|x-a|<R$ 内绝对收敛、在 $|x-a|>R$ 外发散。若级数在 $x_1\ne a$ 处收敛，则对一切 $|x-a|<|x_1-a|$ 绝对收敛；若 $\lim_{n\to\infty}\left|\frac{c_{n+1}}{c_{n}}\right|=q\in(0,+\infty)$，则 $R=\frac1q$。

??? note "证明"
    **要证**：收敛半径由根值上极限给出，区间内绝对收敛、区间外发散；在 $x_1$ 处收敛可推出更内侧点绝对收敛；比值极限存在时 $R=1/q$。
    
    **已知**：收敛级数的通项趋于零，故有界；定理 1.1 的比较判别法；定理 1.2 的根值判别法。
    
    **第一步（通项有界）**：$c_n(x_1-a)^n\to0$，故存在 $M$ 使 $|c_n(x_1-a)^n|\le M$ 对一切 $n$ 成立。
    
    **第二步（几何压制）**：取 $\rho=\frac{|x-a|}{|x_1-a|}<1$，则 $|c_n(x-a)^n|\le M\rho^n$，由定理 1.1 得 $\sum c_n(x-a)^n$ 绝对收敛。
    
    **第三步（半径公式）**：对 $\sum|c_n(x-a)^n|$ 用定理 1.2 的根值判别法，通项根值的上极限为 $|x-a|\limsup_{n}\sqrt[n]{|c_n|}$；它小于 $1$ 时绝对收敛，大于 $1$ 时通项不趋于零而发散，故收敛的 $|x-a|$ 的上确界如公式所示。
    
    **第四步（比值情形）**：若 $\lim_{n\to\infty}\left|\frac{c_{n+1}}{c_n}\right|=q$，则对任意 $0<\varepsilon<q$，当 $n$ 充分大时 $(q-\varepsilon)|c_n|\le|c_{n+1}|\le(q+\varepsilon)|c_n|$；累乘并开 $n$ 次方，令 $n\to\infty$ 再令 $\varepsilon\to0$，得 $\limsup_{n}\sqrt[n]{|c_n|}=q$，由半径公式得 $R=\frac1q$。
    
    **结论**：幂级数在收敛区间内绝对收敛、在区间外发散，分界点由公式给出。 $\square$

在收敛区间 $|x-a|<R$ 内，幂级数可逐项求导、逐项积分，所得级数的收敛半径仍为 $R$（因 $\lim_{n\to\infty}\sqrt[n]{n}=1$）；端点处敛散性可能改变，例如 $\sum\frac{x^n}{n}$ 的半径为 $1$，在 $x=-1$ 收敛而在 $x=1$ 发散。证明见 [幂级数与 Taylor 级数](../analysis/power-series-functions.md)。

## 4. Taylor 级数与初等函数展开

幂级数还可以反过来读：给定函数 $f$，问它能否写成 $\sum\frac{f^{(n)}(a)}{n!}(x-a)^n$。答案取决于余项的衰减速度；带 Lagrange 余项的 Taylor 公式见 [Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1。

!!! abstract "定义 4.1（Taylor 级数）"
    设 $f$ 在点 $a$ 处任意阶可导，称
    
    $$\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^{n}$$
    
    为 $f$ 在 $a$ 处的 **Taylor 级数**（Taylor series）。

!!! abstract "定理 4.1（Taylor 级数的收敛条件）"
    设 $f$ 在含 $a$ 与 $x$ 的开区间上任意阶可导，其 Taylor 公式的 Lagrange 余项为 $R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}$，其中 $\xi$ 介于 $a$ 与 $x$ 之间。若对每个 $n$ 存在 $M_n$ 使 $|f^{(n+1)}|\le M_n$ 在 $a$ 与 $x$ 之间成立，且 $M_n\frac{|x-a|^{n+1}}{(n+1)!}\to0$，则
    
    $$f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^{n}.$$

??? note "证明"
    **要证**：在给定条件下，Taylor 公式的余项趋于零，从而部分和收敛到 $f(x)$。
    
    **已知**：带 Lagrange 余项的 Taylor 公式（[Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1）；定义 4.1；余项估计条件。
    
    **第一步（余项估计）**：$|R_n(x)|\le M_n\frac{|x-a|^{n+1}}{(n+1)!}\to0$。
    
    **第二步（取极限）**：$f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k+R_n(x)$，令 $n\to\infty$ 即得。
    
    **结论**：$f$ 在该点等于其 Taylor 级数。 $\square$

由定理 4.1、几何级数以及逐项求导与逐项积分可得下列常用展开（$\alpha$ 为常数）；表中未写出的端点需单独判断。

| 函数 | 展开 | 收敛范围 |
| :--- | :--- | :--- |
| $e^x$ | $\sum_{n=0}^{\infty}\frac{x^n}{n!}$ | $\mathbb{R}$ |
| $\sin x$ | $\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n+1}}{(2n+1)!}$ | $\mathbb{R}$ |
| $\cos x$ | $\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n}}{(2n)!}$ | $\mathbb{R}$ |
| $\frac{1}{1-x}$ | $\sum_{n=0}^{\infty}x^n$ | $\lvert x\rvert<1$ |
| $\ln(1+x)$ | $\sum_{n=1}^{\infty}\frac{(-1)^{n+1}x^n}{n}$ | $-1<x\le1$ |
| $(1+x)^{\alpha}$ | $1+\sum_{n=1}^{\infty}\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}x^n$ | $\lvert x\rvert<1$，端点单独判断 |

## 5. Fourier 级数与 Parseval 等式

Taylor 级数用多项式逼近函数，适合光滑函数；周期函数更自然的基是一族正交三角函数。每一对 $\cos nx$、$\sin nx$ 对应一个频率，系数是该频率上的振幅。

!!! abstract "定义 5.1（Fourier 级数与 Fourier 系数）"
    设 $f$ 在 $[-\pi,\pi]$ 上可积，称
    
    $$\frac{a_{0}}{2}+\sum_{n=1}^{\infty}\left(a_{n}\cos nx+b_{n}\sin nx\right)$$
    
    为 $f$ 的 **Fourier 级数**（Fourier series），其中
    
    $$a_{n}=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos nx\,\mathrm{d}x,\qquad b_{n}=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin nx\,\mathrm{d}x.$$
    
    这里 $a_n$ 对 $n\ge0$、$b_n$ 对 $n\ge1$ 计算；系数由三角函数的正交性确定，但级数是否收敛到 $f$ 需要另加条件。

!!! abstract "定理（Fourier 级数的收敛定理）"
    设 $f$ 以 $2\pi$ 为周期且在 $[-\pi,\pi]$ 上分段光滑（即只有有限个分段点，在每段上有连续导数，分段点处有左右导数），则其 Fourier 级数对每个 $x$ 收敛，且
    
    $$\frac{a_{0}}{2}+\sum_{n=1}^{\infty}\left(a_{n}\cos nx+b_{n}\sin nx\right)=\frac{f(x+)+f(x-)}{2}.$$
    
    连续点处右端即 $f(x)$，跳跃点处取左右极限的平均。证明见 [Fourier 分析](../analysis/fourier-analysis.md)。

!!! abstract "定理 5.1（Bessel 不等式与 Parseval 等式）"
    设 $f$ 在 $[-\pi,\pi]$ 上可积，$a_n,b_n$ 为其 Fourier 系数，则
    
    $$\frac{a_{0}^{2}}{2}+\sum_{n=1}^{\infty}\left(a_{n}^{2}+b_{n}^{2}\right)\le\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)^{2}\,\mathrm{d}x.$$
    
    此即 **Bessel 不等式**（Bessel inequality）；若 $f$ 分段光滑，则等号成立，称为 **Parseval 等式**（Parseval identity）。

??? note "推导"
    **要证**：Bessel 不等式，并在 $f$ 分段光滑时取等号。
    
    **已知**：定义 5.1；三角函数的正交性（$\{\cos nx,\sin nx\}$ 两两正交，且 $\int_{-\pi}^{\pi}\cos^2 nx\,\mathrm{d}x=\int_{-\pi}^{\pi}\sin^2 nx\,\mathrm{d}x=\pi$）；$f$ 分段光滑时 Fourier 级数均方收敛于 $f$（即 $\int_{-\pi}^{\pi}|S_N-f|^2\,\mathrm{d}x\to0$，见 [Fourier 分析](../analysis/fourier-analysis.md)）。
    
    **第一步（部分和的范数）**：记 $N$ 阶部分和为 $S_N$，正交性给出
    
    $$\int_{-\pi}^{\pi}S_N^{2}\,\mathrm{d}x=\pi\left(\frac{a_{0}^{2}}{2}+\sum_{n=1}^{N}\left(a_{n}^{2}+b_{n}^{2}\right)\right).$$
    
    **第二步（消去交叉项）**：由系数定义 $\int_{-\pi}^{\pi}fS_N\,\mathrm{d}x=\pi\left(\frac{a_0^2}{2}+\sum_{n=1}^{N}(a_n^2+b_n^2)\right)=\int_{-\pi}^{\pi}S_N^2\,\mathrm{d}x$，故
    
    $$\int_{-\pi}^{\pi}(f-S_N)^{2}\,\mathrm{d}x=\int_{-\pi}^{\pi}f^{2}\,\mathrm{d}x-\pi\left(\frac{a_{0}^{2}}{2}+\sum_{n=1}^{N}\left(a_{n}^{2}+b_{n}^{2}\right)\right).$$
    
    **第三步（非负性与取等）**：左端非负，令 $N\to\infty$ 得 Bessel 不等式；$f$ 分段光滑时 $S_N$ 均方收敛于 $f$，左端趋于零，故取等号。
    
    **结论**：Bessel 不等式成立，分段光滑时化为 Parseval 等式。 $\square$

## 例题

!!! example "例 6.1（条件收敛与截断误差）"
    讨论 $\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{\sqrt{n}}$ 的收敛类型，并估计用前 $100$ 项近似和的误差。

??? note "解答"
    $u_n=\frac{1}{\sqrt{n}}$ 单调不增且趋于零，由定理 2.1 级数收敛，且 $|S-S_{100}|\le u_{101}=\frac{1}{\sqrt{101}}\approx0.0995$。
    
    另一方面 $\sum|u_n|=\sum\frac{1}{n^{1/2}}$ 是 $p=\frac12$ 的 $p$ 级数，由定理 1.3 发散；故原级数条件收敛，其收敛完全依赖符号交替带来的抵消。

!!! example "例 6.2（Fourier 级数配合 Parseval 等式求和）"
    设 $f(x)=x^{2}$（$-\pi\le x\le\pi$），求其 Fourier 级数，并由此求 $\sum_{n=1}^{\infty}\frac{1}{n^{4}}$。

??? note "解答"
    $f$ 是偶函数，故 $b_n=0$。分部积分两次得
    
    $$a_{0}=\frac{1}{\pi}\int_{-\pi}^{\pi}x^{2}\,\mathrm{d}x=\frac{2\pi^{2}}{3},\qquad a_{n}=\frac{2}{\pi}\int_{0}^{\pi}x^{2}\cos nx\,\mathrm{d}x=\frac{4(-1)^{n}}{n^{2}},$$
    
    故 $f$ 的 Fourier 级数为 $\frac{\pi^{2}}{3}+4\sum_{n\ge1}\frac{(-1)^{n}}{n^{2}}\cos nx$。由定理 5.1 的 Parseval 等式，
    
    $$\frac{1}{\pi}\int_{-\pi}^{\pi}x^{4}\,\mathrm{d}x=\frac{2\pi^{4}}{5}=\frac{a_{0}^{2}}{2}+16\sum_{n=1}^{\infty}\frac{1}{n^{4}}=\frac{2\pi^{4}}{9}+16\sum_{n=1}^{\infty}\frac{1}{n^{4}},$$
    
    移项得 $16\sum_{n\ge1}\frac{1}{n^{4}}=\frac{2\pi^{4}}{5}-\frac{2\pi^{4}}{9}=\frac{8\pi^{4}}{45}$，即 $\sum_{n\ge1}\frac{1}{n^{4}}=\frac{\pi^{4}}{90}$。

## 习题

1. 求幂级数 $\sum_{n=1}^{\infty}\frac{(x-1)^{n}}{n\,3^{n}}$ 的收敛半径与收敛域。
2. 把 $e^{-x^{2}}$ 展开为幂级数，据此求 $\int_{0}^{1}e^{-x^{2}}\,\mathrm{d}x$ 的近似值（取前三项），并给出误差上界。

??? note "习题答案"
    **1.** $c_{n}=\frac{1}{n3^{n}}$，$\left|\frac{c_{n+1}}{c_{n}}\right|=\frac{1}{3}\cdot\frac{n}{n+1}\to\frac{1}{3}$，故 $R=3$，收敛区间为 $(-2,4)$。端点 $x=-2$ 给级数 $\sum\frac{(-1)^{n}}{n}$，由定理 2.1 条件收敛；端点 $x=4$ 给 $\sum\frac{1}{n}$，由定理 1.3 发散。收敛域为 $[-2,4)$。
    
    **2.** 由 $e^{t}=\sum_{n\ge0}\frac{t^{n}}{n!}$ 对一切 $t$ 成立，取 $t=-x^{2}$ 得 $e^{-x^{2}}=\sum_{n\ge0}\frac{(-1)^{n}x^{2n}}{n!}$。在收敛区间内逐项积分得
    
    $$\int_{0}^{1}e^{-x^{2}}\,\mathrm{d}x=\sum_{n=0}^{\infty}\frac{(-1)^{n}}{(2n+1)\,n!}=1-\frac{1}{3}+\frac{1}{10}-\frac{1}{42}+\cdots,$$
    
    前三项的和为 $1-\frac{1}{3}+\frac{1}{10}=\frac{23}{30}\approx0.767$；余项是交错级数，由定理 2.1 的误差估计，余项绝对值不超过 $\frac{1}{7\cdot3!}=\frac{1}{42}\approx0.024$。

## 相关页面

- [一元函数积分学](single-variable-integral.md)：本页前置，反常积分与分部积分用于积分判别法与 Fourier 系数计算；[数项级数理论](../analysis/series-of-numbers.md)、[函数列与函数项级数](../analysis/function-series.md)、[幂级数与 Taylor 级数](../analysis/power-series-functions.md)：本页数项级数与幂级数结论的严格证明、重排定理与逐项运算条件。
- [解析函数的级数表示](../math-physics/series.md)：幂级数在复平面的推广；[Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)与[分离变量法](../math-physics/separation.md)：用 Fourier 级数解定解问题；[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)：平方可积与变换的观点。
- [微积分](index.md)：本区目录与阅读顺序。
# 无穷级数与傅里叶展开

级数把「求和」变成「求极限」：既让数值计算可以按精度截断，也让函数可以拆成一族简单函数的无穷和。本页先建立数项级数的收敛判别法，再区分绝对收敛与条件收敛，然后讨论幂级数的收敛半径与 Taylor 展开，最后给出 Fourier 级数的收敛定理与 Parseval 等式。

!!! tip "前置与后续"
    前置：[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)中的数列极限与 Cauchy 准则，[一元函数积分学](single-variable-integral.md) 中的定积分性质与分部积分，[Taylor 展开与极值](single-variable-differential-taylor.md) 的 Taylor 公式。后续：复数域的同一套展开见[解析函数的级数表示](../math-physics/series.md)；把 Fourier 级数用于解方程见[Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)，$L^{2}$ 观点见[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)。

## 1. 正项级数的收敛判别法

对非负项级数，部分和单调不减，于是「收敛」与「部分和有上界」是同一件事。这个观察把敛散问题换成估值问题：只要能找到一个可求和的对照级数，就能判定敛散，而不必真的把和算出来。

!!! abstract "定义 1.1（部分和与收敛）"
    设 $\{u_{n}\}$ 为数列，$S_{N}=\sum_{n=1}^{N}u_{n}$ 称为**部分和**（partial sum）。若 $\{S_{N}\}$ 收敛于有限数 $S$，则称 $\sum_{n=1}^{\infty}u_{n}$ **收敛**（convergent）于 $S$，否则称**发散**（divergent）。收敛的充要条件是 **Cauchy 准则**：对任意 $\varepsilon>0$ 存在 $N$，当 $N\le m<n$ 时

    $$\left|\sum_{k=m+1}^{n}u_{k}\right|<\varepsilon.$$

    收敛级数必有 $\lim_{n\to\infty}u_{n}=0$，但其逆不成立：调和级数 $\sum\frac{1}{n}$ 的通项趋于零而级数发散（定理 1.3）。

!!! abstract "定理 1.1（比较判别法）"
    设 $0\le u_{n}\le v_{n}$ 对一切 $n\ge N_{0}$ 成立。若 $\sum v_{n}$ 收敛，则 $\sum u_{n}$ 收敛；若 $\sum u_{n}$ 发散，则 $\sum v_{n}$ 发散。

??? note "证明"
    **要证**：在 $0\le u_{n}\le v_{n}$ 下，大项级数收敛蕴含小项级数收敛，小项级数发散蕴含大项级数发散。

    **已知**：定义 1.1；非负项级数的部分和单调不减，故它收敛当且仅当部分和有上界；删去有限项不改变敛散性。

    **第一步（削去开头）**：删去前 $N_{0}-1$ 项，不妨设 $0\le u_{n}\le v_{n}$ 对一切 $n\ge1$ 成立。记 $U_{N}=\sum_{k=1}^{N}u_{k}$、$V_{N}=\sum_{k=1}^{N}v_{k}$，则 $U_{N}\le V_{N}$，两者都单调不减。

    **第二步（上界传递）**：若 $\sum v_{n}$ 收敛，则 $V_{N}\to V<+\infty$，于是 $U_{N}\le V_{N}\le V$ 有上界，$\{U_{N}\}$ 收敛。

    **第三步（取逆否）**：若 $\sum u_{n}$ 发散，则 $U_{N}$ 无上界；由 $V_{N}\ge U_{N}$ 知 $V_{N}$ 也无上界，故 $\sum v_{n}$ 发散。

    **结论**：较大项的级数收敛可推出较小项的级数收敛，较小项的级数发散可推出较大项的级数发散。$\square$

!!! abstract "定理 1.2（比值判别法与根值判别法）"
    设 $u_{n}>0$（$n\ge N_{0}$）。若 $\lim_{n\to\infty}\frac{u_{n+1}}{u_{n}}=q$，则 $q<1$ 时 $\sum u_{n}$ 收敛、$q>1$ 时发散；若 $\limsup_{n\to\infty}\sqrt[n]{u_{n}}=q$，结论相同。$q=1$ 时两者都失效：$\sum\frac{1}{n}$ 与 $\sum\frac{1}{n^{2}}$ 的比值极限和根值上极限都是 $1$，前者发散、后者收敛。

    两种判别法都只是比较判别法的特例：$q<1$ 时通项被几何级数压住，$q>1$ 时通项不趋于零。

!!! abstract "定理 1.3（积分判别法与 $p$ 级数）"
    设 $f$ 在 $[1,+\infty)$ 上非负、连续、单调不增，$u_{n}=f(n)$，则 $\sum_{n=1}^{\infty}u_{n}$ 与 $\int_{1}^{+\infty}f(x)\,\mathrm{d}x$ 同敛散。取 $f(x)=x^{-p}$ 得 $p$ 级数 $\sum_{n=1}^{\infty}\frac{1}{n^{p}}$：$p>1$ 时收敛，$p\le1$ 时发散。

??? note "证明"
    **要证**：非负单调不增的 $f$ 使级数与反常积分同敛散，且 $p$ 级数的临界指数是 $p=1$。

    **已知**：$f$ 单调不增，故在 $[k,k+1]$ 上有 $f(k+1)\le f(x)\le f(k)$；积分保序；由定义 1.1，非负项级数收敛等价于部分和有上界。

    **第一步（阶梯夹逼）**：在 $[k,k+1]$ 上积分，得

    $$f(k+1)\le\int_{k}^{k+1}f(x)\,\mathrm{d}x\le f(k).$$

    **第二步（对 $k$ 求和）**：把 $k=1,\dots,N-1$ 的这些不等式相加，得

    $$\sum_{k=2}^{N}f(k)\le\int_{1}^{N}f(x)\,\mathrm{d}x\le\sum_{k=1}^{N-1}f(k).$$

    **第三步（同敛散）**：积分收敛时，左半式给 $\sum_{k\le N}f(k)$ 上界，级数收敛；级数收敛时，右半式给 $\int_{1}^{N}f$ 上界，积分收敛。取逆否：积分发散则部分和无上界，级数发散；级数发散则 $\int_{1}^{N}f$ 无上界。

    **第四步（$p$ 级数）**：$p\ne1$ 时 $\int_{1}^{R}x^{-p}\,\mathrm{d}x=\frac{R^{1-p}-1}{1-p}$，仅当 $p>1$ 时有界并收敛于 $\frac{1}{p-1}$；$p=1$ 时为 $\ln R\to+\infty$。

    **结论**：级数与积分同敛散，$p$ 级数当且仅当 $p>1$ 时收敛。$\square$

## 2. 绝对收敛、交错级数与 Dirichlet 判别法

通项变号后部分和不再单调，比较判别法失效。最常见的变号来源是 $(-1)^{n}$，此时可以借正负抵消得到收敛；而这种抵消的强弱，正好把收敛分成绝对收敛与条件收敛两类。

!!! abstract "定义 2.1（绝对收敛与条件收敛）"
    若 $\sum|u_{n}|$ 收敛，称 $\sum u_{n}$ **绝对收敛**（absolutely convergent）；若 $\sum u_{n}$ 收敛而 $\sum|u_{n}|$ 发散，称**条件收敛**（conditionally convergent）。由 Cauchy 准则与三角不等式 $\left|\sum_{k=m+1}^{n}u_{k}\right|\le\sum_{k=m+1}^{n}|u_{k}|$，绝对收敛必收敛。

条件收敛的级数不能随意重排：把正项与负项分别抽出，再按需要交错排列，可以把它的和重排成任意指定的数。绝对收敛则没有这个限制，任意重排都不改变和。

!!! abstract "定理 2.1（Leibniz 判别法）"
    设 $\{u_{n}\}$ 单调不增、$u_{n}>0$ 且 $u_{n}\to0$，则交错级数 $\sum_{n=1}^{\infty}(-1)^{n+1}u_{n}$ 收敛，且部分和满足 $|S-S_{N}|\le u_{N+1}$。

??? note "证明"
    **要证**：交错级数的奇、偶两个子列收敛到同一极限，且截断误差不超过第一个被丢弃的项。

    **已知**：$u_{n}$ 单调不增且趋于零；奇数项带加号、偶数项带减号；定义 1.1。

    **第一步（奇偶子列单调）**：由 $S_{2k}-S_{2k-2}=u_{2k-1}-u_{2k}\ge0$ 与 $S_{2k+1}-S_{2k-1}=u_{2k+1}-u_{2k}\le0$，偶子列递增、奇子列递减，且 $S_{2}\le S_{2k}\le S_{2k+1}\le S_{1}$。

    **第二步（同极限）**：单调有界使两子列都收敛，设极限为 $S'$ 与 $S''$；又 $S_{2k+1}-S_{2k}=u_{2k+1}\to0$，故 $S'=S''=S$。

    **第三步（余项估计）**：由单调性 $S_{2k}\le S\le S_{2k+1}$，$S$ 必落在 $S_{N}$ 与 $S_{N+1}$ 之间，距离不超过 $|S_{N+1}-S_{N}|=u_{N+1}$。

    **结论**：$\sum(-1)^{n+1}u_{n}$ 收敛，且 $|S-S_{N}|\le u_{N+1}$。$\square$

!!! abstract "定理 2.2（Dirichlet 判别法）"
    设部分和 $\sigma_{n}=\sum_{k=1}^{n}a_{k}$ 有界，$|\sigma_{n}|\le M$，且 $\{b_{n}\}$ 单调趋于 $0$，则 $\sum_{n=1}^{\infty}a_{n}b_{n}$ 收敛。

??? note "证明"
    **要证**：$\sum a_{n}b_{n}$ 满足 Cauchy 准则，即 $m,n$ 都很大时 $\sum_{k=m+1}^{n}a_{k}b_{k}$ 可以任意小。

    **已知**：$|\sigma_{n}|\le M$；不妨设 $b_{n}$ 单调递减趋于 $0$（单调递增时把 $b_{n}$ 换成 $-b_{n}$）；定义 1.1 的 Cauchy 准则。

    **第一步（分部求和）**：由 $a_{k}=\sigma_{k}-\sigma_{k-1}$ 得

    $$\sum_{k=m+1}^{n}a_{k}b_{k}=\sigma_{n}b_{n}-\sigma_{m}b_{m+1}+\sum_{k=m+1}^{n-1}\sigma_{k}\left(b_{k}-b_{k+1}\right).$$

    **第二步（估值）**：取绝对值，并利用 $b_{k}-b_{k+1}\ge0$ 去掉后一项的绝对值，得

    $$\left|\sum_{k=m+1}^{n}a_{k}b_{k}\right|\le M\left(b_{n}+b_{m+1}+\sum_{k=m+1}^{n-1}(b_{k}-b_{k+1})\right)=2Mb_{m+1}.$$

    **第三步（取极限）**：$b_{m+1}\to0$，故任给 $\varepsilon>0$ 可取 $N$ 使 $m\ge N$ 时 $2Mb_{m+1}<\varepsilon$，Cauchy 准则成立。

    **结论**：$\sum a_{n}b_{n}$ 收敛；取 $a_{n}=(-1)^{n+1}$（此时 $\sigma_{n}\in\{0,1\}$）即得定理 2.1。$\square$

## 3. 幂级数与收敛半径

把通项换成 $c_{n}(x-a)^{n}$，级数的敛散就依赖参数 $x$：通常在一个开区间内绝对收敛，在外面发散，只有端点要看具体情形。这种「一片收敛、外面发散」的结构由 Abel 定理保证。

!!! abstract "定义 3.1（幂级数与收敛半径）"
    称 $\sum_{n=0}^{\infty}c_{n}(x-a)^{n}$ 为**幂级数**（power series）。若存在 $R\in[0,+\infty]$，使 $|x-a|<R$ 时级数绝对收敛、$|x-a|>R$ 时级数发散，则称 $R$ 为**收敛半径**（radius of convergence），$|x-a|<R$ 为收敛区间。

!!! abstract "定理 3.1（Abel 定理与收敛半径公式）"
    设幂级数在 $x_{1}\ne a$ 处收敛，则对一切 $|x-a|<|x_{1}-a|$ 它绝对收敛，且收敛半径满足

    $$R=\frac{1}{\limsup_{n\to\infty}\sqrt[n]{|c_{n}|}}.$$

    若 $\lim_{n\to\infty}\left|\frac{c_{n+1}}{c_{n}}\right|$ 存在且非零，则 $R$ 等于它的倒数。

??? note "证明"
    **要证**：$x_{1}$ 处收敛推出一切更小的 $|x-a|$ 处绝对收敛，并按根值判别法得到 $R$ 的公式。

    **已知**：收敛级数的通项趋于零，故有界；定理 1.2 的根值判别法；定理 1.1 的比较判别法。

    **第一步（通项有界）**：$c_{n}(x_{1}-a)^{n}\to0$，故存在 $M$ 使 $|c_{n}(x_{1}-a)^{n}|\le M$ 对一切 $n$ 成立。

    **第二步（几何压制）**：取 $\rho=\frac{|x-a|}{|x_{1}-a|}<1$，则

    $$|c_{n}(x-a)^{n}|=|c_{n}(x_{1}-a)^{n}|\cdot\rho^{n}\le M\rho^{n},$$

    右端是收敛几何级数的通项，由定理 1.1 得 $\sum c_{n}(x-a)^{n}$ 绝对收敛。

    **第三步（半径公式）**：对 $\sum|c_{n}(x-a)^{n}|$ 用根值判别法，通项的根值上极限为 $|x-a|\limsup_{n\to\infty}\sqrt[n]{|c_{n}|}$：它小于 $1$ 时收敛、大于 $1$ 时通项不趋于零而发散，故分界点正是上式给出的 $R$。

    **结论**：幂级数在 $|x-a|<R$ 内绝对收敛，在 $|x-a|>R$ 外发散。$\square$

!!! abstract "定理 3.2（逐项求导与逐项积分）"
    幂级数在收敛区间内可以逐项求导、逐项积分，所得幂级数的收敛半径仍为 $R$；但两个端点处的敛散性可能改变。

求导使系数乘上 $n$、积分使系数除以 $n$，两种操作都不改变根值上极限，因为 $\sqrt[n]{n}\to1$，所以求导与积分都不动半径。端点则完全不同：$\sum\frac{x^{n}}{n}$ 的半径是 $1$，它在 $x=-1$ 收敛而在 $x=1$ 发散。

## 4. Taylor 级数与初等函数展开

幂级数还可以反过来读：给定函数 $f$，问它能否写成 $\sum\frac{f^{(n)}(a)}{n!}(x-a)^{n}$。答案取决于余项的衰减速度；对常见初等函数，余项在收敛区间内总能被压到零。

!!! abstract "定理 4.1（Taylor 公式与 Taylor 级数）"
    设 $f$ 在含 $a$ 的开区间上 $n+1$ 阶可导，则

    $$f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^{k}+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1},$$

    其中 $\xi$ 介于 $a$ 与 $x$ 之间。若在区间上有 $|f^{(n+1)}|\le M_{n+1}$，且 $M_{n+1}\frac{|x-a|^{n+1}}{(n+1)!}\to0$，则 $f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^{n}$，右端称为 $f$ 的 **Taylor 级数**（Taylor series）。

Taylor 多项式与余项的证明见[Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1；本页关心的是余项何时压到零，从而得到整条 Taylor 级数。

!!! abstract "定理 4.2（初等函数的 Maclaurin 展开）"
    下列展开在指明的区间内成立：

    $$\mathrm{e}^{x}=\sum_{n=0}^{\infty}\frac{x^{n}}{n!},\qquad \sin x=\sum_{n=0}^{\infty}\frac{(-1)^{n}x^{2n+1}}{(2n+1)!},\qquad \cos x=\sum_{n=0}^{\infty}\frac{(-1)^{n}x^{2n}}{(2n)!}$$

    以上三式对一切实数 $x$ 成立；而

    $$\frac{1}{1-x}=\sum_{n=0}^{\infty}x^{n}\quad(|x|<1),\qquad \ln(1+x)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}x^{n}}{n}\quad(-1<x\le1)$$

    $$(1+x)^{\alpha}=1+\sum_{n=1}^{\infty}\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}x^{n}\quad(|x|<1).$$

## 5. Fourier 级数与 Parseval 等式

Taylor 展开用多项式逼近函数，适合光滑的函数；若函数本身是周期的，用三角函数这一族正交函数去逼近更自然：每一对 $\cos nx$、$\sin nx$ 对应一个频率，系数就是该频率上的振幅，而频率越高振荡越快。

!!! abstract "定义 5.1（Fourier 级数与 Fourier 系数）"
    设 $f$ 在 $[-\pi,\pi]$ 上可积，称

    $$\frac{a_{0}}{2}+\sum_{n=1}^{\infty}\left(a_{n}\cos nx+b_{n}\sin nx\right)$$

    为 $f$ 的 **Fourier 级数**（Fourier series），其中

    $$a_{n}=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos nx\,\mathrm{d}x,\qquad b_{n}=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin nx\,\mathrm{d}x.$$

    系数由三角函数的正交性确定，但与 Taylor 情形不同，级数是否收敛到 $f$ 需要另加条件（定理 5.1）。

!!! abstract "定理 5.1（Fourier 级数的收敛定理）"
    设 $f$ 以 $2\pi$ 为周期且在 $[-\pi,\pi]$ 上分段光滑，则其 Fourier 级数对每个 $x$ 收敛，且和等于左右极限的平均值：

    $$\frac{a_{0}}{2}+\sum_{n=1}^{\infty}\left(a_{n}\cos nx+b_{n}\sin nx\right)=\frac{f(x+)+f(x-)}{2}.$$

    若 $f$ 连续且 $f'$ 分段光滑，则级数一致收敛且绝对收敛；在跳跃点附近部分和出现过冲，峰值不随项数增加而消失（Gibbs 现象）。

!!! abstract "定理 5.2（Bessel 不等式与 Parseval 等式）"
    设 $f$ 在 $[-\pi,\pi]$ 上可积，$a_{n},b_{n}$ 为其 Fourier 系数，则

    $$\frac{a_{0}^{2}}{2}+\sum_{n=1}^{\infty}\left(a_{n}^{2}+b_{n}^{2}\right)\le\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)^{2}\,\mathrm{d}x,$$

    即 **Bessel 不等式**（Bessel inequality）；若 $f$ 分段光滑，则等号成立，称为 **Parseval 等式**（Parseval identity）。

??? note "推导"
    **目标**：由三角函数系的正交性证明 Bessel 不等式，并说明分段光滑时等号成立。

    **已知**：定义 5.1 的系数公式；定理 5.1 的收敛性；在 $[-\pi,\pi]$ 上 $\int\cos^{2}nx\,\mathrm{d}x=\pi$、$\int\sin^{2}nx\,\mathrm{d}x=\pi$、$\int1\,\mathrm{d}x=2\pi$，且不同频率的函数内积为零。

    **第一步（部分和的范数）**：记 $N$ 阶部分和为 $S_{N}$，正交性给出

    $$\int_{-\pi}^{\pi}S_{N}^{2}\,\mathrm{d}x=\pi\left(\frac{a_{0}^{2}}{2}+\sum_{n=1}^{N}\left(a_{n}^{2}+b_{n}^{2}\right)\right).$$

    **第二步（消去交叉项）**：把 $\int(f-S_{N})^{2}$ 展开，混合项按正交性为零且 $\int fS_{N}=\int S_{N}^{2}$，故

    $$\int_{-\pi}^{\pi}\left(f-S_{N}\right)^{2}\mathrm{d}x=\int_{-\pi}^{\pi}f^{2}\,\mathrm{d}x-\pi\left(\frac{a_{0}^{2}}{2}+\sum_{n=1}^{N}\left(a_{n}^{2}+b_{n}^{2}\right)\right).$$

    **第三步（非负性）**：左端非负，故系数平方和不超过 $\frac{1}{\pi}\int f^{2}$；它对 $N$ 单调不减，令 $N\to\infty$ 即得 Bessel 不等式。

    **第四步（等号情形）**：$f$ 分段光滑时 Fourier 级数均方收敛，$\int(f-S_{N})^{2}\to0$，上式即给出等号。

    **结论**：$\frac{a_{0}^{2}}{2}+\sum_{n\ge1}\left(a_{n}^{2}+b_{n}^{2}\right)=\frac{1}{\pi}\int_{-\pi}^{\pi}f^{2}\,\mathrm{d}x$。$\square$

## 例题

!!! example "例 6.1（用比值判别法判断 $n!/n^{n}$）"
    判断级数 $\sum_{n=1}^{\infty}\frac{n!}{n^{n}}$ 的敛散性。

??? note "解答"
    记 $u_{n}=\frac{n!}{n^{n}}>0$，则

    $$\frac{u_{n+1}}{u_{n}}=\frac{(n+1)!}{(n+1)^{n+1}}\cdot\frac{n^{n}}{n!}=\left(1+\frac{1}{n}\right)^{-n}\to\frac{1}{\mathrm{e}}.$$

    极限约为 $0.368<1$，由定理 1.2 得级数收敛。作为对照：$p$ 级数的比值极限恒为 $1$，比值判别法对它无效，只能改用定理 1.3。

!!! example "例 6.2（条件收敛与截断误差）"
    讨论 $\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{\sqrt{n}}$ 的收敛类型，并估计用前 $100$ 项近似和的误差。

??? note "解答"
    $u_{n}=\frac{1}{\sqrt{n}}$ 单调不增且趋于零，由定理 2.1 级数收敛，且 $|S-S_{100}|\le u_{101}=\frac{1}{\sqrt{101}}\approx0.0995$。

    另一方面 $\sum|u_{n}|=\sum\frac{1}{n^{1/2}}$ 是 $p=\frac{1}{2}$ 的 $p$ 级数，由定理 1.3 发散。故原级数条件收敛：它的收敛完全依赖符号交替带来的抵消。

!!! example "例 6.3（Fourier 级数配合 Parseval 等式求和）"
    设 $f(x)=x^{2}$（$-\pi\le x\le\pi$），求其 Fourier 级数，并由此求 $\sum_{n=1}^{\infty}\frac{1}{n^{4}}$。

??? note "解答"
    $f$ 是偶函数，故 $b_{n}=0$。分部积分两次得

    $$a_{0}=\frac{1}{\pi}\int_{-\pi}^{\pi}x^{2}\,\mathrm{d}x=\frac{2\pi^{2}}{3},\qquad a_{n}=\frac{2}{\pi}\int_{0}^{\pi}x^{2}\cos nx\,\mathrm{d}x=\frac{4(-1)^{n}}{n^{2}},$$

    故 $f$ 的 Fourier 级数为 $\frac{\pi^{2}}{3}+4\sum_{n\ge1}\frac{(-1)^{n}}{n^{2}}\cos nx$。由定理 5.2，

    $$\frac{1}{\pi}\int_{-\pi}^{\pi}x^{4}\,\mathrm{d}x=\frac{2\pi^{4}}{5}=\frac{a_{0}^{2}}{2}+16\sum_{n=1}^{\infty}\frac{1}{n^{4}}=\frac{2\pi^{4}}{9}+16\sum_{n=1}^{\infty}\frac{1}{n^{4}},$$

    移项得 $16\sum_{n\ge1}\frac{1}{n^{4}}=\frac{2\pi^{4}}{5}-\frac{2\pi^{4}}{9}=\frac{8\pi^{4}}{45}$，即 $\sum_{n\ge1}\frac{1}{n^{4}}=\frac{\pi^{4}}{90}$。

## 习题

1. 判断 $\sum_{n=1}^{\infty}\frac{2^{n}n!}{n^{n}}$ 的敛散性。
2. 求幂级数 $\sum_{n=1}^{\infty}\frac{(x-1)^{n}}{n\,3^{n}}$ 的收敛半径与收敛域。
3. 把 $\mathrm{e}^{-x^{2}}$ 展开为幂级数，据此求 $\int_{0}^{1}\mathrm{e}^{-x^{2}}\,\mathrm{d}x$ 的近似值（取前三项），并给出误差上界。

??? note "习题答案"
    **1.** 记 $u_{n}=\frac{2^{n}n!}{n^{n}}$，则 $\frac{u_{n+1}}{u_{n}}=2\left(1+\frac{1}{n}\right)^{-n}\to\frac{2}{\mathrm{e}}\approx0.736<1$，由定理 1.2 级数收敛。

    **2.** $c_{n}=\frac{1}{n3^{n}}$，$\left|\frac{c_{n+1}}{c_{n}}\right|=\frac{1}{3}\cdot\frac{n}{n+1}\to\frac{1}{3}$，故 $R=3$，收敛区间为 $(-2,4)$。端点 $x=-2$ 给级数 $\sum\frac{(-1)^{n}}{n}$，条件收敛（定理 2.1）；端点 $x=4$ 给 $\sum\frac{1}{n}$，由定理 1.3 发散。收敛域为 $[-2,4)$。

    **3.** $\mathrm{e}^{t}=\sum_{n\ge0}\frac{t^{n}}{n!}$ 对一切 $t$ 成立，取 $t=-x^{2}$ 得 $\mathrm{e}^{-x^{2}}=\sum_{n\ge0}\frac{(-1)^{n}x^{2n}}{n!}$。逐项积分（定理 3.2）得

    $$\int_{0}^{1}\mathrm{e}^{-x^{2}}\,\mathrm{d}x=\sum_{n=0}^{\infty}\frac{(-1)^{n}}{(2n+1)\,n!}=1-\frac{1}{3}+\frac{1}{10}-\frac{1}{42}+\cdots,$$

    前三项的和为 $1-\frac{1}{3}+\frac{1}{10}=\frac{23}{30}\approx0.767$；余项是交错级数，由定理 2.1 的误差估计 $|R|\le\frac{1}{7\cdot3!}=\frac{1}{42}\approx0.024$。

## 相关页面

- 先修：[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)
- 后续：[解析函数的级数表示](../math-physics/series.md)、[Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)
- 相关：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)、[分离变量法](../math-physics/separation.md)
- 目录：[微积分](index.md)
- 级数理论的严格展开见 [数项级数理论](../analysis/series-of-numbers.md)、[函数列与函数项级数](../analysis/function-series.md)、[幂级数与 Taylor 级数](../analysis/power-series-functions.md)、[Fourier 分析](../analysis/fourier-analysis.md)。

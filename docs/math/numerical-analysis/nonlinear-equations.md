# 非线性方程求根

科学计算中绝大多数方程 $f(x)=0$ 没有解析解，只能用迭代逼近。本页按“最稳健 $\to$ 最快 $\to$ 最一般”的顺序介绍二分法、不动点迭代、Newton 法与割线法，给出收敛条件与收敛阶的判定，最后推广到多项式求根与非线性方程组。

!!! tip "前置与后续"
    前置：微积分（中值定理、Taylor 展开）与 [误差分析与计算机算术](error-arithmetic.md)（舍入、有效数字、稳定性）。后续：[插值法](interpolation.md)（割线法即线性插值求根）、[线性方程组直接解法](linear-systems-direct.md)（Newton 法每步解一个线性方程组）、[常微分方程数值解](ode.md)（隐式方法的每步都是求根问题）。
    
## 1. 二分法

问题的出发点是一个括号：若 $f$ 连续且 $f(a)f(b)<0$，由介值定理，$(a,b)$ 内必有零点。二分法把括号反复折半，是最朴素但最可靠的求根算法。

!!! abstract "定理 1.1（二分法的误差估计）"
    设 $f\in C[a,b]$ 且 $f(a)f(b)<0$，$x^*$ 为 $(a,b)$ 内一个零点。记二分法第 $n$ 步的区间为 $[a_n,b_n]$，中点为 $x_n$，则
    
    $$b_n-a_n=\frac{b-a}{2^{n}},\qquad|x_n-x^*|\le\frac{b-a}{2^{n+1}}.$$
    
    因此要使 $|x_n-x^*|\le\varepsilon$，只需 $n\ge\log_2\frac{b-a}{\varepsilon}-1$。
    
??? note "证明"
    **要证**：$b_n-a_n=\dfrac{b-a}{2^{n}}$，$x^*\in[a_n,b_n]$ 且 $|x_n-x^*|\le\dfrac{b-a}{2^{n+1}}$，并由此解出达到精度所需的步数 $n$。
    
    对 $n$ 归纳证明 $x^*\in[a_n,b_n]$ 且 $b_n-a_n=(b-a)/2^n$。$n=0$ 时区间为 $[a,b]$，结论成立。
    
    设第 $n$ 步成立，取中点 $x_n$。若 $f(a_n)f(x_n)<0$，取 $[a_{n+1},b_{n+1}]=[a_n,x_n]$；若 $f(a_n)f(x_n)=0$ 则已得零点；否则取 $[x_n,b_n]$。无论哪种情形，异号端点都在新区间内，故由介值定理 $x^*\in[a_{n+1},b_{n+1}]$，且区间长度减半。
    
    于是 $|x_n-x^*|\le\frac12(b_n-a_n)=\frac{b-a}{2^{n+1}}$。由 $\frac{b-a}{2^{n+1}}\le\varepsilon$ 解出 $n\ge\log_2\frac{b-a}{\varepsilon}-1$。$\square$
    
二分法的代价是速度：每一步只把误差减半，收敛阶为 $1$（误差比 $1/2$），且需要 $f(a)f(b)<0$ 的初始括号。它对偶重根失效（$f$ 在根两侧同号），对高精度要求则步数很大——要提高一个十进制位需约 $3.3$ 步。但它只要求连续性，永不发散，因此常被用作其他方法的“保底措施”。

!!! example "例 1.1（二分法的步数）"
    用二分法求 $f(x)=x^{3}-x-1$ 在 $[1,2]$ 内的零点，要求 $|x_n-x^*|\le10^{-6}$，需要多少步？
    
??? note "解答"
    $f(1)=-1<0$，$f(2)=5>0$，满足括号条件。由定理 1.1 需
    
    $$\frac{2-1}{2^{n+1}}\le10^{-6}\ \Longrightarrow\ 2^{n+1}\ge10^{6}\ \Longrightarrow\ n+1\ge19.93,$$
    
    故 $n\ge18.93$，取 $n=19$ 步即可保证 $10^{-6}$ 的精度。作为对比，Newton 法（见例 3.1）通常 5 步内就达到同样精度。$\square$
    
## 2. 不动点迭代与收敛阶

把方程改写为等价形式 $x=g(x)$，从初值 $x_0$ 出发反复计算 $x_{k+1}=g(x_k)$，称为**不动点迭代**（fixed-point iteration）。这种改写有无穷多种（例如 $g(x)=x-\alpha f(x)$，$\alpha\neq0$），不同的 $g$ 给出完全不同的收敛速度甚至不收敛。

!!! abstract "定理 2.1（压缩映射原理）"
    设 $g:[a,b]\to[a,b]$ 连续可微，且存在 $L<1$ 使
    
    $$|g'(x)|\le L,\qquad x\in[a,b].$$
    
    则 $g$ 在 $[a,b]$ 内有唯一不动点 $x^*$，且对任意 $x_0\in[a,b]$，迭代 $x_{k+1}=g(x_k)$ 收敛到 $x^*$，并有先验估计
    
    $$|x_k-x^*|\le\frac{L^{k}}{1-L}|x_1-x_0|.$$
    
??? note "证明"
    **要证**：$g$ 在 $[a,b]$ 上有唯一不动点 $x^*$，且对任意 $x_0\in[a,b]$ 迭代收敛，并满足 $|x_k-x^*|\le\dfrac{L^{k}}{1-L}|x_1-x_0|$。
    
    **存在性**：令 $h(x)=g(x)-x$。由 $g([a,b])\subset[a,b]$ 得 $h(a)=g(a)-a\ge0$、$h(b)=g(b)-b\le0$，由介值定理存在 $x^*$ 使 $h(x^*)=0$。
    
    **唯一性**：若 $x^*,y^*$ 都是不动点，则 $|x^*-y^*|=|g(x^*)-g(y^*)|\le L|x^*-y^*|$，而 $L<1$，故 $x^*=y^*$。
    
    **收敛性**：由微分中值定理，$|x_{k+1}-x^*|=|g(x_k)-g(x^*)|\le L|x_k-x^*|$，递推得 $|x_k-x^*|\le L^k|x_0-x^*|$。又
    
    $$|x_0-x^*|\le|x_0-x_1|+|x_1-x^*|\le|x_1-x_0|+L|x_0-x^*|,$$
    
    故 $|x_0-x^*|\le\frac{|x_1-x_0|}{1-L}$，代入即得先验估计。$\square$
    
定理 2.1 说明：只要 $g$ 把区间映入自身且导数一致小于 $1$，迭代必收敛，且 $L$ 越小越快。实践中 $L$ 往往接近 $1$（如在根附近 $g'$ 接近 $1$），收敛会很慢，因此需要更精细地刻画速度。

!!! abstract "定义 2.2（收敛阶）"
    设迭代序列 $x_k\to x^*$，$e_k=x_k-x^*$。若存在实数 $p\ge1$ 与常数 $C\neq0$ 使
    
    $$\lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^{p}}=C,$$
    
    则称该迭代 **$p$ 阶收敛**（convergent of order $p$）。$p=1$ 称**线性收敛**（linear），$1<p<2$ 称**超线性收敛**（superlinear），$p=2$ 称**二次收敛**（quadratic）。
    
!!! abstract "定理 2.3（收敛阶的导数判定）"
    设 $g\in C^{p}[a,b]$，$x^*=g(x^*)$，且
    
    $$g'(x^*)=g''(x^*)=\cdots=g^{(p-1)}(x^*)=0,\qquad g^{(p)}(x^*)\neq0.$$
    
    则不动点迭代在 $x^*$ 邻近是 $p$ 阶收敛，且 $\lim_{k\to\infty}\frac{e_{k+1}}{e_k^{p}}=\frac{g^{(p)}(x^*)}{p!}$。
    
??? note "证明"
    **要证**：$\lim_{k\to\infty}\dfrac{e_{k+1}}{e_k^{p}}=\dfrac{g^{(p)}(x^*)}{p!}\neq0$，即不动点迭代在 $x^*$ 邻近是 $p$ 阶收敛。
    
    把 $g$ 在 $x^*$ 处作 $p-1$ 阶 Taylor 展开，余项用 Lagrange 形式：
    
    $$g(x_k)=g(x^*)+\sum_{j=1}^{p-1}\frac{g^{(j)}(x^*)}{j!}e_k^{j}+\frac{g^{(p)}(\xi_k)}{p!}e_k^{p},$$
    
    其中 $\xi_k$ 介于 $x_k$ 与 $x^*$ 之间。由假设前 $p-1$ 阶导数全为零，且 $g(x^*)=x^*$，故
    
    $$e_{k+1}=x_{k+1}-x^*=g(x_k)-g(x^*)=\frac{g^{(p)}(\xi_k)}{p!}e_k^{p}.$$
    
    当 $k\to\infty$ 时 $\xi_k\to x^*$，$g^{(p)}$ 连续，故 $\frac{e_{k+1}}{e_k^p}\to\frac{g^{(p)}(x^*)}{p!}\neq0$，即 $p$ 阶收敛。$\square$
    
推论：$g'(x^*)\neq0$ 时迭代只线性收敛，误差比率约 $|g'(x^*)|$；$g'(x^*)=0$ 且 $g''(x^*)\neq0$ 时至少二次收敛。这正是 Newton 法之所以快的根源。

## 3. Newton 法及其变形

Newton 法用 $f$ 在当前点的切线代替曲线，把切线与 $x$ 轴的交点作为下一个近似：

$$x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.$$

几何上，这是从 $x_k$ 出发沿 $f$ 的线性化求解；代数上，它是不动点迭代 $g(x)=x-\frac{f(x)}{f'(x)}$，而 $g'(x^*)=0$ 恰好把定理 2.3 的阶数推到 $2$。

!!! abstract "定理 3.1（Newton 法的局部二次收敛）"
    设 $f\in C^{2}$，$f(x^*)=0$，$f'(x^*)\neq0$。则存在 $\delta>0$，使对任意 $x_0\in(x^*-\delta,x^*+\delta)$，Newton 迭代有定义并收敛到 $x^*$，且
    
    $$e_{k+1}=-\frac{f''(\xi_k)}{2f'(x_k)}e_k^{2},$$
    
    其中 $\xi_k$ 介于 $x_k$ 与 $x^*$ 之间。特别地，$\lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^2}=\left|\frac{f''(x^*)}{2f'(x^*)}\right|$。
    
??? note "证明"
    **要证**：$e_{k+1}=-\dfrac{f''(\xi_k)}{2f'(x_k)}e_k^{2}$，且取 $x_0$ 足够接近 $x^*$ 时 $2M|e_k|<1$（$M=\left|\frac{f''(x^*)}{2f'(x^*)}\right|$），迭代收敛。
    
    由 Taylor 定理，在 $x_k$ 处展开 $f(x^*)=0$：
    
    $$0=f(x^*)=f(x_k)+f'(x_k)(x^*-x_k)+\frac{f''(\xi_k)}{2}(x^*-x_k)^{2}.$$
    
    两端除以 $f'(x_k)$（$f'$ 在 $x^*$ 附近连续且非零，故 $x_k$ 充分接近时 $f'(x_k)\neq0$）：
    
    $$0=\frac{f(x_k)}{f'(x_k)}+(x^*-x_k)+\frac{f''(\xi_k)}{2f'(x_k)}e_k^{2}.$$
    
    移项并用 $x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}$，得 $x^*-x_{k+1}=-\frac{f''(\xi_k)}{2f'(x_k)}e_k^{2}$，即所述误差公式。
    
    令 $M=\left|\frac{f''(x^*)}{2f'(x^*)}\right|$，当 $x_k$ 足够接近 $x^*$ 时 $\left|\frac{f''(\xi_k)}{2f'(x_k)}\right|\le2M$，于是 $|e_{k+1}|\le2M|e_k|^2$。只要 $|e_0|<\frac{1}{2M}$，就有 $2M|e_{k+1}|\le(2M|e_0|)^2<\cdots\to0$，迭代收敛。$\square$
    
定理 3.1 只保证**局部**收敛：初值太远时切线可能把迭代点抛出定义域，或陷入循环。实践中常把 Newton 法与二分法混合——用二分法保证括号、用 Newton 法加速（教材称为带保护的 Newton 法）。

常见的变形有：

- **简化 Newton 法**：固定导数，$x_{k+1}=x_k-\frac{f(x_k)}{f'(x_0)}$。每步只算一个函数值，但退化为线性收敛，比率 $\left|1-\frac{f'(x^*)}{f'(x_0)}\right|$；
- **重根修正**：若 $x^*$ 是 $m$ 重根（$f=(x-x^*)^m h$，$h(x^*)\neq0$），原 Newton 法降为线性（比率 $\frac{m-1}{m}$），改用 $x_{k+1}=x_k-m\frac{f(x_k)}{f'(x_k)}$ 可恢复二次收敛；
- **阻尼 Newton 法**：$x_{k+1}=x_k-\lambda_k\frac{f(x_k)}{f'(x_k)}$，取 $\lambda_k\in(0,1]$ 使 $|f(x_{k+1})|<|f(x_k)|$，牺牲局部速度换取全局稳健；
- **离散 Newton 法**：用差商 $\frac{f(x_k)-f(x_{k-1})}{x_k-x_{k-1}}$ 代替 $f'(x_k)$，即下节的割线法。

!!! example "例 3.1（Newton 法开平方）"
    用 Newton 法求 $\sqrt{2}$，取 $f(x)=x^{2}-2$，$x_0=1$，列出前四步并观察误差。
    
??? note "解答"
    迭代为 $x_{k+1}=x_k-\frac{x_k^{2}-2}{2x_k}=\frac12\left(x_k+\frac{2}{x_k}\right)$。逐次计算：
    $x_1=1.5,\quad x_2=1.4166666667,\quad x_3=1.4142156863,\quad x_4=1.4142135624.$
    误差依次为 $e_1\approx8.6\times10^{-2}$、$e_2\approx2.45\times10^{-3}$、$e_3\approx2.12\times10^{-6}$、$e_4\approx1.6\times10^{-12}$，每步误差约等于上一步误差的平方乘以 $\frac{f''}{2f'}=\frac{1}{2\sqrt2}$，二次收敛与定理 3.1 一致。$\square$
    
## 4. 割线法与 Müller 法

Newton 法每步需要 $f'(x_k)$。若导数难求，用最近两个点上的差商代替导数，就得到**割线法**（secant method）：

$$x_{k+1}=x_k-\frac{f(x_k)(x_k-x_{k-1})}{f(x_k)-f(x_{k-1})}.$$

几何上，割线法用经过 $(x_{k-1},f(x_{k-1}))$ 与 $(x_k,f(x_k))$ 的割线代替切线，每步只需一个新函数值。

!!! abstract "定理 4.1（割线法的收敛阶）"
    设 $f\in C^{2}$，$f(x^*)=0$，$f'(x^*)\neq0$，初值 $x_0,x_1$ 充分接近 $x^*$。则割线法收敛，且存在 $\xi_k$ 使
    
    $$e_{k+1}=\frac{f''(\xi_k)}{2f'(x_k)}\,e_k e_{k-1},$$
    
    从而收敛阶为 $p=\frac{1+\sqrt5}{2}\approx1.618$（超线性）。
    
??? note "证明"
    **要证**：$e_{k+1}=\dfrac{f''(\xi_k)}{2f'(x_k)}e_ke_{k-1}$，并由此定出收敛阶 $p$ 满足 $p^{2}-p-1=0$。
    
    记 $f_k=f(x_k)$。由割线公式的对称形式
    
    $$e_{k+1}=x_{k+1}-x^*=\frac{e_{k-1}f_k-e_kf_{k-1}}{f_k-f_{k-1}}.$$
    
    在 $x^*$ 处 Taylor 展开：$f_k=f'(x^*)e_k+\frac{f''}{2}e_k^{2}+O(e_k^{3})$，同理 $f_{k-1}=f'e_{k-1}+\frac{f''}{2}e_{k-1}^{2}+O(e_{k-1}^{3})$，其中 $f'=f'(x^*)$、$f''=f''(x^*)$。代入分子：
    
    $$e_{k-1}f_k-e_kf_{k-1}=\frac{f''}{2}\big(e_{k-1}e_k^{2}-e_ke_{k-1}^{2}\big)+O(e^{4})=\frac{f''}{2}e_ke_{k-1}(e_k-e_{k-1})+O(e^{4}),$$
    
    分母 $f_k-f_{k-1}=f'(e_k-e_{k-1})+O(e^{2})$。相除得 $e_{k+1}=\frac{f''}{2f'}e_ke_{k-1}(1+O(e))$，即所述公式。
    
    设 $|e_{k+1}|=A|e_k|^{p}$。代入 $|e_{k+1}|=C|e_k||e_{k-1}|$ 并利用 $|e_k|=A|e_{k-1}|^{p}$，得
    
    $$A^{p-1}|e_{k-1}|^{p(p-1)}=\frac{C}{A}|e_{k-1}|.$$
    
    因该式须对任意小的 $|e_{k-1}|$ 成立，指数与系数必须匹配，给出 $p(p-1)=1$，即 $p^{2}-p-1=0$，取正根 $p=\frac{1+\sqrt5}{2}$。$\square$
    
割线法每步只算一次 $f$，两阶收敛（$1.618$ 阶）使它常比 Newton 法更经济：若一次求导的代价超过一次函数求值，割线法更快。

**Müller 法**把割线的线性插值升级为二次插值：用过最近三个点的抛物线 $p(x)$，取其靠近 $x_k$ 的那个零点作为 $x_{k+1}$。抛物线的两复根都可用，因此 Müller 法能直接求出实系数多项式的**复根**而不必用复数初值。其收敛阶为方程 $p^{3}-p^{2}-p-1=0$ 的实根 $p\approx1.839$，接近二次；代价是每步要解一个二次方程并选取“正确”的根。

## 5. 多项式求根与非线性方程组

多项式求值本身就有专门的稳定算法。设

$$p(x)=a_0x^{n}+a_1x^{n-1}+\cdots+a_n,$$

直接按定义计算需要 $\frac{n(n+1)}{2}$ 次乘法；**Horner 法则**（Horner's rule，即秦九韶算法）把它降到 $n$ 次。

!!! abstract "定理 5.1（Horner 法则与综合除法）"
    令 $b_0=a_0$，$b_k=a_k+x_0b_{k-1}$（$k=1,\dots,n$）。则 $p(x_0)=b_n$，且
    
    $$p(x)=(x-x_0)q(x)+b_n,\qquad q(x)=b_0x^{n-1}+b_1x^{n-2}+\cdots+b_{n-1},$$
    
    从而 $p'(x_0)=q(x_0)$。计算 $p(x_0)$ 与 $p'(x_0)$ 共需 $2n-1$ 次乘法与 $2n-1$ 次加法。
    
??? note "证明"
    **要证**：$p(x_0)=b_n$、$p(x)=(x-x_0)q(x)+b_n$，从而 $p'(x_0)=q(x_0)$。
    
    把 $p(x)$ 按 $x-x_0$ 作综合除法，设 $p(x)=(x-x_0)q(x)+r$，$q(x)=\sum_{k=0}^{n-1}b_kx^{n-1-k}$。比较两端 $x$ 的各次幂系数：
    
    $$a_0=b_0,\qquad a_k=b_k-b_{k-1}x_0\ (1\le k\le n-1),\qquad a_n=r-b_{n-1}x_0 .$$
    
    移项即为 $b_k=a_k+x_0b_{k-1}$ 与 $r=a_n+x_0b_{n-1}=b_n$，故 $p(x_0)=b_n$。
    
    对 $p(x)=(x-x_0)q(x)+b_n$ 两边求导得 $p'(x)=q(x)+(x-x_0)q'(x)$，令 $x=x_0$ 即 $p'(x_0)=q(x_0)$。$\square$
    
**Bairstow 法**用于求实系数多项式的复根。它假设 $p(x)$ 含二次因子 $x^{2}+ux+v$，用综合除法除以该因子得到线性余式 $r(u,v)x+s(u,v)$；令 $r=s=0$，就在 $(u,v)$ 平面上解一个二阶非线性方程组。Bairstow 法对这个方程组用 Newton 迭代（偏导数由综合除法的递推给出），收敛后解出共轭复根，再用综合除法降阶（deflation）继续求其余根。它的价值在于全程只用实数运算。

**非线性方程组**。把 $F(\boldsymbol x)=(f_1,\dots,f_n)^T=\boldsymbol 0$ 在 $\boldsymbol x_k$ 处线性化，得 Newton 迭代

$$\boldsymbol x_{k+1}=\boldsymbol x_k-J(\boldsymbol x_k)^{-1}F(\boldsymbol x_k),$$

其中 $J=(\partial f_i/\partial x_j)$ 是 Jacobi 矩阵。实际计算不显式求逆，而是解线性方程组 $J(\boldsymbol x_k)\Delta\boldsymbol x_k=-F(\boldsymbol x_k)$ 再令 $\boldsymbol x_{k+1}=\boldsymbol x_k+\Delta\boldsymbol x_k$。与一元情形相同，单根处局部二次收敛，每步的主要开销是一次 LU 分解（见 [线性方程组直接解法](linear-systems-direct.md)）。

## 例题

!!! example "例 6.1（同一个根，三种迭代格式）"
    方程 $x^{2}-2=0$ 的根为 $x^*=\sqrt2$。考察三个等价的不动点格式：$g_1(x)=\frac{2}{x}$、$g_2(x)=\frac12\left(x+\frac{2}{x}\right)$、$g_3(x)=x-\frac{x^{2}-2}{4}$，判断各自的收敛性。
    
??? note "解答"
    $g_1'(x)=-\frac{2}{x^{2}}$，$g_1'(\sqrt2)=-1$，$|g_1'|=1$，迭代在两点间振荡，不收敛。
    
    $g_2'(x)=\frac12\left(1-\frac{2}{x^{2}}\right)$，$g_2'(\sqrt2)=0$，且 $g_2''(\sqrt2)=\frac{2}{(\sqrt2)^{3}}=\frac{1}{\sqrt2}\neq0$，由定理 2.3 二次收敛，这正是例 3.1 的 Newton 迭代。
    
    $g_3'(x)=1-\frac{x}{2}$，$g_3'(\sqrt2)=1-\frac{\sqrt2}{2}\approx0.293$，线性收敛，误差每步缩小到约 $0.293$ 倍。
    
    可见同一方程的不同改写决定收敛速度：$g_1$ 不收敛、$g_3$ 线性、$g_2$ 二次。$\square$
    
!!! example "例 6.2（非线性方程组的 Newton 法）"
    用 Newton 法解 $f_1(x,y)=x^{2}+y^{2}-4=0$、$f_2(x,y)=xy-1=0$，初值 $(2,1)$，算两步。
    
??? note "解答"
    Jacobi 矩阵为
    
    $$J=\begin{pmatrix}2x & 2y\\ y & x\end{pmatrix}.$$
    
    在 $(2,1)$ 处 $F=(1,1)^{T}$，$J=\begin{pmatrix}4&2\\1&2\end{pmatrix}$，$\det J=6$。解 $J\Delta=-F$：
    
    $$\Delta=\frac{1}{6}\begin{pmatrix}2&-2\\-1&4\end{pmatrix}\begin{pmatrix}-1\\-1\end{pmatrix}=\left(0,-\tfrac12\right)^{T},$$
    
    故 $\boldsymbol x_1=(2,0.5)$。
    
    在 $(2,0.5)$ 处 $F=(0.25,0)^{T}$，$J=\begin{pmatrix}4&1\\0.5&2\end{pmatrix}$，$\det J=7.5$，
    
    $$\Delta=\frac{1}{7.5}\begin{pmatrix}2&-1\\-0.5&4\end{pmatrix}\begin{pmatrix}-0.25\\0\end{pmatrix}=\left(-\tfrac{1}{15},\tfrac{1}{60}\right)^{T},$$
    
    故 $\boldsymbol x_2\approx(1.9333,0.5167)$。精确解为 $\left(\frac{\sqrt6+\sqrt2}{2},\frac{\sqrt6-\sqrt2}{2}\right)\approx(1.9319,0.5176)$，两步已得 3 位有效数字。$\square$
    
## 习题

1. 用二分法求 $x^{3}-2x-5=0$ 在 $[2,3]$ 内的根，要求误差不超过 $10^{-4}$，给出所需步数。
2. 设 $g(x)=\cos x$。证明 $g$ 在 $[0,1]$ 上有唯一不动点，并说明迭代 $x_{k+1}=\cos x_k$ 的收敛阶。
3. 证明：若 $x^*$ 是 $f$ 的 $m$ 重根（$m\ge2$），则 Newton 法只线性收敛，误差比率为 $\frac{m-1}{m}$；并验证修正格式 $x_{k+1}=x_k-m\frac{f(x_k)}{f'(x_k)}$ 恢复二次收敛。
4. 用 Horner 法则计算 $p(x)=2x^{4}-3x^{3}+x-5$ 在 $x=2$ 处的值与 $p'(2)$。

??? note "习题答案"
    **1.** $f(2)=-1$，$f(3)=16$，有根。由 $\frac{1}{2^{n+1}}\le10^{-4}$ 得 $2^{n+1}\ge10^{4}$，即 $n+1\ge13.29$，取 $n=13$ 步。
    
    **2.** $\cos([0,1])=[0.5403,1]\subset[0,1]$，且 $|g'(x)|=|\sin x|\le\sin1\approx0.8415<1$，由定理 2.1 有唯一不动点。因 $g'(x^*)=-\sin x^*\neq0$（$x^*\approx0.7391$），由定理 2.3 为线性收敛，误差比率约 $0.6736$。
    
    **3.** 设 $f(x)=(x-x^*)^{m}h(x)$，$h(x^*)\neq0$，则 $f'(x)=(x-x^*)^{m-1}\big[mh(x)+(x-x^*)h'(x)\big]$，故 $\frac{f}{f'}=\frac{(x-x^*)h(x)}{mh(x)+(x-x^*)h'(x)}\sim\frac{1}{m}(x-x^*)$。于是
    
    $$e_{k+1}=e_k-\frac{f(x_k)}{f'(x_k)}\approx e_k-\frac{1}{m}e_k=\frac{m-1}{m}e_k,$$
    
    线性收敛，比率 $\frac{m-1}{m}$。改用 $x_{k+1}=x_k-m\frac{f(x_k)}{f'(x_k)}$ 后 $e_{k+1}\approx e_k-(x_k-x^*)=0$，一阶项消失，恢复二次收敛。
    
    **4.** 综合除法系数：$b_0=2$，$b_1=-3+2\cdot2=1$，$b_2=0+2\cdot1=2$，$b_3=1+2\cdot2=5$，$b_4=-5+2\cdot5=5$。故 $p(2)=5$；商为 $2x^{3}+x^{2}+2x+5$，故 $p'(2)=2\cdot8+4+4+5=29$。
    
## 相关页面

- 先修：[误差分析与计算机算术](error-arithmetic.md)、[预备知识](../logic/preliminaries.md)
- 后续：[插值法](interpolation.md)、[函数逼近与最小二乘拟合](approximation.md)
- 线性代数：[线性方程组直接解法](linear-systems-direct.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)
- 应用：[常微分方程数值解](ode.md)

## 教材出处

教材：*数值分析*（Kincaid–Cheney，中文版），第 3 章“非线性方程的解”（对分法、Newton 法与图形解释、误差分析、割线法、不动点迭代与压缩映射、多项式的根、贝尔斯托法、非线性方程组）。扫描版无文本层，只标注章号。
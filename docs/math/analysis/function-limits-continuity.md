# 函数极限与连续函数

函数极限把「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $A$」写成 $\varepsilon$-$\delta$ 语言，Heine 定理把它交给数列极限，Cauchy 准则则让极限的存在性可以只用函数自身的值来判断。有了上、下极限，即使极限不存在也能刻画函数在一点附近的所有聚点；把它们与振幅放在一起，连续性的局部结构便同时被「定量」和「定性」地描述。闭区间上的连续函数再由列紧性得到有界、最值、介值与反函数连续性，最后由单调函数和若干反例说明这些条件的边界。

!!! tip "前置与后续"
    - 前置：[极限与连续](../calculus/single-variable-differential-limits.md) 中的 $\varepsilon$-$\delta$ 定义与单侧极限，[实数理论](real-numbers.md) 中的确界原理、列紧性与闭区间套定理，以及[连续性与收敛性](continuity-convergence.md) 对连续、一致连续和紧性的系统讨论。
    - 后续：拓扑版本见 [R 的拓扑与连续函数](../real-analysis/hunter-topology.md)，这些整体性质在 [Riemann 积分与重积分](riemann-integral.md) 中用于可积性与振幅判别，导数方向见 [导数与中值定理](../calculus/single-variable-differential-derivative.md)。

## 1. 函数极限：Heine 定理与 Cauchy 准则

极限定义只说到 $x$ 在 $x_0$ 的去心邻域内的行为，因此函数在那里的形状决定一切。把它翻译成数列，就可以直接调用数列极限的现成结论；而当极限值还不知道时，Cauchy 准则提供一条只比较 $f$ 的两个值的判据。

!!! abstract "定义 1.1（函数极限）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义，$A\in\mathbb{R}$。若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $0<\lvert x-x_0\rvert<\delta$ 时都有 $\lvert f(x)-A\rvert<\varepsilon$，则称当 $x\to x_0$ 时 $f$ 有极限 $A$，记作 $\lim_{x\to x_0}f(x)=A$。这里 $0<\lvert x-x_0\rvert$ 把 $x_0$ 本身排除在外，所以 $f(x_0)$ 是否有定义、取什么值都不影响极限。

!!! abstract "定理 1.1（Heine 刻画）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义，$A\in\mathbb{R}$。则 $\lim_{x\to x_0}f(x)=A$ 当且仅当对任意满足 $x_n\to x_0$、$x_n\ne x_0$ 的数列都有 $f(x_n)\to A$。

??? note "证明"
    **要证**：函数极限与数列刻画互为等价。

    **已知**：定义 1.1；数列极限的定义。

    **第一步（必要性）**：设 $\lim_{x\to x_0}f(x)=A$。任给 $\varepsilon>0$，取定义 1.1 给出的 $\delta>0$；由 $x_n\to x_0$ 可取 $N$，使 $n>N$ 时 $0<\lvert x_n-x_0\rvert<\delta$，于是 $\lvert f(x_n)-A\rvert<\varepsilon$。

    **第二步（充分性）**：若 $\lim_{x\to x_0}f(x)=A$ 不成立，则存在 $\varepsilon_0>0$，对每个 $n$ 可选出 $x_n$ 满足 $0<\lvert x_n-x_0\rvert<1/n$ 而 $\lvert f(x_n)-A\rvert\ge\varepsilon_0$。这列 $x_n$ 收敛于 $x_0$ 且避开 $x_0$，但 $f(x_n)\not\to A$，与数列条件矛盾。

    **结论**：两种刻画等价；下面把函数极限的问题都转给数列极限处理。$\square$

!!! abstract "定理 1.2（函数极限的 Cauchy 准则）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义。则 $\lim_{x\to x_0}f(x)$ 存在（为有限数）当且仅当对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $0<\lvert x_i-x_0\rvert<\delta$（$i=1,2$）时都有 $\lvert f(x_1)-f(x_2)\rvert<\varepsilon$。

??? note "证明"
    **要证**：上述 Cauchy 条件与函数极限存在等价。

    **已知**：定义 1.1；定理 1.1；$\mathbb{R}$ 中 Cauchy 列必收敛。

    **第一步（必要性）**：设极限为 $A$。对 $\varepsilon>0$ 取 $\delta>0$ 使去心邻域内 $\lvert f(x)-A\rvert<\varepsilon/2$，则同一邻域内任取 $x_1,x_2$ 有 $\lvert f(x_1)-f(x_2)\rvert\le\lvert f(x_1)-A\rvert+\lvert f(x_2)-A\rvert<\varepsilon$。

    **第二步（每个像数列是 Cauchy 列）**：设条件成立，取任意 $x_n\to x_0$、$x_n\ne x_0$。对给定的 $\varepsilon>0$，取条件中的 $\delta$ 并由 $x_n\to x_0$ 取 $N$，则 $m,n>N$ 时 $x_m,x_n$ 都在该去心邻域内，故 $\lvert f(x_m)-f(x_n)\rvert<\varepsilon$；于是 $\{f(x_n)\}$ 是 Cauchy 列，收敛于某数 $l_x$。

    **第三步（极限与数列无关）**：对另一列 $y_n\to x_0$、$y_n\ne x_0$，其像收敛于 $l_y$。把两列交错排成 $z_n=x_1,y_1,x_2,y_2,\dots$，则 $z_n\to x_0$，故 $\{f(z_n)\}$ 收敛；$\{f(x_n)\}$ 与 $\{f(y_n)\}$ 都是它的子列，所以 $l_x=l_y$。于是所有数列的像趋于同一个数，由定理 1.1 得 $\lim_{x\to x_0}f(x)$ 存在。

    **结论**：Cauchy 条件只用到 $f$ 自身，不用事先猜极限值；它把极限存在性化为对任意两点的差的一致估计。$\square$

把 $0<\lvert x-x_0\rvert<\delta$ 换成 $0<x-x_0<\delta$ 或 $0<x_0-x<\delta$，便得到右极限 $f(x_0+)$ 与左极限 $f(x_0-)$；两者存在、相等且为有限数时，函数极限就是该公共值。这一观察在讨论连续性与间断点时反复使用。

## 2. 函数的上极限与下极限

上下极限是数列上下极限的函数版本：极限可能不存在，但聚点集合的上、下确界总存在，离极限的差距就被它们夹住。它特别适合描述振荡，也为判断连续性提供不依赖 $\varepsilon$-$\delta$ 的判据。

!!! abstract "定义 2.1（上极限与下极限）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义。令 $E$ 为所有这样的 $l\in\mathbb{R}\cup\{-\infty,+\infty\}$ 组成的集合：存在 $x_n\to x_0$、$x_n\ne x_0$ 使 $f(x_n)\to l$（收敛在扩充实数系中理解）。则 $E\ne\varnothing$，称 $\limsup_{x\to x_0}f(x)=\sup E$ 为 $f$ 在 $x_0$ 的上极限，$\liminf_{x\to x_0}f(x)=\inf E$ 为下极限。对单侧极限和 $x\to\pm\infty$ 的过程可同样定义。

!!! abstract "定理 2.1（上下极限的刻画）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义，记 $a^*=\limsup_{x\to x_0}f(x)$、$a_*=\liminf_{x\to x_0}f(x)$。则：(1) 存在 $x_n\to x_0$（$x_n\ne x_0$）使 $f(x_n)\to a^*$；(2) 对任意 $y>a^*$，存在 $\delta>0$ 使 $0<\lvert x-x_0\rvert<\delta$ 时 $f(x)<y$；(3) 满足 (1)(2) 的 $a^*$ 唯一。把 $a^*$、$y>a^*$、$f(x)<y$ 分别换成 $a_*$、$y<a_*$、$f(x)>y$，得到 $a_*$ 的对称结论。

??? note "证明"
    **要证**：性质 (1)(2) 以及满足它们的数唯一。

    **已知**：定义 2.1；上、下确界的定义；扩充实数系中每个数列都有收敛子列。

    **第一步（(1)）**：设 $a^*$ 为有限数。由上确界的定义，对每个 $n$ 可取 $l_n\in E$ 使 $a^*-1/n<l_n<a^*+1/n$；再由 $l_n\in E$ 取 $x_n$，使其既满足 $0<\lvert x_n-x_0\rvert<1/n$，又满足 $\lvert f(x_n)-l_n\rvert<1/n$。于是 $f(x_n)\to a^*$。若 $a^*=+\infty$，改取 $l_n>n$；若 $a^*=-\infty$，则 $E=\{-\infty\}$，直接取使 $f(x_n)\to-\infty$ 的数列。

    **第二步（(2)）**：若对某个 $y>a^*$ 性质 (2) 不成立，则对每个 $n$ 存在 $x_n$ 满足 $0<\lvert x_n-x_0\rvert<1/n$ 且 $f(x_n)\ge y$。取收敛子列使 $f(x_{n_k})\to l\in[y,+\infty]$，则 $l\in E$，与 $a^*=\sup E$ 矛盾。

    **第三步（唯一性）**：若 $p<q$ 都满足 (1)(2)，取 $y$ 使 $p<y<q$。由 $p$ 的 (2)，在 $x_0$ 的某去心邻域内 $f(x)<y$；而 $q$ 的 (1) 给出 $f(x_n)\to q>y$ 的数列，两者对充分大的 $n$ 矛盾。$a_*$ 的结论同理。

    **结论**：上极限是聚点值的最大者，并可被任意更大的数从上方压住；这正好给出极限的夹逼式描述。$\square$

!!! abstract "定理 2.2（上下极限与极限）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义。则：(1) $\liminf_{x\to x_0}f(x)\le\limsup_{x\to x_0}f(x)$；(2) $\lim_{x\to x_0}f(x)=A$（$A\in\mathbb{R}$）当且仅当 $\liminf_{x\to x_0}f(x)=\limsup_{x\to x_0}f(x)=A$；(3) 若在该去心邻域内 $f\le g$，则 $\liminf f\le\liminf g$ 且 $\limsup f\le\limsup g$。

??? note "证明"
    **要证**：性质 (2) 的等价，以及 (1)(3) 的比较关系。

    **已知**：定义 2.1；定理 2.1；定理 1.1。

    **第一步（(2) 的必要性）**：若 $\lim_{x\to x_0}f(x)=A$，则任意满足 $x_n\to x_0$、$x_n\ne x_0$ 的数列的像都趋于 $A$，故 $E=\{A\}$，上下极限均为 $A$。

    **第二步（(2) 的充分性）**：设上下极限都等于 $A$。任给 $\varepsilon>0$，由定理 2.1 对 $a^*=A$ 得某去心邻域内 $f(x)<A+\varepsilon$；对其对称结论得某去心邻域内 $f(x)>A-\varepsilon$。取两个邻域的交，便得 $\lvert f(x)-A\rvert<\varepsilon$，故极限为 $A$。

    **第三步（(1)(3)）**：(1) 由 $\inf E\le\sup E$ 即得。对 (3)，取 $x_n\to x_0$ 使 $f(x_n)\to\limsup f$，由 $f\le g$ 与取收敛子列可得 $g$ 的某个聚点不小于 $\limsup f$，故 $\limsup g\ge\limsup f$；下极限同理。

    **结论**：函数极限存在恰好是上下极限相等；这使「判断极限是否存在」变成「比较两个总是存在的量」。$\square$

## 3. 连续、振幅与间断点

连续性的本质是极限值与函数值相等，因此定理 2.2 立刻给出一条判据：上下极限都等于 $f(x_0)$。振幅则把「邻近点之间的最大差值」量化，使连续与不连续可以在同一把尺子上比较。

!!! abstract "定义 3.1（连续与单侧连续）"
    设 $I$ 是区间，$f:I\to\mathbb{R}$，$x_0\in I$。若 $\lim_{x\to x_0}f(x)=f(x_0)$（$x_0$ 为 $I$ 的端点时改取相应单侧极限），则称 $f$ 在 $x_0$ 连续；若 $\lim_{x\to x_0^+}f(x)=f(x_0)$ 称右连续，$\lim_{x\to x_0^-}f(x)=f(x_0)$ 称左连续。若 $f$ 在 $I$ 的每一点连续，记 $f\in C(I)$。

!!! abstract "定义 3.2（振幅）"
    设 $f:I\to\mathbb{R}$，$x_0\in I$。对 $\delta>0$ 令 $\omega_f(x_0,\delta)=\sup\{\lvert f(x)-f(y)\rvert:x,y\in I,\ \lvert x-x_0\rvert<\delta,\ \lvert y-x_0\rvert<\delta\}$。它关于 $\delta$ 单调不减，故 $\omega_f(x_0)=\lim_{\delta\to0^+}\omega_f(x_0,\delta)$ 存在，称为 $f$ 在 $x_0$ 处的振幅。

!!! abstract "定理 3.1（连续性的三种判据）"
    设 $I$ 是区间，$f:I\to\mathbb{R}$，$x_0$ 是 $I$ 的内点。则以下等价：(1) $f$ 在 $x_0$ 连续；(2) $\limsup_{x\to x_0}f(x)=\liminf_{x\to x_0}f(x)=f(x_0)$；(3) $\omega_f(x_0)=0$。

??? note "证明"
    **要证**：三条判据等价。

    **已知**：定义 3.1、定义 3.2、定理 1.1、定理 2.2。

    **第一步（(1)⇔(2)）**：由定理 2.2，(2) 正是 $\lim_{x\to x_0}f(x)=f(x_0)$，即 (1)。

    **第二步（(1)⇒(3)）**：设 $f$ 在 $x_0$ 连续。任给 $\varepsilon>0$，取 $\delta_0>0$ 使 $\lvert x-x_0\rvert<\delta_0$ 时 $\lvert f(x)-f(x_0)\rvert<\varepsilon/2$。对 $0<\delta<\delta_0$，由三角不等式可得 $\omega_f(x_0,\delta)\le\varepsilon$；令 $\delta\to0^+$ 得 $\omega_f(x_0)\le\varepsilon$，故 $\omega_f(x_0)=0$。

    **第三步（(3)⇒(1)）**：设 $\omega_f(x_0)=0$。任给 $\varepsilon>0$，取 $\delta>0$ 使 $\omega_f(x_0,\delta)<\varepsilon$。对 $\lvert x-x_0\rvert<\delta$，点对 $(x,x_0)$ 也在上确界的集合中，故 $\lvert f(x)-f(x_0)\rvert\le\omega_f(x_0,\delta)<\varepsilon$。于是 $f$ 在 $x_0$ 连续。

    **结论**：连续性既能用上下极限判断，也能用振幅判断；振幅还给出不连续程度的定量描述。$\square$

!!! abstract "定义 3.3（间断点的分类）"
    设 $x_0\in I$ 是 $f$ 的间断点。(1) 若 $f(x_0+)$ 与 $f(x_0-)$ 都存在且有限但不相等，称 $x_0$ 为跳跃点，$\lvert f(x_0+)-f(x_0-)\rvert$ 称为跳跃；(2) 若二者存在、有限且相等，但不等于 $f(x_0)$，称 $x_0$ 为可去间断点；(3) 若二者中至少一个不存在或不是有限数，称 $x_0$ 为第二类间断点。跳跃点与可去间断点合称第一类间断点。

振幅与两侧极限相互补充：可去间断点两侧极限相等，振幅只由 $x_0$ 处的取值造成；跳跃点的振幅不小于跳跃。例如 $\sin(1/x)$ 在补充 $f(0)=0$ 后振幅为 $2$，而 $x\sin(1/x)$ 补充 $0$ 后振幅为 $0$。

## 4. 闭区间上连续函数的整体性质

闭区间同时给出「有界」与「闭」两个条件，列紧性于是能压住无穷多个局部估计。连续性把局部信息传出去，先得到有界与最值，再用零点定理得到介值，最后值域成为区间并反推出反函数的连续性。

!!! abstract "定理 4.1（有界性与最值定理）"
    设 $f$ 在 $[a,b]$ 上连续，$M=\sup_{[a,b]}f$、$m=\inf_{[a,b]}f$。则 $M,m$ 都是有限数，且存在 $x^*,x_*\in[a,b]$ 使 $f(x^*)=M$、$f(x_*)=m$。

??? note "证明"
    **要证**：$f$ 在 $[a,b]$ 上有界，并取到上、下确界。

    **已知**：$f$ 在 $[a,b]$ 上连续；列紧性：$[a,b]$ 中任一数列有收敛子列，其极限仍在 $[a,b]$。

    **第一步（有界性）**：若 $f$ 无上界，则对每个 $n$ 可取 $x_n\in[a,b]$ 使 $f(x_n)>n$。取子列 $x_{k_n}\to\xi\in[a,b]$，由连续性得 $f(x_{k_n})\to f(\xi)$，但 $f(x_{k_n})>k_n\ge n\to+\infty$，矛盾；下界同理。

    **第二步（上确界取到）**：由第一步 $M$ 有限。对每个 $n$ 取 $x_n\in[a,b]$ 满足 $M-1/n<f(x_n)\le M$。取子列 $x_{k_n}\to x^*\in[a,b]$，由连续性得 $f(x_{k_n})\to f(x^*)$；又由不等式两端夹得 $f(x_{k_n})\to M$，故 $f(x^*)=M$。

    **第三步（下确界）**：对 $-f$ 重复第二步，得 $x_*$ 使 $f(x_*)=m$。

    **结论**：闭区间上连续函数既有界又取到最大最小值；$1/x$ 在 $(0,1)$、$x^2$ 在 $[0,+\infty)$ 说明「闭」与「有界」不能去掉。$\square$

!!! abstract "定理 4.2（零点定理）"
    设 $f$ 在 $[a,b]$ 上连续，且 $f(a)f(b)<0$。则存在 $c\in(a,b)$ 使 $f(c)=0$。

??? note "证明"
    **要证**：$f$ 在 $(a,b)$ 内有零点。

    **已知**：$f$ 在 $[a,b]$ 上连续；$f(a)f(b)<0$；闭区间套定理。

    **第一步（构造闭区间套）**：不妨设 $f(a)<0<f(b)$。令 $[a_0,b_0]=[a,b]$。若中点 $(a_k+b_k)/2$ 的函数值为零，则取 $c=(a_k+b_k)/2$ 已毕；否则在左右两个半区间中取使端点函数值异号的那个，记为 $[a_{k+1},b_{k+1}]$。这样得到 $[a,b]\supset[a_1,b_1]\supset\cdots$，$b_k-a_k=(b-a)/2^k$，且 $f(a_k)<0<f(b_k)$。

    **第二步（取公共极限）**：由闭区间套定理，存在 $c$ 使 $a_k\to c$、$b_k\to c$；由端点值异号与 $f$ 连续，$c$ 不能等于 $a$ 或 $b$，故 $c\in(a,b)$。

    **第三步（取极限）**：由连续性，$f(a_k)\to f(c)$、$f(b_k)\to f(c)$；结合 $f(a_k)<0<f(b_k)$ 得 $f(c)\le0$ 且 $f(c)\ge0$，故 $f(c)=0$。

    **结论**：介值性由零点定理平移得到，且这个二分过程本身就是求根的算法。$\square$

!!! abstract "推论 4.1（介值定理）"
    设 $f$ 在 $[a,b]$ 上连续且 $f(a)<\gamma<f(b)$（或 $f(b)<\gamma<f(a)$）。则存在 $c\in(a,b)$ 使 $f(c)=\gamma$。

!!! abstract "推论 4.2（连续函数的值域）"
    设 $f$ 在 $[a,b]$ 上连续，$M$、$m$ 为其最大值与最小值。则 $f([a,b])=[m,M]$。

严格单调函数必有同向严格单调的反函数，这只需由定义验证；介值定理还说明 $f$ 在任意子区间上的像是区间，因而总的值域 $f(I)$ 也是区间。现在问：若再加上连续性，反函数是否也连续？

!!! abstract "定理 4.3（反函数的连续性）"
    设 $I$ 是区间，$f:I\to\mathbb{R}$ 严格单调且连续。则 $f^{-1}:f(I)\to\mathbb{R}$ 在 $f(I)$ 上严格单调且连续。

??? note "证明"
    **要证**：$f^{-1}$ 连续（严格单调性由定义验证）。

    **已知**：$f$ 严格递增且连续；$f^{-1}$ 严格递增；由推论 4.1 用于 $I$ 的任意闭子区间，$f(I)$ 是区间。

    **第一步（取点与 $\varepsilon$）**：不妨设 $f$ 严格递增。任取 $y_0\in f(I)$，记 $x_0=f^{-1}(y_0)$，并先设 $x_0$ 是内点、给定 $\varepsilon>0$ 且充分小使 $x_0\pm\varepsilon\in I$。

    **第二步（构造 $\delta$）**：由严格递增，$\delta_1=y_0-f(x_0-\varepsilon)>0$，$\delta_2=f(x_0+\varepsilon)-y_0>0$。令 $\delta=\min\{\delta_1,\delta_2\}$。当 $y\in f(I)$ 且 $\lvert y-y_0\rvert<\delta$ 时，$f(x_0-\varepsilon)<y<f(x_0+\varepsilon)$；对 $f^{-1}$ 用严格递增性得 $x_0-\varepsilon<f^{-1}(y)<x_0+\varepsilon$。

    **第三步（端点与收尾）**：故 $\lvert f^{-1}(y)-f^{-1}(y_0)\rvert<\varepsilon$，$f^{-1}$ 在 $y_0$ 连续。若 $x_0$ 或 $y_0$ 为端点，把 $x_0\pm\varepsilon$ 换成相应单侧邻域并重复同样估计；较大的 $\varepsilon$ 由已经得到的 $\delta$ 自动满足。

    **结论**：反函数保持了严格单调性，并在整个值域上连续。$\square$

## 5. 一致连续与 Cantor 定理

一致连续要求 $\delta$ 只依赖 $\varepsilon$，与点的位置无关。逐点连续的定义允许 $\delta$ 随 $x_0$ 变化，而在无穷多个点上「取最小」并不可行；闭区间上的列紧性恰好补上这一缺口。

!!! abstract "定义 5.1（一致连续）"
    设 $I$ 是区间，$f:I\to\mathbb{R}$。若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $x_1,x_2\in I$、$\lvert x_1-x_2\rvert<\delta$ 时都有 $\lvert f(x_1)-f(x_2)\rvert<\varepsilon$，则称 $f$ 在 $I$ 上一致连续。

不一致连续的否定表述是：存在 $\varepsilon_0>0$，对每个 $n$ 可取 $s_n,t_n\in I$ 使 $\lvert s_n-t_n\rvert<1/n$ 而 $\lvert f(s_n)-f(t_n)\rvert\ge\varepsilon_0$。这个形式是检验反例的标准工具。

!!! abstract "定理 5.1（Cantor 定理）"
    设 $f$ 在闭区间 $[a,b]$ 上连续。则 $f$ 在 $[a,b]$ 上一致连续。

??? note "证明"
    **要证**：$\delta$ 可以取得与 $[a,b]$ 中的点无关。

    **已知**：$f$ 在 $[a,b]$ 上连续；$[a,b]$ 列紧；一致连续的否定表述。

    **第一步（反设）**：若 $f$ 不一致连续，则存在 $\varepsilon_0>0$ 与 $s_n,t_n\in[a,b]$，使 $\lvert s_n-t_n\rvert<1/n$ 而 $\lvert f(s_n)-f(t_n)\rvert\ge\varepsilon_0$。

    **第二步（取子列）**：由列紧性取子列 $s_{k_n}\to s^*\in[a,b]$。由 $\lvert t_{k_n}-s^*\rvert\le\lvert t_{k_n}-s_{k_n}\rvert+\lvert s_{k_n}-s^*\rvert<1/k_n+\lvert s_{k_n}-s^*\rvert\to0$，得 $t_{k_n}\to s^*$。

    **第三步（取极限得矛盾）**：由连续性，$f(s_{k_n})\to f(s^*)$ 且 $f(t_{k_n})\to f(s^*)$，故 $\lvert f(s_{k_n})-f(t_{k_n})\rvert\to0$，与它始终不小于 $\varepsilon_0$ 矛盾。

    **结论**：$f$ 在 $[a,b]$ 上一致连续。这里用的是列紧性；另一种证明从有限开覆盖入手，两者都刻画同一个紧致性。$\square$

闭区间两个条件不能去：$x^2$ 在 $[0,+\infty)$、$1/x$ 在 $(0,1)$ 上连续但不一致连续；例 5.1 给出另一个无界定义域上的反例。

## 6. 单调函数与典型反例

单调函数没有剧烈的振荡：每点的左右极限都存在，间断只能是跳跃。把每个跳跃对应到一个有理数，还可证明跳跃点只有至多可数个；这是单调性与连续性相互加强的又一例。

!!! abstract "定理 6.1（单调函数的单侧极限与间断点）"
    设 $I$ 是区间，$f:I\to\mathbb{R}$ 单调递增（递减时对 $-f$ 讨论）。则对 $I$ 的每个内点 $x$，$f(x-)$ 与 $f(x+)$ 存在且 $f(x-)\le f(x)\le f(x+)$；进而 $f$ 的间断点都是跳跃点，且间断点集至多可数。

??? note "证明"
    **要证**：单侧极限存在、间断点必为跳跃点、跳跃点至多可数。

    **已知**：$f$ 在 $I$ 上单调递增；上确界原理；$\mathbb{Q}$ 可数。

    **第一步（左、右极限）**：固定内点 $x$。集合 $\{f(t):t\in I,\ t<x\}$ 以 $f(x)$ 为上界，故有上确界 $A\le f(x)$。任给 $\varepsilon>0$，由上确界的定义取 $t_0<x$ 使 $f(t_0)>A-\varepsilon$；对 $t_0<t<x$ 有 $A-\varepsilon<f(t)\le A$，于是 $f(x-)=A$。对 $\{f(t):t\in I,\ t>x\}$ 取下确界，同理得 $f(x+)$ 存在且 $f(x+)\ge f(x)$。

    **第二步（间断点是跳跃点）**：若 $f(x-)=f(x+)$，由 $f(x-)\le f(x)\le f(x+)$ 知三者相等，$x$ 不是间断点；故间断点时必有 $f(x-)<f(x+)$，即为跳跃点。

    **第三步（至多可数）**：设 $E$ 为间断点集。对每个 $x\in E$，区间 $(f(x-),f(x+))$ 非空，取其中一有理数 $r(x)$。若 $x_1<x_2$ 都在 $E$ 中，取 $t\in(x_1,x_2)$，则 $f(x_1+)\le f(t)\le f(x_2-)$，结合 $r$ 的取法得 $r(x_1)<r(x_2)$。于是 $x\mapsto r(x)$ 是 $E$ 到 $\mathbb{Q}$ 的单射，$E$ 至多可数。

    **结论**：单调函数的局部行为由左右极限控制，且不可数多个间断点不可能出现。$\square$

单调性本身不足以保证一致连续：$1/x$ 在 $(0,1)$ 上单调且连续，却不一致连续；在闭区间上，定理 5.1 已说明连续性已足够。

## 例题

!!! example "例 1.1（Dirichlet 函数与它的一个连续点）"
    设 $D(x)=1$ 当 $x$ 为有理数，$D(x)=0$ 当 $x$ 为无理数；再令 $f(x)=xD(x)$。证明 $D$ 在任何点都没有极限，并确定 $f$ 的连续点。

??? note "解答"
    固定 $x_0$。由有理数与无理数都在 $\mathbb{R}$ 中稠密，取有理数列 $q_n\to x_0$ 与无理数列 $r_n\to x_0$，且二者都不取值 $x_0$。则 $D(q_n)=1$、$D(r_n)=0$，若 $D$ 在 $x_0$ 有极限，由定理 1.1 该极限必须同时等于 $1$ 与 $0$，矛盾；所以 $D$ 在每一点都没有极限，也就在每一点都不连续。

    $f(0)=0$，且 $\lvert f(x)-f(0)\rvert=\lvert xD(x)\rvert\le\lvert x\rvert\to0$，故 $f$ 在 $0$ 连续。若 $x_0\ne0$，仍取上述 $q_n,r_n$：$f(q_n)=q_n\to x_0$，而 $f(r_n)=0\to0$；两个子列的极限不相等，由定理 1.1 知 $f$ 在 $x_0$ 没有极限。故 $f$ 只在 $x=0$ 连续。$\square$

!!! example "例 2.1（$\sin(1/x)$ 的上下极限与振幅）"
    求 $g(x)=\sin(1/x)$ 当 $x\to0$ 时的上、下极限；并补充定义 $g(0)=0$ 后求 $g$ 在 $0$ 处的振幅。

??? note "解答"
    先求聚点值集 $E$。取 $x_n=1/(2n\pi+\pi/2)$ 与 $y_n=1/(2n\pi-\pi/2)$，则 $x_n,y_n\to0$ 且 $g(x_n)=1$、$g(y_n)=-1$，故 $1,-1\in E$。又 $\lvert g(x)\rvert\le1$，所以 $E\subseteq[-1,1]$。对任意 $c\in[-1,1]$，在每个区间 $[2n\pi,2n\pi+2\pi]$ 中取 $\theta_n$ 使 $\sin\theta_n=c$，令 $u_n=1/\theta_n$，则 $u_n\to0$ 且 $g(u_n)=c$，故 $c\in E$。于是 $E=[-1,1]$，从而 $\limsup_{x\to0}g(x)=1$、$\liminf_{x\to0}g(x)=-1$，极限不存在。

    补充定义 $g(0)=0$ 后，对每个 $\delta>0$，在 $(-\delta,\delta)$ 内仍能取到函数值 $1$ 与 $-1$ 的点，故 $\omega_g(0,\delta)=2$，从而 $\omega_g(0)=2\ne0$；由定理 3.1，$g$ 在 $0$ 间断。$\square$

!!! example "例 5.1（$x\sin x$ 不是一致连续）"
    证明 $f(x)=x\sin x$ 在 $\mathbb{R}$ 上连续，但不一致连续。

??? note "解答"
    $x$ 与 $\sin x$ 都在 $\mathbb{R}$ 上连续，故乘积 $f$ 连续。

    取 $s_n=2n\pi+\pi/2$、$t_n=s_n+1/\sqrt n$，则 $\lvert s_n-t_n\rvert=1/\sqrt n\to0$，而 $f(s_n)=s_n$、$f(t_n)=t_n\cos(1/\sqrt n)$。于是

    $$\lvert f(t_n)-f(s_n)\rvert\ge t_n\left(1-\cos\frac1{\sqrt n}\right)-\frac1{\sqrt n}.$$

    当 $n$ 充分大时，由 $1-\cos u\ge u^2/4$（$0\le u\le1$）得 $1-\cos(1/\sqrt n)\ge1/(4n)$；又 $t_n\ge2n\pi$、$1/\sqrt n\le1/2$，故右端不小于 $\frac{\pi}{2}-\frac12>1$。因此取 $\varepsilon_0=1$，就有一列点对距离趋于 $0$ 而函数值之差始终大于 $1$；由定义 5.1，$f$ 在 $\mathbb{R}$ 上不一致连续。$\square$

## 习题

1. 用 Heine 定理证明 $\lim_{x\to0}1/x$ 不作为有限数存在；并指出定理 1.2 的 Cauchy 准则在这里怎样被破坏。
2. 设 $f$ 在 $(x_0-\delta,x_0)$ 上连续，且 $\liminf_{x\to x_0^-}f(x)<\alpha<\limsup_{x\to x_0^-}f(x)$。证明存在 $x_n\to x_0$（$x_n<x_0$）使 $f(x_n)=\alpha$。
3. 设 $f\in C[0,1]$ 且 $f(0)=f(1)$。证明对每个正整数 $n$，存在 $x\in[0,1-1/n]$ 使 $f(x+1/n)=f(x)$。

??? note "习题答案"
    **1.** 取 $x_n=1/n$、$y_n=-1/n$，则二者都趋于 $0$ 且不等于 $0$，而 $1/x_n=n\to+\infty$、$1/y_n=-n\to-\infty$。若 $\lim_{x\to0}1/x=A$ 为有限数，由定理 1.1 两列的函数值都应趋于 $A$，不可能同时趋于 $+\infty$ 与 $-\infty$。Cauchy 准则要求对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $0<\lvert x_i\rvert<\delta$ 时 $\lvert1/x_1-1/x_2\rvert<\varepsilon$；取 $\varepsilon=1$、$x_1=1/n$、$x_2=-1/n$，则函数值之差为 $2n$，对任意 $n$ 充分大都有 $2n\ge1$，所以条件不成立。

    **2.** 记 $a=\limsup_{x\to x_0^-}f(x)>\alpha$、$b=\liminf_{x\to x_0^-}f(x)<\alpha$。函数上下极限的定义对单侧过程同样适用，故由定理 2.1 及其对称结论可取 $u_n,v_n\in(x_0-\delta,x_0)$ 使 $u_n,v_n\to x_0$、$f(u_n)\to a$、$f(v_n)\to b$。于是对充分大的 $n$，$f(u_n)>\alpha>f(v_n)$。在 $u_n$ 与 $v_n$ 之间确定的闭区间上对 $f-\alpha$ 用推论 4.1，得到介于 $u_n,v_n$ 之间的 $x_n$ 使 $f(x_n)=\alpha$；由于 $u_n,v_n\to x_0$，也有 $x_n\to x_0$。

    **3.** 令 $h_k=f(k/n)-f((k-1)/n)$（$k=1,\dots,n$）。则 $\sum_{k=1}^n h_k=f(1)-f(0)=0$。若某个 $h_k=0$，取 $x=(k-1)/n$ 即得。否则 $h_k$ 中既有正数又有负数，于是存在相邻的 $k$ 使 $h_k$ 与 $h_{k+1}$ 异号。令 $g(x)=f(x+1/n)-f(x)$，它在 $[(k-1)/n,k/n]$ 上连续，且端点值分别为 $h_k$ 与 $h_{k+1}$；由零点定理，存在 $x\in((k-1)/n,k/n)$ 使 $g(x)=0$，即 $f(x+1/n)=f(x)$。这里 $k\le n-1$，故 $x\le k/n\le1-1/n$。

## 相关页面

- [极限与连续](../calculus/single-variable-differential-limits.md)：$\varepsilon$-$\delta$ 入门、两个重要极限与间断点分类，本页的严格版本与它互补。
- [连续性与收敛性](continuity-convergence.md)：连续、一致连续、Dini 定理与 Arzelà–Ascoli 定理；本页的 Cantor 定理给出与那里有限开覆盖不同的列紧性证明。
- [实数理论](real-numbers.md)：确界原理、闭区间套、列紧性与完备性，本页多次使用。
- [R 的拓扑与连续函数](../real-analysis/hunter-topology.md)：开集、紧性、连通性与连续映射的拓扑版本。
- [Riemann 积分与重积分](riemann-integral.md)：振幅判别与可积性，本页点振幅定义的后续用途。
- [连续与导数](../real-analysis/lebl-continuity-derivative.md)：函数极限、闭区间连续函数、一致连续与导数的另一条展开路径。
- [迭代与混沌](iteration-chaos.md) 与 [函数列与函数项级数](function-series.md)：闭区间的介值与列紧性在迭代动力学和一致收敛中继续发挥作用。

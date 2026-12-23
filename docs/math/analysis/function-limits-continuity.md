# 函数极限与连续函数

函数极限把「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $A$」写成 $\varepsilon$-$\delta$ 语言；Heine 定理把它转给数列极限，Cauchy 准则让极限存在性可以只比较 $f$ 自身的值。极限不存在时，上、下极限仍量化 $x_0$ 附近的振荡，振幅把连续与不连续放在同一把尺子上；闭区间上的连续函数则由列紧性得到有界、最值、介值与反函数连续性，最后由一致连续、单调函数与反例标出条件的边界。

!!! tip "前置与后续"
    - 前置：[极限与连续](../calculus/single-variable-differential-limits.md) 的 $\varepsilon$-$\delta$ 语言与单侧极限，[数列极限理论](sequence-limits.md) 的子列、Bolzano–Weierstrass 定理与 Cauchy 准则，以及[实数理论](real-numbers.md) 的确界原理、闭区间套与列紧性。
    - 后续：一致连续、一致收敛与紧性的系统整理见[连续性与收敛性](continuity-convergence.md) 与[度量空间上的连续函数](metric-spaces.md)，拓扑版本见 [R 的拓扑与连续函数](../real-analysis/hunter-topology.md)，积分方向见 [Riemann 积分与重积分](riemann-integral.md)。

## 1. 函数极限：Heine 定理与 Cauchy 准则

函数极限只看 $x_0$ 的去心邻域，$f(x_0)$ 的取值与极限无关；把 $x$ 的靠近换成数列的收敛，就能调用数列极限的结论。极限值未知时，Cauchy 准则只比较 $f$ 的两个值。

!!! abstract "定义 1.1（函数极限）"
    设 $I$ 为区间，$x_0\in I$，$f$ 在 $I\setminus\{x_0\}$ 上有定义，$A\in\mathbb{R}$。若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in I$、$0<|x-x_0|<\delta$ 时都有 $|f(x)-A|<\varepsilon$，则称当 $x\to x_0$ 时 $f$ 有极限 $A$，记作 $\lim_{x\to x_0}f(x)=A$。将 $0<|x-x_0|<\delta$ 换成 $0<x-x_0<\delta$ 或 $0<x_0-x<\delta$，分别得到右极限 $f(x_0^+)=\lim_{x\to x_0^+}f(x)$ 与左极限 $f(x_0^-)=\lim_{x\to x_0^-}f(x)$。

$0<|x-x_0|$ 排除了 $x_0$，所以 $f(x_0)$ 是否有定义、取什么值都不影响极限；当 $x_0$ 为内点时，若左、右极限都存在且相等，则函数极限等于该公共值；端点情形只讨论可用的那一侧。

!!! abstract "定理 1.1（Heine 刻画）"
    设 $I$ 为区间，$x_0\in I$，$f$ 在 $I\setminus\{x_0\}$ 上有定义，$A\in\mathbb{R}$。则 $\lim_{x\to x_0}f(x)=A$ 当且仅当对任意满足 $x_n\in I\setminus\{x_0\}$、$x_n\to x_0$ 的数列 $\{x_n\}$，都有 $f(x_n)\to A$。

??? note "证明"
    **要证**：函数极限与上述数列刻画等价。

    **已知**：定义 1.1；$\mathbb{R}$ 中收敛数列的 $\varepsilon$-$N$ 定义（[数列极限理论](sequence-limits.md)）。

    **第一步（必要性）**：设 $\lim_{x\to x_0}f(x)=A$。任给 $\varepsilon>0$，取定义 1.1 中的 $\delta>0$；由 $x_n\to x_0$，存在 $N$ 使 $n>N$ 时 $0<|x_n-x_0|<\delta$，故 $|f(x_n)-A|<\varepsilon$。

    **第二步（充分性）**：若 $\lim_{x\to x_0}f(x)=A$ 不成立，则存在 $\varepsilon_0>0$，对每个 $n$ 可取 $x_n\in I\setminus\{x_0\}$ 使 $0<|x_n-x_0|<1/n$ 且 $|f(x_n)-A|\ge\varepsilon_0$。这列 $x_n\to x_0$，但 $f(x_n)\not\to A$，与数列条件矛盾。

    **结论**：两种刻画等价，于是可以把函数极限的问题转给数列极限处理。$\square$

!!! abstract "定理 1.2（函数极限的 Cauchy 准则）"
    设 $I$ 为区间，$x_0\in I$，$f$ 在 $I\setminus\{x_0\}$ 上有定义。则 $\lim_{x\to x_0}f(x)$ 存在（为有限数）当且仅当对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $x_1,x_2\in I$、$0<|x_i-x_0|<\delta$（$i=1,2$）时都有 $|f(x_1)-f(x_2)|<\varepsilon$。

??? note "证明"
    **要证**：上述 Cauchy 条件与有限函数极限的存在等价。

    **已知**：定义 1.1；定理 1.1；$\mathbb{R}$ 中 Cauchy 列必收敛（[实数理论](real-numbers.md)）。

    **第一步（必要性）**：设 $\lim_{x\to x_0}f(x)=A$。对 $\varepsilon>0$ 取 $\delta>0$ 使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon/2$；则同一邻域内任取 $x_1,x_2$ 有 $|f(x_1)-f(x_2)|\le|f(x_1)-A|+|f(x_2)-A|<\varepsilon$。

    **第二步（像列是 Cauchy 列）**：设 Cauchy 条件成立，任取 $x_n\in I\setminus\{x_0\}$、$x_n\to x_0$。对 $\varepsilon>0$ 取条件中的 $\delta$，再由 $x_n\to x_0$ 取 $N$，则 $m,n>N$ 时 $x_m,x_n$ 都在该去心邻域内，故 $|f(x_m)-f(x_n)|<\varepsilon$；于是 $\{f(x_n)\}$ 是 Cauchy 列，收敛于某有限数 $l_x$。

    **第三步（极限与数列无关）**：对另一列 $y_n\to x_0$，同法得 $f(y_n)\to l_y$。把两列交错成 $z_1=x_1,z_2=y_1,z_3=x_2,\dots$，则 $z_n\to x_0$；由第二步 $\{f(z_n)\}$ 收敛，其子列 $\{f(x_n)\}$、$\{f(y_n)\}$ 的极限分别为 $l_x$、$l_y$，故 $l_x=l_y$。于是任意像列都趋于同一数，由定理 1.1 得 $\lim_{x\to x_0}f(x)$ 存在。

    **结论**：Cauchy 条件只比较 $f$ 自身的值，不预设极限；它把存在性化为去心邻域内任意两点的差的一致估计。$\square$

## 2. 函数的上极限与下极限

极限不存在时，$f(x)$ 可以在不同的聚点值之间振荡。上、下极限用去心邻域内的上、下确界描述这种振荡，且允许取 $\pm\infty$，因此总存在；它们给出判断极限存在性的另一把尺子。

!!! abstract "定义 2.1（上极限与下极限）"
    设 $I$ 为区间且 $I\setminus\{x_0\}\ne\varnothing$，$x_0\in I$，$f$ 在 $I\setminus\{x_0\}$ 上有定义。对 $\delta>0$ 令
    
    $$M_f(\delta)=\sup\{f(x):x\in I,\ 0<|x-x_0|<\delta\},\qquad m_f(\delta)=\inf\{f(x):x\in I,\ 0<|x-x_0|<\delta\}.$$
    
    则 $M_f(\delta)$ 关于 $\delta$ 单调不减，$m_f(\delta)$ 单调不增；规定
    
    $$\limsup_{x\to x_0}f(x)=\inf_{\delta>0}M_f(\delta)=\lim_{\delta\to0^+}M_f(\delta),\qquad \liminf_{x\to x_0}f(x)=\sup_{\delta>0}m_f(\delta)=\lim_{\delta\to0^+}m_f(\delta),$$
    
    均在扩充实数系 $\mathbb{R}\cup\{-\infty,+\infty\}$ 中取值。

$m_f(\delta)\le f(x)\le M_f(\delta)$，故上、下极限夹住 $f$ 在 $x_0$ 附近的所有取值；对单侧过程只需把 $0<|x-x_0|<\delta$ 换成相应单侧范围。

!!! abstract "定理 2.1（上下极限与极限）"
    设 $I$ 为区间且 $I\setminus\{x_0\}\ne\varnothing$，$x_0\in I$，$f,g$ 在 $I\setminus\{x_0\}$ 上有定义，记 $a^*=\limsup_{x\to x_0}f(x)$、$a_*=\liminf_{x\to x_0}f(x)$（在扩充实数系中取值）。则：(1) $a_*\le a^*$；(2) 对 $A\in\mathbb{R}$，$\lim_{x\to x_0}f(x)=A$ 当且仅当 $a_*=a^*=A$；(3) 若在 $I\setminus\{x_0\}$ 上 $f\le g$，则 $\liminf_{x\to x_0}f(x)\le\liminf_{x\to x_0}g(x)$、$\limsup_{x\to x_0}f(x)\le\limsup_{x\to x_0}g(x)$。

??? note "证明"
    **要证**：上述三条性质。

    **已知**：定义 1.1、定义 2.1；实数的上、下确界定义。

    **第一步（(1)）**：对任意 $\delta_1,\delta_2>0$，取 $\delta=\min\{\delta_1,\delta_2\}$，由单调性有 $m_f(\delta_1)\le m_f(\delta)\le M_f(\delta)\le M_f(\delta_2)$，故 $\sup_{\delta>0}m_f(\delta)\le\inf_{\delta>0}M_f(\delta)$，即 $a_*\le a^*$。

    **第二步（(2)）**：若 $\lim_{x\to x_0}f(x)=A$，则对任意 $\varepsilon>0$ 存在 $\delta_0>0$ 使 $0<|x-x_0|<\delta_0$ 时 $A-\varepsilon<f(x)<A+\varepsilon$。于是 $\delta<\delta_0$ 时 $A-\varepsilon\le m_f(\delta)\le M_f(\delta)\le A+\varepsilon$，故 $a_*\ge A-\varepsilon$、$a^*\le A+\varepsilon$；由 $\varepsilon$ 任意小及 (1) 得 $a_*=a^*=A$。反之若 $a_*=a^*=A$，对 $\varepsilon>0$ 由确界定义分别取 $\delta_1,\delta_2>0$ 使 $m_f(\delta_1)>A-\varepsilon$、$M_f(\delta_2)<A+\varepsilon$；令 $\delta=\min\{\delta_1,\delta_2\}$，则 $0<|x-x_0|<\delta$ 时 $A-\varepsilon<m_f(\delta)\le f(x)\le M_f(\delta)<A+\varepsilon$，故极限为 $A$。

    **第三步（(3)）**：由 $f\le g$ 得对每个 $\delta>0$ 有 $m_f(\delta)\le m_g(\delta)$、$M_f(\delta)\le M_g(\delta)$；分别取 $\sup$、$\inf$ 即得结论。

    **结论**：极限存在恰是上、下极限相等；上、下极限总存在，可用来判断极限。$\square$

## 3. 连续、振幅与间断点

连续就是把极限值与函数值对齐，因此定理 2.1 立刻给出判据：上、下极限都等于 $f(x_0)$。振幅则把邻近点函数值之差的上确界量化，使连续与不连续可以用同一把尺子比较。

!!! abstract "定义 3.1（连续与单侧连续）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$，$x_0\in I$。若 $\lim_{x\to x_0}f(x)=f(x_0)$（$x_0$ 为端点时取相应的单侧极限），则称 $f$ 在 $x_0$ 连续；若 $\lim_{x\to x_0^+}f(x)=f(x_0)$ 称右连续，若 $\lim_{x\to x_0^-}f(x)=f(x_0)$ 称左连续。若 $f$ 在 $I$ 的每一点连续，记作 $f\in C(I)$。

当 $x_0$ 为内点时，连续等价于左、右连续；在端点只需对齐可用的那一侧。

!!! abstract "定义 3.2（振幅）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$，$x_0\in I$。对 $\delta>0$ 令
    
    $$\omega_f(x_0,\delta)=\sup\{|f(x)-f(y)|:x,y\in I,\ |x-x_0|<\delta,\ |y-x_0|<\delta\}.$$
    
    它关于 $\delta$ 单调不减，故 $\omega_f(x_0)=\lim_{\delta\to0^+}\omega_f(x_0,\delta)$ 存在（值在 $[0,+\infty]$ 中），称为 $f$ 在 $x_0$ 处的振幅。

$\omega_f(x_0,\delta)$ 是 $x_0$ 附近函数值两两之差的上确界；$\omega_f(x_0)$ 衡量该点附近振荡的强度。

!!! abstract "定理 3.1（连续性的三种判据）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$，$x_0$ 是 $I$ 的内点。则以下等价：(1) $f$ 在 $x_0$ 连续；(2) $\limsup_{x\to x_0}f(x)=\liminf_{x\to x_0}f(x)=f(x_0)$；(3) $\omega_f(x_0)=0$。

??? note "证明"
    **要证**：三条判据等价。

    **已知**：定义 3.1、定义 3.2、定理 2.1。

    **第一步（(1)$\Leftrightarrow$(2)）**：把 $f$ 限制在 $I\setminus\{x_0\}$ 上，函数极限不依赖 $f(x_0)$；由定理 2.1(2)，$\lim_{x\to x_0}f(x)=f(x_0)$ 等价于上、下极限都等于 $f(x_0)$。

    **第二步（(1)$\Rightarrow$(3)）**：设 $f$ 在 $x_0$ 连续。任给 $\varepsilon>0$，取 $\delta_0>0$ 使 $|x-x_0|<\delta_0$ 时 $|f(x)-f(x_0)|<\varepsilon/2$（$x=x_0$ 时两边为 $0$）。当 $0<\delta<\delta_0$ 时，对满足 $|x-x_0|<\delta$、$|y-x_0|<\delta$ 的 $x,y$ 有 $|f(x)-f(y)|\le|f(x)-f(x_0)|+|f(y)-f(x_0)|<\varepsilon$，故 $\omega_f(x_0,\delta)\le\varepsilon$；令 $\delta\to0^+$ 得 $\omega_f(x_0)\le\varepsilon$，由 $\varepsilon$ 任意得 $\omega_f(x_0)=0$。

    **第三步（(3)$\Rightarrow$(1)）**：设 $\omega_f(x_0)=0$。任给 $\varepsilon>0$，取 $\delta>0$ 使 $\omega_f(x_0,\delta)<\varepsilon$。对满足 $|x-x_0|<\delta$ 的 $x$，点对 $(x,x_0)$ 在上确界的集合中，故 $|f(x)-f(x_0)|\le\omega_f(x_0,\delta)<\varepsilon$；于是 $f$ 在 $x_0$ 连续。

    **结论**：连续性可由上、下极限相等或振幅为零判定；振幅还给出不连续程度的定量描述。$\square$

!!! abstract "定义 3.3（间断点的分类）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$，$x_0$ 是 $I$ 的内点且为 $f$ 的间断点。(1) 若 $f(x_0^+)$ 与 $f(x_0^-)$ 存在且有限但不相等，称 $x_0$ 为跳跃点，$|f(x_0^+)-f(x_0^-)|$ 称为跳跃；(2) 若二者存在、有限且相等但不等于 $f(x_0)$，称 $x_0$ 为可去间断点；(3) 若二者中至少一个不存在或不是有限数，称 $x_0$ 为第二类间断点。跳跃点与可去间断点合称第一类间断点。

可去间断点两侧极限相等，振幅等于 $|f(x_0^+)-f(x_0)|$；跳跃点的振幅不小于跳跃 $|f(x_0^+)-f(x_0^-)|$。

## 4. 闭区间上连续函数的整体性质

闭区间同时给出「有界」与「闭」，列紧性于是能把逐点连续性升级成整体结论：先有界并取到最值，再用二分法得到零点与介值，最后得到值域是区间、反函数连续。

!!! abstract "定理 4.1（有界性与最值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 上连续，$M=\sup_{x\in[a,b]}f(x)$、$m=\inf_{x\in[a,b]}f(x)$。则 $M,m$ 都是有限数，且存在 $x^*,x_*\in[a,b]$ 使 $f(x^*)=M$、$f(x_*)=m$。

??? note "证明"
    **要证**：$f$ 在 $[a,b]$ 上有界，且上、下确界都能取到。

    **已知**：$f$ 在 $[a,b]$ 上连续；列紧性：$[a,b]$ 中任一数列有收敛子列，且极限仍在 $[a,b]$（[实数理论](real-numbers.md)）。

    **第一步（有界性）**：若 $f$ 无上界，则对每个 $n$ 可取 $x_n\in[a,b]$ 使 $f(x_n)>n$。取子列 $x_{n_k}\to\xi\in[a,b]$，由连续性 $f(x_{n_k})\to f(\xi)$，而 $f(x_{n_k})>n_k\to+\infty$，矛盾；同理无下界也矛盾。

    **第二步（上确界取到）**：由第一步 $M$ 有限。对每个 $n$ 取 $x_n\in[a,b]$ 满足 $M-1/n<f(x_n)\le M$；取子列 $x_{n_k}\to x^*\in[a,b]$，由连续性 $f(x_{n_k})\to f(x^*)$，而 $f(x_{n_k})\to M$，故 $f(x^*)=M$。

    **第三步（下确界取到）**：对 $-f$ 用第二步，得 $x_*\in[a,b]$ 使 $f(x_*)=m$。

    **结论**：闭区间上的连续函数既有界又取到最值。$\square$

条件不能减弱：$x$ 在 $(0,1)$ 上连续且有界，但取不到上确界；$x^2$ 在 $[0,+\infty)$ 上连续，但无上界；可见「闭」与「有界」都不能去掉。

!!! abstract "定理 4.2（零点定理）"
    设 $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 上连续，且 $f(a)f(b)<0$。则存在 $c\in(a,b)$ 使 $f(c)=0$。

??? note "证明"
    **要证**：$f$ 在 $(a,b)$ 内有零点。

    **已知**：$f$ 在 $[a,b]$ 上连续；$f(a)f(b)<0$；闭区间套定理（[实数理论](real-numbers.md)）。

    **第一步（构造闭区间套）**：不妨设 $f(a)<0<f(b)$。令 $[a_0,b_0]=[a,b]$。设已构造 $[a_k,b_k]$ 且 $f(a_k)<0<f(b_k)$；若中点 $c_k=(a_k+b_k)/2$ 满足 $f(c_k)=0$，则已得零点，否则在 $(a_k,c_k)$、$(c_k,b_k)$ 中取端点函数值异号的半区间为 $[a_{k+1},b_{k+1}]$。于是 $[a_0,b_0]\supset[a_1,b_1]\supset\cdots$，$b_k-a_k=(b-a)/2^k$，且 $f(a_k)<0<f(b_k)$。

    **第二步（取公共极限）**：由闭区间套定理，存在 $c$ 使 $a_k\to c$、$b_k\to c$。由于 $f(a)<0<f(b)$ 且 $f$ 连续，$c$ 不能是 $a$ 或 $b$，故 $c\in(a,b)$。

    **第三步（取极限）**：由连续性 $f(a_k)\to f(c)$、$f(b_k)\to f(c)$；结合 $f(a_k)<0<f(b_k)$ 得 $f(c)\le0$ 与 $f(c)\ge0$，故 $f(c)=0$。

    **结论**：存在 $c\in(a,b)$ 使 $f(c)=0$。$\square$

对严格介于 $f(a)$、$f(b)$ 之间的 $\gamma$，$f-\gamma$ 仍连续且端点异号，由定理 4.2 得 $c$ 使 $f(c)=\gamma$；结合定理 4.1 得 $f([a,b])=[m,M]$。

!!! abstract "定理 4.3（反函数的连续性）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$ 严格单调且连续。则 $f(I)$ 是区间，且反函数 $f^{-1}:f(I)\to I$ 严格单调且连续。

??? note "证明"
    **要证**：$f(I)$ 是区间，$f^{-1}$ 严格单调且连续。

    **已知**：不妨设 $f$ 严格递增（递减时对 $-f$ 讨论）；此时 $f^{-1}$ 严格递增；上文的介值性。

    **第一步（值域是区间）**：任取 $y_1<y_2$ 在 $f(I)$ 中，令 $x_i=f^{-1}(y_i)$，则 $x_1<x_2$。由介值性 $f([x_1,x_2])\supset[y_1,y_2]$；又 $f$ 严格递增，故 $f([x_1,x_2])=[y_1,y_2]$，因此 $f(I)$ 是区间。

    **第二步（连续性）**：任取 $y_0\in f(I)$，令 $x_0=f^{-1}(y_0)$。先设 $x_0$ 是 $I$ 的内点，任给 $\varepsilon>0$ 取小使 $x_0\pm\varepsilon\in I$。由严格递增，$\delta_1=y_0-f(x_0-\varepsilon)>0$、$\delta_2=f(x_0+\varepsilon)-y_0>0$；令 $\delta=\min\{\delta_1,\delta_2\}$。当 $y\in f(I)$ 且 $|y-y_0|<\delta$ 时，$f(x_0-\varepsilon)<y<f(x_0+\varepsilon)$，再用 $f^{-1}$ 严格递增得 $x_0-\varepsilon<f^{-1}(y)<x_0+\varepsilon$。若 $x_0$ 是端点，把 $x_0\pm\varepsilon$ 换成可用的单侧邻域并重复同样估计；较大的 $\varepsilon$ 先换成较小的值即可。

    **结论**：$f^{-1}$ 在 $f(I)$ 上严格单调且连续。$\square$

## 5. 一致连续与 Cantor 定理

逐点连续允许 $\delta$ 随 $x_0$ 变化，在无穷多个点取最小并不可行；一致连续要求 $\delta$ 只依赖 $\varepsilon$。闭区间的列紧性恰好把局部控制升级为整体控制。

!!! abstract "定义 5.1（一致连续）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$。若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $x_1,x_2\in I$、$|x_1-x_2|<\delta$ 时都有 $|f(x_1)-f(x_2)|<\varepsilon$，则称 $f$ 在 $I$ 上一致连续。

否定形式是：存在 $\varepsilon_0>0$，对每个 $n$ 可取 $s_n,t_n\in I$ 使 $|s_n-t_n|<1/n$ 而 $|f(s_n)-f(t_n)|\ge\varepsilon_0$；这是构造反例的标准工具。

!!! abstract "定理 5.1（Cantor 定理）"
    设 $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 上连续。则 $f$ 在 $[a,b]$ 上一致连续。

??? note "证明"
    **要证**：$\delta$ 可取得与 $[a,b]$ 中的点无关。

    **已知**：$f$ 在 $[a,b]$ 上连续；$[a,b]$ 列紧；定义 5.1 的否定形式。

    **第一步（反设）**：若 $f$ 不一致连续，则存在 $\varepsilon_0>0$ 及 $s_n,t_n\in[a,b]$，使 $|s_n-t_n|<1/n$ 而 $|f(s_n)-f(t_n)|\ge\varepsilon_0$。

    **第二步（取子列）**：由列紧性，取子列 $s_{n_k}\to s^*\in[a,b]$。由 $|t_{n_k}-s^*|\le|t_{n_k}-s_{n_k}|+|s_{n_k}-s^*|<1/n_k+|s_{n_k}-s^*|$ 得 $t_{n_k}\to s^*$。

    **第三步（取极限）**：由连续性，$f(s_{n_k})\to f(s^*)$、$f(t_{n_k})\to f(s^*)$，故 $|f(s_{n_k})-f(t_{n_k})|\to0$，与它始终不小于 $\varepsilon_0$ 矛盾。

    **结论**：$f$ 在 $[a,b]$ 上一致连续。$\square$

条件不能减弱：$x^2$ 在 $[0,+\infty)$ 上连续但不一致连续，说明有界不能去掉；$\sin(1/x)$ 在 $(0,1)$ 上连续且有界但不一致连续，说明闭也不能去掉。

## 6. 单调函数与典型反例

单调函数没有剧烈的振荡：每点的左、右极限都存在，间断只能是跳跃，而且跳跃点至多可数。最后把前文的条件逐个减弱，给出边界反例。

!!! abstract "定理 6.1（单调函数的单侧极限与间断点）"
    设 $I$ 为区间，$f:I\to\mathbb{R}$ 单调递增（递减时对 $-f$ 讨论）。则对 $I$ 的每个内点 $x$，$f(x^-)$ 与 $f(x^+)$ 存在且有限，且 $f(x^-)\le f(x)\le f(x^+)$；进而 $f$ 的间断点都是跳跃点，且间断点集至多可数。

??? note "证明"
    **要证**：单侧极限存在、间断点必为跳跃点、跳跃点至多可数。

    **已知**：$f$ 单调递增；上确界原理；$\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密且可数。

    **第一步（左、右极限）**：固定内点 $x$。集合 $\{f(t):t\in I,\ t<x\}$ 以 $f(x)$ 为上界且非空，令 $A=\sup\{f(t):t<x\}\le f(x)$。任给 $\varepsilon>0$，取 $t_0<x$ 使 $f(t_0)>A-\varepsilon$；当 $t_0<t<x$ 时 $A-\varepsilon<f(t)\le A$，故 $f(x^-)=A$。对 $\{f(t):t>x\}$ 取下确界，同理得 $f(x^+)$ 存在且 $f(x^+)\ge f(x)$。

    **第二步（间断点即跳跃点）**：若 $f(x^-)=f(x^+)$，由 $f(x^-)\le f(x)\le f(x^+)$ 知三者相等，$x$ 不是间断点；故间断点必满足 $f(x^-)<f(x^+)$，即跳跃点。

    **第三步（至多可数）**：设 $E$ 为间断点集。对每个 $x\in E$，区间 $(f(x^-),f(x^+))$ 非空，取其中一有理数 $r(x)$。若 $x_1<x_2$ 都在 $E$ 中，任取 $t\in(x_1,x_2)$，则 $f(x_1^+)\le f(t)\le f(x_2^-)$，故 $r(x_1)<r(x_2)$；于是 $x\mapsto r(x)$ 是 $E$ 到 $\mathbb{Q}$ 的单射，$E$ 至多可数。

    **结论**：单调函数的间断点只能是可数多个跳跃点。$\square$

典型反例（去掉的条件写在句首）：

- 去掉连续性：$f(0)=1$、$f(x)=-x$（$0<x\le1$）在 $[0,1]$ 上除 $0$ 外连续，$f(0)f(1)<0$，但 $f$ 没有零点。
- 去掉闭性：$1/x$ 在 $(0,1)$ 上连续、单调，但不一致连续，也取不到上确界。
- 去掉有界性：$x^2$ 在 $[0,+\infty)$ 上连续，但不一致连续且无上界。

## 例题

!!! example "例 1.1（Dirichlet 函数与它的一个连续点）"
    设 $D(x)=1$ 当 $x$ 为有理数，$D(x)=0$ 当 $x$ 为无理数；再令 $f(x)=xD(x)$。证明 $D$ 在任何点都没有极限，并确定 $f$ 的连续点。

??? note "解答"
    **目标**：$D$ 在任何点都没有极限，$f$ 仅在 $0$ 连续。

    固定 $x_0$。由有理数与无理数在 $\mathbb{R}$ 中稠密（[实数理论](real-numbers.md)），可取有理数列 $q_n\to x_0$ 与无理数列 $r_n\to x_0$，且各项都不等于 $x_0$。则 $D(q_n)=1$、$D(r_n)=0$；若 $D$ 在 $x_0$ 有极限，由定理 1.1 它必须同时等于 $1$ 与 $0$，矛盾。故 $D$ 处处无极限，也处处不连续。

    又 $f(0)=0$，且 $|f(x)-f(0)|=|xD(x)|\le|x|\to0$，故 $f$ 在 $0$ 连续。若 $x_0\ne0$，仍取上述 $q_n,r_n$，则 $f(q_n)=q_n\to x_0$、$f(r_n)=0\to0$；两列像不趋于同一值，由定理 1.1，$f$ 在 $x_0$ 无极限。故 $f$ 只在 $0$ 连续。$\square$

!!! example "例 1.2（$\sin(1/x)$ 的上下极限与振幅）"
    求 $g(x)=\sin(1/x)$（$x\ne0$）当 $x\to0$ 时的上、下极限；并补充定义 $g(0)=0$ 后求 $g$ 在 $0$ 处的振幅。

??? note "解答"
    **解**：对任意 $\delta>0$，$x\mapsto1/x$ 把 $(0,\delta)$ 映到 $(1/\delta,+\infty)$，$\sin$ 在其中取遍 $[-1,1]$，故 $M_g(\delta)=1$、$m_g(\delta)=-1$，从而 $\limsup_{x\to0}g(x)=1$、$\liminf_{x\to0}g(x)=-1$，极限不存在。

    补充 $g(0)=0$ 后，对任意 $\delta>0$，取 $0<x_1<\delta$、$0<x_2<\delta$ 使 $g(x_1)=1$、$g(x_2)=-1$（例如 $x_1=1/(2n\pi+\pi/2)$、$x_2=1/(2n\pi-\pi/2)$，取 $n$ 充分大），则 $|g(x_1)-g(x_2)|=2$；又 $|g|\le1$，故 $\omega_g(0,\delta)=2$，从而 $\omega_g(0)=2\ne0$。由定理 3.1，$g$ 在 $0$ 间断。$\square$

## 习题

1. 用 Heine 定理证明 $\lim_{x\to0}1/x$ 不作为有限数存在；并指出定理 1.2 的 Cauchy 准则在这里怎样被破坏。
2. 设 $f$ 在 $(0,1)$ 上连续，且 $\lim_{x\to0^+}f(x)$ 与 $\lim_{x\to1^-}f(x)$ 都存在且有限。证明 $f$ 在 $(0,1)$ 上一致连续，并说明去掉其中一个极限存在的假设后结论失效。

??? note "习题答案"
    **1.** 取 $x_n=1/n$、$y_n=-1/n$，二者都趋于 $0$ 且不等于 $0$，而 $1/x_n=n\to+\infty$、$1/y_n=-n\to-\infty$。若 $\lim_{x\to0}1/x=A$ 为有限数，由定理 1.1 两列的函数值都应趋于 $A$，不可能同时趋于 $+\infty$ 与 $-\infty$。Cauchy 准则要求对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $0<|x_i|<\delta$（$i=1,2$）时 $|1/x_1-1/x_2|<\varepsilon$；取 $\varepsilon=1$，任给 $\delta>0$ 取 $n>1/\delta$，则 $x_1=1/n,x_2=-1/n$ 满足条件，而 $|1/x_1-1/x_2|=2n\ge1$，故 Cauchy 条件不成立。

    **2.** 令 $L_0=\lim_{x\to0^+}f(x)$、$L_1=\lim_{x\to1^-}f(x)$，补充定义 $f(0)=L_0$、$f(1)=L_1$，则 $f$ 在 $[0,1]$ 上连续。由定理 5.1，$f$ 在 $[0,1]$ 上一致连续，从而在 $(0,1)$ 上一致连续。若去掉 $\lim_{x\to0^+}f(x)$ 存在这一假设：$f(x)=1/x$ 在 $(0,1)$ 上连续且 $\lim_{x\to1^-}f(x)=1$，但取 $s_n=1/n$、$t_n=1/(n+1)$ 有 $|s_n-t_n|\to0$ 而 $|f(s_n)-f(t_n)|=1$，故不一致连续。

## 相关页面

- [连续与导数](../real-analysis/lebl-continuity-derivative.md)：函数极限、闭区间连续函数与一致连续的另一条展开路径。
- [迭代与混沌](iteration-chaos.md)：闭区间连续函数的介值与列紧性在迭代动力学中的应用。
- [本区索引](index.md)：本区页面分工与阅读顺序。

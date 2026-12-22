# 积分收敛定理：把极限搬进积分号

积分是求和的连续版本，函数列的极限则是分析里最自然的操作；两者能不能交换次序，是积分理论的核心问题。对 Riemann 积分，一致收敛就足够；对 Lebesgue 积分，条件可以弱到「几乎处处收敛 + 一个可积的控制函数」，但代价是必须加上某种整体控制。本页按「单调升到 Fatou，再由 Fatou 升到控制收敛」的顺序搭建这套工具，并说明一致可积为什么正好是控制收敛的精确边界。

!!! tip "前置与后续"
    - 前置：[测度的构造：从外测度到可测集](measure-construction.md) 给出可测集与可测函数；[测度与积分](measure-integral.md) 定义了非负可测函数的积分，本页从那里继续。
    - 后续：[乘积测度与重积分](product-measure.md) 用本页的控制收敛定理配合 Tonelli 定理换序重积分；[L^p 空间与 Fourier 变换](lp-fourier.md) 用控制收敛证明 $L^p$ 的完备性与 Fourier 变换的性质。

## 1. 三种收敛：逐点、依测度、平均

同一个函数列可以在完全不同的意义下收敛。逐点收敛关心每个点的值，依测度收敛关心「坏点集」的大小，$L^1$ 收敛关心平均误差。三者互不包含，但由 Riesz 定理串起来：依测度收敛的列总能抽出几乎处处收敛的子列。

!!! abstract "定义 1.1（几乎处处、依测度与 $L^1$ 收敛）"
    设 $f,f_k$ 是 $E$ 上几乎处处有限的可测函数。若存在零测集 $Z$，使 $x\notin Z$ 时 $f_k(x)\to f(x)$，称 $f_k$ **几乎处处收敛**于 $f$。若对任意 $\varepsilon>0$ 有 $m\big(\{x\in E:|f_k(x)-f(x)|>\varepsilon\}\big)\to0$，称 $f_k$ **依测度收敛**于 $f$。若 $\int_E|f_k-f|\,dx\to0$，称 $f_k$ 依 $L^1$ 收敛于 $f$。

依测度收敛是「分布意义」的收敛：它不指定哪些点收敛，只要求误差超过 $\varepsilon$ 的点集测度趋于零，因此对函数值在个别点上的修改完全不敏感。

!!! abstract "定理 1.1（几乎处处收敛加有限测度蕴含依测度收敛）"
    设 $m(E)<\infty$，$f_k$ 在 $E$ 上几乎处处收敛于几乎处处有限的 $f$。则 $f_k$ 依测度收敛于 $f$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$m(A_k)\to0$，其中 $A_k=\{x\in E:|f_j(x)-f(x)|>\varepsilon\ \text{对某个}\ j\ge k\}$。

    **第一步（单调下降）**：$A_k$ 递减，且 $\bigcap_k A_k$ 中的点满足「存在 $j_l\to\infty$ 使 $|f_{j_l}-f|>\varepsilon$」，这些点不收敛于 $f$，故 $\bigcap_k A_k$ 是零测集。

    **第二步（连续性）**：由 $m(E)<\infty$ 与测度的递减连续性，$m(A_k)\to m\big(\bigcap_k A_k\big)=0$。

    **第三步（坏点更小）**：$\{|f_k-f|>\varepsilon\}\subset A_k$，故其测度也趋于零。$\square$

定理 1.1 中 $m(E)<\infty$ 不能省：在 $\mathbb{R}$ 上 $f_k=\mathbf{1}_{(k,k+1)}$ 处处收敛于 $0$，但 $m(\{|f_k|>1/2\})=1$ 不趋于零。

!!! abstract "定理 1.2（Riesz 子列定理）"
    若 $f_k$ 在 $E$ 上依测度收敛于 $f$，则存在子列 $f_{k_j}$ 使 $f_{k_j}\to f$ 几乎处处。

??? note "证明"
    **要证**：抽出一个几乎处处收敛的子列。

    **第一步（选子列）**：取 $k_j$ 使 $m\big(\{|f_{k_j}-f|>1/j\}\big)<2^{-j}$。

    **第二步（Borel–Cantelli）**：令 $B_j=\{|f_{k_j}-f|>1/j\}$，则 $\sum_j m(B_j)<\infty$，故 $m\big(\limsup_j B_j\big)=0$。

    **第三步（逐点收敛）**：若 $x\notin\limsup_j B_j$，则 $x$ 只属于有限多个 $B_j$，即 $j$ 充分大时 $|f_{k_j}(x)-f(x)|\le1/j\to0$。$\square$

**三种收敛的关系**：$L^1$ 收敛由 Chebyshev 不等式推出依测度收敛，不需要有限测度；$m(E)<\infty$ 时几乎处处收敛推出依测度收敛（定理 1.1），而无限测度时不然（$\mathbf{1}_{(k,k+1)}$ 是反例）；依测度收敛由定理 1.2 可抽出几乎处处收敛的子列，但本身不蕴含几乎处处收敛。真正把三者接起来的是后面的一致可积性。

## 2. Levi 单调收敛定理

非负可测函数的积分定义为「非负简单函数渐升列的积分极限」，这个定义本身就把极限与积分绑在一起。Levi 定理把这件事反过来用：只要函数列本身渐升，就不必先造简单函数列，可以直接交换极限与积分。它是整套收敛定理的种子。

!!! abstract "定理 2.1（Levi 单调收敛定理）"
    设 $0\le f_1(x)\le f_2(x)\le\cdots$，$f_k$ 在 $E$ 上可测，且 $f_k(x)\to f(x)$（几乎处处）。则

    $$\int_E f_k\,dx\ \longrightarrow\ \int_E f\,dx.$$

??? note "证明"
    **要证**：$\lim_k\int_E f_k\ge\int_E f$，另一方向由 $f_k\le f$ 与单调性给出。

    **第一步（用简单函数从下方逼近）**：取 $0<c<1$ 与非负可测简单函数 $h\le f$，令 $E_k=\{x\in E:f_k(x)\ge c\,h(x)\}$。

    **第二步（$E_k$ 递增到 $E$）**：因 $f_k\uparrow f\ge h$，每点最终有 $f_k(x)\ge c\,h(x)$，故 $E_k\uparrow E$。

    **第三步（在 $E_k$ 上比较）**：$\int_E f_k\ge\int_{E_k}f_k\ge c\int_{E_k}h\to c\int_E h$，最后一步用积分的可数可加性与 $E_k\uparrow E$。

    **第四步（两次取上确界）**：先令 $c\to1$，再对一切 $h\le f$ 取上确界，得 $\lim_k\int_E f_k\ge\int_E f$。$\square$

!!! abstract "推论 2.2（逐项积分定理）"
    若 $f_k\ge0$ 在 $E$ 上可测，则 $\displaystyle\int_E\Big(\sum_{k=1}^{\infty}f_k\Big)dx=\sum_{k=1}^{\infty}\int_E f_k\,dx$。

??? note "证明"
    **要证**：部分和的积分收敛到和函数的积分。

    **第一步（部分和渐升）**：$S_K=\sum_{k\le K}f_k$ 非负、递增，且 $S_K\uparrow\sum_k f_k$。

    **第二步（用 Levi）**：$\int_E S_K\to\int_E\sum_k f_k$；而 $\int_E S_K=\sum_{k\le K}\int_E f_k$ 由积分的线性性给出。

    **第三步（取极限）**：右端随 $K$ 单调趋于级数之和，故等式成立。$\square$

对渐降列，结论要加可积性：若 $0\le f_k\downarrow f$ 且 $\int_E f_1<\infty$，则 $\int_E f_k\to\int_E f$；把 $f_1-f_k$ 用作渐升列即可。若 $\int_E f_1=\infty$，渐降列的积分可以一直等于 $\infty$，而极限函数的积分有限。

## 3. Fatou 引理

单调性一旦失去，等式就退化为不等式。Fatou 引理是能拿到的最强结论：极限函数的下极限的积分，不超过积分列的下极限。它最适合用来判断「极限函数是否可积」：只要积分列有界，极限函数就可积。

!!! abstract "定理 3.1（Fatou 引理）"
    若 $f_k\ge0$ 在 $E$ 上可测，则

    $$\int_E\liminf_{k\to\infty}f_k\,dx\ \le\ \liminf_{k\to\infty}\int_E f_k\,dx.$$

??? note "证明"
    **要证**：上述不等式。

    **第一步（造渐升列）**：令 $g_k(x)=\inf_{j\ge k}f_j(x)$，则 $0\le g_1\le g_2\le\cdots$，且 $g_k\uparrow\liminf_j f_j$。

    **第二步（用 Levi）**：$\int_E\liminf_j f_j=\lim_k\int_E g_k$。

    **第三步（$g_k\le f_k$）**：$\int_E g_k\le\int_E f_k$，故 $\lim_k\int_E g_k\le\liminf_k\int_E f_k$。$\square$

推论：若 $f_k\ge0$ 且 $\int_E f_k\le M$ 对一切 $k$ 成立，则 $\int_E\liminf_k f_k\le M$，即极限函数可积。不等号可能严格，例子见本页例 2.1。

## 4. 控制收敛定理

Fatou 引理对非负列给出不等式；对变号的列，只要有一个可积函数把整个列「罩住」，不等式就能升级为等式。这个可积函数称为控制函数，它同时管住了函数列的尾部与尖峰。

!!! abstract "定理 4.1（Lebesgue 控制收敛定理）"
    设 $f_k\in L(E)$，$f_k\to f$ 几乎处处，且存在 $F\in L(E)$ 使 $|f_k(x)|\le F(x)$（$k=1,2,\dots$，几乎处处）。则 $f\in L(E)$，且

    $$\lim_{k\to\infty}\int_E f_k\,dx=\int_E f\,dx,\qquad \lim_{k\to\infty}\int_E|f_k-f|\,dx=0.$$

??? note "证明"
    **要证**：$L^1$ 收敛，积分等式随之成立。

    **第一步（极限函数可积）**：$|f|\le F$ 几乎处处，故 $f\in L(E)$。

    **第二步（对 $2F-|f_k-f|$ 用 Fatou）**：这些函数非负可测，故

    $$\int_E 2F\,dx\le\liminf_k\int_E\big(2F-|f_k-f|\big)dx=\int_E 2F\,dx-\limsup_k\int_E|f_k-f|\,dx.$$

    **第三步（消去 $2F$）**：$\int_E2F<\infty$，故 $\limsup_k\int_E|f_k-f|=0$，即 $L^1$ 收敛。

    **第四步（积分等式）**：$\big|\int_E f_k-\int_E f\big|\le\int_E|f_k-f|\to0$。$\square$

注：定理同时给出了比「积分收敛」更强的结论 $\int_E|f_k-f|\to0$；反之，仅有积分收敛推不出 $L^1$ 收敛（除非函数列非负）。

!!! abstract "推论 4.2（有界收敛定理）"
    设 $m(E)<\infty$，$f_k$ 在 $E$ 上可测，$|f_k(x)|\le M$，且 $f_k\to f$ 几乎处处。则 $f\in L(E)$，$\int_E f_k\to\int_E f$。

??? note "证明"
    **要证**：用控制收敛定理。

    **第一步（常数是控制函数）**：$|f_k|\le M$ 且 $M\mathbf{1}_E$ 在有限测度集上可积：$\int_E M\,dx=M\,m(E)<\infty$。

    **第二步（套用定理 4.1）**：$f_k\to f$ 几乎处处，控制函数取 $F=M\mathbf{1}_E$，即得 $f\in L(E)$ 与积分收敛。$\square$

控制收敛定理的假设可以再弱：几乎处处收敛换成依测度收敛，结论仍然成立。

!!! abstract "定理 4.3（依测度收敛型控制收敛定理）"
    设 $f_k\in L(E)$，$f_k$ 依测度收敛于 $f$，且存在 $F\in L(E)$ 使 $|f_k|\le F$ 几乎处处。则 $f\in L(E)$，$\int_E f_k\to\int_E f$。

??? note "证明"
    **要证**：积分收敛，用反证法加 Riesz 子列。

    **第一步（反设）**：若不收敛，则存在 $\varepsilon>0$ 与子列 $f_{k_j}$，使 $\big|\int_E f_{k_j}-\int_E f\big|\ge\varepsilon$ 对一切 $j$ 成立。

    **第二步（抽几乎处处收敛的子列）**：子列仍依测度收敛于 $f$，由定理 1.2 可取更小的子列 $f_{k_{j_l}}$ 几乎处处收敛于 $f$。

    **第三步（用控制收敛）**：对这更小的子列用定理 4.1，得 $\int_E f_{k_{j_l}}\to\int_E f$，与第一步矛盾。$\square$

## 5. 一致可积与 Vitali 收敛定理

控制收敛定理要求一个共同的 $F$ 罩住所有 $f_k$。如果函数列的尖峰在移动，就不存在这样的 $F$：$f_k=k\mathbf{1}_{(0,1/k)}$ 是典型例子，它几乎处处收敛于 $0$，积分却恒为 $1$。一致可积性正是「尖峰不能逃逸」的精确说法，它把控制收敛定理的充分条件变成充要条件。

!!! abstract "定义 5.1（一致可积函数列）"
    设 $f_k\in L(E)$。若对任意 $\varepsilon>0$，存在非负函数 $g\in L(E)$，使

    $$\int_{\{x\in E:\ |f_k(x)|>g(x)\}}|f_k(x)|\,dx<\varepsilon\qquad(k=1,2,\dots),$$

则称 $\{f_k\}$ 在 $E$ 上**一致可积**。

等价刻画：$\sup_k\int_E|f_k|<\infty$，且对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $m(A)<\delta$ 时 $\int_A|f_k|<\varepsilon$ 对一切 $k$ 成立。第二条说函数列的积分「一致绝对连续」，它排除了尖峰集中在越来越小的集合上的情形。

!!! abstract "定理 5.1（Vitali 收敛定理）"
    设 $m(E)<\infty$，$f_k\in L(E)$，$f_k\to f$ 几乎处处，且 $\{f_k\}$ 一致可积。则 $f\in L(E)$，且 $\int_E|f_k-f|\to0$。反之，若 $\int_E|f_k-f|\to0$，则 $\{f_k\}$ 一致可积。

??? note "证明"
    **要证**：一致可积加几乎处处收敛蕴含 $L^1$ 收敛。

    **第一步（极限函数可积）**：由 Fatou 引理，$\int_E|f|\le\liminf_k\int_E|f_k|\le\sup_k\int_E|f_k|<\infty$。

    **第二步（一致绝对连续）**：由定义 5.1 的等价刻画，取 $\delta>0$，使 $m(A)<\delta$ 时 $\int_A|f_k|<\varepsilon$ 对一切 $k$ 成立；对 $f$ 用 Fatou 引理同样得 $\int_A|f|\le\varepsilon$。

    **第三步（Egorov 定理）**：因 $m(E)<\infty$，存在可测集 $A$，$m(E\setminus A)<\delta$，且 $f_k$ 在 $A$ 上一致收敛于 $f$。

    **第四步（拆开积分）**：$\int_E|f_k-f|\le\int_A|f_k-f|+2\varepsilon\le m(A)\sup_{x\in A}|f_k(x)-f(x)|+2\varepsilon\to2\varepsilon$，令 $\varepsilon\to0$ 即得。$\square$

于是在几乎处处收敛的前提下，有限测度集上的「一致可积」与「$L^1$ 收敛」等价。控制函数 $F$ 只是一致可积性的一个充分条件：若 $|f_k|\le F\in L(E)$，取 $g=F$ 即知 $\{f_k\}$ 一致可积。这说明定理 4.1 是定理 5.1 的特例，而定理 5.1 不能再改进。

## 例题

!!! example "例 2.1（Fatou 引理中的不等号可以严格）"
    在 $(0,1)$ 上令 $f_k=k\mathbf{1}_{(0,1/k)}$。求 $\liminf_k\int_0^1 f_k$ 与 $\int_0^1\liminf_k f_k$。

??? note "解答"
    **第一步（逐点极限）**：固定 $x\in(0,1)$，当 $k>1/x$ 时 $x\notin(0,1/k)$，故 $f_k(x)=0$；于是在 $(0,1)$ 上 $f_k\to0$ 处处成立，$\int_0^1\liminf_k f_k=0$。

    **第二步（积分值）**：$\int_0^1 f_k=k\cdot(1/k)=1$ 对一切 $k$ 成立，故 $\liminf_k\int_0^1 f_k=1$。

    **第三步（结论）**：$0<1$，不等号严格。原因是没有可积的控制函数：任何罩住一切 $f_k$ 的 $F$ 都要满足 $F(x)\ge k$ 对 $x<1/k$，从而 $\int F=\infty$。$\square$

!!! example "例 2.2（用控制收敛求极限）"
    设 $m(E)<\infty$，$f\in L(E)$ 且 $f(x)>0$（$x\in E$）。证明 $\displaystyle\lim_{k\to\infty}\int_E f(x)^{1/k}\,dx=m(E)$。

??? note "解答"
    **第一步（逐点极限）**：$f(x)>0$ 时 $f(x)^{1/k}\to1$，故被积函数几乎处处收敛于 $1$。

    **第二步（找控制函数）**：$f^{1/k}\le\max\{f,1\}\le f+1$，而 $f+1\in L(E)$，因为 $f\in L(E)$ 且 $m(E)<\infty$。

    **第三步（交换）**：由控制收敛定理，$\lim_k\int_E f^{1/k}=\int_E1=m(E)$。$\square$

!!! example "例 2.3（子列几乎处处收敛蕴含依测度收敛）"
    设 $m(E)<\infty$，$f_k$ 是 $E$ 上的可测函数。若每个子列 $f_{k_j}$ 中都有更小的子列在 $E$ 上几乎处处收敛于 $f$，证明 $f_k$ 依测度收敛于 $f$。

??? note "解答"
    **第一步（反设）**：若不然，则存在 $\varepsilon>0$、$\delta>0$ 与子列 $f_{k_j}$，使 $m(\{|f_{k_j}-f|>\varepsilon\})\ge\delta$ 对一切 $j$ 成立。

    **第二步（抽更小的子列）**：按假设，从 $f_{k_j}$ 中可取子列 $f_{k_{j_l}}$ 几乎处处收敛于 $f$。

    **第三步（用定理 1.1）**：$m(E)<\infty$ 时几乎处处收敛蕴含依测度收敛，故 $m(\{|f_{k_{j_l}}-f|>\varepsilon\})\to0$，与第一步的 $\ge\delta$ 矛盾。$\square$

## 习题

1. 设 $g\le f\le h$ 在 $E$ 上几乎处处成立，$g,h\in L(E)$，且 $\int_E(h-g)<\varepsilon$。证明 $f\in L(E)$ 且 $\big|\int_E f-\int_E g\big|\le\varepsilon$。
2. 设 $f_k\ge0$ 在 $E$ 上可测，$f_k\to0$ 几乎处处，且 $\int_E\max\{f_1,\dots,f_k\}\to0$。证明 $\int_E f_k\to0$。
3. 设 $f_k\ge0$ 在 $E$ 上可测且依测度收敛于 $f$。证明 $\int_E f\le\liminf_k\int_E f_k$。

??? note "习题答案"
    **1.** 由 $0\le f-g\le h-g$ 得 $\int_E(f-g)\le\int_E(h-g)<\varepsilon$，故 $f=g+(f-g)\in L(E)$；又 $\big|\int_E f-\int_E g\big|=\int_E(f-g)\le\varepsilon$。

    **2.** 对每个 $k$ 有 $0\le f_k\le\max\{f_1,\dots,f_k\}$，故 $0\le\int_E f_k\le\int_E\max\{f_1,\dots,f_k\}\to0$，夹逼即得。

    **3.** 若 $\liminf_k\int_E f_k=\infty$，结论显然。否则取子列 $f_{k_j}$ 使 $\int_E f_{k_j}\to\liminf_k\int_E f_k$；由 Riesz 定理，从该子列中再抽出几乎处处收敛于 $f$ 的更小子列 $f_{k_{j_l}}$。对非负列用 Fatou 引理，$\int_E f\le\liminf_l\int_E f_{k_{j_l}}=\liminf_k\int_E f_k$。

## 相关页面

- [测度的构造：从外测度到可测集](measure-construction.md)：本页用到的可测集、可测函数与测度的连续性都在那里建立。
- [测度与积分](measure-integral.md)：同一批结论在 Stein 路线下的紧凑叙述（非负函数积分、单调收敛、Fatou 与控制收敛，编号不同），本页按周民强的路线展开并补上 Vitali 与 Riesz 子列定理，两页可对照阅读。
- [乘积测度与重积分](product-measure.md)：用控制收敛定理与 Tonelli 定理证明 Fubini 定理，并处理截面测度。
- [L^p 空间与 Fourier 变换](lp-fourier.md)：把控制收敛用于 $L^p$ 范数与 Fourier 变换的连续性。
- [函数列与度量空间](lebl-function-sequences.md)：一致收敛、逐点收敛与 Cauchy 列的语言，本页把它们换成几乎处处与依测度收敛。

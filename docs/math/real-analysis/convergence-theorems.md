# 积分收敛定理：把极限搬进积分号

积分与极限交换次序是积分理论的核心问题：对 Riemann 积分，一致收敛已足够；对 Lebesgue 积分，条件可以弱到「几乎处处收敛 + 可积的控制函数」，但整体控制不能省。本页沿「三种收敛 → Levi 单调收敛 → Fatou 引理 → 控制收敛 → 一致可积与 Vitali」给出条件、折叠证明与边界反例；[测度与积分](measure-integral.md) 是同一批结论的紧凑路线，两页编号独立、并不一一对应，引用时须带页名。

!!! tip "前置与后续"
    - 前置：[测度的构造：从外测度到可测集](measure-construction.md) 的推论 3.3（测度连续性）与定理 6.1（可测函数封闭性）；[测度与积分](measure-integral.md) 的定义 3.2 与命题 3.1（积分及其单调性、线性）。
    - 后续：[乘积测度与重积分](product-measure.md) 用本页定理 2.1（Levi）与定理 4.1（控制收敛）处理重积分换序；[L^p 空间与 Fourier 变换](lp-fourier.md) 用控制收敛证明 $L^p$ 完备性与 Fourier 变换的连续性。

## 1. 三种收敛：几乎处处、依测度与平均

同一个函数列可以按不同标准收敛：几乎处处收敛只约束一个零测集之外的逐点行为，依测度收敛只约束坏点集的测度，$L^1$ 收敛约束平均误差。三者互不包含，却由 Riesz 子列定理接起来。

以下固定可测集 $E\subset\mathbb{R}$，$m$ 为 Lebesgue 测度，$\int_E f\,dx$ 为 Lebesgue 积分，$\mathbf{1}_A$ 为 $A$ 的示性函数；除特别说明外，$f_k,f$ 都在 $E$ 上可测且几乎处处有限。

!!! abstract "定义 1.1（几乎处处、依测度与 $L^1$ 收敛）"
    设 $f_k,f$ 是 $E$ 上几乎处处有限的可测函数。(i) 若存在零测集 $Z\subset E$，使 $x\in E\setminus Z$ 时 $f_k(x)\to f(x)$，则称 $f_k$ **几乎处处收敛**（almost everywhere convergence）于 $f$。(ii) 若对每个 $\varepsilon>0$ 有 $m(\{x\in E:|f_k(x)-f(x)|>\varepsilon\})\to0$，则称 $f_k$ **依测度收敛**（convergence in measure）于 $f$。(iii) 若 $\int_E|f_k-f|\,dx\to0$，则称 $f_k$ **依 $L^1$ 收敛**（convergence in $L^1$）于 $f$。

依测度收敛只关心坏点集的测度，对零测集上的修改不敏感；由 $\varepsilon\,m(\{|f_k-f|>\varepsilon\})\le\int_E|f_k-f|\,dx$ 得 $L^1$ 收敛推出依测度收敛，反向不成立。

!!! abstract "定理 1.1（几乎处处收敛加有限测度蕴含依测度收敛）"
    设 $E$ 可测，$m(E)<\infty$，$f_k,f$ 在 $E$ 上可测且几乎处处有限，$f_k\to f$ 几乎处处。则 $f_k$ 依测度收敛于 $f$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$，$m\big(\{x\in E:|f_k(x)-f(x)|>\varepsilon\}\big)\to0$。
    
    **已知**：定义 1.1；[测度的构造：从外测度到可测集](measure-construction.md) 的推论 3.3（递减列的测度连续性，需 $m(E)<\infty$）。
    
    **第一步（把尾部的坏点包起来）**：令 $A_k=\bigcup_{j\ge k}\{x\in E:|f_j(x)-f(x)|>\varepsilon\}$，则 $A_1\supset A_2\supset\cdots$，且 $\{|f_k-f|>\varepsilon\}\subset A_k$。
    
    **第二步（交集是零测集）**：若 $x\in\bigcap_kA_k$，则对每个 $k$ 有某个 $j\ge k$ 使 $|f_j(x)-f(x)|>\varepsilon$，故 $f_j(x)\not\to f(x)$；由几乎处处收敛，$\bigcap_kA_k$ 是零测集。
    
    **第三步（用递减连续性）**：由 $m(A_1)\le m(E)<\infty$ 与推论 3.3，$m(A_k)\to m(\bigcap_kA_k)=0$，故坏点集的测度也趋于零。
    
    **结论**：$f_k$ 依测度收敛于 $f$。$\square$

定理 1.1 中 $m(E)<\infty$ 不能省：在 $\mathbb{R}$ 上取 $f_k=\mathbf{1}_{(k,k+1)}$，则 $f_k\to0$ 几乎处处（事实上处处），而 $m(\{|f_k|>1/2\})=1$ 对一切 $k$ 成立，故 $f_k$ 不依测度收敛于 $0$。

!!! abstract "定理 1.2（Riesz 子列定理）"
    设 $f_k,f$ 在 $E$ 上可测且几乎处处有限，$f_k$ 依测度收敛于 $f$。则存在子列 $f_{k_j}$ 使 $f_{k_j}\to f$ 几乎处处。

??? note "证明"
    **要证**：抽出一个子列 $f_{k_j}$，使 $f_{k_j}\to f$ 几乎处处。
    
    **已知**：定义 1.1；[测度的构造：从外测度到可测集](measure-construction.md) 的推论 3.3（若 $\sum_jm(B_j)<\infty$，则 $m(\limsup_jB_j)=0$）。
    
    **第一步（选子列）**：归纳选取 $k_1<k_2<\cdots$，使 $B_j=\{x\in E:|f_{k_j}-f|>1/j\}$ 满足 $m(B_j)<2^{-j}$；存在性由依测度收敛与 $2^{-j}\to0$ 给出。
    
    **第二步（上极限为零测集）**：$\sum_jm(B_j)<\infty$，由推论 3.3 得 $m(\limsup_jB_j)=m\big(\bigcap_N\bigcup_{j\ge N}B_j\big)=0$。
    
    **第三步（在补集上逐点收敛）**：若 $x\notin\limsup_jB_j$，则 $j$ 充分大时 $x\notin B_j$，即 $|f_{k_j}(x)-f(x)|\le1/j\to0$。
    
    **结论**：$f_{k_j}\to f$ 几乎处处。$\square$

## 2. Levi 单调收敛定理与逐项积分

非负可测函数的积分用简单函数积分的上确界定义，而单调上升正是逼近它的标准方式。Levi 定理把极限与积分交换，是后面 Fatou 引理与控制收敛定理的出发点。

!!! abstract "定理 2.1（Levi 单调收敛定理）"
    设 $f_k,f$ 在 $E$ 上可测且几乎处处有限，$0\le f_1(x)\le f_2(x)\le\cdots$ 几乎处处成立，且 $f_k\to f$ 几乎处处。则
    
    $$\int_E f_k\,dx\longrightarrow\int_E f\,dx.$$

??? note "证明"
    **要证**：$\lim_k\int_Ef_k\,dx=\int_Ef\,dx$。
    
    **已知**：[测度与积分](measure-integral.md) 的定义 3.1（简单函数积分）、定义 3.2（非负可测函数积分及其单调性）；[测度的构造：从外测度到可测集](measure-construction.md) 的推论 3.3（递增列的测度连续性）。
    
    **第一步（一个方向）**：由 $f_k\le f$ 几乎处处与积分的单调性，$\int_Ef_k\,dx\le\int_Ef\,dx$，故 $\lim_k\int_Ef_k\,dx\le\int_Ef\,dx$。
    
    **第二步（用简单函数从下方逼近）**：任取 $0<c<1$ 与简单函数 $0\le h\le f$（几乎处处），令 $E_k=\{x\in E:f_k(x)\ge c\,h(x)\}$。由 $f_k\uparrow f\ge h$ 得 $E_1\subset E_2\subset\cdots$，且 $\bigcup_kE_k$ 与 $E$ 至多差一个零测集。
    
    **第三步（在 $E_k$ 上比较）**：由定义 3.2，$\int_Ef_k\ge\int_{E_k}f_k\ge c\int_{E_k}h$；写 $h=\sum_i a_i\mathbf{1}_{A_i}$（$A_i$ 两两不交），由定义 3.1 与推论 3.3，$\int_{E_k}h=\sum_i a_i m(A_i\cap E_k)\to\sum_i a_i m(A_i)=\int_Eh$。
    
    **第四步（两次取极限）**：令 $k\to\infty$ 得 $\lim_k\int_Ef_k\,dx\ge c\int_Eh$；先令 $c\uparrow1$，再对一切 $h\le f$ 取上确界，由定义 3.2 得 $\lim_k\int_Ef_k\,dx\ge\int_Ef\,dx$。
    
    **结论**：两侧不等式合起来给出 $\int_Ef_k\,dx\to\int_Ef\,dx$。$\square$

!!! abstract "推论 2.2（逐项积分定理）"
    设 $f_j\ge0$ 在 $E$ 上可测。则
    
    $$\int_E\Big(\sum_{j=1}^{\infty}f_j\Big)dx=\sum_{j=1}^{\infty}\int_Ef_j\,dx,$$
    
    两端可在 $[0,\infty]$ 中取 $\infty$。

??? note "证明"
    **要证**：上式在 $[0,\infty]$ 中成立。
    
    **已知**：定理 2.1；[测度与积分](measure-integral.md) 的命题 3.1（非负可测函数的积分线性）。
    
    **第一步（部分和渐升）**：令 $S_N=\sum_{j=1}^Nf_j$，则 $0\le S_1\le S_2\le\cdots$，且 $S_N\uparrow\sum_{j=1}^\infty f_j$。
    
    **第二步（用 Levi 与线性）**：由定理 2.1，$\int_ES_N\,dx\to\int_E\sum_jf_j\,dx$；由命题 3.1，$\int_ES_N\,dx=\sum_{j=1}^N\int_Ef_j\,dx$。
    
    **第三步（取极限）**：右端随 $N\to\infty$ 单调趋于 $\sum_j\int_Ef_j\,dx$，故等式成立。$\square$

递减情形有相应结论：若 $0\le f_{k+1}\le f_k$ 几乎处处、$f_k\to f$ 几乎处处且 $\int_Ef_1\,dx<\infty$，则对 $f_1-f_k$ 用定理 2.1 得 $\int_Ef_k\,dx\to\int_Ef\,dx$。条件 $\int_Ef_1<\infty$ 不能省：在 $\mathbb{R}$ 上取 $f_k=\mathbf{1}_{(k,\infty)}$，它递减到 $0$，而 $\int_{\mathbb{R}}f_k\,dx=\infty$。

## 3. Fatou 引理

没有单调性时，极限与积分交换只能得到不等式。Fatou 引理给出「极限函数下极限的积分不超过积分列的下极限」；它把积分列的有界性变成极限函数的可积性，是通向控制收敛的桥梁。

!!! abstract "定理 3.1（Fatou 引理）"
    设 $f_k$ 在 $E$ 上可测且 $f_k\ge0$。则
    
    $$\int_E\liminf_{k\to\infty}f_k\,dx\le\liminf_{k\to\infty}\int_Ef_k\,dx.$$

??? note "证明"
    **要证**：$\int_E\liminf_kf_k\,dx\le\liminf_k\int_Ef_k\,dx$。
    
    **已知**：定理 2.1；[测度与积分](measure-integral.md) 的命题 2.2（可测函数的下确界与极限可测）与定义 3.2（积分单调性）。
    
    **第一步（造渐升列）**：令 $g_k=\inf_{j\ge k}f_j$，则 $g_k$ 可测、$0\le g_1\le g_2\le\cdots$，且 $g_k\uparrow\liminf_jf_j$。
    
    **第二步（用 Levi）**：由定理 2.1，$\int_E\liminf_jf_j\,dx=\lim_k\int_Eg_k\,dx$。
    
    **第三步（比较）**：$j\ge k$ 时 $g_k\le f_j$，故 $\int_Eg_k\le\inf_{j\ge k}\int_Ef_j$；令 $k\to\infty$ 得 $\lim_k\int_Eg_k\le\liminf_j\int_Ef_j$。
    
    **结论**：Fatou 引理成立。$\square$

由 Fatou 引理，若 $f_k\ge0$ 可测且 $\int_Ef_k\,dx\le M<\infty$ 对一切 $k$ 成立，则 $\int_E\liminf_kf_k\,dx\le M$，故极限函数可积。不等号可以严格：在 $(0,1)$ 上取 $f_k=k\mathbf{1}_{(0,1/k)}$，则 $f_k\to0$ 几乎处处而 $\int_{(0,1)}f_k\,dx=1$，故 $0<1$。

## 4. 控制收敛定理

Fatou 引理对非负列只给不等式；对变号的列，只要能找到一个可积函数把整列同时罩住，不等式就升级为等式。这个函数称为控制函数，它同时压住函数列的尾部与尖峰。

按[测度与积分](measure-integral.md) 的定义 3.2，记 $L(E)=\{f:f\text{ 在 }E\text{ 上可测且 }\int_E|f|\,dx<\infty\}$，其中的函数称为**可积函数**。

!!! abstract "定理 4.1（Lebesgue 控制收敛定理）"
    设 $f_k,f$ 在 $E$ 上可测且几乎处处有限，$f_k\to f$ 几乎处处，且存在非负的 $F\in L(E)$ 使 $|f_k(x)|\le F(x)$ 对一切 $k$ 与几乎所有 $x\in E$ 成立。则 $f\in L(E)$，且
    
    $$\lim_{k\to\infty}\int_Ef_k\,dx=\int_Ef\,dx,\qquad\lim_{k\to\infty}\int_E|f_k-f|\,dx=0.$$

??? note "证明"
    **要证**：$\int_E|f_k-f|\,dx\to0$，从而积分等式也成立。
    
    **已知**：定理 3.1（Fatou）；[测度与积分](measure-integral.md) 的命题 2.2（极限可测）与命题 3.1（积分线性）；$|f_k|\le F$ 几乎处处与极限保序给出 $|f|\le F$ 几乎处处。
    
    **第一步（极限函数可积）**：由 $|f|\le F$ 几乎处处与积分的单调性，$f\in L(E)$，且 $\int_E2F\,dx<\infty$。
    
    **第二步（造非负列）**：$|f_k-f|\le|f_k|+|f|\le2F$ 几乎处处，故 $h_k=2F-|f_k-f|$ 非负可测。
    
    **第三步（用 Fatou）**：由定理 3.1 与命题 3.1，
    
    $$\int_E2F\,dx\le\liminf_k\int_Eh_k\,dx=\int_E2F\,dx-\limsup_k\int_E|f_k-f|\,dx.$$
    
    **第四步（消去 $2F$）**：$\int_E2F<\infty$，故 $\limsup_k\int_E|f_k-f|=0$，即 $\int_E|f_k-f|\,dx\to0$。
    
    **第五步（积分等式）**：由 $\big|\int_Ef_k-\int_Ef\big|\le\int_E|f_k-f|\to0$ 得 $\int_Ef_k\,dx\to\int_Ef\,dx$。
    
    **结论**：$f\in L(E)$，且 $L^1$ 收敛与积分收敛都成立。$\square$

控制函数不能去掉：前述尖峰列 $f_k=k\mathbf{1}_{(0,1/k)}$ 满足 $\int_{(0,1)}f_k\,dx=1$ 而 $f=0$，且若有 $|f_k|\le F\in L(E)$，则对几乎所有 $x\in(0,1)$ 取整数 $k>1/x$ 得 $F(x)\ge k>1/x$，从而 $\int_0^1F\,dx=\infty$，矛盾。

!!! abstract "推论 4.2（有界收敛定理）"
    设 $m(E)<\infty$，$f_k,f$ 在 $E$ 上可测且几乎处处有限，$f_k\to f$ 几乎处处，且存在常数 $M\ge0$ 使 $|f_k(x)|\le M$ 几乎处处对一切 $k$ 成立。则 $f\in L(E)$，且 $\int_Ef_k\,dx\to\int_Ef\,dx$（事实上 $\int_E|f_k-f|\,dx\to0$）。

??? note "证明"
    **要证**：$\int_E|f_k-f|\,dx\to0$。
    
    **已知**：定理 4.1；$m(E)<\infty$。
    
    **第一步（常数是控制函数）**：$|f_k|\le M$ 几乎处处，且 $\int_EM\,dx=M\,m(E)<\infty$，故 $M\mathbf{1}_E\in L(E)$。
    
    **第二步（套用定理 4.1）**：控制函数取 $F=M\mathbf{1}_E$，即得 $f\in L(E)$ 与 $\int_E|f_k-f|\,dx\to0$。$\square$

推论中 $m(E)<\infty$ 不能省：在 $\mathbb{R}$ 上取 $f_k=\mathbf{1}_{(k,k+1)}$，则 $|f_k|\le1$、$f_k\to0$ 几乎处处，但 $\int_{\mathbb{R}}f_k\,dx=1$。

## 5. 一致可积与 Vitali 收敛定理

控制收敛定理要求一个共同的 $F$ 罩住整列；如果尖峰在移动，就不存在这样的 $F$。一致可积性把「尖峰不能逃逸」写成尾部控制，使 $L^1$ 收敛的条件可以逐项检查。

!!! abstract "定义 5.1（一致可积函数列）"
    设 $f_k\in L(E)$。若对每个 $\varepsilon>0$，存在非负函数 $g\in L(E)$，使
    
    $$\int_{\{x\in E:|f_k(x)|>g(x)\}}|f_k(x)|\,dx<\varepsilon\qquad(k=1,2,\dots),$$
    
    则称 $\{f_k\}$ 在 $E$ 上**一致可积**（uniformly integrable）。

当 $m(E)<\infty$ 时，定义 5.1 等价于：$\sup_k\int_E|f_k|\,dx<\infty$，且对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $m(A)<\delta$ 时 $\int_A|f_k|\,dx<\varepsilon$ 对一切 $k$ 成立（必要性由 $g\in L(E)$ 的积分绝对连续性，充分性取足够大的常值 $g=M$ 并用 Chebyshev 不等式）。

!!! abstract "定理 5.1（Vitali 收敛定理）"
    设 $m(E)<\infty$，$f_k,f$ 在 $E$ 上可测且几乎处处有限，$f_k\in L(E)$，$f_k\to f$ 几乎处处，且 $\{f_k\}$ 一致可积。则 $f\in L(E)$，且
    
    $$\int_E|f_k-f|\,dx\to0.$$

??? note "证明"
    **要证**：在 $m(E)<\infty$、$f_k\to f$ 几乎处处且 $\{f_k\}$ 一致可积时，$\int_E|f_k-f|\,dx\to0$。
    
    **已知**：定义 5.1 及其在 $m(E)<\infty$ 时的等价刻画；定理 1.1（几乎处处收敛加有限测度推出依测度收敛）；定理 3.1（Fatou）。
    
    **第一步（极限函数可积）**：由等价刻画，$\sup_k\int_E|f_k|<\infty$；由定理 3.1，$\int_E|f|\le\liminf_k\int_E|f_k|<\infty$，故 $f\in L(E)$。
    
    **第二步（极限函数也有绝对连续性）**：给定 $\varepsilon>0$，取 $\delta>0$ 使 $m(A)<\delta$ 时 $\int_A|f_k|<\varepsilon$ 对一切 $k$ 成立；对非负列 $|f_k|\mathbf{1}_A$ 用定理 3.1 得 $\int_A|f|\le\varepsilon$。
    
    **第三步（依测度收敛）**：由定理 1.1，$f_k$ 依测度收敛于 $f$。
    
    **第四步（拆开积分）**：给定 $\varepsilon_0>0$，对 $\varepsilon=\varepsilon_0/3$ 取步骤二的 $\delta$，令 $\eta=\varepsilon_0/(3(m(E)+1))$，再取 $K$ 使 $k\ge K$ 时 $A_k=\{|f_k-f|>\eta\}$ 满足 $m(A_k)<\delta$。则 $k\ge K$ 时
    
    $$\int_E|f_k-f|\,dx\le\int_{A_k}|f_k|\,dx+\int_{A_k}|f|\,dx+\eta\,m(E)<\frac{2\varepsilon_0}{3}+\frac{\varepsilon_0}{3}=\varepsilon_0,$$
    
    **结论**：$\int_E|f_k-f|\,dx\to0$。$\square$

## 例题

!!! example "例 1（用控制收敛定理求极限）"
    求 $\displaystyle\lim_{n\to\infty}\int_0^n\Big(1-\frac xn\Big)^n dx$。

??? note "解答"
    **目标**：求极限，并验证可交换极限与积分。
    
    **第一步（写成固定区域上的积分）**：令 $f_n(x)=\mathbf{1}_{(0,n)}(x)\big(1-\frac xn\big)^n$（$x>0$），则 $\int_0^nf_n\,dx$ 与 $\int_0^\infty f_n\,dx$ 相等。
    
    **第二步（逐点极限）**：固定 $x>0$，$n>x$ 时 $(1-x/n)^n\to e^{-x}$，故 $f_n(x)\to e^{-x}$。
    
    **第三步（找控制函数）**：由 $1-t\le e^{-t}$，$0\le(1-x/n)^n\le e^{-x}$（$0<x<n$），故 $|f_n|\le e^{-x}$，而 $\int_0^\infty e^{-x}\,dx=1$。
    
    **第四步（交换）**：由定理 4.1，$\lim_n\int_0^nf_n\,dx=\int_0^\infty e^{-x}\,dx=1$。$\square$

!!! example "例 2（依测度收敛不蕴含几乎处处收敛）"
    在 $(0,1)$ 上依次作 $1,2,3,\dots$ 等分，把第 $j$ 层的 $j$ 个等长区间按从左到右全部列出，记为 $I_1,I_2,\dots$，令 $g_k=\mathbf{1}_{I_k}$。证明 $g_k$ 依测度收敛于 $0$，但不几乎处处收敛于 $0$。

??? note "解答"
    **目标**：验证两种收敛模式的区别。
    
    **第一步（依测度收敛）**：第 $j$ 层的区间长度都是 $1/j$，层号随 $k\to\infty$ 趋于无穷，故 $m(I_k)\to0$。对 $0<\varepsilon<1$，$\{g_k>\varepsilon\}=I_k$，故 $m(\{g_k>\varepsilon\})\to0$；对 $\varepsilon\ge1$ 坏集为空。
    
    **第二步（不逐点收敛）**：固定不是任何层分点的 $x\in(0,1)$，在每一层恰有一个区间含 $x$，故 $g_k(x)=1$ 对无穷多个 $k$ 成立；同一层其余区间给出 $g_k(x)=0$，故 $g_k(x)$ 不收敛。$\square$

## 习题

1. 设 $f_k\ge0$ 在 $E$ 上可测，$f_k\to f$ 几乎处处，且 $\int_Ef_k\,dx\to\int_Ef\,dx<\infty$。证明 $\int_E|f_k-f|\,dx\to0$。
2. 说明 Fatou 引理中非负性不能去掉：在 $(0,1)$ 上取适当的 $f_k$，使 $\int_{(0,1)}\liminf_kf_k\,dx\le\liminf_k\int_{(0,1)}f_k\,dx$ 不成立。

??? note "习题答案"
    **1.** 令 $g_k=f_k+f-|f_k-f|$，则 $g_k\ge0$，且 $g_k\to2f$ 几乎处处。由 Fatou 引理，$\int_E2f\le\liminf_k\int_Eg_k=\int_E2f-\limsup_k\int_E|f_k-f|$，而 $\int_Ef<\infty$，故 $\limsup_k\int_E|f_k-f|=0$，即 $\int_E|f_k-f|\to0$。

    **2.** 取 $f_k=-k\mathbf{1}_{(0,1/k)}$。固定 $x\in(0,1)$ 时 $k>1/x$ 后 $f_k(x)=0$，故 $\liminf_kf_k=0$ 几乎处处；而 $\int_{(0,1)}f_k\,dx=-k\cdot(1/k)=-1$，于是 $\int\liminf=0>-1=\liminf\int$，Fatou 不等式不成立。

## 相关页面

- [测度与积分](measure-integral.md)：同一批结论的紧凑路线；两页编号独立、并不一一对应（本页 Fatou 引理是定理 3.1，该页是推论 3.1），本页展开证明与条件边界。
- [乘积测度与重积分](product-measure.md)：用本页定理 2.1（Levi）与定理 4.1（控制收敛）证明 Tonelli/Fubini 换序并处理截面测度。
- [函数列与度量空间](lebl-function-sequences.md)：一致收敛与逐点收敛的语言；本页把模式换成几乎处处、依测度与 $L^1$。

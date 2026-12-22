# 赋范线性空间与 Banach 空间

度量空间只记录远近，分析中的函数空间却还要做加法与数乘。范数把线性运算与收敛编码成一个长度函数，完备的赋范线性空间称为 Banach 空间。本页先给出范数与等价范数的语言，再验证 $C[a,b]$ 与 $L^p[0,1]$ 的完备性，用范数等价划出有限维与无穷维的分界，最后把有界线性算子与算子范数算清楚。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的 Cauchy 列、完备化与列紧性，[测度与积分](../real-analysis/measure-integral.md) 的单调收敛定理与 Fatou 引理，[内积空间与谱定理](../linear-algebra/axler-inner-product.md) 的有限维内积与正交化。后续：[Hilbert 空间](hilbert.md) 在本页的范数与完备性上加入内积，[Banach 空间三大定理](banach-theorems.md) 以本页的完备性和算子空间为假设。

## 1. 范数与等价范数

度量空间只有远近，没有加法与数乘。把线性运算与收敛放进同一个长度函数，就得到范数：它诱导的距离自动平移不变，数乘按绝对值伸缩。

!!! abstract "定义 1.1（范数）"
    设 $X$ 是数域 $\mathbb{K}$（$\mathbb{R}$ 或 $\mathbb{C}$）上的线性空间。函数 $\|\cdot\|:X\to[0,\infty)$ 若满足

    (i) $\|x\|=0$ 当且仅当 $x=0$；

    (ii) $\|x+y\|\le\|x\|+\|y\|$ 对一切 $x,y\in X$ 成立；

    (iii) $\|\alpha x\|=|\alpha|\,\|x\|$ 对一切 $\alpha\in\mathbb{K}$、$x\in X$ 成立，

    则称 $\|\cdot\|$ 为 $X$ 上的**范数**，$(X,\|\cdot\|)$ 称为**赋范线性空间**。

典型例子有 $\mathbb{K}^n$ 上的 $\|x\|_p=(\sum_{i=1}^n|x_i|^p)^{1/p}$ 与 $\|x\|_\infty=\max_i|x_i|$、平方可和序列空间 $\ell^2$ 上的 $\|x\|_2=(\sum_{k=1}^\infty|x_k|^2)^{1/2}$、连续函数空间 $C[a,b]$ 上的一致范数 $\|u\|_\infty=\max_{t\in[a,b]}|u(t)|$，以及 $L^p[0,1]$ 上的 $\|u\|_p=(\int_0^1|u(t)|^p\,dt)^{1/p}$（$1\le p<\infty$）。

!!! abstract "定义 1.2（Banach 空间）"
    设 $(X,\|\cdot\|)$ 是赋范线性空间。若 $X$ 按距离 $d(x,y)=\|x-y\|$ 完备，则称 $X$ 为 **Banach 空间**。

完备性是范数而非底集的性质：同一个集合上换范数可能改变完备性。

!!! abstract "定义 1.3（等价范数）"
    设 $\|\cdot\|_1$ 与 $\|\cdot\|_2$ 是线性空间 $X$ 上的两个范数。若存在 $C_2\ge C_1>0$，使 $C_1\|x\|_1\le\|x\|_2\le C_2\|x\|_1$ 对一切 $x\in X$ 成立，则称两范数**等价**。

等价范数诱导相同的收敛列与 Cauchy 列，因此完备性相同。

## 2. 完备性：$C[a,b]$ 与 $L^p[0,1]$

一致范数直接控制每一点函数值，积分范数只控制平均意义下的误差。连续函数空间在一致范数下完备，而 $L^p$ 的完备性要把极限点补成几乎处处收敛的极限。下面把两种机制各证一次。

!!! abstract "定理 2.1（$C[a,b]$ 完备）"
    设 $[a,b]$ 为闭区间，$C[a,b]$ 为其中连续函数全体，配一致范数 $\|u\|_\infty=\max_{t\in[a,b]}|u(t)|$。则 $C[a,b]$ 是 Banach 空间。

??? note "证明"
    **要证**：$C[a,b]$ 中任一 $\|\cdot\|_\infty$-Cauchy 列在 $\|\cdot\|_\infty$ 下收敛到 $C[a,b]$ 中的函数。

    **已知**：$\mathbb{K}$ 完备；$|u(t)-v(t)|\le\|u-v\|_\infty$ 对每个 $t\in[a,b]$ 成立。

    **第一步（逐点极限）**：设 $\{u_n\}$ 为 Cauchy 列。固定 $t$，由 $|u_m(t)-u_n(t)|\le\|u_m-u_n\|_\infty$ 知 $\{u_n(t)\}$ 是 Cauchy 列，故收敛；令 $u(t)=\lim_n u_n(t)$。

    **第二步（一致收敛）**：给 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $\|u_m-u_n\|_\infty<\varepsilon/2$；固定 $m\ge N$ 与 $t$，令 $n\to\infty$ 得 $|u_m(t)-u(t)|\le\varepsilon/2$，对 $t$ 取上确界得 $\|u_m-u\|_\infty\le\varepsilon/2$。

    **第三步（极限连续）**：给 $\varepsilon>0$，取 $m$ 使 $\|u_m-u\|_\infty<\varepsilon/3$；由 $u_m$ 在 $t$ 连续取 $\delta>0$，使 $|s-t|<\delta$ 时 $|u_m(s)-u_m(t)|<\varepsilon/3$，于是 $|u(s)-u(t)|<\varepsilon$。

    **结论**：$u\in C[a,b]$ 且 $\|u_m-u\|_\infty\to0$，故 $C[a,b]$ 完备。$\square$

$L^p[0,1]$（$1\le p<\infty$）是 $[0,1]$ 上 $p$ 次 Lebesgue 可积函数（几乎处处相等视为同一函数）全体，配范数 $\|u\|_p=(\int_0^1|u(t)|^p\,dt)^{1/p}$。

!!! abstract "定理 2.2（Riesz–Fischer：$L^p[0,1]$ 完备）"
    设 $1\le p<\infty$。则 $L^p[0,1]$ 配范数 $\|u\|_p$ 是 Banach 空间。

??? note "证明"
    **要证**：$L^p[0,1]$ 中任一 $\|\cdot\|_p$-Cauchy 列有 $L^p[0,1]$ 极限。

    **已知**：单调收敛定理与 Fatou 引理；Minkowski 不等式使 $L^p[0,1]$ 成为赋范空间。

    **第一步（抽取快子列）**：取子列 $\{u_{n_k}\}$ 使 $\|u_{n_{k+1}}-u_{n_k}\|_p\le2^{-k}$。令 $g_N=\sum_{k=1}^N|u_{n_{k+1}}-u_{n_k}|$，由 Minkowski 不等式 $\|g_N\|_p\le\sum_{k=1}^N2^{-k}\le1$；$g_N\uparrow g$，由单调收敛定理得 $\|g\|_p\le1$，特别地 $g<\infty$ 几乎处处。

    **第二步（几乎处处极限）**：$g<\infty$ 几乎处处说明级数 $\sum_k(u_{n_{k+1}}-u_{n_k})$ 几乎处处绝对收敛，故 $\{u_{n_k}\}$ 几乎处处收敛；令 $u=\lim_k u_{n_k}$，则 $u$ 可测。

    **第三步（$L^p$ 收敛）**：对 $j>k$ 有 $\|u_{n_k}-u_{n_j}\|_p\le\sum_{i=k}^{j-1}2^{-i}\le2^{-(k-1)}$，由 Fatou 引理

    $$\|u_{n_k}-u\|_p^p\le\liminf_{j\to\infty}\|u_{n_k}-u_{n_j}\|_p^p\le2^{-p(k-1)},$$

    故 $\|u_{n_k}-u\|_p\le2^{-(k-1)}\to0$，且 $u=(u-u_{n_k})+u_{n_k}\in L^p[0,1]$。

    **第四步（整列收敛）**：给 $\varepsilon>0$，由 Cauchy 性取 $N$ 使 $m,n\ge N$ 时 $\|u_m-u_n\|_p<\varepsilon/2$；由上一步取子列指标 $n_j\ge N$ 且 $\|u_{n_j}-u\|_p<\varepsilon/2$，则 $m\ge N$ 时 $\|u_m-u\|_p<\varepsilon$。

    **结论**：$L^p[0,1]$ 完备。$\square$

证明的关键是绝对收敛的级数必收敛；一致范数控制点值，$p$-范数控制积分平均，两种完备性由此分工。

## 3. 有限维与无穷维

在 $\mathbb{K}^n$ 中换范数只改变单位球形状，不改变收敛。有限维时单位球面紧，连续函数在其上取到正的最小值，这个最小值就是两个范数之比；无穷维时单位球面一般不再列紧（相对紧），范数也就可能不等价。

!!! abstract "定理 3.1（有限维空间上的范数等价）"
    设 $X$ 是 $n$ 维（$n\ge1$）线性空间，$\|\cdot\|_1$ 与 $\|\cdot\|_2$ 是 $X$ 上的范数。则两范数等价，即存在 $C_2\ge C_1>0$ 使 $C_1\|x\|_1\le\|x\|_2\le C_2\|x\|_1$ 对一切 $x\in X$ 成立。

??? note "证明"
    **要证**：两范数都等价于坐标范数 $|\xi|=(\sum_i|\xi_i|^2)^{1/2}$，再由传递性得证。

    **已知**：取基 $e_1,\dots,e_n$，$x=\sum_i\xi_ie_i$ 与坐标 $\xi\in\mathbb{K}^n$ 一一对应；$\mathbb{K}^n$ 的单位球面 $\Sigma=\{\xi:|\xi|=1\}$ 紧；范数连续且齐次。

    **第一步（范数是坐标的连续函数）**：令 $p(\xi)=\|\sum_i\xi_ie_i\|_2$。由三角不等式与 Cauchy–Schwarz 不等式

    $$|p(\xi)-p(\eta)|\le\Big\|\sum_i(\xi_i-\eta_i)e_i\Big\|_2\le|\xi-\eta|\Big(\sum_i\|e_i\|_2^2\Big)^{1/2},$$

    故 $p$ 在紧集 $\Sigma$ 上取到最小值 $C_1\ge0$ 与最大值 $C_2$。

    **第二步（最小值是正的）**：若 $C_1=0$，则存在 $\xi^*\in\Sigma$ 使 $p(\xi^*)=0$，即 $\sum_i\xi_i^*e_i=0$；由 $e_1,\dots,e_n$ 线性无关得 $\xi^*=0$，与 $|\xi^*|=1$ 矛盾，故 $C_1>0$，从而 $C_2\ge C_1>0$。

    **第三步（齐次性推向全空间）**：对 $x\ne0$ 有 $\xi\ne0$，由齐次性 $p(\xi)=|\xi|\,p(\xi/|\xi|)$ 与 $\xi/|\xi|\in\Sigma$ 得 $C_1|\xi|\le p(\xi)\le C_2|\xi|$。同法对 $\|\cdot\|_1$ 得它与坐标范数等价，故两范数等价。

    **结论**：有限维空间上任意两个范数等价。$\square$

因此有限维空间上的收敛就是坐标收敛，换范数不会改变。于是有限维子空间与 $\mathbb{K}^n$ 同构，完备且在所在空间中闭。

!!! abstract "引理 3.1（Riesz 引理）"
    设 $X_0$ 是赋范空间 $X$ 的真闭子空间，$0<\varepsilon<1$。则存在 $y\in X$，$\|y\|=1$，使 $\|y-x\|\ge1-\varepsilon$ 对一切 $x\in X_0$ 成立。

??? note "证明"
    **要证**：能从 $X\setminus X_0$ 造出与 $X_0$ 距离任意接近 $1$ 的单位向量。

    **已知**：$X_0$ 真且闭，故任取 $y_0\notin X_0$ 有 $d=\inf_{x\in X_0}\|y_0-x\|>0$。

    **第一步（取近点并归一）**：给 $\eta>0$，取下确界的近点 $x_0\in X_0$ 使 $d\le\|y_0-x_0\|<d+\eta$，令 $y=(y_0-x_0)/\|y_0-x_0\|$，则 $\|y\|=1$。

    **第二步（估距离）**：对 $x\in X_0$，点 $x'=x_0+\|y_0-x_0\|x$ 属于 $X_0$，于是

    $$\|y-x\|=\frac{\|y_0-x_0-\|y_0-x_0\|x\|}{\|y_0-x_0\|}=\frac{\|y_0-x'\|}{\|y_0-x_0\|}\ge\frac{d}{d+\eta}.$$

    **第三步（选 $\eta$）**：令 $\eta=d\varepsilon/(1-\varepsilon)$，则 $d/(d+\eta)=1-\varepsilon$。

    **结论**：该 $y$ 满足 $\|y\|=1$ 且与 $X_0$ 的距离不小于 $1-\varepsilon$。$\square$

!!! abstract "定理 3.2（单位球面列紧当且仅当有限维）"
    赋范空间 $X$ 有限维，当且仅当其单位球面 $S_X=\{x\in X:\|x\|=1\}$ 列紧。

??? note "证明"
    **要证**：有限维时 $S_X$ 列紧；$S_X$ 列紧时 $X$ 必有限维。

    **已知**：定理 3.1；引理 3.1；$\mathbb{K}^n$ 的单位球面紧。

    **第一步（有限维）**：当 $\dim X=n$ 时，由定理 3.1，$S_X$ 与 $\mathbb{K}^n$ 的单位球面同胚，后者紧，紧度量空间中任一序列有收敛子列，故 $S_X$ 列紧。

    **第二步（无穷维逐次选点）**：设 $X$ 无穷维。任取 $x_1\in S_X$；若已取线性无关的 $x_1,\dots,x_n\in S_X$，令 $M_n=\operatorname{span}\{x_1,\dots,x_n\}$。由定理 3.1，$M_n$ 与 $\mathbb{K}^n$ 同构，故完备，从而在 $X$ 中闭；又 $M_n\ne X$，由引理 3.1（取 $\varepsilon=1/2$）得 $x_{n+1}\in S_X$，使 $\|x_{n+1}-x\|\ge1/2$ 对一切 $x\in M_n$ 成立。由 $x_{n+1}\notin M_n$ 知 $x_1,\dots,x_{n+1}$ 线性无关。

    **第三步（无 Cauchy 子列）**：如此得 $\{x_n\}\subset S_X$，且 $m<n$ 时 $\|x_n-x_m\|\ge1/2$，故任何子列都不是 Cauchy 列，$S_X$ 不列紧。

    **结论**：$S_X$ 列紧与 $X$ 有限维等价。$\square$

$\ell^2$ 的标准基 $e_k$（第 $k$ 位为 $1$、其余为 $0$）满足 $\|e_k\|_2=1$、$\|e_k-e_j\|_2=\sqrt2$（$k\ne j$），单位球面上有无限个互相隔开的点，任何子列都不收敛；Riesz 引理把这一现象提升为每个无穷维空间的结论。

## 4. 有界线性算子与算子范数

线性算子把线性结构与收敛放在一起时，连续性可以化成一个可检验的条件：有界集被压成有界集。无穷维中线性算子不一定连续，必须单独验证；有界性因此成为算子的分类标准，算子范数就是这个界的最小值。

!!! abstract "定义 4.1（线性算子与线性泛函）"
    设 $X,Y$ 是线性空间，$D(T)\subset X$ 是线性子空间，$T:D(T)\to Y$。若 $T(\alpha x+\beta y)=\alpha Tx+\beta Ty$ 对一切 $x,y\in D(T)$ 与 $\alpha,\beta\in\mathbb{K}$ 成立，则称 $T$ 为**线性算子**，$D(T)$ 为定义域，$R(T)=T(D(T))$ 为值域。当 $Y=\mathbb{K}$ 时称 $T$ 为**线性泛函**。

!!! abstract "定义 4.2（连续与有界）"
    设 $X,Y$ 是赋范空间（范数都记作 $\|\cdot\|$），$T:D(T)\to Y$ 是线性算子。若 $x_n\in D(T)$、$x_n\to x_0\in D(T)$ 时必有 $Tx_n\to Tx_0$，则称 $T$ 在 $x_0$ 处**连续**。若存在 $M\ge0$ 使 $\|Tx\|\le M\|x\|$ 对一切 $x\in D(T)$ 成立，则称 $T$ **有界**。

!!! abstract "定理 4.1（连续与有界等价）"
    设 $X,Y$ 是赋范空间，$T:X\to Y$ 是线性算子。则下列条件等价：

    (i) $T$ 在原点连续；

    (ii) $T$ 在 $X$ 上处处连续；

    (iii) $T$ 有界。

??? note "证明"
    **要证**：三个条件互相推出。

    **已知**：$T$ 线性，$T0=0$。

    **第一步（(i) 推出 (ii)）**：设 $T$ 在原点连续，取 $x_0\in X$ 与 $x_n\to x_0$。则 $x_n-x_0\to0$，故 $T(x_n-x_0)\to0$，由线性得 $Tx_n-Tx_0=T(x_n-x_0)\to0$。

    **第二步（(ii) 推出 (iii)）**：若 $T$ 无界，则对每个 $n$ 存在 $x_n\ne0$ 使 $\|Tx_n\|>n\|x_n\|$。令 $y_n=x_n/(n\|x_n\|)$，则 $\|y_n\|=1/n\to0$ 而 $\|Ty_n\|>1$，与 $T$ 在原点连续矛盾。

    **第三步（(iii) 推出 (i)）**：若 $\|Tx\|\le M\|x\|$ 且 $x_n\to0$，则 $\|Tx_n\|\le M\|x_n\|\to0$。

    **结论**：三个条件等价。$\square$

有限维空间上的线性算子自动有界（定理 3.1），无穷维空间上则必须单独验证有界性。

!!! abstract "定义 4.3（算子范数）"
    设 $X,Y$ 是赋范空间，$T:X\to Y$ 是有界线性算子。称

    $$\|T\|=\sup_{\|x\|\le1}\|Tx\|=\sup_{x\ne0}\frac{\|Tx\|}{\|x\|}$$

    为 $T$ 的**算子范数**；它是使 $\|Tx\|\le M\|x\|$ 对一切 $x$ 成立的最小 $M\ge0$，故 $\|Tx\|\le\|T\|\,\|x\|$。

计算算子范数时先用不等式给出上界，再取一列 $\|x\|=1$ 的向量使比值逼近上界。对可复合的有界算子 $A,B$ 有 $\|AB\|\le\|A\|\,\|B\|$。

## 5. 算子空间与共轭空间

把算子当作向量：加法与数乘逐点定义，范数用算子范数。目标空间完备时，算子空间本身也完备，于是算子列的极限有意义；取目标空间为 $\mathbb{K}$ 就得到 $X$ 的共轭空间。

!!! abstract "定义 5.1（有界线性算子空间与共轭空间）"
    设 $X,Y$ 是赋范空间。记 $\mathcal{B}(X,Y)$ 为一切由 $X$ 到 $Y$ 的有界线性算子全体，配逐点线性运算 $(\alpha T_1+\beta T_2)x=\alpha T_1x+\beta T_2x$ 与算子范数。记 $\mathcal{B}(X)=\mathcal{B}(X,X)$、$X^*=\mathcal{B}(X,\mathbb{K})$，称 $X^*$ 为 $X$ 的**共轭空间**（对偶空间）。

!!! abstract "定理 5.1（$\mathcal{B}(X,Y)$ 完备）"
    设 $X$ 是赋范空间，$Y$ 是 Banach 空间。则 $\mathcal{B}(X,Y)$ 按算子范数是 Banach 空间。

??? note "证明"
    **要证**：$\mathcal{B}(X,Y)$ 中任一算子 Cauchy 列在算子范数下收敛到有界线性算子。

    **已知**：$Y$ 完备；$\|Tx\|\le\|T\|\,\|x\|$ 与算子范数的三角不等式。

    **第一步（逐点造极限）**：设 $\{T_n\}$ 是 Cauchy 列。对每个 $x\in X$，$\|T_mx-T_nx\|\le\|T_m-T_n\|\,\|x\|\to0$（$m,n\to\infty$），故 $\{T_nx\}$ 是 $Y$ 中的 Cauchy 列；由 $Y$ 完备令 $Tx=\lim_nT_nx$。

    **第二步（线性与有界）**：由 $T_n$ 线性与极限的唯一性，$T$ 线性。给 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $\|T_m-T_n\|<\varepsilon$；固定 $n\ge N$、$x\in X$ 并令 $m\to\infty$ 得 $\|T_nx-Tx\|\le\varepsilon\|x\|$，故 $\|Tx\|\le(\|T_n\|+\varepsilon)\|x\|$，$T$ 有界。

    **第三步（算子范数收敛）**：上面的估计对一切 $\|x\|\le1$ 成立，故 $n\ge N$ 时 $\|T_n-T\|\le\varepsilon$，即 $\|T_n-T\|\to0$。

    **结论**：$\mathcal{B}(X,Y)$ 完备；特别地 $X^*$ 总是 Banach 空间，即使 $X$ 不完备。$\square$

算子列有两种收敛：$\|T_n-T\|\to0$（一致收敛）与 $T_nx\to Tx$ 对每个 $x$（强收敛），后者弱得多。下一知识点 [Banach 空间三大定理](banach-theorems.md) 会把逐点有界升级为一致有界，完备性正是其中的关键假设。

## 例题

!!! example "例 6.1（连续函数空间上积分泛函的范数）"
    在 $C[0,1]$（一致范数）上定义 $f(x)=\int_0^1 t x(t)\,dt$。证明 $f\in(C[0,1])^*$ 且 $\|f\|=1/2$。

??? note "解答"
    对 $x\in C[0,1]$，

    $$|f(x)|\le\int_0^1 t|x(t)|\,dt\le\|x\|_\infty\int_0^1 t\,dt=\frac12\|x\|_\infty,$$

    故 $f$ 有界且 $\|f\|\le1/2$。取 $x\equiv1$，则 $\|x\|_\infty=1$ 且 $f(x)=1/2$，故 $\|f\|\ge1/2$。合得 $\|f\|=1/2$。$\square$

!!! example "例 6.2（$C[0,1]$ 上积分范数不完备）"
    在 $C[0,1]$ 上令 $\|u\|_1=\int_0^1|u(t)|\,dt$。证明 $C[0,1]$ 按 $\|\cdot\|_1$ 不完备，并说明它与一致范数 $\|\cdot\|_\infty$ 不等价。

??? note "解答"
    对 $n\ge2$，令

    $$u_n(t)=\begin{cases}0,&0\le t\le\frac12,\\ n(t-\frac12),&\frac12<t<\frac12+\frac1n,\\1,&\frac12+\frac1n\le t\le1.\end{cases}$$

    每个 $u_n\in C[0,1]$。若 $m<n$，则 $u_m$ 与 $u_n$ 只在 $[\frac12,\frac12+\frac1n]$ 上可能不同，且差的绝对值不超过 $1$，故 $\|u_m-u_n\|_1\le1/n\to0$（$m,n\to\infty$），所以 $\{u_n\}$ 是 $\|\cdot\|_1$-Cauchy 列。

    若存在 $u\in C[0,1]$ 使 $\|u_n-u\|_1\to0$：在 $[0,\frac12]$ 上 $u_n=0$，故 $\int_0^{1/2}|u|=0$，由连续性得 $u=0$ 于 $[0,\frac12]$；对任意 $\delta>0$，当 $n$ 充分大时 $u_n=1$ 于 $[\frac12+\delta,1]$，故 $\int_{1/2+\delta}^1|1-u|=0$，由连续性得 $u=1$ 于 $[\frac12+\delta,1]$。令 $\delta\downarrow0$ 得 $u(1/2)=1$，与 $u(1/2)=0$ 矛盾，故 $\{u_n\}$ 在 $C[0,1]$ 中没有 $\|\cdot\|_1$ 极限。

    若 $\|\cdot\|_1$ 与 $\|\cdot\|_\infty$ 等价，则等价范数有相同的 Cauchy 列与收敛列，完备性应相同；但 $C[0,1]$ 按 $\|\cdot\|_\infty$ 完备（定理 2.1），按 $\|\cdot\|_1$ 不完备，矛盾。这个反例说明定理 3.1 的有限维假设不能去掉。$\square$

## 习题

1. 在 $\ell^2$ 上定义右推移 $S$：$(Sx)_1=0$，$(Sx)_{k+1}=x_k$（$k\ge1$）。证明 $S\in\mathcal{B}(\ell^2)$ 且 $\|S\|=1$。
2. 设 $X$ 是赋范空间。证明：$X$ 是 Banach 空间，当且仅当对任意 $\{x_n\}\subset X$，$\sum_{n=1}^\infty\|x_n\|<\infty$ 必推出级数 $\sum_{n=1}^\infty x_n$ 在 $X$ 中收敛。
3. 在 $L^2[0,1]$ 上令 $N_1(u)=\|u\|_2$，$N_2(u)=(\int_0^1(1+t)|u(t)|^2\,dt)^{1/2}$。已知 $N_1,N_2$ 都是范数，证明它们等价，并求最优常数。

??? note "习题答案"
    **1.** 由定义 $\|Sx\|_2^2=\sum_{k\ge1}|x_k|^2=\|x\|_2^2$，故 $S$ 是等距线性算子，$\|Sx\|_2=\|x\|_2$。于是 $S$ 有界且 $\|S\|\le1$；取 $x=e_1$，$\|x\|_2=1$ 且 $\|Sx\|_2=1$，故 $\|S\|\ge1$，从而 $\|S\|=1$。

    **2.**（$\Rightarrow$）设 $X$ 完备且 $\sum_n\|x_n\|<\infty$。部分和 $s_m=\sum_{n=1}^m x_n$ 满足 $\|s_q-s_p\|\le\sum_{n=p+1}^q\|x_n\|\to0$（$p,q\to\infty$），故 $\{s_m\}$ 是 Cauchy 列，由完备性收敛。（$\Leftarrow$）设 $\{x_n\}$ 是 $X$ 中的 Cauchy 列；取子列使 $\|x_{n_{k+1}}-x_{n_k}\|\le2^{-k}$。则 $\sum_k\|x_{n_{k+1}}-x_{n_k}\|<\infty$，故 $\sum_k(x_{n_{k+1}}-x_{n_k})$ 的部分和 $x_{n_{m+1}}-x_{n_1}$ 收敛，于是子列 $\{x_{n_k}\}$ 收敛；Cauchy 列有收敛子列则整列收敛。

    **3.** 对 $0\le t\le1$ 有 $1\le1+t\le2$，故 $N_1(u)^2\le N_2(u)^2\le2N_1(u)^2$，即 $N_1(u)\le N_2(u)\le\sqrt2\,N_1(u)$。两常数最优：取 $u_n(t)=t^n$，则

    $$\frac{N_2(u_n)^2}{N_1(u_n)^2}=1+\frac{\int_0^1t^{2n+1}\,dt}{\int_0^1t^{2n}\,dt}=1+\frac{2n+1}{2n+2}\to2,$$

    取 $v_n(t)=(1-t)^n$ 类似得比值 $\to1$；故 $1$ 与 $\sqrt2$ 都不可改进。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——Cauchy 列、完备化与列紧性，本页把它们搬到赋范空间。
- 先修：[度量空间上的连续函数](../analysis/metric-spaces.md)——范数诱导的距离与连续性，是算子连续性的原型。
- 延伸：[Hilbert 空间](hilbert.md)——范数由内积诱导的特殊 Banach 空间。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——以本页完备性为假设的纲推理与开映射。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——$X^*$ 与弱收敛的系统讨论。
- 延伸：[紧算子与谱](spectral.md)——Riesz 引理和算子空间的完备性在此用于谱理论。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——Riesz–Fischer 的完整证明与 $L^2$ 上的 Plancherel 定理。
- 延伸：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)——有限维的算子范数与条件数。
- 上级：[数学](../index.md)。

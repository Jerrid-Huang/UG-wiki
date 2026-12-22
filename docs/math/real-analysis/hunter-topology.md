# R 的拓扑与连续函数

实数轴上的「靠近」原本由绝对值 $|x-y|$ 度量。本页把这一度量改写成集合语言：先建立开集、闭集与聚点，再证明紧性的序列刻画与 Heine–Borel 定理、连通集恰是区间，最后把连续定义为保持邻域（等价地保持开集原像）的映射，并用紧性与连通性推出最值定理、介值定理与一致连续性。它可与[连续与导数](lebl-continuity-derivative.md) 并行阅读：后者按 $\varepsilon$-$\delta$ 语言展开具体计算，本页侧重拓扑刻画及其整体推论。

!!! tip "前置与后续"
    - 前置：[实数、序列与级数](lebl-reals-sequences.md) 的确界原理、数列极限与 Bolzano–Weierstrass 定理。
    - 后续：[连续与导数](lebl-continuity-derivative.md) 用本页的连续与一致连续定义展开导数与中值定理。

## 1. 开集、闭集与邻域

开集只声明每个点周围有一小段整段留在集合内，不涉及极限；闭集则用补集来定义。两者对并、交的封闭性并不对称，这个不对称在后面每一节都会出现。

!!! abstract "定义 1.1（开集）"
    设 $G\subset\mathbb{R}$。若对每个 $x\in G$ 都存在 $\delta>0$ 使

    $$(x-\delta,x+\delta)\subset G,$$

    则称 $G$ 为**开集**（open set），$\delta$ 可依赖于 $x$；区间 $(x-\delta,x+\delta)$ 称为 $x$ 的 **$\delta$-邻域**（neighborhood）。开区间、$\varnothing$ 与 $\mathbb{R}$ 都是开集。

!!! abstract "定义 1.2（闭集）"
    若 $F\subset\mathbb{R}$ 的补集 $F^{c}=\mathbb{R}\setminus F$ 是开集，则称 $F$ 为**闭集**（closed set）。闭区间 $[a,b]$、$(-\infty,b]$、$[a,\infty)$ 都是闭集；半开区间 $(0,1]$ 既不开（$1$ 的任何邻域都跑出集合），也不闭（$1/n\in(0,1]$ 却收敛到 $0\notin(0,1]$）。

!!! abstract "命题 1.1（开集对并、交的封闭性）"
    任意多个开集的并是开集；有限多个开集的交是开集。

??? note "证明"
    **要证**：若 $\{G_i\}_{i\in I}$ 是开集族，则 $\bigcup_{i\in I}G_i$ 开；若 $G_1,\dots,G_n$ 开，则 $\bigcap_{k=1}^{n}G_k$ 开。

    **已知**：定义 1.1。

    **第一步（并）**：任取 $x\in\bigcup_{i\in I}G_i$，则 $x\in G_{i_0}$ 对某个 $i_0$ 成立。由 $G_{i_0}$ 开，存在 $\delta>0$ 使 $(x-\delta,x+\delta)\subset G_{i_0}\subset\bigcup_i G_i$，故并是开集。

    **第二步（有限交）**：任取 $x\in\bigcap_{k=1}^{n}G_k$，对每个 $k$ 取 $\delta_k>0$ 使 $(x-\delta_k,x+\delta_k)\subset G_k$。令 $\delta=\min\{\delta_1,\dots,\delta_n\}>0$，有限性保证最小值仍为正。于是

    $$(x-\delta,x+\delta)\subset\bigcap_{k=1}^{n}G_k,$$

    故有限交是开集。

    **结论**：任意并开、有限交开。$\square$

无限交处证明失效：$\bigcap_{n=1}^{\infty}(-1/n,1/n)=\{0\}$，而 $\{0\}$ 不含任何区间，故不是开集。取补集并用 De Morgan 律，得闭集的对偶性质：任意多个闭集的交是闭集，有限多个闭集的并是闭集；无限并则未必闭，例如 $\bigcup_{n=2}^{\infty}[1/n,1-1/n]=(0,1)$。

## 2. 聚点与闭包的序列刻画

一个点与集合 $A$ 的关系有四种：内点与孤立点必须属于 $A$，边界点与聚点则可以在 $A$ 外。其中聚点刻画「能被 $A$ 的点逼近」，是极限与闭性的共同语言。

!!! abstract "定义 2.1（内点、孤立点、边界点、聚点）"
    设 $A\subset\mathbb{R}$，$x\in\mathbb{R}$。若存在 $\delta>0$ 使 $(x-\delta,x+\delta)\subset A$，称 $x$ 为 $A$ 的**内点**（interior point）；若 $x\in A$ 且存在 $\delta>0$ 使 $(x-\delta,x+\delta)\cap A=\{x\}$，称 $x$ 为 $A$ 的**孤立点**（isolated point）。
    若对每个 $\delta>0$，$(x-\delta,x+\delta)$ 既含 $A$ 的点又含 $A^{c}$ 的点，称 $x$ 为 $A$ 的**边界点**（boundary point）；若对每个 $\delta>0$，$(x-\delta,x+\delta)$ 含 $A$ 中异于 $x$ 的点，称 $x$ 为 $A$ 的**聚点**（limit point）。令 $\overline{A}=A\cup\{A\text{ 的聚点}\}$，称 $\overline{A}$ 为 $A$ 的**闭包**（closure）。

!!! abstract "命题 2.1（聚点与开闭集的刻画）"
    设 $A\subset\mathbb{R}$。则 (i) $x$ 是 $A$ 的聚点，当且仅当存在 $A$ 中各项异于 $x$ 的序列 $(x_n)$ 使 $x_n\to x$；(ii) $A$ 是开集当且仅当 $A$ 的每点都是内点，$A$ 是闭集当且仅当 $A$ 的每个聚点都属于 $A$。

??? note "证明"
    **要证**：(i) 聚点与「异于 $x$ 的逼近序列」等价；(ii) 开集与闭集分别由内点和聚点刻画。

    **已知**：定义 1.1、1.2、2.1；序列收敛的 $\varepsilon$-$N$ 定义。

    **第一步（(i) 必要）**：对每个 $n$，取 $\delta=1/n$。由聚点定义，$(x-1/n,x+1/n)$ 中存在 $x_n\in A\setminus\{x\}$，于是 $|x_n-x|<1/n$，故 $x_n\to x$。

    **第二步（(i) 充分）**：设这样的序列存在，取 $x$ 的任一邻域 $(x-\delta,x+\delta)$。由收敛性，$n$ 充分大时 $x_n$ 落入其中，且 $x_n\in A$、$x_n\ne x$，故 $x$ 是聚点。

    **第三步（(ii)）**：$A$ 开的含义正是对每点 $x\in A$ 存在 $\delta>0$ 使 $(x-\delta,x+\delta)\subset A$，即每点都是内点。若 $A$ 闭且 $x$ 是 $A$ 的聚点但 $x\notin A$，则 $x\in A^{c}$ 开，存在 $\delta>0$ 使 $(x-\delta,x+\delta)\subset A^{c}$，这与 $x$ 是聚点矛盾，故 $x\in A$。反之若每个聚点都在 $A$，任取 $x\in A^{c}$：若每个 $\delta>0$ 都有 $(x-\delta,x+\delta)\cap A\ne\varnothing$，则因 $x\notin A$，每个邻域都含 $A$ 中异于 $x$ 的点，$x$ 是聚点，与假设矛盾；故存在 $\delta>0$ 使 $(x-\delta,x+\delta)\subset A^{c}$，于是 $A^{c}$ 开、$A$ 闭。

    **结论**：聚点、内点与闭性完全由序列与邻域刻画。$\square$

例如 $\mathbb{Q}$ 没有内点，每个实数都是它的聚点，故 $\overline{\mathbb{Q}}=\mathbb{R}$。

## 3. 紧性：序列刻画与 Heine–Borel 定理

紧性是分析中最重要的「有限性」替代品：序列跑不掉，开覆盖也只需有限个成员。在 $\mathbb{R}$ 中这两种说法与「有界且闭」等价，Heine–Borel 定理正是这一等价。

!!! abstract "定义 3.1（序列紧）"
    若 $K\subset\mathbb{R}$ 中每个序列都有收敛子列，且该子列的极限属于 $K$，则称 $K$ **序列紧**（sequentially compact）。

!!! abstract "定义 3.2（开覆盖与紧性）"
    设 $K\subset\mathbb{R}$，$\{G_i\}_{i\in I}$ 是一族开集。若 $K\subset\bigcup_{i\in I}G_i$，称它为 $K$ 的**开覆盖**（open cover）；若其中有限个 $G_{i_1},\dots,G_{i_N}$ 已经覆盖 $K$，称为**有限子覆盖**（finite subcover）。若 $K$ 的每个开覆盖都有有限子覆盖，则称 $K$ **紧**（compact）。

!!! abstract "定理 3.1（Heine–Borel 定理）"
    设 $K\subset\mathbb{R}$。则下列三者等价：(i) $K$ 的每个开覆盖都有有限子覆盖；(ii) $K$ 中每个序列都有收敛子列且极限属于 $K$；(iii) $K$ 有界且闭。

??? note "证明"
    **要证**：对 $K\subset\mathbb{R}$，(i)、(ii)、(iii) 两两等价。

    **已知**：定义 1.1、1.2、3.1、3.2；命题 2.1；[实数、序列与级数](lebl-reals-sequences.md) 中的确界原理与 Bolzano–Weierstrass 定理。

    **第一步（$[a,b]$ 满足 (i)）**：设 $\mathcal{C}$ 是 $[a,b]$ 的开覆盖，令 $B=\{x\in[a,b]\mid [a,x]\text{ 有 }\mathcal{C}\text{ 中的有限子覆盖}\}$，$c=\sup B$。若 $a=b$，取一个含 $a$ 的 $G\in\mathcal{C}$ 即得有限子覆盖；下面设 $a<b$。取 $G_a\in\mathcal{C}$ 含 $a$，由开性存在 $x_0\in(a,b]$ 使 $[a,x_0]\subset G_a$，故 $x_0\in B$，$B$ 非空。取 $G_c\in\mathcal{C}$ 含 $c$，有 $\delta>0$ 使 $(c-\delta,c+\delta)\subset G_c$；由确界性质取 $x\in B\cap(c-\delta,c]$，则 $[a,x]$ 的有限子覆盖添上 $G_c$ 覆盖 $[a,c]$，故 $c\in B$。若 $c<b$，取 $\eta>0$ 使 $c+\eta<\min\{b,c+\delta\}$，则 $[a,c+\eta]$ 被 $[a,c]$ 的有限子覆盖与 $G_c$ 覆盖，故 $c+\eta\in B$，与 $c=\sup B$ 矛盾；故 $c=b$ 且 $b\in B$，即 $[a,b]$ 有有限子覆盖。

    **第二步（(iii) $\Rightarrow$ (i)）**：设 $K\subset[a,b]$ 闭且有界，$\mathcal{C}$ 是 $K$ 的开覆盖。由定义 1.2，$K^{c}$ 开，故 $\mathcal{C}\cup\{K^{c}\}$ 是 $[a,b]$ 的开覆盖；由第一步取有限子覆盖，删去 $K^{c}$ 即得 $K$ 的有限子覆盖。

    **第三步（(i) $\Rightarrow$ (iii)）**：设 $K$ 满足 (i)。开覆盖 $\{(-n,n)\}_{n\in\mathbb{N}}$ 的有限子覆盖给出 $K\subset(-N,N)$，故 $K$ 有界。对 $x\in K^{c}$，开覆盖 $\{(-\infty,x-1/n)\cup(x+1/n,\infty)\}_{n\in\mathbb{N}}$ 的有限子覆盖给出 $(x-1/N,x+1/N)\subset K^{c}$，故 $K^{c}$ 开、$K$ 闭。

    **第四步（(iii) $\Rightarrow$ (ii)）**：设 $K$ 有界且闭，取 $(x_n)\subset K$。由 Bolzano–Weierstrass 定理取子列 $x_{n_j}\to x$；若 $x\notin K$，则因 $x_{n_j}\in K$ 且 $x_{n_j}\ne x$，点 $x$ 是 $K$ 的聚点，与 $K$ 闭及命题 2.1(ii) 矛盾；故 $x\in K$。

    **第五步（(ii) $\Rightarrow$ (iii)）**：设 $K$ 满足 (ii)。若 $K$ 无界，取 $x_n\in K$ 使 $|x_n|>n$，则任何子列无界，不能收敛；若 $K$ 不闭，由命题 2.1(ii) 有聚点 $x\notin K$，再由命题 2.1(i) 取 $x_n\in K$ 使 $x_n\to x$，则 $x_n$ 的任何子列也收敛到 $x\notin K$。两种情形都与 (ii) 矛盾，故 $K$ 有界且闭。

    **结论**：(i)、(ii) 都与 (iii) 等价，故三者等价。$\square$

注：有界与闭缺一不可：$\mathbb{N}$ 闭但无界，$(0,1)$ 有界但不闭，二者都不紧。上述等价是 $\mathbb{R}$ 的特殊性；一般度量空间中紧集有界闭，但有界闭推不出紧，定理 3.1 只在 $\mathbb{R}$ 中使用。

## 4. 连通性：连通集就是区间

连通性说集合不能被两个不相交的开集分成两块。在 $\mathbb{R}$ 中，这条性质恰好刻画区间，因此介值定理其实是「连通性被连续映射保持」的特例。

!!! abstract "定义 4.1（连通与不连通）"
    设 $A\subset\mathbb{R}$。若存在不相交的开集 $U,V$，使 $A\cap U$ 与 $A\cap V$ 非空且 $A=(A\cap U)\cup(A\cap V)$，则称 $A$ **不连通**（disconnected），并称 $U,V$ **分离** $A$；不是不连通的集合称为**连通集**（connected set）。

!!! abstract "定义 4.2（区间）"
    若 $I\subset\mathbb{R}$ 满足：当 $x,y\in I$ 且 $x<y$ 时必有 $(x,y)\subset I$，则称 $I$ 为**区间**（interval）。

!!! abstract "定理 4.1（连通集与区间）"
    $A\subset\mathbb{R}$ 连通，当且仅当 $A$ 是区间。

??? note "证明"
    **要证**：$A$ 不能被两个开集分离，当且仅当 $A$ 含任意两点之间的所有点。

    **已知**：定义 4.1、4.2；确界原理。

    **第一步（连通 $\Rightarrow$ 区间）**：若 $A$ 不是区间，则有 $a,b\in A$、$c\notin A$ 使 $a<c<b$。取 $U=(-\infty,c)$、$V=(c,\infty)$，两者开、不相交，$A\cap U$ 与 $A\cap V$ 非空，且 $A=(A\cap U)\cup(A\cap V)$，故 $A$ 不连通。

    **第二步（区间 $\Rightarrow$ 连通）**：设区间 $I$ 被开集 $U,V$ 分离，取 $a\in I\cap U$、$b\in I\cap V$，不妨 $a<b$。令 $c=\sup(U\cap[a,b])$。由 $U$ 开及 $a\in U$，存在 $\delta_a>0$ 使 $(a-\delta_a,a+\delta_a)\subset U$，故 $c\ge a+\delta_a/2>a$；由 $V$ 开及 $b\in V$，存在 $\delta_b>0$ 使 $(b-\delta_b,b+\delta_b)\subset V$，而 $U\cap V=\varnothing$，故 $U\cap[a,b]\subset[a,b-\delta_b]$，于是 $c<b$。因 $I$ 是区间，$c\in[a,b]\subset I=(I\cap U)\cup(I\cap V)$。若 $c\in U$，$U$ 的开性使 $c$ 右侧仍有 $U\cap[a,b]$ 的点，与 $c$ 是上确界矛盾；若 $c\in V$，$V$ 的开性使 $c$ 左侧有 $U$ 的点落入 $V$，与 $U\cap V=\varnothing$ 矛盾。

    **结论**：连通集与区间是同一类集合。$\square$

## 5. 连续：邻域与开集原像

连续性的局部定义只比较 $f(x)$ 与 $f(c)$ 的距离。把每一点的 $\delta$ 拼起来，就得到整体刻画：开集的原像相对开；这也是拓扑空间之间连续映射的定义。

!!! abstract "定义 5.1（连续）"
    设 $f:A\to\mathbb{R}$，$c\in A$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in A$、$|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，则称 $f$ 在 $c$ **连续**（continuous）；若 $f$ 在 $A$ 的每点连续，则称 $f$ 在 $A$ 上连续。

!!! abstract "定理 5.1（连续的序列刻画）"
    设 $f:A\to\mathbb{R}$，$c\in A$。$f$ 在 $c$ 连续，当且仅当对每个满足 $x_n\to c$ 的 $A$ 中序列 $(x_n)$ 都有 $f(x_n)\to f(c)$。

??? note "证明"
    **要证**：$f$ 在 $c$ 连续，当且仅当每个 $A$ 中收敛到 $c$ 的序列在 $f$ 下的像收敛到 $f(c)$。

    **已知**：定义 5.1；序列收敛的 $\varepsilon$-$N$ 定义。

    **第一步（连续 $\Rightarrow$ 序列）**：设 $f$ 在 $c$ 连续，$(x_n)\subset A$、$x_n\to c$。任给 $\varepsilon>0$，由定义 5.1 取 $\delta>0$ 使 $x\in A$、$|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$。由 $x_n\to c$，存在 $N$ 使 $n\ge N$ 时 $|x_n-c|<\delta$，于是 $|f(x_n)-f(c)|<\varepsilon$，故 $f(x_n)\to f(c)$。

    **第二步（序列 $\Rightarrow$ 连续）**：反设 $f$ 在 $c$ 不连续，则存在 $\varepsilon_0>0$，使对每个 $\delta>0$ 都有 $x\in A$ 满足 $|x-c|<\delta$ 且 $|f(x)-f(c)|\ge\varepsilon_0$。取 $\delta=1/n$ 得 $x_n\in A$，$x_n\to c$ 但 $f(x_n)\not\to f(c)$，与假设矛盾。

    **结论**：连续性可以只用序列刻画。$\square$

!!! abstract "定义 5.2（相对开集）"
    设 $B\subset A\subset\mathbb{R}$。若存在开集 $G\subset\mathbb{R}$ 使 $B=A\cap G$，则称 $B$ 在 $A$ 中**相对开**（relatively open）。

!!! abstract "定理 5.2（连续的开集原像刻画）"
    设 $f:A\to\mathbb{R}$。$f$ 在 $A$ 上连续，当且仅当对每个开集 $V\subset\mathbb{R}$，原像 $f^{-1}(V)$ 在 $A$ 中相对开。

??? note "证明"
    **要证**：$f$ 在 $A$ 上逐点连续，当且仅当每个开集的原像都相对开。

    **已知**：定义 5.1、5.2。

    **第一步（连续 $\Rightarrow$ 原像相对开）**：设 $V$ 开，$c\in f^{-1}(V)$。由 $f(c)\in V$ 及 $V$ 开，存在 $\varepsilon_c>0$ 使 $(f(c)-\varepsilon_c,f(c)+\varepsilon_c)\subset V$。由 $f$ 在 $c$ 连续，取 $\delta_c>0$ 使 $x\in A$、$|x-c|<\delta_c$ 时 $|f(x)-f(c)|<\varepsilon_c$。于是 $A\cap(c-\delta_c,c+\delta_c)\subset f^{-1}(V)$。令 $G=\bigcup_{c\in f^{-1}(V)}(c-\delta_c,c+\delta_c)$（空族时 $G=\varnothing$），则 $G$ 开且 $f^{-1}(V)=A\cap G$：左包含已证，右包含由 $G$ 的定义直接得到。

    **第二步（原像相对开 $\Rightarrow$ 连续）**：设 $c\in A$，$\varepsilon>0$。开集 $V=(f(c)-\varepsilon,f(c)+\varepsilon)$ 的原像相对开，故存在开集 $G$ 使 $f^{-1}(V)=A\cap G$。因 $c\in f^{-1}(V)$，$c\in G$；由 $G$ 开取 $\delta>0$ 使 $(c-\delta,c+\delta)\subset G$。则 $x\in A$、$|x-c|<\delta$ 时 $x\in A\cap G=f^{-1}(V)$，即 $|f(x)-f(c)|<\varepsilon$。

    **结论**：连续性完全由开集及其原像决定。$\square$

## 6. 连续函数的整体性质

紧性与连通性一旦建立，连续函数的整体性质就成为「拓扑性质被保持」的推论：紧集的像紧，区间的像仍是区间。最值定理、介值定理与一致连续性都由此而来。

!!! abstract "定理 6.1（紧集的连续像）"
    设 $K\subset\mathbb{R}$ 紧，$f:K\to\mathbb{R}$ 连续，则 $f(K)$ 紧。

??? note "证明"
    **要证**：$f(K)$ 紧；由定理 3.1，只需证 $f(K)$ 中每个序列都有收敛子列且极限落在 $f(K)$ 中。

    **已知**：定理 3.1、5.1。

    **第一步**：任取 $f(K)$ 中的序列 $y_n=f(x_n)$，其中 $x_n\in K$。由 $K$ 紧及定理 3.1，$K$ 序列紧，存在子列 $x_{n_j}\to x\in K$。

    **第二步**：$f$ 在 $x$ 连续，由定理 5.1，$f(x_{n_j})\to f(x)$，且 $f(x)\in f(K)$。故 $y_n$ 有收敛子列且极限在 $f(K)$ 中，由定理 3.1，$f(K)$ 紧。

    **结论**：紧集的连续像是紧集。$\square$

!!! abstract "定理 6.2（最值定理）"
    设 $K\subset\mathbb{R}$ 非空紧，$f:K\to\mathbb{R}$ 连续，则 $f$ 在 $K$ 上有界，并取得最大值与最小值。

??? note "证明"
    **要证**：存在 $x_*,x^*\in K$，使 $f(x_*)\le f(x)\le f(x^*)$ 对一切 $x\in K$ 成立。

    **已知**：定理 3.1、6.1；命题 2.1(ii)；确界原理。

    **第一步（像集有界闭）**：由定理 6.1，$f(K)$ 非空紧，再由定理 3.1 有界且闭，故 $M=\sup f(K)$ 与 $m=\inf f(K)$ 存在。

    **第二步（上确界落在像集）**：若 $M\notin f(K)$，则对每个 $\delta>0$ 存在 $y\in f(K)$ 使 $M-\delta<y<M$（否则 $M-\delta$ 是更小上界），故 $M$ 是 $f(K)$ 的聚点；由命题 2.1(ii) 及 $f(K)$ 闭得 $M\in f(K)$，矛盾。同理 $m\in f(K)$。取 $x^*,x_*\in K$ 使 $f(x^*)=M$、$f(x_*)=m$。

    **结论**：$f$ 在 $K$ 上取得最大值与最小值，从而有界。$\square$

!!! abstract "定理 6.3（一致连续性）"
    设 $K\subset\mathbb{R}$ 紧，$f:K\to\mathbb{R}$ 连续，则 $f$ 在 $K$ 上**一致连续**（uniformly continuous）：对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x,y\in K$、$|x-y|<\delta$ 时 $|f(x)-f(y)|<\varepsilon$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$ 存在只依赖于 $\varepsilon$ 的 $\delta>0$，使 $K$ 中距离小于 $\delta$ 的两点函数值相差小于 $\varepsilon$。

    **已知**：定理 3.1、5.1；$f$ 连续。

    **第一步（反设）**：若结论不成立，存在 $\varepsilon_0>0$，使对每个 $n$ 都能取到 $x_n,y_n\in K$ 满足 $|x_n-y_n|<1/n$ 而 $|f(x_n)-f(y_n)|\ge\varepsilon_0$。

    **第二步**：由 $K$ 紧及定理 3.1，$x_n$ 有子列 $x_{n_j}\to x\in K$。因 $|x_{n_j}-y_{n_j}|\to0$，由三角不等式同一子列下 $y_{n_j}\to x$。由 $f$ 连续及定理 5.1，$f(x_{n_j})\to f(x)$、$f(y_{n_j})\to f(x)$，故 $|f(x_{n_j})-f(y_{n_j})|\to0$，与它始终不小于 $\varepsilon_0$ 矛盾。

    **结论**：$f$ 在 $K$ 上一致连续。$\square$

紧性不能去掉：$f(x)=1/x$ 在 $(0,1]$ 上连续，但取 $x_n=1/n$、$y_n=1/(n+1)$ 有 $|x_n-y_n|\to0$ 而 $|f(x_n)-f(y_n)|=1$，故非一致连续。

!!! abstract "定理 6.4（介值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续。若 $d$ 严格介于 $f(a)$ 与 $f(b)$ 之间，则存在 $c\in(a,b)$ 使 $f(c)=d$。

??? note "证明"
    **要证**：连续函数在区间端点之间取遍所有中间值。

    **已知**：$f$ 在 $[a,b]$ 上连续；确界原理；定义 5.1。

    **第一步（构造上确界）**：令 $g=f-d$，则 $g(a),g(b)$ 异号；不妨 $g(a)<0<g(b)$（否则用 $-g$ 代替 $g$）。令 $E=\{x\in[a,b]:g(x)<0\}$，$c=\sup E$。由 $a\in E$ 知 $E$ 非空，且 $b$ 是 $E$ 的上界，故 $c\in[a,b]$。

    **第二步（排除 $g(c)<0$）**：若 $g(c)<0$，则 $c<b$（因 $g(b)>0$）；取 $\delta>0$ 使 $|x-c|<\delta$ 时 $g(x)<g(c)/2<0$，并取 $\delta<2(b-c)$，则 $c+\delta/2\in E$，与 $c$ 是 $E$ 的上界矛盾。

    **第三步（排除 $g(c)>0$）**：若 $g(c)>0$，则 $c>a$（因 $g(a)<0$）；取 $\delta>0$ 使 $|x-c|<\delta$ 时 $g(x)>g(c)/2>0$ 且 $c-\delta>a$，则 $E$ 不含 $[c-\delta,c]$ 中的点，$c-\delta$ 是 $E$ 的更小上界，与上确界最小矛盾。

    **结论**：$g(c)=0$，即 $f(c)=d$；又 $g(a),g(b)\ne0$，故 $c\ne a,b$。$\square$

连续性不可去：分段函数 $f(x)=-1$（$x\le0$）、$f(x)=1$（$x>0$）在 $[-1,1]$ 上取 $-1$ 与 $1$，却不取 $0$。

!!! abstract "推论 6.1（区间的连续像）"
    设 $I\subset\mathbb{R}$ 是区间，$f:I\to\mathbb{R}$ 连续，则 $f(I)$ 是区间。

??? note "证明"
    **要证**：$f(I)$ 含任意两个函数值之间的所有值。

    **已知**：定义 4.2、定理 6.4。

    **第一步**：设 $p=f(x)$、$q=f(y)\in f(I)$，$r$ 严格介于 $p,q$ 之间。若 $x=y$ 则 $p=q$，与 $r$ 严格介于二者之间矛盾；故 $x\ne y$，不妨 $x<y$。于是 $[x,y]\subset I$ 且 $f$ 在 $[x,y]$ 上连续，由定理 6.4 存在 $z\in(x,y)$ 使 $f(z)=r$，故 $r\in f(I)$。

    **第二步**：任意两点之间的值都在像集中，由定义 4.2，$f(I)$ 是区间。

    **结论**：区间的连续像仍是区间。$\square$

特别地，若 $I=[a,b]$ 紧，则由定理 6.2 取得最小值 $m$ 与最大值 $M$，再由推论 6.1 得 $f([a,b])=[m,M]$。

## 例题

!!! example "例 1（聚点、紧性与孤立点）"
    设 $A=\{1/n:n\in\mathbb{N}\}$，$K=A\cup\{0\}$。（1）求 $A$ 的内点、孤立点、边界点与聚点；（2）判断 $A$ 与 $K$ 是否紧，并说明理由。

??? note "解答"
    **目标**：确定 $A$ 的四类点，并判断 $A,K$ 的紧性。

    **第一步（点的分类）**：$A$ 的每点都是孤立点，没有内点；唯一聚点是 $0\notin A$；边界点是 $A\cup\{0\}$。

    **第二步（紧性判断）**：$A$ 不闭（$1/n\to0\notin A$），故由定理 3.1 不紧；$K$ 有界且闭（唯一聚点 $0$ 已添入），故由定理 3.1 紧。也可直接用序列：$K$ 中任一序列若某项重复无穷多次，取常子列即收敛；否则它含有无穷多个互不相同的 $1/n_k$，此时 $n_k\to\infty$，子列收敛到 $0\in K$。

    **结论**：$A$ 内点空、孤立点集为 $A$、边界点为 $A\cup\{0\}$、唯一聚点 $0$；$A$ 不紧，$K$ 紧。$\square$

!!! example "例 2（紧区间上的一致连续与连续像）"
    设 $f(x)=x^2$。证明 $f$ 在 $[-1,2]$ 上一致连续，并求 $f([-1,2])$。

??? note "解答"
    **目标**：验证一致连续性并求像集。

    **第一步（紧区间）**：$[-1,2]$ 有界且闭，由定理 3.1 紧；$f$ 连续，由定理 6.3 在 $[-1,2]$ 上一致连续。

    **第二步（像集）**：由定理 6.2，$f$ 在 $[-1,2]$ 上取到最小值 $0$（于 $0$）与最大值 $4$（于 $2$）；由推论 6.1，$f([-1,2])$ 是区间且含 $0$ 与 $4$，故 $f([-1,2])=[0,4]$。

    **结论**：$f([-1,2])=[0,4]$，且一致连续性由紧性保证。$\square$

## 习题

1. 证明：任意多个闭集的交是闭集；并举例说明无限多个闭集的并未必是闭集。
2. 设 $A\subset\mathbb{R}$。证明闭包 $\overline{A}$ 是闭集，且 $A$ 闭当且仅当 $\overline{A}=A$。
3. 设 $f:[0,1]\to[0,1]$ 连续，证明存在 $c\in[0,1]$ 使 $f(c)=c$。

??? note "习题答案"
    **1.** 设 $\{F_i\}_{i\in I}$ 是闭集族，则每个 $F_i^{c}$ 开，由 De Morgan 律 $(\bigcap_i F_i)^{c}=\bigcup_i F_i^{c}$ 及命题 1.1 知补集开，故交闭。取 $F_n=[1/n,1-1/n]$（$n\ge2$），它们闭，但 $\bigcup_n F_n=(0,1)$ 不闭。

    **2.** 先证 $\overline{A}$ 闭。取 $\overline{A}$ 的聚点 $x$；若 $x\in A$ 则 $x\in\overline{A}$。设 $x\notin A$，取 $y_n\in\overline{A}$ 使 $0<|y_n-x|<1/n$。若无穷多个 $y_n\in A$，则 $x$ 是 $A$ 的聚点；否则可设 $y_n$ 都是 $A$ 的聚点，取 $z_n\in A$ 使 $0<|z_n-y_n|<1/n$，则 $z_n\ne x$（因 $x\notin A$）且 $|z_n-x|<2/n$，故 $x$ 仍是 $A$ 的聚点。于是 $\overline{A}$ 的聚点都在 $\overline{A}$ 中，由命题 2.1(ii) 知 $\overline{A}$ 闭。当 $A$ 闭时由命题 2.1(ii) 每个聚点属于 $A$，故 $\overline{A}=A$；反之若 $\overline{A}=A$，由已证的 $\overline{A}$ 闭得 $A$ 闭。

    **3.** 令 $g(x)=f(x)-x$，则 $g(0)=f(0)\ge0$，$g(1)=f(1)-1\le0$。若端点已取等号则结论成立；否则 $g(0)>0>g(1)$，由定理 6.4 存在 $c\in(0,1)$ 使 $g(c)=0$，即 $f(c)=c$。

## 相关页面

- [实数、序列与级数](lebl-reals-sequences.md)：确界原理、数列极限与 Bolzano–Weierstrass 定理，是本页一切紧性论证的前置。
- [实分析](index.md)：本区页面地图与阅读顺序，本页可与[连续与导数](lebl-continuity-derivative.md) 并行读。
- [凸集](../opt/convex-sets.md)：开集、闭集与紧集是凸集理论的基本语言。
- [凸函数](../opt/convex-functions.md)：凸函数在开凸集上连续，是连续性的整体结论。
- [概率论基础](../probability/foundations.md)：分布函数的右连续与弱收敛，用的正是 $\varepsilon$-$\delta$ 语言。

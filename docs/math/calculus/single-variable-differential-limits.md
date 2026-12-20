# 极限与连续

「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $A$」的严格内容只有一条：对任意 $\varepsilon>0$ 都能找到 $\delta>0$，把「靠近」兑现成不等式。定义说一次就够，日常计算靠的是四则运算法则、夹逼准则与一条可替换命题——等价无穷小。把这句话加在整段区间上，就换来有界、最值与介值这套整体结论，它们是后面中值定理链的底座。

!!! tip "前置与后续"
    前置：实数与数列极限的严格讨论在[实数系与数列](../real-analysis/lebl-reals-sequences.md)。后续：把差商取极限定义导数见[导数与中值定理](single-variable-differential-derivative.md)；把阶数升到任意 $n$ 见[Taylor 展开与极值](single-variable-differential-taylor.md)；整组页面的地图在[一元函数微分学](single-variable-differential.md)。

## 1. 极限的 ε-δ 定义与四则运算

定义只写一次，真正的计算靠两条：四则运算法则把「先算极限再运算」合法化；夹逼准则在没有可用解析式时用两端夹住中间。两条都不需要先知道待求极限是多少，只需要知道别的极限存在。

!!! abstract "定义 1.1（数列极限与函数极限）"
    若对任意 $\varepsilon>0$ 存在 $N$，当 $n>N$ 时 $|a_n-A|<\varepsilon$，称 $\lim_{n\to\infty}a_n=A$。若对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$，称 $\lim_{x\to x_0}f(x)=A$。两式只差「靠近」的刻度是 $N$ 还是 $\delta$，逐字同构；把 $0<|x-x_0|<\delta$ 换成单侧或换成 $|x|>M$，就得到 $x\to x_0^+$、$x\to+\infty$ 的变体。

!!! abstract "定理 1.1（四则运算与复合）"
    设 $\lim f=A$、$\lim g=B$，则 $\lim(f\pm g)=A\pm B$，$\lim(fg)=AB$；当 $B\ne0$ 时 $\lim\frac{f}{g}=\frac{A}{B}$。若 $g$ 在 $A$ 连续，则 $\lim g(f(x))=g(A)$。这四条把「先算极限再运算」合法化，是后面所有计算的底座。

!!! abstract "定理 1.2（夹逼准则）"
    设 $g(x)\le f(x)\le h(x)$ 于 $x_0$ 的某去心邻域内成立，且 $\lim_{x\to x_0}g(x)=\lim_{x\to x_0}h(x)=A$，则 $\lim_{x\to x_0}f(x)=A$。数列情形相同：若 $a_n\le b_n\le c_n$ 且 $a_n\to A$、$c_n\to A$，则 $b_n\to A$。

??? note "证明"
    **要证**：$\lim_{x\to x_0}f(x)=A$。
    
    **已知**：$\lim_{x\to x_0}g(x)=A$ 与 $\lim_{x\to x_0}h(x)=A$（定义 1.1）；$g(x)\le f(x)\le h(x)$ 于 $0<|x-x_0|<\delta_0$。
    
    **第一步（把两个极限各写成一个 δ）**：对任意 $\varepsilon>0$，由 $\lim g=A$ 存在 $\delta_1>0$，使 $0<|x-x_0|<\delta_1$ 时 $A-\varepsilon<g(x)<A+\varepsilon$；由 $\lim h=A$ 存在 $\delta_2>0$，使 $0<|x-x_0|<\delta_2$ 时 $A-\varepsilon<h(x)<A+\varepsilon$。
    
    **第二步（取三个 δ 中最小者）**：令 $\delta=\min\{\delta_0,\delta_1,\delta_2\}$，则 $0<|x-x_0|<\delta$ 时三个条件同时成立，把不等式接起来得 $A-\varepsilon<g(x)\le f(x)\le h(x)<A+\varepsilon$。
    
    **结论**：$|f(x)-A|<\varepsilon$，按定义 1.1 有 $\lim f=A$。数列情形把 $\delta$ 换成 $N$、把 δ 邻域换成 $n>N$，两步逐字重复。$\square$

## 2. 两个重要极限

两个极限各有各的用处：第一个把 $\sin x$ 换成 $x$，第二个定义了自然对数的底 $e$ 并顺带给出 $\ln(1+x)\sim x$。第一个的证明是纯几何的夹逼，第二个要用实数完备性单独说一句，两件事不能一次做完。

!!! abstract "定理 2.1（两个重要极限）"
    $\lim_{x\to0}\dfrac{\sin x}{x}=1$；$\lim_{x\to\infty}\left(1+\dfrac{1}{x}\right)^x=e$，等价地 $\lim_{x\to0}(1+x)^{1/x}=e$。前者给出 $\sin x\sim x$，后者给出 $\ln(1+x)\sim x$（对第二个极限取对数）。

??? note "推导"
    **要证**：$\lim_{x\to0}\dfrac{\sin x}{x}=1$。
    
    **已知**：单位圆中 $0<x<\frac{\pi}{2}$ 时，扇形面积夹在两个三角形面积之间，即 $\frac{1}{2}\sin x<\frac{1}{2}x<\frac{1}{2}\tan x$；$\cos x\to1$（$x\to0$）；定理 1.2（夹逼准则）。
    
    **第一步（同除化为三明治）**：上述不等式各项同除 $\frac{1}{2}\sin x>0$，得 $1<\dfrac{x}{\sin x}<\dfrac{1}{\cos x}$，三边同号取倒数即 $\cos x<\dfrac{\sin x}{x}<1$。
    
    **第二步（夹逼）**：$\cos x\to1$ 而常值 $1\to1$，由定理 1.2 两端同趋于 $1$，中间项极限为 $1$。$x<0$ 时 $\dfrac{\sin x}{x}$ 是偶函数，负号被自动吸收。
    
    **结论**：$\lim_{x\to0}\dfrac{\sin x}{x}=1$，由此 $\sin x\sim x$ 与 $\tan x\sim x$。第二个极限另走一路：数列 $(1+1/n)^n$ 单调递增且有上界，其极限记作 $e$，$x\to\infty$ 的函数情形由夹逼与它对齐，这一段只用实数完备性，不依赖 $\ln(1+x)\sim x$。$\square$

## 3. 等价无穷小与替换法则

把定理 2.1 的结果列成一张对照表，$\frac{0}{0}$ 型的计算就变成查表加换元。这条规则只对乘除因子生效：和差必须先把主部单独提出来，否则高阶项会被整块抹掉。

!!! abstract "定义 3.1（等价无穷小）"
    若 $\lim_{x\to x_0}\dfrac{f(x)}{g(x)}=1$，记 $f\sim g$。$x\to0$ 时常用的一批是 $\sin x\sim x$、$\tan x\sim x$、$\arcsin x\sim x$、$\arctan x\sim x$、$1-\cos x\sim\frac{x^2}{2}$、$\ln(1+x)\sim x$、$e^x-1\sim x$、$(1+x)^\alpha-1\sim\alpha x$；它们都由定理 2.1 与一次换元得到。

!!! abstract "定理 3.1（等价无穷小替换）"
    设 $x\to x_0$ 时 $f\sim f_1$、$g\sim g_1$。若 $\lim\dfrac{f_1}{g_1}$ 存在，则 $\lim\dfrac{f}{g}=\lim\dfrac{f_1}{g_1}$；对乘积 $fh$ 也有 $\lim fh=\lim f_1h$。**和差不可替换**：$f-g$ 与 $f_1-g_1$ 可以差出更高阶的项，主部会丢。

??? note "证明"
    **要证**：$\lim_{x\to x_0}\dfrac{f}{g}=\lim_{x\to x_0}\dfrac{f_1}{g_1}$，其中 $f=f_1(1+\alpha)$、$g=g_1(1+\beta)$。
    
    **已知**：等价的定义 3.1，即 $\alpha=\frac{f}{f_1}-1\to0$、$\beta=\frac{g}{g_1}-1\to0$；商的极限法则与乘积法则（定理 1.1）。
    
    **第一步（拆成两个因子）**：$\dfrac{f}{g}=\dfrac{f_1(1+\alpha)}{g_1(1+\beta)}=\dfrac{f_1}{g_1}\cdot\dfrac{1+\alpha}{1+\beta}$，这一步只用乘法交换与结合，没动极限。
    
    **第二步（第二因子趋于 1）**：由 $\alpha,\beta\to0$ 及定理 1.1，$\lim\dfrac{1+\alpha}{1+\beta}=\dfrac{1+0}{1+0}=1$。
    
    **第三步（乘积极限）**：再用定理 1.1 的乘积法则，$\lim\dfrac{f}{g}=\left(\lim\dfrac{f_1}{g_1}\right)\cdot1$。
    
    **结论**：乘除因子上的替换合法。和差为什么不行：$\dfrac{\sin x-x}{x^3}\to-\dfrac{1}{6}$（把 $\sin x$ 展开到三阶即可算出，见[Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1），若把 $\sin x$ 换成 $x$ 就得到 $0$，主部被整块抹掉。$\square$

## 4. 连续与间断点分类

导数要求「函数值能接住极限」，这就是连续。它是一句局部的话，但把这句话加在全区间上，就换来最值、介值与零点这套整体结论。间断点按两个单侧极限的表现分成两类，分类本身就是一份计算清单。

!!! abstract "定义 4.1（连续）"
    若 $\lim_{x\to x_0}f(x)=f(x_0)$，称 $f$ 在 $x_0$ **连续**；等价说法是 $\lim_{\Delta x\to0}\Delta y=0$，即自变量的微小变动只引起函数值的微小变动。在区间每点连续记 $f\in C(I)$，$k$ 阶导数连续记 $f\in C^k(I)$。

!!! abstract "定义 4.2（间断点的分类）"
    若 $f$ 在 $x_0$ 的去心邻域有定义而在 $x_0$ 不连续，称 $x_0$ 为间断点。两个单侧极限都存在时属**第一类**：二者相等但不等于 $f(x_0)$（或 $f(x_0)$ 无定义）称**可去间断点**，二者不等称**跳跃间断点**。至少一侧极限不存在时属**第二类**：趋于 $\pm\infty$ 称**无穷间断点**，来回摆动无极限称**振荡间断点**。

四个典型例子各占一类：$x\sin\frac{1}{x}$ 在 $0$ 可去（补定义 $f(0)=0$ 即连续），$\operatorname{sgn}x$ 在 $0$ 跳跃（两侧极限为 $\pm1$），$\frac{1}{x}$ 在 $0$ 无穷，$\sin\frac{1}{x}$ 在 $0$ 振荡。第二类只需一侧发散，所以它是「比第一类更坏」的判别，而不是更细的划分。

!!! abstract "命题 4.1（局部保号性）"
    设 $f$ 在 $x_0$ 连续且 $f(x_0)>0$，则存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>\dfrac{f(x_0)}{2}>0$。

??? note "证明"
    **要证**：存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>f(x_0)/2$。
    
    **已知**：$f$ 在 $x_0$ 连续，即 $\lim_{x\to x_0}f(x)=f(x_0)$（定义 4.1）；极限的 $\varepsilon$-$\delta$ 定义（定义 1.1）。
    
    **第一步（取 $\varepsilon=f(x_0)/2$）**：由定义 1.1，对 $\varepsilon=f(x_0)/2>0$ 存在 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|f(x)-f(x_0)|<f(x_0)/2$。
    
    **第二步（解开绝对值）**：该不等式即 $f(x_0)-f(x_0)/2<f(x)<f(x_0)+f(x_0)/2$，左端为 $f(x_0)/2>0$；$x=x_0$ 时 $f(x_0)>f(x_0)/2$ 直接成立，故整个 δ 邻域内都有这个下界。
    
    **结论**：$x_0$ 附近 $f$ 保持 $f(x_0)$ 的符号；$f(x_0)<0$ 时把 $\varepsilon$ 取成 $-f(x_0)/2$，不等号整体反向，结论同样成立。$\square$

## 5. 闭区间上的整体性质

把「每点连续」加在整段上，换来三条整体结论：有界、取到最值、取遍中间值。它们的证明都要用实数完备性，链条是有界性与最值定理 → 零点定理 → 介值定理。

!!! abstract "定理 5.1（有界性与最值定理）"
    设 $f$ 在 $[a,b]$ 上连续，则 $f$ 在 $[a,b]$ 上有界，且存在 $x_1,x_2\in[a,b]$ 使 $f(x_1)=\min_{[a,b]}f$、$f(x_2)=\max_{[a,b]}f$。有界性的证明取「使 $f$ 在 $[a,x]$ 上有界的全体 $x$」的上确界，最值定理再对这个确界取点列的极限，两步都依赖确界原理，严格叙述见[实数系与数列](../real-analysis/lebl-reals-sequences.md)。

!!! abstract "命题 5.1（零点定理）"
    设 $f$ 在 $[a,b]$ 上连续且 $f(a)f(b)<0$，则存在 $c\in(a,b)$ 使 $f(c)=0$。

??? note "证明"
    **要证**：存在 $c\in(a,b)$，$f(c)=0$。
    
    **已知**：$f$ 在 $[a,b]$ 连续（定义 4.1）；不妨设 $f(a)<0<f(b)$；确界原理：非空有上界的实数集有上确界；命题 4.1（局部保号性）。
    
    **第一步（构造集合取确界）**：令 $S=\{x\in[a,b]:f(x)\le0\}$。$a\in S$ 且 $b$ 是 $S$ 的上界，故 $c=\sup S$ 存在且 $a\le c\le b$。
    
    **第二步（$f(c)\le0$）**：取 $x_n\in S$、$x_n\to c$，连续性给 $f(c)=\lim f(x_n)\le0$；同时 $c<b$，因为 $f(b)>0$ 加命题 4.1 说明 $b$ 附近 $f>0$，那些点不在 $S$ 内。
    
    **第三步（$f(c)\ge0$）**：若 $f(c)<0$，把命题 4.1 用于 $-f$ 得某个 $\delta>0$ 使 $f<0$ 于 $(c-\delta,c+\delta)$，于是 $c+\frac{\delta}{2}\in S$，与 $c$ 是上确界矛盾。
    
    **结论**：$f(c)=0$ 且 $c\in(a,b)$。把 $f$ 换成 $f-\mu$ 就得到介值定理，所以闭区间上连续函数取遍两个端点值之间的每个值。$\square$

!!! abstract "推论 5.1（介值定理）"
    设 $f$ 在 $[a,b]$ 上连续，$m=\min_{[a,b]}f$、$M=\max_{[a,b]}f$，则对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。

??? note "证明"
    **要证**：对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。
    
    **已知**：定理 5.1 给出 $x_1,x_2\in[a,b]$ 使 $f(x_1)=m$、$f(x_2)=M$；命题 5.1（零点定理）。
    
    **第一步（端点层直接取到）**：$\mu=m$ 时取 $c=x_1$，$\mu=M$ 时取 $c=x_2$。
    
    **第二步（中间层用零点定理）**：设 $m<\mu<M$ 且 $x_1<x_2$，令 $F(x)=f(x)-\mu$，则 $F(x_1)=m-\mu<0$、$F(x_2)=M-\mu>0$，$F$ 在 $[x_1,x_2]$ 上连续，由命题 5.1 存在 $c\in(x_1,x_2)$ 使 $F(c)=0$；$x_2<x_1$ 时把两个端点对调，同样的论证给出 $c\in(x_2,x_1)$。
    
    **结论**：$f(c)=\mu$，即图象从 $m$ 到 $M$ 的每一层都被取到。$\square$

## 例题

!!! example "例 6.1（等价无穷小与替换）"
    求 $\lim_{x\to0}\dfrac{\sqrt[3]{1+2x}-1}{\ln(1+x)}$。

??? note "解答"
    分子是 $(1+u)^\alpha-1$ 的形状，取 $u=2x$、$\alpha=\frac{1}{3}$，由定义 3.1 的 $(1+x)^\alpha-1\sim\alpha x$ 得 $\sqrt[3]{1+2x}-1\sim\frac{1}{3}\cdot2x=\frac{2x}{3}$；分母 $\ln(1+x)\sim x$。
    
    分子分母都是乘除因子，由定理 3.1 可以整体替换：原式 $=\lim_{x\to0}\dfrac{2x/3}{x}=\dfrac{2}{3}$。
    
    和差不能这样换：若求 $\lim_{x\to0}\dfrac{\sqrt[3]{1+2x}-1-\frac{2x}{3}}{x^2}$，把 $\sqrt[3]{1+2x}-1$ 换成 $\frac{2x}{3}$ 就得到 $0$，而真实的主部是 $O(x^2)$ 的项——这正是定理 3.1 只允许乘除因子替换的原因。

!!! example "例 6.2（间断点分类）"
    求 $f(x)=\dfrac{x^2-1}{x^2-3x+2}$ 的间断点并分类。

??? note "解答"
    分母 $x^2-3x+2=(x-1)(x-2)$ 在 $x=1$ 与 $x=2$ 处为零，而这两点的去心邻域内 $f$ 有定义，故它们就是全部间断点。
    
    $x=1$：分子分母同含因子 $x-1$，约去后 $f(x)=\dfrac{x+1}{x-2}$（$x\ne1$），$\lim_{x\to1}f(x)=\dfrac{2}{-1}=-2$，两个单侧极限都存在且相等，属**可去间断点**；补定义 $f(1)=-2$ 后它在该点连续（定义 4.1）。
    
    $x=2$：$\lim_{x\to2}f(x)$ 的分子趋于 $3$、分母趋于 $0$，故极限不存在而趋于无穷（$x\to2^+$ 时 $(x-1)(x-2)>0$ 得 $+\infty$，$x\to2^-$ 时得 $-\infty$），属**无穷间断点**，是第二类。
    
    所以同一个函数可以同时出现可去与无穷两种间断，分类时逐点看单侧极限即可。

## 习题

1. 求 $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$。
2. 判断 $f(x)=\dfrac{e^{1/x}-1}{e^{1/x}+1}$ 在 $x=0$ 处的间断点类型。
3. 设 $f(x)=x^5-3x+1$，证明 $f$ 在 $(0,1)$ 与 $(1,2)$ 内各至少有一个零点。

??? note "习题答案"
    1. 提出公因子把差化成积：$\tan x-\sin x=\tan x(1-\cos x)$。两项都是乘除因子，由定义 3.1 有 $\tan x\sim x$、$1-\cos x\sim\dfrac{x^2}{2}$，两次用定理 3.1 得 $\tan x-\sin x\sim\dfrac{x^3}{2}$，故原式 $=\dfrac{1}{2}$。注意不能写成 $\tan x-\sin x\sim x-x=0$：和差替换不合法，这题的正确做法是先提出公因子。
    
    2. 只看单侧极限。$x\to0^+$ 时 $1/x\to+\infty$、$e^{1/x}\to+\infty$，分子分母同除 $e^{1/x}$ 得 $f(x)=\dfrac{1-e^{-1/x}}{1+e^{-1/x}}\to\dfrac{1-0}{1+0}=1$；$x\to0^-$ 时 $1/x\to-\infty$、$e^{1/x}\to0$，直接代入得 $f(x)\to\dfrac{0-1}{0+1}=-1$。
    
    两个单侧极限都存在但不相等，按定义 4.2 是**跳跃间断点**，属第一类；它不是可去间断点，因为补一个值也接不住两边。
    
    3. $f$ 是多项式，在 $\mathbb{R}$ 上连续（定义 4.1）。$f(0)=1>0$、$f(1)=1-3+1=-1<0$，故 $f(0)f(1)<0$，由命题 5.1 存在 $c_1\in(0,1)$ 使 $f(c_1)=0$；同样 $f(1)=-1<0$、$f(2)=32-6+1=27>0$，故 $f(1)f(2)<0$，存在 $c_2\in(1,2)$ 使 $f(c_2)=0$。两个区间不相交，所以 $c_1\ne c_2$，$f$ 至少有两个实根。零点定理只给存在性，不排除每个区间里还有更多根。

## 相关页面

- [一元函数微分学](single-variable-differential.md)：整组页面的概览与阅读顺序。
- [导数与中值定理](single-variable-differential-derivative.md)：把差商的极限取出来定义导数，本页的连续与极限法则在那里被反复使用。
- [Taylor 展开与极值](single-variable-differential-taylor.md)：把「阶数」升到任意 $n$，用于更难的极限与不等式。
- [实数系与数列](../real-analysis/lebl-reals-sequences.md)：确界原理与实数完备性，本页整体性质的证明都从这里取工具。
- [连续性与导数](../real-analysis/lebl-continuity-derivative.md)：连续、可导与单调性的更一般处理。
- [多元函数微分学](multivariable-differential.md)：把这里的极限换成二重极限、把连续换成多变量连续。
- 极限与连续函数的严格理论见 [数列极限理论](../analysis/sequence-limits.md)、[函数极限与连续函数](../analysis/function-limits-continuity.md)。

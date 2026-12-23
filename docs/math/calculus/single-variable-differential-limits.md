# 极限与连续

「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $A$」的严格含义是：对任意 $\varepsilon>0$ 都能找到 $\delta>0$，把「靠近」兑现成不等式。本页由此建立极限的四则运算、夹逼准则与两个重要极限，再用等价无穷小简化计算；最后把逐点连续提升为闭区间上的有界、最值与介值结论。

!!! tip "前置与后续"
    前置：[实数、序列与级数](../real-analysis/lebl-reals-sequences.md) 给出确界原理与致密性定理，本页闭区间上的证明会引用它们。后续：[导数与中值定理](single-variable-differential-derivative.md) 用差商的极限定义导数，[Taylor 展开与极值](single-variable-differential-taylor.md) 把局部近似升到任意阶。

## 1. 极限的 ε-δ 定义与四则运算

数列极限用 $\varepsilon$-$N$ 语言，函数极限用 $\varepsilon$-$\delta$ 语言；两者共享四则运算与夹逼准则，是后续全部计算的出发点。

!!! abstract "定义 1.1（数列极限）"
    若对任意 $\varepsilon>0$ 存在正整数 $N$，当 $n>N$ 时 $|a_n-A|<\varepsilon$，称数列 $\{a_n\}$ **收敛于** $A$，记作 $\lim_{n\to\infty}a_n=A$；否则称发散。

!!! abstract "定义 1.2（函数极限）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义。若对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$，称 $\lim_{x\to x_0}f(x)=A$。把邻域换成单侧邻域或 $x>M$、$x<-M$，即得 $x\to x_0^\pm$ 与 $x\to\pm\infty$ 的变体。

!!! abstract "定理 1.1（四则运算与复合）"
    设同一过程中 $\lim f=A$、$\lim g=B$（数列同理），则 $\lim(f\pm g)=A\pm B$，$\lim(fg)=AB$；当 $B\ne0$ 时 $\lim\frac fg=\frac AB$。又设 $\varphi$ 满足 $\lim_{y\to A}\varphi(y)=\varphi(A)$，则 $\lim \varphi(f(x))=\varphi(A)$。极限运算因此可以像代数运算一样进行。

??? note "证明"
    **要证**：和差、乘积、商的极限公式与复合公式成立。

    **已知**：定义 1.1、定义 1.2；$\lim f=A$、$\lim g=B$；$\lim_{y\to A}\varphi(y)=\varphi(A)$。

    **第一步（和差）**：对 $\varepsilon>0$，由定义 1.2 取 $\delta_1,\delta_2>0$，使 $0<|x-x_0|<\delta_1$ 时 $|f-A|<\varepsilon/2$、$0<|x-x_0|<\delta_2$ 时 $|g-B|<\varepsilon/2$。令 $\delta=\min\{\delta_1,\delta_2\}$，则 $0<|x-x_0|<\delta$ 时 $|(f\pm g)-(A\pm B)|<\varepsilon$；数列取公共的 $N$ 同理。

    **第二步（乘积）**：取 $\delta_3>0$ 使 $0<|x-x_0|<\delta_3$ 时 $|f-A|<1$，则 $|f|\le|A|+1$；取 $\delta_4>0$ 使 $0<|x-x_0|<\delta_4$ 时 $|g-B|<\varepsilon/(2(|A|+1))$，取 $\delta_5>0$ 使 $0<|x-x_0|<\delta_5$ 时 $|f-A|<\varepsilon/(2(|B|+1))$。令 $\delta=\min\{\delta_3,\delta_4,\delta_5\}$，则 $|fg-AB|\le|f||g-B|+|B||f-A|<\varepsilon$。

    **第三步（商）**：$B\ne0$ 时取 $\delta_6>0$ 使 $0<|x-x_0|<\delta_6$ 时 $|g-B|<\min\{|B|/2,\varepsilon|B|^2/2\}$，则 $|g|>|B|/2$，且 $\left|\dfrac1g-\dfrac1B\right|=\dfrac{|g-B|}{|B||g|}<\varepsilon$，故 $\lim\dfrac1g=\dfrac1B$；再由第二步的乘积法则得 $\lim\dfrac fg=A\cdot\dfrac1B=\dfrac AB$。

    **第四步（复合）**：对 $\varepsilon>0$，由 $\lim_{y\to A}\varphi(y)=\varphi(A)$ 取 $\eta>0$，使 $|y-A|<\eta$ 时 $|\varphi(y)-\varphi(A)|<\varepsilon$；再由 $\lim f=A$ 取 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\eta$（$f(x)=A$ 时不等式自然成立）。于是 $0<|x-x_0|<\delta$ 时 $|\varphi(f(x))-\varphi(A)|<\varepsilon$。

    **结论**：四种运算与复合都保持极限；数列情形只需把 $\delta$ 换成 $N$。$\square$

!!! abstract "定理 1.2（夹逼准则）"
    设 $g(x)\le f(x)\le h(x)$ 在 $x_0$ 的某去心邻域（或 $x$ 的无穷邻域）内成立，且 $\lim g=\lim h=A$，则 $\lim f=A$。数列情形：若 $a_n\le b_n\le c_n$ 且 $a_n,c_n\to A$，则 $b_n\to A$。夹逼准则把未知极限夹在两个已知极限之间。

??? note "证明"
    **要证**：$\lim_{x\to x_0}f(x)=A$。

    **已知**：$\lim g=\lim h=A$；$g\le f\le h$ 于 $0<|x-x_0|<\delta_0$。

    **第一步**：对 $\varepsilon>0$，由 $\lim g=\lim h=A$ 取 $\delta_1,\delta_2>0$，使 $0<|x-x_0|<\delta_1$ 时 $|g-A|<\varepsilon$、$0<|x-x_0|<\delta_2$ 时 $|h-A|<\varepsilon$。

    **第二步**：令 $\delta=\min\{\delta_0,\delta_1,\delta_2\}$，则 $0<|x-x_0|<\delta$ 时 $A-\varepsilon<g(x)\le f(x)\le h(x)<A+\varepsilon$。

    **结论**：$|f(x)-A|<\varepsilon$，由定义 1.2 得 $\lim f=A$；单侧、$x\to\infty$ 与数列情形同理。$\square$

## 2. 两个重要极限

第一个极限给出 $\sin x$ 在 $0$ 处的一阶行为；第二个极限定义自然对数的底，并给出对数与指数的一阶行为。两者都靠夹逼准则与实数完备性。

!!! abstract "定理 2.1（第一个重要极限）"
    $\lim_{x\to0}\dfrac{\sin x}{x}=1$。它给出 $\sin x$ 在 $0$ 处的一阶行为。

??? note "推导"
    **要证**：$\lim_{x\to0}\dfrac{\sin x}{x}=1$。

    **已知**：$0<x<\frac{\pi}{2}$ 时 $\sin x<x<\tan x$，故 $0<|x|<\frac{\pi}{2}$ 时 $|\sin x|\le|x|$；定理 1.2。

    **第一步**：$0<x<\frac{\pi}{2}$ 时各除以 $\sin x>0$，得 $1<\dfrac{x}{\sin x}<\dfrac1{\cos x}$，取倒数得 $\cos x<\dfrac{\sin x}{x}<1$。

    **第二步**：当 $|x|$ 充分小时，$0\le1-\cos x=2\sin^2\frac x2\le\frac{x^2}{2}\to0$，由定理 1.2 得 $\lim_{x\to0}\cos x=1$；于是 $x\to0^+$ 时两端趋于 $1$，由定理 1.2 得 $\dfrac{\sin x}{x}\to1$。$x<0$ 时 $\dfrac{\sin x}{x}$ 为偶函数，极限相同。

    **结论**：$\lim_{x\to0}\dfrac{\sin x}{x}=1$。$\square$

!!! abstract "定理 2.2（第二个重要极限）"
    $\lim_{x\to+\infty}\left(1+\dfrac1x\right)^x$ 与 $\lim_{x\to-\infty}\left(1+\dfrac1x\right)^x$ 都存在且相等，记此公共值为 $e$；等价地，$\lim_{x\to0}(1+x)^{1/x}=e$。该极限定义了常数 $e$。

??? note "证明"
    **要证**：两个无穷远处的极限存在且相等，共同记作 $e$，并有 $\lim_{x\to0}(1+x)^{1/x}=e$。

    **已知**：定义 1.1、定义 1.2；单调有界定理（见[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)）；定理 1.2。

    **第一步（数列）**：$a_n=(1+\frac1n)^n$ 由二项式展开得 $a_n=\sum_{k=0}^n\frac{n(n-1)\cdots(n-k+1)}{k!\,n^k}$，每一项随 $n$ 增大且多出一项，故单调递增；又每项不超过 $1/k!$，故 $a_n<1+1+\frac1{2!}+\cdots+\frac1{n!}<3$，由单调有界定理极限存在，记作 $e$。

    **第二步（函数极限）**：对 $x\ge1$ 取整数 $n\ge1$ 使 $n\le x<n+1$，则 $\left(1+\frac1{n+1}\right)^n<\left(1+\frac1x\right)^x<\left(1+\frac1n\right)^{n+1}$；两端分别等于 $\left(1+\frac1{n+1}\right)^{n+1}/\left(1+\frac1{n+1}\right)$ 与 $\left(1+\frac1n\right)^n\left(1+\frac1n\right)$。当 $x\to+\infty$ 时 $n\to\infty$，两端都趋于 $e$，由定理 1.2 得 $x\to+\infty$ 的结论。

    **第三步（负无穷与 $0$ 处）**：$x<0$ 时令 $x=-y$（$y\to+\infty$），则 $\left(1+\frac1x\right)^x=\left(1+\frac1{y-1}\right)^{y-1}\left(1+\frac1{y-1}\right)\to e$；再令 $t=1/x$，得 $t\to0^\pm$ 时 $(1+t)^{1/t}\to e$。

    **结论**：$x\to\pm\infty$ 时极限均为 $e$，且 $\lim_{x\to0}(1+x)^{1/x}=e$。$\square$

## 3. 等价无穷小与替换法则

等价无穷小把「趋于零的速度相同」变成可替换的记号。替换只对乘除因子生效；和差必须先提出主部。

!!! abstract "定义 3.1（无穷小与等价无穷小）"
    若 $\lim f=0$，称 $f$ 为该过程中的**无穷小**。设 $f,g$ 为同一过程中的无穷小且在该过程中 $g\ne0$，若 $\lim\frac fg=1$，记 $f\sim g$。由定理 2.1、定理 2.2 及复合与幂运算的极限法则，$x\to0$ 时有 $\sin x\sim x$、$\tan x\sim x$、$1-\cos x\sim\frac{x^2}{2}$、$\ln(1+x)\sim x$、$e^x-1\sim x$、$(1+x)^\alpha-1\sim\alpha x$（$\alpha\ne0$）。

!!! abstract "定理 3.1（等价无穷小替换）"
    设同一过程中 $f\sim f_1$、$g\sim g_1$，且 $f_1,g_1$ 在该过程中不为零。若 $\lim\frac{f_1}{g_1}$ 存在，则 $\lim\frac fg=\lim\frac{f_1}{g_1}$；若 $\lim f_1h$ 存在（$h$ 为同一过程中的函数），则 $\lim fh=\lim f_1h$。因此只有乘除因子可按等价关系直接替换。

??? note "证明"
    **要证**：$\lim\dfrac fg=\lim\dfrac{f_1}{g_1}$ 与 $\lim fh=\lim f_1h$。

    **已知**：定义 3.1，即 $\frac f{f_1}\to1$、$\frac g{g_1}\to1$；定理 1.1。

    **第一步**：$\dfrac fg=\dfrac{f_1}{g_1}\cdot\dfrac{f/f_1}{g/g_1}$；由定理 1.1，后一因子趋于 $1$，故 $\lim\dfrac fg=\lim\dfrac{f_1}{g_1}$。

    **第二步**：乘积情形 $fh=(f_1h)\cdot\dfrac f{f_1}$，同理由定理 1.1 得 $\lim fh=\lim f_1h$。

    **结论**：等价替换对乘除因子合法。$\square$

## 4. 连续与间断点分类

把函数值接住极限，就得到连续；连续加在闭区间上得到最值、介值与零点，间断点则按单侧极限分类。

!!! abstract "定义 4.1（连续）"
    设 $f$ 在 $x_0$ 的某邻域内有定义。若 $\lim_{x\to x_0}f(x)=f(x_0)$，称 $f$ 在 $x_0$ **连续**；等价地，记 $\Delta y=f(x_0+\Delta x)-f(x_0)$，则 $\lim_{\Delta x\to0}\Delta y=0$。若 $f$ 在区间 $I$ 上每点连续（端点按单侧），记 $f\in C(I)$。

!!! abstract "定义 4.2（间断点分类）"
    若 $f$ 在 $x_0$ 的去心邻域内有定义，但在 $x_0$ 无定义或不连续，则称 $x_0$ 为**间断点**。两个单侧极限都存在时为**第一类**：相等但不等于 $f(x_0)$（或 $f(x_0)$ 无定义）称**可去间断点**，不等称**跳跃间断点**；至少一侧极限不存在时为**第二类**：趋于 $\pm\infty$ 称**无穷间断点**，摆动无极限称**振荡间断点**。

典型例子：$x\sin\frac1x$ 在 $0$ 可去（补 $f(0)=0$ 即连续）；符号函数 $\operatorname{sgn}x$（$x>0$ 取 $1$、$x<0$ 取 $-1$、$\operatorname{sgn}0=0$）在 $0$ 跳跃；$\frac1x$ 在 $0$ 无穷；$\sin\frac1x$ 在 $0$ 振荡。

!!! abstract "命题 4.1（局部保号性）"
    设 $f$ 在 $x_0$ 连续且 $f(x_0)>0$，则存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>\dfrac{f(x_0)}{2}>0$；即 $f$ 在 $x_0$ 附近保持 $f(x_0)$ 的符号。

??? note "证明"
    **要证**：存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>f(x_0)/2$。

    **已知**：$f$ 在 $x_0$ 连续（定义 4.1）；定义 1.2；$f(x_0)>0$。

    **第一步（去心邻域）**：取 $\varepsilon=f(x_0)/2>0$，由定义 4.1 与定义 1.2 有 $\delta>0$ 使 $0<|x-x_0|<\delta$ 时 $|f(x)-f(x_0)|<\varepsilon$，即 $f(x)>f(x_0)/2$。

    **第二步（补上 $x=x_0$）**：$f(x_0)>f(x_0)/2$ 直接成立，与第一步合并即得结论。

    **结论**：$x_0$ 附近 $f$ 保持 $f(x_0)$ 的符号；$f(x_0)<0$ 时对 $-f$ 同理。$\square$

## 5. 闭区间上的整体性质

把每点连续加在闭区间上，局部性质会凝聚成整体结论：有界、取到最值、取遍中间值。证明依赖实数完备性（确界原理与致密性定理）。

!!! abstract "定理 5.1（有界性与最值定理）"
    设 $f$ 在 $[a,b]$ 上连续，则 $f$ 在 $[a,b]$ 上有界，且存在 $x_1,x_2\in[a,b]$ 使 $f(x_1)=\min_{x\in[a,b]}f(x)$、$f(x_2)=\max_{x\in[a,b]}f(x)$。闭区间与连续两个前提缺一不可。

??? note "证明"
    **要证**：$f$ 在 $[a,b]$ 上有界，且取到最大值与最小值。

    **已知**：$f$ 在 $[a,b]$ 上连续（定义 4.1）；确界原理与致密性定理（见[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)）。

    **第一步（有界）**：若 $f$ 无界，可取 $x_n\in[a,b]$ 使 $|f(x_n)|>n$。由致密性定理取子列 $x_{n_k}\to x_0\in[a,b]$，连续性给 $f(x_{n_k})\to f(x_0)$，与 $|f(x_{n_k})|>n_k\to\infty$ 矛盾。

    **第二步（最大值）**：令 $M=\sup_{x\in[a,b]}f(x)$。取 $x_n$ 使 $f(x_n)\to M$，由致密性定理取子列 $x_{n_k}\to x_0\in[a,b]$，连续性给 $f(x_0)=M$。对 $-f$ 用同法得最小值也取到。

    **结论**：$f$ 有界且同时取到最大值与最小值。$\square$

!!! abstract "命题 5.1（零点定理）"
    设 $f$ 在 $[a,b]$ 上连续且 $f(a)f(b)<0$，则存在 $c\in(a,b)$ 使 $f(c)=0$。零点定理只保证零点存在，不给出其位置。

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f(c)=0$。

    **已知**：$f$ 在 $[a,b]$ 上连续（定义 4.1）；不妨设 $f(a)<0<f(b)$；确界原理；命题 4.1。

    **第一步**：令 $S=\{x\in[a,b]:f(x)\le0\}$，则 $a\in S$ 且 $b$ 为 $S$ 的上界，故 $c=\sup S\in[a,b]$。

    **第二步**：取 $x_n\in S$、$x_n\to c$，连续性给 $f(c)\le0$。又 $f(a)<0$ 且 $f$ 在 $a$ 右连续，得 $f<0$ 于 $a$ 的某右邻域，故 $c>a$；同理 $f(b)>0$ 得 $f>0$ 于 $b$ 的某左邻域，故 $c<b$。因此 $c\in(a,b)$。

    **第三步**：若 $f(c)<0$，由命题 4.1 对 $-f$ 得 $f<0$ 于 $(c-\delta,c+\delta)$；取 $\delta$ 小使 $c+\delta/2<b$，则 $c+\delta/2\in S$，与 $c=\sup S$ 矛盾。故 $f(c)\ge0$，结合第二步得 $f(c)=0$。

    **结论**：存在 $c\in(a,b)$ 使 $f(c)=0$。$\square$

!!! abstract "推论 5.1（介值定理）"
    设 $f$ 在 $[a,b]$ 上连续，$m=\min_{x\in[a,b]}f(x)$、$M=\max_{x\in[a,b]}f(x)$，则对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。连续函数取遍最小值与最大值之间的一切值。

??? note "证明"
    **要证**：对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。

    **已知**：定理 5.1 给出 $x_1,x_2\in[a,b]$ 使 $f(x_1)=m$、$f(x_2)=M$；命题 5.1。

    **第一步**：$\mu=m$ 取 $c=x_1$，$\mu=M$ 取 $c=x_2$。

    **第二步**：设 $m<\mu<M$。若 $x_1<x_2$，令 $F=f-\mu$，则 $F$ 在 $[x_1,x_2]$ 连续且 $F(x_1)<0<F(x_2)$，由命题 5.1 存在 $c\in(x_1,x_2)$ 使 $F(c)=0$；$x_2<x_1$ 时对调端点。

    **结论**：每个中间值都被取到。$\square$

## 例题

!!! example "例 6.1（等价无穷小替换）"
    求 $\lim_{x\to0}\dfrac{\sqrt[3]{1+2x}-1}{\ln(1+x)}$。

??? note "解答"
    **求解**：分子是 $(1+u)^\alpha-1$ 的形状，取 $u=2x$、$\alpha=\frac13$，由定义 3.1 得 $\sqrt[3]{1+2x}-1\sim\frac{2x}{3}$；分母 $\ln(1+x)\sim x$。两者都是乘除因子，由定理 3.1 替换得原式 $=\lim_{x\to0}\frac{2x/3}{x}=\frac23$。

!!! example "例 6.2（间断点分类）"
    求 $f(x)=\dfrac{x^2-1}{x^2-3x+2}$ 的间断点并分类。

??? note "解答"
    **求解**：分母 $(x-1)(x-2)$ 在 $x=1,2$ 为零，故这两点是全部间断点。

    $x=1$：约去公因子 $x-1$ 后 $f(x)=\frac{x+1}{x-2}$（$x\ne1$），$\lim_{x\to1}f(x)=-2$，两个单侧极限都存在且相等，属**可去间断点**；补 $f(1)=-2$ 即连续。

    $x=2$：分子趋于 $3$、分母趋于 $0$（左负右正），故 $x\to2^-$ 时 $f\to-\infty$、$x\to2^+$ 时 $f\to+\infty$，属第二类**无穷间断点**。

## 习题

1. 求 $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$。
2. 设 $f(x)=x^5-3x+1$，证明 $f$ 在 $(0,1)$ 与 $(1,2)$ 内各至少有一个零点。

??? note "习题答案"
    **1.** 化为积：$\tan x-\sin x=\tan x(1-\cos x)$，故原式 $=\dfrac{\tan x}{x}\cdot\dfrac{1-\cos x}{x^2}$。由定义 3.1（$\tan x\sim x$、$1-\cos x\sim\frac{x^2}{2}$）得两因子分别趋于 $1$ 与 $\dfrac12$，乘积为 $\dfrac12$。若把 $\tan x$、$\sin x$ 分别换成 $x$ 会得 $0$：差的主部 $\dfrac{x^3}{2}$ 被一阶等价关系掩盖。

    **2.** $f$ 是多项式，在实轴上连续。$f(0)=1>0$，$f(1)=-1<0$，由命题 5.1 存在 $c_1\in(0,1)$ 使 $f(c_1)=0$；$f(1)<0<f(2)=27$，同得 $c_2\in(1,2)$。两区间不交，故 $c_1\ne c_2$；零点定理只给存在性。

## 相关页面

- [实数、序列与级数](../real-analysis/lebl-reals-sequences.md)：本页使用的确界原理与致密性定理。
- [导数与中值定理](single-variable-differential-derivative.md)：用差商极限定义导数，引用本页定理 1.1、1.2、2.1 与 5.1。
- [一元函数微分学](single-variable-differential.md)：本组页面的概览与阅读顺序。
- [微积分](index.md)：本区目录与阅读顺序。

# 递归式与主定理

分治算法的运行时间天然写成递归式：整体代价等于若干子问题的代价加上分解与合并的代价。本页先把递归式放进固定的代价模型，再给出代入法、递归树法与主方法三种求法，证明主定理并讨论取整、多项式间隙与 Akra–Bazzi 推广，最后用完整实例把分析流程走通。

!!! tip "前置与后续"
    前置：[渐进记号与算法分析](asymptotics.md) 中的 $\Theta$、$O$、$\Omega$ 与求和技巧。
    后续：[分治法](divide-conquer.md) 用递归式给最大子数组与 Strassen 算法定界，[快速排序](quicksort.md) 的期望分析也依赖本页结论。

## 1. 递归式与计算模型

分析一个递归算法，先要知道它的运行时间满足什么等式；只有固定输入规模与代价单位，“解递归式”才有确定含义。

!!! abstract "定义 1.1（递归式与输入规模）"
    沿用 [渐进记号与算法分析](asymptotics.md) 的**随机存取机**（random-access machine，RAM）模型，代价单位是基本指令条数，输入规模取 $n$：数组与排序问题取元素个数，图问题取 $|V|$ 与 $|E|$，数论问题取二进制长度。**递归式**（recurrence）是用函数在更小参数上的值来表示该函数自身，并附带**边界条件**（base case）的等式或不等式。分治算法的运行时间有统一形状：把规模为 $n$ 的问题分成 $a$ 个规模为 $n/b$ 的子问题，分解与合并分别耗时 $D(n)$、$C(n)$，则

    $$T(n)=\begin{cases}\Theta(1), & n\le n_0,\\ aT(n/b)+D(n)+C(n), & n>n_0.\end{cases}$$

    解递归式指求出 $T(n)$ 的渐进阶，不追究常数因子。

读法：边界条件不可省，否则递推式不能唯一确定一个解；分治分析中常把 $D(n)+C(n)$ 合并成一个正函数 $f(n)$，于是只需研究 $T(n)=aT(n/b)+f(n)$。

## 2. 三种求解手段与分水岭函数

三种手段回答同一个问题，但分工不同：代入法负责严格验证，递归树负责产生猜想与直觉，主方法把一整类形状的答案一次性给出。

**代入法**（substitution method）先猜解的形式，再用数学归纳法验证常数取法；它对“怎么猜”没有指导，但能把猜想变成严格证明。**递归树法**（recursion tree method）把递归式展开成一棵树并逐层求和，既给出猜想，也说明猜想的来源。**主方法**（master method）则对 $T(n)=aT(n/b)+f(n)$ 这一类递归式直接给出答案。

三种手段并不互斥：分析时通常先用递归树或经验产生猜想，再用代入法验证，或用主定理直接确认落点。

!!! abstract "定义 2.1（分水岭函数）"
    对 $T(n)=aT(n/b)+f(n)$（$a\ge1$，$b>1$，$f$ 为正函数），称 $n^{\log_b a}$ 为**分水岭函数**。递归树展开 $\log_b n$ 层后叶子数为 $a^{\log_b n}$，由恒等式 $a^{\log_b n}=n^{\log_b a}$，它等于叶子总代价 $\Theta(n^{\log_b a})$ 的阶；比较 $f(n)$ 与这个函数，就是比较每层代价与叶子代价。

读法：$f(n)$ 相对分水岭函数多项式地小、同阶还是多项式地大，正是主方法的分类依据。

实际操作用代入法还有两个技巧：**变量替换**令 $n=2^m$，把根号或乘除变成加减；当 $\Theta$ 的常数一时凑不上，先猜一个略强的界（如多带一个低阶项）再归纳，往往比反复调常数更省事。

## 3. 主定理与层和性质

主方法把递归树的三类“重量分布”写成三条可引用的结论。证明分两层：先估每层代价之和，再把层和与叶子代价相加。

!!! abstract "引理 3.1（递归树的层和）"
    设 $T(n)=aT(n/b)+f(n)$，$a\ge1$，$b>1$，$L=\log_b n$。递归树第 $i$ 层（$0\le i<L$）有 $a^i$ 个规模为 $n/b^i$ 的结点，该层总代价为 $a^if(n/b^i)$。于是

    - 若存在 $\varepsilon>0$ 使 $f(n)=O(n^{\log_b a-\varepsilon})$，则 $\sum_{i=0}^{L-1}a^if(n/b^i)=O(n^{\log_b a})$；
    - 若存在 $k\ge0$ 使 $f(n)=\Theta(n^{\log_b a}\lg^k n)$，则 $\sum_{i=0}^{L-1}a^if(n/b^i)=\Theta(n^{\log_b a}\lg^{k+1}n)$。

??? note "证明"
    **要证**：上述两种情形下第 $0$ 层到第 $L-1$ 层的代价之和的界。

    **已知**：第 $i$ 层有 $a^i$ 个结点、每个代价 $f(n/b^i)$；结点数由对深度归纳得到——第 $0$ 层为根，每个结点展开 $a$ 个孩子，故第 $i$ 层有 $a^i$ 个规模 $n/b^i$ 的结点。

    情形 1：设 $f(n)\le c\,n^{\log_b a-\varepsilon}$。第 $i$ 层每项满足

    $$a^if\!\left(\frac{n}{b^i}\right)\le c\,n^{\log_b a-\varepsilon}\left(\frac{a}{b^{\log_b a-\varepsilon}}\right)^i=c\,n^{\log_b a-\varepsilon}b^{\varepsilon i},$$

    这里用了 $b^{\log_b a}=a$。对 $i=0,\dots,L-1$ 求和并用 $b^{\varepsilon L}=n^{\varepsilon}$，得

    $$\sum_{i=0}^{L-1}a^if\!\left(\frac{n}{b^i}\right)\le c\,n^{\log_b a-\varepsilon}\cdot\frac{b^{\varepsilon L}-1}{b^{\varepsilon}-1}\le\frac{c}{b^{\varepsilon}-1}n^{\log_b a}.$$

    情形 2：设 $f(n)=\Theta(n^{\log_b a}\lg^k n)$。第 $i$ 层总代价为

    $$a^i\Theta\!\left(\frac{n^{\log_b a}}{a^i}(\lg n-i\lg b)^k\right)=\Theta\big(n^{\log_b a}(\lg n-i\lg b)^k\big),$$

    对 $i=0,\dots,L-1$ 求和，由 $\sum_{j=1}^{m}j^k=\Theta(m^{k+1})$ 与 $L=\Theta(\lg n)$，得到 $\Theta(n^{\log_b a}\lg^{k+1}n)$。$\square$

!!! abstract "定理 3.2（主定理，master theorem）"
    设 $a\ge1$、$b>1$ 为常数，$f$ 为正函数，$T(n)=aT(n/b)+f(n)$，其中 $n/b$ 解释为 $\lfloor n/b\rfloor$ 或 $\lceil n/b\rceil$，边界情形 $T(n)=\Theta(1)$。记 $n^{\log_b a}$ 为分水岭函数，则

    1. 若存在 $\varepsilon>0$ 使 $f(n)=O(n^{\log_b a-\varepsilon})$，则 $T(n)=\Theta(n^{\log_b a})$；
    2. 若存在 $k\ge0$ 使 $f(n)=\Theta(n^{\log_b a}\lg^k n)$，则 $T(n)=\Theta(n^{\log_b a}\lg^{k+1}n)$；
    3. 若存在 $\varepsilon>0$ 使 $f(n)=\Omega(n^{\log_b a+\varepsilon})$，且存在常数 $c<1$ 与 $n_0$，使 $n\ge n_0$ 时 $a f(n/b)\le c f(n)$，则 $T(n)=\Theta(f(n))$。

    情形 3 的条件 $a f(n/b)\le c f(n)$ 称**正则条件**（regularity condition），它排除 $f$ 在相邻规模间剧烈振荡的情形。

??? note "证明"
    **要证**：三种情形下 $T(n)$ 的界。

    **已知**：引理 3.1 的层和结论；叶子层共 $a^{\log_b n}=n^{\log_b a}$ 个结点，每个代价 $\Theta(1)$，故叶子层总代价 $\Theta(n^{\log_b a})$。以下设 $n$ 为 $b$ 的幂使层数恰为 $L=\log_b n$；一般 $n$ 的取整只会改变常数因子，不改变阶。

    情形 1：由引理 3.1 层和为 $O(n^{\log_b a})$，加上叶子层仍为 $O(n^{\log_b a})$，再由叶子层得下界，故 $T(n)=\Theta(n^{\log_b a})$。

    情形 2：层和为 $\Theta(n^{\log_b a}\lg^{k+1}n)$，叶子层 $\Theta(n^{\log_b a})$ 是低阶项，故 $T(n)=\Theta(n^{\log_b a}\lg^{k+1}n)$。

    情形 3：由正则条件反复迭代得 $a^if(n/b^i)\le c^if(n)$，故层和不超过

    $$\sum_{i=0}^{L-1}a^if\!\left(\frac{n}{b^i}\right)\le f(n)\sum_{i=0}^{\infty}c^i=\frac{f(n)}{1-c}=O(f(n)).$$

    由 $f(n)=\Omega(n^{\log_b a+\varepsilon})$ 得 $n^{\log_b a}=O(f(n))$，故叶子层也是 $O(f(n))$。根结点代价 $f(n)$ 给出下界，于是 $T(n)=\Theta(f(n))$。$\square$

三种情形的直觉来自代价在递归树上的位置：情形 1 的代价集中在叶子，情形 2 各层代价相当、逐层累积出对数因子，情形 3 的代价集中在根。

!!! abstract "推论 3.3（多项式情形的速查形式）"
    对 $T(n)=aT(n/b)+cn^d$（$a\ge1$，$b>1$，$c>0$，$d\ge0$），比较 $d$ 与 $\log_b a$：

    - $d<\log_b a$ 时 $T(n)=\Theta(n^{\log_b a})$；
    - $d=\log_b a$ 时 $T(n)=\Theta(n^d\lg n)$；
    - $d>\log_b a$ 时 $T(n)=\Theta(n^d)$。

??? note "推导"
    **目标**：把 $f(n)=cn^d$ 代入定理 3.2 的三条情形。

    $d<\log_b a$ 时取 $\varepsilon=(\log_b a-d)/2$，则 $cn^d=O(n^{\log_b a-\varepsilon})$，落入情形 1。$d=\log_b a$ 时 $f(n)=\Theta(n^{\log_b a}\lg^0 n)$，落入情形 2 且 $k=0$，得 $\Theta(n^d\lg n)$。$d>\log_b a$ 时 $f(n)=\Omega(n^{\log_b a+\varepsilon})$ 对 $\varepsilon=(d-\log_b a)/2$ 成立，且 $a f(n/b)=a c(n/b)^d=(a/b^d)f(n)$，因 $a/b^d<1$，正则条件以 $c_0=a/b^d$ 成立，落入情形 3。$\square$

## 4. 完整分析实例

下面三个例子覆盖三种手段：递归树给出答案，主定理处理成类情形，代入法把猜想验证到底。每次分析都先认出 $a,b,f$，再检查适用条件。

!!! example "例 4.1（递归树求 $T(n)=3T(n/4)+cn^2$）"
    用递归树求 $T(n)=3T(n/4)+cn^2$（$c>0$）的渐进阶，并说明根为什么占主导。

??? note "解答"
    第 $i$ 层有 $3^i$ 个结点、每个规模 $n/4^i$，该层总代价为

    $$3^i\cdot c\left(\frac{n}{4^i}\right)^2=cn^2\left(\frac{3}{16}\right)^i .$$

    叶子层总代价 $\Theta(n^{\log_4 3})$ 比 $n^2$ 低阶，而各层代价构成公比 $3/16<1$ 的等比级数，故

    $$T(n)\le cn^2\sum_{i=0}^{\infty}\left(\frac{3}{16}\right)^i=\frac{16}{13}cn^2=O(n^2),$$

    根结点代价 $cn^2$ 又给出 $T(n)=\Omega(n^2)$，故 $T(n)=\Theta(n^2)$，与“根占主导”一致。$\square$

!!! example "例 4.2（主定理的三种落点）"
    求 $T(n)=9T(n/3)+n$、$T(n)=T(2n/3)+1$、$T(n)=3T(n/4)+n\lg n$ 的解。

??? note "解答"
    三者都先算分水岭函数 $n^{\log_b a}$。

    - $a=9$，$b=3$，$\log_3 9=2$，$f(n)=n=O(n^{2-1})$，落入情形 1，$T(n)=\Theta(n^2)$。
    - $a=1$，$b=3/2$，$\log_{3/2}1=0$，$f(n)=1=\Theta(n^0)$，落入情形 2（$k=0$），$T(n)=\Theta(\lg n)$。
    - $a=3$，$b=4$，$\log_4 3\approx0.79$，$f(n)=n\lg n=\Omega(n^{\log_4 3+\varepsilon})$（取 $\varepsilon=0.1$）；正则条件 $3\cdot\frac n4\lg\frac n4\le\frac34 n\lg n$ 对充分大的 $n$ 成立，取 $c=3/4<1$，故 $T(n)=\Theta(n\lg n)$。$\square$

!!! example "例 4.3（代入法验证归并排序的上界）"
    设 $T(1)=1$，$T(n)=2T(\lfloor n/2\rfloor)+n$（$n\ge2$）。用代入法证明 $T(n)=O(n\lg n)$。

??? note "解答"
    猜测 $T(n)\le 2n\lg n$，对 $n$ 归纳。$n=2$ 时 $T(2)=4=2\cdot2\lg2$；$n=3$ 时 $T(3)=5\le6\lg3$。设 $2\le m<n$ 时结论成立，对 $n\ge4$ 有 $\lfloor n/2\rfloor\ge2$，由 $\lfloor n/2\rfloor\le n/2$ 及 $x\lg x$ 在 $x\ge1$ 上单调递增，

    $$T(n)\le 2\cdot2\left\lfloor\frac n2\right\rfloor\lg\left\lfloor\frac n2\right\rfloor+n\le4\cdot\frac n2\lg\frac n2+n=2n\lg n-n\le2n\lg n.$$

    归纳完成，故 $T(n)=O(n\lg n)$。代入法的要点是让归纳假设中的常数与边界条件匹配，并在需要时先证明一个略强的界。$\square$

三个例子合起来就是一次完整分析：辨认 $a,b,f$，求出分水岭函数，检查多项式间隙与正则条件，再用对应方法收尾。

## 5. 常见陷阱

主定理只覆盖 $f$ 与分水岭函数相差多项式因子的递归式；套公式之前先核对间隙、正则条件与缩小倍数。

**多项式间隙。** 情形 1 与情形 3 都要求存在 $\varepsilon>0$。若 $f$ 与分水岭函数只差一个对数因子，三条情形都不适用：例如 $T(n)=2T(n/2)+n/\lg n$ 的分水岭是 $n$，而 $n/\lg n$ 既不是 $O(n^{1-\varepsilon})$ 也不是 $\Omega(n^{1+\varepsilon})$，它的解是 $\Theta(n\lg\lg n)$。

对多路不等分的递归式 $T(n)=\sum_{i=1}^{k}a_iT(n/b_i)+f(n)$（$a_i>0$，$b_i>1$，$f$ 为正且存在 $d$ 使 $f(n)=O(n^d)$），**Akra–Bazzi 方法**（Akra–Bazzi theorem）令 $p$ 为

$$\sum_{i=1}^{k}a_i b_i^{-p}=1$$

的唯一实根，则

$$T(n)=\Theta\left(n^{p}\left(1+\int_{1}^{n}\frac{f(x)}{x^{p+1}}\,\mathrm{d}x\right)\right).$$

左端关于 $p$ 严格递减且从 $+\infty$ 趋于 $0$，故根唯一；积分常由换元算出。

**正则条件。** 情形 3 不能只检查 $f(n)=\Omega(n^{\log_b a+\varepsilon})$：还须有 $a f(n/b)\le c f(n)$（某 $c<1$），否则层和的几何级数论证不成立，不能下 $T(n)=\Theta(f(n))$。

**缩小倍数。** 分水岭函数中的 $b$ 必须是递归式里的缩小倍数：$T(n)=2T(n/4)+n$ 的分水岭是 $n^{\log_4 2}=n^{1/2}$，不是 $n$。另外 $n/b$ 的取整不改变各界的阶，但放缩时要按 $\lfloor n/b\rfloor\le n/b$ 的方向进行。

**边界条件。** $T(1)=\Theta(1)$ 是递推式的一部分，代入法的基例必须单独验证（如例 4.3 的 $n=2,3$）。

**取整。** 主定理的界不因 $\lfloor n/b\rfloor$ 或 $\lceil n/b\rceil$ 改变，但归纳放缩时要用 $\lfloor n/b\rfloor\le n/b$ 这一正确方向。

## 例题

!!! example "例 6.1（对数因子的平方）"
    求 $T(n)=2T(n/2)+n\lg n$ 的解，并用递归树核对。

??? note "解答"
    分水岭函数为 $n^{\log_2 2}=n$，$f(n)=n\lg n=\Theta(n\lg n)$，落入定理 3.2 情形 2（$k=1$），故 $T(n)=\Theta(n\lg^2 n)$。注意情形 2 的 $k$ 可以是任意非负整数，不要只记 $k=0$。

    递归树核对：第 $i$ 层总代价 $2^i\frac{n}{2^i}\lg\frac{n}{2^i}=n(\lg n-i)$，从 $i=0$ 加到 $\lg n-1$ 得 $n\sum_{j=1}^{\lg n}j=\frac{n\lg n(\lg n+1)}{2}=\Theta(n\lg^2 n)$。$\square$

!!! example "例 6.2（不等分的递归式）"
    求 $T(n)=T(n/3)+T(2n/3)+\Theta(n)$ 的解。

??? note "解答"
    用 Akra–Bazzi 方法：$3^{-p}+(2/3)^p=1$，$p=1$ 时左边为 $\frac13+\frac23=1$，由唯一性 $p=1$，故

    $$T(n)=\Theta\left(n\left(1+\int_1^n\frac{x}{x^2}\,\mathrm{d}x\right)\right)=\Theta(n\lg n).$$

    递归树也可核对：每层子问题规模之和恒为 $n$、该层总代价 $\Theta(n)$，最深路径沿 $2n/3$ 分支，深度 $\log_{3/2}n$，故 $T(n)=\Theta(n\log_{3/2}n)=\Theta(n\lg n)$。$\square$

## 习题

1. 用递归树求 $T(n)=4T(n/2)+n^2$ 的解，并指出它落在主定理的哪一种情形。
2. 主定理能否直接用于 $T(n)=4T(n/2)+n^2\lg n$？若能，求出解。
3. 用 Akra–Bazzi 方法求 $T(n)=2T(n/4)+\sqrt n$ 的解。

??? note "习题答案"
    **1.** 第 $i$ 层有 $4^i$ 个规模 $n/2^i$ 的结点，该层总代价 $4^i(n/2^i)^2=n^2$，共 $\lg n$ 层，故 $T(n)=\Theta(n^2\lg n)$；$\log_2 4=2=d$，落入定理 3.2 情形 2（$k=0$）。

    **2.** 能。$f(n)=n^2\lg n=\Theta(n^{\log_2 4}\lg^1 n)$，属于情形 2 且 $k=1$，故 $T(n)=\Theta(n^2\lg^2 n)$。

    **3.** $2\cdot4^{-p}=1$ 即 $4^p=2$，得 $p=1/2$，于是

    $$T(n)=\Theta\left(n^{1/2}\left(1+\int_1^n\frac{x^{1/2}}{x^{3/2}}\,\mathrm{d}x\right)\right)=\Theta\left(\sqrt n\,(1+\ln n)\right)=\Theta(\sqrt n\lg n).$$

## 相关页面

- 先修：[渐进记号与算法分析](asymptotics.md)
- 后续：[分治法](divide-conquer.md)、[简单排序与比较排序下界](elementary-sorting.md)、[快速排序](quicksort.md)
- 对照：[概率分析与随机化算法](probabilistic.md)、[摊还分析](amortized.md)
- 应用/延伸：[NP 完全性](topics/np.md)

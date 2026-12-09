# 递归式与主定理

分治算法的运行时间天然写成递归式：整体代价等于若干子问题的代价加上分解与合并的代价。本页给出求解这类递归式的三种主要手段——代入法、递归树法与主方法，证明主定理的三种情形，并介绍适用范围更广的 Akra–Bazzi 方法。

!!! tip "前置与后续"
    前置：[渐进记号与算法分析](asymptotics.md) 中的 $\Theta$、$O$、$\Omega$ 与求和技巧。后续：[分治法](divide-conquer.md) 中的最大子数组与 Strassen 算法都要解递归式，[简单排序与比较排序下界](elementary-sorting.md) 与 [快速排序](quicksort.md) 的分析也依赖本页结论。

## 1. 递归式与分治运行时间

!!! abstract "定义 1.1（递归式）"
    **递归式**（recurrence）是用函数在更小参数上的取值来表达该函数自身的等式或不等式，通常附带**边界条件**（base case）。

    分治算法的运行时间有统一形状：若规模为 $n$ 的问题被分解为 $a$ 个规模为 $n/b$ 的子问题，分解耗时为 $D(n)$、合并耗时为 $C(n)$，则

    $$T(n)=\begin{cases}\Theta(1), & n\le c,\\ aT(n/b)+D(n)+C(n), & n>c.\end{cases}$$

    解递归式就是求出 $T(n)$ 的渐进阶，而不追究常数因子。

求解递归式有三种层次不同的手段。**代入法**最简单也最可靠：先猜出答案，再用归纳法验证常数取法，但对“怎么猜”没有指导。**递归树法**把递归展开成一棵树，用树的总代价组织猜测。**主方法**则是把一整类递归式的答案一次性给出，代价是它只适用于 $aT(n/b)+f(n)$ 这种形状。

## 2. 代入法

代入法分两步：先猜一个解的形式，再用数学归纳法证明它确实满足递归式与边界条件。猜解可以来自递归树、来自对同类问题的经验，或者来自对解的常数做微调（先证上界再证下界，常数不匹配时不断放松）。

!!! example "例 2.1（代入法求归并排序）"
    用代入法证明 $T(n)=2T(\lfloor n/2\rfloor)+cn$（$c>0$，$T(1)=d$）有解 $T(n)=\Theta(n\lg n)$。

??? note "解答"
    **上界**：猜测 $T(n)\le cn\lg n$ 对所有更小的规模成立。由 $\lfloor n/2\rfloor\le n/2$ 与 $\lg$ 的单调性，$\lg\lfloor n/2\rfloor\le\lg(n/2)=\lg n-1$，故

    $$T(n)\le 2c\left\lfloor\frac{n}{2}\right\rfloor\lg\left\lfloor\frac{n}{2}\right\rfloor+cn\le cn(\lg n-1)+cn=cn\lg n .$$

    **下界**：猜测 $T(n)\ge \frac{c}{4}n\lg n$（下界常数取多少不影响阶）。对 $n\ge 2$ 有 $\lfloor n/2\rfloor\ge\frac{n-1}{2}$ 与 $\lg\frac{n-1}{2}\ge\lg n-2$，于是

    $$T(n)\ge 2\cdot\frac{c}{4}\cdot\frac{n-1}{2}\lg\frac{n-1}{2}+cn\ge\frac{c}{4}(n-1)(\lg n-2)+cn=\frac{c}{4}n\lg n+\left(\frac{cn}{2}+\frac{c}{2}-\frac{c}{4}\lg n\right)\ge\frac{c}{4}n\lg n .$$

    最后一步只需 $n\ge 4$：此时括号内 $\frac{cn}{2}$ 一项远大于 $\frac{c}{4}\lg n$。

    两式合并得 $T(n)=\Theta(n\lg n)$。注意上界恰好卡住，下界多出的线性项被抛弃，这是代入法的常规操作：**证明比需要的更强的界反而更容易**。$\square$

!!! abstract "命题 2.2（取整不改变阶）"
    若 $T$ 单调不减且 $T(n)=aT(n/b)+f(n)$ 的解为 $\Theta(g(n))$，则把 $n/b$ 换成 $\lfloor n/b\rfloor$ 或 $\lceil n/b\rceil$ 后解的阶不变（$a\ge 1$，$b>1$，$f$ 为多项式增长的正函数）。

??? note "证明"
    **要证**：设 $T(n)=aT(\lfloor n/b\rfloor)+f(n)$ 且 $T$ 单调不减，则 $T(n)=\Theta(g(n))$；把取整换成 $\lceil n/b\rceil$ 时同理，其中 $g$ 是取整前递归式 $S(n)=aS(n/b)+f(n)$ 的解的阶。

    以 $\lfloor\cdot\rfloor$ 为例。由 $\lfloor n/b\rfloor\le n/b$ 与 $T$ 单调不减，$T(n)\le aT(n/b)+f(n)$，故 $T(n)$ 不超过“无取整”递归式的解，上界成立。

    下界需要一点耐心。设 $S(n)$ 是把 $n/b$ 视为实数时该递归式的解，即满足 $S(n)=aS(n/b)+f(n)$。反复展开 $k$ 层后参数不小于 $n/b^k-1$：每层的损失不超过 $(b-1)/b$，累计是公比 $1/b$ 的几何级数，总和小于 $1$。于是 $T(n)\ge S(n)-O(1)\cdot\sum_i a^i$，而该和不超过 $n^{\log_b a}$ 的常数倍，是解的低阶项。

    极限情形 $n$ 很小时由边界条件覆盖，故取整只改变解的常数因子与低阶项。$\square$

另一种常用技巧是**变量替换**：把 $n$ 换成 $2^m$ 之类，使根号或乘除变成加减。

## 3. 递归树法

递归树把递归式展开成树：根是代价 $f(n)$，它生出 $a$ 个孩子，每个孩子是规模 $n/b$ 的子问题的代价 $f(n/b)$，如此递归，直到规模降到常数。把所有结点代价相加就是 $T(n)$。

!!! abstract "定理 3.1（递归树求和）"
    设 $T(n)=aT(n/b)+f(n)$，$a\ge 1$，$b>1$，$n$ 为 $b$ 的幂，$T(1)=\Theta(1)$。则递归树高 $\log_b n$，第 $i$ 层（$0\le i<\log_b n$）有 $a^i$ 个结点、每个代价 $f(n/b^i)$，叶子层有 $a^{\log_b n}=n^{\log_b a}$ 个结点，且

    $$T(n)=\sum_{i=0}^{\log_b n-1}a^if\!\left(\frac{n}{b^i}\right)+\Theta\left(n^{\log_b a}\right).$$

??? note "证明"
    **要证**：递归树第 $i$ 层（$0\le i<\log_b n$）有 $a^i$ 个结点、每个代价 $f(n/b^i)$，叶子层总代价为 $\Theta(n^{\log_b a})$，故 $T(n)=\sum_{i=0}^{\log_b n-1}a^if(n/b^i)+\Theta(n^{\log_b a})$。

    对展开深度归纳。深度 $0$ 只有一个根，代价 $a^0f(n/b^0)=f(n)$。设深度 $i$ 有 $a^i$ 个规模为 $n/b^i$ 的结点，则每个结点按递归式再展开出 $a$ 个规模为 $n/b^{i+1}$ 的孩子，故深度 $i+1$ 有 $a^{i+1}$ 个结点、每个代价 $f(n/b^{i+1})$。

    当 $n/b^i<1$ 即 $i=\lceil\log_b n\rceil$ 时停止展开，此时每个叶子对应一个 $T(1)=\Theta(1)$，叶子总数 $a^{\lceil\log_b n\rceil}$。由 $a^{\log_b n}=n^{\log_b a}$（取对数即 $\log_b n\cdot\log_b a$ 与 $\log_b a\cdot\log_b n$ 相等），叶子总代价为 $\Theta(n^{\log_b a})$。把各层代价与叶子代价相加，即得 $T(n)=\sum_{i=0}^{\log_b n-1}a^if(n/b^i)+\Theta(n^{\log_b a})$。$\square$

!!! example "例 3.1（递归树求解 $T(n)=3T(n/4)+cn^2$）"
    用递归树求出 $T(n)=3T(n/4)+cn^2$ 的渐进阶。

??? note "解答"
    第 $i$ 层有 $3^i$ 个结点，每个规模 $n/4^i$，该层总代价为

    $$3^i\,c\left(\frac{n}{4^i}\right)^2=cn^2\left(\frac{3}{16}\right)^i.$$

    这是一个公比 $3/16<1$ 的等比级数，逐层求和

    $$T(n)\le cn^2\sum_{i=0}^{\infty}\left(\frac{3}{16}\right)^i=\frac{16}{13}cn^2=O(n^2),$$

    又 $T(n)\ge cn^2$（根结点代价），故 $T(n)=\Theta(n^2)$。叶子层共 $3^{\log_4 n}=n^{\log_4 3}\approx n^{0.79}$ 个结点，确实比 $n^2$ 低阶，与“根代价占主导”的直觉一致。$\square$

递归树的价值在于它同时给出**猜想的答案**和**猜想的来源**：若每层代价几何递减，则根占主导；若每层代价相同，则总代价等于层数乘单层代价，多出一个 $\lg n$ 因子。这两种情形正是主定理第一条与第二条。

## 4. 主方法

!!! abstract "定理 4.1（主定理，master theorem）"
    设 $a\ge 1$、$b>1$ 为常数，$f(n)$ 为正函数，$T(n)=aT(n/b)+f(n)$，其中 $n/b$ 解释为 $\lfloor n/b\rfloor$ 或 $\lceil n/b\rceil$。记 $n^{\log_b a}$ 为**分水岭函数**，则

    1. 若存在 $\varepsilon>0$ 使 $f(n)=O(n^{\log_b a-\varepsilon})$，则 $T(n)=\Theta(n^{\log_b a})$；
    2. 若存在 $k\ge 0$ 使 $f(n)=\Theta(n^{\log_b a}\lg^k n)$，则 $T(n)=\Theta(n^{\log_b a}\lg^{k+1}n)$；
    3. 若存在 $\varepsilon>0$ 使 $f(n)=\Omega(n^{\log_b a+\varepsilon})$，且存在常数 $c<1$ 与 $n_0$，使 $n\ge n_0$ 时 $a\,f(n/b)\le cf(n)$，则 $T(n)=\Theta(f(n))$。

    情形 3 中的条件 $a f(n/b)\le cf(n)$ 称为**正则条件**（regularity condition），它排除了 $f$ 在相邻规模间剧烈振荡的情形。

主定理的直观是“比较分水岭函数与 $f$ 的阶”：情形 1 中叶子占主导（代价集中在树底），情形 2 中每层代价相当（多出一个对数因子），情形 3 中根占主导（代价集中在树顶）。三种情形恰好覆盖了这棵递归树所有可能的“重量分布”。

!!! abstract "推论 4.2（最常用的速查形式）"
    对 $T(n)=aT(n/b)+\Theta(n^d)$（$a\ge 1$，$b>1$，$d\ge 0$），记 $\log_b a$ 与 $d$ 比较：

    - $d<\log_b a$ 时 $T(n)=\Theta(n^{\log_b a})$；
    - $d=\log_b a$ 时 $T(n)=\Theta(n^d\lg n)$；
    - $d>\log_b a$ 时 $T(n)=\Theta(n^d)$。

!!! example "例 4.1（主定理的三种落点）"
    求下列递归式的解：$T(n)=9T(n/3)+n$；$T(n)=T(2n/3)+1$；$T(n)=3T(n/4)+n\lg n$。

??? note "解答"
    三者都以 $n/b$ 为参数，先算各自的分水岭函数。

    - $a=9,b=3$，$\log_3 9=2$，$f(n)=n=O(n^{2-1})$ 落入情形 1，故 $T(n)=\Theta(n^2)$。
    - $a=1,b=3/2$，$\log_{3/2}1=0$，$f(n)=1=\Theta(n^0)$ 落入情形 2（$k=0$），故 $T(n)=\Theta(\lg n)$。
    - $a=3,b=4$，$\log_4 3\approx 0.79$，$f(n)=n\lg n=\Omega(n^{0.79+\varepsilon})$；检验正则条件：$3\cdot\frac{n}{4}\lg\frac{n}{4}\le\frac34 n\lg n$，取 $c=3/4<1$ 成立，故 $T(n)=\Theta(n\lg n)$。$\square$

主定理有一条容易踩空的边界：情形 1 与情形 3 都要求**多项式间隙**（存在 $\varepsilon>0$），而 $f$ 与分水岭函数只差一个对数因子时，只能落进情形 2。例如 $T(n)=2T(n/2)+n/\lg n$ 不满足任何一条情形——它的解是 $\Theta(n\lg\lg n)$，需要下一节的 Akra–Bazzi 方法。

## 5. 主定理的证明

证明分两步：先用递归树把 $T(n)$ 写成“各层代价之和加叶子代价”，再对三种情形分别估这个和。

!!! abstract "引理 5.1（两种情形下的层和）"
    沿用定理 4.1 的记号，设 $L=\log_b n$。

    - 若 $f(n)=O(n^{\log_b a-\varepsilon})$，则 $\sum_{i=0}^{L-1}a^if(n/b^i)=O(n^{\log_b a})$；
    - 若 $f(n)=\Theta(n^{\log_b a}\lg^k n)$，则 $\sum_{i=0}^{L-1}a^if(n/b^i)=\Theta(n^{\log_b a}\lg^{k+1}n)$。

??? note "证明"
    **要证**：情形 1 中层和 $\sum_{i=0}^{L-1}a^if(n/b^i)=O(n^{\log_b a})$；情形 2 中层和等于 $\Theta(n^{\log_b a}\lg^{k+1}n)$，这里 $L=\log_b n$。

    **第一种情形。** 设 $f(n)\le c\,n^{\log_b a-\varepsilon}$。代入第 $i$ 层：

    $$a^if\!\left(\frac{n}{b^i}\right)\le a^i c\left(\frac{n}{b^i}\right)^{\log_b a-\varepsilon}=c\,n^{\log_b a-\varepsilon}\left(\frac{a}{b^{\log_b a-\varepsilon}}\right)^i=c\,n^{\log_b a-\varepsilon}b^{\varepsilon i}.$$

    这里用了 $b^{\log_b a}=a$，故 $a/b^{\log_b a-\varepsilon}=b^{\varepsilon}$。于是层和不超过等比级数

    $$c\,n^{\log_b a-\varepsilon}\sum_{i=0}^{L-1}b^{\varepsilon i}=c\,n^{\log_b a-\varepsilon}\cdot\frac{b^{\varepsilon L}-1}{b^{\varepsilon}-1}\le \frac{c}{b^{\varepsilon}-1}n^{\log_b a},$$

    其中用了 $b^{\varepsilon L}=b^{\varepsilon\log_b n}=n^{\varepsilon}$。低阶项 $n^{\log_b a-\varepsilon}\cdot n^{\varepsilon}=n^{\log_b a}$ 正好回到分水岭函数的量级。

    **第二种情形。** 设 $f(n)=\Theta(n^{\log_b a}\lg^k n)$。第 $i$ 层每个结点的代价是 $\Theta\big((n/b^i)^{\log_b a}\lg^k(n/b^i)\big)$，而 $\lg(n/b^i)=\lg n-i$，故该层总代价

    $$a^i\Theta\left(\frac{n^{\log_b a}}{a^i}(\lg n-i)^k\right)=\Theta\left(n^{\log_b a}(\lg n-i)^k\right).$$

    从 $i=0$ 加到 $L-1$（共 $L=\log_b n$ 层），得 $\Theta\left(n^{\log_b a}\sum_{j=1}^{\lg n}j^k\right)=\Theta(n^{\log_b a}\lg^{k+1}n)$，其中用了 $\sum_{j=1}^{m}j^k=\Theta(m^{k+1})$。$\square$

有了引理 5.1，主定理的三种情形就是把“层和”与“叶子代价” $\Theta(n^{\log_b a})$ 相加：情形 1 中两者同阶，和为 $\Theta(n^{\log_b a})$；情形 2 中层和比叶子高一个对数因子，和为 $\Theta(n^{\log_b a}\lg^{k+1}n)$；情形 3 中叶子是低阶项，需要单独说明层和有界。

??? note "证明（主定理的情形 3）"
    **要证**：若存在 $\varepsilon>0$ 使 $f(n)=\Omega(n^{\log_b a+\varepsilon})$ 且 $af(n/b)\le cf(n)$（某个 $c<1$），则层和与叶子代价都是 $O(f(n))$，从而 $T(n)=\Theta(f(n))$。

    由正则条件反复迭代，$a^if(n/b^i)\le c^if(n)$，故层和

    $$\sum_{i=0}^{L-1}a^if\!\left(\frac{n}{b^i}\right)\le f(n)\sum_{i=0}^{\infty}c^i=\frac{f(n)}{1-c}=O(f(n)).$$

    叶子代价为 $\Theta(n^{\log_b a})$。由 $f(n)=\Omega(n^{\log_b a+\varepsilon})$ 得 $n^{\log_b a}=O(f(n))$，故叶子也是 $O(f(n))$。合并得 $T(n)=O(f(n))$；又 $T(n)\ge f(n)$（根结点代价），故 $T(n)=\Theta(f(n))$。情形 1 与情形 2 由引理 5.1 直接得到。$\square$

## 6. Akra–Bazzi 方法与常见递归式

主定理要求子问题规模恰好是同一个 $n/b$，而实际算法常有 $T(n)=T(n/3)+T(2n/3)+\Theta(n)$ 这样的形状。**Akra–Bazzi 方法**（也写作 Akra–Bazzi 定理）把主定理推广到多路不等分的递归式。

!!! abstract "定理 6.1（Akra–Bazzi）"
    设 $T(n)=\sum_{i=1}^{k}a_iT(n/b_i)+f(n)$，其中 $a_i>0$、$b_i>1$，$f(n)$ 为正且满足多项式增长条件（存在常数 $c$ 使 $f$ 及其导数被 $n^c$ 控制）。设 $p$ 是方程

    $$\sum_{i=1}^{k}a_i\,b_i^{-p}=1$$

    的唯一实根，则

    $$T(n)=\Theta\left(n^{p}\left(1+\int_{1}^{n}\frac{f(x)}{x^{p+1}}\,\mathrm{d}x\right)\right).$$

    函数 $\sum_i a_ib_i^{-p}$ 关于 $p$ 严格递减（$a_i>0$、$b_i>1$）且从 $+\infty$ 递减到 $0$，故根存在且唯一。

!!! example "例 6.1（主定理失效的递归式）"
    求 $T(n)=2T(n/2)+n/\lg n$ 的解。

??? note "解答"
    分水岭函数为 $n^{\log_2 2}=n$，而 $f(n)=n/\lg n$ 比 $n$ 低阶却不是多项式低阶（$n/\lg n=\omega(n^{1-\varepsilon})$ 对任意 $\varepsilon>0$ 成立），故三种情形都不适用。

    用 Akra–Bazzi：$2\cdot 2^{-p}=1$ 给出 $p=1$，于是

    $$T(n)=\Theta\left(n\left(1+\int_1^n\frac{x/\lg x}{x^{2}}\,\mathrm{d}x\right)\right)=\Theta\left(n\left(1+\int_1^n\frac{\mathrm{d}x}{x\lg x}\right)\right)=\Theta(n\lg\lg n),$$

    因为 $\int \mathrm{d}x/(x\lg x)=\lg\lg x$。$\square$

最常用的递归式与解可以列成一张速查表，前三行正好对应主定理的三种情形：

| 递归式 | 解 | 典型来源 |
| --- | --- | --- |
| $T(n)=2T(n/2)+\Theta(n)$ | $\Theta(n\lg n)$ | 归并排序、快速排序期望情形 |
| $T(n)=2T(n/2)+\Theta(1)$ | $\Theta(n)$ | 二叉树的遍历 |
| $T(n)=3T(n/4)+\Theta(n^2)$ | $\Theta(n^2)$ | 递归树示例（见例 3.1） |
| $T(n)=T(n/2)+\Theta(1)$ | $\Theta(\lg n)$ | 二分查找 |
| $T(n)=T(n-1)+\Theta(n)$ | $\Theta(n^2)$ | 插入排序的最坏情形 |
| $T(n)=2T(n-1)+\Theta(1)$ | $\Theta(2^n)$ | 子集枚举、汉诺塔 |

## 例题

!!! example "例 7.1（对数因子的平方）"
    求 $T(n)=2T(n/2)+n\lg n$ 的解，并用递归树核对。

??? note "解答"
    分水岭函数 $n^{\log_2 2}=n$，$f(n)=n\lg n=\Theta(n^1\lg^1 n)$，落入情形 2（$k=1$），故 $T(n)=\Theta(n\lg^2 n)$。

    递归树核对：第 $i$ 层总代价为 $2^i\cdot\frac{n}{2^i}\lg\frac{n}{2^i}=n(\lg n-i)$，从 $i=0$ 加到 $\lg n-1$ 得 $n\sum_{j=1}^{\lg n}j=\frac{n\lg n(\lg n+1)}{2}=\Theta(n\lg^2 n)$，与公式一致。$\square$

!!! example "例 7.2（不等分的递归式）"
    求 $T(n)=T(n/3)+T(2n/3)+\Theta(n)$ 的解。

??? note "解答"
    用 Akra–Bazzi：$3^{-p}+(2/3)^{p}=1$。$p=1$ 时左边等于 $\frac13+\frac23=1$，由唯一性 $p=1$，故

    $$T(n)=\Theta\left(n\left(1+\int_1^n\frac{x}{x^2}\,\mathrm{d}x\right)\right)=\Theta(n\lg n).$$

    递归树也能看出来：每层总代价都是 $\Theta(n)$（子问题规模之和恒为 $n$），而最深的路径走的是 $2n/3$ 这一支，深度为 $\log_{3/2}n$，故 $T(n)=\Theta(n\log_{3/2}n)=\Theta(n\lg n)$。$\square$

## 习题

1. 用代入法证明 $T(n)=2T(\lfloor n/2\rfloor+17)+n$ 的解为 $O(n\lg n)$。
2. 用递归树求 $T(n)=4T(n/2)+n^2$ 的解，并指出它落在主定理的哪一种情形。
3. 判断主定理能否直接用于 $T(n)=4T(n/2)+n^2\lg n$；若能用，求出解。
4. 用 Akra–Bazzi 方法求 $T(n)=2T(n/4)+\sqrt{n}$ 的解。

??? note "习题答案"
    **1.** 猜 $T(n)\le c(n-a)\lg(n-a)+bn$，其中 $a$ 是足够大的常数（$a\ge 34$ 即可）。代入：$T(n)\le 2c\left(\frac{n}{2}+17-a\right)\lg\left(\frac{n}{2}+17-a\right)+bn$，化简后 $\lg$ 部分不超过 $c(n-a)\lg(n-a)-c(n-a)$，与 $bn$ 合并后取 $b$ 足够大即可被 $c(n-a)\lg(n-a)+bn$ 吸收。关键在于把“取整与常数偏移”用一个待定常数 $a$ 吞掉，这正是“证明更强的界更容易”的体现。

    **2.** 递归树每层代价 $4^i\cdot\frac{n^2}{4^i}=n^2$，共 $\lg n$ 层，故 $T(n)=\Theta(n^2\lg n)$。此时 $\log_2 4=2=d$，落在主定理情形 2（$k=0$）。

    **3.** 能。$f(n)=n^2\lg n=\Theta(n^{\log_2 4}\lg^1 n)$，属于情形 2 且 $k=1$，故 $T(n)=\Theta(n^2\lg^2 n)$。

    **4.** 方程 $2\cdot 4^{-p}=1$ 即 $4^p=2$，得 $p=1/2$。代入公式

    $$T(n)=\Theta\left(n^{1/2}\left(1+\int_1^n\frac{x^{1/2}}{x^{3/2}}\,\mathrm{d}x\right)\right)=\Theta\left(\sqrt{n}\,(1+\lg n)\right)=\Theta(\sqrt{n}\lg n).$$

## 相关页面

- 先修：[渐进记号与算法分析](asymptotics.md)、[符号表](../appendix/notation.md)
- 后续：[分治法](divide-conquer.md)、[简单排序与比较排序下界](elementary-sorting.md)、[快速排序](quicksort.md)
- 延伸：[概率分析与随机化算法](probabilistic.md)、[摊还分析](amortized.md)、[NP 完全性](../misc/np.md)

## 教材出处

教材：*算法导论*（CLRS，第三版中文版），第 4 章“分治策略”§4.3–§4.6（代入法、递归树法、主方法及其证明），PDF p.51–78；Akra–Bazzi 方法为原书之外的补充。

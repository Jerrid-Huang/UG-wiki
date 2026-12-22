# 实数、绝对值与上确界

分析学的每一次「取极限」背后都是一次「取上确界」，每一次估计背后都是三角不等式。本页从有序域出发建立确界原理与 $\varepsilon$ 判据，再给出绝对值与三角不等式，最后用区间套和 $\sqrt2$ 的构造说明实数域到底完备在哪里。全页只用到有序域公理、确界原理与 $\mathbb{N}$ 的良序性。

!!! tip "前置与后续"
    - 前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 中的集合语言、归纳法与 $\mathbb{N}$ 的良序性。
    - 后续：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 用本页的确界原理与 $\varepsilon$ 判据证明单调收敛定理；[级数与收敛判别](lebl-reals-sequences-series.md) 用本页的三角不等式估计级数尾部。

以下记 $\mathbb{N}=\{1,2,\ldots\}$ 为正整数集，$\mathbb{Z}$、$\mathbb{Q}$、$\mathbb{R}$ 分别为整数环、有理数域、实数域，$\varepsilon$ 总表示正实数。

## 1. 有序域与确界原理

比较大小与四则运算由有序域一次给出；真正让分析学成为可能的是确界原理：任何非空有上界的数集都有最小上界。有理数域满足前者却不满足后者，这个缺口是本页全部内容的动机。

!!! abstract "定义 1.1（有序域）"
    设 $F$ 是域，$<$ 是 $F$ 上的全序。若对任意 $x,y,z\in F$ 有 (i) $x<y$ 蕴含 $x+z<y+z$；(ii) $x>0$ 且 $y>0$ 蕴含 $xy>0$，则称 $F$ 为**有序域**（ordered field），满足 $x>0$ 的 $x$ 称为**正数**。$\mathbb{Q}$ 与 $\mathbb{R}$ 都是有序域；$\mathbb{Z}$ 不是域，因为 $2x=1$ 在 $\mathbb{Z}$ 中无解。

!!! abstract "定义 1.2（上确界、下确界与确界原理）"
    设 $E\subset S$，$S$ 是有序集。若存在 $b\in S$ 使 $x\le b$ 对一切 $x\in E$ 成立，则称 $E$ **有上界**（bounded above），$b$ 为 $E$ 的一个**上界**（upper bound）；若上界 $b_0$ 还满足 $b_0\le b$ 对一切上界 $b$ 成立，则称 $b_0$ 为 $E$ 的**上确界**（supremum），记作 $\sup E$。把 $\le$ 反向，就得到**下界**与**下确界**（infimum）$\inf E$。
    
    若有序域 $F$ 的每个非空有上界子集都有上确界，则称 $F$ 满足**确界原理**（least-upper-bound property），也称 $F$ 是**完备的**（complete）。

上确界若存在必唯一：两个上确界互相 $\le$，故相等；但它不必属于 $E$，例如 $E=\{x\in\mathbb{Q}:x<1\}$ 的上确界是 $1\notin E$。分析中每次「取到足够靠近上确界的点」都靠下面的判据，本页与后续各页的证明都会用到它。

!!! abstract "命题 1.1（$\varepsilon$ 判据）"
    (i) 若 $x\le\varepsilon$ 对一切 $\varepsilon>0$ 成立，则 $x\le0$。
    
    (ii) 若 $S\subset\mathbb{R}$ 非空且有上界 $b=\sup S$，则对每个 $\varepsilon>0$ 存在 $x\in S$ 使 $b-\varepsilon<x\le b$。

??? note "证明"
    **要证**：两条 $\varepsilon$ 判据。
    
    **已知**：$\mathbb{R}$ 是有序域（定义 1.1）；$b$ 是 $S$ 的极小上界（定义 1.2）。
    
    **第一步（(i) 反证）**：设 $x>0$，取 $\varepsilon=x/2>0$，假设给出 $x\le x/2$，两边加 $-x/2$ 得 $x/2\le0$，与 $x>0$ 矛盾。
    
    **第二步（(ii) 用极小性）**：设 $\varepsilon>0$。由 $b-\varepsilon<b$ 与 $b$ 是极小上界，$b-\varepsilon$ 不是 $S$ 的上界。
    
    **第三步（翻译成存在性）**：故存在 $x\in S$ 使 $x>b-\varepsilon$；又 $b$ 是上界，故 $x\le b$。
    
    **结论**：(i)(ii) 都成立；(ii) 把「上确界最小」翻译成「每个 $\varepsilon$-邻域内都有 $S$ 的点」，是后文判断收敛与取上确界的标准手段。$\square$

!!! abstract "定理 1.1（Archimedean 性质与稠密性）"
    设 $x,y\in\mathbb{R}$。(i) 若 $x>0$，则存在 $n\in\mathbb{N}$ 使 $nx>y$；(ii) 若 $x<y$，则存在 $r\in\mathbb{Q}$ 使 $x<r<y$。

??? note "证明"
    **要证**：$\mathbb{N}$ 无上界，且任意两个实数之间有一个有理数。
    
    **已知**：确界原理（定义 1.2）；$\mathbb{N}$ 的良序性（非空子集有最小元）；$\mathbb{Q}$ 对四则运算封闭。
    
    **第一步（反设 $\mathbb{N}$ 有上界）**：设 $b=\sup\mathbb{N}$。由 $b-1<b$ 且 $b$ 极小，$b-1$ 不是上界，故有 $m\in\mathbb{N}$ 使 $m>b-1$。
    
    **第二步（加一得矛盾）**：于是 $m+1>b$，而 $m+1\in\mathbb{N}$，与 $b$ 是上界矛盾；故 $\mathbb{N}$ 无上界。把这一结论用在 $y/x$ 上：存在 $n\in\mathbb{N}$ 使 $n>y/x$，两边乘 $x>0$ 得 $nx>y$，即 (i)。
    
    **第三步（(ii) 先设 $x\ge0$）**：由 $y-x>0$ 与 (i) 取 $n$ 使 $n(y-x)>1$；再由 (i) 知 $A=\{k\in\mathbb{N}:k>nx\}$ 非空，取其最小元 $m$。则 $m>nx$ 即 $x<m/n$；而 $m-1\notin A$，故 $m-1\le nx$，即 $m\le nx+1<nx+ny$，于是 $m/n<y$。
    
    **第四步（负数情形）**：若 $x<0<y$，取 $r=0$；若 $y\le0$，则 $0\le-y<-x$，对 $(-x,-y)$ 用第三步得有理数 $q$ 使 $-y<q<-x$，令 $r=-q$，则 $x<r<y$。
    
    **结论**：$\mathbb{N}$ 无上界，且区间 $(x,y)$ 内必含有理数。$\square$

定理 1.1 (ii) 说明任意两个实数之间都有有理数，即 $\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密；其证明只用到 $\mathbb{Q}$ 对四则运算封闭与 $\mathbb{N}$ 的良序性。

## 2. 绝对值与三角不等式

绝对值把「大小」从「符号」中剥出来，$|x-y|$ 就是数轴上的距离。后续各页中的 $\varepsilon$-接近都由它度量，而估计十有八九始于三角不等式。

!!! abstract "定义 2.1（绝对值）"
    对 $x\in\mathbb{R}$ 定义**绝对值**（absolute value）
    
    $$|x|=\begin{cases}x,&x\ge0,\\ -x,&x<0.\end{cases}$$
    
    它等于数轴上 $x$ 到原点的距离，且 $|x|=\max\{x,-x\}$。

!!! abstract "命题 2.1（绝对值的基本性质）"
    对任意 $x,y\in\mathbb{R}$：(i) $|x|\ge0$，且 $|x|=0$ 当且仅当 $x=0$；(ii) $|-x|=|x|$；(iii) $|xy|=|x||y|$；(iv) $|x|^2=x^2$；(v) $|x|\le y$ 当且仅当 $-y\le x\le y$。

??? note "证明"
    **要证**：五条性质，其中 (v) 把绝对值不等式翻译成双边夹。
    
    **已知**：定义 2.1；有序域中 $x\ge0$ 与 $-x\le0$ 等价（定义 1.1）。
    
    **第一步（(i)–(iv) 分类讨论）**：$x\ge0$ 时 $|x|=x\ge0$，$|x|=0$ 只可能发生在 $x=0$；$x<0$ 时 $|x|=-x>0$，故 (i)。对 (ii)：$x\ge0$ 时 $|-x|=-(-x)=x=|x|$，$x<0$ 时 $|-x|=-x=|x|$。对 (iii)：同号时 $|xy|=xy=|x||y|$，异号时 $|xy|=-xy=|x||y|$。(iv) 由 $|x|=\pm x$ 两边平方得到。
    
    **第二步（(v) 的必要性）**：设 $|x|\le y$。若 $x\ge0$，则 $x\le y$ 且 $-y\le0\le x$；若 $x<0$，则 $-x\le y$，乘以 $-1$ 得 $x\ge-y$，且 $x<0\le y$。
    
    **第三步（(v) 的充分性）**：设 $-y\le x\le y$。$x\ge0$ 时 $|x|=x\le y$；$x<0$ 时由 $-y\le x$ 得 $-x\le y$，即 $|x|\le y$。
    
    **结论**：(i)–(v) 成立，(v) 是本节与后续各页全部估计的枢纽。$\square$

!!! abstract "定理 2.1（三角不等式）"
    对任意 $x,y\in\mathbb{R}$，
    
    $$|x+y|\le|x|+|y|.$$

??? note "证明"
    **要证**：和的绝对值不超过绝对值之和。
    
    **已知**：命题 2.1 的 (v)；有序域的四则运算（定义 1.1）。
    
    **第一步（各自夹住）**：在命题 2.1 (v) 中取 $y=|x|$ 得 $-|x|\le x\le|x|$，同理 $-|y|\le y\le|y|$。
    
    **第二步（相加）**：两式相加得 $-(|x|+|y|)\le x+y\le|x|+|y|$。
    
    **第三步（翻译回绝对值）**：在命题 2.1 (v) 中把界取作 $|x|+|y|$，得到 $|x+y|\le|x|+|y|$。
    
    **结论**：三角不等式成立，等号当且仅当 $x,y$ 同号或其中之一为零。$\square$

!!! abstract "推论 2.1（反向三角不等式）"
    对任意 $x,y\in\mathbb{R}$，
    
    $$\big||x|-|y|\big|\le|x-y|\le|x|+|y|.$$

??? note "证明"
    **要证**：两个不等式。
    
    **已知**：定理 2.1；命题 2.1 的 (ii) 与 (v)。
    
    **第一步（拆 $x$）**：$|x|=|(x-y)+y|\le|x-y|+|y|$，故 $|x|-|y|\le|x-y|$。
    
    **第二步（交换 $x,y$）**：把第一步中的 $x,y$ 互换，得 $|y|-|x|\le|y-x|=|x-y|$，故 $-|x-y|\le|x|-|y|\le|x-y|$。
    
    **第三步（第二式）**：$|x-y|=|x+(-y)|\le|x|+|-y|=|x|+|y|$。
    
    **结论**：在命题 2.1 (v) 中取 $y=|x-y|$ 得 $\big||x|-|y|\big|\le|x-y|$，与第三步合并即得两个不等式。$\square$

命题 2.1 与定理 2.1 中的 $|x|\ge0$、$|xy|=|x||y|$ 与三角不等式正是范数公理在数轴上的情形，其有限维推广见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。

## 3. 区间套

确界原理还有一个等价形式：一列不断缩短的闭区间必留下唯一一点。它把「极限存在」换成「区间长度趋于零」这一可直接检验的条件，后文抽收敛子列时用的正是这个形式。

!!! abstract "定义 3.1（区间套）"
    设 $I_j=[a_j,b_j]$（$j\in\mathbb{N}$）是一列闭区间。若 $I_1\supset I_2\supset\cdots$，且对每个 $\varepsilon>0$ 存在 $J\in\mathbb{N}$ 使 $j\ge J$ 时 $b_j-a_j<\varepsilon$，则称 $\{I_j\}$ 为**区间套**（nested intervals）。

!!! abstract "定理 3.1（区间套定理）"
    若 $\{I_j\}$ 是 $\mathbb{R}$ 中的区间套，则存在唯一的 $L\in\mathbb{R}$ 属于一切 $I_j$。

??? note "证明"
    **要证**：$\bigcap_{j\ge1}I_j$ 恰含一个点。
    
    **已知**：定义 3.1；确界原理（定义 1.2）；命题 1.1 (i)。
    
    **第一步（左端点的上确界）**：由 $I_{j+1}\subset I_j$ 得 $a_j\le a_{j+1}\le b_{j+1}\le b_j$，故 $\{a_j\}$ 递增且有上界 $b_1$；由确界原理令 $L=\sup\{a_j:j\in\mathbb{N}\}$。
    
    **第二步（$L$ 落在每个区间里）**：$a_j\le L$ 对一切 $j$ 成立；又对固定的 $j$，$k\ge j$ 时 $a_k\le b_k\le b_j$，$k<j$ 时 $a_k\le a_j\le b_j$，故 $b_j$ 是 $\{a_k\}$ 的上界，于是 $L\le b_j$；合起来 $a_j\le L\le b_j$。
    
    **第三步（唯一性）**：若 $L,M$ 都属于一切 $I_j$，则 $|L-M|\le b_j-a_j$ 对一切 $j$ 成立；任给 $\varepsilon>0$，取 $j$ 使 $b_j-a_j<\varepsilon$，得 $|L-M|<\varepsilon$，由命题 1.1 (i) 得 $|L-M|\le0$，即 $L=M$。
    
    **结论**：$\bigcap_j I_j=\{L\}$。$\square$

定理 3.1 中「闭」不能去掉：$I_j=(0,1/j)$ 满足 $I_1\supset I_2\supset\cdots$，长度 $1/j<\varepsilon$ 可由定理 1.1 (i) 取 $j>1/\varepsilon$ 做到，但 $\bigcap_j I_j=\varnothing$。长度条件则用来保证唯一性：$I_j\equiv[0,1]$ 满足嵌套但交集是整个区间，此时公共点不唯一。

## 4. 完备性的意义：√2 与有理数的缺口

$\mathbb{Q}$ 与 $\mathbb{R}$ 都满足定义 1.1，差别只在定义 1.2：$\mathbb{Q}$ 缺少上确界。下面用方程 $x^2=2$ 把这个差别具体化：$\mathbb{R}$ 中存在平方为 $2$ 的正数，而它不是有理数，于是 $\{q\in\mathbb{Q}:q\ge0,\ q^2<2\}$ 在 $\mathbb{Q}$ 中没有最小上界。

!!! abstract "命题 4.1（√2 的存在性）"
    设 $S=\{x\in\mathbb{R}:x\ge0,\ x^2<2\}$。则 $c=\sup S$ 存在，$c>0$，$c^2=2$，且 $c\notin\mathbb{Q}$。

??? note "证明"
    **要证**：$c=\sup S$ 满足 $c^2=2$，且 $c$ 不是有理数。
    
    **已知**：定义 1.1、定义 1.2、命题 1.1 与定理 1.1 (ii)。
    
    **第一步（$c$ 存在且 $1\le c\le2$）**：$1\in S$，故 $S$ 非空；若 $x\in S$ 且 $x\ge2$，则 $x^2\ge4>2$，矛盾，故 $2$ 是 $S$ 的上界。由确界原理 $c=\sup S$ 存在；又 $1\in S$ 给出 $c\ge1>0$，$2$ 是上界给出 $c\le2$。
    
    **第二步（排除 $c^2>2$）**：设 $c^2>2$，取 $\varepsilon=\min\{c/2,(c^2-2)/(4c)\}>0$。则 $c-\varepsilon\ge c/2>0$，且 $(c-\varepsilon)^2=c^2-2c\varepsilon+\varepsilon^2\ge c^2-2c\varepsilon\ge c^2-(c^2-2)/2=(c^2+2)/2>2$。于是对 $x\in S$ 有 $x^2<2<(c-\varepsilon)^2$，故 $x<c-\varepsilon$，即 $c-\varepsilon$ 是 $S$ 的上界，与 $c$ 是上确界矛盾。
    
    **第三步（排除 $c^2<2$）**：设 $c^2<2$，取 $\varepsilon=\min\{1,(2-c^2)/(2c+2)\}>0$。由 $\varepsilon\le1$ 得 $\varepsilon^2\le\varepsilon$，故 $(c+\varepsilon)^2\le c^2+(2c+1)\varepsilon\le c^2+(2c+1)(2-c^2)/(2c+2)<c^2+(2-c^2)=2$，即 $c+\varepsilon\in S$，与 $c$ 是 $S$ 的上界矛盾；因此 $c^2=2$。
    
    **第四步（无理数与有理数的缺口）**：若 $c=m/n$，其中 $m,n\in\mathbb{N}$ 互素，则 $m^2=2n^2$；$2\mid m^2$ 推出 $2\mid m$（奇数平方为奇数），写 $m=2k$ 得 $n^2=2k^2$，同法 $2\mid n$，与互素矛盾，故 $c\notin\mathbb{Q}$。把第二、三步中的 $\varepsilon$ 换成有理数（定理 1.1 (ii) 保证有理数可任意接近），同样的估计表明 $E=\{q\in\mathbb{Q}:q\ge0,\ q^2<2\}$ 的任何有理上界 $q$ 都须满足 $q^2=2$，这不可能，故 $E$ 在 $\mathbb{Q}$ 内没有上确界，即 $\mathbb{Q}$ 不满足确界原理。
    
    **结论**：$c$ 存在、$c^2=2$ 且 $c\notin\mathbb{Q}$，同时 $\mathbb{Q}$ 不满足确界原理。$\square$

## 例题

!!! example "例 1（上确界对加法可加）"
    设 $A,B\subset\mathbb{R}$ 非空、有上界，令 $A+B=\{a+b:a\in A,\ b\in B\}$。证明 $\sup(A+B)=\sup A+\sup B$。

??? note "解答"
    **目标**：验证 $\alpha+\beta$ 既是 $A+B$ 的上界，又是其中最小的上界，其中由确界原理记 $\alpha=\sup A$、$\beta=\sup B$。
    
    **第一步（上界）**：对 $a\in A$、$b\in B$ 有 $a\le\alpha$、$b\le\beta$，相加得 $a+b\le\alpha+\beta$，故 $\alpha+\beta$ 是 $A+B$ 的上界。
    
    **第二步（最小性）**：任给 $\varepsilon>0$，由命题 1.1 (ii) 取 $a\in A$ 使 $a>\alpha-\varepsilon/2$，取 $b\in B$ 使 $b>\beta-\varepsilon/2$，则 $a+b>\alpha+\beta-\varepsilon$，故 $\alpha+\beta-\varepsilon$ 不是 $A+B$ 的上界。
    
    **结论**：$\varepsilon$ 任意，故 $\alpha+\beta$ 是最小上界，即 $\sup(A+B)=\sup A+\sup B$。$\square$

!!! example "例 2（三角不等式的一次典型估计）"
    设 $|x-1|<1$，证明 $|x^2-1|<3$。

??? note "解答"
    **目标**：把 $|x^2-1|$ 拆成两个已知界的量的乘积。
    
    **第一步（把界翻译成 $x$ 的范围）**：由命题 2.1 (v)，$|x-1|<1$ 等价于 $0<x<2$，于是 $|x|<2$，进而 $|x+1|\le|x|+1<3$。
    
    **第二步（乘积估计）**：由 $x^2-1=(x-1)(x+1)$ 与命题 2.1 (iii)，$|x^2-1|=|x-1|\cdot|x+1|<1\cdot3=3$。
    
    **结论**：$|x^2-1|<3$。$\square$

## 习题

1. 设 $a,b\ge0$ 且 $a\le b+\varepsilon$ 对一切 $\varepsilon>0$ 成立，证明 $a\le b$。
2. 求 $\sup\{1-1/n:n\in\mathbb{N}\}$ 与 $\inf\{1/n:n\in\mathbb{N}\}$，并用命题 1.1 (ii) 验证你给出的上确界确实是最小上界。
3. 设 $x\ge1$，证明存在唯一的 $n\in\mathbb{N}$ 使 $n\le x<n+1$。

??? note "习题答案"
    **1.** 反设 $a>b$，取 $\varepsilon=(a-b)/2>0$。假设给出 $a\le b+(a-b)/2=(a+b)/2<a$，矛盾，故 $a\le b$。
    
    **2.** 上确界为 $1$：$1-1/n<1$ 说明 $1$ 是上界；任给 $\varepsilon>0$，由定理 1.1 (i) 取 $n>1/\varepsilon$，则 $1-1/n>1-\varepsilon$，故 $1$ 是最小上界。下确界为 $0$：$1/n>0$ 说明 $0$ 是下界；任给 $\varepsilon>0$，取 $n>1/\varepsilon$，则 $1/n<\varepsilon$，故 $0$ 是最大下界。
    
    **3.** 由定理 1.1 (i) 知 $\{n\in\mathbb{N}:n>x\}$ 非空，令 $m$ 为其最小元（$\mathbb{N}$ 的良序性）。由 $x\ge1$ 知 $m\ge2$，故 $m-1\in\mathbb{N}$ 且 $m-1\le x$（否则 $m-1>x$ 与 $m$ 的最小性矛盾）；又 $m>x$，故 $m-1\le x<m$，取 $n=m-1$ 即可。唯一性：若另有 $n'$ 满足 $n'\le x<n'+1$ 且 $n'<n$，则 $n\ge n'+1>x$，与 $n\le x$ 矛盾。

## 相关页面

- [预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：本页用到的集合记号、归纳法与 $\mathbb{N}$ 的良序性。
- [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：把本页的确界原理与 $\varepsilon$ 判据用于极限，得到单调收敛定理、区间套与 Cauchy 判据。
- [级数与收敛判别](lebl-reals-sequences-series.md)：比较判别法只用到本页的上界与三角不等式。
- [连续与导数](lebl-continuity-derivative.md)：$\varepsilon$-$\delta$ 语言中的每个估计都始于三角不等式。
- [Riemann 积分](lebl-integral.md)：Darboux 和的上、下确界正是本页 $\sup$ 与 $\inf$ 的直接应用。

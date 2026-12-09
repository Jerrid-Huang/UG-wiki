# NP 完全性

NP 完全性是计算复杂性理论的核心概念，它把“至今无人找到多项式算法”的大量问题归入同一个等价类。本页先建立判定问题、P、NP 与多项式时间归约的语言，再陈述 Cook–Levin 定理，最后给出一串经典 NP 完全问题及其相互归约。

!!! tip "前置与后续"
    前置：[渐进记号与算法分析](../algo/asymptotics.md)、[图的基本概念](../graph/basics.md)。后续：[近似算法与随机算法](approximation.md) 讨论 NP 难问题的可行替代；可计算性背景见 [不完备性定理](../math/logic/incompleteness.md)。

## 1. 判定问题与多项式时间

!!! abstract "定义 1.1（判定问题与语言）"
    一个**判定问题**（decision problem）把每个输入实例映射为答案 $0$ 或 $1$。把实例按固定编码写成字母表 $\Sigma$ 上的串，所有答案为 $1$ 的实例构成**语言**（language）$L\subseteq\Sigma^*$；判定问题等价于识别 $L$。
    
    若存在算法对每个 $w\in\Sigma^*$ 都在 $O(|w|^k)$ 时间内正确判定 $w\in L$，称 $L$ 在**多项式时间**内可判定，记 $L\in\mathrm{P}$，其中 $k$ 为与输入无关的常数。

把优化问题转成判定问题通常不损失信息：例如“最短路径长度是否不超过 $k$”可以用二分答案反复调用判定算法。编码方式会影响输入长度的具体数值与多项式的指数，但不影响问题是否属于 P：任意两种合理编码都能在多项式时间内互相转换。多项式时间的定义对编码方式不敏感——只要两种编码可以互相在多项式时间内转换，可判定性不变；本页默认使用二进制等合理编码。

一个问题属于 P，意味着存在一个**最坏情形**多项式时间的算法。注意这与“平均很快”不同：即使某算法在随机输入上表现优异，只要存在一簇输入使其超多项式，就不能据此断言问题属于 P。

常见的判定版本包括：

- PATH：给定图与 $s,t,k$，问是否存在长度不超过 $k$ 的 $s$ 到 $t$ 的路；
- MST-DECISION：给定带权图与 $B$，问最小生成树总权重是否不超过 $B$；
- LP-DECISION：给定线性规划与阈值，问最优值是否不超过阈值。

## 2. P、NP 与 co-NP

!!! abstract "定义 2.1（P、NP 与 co-NP）"
    $\mathrm{P}$ 是多项式时间可判定的语言类。语言 $L\in\mathrm{NP}$，若存在多项式时间**验证机**（verifier）$V$ 与常数 $c$，使得
    
    $$w\in L\iff\exists\,u,\ |u|\le|w|^c,\ V(w,u)=1.$$
    
    串 $u$ 称为**证书**（certificate）；验证机只检查证书，不负责寻找它。
    
    $\mathrm{co\text{-}NP}=\{L:\overline{L}\in\mathrm{NP}\}$，其中 $\overline{L}=\Sigma^*\setminus L$。显然 $\mathrm{P}\subseteq\mathrm{NP}$ 且 $\mathrm{P}\subseteq\mathrm{co\text{-}NP}$。

直观上，NP 是“答案为正时容易验证”的问题类：SAT 的证书是一组满足赋值，COMPOSITES 的证书是一个非平凡因子，HAM-CYCLE 的证书是一条哈密顿回路。co-NP 则是“答案为负时容易验证”的问题类，例如判断一个公式是否**不可满足**。

NP 对并、交、连接与 Kleene 星封闭：以并为例，证书首位标记实例属于哪一个语言，验证机据此选择对应的验证过程。P 还对补运算封闭，而 NP 是否对补封闭恰好等价于 $\mathrm{NP}=\mathrm{co\text{-}NP}$，这是另一个未解问题。

NP 也可以等价地定义为非确定性图灵机在多项式时间内接受的语言：非确定性机器在每一步“猜”一个分支，只要存在一条接受路径即接受；这条路径的猜测序列正是证书。两个定义的等价性是复杂性理论的基本练习。

若 $\mathrm{P}=\mathrm{NP}$，则所有 NP 问题都存在多项式时间算法，密码学中的许多困难问题将随之瓦解；这正是该问题备受关注的原因。

目前已知的包含关系为

$$\mathrm{P}\subseteq\mathrm{NP}\subseteq\mathrm{PSPACE},$$

而 $\mathrm{P}=\mathrm{NP}$、$\mathrm{NP}=\mathrm{co\text{-}NP}$ 都是未解决的公开问题。绝大多数研究者相信 $\mathrm{P}\neq\mathrm{NP}$，但尚无证明。

## 3. 多项式时间归约与 NP 完全性

!!! abstract "定义 3.1（多项式时间归约）"
    设 $L_1,L_2\subseteq\Sigma^*$。若存在多项式时间可计算的函数 $f:\Sigma^*\to\Sigma^*$，使得对一切 $w$ 都有
    
    $$w\in L_1\iff f(w)\in L_2,$$
    
    则称 $L_1$ **多项式时间归约**（polynomial-time reduction）到 $L_2$，记作 $L_1\le_{\mathrm{P}}L_2$。

归约的方向常被初学者弄反：$L_1\le_{\mathrm{P}}L_2$ 意味着“$L_2$ 至少和 $L_1$ 一样难”，因为若能判定 $L_2$，把 $w$ 变换成 $f(w)$ 再判定即可解决 $L_1$。因此证明一个新问题“难”，要把已知难的问题归约到它。

归约具有传递性。设两个归约函数分别为 $f,g$，复合 $g\circ f$ 仍是多项式时间可计算的：先算 $f(w)$ 再算 $g(f(w))$，总时间为两个多项式之和，而多项式对复合封闭。命题 3.1 给出确切陈述。

!!! abstract "命题 3.1（多项式时间归约的传递性）"
    设 $L_1,L_2,L_3\subseteq\Sigma^*$。若存在多项式时间函数 $f$ 使 $w\in L_1\iff f(w)\in L_2$，且存在多项式时间函数 $g$ 使 $u\in L_2\iff g(u)\in L_3$，则 $L_1$ 多项式时间归约到 $L_3$。

??? note "证明"
    **要证**：复合 $g\circ f$ 是 $L_1$ 到 $L_3$ 的多项式时间归约，即 $w\in L_1\iff g(f(w))\in L_3$ 且 $g\circ f$ 可在多项式时间内计算。
    
    设 $f$ 的计算时间为 $O(n^a)$，$g$ 的计算时间为 $O(n^b)$。对输入 $w$（$|w|=n$），计算 $f(w)$ 需 $O(n^a)$ 时间，且 $|f(w)|\le c n^a$（多项式时间机器一次只能写常数个符号，输出长度受运行时间限制）。
    
    于是计算 $g(f(w))$ 需 $O((c n^a)^b)=O(n^{ab})$ 时间，总时间为 $O(n^a+n^{ab})$，仍是多项式。并且 $w\in L_1\iff f(w)\in L_2\iff g(f(w))\in L_3$，故 $g\circ f$ 是 $L_1$ 到 $L_3$ 的多项式归约。$\square$

!!! abstract "定义 3.2（NP 难与 NP 完全）"
    若对每个 $L'\in\mathrm{NP}$ 都有 $L'\le_{\mathrm{P}}L$，称 $L$ 是 **NP 难**（NP-hard）的。若进一步 $L\in\mathrm{NP}$，称 $L$ 是 **NP 完全**（NP-complete）的。所有 NP 完全问题构成类 $\mathrm{NPC}$。
    
    若某个 NP 完全问题存在多项式时间算法，则 $\mathrm{P}=\mathrm{NP}$。

证明一个问题是 NP 完全的固定套路是：

1. 给出多项式时间验证机，说明该问题属于 NP；
2. 选一个已知 NP 完全问题，构造多项式时间归约到目标问题；
3. 双向证明归约保持答案，即原实例为是当且仅当目标实例为是。

归约的正确性必须双向验证，缺一不可；只证一个方向是初学者最常见的错误。

## 4. Cook–Levin 定理

!!! abstract "定理 4.1（Cook–Levin）"
    布尔公式可满足性问题 SAT 是 NP 完全的：
    
    $$\mathrm{SAT}=\{\langle\phi\rangle:\phi\text{ 是可满足的布尔公式}\}.$$
    
    因此，只要有一个 SAT 的多项式时间算法，就有 $\mathrm{P}=\mathrm{NP}$。

??? note "证明"
    **要证**：$\mathrm{SAT}\in\mathrm{NP}$，且对每个 $L\in\mathrm{NP}$ 都有 $L\le_{\mathrm{P}}\mathrm{SAT}$，从而 SAT 是 NP 完全的。
    
    先说明 $\mathrm{SAT}\in\mathrm{NP}$：证书取一组满足赋值，验证机代入公式逐子句求值，时间与公式长度成正比。
    
    再证 SAT 是 NP 难的。设 $L\in\mathrm{NP}$，由定义存在非确定性图灵机 $M$ 与常数 $k$，使 $M$ 在 $n^k$ 步内判定长度为 $n$ 的输入 $w$。把 $M$ 在 $w$ 上的计算过程写成 $(n^k+1)\times(n^k+1)$ 的**计算画面**（tableau）：第 $i$ 行是第 $i$ 步的纸带内容、读写头位置与当前状态。
    
    为每个格子 $(i,j)$ 与每个纸带符号 $s$ 引入布尔变量 $x_{i,j,s}$，表示该格是否含 $s$，再用子句强制：每格恰含一个符号；第一行编码初始格局（$w$ 与起始状态）；相邻两行满足 $M$ 的转移关系；某行出现接受状态。每条形如“若局部格局如此，则下一步如彼”的约束只涉及常数个格子，可写成常数长度的子句。
    
    画面共有 $O(n^{2k})$ 个格子，变量与子句数均为多项式；并且每个子句都是局部约束，故可在多项式时间内构造出公式 $\phi_{M,w}$。$M$ 接受 $w$ 当且仅当存在合法的接受计算画面，当且仅当 $\phi_{M,w}$ 可满足。于是 $L\le_{\mathrm{P}}\mathrm{SAT}$，SAT 是 NP 难的；结合 $\mathrm{SAT}\in\mathrm{NP}$ 得 SAT 是 NP 完全的。$\square$

由 Cook–Levin 定理出发，可以沿归约链传播 NP 完全性：

$$\mathrm{CIRCUIT\text{-}SAT}\le_{\mathrm{P}}\mathrm{SAT}\le_{\mathrm{P}}\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}\le_{\mathrm{P}}\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}.$$

这条链上的每个箭头都是多项式时间归约，方向都指向更难的问题；其中 3-CNF-SAT 要求公式是若干三元子句的合取；任意布尔公式都可用真值表或 Tseitin 变换在多项式时间内转成等可满足的 3-CNF。Tseitin 变换为每个子公式引入一个新变量并添加少量子句，避免真值表方法的指数膨胀，因此是证明 3-CNF-SAT 完全性的标准工具。

归约链的意义在于：只需一次 Cook–Levin 证明，后续问题便可通过局部改造继承 NP 难性。

## 5. 经典 NP 完全问题

!!! abstract "定理 5.1（CLIQUE 是 NP 完全的）"
    团问题 $\mathrm{CLIQUE}=\{\langle G,k\rangle:G\text{ 含大小为 }k\text{ 的团}\}$ 是 NP 完全的。其中团是两两相邻的顶点集合。

??? note "证明"
    **要证**：$\mathrm{CLIQUE}\in\mathrm{NP}$，且 $\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}$，从而 CLIQUE 是 NP 完全的。
    
    先说明 $\mathrm{CLIQUE}\in\mathrm{NP}$：证书取 $k$ 个顶点，验证它们两两之间有边即可，时间 $O(k^2)$。
    
    再证 3-CNF-SAT $\le_{\mathrm{P}}$ CLIQUE。设 $\phi=C_1\wedge\cdots\wedge C_k$ 有 $k$ 个子句。对每个子句 $C_r$ 中的每个文字 $l$ 建一个顶点 $v_{r,l}$；若 $r\neq s$ 且 $l$ 与 $l'$ 不互补，则在 $v_{r,l}$ 与 $v_{s,l'}$ 之间连边。同一子句内的顶点不连边。
    
    若 $\phi$ 可满足，取一组满足赋值，在每个子句中选一个为真的文字，得到 $k$ 个顶点。不同子句选出的文字不会互补（否则不能同时为真），故两两相邻，构成 $k$ 团。
    
    反之若存在 $k$ 团，因同一子句内无边，团中恰含每个子句的一个顶点。把这些顶点的文字同时赋为真；不同子句的文字不互补保证赋值无矛盾。于是每个子句都被满足，$\phi$ 可满足。这给出多项式时间的归约，故 CLIQUE 是 NP 难的，从而是 NP 完全的。$\square$

!!! abstract "定理 5.2（VERTEX-COVER 是 NP 完全的）"
    顶点覆盖问题 $\mathrm{VERTEX\text{-}COVER}=\{\langle G,k\rangle:G\text{ 有大小不超过 }k\text{ 的顶点覆盖}\}$ 是 NP 完全的。顶点覆盖是使每条边至少有一个端点被选中的顶点集合。

??? note "证明"
    **要证**：$\mathrm{VERTEX\text{-}COVER}\in\mathrm{NP}$，且 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$，从而它是 NP 完全的。
    
    $\mathrm{VERTEX\text{-}COVER}\in\mathrm{NP}$：证书取覆盖集合 $S$，验证 $|S|\le k$ 且每条边至少有一个端点在 $S$ 中，时间 $O(|V|+|E|)$。
    
    证 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$。给定 $\langle G,k\rangle$，令 $\overline{G}$ 为补图，$n=|V|$，输出 $\langle\overline{G},n-k\rangle$。只需证明：$G$ 有大小 $k$ 的团，当且仅当 $\overline{G}$ 有大小 $n-k$ 的顶点覆盖。
    
    设 $S$ 是 $G$ 的 $k$ 团，则 $S$ 中任意两点在 $G$ 中相邻，故在 $\overline{G}$ 中不相邻，即 $S$ 是 $\overline{G}$ 的独立集（两两不相邻的顶点集合）。独立集的补集是顶点覆盖：若 $\overline{G}$ 有一条边的两端都在 $S$ 内，就与 $S$ 是独立集矛盾。故 $V\setminus S$ 是大小 $n-k$ 的顶点覆盖。
    
    反之设 $C$ 是 $\overline{G}$ 的大小 $n-k$ 顶点覆盖，则 $V\setminus C$ 在 $\overline{G}$ 中无边，即在 $G$ 中两两相邻，构成大小 $k$ 的团。归约只改变图与参数，显然多项式时间可算，故 VERTEX-COVER 是 NP 完全的。$\square$

!!! abstract "定理 5.3（TSP 是 NP 完全的）"
    旅行商判定问题 $\mathrm{TSP}=\{\langle G,c,k\rangle:G\text{ 为完全图，存在总权重不超过 }k\text{ 的哈密顿回路}\}$ 是 NP 完全的。
    
    其中哈密顿回路指经过每个顶点恰好一次的闭路，$c$ 为边权函数，总权重指回路上各边权重之和。

??? note "证明"
    **要证**：$\mathrm{TSP}\in\mathrm{NP}$，且 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$，从而 TSP 是 NP 完全的。
    
    $\mathrm{TSP}\in\mathrm{NP}$：证书取一个顶点排列，验证它构成哈密顿回路并计算总权重，时间为 $O(n)$。
    
    证 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$。给定图 $G=(V,E)$，$|V|=n$。构造完全图 $G'$：若 $uv\in E$ 令权重 $c(u,v)=1$，否则令 $c(u,v)=2$；取 $k=n$。构造显然在多项式时间内完成。
    
    若 $G$ 有哈密顿回路，则该回路的 $n$ 条边在 $G'$ 中权重均为 $1$，总权重 $n\le k$。反之若 $G'$ 有总权重不超过 $n$ 的哈密顿回路，因每条边权重至少为 $1$、回路恰有 $n$ 条边，总权重只能是 $n$，故每条边权重均为 $1$，对应 $G$ 中的一条哈密顿回路。于是 TSP 是 NP 难的，从而是 NP 完全的。$\square$

上述 NP 完全性对一般权重成立；即使把权重限制为满足三角不等式，度量 TSP 仍是 NP 难的，但它有 $2$-近似与 Christofides 的 $3/2$-近似算法（见 [近似算法与随机算法](approximation.md)）。对一般 TSP，除非 $\mathrm{P}=\mathrm{NP}$，否则不存在任何常数因子的多项式近似。

沿类似的归约还能得到更多 NP 完全问题：

- 3-COLOR：判断图是否可用三种颜色正常着色；
- SUBSET-SUM：判断给定整数集合是否存在子集和恰为 $t$；
- SET-COVER：判断若干集合能否用不超过 $k$ 个集合覆盖全集；
- HAM-PATH：判断图是否含一条经过所有顶点恰好一次的路径。

这些问题共同构成了复杂性理论中的“难问题动物园”，它们之间的归约关系也是算法设计者判断新问题难度的重要参照。

## 例题

!!! example "例 6.1（3-CNF-SAT 到 CLIQUE）"
    对公式 $\phi=(x_1\vee x_2\vee x_3)\wedge(\neg x_1\vee\neg x_2\vee x_3)\wedge(\neg x_1\vee x_2\vee\neg x_3)$，按定理 5.1 构造图并找出一个 $3$ 团。

??? note "解答"
    三个子句各贡献三个顶点。取赋值 $x_1=\mathrm{T},x_2=\mathrm{T},x_3=\mathrm{T}$，则三个子句中为真的文字可分别取 $x_1$、$x_3$、$x_2$。这三个文字互不互补，故对应顶点两两相连，构成一个 $3$ 团。
    
    反之，图中任一 $3$ 团必从每个子句取一个顶点；把这些顶点的文字赋为真即可满足 $\phi$。$\square$

!!! example "例 6.2（团与顶点覆盖的互补）"
    设 $G$ 是三角形 $\{1,2,3\}$ 再加一个孤立点 $4$。求 $\overline{G}$ 的最小顶点覆盖，并验证它与 $G$ 的最大团的关系。

??? note "解答"
    $G$ 的最大团大小为 $3$（顶点 $1,2,3$）。$n=4$，故 $\overline{G}$ 的最小顶点覆盖大小应为 $n-3=1$。事实上 $\overline{G}$ 的边只有 $14,24,34$，顶点 $4$ 覆盖全部三条边，故最小覆盖为 $\{4\}$，大小为 $1$。
    
    一般地，$G$ 的团 $S$ 对应 $\overline{G}$ 的独立集 $S$，其补集 $V\setminus S$ 是顶点覆盖；这一互补关系正是定理 5.2 的归约核心。$\square$

!!! example "例 6.3（哈密顿回路到 TSP）"
    设 $G$ 是四边形 $1-2-3-4-1$ 加对角线 $13$。按定理 5.3 构造 TSP 实例，并说明阈值 $k=4$ 的含义。

??? note "解答"
    在完全图 $G'$ 中，$G$ 的边权重为 $1$，非边权重为 $2$：边 $12,23,34,41,13$ 权重 $1$，边 $24$ 权重 $2$。阈值 $k=4$。
    
    $G$ 有哈密顿回路 $1-2-3-4-1$，其权重为 $1+1+1+1=4$，故 TSP 答案为是。若某条回路用到权重 $2$ 的边 $24$，总权重至少 $5$，超过阈值。因此权重不超过 $4$ 的回路恰好对应 $G$ 的哈密顿回路。$\square$

## 习题

1. 证明 PATH（给定图 $G$、顶点 $s,t$ 与整数 $k$，问是否存在长度不超过 $k$ 的 $s$ 到 $t$ 的路）属于 P。
2. 证明 COMPOSITES（给定整数 $n$，问 $n$ 是否为合数）属于 NP，并说明它的补问题属于 co-NP。
3. 证明：若存在一个 NP 完全问题 $L$ 满足 $L\in\mathrm{P}$，则 $\mathrm{P}=\mathrm{NP}$。
4. 说明为什么“把 SAT 归约到 CLIQUE”不能用来证明 SAT 是 NP 完全的，而必须使用 Cook–Levin 定理。

??? note "习题答案"
    **1.** 从 $s$ 出发做广度优先搜索，求出到每个顶点的最短路边数；若 $t$ 可达且距离不超过 $k$ 则回答是。BFS 时间为 $O(|V|+|E|)$，是输入规模的多项式，故 PATH $\in\mathrm{P}$。
    
    **2.** 证书取 $n$ 的一个非平凡因子 $d$（$1<d<n$）。验证机检查 $d\mid n$ 且 $1<d<n$，除法在多项式时间内完成，故 COMPOSITES $\in\mathrm{NP}$。其补问题 PRIMES 问“$n$ 是否为素数”，证书应证明 $n$ 不是合数；由定义 PRIMES $\in\mathrm{co\text{-}NP}$。
    
    **3.** 任取 $L'\in\mathrm{NP}$，由 $L$ 的 NP 完全性有 $L'\le_{\mathrm{P}}L$。若 $L\in\mathrm{P}$，则先用多项式时间归约把 $L'$ 的实例变成 $L$ 的实例，再用 $L$ 的多项式算法判定，两步都是多项式时间，故 $L'\in\mathrm{P}$。于是 $\mathrm{NP}\subseteq\mathrm{P}$，结合 $\mathrm{P}\subseteq\mathrm{NP}$ 得 $\mathrm{P}=\mathrm{NP}$。
    
    **4.** 归约只能把“已知难”的问题的难度传给目标问题。SAT 到 CLIQUE 的归约说明“若 CLIQUE 容易则 SAT 容易”，即 CLIQUE 至少和 SAT 一样难；它并没有说明 SAT 本身有多难。SAT 的 NP 难性必须由 Cook–Levin 定理直接证明——对任意 NP 语言构造多项式时间归约到 SAT。

## 相关页面

- 先修：[渐进记号与算法分析](../algo/asymptotics.md)、[图的基本概念](../graph/basics.md)
- 后续：[近似算法与随机算法](approximation.md)、[最大流与最小割](../graph/maxflow.md) 中的多项式时间算法
- 相关：[动态规划](../algo/dp.md) 处理的多项式可解问题、[贪心算法](../algo/greedy.md) 的拟阵结构
- 理论背景：[不完备性定理](../math/logic/incompleteness.md)

## 教材出处

教材：*算法导论*（CLRS 中文版，第 3 版），第 34 章“NP 完全性”，PDF p.630–663。

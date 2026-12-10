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
    **要证**：复合 $g\circ f$ 是 $L_1$ 到 $L_3$ 的多项式时间归约，即 $w\in L_1\iff g(f(w))\in L_3$，且 $g\circ f$ 本身多项式时间可计算。
    
    **已知**：定义 3.1（归约函数须多项式时间可计算且双向保持答案）；命题 3.1 的假设——$f$ 把 $L_1$ 归约到 $L_2$、$g$ 把 $L_2$ 归约到 $L_3$，两者都多项式时间可计算。
    
    **第一步（把“多项式时间”写成显式界）**：否则“复合仍是多项式”无从谈起。设 $f$ 在长度为 $n$ 的输入上于 $O(n^{a})$ 步内停机，$g$ 在长度为 $m$ 的输入上于 $O(m^{b})$ 步内停机，$a,b$ 是与输入无关的常数。
    
    **第二步（控制中间串的长度）**：这是复合时唯一容易漏掉的地方。图灵机一步只写一个符号，故停机时写出的 $f(w)$ 长度不超过运行步数，即存在常数 $c$ 使 $|f(w)|\le c\,n^{a}$。不先控制 $|f(w)|$，就无法把 $g$ 的界 $O(m^{b})$ 换回 $n$ 的界。
    
    **第三步（代入第二步的界）**：以 $m=|f(w)|\le cn^{a}$ 调用 $g$，耗时 $O(m^{b})=O\bigl((cn^{a})^{b}\bigr)=O(n^{ab})$；两段串行，总时间 $O\bigl(n^{a}+n^{ab}\bigr)=O\bigl(n^{\max\{a,ab\}}\bigr)$，是 $n$ 的多项式，故 $g\circ f$ 多项式时间可计算。
    
    **第四步（核对答案保持）**：对任意 $w$，由 $f$ 是归约得 $w\in L_1\iff f(w)\in L_2$；再把 $u=f(w)$ 代入 $g$ 的归约条件得 $f(w)\in L_2\iff g(f(w))\in L_3$。两次等价传递，即 $w\in L_1\iff g(f(w))\in L_3$。
    
    **结论**：$g\circ f$ 多项式时间可计算且双向保持答案，按定义 3.1 它是 $L_1\le_{\mathrm{P}}L_3$ 的归约，故 $\le_{\mathrm{P}}$ 具有传递性。$\square$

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
    **要证**：$\mathrm{SAT}\in\mathrm{NP}$，且对每个 $L\in\mathrm{NP}$ 都有 $L\le_{\mathrm{P}}\mathrm{SAT}$；两条合起来正是定义 3.2 所要求的 NP 完全。
    
    **已知**：定义 2.1（NP 的验证机刻画）、定义 3.1（归约）、定义 3.2（NP 完全 $=$ NP 难且属于 NP）；$L\in\mathrm{NP}$ 时存在非确定性图灵机 $M$ 与常数 $k$，使 $M$ 对每个长度为 $n$ 的输入都在 $n^{k}$ 步内停机并给出正确判定（§2 末所述的等价刻画，本页直接引用）。
    
    **第一步（先证 $\mathrm{SAT}\in\mathrm{NP}$）**：只需给出一份长度多项式的证书。证书取一组满足赋值 $u$，公式的变元数不超过 $|\phi|$，故可令每个变元占一位而 $|u|\le|\phi|$；验证机按 $u$ 逐子句求值再取合取，时间 $O(|\phi|)$。这满足定义 2.1 的 $\exists u,|u|\le|w|^{c}$ 与 $O(|w|^{c})$ 两项要求。
    
    **第二步（把计算铺成画面）**：下面证 SAT 是 NP 难的。因 $M$ 至多 $n^{k}$ 步停机，取 $(n^{k}+1)\times(n^{k}+1)$ 的表格，第 $i$ 行记录第 $i$ 步的格局：纸带符号、读写头所在列、当前状态；把状态写在读写头所在的格子里，符号表就是 $\Gamma\cup Q$。
    
    **第三步（处理“提前接受”这个技术点）**：$M$ 可能远早于 $n^{k}$ 步就接受，此时后面几行没有定义，画面不唯一。约定 $M$ 一进入接受状态就原地自环（每步重写同一格、状态不变），于是“接受”恰好等价于“第 $n^{k}$ 行出现接受状态”，画面总是完整的；此改动只多一个状态与一条转移，不改变 $M$ 判定的语言。
    
    **第四步（为画面写 CNF 公式）**：对每格 $(i,j)$ 与每个符号 $s\in\Gamma\cup Q$ 引入变元 $x_{i,j,s}$，表示该格内容为 $s$；格子有 $(n^{k}+1)^{2}$ 个、符号有 $|\Gamma\cup Q|$ 个，后者与 $n$ 无关，故变元总数是 $O(n^{2k})$。逐条加子句：
    
    - 每格恰一符号：每格加一个大子句 $\bigvee_{s}x_{i,j,s}$（至少一个），并对每对 $s\ne s'$ 加 $\neg x_{i,j,s}\vee\neg x_{i,j,s'}$（至多一个），每格 $O(1)$ 条；
    - 第一行是初始格局：首行的每个格子都已被指定，对必须为空白、必须为 $w$ 的第 $j$ 个字母、必须为起始状态且读写头在首格的格子各加一个单文字子句，共 $O(n^{k})$ 条；
    - 相邻两行相容：一个格在第 $t+1$ 步的内容只由第 $t$ 步它自己与左右邻格决定（读写头每步至多移动一格，且状态就写在读写头那一格里），故“上下三格取值与下一步不符”的每种组合只涉及常数个格；转移表有限，这样的组合只有 $O(1)$ 种，每种加一个常数长的禁止子句，共 $O(n^{2k})$ 条；
    - 末行出现接受状态：一条长子句 $\bigvee_{j}x_{n^{k},j,q_{\mathrm{acc}}}$，长度 $O(n^{k})$。
    
    **第五步（数规模）**：格子 $O(n^{2k})$ 个、每格 $O(1)$ 条常数长子句，再加 $O(n^{k})$ 条初值子句与一条长 $O(n^{k})$ 的末行子句，故 $|\phi_{M,w}|=O(n^{2k})$；构造时按转移表逐格抄写子句，时间也是 $O(n^{2k})$。定义 3.1 要求归约函数本身多项式可算，而不只是“公式不大”，这一步正是在核对这一点。
    
    **第六步（核对等可满足）**：若 $M$ 接受 $w$，把它实际计算的画面逐格填真值，四条约束逐一成立，故 $\phi_{M,w}$ 可满足。反之设赋值满足 $\phi_{M,w}$：每格恰一符号使画面被唯一读出；第一行是初始格局；相邻行相容使第 $i$ 行必是 $M$ 从初始格局走 $i$ 步唯一可能的格局（对 $i$ 归纳）；末行有接受状态，故 $M$ 接受 $w$。于是 $w\in L\iff\phi_{M,w}\in\mathrm{SAT}$。
    
    **结论**：$\mathrm{SAT}\in\mathrm{NP}$ 且对一切 $L\in\mathrm{NP}$ 有 $L\le_{\mathrm{P}}\mathrm{SAT}$，即 SAT 是 NP 难的；按定义 3.2，SAT 是 NP 完全的。于是 SAT 有多项式算法时，任取 $L\in\mathrm{NP}$ 先归约再判定，得 $L\in\mathrm{P}$，故 $\mathrm{P}=\mathrm{NP}$。$\square$

由 Cook–Levin 定理出发，可以沿归约链传播 NP 完全性：

$$\mathrm{CIRCUIT\text{-}SAT}\le_{\mathrm{P}}\mathrm{SAT}\le_{\mathrm{P}}\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}\le_{\mathrm{P}}\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}.$$

这条链上的每个箭头都是多项式时间归约，方向都指向更难的问题；其中 3-CNF-SAT 要求公式是若干三元子句的合取；任意布尔公式都可用真值表或 Tseitin 变换在多项式时间内转成等可满足的 3-CNF。Tseitin 变换为每个子公式引入一个新变量并添加少量子句，避免真值表方法的指数膨胀，因此是证明 3-CNF-SAT 完全性的标准工具。

归约链的意义在于：只需一次 Cook–Levin 证明，后续问题便可通过局部改造继承 NP 难性。

## 5. 经典 NP 完全问题

!!! abstract "定理 5.1（CLIQUE 是 NP 完全的）"
    团问题 $\mathrm{CLIQUE}=\{\langle G,k\rangle:G\text{ 含大小为 }k\text{ 的团}\}$ 是 NP 完全的。其中团是两两相邻的顶点集合。

??? note "证明"
    **要证**：$\mathrm{CLIQUE}\in\mathrm{NP}$，且 $\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}$；由 3-CNF-SAT 的 NP 完全性与定义 3.2，CLIQUE 就是 NP 完全的。
    
    **已知**：定义 2.1、定义 3.1、定义 3.2；3-CNF-SAT 是 NP 完全的——定理 4.1 给出 SAT 的 NP 完全性，§4 的归约链用 Tseitin 变换把任意公式在多项式时间内化为等可满足的 3-CNF，故每个 $L\in\mathrm{NP}$ 都有 $L\le_{\mathrm{P}}\mathrm{3\text{-}CNF\text{-}SAT}$。
    
    **第一步（证 $\mathrm{CLIQUE}\in\mathrm{NP}$）**：证书取 $k$ 个顶点（若 $k>|V|$ 直接拒绝）。验证机逐对检查这 $k$ 个顶点是否相邻，共 $\binom{k}{2}=O(k^{2})$ 对，查邻接矩阵即可；证书长度 $O(k\log|V|)$ 也是多项式的。
    
    **第二步（给出归约的构造）**：设 $\phi=C_1\wedge\cdots\wedge C_k$ 共有 $k$ 个子句，每个子句含三个文字。对每个文字 $l$ 建一个顶点 $v_{r,l}$，下标 $r$ 是它所在子句的编号，共 $3k$ 个顶点；当 $r\ne s$ 且 $l$ 与 $l'$ 不互补时连边 $v_{r,l}v_{s,l'}$；同一子句的顶点之间不连边。顶点 $3k$ 个、边不超过 $O(k^{2})$ 条，而 $k\le|\phi|$，故写出图用 $O(k^{2})$ 时间，是输入规模的多项式；参数取子句数 $k$。
    
    **第三步（可满足 $\Rightarrow$ 有 $k$ 团）**：取一组满足赋值。每个子句至少有一个真文字，逐子句各挑一个（子句有限，可逐个指定），得 $k$ 个顶点，且每个子句恰贡献一个。若挑出的两个文字 $l,l'$ 来自不同子句却互补，则在同一赋值下二者皆真，矛盾；故它们不互补，按第二步的规则相连。于是这 $k$ 个顶点两两相邻，构成 $k$ 团。
    
    **第四步（有 $k$ 团 $\Rightarrow$ 可满足）**：设 $S$ 是 $k$ 团。同一子句内的顶点互不相邻，故 $S$ 在每个子句中至多取一个顶点；而子句恰有 $k$ 个、$|S|=k$，故 $S$ 恰在每个子句中取一个。把这 $k$ 个顶点的文字全赋为真：若有两个被选文字互补，它们的顶点分属不同子句却不带边，与 $S$ 是团矛盾，故赋值无矛盾（其余变元任取）。于是每个子句至少有一个真文字，$\phi$ 被满足。
    
    **结论**：$\phi$ 可满足当且仅当所构造的图有 $k$ 团，归约多项式时间可算，故 $\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}$，CLIQUE 是 NP 难的；又 $\mathrm{CLIQUE}\in\mathrm{NP}$，按定义 3.2 它是 NP 完全的。$\square$

!!! abstract "定理 5.2（VERTEX-COVER 是 NP 完全的）"
    顶点覆盖问题 $\mathrm{VERTEX\text{-}COVER}=\{\langle G,k\rangle:G\text{ 有大小不超过 }k\text{ 的顶点覆盖}\}$ 是 NP 完全的。顶点覆盖是使每条边至少有一个端点被选中的顶点集合。

??? note "证明"
    **要证**：$\mathrm{VERTEX\text{-}COVER}\in\mathrm{NP}$，且 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$；由定理 5.1 与定义 3.2，它就是 NP 完全的。
    
    **已知**：定义 2.1、定义 3.1、定义 3.2；定理 5.1（CLIQUE 是 NP 完全的）；补图的定义——对 $u\ne v$ 有 $uv\in E(\overline{G})\iff uv\notin E$。
    
    **第一步（证 $\mathrm{VERTEX\text{-}COVER}\in\mathrm{NP}$）**：证书取集合 $S$。验证机检查 $|S|\le k$，再扫描每条边确认至少一端在 $S$ 中；把 $S$ 存成位数组后这一步是 $O(|V|+|E|)$，证书长度 $O(|V|)$ 也是多项式的。
    
    **第二步（给出归约）**：给定 $\langle G,k\rangle$，取 $\overline{G}$ 为补图、$n=|V|$，输出 $\langle\overline{G},n-k\rangle$。补图有 $\binom{n}{2}$ 条候选边，逐对检查是否属于 $E$ 即可在 $O(n^{2})$ 时间内写出，参数 $n-k$ 只是一次减法，故归约多项式时间可算。下面只需证：$G$ 有大小 $k$ 的团，当且仅当 $\overline{G}$ 有大小 $n-k$ 的顶点覆盖。
    
    **第三步（团 $\Rightarrow$ 顶点覆盖）**：设 $S$ 是 $G$ 的 $k$ 团，即 $S$ 中任意两点在 $G$ 中相邻。于是对任意 $u,v\in S$ 有 $uv\in E$，从而 $uv\notin E(\overline{G})$，即 $S$ 是 $\overline{G}$ 的独立集（两两不相邻的顶点集合）。再看 $V\setminus S$：若 $\overline{G}$ 有一条边的两端都在 $S$ 内，就与“$S$ 中任意两点在 $\overline{G}$ 中不相邻”矛盾；故 $\overline{G}$ 的每条边至少有一端落在 $V\setminus S$ 中，$V\setminus S$ 是顶点覆盖，大小为 $n-k$。
    
    **第四步（顶点覆盖 $\Rightarrow$ 团）**：反之设 $C$ 是 $\overline{G}$ 的大小 $n-k$ 的顶点覆盖。则 $\overline{G}$ 的每条边至少有一端在 $C$ 中，即对任意 $u,v\in V\setminus C$ 都有 $uv\notin E(\overline{G})$；由补图关系得 $uv\in E$，故这 $n-(n-k)=k$ 个点在 $G$ 中两两相邻，构成 $k$ 团。
    
    **结论**：两个方向合起来，$G$ 有 $k$ 团当且仅当 $\overline{G}$ 有 $n-k$ 顶点覆盖，归约多项式时间可算，故 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$，它因而是 NP 难的；又它属于 NP，按定义 3.2 是 NP 完全的。$\square$

!!! abstract "定理 5.3（TSP 是 NP 完全的）"
    旅行商判定问题 $\mathrm{TSP}=\{\langle G,c,k\rangle:G\text{ 为完全图，存在总权重不超过 }k\text{ 的哈密顿回路}\}$ 是 NP 完全的。
    
    其中哈密顿回路指经过每个顶点恰好一次的闭路，$c$ 为边权函数，总权重指回路上各边权重之和。

??? note "证明"
    **要证**：$\mathrm{TSP}\in\mathrm{NP}$，且 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$；由 HAM-CYCLE 的 NP 完全性与定义 3.2，TSP 就是 NP 完全的。
    
    **已知**：定义 2.1、定义 3.1、定义 3.2；$\mathrm{HAM\text{-}CYCLE}$ 是 NP 完全的，它是 §4 归约链的一环（$\mathrm{VERTEX\text{-}COVER}\le_{\mathrm{P}}\mathrm{HAM\text{-}CYCLE}$），本页不重证该归约而只引用其结论；哈密顿回路的定义见 [Euler 图与 Hamilton 图](../graph/euler-hamilton.md) 的定义 3.1。
    
    **第一步（证 $\mathrm{TSP}\in\mathrm{NP}$）**：证书取一个顶点排列 $\pi$，长度 $O(n\log n)$。验证机检查每个顶点在 $\pi$ 中恰出现一次——这保证 $\pi$ 是一条经过所有顶点的闭路，完全图保证相邻两顶点之间都有边——再累加这 $n$ 条边的权重与 $k$ 比较，时间 $O(n)$。
    
    **第二步（给出归约）**：给定 $G=(V,E)$，$|V|=n$。构造完全图 $G'$：$uv\in E$ 时令 $c(u,v)=1$，否则令 $c(u,v)=2$；取 $k=n$。$G'$ 有 $\binom{n}{2}$ 条边，逐对判断是否在 $E$ 中即可写出，时间 $O(n^{2})$，故归约多项式时间可算。
    
    **第三步（哈密顿回路 $\Rightarrow$ 答案“是”）**：$G$ 的哈密顿回路只走 $G$ 的边，在 $G'$ 中这 $n$ 条边的权重都是 $1$，故总权重恰为 $n\le k$，它就是 $G'$ 中权重不超过 $n$ 的哈密顿回路。
    
    **第四步（答案“是”$\Rightarrow$ 哈密顿回路）**：设 $G'$ 的哈密顿回路总权重不超过 $n$。它恰含 $n$ 条边，而每条边权重至少为 $1$，若其中一条权重为 $2$ 则总和至少 $n+1>n$；故全部 $n$ 条边权重都是 $1$，即都是 $G$ 的边，这条回路就是 $G$ 的哈密顿回路。
    
    **结论**：$G$ 有哈密顿回路当且仅当所构造的 TSP 实例答案为“是”，归约多项式时间可算，故 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$，TSP 是 NP 难的；又它属于 NP，按定义 3.2 是 NP 完全的。$\square$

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

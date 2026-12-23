# NP 完全性

NP 完全性刻画了一类“答案容易验证、但至今没有多项式算法”的判定问题：只要其中任一问题有多项式算法，就有 $\mathrm{P}=\mathrm{NP}$。本页先固定判定问题、编码以及 NP 的验证机定义，再定义多项式时间归约，证明 Cook–Levin 定理，最后沿归约链得到经典问题的 NP 完全性与不可近似边界。

!!! tip "前置与延伸"
    前置：[渐进记号与算法分析](../asymptotics.md)、[图的基本概念](../../../math/graph/basics.md)。
    延伸：[近似算法与随机算法](approximation.md) 讨论 NP 难问题的近似与随机方法；可计算性背景见 [不完备性定理](../../../math/logic/incompleteness.md)。
    
## 1. 判定问题与输入编码

NP 完全性只讨论输出为一位答案的判定问题，这样“验证一个答案”与“把实例互相转换”才都有统一的形式。本节固定实例的编码方式、输入规模与时间单位。

!!! abstract "定义 1.1（判定问题、编码与多项式时间）"
    一个**判定问题**（decision problem）把每个输入实例映射为 $0$ 或 $1$。把实例按固定编码写成字母表 $\Sigma$ 上的串，答案为 $1$ 的实例全体构成**语言**（language）$L\subseteq\Sigma^*$；以下记实例 $x$ 的编码为 $\langle x\rangle$。
    
    串 $w\in\Sigma^*$ 的长度 $|w|$ 称为**输入规模**。若判定 $L$ 的算法对每个 $w$ 都在 $O(|w|^k)$ 步内停机并输出正确答案，其中 $k$ 是与输入无关的常数，则称该算法在**多项式时间**（polynomial time）内判定 $L$。本页以确定图灵机的步数计时；不同合理计算模型之间只差多项式因子。
    
    编码选择不影响是否属于多项式时间：二进制与十进制编码的长度至多相差常数倍，任意两种可互相转换的合理编码之间也存在多项式时间转换。本页默认使用二进制等合理编码。
    
最优化问题可以转成判定问题而不额外增加难度：例如“$s$ 到 $t$ 的最短路长度是否不超过 $k$”是判定版本，可用二分答案调用判定算法来求最短长度。

## 2. P、NP 与 co-NP

NP 类最常用的刻画是“多项式验证机”：猜一份证书，再在多项式时间内检查。本节给出 P、NP 与 co-NP 的定义、包含关系以及等价的图灵机刻画。

!!! abstract "定义 2.1（P、NP 与 co-NP）"
    语言 $L\in\mathrm{P}$，若存在确定图灵机在多项式时间内判定 $L$。
    
    语言 $L\in\mathrm{NP}$（nondeterministic polynomial time），若存在多项式时间**验证机**（verifier）$V$ 与常数 $c$，使得对一切 $w\in\Sigma^*$ 都有
    
    $$w\in L\iff\exists u\in\Sigma^*,\ |u|\le|w|^{c},\ V(w,u)=1.$$
    
    串 $u$ 称为**证书**（certificate）；验证机只检查证书，不负责寻找它。$\mathrm{co\text{-}NP}$ 由满足 $\overline{L}\in\mathrm{NP}$ 的语言 $L$ 组成，其中 $\overline{L}=\Sigma^*\setminus L$。
    
!!! abstract "命题 2.2（P 包含于 NP 与 co-NP）"
    若 $L\in\mathrm{P}$，则 $L\in\mathrm{NP}$ 且 $L\in\mathrm{co\text{-}NP}$。
    
??? note "证明"
    **要证**：每个多项式时间可判定的语言都属于 NP 与 co-NP。
    
    设确定图灵机 $A$ 在 $O(|w|^k)$ 步内判定 $L$。
    
    **NP 部分**：定义验证机 $V(w,u)$ 忽略证书 $u$，直接运行 $A(w)$ 并输出相同答案；取 $c=k$，证书取空串。于是 $V(w,u)=1\iff w\in L$，满足定义 2.1，故 $L\in\mathrm{NP}$。
    
    **co-NP 部分**：翻转 $A$ 的接受与拒绝状态，得到在同样 $O(|w|^k)$ 步内判定 $\overline{L}$ 的机器，故 $\overline{L}\in\mathrm{P}$。把 NP 部分的结论用于 $\overline{L}$，得 $\overline{L}\in\mathrm{NP}$，按定义即 $L\in\mathrm{co\text{-}NP}$。$\square$
    
验证机不寻找证书，只检查候选证明；例如证书可以是一组真值赋值或一个候选解。NP 也等价于“非确定性图灵机在多项式时间内接受”：机器每一步可猜多个分支，只要存在一条接受路径就接受；这条路径上的猜测串正是证书。

目前已知 $\mathrm{P}\subseteq\mathrm{NP}\subseteq\mathrm{PSPACE}$，其中 $\mathrm{PSPACE}$ 是多项式空间可判定的语言类。$\mathrm{P}=\mathrm{NP}$ 与 $\mathrm{NP}=\mathrm{co\text{-}NP}$ 都是未解决的公开问题；若 $\mathrm{P}=\mathrm{NP}$，则所有 NP 问题都有多项式时间算法。

## 3. 多项式时间归约与 NP 完全性

知道答案好验证，并不等于知道问题有多难；归约把一个问题实例多项式地转成另一个问题的实例，从而比较两者的难度。本节定义归约，证明它的传递性，并给出 NP 难与 NP 完全的判定方式。

!!! abstract "定义 3.1（多项式时间归约）"
    设 $L_1,L_2\subseteq\Sigma^*$。若存在多项式时间可计算的函数 $f:\Sigma^*\to\Sigma^*$（即存在算法对每个 $w$ 在 $O(|w|^k)$ 步内输出 $f(w)$，$k$ 为常数），使得对一切 $w\in\Sigma^*$ 都有
    
    $$w\in L_1\iff f(w)\in L_2,$$
    
    则称 $L_1$ **多项式时间归约**（polynomial-time reduction）到 $L_2$，记作 $L_1\le_{\mathrm{P}}L_2$。
    
归约方向决定用途：$L_1\le_{\mathrm{P}}L_2$ 表示 $L_2$ 至少与 $L_1$ 一样难——若能判定 $L_2$，把输入 $w$ 变成 $f(w)$ 再判定即可判定 $L_1$。因此要证明新问题 $L$ 难，应把已知难的问题归约到 $L$，而不是反过来。

!!! abstract "命题 3.2（归约的传递性）"
    若 $L_1\le_{\mathrm{P}}L_2$ 且 $L_2\le_{\mathrm{P}}L_3$，则 $L_1\le_{\mathrm{P}}L_3$。
    
??? note "证明"
    **要证**：$L_1$ 到 $L_3$ 存在多项式时间归约。
    
    设 $f$ 与 $g$ 分别为 $L_1$ 到 $L_2$ 与 $L_2$ 到 $L_3$ 的归约函数，$f$ 在长度为 $n$ 的输入上于 $O(n^a)$ 步内停机，$g$ 在长度为 $m$ 的输入上于 $O(m^b)$ 步内停机（$a,b$ 为常数）。图灵机一步只写一个符号，故 $|f(w)|\le C n^a$，其中 $C$ 为常数。于是 $g(f(w))$ 可在 $O((C n^a)^b)=O(n^{ab})$ 步内算出，整个复合耗时 $O(n^a+n^{ab})$，是 $n$ 的多项式，故 $g\circ f$ 多项式时间可计算。
    
    对任意 $w$，由 $f$ 的归约得 $w\in L_1\iff f(w)\in L_2$，再由 $g$ 的归约得 $f(w)\in L_2\iff g(f(w))\in L_3$。两次等价合成即 $w\in L_1\iff g(f(w))\in L_3$，故 $g\circ f$ 是所需的归约。$\square$
    
!!! abstract "定义 3.3（NP 难与 NP 完全）"
    若对每个 $L'\in\mathrm{NP}$ 都有 $L'\le_{\mathrm{P}}L$，称 $L$ 是 **NP 难**（NP-hard）的；若进一步 $L\in\mathrm{NP}$，称 $L$ 是 **NP 完全**（NP-complete）的。所有 NP 完全问题构成类 $\mathrm{NPC}$（NP-complete problems）。
    
NP 难只要求难度不低于 NP，不要求 $L$ 属于 NP；只有同时属于 NP 时才称 NP 完全。
    
!!! abstract "推论 3.4（NP 完全问题的算法与 P=NP）"
    若存在 NP 完全问题 $L$ 满足 $L\in\mathrm{P}$，则 $\mathrm{P}=\mathrm{NP}$。
    
??? note "证明"
    **要证**：存在一个有多项式时间算法的 NP 完全问题推出 $\mathrm{P}=\mathrm{NP}$。
    
    任取 $L'\in\mathrm{NP}$。由 $L$ 的 NP 难性有 $L'\le_{\mathrm{P}}L$；由 $L\in\mathrm{P}$，判定 $L$ 有多项式时间算法。先归约再判定，两步各为多项式时间，故 $L'\in\mathrm{P}$。于是 $\mathrm{NP}\subseteq\mathrm{P}$；结合命题 2.2 的 $\mathrm{P}\subseteq\mathrm{NP}$，得 $\mathrm{P}=\mathrm{NP}$。$\square$
    
证明一个问题是 NP 完全的固定套路是：先给出多项式验证机与多项式长度的证书，说明它属于 NP；再选一个已知 NP 完全问题，构造多项式时间归约到它；最后双向验证答案保持，并核对归约本身多项式时间可算。

## 4. Cook–Levin 定理

定义 3.3 只给出了 NP 完全性的含义，还没有证明这样的问题存在。Cook–Levin 定理把一台非确定性图灵机的整段计算写成一个布尔公式，证明可满足性问题（satisfiability，SAT）是第一个 NP 完全问题；再经 Tseitin 变换得到 3-合取范式可满足性问题（3-CNF-SAT）。布尔公式由变元、$\wedge,\vee,\neg$ 与括号构成；**文字**（literal）是变元或其否定，子句是文字的析取。

!!! abstract "定理 4.1（Cook–Levin）"
    $\mathrm{SAT}=\{\langle\phi\rangle:\phi\text{ 是可满足的布尔公式}\}$ 是 NP 完全的。可满足指存在一组真值赋值使公式为真。
    
??? note "证明"
    **要证**：$\mathrm{SAT}\in\mathrm{NP}$，且对每个 $L\in\mathrm{NP}$ 都有 $L\le_{\mathrm{P}}\mathrm{SAT}$；于是按定义 3.3，SAT 是 NP 完全的。
    
    **第一步（成员资格）**：证书取一组满足赋值 $u$。设 $\phi$ 有 $m$ 个出现过的变元，则 $|u|=m\le|\phi|$；验证机把赋值代入 $\phi$，按公式结构求值，时间 $O(|\phi|)$。按定义 2.1，$\mathrm{SAT}\in\mathrm{NP}$。
    
    **第二步（计算画面）**：设 $L\in\mathrm{NP}$。由 NP 的非确定性图灵机刻画（见定义 2.1 后的说明），存在机器 $M$ 与常数 $k\ge1$，使 $M$ 的每条计算路径对长度为 $n$ 的输入 $w$ 都在 $p(n)=n^k+1$ 步内停机，且 $w\in L$ 当且仅当存在接受路径。约定 $M$ 进入接受或拒绝状态后原地自环，于是 $M$ 接受 $w$ 当且仅当第 $p(n)$ 步后处于接受状态。若 $M$ 接受，取它的一个接受计算；把第 $i$ 步的格局写成第 $i$ 行，得到一个 $(p(n)+1)\times(p(n)+1)$ 的画面。设纸带字母表为 $\Gamma$、状态集为 $Q$。每格记录纸带符号，读写头所在格同时记录状态；把该格的“纸带符号 $+$ 状态”看成一个符号后，每格内容取自有限集 $\Gamma\cup(\Gamma\times Q)$，其大小与输入无关。
    
    **第三步（写成公式）**：对每格 $(i,j)$ 与每个可能符号 $s$ 设变元 $x_{i,j,s}$，表示该格内容为 $s$，变元总数为 $O(p(n)^2)$。逐项加入子句：每格恰有一个符号；首行是初始格局；相邻两行按转移表相容；末行出现接受状态。前三类约束每格只涉及常数个符号，可写成 $O(1)$ 条长度有界的子句，末行一条子句长为 $O(p(n))$。因此子句总数也是 $O(p(n)^2)$，把这些子句取合取得公式 $\phi_{M,w}$，可在 $O(p(n)^2)$ 时间内写出，是 $w$ 的多项式。相邻两行相容只涉及常数个符号，是因为读写头每步至多移动一格，下一格的内容只由当前行相邻三格与转移表决定。
    
    **第四步（等可满足）**：若 $M$ 接受 $w$，把上述接受计算逐格赋值，所有子句成立，故 $\phi_{M,w}$ 可满足。反之，设赋值满足 $\phi_{M,w}$：每格恰有一个符号使画面被唯一读出，首行是初始格局，相邻行相容使第 $i$ 行必是 $M$ 从初始格局走 $i$ 步后的格局（按行号归纳），末行有接受状态，故 $M$ 接受 $w$。于是 $w\in L\iff\phi_{M,w}\in\mathrm{SAT}$，且归约多项式时间可算，故 $L\le_{\mathrm{P}}\mathrm{SAT}$。
    
    **结论**：SAT 属于 NP 且是 NP 难的，按定义 3.3 是 NP 完全的；若 SAT 有多项式时间算法，则每个 $L\in\mathrm{NP}$ 先归约再判定，便得 $\mathrm{P}=\mathrm{NP}$。$\square$
    
!!! abstract "定理 4.2（3-CNF-SAT 是 NP 完全的）"
    记 $\mathrm{3\text{-}CNF\text{-}SAT}=\{\langle\phi\rangle:\phi\text{ 是每个子句恰含三个文字的合取范式且可满足}\}$。这里合取范式是若干子句的合取；每个子句恰含三个文字的合取范式称为 3-合取范式（3-CNF）。则 3-CNF-SAT 是 NP 完全的。
    
??? note "证明"
    **要证**：$\mathrm{3\text{-}CNF\text{-}SAT}\in\mathrm{NP}$，且 $\mathrm{SAT}\le_{\mathrm{P}}\mathrm{3\text{-}CNF\text{-}SAT}$；于是按定义 3.3，它是 NP 完全的。
    
    **成员资格**：证书取一组满足赋值；$\phi$ 的变元数与子句数都不超过 $|\phi|$，故证书长度多项式，逐子句检查三个文字需 $O(|\phi|)$ 时间，故 3-CNF-SAT 属于 NP。
    
    **归约**：对任意布尔公式 $\psi$ 做 Tseitin 变换：按语法树自底向上，为每个不是文字的子公式 $z$ 引入新变元 $x_z$，并添加子句使 $x_z$ 与 $z$ 同值。若 $z=a\wedge b$，加 $\neg x_z\vee a$、$\neg x_z\vee b$、$x_z\vee\neg a\vee\neg b$；若 $z=a\vee b$，加 $x_z\vee\neg a$、$x_z\vee\neg b$、$\neg x_z\vee a\vee b$；若 $z=\neg a$，加 $a\vee x_z$、$\neg a\vee\neg x_z$。最后加入一条要求根子公式为真的子句，并把长度不足三个文字的子句补成等价的 3-CNF 子句（例如二元子句 $l_1\vee l_2$ 可用新变元 $y$ 换成 $(l_1\vee l_2\vee y)\wedge(l_1\vee l_2\vee\neg y)$，单文字子句同理）。每个子公式只产生常数个变元与子句，构造可在 $O(|\psi|)$ 时间内完成。
    
    **双向保持**：若 $\psi$ 在赋值下为真，按每个子公式的值给相应新变元赋同值，则所有子句成立，故所得 3-CNF 可满足。反之，若所得 3-CNF 可满足，则 Tseitin 子句强制每个新变元与对应子公式同值，补齐子句按构造等价于原短子句，逐层归纳得根子公式为真，故 $\psi$ 可满足。所以 $\psi$ 可满足当且仅当所得 3-CNF 可满足。$\square$
    
## 5. 经典 NP 完全问题与归约链

SAT 与 3-CNF-SAT 提供了起点：此后每个问题只需通过一次多项式归约继承 NP 难性。本节完整证明团问题 CLIQUE 与顶点覆盖问题 VERTEX-COVER 的 NP 完全性，说明哈密顿圈判定问题 HAM-CYCLE 与旅行商问题（traveling salesman problem，TSP）在归约链中的位置，并给出不可近似的边界。

!!! abstract "定理 5.1（团问题是 NP 完全的）"
    给定简单无向图 $G=(V,E)$ 与正整数 $k$，团问题是判定 $G$ 是否含大小为 $k$ 的团；记 $\mathrm{CLIQUE}=\{\langle G,k\rangle:G\text{ 含大小为 }k\text{ 的团}\}$，其中团是两两相邻的顶点集合。则 CLIQUE 是 NP 完全的。
    
??? note "证明"
    **要证**：$\mathrm{CLIQUE}\in\mathrm{NP}$，且 $\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}$。
    
    **成员资格**：证书取 $k$ 个顶点。验证机先查 $k\le|V|$，再检查这 $k$ 个顶点两两相邻，共 $\binom{k}{2}$ 对，时间 $O(k^2)$，证书长度 $O(k\lg |V|)$，均为多项式。
    
    **归约**：设 $\phi=C_1\wedge\cdots\wedge C_k$ 是 3-CNF，每个子句 $C_r$ 恰有三个文字。对每个文字 $l$ 建顶点 $v_{r,l}$（$r$ 为它所在子句的编号），共 $3k$ 个顶点；当 $r\ne s$ 且 $l$ 与 $l'$ 不互补时连边，同一子句内的顶点之间不连边。建图用 $O(k^2)$ 时间，是输入规模的多项式。
    
    **可满足 $\Rightarrow$ 有 $k$ 团**：取一组满足赋值；每个子句至少有一个真文字，逐子句各挑一个，得 $k$ 个顶点。若挑出的两个文字来自不同子句却互补，则它们不可能同时为真，矛盾；故它们不互补，按构造相邻。于是这 $k$ 个顶点两两相邻，构成 $k$ 团。
    
    **有 $k$ 团 $\Rightarrow$ 可满足**：同一子句内的顶点互不相邻，故 $k$ 团在每个子句中至多取一个顶点；子句恰有 $k$ 个且团有 $k$ 个顶点，故每子句恰取一个。把这些顶点的文字都赋为真：若其中两个文字互补，它们的顶点不连边，与团矛盾，故赋值无矛盾；其余变元任取，每个子句至少有一个真文字，$\phi$ 可满足。
    
    **结论**：归约保持答案且多项式时间可算，故 $\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}$；结合定义 3.3 与定理 4.2，CLIQUE 是 NP 完全的。$\square$
    
!!! abstract "定理 5.2（顶点覆盖问题是 NP 完全的）"
    给定简单无向图 $G=(V,E)$ 与非负整数 $k$，顶点覆盖问题是判定是否存在大小不超过 $k$ 的顶点覆盖；记 $\mathrm{VERTEX\text{-}COVER}=\{\langle G,k\rangle:G\text{ 有大小不超过 }k\text{ 的顶点覆盖}\}$，其中顶点覆盖是使每条边至少有一个端点被选中的顶点集合。则 VERTEX-COVER 是 NP 完全的。
    
??? note "证明"
    **要证**：$\mathrm{VERTEX\text{-}COVER}\in\mathrm{NP}$，且 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$。
    
    **成员资格**：证书取集合 $S$。验证机检查 $|S|\le k$，再扫描每条边确认至少一端在 $S$ 中；证书长度 $O(|V|)$，验证时间 $O(|V|+|E|)$，均为多项式。
    
    **归约**：给定 $\langle G,k\rangle$ 与 $n=|V|$，令 $\overline{G}$ 为 $G$ 的补图（$uv\in E(\overline{G})\iff uv\notin E$，$u\ne v$），输出 $\langle\overline{G},n-k\rangle$。补图可在 $O(n^2)$ 时间写出。若 $k>n$，则源实例的 CLIQUE 答案为否，而输出阈值 $n-k<0$ 使目标 VERTEX-COVER 实例的答案也为否；以下设 $1\le k\le n$。
    
    **双向验证**：若 $S$ 是 $G$ 的 $k$ 团，则 $S$ 中任意两点在 $G$ 中相邻，故在 $\overline{G}$ 中不相邻，$S$ 是 $\overline{G}$ 的独立集；于是 $\overline{G}$ 的每条边至少有一端不在 $S$ 中，即 $V\setminus S$ 是大小为 $n-k$ 的顶点覆盖。反之，设 $C$ 是 $\overline{G}$ 的大小不超过 $n-k$ 的顶点覆盖；可向 $C$ 中加入顶点直到 $|C|=n-k$，仍是顶点覆盖，于是 $V\setminus C$ 大小为 $k$，且其中任意两点在 $\overline{G}$ 中不相邻（否则该边不被 $C$ 覆盖），故在 $G$ 中相邻，构成 $k$ 团。
    
    **结论**：归约保持答案且多项式时间可算，故 $\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}$；结合定义 3.3 与定理 5.1，VERTEX-COVER 是 NP 完全的。$\square$
    
!!! abstract "定理 5.3（TSP 是 NP 完全的）"
    旅行商问题的判定版本 $\mathrm{TSP}=\{\langle G,c,k\rangle:G\text{ 是完全图，且存在总权重不超过 }k\text{ 的哈密顿圈}\}$ 是 NP 完全的。这里哈密顿圈指经过每个顶点恰好一次的圈（见 [Euler 图与 Hamilton 图](../../../math/graph/euler-hamilton.md)），$c$ 为边权函数。
    
??? note "证明"
    **要证**：$\mathrm{TSP}\in\mathrm{NP}$，且 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$；其中 HAM-CYCLE 判定图是否有哈密顿圈，它属于 NP（证书取顶点排列，验证相邻边），又由顶点覆盖到哈密顿圈的标准归约知其为 NP 难，故为 NP 完全。
    
    **成员资格**：证书取一个顶点排列。完全图保证相邻顶点间有边，验证机检查每个顶点恰出现一次并累加 $n$ 条边的权重与 $k$ 比较，时间 $O(n)$，证书长度 $O(n\lg n)$。
    
    **归约**：给定 $G=(V,E)$、$n=|V|$，构造完全图 $G'$：$uv\in E$ 时令 $c(u,v)=1$，否则令 $c(u,v)=2$，取阈值 $k=n$。$G'$ 有 $\binom{n}{2}$ 条边，可在 $O(n^2)$ 时间内写出。
    
    **双向**：若 $G$ 有哈密顿圈，其 $n$ 条边全在 $E$ 中，在 $G'$ 中权重都是 $1$，总权重为 $n$，故 TSP 实例答案为是。反之，若 $G'$ 有总权重不超过 $n$ 的哈密顿圈，它恰有 $n$ 条边且每条权重至少为 $1$；若用到权重 $2$ 的边，总权重至少为 $n+1$，矛盾。故全部边权重为 $1$，都在 $E$ 中，这个圈就是 $G$ 的哈密顿圈。
    
    **结论**：归约保持答案且多项式时间可算，故 $\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}$；结合定义 3.3 与 HAM-CYCLE 的 NP 完全性，TSP 是 NP 完全的。$\square$
    
把定理 4.2、5.1、5.2、5.3 串起来，得到

$$\mathrm{SAT}\le_{\mathrm{P}}\mathrm{3\text{-}CNF\text{-}SAT}\le_{\mathrm{P}}\mathrm{CLIQUE}\le_{\mathrm{P}}\mathrm{VERTEX\text{-}COVER}\le_{\mathrm{P}}\mathrm{HAM\text{-}CYCLE}\le_{\mathrm{P}}\mathrm{TSP}.$$

除 $\mathrm{VERTEX\text{-}COVER}\le_{\mathrm{P}}\mathrm{HAM\text{-}CYCLE}$ 外，本页给出了其余归约的双向论证；链上各问题都属于 NP 且为 NP 难，故都是 NP 完全。

注意 NP 完全要求“NP 难 + 属于 NP”；最优化版本（如求最小权重哈密顿圈）没有“属于 NP”这一说，只能称 NP 难。若 $\mathrm{P}\ne\mathrm{NP}$，一般 TSP 不存在任何常数因子多项式近似；度量 TSP 有 $2$-近似与 Christofides 的 $3/2$-近似，详见 [近似算法与随机算法](approximation.md)。

## 例题

!!! example "例 6.1（3-CNF-SAT 到 CLIQUE）"
    对 $\phi=(x_1\vee x_2\vee x_3)\wedge(\neg x_1\vee\neg x_2\vee x_3)\wedge(\neg x_1\vee x_2\vee\neg x_3)$，按定理 5.1 的构造找出一个 $3$ 团。
    
??? note "解答"
    三个子句各贡献三个顶点，顶点记为 $v_{r,l}$；不同子句中互补的文字之间不连边，其余不同子句的顶点两两相连。取赋值 $x_1=x_2=x_3=\text{真}$，三个子句中为真的文字可分别取 $x_1,x_3,x_2$，它们两两不互补，故对应顶点构成一个 $3$ 团。
    
    反过来，任一 $3$ 团必从每个子句取一个顶点，把选定文字都赋真即可满足 $\phi$。本题检验了定理 5.1 归约的两个方向。$\square$
    
!!! example "例 6.2（哈密顿圈到 TSP）"
    设 $G$ 是四边形 $1-2-3-4-1$ 加对角线 $13$。按定理 5.3 构造 TSP 实例，并说明阈值 $k=4$ 的作用。
    
??? note "解答"
    $G$ 有 $n=4$ 个顶点。在完全图 $G'$ 中，边 $12,23,34,41,13$ 的权重为 $1$，非边 $24$ 的权重为 $2$，阈值取 $k=4$。$G$ 有哈密顿圈 $1-2-3-4-1$，总权重 $4$。若哈密顿圈用到权重 $2$ 的边 $24$，则 $4$ 条边的总权重至少为 $5$，超过阈值；故权重不超过 $4$ 的哈密顿圈恰好对应 $G$ 的哈密顿圈。$\square$
    
## 习题

1. 证明 PATH（给定无向图 $G$、顶点 $s,t$ 与整数 $k$，问是否存在长度不超过 $k$ 的 $s$ 到 $t$ 的路）属于 $\mathrm{P}$。
2. 在定理 5.3 的归约中，若把阈值 $k=n$ 改为 $k=n+1$，双向论证的哪一步失效？取 $G$ 为四个顶点的路径 $1-2-3-4$ 说明。

??? note "习题答案"
    **1.** 从 $s$ 出发做广度优先搜索，计算到每个顶点的最短路（边数）。若 $t$ 可达且距离不超过 $k$，回答是；否则回答否。广度优先搜索的时间为 $O(|V|+|E|)$，是输入规模的多项式，故 PATH 属于 P。
    
    **2.** 双向论证中“TSP 答案为是 $\Rightarrow$ $G$ 有哈密顿圈”这一步失效。对路径 $1-2-3-4$，$G$ 没有哈密顿圈；但在完全图 $G'$ 中，圈 $1-2-3-4-1$ 的边 $12,23,34$ 权重为 $1$，边 $41$ 不在 $G$ 中，权重为 $2$，总权重 $5=n+1$，故阈值 $n+1$ 会把该实例判为是。
    
## 相关页面

- 先修：[渐进记号与算法分析](../asymptotics.md)、[图的基本概念](../../../math/graph/basics.md)
- 后续：[近似算法与随机算法](approximation.md)
- 对照：[动态规划](../dp.md)
- 应用/延伸：[不完备性定理](../../../math/logic/incompleteness.md)

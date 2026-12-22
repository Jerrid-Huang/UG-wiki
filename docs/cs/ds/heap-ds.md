# 堆与可并堆

堆（heap）是支持“取最小/最大元素”的动态集合，也是优先队列与图算法的基石。本页从二叉堆出发，介绍支持高效合并的左偏树与斜堆，剖析斐波那契堆的结构与摊还分析，最后给出能在 $\mathcal{O}(\log\log u)$ 时间内操作整数集合的 van Emde Boas 树。

!!! tip "前置与后续"
    前置：[栈、队列、链表与根树](elementary-ds.md) 中的树表示，[摊还分析](../algo/amortized.md) 中的势能方法。后续：[最小生成树](../algo/graph/mst.md) 与 [单源最短路径](../algo/graph/sssp.md) 中的优先队列优化。

## 1. 二叉堆回顾

!!! abstract "定义 1.1（二叉堆）"
    **二叉堆**（binary heap）是用数组存储的近似完全二叉树，支持**堆性质**：大根堆中 $A[\mathrm{parent}(i)]\ge A[i]$，小根堆中 $A[\mathrm{parent}(i)]\le A[i]$。下标满足 $\mathrm{parent}(i)=\lfloor i/2\rfloor$、$\mathrm{left}(i)=2i$、$\mathrm{right}(i)=2i+1$。

由于树是“填满左边”的，$n$ 个元素的堆高度为 $\lfloor\log_2 n\rfloor$。`MAX-HEAPIFY(i)` 假设左右子树已是堆，只让 $A[i]$ 沿较大孩子下沉，时间 $\mathcal{O}(\log n)$；`BUILD-MAX-HEAP` 从 $\lfloor n/2\rfloor$ 到 $1$ 依次调用它。

优先队列的四个操作都可由二叉堆实现：`MAXIMUM` 为 $\mathcal{O}(1)$，`INSERT`、`EXTRACT-MAX`、`INCREASE-KEY` 均为 $\mathcal{O}(\log n)$。堆排序正是反复取堆顶并缩小堆（见 [堆排序与优先队列](../algo/heapsort.md)）。

二叉堆的数组表示有三个直接好处：

- 不需要显式存储孩子指针，节省一半以上空间；
- 父子下标可即时计算，缓存局部性极好；
- 最后一个元素的位置天然给出“在末尾插入”与“删除末尾”的实现。

优先队列广泛用于任务调度、事件模拟、Dijkstra 与 Prim 算法；这些场景只要求“取最小/最大”，不要求全局有序，因此堆比平衡搜索树更轻量。

!!! abstract "定理 1.1（线性时间建堆）"
    对含 $n$ 个元素的数组调用 `BUILD-MAX-HEAP`，总时间为 $\mathcal{O}(n)$。

??? note "证明"
    **要证**：`BUILD-MAX-HEAP` 的总时间为 $\mathcal{O}(n)$，即全部结点上 `MAX-HEAPIFY` 的代价之和与 $n$ 同阶，而不是 $n$ 次 $\mathcal{O}(\log n)$ 插入的 $\mathcal{O}(n\log n)$。

    高度为 $h$ 的结点至多有 $\lceil n/2^{h+1}\rceil$ 个，`MAX-HEAPIFY` 在该结点上的代价为 $\mathcal{O}(h)$。总代价为

    $$\sum_{h=0}^{\lfloor\log_2 n\rfloor}\frac{n}{2^{h+1}}\cdot h=\frac{n}{2}\sum_{h\ge0}\frac{h}{2^h}=n.$$

    最后一步用了恒等式 $\sum_{h\ge0}h/2^h=2$。因此建堆是线性时间，而不是 $n$ 次 $\mathcal{O}(\log n)$ 插入的 $\mathcal{O}(n\log n)$。$\square$

!!! example "例 1.1（建堆）"
    对数组 $[4,1,3,2,16,9,10,14,8,7]$ 建大根堆，结果是什么？

??? note "解答"
    从 $i=5$ 开始向前调整：$16$ 上浮到根附近，$14$ 上浮，$10$ 与 $9$ 调整，最终得到

    $$[16,14,10,8,7,9,3,2,4,1].$$

    可逐项验证 $A[\mathrm{parent}(i)]\ge A[i]$；例如下标 $2$ 的 $14$ 大于孩子 $8,7$，下标 $3$ 的 $10$ 大于孩子 $9,3$。

二叉堆的弱点是**合并**：把两个堆合并只能把元素逐个插入，代价 $\mathcal{O}(n\log n)$。可并堆（mergeable heap）正是为支持高效 `UNION` 而设计的。

## 2. 可并堆：左偏树与斜堆

!!! abstract "定义 2.1（左偏树）"
    **左偏树**（leftist tree）是满足堆性质的有序二叉树，每个结点维护**零路径长**（null path length）$dist(x)$：空指针的 $dist$ 为 $-1$，非空结点的 $dist(x)=dist(x.right)+1$，并要求 $dist(x.left)\ge dist(x.right)$。

左偏性质保证“右路径”（从根沿右孩子到空的路径）很短，而合并操作恰好只沿右路径递归。合并两棵左偏树时，先比较根的关键字，把较小者作为新根，再递归合并它的右子树与另一棵树；返回后若左孩子的 $dist$ 小于右孩子，就交换两个孩子。

!!! abstract "定理 2.1（左偏树合并的复杂度）"
    含 $n$ 个结点的左偏树，其右路径长度不超过 $\lfloor\log_2(n+1)\rfloor$，因此合并两棵左偏树的时间为 $\mathcal{O}(\log n)$。

??? note "证明"
    **要证**：左偏树的右路径长度不超过 $\lfloor\log_2(n+1)\rfloor$，因此合并两棵左偏树只递归 $\mathcal{O}(\log n)$ 层。

    先证：以 $x$ 为根的子树至少有 $2^{dist(x)+1}-1$ 个结点。对 $dist(x)$ 归纳。$dist(x)=-1$ 时为空树，结点数 $0=2^0-1$。

    设 $dist(x)=d$。由定义 $dist(x.right)=d-1$，右子树至少 $2^{d}-1$ 个结点；由左偏性质 $dist(x.left)\ge d-1$，左子树至少 $2^{d}-1$ 个结点。加上 $x$ 本身，子树至少有 $2^{d+1}-1$ 个结点。

    设整棵树有 $n$ 个结点、根为零路径长 $d$，则 $n\ge2^{d+1}-1$，即 $d\le\log_2(n+1)-1$。右路径每层 $dist$ 减一，长度即 $d+1\le\log_2(n+1)$，故合并只递归 $\mathcal{O}(\log n)$ 层。$\square$

**斜堆**（skew heap）去掉 $dist$ 与左偏条件，合并后**无条件交换**左右孩子。单次合并可能很深，但势能分析可证其摊还代价为 $\mathcal{O}(\log n)$：把“重结点”（右子树大小超过一半）的数目作为势能，每次合并只翻转右路径上的结点。

斜堆的优点是每个结点少存一个 $dist$ 字段，实现更短；缺点是单次操作可能很慢，只有摊还界而没有最坏界。若某次操作必须立刻完成（如实时系统），左偏树更合适；若追求空间与代码简洁，斜堆更合适。

左偏树与斜堆的合并都只沿右路径重建结点，因此天然适合做成可持久化版本：合并两棵堆只需新复制 $\mathcal{O}(\log n)$ 个结点，旧版本仍然可用（Okasaki 的函数式堆即基于此）。

左偏树与斜堆都只用两个指针，支持 `MAKE-HEAP`、`INSERT`、`MINIMUM`、`EXTRACT-MIN`、`UNION`，其中 `UNION` 为 $\mathcal{O}(\log n)$ 或摊还 $\mathcal{O}(\log n)$。它们不直接支持高效 `DECREASE-KEY`，这是斐波那契堆要解决的问题。

左偏树上的基本操作都可以归约到合并：

- `INSERT(x)`：把单结点堆与目标堆合并；
- `MINIMUM`：返回根的关键字；
- `EXTRACT-MIN`：合并根的左右子树；
- `UNION`：直接调用合并过程。

因此只要实现好 `MERGE`，其余操作都是常数次调用。这也是可并堆的设计哲学：把“合并”作为唯一原语。

!!! example "例 2.1（合并两棵左偏树）"
    左偏树 $T_1$：根 $3$，左孩子 $5$，右孩子 $7$；左偏树 $T_2$：根 $4$，左孩子 $6$。合并后根与形状如何？

??? note "解答"
    $3<4$，以 $3$ 为根，递归合并 $T_1$ 的右子树（单结点 $7$）与 $T_2$。$4<7$，以 $4$ 为根，$4$ 的左孩子为 $6$、右孩子为 $7$，此时 $dist(4)=1$。

    回到 $3$：左孩子 $5$ 的 $dist=0$，右孩子 $4$ 的 $dist=1$，左偏性质被破坏，交换两个孩子。最终根为 $3$，左孩子 $4$（带 $6,7$），右孩子 $5$，$dist(3)=1$。

## 3. 斐波那契堆的结构

!!! abstract "定义 3.1（斐波那契堆）"
    **斐波那契堆**（Fibonacci heap）是一组满足小根堆性质的有序树的集合。每个结点含关键字、度数（孩子数）、标记位；所有树的根用双向循环链表串成**根链表**，$H.min$ 指向最小关键字结点。

斐波那契堆采用**惰性合并**：`INSERT` 只把新结点挂到根链表，$\mathcal{O}(1)$；`UNION` 只拼接两个根链表，$\mathcal{O}(1)$；`MINIMUM` 直接读 $H.min$，$\mathcal{O}(1)$。真正的整理推迟到 `EXTRACT-MIN` 时进行。

`EXTRACT-MIN` 先摘除最小结点，把它的所有孩子提升到根链表，然后**合并**（consolidate）：用一个按度数索引的数组，反复把度数相同的两棵树链接，直到每个度数至多一棵树。链接时关键字较大者成为较小者的孩子，并增加其度数。

斐波那契堆的每个结点维护以下字段：

- `key`：关键字；
- `degree`：孩子个数；
- `mark`：是否已失去一个孩子；
- `p`、`child`、`left`、`right`：父、孩子与兄弟指针。

根链表是双向循环链表，因此摘除任意根、拼接两个根链表都只需常数次指针修改；这也是 `UNION` 能做到 $\mathcal{O}(1)$ 的原因。

!!! abstract "定理 3.1（斐波那契堆的操作界）"
    斐波那契堆支持 `INSERT`、`MINIMUM`、`UNION`、`DECREASE-KEY` 的摊还时间 $\mathcal{O}(1)$，`EXTRACT-MIN` 与 `DELETE` 的摊还时间 $\mathcal{O}(\log n)$。

其中 `DECREASE-KEY` 把关键字减小后，若破坏堆性质就把该结点**切断**（cut）到根链表，并清除其标记；若其父结点已被标记，则继续向上级联切断（cascading cut）。切断操作是 $\mathcal{O}(1)$ 的，关键在于摊还分析。

## 4. 斐波那契堆的摊还分析

定义势函数 $\Phi(H)=t(H)+2m(H)$，其中 $t(H)$ 是根链表中的树数，$m(H)$ 是已标记结点数。空堆势为 $0$，势始终非负，因此势能方法给出的摊还界成立。

对 `INSERT`：实际代价 $\mathcal{O}(1)$，树数加一，势增 $1$，摊还代价仍为 $\mathcal{O}(1)$。对 `UNION`：两堆势相加，实际代价 $\mathcal{O}(1)$，摊还 $\mathcal{O}(1)$。

对 `EXTRACT-MIN`：设操作前有 $t$ 棵树，度数最大为 $D(n)$。摘除最小结点与提升孩子花费 $\mathcal{O}(D(n)+t)$；合并阶段至多处理 $\mathcal{O}(D(n)+t)$ 个根。操作后树数至多 $D(n)+1$，势从 $t+2m$ 变为至多 $D(n)+1+2m$，势变化为 $\mathcal{O}(D(n)-t)$。

把实际代价与势变化相加，$t$ 被抵消，摊还代价为 $\mathcal{O}(D(n))$。可以证明 $D(n)=\mathcal{O}(\log n)$（更精确地 $D(n)\le\log_\varphi n$，$\varphi=(1+\sqrt5)/2$），故 `EXTRACT-MIN` 摊还 $\mathcal{O}(\log n)$。

度数界 $D(n)\le\log_\varphi n$ 的直觉是：一个度数为 $k$ 的结点，其第 $i$ 个孩子在被链接时度数至少为 $i-1$，由此可归纳出该子树至少有 $F_{k+2}$ 个结点，$F$ 为 Fibonacci 数，故 $k=\mathcal{O}(\log n)$。

各操作的摊还代价可汇总为：

- `INSERT`、`MINIMUM`、`UNION`、`DECREASE-KEY`：$\mathcal{O}(1)$；
- `EXTRACT-MIN`、`DELETE`：$\mathcal{O}(\log n)$；
- 单次 `EXTRACT-MIN` 的最坏代价为 $\mathcal{O}(n)$，但摊还后仅为 $\mathcal{O}(\log n)$。

对 `DECREASE-KEY`：每次切断把结点移到根链表，树数加一；若该结点原被标记，则标记数减一。一次切断的势变化至多 $+1$（若原被标记则为 $1-2=-1$），而实际代价为 $\mathcal{O}(1)$，故摊还代价为 $\mathcal{O}(1)$。级联切断的每一层都按同样方式记账，总势能不会透支。

## 5. van Emde Boas 树

当关键字是 $\{0,1,\dots,u-1\}$ 中的整数且 $u$ 不太大时，可以用**位向量**直接标记存在性，但查找前驱/后继最坏要扫描 $\Theta(u)$ 位。van Emde Boas 树通过分块递归把这一代价降到 $\mathcal{O}(\log\log u)$。

!!! abstract "定义 5.1（van Emde Boas 树）"
    设 $u=2^{2^k}$。**van Emde Boas 树**（vEB 树）把全域分成 $\sqrt u$ 个**簇**（cluster），每个簇大小 $\sqrt u$，另设一个规模 $\sqrt u$ 的**摘要**（summary）记录哪些簇非空。每个结点还保存当前集合的最小值 $min$ 与最大值 $max$。

查找后继 `SUCCESSOR(x)` 的逻辑是：若 $x<min$ 直接返回 $min$；否则看 $x$ 所在簇内是否有更大的元素，有则递归该簇；否则递归摘要，找到下一个非空簇，再返回该簇的最小值。插入、删除、前驱完全对称。

!!! abstract "定理 5.1（vEB 树的操作时间）"
    在 $u=2^{2^k}$ 的 vEB 树上，`MEMBER`、`MINIMUM`、`MAXIMUM`、`SUCCESSOR`、`PREDECESSOR`、`INSERT`、`DELETE` 的时间均为 $\mathcal{O}(\log\log u)$，空间为 $\mathcal{O}(u)$。

??? note "证明"
    **要证**：七种操作的时间均为 $\mathcal{O}(\log\log u)$，空间为 $\mathcal{O}(u)$。

    设 $T(u)$ 为规模 $u$ 上的操作时间。每次操作至多递归一次到规模 $\sqrt u$ 的簇或摘要，簇内定位与摘要判断都是常数时间，故

    $$T(u)=T(\sqrt u)+\mathcal{O}(1).$$

    令 $m=\log_2 u$，则 $\sqrt u=2^{m/2}$，递推变为 $S(m)=S(m/2)+\mathcal{O}(1)$，解得 $S(m)=\mathcal{O}(\log m)$。代回 $m=\log_2 u$，得 $T(u)=\mathcal{O}(\log\log u)$。

    空间上，规模 $u$ 的结构由 $\sqrt u$ 个大小为 $\sqrt u$ 的簇与一个规模 $\sqrt u$ 的摘要组成，故 $M(u)=2M(\sqrt u)+\mathcal{O}(\sqrt u)$，同样解得 $M(u)=\mathcal{O}(u)$。$\square$

vEB 树的每一层都把全域规模开平方，因此递归深度是 $\log\log u$ 而不是 $\log u$。这一“按位分块”的思想后来被推广为 x-fast trie 与 y-fast trie，用哈希表替代显式簇数组以节省空间。

vEB 树适合关键字为稠密整数的场景（如 IP 路由表、区间调度），但不适合稀疏的大整数或任意可比较对象；其空间 $\mathcal{O}(u)$ 也限制了全域大小。

与平衡搜索树的对比：

- 平衡树对任意可比较关键字都是 $\mathcal{O}(\log n)$；
- vEB 树要求整数全域，但达到 $\mathcal{O}(\log\log u)$，在 $u$ 不太大时更快；
- 若 $u$ 远大于实际元素数，vEB 的空间开销可能不可接受。

## 例题

!!! example "例 6.1（斐波那契堆的势能记账）"
    从空斐波那契堆开始插入 $5,2,9$，再执行一次 `EXTRACT-MIN`，用势函数核算摊还代价。

??? note "解答"
    插入后根链表有 $3$ 棵树、无标记结点，$\Phi=3+0=3$。`EXTRACT-MIN` 摘除 $2$，根链表剩 $5,9$ 两棵单结点树，合并它们：$9$ 挂到 $5$ 下，树数变为 $1$，$\Phi'=1$。

    实际代价为常数次摘除、提升与链接，约 $\mathcal{O}(1)$；势变化 $\Phi'-\Phi=-2$，故摊还代价为 $\mathcal{O}(1)-2=\mathcal{O}(1)$。若插入更多关键字，摊还界仍为 $\mathcal{O}(\log n)$。

!!! example "例 6.2（vEB 树的后继）"
    设 $u=16$，集合为 $\{2,3,7,14,15\}$。用两级 vEB 结构求 $3$ 与 $7$ 的后继。

??? note "解答"
    簇大小为 $4$：簇 $0$ 含 $2,3$，簇 $1$ 含 $7$，簇 $3$ 含 $14,15$；摘要记录非空簇 $\{0,1,3\}$。

    $3$ 所在簇为 $0$，簇内无更大元素；查摘要中 $0$ 之后的下一个非空簇为 $1$，返回簇 $1$ 的最小值 $7$。$7$ 所在簇为 $1$，簇内无更大元素；摘要中下一个非空簇为 $3$，返回其最小值 $14$。

## 习题

1. 证明二叉堆中下标 $i$ 的结点高度为 $\lfloor\log_2(n/i)\rfloor$，并据此重新解释建堆的 $\mathcal{O}(n)$ 界。
2. 说明左偏树合并时为什么要交换左右孩子，若不交换会破坏哪条性质。
3. 斐波那契堆中 `DECREASE-KEY` 为什么需要“标记”机制？去掉标记会怎样？
4. 设 $u=256$，写出 vEB 树的簇与摘要规模，并说明一次 `SUCCESSOR` 至多递归几层。

??? note "习题答案"
    **1.** 下标 $i$ 的子树有 $\lfloor n/i\rfloor$ 量级的结点，完全二叉树高度为 $\lfloor\log_2(n/i)\rfloor$；对高度求和即得 $\sum_h (n/2^{h+1})h=\mathcal{O}(n)$。

    **2.** 合并沿右路径递归，返回后右子树可能变高。若不交换，$\operatorname{dist}(\text{left})\ge\operatorname{dist}(\text{right})$ 可能被破坏，右路径不再短，复杂度界失效；交换保证每次返回后右路径仍是最短路径。

    **3.** 标记记录“该结点已失去过一个孩子”。若父结点失去第二个孩子仍不切断，其子树结点数会远小于度数的指数下界，$D(n)=\mathcal{O}(\log n)$ 不再成立。标记使切断沿祖先级联，维持度数界。

    **4.** $\sqrt{256}=16$，故有 $16$ 个大小 $16$ 的簇，摘要规模 $16$。一次操作至多递归到簇或摘要一层，规模从 $256$ 降到 $16$，再到 $4$、$2$，共约 $\log_2\log_2 256=3$ 层。

## 相关页面

- 先修：[栈、队列、链表与根树](elementary-ds.md)、[摊还分析](../algo/amortized.md)
- 后续：[堆排序与优先队列](../algo/heapsort.md)、[最小生成树](../algo/graph/mst.md)、[单源最短路径](../algo/graph/sssp.md)
- 对照：[二叉搜索树与平衡树](bst.md)、[B 树](btree.md)

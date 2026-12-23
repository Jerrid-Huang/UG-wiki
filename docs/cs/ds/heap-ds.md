# 堆与可并堆

堆（heap）是支持“取最小/最大元素”的动态集合，也是优先队列与图算法的基石。**二叉堆**（binary heap）用数组存储，取极值 $\mathcal{O}(1)$、插入与删除 $\mathcal{O}(\log n)$（记 $n$ 为元素数），合并却只能逐个插入；本页由此引入**可并堆**（mergeable heap）——**左偏树**（leftist tree）与**斜堆**（skew heap），再剖析**斐波那契堆**（Fibonacci heap）的惰性结构与摊还界，最后给出面向整数全域 $\{0,\dots,u-1\}$ 的 **van Emde Boas 树**（vEB 树，$\mathcal{O}(\log\log u)$）。优先队列在排序与图算法中的使用见[堆排序与优先队列](../algo/heapsort.md)与[最小生成树](../algo/graph/mst.md)。

!!! tip "前置与后续"
    前置：[栈、队列、链表与根树](elementary-ds.md) 中的树表示，[摊还分析](../algo/amortized.md) 中的势能方法。后续：[堆排序与优先队列](../algo/heapsort.md)、[最小生成树](../algo/graph/mst.md) 与 [单源最短路径](../algo/graph/sssp.md)。

## 1. 二叉堆与优先队列

无序数组的 `EXTRACT-MIN` 需要扫描整个数组，有序数组的 `INSERT` 又需要移动元素；二叉堆在两者之间取得平衡。

!!! abstract "定义 1.1（二叉堆）"
    **二叉堆**（binary heap）用数组 $A[1..n]$ 存储一棵完全二叉树，本页约定下标从 $1$ 开始，父子下标为 $\mathrm{parent}(i)=\lfloor i/2\rfloor$、$\mathrm{left}(i)=2i$、$\mathrm{right}(i)=2i+1$，空堆用 $n=0$ 表示。堆性质要求大根堆中 $A[\mathrm{parent}(i)]\ge A[i]$，小根堆中 $A[\mathrm{parent}(i)]\le A[i]$。它支持 `INSERT`、`MINIMUM`/`MAXIMUM`、`EXTRACT-MIN`/`EXTRACT-MAX`、`DECREASE-KEY`/`INCREASE-KEY` 等优先队列操作；本页约定根深度为 $0$、单结点树高为 $0$、空树高为 $-1$。

对 $n\ge1$，树从左到右填满，堆高为 $\lfloor\log_2 n\rfloor$。`MAX-HEAPIFY(A, i, n)` 假设左右子树已是堆：比较 $A[i]$ 与两个孩子，若 $A[i]$ 不是三者最大就与较大孩子交换并继续下沉。

```text
MAX-HEAPIFY(A, i, n):
    while 2i <= n:
        l = 2i; r = 2i + 1; largest = i
        if A[l] > A[largest]: largest = l
        if r <= n and A[r] > A[largest]: largest = r
        if largest == i: return
        swap(A[i], A[largest])
        i = largest
```

循环在 $i$ 到达叶结点或 $A[i]$ 已满足堆性质时停止，单次调用沿一条根叶路径，耗时 $\mathcal{O}(\log n)$。`BUILD-MAX-HEAP` 从 $\lfloor n/2\rfloor$ 递减到 $1$ 依次调用 `MAX-HEAPIFY`，因为下标大于 $\lfloor n/2\rfloor$ 的结点都是叶，调用时左右子树已是堆。

优先队列的操作都可由二叉堆实现：`MINIMUM` 读根为 $\mathcal{O}(1)$，`INSERT`、`EXTRACT-MIN`、`DECREASE-KEY` 沿一条根叶路径调整，均为 $\mathcal{O}(\log n)$；大根堆的 `MAXIMUM`、`EXTRACT-MAX`、`INCREASE-KEY` 完全对称。堆只维护偏序而非全序，因此比平衡搜索树轻量，堆排序正是反复取堆顶并缩小堆（见[堆排序与优先队列](../algo/heapsort.md)）。

数组表示无需孩子指针、父子下标可即时计算、末尾位置天然支持插入与删除；代价是合并两个堆只能把一棵的元素逐个插入另一棵，合并后共 $n$ 个元素时最坏 $\mathcal{O}(n\log n)$。

!!! abstract "定理 1.1（线性时间建堆）"
    对含 $n$ 个元素的数组调用 `BUILD-MAX-HEAP`，最坏时间为 $\mathcal{O}(n)$。

??? note "证明"
    **要证**：对含 $n$ 个元素的数组调用 `BUILD-MAX-HEAP`，最坏时间为 $\mathcal{O}(n)$，而非 $n$ 次 $\mathcal{O}(\log n)$ 插入的 $\mathcal{O}(n\log n)$。

    **已知**：$n$ 个结点的完全二叉树高为 $\lfloor\log_2 n\rfloor$，高度为 $h$ 的结点至多 $\lceil n/2^{h+1}\rceil$ 个；对高度为 $h$ 的结点调用 `MAX-HEAPIFY` 的代价为 $\mathcal{O}(h)$。

    **第一步（按高度计数）**：对 $h\le\lfloor\log_2 n\rfloor$ 有 $2^h\le n$，于是 $\lceil n/2^{h+1}\rceil\le n/2^h$。

    **第二步（求和）**：总代价至多

    $$\sum_{h=0}^{\lfloor\log_2 n\rfloor}\frac{n}{2^h}\cdot\mathcal{O}(h)=\mathcal{O}\left(n\sum_{h\ge0}\frac{h}{2^h}\right)=\mathcal{O}(n),$$

    其中 $\sum_{h\ge0}h/2^h=2$。

    **结论**：建堆是线性时间，优于逐个插入的 $\mathcal{O}(n\log n)$。$\square$

## 2. 可并堆：左偏树与斜堆

**可并堆**（mergeable heap）是在堆操作之外支持 `UNION` 的抽象结构；左偏树与斜堆是它的两种实现。

!!! abstract "定义 2.1（左偏树）"
    **左偏树**（leftist tree）是满足小根堆性质的有序二叉树；每个结点存关键字 `key`，并维护**零路径长**（null path length）$dist(x)$：空指针的 $dist=-1$，非空结点的 $dist(x)=dist(x.right)+1$，并要求左偏性质 $dist(x.left)\ge dist(x.right)$。空树用 `NIL` 表示。左偏树支持 `MAKE-HEAP`、`INSERT`、`MINIMUM`、`EXTRACT-MIN` 与 `UNION`，其中 `INSERT`、`EXTRACT-MIN` 与 `UNION` 都归约到合并 `MERGE`。

`MERGE` 沿两棵树的右路径递归：比较两个根的关键字，取较小者为新根；递归合并新根的右子树与另一棵树；返回后若左孩子的 $dist$ 小于右孩子则交换，并更新新根的 $dist$。任一参数为 `NIL` 时直接返回另一棵。右路径（从根沿右孩子到空指针）正是递归经过的路径。

```text
MERGE(x, y):
    if x == NIL: return y
    if y == NIL: return x
    if x.key > y.key: swap(x, y)
    x.right = MERGE(x.right, y)
    if dist(x.left) < dist(x.right): swap(x.left, x.right)
    dist(x) = dist(x.right) + 1
    return x
```

边界：任一参数为 `NIL` 时直接返回另一棵，空指针的 $dist=-1$；返回时先递归合并右子树、再按 $dist$ 决定是否交换，因此左偏性质与小根堆性质都保持。递归深度不超过两棵树的右路径长度之和。

!!! abstract "定理 2.1（左偏树的右路径长度）"
    含 $n$ 个结点的左偏树，其右路径长度不超过 $\lfloor\log_2(n+1)\rfloor$；合并两棵共 $n$ 个结点的左偏树需 $\mathcal{O}(\log n)$ 时间。

??? note "证明"
    **要证**：含 $n$ 个结点的左偏树，其右路径长度不超过 $\lfloor\log_2(n+1)\rfloor$；合并两棵共 $n$ 个结点的左偏树需 $\mathcal{O}(\log n)$ 时间。

    **第一步（子树规模下界）**：先证任一结点 $x$ 的子树至少有 $2^{dist(x)+1}-1$ 个结点。对 $dist(x)$ 归纳：$dist(x)=-1$ 时为空树，规模 $0=2^0-1$；若 $dist(x)>-1$，则 $dist(x.right)=dist(x)-1$，由归纳假设右子树至少 $2^{dist(x)}-1$ 个结点；左偏性质给出 $dist(x.left)\ge dist(x)-1$，左子树也至少 $2^{dist(x)}-1$ 个结点；加上 $x$ 本身，子树至少有 $2^{dist(x)+1}-1$ 个结点。

    **第二步（右路径上界）**：右路径每下降一层 $dist$ 减一，故右路径的结点数为 $dist(root)+1$。若全树有 $n$ 个结点，由第一步 $n\ge2^{dist(root)+1}-1$，即 $dist(root)+1\le\log_2(n+1)$。

    **第三步（合并代价）**：合并沿两棵树的右路径递归，每层只做常数次比较与指针交换；两棵树的结点数分别为 $n_1,n_2$（$n=n_1+n_2$），右路径长度分别为 $\mathcal{O}(\log n_1)$ 与 $\mathcal{O}(\log n_2)$，总时间 $\mathcal{O}(\log(n_1+n_2))=\mathcal{O}(\log n)$。$\square$

因此 `MERGE`、`INSERT`、`EXTRACT-MIN` 与 `UNION` 均为 $\mathcal{O}(\log n)$，`MINIMUM` 为 $\mathcal{O}(1)$；实现上 `INSERT` 把单结点堆与目标堆合并，`EXTRACT-MIN` 合并根的左右子树。

**斜堆**（skew heap）去掉 $dist$ 与左偏条件，合并后无条件交换左右孩子。单次合并可能沿很长的路径，但把“右子树大小超过一半”的结点称为重结点、以其数目为势能，可摊还地证明每次合并为 $\mathcal{O}(\log n)$（势能方法见[摊还分析](../algo/amortized.md)）。斜堆省去 $dist$ 字段、实现更短，代价是没有最坏界。两者都不直接支持高效的 `DECREASE-KEY`。

!!! example "例 2.1（合并两棵左偏树）"
    左偏树 $L_1$：根 $3$，左孩子 $5$，右孩子 $7$；左偏树 $L_2$：根 $4$，左孩子 $6$。合并后根与形状如何？

??? note "解答"
    $3<4$，以 $3$ 为根，递归合并 $L_1$ 的右子树 $7$ 与 $L_2$。$4<7$，以 $4$ 为根，$4$ 的右孩子变为 $7$、左孩子仍为 $6$（两侧 $dist$ 均为 $0$，不必交换），$dist(4)=1$。

    回到 $3$：左孩子 $5$ 的 $dist=0$，右孩子 $4$ 的 $dist=1$，左偏性质被破坏，交换两个孩子。最终根为 $3$，左孩子 $4$（带 $6,7$），右孩子 $5$，$dist(3)=1$。

## 3. 斐波那契堆的结构与操作

斐波那契堆把合并推迟到必要时再做，以换取 `INSERT`、`UNION` 与 `DECREASE-KEY` 的 $\mathcal{O}(1)$ 摊还代价。

!!! abstract "定义 3.1（斐波那契堆）"
    **斐波那契堆**（Fibonacci heap）是一组满足小根堆性质的有序树。所有树根用双向循环链表串成**根链表**，$H.min$ 指向最小关键字结点；每个结点含 `key`、`degree`（孩子数）、`mark`（是否已失去一个孩子）与 `p`、`child`、`left`、`right` 指针。它支持 `INSERT`、`MINIMUM`、`UNION`、`EXTRACT-MIN`、`DECREASE-KEY` 与 `DELETE`。

斐波那契堆采用**惰性合并**：`INSERT` 只把新结点挂到根链表，`UNION` 只拼接两个根链表，`MINIMUM` 直接读 $H.min$，三者均为 $\mathcal{O}(1)$；真正的整理推迟到 `EXTRACT-MIN`。

`EXTRACT-MIN` 先摘除最小结点，把它的所有孩子提升到根链表，再做**合并**（consolidate）：用按度数索引的数组把度数相同的树两两链接，关键字较大者成为较小者的孩子，直到每个度数至多一棵树。`DECREASE-KEY` 减小关键字；若破坏堆性质，就把该结点**切断**（cut）到根链表并清除其标记；若其父结点原先已被标记，则继续向上级联切断（cascading cut）。因此每个非根结点至多失去一个孩子。

!!! abstract "定理 3.1（度数界）"
    斐波那契堆中，若结点 $x$ 的度数为 $d$，则以 $x$ 为根的子树至少含 $F_{d+2}$ 个结点，其中 $F_0=0$、$F_1=1$、$F_i=F_{i-1}+F_{i-2}$，$\varphi=(1+\sqrt5)/2$；因此含 $n$ 个结点时最大度数 $D(n)\le\log_\varphi n$。

??? note "证明"
    **要证**：度数为 $d$ 的结点 $x$ 的子树至少含 $F_{d+2}$ 个结点；含 $n$ 个结点的堆中最大度数 $D(n)\le\log_\varphi n$。

    **已知**：链接只在两个度数相等的根之间进行；每个非根结点至多失去一个孩子（否则会被切断并成为根）；由 $F_{i}=F_{i-1}+F_{i-2}$ 与 $\varphi^2=\varphi+1$ 归纳可得 $F_{d+2}\ge\varphi^d$。

    **基例**：$d=0$ 时 $x$ 为叶，子树含 $1=F_2$ 个结点。

    **第一步（给孩子排序）**：把 $x$ 的孩子按成为 $x$ 孩子的先后记为 $y_1,\dots,y_d$。$y_i$ 链接到 $x$ 时 $x$ 恰有 $i-1$ 个孩子，而链接要求度数相等，故 $y_i$ 当时的度数为 $i-1$。

    **第二步（每个孩子当前度数）**：$y_i$ 成为 $x$ 的孩子后至多失去一个孩子，故其当前度数 $d_i\ge i-2$，且 $d_i\le i-1<d$。对 $d$ 归纳，以 $y_i$ 为根的子树至少含 $F_{d_i+2}\ge F_i$ 个结点。

    **第三步（子树规模）**：加上 $x$ 本身，用恒等式 $\sum_{i=1}^{d}F_i=F_{d+2}-1$，得 $x$ 的子树至少有 $1+\sum_{i=1}^{d}F_i=F_{d+2}$ 个结点。

    **第四步（最大度数）**：由 $F_{d+2}\ge\varphi^d$ 得 $n\ge\varphi^d$，取对数即 $d\le\log_\varphi n$；对最大度数的根应用即得 $D(n)\le\log_\varphi n$。$\square$

## 4. 斐波那契堆的摊还分析

令势函数 $\Phi(H)=t(H)+2m(H)$，其中 $t(H)$ 是根链表中的树数，$m(H)$ 是已标记结点数。空堆 $\Phi=0$，且 $\Phi$ 始终非负。按[摊还分析](../algo/amortized.md)中的势能方法，摊还代价等于实际代价加上势的变化。

!!! abstract "定理 4.1（斐波那契堆的操作界）"
    设 $\Phi(H)=t(H)+2m(H)$。斐波那契堆上 `INSERT`、`MINIMUM`、`UNION`、`DECREASE-KEY` 的摊还时间为 $\mathcal{O}(1)$，`EXTRACT-MIN` 与 `DELETE` 为 $\mathcal{O}(\log n)$；单次 `EXTRACT-MIN` 的最坏时间为 $\mathcal{O}(n)$。

??? note "证明"
    **要证**：在上述势函数下，`INSERT`、`MINIMUM`、`UNION`、`DECREASE-KEY` 摊还 $\mathcal{O}(1)$，`EXTRACT-MIN`、`DELETE` 摊还 $\mathcal{O}(\log n)$，单次 `EXTRACT-MIN` 最坏 $\mathcal{O}(n)$。

    **已知**：摊还代价等于实际代价加势变化；`EXTRACT-MIN` 前有 $t$ 棵树、最大度数 $D=D(n)$，摘除最小结点与提升孩子耗时 $\mathcal{O}(t+D)$，合并后树数至多 $D+1$。由定理 3.1，$D\le\log_\varphi n=\mathcal{O}(\log n)$。

    **第一步（`INSERT`、`MINIMUM`、`UNION`）**：`INSERT` 只把新结点挂到根链表，实际代价 $\mathcal{O}(1)$、$t$ 增 $1$、$m$ 不变，势增 $1$，摊还代价仍为 $\mathcal{O}(1)$。`MINIMUM` 不改动结构，势变化为 $0$；`UNION` 的势是两个堆的势之和，势变化为 $0$，两者摊还均为 $\mathcal{O}(1)$。

    **第二步（`EXTRACT-MIN`）**：设操作前有 $t$ 棵树、$m$ 个已标记结点，势为 $t+2m$。实际代价为 $\mathcal{O}(t+D)$。操作后树数至多 $D+1$，且只清除标记、不产生新标记（操作后标记数 $m'\le m$），故势至多变为 $D+1+2m$，势下降至少 $t-(D+1)$。其中与 $t$ 成正比的扫描代价由势下降支付，余下为 $\mathcal{O}(D)=\mathcal{O}(\log n)$。

    **第三步（`DECREASE-KEY`）**：实际代价为 $\mathcal{O}(1)$ 加上每次切断的 $\mathcal{O}(1)$。第一次切断使 $t$ 增 $1$；之后被级联切断的每个祖先原来都带标记，切断使其标记消失，势变化为 $+1-2=-1$，恰好付掉该次切断；最后至多再给一个父结点打上标记，势增 $2$。因此总势变化为 $\mathcal{O}(1)$，摊还代价为 $\mathcal{O}(1)$。

    **第四步（`DELETE` 与最坏情形）**：`DELETE` 先 `DECREASE-KEY` 到 $-\infty$ 再 `EXTRACT-MIN`，摊还 $\mathcal{O}(1)+\mathcal{O}(\log n)=\mathcal{O}(\log n)$。单次 `EXTRACT-MIN` 的 $t\le n$、$D\le n$，最坏代价 $\mathcal{O}(n)$。$\square$

## 5. van Emde Boas 树

当关键字取自整数全域 $U=\{0,1,\dots,u-1\}$ 时，位向量能标记存在性，但查找前驱/后继最坏要扫描 $\Theta(u)$ 位。**van Emde Boas 树**（vEB tree）通过分块递归把这一代价降到 $\mathcal{O}(\log\log u)$。

!!! abstract "定义 5.1（van Emde Boas 树）"
    设 $u=2^{2^k}$（$k\ge0$）。$u=2$ 为基例；对 $u>2$，**van Emde Boas 树**（vEB tree）把全域分成 $\sqrt u$ 个**簇**（cluster），每个簇大小 $\sqrt u$；元素 $a$ 属于簇 $\lfloor a/\sqrt u\rfloor$；另设规模 $\sqrt u$ 的**摘要**（summary）记录哪些簇非空。每个结点保存当前集合的最小值 `min` 与最大值 `max`，簇内再递归构造同型结构。空集的 `min` 置为 $+\infty$、`max` 置为 $-\infty$。它支持 `MEMBER`、`MINIMUM`、`MAXIMUM`、`SUCCESSOR`、`PREDECESSOR`、`INSERT`、`DELETE`。

查找严格后继 `SUCCESSOR(a)` 的逻辑是：若 $a$ 小于 `min` 则直接返回 `min`；否则看 $a$ 所在簇内是否有更大的元素，有则递归该簇；否则递归摘要找下一个非空簇，再返回该簇的 `min`。插入、删除、前驱完全对称。

!!! abstract "定理 5.1（vEB 树的操作时间与空间）"
    在 $u=2^{2^k}$ 的 vEB 树上，`MEMBER`、`MINIMUM`、`MAXIMUM`、`SUCCESSOR`、`PREDECESSOR`、`INSERT`、`DELETE` 的时间均为 $\mathcal{O}(\log\log u)$，空间为 $\mathcal{O}(u)$。

??? note "证明"
    **要证**：上述七种操作的时间均为 $\mathcal{O}(\log\log u)$，空间为 $\mathcal{O}(u)$。

    **已知**：规模 $u$ 的结点由 $\sqrt u$ 个规模 $\sqrt u$ 的簇与一个规模 $\sqrt u$ 的摘要组成；一次操作至多递归到一个非平凡的子结构，簇内定位与摘要判断为常数时间。

    **第一步（时间递推）**：设 $T(u)$ 为最坏操作时间，则

    $$T(u)=T(\sqrt u)+\mathcal{O}(1).$$

    令 $u=2^\ell$、$R(\ell)=T(2^\ell)$，则 $R(\ell)=R(\ell/2)+\mathcal{O}(1)$，解得 $R(\ell)=\mathcal{O}(\log\ell)$。代回 $\ell=\log_2 u$，得 $T(u)=\mathcal{O}(\log\log u)$。

    **第二步（空间递推）**：设 $M(u)$ 为空间。规模 $u$ 的结点含 $\sqrt u$ 个规模 $\sqrt u$ 的簇与一个规模 $\sqrt u$ 的摘要，故

    $$M(u)=(\sqrt u+1)M(\sqrt u)+\mathcal{O}(\sqrt u).$$

    令 $u=2^\ell$、$S(\ell)=M(2^\ell)$，得 $S(\ell)=\left(2^{\ell/2}+1\right)S(\ell/2)+\mathcal{O}(2^{\ell/2})$。这是乘积递推，逐层展开时因子 $1+1/\sqrt u$ 的乘积收敛，故 $M(u)=\mathcal{O}(u)$。$\square$

vEB 树的每一层都把全域开平方，因此递归深度是 $\log\log u$ 而不是 $\log u$；这一“按位分块”的思想也用于 X-fast trie 与 Y-fast trie（见[整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md)）。vEB 树适合关键字为稠密整数的场景，但空间 $\mathcal{O}(u)$ 限制了全域大小，稀疏大整数仍宜用[二叉搜索树与平衡树](bst.md) 等结构。

## 例题

!!! example "例 6.1（斐波那契堆的势能记账）"
    从空斐波那契堆开始插入 $5,2,9$，再执行一次 `EXTRACT-MIN`，用势函数核算这次操作的摊还代价。

??? note "解答"
    插入后根链表有 $3$ 棵单结点树、无标记结点，故 $\Phi=3+0=3$。`EXTRACT-MIN` 摘除 $2$，根链表剩 $5,9$ 两棵树，合并时 $9$ 挂到 $5$ 下，树数变为 $1$，$\Phi'=1+0=1$。

    实际代价为常数次摘除、提升与链接，记作 $\mathcal{O}(1)$；势变化 $\Phi'-\Phi=-2$，故摊还代价为 $\mathcal{O}(1)-2=\mathcal{O}(1)$。本例 $n=3$，与定理 4.1 的 $\mathcal{O}(\log n)$ 摊还界相容。

!!! example "例 6.2（vEB 树的后继）"
    设 $u=16$，集合为 $\{2,3,7,14,15\}$。用两级 vEB 结构求 $3$ 与 $7$ 的严格后继。

??? note "解答"
    簇大小为 $\sqrt{16}=4$：簇 $0$ 含 $2,3$，簇 $1$ 含 $7$，簇 $3$ 含 $14,15$，簇 $2$ 为空；摘要记录非空簇 $\{0,1,3\}$。

    $3$ 所在簇为 $0$，簇内无更大元素；摘要中 $0$ 之后的下一个非空簇为 $1$，返回簇 $1$ 的最小值 $7$。$7$ 所在簇为 $1$，簇内无更大元素；摘要中下一个非空簇为 $3$，返回其最小值 $14$。

## 习题

1. 左偏树合并时为什么要交换左右孩子？若不交换会破坏哪条性质？并写出合并中一棵树为空的边界处理。
2. 斐波那契堆的 `DECREASE-KEY` 为什么需要“标记”机制？去掉标记会怎样？
3. 设 $u=256$，写出 vEB 树的簇与摘要规模，并说明一次 `SUCCESSOR` 至多递归几层。

??? note "习题答案"
    **1.** 合并沿右路径递归，返回后右子树可能变高。若不交换，$dist(x.left)\ge dist(x.right)$ 可能被破坏，右路径不再是最短路径，定理 2.1 的 $\mathcal{O}(\log n)$ 界失效；交换保证每次返回后右子树是较短的一边。边界处理：任一参数为 `NIL` 时直接返回另一棵树，空指针的 $dist=-1$。

    **2.** 标记记录“该结点已失去过一个孩子”。若父结点失去第二个孩子仍不切断，以它为根的子树大小不再满足 $F_{d+2}$ 的下界，定理 3.1 的度数界失效；标记使切断沿祖先级联，保证每个非根结点至多失去一个孩子。

    **3.** $\sqrt{256}=16$，故有 $16$ 个大小 $16$ 的簇，摘要规模 $16$。每次操作至多递归到簇或摘要一层，规模从 $256$ 降到 $16$，再到 $4$、$2$，共约 $\log_2\log_2 256=3$ 层。

## 相关页面

- 先修：[栈、队列、链表与根树](elementary-ds.md)、[摊还分析](../algo/amortized.md)
- 后续：[堆排序与优先队列](../algo/heapsort.md)、[最小生成树](../algo/graph/mst.md)、[单源最短路径](../algo/graph/sssp.md)
- 对照：[二叉搜索树与平衡树](bst.md)、[B 树](btree.md)
- 深入：[整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md)

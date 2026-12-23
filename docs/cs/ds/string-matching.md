# 串与模式匹配

串是元素限定为字符的线性表；文本编辑、词法扫描与序列比对都要在主串中定位模式。暴力匹配（Brute-Force，BF）在失配时回退主串指针，最坏时间为 $\mathcal{O}(nm)$；KMP（Knuth–Morris–Pratt）用模式自身的真前后缀构造 next 函数，使主串指针只前进不回退，把匹配时间降到 $\mathcal{O}(n+m)$。本页给出串的存储与基本操作、BF 与 KMP 的流程、next 与 nextval 的定义与正确性证明；更一般的字符串索引结构见[字符串匹配](../algo/topics/string.md)，自动机视角见[词法分析与有穷自动机](../compiler/lexer.md)。

!!! tip "前置与后续"
    前置：[数组与广义表](array-generalized-list.md)、[栈、队列、链表与根树](elementary-ds.md)、[渐进记号与算法分析](../algo/asymptotics.md)。后续：[字符串匹配](../algo/topics/string.md)（Z 函数、Aho–Corasick 自动机、后缀结构）；工具延伸见[词法分析与有穷自动机](../compiler/lexer.md)。

## 1. 问题模型与串的存储表示

串上的操作大多面向整体（求子串、比较、连接、定位、替换），所以通常用连续字符数组或分块链表存储。

!!! abstract "定义 1.1（串、子串与模式）"
    设字符集为 $\Sigma$。**串**（string）是 $\Sigma$ 上字符的有限序列，记作 $S=s_1s_2\cdots s_n$，$n$ 为串长；长度为 $0$ 的串称为**空串**（empty string）。串中任意个（含 $0$ 个）连续字符组成的子序列称为**子串**，包含它的串称为**主串**；模式匹配中待查找的子串 $T$ 称为**模式**（pattern）。本页下标从 $1$ 起，$S[i..j]$ 表示第 $i$ 到第 $j$ 个字符组成的子串，$|S|$ 为串长。空串长度为 $0$，空格串由一个或多个空格组成、长度大于 $0$。

!!! abstract "定义 1.2（串的基本操作）"
    串的基本操作包括 `StrAssign`、`StrCopy`、`StrLength`、`Concat`、`SubString`、`Index`、`StrInsert`、`StrDelete`、`Replace` 与 `StrCompare`，依次为赋值、复制、求长、连接、求子串、定位、插入、删除、替换与字典序比较。`Index(S,T,pos)` 返回 $T$ 在 $S$ 中从 `pos` 起第一次出现的位置，不存在时返回 $0$；`StrCompare` 逐字符比较，前缀较短者更小。`Index` 在 $T$ 为空或 `pos` 越界时返回 $0$；本页匹配代码假设 $T$ 非空、`pos` 合法。

三种存储结构的布局与代价如下；本页代码采用定长顺序存储 `SString`（`ch[1..length]` 存字符，`length` 存串长）。

| 存储结构 | 布局 | 取舍 |
| :--- | :--- | :--- |
| 定长顺序存储 | 字符数组 `ch[1..MaxLen]`（`MaxLen` 为最大容量），`ch[0]` 存长度或串尾放 `\0` | 随机访问 $\mathcal{O}(1)$；容量固定，超长须截断或报错 |
| 堆分配存储 | 指针 `ch` 与长度 `length`，按需分配 | 长度可变、随机访问 $\mathcal{O}(1)$；需显式释放 |
| 块链存储 | 每块若干字符加 `next`，尾块用 `#` 补齐 | 插删方便、无长度上限；按位置访问需逐块查找 |

`SubString`、`Concat` 需分配并复制字符，时间为结果串长度；`StrCompare` 的比较次数不超过 $\min(|S|,|T|)$。

## 2. 朴素匹配：BF 算法

BF 从 `pos` 开始逐一尝试每个起点：指针 `i`、`j` 分别扫描主串与模式，相等则同时后移；不等则令 `i` 回到本趟起点的下一位置（`i-j+2`）、`j` 回到 $1$。

```c
int Index_BF(SString S, SString T, int pos) {
    int i = pos, j = 1;
    while (i <= S.length && j <= T.length) {
        if (S.ch[i] == T.ch[j]) { ++i; ++j; }
        else { i = i - j + 2; j = 1; }
    }
    if (j > T.length) return i - T.length;
    return 0;
}
```

失配时本趟起点是 $i-j+1$，加一即 $i-j+2$，主串指针最多回退 $j-1$ 位。循环结束时 `j > T.length` 表示匹配成功，返回起点 `i-T.length`；否则 `i` 已越过主串末尾，返回 $0$。

!!! abstract "定理 2.1（BF 的正确性与最坏时间）"
    设主串 $S[1..n]$、模式 $T[1..m]$ 且 $m\le n$。`Index_BF(S,T,pos)` 返回 $T$ 在 $S$ 中从 `pos` 起第一次出现的位置，不存在时返回 $0$；比较次数不超过 $nm$，最坏时间为 $\mathcal{O}(nm)$。

??? note "证明"
    **要证**：`Index_BF` 返回正确位置；比较次数不超过 $nm$，且存在需要 $\Theta(nm)$ 次比较的实例。
    
    **已知**：每一趟固定一个起点，从左到右逐字符比较；成功时 $j>m$，失败时起点加一。
    
    **第一步（终止与正确性）**：每轮迭代或使 `j` 加一，或使起点 $i-j+1$ 加一并将 `j` 重置为 $1$，两者都有界，故循环终止。算法按起点 $s$ 递增逐趟比较 $S[s..s+m-1]$ 与 $T[1..m]$，首次全部相等的 $s$ 即所求，全部失败则返回 $0$。
    
    **第二步（上界）**：起点至多 $n$ 个，每个至多比较 $m$ 次，故比较次数不超过 $nm$，时间为 $\mathcal{O}(nm)$。
    
    **第三步（紧性）**：取 `pos=1`、$S=a^{n-1}b$、$T=a^{m-1}b$ 且 $m\le n/2$。前 $n-m$ 个起点都在末字符失配，各比较 $m$ 次；最后一个起点匹配成功，再比较 $m$ 次，故总次数为 $(n-m+1)m=\Theta(nm)$。
    
    **结论**：BF 正确，最坏时间为 $\mathcal{O}(nm)$，在 $m\le n/2$ 时达到 $\Theta(nm)$。$\square$

## 3. next 函数与 nextval

!!! abstract "定义 3.1（next 函数）"
    设模式 $T=t_1t_2\cdots t_m$，下标从 $1$ 起。**next 函数**定义为
    
    $$\mathrm{next}[1]=0,\qquad \mathrm{next}[j]=\max\{k\mid 1<k<j,\ t_1\cdots t_{k-1}=t_{j-k+1}\cdots t_{j-1}\}\quad(2\le j\le m),$$
    
    当集合为空时取 $\mathrm{next}[j]=1$。令 $B(j)$ 为 $T[1..j]$ 的最长**真前后缀**（border，即最长的真前缀兼后缀）长度，约定 $B(0)=0$，则 $\mathrm{next}[j]=B(j-1)+1$（$j\ge2$）。

`next[j]` 的含义是：模式第 $j$ 个字符失配时，下一步应与主串当前字符比较的模式位置；`next[j]=0` 表示连首字符也不匹配，需把主串指针后移一位。它与[字符串匹配](../algo/topics/string.md)中的前缀函数 $\pi$（这里 $\pi[j]=B(j)$）只差编号：$\mathrm{next}[j]=\pi[j-1]+1$（$j\ge2$）。next 只由模式决定，预处理一次即可。

### 3.1 next 的递推计算

按定义逐项求 next 要试探多个候选真前后缀；`GetNext` 利用真前后缀的嵌套关系递推。已知 `next[1..i]` 后，令 `j` 指向当前候选的比较位置，相等则同时前移并写出 `next[i+1]`，不等则沿 `next[j]` 退到更短候选。

```c
void GetNext(SString T, int next[]) {
    int i = 1, j = 0;
    next[1] = 0;
    while (i < T.length) {
        if (j == 0 || T.ch[i] == T.ch[j]) { ++i; ++j; next[i] = j; }
        else j = next[j];
    }
}
```

`j==0` 时不存在 `T.ch[0]`，代码用短路求值跳过比较，得到 `next[i+1]=1`。循环依次写出 `next[2..m]`。下标从 $1$ 起；若改用 $0$ 起下标，习惯写作 `next[0]=-1`。

!!! abstract "定理 3.1（GetNext 的正确性与线性时间）"
    对任意模式 $T[1..m]$，`GetNext` 写出的 `next[1..m]` 与定义 3.1 一致，总时间为 $\mathcal{O}(m)$，空间为 $\Theta(m)$。

??? note "证明"
    **要证**：`GetNext` 写出的每个 `next[i]` 等于定义 3.1 的值，且总迭代次数为 $\mathcal{O}(m)$。
    
    **已知**：循环不变式为 `next[1..i]` 已正确求出，$T[1..j-1]=T[i-j+1..i-1]$（$j=0$ 时两端为空），且比 $j-1$ 长的候选都已排除；初值满足，`next[1]=0`。$j>0$ 时记 $b=j-1$，它是 $T[1..i-1]$ 的真前后缀长度。
    
    **第一步（候选链）**：由 $T[1..b]$ 同时是 $T[1..i-1]$ 的前缀与后缀，短于 $b$ 的真前后缀与 $T[1..b]$ 的真前后缀一一对应，故比 $b$ 短的最长候选为 $B(b)$，对应比较位置 $\mathrm{next}[j]$；`j=next[j]` 按长度递减枚举候选，不漏掉可被 $t_i$ 延伸的真前后缀。
    
    **第二步（正确性与终止）**：若 $j>0$ 且 $t_i=t_j$，则 $T[1..j]=T[i-j+1..i]$ 是 $T[1..i]$ 长度 $j$ 的真前后缀；若存在更长真前后缀 $r>j$，则 $r-1$ 是 $T[1..i-1]$ 的真前后缀，候选链在到达 $j$ 前已排除它并得 $t_i\ne t_r$，但 $r$ 为真前后缀又要求 $t_r=t_i$，矛盾。故 $B(i)=j$、`next[i+1]=j+1`。若 `j=0`，所有候选都不能延伸，$B(i)=0$、`next[i+1]=1`。每次迭代使 `i` 加一或使 `j` 严格减小，循环终止。
    
    **第三步（时间）**：`i` 至多增加 $m-1$ 次；`j` 每次增加都伴随 `i` 增加，故增加至多 $m-1$ 次，而 `j` 只在失配时严格减小，减小次数不超过增加次数，总迭代为 $\mathcal{O}(m)$。
    
    **结论**：`GetNext` 正确算出 `next[1..m]`，时间为 $\mathcal{O}(m)$，空间为 $\Theta(m)$。$\square$

### 3.2 nextval 的修正

!!! abstract "定义 3.2（nextval 修正）"
    在 next 的基础上定义 `nextval`：`nextval[1]=0`；对 $j>1$，若 $t_j=t_{\mathrm{next}[j]}$，则 `nextval[j]=nextval[next[j]]`，否则 `nextval[j]=next[j]`。

若 $t_j=t_{\mathrm{next}[j]}$，失配后让 `j` 退到 `next[j]` 仍会比较同一字符，`nextval` 跳过这次比较；因此换用 `nextval` 不改变正确性，只减少比较次数。

## 4. KMP 匹配算法

KMP 让主串指针 `i` 只前进不回退，失配时按 next 跳转 `j`；若 `j` 退到 $0$，则同时推进 `i` 与 `j`，从下一主串字符重新开始。代码中的 `next` 为定义 3.1 的数组。

```c
int Index_KMP(SString S, SString T, int pos, int next[]) {
    int i = pos, j = 1;
    while (i <= S.length && j <= T.length) {
        if (j == 0 || S.ch[i] == T.ch[j]) { ++i; ++j; }
        else j = next[j];
    }
    if (j > T.length) return i - T.length;
    return 0;
}
```

`j==0` 时不存在 `T[0]`，不能比较 `S.ch[i]` 与 `T.ch[j]`；代码用短路求值统一执行 `++i; ++j;`，相当于把主串推进一位、`j` 置为 $1$。漏掉该分支会越界访问 `T[0]`。

## 5. KMP 的正确性与线性时间

!!! abstract "定理 5.1（KMP 的正确性与运行时间）"
    设主串 $S[1..n]$、模式 $T[1..m]$，先用 `GetNext` 算出定义 3.1 的 next 数组，再由 `Index_KMP` 从 `pos` 开始匹配。若以 $j>m$ 结束，返回的 $i-m$ 是从 `pos` 起 $T$ 第一次出现的位置；返回 $0$ 表示不存在匹配。主循环时间为 $\mathcal{O}(n)$，总时间为 $\mathcal{O}(n+m)$，额外空间为 $\mathcal{O}(m)$。

??? note "证明"
    **要证**：返回位置正确且不遗漏匹配起点；主循环时间为 $\mathcal{O}(n)$，总时间为 $\mathcal{O}(n+m)$。
    
    **已知**：循环开始前 `i=pos, j=1`，不变式为 $T[1..j-1]=S[i-j+1..i-1]$；失配时 `j=next[j]`，`j=0` 时执行 `++i, ++j`。
    
    **第一步（不变式与终止）**：初态 $j=1$，两边为空。字符相等时 `i`、`j` 同增，等式两边同增一个字符，不变式仍成立。失配时令 $j'=\mathrm{next}[j]$：$j'>0$ 时 $j'-1$ 是 $T[1..j-1]$ 的真前后缀长度，取 $T[1..j-1]=S[i-j+1..i-1]$ 的后缀得 $T[1..j'-1]=S[i-j'+1..i-1]$；$j'=0$ 时下一轮 `++i, ++j` 使 $j=1$，两边为空。每轮迭代或使 `i` 加一（不超过 $n+1$）或使 `j` 严格减小，故循环终止。
    
    **第二步（正确与不遗漏）**：若以 $j>m$ 结束，刚比较完 $S[i-m..i-1]=T[1..m]$，故 $i-m$ 是匹配起点；起点 $s=i-j+1$ 在字符匹配时不变、失配时严格增大，故先报告最靠前的匹配。设在 $(i,j)$ 处失配、当前起点为 $s$，跳转到 $j'=\mathrm{next}[j]$ 后起点为 $s'=s+j-j'$。若 $s+t$（$1\le t<j-j'$）是匹配起点，则由已匹配段 $S[s..s+j-2]=T[1..j-1]$ 得 $T[1..j-1-t]=T[t+1..j-1]$，即 $T[1..j-1]$ 有长 $j-1-t>\mathrm{next}[j]-1=B(j-1)$ 的真前后缀，矛盾。故跳过的起点都不是匹配起点，当前起点又已被失配排除；循环因 `i>n` 结束时无匹配。
    
    **第三步（时间）**：`i` 每次只加 $1$，至多增加 $n-\mathrm{pos}+1$ 次；`j` 每次增加都伴随 `i` 增加，故增加至多 $n$ 次，而回退严格减小 `j`，总回退不超过总增加。加上定理 3.1 的 $\mathcal{O}(m)$ 预处理，总时间为 $\mathcal{O}(n+m)$。
    
    **结论**：KMP 返回正确位置，总时间为 $\mathcal{O}(n+m)$，额外空间为 $\mathcal{O}(m)$（仅 next 数组）。$\square$

两种算法的代价与适用场合对比如下：

| 项目 | BF | KMP |
| :--- | :--- | :--- |
| 预处理 | 无 | $\mathcal{O}(m)$ 求 next |
| 主串指针 `i` | 失配时回退 | 只前进，不回退 |
| 最坏时间 | $\mathcal{O}(nm)$ | $\mathcal{O}(n+m)$ |
| 额外空间 | $\mathcal{O}(1)$ | $\mathcal{O}(m)$ |

- KMP 的线性时间来自 `i` 不回退：主串只扫一遍，回退由 next 摊销，还可流式处理。
- 模式很短或文本随机时 BF 常数更小；`nextval` 只减少比较次数，不改变渐近复杂度。
- `Index` 是 `Replace` 的基础；多模式查询与自动机视角见相关页面。

## 例题

!!! example "例 6.1（next 与 nextval 的计算）"
    求模式 $T=\text{abaabcac}$ 的 next 与 nextval 数组。

??? note "解答"
    按定义 3.1、3.2 逐个计算（如 $T[1..5]=\text{abaab}$ 的最长真前后缀为 $\text{ab}$，故 `next[6]=3`；$j=3$ 时 $t_3=t_1$，故 `nextval[3]=0`）：
    
    | $j$ | $T[j]$ | `next[j]` | `nextval[j]` |
    | :--- | :--- | :--- | :--- |
    | 1 | a | 0 | 0 |
    | 2 | b | 1 | 1 |
    | 3 | a | 1 | 0 |
    | 4 | a | 2 | 2 |
    | 5 | b | 2 | 1 |
    | 6 | c | 3 | 3 |
    | 7 | a | 1 | 0 |
    | 8 | c | 2 | 2 |

!!! example "例 6.2（KMP 的匹配过程）"
    用 KMP 在 $S=\text{ababcababa}$ 中查找 $T=\text{ababa}$，求首次匹配位置，并说明指针 `i`、`j` 的移动。

??? note "解答"
    先求 next：`next[1..5] = [0,1,1,2,3]`。`S[1..4] = T[1..4] = abab`，比较 `S[5] = c` 与 `T[5] = a` 失配，此时 `i=5, j=5`。
    
    令 `j=next[5]=3`，与 `T[3] = a` 仍失配；再令 `j=next[3]=1` 仍失配；令 `j=next[1]=0`，执行 `++i, ++j` 得 `i=6, j=1`。随后 `S[6..10] = ababa` 与 $T$ 完全匹配，结束时 `i=11, j=6`，返回 $i-m=6$，`i` 从未回退。

## 习题

1. 求模式 $T=\text{aabaabaaa}$ 的 next 数组与 nextval 数组。
2. 设计算法，用 KMP 返回模式 $T$ 在 $S$ 中的全部出现位置（允许重叠），并分析时间复杂度。

??? note "习题答案"
    **1.** `next[1..9] = [0,1,2,1,2,3,4,5,6]`；按定义 3.2 逐项比较，`nextval[1..9] = [0,0,2,0,0,2,0,0,6]`。
    
    **2.** 输出 $i-m$ 后令 $j=B(m)+1$（即把 next 扩充到第 $m+1$ 项时的值）继续，使已匹配的最长真前后缀仍与主串后缀对齐，从而允许重叠；无真前后缀则 $j=1$。不能把 `j` 置为 $1$，否则漏掉重叠出现。`i` 只前进，总时间 $\mathcal{O}(n+m)$。

## 相关页面

- 先修：[数组与广义表](array-generalized-list.md)、[栈、队列、链表与根树](elementary-ds.md)、[渐进记号与算法分析](../algo/asymptotics.md)
- 后续：[字符串匹配](../algo/topics/string.md)（Z 函数、Aho–Corasick 自动机、后缀结构）
- 应用：[词法分析与有穷自动机](../compiler/lexer.md)、[散列表](hash.md)（字符串哈希）
- 对照：[整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md)、[动态规划](../algo/dp.md)（编辑距离）

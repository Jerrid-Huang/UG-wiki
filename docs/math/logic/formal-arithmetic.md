# 形式算术与递归函数

谓词演算 $\mathrm{K}$ 只提供推理的形式，不提供任何数学内容。要谈“自然数”“可证”“可计算”，就必须把算术公理加进语言，得到**形式算术** $\mathrm{KN}$；同时还要把“能行可计算”这个概念严格化，这就是**递归函数**。本页把这两条线索接起来：先给 $\mathrm{KN}$ 的公理，再定义“可表示”，证明递归函数恰好是可表示的函数，最后用 Gödel 数把语法对象编码成自然数。

!!! tip "前置与后续"
    前置：[谓词演算](predicate.md)（$\mathrm{K}$ 的公理、解释与语义）、[预备知识：集合、Peano 公理与可数集](preliminaries.md)（Peano 公理与可数集）。后续：[不完备性定理](incompleteness.md)（本页的 Gödel 编码与可表示性是它的全部技术准备）。

## 1. 带等词的谓词演算

### 1.1 等词公理

$\mathrm{K}$ 的语言里没有等号，“$x$ 与 $y$ 是同一个个体”这件事无法表达。加上等号最简单：把 $=$ 作为二元谓词符号，再补两条公理模式，就得到**带等词的谓词演算** $\mathrm{K}_=$。

!!! abstract "定义 1.1（等词公理与 $\mathrm{K}_=$）"
    $\mathrm{K}_=$ 的语言在 $\mathrm{K}$ 的语言上增加二元谓词符号 $\approx$，写成 $t_1\approx t_2$。在带等词的谓词演算中，以下三种形式的公式称为**等词公理**（$t,t_1,\dots,t_n,u$ 是任意项，$1\le k\le n$）：

    - (E1) $t\approx t$；
    - (E2) $t_k\approx u\to\bigl(f^n_i(t_1,\dots,t_k,\dots,t_n)\approx f^n_i(t_1,\dots,u,\dots,t_n)\bigr)$；
    - (E3) $t_k\approx u\to\bigl(R^n_i(t_1,\dots,t_k,\dots,t_n)\to R^n_i(t_1,\dots,u,\dots,t_n)\bigr)$。

    所有等词公理组成的集记为 $E$。推理规则仍是 MP 与 Gen。若一个解释中 $\approx$ 恰好解释为论域上的相等，则所有等词公理在该解释中恒真；但等词公理不强迫 $\approx$ 解释为相等。

三条等词公理分别给出反身性与两个方向的替换性质：相等的个体不可区分，凡对 $x$ 成立的，对与 $x$ 相等的 $y$ 也成立。它们把等号与所有其他符号绑在一起——由它们可推出 $s=t\to f(s)=f(t)$、$s=t\to(P(s)\leftrightarrow P(t))$ 等一整套替换性质。

!!! abstract "定理 1.1（等词替换定理）"
    对任意项 $s,t$ 与公式 $A$，若 $A'$ 是把 $A$ 中若干处 $s$ 替换为 $t$ 所得的公式，则 $\vdash_{\mathrm{K}_=}s=t\to(A\to A')$。

??? note "证明"
    **要证**：对任意项 $s,t$ 与公式 $A$，若 $A'$ 是把 $A$ 中若干处 $s$ 替换为 $t$ 所得的公式，则 $\vdash_{\mathrm{K}_=}s=t\to(A\to A')$。

    **已知**：(E1)–(E3) 等词公理模式（定义 1.1）；(K4) $\forall xA\to A(u)$（$u$ 对 $A$ 中的 $x$ 可代入）、(K5) 与规则 MP、Gen（[谓词演算](predicate.md) 定义 2.1）；命题演算的重言式都是 $\mathrm{K}_=$ 的定理（[命题演算](propositional.md) 定理 5.2）；演绎定理（[谓词演算](predicate.md) §2：证明中不对前提的自由变元用 Gen 时可用）。

    **第一步（把目标化成归纳命题）**：记 $H:=s=t$。$s,t$ 可能含自由变元，所以 $H$ 未必是闭式；用演绎定理时要取它的限制形式——只要证明中不对 $H$ 的自由变元使用 Gen，就可以从 $H\vdash A\to A'$ 脱去 $H$ 得到 $\vdash s=t\to(A\to A')$。下面唯一用到 Gen 的第六步只作用于一个不出现在 $s,t$ 中的新变元 $z'$，条件正满足。于是只需对 $A$ 的结构归纳证 $H\vdash A\to A'$；公式由原子公式经 $\neg$、$\to$、$\forall$ 生成，四类情形覆盖全部公式。

    **第二步（归纳假设取双向）**：归纳假设要同时包含 $H\vdash A\to A'$ 与 $H\vdash A'\to A$ 两个方向。原因是替换在 $\neg$ 下会换向：从 $B\to B'$ 推不出 $\neg B\to\neg B'$，推得出来的是 $\neg B'\to\neg B$；两个方向都留下，归纳才递推得下去。

    **第三步（原子公式）**：设 $A=P(u_1,\dots,u_n)$，$A'$ 只把第 $i$ 个项换成 $t$（此时该位置上的项就是 $s$），其余项不动。取 (E3) 的实例，其中 $A(x)$ 取 $P(u_1,\dots,x,\dots,u_n)$，并预先把 $x,y$ 换名为不出现在 $s,t,u_1,\dots,u_n$ 中的变元，以保证 $s,t$ 对 $x,y$ 可代入：

    $$\forall x\forall y\bigl(x=y\to(P(u_1,\dots,x,\dots,u_n)\to P(u_1,\dots,y,\dots,u_n))\bigr).$$

    对 $x$ 用一次 (K4)（$x:=s$），再对 $y$ 用一次 (K4)（$y:=t$），得 $s=t\to\bigl(A\to A'\bigr)$，这正是 $H\vdash A\to A'$。把 $s,t$ 互换重复一遍，得 $H\vdash A'\to A$。

    **第四步（$\neg$ 的情形）**：设 $A=\neg B$、$A'=\neg B'$，其中 $B'$ 由 $B$ 换 $s$ 为 $t$ 得到。归纳假设给出 $H\vdash B'\to B$；用假言易位 $\vdash(B'\to B)\to(\neg B\to\neg B')$ 与 MP 得 $H\vdash A\to A'$。由 $H\vdash B\to B'$ 同法得 $H\vdash A'\to A$。（假言易位由 (A1) 与归谬律得到：先由 $\neg B$ 与 (A1) 的实例 $\neg B\to(B'\to\neg B)$ 得 $B'\to\neg B$，与 $B'\to B$ 一起代入归谬律（[命题演算](propositional.md) 定理 3.3）得 $\neg B'$，再用命题演算的演绎定理两次。）

    **第五步（$\to$ 的情形）**：设 $A=B\to C$、$A'=B'\to C'$，其中 $B'$、$C'$ 分别由 $B,C$ 换 $s$ 为 $t$ 得到。归纳假设给出 $H\vdash B'\to B$ 与 $H\vdash C\to C'$。下面这条是重言式——设 $B'\to B$、$C\to C'$、$B\to C$、$B'$ 全真，则三次 MP 得 $C'$ 真：

    $$\bigl((B'\to B)\to\bigl((C\to C')\to\bigl((B\to C)\to(B'\to C')\bigr)\bigr)\bigr),$$

    它与两个归纳假设连用两次 MP 得 $H\vdash A\to A'$；把 $B,C$ 与 $B',C'$ 互换，同法得 $H\vdash A'\to A$。

    **第六步（$\forall$ 的情形）**：设 $A=\forall zB$、$A'=\forall zB'$。先取变元 $z'$ 不出现在 $s,t,B$ 中，用换名把 $A,A'$ 分别写成 $\forall z'B(z')$、$\forall z'B'(z')$（换名后真值不变，见 [谓词演算](predicate.md) §1.2）；于是 $z'$ 不出现在 $s,t$ 中，下面 (K4) 的可代入条件自动成立。由归纳假设 $H\vdash B\to B'$ 与 (K4) 的实例 $\forall z'B\to B$ 及重言式三段论律，得 $H\vdash\forall z'B\to B'$；再对 $z'$ 用 Gen 得 $H\vdash\forall z'(\forall z'B\to B')$——这一步合法，因为 $z'$ 不在前提 $H$ 中自由。最后取 (K5) 的实例（$z'$ 不在 $\forall z'B$ 中自由）

    $$\forall z'\bigl(\forall z'B\to B'\bigr)\to\bigl(\forall z'B\to\forall z'B'\bigr)$$

    与上式作 MP，得 $H\vdash A\to A'$。把 $B,B'$ 换成相反方向重做一遍——$\forall z'B'\to B'$ 与 $B'\to B$ 同样拼出 $H\vdash\forall z'B'\to B$，再 Gen 并取同样的 (K5) 实例——即得 $H\vdash A'\to A$。

    **第七步（多处替换）**：设 $A'$ 由 $A$ 逐次替换 $m$ 处 $s$ 为 $t$ 得到，中间公式为 $A=A_0,A_1,\dots,A_m=A'$，每步只换一处；第三至第六步对每个 $A_{i-1}$ 都适用，故每步都有 $H\vdash A_{i-1}\to A_i$ 与 $H\vdash A_i\to A_{i-1}$。对 $i$ 归纳：先用 (A1) 的实例把 $H\vdash A_{i-1}\to A_i$ 弱化成 $H\vdash A_0\to(A_{i-1}\to A_i)$，再用 (A2) 的实例

    $$\bigl(A_0\to(A_{i-1}\to A_i)\bigr)\to\bigl((A_0\to A_{i-1})\to(A_0\to A_i)\bigr)$$

    与两式连用两次 MP，得 $H\vdash A_0\to A_i$；把 $A_0$ 与 $A_i$ 的角色对调，同一推导给出 $H\vdash A_i\to A_0$，不需要新的论证。

    **结论**：对一切公式 $A$ 都有 $H\vdash A\to A'$，且证明中只对 $s,t$ 之外的新变元用过 Gen，故由演绎定理脱去假设 $H$，得 $\vdash_{\mathrm{K}_=}s=t\to(A\to A')$。$\square$

### 1.2 等词公理的模型

等词公理只约束 $\approx$ 的“行为”，并不强迫它在解释中真的是相等：取 $D=\{0,1\}$，把 $I(\approx)$ 解释为恒真的二元关系（任何两个个体都“相等”），则 (E1)–(E3) 在该解释中为真；在 $\mathbb{Z}$ 上把 $\approx$ 解释为“同奇偶”，等词公理也恒真。但若 $\approx$ 解释为相等，则该解释必是 $E$ 的模型（命题 1）；反之，$E$ 的任何模型里 $\approx$ 所解释的二元关系必是等价关系（命题 3）。所以可靠性与完全性只对把 $\approx$ 解释为相等的解释（正规解释）使用：$\Gamma\vdash A$ 当且仅当 $A$ 在 $\Gamma$ 的一切正规模型中为真。

## 2. 形式算术 KN

!!! abstract "定义 2.1（形式算术 $\mathrm{KN}$）"
    $\mathrm{KN}$ 的语言只含常元 $\mathbf{0}$、一元函数符号 $S$（后继）、二元函数符号 $+$ 与 $\cdot$，以及等词 $=$；没有其他非逻辑符号。记 $\overline{n}$ 为项 $\underbrace{S\cdots S}_{n}\,\mathbf{0}$，称为**数字**。

    $\mathrm{KN}$ 的公理由 $\mathrm{K}_=$ 的全部公理模式与下列各条组成：

    - (N1) $\forall x\,(Sx\neq\mathbf{0})$；(N2) $\forall x\forall y\,(Sx=Sy\to x=y)$；
    - (N3) $\forall x\,(x+\mathbf{0}=x)$；(N4) $\forall x\forall y\,\bigl(x+Sy=S(x+y)\bigr)$；
    - (N5) $\forall x\,(x\cdot\mathbf{0}=\mathbf{0})$；(N6) $\forall x\forall y\,(x\cdot Sy=x\cdot y+x)$；
    - (N7) **归纳模式**：$A(\mathbf{0})\to\Bigl(\forall x\bigl(A(x)\to A(Sx)\bigr)\to\forall xA(x)\Bigr)$，其中 $A(x)$ 是任意公式。

    这里 $Sx\neq\mathbf{0}$ 是 $\neg(Sx=\mathbf{0})$ 的缩写，$x\cdot y+x$ 按通常约定理解为 $(x\cdot y)+x$。

与 [预备知识](preliminaries.md) 中的 Peano 公理相比，(N1)(N2) 是“后继不回到起点、后继是单射”，(N3)–(N6) 是加乘的递归定义，(N7) 把归纳原理写成了无穷多条公理。不能把归纳原理写成一条公理，是因为它要对**每个**公式 $A$ 成立，而“对每个公式”是元数学的说法；把它写成公理模式，是 $\mathrm{KN}$ 能表达归纳法的唯一办法。

于是凡是 Peano 公理能推出的算术事实，$\mathrm{KN}$ 都能证明；反过来，$\mathrm{KN}$ 的每个定理在标准模型中都为真（可靠性）。这里的**标准模型**（standard model）是把 $\mathbf{0}$ 解释为 $0$、$S$ 解释为后继、$+$ 与 $\cdot$ 解释为通常加法乘法的那个解释；此外 $\mathrm{KN}$ 还有**非标准模型**，它们的论域里含有“无穷大”的个体，第四章的许多反例都出自这里。

两者的差别只在“能证多少”：$\mathrm{KN}$ 能证明全部具体的算术等式，比如 $\overline{17}\cdot\overline{23}=\overline{391}$，因为这只是有限次使用 (N3)–(N6) 与等词替换。但“$\mathrm{KN}$ 能证明一切在标准模型中为真的闭式”这一愿望并不成立，这正是[不完备性定理](incompleteness.md)的内容。

!!! example "例 2.1（$\overline{1}+\overline{1}=\overline{2}$ 的证明）"
    在 $\mathrm{KN}$ 中证明 $\overline{1}+\overline{1}=\overline{2}$，体会公理如何“计算”。

??? note "解答"
    按定义 $\overline{1}=S\mathbf{0}$，$\overline{2}=S(S\mathbf{0})$。先取 (N4) 的实例（$x:=\overline{1}$，$y:=\mathbf{0}$）：

    $$\overline{1}+S\mathbf{0}=S(\overline{1}+\mathbf{0}).$$

    再取 (N3) 的实例 $\overline{1}+\mathbf{0}=\overline{1}$，由等词替换定理得 $S(\overline{1}+\mathbf{0})=S\overline{1}=\overline{2}$。把两式用等词的传递性接起来，即得 $\overline{1}+\overline{1}=\overline{2}$。$\square$

## 3. 可表示函数与关系

形式系统能“谈论”函数，但“$\mathrm{KN}$ 能证明 $f(2)=4$”与“$f$ 是一个算法”是两件事。**可表示性**把这两件事接了起来：它要求形式系统对函数的每个具体取值都能给出确定的回答，而且这个回答是唯一的。

!!! abstract "定义 3.1（可表示函数与可表示关系）"
    设 $f:\mathbb{N}^k\to\mathbb{N}$ 是（全）函数。若存在公式 $A(x_1,\dots,x_k,y)$，使得对任意 $n_1,\dots,n_k\in\mathbb{N}$ 都有

    $$\mathrm{KN}\vdash\forall y\Bigl(A(\overline{n_1},\dots,\overline{n_k},y)\leftrightarrow y=\overline{f(n_1,\dots,n_k)}\Bigr),$$

    则称 $f$ 在 $\mathrm{KN}$ 中**可表示**（representable），$A$ 称为 $f$ 的一个表示公式。

    设 $R\subseteq\mathbb{N}^k$。若存在公式 $A(x_1,\dots,x_k)$，使 $R(n_1,\dots,n_k)$ 成立时 $\mathrm{KN}\vdash A(\overline{n_1},\dots,\overline{n_k})$、不成立时 $\mathrm{KN}\vdash\neg A(\overline{n_1},\dots,\overline{n_k})$，则称 $R$ **可表示**。

可表示性的要求相当强：它不只要“$A$ 在标准模型中正确”，还要 $\mathrm{KN}$ 能证明这种正确性，并且证明 $y$ 的唯一性。正因为要求强，可表示的函数才恰好是能行可计算的函数——这是第 5 节的定理 5.1 与它的逆命题的内容。

把定义 3.1 拆开看，它其实说了三件事：

1. **能算出**：对每个具体输入，$A(\overline{n_1},\dots,\overline{n_k},\overline{m})$ 是可证的，即形式系统能确认“$f(n_1,\dots,n_k)=m$”；
2. **不乱说**：$A$ 不会对两个不同的 $m$ 同时成立，即 $\mathrm{KN}$ 证明 $y$ 的唯一性；
3. **不遗漏**：对**每个**输入都这样，而不是对某些输入。

第 1 条使“可表示”蕴含“可计算”：要算 $f(\overline{n})$，只需机械地枚举 $\mathrm{KN}$ 的证明；第 2、3 条使这种枚举有确定的结果。反过来，第 5 节会证明每个递归函数都满足这三条。

## 4. 递归函数与 μ 算子

!!! abstract "定义 4.1（递归函数）"
    下列函数称为**初始函数**：零函数 $Z(n)=0$；后继函数 $S(n)=n+1$；投影 $P^k_i(n_1,\dots,n_k)=n_i$（$1\le i\le k$）。

    由初始函数出发，反复使用下列三种操作得到的函数称为**递归函数**（recursive function）：

    1. **复合**（composition）：$h(\vec n)=f\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$；
    2. **原始递归**（primitive recursion）：$h(\vec n,0)=f(\vec n)$，$h(\vec n,k+1)=g\bigl(\vec n,k,h(\vec n,k)\bigr)$；
    3. **μ 算子**（minimalization）：$h(\vec n)=\mu y\,R(\vec n,y)$，即最小的 $y$ 使关系 $R(\vec n,y)$ 成立，若不存在则 $h(\vec n)$ 无定义。

    只用前两种操作得到的函数称为**原始递归函数**（primitive recursive function）。关系 $R$ 的**特征函数** $\chi_R$ 递归时，称 $R$ 为**递归关系**；$R$ 是递归关系时称集合 $\{x:R(x)\}$ 为**递归集**。

三种操作对应三种“能行”的直观：复合是顺序执行，原始递归是计数循环，μ 算子是“不断试探直到找到”。其中 μ 算子引入了**部分函数**——程序可能不停机，函数就可能无定义。这一点是本节最关键的松动：没有 μ 算子就只有原始递归函数，而 Ackermann 函数虽然可计算却不是原始递归的，所以必须允许 μ 算子。

例如加法是原始递归的：$n+0=n$ 取 $f(n)=n$，$n+S(m)=S(n+m)$ 取 $g(n,m,k)=S(k)$；乘法也是：$n\cdot0=0$，$n\cdot S(m)=n\cdot m+n$。由它们出发，$n^m$、阶乘、$n$ 是否为素数、$n$ 是否是某个公式的 Gödel 数都是原始递归的。

!!! example "例 4.1（用 μ 算子取平方根）"
    用 μ 算子表示 $h(n)=\lfloor\sqrt n\rfloor$，并说明为什么这里不能只用原始递归。

??? note "解答"
    先由原始递归造出 $g(n,y)=(y+1)^2$（乘法与后继复合），再取

    $$h(n)=\mu y\,\bigl(g(n,y)>n\bigr).$$

    这里 $\mu$ 取到的恰是 $\lfloor\sqrt n\rfloor$：由 $\lfloor\sqrt n\rfloor^2\le n<\bigl(\lfloor\sqrt n\rfloor+1\bigr)^2$ 知最小的 $y$ 正是 $\lfloor\sqrt n\rfloor$。该 $y$ 总存在（取 $y=n$ 时 $(n+1)^2>n$），故 $h$ 是全函数。原始递归只能做“给定次数的循环”，而这里循环次数依赖 $n$ 且事先不知道，需要“一直找下去”，因此必须用到 μ 算子。$\square$

## 5. 递归函数的可表示性

!!! abstract "定理 5.1（递归函数都可表示）"
    每个（处处有定义的）递归函数都在 $\mathrm{KN}$ 中可表示；每个递归关系都在 $\mathrm{KN}$ 中可表示。

??? note "证明"
    **要证**：每个处处有定义的递归函数 $f:\mathbb{N}^k\to\mathbb{N}$ 都在 $\mathrm{KN}$ 中可表示，即存在公式 $A(\vec x,y)$，使对每个 $\vec n$ 都有 $\mathrm{KN}\vdash\forall y\bigl(A(\overline{n_1},\dots,\overline{n_k},y)\leftrightarrow y=\overline{f(\vec n)}\bigr)$；递归关系 $R$ 的情形把该等价式换成对 $R$ 的真假判定，归纳完全相同。

    **已知**：定义 3.1（可表示）、定义 4.1（递归函数的三种生成方式）；(N1)–(N7)（定义 2.1），归纳步要用 (N7)；定理 1.1（等词替换）；命题演算重言式与 (K4)（用来处理 $\exists$ 缩写）；§2 末段的观察（具体数字上的等式与判定都可在 $\mathrm{KN}$ 中证明）；§6 的序列编码（有限序列用一个数编码、项可由该数取出，编码函数本身是原始递归的）。

    **第一步（归纳的对象与目标形式）**：对“$f$ 由初始函数经 $m$ 次复合、原始递归或 μ 算子得到”作归纳，$m=0$ 即初始函数。归纳假设是“此前的中间函数都已有表示公式”。同一个函数可以有很多表示公式，所以每步只需**造出一个**满足定义 3.1 的 $A$，再逐条验证那个 $\forall y$ 等价式的两个方向。

    **第二步（初始函数）**：零函数取 $A(x,y):=(y=\mathbf{0})$。对每个 $n$，$\overline{0}$ 按数字的定义就是 $\mathbf{0}$，故定义 3.1 的等价式化为 $y=\mathbf{0}\leftrightarrow y=\mathbf{0}$，它是 [命题演算](propositional.md) 例 2.1（$\vdash X\to X$）在 $\mathrm{KN}$ 中的两个实例。后继函数取 $A(x,y):=(y=Sx)$：$\overline{n+1}$ 按定义就是 $S\overline{n}$，等价式化为 $y=S\overline n\leftrightarrow y=S\overline n$。投影取 $A(x_1,\dots,x_k,y):=(y=x_i)$，等价式化为 $y=\overline{n_i}\leftrightarrow y=\overline{n_i}$。三者都用不到 (E2)，因为两侧是同一个项。

    **第三步（复合）**：设 $f(\vec n)=h\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$，$g_1,\dots,g_m$ 与 $h$ 已有表示公式 $A_{g_1}(\vec x,y_1),\dots,A_{g_m}(\vec x,y_m)$、$A_h(y_1,\dots,y_m,y)$，取

    $$A(\vec x,y):=\exists y_1\cdots\exists y_m\bigl(A_{g_1}(\vec x,y_1)\land\cdots\land A_{g_m}(\vec x,y_m)\land A_h(y_1,\dots,y_m,y)\bigr),$$

    其中 $\exists$ 是 [谓词演算](predicate.md) 定义 1.2 的缩写 $\exists yA:=\neg\forall y\neg A$。**正向**：若 $A(\vec n,y)$，逐个取出见证 $y_i$；对每个 $i$，由 $A_{g_i}(\vec n,y_i)$ 与它自己的 $\forall y_i$ 等价式得 $y_i=\overline{g_i(\vec n)}$，再用定理 1.1 把这些等式代进 $A_h$，得 $y=\overline{h(g_1(\vec n),\dots,g_m(\vec n))}$。**反向**：取见证 $y_i:=\overline{g_i(\vec n)}$，每个 $A_{g_i}(\vec n,y_i)$ 与 $A_h(\vec y,y)$ 分别由 $g_i$、$h$ 的等价式的右到左方向给出。于是 $A$ 满足定义 3.1。

    **第四步（原始递归）**：设 $h(\vec n,0)=f(\vec n)$、$h(\vec n,k+1)=g\bigl(\vec n,k,h(\vec n,k)\bigr)$，$f,g$ 已可表示。取 $A(\vec n,k,y)$ 为“存在一个数 $w$，它编码长度为 $k+1$ 的序列 $y_0,\dots,y_k$，满足 $y_0=\overline{f(\vec n)}$、对每个 $i<k$ 有 $y_{i+1}$ 是 $g(\vec n,i,y_i)$ 的值、且 $y_k=y$”；序列编码与“第 $i$ 项”的取法见 §6，这些编码函数本身是原始递归的，按第一步的归纳可以先行表示，本步不新增原理。

    对 $k$ 用 (N7) 归纳证明“这样的序列存在且唯一”：$k=\mathbf{0}$ 时序列只有 $y_0=\overline{f(\vec n)}$ 一项，唯一性来自 $f$ 的等价式中 $\forall y_0$ 的部分，而 $w$ 的存在性只是具体数字上的一次数值编码；归纳步把长度为 $k+1$ 的序列接上一位 $y_{k+1}$，这一位由 $g$ 的等价式唯一确定。**这两步都非用 (N7) 不可**：$k$ 是变元，不归纳就只能对每个固定的 $k$ 逐一验证，得不到“对一切 $k$ 都有序列”。于是“$w$ 编码的序列存在、唯一、末项为 $y$”与 $y=\overline{h(\vec n,k)}$ 等价，定义 3.1 成立。

    **第五步（μ 算子）**：设 $R$ 已可表示，且对每个 $\vec n$ 存在 $y$ 使 $R(\vec n,y)$ 成立；记 $m(\vec n)=\mu y\,R(\vec n,y)$。取

    $$A(\vec n,y):=A_R(\vec n,y)\land\forall z\,(z<y\to\neg A_R(\vec n,z)).$$

    对固定的 $\vec n$，$R$ 的可表示性给出 $\mathrm{KN}\vdash A_R(\vec n,\overline{m})$，且对每个 $z<m$ 给出 $\mathrm{KN}\vdash\neg A_R(\vec n,\overline z)$；把前 $m$ 个否定式合并成“$z<\overline m$ 时 $\neg A_R$”，用的是 (N1)(N2)(N7) 导出的序性质（本页未逐条展开，见 §6）。**正向**：若 $A(\vec n,y)$，则 $y<\overline m$ 时把上面合并的“$z<\overline m$ 时 $\neg A_R$”取 $z:=y$ 得 $\neg A_R(\vec n,y)$，与第一个合取项冲突；$y>\overline m$ 时由第二个合取项得 $\neg A_R(\vec n,\overline m)$，与 $\mathrm{KN}\vdash A_R(\vec n,\overline m)$ 冲突；故只能 $y=\overline m$。**反向**：$y=\overline m$ 时两个合取项都成立。把 $y$ 与 $\overline m$ 的三种位置关系写成公式并对 $y$ 量化，仍由 (N7) 保证。

    **结论**：初始函数、复合、原始递归、μ 算子四类都已可表示，故每个处处有定义的递归函数都在 $\mathrm{KN}$ 中可表示；把上述等价式中的 $y$ 换成对 $R$ 的判定式，同一归纳给出每个递归关系都可表示。$\square$

!!! abstract "定理 5.2（可表示函数的递归性）"
    若 $f:\mathbb{N}^k\to\mathbb{N}$ 在 $\mathrm{KN}$ 中可表示，则 $f$ 是递归函数（$\mathrm{REP}\subseteq\mathrm{REC}$）。

??? note "证明"
    **要证**：凡在 $\mathrm{KN}$ 中可表示的（全）函数 $f$ 都是递归函数。

    **已知**：可表示的定义 3.1；$\mathrm{KN}$ 的证明可以机械地枚举与检查（§6 的 Gödel 数）；递归函数的定义 4.1。

    **第一步（把可表示性变成搜索）**：设 $f$ 用公式 $A(\vec x,y)$ 表示。对给定的 $\vec n$，逐一枚举 $m$ 并检查 $\mathrm{KN}\vdash A(\overline n,\overline m)$ 是否成立；由定义 3.1 的 $\forall y$ 等价式，这个检查恰在 $m=f(\vec n)$ 时成功，且只有一个 $m$ 成功。检查一条候选证明是有界的机械过程，故 $f$ 可经递归方式算出。

    **结论**：在 $\mathrm{KN}$ 中可表示的函数必为递归函数；与定理 5.1 合起来即**可表示函数类 = 递归函数类**。$\square$

## 6. Gödel 数与唯一读法引理

!!! abstract "定义 6.1（Gödel 编码）"
    给 $\mathrm{KN}$ 的每个符号指定一个正整数（例如 $\mathbf{0}\mapsto1$、$S\mapsto2$、$+\mapsto3$、$\cdot\mapsto4$、$=\mapsto5$、变元 $x_i\mapsto 7+2i$、联结词与括号各取定值）。对符号串 $a_1a_2\cdots a_k$ 定义其 **Gödel 数**为

    $$\ulcorner a_1a_2\cdots a_k\urcorner=2^{c(a_1)}\cdot3^{c(a_2)}\cdot\;\cdots\;\cdot p_k^{c(a_k)},$$

    其中 $c(a)$ 是符号 $a$ 的编号，$p_k$ 是第 $k$ 个素数。公式、公式序列（即证明）都按此编码，公式 $A$ 的 Gödel 数记作 $\ulcorner A\urcorner$。

Gödel 编码把“关于公式的命题”变成了“关于自然数的命题”：例如“$n$ 是某个公式的 Gödel 数”“$n$ 编码的序列是一个证明”“这个证明的末项是 $m$”都成了自然数上的关系。这一步是[不完备性定理](incompleteness.md) 自指构造的前提——只有先能谈论自己，形式系统才可能说出“我不可证”。

实际使用时更常用的是**序列编码**：对有限序列 $a_1,\dots,a_k$ 记 $\langle a_1,\dots,a_k\rangle=2^{a_1+1}3^{a_2+1}\cdots p_k^{a_k+1}$，指数加 $1$ 是为了让 $0$ 也能被编码。序列编码与单个符号的编号叠置，就得到“公式的 Gödel 数”“证明的 Gödel 数”，而第 $i$ 项可以由分解直接取出，这使“证明的第 $i$ 行”这样的概念也能在 $\mathrm{KN}$ 中表达。

!!! abstract "定理 6.1（唯一读法引理）"
    每个正整数至多是一个符号串的 Gödel 数；由 $\ulcorner A\urcorner$ 可以能行地恢复 $A$ 的全部符号。进一步，“$n$ 是公式的 Gödel 数”与“$n$ 是证明的 Gödel 数”都是原始递归关系。

??? note "证明"
    **要证**：每个正整数至多是一个符号串的 Gödel 数，且由该数能行地恢复这个串；并且“$n$ 是公式的 Gödel 数”“$n$ 是证明的 Gödel 数”都是原始递归关系。

    **已知**：定义 6.1（编号 $c$ 与 $\ulcorner a_1\cdots a_k\urcorner=2^{c(a_1)}\cdots p_k^{c(a_k)}$）；算术基本定理（$n>1$ 的素因子分解唯一，本页未证明，只用它的结论）；[谓词演算](predicate.md) 定义 1.2（公式的生成规则）；定义 2.1 的公理与 MP（判断“是公理”“由前两行 MP 得到”要用）。

    **第一步（唯一性）**：设 $n>0$，由算术基本定理把它唯一写成 $q_1^{e_1}\cdots q_r^{e_r}$，其中 $q_1<q_2<\cdots<q_r$ 是素数。若 $n$ 是某个串 $a_1\cdots a_k$ 的 Gödel 数，则按定义有 $r=k$、$q_i=p_i$、$e_i=c(a_i)$：$r$ 钉住串长，各 $e_i$ 钉住每个符号，故至多一个串。反过来，若 $r$ 个因子恰好是前 $r$ 个素数且每个 $e_i$ 都落在编号 $c$ 的像里，则 $n$ 编码唯一确定的串；否则不编码任何串。这就是“至多一个”。

    **第二步（能行恢复）**：恢复算法是：对 $i=1,2,\dots$ 依次取素数 $p_i$，用试除求出指数 $e_i$，直到余数为 $1$ 为止；再查每个 $e_i$ 是否落在编号 $c$ 的（有限多个）值里。试除的次数以 $\log_2 n$ 为界，每次试除至多检查到 $n$，所以整个过程在有限步内停止，且只做机械的除法与查表——这就是“能行地恢复”。

    **第三步（“$n$ 是公式的 Gödel 数”是原始递归的）**：按 [谓词演算](predicate.md) 定义 1.2 的 (1)–(4) 逐层检查。先看 $n$ 编码的串是否形如 $t_1=t_2$（$\mathrm{KN}$ 的原子公式），再逐层剥去最外层的 $\neg$、$\to$、$\forall x$。每层只扫一遍串，需要的界是串长 $k$ 本身，而 $k$ 与每一项都由第一步的分解取出，所以只需有限次有界循环，由复合与原始递归即可定义。

    **第四步（“$n$ 是证明的 Gödel 数”是原始递归的）**：$n$ 编码一个公式序列 $\langle A_1,\dots,A_m\rangle$。对 $i=1,\dots,m$ 依次判断：$A_i$ 是公理（公理模式匹配只看公式的形状，是有限步的判定），或存在 $j,l<i$ 使 $A_l=(A_j\to A_i)$（MP）。“存在 $j,l<i$”是对 $i$ 的有界搜索，外层是对 $i$ 的有界循环；所有界都由 $n$（即 $m$ 与各项的长度）递归地算出。故该关系也是原始递归的。

    **结论**：Gödel 数至多对应一个符号串且可能行恢复；“是公式”“是证明”两个关系都只用有界循环定义，从而是原始递归关系。$\square$

!!! abstract "定理 6.2（过程值递归）"
    设 $h$ 是 $k+2$ 元递归函数，$f$ 满足过程值递归条件 $f(\vec n,n)=h\bigl(\vec n,n,f^{\sharp}(\vec n,n)\bigr)$，其中 $f^{\sharp}(\vec n,n)=\prod_{x<n}p_x^{f(\vec n,x)}$。则 $f$ 是递归函数。

??? note "证明（过程值递归）"
    **要证**：满足过程值递归条件的 $f$ 是递归函数。

    **已知**：$h$ 递归；递归函数的定义 4.1；$f^\sharp(\vec n,0)=1$，$f^\sharp(\vec n,n+1)=f^\sharp(\vec n,n)\cdot p_n^{h(\vec n,n,f^\sharp(\vec n,n))}$。

    **第一步**：对 $n$ 作原始递归可算出 $f^\sharp$，故 $f^\sharp$ 是递归函数。**第二步**：$f(\vec n,n)=h(\vec n,n,f^\sharp(\vec n,n))$ 是递归函数的复合，故 $f$ 递归。$\square$

!!! abstract "定理 6.3（$K_N$ 的递归性质）"
    设 $g$ 为 Gödel 配数。变元集 $\mathrm{VS}$、项集 $\mathrm{TM}$、公式集 $\mathrm{FM}$、逻辑公理集 $\mathrm{LA}$、算术公理集 $\mathrm{PA}$ 及 $\mathrm{AX}=\mathrm{LA}\cup\mathrm{PA}$ 的 Gödel 数集都是递归集；$\mathrm{Sub}$ 与 $\mathrm{Num}$ 是递归函数；$\mathrm{PF}$（证明的 Gödel 数集）与 $\mathrm{PRF}$（证明关系）也是递归的。

## 例题

!!! example "例 7.1（$x+\mathbf{0}=x$ 与 $\mathbf{0}+x=x$）"
    说明为什么前者由 (N3) 立即得到，而后者需要归纳模式。

??? note "解答"
    $x+\mathbf{0}=x$ 就是 (N3) 本身（加 Gen 后成为闭式），无需归纳。而 $\mathbf{0}+x=x$ 不能由 (N3) 得到，因为 (N3) 只处理“右加 $\mathbf{0}$”的情形。

    对 $x$ 用 (N7) 归纳：$x=\mathbf{0}$ 时 $\mathbf{0}+\mathbf{0}=\mathbf{0}$ 由 (N3) 得到。设 $\mathbf{0}+x=x$，则 $\mathbf{0}+Sx=S(\mathbf{0}+x)=Sx$（第一步用 (N4)，第二步用归纳假设与等词替换）。故 $\forall x(\mathbf{0}+x=x)$。$\square$

!!! example "例 7.2（可表示关系的例子）"
    证明“$x$ 整除 $y$”这个关系在 $\mathrm{KN}$ 中可表示。

??? note "解答"
    取 $A(x,y):=\exists z\,(x\cdot z=y)$。若 $x$ 整除 $y$，取 $z=\overline{y/x}$，由乘法的可表示性与 (N6) 可算出 $x\cdot\overline{y/x}=\overline{y}$，故 $\mathrm{KN}\vdash A(\overline{x},\overline{y})$。

    若不整除，则对每个具体的 $z$，$\mathrm{KN}\vdash x\cdot\overline{z}\neq\overline{y}$；再用 (N7) 对这些情形作统一处理（对 $z$ 归纳，说明“小于等于某个界的所有 $z$ 都不行”），即得 $\mathrm{KN}\vdash\neg A(\overline{x},\overline{y})$。$\square$

## 习题

1. 用 (N3)(N4) 证明 $\mathrm{KN}\vdash\overline{2}+\overline{2}=\overline{4}$。
2. 说明为什么“$x$ 是素数”这个关系是原始递归的，并写出它的特征函数的一个构造思路。
3. 证明：若 $f$ 是原始递归函数，则 $\{(\vec n,m):f(\vec n)=m\}$ 是递归关系。
4. 解释为什么 Gödel 编码选用“素数幂”而不是简单的二进制拼接。

??? note "习题答案"
    **1.** 由 (N4)：$\overline{2}+S\overline{1}=S(\overline{2}+\overline{1})$；再用一次 (N4)：$\overline{2}+S\mathbf{0}=S(\overline{2}+\mathbf{0})$；由 (N3)：$\overline{2}+\mathbf{0}=\overline{2}$。逐层回代得 $\overline{2}+\overline{2}=S(S\overline{2})=\overline{4}$，中间每步都用等词替换定理。

    **2.** $x$ 是素数当且仅当 $x>1$ 且对一切 $y\le x$，若 $y$ 整除 $x$ 则 $y=1$ 或 $y=x$。这里唯一的量词是“对一切 $y\le x$”，它是有限循环，可以用原始递归写成“检查 $y=0,1,\dots,x$ 的结果之积”。故特征函数由复合与原始递归即可定义，无需 μ 算子。

    **3.** 定义 $\chi(\vec n,m)=1$ 当 $f(\vec n)=m$，否则 $0$。由于 $f$ 原始递归，差 $|f(\vec n)-m|$ 也是原始递归的（减法可用原始递归定义），而 $\chi$ 等于“$|f(\vec n)-m|$ 是否等于 $0$”，可由原始递归的判定函数复合得到。故该关系是递归的（甚至是原始递归的）。

    **4.** 因为算术基本定理保证素因子分解唯一，编码才是可逆的：给定 $n$ 能唯一恢复符号串。若改用二进制拼接，不同长度的串可能给出同一个数（例如把编号直接连写会丢失分段信息），除非另加分隔符与长度前缀，那样反而更繁琐。素数幂编码还有一个好处：公式序列的编码关于下标是“可投影”的，第 $i$ 项可以直接从 $n$ 的分解中读出。

## 相关页面

- 前置：[谓词演算](predicate.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[不完备性定理](incompleteness.md)、[命题演算](propositional.md)（$\mathrm{K}_=$ 的命题部分）
- 本区目录：[数理逻辑](index.md)
- 计算视角：[递归式与主定理](../../algo/recurrences.md)（递归定义的算法含义）、[NP 完全性](../../misc/np.md)（可计算性与复杂性的界线）
- 附录：[术语表（中英对照）](../../appendix/glossary.md)

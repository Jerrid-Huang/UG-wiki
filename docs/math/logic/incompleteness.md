# 不完备性定理

在[形式算术与递归函数](formal-arithmetic.md) 把语法算术化、[递归论：递归函数与可计算性](recursion-theory.md) 给出可计算性刻画之后，本页把“$A$ 在 $\mathrm{KN}$ 中可证”写成算术公式，用对角线引理构造自指句，再证明 Gödel 第一、第二不完备性定理与 Gödel–Rosser 定理，并讨论不可判定性与 Tarski 不可定义性。它处在“形式化—算术化—界限”链条的末端：$\mathrm{KN}$ 不完备，且不能在自身内部证明自身的一致性。

!!! tip "前置与后续"
    前置：[形式算术与递归函数](formal-arithmetic.md)（可表示性、Gödel 编码与唯一读法引理）、[递归论：递归函数与可计算性](recursion-theory.md)（递归可枚举集、算术层级、停机问题与 Church 论题）、[谓词演算](predicate.md)（$\mathrm{K}$ 的可靠性）、[命题演算](propositional.md)（反证律）。后续：本页是阅读顺序的终点，无后续知识点页面。

本页与[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md) 分工：可表示性的完整证明、Gödel 编码与语法集的递归性在前者，递归可枚举集、算术层级与 Turing 机的完整讨论在后者；本页只复述所需结论并交叉引用，完整展开自指构造与各个界限定理。

## 1. 可证性谓词与对角线引理

要把元语言的“$A$ 可证”变成 $\mathrm{KN}$ 的公式，需要证明关系可表示；要让公式谈论自身，需要替换函数可表示。本页沿用[谓词演算](predicate.md) 定义 1.2 的缩写与[形式算术与递归函数](formal-arithmetic.md) 定义 2.1 的数字记号 $\overline n$。

!!! abstract "定义 1.1（证明谓词与基本概念）"
    由唯一读法引理与 $\mathrm{KN}$ 的递归性（[形式算术与递归函数](formal-arithmetic.md) 定理 6.1、6.3），关系“$x$ 是末项为 $y$ 的证明的 Gödel 数”是递归的。取它在 $\mathrm{KN}$ 中的表示公式 $\mathrm{Prf}(x,y)$，并定义**可证性谓词**

    $$\mathrm{Prov}(y):=\exists x\,\mathrm{Prf}(x,y).$$

    于是 $\mathrm{Prov}(\ulcorner A\urcorner)$ 是“$A$ 在 $\mathrm{KN}$ 中可证”在 $\mathrm{KN}$ 内部的翻译。记元语言函数 $\mathrm{sub}(m,n)$ 为：当 $m=\ulcorner C\urcorner$ 且 $C$ 的自由变元只有 $x$ 时，$\mathrm{sub}(m,n)=\ulcorner C(\overline n)\urcorner$；它是[形式算术与递归函数](formal-arithmetic.md) 定理 6.3 的替换函数的特例，在 $\mathrm{KN}$ 中的表示公式记作 $\mathrm{Sub}(x,y,z)$。

    对形式系统 $T$（下文取 $T=\mathrm{KN}$ 或 $\mathrm{KN}$ 的扩张），称 $T$ **一致**，若不存在公式 $C$ 使 $T\vdash C$ 且 $T\vdash\neg C$；称 $T$ **$\omega$-一致**（$\omega$-consistent），若不存在只含自由变元 $x$ 的公式 $A(x)$ 使 $T\vdash\exists xA(x)$ 且对每个 $n$ 都有 $T\vdash\neg A(\overline n)$。称 $T$ **不完备**（incomplete），若存在闭式 $A$ 使 $T\nvdash A$ 且 $T\nvdash\neg A$。

下面的三条**可导出性条件**（derivability conditions）是证明第二不完备性定理的输入。

!!! abstract "命题 1.2（可导出性条件）"
    定义 1.1 的 $\mathrm{Prov}$ 满足：
    1. (D1) 若 $\mathrm{KN}\vdash A$，则 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\urcorner)$；
    2. (D2) $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\to B\urcorner)\to\bigl(\mathrm{Prov}(\ulcorner A\urcorner)\to\mathrm{Prov}(\ulcorner B\urcorner)\bigr)$；
    3. (D3) $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\urcorner)\to\mathrm{Prov}(\ulcorner\mathrm{Prov}(\ulcorner A\urcorner)\urcorner)$。

??? note "证明"
    **要证**：D1 是元语言的蕴含，D2、D3 是 $\mathrm{KN}$ 内的定理。

    **已知**：定义 1.1；[形式算术与递归函数](formal-arithmetic.md) 定理 5.1（递归关系可表示）、定理 6.3；[递归论：递归函数与可计算性](recursion-theory.md) 定义 4.3（算术层级）；公理模式 (N7)。

    **第一步（D1）**：设 $\mathrm{KN}\vdash A$，取其一个证明的 Gödel 数 $n$。关系 $\mathrm{Prf}(n,\ulcorner A\urcorner)$ 为真，由 $\mathrm{Prf}$ 可表示得 $\mathrm{KN}\vdash\mathrm{Prf}(\overline n,\ulcorner A\urcorner)$，再用存在概括得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\urcorner)$。

    **第二步（D2）**：给 $A\to B$ 与 $A$ 的证明，把它们首尾相接，并在末尾用 MP 写出 $B$，得到 $B$ 的证明。这一拼接函数递归，故可表示：$\mathrm{KN}\vdash\mathrm{Prf}(x,\ulcorner A\to B\urcorner)\land\mathrm{Prf}(y,\ulcorner A\urcorner)\to\mathrm{Prov}(\ulcorner B\urcorner)$。利用经典逻辑把两个存在假定合并后使用这个蕴含，即得 D2。

    **第三步（D3）**：$\mathrm{Prov}$ 有形状 $\exists x\,\mathrm{Prf}(x,y)$，因而是 $\Sigma_1$ 公式。对 $\Sigma_1$ 闭式的构造归纳证明形式化的 $\Sigma_1$ 完全性 $\sigma\to\mathrm{Prov}(\ulcorner\sigma\urcorner)$：原子情形用 $\mathrm{Prf}$ 的表示性取出具体证明码，存在量词步用存在概括，有界量词步用 (N7) 对有界搜索归纳；取 $\sigma:=\mathrm{Prov}(\ulcorner A\urcorner)$ 即得 D3。

    **结论**：D1–D3 成立。$\square$

!!! abstract "定理 1.3（对角线引理）"
    对任意只含自由变元 $x$ 的公式 $A(x)$，存在闭式 $B$ 使 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。

??? note "证明"
    **要证**：构造闭式 $B$ 使 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。

    **已知**：定义 1.1 的 $\mathrm{Sub}$；[形式算术与递归函数](formal-arithmetic.md) 定理 5.1、定理 6.3。

    **第一步（构造自指公式）**：令 $\Theta(x):=\exists z\bigl(\mathrm{Sub}(x,x,z)\land A(z)\bigr)$，记 $a=\ulcorner\Theta(x)\urcorner$，取 $B:=\Theta(\overline a)$。则 $B$ 是闭式，且由 $\mathrm{sub}$ 的定义有 $\ulcorner B\urcorner=\mathrm{sub}(a,a)$。

    **第二步（消去 $\mathrm{Sub}$）**：由 $\mathrm{Sub}$ 可表示，$\mathrm{KN}\vdash\forall z\bigl(\mathrm{Sub}(\overline a,\overline a,z)\leftrightarrow z=\overline{\ulcorner B\urcorner}\bigr)$；于是 $\Theta(\overline a)$ 与 $A(\overline{\ulcorner B\urcorner})$ 可证等价，即 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。

    **结论**：这样的闭式 $B$ 存在。$\square$

注意定理给出的是**可证等价** $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$，不是 $B$ 与 $A(\ulcorner B\urcorner)$ 字面相同。

## 2. Gödel 第一不完备性定理

取 $A(x):=\neg\mathrm{Prov}(x)$，由定理 1.3 得到断言“我不可证”的闭式。

!!! abstract "定理 2.1（Gödel 第一不完备性定理）"
    设 $\mathrm{KN}$ 一致。对定理 1.3 给出的闭式 $G$（满足 $\mathrm{KN}\vdash G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$）：
    1. $\mathrm{KN}\nvdash G$；
    2. 若 $\mathrm{KN}$ 还 $\omega$-一致，则 $\mathrm{KN}\nvdash\neg G$。

??? note "证明"
    **要证**：在一致假设下 $\mathrm{KN}\nvdash G$；在 $\omega$-一致假设下 $\mathrm{KN}\nvdash\neg G$。

    **已知**：定理 1.3 的 $G$；命题 1.2 的 D1；$\mathrm{Prf}$ 的可表示性；定义 1.1 的 $\omega$-一致。

    **第一步（排除 $G$）**：若 $\mathrm{KN}\vdash G$，由等价式得 $\mathrm{KN}\vdash\neg\mathrm{Prov}(\ulcorner G\urcorner)$，而 D1 给出 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)$；两者使 $\mathrm{KN}$ 不一致，与假设矛盾，故 (1)。

    **第二步（排除 $\neg G$）**：设 $\mathrm{KN}$ $\omega$-一致且 $\mathrm{KN}\vdash\neg G$。由等价式与经典逻辑得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)$，即 $\mathrm{KN}\vdash\exists x\,\mathrm{Prf}(x,\ulcorner G\urcorner)$。另一方面 (1) 给出 $\mathrm{KN}\nvdash G$，故每个 $n$ 都不是 $G$ 的证明的编号；由 $\mathrm{Prf}$ 的可表示性，对每个 $n$ 有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline n,\ulcorner G\urcorner)$。取 $A(x):=\mathrm{Prf}(x,\ulcorner G\urcorner)$，这与 $\omega$-一致的定义冲突，故 (2)。

    **结论**：两结论成立。$\square$

因此当 $\mathrm{KN}$ $\omega$-一致时，$G$ 与 $\neg G$ 均不可证，$\mathrm{KN}$ 不完备；把 $\omega$-一致减弱为一致正是下一节的 Rosser 技巧。

## 3. Gödel–Rosser 定理与第二不完备性定理

Gödel–Rosser 句把“更小的证明编号”写进公式，使排除 $R$ 与 $\neg R$ 都只用到一致性；第二定理则把命题 1.2 用于定理 2.1 的 Gödel 句。

称 $T$ 是 $\mathrm{KN}$ 的**递归扩张**，若 $T$ 与 $\mathrm{KN}$ 同语言、包含 $\mathrm{KN}$ 的公理，且其公理集的 Gödel 数集是递归集（[递归论：递归函数与可计算性](recursion-theory.md) 定义 2.1）。与[形式算术与递归函数](formal-arithmetic.md) 定理 6.3 的论证相同，$T$ 的证明关系也是递归的；记它的表示公式为 $\mathrm{Prf}_T(x,y)$，并记 $y\le x$ 为 $\exists z\,(y+z=x)$ 的缩写。

!!! abstract "定理 3.1（Gödel–Rosser 定理）"
    设 $T$ 是 $\mathrm{KN}$ 的一致递归扩张。则存在闭式 $R$ 满足

    $$T\vdash R\leftrightarrow\forall x\Bigl(\mathrm{Prf}_T(x,\ulcorner R\urcorner)\to\exists y\bigl(y\le x\land\mathrm{Prf}_T(y,\ulcorner\neg R\urcorner)\bigr)\Bigr),$$

    且 $T\nvdash R$、$T\nvdash\neg R$。特别地，若 $\mathrm{KN}$ 一致，取 $T=\mathrm{KN}$，得 $\mathrm{KN}$ 不完备。

??? note "证明"
    **要证**：上述 $R$ 与 $\neg R$ 在 $T$ 中均不可证。

    **已知**：$T$ 的证明关系递归，故由[形式算术与递归函数](formal-arithmetic.md) 定理 5.1 可表示；定理 1.3（对角线引理）；$T$ 一致。

    **第一步（构造 $R$）**：由 $T$ 的公理集递归，$\mathrm{Prf}_T$ 可表示。把“$x$ 是 $R$ 的证明”“$y$ 是 $\neg R$ 的证明”借助 $\mathrm{Sub}$ 与否定编码函数写成关于 $R$ 的 Gödel 数的公式（否定编码函数可由唯一读法引理能行计算，故可表示），再用定理 1.3 的对角构造取闭式 $R$ 满足上面的等价式。

    **第二步（排除 $T\vdash R$）**：若 $T\vdash R$，取 $R$ 的一个 $T$-证明编号 $m$。由等价式与 $\mathrm{Prf}_T$ 的可表示性得 $T\vdash\exists y\le\overline m\,\mathrm{Prf}_T(y,\ulcorner\neg R\urcorner)$。由一致性 $T\nvdash\neg R$，故对每个 $n\le m$ 有 $T\vdash\neg\mathrm{Prf}_T(\overline n,\ulcorner\neg R\urcorner)$；有限多个合起来反驳上述存在式，矛盾。

    **第三步（排除 $T\vdash\neg R$）**：若 $T\vdash\neg R$，取 $\neg R$ 的 $T$-证明编号 $m$。由等价式取否定得 $T\vdash\exists x\bigl(\mathrm{Prf}_T(x,\ulcorner R\urcorner)\land\forall y\le x\,\neg\mathrm{Prf}_T(y,\ulcorner\neg R\urcorner)\bigr)$。若 $x\ge m$，则第二个合取项与 $T\vdash\mathrm{Prf}_T(\overline m,\ulcorner\neg R\urcorner)$ 冲突；若 $x<m$，一致性给出 $T\nvdash R$，故对每个 $n<m$ 有 $T\vdash\neg\mathrm{Prf}_T(\overline n,\ulcorner R\urcorner)$，有限多个合起来排除这种 $x$。两种情形都矛盾，故 $T\nvdash\neg R$。

    **结论**：$R$ 与 $\neg R$ 均不可证。$\square$

Rosser 技巧的关键是把“$R$ 的每个证明都伴随一个更小的 $\neg R$ 证明”写进句子：验证时只需检查有限多个编号，故不必要求 $\omega$-一致。

!!! abstract "定理 3.2（Gödel 第二不完备性定理）"
    设 $\mathrm{KN}$ 一致，记 $\bot:=\overline 0=\overline 1$，$\mathrm{Con}(\mathrm{KN}):=\neg\mathrm{Prov}(\ulcorner\bot\urcorner)$。则 $\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$。

??? note "证明"
    **要证**：$\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$。

    **已知**：定理 2.1 的 $G$；命题 1.2 的 D1–D3；定义 1.1。

    **第一步（由 $G$ 的不可证性得到一致性蕴含）**：记 $P:=\mathrm{Prov}(\ulcorner G\urcorner)$。由 $G\leftrightarrow\neg P$ 得 $\mathrm{KN}\vdash P\to\neg G$；对它用 D1 得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner P\to\neg G\urcorner)$，再用 D2 得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner P\urcorner)\to\mathrm{Prov}(\ulcorner\neg G\urcorner)$，又由 D3（取 $A:=G$）得 $\mathrm{KN}\vdash P\to\mathrm{Prov}(\ulcorner P\urcorner)$，故 $\mathrm{KN}\vdash P\to\mathrm{Prov}(\ulcorner\neg G\urcorner)$。

    **第二步（把 $\neg G$ 与矛盾连接）**：$\mathrm{KN}\vdash G\to(\neg G\to\bot)$，故由 D1、D2 得 $\mathrm{KN}\vdash P\to\bigl(\mathrm{Prov}(\ulcorner\neg G\urcorner)\to\mathrm{Prov}(\ulcorner\bot\urcorner)\bigr)$；与第一步合起来，$\mathrm{KN}\vdash P\to\mathrm{Prov}(\ulcorner\bot\urcorner)$。

    **第三步（取逆否）**：由上一步得 $\mathrm{KN}\vdash\mathrm{Con}(\mathrm{KN})\to\neg P$；与 $G\leftrightarrow\neg P$ 合起来得 $\mathrm{KN}\vdash\mathrm{Con}(\mathrm{KN})\to G$。若又有 $\mathrm{KN}\vdash\mathrm{Con}(\mathrm{KN})$，由 MP 得 $\mathrm{KN}\vdash G$，与定理 2.1(1)（只需一致性）矛盾。

    **结论**：故 $\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$。$\square$

这一结论的直观含义是：$\mathrm{KN}$ 不能在自身内部证明自身的一致性。

## 4. Church 论题与不可判定性

下面把“$A$ 是否为 $\mathrm{KN}$ 的定理”看成判定问题。回忆（[递归论：递归函数与可计算性](recursion-theory.md) 定义 4.1）：$S\subseteq\mathbb{N}$ 是**递归可枚举集**（recursively enumerable, r.e.），若存在递归关系 $R$ 使 $S=\{n:\exists y\,R(n,y)\}$。

!!! abstract "定理 4.1（$\mathrm{Th}(\mathrm{KN})$ 的不可判定性）"
    设 $\mathrm{KN}$ 一致。集合 $\mathrm{Th}(\mathrm{KN})=\{\ulcorner A\urcorner:A\text{ 是闭式且 }\mathrm{KN}\vdash A\}$ 是递归可枚举集，但不可判定：不存在算法判定一个给定的闭式是否为 $\mathrm{KN}$ 的定理。

??? note "证明"
    **要证**：$\mathrm{Th}(\mathrm{KN})$ 是 r.e. 集，且不存在判定它的算法。

    **已知**：定义 1.1；定理 3.1；[形式算术与递归函数](formal-arithmetic.md) 定理 6.1、6.3；[递归论：递归函数与可计算性](recursion-theory.md) 定义 2.1、4.1。

    **第一步（r.e.）**：$\mathrm{Th}(\mathrm{KN})=\{y:\exists x\,\mathrm{Prf}(x,y)\text{ 且 }y\text{ 是闭式的编码}\}$；闭式的编码集与 $\mathrm{Prf}$ 都递归，故它是 r.e. 集。

    **第二步（反设可判定）**：设存在判定 $\mathrm{Th}(\mathrm{KN})$ 的算法。把 $\mathrm{KN}$ 的闭式能行地排成 $A_0,A_1,\dots$，递推定义有限集 $S_0=\varnothing$：若 $\mathrm{KN}\vdash(\bigwedge S_n)\to A_n$，令 $S_{n+1}=S_n\cup\{A_n\}$，否则令 $S_{n+1}=S_n\cup\{\neg A_n\}$（$\bigwedge S_n$ 表示 $S_n$ 中公式的合取，$S_n=\varnothing$ 时约定为 $\overline 0=\overline 0$）。每一步都能用假设的判定算法决定。令 $T$ 为公理集取 $\mathrm{KN}$ 的公理连同 $\bigcup_n S_n$ 的系统。

    **第三步（$T$ 一致且判定每个闭式）**：对 $n$ 归纳，$\mathrm{KN}\cup S_n$ 一致（基例由设 $\mathrm{KN}$ 一致）：加入 $A_n$ 时由 $\mathrm{KN}\cup S_n\vdash A_n$ 保持一致；加入 $\neg A_n$ 时由 $\mathrm{KN}\cup S_n\nvdash A_n$ 知加入后仍一致。$T$ 的每个有限证明只用有限多个 $S_n$ 中的公式，故 $T$ 一致；每个闭式 $A_n$ 与 $\neg A_n$ 恰有一个在 $S_{n+1}$ 中，故 $T$ 证明每个闭式或其否定。额外公理由递推过程决定，故 $T$ 的公理集递归；于是定理 3.1 给出闭式 $R$ 使 $T\nvdash R$ 且 $T\nvdash\neg R$，矛盾。

    **结论**：这样的判定算法不存在。$\square$

**Church 论题**（Church thesis）把能行可计算与递归函数等同起来：一个函数能行可计算当且仅当它是递归函数；它是把直观概念与形式定义对应的约定，完整陈述与归约的定义见[递归论：递归函数与可计算性](recursion-theory.md) 的 Church 论题与定义 6.1。定理 4.1 的“不存在算法”正是在这一论题下理解的；相比之下，命题演算的重言式可借真值表在有限步判定，不可判定性是在量词进入形式语言后才出现的。

## 5. 算术层级与 Tarski 不可定义性定理

递归可枚举集与算术层级的完整定义见[递归论：递归函数与可计算性](recursion-theory.md) 定义 4.1、4.3；本页只使用算术集的定义与 $\mathrm{KN}$ 的可靠性。记 $\mathbb{N}=(\mathbb{N},0,S,+,\cdot)$ 为 $\mathrm{KN}$ 的标准模型，闭式 $A$ 在 $\mathbb{N}$ 中的真值记作 $|A|_{\mathbb{N}}\in\{0,1\}$。

!!! abstract "定义 5.1（算术集）"
    集合 $S\subseteq\mathbb{N}$ 称为**算术集**（arithmetically definable set），若存在只含自由变元 $x$ 的 $\mathrm{KN}$ 公式 $p(x)$ 使对每个 $n$ 都有 $n\in S\iff|p(\overline n)|_{\mathbb{N}}=1$。

全体算术集按量词前缀的形状分层，构成算术层级（arithmetical hierarchy）；完整定义见[递归论：递归函数与可计算性](recursion-theory.md) 定义 4.1、4.3。

!!! abstract "命题 5.2（$\mathrm{KN}$ 在标准模型中可靠）"
    对每个闭式 $A$，若 $\mathrm{KN}\vdash A$，则 $|A|_{\mathbb{N}}=1$。

??? note "证明"
    **要证**：每个 $\mathrm{KN}$ 的闭式定理在 $\mathbb{N}$ 中为真。

    **已知**：[谓词演算](predicate.md) 定理 5.1（$\mathrm{K}$ 的可靠性）；[形式算术与递归函数](formal-arithmetic.md) 定义 2.1（$\mathrm{KN}$ 与标准模型）；MP、Gen。

    **第一步（公理）**：逻辑公理与等词公理在 $\mathbb{N}$ 中有效；算术公理 (N1)–(N6) 是自然数的真性质，(N7) 是归纳模式，在标准模型中任何公式定义的子集都满足归纳。故所有公理为真。

    **第二步（推理规则）**：MP 保持真；Gen 把对所有赋值都真的公式变为仍真的全称式。对证明长度归纳即得每个定理为真。

    **结论**：$\mathrm{KN}$ 在标准模型中可靠。$\square$

!!! abstract "定理 5.3（Tarski 不可定义性定理）"
    记 $\mathrm{TR}=\{\ulcorner A\urcorner:A\text{ 是 }\mathrm{KN}\text{ 的闭式且 }|A|_{\mathbb{N}}=1\}$。则 $\mathrm{TR}$ 不是算术集：不存在只含自由变元 $x$ 的 $\mathrm{KN}$ 公式 $p(x)$ 使对每个 $n$ 都有 $n\in\mathrm{TR}\iff|p(\overline n)|_{\mathbb{N}}=1$。

??? note "证明"
    **要证**：不存在这样的 $p(x)$。

    **已知**：定义 5.1；定理 1.3；命题 5.2。

    **第一步（反设）**：设 $p(x)$ 定义 $\mathrm{TR}$。把定理 1.3 用于公式 $\neg p(x)$，得闭式 $C$ 使 $\mathrm{KN}\vdash C\leftrightarrow\neg p(\ulcorner C\urcorner)$。

    **第二步（在标准模型中比较真值）**：由命题 5.2，$C$ 与 $\neg p(\ulcorner C\urcorner)$ 在 $\mathbb{N}$ 中同值，故 $|C|_{\mathbb{N}}=1\iff|p(\ulcorner C\urcorner)|_{\mathbb{N}}=0$。另一方面，$p$ 定义 $\mathrm{TR}$ 且 $C$ 是闭式，故 $|C|_{\mathbb{N}}=1\iff\ulcorner C\urcorner\in\mathrm{TR}\iff|p(\ulcorner C\urcorner)|_{\mathbb{N}}=1$。

    **结论**：两式矛盾，故 $\mathrm{TR}$ 不是算术集。$\square$

于是可证语句集 $\mathrm{Th}(\mathrm{KN})$ 是递归可枚举集（定理 4.1），而真语句集 $\mathrm{TR}$ 不是算术集（定理 5.3）：真与可证之间的缺口越过整个算术层级。

## 例题

!!! example "例 6.1（停机问题归约到 $\mathrm{Th}(\mathrm{KN})$）"
    说明停机集 $K=\{e:\text{第 }e\text{ 台 Turing 机在输入 }e\text{ 上停机}\}$ 可归约到 $\mathrm{Th}(\mathrm{KN})$。

??? note "解答"
    给定 $e$，能行地写出闭式 $H_e:=\exists s\,R(\overline e,s)$，其中 $R(e,s)$ 表示“第 $e$ 台机器在输入 $e$ 上 $s$ 步内停机”这一递归关系；以下把它在 $\mathrm{KN}$ 中的表示公式也记作 $R$。若 $e\in K$，取停机步数 $s$，由递归关系的可表示性（[形式算术与递归函数](formal-arithmetic.md) 定理 5.1）得 $\mathrm{KN}\vdash R(\overline e,\overline s)$，故 $\mathrm{KN}\vdash H_e$。若 $\mathrm{KN}\vdash H_e$，由命题 5.2 知 $H_e$ 在标准模型中为真，故 $e\in K$。因此 $e\in K\iff\mathrm{KN}\vdash H_e$；若存在判定 $\mathrm{Th}(\mathrm{KN})$ 的算法，复合上可计算的 $e\mapsto\ulcorner H_e\urcorner$ 就得到停机问题的判定算法，与[递归论：递归函数与可计算性](recursion-theory.md) 定理 5.2 矛盾。$\square$

!!! example "例 6.2（Gödel 句为真却不可证）"
    设 $\mathrm{KN}$ 一致，取定理 2.1 的 Gödel 句 $G$。说明它在标准模型中为真，并指出它不是说谎者悖论。

??? note "解答"
    由定理 2.1(1)，$\mathrm{KN}\nvdash G$，故不存在 $G$ 的证明，标准模型中 $\neg\mathrm{Prov}(\ulcorner G\urcorner)$ 为真；再由定理 1.3 的等价式与命题 5.2，$G$ 在标准模型中为真而不可证。它与说谎者句 $L\leftrightarrow\neg L$ 不同：$G$ 写的是 $G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$，其中“可证”是对象语言内的谓词，与“真”不是同一个概念。$G$ 真而不可证，正是不完备的体现。$\square$

## 习题

1. 写出定理 1.3 对 $A(x):=\neg\mathrm{Prov}(x)$ 的对角构造，并说明 $G$ 与 $\neg\mathrm{Prov}(\ulcorner G\urcorner)$ 的关系。
2. 设 $\mathrm{KN}$ 一致，验证系统 $T$（在 $\mathrm{KN}$ 上加公理 $\neg\mathrm{Con}(\mathrm{KN})$）一致但 $\omega$-不一致。
3. 说明 Gödel 第一不完备性定理的原始证明为何需要 $\omega$-一致，而 Gödel–Rosser 定理为何只需一致。

??? note "习题答案"
    **1.** 令 $\Theta(x):=\exists z\bigl(\mathrm{Sub}(x,x,z)\land\neg\mathrm{Prov}(z)\bigr)$，$a=\ulcorner\Theta(x)\urcorner$，则 $G=\Theta(\overline a)$；由定理 1.3 的构造，$\ulcorner G\urcorner=\mathrm{sub}(a,a)$，故 $\mathrm{KN}\vdash G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$。$G$ 中的数字是 $\overline a$，而 $\neg\mathrm{Prov}(\ulcorner G\urcorner)$ 中的数字是 $\overline{\ulcorner G\urcorner}$；两者不同，只是可证等价。$\square$

    **2.** 由定理 3.2，$\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$，故 $T$ 一致：否则 $T\vdash\bot$，由演绎定理 $\mathrm{KN}\vdash\neg\neg\mathrm{Con}(\mathrm{KN})$，从而 $\mathrm{KN}\vdash\mathrm{Con}(\mathrm{KN})$，矛盾。但 $T\vdash\neg\mathrm{Con}(\mathrm{KN})$，即 $T\vdash\exists x\,\mathrm{Prf}(x,\ulcorner\bot\urcorner)$；对每个标准 $n$，由 $\mathrm{KN}$ 一致知 $n$ 不是矛盾的证明，由 $\mathrm{Prf}$ 的可表示性，$\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline n,\ulcorner\bot\urcorner)$，从而 $T$ 亦然。取 $A(x):=\mathrm{Prf}(x,\ulcorner\bot\urcorner)$，这正是 $\omega$-不一致。$\square$

    **3.** 第一定理证明 $\mathrm{KN}\nvdash G$ 只用一致性；排除 $\neg G$ 时，要从 $\mathrm{KN}\vdash\neg G$ 得 $\mathrm{KN}\vdash\exists x\,\mathrm{Prf}(x,\ulcorner G\urcorner)$，同时由 $\mathrm{KN}\nvdash G$ 得对每个具体 $n$ 有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline n,\ulcorner G\urcorner)$，这正是 $\omega$-不一致的形态（取 $A(x):=\mathrm{Prf}(x,\ulcorner G\urcorner)$），故需 $\omega$-一致。Rosser 句把“更小的证明编号”写进句子，使两个方向都归结为有限个具体编号的核对，因而只需一致性。$\square$

## 相关页面

- 前置：[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[谓词演算](predicate.md)、[命题演算](propositional.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：无（本页是阅读顺序的终点）
- 本区目录：[数理逻辑](index.md)
- 计算视角：[NP 完全性](../../cs/algo/topics/np.md)（可判定性、归约与判定问题）、[递归式与主定理](../../cs/algo/recurrences.md)（递归定义的复杂度）、[字符串匹配](../../cs/algo/topics/string.md)（可判定问题的算法实例）
- 附录：[术语表（中英对照）](../../appendix/glossary.md)、[学习路线图](../../appendix/roadmap.md)
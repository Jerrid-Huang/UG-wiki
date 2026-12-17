# 不完备性定理

前三章把“证明”完全形式化了：$\mathrm{KN}$ 的定理可以被机械枚举，证明可以被机械检查。本章问一个反向的问题——这套形式系统能否证明一切算术真理？答案是否定的。Gödel 用一条自指的句子造出“我不可证”，从而证明任何足够强的形式算术都不完备；Church 与 Turing 则把这一结论翻译成“不存在判定算法”。本页给出这两条主线的准确陈述与证明骨架。

!!! tip "前置与后续"
    前置：[形式算术与递归函数](formal-arithmetic.md)（可表示性、Gödel 编码、唯一读法引理）、[谓词演算](predicate.md)（可靠性与完全性）、[命题演算](propositional.md)（反证律）。后续：可计算性与复杂性的边界 [NP 完全性](../../misc/np.md)、[递归式与主定理](../../algo/recurrences.md)；哲学讨论见 [术语表](../../appendix/glossary.md) 中的“可计算性”。

## 1. 可证性谓词与对角线引理

### 1.1 把“可证”变成公式

!!! abstract "定义 1.1（证明谓词与可证性谓词）"
    由唯一读法引理，“$m$ 是公式 $A$ 的一个证明的 Gödel 数”是原始递归关系。取它在 $\mathrm{KN}$ 中的表示公式 $\mathrm{Prf}(x,y)$。定义**可证性谓词**

    $$\mathrm{Prov}(y):=\exists x\,\mathrm{Prf}(x,y).$$

    于是 $\mathrm{Prov}(\ulcorner A\urcorner)$ 就是“$A$ 在 $\mathrm{KN}$ 中可证”这句话在 $\mathrm{KN}$ 内部的翻译。称 $\mathrm{KN}$ **$\omega$-一致**（$\omega$-consistent），若不存在公式 $A(x)$ 使 $\mathrm{KN}\vdash\exists xA(x)$ 且对每个 $n$ 都有 $\mathrm{KN}\vdash\neg A(\overline{n})$。

$\mathrm{Prov}$ 有三条关键性质，它们都可以由 $\mathrm{Prf}$ 的可表示性与归纳模式推出：

1. **（D1）** 若 $\mathrm{KN}\vdash A$，则 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\urcorner)$——把这个具体证明的 Gödel 数算出来即可；
2. **（D2）** $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\to B\urcorner)\to\bigl(\mathrm{Prov}(\ulcorner A\urcorner)\to\mathrm{Prov}(\ulcorner B\urcorner)\bigr)$——把两个证明拼接起来，这一步要在 $\mathrm{KN}$ 内部做归纳；
3. **（D3）** $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner A\urcorner)\to\mathrm{Prov}(\ulcorner\mathrm{Prov}(\ulcorner A\urcorner)\urcorner)$——因为“$x$ 是 $A$ 的证明”本身是可判定的，其证明可以统一地造出来。

$\omega$-一致性比一致性更强：它排除“系统一致地否认每个具体的反例，却又断言存在反例”这种情形。第一不完备性定理的原始版本需要它，第 3 节的 Rosser 改进则不再需要。

这三条性质在文献中通常称为**可导出性条件**（derivability conditions，通常记作 D1、D2、D3）：D1 是“可证者其可证性可证”，D2 是“可证性对 MP 封闭”，D3 是“可证性本身可证”。第二不完备性定理的证明只需要它们，因此也适用于任何满足 D1–D3 的系统。

### 1.2 对角线引理

!!! abstract "定理 1.1（对角线引理）"
    对任意只含一个自由变元 $x$ 的公式 $A(x)$，存在闭式 $B$ 使 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。

??? note "证明"
    **要证**：对给定的单变元公式 $A(x)$，构造闭式 $B$ 使 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。

    把公式 $A(x)$ 的 Gödel 数记为 $a=\ulcorner A(x)\urcorner$，并考虑代入函数 $\mathrm{sub}(m,n)$：它的值是“把数字 $\overline n$ 代入 Gödel 数为 $m$ 的公式的自由变元所得公式的 Gödel 数”。$\mathrm{sub}$ 是原始递归的：只需分解 $m$ 找出自由变元的位置，再按符号逐个重写，最后重新编码。

    由 [形式算术与递归函数](formal-arithmetic.md) 的定理 5.1（递归函数的可表示性），$\mathrm{sub}$ 在 $\mathrm{KN}$ 中有表示公式，特别地存在公式 $\mathrm{Sub}(x,y,z)$ 使 $\mathrm{KN}\vdash\mathrm{Sub}(\overline m,\overline n,z)\leftrightarrow z=\overline{\mathrm{sub}(m,n)}$。

    现在取 $B:=A\bigl(\mathrm{sub}(a,a)\bigr)$，即把数字 $\overline a$ 代入 $A(x)$ 后得到的闭式。注意 $\mathrm{sub}(a,a)$ 恰好就是 $\ulcorner B\urcorner$ 的值：因为 $A$ 的 Gödel 数是 $a$，代入的正是 $\overline a$。于是由 $\mathrm{sub}$ 的可表示性，$\mathrm{KN}\vdash\overline{\mathrm{sub}(a,a)}=\ulcorner B\urcorner$，再用等词替换定理即得 $\mathrm{KN}\vdash B\leftrightarrow A(\ulcorner B\urcorner)$。$\square$

这条引理是整章的技术核心。它的作用是把“关于 $B$ 的话”变成“$B$ 本身”：只要你能写出一条对 Gödel 数作判断的公式 $A(x)$，就一定存在闭式 $B$，使 $B$ 断言“我的 Gödel 数满足 $A$”。自指之所以可能，完全依靠 §3.6 的编码与 §3.5 的可表示性。

要强调：这是一条**可证等价**，而不是“$B$ 恰好就是 $A(\ulcorner B\urcorner)$”。$B$ 与 $A(\ulcorner B\urcorner)$ 是两个不同的公式（前者短，后者含巨大的数字），只是 $\mathrm{KN}$ 能证明它们同真同假。正是这一点使自指不产生语法矛盾。

## 2. Gödel 第一不完备性定理

!!! abstract "定理 2.1（Gödel 第一不完备性定理）"
    设 $\mathrm{N}$ 是 $\mathrm{KN}$ 的算术公理集。则 (i) 若 $\mathrm{N}$ 无矛盾，则 $\mathrm{N}\nvdash G$；(ii) 若 $\mathrm{N}$ $\omega$-无矛盾，则 $\mathrm{N}\nvdash\neg G$。特别地，若 $\mathrm{N}$ 是 $\omega$-无矛盾的，则 $G$ 是 $\mathrm{N}$ 的不可判定闭式：$\mathrm{KN}\nvdash G$ 且 $\mathrm{KN}\nvdash\neg G$。

??? note "证明"
    **要证**：$G$ 与 $\neg G$ 在 $\mathrm{KN}$ 中均不可证，其中 $A(x):=\neg\mathrm{Prov}(x)$、$G$ 是定理 1.1 给出的闭式。

    取 $A(x):=\neg\mathrm{Prov}(x)$，由对角线引理得闭式 $G$ 使

    $$\mathrm{KN}\vdash G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner),$$

    即 $G$ 断言“我不可证”。

    **第一步：$\mathrm{KN}\nvdash G$。** 若 $\mathrm{KN}\vdash G$，由性质 1 得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)$；又由 $G$ 与 MP 得 $\mathrm{KN}\vdash\neg\mathrm{Prov}(\ulcorner G\urcorner)$。两者合起来使 $\mathrm{KN}$ 不一致，与 $\omega$-一致性（特别地，一致性）矛盾。

    **第二步：$\mathrm{KN}\nvdash\neg G$。** 设 $\mathrm{KN}\vdash\neg G$。由性质 1，$\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner\neg G\urcorner)$。另一方面 $\neg G$ 等价于 $\mathrm{Prov}(\ulcorner G\urcorner)$，即 $\mathrm{KN}\vdash\exists x\,\mathrm{Prf}(x,\ulcorner G\urcorner)$。而由第一步，$G$ 不可证，故对每个具体的 $n$ 都有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline n,\ulcorner G\urcorner)$（$\mathrm{Prf}$ 是可表示的递归关系）。这正是“存在一个 $x$ 满足 $\mathrm{Prf}$，但每个具体的 $n$ 都被否认”，与 $\omega$-一致性直接冲突。

    故 $G$ 与 $\neg G$ 都不可证。$\square$

!!! example "例 2.1（Gödel 句读起来是什么样）"
    把 $G$ 的内容用自然语言写出来，并说明为什么它不是悖论。

??? note "解答"
    $G$ 断言的是“不存在 $x$ 使 $\mathrm{Prf}(x,\ulcorner G\urcorner)$”，也就是“没有 $G$ 的证明”。在标准模型中，由于 $G$ 确实不可证（定理 2.1 第一步），这句话为**真**。

    它看似说谎者悖论“本句为假”，其实不同：说谎者悖论写的是 $G\leftrightarrow\neg G$，直接矛盾；而这里写的是 $G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$，“可证”是系统内部的一个 $\Sigma_1$ 谓词，与“为真”并不是同一个概念。$G$ 为真却不可证，正是系统不完备的体现。$\square$

这一结论可以推广：任何一致的、能解释 $\mathrm{KN}$ 的 r.e. 理论都不完备。只要一个理论能表达加法与乘法、能表示递归函数，Gödel 的构造就能在其中重演，因为对角线引理与定理 2.1 只用到“编码 + 可表示性 + 可证性的三条性质”。

反过来说，完备的 r.e. 理论必然是弱的：命题演算的重言式集是完备且可判定的，因为其中没有量词；一旦加上量词与算术，编码就变得可能，自指也就随之出现。**不完备性的代价是表达力**，而不是逻辑本身有缺陷。

## 3. Gödel–Rosser 定理与第二不完备性定理

!!! abstract "定理 3.1（Gödel–Rosser 定理）"
    设 $\mathrm{N}$ 是 $\mathrm{KN}$ 的算术公理集。$\mathrm{N}$ 的任何递归无矛盾扩张 $\mathrm{N}^*$ 都不完备：若 $\mathrm{N}^*\supseteq\mathrm{N}$ 无矛盾，且 $\mathrm{PA}^*$ 是 $\mathrm{N}^*$ 中全部公理的 Gödel 数集且为递归集，则存在 $\mathrm{KN}$ 的闭式 $R$ 使 $\mathrm{N}^*\nvdash R$ 且 $\mathrm{N}^*\nvdash\neg R$。取 $\mathrm{N}^*=\mathrm{N}$ 即得：若 $\mathrm{KN}$ 一致，则存在闭式 $R$ 使 $\mathrm{KN}\nvdash R$ 且 $\mathrm{KN}\nvdash\neg R$。

??? note "证明"
    **要证**：只用 $\mathrm{KN}$ 的一致性，Rosser 句 $R$ 与 $\neg R$ 均不可证。

    取**Rosser 句** $R$ 使

    $$\mathrm{KN}\vdash R\leftrightarrow\forall x\Bigl(\mathrm{Prf}(x,\ulcorner R\urcorner)\to\exists y\bigl(y\le x\land\mathrm{Prf}(y,\ulcorner\neg R\urcorner)\bigr)\Bigr),$$

    即“对 $R$ 的每个证明，都存在一个编号不大于它的 $\neg R$ 的证明”。

    设 $\mathrm{KN}\vdash R$，取它最小的证明编号 $m$。由 $R$ 可推出 $\exists y\bigl(y\le\overline m\land\mathrm{Prf}(y,\ulcorner\neg R\urcorner)\bigr)$；由于 $m$ 最小、且 $\neg R$ 不可证（否则与一致性冲突），可逐项验证 $y<\overline m$ 的每个数都不满足 $\mathrm{Prf}(y,\ulcorner\neg R\urcorner)$，于是 $\mathrm{KN}\vdash\neg\exists y\bigl(y\le\overline m\land\mathrm{Prf}(y,\ulcorner\neg R\urcorner)\bigr)$，矛盾。

    对称地，设 $\mathrm{KN}\vdash\neg R$。由一致性，$R$ 不可证，故对每个 $k$ 都有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline k,\ulcorner R\urcorner)$。而 $\neg R$ 等价于

    $$\exists x\Bigl(\mathrm{Prf}(x,\ulcorner R\urcorner)\land\forall y\bigl(y\le x\to\neg\mathrm{Prf}(y,\ulcorner\neg R\urcorner)\bigr)\Bigr),$$

    逐项验证又给出对每个 $k$ 有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline k,\ulcorner R\urcorner)$，故整个存在式可被反驳，与 $\mathrm{KN}\vdash\neg R$ 冲突。两个方向都不可能，故 $R$ 与 $\neg R$ 在 $\mathrm{KN}$ 中都不可证。$\square$

Rosser 技巧的要点是**把两个证明都变成可比较的对象**：Gödel 句只说“我不可证”，无法排除“$\neg G$ 反而可证”；Rosser 句则要求“$R$ 的任何证明都比某个 $\neg R$ 的证明来得晚”，于是两个方向都被同一句话堵住。使用“最小证明编号”这一手段之所以合法，是因为编号是自然数、而 $\mathrm{KN}$ 能对任意具体的数字作判定。

!!! abstract "定理 3.2（Gödel 第二不完备性定理）"
    设 $\mathrm{KN}$ 一致。令 $\mathrm{Con}(\mathrm{KN}):=\neg\mathrm{Prov}(\ulcorner\overline 0=\overline 1\urcorner)$，即“$\mathrm{KN}$ 一致”。则 $\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$。

??? note "证明"
    **要证**：$\mathrm{KN}\vdash\mathrm{Con}(\mathrm{KN})\to G$，从而 $\mathrm{KN}\nvdash\mathrm{Con}(\mathrm{KN})$。

    关键是**把定理 2.1 的证明在 $\mathrm{KN}$ 内部形式化**。取 $G$ 使 $G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$，并记 $\mathrm{Con}:=\mathrm{Con}(\mathrm{KN})$。要证的是 $\mathrm{KN}\vdash\mathrm{Con}\to G$。

    第一步：由 §1.1 的性质 3 与 $G$ 的定义，$\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)\to\mathrm{Prov}(\ulcorner\neg\mathrm{Prov}(\ulcorner G\urcorner)\urcorner)$，再用性质 2 与 $G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$ 得

    $$\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)\to\mathrm{Prov}(\ulcorner\neg G\urcorner).$$

    第二步：$\mathrm{KN}$ 中可证 $G\to(\neg G\to\overline 0=\overline 1)$（因为 $\mathrm{KN}$ 可证 $\overline 0\neq\overline 1$，矛盾可推出一切）。对这个公式再用性质 1、2，得 $\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)\to\bigl(\mathrm{Prov}(\ulcorner\neg G\urcorner)\to\mathrm{Prov}(\ulcorner\overline 0=\overline 1\urcorner)\bigr)$。与第一步合起来，$\mathrm{KN}\vdash\mathrm{Prov}(\ulcorner G\urcorner)\to\mathrm{Prov}(\ulcorner\overline 0=\overline 1\urcorner)$，即 $\mathrm{KN}\vdash\neg\mathrm{Con}\to\neg\mathrm{Prov}(\ulcorner G\urcorner)$，取逆否并利用 $G\leftrightarrow\neg\mathrm{Prov}(\ulcorner G\urcorner)$ 即得 $\mathrm{KN}\vdash\mathrm{Con}\to G$。

    若又有 $\mathrm{KN}\vdash\mathrm{Con}$，则由 MP 得 $\mathrm{KN}\vdash G$，与定理 2.1 的第一步（只需一致性）矛盾。故 $\mathrm{KN}\nvdash\mathrm{Con}$。$\square$

第二定理的通俗读法是：**一个足够强的系统无法证明自己的一致性**。这也解释了 Hilbert 纲领为何失败——想用“有穷方法”证明算术一致性，而任何能在 $\mathrm{KN}$ 内部形式化的有穷论证，都会成为一个可证语句，从而与第二定理冲突。

值得注意的是，$\mathrm{Con}(\mathrm{KN})$ 本身是一个 $\Pi_1$ 语句：它说的是“不存在矛盾证明”。$\Pi_1$ 语句如果为假，就一定可以被反驳（因为可以给出一个具体的反例证明）；所以“$\mathrm{Con}$ 不可证”意味着系统无法排除“存在一个够不到的矛盾证明”这一可能。把一个更强的系统（如 $\mathrm{KN}+\mathrm{Con}(\mathrm{KN})$）拿来，它能证明 $\mathrm{Con}(\mathrm{KN})$，但自己的 $\mathrm{Con}$ 又证不了——这个过程可以无限延续，正是“层级”的由来。

至于“无矛盾性不可证”的另一种易证形式：取 $\mathrm{pr}(x_1)=\exists x_2\,\mathrm{prf}(x_1,x_2)$ 及与之对偶的 $\mathrm{pr}^*(x_1)$，令 $\mathrm{con}_{\mathcal N}:=\forall x_1\neg(\mathrm{pr}(x_1)\land\mathrm{pr}^*(x_1))$，则 $\mathcal N$ 无矛盾时 $\mathcal N\nvdash\mathrm{con}_{\mathcal N}$。它的证明只用第一可推性条件（$\mathcal N\vdash q\Rightarrow\mathcal N\vdash\mathrm{pr}(\ulcorner q\urcorner)$），不必把 D1–D3 全部形式化。

## 4. Church 论题与不可判定性

!!! abstract "定义 4.1（递归可枚举与可判定）"
    集合 $A\subseteq\mathbb{N}$ 称为**可判定的**（decidable，或称递归集），若其特征函数 $\chi_A$ 是递归函数，即存在算法对每个 $n$ 在有限步内判定 $n\in A$。

    $A$ 称为**递归可枚举的**（recursively enumerable，r.e.），若存在递归关系 $R$ 使 $A=\{n:\exists y\,R(n,y)\}$；等价地，$A$ 是某个部分递归函数的值域，即可以写出一个程序不断输出 $A$ 的元素（可能永不终止）。

两者的差别是“能列出”与“能判定”：r.e. 集只保证元素能被逐个列出，不保证对不属于它的数能在有限步内给出否定回答。

!!! abstract "定理 4.1（$\mathrm{KN}$ 的不可判定性）"
    全体 $\mathrm{KN}$ 定理的 Gödel 数集 $\mathrm{Th}(\mathrm{KN})=\{\ulcorner A\urcorner:\mathrm{KN}\vdash A\}$ 是 r.e. 但不可判定。特别地，不存在算法判定一个给定的闭式是否为 $\mathrm{KN}$ 的定理。

??? note "证明"
    **要证**：$\mathrm{Th}(\mathrm{KN})=\{\ulcorner A\urcorner:\mathrm{KN}\vdash A\}$ 是 r.e. 集，且不可判定。

    **r.e.**：$\mathrm{Th}(\mathrm{KN})=\{y:\exists x\,\mathrm{Prf}(x,y)\}$，而 $\mathrm{Prf}$ 是原始递归的，故它是 r.e.。直观上，把所有可能的符号串按长度枚举，逐个机械检查是否构成证明，即可列出全部定理。

    **不可判定**：设存在算法判定 $y\in\mathrm{Th}(\mathrm{KN})$，则对任给公式 $B$ 都能判定 $\mathrm{KN}\vdash B$ 是否成立。把全体闭式排成 $A_0,A_1,\dots$，据此逐个决定取舍：令 $S_0=\varnothing$，若 $\mathrm{KN}\vdash(\bigwedge S_n)\to A_n$ 就取 $S_{n+1}=S_n\cup\{A_n\}$（此时加 $A_n$ 不会破坏一致性），否则取 $S_{n+1}=S_n\cup\{\neg A_n\}$（此时 $S_n$ 证不出 $A_n$，由 $S_n$ 的一致知加入 $\neg A_n$ 仍一致）。这里 $\bigwedge S_n$ 表示 $S_n$ 中有限多个闭式的合取，$S_n=\varnothing$ 时约定 $\bigwedge S_n$ 为 $\overline{0}=\overline{0}$。

    令 $T=\mathrm{KN}\cup\bigcup_nS_n$。$T$ 一致；每个闭式 $A_n$ 与 $\neg A_n$ 恰有一个属于 $T$，故 $T$ 完备；其公理集可判定，故定理集 r.e.。但定理 3.1 的推广——任何一致的、能解释 $\mathrm{KN}$ 的 r.e. 理论都不完备——与 $T$ 的完备性矛盾。故这样的算法不存在。$\square$

**Church 论题**（Church's thesis）：一个函数是能行可计算的，当且仅当它是递归函数；由 Turing 机、$\lambda$ 演算、Post 系统给出的可计算性定义与递归函数等价。这不是一条可以证明的定理（“能行可计算”是直观概念），而是一条把直观与形式定义等同起来的约定。

判定问题之间存在**归约**（reduction）：若能用判定 $B$ 的算法判定 $A$，就说 $A$ 归约到 $B$；于是 $B$ 可判定蕴含 $A$ 可判定，反过来 $A$ 不可判定蕴含 $B$ 不可判定。整章的不可能性结果都是这样串起来的：

- 停机问题归约到“程序等价性判定”“程序是否输出 0”等一大类问题，故它们都不可判定；
- 一阶逻辑的有效性判定归约到 $\mathrm{Th}(\mathrm{KN})$ 的成员判定（定理 4.1），故有效性不可判定；
- 希尔伯特第十问题（丢番图方程是否有整数解）也是这条链上的一环，最终由 Matiyasevich 在 1970 年证明其不可判定。

有了 Church 论题，“不可判定”才有其实质含义：不存在任何算法。**一阶逻辑的有效性不可判定**（Church 1936）——判定一个公式是否有效，与判定它是否为 $\mathrm{KN}$ 的定理是同一类问题。相比之下，命题演算的重言式判定可在有限步完成（真值表）；不可判定性只在量词进入语言之后才出现。

## 5. 递归可枚举集、算术集与 Turing 论题

!!! abstract "定义 5.1（算术集与算术层级）"
    集合 $A\subseteq\mathbb{N}$ 称为**算术可定义的**（arithmetically definable），若存在一阶算术公式 $A(x)$ 使 $n\in A\iff(\mathbb{N},0,S,+,\cdot)\models A(\overline n)$。按量词前缀的形状，把算术公式分成 $\Sigma_n$ 与 $\Pi_n$ 两类：$\Sigma_1$ 是 $\exists x_1\cdots\exists x_k R$（$R$ 递归），$\Pi_1$ 是 $\neg\Sigma_1$，$\Sigma_{n+1}$ 是 $\exists\vec x\,\Pi_n$，$\Pi_{n+1}$ 对偶。

    递归可枚举集恰是 $\Sigma_1$ 可定义的集；递归集则同时是 $\Sigma_1$ 与 $\Pi_1$ 的。

几个具体的例子可以帮助定位：

- $\{n:n\text{ 是素数}\}$ 是递归集（原始递归），因此同时在 $\Sigma_1$ 与 $\Pi_1$ 中；
- $\mathrm{Th}(\mathrm{KN})=\{y:\exists x\,\mathrm{Prf}(x,y)\}$ 是 $\Sigma_1$ 而不递归；
- 全体真算术语句之集不在任何 $\Sigma_n$ 中，比整个算术层级都高（Tarski）。

这一层级刻画出“可计算性”的边界：越往上量词越多，集合越复杂。Gödel 第一定理说 $\mathrm{Th}(\mathrm{KN})$ 是 $\Sigma_1$ 的；而**全体真算术语句之集不是一个算术集**（Tarski 不可定义性定理）——真与可证之间的鸿沟，比任何有限层的量词都要深。

!!! abstract "定理 5.1（Tarski 不可定义性定理）"
    记 $\mathrm{TR}=\{\ulcorner A\urcorner: A \text{ 是 } \mathrm{KN} \text{ 的闭式且 } |A|_{\mathbb{N}}=1\}$。则 $\mathrm{TR}$ 不是算术集。

??? note "证明"
    **要证**：不存在 $\mathrm{KN}$ 的公式 $p(x_1)$ 使 $n\in\mathrm{TR}\Leftrightarrow|p(\overline n)|_{\mathbb N}=1$。

    **已知**：算术可定义（定义 5.1）；$\mathrm{Sub}$、$\mathrm{Num}$ 是递归函数（[形式算术与递归函数](formal-arithmetic.md) §6）；递归函数的可表示性（[形式算术与递归函数](formal-arithmetic.md) 定理 5.1）。

    **第一步（反设可定义）**：若 $\mathrm{TR}$ 是算术集，设它由 $p(x_1)$ 定义。令 $f(n)=\mathrm{Sub}(2^{17},\mathrm{Num}(n),n)$，则对 $n=\ulcorner q(x_1)\urcorner$ 有 $f(n)=\ulcorner q(\overline n)\urcorner$；$f$ 递归，故用公式 $s(x_1,y)$ 可表示。

    **第二步（造说谎者句）**：令 $r(x_1):=\forall y\,(s(x_1,y)\to\neg p(y))$，$m:=\ulcorner r(x_1)\urcorner$，$k:=f(m)=\ulcorner r(\overline m)\urcorner$。由可表示性，$\mathrm{KN}\vdash s(\overline m,\overline k)$ 且 $\mathrm{KN}\vdash s(\overline m,t)\to t=\overline k$，于是
    $|r(\overline m)|_{\mathbb N}=1\iff \forall n\,|s(\overline m,\overline n)\to\neg p(\overline n)|_{\mathbb N}=1\iff |p(\overline k)|_{\mathbb N}=0\iff k\notin\mathrm{TR}\iff |r(\overline m)|_{\mathbb N}=0.$

    **第三步（矛盾）**：这条等价链的一头是 $|r(\overline m)|_{\mathbb N}=1$，另一头是 $|r(\overline m)|_{\mathbb N}=0$，矛盾；故假设错误。

    **结论**：$\mathrm{TR}$ 不是算术集，即算术真不可在 $\mathrm{KN}$ 中算术定义。$\square$

Turing 用另一种方式刻画同一批函数：**Turing 机**（Turing machine）由一条无穷带、一个读写头与有限条指令组成，一步一步改写带上的符号。Turing 论题断言：凡能行可计算者，都能被 Turing 机计算。**停机问题**（halting problem）不可判定——不存在算法判断任意程序在任意输入上是否终止。这与定理 4.1 是同一件事的两种说法，因为“程序 $e$ 在输入 $n$ 上停机”本身就是 r.e. 而不可判定的。

最后一点哲学余波：Gödel 定理常被用来论证“人心超越任何形式系统”。这类论证（如 Lucas、Penrose）通常暗中假设“人知道自己所用系统的一致性”，而第二定理恰恰说明这种一致性无法在系统内部被证明；若把这条知识算作额外公理，那它只是换了一个更强的系统，结论仍可重来。Gödel 本人的态度是谨慎的：定理说明形式化有其界限，但并不直接说明心不是机器。

## 例题

!!! example "例 6.1（停机问题不可判定）"
    用对角线法证明：不存在算法 $H(e,n)$ 判定“第 $e$ 个程序在输入 $n$ 上停机”。

??? note "解答"
    设存在这样的 $H$。构造程序 $P$：对输入 $e$，若 $H(e,e)$ 回答“停机”，则 $P$ 进入死循环；若 $H(e,e)$ 回答“不停机”，则 $P$ 立即停机。

    取 $P$ 的编号 $p$，考察 $P$ 在输入 $p$ 上的行为：若 $H(p,p)$ 说停机，则按定义 $P(p)$ 死循环，与“停机”矛盾；若说不停机，则 $P(p)$ 停机，同样矛盾。故 $H$ 不存在。$\square$

!!! example "例 6.2（为何 $\mathrm{KN}$ 的不完备不等于“算术不可靠”）"
    有人说：“既然 $\mathrm{KN}$ 不完备，说明算术真理不可靠。”指出这句话的问题。

??? note "解答"
    不完备说的是**形式系统**的证明能力有缺口，不是算术本身有问题。标准模型 $(\mathbb{N},0,S,+,\cdot)$ 中的真值是确定的：$G$ 为真、$\neg G$ 为假，只是 $\mathrm{KN}$ 证不出来。

    更准确的说法是：$\mathrm{KN}$ 的定理集是真语句集的真子集，且这个真子集不能被任何 r.e. 集补全（否则就能判定真语句集，与 Tarski 定理冲突）。可靠性与完备性并没有同时失效——失效的是“完备性”，而且只在形式系统层面。$\square$

## 习题

1. 用对角线引理写出“$\mathrm{KN}$ 不一致”这一断言的自指形式，并说明为什么它不是 Gödel 句。
2. 证明：若 $A$ 是递归集，则 $A$ 是递归可枚举的；举例说明反之不然。
3. 说明为什么第一不完备性定理的原始证明需要 $\omega$-一致性，而 Rosser 的证明只需要一致性。
4. 设 $f$ 是递归函数、$g$ 是部分递归函数。证明 $\{n:g(n)\text{ 有定义}\}$ 是 r.e. 集。

??? note "习题答案"
    **1.** 由对角线引理，存在闭式 $B$ 使

    $$\mathrm{KN}\vdash B\leftrightarrow\exists y\exists z\bigl(\mathrm{Prf}(y,\ulcorner B\urcorner)\land\mathrm{Prf}(z,\ulcorner\neg B\urcorner)\bigr),$$

    即“$B$ 与 $\neg B$ 都有证明”（两者用的证明编号不必相同），这正是“$\mathrm{KN}$ 不一致”的翻译。它不是 Gödel 句：Gödel 句断言“我不可证”，在一致的 $\mathrm{KN}$ 中为**真**；而这个句子断言存在矛盾证明，在一致的系统中为**假**。两者一真一假，作用完全不同。

    **2.** 若 $A$ 递归，则 $A=\{n:\chi_A(n)=1\}$，即 $\exists y\,(y=1\land y=\chi_A(n))$，量词部分递归，故 $A$ 是 r.e.。反之不然的例子：$\mathrm{Th}(\mathrm{KN})$ 是 r.e. 而由定理 4.1 不可判定。

    **3.** 原始证明的第二步要从“$\mathrm{KN}\vdash\neg G$”推出“$\mathrm{KN}\vdash\exists x\,\mathrm{Prf}(x,\ulcorner G\urcorner)$”，同时又知道对每个具体的 $n$ 都有 $\mathrm{KN}\vdash\neg\mathrm{Prf}(\overline n,\ulcorner G\urcorner)$。“系统断言存在，却否认每个具体实例”正是 $\omega$-不一致的形态。Rosser 句改用“更小的证明”作比较，把存在性断言与具体数字的大小关系绑在一起，从而在 $\mathrm{KN}$ 内部就能导出矛盾，不再需要 $\omega$-一致性。

    **4.** 由 Church 论题，$g$ 由某台 Turing 机计算。$\{n:g(n)\text{ 有定义}\}=\{n:\exists s\,(\text{程序在 } s \text{ 步内停机})\}$，括号内是递归关系，故该集合是 $\Sigma_1$ 的，即 r.e.。

## 相关页面

- 前置：[形式算术与递归函数](formal-arithmetic.md)、[谓词演算](predicate.md)、[命题演算](propositional.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 本区目录：[数理逻辑](index.md)
- 计算视角：[NP 完全性](../../misc/np.md)（可判定性、归约与判定问题）、[递归式与主定理](../../algo/recurrences.md)（递归定义的复杂度）、[字符串匹配](../../misc/string.md)（可判定问题的算法实例）
- 附录：[术语表（中英对照）](../../appendix/glossary.md)、[学习路线图](../../appendix/roadmap.md)

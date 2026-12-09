# 谓词演算

命题演算无法表达“所有”“存在”，也就无法处理数学中最常见的句式。本页在命题演算之上加进个体变元、函数符号与谓词符号，得到谓词演算 $\mathrm{K}$：先给出语言与公式集，再给出公理系统，然后用“解释域 + 项解释 + 赋值”定义语义，最后证明对偶律、前束范式定理与 $\mathrm{K}$ 的可靠性和完全性。

!!! tip "前置与后续"
    前置：[命题演算](propositional.md)（公理系统、演绎定理、可靠性与完全性）、[预备知识：集合、Peano 公理与可数集](preliminaries.md)（映射与可数集）。后续：[形式算术与递归函数](formal-arithmetic.md)（在 $\mathrm{K}$ 上加等词与算术公理）、[不完备性定理](incompleteness.md)。

## 1. 项、原子公式与公式集

### 1.1 语言与项

谓词演算的语言由一个**符号表**（signature）确定：可数个个体变元 $x_0,x_1,\dots$，可数个个体常元 $c_0,c_1,\dots$，对每个 $n\ge 1$ 可数个 $n$ 元函数符号 $f^n_0,f^n_1,\dots$，对每个 $n\ge 1$ 可数个 $n$ 元谓词符号 $P^n_0,P^n_1,\dots$，再加上联结词 $\neg,\to$、量词 $\forall$ 与括号。常元、函数符号、谓词符号合称**非逻辑符号**，其个数可以有限、可数甚至为空。

!!! abstract "定义 1.1（项与原子公式）"
    **项**（term）集是满足下列条件的最小集合：
    
    1. 每个个体变元是项，每个个体常元是项；
    2. 若 $t_1,\dots,t_n$ 是项，$f$ 是 $n$ 元函数符号，则 $f(t_1,\dots,t_n)$ 是项；
    3. 只有有限次使用 (1)(2) 得到的符号串才是项。
    
    若 $t_1,\dots,t_n$ 是项、$P$ 是 $n$ 元谓词符号，则 $P(t_1,\dots,t_n)$ 称为**原子公式**（atomic formula）。不含变元的项称为**闭项**（closed term）。

项是“名字”，原子公式是“断言”。把 $f$ 读作函数、$P$ 读作关系，$P(f(x_0),c_0)$ 就读作“$x_0$ 的后继与 $c_0$ 满足关系 $P$”。关键的一点是：语言本身不含任何意义，符号表只是一堆可以拼装的记号，意义要等到 §3 的**解释**才被赋予。

### 1.2 公式集与自由变元

!!! abstract "定义 1.2（公式、自由变元与闭式）"
    公式集是满足下列条件的最小集合：
    
    1. 每个原子公式是公式；
    2. 若 $A$ 是公式，则 $\neg A$ 是公式；
    3. 若 $A,B$ 是公式，则 $(A\to B)$ 是公式；
    4. 若 $A$ 是公式、$x$ 是变元，则 $\forall xA$ 是公式；
    5. 只有有限次使用 (1)–(4) 得到的符号串才是公式。
    
    在 $\forall xA$ 中，$A$ 称为量词的**辖域**（scope），$x$ 在其中的出现称为**约束出现**（bound occurrence）；不是约束出现的变元出现称为**自由出现**（free occurrence）。若变元 $x$ 在 $A$ 中有自由出现，称 $x$ 是 $A$ 的**自由变元**。没有自由变元的公式称为**闭式**（closed formula）。
    
    缩写：$\exists xA:=\neg\forall x\neg A$，$A\lor B:=\neg A\to B$，$A\land B:=\neg(A\to\neg B)$，$A\leftrightarrow B:=(A\to B)\land(B\to A)$。

自由变元相当于公式里的“参数”，闭式则是一个完整的判断：$P(x_0)$ 的真假依赖 $x_0$ 取什么，而 $\forall x_0P(x_0)$ 的真假只依赖解释。因此后文谈“某条定理的真假”时总是指闭式。

另一个必要概念是**可代入**（substitutable）：项 $t$ 对 $A$ 中的变元 $x$ 可代入，指 $t$ 中的变元代入后不会落入量词辖域而被意外约束。例如在 $\exists y\,(x<y)$ 中用 $y$ 代 $x$ 就不可代入，代进去会得到 $\exists y\,(y<y)$，意义完全变了。若确实需要换掉被约束的变元，可以先用**换名**（renaming）：把 $\exists y$ 改写成 $\exists z$，其中 $z$ 在 $A$ 中不出现，换名后公式的真值不变。

与命题公式一样，谓词公式也满足**唯一读法**：每个公式只有一种方式由定义 1.2 的 (1)–(4) 生成，因此“$A$ 的最外层是量词还是蕴涵”总有确定答案，可以放心地对公式作结构归纳。区别在于，量词使结构的种类多了一类，归纳时必须额外处理 $\forall xA$ 这一情形。

## 2. 谓词演算 K

!!! abstract "定义 2.1（谓词演算 $\mathrm{K}$）"
    $\mathrm{K}$ 的公理模式为：对任意公式 $A,B,C$，变元 $x$，项 $t$，
    
    - (K1) $A\to(B\to A)$；(K2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$；(K3) $(\neg B\to\neg A)\to(A\to B)$；
    - (K4) $\forall xA\to A(t)$，其中 $t$ 对 $A$ 中的 $x$ 可代入；
    - (K5) $\forall x(A\to B)\to(A\to\forall xB)$，其中 $x$ 不是 $A$ 的自由变元。
    
    推理规则有两条：分离规则 MP（由 $A$ 与 $A\to B$ 得 $B$）与**概括规则** Gen（由 $A$ 得 $\forall xA$）。$\Gamma\vdash A$ 的含义与命题演算相同，只是允许使用 (K4)、(K5) 与 Gen。

(K4) 与 (K5) 各有一条附加条件，它们防止“把偶然性当成必然性”。若 $t$ 中含被 $\forall x$ 捕获的变元，(K4) 就会从“所有 $y$ 都小于某个数”推出“$y$ 小于某个数”，把自由变元当成固定的个体；(K5) 若不管 $x$ 是否在 $A$ 中自由，就会从 $A\to\forall xB$ 推出 $\forall x(A\to B)$，而 $A$ 中 $x$ 的自由出现会被错误地约束。这两条限制是谓词演算与命题演算最本质的差别。

演绎定理在 $\mathrm{K}$ 中要加限制。原因是 Gen 会把假设中的自由变元约束起来：从 $\vdash P(x_0)$ 用 Gen 得 $\vdash\forall x_0P(x_0)$，若无限制地套用演绎定理就会得到 $\vdash P(x_0)\to\forall x_0P(x_0)$，而这不是有效式。正确的形式是：**若 $A$ 是闭式且 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$**。

Gen 本身不能取消。没有 Gen，(K4) 只能从 $\forall xA$ 往下得到特例，永远造不出新的全称语句，像 $\forall x\bigl(P(x)\to P(x)\bigr)$ 这样的定理就证不出来。正确的做法是把 Gen 的用法限制清楚：只要证明过程中不对 $\Gamma\cup\{A\}$ 的自由变元使用 Gen，演绎定理就照样成立；把 $A$ 取成闭式只是最省事的一种保证方式。

## 3. 解释、项解释与赋值

语义的构造分三层：先给符号一个论域中的意义（解释与项解释），再给变元一个取值（赋值），最后由递归定义什么是“真”。

!!! abstract "定义 3.1（解释、项解释与赋值）"
    一个**解释**（interpretation）由非空集合 $D$（**解释域**或论域）与**项解释** $I$ 组成：$I$ 把每个常元 $c$ 映为 $I(c)\in D$，把每个 $n$ 元函数符号 $f$ 映为函数 $I(f):D^n\to D$，把每个 $n$ 元谓词符号 $P$ 映为 $I(P):D^n\to\{0,1\}$。
    
    给定解释 $(D,I)$，**赋值**（assignment）是映射 $\sigma$ 把每个变元映为 $D$ 的元素。$\sigma$ 递归扩张为项上的映射 $\bar\sigma$：$\bar\sigma(x)=\sigma(x)$，$\bar\sigma(c)=I(c)$，$\bar\sigma\bigl(f(t_1,\dots,t_n)\bigr)=I(f)\bigl(\bar\sigma(t_1),\dots,\bar\sigma(t_n)\bigr)$。
    
    满足关系 $\models_{I,\sigma}$ 递归定义为：$\models_{I,\sigma}P(t_1,\dots,t_n)$ 当且仅当 $I(P)(\bar\sigma(t_1),\dots,\bar\sigma(t_n))=1$；$\models_{I,\sigma}\neg A$ 当且仅当并非 $\models_{I,\sigma}A$；$\models_{I,\sigma}(A\to B)$ 当且仅当 $\models_{I,\sigma}A$ 不成立或 $\models_{I,\sigma}B$ 成立；$\models_{I,\sigma}\forall xA$ 当且仅当对每个 $d\in D$ 都有 $\models_{I,\sigma[x\mapsto d]}A$，其中 $\sigma[x\mapsto d]$ 表示只把 $x$ 的值改为 $d$ 的赋值。

!!! abstract "定理 3.1（项解释与真值只依赖自由变元）"
    设 $(D,I)$ 是解释。若两个赋值 $\sigma,\sigma'$ 在项 $t$ 的变元上一致，则 $\bar\sigma(t)=\bar\sigma'(t)$；若它们在公式 $A$ 的自由变元上一致，则 $\models_{I,\sigma}A\iff\models_{I,\sigma'}A$。

??? note "证明"
    **要证**：若 $\sigma,\sigma'$ 在项 $t$ 的变元上一致则 $\bar\sigma(t)=\bar\sigma'(t)$；若它们在公式 $A$ 的自由变元上一致则 $\models_{I,\sigma}A\iff\models_{I,\sigma'}A$。
    
    对项作结构归纳。变元处由“一致”直接得到；常元处两者都等于 $I(c)$；若结论对 $t_1,\dots,t_n$ 成立，则 $\bar\sigma\bigl(f(t_1,\dots,t_n)\bigr)=I(f)\bigl(\bar\sigma(t_1),\dots\bigr)=I(f)\bigl(\bar\sigma'(t_1),\dots\bigr)=\bar\sigma'\bigl(f(t_1,\dots,t_n)\bigr)$。
    
    再对公式作结构归纳。原子公式的情形由上一步与题设得到；$\neg$ 与 $\to$ 的情形直接由归纳假设传递。量词情形：$\models_{I,\sigma}\forall xA$ 意为对一切 $d$ 有 $\models_{I,\sigma[x\mapsto d]}A$。由于 $x$ 在 $\forall xA$ 中不自由，$A$ 的自由变元至多是 $\forall xA$ 的自由变元加上 $x$，而 $\sigma[x\mapsto d]$ 与 $\sigma'[x\mapsto d]$ 在 $A$ 的自由变元上一致，由归纳假设两者的真值相同；故“对一切 $d$”这一条件对 $\sigma$ 与 $\sigma'$ 同时成立或同时不成立。$\square$

一个直接的推论是：**闭式在给定解释下的真值与赋值无关**，因此可以写 $I\models A$，并称 $A$ 在 $I$ 中为真。这一点是“解释”这个概念好用的根本原因——同一条闭式在不同解释下可以有完全不同的真假，而逻辑只保留在所有解释下都为真的那些。若对一切解释 $I$ 都有 $I\models A$，称 $A$ 为**有效式**（valid formula）；若对一切使 $\Gamma$ 全真的 $(I,\sigma)$ 都有 $\models_{I,\sigma}A$，称 $A$ 是 $\Gamma$ 的**语义推论**（semantic consequence），记作 $\Gamma\models A$。

解释的灵活性使一阶语言可以刻画具体的数学结构。例如群的语言取 $\{e,\cdot,{}^{-1}\}$，把“结合律 $\forall x\forall y\forall z\,(x\cdot y)\cdot z=x\cdot(y\cdot z)$”“单位元 $\forall x\,(e\cdot x=x)$”“逆元 $\forall x\,(x^{-1}\cdot x=e)$”三条闭式写出来，一个解释满足它们就恰好是一个群。这正是第 3 章构造形式算术 $\mathrm{KN}$ 的模板：写出一组闭式，一个解释满足它们就是一个这样的结构。

!!! example "例 3.1（在一个具体解释中求真值）"
    取 $D=\{0,1,2\}$，$I(c)=0$，$I(f)$ 为后继（$2$ 的后继取 $0$），$I(P)$ 把偶数映为 $1$。判断闭式 $\forall x\bigl(P(x)\to P(f(x))\bigr)$ 在该解释中是否为真。

??? note "解答"
    逐点检查 $d\in\{0,1,2\}$。$d=0$ 时 $I(P)(0)=1$，而 $I(f)(0)=1$ 不是偶数，$I(P)(1)=0$，故蕴涵 $P(x)\to P(f(x))$ 在此取假值。一个反例就足以推翻全称式，故 $\forall x\bigl(P(x)\to P(f(x))\bigr)$ 在该解释中**为假**。
    
    另两个点都使蕴涵为真：$d=1$ 时前件假；$d=2$ 时 $I(f)(2)=0$ 是偶数，后件真。全称语句为假只需一个反例，而要验证它为真则必须查遍整个论域。$\square$

## 4. 闭式与语义推论

命题演算的可靠性与完全性在 $\mathrm{K}$ 中依然成立，但证明要复杂得多，因为“真”现在依赖无穷多个个体。先看一个把量词与联结词联系起来的例子。

要特别注意 $\vdash$ 与 $\models$ 的区别在这里被放大了：$\mathrm{K}$ 的定理都是有效式，但“有效”要检查**一切**解释，而解释的论域可以是任意非空集合，甚至不可数。正因如此，$\mathrm{K}$ 的完全性证明不能像命题演算那样只靠真值表，必须把任意一个相容公式集“变成”一个具体的解释——这正是定理 6.2 里项模型的作用。

!!! example "例 4.1（量词的交换）"
    判断 $\exists x\forall yR(x,y)\to\forall y\exists xR(x,y)$ 是否有效；反过来是否成立？

??? note "解答"
    前者有效。设 $I,\sigma$ 使前件真，则存在 $d_0\in D$ 使对一切 $d$ 有 $I(R)(d_0,d)=1$。任取 $d$，取 $x:=d_0$ 即得存在 $x$ 使 $R(x,d)$，故后件真。
    
    反过来不成立。取 $D=\{0,1\}$，令 $I(R)(u,v)=1$ 当且仅当 $u\neq v$。则对每个 $y$ 都取 $x$ 为另一个元素即得 $R(x,y)$，前件真；但无论 $x$ 取 $0$ 还是 $1$，都有 $R(x,x)$ 为假，故 $\exists x\forall yR(x,y)$ 假。这说明“每个 $y$ 都有与它相关的 $x$”不蕴含“存在一个 $x$ 与所有 $y$ 都相关”。$\square$

## 5. 对偶律与前束范式

**对偶律**（duality）把否定推进量词内部：

$$\neg\forall xA\simeq\exists x\neg A,\qquad \neg\exists xA\simeq\forall x\neg A,$$

其中 $A\simeq B$ 表示 $A\leftrightarrow B$ 是有效式。它们不过是 $\exists$ 的缩写定义 $\exists xA=\neg\forall x\neg A$ 与双重否定。配合命题演算的对偶律，可以把任意公式中的否定逐层下推，直到只剩原子公式前的否定。

!!! abstract "定理 5.1（前束范式定理）"
    每个公式都等值于一个**前束范式**（prenex normal form），即形如 $Q_1x_1Q_2x_2\cdots Q_nx_nA$ 的公式，其中每个 $Q_i$ 是 $\forall$ 或 $\exists$，而 $A$ 中不再有量词。

??? note "证明"
    **要证**：每个公式都等值于一个前束范式 $Q_1x_1\cdots Q_nx_nA$，其中 $A$ 中无量词。
    
    对公式作结构归纳，并用**换名**（renaming of bound variables）事先保证各量词约束不同的变元。原子公式已是前束范式。
    
    $\neg$ 的情形：先用对偶律把 $\neg$ 推入量词，$\neg QxA\simeq \overline Qx\neg A$（$\overline\forall=\exists$，$\overline\exists=\forall$），再由归纳假设把 $\neg A$ 化为前束范式，量词前缀不变。
    
    $\to$ 的情形：设 $A\simeq Q_1y_1\cdots Q_my_mA_0$，$B\simeq Q'_1z_1\cdots Q'_nz_nB_0$。先换名使两组约束变元互不相同、且都不出现在对方公式中。于是可用
    
    $$(QyA_0)\to B_0\simeq \overline Qy(A_0\to B_0),\qquad A_0\to(Q'zB_0)\simeq Q'z(A_0\to B_0)$$
    
    （成立的理由是 $y$ 不在 $B_0$ 中自由、$z$ 不在 $A_0$ 中自由），逐个把量词提到最前面，得到前束范式。$\square$

上式中两个等值式的方向值得留意：前件上的 $\forall$ 提到前面要变成 $\exists$，因为 $\forall yA_0\to B_0$ 与 $\neg\forall yA_0\lor B_0\simeq\exists y(\neg A_0\lor B_0)\simeq\exists y(A_0\to B_0)$ 相同。

前束范式是为“判定问题”服务的。量词全在最前，公式就被分成“前缀 + 无量词的部分”，而后者可以用真值表式的办法处理；把所有 $\exists$ 用 Skolem 常元或 Skolem 函数替换掉，就把任意一阶语句变成了只含量词前缀的**Skolem 范式**，这是自动定理证明与逻辑程序的出发点。一阶逻辑的有效性虽然一般不可判定（见 [不完备性定理](incompleteness.md)），但前束范式把它化归为一个结构清晰的形式。

## 6. K 的可靠性与完全性

!!! abstract "定理 6.1（$\mathrm{K}$ 的可靠性）"
    若 $\Gamma\vdash A$，则 $\Gamma\models A$。特别地，$\mathrm{K}$ 的每条定理都是有效式。

??? note "证明"
    **要证**：若 $\Gamma\vdash A$，则 $\Gamma\models A$；即 (K1)–(K5) 的每个实例都有效，且 MP 与 Gen 保持语义真。
    
    对证明序列长度归纳。命题公理 (K1)–(K3) 的有效性与命题演算相同，MP 保真也相同。剩下两条公理与 Gen。
    
    (K4)：设 $\models_{I,\sigma}\forall xA$。由定义，对一切 $d$ 有 $\models_{I,\sigma[x\mapsto d]}A$。因 $t$ 对 $x$ 可代入，$A(t)$ 的真值与 $A$ 在把 $x$ 取为 $\bar\sigma(t)$ 时的真值相同（对公式结构归纳可证），取 $d=\bar\sigma(t)$ 即得 $\models_{I,\sigma}A(t)$。
    
    (K5)：设 $x$ 不是 $A$ 的自由变元且 $\models_{I,\sigma}\forall x(A\to B)$。任取 $d$，则 $\models_{I,\sigma[x\mapsto d]}(A\to B)$。由定理 3.1，$A$ 的真值与 $d$ 无关，故若 $\models_{I,\sigma}A$ 则 $\models_{I,\sigma[x\mapsto d]}B$ 对一切 $d$ 成立，即 $\models_{I,\sigma}\forall xB$；若 $A$ 假则蕴涵直接为真。
    
    Gen：若 $A$ 在一切赋值下真，则对每个 $d$ 也有 $\models_{I,\sigma[x\mapsto d]}A$，故 $\forall xA$ 真。于是序列中每项在任一满足 $\Gamma$ 的赋值下都真，$\Gamma\models A$。$\square$

!!! abstract "定理 6.2（$\mathrm{K}$ 的完全性）"
    若 $\Gamma\models A$，则 $\Gamma\vdash A$。

??? note "证明"
    **要证**：若 $\Gamma\nvdash A$，则存在解释 $(D,I)$ 与赋值 $\sigma$ 使 $\Gamma$ 全真而 $A$ 假，从而 $\Gamma\not\models A$。
    
    证逆否。设 $\Gamma\nvdash A$，则 $\Gamma\cup\{\neg A\}$ 相容（否则由反证律得 $\Gamma\vdash A$）。把它扩充为极大相容集 $\Delta$（每一步只需判断加入 $D$ 还是 $\neg D$，与命题演算的 Lindenbaum 构造相同）。
    
    **Henkin 扩张**：把语言扩充为 $\mathcal{L}^+$，对每个形如 $\exists xD$ 的闭式添入一个新常元 $c_D$，并把 $\neg D(c_D)\to\forall x\neg D$（即 $\exists xD\to D(c_D)$）加入 $\Delta$；因为新添的公式又会产生新的存在式，这一步需迭代直到语言封闭。所得 $\Delta$ 仍相容，且具有**见证性质**：若 $\exists xD\in\Delta$，则有常元 $c$ 使 $D(c)\in\Delta$。
    
    **构造项模型**：取论域 $D$ 为全体闭项之集（$\mathrm{K}$ 中没有等词，无需取商），令 $I(c)=c$、$I(f)(t_1,\dots,t_n)=f(t_1,\dots,t_n)$，并令 $I(P)(t_1,\dots,t_n)=1\iff P(t_1,\dots,t_n)\in\Delta$。
    
    **真值引理**：对每个闭式 $D$ 有 $I\models D\iff D\in\Delta$。对 $D$ 的结构归纳：原子情形由定义；$\neg$ 与 $\to$ 用极大相容集的性质；$\forall$ 情形用 $\neg\forall xD\simeq\exists x\neg D$ 与见证性质，把“$\forall xD\notin\Delta$”转化为“某常元 $c$ 使 $D(c)\notin\Delta$”，再由归纳假设得到反例。
    
    于是 $I$ 使 $\Delta\supseteq\Gamma$ 全真，而 $\neg A\in\Delta$ 给出 $I\not\models A$，故 $\Gamma\not\models A$。$\square$

完全性证明的关键是**项模型**：论域不是预先给定的数学对象，而是由语言自己的闭项造出来的。这一思想在第 3、4 章会被反复使用——形式算术的模型、Gödel 编码的自指构造都建立在“把语法对象当作个体”之上。

可靠性与完全性合起来给出一个立刻可用的推论：**紧致性定理**（compactness theorem）。若公式集 $\Gamma$ 的每个有限子集都有模型，则 $\Gamma$ 本身有模型。理由是一阶证明只使用有限条假设：若 $\Gamma$ 没有模型，则对任意闭式 $A$ 都空真地有 $\Gamma\models A$ 与 $\Gamma\models\neg A$；由完全性得 $\Gamma\vdash A$ 与 $\Gamma\vdash\neg A$，而这两个证明各自只用到 $\Gamma$ 中有限条假设，合起来仍是 $\Gamma$ 的一个有限子集 $\Gamma_0$，由可靠性 $\Gamma_0$ 没有模型，矛盾。

## 例题

!!! example "例 7.1（可代入条件的必要性）"
    取 $A$ 为 $\exists y\,(y>x)$，$t$ 为 $y$。说明 (K4) 若不要求可代入会出什么错。

??? note "解答"
    $\forall x\exists y(y>x)$ 在自然数解释下为真（每个数都有更大的数）。若允许把 $t=y$ 直接代入，得到 $\exists y(y>y)$，它在任何解释下都为假。
    
    错误出在代入后 $t$ 中的 $y$ 落入 $\exists y$ 的辖域而被约束：原本“存在比 $x$ 大的数”里的 $y$ 是约束变元，代入的 $y$ 却是自由变元，两者被强行混同。这就是 (K4) 必须要求“$t$ 对 $A$ 中的 $x$ 可代入”的原因。$\square$

!!! example "例 7.2（求前束范式）"
    求 $\neg\forall x\bigl(P(x)\to\exists yQ(x,y)\bigr)$ 的前束范式。

??? note "解答"
    先推否定：$\neg\forall xA\simeq\exists x\neg A$，其中 $A=P(x)\to\exists yQ(x,y)$。再用 $\neg(B\to C)\simeq B\land\neg C$，得 $\exists x\bigl(P(x)\land\neg\exists yQ(x,y)\bigr)$。
    
    继续推：$\neg\exists yQ(x,y)\simeq\forall y\neg Q(x,y)$，故原式等值于

    $$\exists x\forall y\bigl(P(x)\land\neg Q(x,y)\bigr).$$

    这已是前束范式：量词全在最前，后面是不含量词的公式。$\square$

## 习题

1. 判断 $\forall x\bigl(P(x)\lor Q(x)\bigr)\to\bigl(\forall xP(x)\lor\forall xQ(x)\bigr)$ 是否有效，并给出证明或反例。
2. 求 $\forall xP(x)\to\exists yQ(y)$ 的前束范式。
3. 说明为什么演绎定理在 $\mathrm{K}$ 中必须要求 $A$ 是闭式，并举出一个反例说明去掉该条件后结论不成立。
4. 证明：若 $\Gamma\models A$ 且 $\Gamma\models A\to B$，则 $\Gamma\models B$；并说明这条性质在可靠性证明中的作用。

??? note "习题答案"
    **1.** 无效。取 $D=\{0,1\}$，$I(P)=\{0\}$，$I(Q)=\{1\}$。对 $d=0$ 有 $P(0)$ 真，对 $d=1$ 有 $Q(1)$ 真，故前件 $\forall x\bigl(P(x)\lor Q(x)\bigr)$ 为真；但 $\forall xP(x)$ 假（$1\notin I(P)$），$\forall xQ(x)$ 也假（$0\notin I(Q)$），后件为假。故该蕴涵不是有效式。
    
    **2.** 先把 $\exists yQ(y)$ 换名为 $\exists zQ(z)$，再用 $(\forall xP(x))\to B\simeq\exists x\bigl(P(x)\to B\bigr)$（$x$ 不在 $B$ 中自由），得 $\exists x\exists z\bigl(P(x)\to Q(z)\bigr)$，即所求前束范式。
    
    **3.** 取 $A=P(x_0)$（非闭式）、$\Gamma=\varnothing$。由 Gen 得 $\vdash\forall x_0P(x_0)$，又 $\{P(x_0)\}\vdash P(x_0)$，若演绎定理无条件成立就有 $\vdash P(x_0)\to\forall x_0P(x_0)$。但取 $D=\{0,1\}$、$I(P)=\{0\}$、$\sigma(x_0)=0$ 时前件真后件假，故该式不有效。限制在闭式上就排除了这种把自由变元普遍化的用法。
    
    **4.** 任取使 $\Gamma$ 全真的 $(I,\sigma)$，由 $\Gamma\models A$ 得 $\models_{I,\sigma}A$，由 $\Gamma\models A\to B$ 得 $\models_{I,\sigma}(A\to B)$，按蕴涵的真值定义即得 $\models_{I,\sigma}B$，故 $\Gamma\models B$。可靠性证明中“MP 保真”用的正是这条语义事实：只要每步都是语义真的，整个证明序列的末项也语义真。

## 相关页面

- 前置：[命题演算](propositional.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[形式算术与递归函数](formal-arithmetic.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 应用：[图论中的谓词刻画](../../graph/basics.md)（同构、连通性都是一阶语句）、[NP 完全性](../../misc/np.md)（一阶逻辑的可满足性问题不可判定）
- 附录：[符号表](../../appendix/notation.md)

## 教材出处

教材：*数理逻辑*（214 页扫描版），第 2 章“谓词演算”，PDF p.69–112（2.1 谓词演算的建立、2.2 谓词演算的语义、2.3 $\mathrm{K}$ 的可靠性、2.4 $\mathrm{K}$ 的完全性）。

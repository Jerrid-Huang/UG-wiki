# 测量与不确定关系

态矢量给出概率幅，可观测量由算符表示，但只有通过测量假设才能得到实验读数。本页先定义可观测量与谱分解，再由测量假设给出读数概率与测量后的态更新，随后用期望值与不确定度描述大量重复测量的统计规律。最后给出由对易子控制的不确定度下界，并证明对易的可观测量存在共同本征基。

!!! tip "前置与后续"
    前置：[态矢量与表象](cohen-states-vectors.md)中的态空间、内积与正交归一基；物理图像见[波粒二象性与不确定关系](../quantum/wave-particle.md)。

    后续：[一维定态与能谱](cohen-states-stationary.md)用本页的测量假设把能谱变成读数；[角动量与自旋](cohen-spin.md)把对易关系与谱分解用到角动量上。

## 1. 可观测量与谱分解

经典力学用轨道和连续变化的物理量描述粒子。量子力学里，光谱线只出现在分立的频率上，说明测量结果常常不是连续的数；要把这个事实写进理论，物理量不再用数表示，而用算符表示，本征值才是可能的读数。

要求读数为实数，就要求算符厄米；厄米算符可以按本征子空间作谱分解，把算符写成投影之和。于是“测量得到哪个值、概率多大”这一物理问题，就转化成了态的展开系数与投影算子的矩阵元。

!!! abstract "定义 1.1（可观测量与谱分解）"
    若算符 $A$ 满足 $A^{\dagger}=A$（$A^{\dagger}$ 为 $A$ 的厄米共轭），称 $A$ 为**厄米算符**（Hermitian operator）；描述可观测物理量的厄米算符称为**可观测量**（observable）。设 $A$ 的谱为离散的 $\{a_n\}$，$P_n$ 为到本征值 $a_n$ 的本征子空间的投影算子，则

    $$A=\sum_n a_n P_n,\qquad P_mP_n=\delta_{mn}P_n,\qquad \sum_n P_n=I,$$

    称为 $A$ 的**谱分解**（spectral decomposition）。以下涉及谱分解的求和均指离散谱情形。

若 $a_n$ 非简并，$P_n=|u_n\rangle\langle u_n|$，谱分解退化为通常的本征展开；简并时 $P_n$ 投影到整个本征子空间，一个读数可能对应多个正交态。

## 2. 测量假设与坍缩

谱分解只是代数陈述。测量假设补上两件事：实验读数取哪个本征值，以及测量后系统处于什么态。经典测量原则上不改变被测对象，量子测量一般会改变态，这一点在测量后的态更新中最明显。

!!! abstract "假设 2.1（测量假设）"
    对归一化态 $|\psi\rangle$ 测量可观测量 $A$，单次测量结果必为某个本征值 $a_n$，其概率为

    $$p_n=\langle\psi|P_n|\psi\rangle.$$

    若 $a_n$ 非简并、对应本征矢 $|u_n\rangle$，则 $p_n=|\langle u_n|\psi\rangle|^2$。测量得到 $a_n$ 后，系统状态立即变为归一化的投影

    $$|\psi'\rangle=\frac{P_n|\psi\rangle}{\sqrt{p_n}}\qquad(p_n>0).$$

    连续谱情形设 $A|a\rangle=a|a\rangle$、$\langle a|a'\rangle=\delta(a-a')$，在 $[a,a+\mathrm{d}a]$ 内找到结果的概率为 $|\langle a|\psi\rangle|^2\,\mathrm{d}a$。

坍缩规则是测量假设中最不“线性”的一条：测量前态可以是多个本征态的叠加，测量后却只剩与读数对应的那一支。它解释了为什么紧接着重测同一物理量必得同一结果——第二次测量前系统已处于与读数对应的本征态（简并时为本征子空间中的投影）。注意只有整体相位无物理意义，展开系数的**相对相位**决定干涉，因此不能被忽略。

## 3. 期望值

单次测量给出随机结果，但同一态上重复测量的平均值是确定的，它只依赖态与算符。

!!! abstract "命题 3.1（期望值公式）"
    设 $A$ 为谱离散的可观测量，$|\psi\rangle$ 为归一化态，$p_n$ 与 $P_n$ 如假设 2.1。测量结果的期望值为

    $$\langle A\rangle=\sum_n a_n p_n=\langle\psi|A|\psi\rangle.$$

??? note "证明"
    **要证**：$\sum_n a_n p_n=\langle\psi|A|\psi\rangle$。

    **已知**：由假设 2.1，$p_n=\langle\psi|P_n|\psi\rangle$；由定义 1.1，$A=\sum_n a_nP_n$ 且投影算子满足 $\sum_nP_n=I$；内积对右变元线性。

    **第一步（代入概率）**：把 $p_n$ 的定义代入加权和：

    $$\sum_n a_n p_n=\sum_n a_n\langle\psi|P_n|\psi\rangle=\langle\psi|\Big(\sum_n a_nP_n\Big)|\psi\rangle.$$

    **第二步（识别算符）**：括号里的和正是 $A$ 的谱分解，于是 $\sum_n a_np_n=\langle\psi|A|\psi\rangle$。

    **结论**：期望值等于 $A$ 在态 $|\psi\rangle$ 上的矩阵元。$\square$

单次读数相对平均值的分散程度由二阶矩给出，下一节把它写成不确定度。

## 4. 不确定度

要把“重复测量的读数分散得多宽”写成一个数，最自然的是均方根偏差；它的量纲与可观测量相同。

!!! abstract "定义 4.1（不确定度）"
    对可观测量 $A$ 与归一化态 $|\psi\rangle$，定义**不确定度**（root mean square deviation）

    $$\Delta A=\sqrt{\langle(A-\langle A\rangle I)^{2}\rangle}=\sqrt{\langle A^{2}\rangle-\langle A\rangle^{2}}.$$

    $\Delta A$ 是测量结果在期望值附近的均方根宽度，量纲与 $A$ 相同。本页统一用“不确定度”，它与“方均根偏差”同义。

## 5. 广义不确定关系

两个量的分散程度受它们的对易子 $[A,B]=AB-BA$ 限制。注意下界依赖具体的态：两个算符不对易，并不意味着每个态上两个不确定度的乘积都大于零；在使 $\langle[A,B]\rangle$ 为零的态上，下界就是零。

!!! abstract "定理 5.1（广义不确定关系）"
    设 $A,B$ 是厄米算符，$|\psi\rangle$ 是任一归一化态，则

    $$\Delta A\,\Delta B\ge\frac{1}{2}\big|\langle[A,B]\rangle\big|,$$

    其中 $\langle[A,B]\rangle=\langle\psi|[A,B]|\psi\rangle$。

??? note "证明"
    **要证**：对任意归一化态，$\Delta A\,\Delta B\ge\frac{1}{2}|\langle[A,B]\rangle|$。

    **已知**：$A,B$ 厄米，故 $\langle A\rangle,\langle B\rangle$ 为实数；记 $\delta A=A-\langle A\rangle I$、$\delta B=B-\langle B\rangle I$，则 $\delta A,\delta B$ 仍厄米且 $[\delta A,\delta B]=[A,B]$；由定义 4.1，$\Delta A=\|\delta A|\psi\rangle\|$、$\Delta B=\|\delta B|\psi\rangle\|$；Schwarz 不等式 $\|u\|\|v\|\ge|\langle u|v\rangle|$。

    **第一步（把不确定度写成范数）**：由 $\delta A$ 厄米，

    $$(\Delta A)^{2}=\langle\psi|\delta A^{2}|\psi\rangle=\|\delta A|\psi\rangle\|^{2},$$

    对 $B$ 重复同样的代入，得 $\Delta B=\|\delta B|\psi\rangle\|$。于是 Schwarz 不等式给出

    $$\Delta A\,\Delta B\ge\big|\langle\psi|\delta A\,\delta B|\psi\rangle\big|.$$

    **第二步（把乘积拆成对称与反对称部分）**：任何两个算符的乘积都可写成

    $$\delta A\,\delta B=\frac{1}{2}\{\delta A,\delta B\}+\frac{1}{2}[\delta A,\delta B],$$

    其中 $\{\delta A,\delta B\}=\delta A\delta B+\delta B\delta A$ 是厄米的，其期望值为实数；$[\delta A,\delta B]=[A,B]$ 是反厄米的，其期望值为纯虚数。

    **第三步（取虚部）**：对任意复数 $z$ 有 $|z|\ge|\operatorname{Im}z|$，故

    $$\big|\langle\psi|\delta A\,\delta B|\psi\rangle\big|\ge\big|\operatorname{Im}\langle\psi|\delta A\,\delta B|\psi\rangle\big|=\frac{1}{2}\big|\langle[A,B]\rangle\big|.$$

    **结论**：合并第一步与第三步得到 $\Delta A\,\Delta B\ge\frac{1}{2}|\langle[A,B]\rangle|$。$\square$

取位置算符 $X$ 与动量算符 $P$（[态矢量与表象](cohen-states-vectors.md)定义 5.1），由正则对易关系 $[X,P]=\mathrm{i}\hbar$，定理 5.1 给出

$$\Delta x\,\Delta p\ge\frac{\hbar}{2},$$

其中 $\Delta x\equiv\Delta X$、$\Delta p\equiv\Delta P$。该不等式取等号当且仅当 $(P-\langle P\rangle I)|\psi\rangle=\mathrm{i}\lambda(X-\langle X\rangle I)|\psi\rangle$（$\lambda\in\mathbb{R}$）；高斯波包是达到下界的最小不确定态，见例 1。

## 6. 相容可观测量与共同本征基

两个可观测量能否同时有确定值，取决于它们是否对易；下面证明对易时的共同本征基，再说明逆命题。

!!! abstract "定理 6.1（对易可观测量有共同本征基）"
    设 $A$ 是谱离散、简并度有限的可观测量，$B$ 是厄米算符且 $[A,B]=0$。则存在由 $A,B$ 共同本征矢组成的正交归一基；此时称 $A$ 与 $B$ **相容**（compatible），二者可以同时测量。

??? note "证明"
    **要证**：$[A,B]=0$ 时存在由 $A,B$ 共同本征矢组成的正交归一基。

    **已知**：由定义 1.1，$A$ 的谱分解为 $A=\sum_a aP_a$，$P_a$ 是到本征子空间 $\mathcal{E}_a$ 的投影；不同本征值的本征子空间互相正交；$B$ 厄米；$[A,B]=0$；每个 $\mathcal{E}_a$ 有限维。

    **第一步（每个本征子空间在 $B$ 下不变）**：取 $|\varphi\rangle\in\mathcal{E}_a$，即 $A|\varphi\rangle=a|\varphi\rangle$。由 $[A,B]=0$，

    $$A(B|\varphi\rangle)=BA|\varphi\rangle=a(B|\varphi\rangle),$$

    故 $B|\varphi\rangle\in\mathcal{E}_a$。于是 $B$ 限制在 $\mathcal{E}_a$ 上是 $\mathcal{E}_a$ 上的厄米算符。

    **第二步（在子空间内对角化）**：在有限维的 $\mathcal{E}_a$ 上，厄米算符 $B$ 有正交归一本征基 $\{|a,\beta\rangle\}$。这些矢量同时满足 $A|a,\beta\rangle=a|a,\beta\rangle$ 与 $B|a,\beta\rangle=b_\beta|a,\beta\rangle$。

    **第三步（拼成整个空间的基）**：对各本征值 $a$ 取并，得到 $\{|a,\beta\rangle\}$；不同 $\mathcal{E}_a$ 互相正交，同一 $\mathcal{E}_a$ 内的基已正交归一，故并集是整个态空间的正交归一基。

    **结论**：$A$ 与 $B$ 可同时对角化。$\square$

反之，若存在共同本征基，则 $[A,B]$ 作用在每个基矢上为零，故 $[A,B]=0$ 是必要条件；$[A,B]\ne0$ 时两个量不能同时取确定值，也不存在同时取值的联合概率，不能把分别测得的概率相乘当作联合概率。

## 例题

!!! example "例 1（高斯波包达到不确定度下界）"
    设 $t=0$ 时一维粒子的波函数为 $\psi(x)=N\mathrm{e}^{-x^{2}/(2a^{2})}$，$a>0$。(1) 求归一化常数 $N$；(2) 求 $\Delta x$；(3) 求动量表象波函数 $\tilde{\psi}(p)$ 与 $\Delta p$；(4) 验证不确定关系取等号。

??? note "解答"
    **(1) 归一化**：由 $\int\mathrm{e}^{-x^{2}/a^{2}}\mathrm{d}x=a\sqrt{\pi}$ 得 $N=(\pi a^{2})^{-1/4}$。

    **(2) 位置宽度**：$\langle x\rangle=0$，且

    $$\langle x^{2}\rangle=N^{2}\int x^{2}\mathrm{e}^{-x^{2}/a^{2}}\mathrm{d}x=\frac{1}{a\sqrt{\pi}}\cdot\frac{a^{3}\sqrt{\pi}}{2}=\frac{a^{2}}{2},$$

    故 $\Delta x=a/\sqrt{2}$。

    **(3) 动量表象**：用[态矢量与表象](cohen-states-vectors.md)定义 5.1 的傅里叶核做高斯积分，

    $$\tilde{\psi}(p)=\frac{N}{\sqrt{2\pi\hbar}}\int\mathrm{e}^{-\mathrm{i}px/\hbar}\mathrm{e}^{-x^{2}/(2a^{2})}\mathrm{d}x=\frac{Na}{\sqrt{\hbar}}\mathrm{e}^{-a^{2}p^{2}/(2\hbar^{2})},$$

    故 $\langle p\rangle=0$、$\Delta p=\hbar/(\sqrt{2}a)$。

    **(4) 验证**：$\Delta x\,\Delta p=\frac{a}{\sqrt{2}}\cdot\frac{\hbar}{\sqrt{2}a}=\frac{\hbar}{2}$，达到定理 5.1 的下界。高斯波包是最小不确定态。

## 习题

1. 设 $A$ 是厄米算符，$|\psi\rangle$ 归一化。证明 $\langle A\rangle$ 为实数，并证明 $\Delta A=0$ 当且仅当 $|\psi\rangle$ 是 $A$ 的本征矢。

2. 设 $A,B$ 是厄米算符。证明 $\langle[A,B]\rangle$ 为纯虚数；并说明当 $[A,B]=0$ 时定理 5.1 给出的下界为 $0$，这与定理 6.1 中共同本征基上两个量同时取确定值一致。

??? note "习题答案"
    **1.** 由 $A^{\dagger}=A$，$\langle A\rangle^{*}=\langle\psi|A|\psi\rangle^{*}=\langle\psi|A^{\dagger}|\psi\rangle=\langle A\rangle$，故为实数。又 $\langle\psi|(A-\langle A\rangle I)^{2}|\psi\rangle=\|(A-\langle A\rangle I)|\psi\rangle\|^{2}$，故 $\Delta A=0$ 等价于 $(A-\langle A\rangle I)|\psi\rangle=0$，即 $A|\psi\rangle=\langle A\rangle|\psi\rangle$，也就是 $|\psi\rangle$ 是 $A$ 的本征矢。

    **2.** 取共轭并用 $A^{\dagger}=A$、$B^{\dagger}=B$：

    $$\langle[A,B]\rangle^{*}=\langle\psi|(AB-BA)^{\dagger}|\psi\rangle=\langle\psi|BA-AB|\psi\rangle=-\langle[A,B]\rangle,$$

    故 $\langle[A,B]\rangle$ 为纯虚数。当 $[A,B]=0$ 时下界 $\frac{1}{2}\big|\langle[A,B]\rangle\big|=0$；由定理 6.1，$A,B$ 有共同本征基，取基中一个矢量作态，两个量同时有确定值，$\Delta A=\Delta B=0$，下界被取到。

## 相关页面

- 概览：[态、表象与测量](cohen-states.md)——本页所属的三页总览。
- 前置：[态矢量与表象](cohen-states-vectors.md)——ket、基展开与封闭关系。
- 下一个主题：[一维定态与能谱](cohen-states-stationary.md)——测量假设在能量与一维模型上的应用。
- 平行路线：[形式体系与态矢量](formalism.md)——公设式的测量假设与不确定关系。
- 入门图像：[物理量的测量与算符](../quantum/measurement.md)——同一组概念的直观版。
- 进阶：[表象、绘景与矩阵力学](pictures.md)——测量与坍缩在三种绘景下的表述。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

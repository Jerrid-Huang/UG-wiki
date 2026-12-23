# 交换对称性与多电子原子

电子是**全同粒子**（identical particles）：任意两个电子无法通过内禀性质区分。多电子波函数在交换任意两个电子时只能整体变号，这条交换对称性（exchange symmetry）给出 Pauli 不相容原理，进而决定核外电子的壳层结构与元素周期表。本页从交换算符出发，建立多电子原子的自旋耦合、电子填充与精细结构描述。

!!! tip "前置与后续"
    前置：[自旋与泡利矩阵](spin.md) 中的自旋算符与泡利矩阵，[氢原子与角动量](hydrogen.md) 中的量子数 $(n,l,m_l)$ 与能级公式。
    后续：[二能级体系与量子信息](qubit.md) 用单态与三重态构造纠缠态与 Bell 基。

## 1. 全同粒子与交换对称性

宏观物体总能通过位置、速度等细节区分，而同一类微观粒子的静止质量、电荷、自旋（spin）完全相同。交换两个电子不产生任何可观测效应，却可能改变多体波函数。

### 1.1 交换算符

!!! abstract "定义 1.1（交换算符与交换对称性假设）"
    对全同粒子，记 $q_i=(\boldsymbol r_i,\sigma_i)$ 为第 $i$ 个粒子的空间与自旋坐标。交换算符 $\hat P_{12}$ 的作用为

    $$\hat P_{12}\psi(q_1,q_2)=\psi(q_2,q_1).$$

    若 $\hat P_{12}\psi=+\psi$，称 $\psi$ 为交换**对称**态；若 $\hat P_{12}\psi=-\psi$，称为交换**反对称**态。全同粒子的多体波函数在交换任意两个粒子时必须取对称或反对称，这就是**交换对称性假设**。

!!! abstract "定理 1.1（交换算符的本征值）"
    对全同粒子，$\hat P_{12}^{2}=\hat I$，故 $\hat P_{12}$ 的本征值只能为 $\lambda=\pm1$；两个单粒子态的乘积可按对称或反对称方式组合：

    $$\hat P_{12}\psi_S=+\psi_S,\qquad \hat P_{12}\psi_A=-\psi_A.$$

??? note "证明"
    **要证**：由 $\hat P_{12}^{2}=\hat I$ 得 $\lambda^{2}=1$、$\lambda=\pm1$；两个单粒子态的乘积可按对称或反对称方式组合。

    设 $\hat P_{12}\psi=\lambda\psi$，由 $\hat P_{12}^{2}\psi=\psi$ 得 $\lambda^{2}\psi=\psi$。波函数不恒为零，故 $\lambda^{2}=1$，$\lambda=\pm1$。

    若两粒子分别处于单粒子态 $\phi_\alpha,\phi_\beta$，则

    $$\psi_{S,A}=\frac{1}{\sqrt{2}}\left[\phi_\alpha(q_1)\phi_\beta(q_2)\pm\phi_\alpha(q_2)\phi_\beta(q_1)\right]$$

    分别满足 $\hat P_{12}\psi_S=\psi_S$、$\hat P_{12}\psi_A=-\psi_A$。若 $\alpha=\beta$，反对称组合恒为零。

    **结论**：交换算符的本征值只有 $\pm1$，两个单粒子态的乘积可组合成对称态与反对称态。 $\square$

### 1.2 费米子与玻色子

!!! abstract "定义 1.2（费米子与玻色子）"
    自旋为半整数（$1/2,3/2,\cdots$）的全同粒子，多体波函数必须交换反对称，称为**费米子**（fermion），服从 Fermi–Dirac 统计；自旋为整数（$0,1,2,\cdots$）的全同粒子，波函数交换对称，称为**玻色子**（boson），服从 Bose–Einstein 统计。电子是费米子。

## 2. Pauli 不相容原理

交换反对称性对多电子原子给出一条不能违反的限制，它决定了原子中电子的排布方式。

### 2.1 交换反对称性的限制

!!! abstract "定理 2.1（Pauli 不相容原理）"
    原子中不可能有两个电子具有完全相同的四个量子数 $(n,l,m_l,m_s)$（依次为主量子数、角量子数、磁量子数与自旋磁量子数）。等价地说，多电子波函数对任意两个电子的交换都是反对称的。

??? note "证明"
    **要证**：若两个电子占据同一单粒子态，波函数同时满足 $\hat P_{ij}\psi=+\psi$ 与 $\hat P_{ij}\psi=-\psi$，故只能 $\psi\equiv0$。

    设第 $i$ 个与第 $j$ 个电子处于同一个单粒子态 $\phi$，则多体波函数中该两粒子的坐标只能以 $\phi(q_i)\phi(q_j)$ 的形式出现。交换 $i,j$ 不改变这一因子，故 $\hat P_{ij}\psi=+\psi$；但电子是费米子，要求 $\hat P_{ij}\psi=-\psi$。两式同时成立只能有 $\psi\equiv0$，即这样的态不存在。

    **结论**：两个电子不能占据同一单粒子态；等价地，多电子波函数必须交换反对称。 $\square$

Pauli 原理只适用于费米子；玻色子的多体波函数交换对称，不受这一限制。

### 2.2 Slater 行列式

!!! abstract "定义 2.1（Slater 行列式）"
    对 $N$ 个电子，反对称波函数可用 **Slater 行列式**（Slater determinant）构造：
    
    $$\Psi(q_1,\dots,q_N)=\frac{1}{\sqrt{N!}}\det[\phi_{\alpha_i}(q_j)],$$
    
    其中 $\phi_{\alpha_i}$ 为第 $i$ 个电子占据的单粒子自旋轨道。行列式两行相同则自动为零，Pauli 原理于是成为线性代数的直接推论；电子“标号”只是计算时的便利，物理结果必须对交换不变。

## 3. 自旋单态与三重态

两个自旋 $1/2$ 的电子可以耦合出总自旋 $S=0$ 或 $S=1$。记约化 Planck 常量 $\hbar=h/(2\pi)$，其中 $h=6.62607015\times10^{-34}\ \mathrm{J\,s}$；记 $|\!\uparrow\rangle$、$|\!\downarrow\rangle$ 为 $m_s=+1/2,-1/2$ 的单电子自旋态，记两电子总自旋本征态为 $|S,M_S\rangle$（$M_S$ 为总自旋磁量子数）。

### 3.1 两个自旋 1/2 的耦合

!!! abstract "定理 3.1（单态与三重态）"
    两个自旋 $1/2$ 的粒子耦合后，总自旋 $\hat{\boldsymbol S}=\hat{\boldsymbol s}_1+\hat{\boldsymbol s}_2$ 的量子数只能取 $S=0$ 或 $S=1$。$S=0$ 的态只有一个，交换反对称，称为**单态**（singlet）：

    $$|0,0\rangle=\frac{1}{\sqrt{2}}\left(|\!\uparrow\rangle_1|\!\downarrow\rangle_2-|\!\downarrow\rangle_1|\!\uparrow\rangle_2\right).$$

    $S=1$ 的态有三个，交换对称，称为**三重态**（triplet）：$|1,1\rangle=|\!\uparrow\uparrow\rangle$，$|1,-1\rangle=|\!\downarrow\downarrow\rangle$，$|1,0\rangle=\frac{1}{\sqrt{2}}\left(|\!\uparrow\downarrow\rangle+|\!\downarrow\uparrow\rangle\right)$。

??? note "推导"
    **目标**：在非耦合表象中写出 $\hat S^{2}$ 的 $4\times4$ 矩阵并把它对角化，得到本征值 $2\hbar^{2}$ 与 $0$，从而得到 $S=1$ 的三个对称态与 $S=0$ 的反对称态。

    在非耦合表象 $\{|\!\uparrow\uparrow\rangle,|\!\uparrow\downarrow\rangle,|\!\downarrow\uparrow\rangle,|\!\downarrow\downarrow\rangle\}$ 中写出 $\hat S^{2}$ 的矩阵。利用 $\hat S^{2}=\hat s_1^{2}+\hat s_2^{2}+2\hat{\boldsymbol s}_1\cdot\hat{\boldsymbol s}_2$、$2\hat{\boldsymbol s}_1\cdot\hat{\boldsymbol s}_2=2(\hat s_{1x}\hat s_{2x}+\hat s_{1y}\hat s_{2y}+\hat s_{1z}\hat s_{2z})$，并把升降算符 $\hat s_\pm=\hat s_x\pm i\hat s_y$ 的矩阵元代入，得到

    $$\hat S^{2}=\hbar^{2}\begin{pmatrix}2&0&0&0\\0&1&1&0\\0&1&1&0\\0&0&0&2\end{pmatrix}.$$

    对角化得本征值 $2\hbar^{2}$（对应 $|\!\uparrow\uparrow\rangle$、$|\!\downarrow\downarrow\rangle$ 与对称组合）与 $0$（对应反对称组合）。由 $S(S+1)\hbar^{2}$ 得 $S=1$ 与 $S=0$。

    **结论**：总自旋 $S=1$ 的三个态交换对称，$S=0$ 的单态交换反对称。 $\square$

### 3.2 交换能与氦光谱

对空间对称的态，两电子靠近的概率比独立分布时更大，库仑排斥能升高；空间反对称的态则相反。这种纯粹来自交换对称性的能量差称为**交换能**（exchange energy）。

氦原子基态两电子都占据 $(1s)$ 轨道，空间波函数对称，因此自旋部分必须为反对称的单态；当一电子激发到 $2s$ 时，空间部分反对称的三重态排斥能较低，能量低于对应的单态，氦光谱由此分成单线与三线两套。氢原子基态中电子与质子自旋的耦合给出**超精细结构**（hyperfine structure），能级差 $\Delta E=5.84\times10^{-6}\ \mathrm{eV}$ 对应射电天文中的 $21\ \mathrm{cm}$ 氢线。

## 4. 核外电子填充与周期表

Pauli 原理与壳层结构共同决定电子的填充；本节从壳层容量出发，给出周期表的构造。

### 4.1 壳层容量与填充次序

!!! abstract "定义 4.1（壳层与次壳层）"
    主量子数 $n$ 相同的电子构成**壳层**（shell）；角量子数 $l$ 相同的电子构成**次壳层**（subshell）。次壳层用字母标记：$l=0,1,2,3,4,\cdots$ 依次为 $s,p,d,f,g,\cdots$。

!!! abstract "定理 4.1（壳层与次壳层容量）"
    在 Pauli 原理下，主量子数为 $n$ 的壳层最多容纳 $2n^{2}$ 个电子；角量子数为 $l$ 的次壳层最多容纳 $2(2l+1)$ 个电子。

??? note "推导"
    **目标**：对固定 $n$ 数出 $(l,m_l)$ 的取值个数再乘自旋二重性，算出 $N(n)=2\sum_{l=0}^{n-1}(2l+1)=2n^{2}$ 与次壳层容量 $2(2l+1)$。

    固定 $n$ 时 $l=0,1,\cdots,n-1$，每个 $l$ 有 $2l+1$ 个磁量子数 $m_l=-l,\cdots,l$，每个 $(n,l,m_l)$ 轨道可容纳自旋相反的两个电子，故

    $$N(n)=2\sum_{l=0}^{n-1}(2l+1)=2\left[2\cdot\frac{(n-1)n}{2}+n\right]=2n^{2},$$

    其中用到 $\sum_{l=0}^{n-1}(2l+1)=n^{2}$；同理次壳层容量为 $2(2l+1)$。

    **结论**：壳层容量为 $2n^{2}$，次壳层容量为 $2(2l+1)$。 $\square$

基态电子按能量由低到高填充，能量次序近似由 $n+l$ 决定（$n+l$ 小者先填，$n+l$ 相同时 $n$ 大者能量高）：

$$1s\quad 2s\,2p\quad 3s\,3p\quad 4s\,3d\,4p\quad 5s\,4d\,5p\quad\cdots$$

$4s$ 先于 $3d$ 填充是**能级交错**（level crossing）：$4s$ 电子穿透内层的能力更强、屏蔽更弱。简并轨道（能量相同的轨道）上的电子先单占据且自旋平行，之后才双占据且自旋相反。

### 4.2 周期表

周期长度 $2,8,8,18,18,32,32$ 对应上述填充次序的分段；最外层 $s,p$ 电子决定化学性质，$(n-1)d$ 与 $(n-2)f$ 次壳层给出过渡金属与镧系、锕系元素。

## 5. LS 耦合与精细结构

多电子原子的能级由电子间库仑排斥与自旋–轨道耦合（spin–orbit coupling）共同决定。轻原子中轨道角动量先耦合、自旋再耦合；本节的 LS 耦合就是描述这类原子态的代数语言。

### 5.1 LS 耦合

!!! abstract "定义 5.1（LS 耦合与原子态符号）"
    多电子原子中，各电子的轨道角动量先合成为 $\hat{\boldsymbol L}=\sum_i\hat{\boldsymbol l}_i$，自旋先合成为 $\hat{\boldsymbol S}=\sum_i\hat{\boldsymbol s}_i$，再由 $\hat{\boldsymbol J}=\hat{\boldsymbol L}+\hat{\boldsymbol S}$ 得到总角动量。这种耦合方式称为 **LS 耦合**（LS coupling）；原子态记作 $^{2S+1}L_J$，其中 $L,S,J$ 分别为总轨道、总自旋与总角动量量子数，$L=0,1,2,3,\cdots$ 用 $S,P,D,F,\cdots$ 表示，$J=|L-S|,|L-S|+1,\cdots,L+S$，每个 $J$ 含 $2J+1$ 个总磁量子数 $M_J$ 态。

同一组态的不同 $(L,S)$ 项由库仑排斥分开，自旋–轨道耦合进一步按 $J$ 分裂，形成**精细结构**（fine structure）。严格说，精细结构除自旋–轨道耦合外还包含相对论动能修正与 Darwin 项；氢原子中三项同量级。轻元素的 LS 耦合是好的近似，重元素改用单电子的 $\hat{\boldsymbol j}_i=\hat{\boldsymbol l}_i+\hat{\boldsymbol s}_i$ 先耦合的 **jj 耦合**。

### 5.2 等效电子

$n,l$ 相同的电子称为**等效电子**（equivalent electrons）。对两个等效 $p$ 电子（组态 $np^{2}$），不考虑 Pauli 原理时可有 $L=2,1,0$ 与 $S=1,0$ 共六种 $(L,S)$ 组合；Pauli 原理筛去其中一半：

!!! abstract "定理 5.1（等效电子的原子态）"
    两个等效 $p$ 电子在 LS 耦合下若要求总波函数交换反对称，则 $L+S$ 必须为偶数。允许的原子态只有

    $$^{1}S_0,\qquad ^{3}P_0,\ ^{3}P_1,\ ^{3}P_2,\qquad ^{1}D_2,$$

    共 5 个。

??? note "证明"
    **要证**：两等效电子的轨道波函数在交换下乘以 $(-1)^{L}$，与自旋部分对称性相乘后总波函数反对称，故 $L+S$ 必须为偶数，允许的原子态只有 $^{1}S_0$、$^{3}P_{0,1,2}$、$^{1}D_2$ 共 5 个。

    两等效电子的单粒子量子数相同，记相对坐标 $\boldsymbol r_{12}=\boldsymbol r_1-\boldsymbol r_2$；交换两电子等价于 $\boldsymbol r_{12}\to-\boldsymbol r_{12}$，故轨道波函数在交换下乘以 $(-1)^{L}$：$L$ 为偶数时空间对称，$L$ 为奇数时空间反对称。

    自旋部分在 $S=0$ 时交换反对称，在 $S=1$ 时交换对称。总波函数必须是空间与自旋两部分对称性的乘积为反对称，故 $L$ 为偶数时配 $S=0$、$L$ 为奇数时配 $S=1$，即 $L+S$ 为偶数。

    允许的组合为 $(L,S)=(0,0),(1,1),(2,0)$，即 $^{1}S_0$、$^{3}P_{0,1,2}$、$^{1}D_2$，共 $1+3+1=5$ 个原子态。

    **结论**：$np^{2}$ 组态允许的原子态只有 $^{1}S_0$、$^{3}P_{0,1,2}$、$^{1}D_2$ 这 5 个。 $\square$

### 5.3 洪特规则与朗德 g 因子

各原子态的能量次序由**洪特规则**（Hund's rules）给出：(1) $S$ 最大的项能量最低；(2) $S$ 相同时 $L$ 最大的项最低；(3) $S,L$ 都相同时，电子数少于半满取 $J=|L-S|$，多于半满取 $J=L+S$。

!!! abstract "定义 5.2（朗德 g 因子与弱场 Zeeman 能移）"
    多电子原子的**朗德 g 因子**（Landé g factor）为

    $$g_J=1+\frac{J(J+1)-L(L+1)+S(S+1)}{2J(J+1)}.$$

    总磁矩写为 $\mu_J=-g_J\mu_B\hat{\boldsymbol J}/\hbar$，其中 $\mu_B=e\hbar/(2m_e)$ 为玻尔磁子（$e$ 为基本电荷、电子电荷为 $-e$，$m_e$ 为电子质量）。在弱场 $g_J\mu_BB$ 远小于精细结构能级间距、$J$ 仍为好量子数时，能级移动为

    $$\Delta E=M_Jg_J\mu_BB,$$

    其中 $B$ 为外磁场大小。

若磁场使 Zeeman 分裂与精细结构能级间距可比或更大，$L$ 与 $S$ 解耦，进入 Paschen–Back 区，$g_J$ 不再适用。同一 $L,S$ 下相邻 $J$ 能级的间距满足朗德间隔定则 $\Delta E_{J,J-1}\propto J$。

## 例题

!!! example "例 6.1（氦的 $(1s)(1s)$ 与 $(1s)(2s)$ 组态）"
    氦原子的两电子分别为 $(1s)(1s)$ 与 $(1s)(2s)$ 组态时，在 LS 耦合下各能得到哪些原子态？

??? note "解答"
    **解**：$(1s)(1s)$ 两电子等效，$l_1=l_2=0$ 给出 $L=0$；空间波函数相同且对称，由 Pauli 原理自旋部分必须反对称，故只有 $S=0$，原子态为 $^{1}S_0$。

    $(1s)(2s)$ 两电子不等效，$l_1=l_2=0$ 仍有 $L=0$，但 $S=0$ 与 $S=1$ 都允许，得到 $^{1}S_0$ 与 $^{3}S_1$。 $\square$

!!! example "例 6.2（21 cm 氢线的光子频率）"
    氢原子基态超精细分裂为 $\Delta E=5.84\times10^{-6}\ \mathrm{eV}$。求对应光子的频率与波长。

??? note "解答"
    **解**：由 $\Delta E=h\nu$，取 $h=4.136\times10^{-15}\ \mathrm{eV\,s}$（即 $6.626\times10^{-34}\ \mathrm{J\,s}$），得

    $$\nu=\frac{\Delta E}{h}\approx1.41\times10^{9}\ \mathrm{Hz}=1.41\ \mathrm{GHz}.$$

    波长 $\lambda=c/\nu\approx0.212\ \mathrm{m}\approx21.2\ \mathrm{cm}$（取 $c=3.00\times10^{8}\ \mathrm{m/s}$），与射电天文观测的 21 cm 氢线一致。 $\square$

## 习题

1. 计算主量子数 $n=3$ 的壳层最多容纳的电子数，并写出 $3d$ 次壳层的轨道数与最大电子数。
2. 判断 $|\!\uparrow\uparrow\rangle$ 属于单态还是三重态，并计算该态上的 $\langle\hat{\boldsymbol s}_1\cdot\hat{\boldsymbol s}_2\rangle$。

??? note "习题答案"
    **1.** 由定理 4.1，$n=3$ 壳层容量为 $2n^{2}=18$；$3d$ 对应 $l=2$，轨道数 $2l+1=5$，最大电子数 $2(2l+1)=10$。

    **2.** $|\!\uparrow\uparrow\rangle$ 在交换下不变，是 $S=1$ 三重态的成员。利用 $\hat{\boldsymbol s}_1\cdot\hat{\boldsymbol s}_2=\frac{1}{2}(\hat S^{2}-\hat s_1^{2}-\hat s_2^{2})$ 得 $\langle\hat{\boldsymbol s}_1\cdot\hat{\boldsymbol s}_2\rangle=\frac{1}{2}(2-\frac{3}{4}-\frac{3}{4})\hbar^{2}=\frac{1}{4}\hbar^{2}$。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)：单电子量子数与自旋代数。
- 后续：[二能级体系与量子信息](qubit.md)：单态、三重态与 Bell 基。
- 延伸：[量子技术：通信、计算与测量](quantum-tech.md)：多体体系与量子模拟。

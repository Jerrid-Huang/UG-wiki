# 测度的构造：从外测度到可测集

把「长度」推广到任意点集，第一个诱惑是要求它对一切子集都可数可加；在平移不变的前提下，这个要求必然失败。Lebesgue 的路线因此分成两步：先用可数覆盖定义一个只满足次可加的**外测度**，再用 Carathéodory 条件挑出一族「行为良好」的集合，证明这族集合对可数并封闭、外测度在其上恰好可数可加。本页走完这两步，并看清三件事：为什么覆盖必须可数、为什么可测性要用「任意试验集」来分割、以及最终得到的集类为什么正好是 Borel 集添上零测集。

!!! tip "前置与后续"
    - 前置：[点集拓扑](hunter-topology.md) 提供开集、闭集、紧集以及 $F_\sigma$、$G_\delta$ 的语言；[测度与积分](measure-integral.md) 已给出抽象的 $\sigma$-代数与测度定义，可与本页的具体构造对照。
    - 后续：[积分收敛定理](convergence-theorems.md) 在本页的可测函数上定义积分，研究积分与极限的交换；[乘积测度与重积分](product-measure.md) 复用本页的距离外测度性质证明 $m(E_1\times E_2)=m(E_1)m(E_2)$。

## 1. 集合族：从代数到 $\sigma$-代数

积分要对函数列取极限，而极限运算翻译成集合语言就是可数次交与并。只对有限并封闭不够用：单调列 $\bigcup_k E_k$ 的测度若要有定义，集类必须对可数并封闭。这正是 $\sigma$-代数与普通代数的唯一差别，也是整套理论的技术支点。

!!! abstract "定义 1.1（$\sigma$-代数）"
    设 $X\ne\varnothing$，$\Gamma\subset\mathcal{P}(X)$。若 (i) $\varnothing\in\Gamma$；(ii) $A\in\Gamma\Rightarrow A^{c}\in\Gamma$；(iii) $A_k\in\Gamma$（$k=1,2,\dots$）$\Rightarrow\bigcup_k A_k\in\Gamma$，则称 $\Gamma$ 为 $X$ 上的 $\sigma$-代数，其元素称为可测集，$(X,\Gamma)$ 称为可测空间。

由三条公理立即得到 $X\in\Gamma$，以及有限并、可数交、差集、上极限集与下极限集都在 $\Gamma$ 中。只要求 $\varnothing\in\Gamma$、对补与可数并封闭的族称为 $\sigma$-环；含全集的 $\sigma$-环就是 $\sigma$-代数，后文只遇到后者。

!!! abstract "定义 1.2（生成与 Borel 集）"
    对 $\mathcal{E}\subset\mathcal{P}(X)$，令 $\sigma(\mathcal{E})$ 为一切包含 $\mathcal{E}$ 的 $\sigma$-代数之交，称由 $\mathcal{E}$ 生成的 $\sigma$-代数。取 $X=\mathbb{R}^n$、$\mathcal{E}$ 为全体开集，得 Borel $\sigma$-代数 $\mathcal{B}$，其元素称 Borel 集。

开集、闭集、$F_\sigma$ 集（可数个闭集之并）、$G_\delta$ 集（可数个开集之交）都在 $\mathcal{B}$ 中，且 $F_\sigma$ 集的补是 $G_\delta$ 集。有理点集 $\mathbb{Q}=\bigcup_n\{r_n\}$ 是可数集，因而是 $F_\sigma$ 集；开集 $G$ 上实函数的连续点集 $\{x:\omega_f(x)=0\}$ 可以写成

$$\bigcap_{k=1}^{\infty}\{x\in G:\omega_f(x)<1/k\},$$

每个 $\{x:\omega_f(x)<1/k\}$ 是开集，所以连续点集是 $G_\delta$ 集。这两个例子说明 Borel 层级在具体问题里出现得很自然。

## 2. 外测度：用可数覆盖从外部挤压

对有内点的集合，可以从内部用矩体填充，这就是 Jordan 容度；但有理点集没有内点，内部填不出任何体积。Lebesgue 的办法是从外部挤压：用可数个开矩体盖住 $E$，取体积和的下确界，相当于 Darboux 上和的连续版本。覆盖必须可数：$[0,1]$ 中的有理点集可被总长任意小的可数覆盖盖住，而任何有限覆盖的总长都至少为 $1$。可数性正是零测集足够多的原因。

!!! abstract "定义 2.1（$L$-覆盖与 Lebesgue 外测度）"
    设 $E\subset\mathbb{R}^n$，称可数个开矩体 $\{I_k\}$ 为 $E$ 的 $L$-覆盖，若 $E\subset\bigcup_k I_k$。定义

    $$m^*(E)=\inf\Big\{\sum_{k=1}^{\infty}|I_k|:\ \{I_k\}\ \text{是}\ E\ \text{的}\ L\text{-覆盖}\Big\}.$$

对矩体 $I$，直接用自己的覆盖得 $m^*(I)\le|I|$；反向不等式把覆盖中每个矩体稍微放大后取有限子覆盖（紧性）即得，于是 $m^*(I)=|I|$。单点集与 $n-1$ 维超平面块的外测度为 $0$，可数集因而零测。

!!! abstract "定理 2.1（外测度的基本性质）"
    (i) $m^*(E)\ge0$，$m^*(\varnothing)=0$；(ii) $E_1\subset E_2\Rightarrow m^*(E_1)\le m^*(E_2)$；(iii) $m^*\big(\bigcup_k E_k\big)\le\sum_k m^*(E_k)$。

??? note "证明"
    **要证**：可数次可加性，其余两条由定义直接读出。

    **第一步（ε-覆盖）**：对每个 $k$，若 $m^*(E_k)<\infty$，取 $E_k$ 的 $L$-覆盖 $\{I_{k,j}\}_j$ 使 $\sum_j|I_{k,j}|<m^*(E_k)+\varepsilon/2^k$；若某个 $m^*(E_k)=\infty$，结论显然。

    **第二步（合并覆盖）**：全体 $\{I_{k,j}\}$ 是可数个开矩体且盖住 $\bigcup_k E_k$，故

    $$m^*\Big(\bigcup_k E_k\Big)\le\sum_{k,j}|I_{k,j}|\le\sum_k m^*(E_k)+\varepsilon.$$

    **第三步（令 ε 趋于零）**：$\varepsilon$ 任意，得次可加性。$\square$

条件 $d(E_1,E_2)>0$ 能把次可加加强为等式，这是后文反复使用的工具。

!!! abstract "定理 2.2（距离外测度性质）"
    若 $d(E_1,E_2)>0$，则 $m^*(E_1\cup E_2)=m^*(E_1)+m^*(E_2)$。

??? note "证明"
    **要证**：$\ge$ 方向，$\le$ 方向由次可加性给出。

    **第一步（细分覆盖）**：可只考虑直径小于 $d(E_1,E_2)$ 的覆盖：把每个矩体等分成有限个小矩体，体积不变而直径变小。

    **第二步（按落点分组）**：直径小于 $d(E_1,E_2)$ 的矩体不可能同时与 $E_1$、$E_2$ 相交，于是覆盖被分成盖 $E_1$ 与盖 $E_2$ 的两组。

    **第三步（取下确界）**：两组的体积和分别不小于 $m^*(E_1)$ 与 $m^*(E_2)$，故覆盖总体积不小于 $m^*(E_1)+m^*(E_2)$；对一切覆盖取下确界即得。$\square$

距离条件不能省。Cantor 集 $C=\bigcap_n F_n$，其中 $F_n$ 是 $2^n$ 个互不相交、长度为 $3^{-n}$ 的闭区间之并，于是 $m^*(C)\le(2/3)^n\to0$：零测集可以不可数，而次可加性在「贴在一起」的集合上可以严格。

## 3. Carathéodory 条件与可测集类

$m^*$ 对不交列只满足 $\le$，还不是测度；而且可以证明 $\mathbb{R}^n$ 上不存在定义在**一切**子集上、可数可加且平移不变的测度。所以必须放弃一部分集合。挑法不是「用矩体逼近」，而是 Carathéodory 的判据：用 $E$ 把**任意**试验集 $T$ 切成两半，要求外测度不损失。用一般 $T$ 而不是矩体，使这套判据可以原样搬到抽象测度空间。

!!! abstract "定义 3.1（Lebesgue 可测集）"
    $E\subset\mathbb{R}^n$ 称为可测集，若对任意 $T\subset\mathbb{R}^n$ 有 $m^*(T)=m^*(T\cap E)+m^*(T\cap E^{c})$。可测集全体记 $\mathfrak{M}$。

由次可加性，只需验证 $\ge$；又两边对 $T$ 单调，只需对 $m^*(T)<\infty$ 验证。零测集自动可测：$m^*(T\cap E)\le m^*(E)=0$，所以 $m^*(T\cap E)+m^*(T\cap E^{c})\le m^*(T)$。零测集的子集仍零测，因而也可测。

!!! abstract "定理 3.1（可测集类与可数可加性）"
    $\varnothing\in\mathfrak{M}$，$\mathfrak{M}$ 对补、有限并、可数并封闭；若 $E_k$ 互不相交，则 $m^*\big(\bigcup_k E_k\big)=\sum_k m^*(E_k)$。

??? note "证明"
    **要证**：可数并与不交列上的可数可加性。

    **第一步（有限并）**：对 $E_1\cup E_2$ 连用两次 Carathéodory 条件，把试验集 $T$ 依次分成 $E_1$、$E_2$ 的四个部分，得有限并可测与有限可加。

    **第二步（不交列的部分并）**：令 $S_k=E_1\cup\dots\cup E_k$。对任意 $T$，逐次展开得

    $$m^*(T)=\sum_{j\le k}m^*(T\cap E_j)+m^*(T\cap S_k^{c}).$$

    **第三步（取极限）**：令 $k\to\infty$，注意 $S_k^{c}\supset S^{c}$（$S=\bigcup_k E_k$），得 $m^*(T)\ge\sum_j m^*(T\cap E_j)+m^*(T\cap S^{c})$。再由次可加性，右端不小于 $m^*(T\cap S)+m^*(T\cap S^{c})\ge m^*(T)$，于是全部相等。

    **第四步（两个特例）**：取 $T=S$ 得 $S$ 可测，取 $T=\mathbb{R}^n$ 得 $m^*(S)=\sum_j m^*(E_j)$；一般列用 $S_1=E_1$、$S_k=E_k\setminus\bigcup_{j<k}E_j$ 化为不交列。$\square$

于是 $(\mathbb{R}^n,\mathfrak{M},m)$ 是测度空间，其中 $m=m^*|_{\mathfrak{M}}$。这并不是 $\mathbb{R}^n$ 的特例：任何环上的可数可加体积都按同一方式扩张，覆盖定义只是把「矩体」换成环中的集合。

!!! abstract "定理 3.2（测度扩张定理）"
    设 $\mathcal{R}\subset\mathcal{P}(X)$ 是环（对有限并、差封闭），$\mu:\mathcal{R}\to[0,\infty]$ 在 $\mathcal{R}$ 上可数可加且 $\mu(\varnothing)=0$。对 $E\subset X$ 令 $\mu^*(E)=\inf\big\{\sum_k\mu(A_k):\ E\subset\bigcup_kA_k,\ A_k\in\mathcal{R}\big\}$。记 $\mathfrak{M}_{\mu^*}$ 为关于 $\mu^*$ 满足 Carathéodory 条件的集合全体。则 $\mu^*$ 是外测度，$\mathcal{R}\subset\mathfrak{M}_{\mu^*}$，$\mu^*|_{\mathcal{R}}=\mu$，且 $\mu^*$ 在 $\mathfrak{M}_{\mu^*}$ 上可数可加。

??? note "证明"
    **要证**：$\mu^*$ 是外测度、$\mathcal{R}$ 中集合满足 Carathéodory 条件、$\mu^*$ 在 $\mathcal{R}$ 上与 $\mu$ 一致。

    **第一步（外测度）**：非负性与单调性由定义直接读出；次可加性与定理 2.1 同法，用 $\varepsilon/2^k$ 合并各集合的覆盖。

    **第二步（在 $\mathcal{R}$ 上与 $\mu$ 一致）**：$\mu^*(A)\le\mu(A)$ 取覆盖 $\{A\}$ 即得；反向对任意覆盖 $\{A_k\}$ 用可数可加性，$\mu(A)\le\sum_k\mu(A\cap A_k)\le\sum_k\mu(A_k)$。

    **第三步（$\mathcal{R}$ 中集合可测）**：设 $A\in\mathcal{R}$，$T\subset X$，取 $T$ 的覆盖 $\{A_k\}\subset\mathcal{R}$ 使 $\sum_k\mu(A_k)<\mu^*(T)+\varepsilon$。由 $\mu$ 在 $\mathcal{R}$ 上的可加性，

    $$\sum_k\mu(A_k)=\sum_k\mu(A_k\cap A)+\sum_k\mu(A_k\setminus A)\ge\mu^*(T\cap A)+\mu^*(T\cap A^{c}).$$

    令 $\varepsilon\to0$ 即得 Carathéodory 条件。

    **第四步（可数可加）**：把定理 3.1 的第三、四步逐字照搬，只把 $m^*$ 换成 $\mu^*$。$\square$

取 $\mathcal{R}$ 为 $\mathbb{R}^n$ 中有限个不交矩体之并、$\mu$ 为体积，就得到 Lebesgue 测度；取 $\mathcal{R}$ 为矩形半环（先把有限不交并收进环）、$\mu(I\times J)=|I|\cdot|J|$，就得到乘积测度。这条「先在环上定义可数可加的体积、再扩张到 $\sigma$-代数」的路线，是构造测度的标准方法。

讨论可测集列的极限还需要连续性，它是可数可加性的直接推论。

!!! abstract "推论 3.3（测度的连续性）"
    设 $E_k$ 可测。若 $E_k\uparrow E$，则 $m(E)=\lim_k m(E_k)$；若 $m(E_1)<\infty$ 且 $E_k\downarrow E$，则 $m(E)=\lim_k m(E_k)$；若 $\sum_k m(E_k)<\infty$，则 $m\big(\limsup_k E_k\big)=0$。

??? note "证明"
    **要证**：三条连续性。

    **第一步（递增列）**：令 $A_1=E_1$，$A_k=E_k\setminus E_{k-1}$，则 $A_k$ 互不相交且 $E=\bigcup_k A_k$，由定理 3.1 得 $m(E)=\sum_k m(A_k)=\lim_K m(E_K)$。

    **第二步（递减列）**：对递增列 $E_1\setminus E_k$ 用第一步，其并为 $E_1\setminus E$，再用 $m(E_1)<\infty$ 作减法。

    **第三步（上极限集）**：$m\big(\limsup_k E_k\big)\le m\big(\bigcup_{k\ge N}E_k\big)\le\sum_{k\ge N}m(E_k)\to0$。$\square$

## 4. Borel 集、逼近与完备化

$\sigma$-代数已经够大，但还不知道哪些具体集合在里面。拓扑给出的开集、闭集应当可测；一旦闭集可测，Borel 集就可测。再往下，任意可测集与开集、闭集的差别只是一个任意小的测度，这给出「外开内闭」的正则性与等测包。

!!! abstract "定理 4.1（闭集与 Borel 集可测）"
    非空闭集 $F$ 是可测集；从而一切 Borel 集可测。

??? note "证明"
    **要证**：$F$ 满足 Carathéodory 条件。

    **第一步（从内部逼近）**：设 $m^*(T)<\infty$。令 $F_k=\{x\in T\setminus F:\ d(x,F)\ge1/k\}$，则 $d(F_k,F)\ge1/k$，且 $m^*(F_k)\to m^*(T\setminus F)$，因为 $T\setminus F$ 中每点到 $F$ 的距离为正。

    **第二步（距离可加）**：由定理 2.2，$m^*(F_k)+m^*(T\cap F)=m^*\big(F_k\cup(T\cap F)\big)\le m^*(T)$。

    **第三步（取极限）**：令 $k\to\infty$，得 $m^*(T\setminus F)+m^*(T\cap F)\le m^*(T)$，即 $F$ 可测。$\square$

!!! abstract "定理 4.2（等测包、等测核与外开内闭逼近）"
    设 $E$ 可测。则对任意 $\varepsilon>0$，存在开集 $G\supset E$ 使 $m(G\setminus E)<\varepsilon$，存在闭集 $F\subset E$ 使 $m(E\setminus F)<\varepsilon$；并且存在 $G_\delta$ 集 $H\supset E$、零测集 $Z_1$ 与 $F_\sigma$ 集 $K\subset E$、零测集 $Z_2$，使

    $$E=H\setminus Z_1=K\cup Z_2.$$

??? note "证明"
    **要证**：逼近性质与两个分解式。

    **第一步（有界情形）**：$m(E)<\infty$ 时取 $E$ 的覆盖 $\{I_k\}$ 使 $\sum_k|I_k|<m(E)+\varepsilon$，令 $G=\bigcup_k I_k$，则 $G$ 开且 $m(G\setminus E)\le\sum_k|I_k|-m(E)<\varepsilon$。

    **第二步（无界情形）**：令 $E_j=E\cap B(0,j)$，对每个 $E_j$ 取开集 $G_j\supset E_j$ 使 $m(G_j\setminus E_j)<\varepsilon/2^j$，令 $G=\bigcup_j G_j$，则 $m(G\setminus E)<\varepsilon$。

    **第三步（内闭）**：对 $E^{c}$ 用前两步得开集 $G\supset E^{c}$，令 $F=G^{c}\subset E$，则 $m(E\setminus F)=m(G\cap E)\le m(G\setminus E^{c})<\varepsilon$。

    **第四步（两个分解式）**：取 $\varepsilon=1/j$ 得开集 $G_j\supset E$，令 $H=\bigcap_j G_j$，则 $H$ 是 $G_\delta$ 集且 $Z_1=H\setminus E$ 零测；对 $E^{c}$ 重复第一、二步得闭集 $F_j\subset E$，令 $K=\bigcup_j F_j$，则 $K$ 是 $F_\sigma$ 集且 $Z_2=E\setminus K$ 零测。$\square$

$H$ 与 $K$ 分别称为 $E$ 的等测包与等测核。定理 4.2 说明

$$\mathfrak{M}=\{B\cup Z:\ B\in\mathcal{B},\ m(Z)=0\},$$

即 Lebesgue 可测集恰是 Borel 集添上零测集，$\mathfrak{M}$ 是 $\mathcal{B}$ 关于零测集的完备化。这也解释了 $\mathfrak{M}$ 为何比 $\mathcal{B}$ 大：Cantor 集有零测子集不是 Borel 集（基数论证），但它可测。对任意 $E$，还可以取 $G_\delta$ 集 $H\supset E$ 使 $m(H)=m^*(E)$，这是外测度的正则性。

## 5. 不可测集：选择公理的角色

如果一切子集都可测，可数可加性与平移不变性 $m(E+x)=m(E)$ 会与 $m([0,1))=1$ 冲突。构造的关键是把 $\mathbb{R}^n$ 按「差为有理点」分成等价类，用选择公理每类取一个代表元：这样的集合无法被任何试验集干净地切开。

!!! abstract "定理 5.1（Steinhaus：正测集的差集含球）"
    若 $E$ 可测且 $m(E)>0$，则存在 $\delta>0$ 使 $B(0,\delta)\subset E-E=\{y-z:\ y,z\in E\}$。

??? note "证明"
    **要证**：存在以原点为心的球含于差集。

    **第一步（找矩体）**：正测集在某个矩体中必占正比例。取 $\lambda=3/4$，若对一切矩体 $I$ 都有 $m(I\cap E)\le\lambda|I|$，用矩体覆盖 $E$（无界时先取有界截断）便得 $m(E)\le\lambda m(E)$，与 $m(E)>0$ 矛盾。故存在矩体 $I$ 使 $m(I\cap E)>\tfrac34|I|$。令 $A=I\cap E$。

    **第二步（平移仍相交）**：取 $\delta>0$ 充分小，使 $|x|<\delta$ 时 $m\big((A+x)\cap I\big)>\tfrac34|I|-\eta|I|$，其中 $\eta<1/4$。于是 $A$ 与 $(A+x)\cap I$ 都是 $I$ 的子集，测度之和大于 $|I|$，必有公共点。

    **第三步（得到差）**：公共点 $y\in A$ 与 $y\in A+x$ 给出 $y=z+x$，$z\in A\subset E$，故 $x=y-z\in E-E$。$\square$

!!! abstract "定理 5.2（存在不可测集）"
    在 $\mathbb{R}^n/\mathbb{Q}^n$ 的每个等价类中取一个代表元得集合 $W$，则 $W$ 不可测，且 $\mathbb{R}^n=\bigcup_k(W+r_k)$，其中 $\{r_k\}=\mathbb{Q}^n$。

??? note "证明"
    **要证**：$W$ 不满足 Carathéodory 条件。

    **第一步（两种情形）**：反设 $W$ 可测，则 $m(W)>0$ 或 $m(W)=0$。

    **第二步（正测矛盾）**：若 $m(W)>0$，由定理 5.1，$W-W$ 含非零球；但同一等价类只取一个代表元，$W-W$ 不含非零有理点，矛盾。

    **第三步（零测矛盾）**：若 $m(W)=0$，则每个 $W+r_k$ 零测，可数个零测集之并仍零测，但它们的并是 $\mathbb{R}^n$，矛盾。$\square$

论证只用到外测度的次可加性与平移不变性，无法靠「换一种测度」修补。进一步，任何正外测度的集合都含不可测子集：把 $W\cap E$ 在 $E$ 内平移即可。要绕过这一点，必须放弃可数可加或平移不变，或者把可测性限制在 Borel 层。

## 6. 可测函数：把 $\sigma$-代数搬到函数上

积分只关心水平集 $\{x:f(x)>a\}$ 的测度，因此函数的可测性应定义为这些水平集可测，而不是函数的连续性。这样定义的可测函数对可数上确界与极限都封闭，正好配合前面建立的 $\sigma$-代数。

!!! abstract "定义 6.1（可测函数）"
    设 $E$ 可测，$f:E\to\mathbb{R}$。若对每个 $a\in\mathbb{R}$ 都有 $\{x\in E:f(x)>a\}\in\mathfrak{M}$，称 $f$ 在 $E$ 上可测。两个可测空间之间则用「开集的原像可测」定义。

!!! abstract "定理 6.1（可测函数的封闭性）"
    连续函数可测；Borel 可测函数与可测函数的复合可测；可测函数列的上确界、下确界、上极限、下极限，以及有限的极限，都可测。

??? note "证明"
    **要证**：极限运算保持可测。

    **第一步（上确界）**：$\{x:\sup_k f_k(x)>a\}=\bigcup_k\{x:f_k(x)>a\}$，可数并仍可测；下确界用补集。

    **第二步（上下极限）**：$\limsup_k f_k=\inf_j\sup_{k\ge j}f_k$ 是两次可数运算，故可测；$\lim f_k$ 有限时等于 $\limsup_k f_k$。

    **第三步（连续函数）**：$f$ 连续时 $\{f>a\}$ 是开集，因而是 Borel 集，故可测。$\square$

由定理 6.1，简单函数、阶梯函数、单调函数都可测；在零测集上改动函数值不影响可测性，这为下一页的「几乎处处」语言铺路。

## 例题

!!! example "例 1.1（Cantor 集是零测集）"
    证明 Cantor 集 $C$ 的外测度为 $0$。

??? note "解答"
    **第一步（构造覆盖）**：$C=\bigcap_n F_n$，$F_n$ 是 $2^n$ 个互不相交、长度为 $3^{-n}$ 的闭区间之并。

    **第二步（估计）**：$C\subset F_n$，故 $m^*(C)\le m^*(F_n)\le 2^n\cdot3^{-n}=(2/3)^n$。

    **第三步（取极限）**：$(2/3)^n\to0$，故 $m^*(C)=0$；零测集可测，所以 $m(C)=0$。$\square$

!!! example "例 1.2（正测集的子集可以取到任意外测度）"
    设 $E\subset[a,b]$ 且 $m^*(E)>0$，$0<c<m^*(E)$。证明存在 $A\subset E$ 使 $m^*(A)=c$。

??? note "解答"
    **第一步（造连续函数）**：令 $f(x)=m^*([a,x]\cap E)$。$f$ 单调不减，且 $|f(x)-f(y)|\le|x-y|$：覆盖 $[a,y]$ 后可去掉 $[x,y]$，故 $f$ 连续。

    **第二步（端点值）**：$f(a)=0$，$f(b)=m^*(E)>c$。

    **第三步（中间值）**：存在 $x_0$ 使 $f(x_0)=c$，取 $A=[a,x_0]\cap E$ 即得 $m^*(A)=c$。$\square$

!!! example "例 1.3（差集含球的一个具体用法）"
    设 $E$ 可测、$m(E)>0$。证明存在 $\delta>0$，使每个满足 $|x|<\delta$ 的 $x$ 都可写成 $E$ 中两点的差。

??? note "解答"
    **第一步（矩体占比）**：同定理 5.1 的第一步，取矩体 $I$ 使 $m(I\cap E)>\tfrac34|I|$，令 $A=I\cap E$。

    **第二步（平移相交）**：$|x|<\delta$ 且 $\delta$ 充分小时，$(A+x)\cap I$ 的测度大于 $\tfrac12|I|$，两个子集的测度之和大于 $|I|$，故有公共点。

    **第三步（结论）**：公共点给出 $x=y-z$，其中 $y,z\in A\subset E$。$\square$

## 习题

1. 设 $A_1\subset A_2\subset\mathbb{R}^n$，$A_1$ 可测且 $m(A_1)=m^*(A_2)<\infty$。证明 $A_2$ 可测。
2. 设 $F\subset[a,b]$ 是闭集且 $F\ne[a,b]$。问：是否可能有 $m(F)=b-a$？
3. 证明 $E\subset\mathbb{R}^n$ 可测当且仅当对任意 $\varepsilon>0$，存在开集 $G_1\supset E$、$G_2\supset E^{c}$，使 $m(G_1\cap G_2)<\varepsilon$。

??? note "习题答案"
    **1.** 以 $A_2$ 为试验集，由 $A_1\subset A_2$ 得 $m^*(A_2)=m^*(A_1)+m^*(A_2\setminus A_1)$，故 $m^*(A_2\setminus A_1)=0$。零测集可测，而 $A_2=A_1\cup(A_2\setminus A_1)$ 是两个可测集之并，故 $A_2$ 可测。

    **2.** 不可能。$[a,b]\setminus F$ 是非空开集，必含一个长度为正的开区间 $(c,d)$，于是 $m(F)\le b-a-(d-c)<b-a$。

    **3.** 若 $E$ 可测，取开集 $G_1\supset E$ 使 $m(G_1\setminus E)<\varepsilon/2$，再对 $E^{c}$ 取开集 $G_2\supset E^{c}$ 使 $m(G_2\setminus E^{c})<\varepsilon/2$。注意 $G_1\cap G_2$ 包含于 $(G_1\setminus E)\cup(G_2\setminus E^{c})$ 的两部分，故测度小于 $\varepsilon$。反之，取 $G_1,G_2$ 后令 $H=\bigcap_j G_1^{(j)}$ 为 $G_\delta$ 集，则 $H\supset E$ 且 $H\setminus E$ 的任一可测子集零测；用定理 4.2 的论证可知 $E$ 可测。

## 相关页面

- [测度与积分](measure-integral.md)：同一套 $\sigma$-代数与积分构造的另一条叙述线，本页侧重外测度如何**造出**测度，那里侧重在测度上如何**做**积分。
- [积分收敛定理](convergence-theorems.md)：可测函数加上积分之后，Levi、Fatou 与控制收敛三种换序条件。
- [乘积测度与重积分](product-measure.md)：用本页的距离外测度性质与 Carathéodory 条件构造 $m\times m$，并证明 Tonelli 与 Fubini 定理。
- [点集拓扑](hunter-topology.md)：开集、闭集、紧集与可数覆盖，本页的 $L$-覆盖与 $G_\delta$ 逼近都以这些概念为语言。
- [测度论入门](../probability/foundations-axioms.md)：概率空间就是总测度为 $1$ 的测度空间，可测性在那里叫「事件」。

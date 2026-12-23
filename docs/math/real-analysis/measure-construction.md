# 测度的构造：从外测度到可测集

把「长度」推广到任意点集时，若要求一切子集都可测并保持可数可加与平移不变，就会与 $m([0,1])=1$ 冲突；Lebesgue 的路线是先定义一个只满足次可加性的外测度，再用 Carathéodory 条件挑出可测集，在其上恢复可数可加。本页沿「$\sigma$-代数与 Borel 集 → 外测度 → Carathéodory 可测 → 测度扩张 → Borel 逼近 → 不可测集 → 可测函数」展开这条构造；[测度与积分](measure-integral.md) 从 $\sigma$-代数与测度直接走向积分，是同一批结论的紧凑路线，两页编号独立、不同，展开深度也更浅。

!!! tip "前置与后续"
    - 前置：[R 的拓扑与连续函数](hunter-topology.md) 的开集、闭集与紧性，其中开集、闭集的定义见其定义 1.1、1.2；[测度与积分](measure-integral.md) 的 $\sigma$-代数与测度定义（定义 1.1、1.2）可与本页的构造对照。
    - 后续：[积分收敛定理：把极限搬进积分号](convergence-theorems.md) 在本页的 Lebesgue 测度与可测函数上研究极限与积分交换；[乘积测度与重积分](product-measure.md) 用本页的距离外测度性质与外测度构造证明乘积测度。
    
## 1. 集合族：σ-代数与 Borel 集

极限运算翻译成集合语言就是可数次交与并；只对有限并封闭的集类不够用，因为单调列 $\bigcup_k E_k$ 的测度要有定义，就必须对可数并封闭。本节建立这套集类语言，并引入后面具体要用到的 Borel 集。

!!! abstract "定义 1.1（$\sigma$-代数）"
    设 $X\ne\varnothing$，$\mathcal P(X)$ 为 $X$ 的幂集，$\mathcal A\subset\mathcal P(X)$。若 (i) $\varnothing\in\mathcal A$；(ii) $A\in\mathcal A\Rightarrow A^c=X\setminus A\in\mathcal A$；(iii) $A_k\in\mathcal A$（$k=1,2,\dots$）$\Rightarrow\bigcup_k A_k\in\mathcal A$，则称 $\mathcal A$ 为 $X$ 上的 **$\sigma$-代数**（$\sigma$-algebra），其元素称为**可测集**（measurable set），$(X,\mathcal A)$ 称为**可测空间**（measurable space）。
    
!!! abstract "定义 1.2（生成与 Borel 集）"
    对 $\mathcal E\subset\mathcal P(X)$，一切包含 $\mathcal E$ 的 $\sigma$-代数之交仍是 $\sigma$-代数，故有最小者，称为由 $\mathcal E$ **生成**的 $\sigma$-代数，记作 $\sigma(\mathcal E)$。取 $X=\mathbb{R}^n$、$\mathcal E$ 为全体开集，所得 $\sigma$-代数称为 **Borel $\sigma$-代数**（Borel $\sigma$-algebra），记作 $\mathcal B(\mathbb{R}^n)$，其元素称为 **Borel 集**（Borel set）。
    
开集、闭集、$F_\sigma$ 集（可数个闭集之并）与 $G_\delta$ 集（可数个开集之交）都属于 $\mathcal B(\mathbb{R}^n)$，且 $F_\sigma$ 集的补是 $G_\delta$ 集。

## 2. 外测度：用可数覆盖从外部挤压

有理点集没有内点，从内部用矩体填充得不到体积；Lebesgue 的办法是用可数个开矩体从外部盖住集合，再取体积和的下确界。覆盖必须可数：例如 $[0,1]$ 中的有理点集可被总长任意小的可数覆盖盖住，而任何有限覆盖的总长都至少为 $1$。

!!! abstract "定义 2.1（$L$-覆盖与 Lebesgue 外测度）"
    称 $I=\prod_{j=1}^n(a_j,b_j)$ 为**开矩体**，$|I|=\prod_{j=1}^n(b_j-a_j)$ 为其体积。设 $E\subset\mathbb{R}^n$，若可数个开矩体 $\{I_k\}$ 满足 $E\subset\bigcup_k I_k$，则称 $\{I_k\}$ 为 $E$ 的 **$L$-覆盖**。定义
    
    $$m^*(E)=\inf\Big\{\sum_{k=1}^{\infty}|I_k|:\{I_k\}\ \text{是}\ E\ \text{的}\ L\text{-覆盖}\Big\}.$$
    
    称 $m^*$ 为 **Lebesgue 外测度**（Lebesgue outer measure）。一般地，值在 $[0,\infty]$ 中、满足 $\mu^*(\varnothing)=0$、单调性与可数次可加性的集函数称为**外测度**（outer measure）。
    
对开矩体 $I$ 有 $m^*(I)=|I|$：取自身覆盖得 $\le$；反向对任意 $\varepsilon>0$ 取闭矩体 $K\subset I$ 使 $|K|>|I|-\varepsilon$，把覆盖中的矩体稍微放大后对 $K$ 取有限子覆盖（紧性），再按覆盖矩体的端点细分比较体积和，得 $|K|\le\sum_k|I_k|$，故 $m^*(I)\ge|I|$。单点集外测度为 $0$（用任意小的开矩体覆盖该点）。

!!! abstract "定理 2.1（外测度基本性质）"
    对一切 $E,E_k\subset\mathbb{R}^n$，(i) $m^*(E)\ge0$，$m^*(\varnothing)=0$；(ii) $E_1\subset E_2\Rightarrow m^*(E_1)\le m^*(E_2)$；(iii) $m^*\big(\bigcup_k E_k\big)\le\sum_k m^*(E_k)$。
    
??? note "证明"
    **要证**：(i)–(iii)。
    
    **第一步（前两条）**：非负性与空集零测由定义给出：覆盖体积和总非负，空集可用空覆盖。单调性是因为 $E_1$ 的任一 $L$-覆盖也盖住 $E_2$。
    
    **第二步（次可加）**：若某个 $m^*(E_k)=\infty$，右端为 $\infty$，不等式自动成立。否则对每个 $k$ 取 $E_k$ 的 $L$-覆盖 $\{I_{k,j}\}_j$，使 $\sum_j|I_{k,j}|<m^*(E_k)+\varepsilon/2^k$。
    
    **第三步（合并覆盖）**：全体 $\{I_{k,j}\}$ 是 $\bigcup_kE_k$ 的可数 $L$-覆盖，故
    
    $$m^*\Big(\bigcup_kE_k\Big)\le\sum_{k,j}|I_{k,j}|\le\sum_km^*(E_k)+\varepsilon.$$
    
    令 $\varepsilon\to0$ 得 (iii)。
    
    **结论**：(i)–(iii) 成立。$\square$
    
!!! abstract "定理 2.2（距离外测度性质）"
    设 $E_1,E_2\subset\mathbb{R}^n$，记 $d(E_1,E_2)=\inf\{|x-y|:x\in E_1,y\in E_2\}$。若 $d(E_1,E_2)>0$，则
    
    $$m^*(E_1\cup E_2)=m^*(E_1)+m^*(E_2).$$
    
??? note "证明"
    **要证**：$m^*(E_1\cup E_2)\ge m^*(E_1)+m^*(E_2)$，反向由定理 2.1(iii) 给出。
    
    **第一步（细分覆盖）**：可只考虑直径（最长对角线长度）小于 $d(E_1,E_2)$ 的开矩体：把任一开矩体等分成有限多个小矩体，体积和不变而直径变小。
    
    **第二步（按落点分组）**：直径小于 $d(E_1,E_2)$ 的开矩体不可能同时与 $E_1$、$E_2$ 相交，故任一 $L$-覆盖被分成盖 $E_1$ 的一组与盖 $E_2$ 的一组。
    
    **第三步（取下确界）**：两组体积和分别不小于 $m^*(E_1)$ 与 $m^*(E_2)$，故覆盖总体积不小于 $m^*(E_1)+m^*(E_2)$；对一切覆盖取下确界即得。
    
    **结论**：$m^*(E_1\cup E_2)=m^*(E_1)+m^*(E_2)$。$\square$
    
## 3. Carathéodory 条件与可测集类

$m^*$ 对不交列只满足 $\le$，还不能当作测度；而要求一切子集都可数可加又与平移不变性冲突。于是必须挑选一部分集合。Carathéodory 的判据不用矩体而用任意试验集分割，这样判据可以原样搬到抽象测度空间。

!!! abstract "定义 3.1（Lebesgue 可测集）"
    设 $E\subset\mathbb{R}^n$。若对任意 $T\subset\mathbb{R}^n$ 都有
    
    $$m^*(T)=m^*(T\cap E)+m^*(T\cap E^c),$$
    
    则称 $E$ 为 **Lebesgue 可测集**（Lebesgue measurable set）。可测集全体记作 $\mathcal M$。
    
由次可加性，$m^*(T)\le m^*(T\cap E)+m^*(T\cap E^c)$ 自动成立，故只需验证反向不等式；当 $m^*(T)=\infty$ 时由次可加性右端也为 $\infty$，条件自动成立，因此通常只对 $m^*(T)<\infty$ 检验。若 $m^*(E)=0$，则对任意 $T$ 有 $m^*(T\cap E)=0$、$m^*(T\cap E^c)\le m^*(T)$，故 $E$ 可测；此时称 $E$ 为**零测集**（null set），其子集仍零测，因而也可测。

!!! abstract "定理 3.1（可测集类与可数可加性）"
    $\mathcal M$ 是 $\mathbb{R}^n$ 上的 $\sigma$-代数；若 $E_k\in\mathcal M$ 两两不交，则
    
    $$m^*\Big(\bigcup_kE_k\Big)=\sum_km^*(E_k).$$
    
??? note "证明"
    **要证**：$\mathcal M$ 对补、有限并与可数并封闭，且在不交列上 $m^*$ 可数可加。
    
    **已知**：定义 3.1，定理 2.1。
    
    **第一步（补与有限并）**：取 $E=\varnothing$ 或 $E=\mathbb{R}^n$ 可见 $\varnothing,\mathbb{R}^n\in\mathcal M$；Carathéodory 条件关于 $E$ 与 $E^c$ 对称，故补封闭。设 $E_1,E_2\in\mathcal M$，对任意 $T$ 先按 $E_1$ 分割，再对 $T\cap E_1^c$ 按 $E_2$ 分割，得
    
    $$m^*(T)=m^*(T\cap E_1)+m^*(T\cap E_1^c\cap E_2)+m^*(T\cap(E_1\cup E_2)^c).$$
    
    前两项之和不小于 $m^*(T\cap(E_1\cup E_2))$，故 $E_1\cup E_2\in\mathcal M$；当 $E_1,E_2$ 不交时中间项为 $m^*(T\cap E_2)$，取 $T=E_1\cup E_2$ 得有限可加。
    
    **第二步（不交列）**：设 $E_k\in\mathcal M$ 两两不交，$S_k=\bigcup_{j\le k}E_j$，$S=\bigcup_kE_k$。由第一步对任意 $T$ 有
    
    $$m^*(T)=\sum_{j\le k}m^*(T\cap E_j)+m^*(T\cap S_k^c).$$
    
    令 $k\to\infty$，注意 $S_k^c\supset S^c$，得 $m^*(T)\ge\sum_jm^*(T\cap E_j)+m^*(T\cap S^c)$。
    
    **第三步（证 $S$ 可测）**：由次可加性 $m^*(T\cap S)\le\sum_jm^*(T\cap E_j)$，于是右端不小于 $m^*(T\cap S)+m^*(T\cap S^c)\ge m^*(T)$，故全部相等，$S\in\mathcal M$。取 $T=S$ 得 $m^*(S)=\sum_jm^*(E_j)$。
    
    **第四步（一般列）**：对任意 $E_k\in\mathcal M$，令 $F_1=E_1$、$F_k=E_k\setminus\bigcup_{j<k}E_j$，则 $F_k\in\mathcal M$ 两两不交且 $\bigcup_kF_k=\bigcup_kE_k$，由第二步即得可数并仍可测。
    
    **结论**：$\mathcal M$ 是 $\sigma$-代数，且 $m^*$ 在其上的不交列上可数可加。$\square$
    
记 $m=m^*|_{\mathcal M}$，称 $m$ 为 **Lebesgue 测度**（Lebesgue measure）。由定理 2.1 与 $m=m^*$ 知 $m$ 单调、可数次可加；对 $x\in\mathbb{R}^n$，记 $E+x=\{y+x:y\in E\}$，覆盖平移给出 $m^*(E+x)=m^*(E)$，把定义 3.1 中的试验集换成 $T-x$ 即知 $E+x\in\mathcal M$，故 $m$ 平移不变。

!!! abstract "定理 3.2（测度扩张定理）"
    设 $X\ne\varnothing$，$\mathcal R\subset\mathcal P(X)$ 非空，对有限并、差封闭，$\mu:\mathcal R\to[0,\infty]$ 满足 $\mu(\varnothing)=0$，且当 $A_k\in\mathcal R$ 两两不交、$\bigcup_kA_k\in\mathcal R$ 时 $\mu(\bigcup_kA_k)=\sum_k\mu(A_k)$。对 $E\subset X$ 定义
    
    $$\mu^*(E)=\inf\Big\{\sum_k\mu(A_k):E\subset\bigcup_kA_k,\ A_k\in\mathcal R\Big\}$$
    
    （无覆盖时取 $\infty$），并记 $\mathcal M_{\mu^*}=\{E\subset X:\mu^*(T)=\mu^*(T\cap E)+\mu^*(T\cap E^c)\ \forall T\subset X\}$。则 $\mu^*$ 是外测度，$\mathcal R\subset\mathcal M_{\mu^*}$，$\mu^*$ 在 $\mathcal R$ 上与 $\mu$ 一致，且 $\mathcal M_{\mu^*}$ 是 $\sigma$-代数、$\mu^*$ 在其上可数可加。
    
??? note "证明"
    **要证**：$\mu^*$ 是外测度、$\mathcal R$ 中集合可测且 $\mu^*|_{\mathcal R}=\mu$、$\mathcal M_{\mu^*}$ 是 $\sigma$-代数且 $\mu^*$ 在其上可数可加。
    
    **已知**：定义 3.1，定理 2.1，定理 3.1。
    
    **第一步（外测度）**：非负性由定义；$\mu^*(\varnothing)\le0$ 取空覆盖，故为 $0$；单调性由覆盖的包含关系。次可加性与定理 2.1 同法：对每个 $k$ 取 $E_k$ 的覆盖 $\{A_{k,j}\}_j$ 使 $\sum_j\mu(A_{k,j})<\mu^*(E_k)+\varepsilon/2^k$（若某项为 $\infty$ 则右端为 $\infty$），合并覆盖后令 $\varepsilon\to0$。
    
    **第二步（在 $\mathcal R$ 上与 $\mu$ 一致）**：$A\in\mathcal R$ 时用单集覆盖得 $\mu^*(A)\le\mu(A)$。对任意 $\mathcal R$-覆盖 $\{A_k\}$，由 $\mu$ 的有限可加性先得其在 $\mathcal R$ 上单调；再把 $A=\bigcup_k(A\cap A_k)$ 不交化，用可数可加得 $\mu(A)\le\sum_k\mu(A_k)$，取下确界得 $\mu(A)\le\mu^*(A)$。
    
    **第三步（$\mathcal R$ 中集合可测）**：取 $A\in\mathcal R$ 与 $T\subset X$，设 $\mu^*(T)<\infty$（否则由次可加性条件自动成立），取覆盖 $\{A_k\}\subset\mathcal R$ 使 $\sum_k\mu(A_k)<\mu^*(T)+\varepsilon$。由 $\mu$ 的可加性，
    
    $$\sum_k\mu(A_k)=\sum_k\big(\mu(A_k\cap A)+\mu(A_k\setminus A)\big)\ge\mu^*(T\cap A)+\mu^*(T\cap A^c),$$
    
    令 $\varepsilon\to0$ 即得 Carathéodory 条件。
    
    **第四步（$\sigma$-代数与可数可加）**：取 $E=\varnothing$ 或 $E=X$ 可见 $\varnothing,X\in\mathcal M_{\mu^*}$；补封闭由 Carathéodory 条件关于 $E,E^c$ 对称。有限并封闭与不交列上的可数可加性完全重复定理 3.1 的论证（只用到次可加性），得 $\mathcal M_{\mu^*}$ 是 $\sigma$-代数且 $\mu^*$ 在其上可数可加。
    
    **结论**：$\mu^*$ 满足所述扩张性质。$\square$
    
取 $X=\mathbb{R}^n$、$\mathcal R$ 为有限个半开矩体 $\prod_j(a_j,b_j]$ 之并，且 $\mu$ 为体积，则半开矩体可用略大的开矩体覆盖、开矩体可分割为可数个总体积相同的半开矩体，故 $\mu^*=m^*$，且 $\mathcal R\subset\mathcal M$。取 $\mathcal R$ 为矩形半环的有限并、$\mu(I\times J)=|I|\cdot|J|$，同理得到乘积测度。

!!! abstract "推论 3.3（测度的连续性）"
    设 $E_k$ 为 Lebesgue 可测集。若 $E_1\subset E_2\subset\cdots$ 且 $E=\bigcup_kE_k$，则 $m(E)=\lim_km(E_k)$；若 $E_1\supset E_2\supset\cdots$、$E=\bigcap_kE_k$ 且 $m(E_1)<\infty$，则 $m(E)=\lim_km(E_k)$；若 $\sum_km(E_k)<\infty$，则 $m(\limsup_kE_k)=0$，其中 $\limsup_kE_k=\bigcap_{N}\bigcup_{k\ge N}E_k$。
    
??? note "证明"
    **要证**：三条连续性。
    
    **第一步（递增列）**：令 $A_1=E_1$，$A_k=E_k\setminus E_{k-1}$（$k\ge2$），则 $A_k$ 两两不交且 $E=\bigcup_kA_k$，由定理 3.1 得 $m(E)=\sum_km(A_k)=\lim_K\sum_{k\le K}m(A_k)=\lim_Km(E_K)$。
    
    **第二步（递减列）**：令 $B_k=E_1\setminus E_k$，则 $B_k$ 递增且 $\bigcup_kB_k=E_1\setminus E$；第一步给出 $m(E_1\setminus E)=\lim_km(E_1\setminus E_k)$。因 $m(E_1)<\infty$，用 $m(E_1\setminus F)=m(E_1)-m(F)$ 相减得 $m(E)=\lim_km(E_k)$。
    
    **第三步（上极限）**：由定理 3.1（对不交化后的集合用可数可加性）得 $m$ 可数次可加；对任意 $N$，$\limsup_kE_k\subset\bigcup_{k\ge N}E_k$，故 $m(\limsup_kE_k)\le\sum_{k\ge N}m(E_k)\to0$（$N\to\infty$），于是 $m(\limsup_kE_k)=0$。
    
    **结论**：三条连续性成立。$\square$
    
## 4. Borel 集、逼近与完备化

$\mathcal M$ 已经很大，但还不知道哪些具体集合在其中。拓扑给出的开集、闭集应当可测；一旦开集可测，Borel 集就可测。再往下，任意可测集与开集、闭集的差别只是一个任意小的测度，这给出「外开内闭」的逼近与等测包。

!!! abstract "定理 4.1（闭集与 Borel 集可测）"
    设 $F\subset\mathbb{R}^n$ 为闭集，则 $F\in\mathcal M$；从而 $\mathcal B(\mathbb{R}^n)\subset\mathcal M$。
    
??? note "证明"
    **要证**：闭集与所有 Borel 集都可测。
    
    **已知**：定义 1.2，定理 3.1，定理 3.2。
    
    **第一步（半开矩体可测）**：取定理 3.2 中的 $\mathcal R$ 为有限个半开矩体之并、$\mu$ 为体积；由上面的说明 $\mu^*=m^*$，故 $\mathcal R\subset\mathcal M$。
    
    **第二步（开集可测）**：每个开矩体是可数个半开矩体之并，故开矩体在 $\mathcal M$ 中；每个开集是可数个端点为有理数的开矩体之并，故开集在 $\mathcal M$ 中。
    
    **第三步（闭集与 Borel 集）**：闭集是开集的补，故在 $\mathcal M$ 中；$\mathcal M$ 是 $\sigma$-代数且包含一切开集，故包含由开集生成的 $\mathcal B(\mathbb{R}^n)$。
    
    **结论**：闭集与 Borel 集都可测。$\square$
    
由前面验证的 $m^*(I)=|I|$ 与 $m=m^*|_{\mathcal M}$，现在每个开矩体 $I$ 的 Lebesgue 测度正好是体积 $|I|$，例如 $m((0,1)^n)=1$。

!!! abstract "定理 4.2（等测包、等测核与外开内闭逼近）"
    设 $E\in\mathcal M$。则对任意 $\varepsilon>0$，存在开集 $G\supset E$ 使 $m(G\setminus E)<\varepsilon$，存在闭集 $F\subset E$ 使 $m(E\setminus F)<\varepsilon$；并且存在 $G_\delta$ 集 $H\supset E$、零测集 $Z_1$ 与 $F_\sigma$ 集 $K\subset E$、零测集 $Z_2$，使
    
    $$E=H\setminus Z_1=K\cup Z_2.$$
    
??? note "证明"
    **要证**：开逼近、闭逼近与两个分解式。
    
    **第一步（$m(E)<\infty$ 时的开逼近）**：取 $E$ 的 $L$-覆盖 $\{I_k\}$ 使 $\sum_k|I_k|<m(E)+\varepsilon$，令 $G=\bigcup_kI_k$。则 $G$ 开、可测、$E\subset G$，且由定理 3.1 与 $m(E)<\infty$，
    
    $$m(G\setminus E)=m(G)-m(E)\le\sum_k|I_k|-m(E)<\varepsilon.$$
    
    **第二步（无界情形）**：令 $E_j=E\cap B(0,j)$，其中 $B(0,j)=\{x:|x|<j\}$。则 $E_j\in\mathcal M$、$m(E_j)<\infty$（$E_j$ 被有限体积的矩体盖住）且 $E_j\uparrow E$。对每个 $j$ 用第一步取开集 $G_j\supset E_j$ 使 $m(G_j\setminus E_j)<\varepsilon/2^j$，令 $G=\bigcup_jG_j$；则 $G\setminus E\subset\bigcup_j(G_j\setminus E_j)$，故 $m(G\setminus E)<\varepsilon$。
    
    **第三步（内闭逼近）**：对 $E^c$ 用第二步得开集 $G\supset E^c$ 使 $m(G\setminus E^c)<\varepsilon$，令 $F=G^c\subset E$，则 $F$ 闭且 $m(E\setminus F)=m(G\setminus E^c)<\varepsilon$。
    
    **第四步（等测包与等测核）**：取 $\varepsilon=1/j$，由第二、三步得开集 $G_j\supset E$ 与闭集 $F_j\subset E$，满足 $m(G_j\setminus E)<1/j$、$m(E\setminus F_j)<1/j$。令
    
    $$H=\bigcap_{j=1}^{\infty}G_j,\qquad K=\bigcup_{j=1}^{\infty}F_j.$$
    
    则 $H$ 为 $G_\delta$ 集、$K$ 为 $F_\sigma$ 集，$H\supset E$、$K\subset E$；又 $H\setminus E\subset G_j\setminus E$、$E\setminus K\subset E\setminus F_j$，故 $m(H\setminus E)=m(E\setminus K)=0$。令 $Z_1=H\setminus E$、$Z_2=E\setminus K$ 即得两个分解式。
    
    **结论**：开逼近、闭逼近与两个分解式都成立。$\square$
    
$H$ 与 $K$ 分别称为 $E$ 的**等测包**与**等测核**。由 $E=K\cup Z_2$ 得每个可测集都是 Borel 集与零测集之并，反之 Borel 集与零测集之并仍可测，即 $\mathcal M$ 是 $\mathcal B(\mathbb{R}^n)$ 关于零测集的完备化：

$$\mathcal M=\{B\cup Z:B\in\mathcal B(\mathbb{R}^n),\ m(Z)=0\}.$$

## 5. 不可测集：选择公理的角色

要求一切子集都可测，则平移不变性会把 $[0,1]$ 的测度逼成矛盾。构造不可测集的关键，是把实数按「差为有理数」分成等价类，并用选择公理从每类取一个代表元；这样的集合无法被任何试验集干净地切开。

!!! abstract "定理 5.1（Steinhaus：正测集的差集含球）"
    设 $E\subset\mathbb{R}^n$ 可测且 $m(E)>0$，记 $E-E=\{y-z:y,z\in E\}$。则存在 $\delta>0$ 使 $B(0,\delta)=\{x:|x|<\delta\}\subset E-E$。
    
??? note "证明"
    **要证**：存在 $\delta>0$ 使 $B(0,\delta)\subset E-E$。
    
    **第一步（取正测的有界子集）**：若对每个 $R>0$ 都有 $m(E\cap B(0,R))=0$，则 $E=\bigcup_{R=1}^{\infty}(E\cap B(0,R))$ 也零测，矛盾。取 $R$ 使 $E_0=E\cap B(0,R)$ 满足 $0<m(E_0)<\infty$（$E_0$ 有界，被体积有限的矩体盖住）。
    
    **第二步（找占比矩体）**：若对每个开矩体 $I$ 都有 $m(I\cap E)\le\frac34|I|$，取 $E_0$ 的 $L$-覆盖 $\{I_k\}$ 使 $\sum_k|I_k|<m(E_0)+\varepsilon$，由定理 3.1 的可数次可加性得
    
    $$m(E_0)\le\sum_km(E_0\cap I_k)\le\frac34\sum_k|I_k|<\frac34(m(E_0)+\varepsilon).$$
    
    令 $\varepsilon\to0$ 得 $m(E_0)\le\frac34m(E_0)$，矛盾。故存在开矩体 $I$ 使 $m(I\cap E)>\frac34|I|$。令 $A=I\cap E$。
    
    **第三步（平移后仍相交）**：由平移不变性 $m(A+x)=m(A)$。取 $\delta>0$ 使 $|x|<\delta$ 时 $m((I+x)\setminus I)<\frac18|I|$；这是可能的，因为 $(I+x)\setminus I$ 落在 $I$ 边界厚 $|x|$ 的邻域内，其测度随 $|x|\to0$ 趋于 $0$。于是
    
    $$m((A+x)\cap I)\ge m(A+x)-m((I+x)\setminus I)>m(A)-\frac18|I|>\frac58|I|.$$
    
    **第四步（得到差向量）**：$A$ 与 $(A+x)\cap I$ 都是 $I$ 的可测子集，测度之和大于 $\frac34|I|+\frac58|I|>|I|=m(I)$，故必有公共点 $y$。于是 $y\in A\subset E$ 且 $y=z+x$ 对某个 $z\in A\subset E$ 成立，即 $x=y-z\in E-E$；因此 $B(0,\delta)\subset E-E$。
    
    **结论**：存在 $\delta>0$ 使 $B(0,\delta)\subset E-E$。$\square$
    
!!! abstract "定理 5.2（存在不可测集）"
    在 $\mathbb{R}^n$ 上定义等价关系 $x\sim y\iff x-y\in\mathbb{Q}^n$。用选择公理在每个等价类中取一个代表元，组成集合 $W$。则 $W\notin\mathcal M$，且
    
    $$\mathbb{R}^n=\bigcup_{r\in\mathbb{Q}^n}(W+r),$$
    
    其中 $W+r=\{w+r:w\in W\}$，各平移互不相交。
    
??? note "证明"
    **要证**：$W$ 不可测。
    
    **第一步（覆盖、不交与反设）**：每个 $x$ 与所在类的代表元相差有理向量，故 $\mathbb{R}^n=\bigcup_{r\in\mathbb{Q}^n}(W+r)$；若 $W+r$ 与 $W+s$ 相交，则两代表元相差有理向量，只能重合，故 $r=s$，平移互不相交。反设 $W\in\mathcal M$，则 $m(W)>0$ 或 $m(W)=0$。
    
    **第二步（正测矛盾）**：若 $m(W)>0$，由定理 5.1 存在 $\delta>0$ 使 $B(0,\delta)\subset W-W$。取非零的 $q\in\mathbb{Q}^n$ 使 $|q|<\delta$。则 $q=y-z$ 对某些 $y,z\in W$ 成立，于是 $y\sim z$ 且 $y\ne z$，与 $W$ 每类只取一个代表元矛盾。
    
    **第三步（零测矛盾）**：若 $m(W)=0$，则每个 $m(W+r)=0$（平移不变性），从而由可数次可加性 $m(\mathbb{R}^n)\le\sum_{r\in\mathbb{Q}^n}m(W+r)=0$，与 $m((0,1)^n)=1$ 矛盾。
    
    **结论**：$W\notin\mathcal M$。$\square$
    
## 6. 可测函数：把 σ-代数搬到函数上

积分只关心水平集 $\{x:f(x)>a\}$ 的测度，因此函数的可测性应定义为这些水平集可测，而不是连续性。这样定义的可测函数对可数上确界与极限封闭，正好与前面建立的 $\sigma$-代数配合。

!!! abstract "定义 6.1（可测函数）"
    设 $E\in\mathcal M$，$f:E\to\mathbb{R}$。若对每个 $a\in\mathbb{R}$ 都有 $\{x\in E:f(x)>a\}\in\mathcal M$，则称 $f$ 为 $E$ 上的 **可测函数**（measurable function）；允许 $f$ 取 $\pm\infty$ 时按同样条件定义。若 $h:\mathbb{R}\to\mathbb{R}$ 满足：对每个 Borel 集 $B$ 都有 $h^{-1}(B)\in\mathcal B(\mathbb{R})$，则称 $h$ 为 **Borel 可测函数**（Borel measurable function）。
    
!!! abstract "定理 6.1（可测函数的封闭性）"
    设 $E\in\mathcal M$。则：(i) 定义在 $E$ 上的连续函数可测；(ii) 若 $f_n$ 是 $E$ 上的可测函数（允许取 $\pm\infty$），则 $\sup_nf_n$、$\inf_nf_n$、$\limsup_nf_n$、$\liminf_nf_n$ 都可测，在极限存在处极限也可测；(iii) 若 $f:E\to\mathbb{R}$ 可测且 $h:\mathbb{R}\to\mathbb{R}$ 为 Borel 可测函数，则 $h\circ f$ 可测。
    
??? note "证明"
    **要证**：(i)–(iii)。
    
    **已知**：定义 1.2，定义 6.1，定理 3.1，定理 4.1。
    
    **第一步（Borel 原像）**：设 $f:E\to\mathbb{R}$ 可测。令 $\mathcal C=\{B\subset\mathbb{R}:f^{-1}(B)\in\mathcal M\}$。因 $E\in\mathcal M$ 且原像与补、可数并交换，$\mathcal C$ 是 $\mathbb{R}$ 上的 $\sigma$-代数；由定义 6.1，$(a,\infty)\in\mathcal C$ 对一切 $a$ 成立。半直线生成 $\mathcal B(\mathbb{R})$（开区间由半直线取差与可数并得到），故 $\mathcal B(\mathbb{R})\subset\mathcal C$，即每个 Borel 集的原像可测。
    
    **第二步（上下确界与极限）**：对 $a\in\mathbb{R}$，$\{\sup_nf_n>a\}=\bigcup_n\{f_n>a\}$，$\{\inf_nf_n>a\}=\bigcap_n\{f_n>a\}$，故二者可测。又
    
    $$\limsup_nf_n=\inf_k\sup_{n\ge k}f_n,\qquad\liminf_nf_n=\sup_k\inf_{n\ge k}f_n,$$
    
    逐次用前面的结论即得可测；极限存在时它等于 $\limsup_nf_n$。
    
    **第三步（连续与复合）**：若 $f$ 在 $E$ 上连续，则对每个 $a$，$\{x\in E:f(x)>a\}$ 是 $E$ 中相对开集，等于 $E\cap G$ 对某个开集 $G$，故在 $\mathcal M$ 中（定理 4.1）。若 $h$ 为 Borel 可测、$f$ 可测，则对 $a\in\mathbb{R}$，$\{x:h(f(x))>a\}=f^{-1}(h^{-1}((a,\infty)))$；其中 $h^{-1}((a,\infty))$ 是 Borel 集，由第一步其原像可测，故 $h\circ f$ 可测。
    
    **结论**：(i)–(iii) 成立。$\square$
    
## 例题

!!! example "例 1（零测集的构造：Cantor 集）"
    设 $C=\bigcap_{k=1}^{\infty}F_k$，其中 $F_k$ 是 $2^{k-1}$ 个互不相交、长度为 $3^{-(k-1)}$ 的闭区间之并，且 $F_{k+1}\subset F_k$。证明 $m(C)=0$。
    
??? note "解答"
    **目标**：证明 Cantor 集的外测度为 $0$。
    
    **第一步（写出覆盖）**：$F_k$ 是 $2^{k-1}$ 个长度 $3^{-(k-1)}$ 的闭区间之并，故总长度为 $(2/3)^{k-1}$。
    
    **第二步（估计外测度）**：对任意 $\varepsilon>0$，用略大的开区间盖住 $F_k$ 的每个闭区间，使其总体积小于 $(2/3)^{k-1}+\varepsilon$，故由 $C\subset F_k$ 得 $m^*(C)\le(2/3)^{k-1}+\varepsilon$。
    
    **第三步（取极限）**：先令 $k\to\infty$、再令 $\varepsilon\to0$，得 $m^*(C)=0$；零测集可测，所以 $m(C)=0$。$\square$
    
!!! example "例 2（外测度的连续变化）"
    设 $E\subset[a,b]$，$m^*(E)>0$，且 $0<c<m^*(E)$。证明存在 $A\subset E$ 使 $m^*(A)=c$。
    
??? note "解答"
    **目标**：构造 $A$ 使 $m^*(A)=c$。
    
    **第一步（造单调函数）**：令 $f(x)=m^*([a,x]\cap E)$，$x\in[a,b]$。则 $f$ 单调不减，且对 $a\le x<y\le b$，由定理 2.1 与定义 2.1 得
    
    $$0\le f(y)-f(x)\le m^*((x,y])\le y-x,$$
    
    故 $f$ 连续。
    
    **第二步（端点值）**：$f(a)=m^*(\{a\}\cap E)=0$（单点集外测度为 $0$），而 $f(b)=m^*(E)>c$。
    
    **第三步（介值）**：由 [R 的拓扑与连续函数](hunter-topology.md) 的定理 6.4（介值定理），存在 $x_0\in[a,b]$ 使 $f(x_0)=c$。取 $A=[a,x_0]\cap E$，则 $A\subset E$ 且 $m^*(A)=c$。$\square$
    
## 习题

1. 设 $A_1\subset A_2\subset\mathbb{R}^n$，$A_1$ 可测且 $m(A_1)=m^*(A_2)<\infty$。证明 $A_2$ 可测。
2. 证明 $E\subset\mathbb{R}^n$ 可测当且仅当对任意 $\varepsilon>0$，存在开集 $G_1\supset E$、$G_2\supset E^c$，使 $m(G_1\cap G_2)<\varepsilon$。

??? note "习题答案"
    **1.** 以 $A_2$ 为试验集，由 $A_1\in\mathcal M$ 与 $A_1\subset A_2$ 得 $m^*(A_2)=m^*(A_1)+m^*(A_2\setminus A_1)$。由 $m(A_1)=m^*(A_2)$ 得 $m^*(A_2\setminus A_1)=0$。零测集可测，且 $A_2=A_1\cup(A_2\setminus A_1)$，故 $A_2$ 可测。
    
    **2.** 若 $E$ 可测，由定理 4.2 取开集 $G_1\supset E$ 使 $m(G_1\setminus E)<\varepsilon/2$，再取开集 $G_2\supset E^c$ 使 $m(G_2\setminus E^c)<\varepsilon/2$。注意 $G_1\cap G_2\subset(G_1\setminus E)\cup(G_2\setminus E^c)$，故 $m(G_1\cap G_2)<\varepsilon$。反之，对每个 $j$ 取开集 $G_1^{(j)}\supset E$、$G_2^{(j)}\supset E^c$ 使 $m(G_1^{(j)}\cap G_2^{(j)})<1/j$。令 $H=\bigcap_jG_1^{(j)}$，则 $H$ 是 $G_\delta$ 集、$H\supset E$，且 $H\setminus E\subset G_1^{(j)}\setminus E\subset G_1^{(j)}\cap G_2^{(j)}$，故 $m(H\setminus E)=0$。于是 $E=H\setminus(H\setminus E)$ 可测。
    
## 相关页面

- [测度与积分](measure-integral.md)：同一批测度与积分结论的紧凑路线，本页是测度构造的展开版；两页编号独立、不同，那里第 1 节只给 $\sigma$-代数与测度的结论与短证。
- [积分收敛定理：把极限搬进积分号](convergence-theorems.md)：在本页的 Lebesgue 测度、可测函数与测度连续性上继续，讨论逐点、依测度与平均收敛下的积分换序。
- [乘积测度与重积分](product-measure.md)：复用本页的 Carathéodory 扩张与距离外测度性质，构造乘积测度并证明 Tonelli 与 Fubini 定理。
- [R 的拓扑与连续函数](hunter-topology.md)：开集、闭集、紧性与连续函数，本页的 Borel 集、开矩体覆盖与 $G_\delta$ 逼近都以这些概念为语言。
- [概率空间与条件概率](../probability/foundations-axioms.md)：概率空间是总测度为 $1$ 的测度空间，可测集在那里称为事件。

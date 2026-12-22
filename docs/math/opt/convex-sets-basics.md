# 凸集、凸组合与凸包

本页回答「什么样的集合是凸的」：从仿射集与凸集的定义出发，用凸组合刻画凸集并证明凸包是包含 $S$ 的最小凸集，再引入仿射包与锥组合，最后说明凸集对交、和与缩放的封闭性。凸组合与凸包的刻画给出判定凸集的基本流程，封闭性则是拼装复杂可行域的依据。

!!! tip "前置与后续"
    前置：集合运算与子集论证见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)，向量范数的记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    后续：第一批具体凸集见[常见凸集与范数](convex-sets-common.md)，凸集上的函数判别见[凸函数](convex-functions.md)。

## 1. 仿射集与凸集

凸性比较的是两点之间的线段；把线段放宽为整条直线，得到仿射集。

!!! abstract "定义 1.1（仿射集）"
    若集合 $C\subseteq\mathbb{R}^n$ 对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与任意 $\theta\in\mathbb{R}$ 都满足 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**仿射集**（affine set）。

!!! abstract "定义 1.2（凸集）"
    若集合 $C\subseteq\mathbb{R}^n$ 对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与 $0\le\theta\le1$ 都满足 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**凸集**（convex set）。

定义 1.2 把 $\theta$ 限制在 $[0,1]$，条件比定义 1.1 弱，所以每个仿射集都是凸集，反之不然；线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$（$A\in\mathbb{R}^{m\times n}$，$\boldsymbol{b}\in\mathbb{R}^m$）的解集是仿射集。

## 2. 凸集对交、和与缩放的封闭性

把复杂集合拆成已知凸集再拼装，需要知道交、和与数乘都不破坏凸性。以下记 $\operatorname{int}C$ 为 $C$ 的内点集、$\operatorname{cl}C$ 为 $C$ 的闭包，并记开球 $B(\boldsymbol{x},r)=\{\boldsymbol{y}\in\mathbb{R}^n:\|\boldsymbol{y}-\boldsymbol{x}\|_2<r\}$。

!!! abstract "定理 2.1（凸集对常用运算的封闭性）"
    设 $C,D\subseteq\mathbb{R}^n$ 是凸集，$k\in\mathbb{R}$，$\{C_{\alpha}\}_{\alpha\in\mathcal{A}}$ 是任意一族凸集（指标集 $\mathcal{A}$ 可以无限）。则
    - $kC=\{k\boldsymbol{x}\mid \boldsymbol{x}\in C\}$ 是凸集；
    - $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid \boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集；
    - $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集；
    - 内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 是凸集。

??? note "证明"
    **要证**：$kC$、$C+D$、$\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$、$\operatorname{int}C$ 与 $\operatorname{cl}C$ 都是凸集。
    
    **已知**：定义 1.2；$\operatorname{int}C=\{\boldsymbol{x}\in C:\exists r>0,\ B(\boldsymbol{x},r)\subseteq C\}$；$\boldsymbol{x}\in\operatorname{cl}C$ 当且仅当存在 $C$ 中的点列收敛到 $\boldsymbol{x}$。空集按定义是凸集，以下设所取的点存在，并任取 $\theta\in[0,1]$。
    
    **第一步（交：逐项验证）**：任取 $\boldsymbol{x},\boldsymbol{y}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$。对每个 $\alpha\in\mathcal{A}$，由 $C_{\alpha}$ 凸得 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C_{\alpha}$，故该点属于交集；论证未用到 $\mathcal{A}$ 有限。
    
    **第二步（和与缩放：把凸组合分配进加项与数乘）**：若 $\boldsymbol{z}_1=\boldsymbol{x}_1+\boldsymbol{y}_1$、$\boldsymbol{z}_2=\boldsymbol{x}_2+\boldsymbol{y}_2$ 属于 $C+D$，则
    
    $$\theta\boldsymbol{z}_1+(1-\theta)\boldsymbol{z}_2=\bigl(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\bigr)+\bigl(\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\bigr)\in C+D.$$
    
    对 $kC$，取 $k\boldsymbol{x},k\boldsymbol{y}\in kC$，则 $\theta(k\boldsymbol{x})+(1-\theta)(k\boldsymbol{y})=k\bigl(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\bigr)\in kC$。
    
    **第三步（内点：同一小平移分别作用在两个端点）**：设 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{int}C$，取 $r>0$ 使 $B(\boldsymbol{x},r)$ 与 $B(\boldsymbol{y},r)$ 都含于 $C$。对任意 $\|\boldsymbol{w}\|_2<r$，
    
    $$\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}+\boldsymbol{w}=\theta(\boldsymbol{x}+\boldsymbol{w})+(1-\theta)(\boldsymbol{y}+\boldsymbol{w})\in C,$$
    
    故 $B(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y},r)\subseteq C$，即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in\operatorname{int}C$。
    
    **第四步（闭包：对收敛点列取极限）**：取 $C$ 中的点列 $\boldsymbol{x}_j\to\boldsymbol{x}$ 与 $\boldsymbol{y}_j\to\boldsymbol{y}$。由 $C$ 凸得 $\theta\boldsymbol{x}_j+(1-\theta)\boldsymbol{y}_j\in C$，令 $j\to\infty$ 即得 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in\operatorname{cl}C$。
    
    **结论**：五种对象都满足定义 1.2，故都是凸集。$\square$

只要把集合写成若干半空间、超平面或半正定锥的交，凸性自动成立（见[常见凸集与范数](convex-sets-common.md)）。

## 3. 凸组合、凸包与凸集判据

对定义 1.2 反复使用，得到有限个点的组合；把它们取遍，得到包含原集合的最小凸集。

!!! abstract "定义 3.1（凸组合）"
    给定 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k\in\mathbb{R}^n$，形如 $\boldsymbol{x}=\theta_1\boldsymbol{x}_1+\dots+\theta_k\boldsymbol{x}_k$、其中 $\theta_i\ge0$ 且 $\sum_{i=1}^{k}\theta_i=1$ 的点称为这组点的**凸组合**（convex combination）。

!!! abstract "定义 3.2（凸包）"
    集合 $S\subseteq\mathbb{R}^n$ 的所有有限凸组合构成的点集称为 $S$ 的**凸包**（convex hull），记作 $\operatorname{conv}S$。

$\mathbb{R}^2$ 中凸包就是橡皮筋把 $S$ 箍出的区域。

!!! abstract "定理 3.1（凸集与凸组合的相互刻画）"
    设 $S\subseteq\mathbb{R}^n$，则 $S$ 是凸集当且仅当 $\operatorname{conv}S=S$。

??? note "证明"
    **要证**：$S$ 是凸集当且仅当 $\operatorname{conv}S\subseteq S$（因 $S\subseteq\operatorname{conv}S$ 恒成立，两者等价）。
    
    **已知**：定义 1.2、定义 3.1、定义 3.2；$k=1$ 的凸组合就是该点本身，故 $S\subseteq\operatorname{conv}S$。
    
    **第一步（化简目标）**：只需证「$S$ 凸 $\iff$ 每个有限凸组合都落在 $S$ 内」；$S=\varnothing$ 时平凡，以下设 $S\neq\varnothing$。
    
    **第二步（$S$ 凸 $\Rightarrow$ $\operatorname{conv}S\subseteq S$）**：对凸组合所含点数 $k$ 归纳。$k=1$ 时 $\boldsymbol{x}=\boldsymbol{x}_1\in S$。设 $k-1$ 个点的凸组合都在 $S$ 内，取 $\boldsymbol{x}=\sum_{i=1}^k\theta_i\boldsymbol{x}_i$：若 $\sum_{i<k}\theta_i=0$，则 $\theta_k=1$ 且 $\boldsymbol{x}=\boldsymbol{x}_k\in S$；否则 $1-\theta_k=\sum_{i<k}\theta_i>0$，可写成
    
    $$\boldsymbol{x}=(1-\theta_k)\sum_{i<k}\frac{\theta_i}{1-\theta_k}\boldsymbol{x}_i+\theta_k\boldsymbol{x}_k\in S,$$
    
    内层和是 $k-1$ 个点的凸组合，由归纳假设属于 $S$；再由 $S$ 凸得 $\boldsymbol{x}\in S$。
    
    **第三步（$\operatorname{conv}S\subseteq S\Rightarrow S$ 凸）**：取 $\boldsymbol{x},\boldsymbol{y}\in S$ 与 $\theta\in[0,1]$，则 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$ 是 $S$ 中两点的凸组合，属于 $\operatorname{conv}S\subseteq S$，故 $S$ 对任意两点的线段封闭，即凸。
    
    **结论**：$S$ 是凸集当且仅当它对有限凸组合封闭，即 $\operatorname{conv}S=S$。$\square$

凸集因此等价于对有限凸组合封闭，判定时不必逐对验证线段。

!!! abstract "定理 3.2（凸包是包含 $S$ 的最小凸集）"
    对任意 $S\subseteq\mathbb{R}^n$，$\operatorname{conv}S$ 等于包含 $S$ 的一切凸集之交，也是按包含关系最小的、含 $S$ 的凸集。

??? note "证明"
    **要证**：记 $X=\bigcap\{C\supseteq S\mid C\ \text{是凸集}\}$，则 $X=\operatorname{conv}S$。
    
    **已知**：定理 2.1 第三条（任意多个凸集的交仍凸）；定理 3.1（$C$ 凸 $\iff$ $\operatorname{conv}C=C$）；$S\subseteq\operatorname{conv}S$；$S\subseteq T$ 蕴含 $\operatorname{conv}S\subseteq\operatorname{conv}T$。
    
    **第一步（确认 $X$ 是含 $S$ 的凸集）**：族中每个集合都含 $S$，故 $S\subseteq X$；由定理 2.1 第三条，$X$ 是凸集之交，故 $X$ 凸。
    
    **第二步（$X\subseteq\operatorname{conv}S$）**：$\operatorname{conv}S$ 含 $S$；两个有限凸组合的混合 $\sum_i\theta\theta_i\boldsymbol{x}_i+\sum_j(1-\theta)\theta'_j\boldsymbol{y}_j$ 仍是有限凸组合，故 $\operatorname{conv}S$ 凸，于是它属于被交的族，从而 $X\subseteq\operatorname{conv}S$。
    
    **第三步（$\operatorname{conv}S\subseteq X$）**：由 $S\subseteq X$ 得 $\operatorname{conv}S\subseteq\operatorname{conv}X$；第一步已证 $X$ 凸，由定理 3.1 得 $\operatorname{conv}X=X$，故 $\operatorname{conv}S\subseteq X$。
    
    **结论**：两向包含合并得 $X=\operatorname{conv}S$。$\square$

凸包因此也可以定义成包含 $S$ 的最小凸集，便于做抽象论证。

## 4. 仿射包与锥组合

把凸组合的系数条件放松或收紧，得到两类相关对象：仿射组合取消非负性，锥组合取消系数和为一。

!!! abstract "定义 4.1（仿射组合与仿射包）"
    把定义 3.1 中的 $\theta_i\ge0$ 放宽为 $\theta_i\in\mathbb{R}$（仍要求 $\sum_i\theta_i=1$），所得的点称为**仿射组合**（affine combination）；$S$ 的全体仿射组合构成的集合称为 $S$ 的**仿射包**（affine hull），记作 $\operatorname{aff}S$。

$\mathbb{R}^3$ 中一个圆盘的仿射包就是它所在的整张平面。

!!! abstract "定理 4.1（仿射包是包含 $S$ 的最小仿射集）"
    对任意 $S\subseteq\mathbb{R}^n$，$\operatorname{aff}S$ 等于包含 $S$ 的一切仿射集之交，也是按包含关系最小的、含 $S$ 的仿射集。

??? note "证明"
    **要证**：记 $X=\bigcap\{A\supseteq S\mid A\ \text{是仿射集}\}$，则 $X=\operatorname{aff}S$。
    
    **已知**：定义 1.1（仿射集）、定义 4.1（仿射组合与仿射包）；$k=1$ 的仿射组合就是该点本身，故 $S\subseteq\operatorname{aff}S$。
    
    **第一步（$\operatorname{aff}S$ 是仿射集）**：任取 $\boldsymbol{x}=\sum_{i=1}^{p}\alpha_i\boldsymbol{x}_i$ 与 $\boldsymbol{y}=\sum_{j=1}^{q}\beta_j\boldsymbol{y}_j$ 属于 $\operatorname{aff}S$，其中 $\boldsymbol{x}_i,\boldsymbol{y}_j\in S$ 且 $\sum_i\alpha_i=\sum_j\beta_j=1$；对 $\theta\in\mathbb{R}$，
    
    $$\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}=\sum_{i}\theta\alpha_i\boldsymbol{x}_i+\sum_j(1-\theta)\beta_j\boldsymbol{y}_j$$
    
    仍是 $S$ 中点的有限仿射组合（系数和为 $\theta+(1-\theta)=1$），故属于 $\operatorname{aff}S$。
    
    **第二步（任一含 $S$ 的仿射集含 $\operatorname{aff}S$）**：设 $A$ 是仿射集且 $S\subseteq A$。对仿射组合的点数 $k$ 归纳。$k=1$ 时 $\boldsymbol{x}=\boldsymbol{x}_1\in S\subseteq A$。设结论对 $k-1$ 成立，取 $\boldsymbol{x}=\sum_{i=1}^{k}\alpha_i\boldsymbol{x}_i$、$\sum_i\alpha_i=1$（$k\ge2$）：存在 $j$ 使 $\alpha_j\ne1$（否则 $\sum_i\alpha_i=k\ne1$），于是
    
    $$\boldsymbol{x}=(1-\alpha_j)\sum_{i\ne j}\frac{\alpha_i}{1-\alpha_j}\boldsymbol{x}_i+\alpha_j\boldsymbol{x}_j\in A,$$
    
    内层是 $k-1$ 个点的仿射组合，由归纳假设属于 $A$，再由 $A$ 对仿射组合封闭得 $\boldsymbol{x}\in A$。
    
    **第三步（确认 $X$ 是仿射集并合并包含关系）**：若 $\boldsymbol{x},\boldsymbol{y}\in X$，则对每个含 $S$ 的仿射集 $A$ 有 $\boldsymbol{x},\boldsymbol{y}\in A$，故 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in A$ 对一切 $\theta\in\mathbb{R}$ 成立，从而属于 $X$；又 $S\subseteq X$，故 $X$ 是含 $S$ 的仿射集。由第二步得 $\operatorname{aff}S\subseteq X$；另一方面 $\operatorname{aff}S$ 本身是含 $S$ 的仿射集（第一步），故 $X\subseteq\operatorname{aff}S$。
    
    **结论**：$X=\operatorname{aff}S$，即 $\operatorname{aff}S$ 是包含 $S$ 的最小仿射集。$\square$

!!! abstract "定义 4.2（锥、凸锥与锥组合）"
    若 $\boldsymbol{x}\in K$ 与 $t\ge0$ 蕴含 $t\boldsymbol{x}\in K$，则称 $K$ 为**锥**（cone）；锥同时是凸集时称为**凸锥**（convex cone）。形如 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$、其中 $\theta_i\ge0$ 的点称为 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$ 的**锥组合**（conic combination）。

!!! abstract "定理 4.2（凸锥与锥组合的刻画）"
    设 $K\subseteq\mathbb{R}^n$ 非空，则 $K$ 是凸锥当且仅当对任意 $k\ge1$、$\boldsymbol{x}_1,\dots,\boldsymbol{x}_k\in K$ 与 $\theta_i\ge0$ 都有 $\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i\in K$。

??? note "证明"
    **要证**：$K$ 是凸锥当且仅当它对一切有限锥组合封闭。
    
    **已知**：定义 4.2（锥、凸锥、锥组合）；$K$ 非空。
    
    **第一步（必要性：对点数归纳）**：设 $K$ 是凸锥，$k=1$ 时 $\theta_1\boldsymbol{x}_1\in K$ 由锥性成立。设 $k-1$ 个点时成立，令 $\boldsymbol{s}=\sum_{i<k}\theta_i\boldsymbol{x}_i\in K$，又 $\theta_k\boldsymbol{x}_k\in K$（$\theta_k=0$ 时由锥性取 $t=0$ 得 $\boldsymbol{0}\in K$）。因 $1+\theta_k>0$，由 $K$ 的凸性与锥性，
    
    $$\boldsymbol{s}+\theta_k\boldsymbol{x}_k=(1+\theta_k)\Bigl(\frac{1}{1+\theta_k}\boldsymbol{s}+\frac{\theta_k}{1+\theta_k}\boldsymbol{x}_k\Bigr)\in K,$$
    
    括号内是 $\boldsymbol{s}$ 与 $\boldsymbol{x}_k$ 的凸组合，外层非负倍仍属于 $K$。
    
    **第二步（充分性：取 $k=1$ 与 $k=2$）**：设 $K$ 对一切锥组合封闭。取 $k=1$ 与 $\theta\ge0$ 得 $\theta\boldsymbol{x}\in K$，故 $K$ 是锥；取 $k=2$、$\theta_1=\theta$、$\theta_2=1-\theta$（$\theta\in[0,1]$）得 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in K$，故 $K$ 是凸集。于是 $K$ 是凸锥。
    
    **结论**：凸锥恰好是全体有限锥组合都留在其内的集合。$\square$

锥组合不要求系数和为一，所以凸锥含从原点出发的射线；$\mathbb{R}^2$ 中两个不共线非零向量生成的凸锥是一个角域。

## 例题

!!! example "例 1（判断点是否在凸包里）"
    设 $S=\{(0,0),(2,0),(1,2),(1,1)\}$，求 $\operatorname{conv}S$，并判断 $\boldsymbol{p}=(1,1)$ 与 $\boldsymbol{q}=(1,0.5)$ 是否属于 $\operatorname{conv}S$。

??? note "解答"
    $S$ 中三点 $(0,0),(2,0),(1,2)$ 生成的凸包是三角形 $T$；而 $\boldsymbol{p}=\frac14(0,0)+\frac14(2,0)+\frac12(1,2)\in T$，所以加入 $\boldsymbol{p}$ 不扩大凸包，$\operatorname{conv}S=T$。
    
    对 $\boldsymbol{q}$ 解 $\alpha(0,0)+\beta(2,0)+\gamma(1,2)=(1,0.5)$，得 $\gamma=0.25$、$\beta=0.375$、$\alpha=0.375$，三者非负且和为 $1$，故 $\boldsymbol{q}\in\operatorname{conv}S$。

!!! example "例 2（凸锥与锥组合）"
    设 $\boldsymbol{u}=(1,0)$、$\boldsymbol{v}=(1,1)$，求它们生成的凸锥 $K=\{\alpha\boldsymbol{u}+\beta\boldsymbol{v}\mid\alpha\ge0,\ \beta\ge0\}$，并判断 $(3,1)$ 与 $(1,3)$ 是否属于 $K$。

??? note "解答"
    按定义 4.2，$K=\{(\alpha+\beta,\beta)\mid\alpha,\beta\ge0\}$。令 $(x_1,x_2)=(\alpha+\beta,\beta)$，则 $\beta=x_2\ge0$、$\alpha=x_1-x_2\ge0$，故 $K=\{(x_1,x_2)\mid x_2\ge0,\ x_1\ge x_2\}$，是以原点为顶点、夹在两条射线之间的角域。
    
    $(3,1)$ 满足 $x_2=1\ge0$、$x_1=3\ge1=x_2$，取 $\beta=1$、$\alpha=2$ 得 $\alpha\boldsymbol{u}+\beta\boldsymbol{v}=(3,1)$，故 $(3,1)\in K$；$(1,3)$ 不满足 $x_1\ge x_2$，故不属于 $K$。这也说明锥组合不要求系数和为一：$K$ 中的点可沿射线任意远离原点。

## 习题

1. 设 $C\subseteq\mathbb{R}^n$ 非空且凸，$\alpha,\beta\ge0$，证明 $\alpha C+\beta C=(\alpha+\beta)C$。
2. 举出一对凸集使它们的并集不是凸集，并说明定理 2.1 的证明为什么不能把「交」换成「并」。
3. 设 $S\subseteq\mathbb{R}^n$，证明 $\operatorname{aff}S$ 是凸集，且 $\operatorname{conv}S\subseteq\operatorname{aff}S$。

??? note "习题答案"
    **1.** 若 $\boldsymbol{x}\in C$，则 $\alpha\boldsymbol{x}+\beta\boldsymbol{x}=(\alpha+\beta)\boldsymbol{x}\in(\alpha+\beta)C$，故 $\alpha C+\beta C\subseteq(\alpha+\beta)C$。反之，若 $\alpha\boldsymbol{x}+\beta\boldsymbol{y}\in\alpha C+\beta C$ 且 $\alpha+\beta>0$，则
    
    $$\alpha\boldsymbol{x}+\beta\boldsymbol{y}=(\alpha+\beta)\Bigl(\frac{\alpha}{\alpha+\beta}\boldsymbol{x}+\frac{\beta}{\alpha+\beta}\boldsymbol{y}\Bigr)\in(\alpha+\beta)C,$$
    
    括号内是 $C$ 中两点的凸组合；若 $\alpha+\beta=0$，则 $\alpha=\beta=0$，两边都是 $\{\boldsymbol{0}\}$。
    
    **2.** 取 $C=\{(x,0)\mid x\ge0\}$ 与 $D=\{(0,y)\mid y\ge0\}$，二者都是凸集，但 $(1,0)$ 与 $(0,1)$ 的中点 $(1/2,1/2)\notin C\cup D$，故并集不凸。定理 2.1 第三条的证明只用「$\boldsymbol{z}$ 属于每个 $C_\alpha$」，而 $\boldsymbol{z}\in C\cup D$ 只保证属于其中一个，无法逐项验证。
    
    **3.** 由定理 4.1 第一步，$\operatorname{aff}S$ 是仿射集；取其中任意两点与 $\theta\in[0,1]$，仿射性给出这两点的凸组合仍属于 $\operatorname{aff}S$，故 $\operatorname{aff}S$ 是凸集。又 $\operatorname{conv}S$ 的每个点都是系数非负、和为 $1$ 的有限凸组合，也是有限仿射组合，故属于 $\operatorname{aff}S$，即 $\operatorname{conv}S\subseteq\operatorname{aff}S$。

## 相关页面

- 概览：[凸集](convex-sets.md)
- 同组：[常见凸集与范数](convex-sets-common.md)、[保凸运算与分离超平面](convex-sets-operations.md)
- 前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[凸函数](convex-functions.md)
- 栏目索引：[最优化](index.md)

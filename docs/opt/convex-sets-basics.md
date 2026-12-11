# 凸集、凸组合与凸包

本页回答「什么样的集合是凸的」：先给出仿射集与凸集的定义，再把它展开成凸组合，得到凸包及其最小性，最后说明凸集对交、和与缩放的封闭性。这三步既是判定凸集的流程，也是把半空间、椭球与半正定锥拼装成复杂可行域的依据。

!!! tip "前置与后续"
    前置：集合的交与映射的原像见[预备知识：集合、Peano 公理与可数集](../math/logic/preliminaries.md)，向量与矩阵的度量见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)。后续：兄弟页[常见凸集与范数](convex-sets-common.md)用本页的定义交出第一批凸集，[保凸运算与分离超平面](convex-sets-operations.md)把本页的交与缩放推广到仿射映射和透视变换；[凸函数](./convex-functions.md)用凸集写一阶与二阶判别。

## 1. 仿射集与凸集

!!! abstract "定义 1.1（仿射集）"
    若过集合 $C$ 中任意两点的整条直线都在 $C$ 内，即对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与任意 $\theta\in\mathbb{R}$ 都有 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**仿射集**（affine set）。线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的解集是仿射集，因为 $\theta A\boldsymbol{x}_1+(1-\theta)A\boldsymbol{x}_2=\boldsymbol{b}$；反之每个仿射集都是某个线性方程组的解集。

!!! abstract "定义 1.2（凸集）"
    若连接集合 $C$ 中任意两点的线段都在 $C$ 内，即对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与 $0\le\theta\le1$ 都有 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**凸集**（convex set）。把定义 1.1 的 $\theta$ 从整个实数轴收缩到 $[0,1]$，直线退化为线段，于是每个仿射集都是凸集，反之不然。

凸集为什么重要：它保证局部信息可以外推为全局信息——凸集上任意两点的中点仍可行，故沿线段的一切凸组合都可行，这正是把一阶最优性条件升级为全局最优的几何基础。实际判定时很少直接套定义，而是把集合写成已知凸集的交（定理 2.1）或仿射映射的原像（见[保凸运算与分离超平面](convex-sets-operations.md)）。

## 2. 凸集对交、和与缩放的封闭性

拼装复杂集合的第一步是把它拆成已知凸集，这就要求集合在交、和与数乘下不跑出凸性。

!!! abstract "定理 2.1（凸集对常用运算的封闭性）"
    - 若 $C$ 是凸集，$k\in\mathbb{R}$，则 $kC=\{k\boldsymbol{x}\mid \boldsymbol{x}\in C\}$ 是凸集；
    - 若 $C,D$ 是凸集，则 $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid \boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集；
    - 若 $\{C_{\alpha}\}_{\alpha\in\mathcal{A}}$ 是任意一族凸集（指标集 $\mathcal{A}$ 可以无限），则 $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集；
    - 凸集的内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 都是凸集。

    下面只对第三条（任意多凸集的交）给出证明：它是后面所有“不等式约束给出凸可行域”论证的基础；前两条与第四条同型，留作习题。

??? note "证明（任意多凸集的交）"
    **要证**：若每个 $C_{\alpha}$（$\alpha\in\mathcal{A}$）是凸集，则 $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集，并且论证不依赖 $\mathcal{A}$ 是否有限。

    **已知**：凸集的定义 1.2（任意两点的线段在集合内）；交集的定义：$\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 当且仅当对**每个** $\alpha\in\mathcal{A}$ 都有 $\boldsymbol{z}\in C_{\alpha}$——这是全证明中唯一用到指标集的地方。

    **第一步（写出待验证的对象）**：按定义只需任取交集中的两点与 $\theta\in[0,1]$，验证它们的凸组合仍在交集中。取 $\boldsymbol{x},\boldsymbol{y}\in\bigcap_{\alpha}C_{\alpha}$ 与 $\theta\in[0,1]$，令 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$。

    **第二步（逐个指标验证）**：$\boldsymbol{z}$ 是否属于交集要逐个 $\alpha$ 检查。固定任一 $\alpha\in\mathcal{A}$：由交集的定义有 $\boldsymbol{x},\boldsymbol{y}\in C_{\alpha}$，再由 $C_{\alpha}$ 的凸性与定义 1.2 得 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C_{\alpha}$。

    **第三步（把「每个 $\alpha$」收回到交集）**：第二步对任意取定的 $\alpha$ 都成立，故

    $$\boldsymbol{z}\in C_{\alpha}\ \text{对一切}\ \alpha\in\mathcal{A},\quad\text{即}\quad\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}.$$

    全程没有用到 $\mathcal{A}$ 有限或可数，所以无穷多个（乃至不可数多个）凸集的交仍凸。

    **结论**：任意多个凸集的交仍凸；这条性质是把半空间、超平面与半正定锥拼装成复杂凸集的主要依据（见[常见凸集与范数](convex-sets-common.md)）。$\square$

第三条是判定复杂集合的主力：只要能把集合写成若干半空间、超平面或半正定锥的交，凸性就自动成立。

## 3. 凸组合、凸包与凸集判据

!!! abstract "定义 3.1（凸组合）"
    给定有限个点 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$，形如 $\boldsymbol{x}=\theta_1\boldsymbol{x}_1+\dots+\theta_k\boldsymbol{x}_k$、其中 $\theta_i\ge0$ 且 $\sum_{i=1}^{k}\theta_i=1$ 的点称为这组点的**凸组合**（convex combination）。系数非负保证只往前不后退，系数和为一保证既不放大也不缩小。

!!! abstract "定义 3.2（凸包）"
    集合 $S$ 的所有有限凸组合构成的点集称为 $S$ 的**凸包**（convex hull），记作 $\operatorname{conv}S$。平面上它就是“用橡皮筋把 $S$ 箍起来”得到的区域，也是包含 $S$ 的最小凸集（定理 3.2）。

!!! abstract "定理 3.1（凸集与凸组合的相互刻画）"
    设 $S\subseteq\mathbb{R}^n$，则 $\operatorname{conv}S=S$ 当且仅当 $S$ 是凸集。

??? note "证明"
    **要证**：$\operatorname{conv}S\subseteq S$（等价于 $\operatorname{conv}S=S$）当且仅当 $S$ 是凸集。

    **已知**：定义 3.1 与定义 3.2（$\operatorname{conv}S$ 是 $S$ 中有限个点的全体凸组合之集，组合系数非负且和为一）；凸集的定义 1.2；$k=1$ 的凸组合就是该点本身，故 $S\subseteq\operatorname{conv}S$ 恒成立。

    **第一步（看清两个包含的方向）**：因为 $S\subseteq\operatorname{conv}S$ 恒成立，「$\operatorname{conv}S\subseteq S$」与「$\operatorname{conv}S=S$」是同一件事，于是只需证「$S$ 凸 $\iff$ 每个有限凸组合都落在 $S$ 内」。$S=\varnothing$ 时两侧都是空集，结论平凡，以下设 $S\neq\varnothing$。

    **第二步（$S$ 凸 $\Rightarrow$ $\operatorname{conv}S\subseteq S$）**：对凸组合所含的点数 $k$ 归纳。$k=1$ 时 $\boldsymbol{x}=\boldsymbol{x}_1\in S$。设 $k-1$ 个点的凸组合都在 $S$ 内，取 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$；若 $\sum_{i<k}\theta_i=0$，则 $\theta_k=1$（系数和为 $1$）且 $\boldsymbol{x}=\boldsymbol{x}_k\in S$，否则 $1-\theta_k=\sum_{i<k}\theta_i>0$，除法合法，可把 $\boldsymbol{x}$ 拆成两层：

    $$\boldsymbol{x}=(1-\theta_k)\underbrace{\sum_{i<k}\frac{\theta_i}{1-\theta_k}\boldsymbol{x}_i}_{\in S}+\theta_k\boldsymbol{x}_k\in S,$$

    下划线上是 $k-1$ 个点的凸组合：系数 $\frac{\theta_i}{1-\theta_k}\ge0$ 且 $\sum_{i<k}\frac{\theta_i}{1-\theta_k}=1$，按归纳假设属于 $S$；再由 $S$ 的凸性与定义 1.2 得 $\boldsymbol{x}\in S$。

    **第三步（$\operatorname{conv}S\subseteq S\Rightarrow S$ 凸）**：两点凸组合是点数最少的一类凸组合，直接代入即可。取 $\boldsymbol{x},\boldsymbol{y}\in S$ 与 $\theta\in[0,1]$，则 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$ 是 $S$ 中两点的凸组合，属于 $\operatorname{conv}S\subseteq S$，故 $S$ 对任意两点的线段封闭，即 $S$ 凸。

    **结论**：$S$ 是凸集当且仅当它对有限凸组合封闭，即 $\operatorname{conv}S=S$。$\square$

!!! abstract "定理 3.2（凸包是包含 $S$ 的最小凸集）"
    对任意 $S\subseteq\mathbb{R}^n$，$\operatorname{conv}S$ 等于包含 $S$ 的一切凸集之交，也是按包含关系最小的、含 $S$ 的凸集。

??? note "证明"
    **要证**：记 $X=\bigcap\{C\supseteq S\mid C\ \text{是凸集}\}$，则 $X=\operatorname{conv}S$，即凸包等于含 $S$ 的一切凸集之交，也是含 $S$ 的最小凸集。

    **已知**：定理 2.1 第三条（任意多个凸集的交仍凸）；定理 3.1（$C$ 凸 $\iff\operatorname{conv}C=C$）；定义 3.2（$\operatorname{conv}S$ 由 $S$ 中点的有限凸组合组成，故 $S\subseteq T$ 蕴含 $\operatorname{conv}S\subseteq\operatorname{conv}T$）；$k=1$ 的凸组合给出 $S\subseteq\operatorname{conv}S$。

    **第一步（确认 $X$ 本身是含 $S$ 的凸集）**：只有 $X$ 合规，才有资格参与「最小」的比较。族中每个集合都含 $S$，故 $S\subseteq X$；由定理 2.1 第三条，$X$ 是任意多个凸集之交，故 $X$ 凸。

    **第二步（$X\subseteq\operatorname{conv}S$）**：$\operatorname{conv}S$ 本身就是「含 $S$ 的凸集」之一：它含 $S$（见「已知」末条），且取它的两个元素 $\sum_i\theta_i\boldsymbol{x}_i$、$\sum_j\theta'_j\boldsymbol{y}_j$，混合 $\sum_i\theta\theta_i\boldsymbol{x}_i+\sum_j(1-\theta)\theta'_j\boldsymbol{y}_j$ 的系数非负且和为 $\theta+(1-\theta)=1$，仍是 $S$ 中点的有限凸组合，故它凸。于是 $\operatorname{conv}S$ 属于被交的那一族，交集不超过族中任一成员：$X\subseteq\operatorname{conv}S$。

    **第三步（$\operatorname{conv}S\subseteq X$）**：由 $S\subseteq X$ 与定义 3.2 的单调性得 $\operatorname{conv}S\subseteq\operatorname{conv}X$；而第一步已证 $X$ 凸，由定理 3.1 得 $\operatorname{conv}X=X$，故 $\operatorname{conv}S\subseteq X$。

    **结论**：两向包含合并得 $X=\operatorname{conv}S$，即凸包是包含 $S$ 的最小凸集。$\square$

## 4. 仿射包与锥组合

!!! abstract "定义 4.1（仿射组合与仿射包）"
    把凸组合的系数条件 $\theta_i\ge0$ 放宽为 $\theta_i\in\mathbb{R}$（仍要求 $\sum_i\theta_i=1$），所得的点称为**仿射组合**（affine combination）；$S$ 的全体仿射组合构成 $S$ 的**仿射包**（affine hull），记作 $\operatorname{aff}S$，它是包含 $S$ 的最小仿射集。$\mathbb{R}^3$ 中一个圆盘的仿射包就是它所在的整张平面。

!!! abstract "定义 4.2（锥、凸锥与锥组合）"
    若集合 $K$ 满足 $\boldsymbol{x}\in K$、$t\ge0$ 蕴含 $t\boldsymbol{x}\in K$，则称 $K$ 为**锥**（cone）；锥同时是凸集时称**凸锥**（convex cone）。形如 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$ 的点（系数 $\theta_i>0$）称为 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$ 的**锥组合**（conic combination），$K$ 是凸锥当且仅当它对一切锥组合封闭。与凸组合不同，锥组合不要求系数和为一，所以它刻画的是一族从原点出发的射线，$\mathbb{R}^2$ 中两个不共线的非零向量生成的凸锥是一个角域。

## 例题

!!! example "例 1（判断点是否在凸包里）"
    设 $S=\{(0,0),(2,0),(1,2),(1,1)\}$，求 $\operatorname{conv}S$，并判断 $\boldsymbol{p}=(1,1)$ 与 $\boldsymbol{q}=(1,0.5)$ 是否属于 $\operatorname{conv}S$。

??? note "解答"
    $\boldsymbol{p}=\frac14(0,0)+\frac14(2,0)+\frac12(1,2)$ 是其余三点的凸组合，故它不扩大凸包，$\operatorname{conv}S$ 就是这三点围成的三角形。

    对 $\boldsymbol{q}$ 解线性方程组 $\alpha(0,0)+\beta(2,0)+\gamma(1,2)=(1,0.5)$，得 $\gamma=0.25$、$\beta=0.375$、$\alpha=0.375$，三者非负且和为 $1$，故 $\boldsymbol{q}\in\operatorname{conv}S$。

    一般做法：写上“非负且和为一”的系数方程，解出系数后检查非负性即可。

!!! example "例 2（凸锥与锥组合）"
    设 $\boldsymbol{u}=(1,0)$、$\boldsymbol{v}=(1,1)$，求它们生成的凸锥 $K=\{\alpha\boldsymbol{u}+\beta\boldsymbol{v}\mid\alpha\ge0,\ \beta\ge0\}$，并判断 $(3,1)$ 与 $(1,3)$ 是否属于 $K$。

??? note "解答"
    按定义 4.2，$K=\{(\alpha+\beta,\ \beta)\mid\alpha,\beta\ge0\}$。令 $(x_1,x_2)=(\alpha+\beta,\beta)$，则 $\beta=x_2\ge0$、$\alpha=x_1-x_2\ge0$，故 $K=\{(x_1,x_2)\mid x_2\ge0,\ x_1\ge x_2\}$，是以原点为顶点、夹在两条射线之间的角域。

    $(3,1)$ 满足 $x_2=1\ge0$ 与 $x_1=3\ge1=x_2$，取 $\beta=1$、$\alpha=2$ 时 $\alpha\boldsymbol{u}+\beta\boldsymbol{v}=(2,0)+(1,1)=(3,1)$，故 $(3,1)\in K$；$(1,3)$ 不满足 $x_1\ge x_2$，故不属于 $K$。这也说明锥组合不要求系数和为一：$K$ 中的点可以沿射线任意远离原点。

## 习题

1. 设 $C,D\subseteq\mathbb{R}^n$ 是凸集，用定义直接证明 $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集。
2. 设 $C\subseteq\mathbb{R}^n$ 是凸集，证明它的内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 都是凸集，即补上定理 2.1 的第四条。
3. 举出一对凸集，使它们的并集不是凸集，并说明定理 2.1 为什么不能把「交」换成「并」。

??? note "习题答案"
    **1.** 设 $\boldsymbol{z}_1=\boldsymbol{x}_1+\boldsymbol{y}_1$、$\boldsymbol{z}_2=\boldsymbol{x}_2+\boldsymbol{y}_2$ 属于 $C+D$，$\theta\in[0,1]$，则 $\theta\boldsymbol{z}_1+(1-\theta)\boldsymbol{z}_2=\big(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\big)+\big(\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\big)$，两个括号分别属于 $C$ 与 $D$，故凸组合仍在 $C+D$ 中。

    **2.** 内点：取 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{int}C$，设 $B(\boldsymbol{x},r)\subseteq C$ 与 $B(\boldsymbol{y},r)\subseteq C$。对 $\theta\in[0,1]$ 与满足 $\|\boldsymbol{w}\|<r$ 的 $\boldsymbol{w}$，由 $\theta\boldsymbol{w}+(1-\theta)\boldsymbol{w}=\boldsymbol{w}$ 得 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}+\boldsymbol{w}=\theta(\boldsymbol{x}+\boldsymbol{w})+(1-\theta)(\boldsymbol{y}+\boldsymbol{w})$，而 $\boldsymbol{x}+\boldsymbol{w},\boldsymbol{y}+\boldsymbol{w}\in C$，故左边的点属于 $C$，即 $B(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y},r)\subseteq C$，凸组合仍是内点。闭包：取 $\boldsymbol{x}_k,\boldsymbol{y}_k\in C$ 且 $\boldsymbol{x}_k\to\boldsymbol{x}$、$\boldsymbol{y}_k\to\boldsymbol{y}$，则 $\theta\boldsymbol{x}_k+(1-\theta)\boldsymbol{y}_k\in C$ 且收敛到 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in\operatorname{cl}C$。

    **3.** 取 $C=\{(x,0)\mid x\ge0\}$ 与 $D=\{(0,y)\mid y\ge0\}$，二者都是凸集，但 $(1,0)$ 与 $(0,1)$ 的中点 $(1/2,1/2)\notin C\cup D$，故并集不凸。定理 2.1 第三条的证明只用到「$\boldsymbol{z}$ 属于每个 $C_\alpha$」，而 $\boldsymbol{z}\in C\cup D$ 只保证它属于其中一个，无法逐项验证。

## 相关页面

- 先修：[预备知识：集合、Peano 公理与可数集](../math/logic/preliminaries.md)
- 先修：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 兄弟页：[常见凸集与范数](convex-sets-common.md)（超平面、多面体、单纯形、球与椭球、半正定锥）
- 兄弟页：[保凸运算与分离超平面](convex-sets-operations.md)（仿射映射与透视变换的保凸性、分离与支撑超平面）
- 后续：[凸函数](./convex-functions.md)（凸集上的一阶与二阶判别、Jensen 不等式）
- 本区索引：[最优化](./index.md)

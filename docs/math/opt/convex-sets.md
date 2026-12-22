# 凸集

优化的许多好性质——局部最优即全局最优、对偶间隙为零、线性判决面足以分开两类样本——都源自可行域的**凸性**（convexity）。本页是**凸集**（convex set）主题的入口，统一三张子页的记号与问题设定，并给出分工、判定流程、结论速查与阅读路线。

本页不重复定义与证明：每个定义、定理与例题的完整叙述都在子页中，跨页引用一律写成「页面标题 的定理 X.Y」。

!!! tip "前置与后续"
    前置：范数公理与常用范数的例子见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)，集合运算、映射原像与子集论证见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)。
    后续：[凸函数](convex-functions.md)用凸集写一阶与二阶判别、Jensen 不等式与保凸运算；[对偶理论](duality.md)把对偶锥诱导的广义不等式接到 Lagrange 乘子与 Slater 条件。

## 记号与问题设定

本组讨论 $\mathbb{R}^n$ 的子集：判断它是否凸、认出它属于哪类基本凸集、以及怎样由已知凸集拼装或切开。点记作粗体 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$，如 $\boldsymbol{x}=(x_1,\dots,x_n)^{\top}$，三张子页共用下列记号。

| 记号 | 含义 |
| :--- | :--- |
| $\mathbb{R}^n$ | $n$ 维实向量空间；向量用粗体，转置用 $^{\top}$ |
| $C,D,S\subseteq\mathbb{R}^n$ | $C,D$ 是待判定或已知的集合，$S$ 通常用来生成凸包 |
| $\theta\in[0,1]$ | 线段条件 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C$ 中的组合权重 |
| $\operatorname{conv}S$ | $S$ 的凸包（convex hull），即 $S$ 的所有有限凸组合 |
| $\operatorname{aff}S$ | $S$ 的仿射包（affine hull），即 $S$ 的所有有限仿射组合 |
| $\operatorname{int}C,\ \operatorname{cl}C,\ \partial C$ | $C$ 的内点集、闭包与边界 |
| $\sqrt{\boldsymbol{x}^{\top}\boldsymbol{x}}$ | 欧氏范数；本页的范数统一记作 $\|\cdot\|$，欧氏范数记作 $\|\cdot\|_2$ |
| $A\in\mathbb{R}^{m\times n},\ \boldsymbol{b}\in\mathbb{R}^m$ | 仿射映射 $f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 的矩阵与平移向量 |
| $\boldsymbol{a},b$ | 超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}=b\}$ 与半空间 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}\le b\}$ 的法向量 $\boldsymbol{a}\ne\boldsymbol{0}$ 与常数 $b$ |
| $K,\ K^*$ | 锥（cone）及其对偶锥（dual cone），$K^*=\{\boldsymbol{y}\mid\boldsymbol{y}^{\top}\boldsymbol{x}\ge0\ \forall \boldsymbol{x}\in K\}$ |
| $\preceq_K$ | 广义不等式（generalized inequality），$\boldsymbol{x}\preceq_K\boldsymbol{y}\iff\boldsymbol{y}-\boldsymbol{x}\in K$ |
| $\mathbb{R}^n_+,\ \mathbb{S}^n,\ \mathbb{S}^n_+$ | 非负卦限、$n$ 阶对称矩阵空间与半正定锥（positive semidefinite cone）；对 $X\in\mathbb{S}^n$，$X\succeq0$ 等价于 $X\in\mathbb{S}^n_+$ |

三张子页的定理编号各自从 1 开始，编号相同的结论未必相同：三页的定理 2.1 分别是「凸集对常用运算的封闭性」「线性约束定义集的凸性」「透视变换与分式线性变换」。因此跨页引用必须带页名，本页已全部按这一格式书写。

## 本页内容

三张子页按「定义 → 基本块 → 拼装与切开」分工，每页只承担一个认知任务：

| 页面 | 主要内容 |
| :--- | :--- |
| [凸集、凸组合与凸包](convex-sets-basics.md) | 仿射集与凸集的定义、凸组合与凸包的最小性、仿射包与锥组合、交、和、缩放、内点与闭包的封闭性 |
| [常见凸集与范数](convex-sets-common.md) | 范数与 Cauchy–Schwarz 不等式、超平面与半空间、多面体与单纯形、球与椭球、范数锥与二次锥、半正定锥 |
| [保凸运算与分离超平面](convex-sets-operations.md) | 仿射映射与透视变换的保凸性、适当锥与广义不等式、对偶锥、分离超平面、严格分离与支撑超平面 |

三页之间没有假设强弱之分，只有工具层次上的先后；个别例子互相引用，但主线的依赖关系如下：

- 子页一自足：从线段定义出发展开凸组合与凸包，再给出仿射包、锥组合与五类封闭性。
- 子页二以子页一为基础：用到子页一的定义 1.2、定理 2.1 与定义 4.2，逐一判定范数球、多面体、范数锥与半正定锥；椭球与线性矩阵不等式的例子会引用子页三的定理 1.1。
- 子页三同时以子页一、二为基础：用到子页一的定义 1.2、定义 4.1、定义 4.2、定理 2.1，以及子页二的定义 5.1、定理 1.1，证明保凸、分离与支撑结论。

## 判定流程与速查

面对陌生集合 $C$，按下面的顺序试，命中一条即可停止；前五条尽量不回到定义逐点验证。

| 顺序 | 判定问题 | 依据 |
| :--- | :--- | :--- |
| 1 | 能否写成有限个线性等式与不等式的解集（多面体，包括半空间与超平面）？ | [常见凸集与范数](convex-sets-common.md) 的定理 2.1；交仍凸见[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1 |
| 2 | 能否写成已知凸集在仿射映射 $f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 下的像或原像（椭球与线性矩阵不等式的解集都属于这一类）？ | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1 |
| 3 | 能否写成透视变换 $(\boldsymbol{x},t)\mapsto\boldsymbol{x}/t$（$t>0$）或分式线性变换下的像、原像？ | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 2.1 |
| 4 | 是否属于范数球、范数锥、半正定锥等基本块？ | [常见凸集与范数](convex-sets-common.md) 的定理 3.1、定理 4.1 与定义 5.1 及其后的锥组合验证 |
| 5 | 是否写成某些点的凸包？ | [凸集、凸组合与凸包](convex-sets-basics.md) 的定义 3.2 与定理 3.2 |
| 6 | 以上都不行：任取两点验证线段条件，或用凸组合刻画。 | [凸集、凸组合与凸包](convex-sets-basics.md) 的定义 1.2 与定理 3.1 |

三页的核心结论与出处放在一张表里，便于按需回查：

| 主题 | 核心结论 | 出处 |
| :--- | :--- | :--- |
| 凸性刻画 | $C$ 凸当且仅当 $\operatorname{conv}C=C$ | [凸集、凸组合与凸包](convex-sets-basics.md) 的定理 3.1 |
| 凸包最小性 | $\operatorname{conv}S$ 是包含 $S$ 的一切凸集之交 | [凸集、凸组合与凸包](convex-sets-basics.md) 的定理 3.2 |
| 仿射包最小性 | $\operatorname{aff}S$ 是包含 $S$ 的最小仿射集 | [凸集、凸组合与凸包](convex-sets-basics.md) 的定理 4.1 |
| 凸锥刻画 | $K$ 是凸锥当且仅当它对有限锥组合封闭 | [凸集、凸组合与凸包](convex-sets-basics.md) 的定理 4.2 |
| 封闭性 | 交、和、数乘、内点集与闭包都保持凸性 | [凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1 |
| 基本块 | 半空间、超平面、多面体、范数球、范数锥都是凸集；半正定锥是凸锥 | [常见凸集与范数](convex-sets-common.md) 的定理 2.1、定理 3.1、定理 4.1 与定义 5.1 及其后的锥组合验证 |
| 二维半正定判据 | 二阶对称矩阵半正定等价于两个对角元非负且行列式非负 | [常见凸集与范数](convex-sets-common.md) 的命题 5.1 |
| 范数工具 | Cauchy–Schwarz 不等式及其矩阵版本 | [常见凸集与范数](convex-sets-common.md) 的定理 1.1 |
| 保凸运算 | 仿射映射与透视变换的像、原像都保凸 | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1 与定理 2.1 |
| 广义不等式 | 适当锥诱导的 $\preceq_K$ 是偏序，且满足可加性与非负缩放性 | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 3.1 |
| 对偶锥 | 任意集合的对偶锥总是闭凸锥；若 $K$ 是实心锥则 $K^*$ 尖 | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 4.1 |
| 自对偶性 | $\mathbb{R}^n_+$、$\mathbb{S}^n_+$ 与二次锥都是自对偶锥 | [保凸运算与分离超平面](convex-sets-operations.md) 的定义 4.1 |
| 分离与支撑 | 非空不交凸集可分离；$C$ 闭、$D$ 紧时非空不交凸集可严格分离；凸集边界点有支撑超平面 | [保凸运算与分离超平面](convex-sets-operations.md) 的定理 5.1、定理 5.2 与定理 5.3 |

!!! note "注（三个易错点）"
    - **并集不保凸**：两个凸集的并集一般不是凸集，反例见[凸集、凸组合与凸包](convex-sets-basics.md) 的习题 2。
    - **广义不等式只是偏序**：$\preceq_K$ 一般不表示逐分量比较，只有取 $K=\mathbb{R}^n_+$ 时才是分量比较。
    - **严格分离需要紧性**：$C$ 闭、$D$ 紧的条件不可去，反例见[保凸运算与分离超平面](convex-sets-operations.md) 的习题 2。

## 术语速查

下表统一三张子页使用的译名，并标出每个术语的第一次严格定义位置：

| 术语 | 英文 | 定义或使用位置 |
| :--- | :--- | :--- |
| **凸集** | convex set | 子页一的定义 1.2 |
| **凸组合** | convex combination | 子页一的定义 3.1 |
| **凸包** | convex hull | 子页一的定义 3.2 与定理 3.2 |
| **仿射集** | affine set | 子页一的定义 1.1；它要求 $\theta\in\mathbb{R}$，条件比凸集强 |
| **仿射组合** | affine combination | 子页一的定义 4.1 |
| **仿射包** | affine hull | 子页一的定义 4.1 |
| **锥、凸锥** | cone, convex cone | 子页一的定义 4.2；锥组合不要求系数和为一 |
| **锥组合** | conic combination | 子页一的定义 4.2 |
| **适当锥** | proper cone | 子页三的定义 3.1；闭、实心、尖的凸锥 |
| **广义不等式** | generalized inequality | 子页三的定义 3.2 |
| **对偶锥** | dual cone | 子页三的定义 4.1 |
| **自对偶锥** | self-dual cone | 子页三的定义 4.1 |
| **超平面** | hyperplane | 子页二的定义 2.1 |
| **半空间** | halfspace | 子页二的定义 2.1 |
| **多面体** | polyhedron | 子页二的定义 2.2 |
| **单纯形** | simplex | 子页二的定义 2.2 |
| **范数球** | norm ball | 子页二的定义 3.1 |
| **椭球** | ellipsoid | 子页二的定义 3.1 |
| **范数锥** | norm cone | 子页二的定义 4.1 |
| **二次锥** | second-order cone | 子页二的定义 4.1 |
| **半正定锥** | positive semidefinite cone | 子页二的定义 5.1 |
| **线性矩阵不等式** | linear matrix inequality | 子页二的例 1 与子页三的第 1 节 |
| **分离超平面** | separating hyperplane | 子页三的定理 5.1 与定理 5.2 |
| **严格分离** | strict separation | 子页三的定理 5.2 |
| **支撑超平面** | supporting hyperplane | 子页三的定义 5.1 与定理 5.3 |

## 阅读路线

三页按「定义 → 基本块 → 拼装与切开」的顺序读最省力，前一页的结论就是后一页的工具：

1. 先读[凸集、凸组合与凸包](convex-sets-basics.md)：它回答「什么样的集合是凸的」，从线段定义出发，用凸组合与凸包刻画凸性，再引入仿射包与锥组合，并证明五类封闭性。
2. 再读[常见凸集与范数](convex-sets-common.md)：它回答「哪些集合天然是凸的」，在范数与 Cauchy–Schwarz 不等式之后，逐类判定超平面、半空间、多面体、单纯形、球、椭球、范数锥与半正定锥。
3. 最后读[保凸运算与分离超平面](convex-sets-operations.md)：它回答「怎样拼装与切开凸集」，证明保凸映射，引入适当锥、广义不等式与对偶锥，再给出分离、严格分离与支撑超平面定理。

跳读入口：

- 只想要判定工具：看本页「判定流程与速查」的两张表，并记住[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1、[常见凸集与范数](convex-sets-common.md) 的定理 2.1 与[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1。
- 只关心分类、广义不等式或对偶：读[保凸运算与分离超平面](convex-sets-operations.md) 第 3–5 节。
- 只想核对凸组合、凸包与锥：读[凸集、凸组合与凸包](convex-sets-basics.md) 第 3–4 节。

## 例题

!!! example "例 1（一题走完三张子页）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid x_1\ge0,\ x_2\ge0,\ x_1+x_2\le1\}$，$D=\{(2,0)^{\top}\}$。判断 $C$ 是否凸并说出它的名称；求 $C$ 在边界点 $\boldsymbol{x}_0=(0,1)^{\top}$ 处的支撑超平面；再构造一个严格分离 $C$ 与 $D$ 的超平面。

??? note "解答"
    **第一步（凸性与名称，用到子页一、二）**：$C$ 是三个半空间的交。每个半空间是凸集（[常见凸集与范数](convex-sets-common.md) 的定理 2.1），而任意多个凸集的交仍凸（[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1），故 $C$ 是凸集。它是以 $(0,0)$、$(1,0)$、$(0,1)$ 为顶点的单纯形（[常见凸集与范数](convex-sets-common.md) 的定义 2.2），也是有界多面体。

    **第二步（支撑超平面，用到子页三）**：取法向量 $\boldsymbol{a}=(1,1)^{\top}$，则对任意 $\boldsymbol{x}\in C$，

    $$\boldsymbol{a}^{\top}\boldsymbol{x}=x_1+x_2\le1=\boldsymbol{a}^{\top}\boldsymbol{x}_0.$$

    又 $\boldsymbol{x}_0\in\partial C$，故由[保凸运算与分离超平面](convex-sets-operations.md) 的定义 5.1，超平面 $x_1+x_2=1$ 是 $C$ 在 $\boldsymbol{x}_0$ 处的支撑超平面；该页定理 5.3 保证每个边界点都存在支撑超平面。

    **第三步（严格分离，用到子页三）**：$C$ 紧、$D$ 紧且 $C\cap D=\varnothing$，满足[保凸运算与分离超平面](convex-sets-operations.md) 的定理 5.2 的条件。取 $\boldsymbol{a}'=(1,0)^{\top}$、$b=\frac32$，则

    $$\boldsymbol{x}\in C:\ x_1\le1<\frac32=b;\qquad (2,0)^{\top}\in D:\ \boldsymbol{a}'^{\top}(2,0)^{\top}=2>\frac32=b,$$

    故超平面 $x_1=\frac32$ 严格分离 $C$ 与 $D$。

    这道题只回定义验证了一步，其余都用「交」与「保凸」两类封闭性；新集合到手时按上面的判定流程逐条尝试即可。

## 小结

- 判定凸集几乎总是用「交」与「原像」两类封闭性（子页一、三），都失效时才回到定义。
- 凸包是包含 $S$ 的最小凸集，且 $C$ 凸当且仅当 $\operatorname{conv}C=C$。
- 基本凸块在子页二，仿射映射与透视变换把它们拼成新集合在子页三。
- 适当锥诱导的广义不等式只是偏序；分离与支撑超平面定理是分类界面与对偶结论的几何基础。

## 相关页面

- 子页：[凸集、凸组合与凸包](convex-sets-basics.md)、[常见凸集与范数](convex-sets-common.md)、[保凸运算与分离超平面](convex-sets-operations.md)
- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[凸函数](convex-functions.md)、[对偶理论](duality.md)
- 同栏目：[最优性条件](optimality.md)、[最优化](index.md)

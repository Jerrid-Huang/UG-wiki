# 凸函数

凸集决定可行区域的形状，**凸函数**（convex function）决定目标函数的形状：两者同时具备时，局部最优才等于全局最优，一阶条件才是充要条件，梯度法的线性收敛才有保证。

本页是「凸函数」组的入口：统一记号，给出判定流程、核心结论速查与阅读路线；定义与证明都在子页，跨页引用一律写成「页面标题 的定理 X.Y」。

!!! tip "前置与后续"
    前置：凸集见[凸集](convex-sets.md)，向量与矩阵记号、范数见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    后续：[最优性条件](optimality.md)把一阶与二阶条件升级为最优性的充要条件，[对偶理论](duality.md)用共轭函数建立 Lagrange 对偶。

## 记号与问题设定

本组讨论函数的凸性判定、保凸运算与凸性弱化，三张子页共用下列记号。

| 记号 | 含义 |
| :--- | :--- |
| $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$ | 向量用粗体，转置统一写 $^{\top}$；分量记 $x_1,\dots,x_n$ 与 $y_1,\dots,y_n$ |
| $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ | 广义实值函数，$\overline{\mathbb{R}}=\mathbb{R}\cup\{+\infty,-\infty\}$；本组默认 $f$ 为**适当函数**（proper function），即 $\operatorname{dom}f\ne\varnothing$ 且不取 $-\infty$ |
| $\operatorname{dom}f,\ \operatorname{epi}f$ | 有效定义域与**上方图**（epigraph）：$\operatorname{epi}f=\{(\boldsymbol{x},t)\mid f(\boldsymbol{x})\le t\}$ |
| $\theta\in[0,1]$ | 凸组合 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$ 的权重 |
| $\nabla f(\boldsymbol{x}),\ \nabla^2f(\boldsymbol{x})$ | 梯度与**海瑟矩阵**（Hessian）；$\nabla^2f\succeq0$ 与 $\nabla^2f\succ0$ 分别指半正定与正定 |
| $m>0$ | **强凸**（strongly convex）参数：$f-\frac m2\|\cdot\|_2^2$ 凸即 $m$-强凸 |
| $f^*,\ f^{**}$ | **共轭函数**（conjugate function）与双共轭 |
| $S_\alpha$ | $\alpha$-下水平集 $\{\boldsymbol{x}\in\operatorname{dom}f\mid f(\boldsymbol{x})\le\alpha\}$ |
| $\boldsymbol{z}$ | 取值于 $\operatorname{dom}f$ 的随机向量；Jensen 不等式使用 |
| $K,\ K^*,\ \preceq_K$ | **适当锥**（proper cone）、**对偶锥**（dual cone）与它诱导的广义不等式（generalized inequality） |
| $h,\ \tilde h$ | 标量函数 $h$ 与它在 $\mathbb{R}$ 上取 $+\infty$ 的延拓 $\tilde h$ |
| $A,\ \boldsymbol{b}$ | 仿射映射 $\boldsymbol{x}\mapsto A\boldsymbol{x}+\boldsymbol{b}$ 的矩阵与平移向量 |
| $\mathbb{E}[\cdot]$ | 随机向量或随机变量的期望 |

约定：无特别说明时 $f$ 均为适当函数；一阶与二阶判据所需开凸集、连续可微条件按子页的定理补足。

给定 $f$，先判断它凸、严格凸（strictly convex）还是强凸，再用已知凸函数拼出新函数；若凸性失效，退到拟凸（quasiconvex）、对数凸（log-convex）或按 $\preceq_K$ 的 $K$-凸。若 $\operatorname{epi}f$ 是闭凸集，则称 $f$ 为**闭凸函数**（closed convex function）；适当且闭凸时称适当闭凸函数。三张子页的定理编号各自从 1 开始，编号相同的结论未必相同，因此跨页引用必须带页名。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [凸函数的定义与一二阶判据](convex-functions-basics.md) | 广义实值函数与上方图、凸函数与严格凸函数的定义、强凸、一阶条件、二阶条件 |
| [Jensen 不等式与保凸运算](convex-functions-operations.md) | Jensen 不等式、非负加权和与仿射复合、逐点上确界、部分最小化、与标量函数的复合、透视 |
| [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) | 共轭函数与双共轭、拟凸、对数凸与对数凹、$K$-凸 |

三页是一条单线而不是三个并列话题：第一页把「$f$ 凸」翻译成可检验的条件，第二页用这些判据证明组合、取上确界、部分最小化、复合与透视都保凸，第三页先证 $f^*$ 恒为闭凸，再在放弃凸性时退到更弱的函数类。依赖顺序如下：

- [凸函数的定义与一二阶判据](convex-functions-basics.md) 以凸集与线性代数为基础，给出上方图判据与一阶、二阶条件。
- [Jensen 不等式与保凸运算](convex-functions-operations.md) 引用第一页的定义 2.1 与定理 6.1，证明六类运算保凸。
- [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 引用第一页的定义 1.1、定义 2.1、定理 6.1 与第二页的定理 3.1，先证 $f^*$ 恒为闭凸，再退到拟凸、对数凸与 $K$-凸。

## 判定流程与速查

面对新函数，按下面的顺序试，命中一条即可停止；前四条尽量不回到定义逐点验证。若要判定强凸，直接验证 $f-\frac m2\|\cdot\|_2^2$ 是否凸（[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 4.1）。

| 顺序 | 判定问题 | 依据 |
| :--- | :--- | :--- |
| 1 | 能否写成已知凸函数的非负加权和、仿射复合、逐点上确界、部分最小化、与标量函数的复合或透视？ | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 2.1、定理 3.1、定理 4.1、定理 5.1 与定理 6.1 |
| 2 | 能否算出海瑟矩阵并验证 $\nabla^2f(\boldsymbol{x})\succeq0$ 对一切 $\boldsymbol{x}$ 成立？ | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 6.1 |
| 3 | 可微但二阶导难以计算：能否验证 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立？ | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 5.1 |
| 4 | 若前三条都失效，能否把 $\operatorname{epi}f$ 写成凸集（半空间、多面体或仿射映射的原像）？ | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 3.1 |
| 5 | 若只要求下水平集凸：$S_\alpha$ 是否对一切 $\alpha$ 都凸？ | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 3.1 与定理 3.1 |
| 6 | $f>0$ 时检查 $\log f$ 的凸凹性；向量值函数则按 $\preceq_K$ 逐点检验 | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 4.1、定理 4.1 与定义 5.1 |

三页的核心结论与出处放在同一张表里，便于按需回查：

| 主题 | 核心结论 | 出处 |
| :--- | :--- | :--- |
| 上方图判据 | $f$ 适当时，$f$ 凸当且仅当 $\operatorname{epi}f$ 是凸集 | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 3.1 |
| 一阶条件 | 在开凸集上可微时，$f$ 凸当且仅当 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立 | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 5.1 |
| 二阶条件 | 在开凸集上二阶连续可微时，$f$ 凸当且仅当 $\nabla^2f(\boldsymbol{x})\succeq0$ 对一切 $\boldsymbol{x}$ 成立；$\nabla^2f(\boldsymbol{x})\succ0$ 对一切 $\boldsymbol{x}$ 成立推出严格凸 | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 6.1 |
| 强凸 | $f-\frac m2\|\cdot\|_2^2$ 凸；若最小值存在则最小值点唯一 | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 4.1 与命题 4.1 |
| 基本凸函数 | 仿射函数、$e^{at}$、$|t|^p$（$p\ge1$）、范数、$-\log\det X$ 在各自定义域上凸 | [凸函数的定义与一二阶判据](convex-functions-basics.md) 第 2 节 |
| Jensen 不等式 | $f(\mathbb{E}\boldsymbol{z})\le\mathbb{E}f(\boldsymbol{z})$ | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 1.1 |
| 保凸运算 | 非负加权和、仿射复合、逐点上确界、部分最小化、与标量函数复合、透视都保凸 | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 2.1、定理 3.1、定理 4.1、定理 5.1 与定理 6.1 |
| 共轭函数 | 对任意适当 $f$，$f^*$ 闭凸且不取 $-\infty$ | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定理 2.1 |
| 双共轭 | 设 $f$ 适当且 $f^*$ 不恒为 $+\infty$，则 $f^{**}\le f$；$f$ 适当闭凸时 $f^{**}=f$ | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的命题 2.2 及其后的说明 |
| 拟凸 | $f$ 拟凸当且仅当 $S_\alpha$ 对一切 $\alpha$ 凸，等价于 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}$ | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 3.1 与定理 3.1 |
| 对数凸与对数凹 | 在 $f>0$ 处，由 $\log f$ 的凸、凹定义对数凸、对数凹；二阶可微时对数凹当且仅当 $f\nabla^2f\preceq\nabla f\nabla f^{\top}$ | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 4.1 与定理 4.1 |
| $K$-凸 | 按 $\preceq_K$ 满足凸性不等式；若 $f$ 是 $K$-凸，则对偶锥中每个线性泛函与 $f$ 复合所得标量函数凸 | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 5.1 及其后读法 |

!!! note "注（三个易混点）"
    - **强凸、严格凸与凸**：强凸 $\Rightarrow$ 严格凸 $\Rightarrow$ 凸，反向一般不成立；$|t|$ 凸但不严格凸，$t^4$ 严格凸但不强凸。
    - **凸与拟凸**：凸函数必拟凸（见[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定义 3.1 后的读法），但 $\sqrt{|t|}$ 拟凸而不凸；拟凸只保留下水平集凸。
    - **共轭与闭凸**：$f^*$ 的闭凸性只要求 $f$ 适当；$f^{**}\le f$ 还需 $f^*$ 不恒为 $+\infty$，而 $f^{**}=f$ 需要 $f$ 适当闭凸。

## 术语速查

下表统一译名并标出每个术语的第一次严格定义位置：

| 术语 | 英文 | 定义或使用位置 |
| :--- | :--- | :--- |
| **凸函数** | convex function | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.1 |
| **严格凸** | strictly convex | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.2 |
| **凹函数** | concave | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.2 |
| **强凸** | strongly convex | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 4.1 |
| **适当函数** | proper function | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 1.1 |
| **上方图** | epigraph | [凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 1.1 |
| **闭凸函数** | closed convex function | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 第 2 节 |
| **Jensen 不等式** | Jensen's inequality | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 1.1 |
| **逐点上确界** | pointwise supremum | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 3.1 |
| **部分最小化** | partial minimization | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 4.1 |
| **仿射复合** | affine composition | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 2.1 |
| **透视** | perspective | [Jensen 不等式与保凸运算](convex-functions-operations.md) 的定义 6.1 |
| **共轭函数** | conjugate function | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 1.1 |
| **双共轭** | biconjugate | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的命题 2.2 |
| **拟凸** | quasiconvex | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 3.1 |
| **对数凸、对数凹** | log-convex, log-concave | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 4.1 |
| **$K$-凸** | $K$-convex | [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 5.1 |

## 阅读路线

三页按「定义与判据 → 保凸运算 → 对偶与弱化」的顺序读最省力，前一页的结论就是后一页的工具：

1. 先读[凸函数的定义与一二阶判据](convex-functions-basics.md)：它回答「怎样判定一个函数凸」，给出上方图判据、一阶条件、二阶条件与强凸的定量加强。
2. 再读[Jensen 不等式与保凸运算](convex-functions-operations.md)：它回答「凸性在哪些运算下保持」，把非负加权和、仿射复合、上确界、部分最小化、复合与透视组装成判定工具。
3. 最后读[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)：它回答「凸函数怎样进入对偶语言、凸性失效时还能保留什么」，先讲共轭与双共轭，再退到拟凸、对数凸与 $K$-凸。

跳读入口：

- 只想要判定工具：看本页「判定流程与速查」的两张表，重点记[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 5.1、定理 6.1 与[Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 2.1、定理 3.1。
- 只关心强凸与算法：读[凸函数的定义与一二阶判据](convex-functions-basics.md) 第 4 节，再转入[梯度下降法](gradient-descent.md)。
- 只关心对偶：读[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 第 1–2 节，再读[对偶理论](duality.md)。
- 只想看凸性失效时的替代：读[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 第 3–5 节。

## 例题

!!! example "例 1（一题串起三张子页）"
    设 $f(\boldsymbol{x})=e^{x_1}+e^{x_2}$，$\boldsymbol{x}\in\mathbb{R}^2$。用保凸运算说明 $f$ 凸，用二阶条件核验；求 $f^*(\boldsymbol{y})$，并说明 $f$ 拟凸。

??? note "解答"
    **解**：

    **第一步（保凸运算）**：$t\mapsto e^t$ 是凸函数，$\boldsymbol{x}\mapsto x_i$ 是仿射函数，故由[Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 5.1 第一种情形，$e^{x_i}$ 凸；再由该页定理 2.1，两者之和凸，故 $f$ 凸。

    **第二步（二阶核验）**：$\nabla f(\boldsymbol{x})=(e^{x_1},e^{x_2})^{\top}$，$\nabla^2f(\boldsymbol{x})=\operatorname{diag}(e^{x_1},e^{x_2})\succ0$，由[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 6.1，$f$ 严格凸（从而凸），与第一步一致。

    **第三步（共轭）**：按[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定义 1.1，

    $$f^*(\boldsymbol{y})=\sup_{\boldsymbol{x}\in\mathbb{R}^2}\big(y_1x_1+y_2x_2-e^{x_1}-e^{x_2}\big).$$

    对 $y_i>0$，$x_i\mapsto y_ix_i-e^{x_i}$ 在 $x_i=\log y_i$ 处取最大值 $y_i\log y_i-y_i$；$y_i=0$ 时上确界为 $0$；$y_i<0$ 时无上界。故

    $$f^*(\boldsymbol{y})=\begin{cases}y_1\log y_1-y_1+y_2\log y_2-y_2,&y_1\ge0,\ y_2\ge0,\\+\infty,&\text{其他},\end{cases}$$

    其中约定 $0\log0=0$；由该页定理 2.1，$f^*$ 闭凸。

    **第四步（拟凸与双共轭）**：由 $f$ 凸与[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.1，对一切 $\boldsymbol{x},\boldsymbol{y}$ 与 $\theta\in[0,1]$ 有 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})\le\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}$，故由[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 的定理 3.1，$f$ 拟凸。又 $f$ 适当闭凸，由该页命题 2.2 后的说明，$f^{**}=f$。

## 小结

- 判定顺序：先试保凸运算（非负加权和、仿射复合、上确界、部分最小化、复合、透视），再试二阶条件与一阶条件，最后退到上方图与拟凸等弱化。
- 凸性的等价刻画在第一页：弦不等式、上方图是凸集、可微时的一阶条件；二阶条件是二阶可微时的可计算版本。
- Jensen 不等式是凸性在期望下的形式；保凸运算的工具箱在第二页。
- 共轭函数对任意适当 $f$ 都闭凸，$f^{**}\le f$，闭凸时取等；放弃凸性时改看下水平集（拟凸）或对数尺度（对数凸）。
- 强凸是凸性的定量加强：若最小值存在则最小值点唯一，但它不保证最小值存在。

## 相关页面

- 子页：[凸函数的定义与一二阶判据](convex-functions-basics.md)、[Jensen 不等式与保凸运算](convex-functions-operations.md)、[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)
- 前置：[凸集](convex-sets.md)、[凸集、凸组合与凸包](convex-sets-basics.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)
- 后续：[最优性条件](optimality.md)、[对偶理论](duality.md)、[梯度下降法](gradient-descent.md)
- 应用与相关：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)、[随机过程引论](../probability/basics.md)、[鞅过程](../probability/martingale.md)
- 本区索引：[最优化](index.md)

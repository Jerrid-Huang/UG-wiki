# 对偶算法

原问题的复合结构 $f(\boldsymbol{x})+h(A\boldsymbol{x})$ 常使近似点方法无从下手：即使 $h$ 的**邻近算子**（proximal operator）有闭式解，$h(A\boldsymbol{x})$ 的邻近算子一般也没有闭式解。对偶算法把这一困难搬到对偶变量上，在对偶问题里做一阶方法，再用 Moreau 分解把结果翻回原始变量。本页是这一组三张子页的入口：给出对偶问题的构造与统一记号、两条路线的分工与核心结论，三张子页则分别给出光滑性常数、对偶迭代与还原、以及不要求强凸的交替格式。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md) 中的共轭函数与次微分关系、[对偶理论](duality.md) 中的 Lagrange 对偶与鞍点刻画、[梯度类方法与加速](gradient-accelerated.md) 中的近似点梯度法。
    后续：[增广拉格朗日函数法](alm.md) 与[交替方向乘子法](admm.md) 从增广拉格朗日侧推出同一个迭代，[牛顿法](newton.md) 处理子问题中的二阶信息，[向量范数与矩阵范数](../numerical-linear-algebra/norms.md) 提供 $\|A\|_2$ 与矩阵范数的记号。

## 1. 这一组页面讨论的问题

原问题取分离形式：$f:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 与 $h:\mathbb{R}^m\to\mathbb{R}\cup\{+\infty\}$ 是**适当闭凸函数**（proper closed convex function），$A\in\mathbb{R}^{m\times n}$。

$$(P)\quad \min_{\boldsymbol{x}}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(A\boldsymbol{x})$$

引入辅助变量 $\boldsymbol{y}\in\mathbb{R}^m$ 把两个函数分开：约束问题 $\min f(\boldsymbol{x})+h(\boldsymbol{y})$、$A\boldsymbol{x}=\boldsymbol{y}$ 的 Lagrange 函数是

$$L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})=f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^{\top}(A\boldsymbol{x}-\boldsymbol{y}),$$

其中 $\boldsymbol{z}\in\mathbb{R}^m$ 是等式约束的乘子。对 $(\boldsymbol{x},\boldsymbol{y})$ 取下确界得 $\varphi(\boldsymbol{z})=-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z})$，其中 $f^{*}$ 与 $h^{*}$ 是**共轭函数**（conjugate function）：

$$f^{*}(\boldsymbol{u})=\sup_{\boldsymbol{x}}\{\boldsymbol{u}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\},\qquad h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^{\top}\boldsymbol{y}-h(\boldsymbol{y})\}.$$

对偶问题是

$$(D)\quad \max_{\boldsymbol{z}}\ \varphi(\boldsymbol{z})=-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$

本页只写出对偶问题，不假设强对偶成立；强对偶的充分条件见[对偶理论](duality.md)，各子页的还原与速率结论在各自假设下使用。

由于 $h$ 闭凸，$h^{**}=h$，原问题也可以写成鞍点问题（saddle point problem）

$$(\mathrm{LPD})\quad \min_{\boldsymbol{x}}\max_{\boldsymbol{z}}\ \psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z})=f(\boldsymbol{x})-h^{*}(\boldsymbol{z})+\boldsymbol{z}^{\top}A\boldsymbol{x}.$$

两类路线分别在这两个问题上前进：一条直接在 $(D)$ 上做近似点梯度上升，另一条在 $(\mathrm{LPD})$ 上交替更新两类变量。

对偶问题对一阶算法友好：

- $(D)$ 无约束或只有简单约束；例如 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$ 时 $h^{*}$ 只在单位球上取有限值；
- 当 $f$ 强凸时 $f^{*}$ 光滑，$\varphi$ 的光滑部分来自 $f^{*}$；非光滑部分 $h^{*}$ 的邻近算子常有闭式解；
- $\varphi$ 还常有可分结构，可拆成并行的子问题。

反过来，直接对 $(P)$ 用次梯度法太慢且步长难选，用梯度法又要求 $h(A\boldsymbol{x})$ 可微。于是对偶侧的算法把 $\varphi$ 拆成「梯度 Lipschitz 连续的光滑项 + 邻近算子易算的非光滑项」，并且只计算 $f$（或 $f^{*}$）与 $h^{*}$ 的邻近算子，不计算 $h(A\boldsymbol{x})$ 的邻近算子。

## 2. 记号

| 记号 | 含义 |
| :--- | :--- |
| $f,\ h$ | 适当闭凸函数；$f$ 作用在 $\boldsymbol{x}\in\mathbb{R}^n$ 上，$h$ 作用在分离变量 $\boldsymbol{y}\in\mathbb{R}^m$ 上（原问题中为 $h(A\boldsymbol{x})$） |
| $A\in\mathbb{R}^{m\times n}$ | 线性算子；$\|A\|_2$ 是谱范数 |
| $\boldsymbol{x},\ \boldsymbol{y},\ \boldsymbol{z}$ | 原始变量、分离变量与等式约束的乘子（对偶变量） |
| $\boldsymbol{x}^{*},\ \boldsymbol{z}^{*}$ | 原问题与对偶问题的最优解（存在时） |
| $f^{*},\ h^{*}$ | $f$ 与 $h$ 的共轭函数 |
| $\varphi(\boldsymbol{z})$ | 对偶目标 $-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z})$ |
| $\psi(\boldsymbol{x})$ | 原问题目标 $f(\boldsymbol{x})+h(A\boldsymbol{x})$ |
| $\psi_{\mathrm{PD}}$ | 鞍点目标 $f(\boldsymbol{x})-h^{*}(\boldsymbol{z})+\boldsymbol{z}^{\top}A\boldsymbol{x}$，对应问题 $(\mathrm{LPD})$ |
| $L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})$ | 拉格朗日函数 $f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^{\top}(A\boldsymbol{x}-\boldsymbol{y})$ |
| $\mu$ | $f$ 的强凸参数（$\mu>0$） |
| $\alpha_k,\ \delta_k,\ t,\ s$ | 步长：对偶近似点梯度法用 $t>0$；PDHG 用 $\alpha_k,\delta_k$；常步长记 $\alpha_k\equiv t$、$\delta_k\equiv s$ |
| $\mathrm{prox}_{th}$ | $h$ 在步长 $t>0$ 下的邻近算子，$\mathrm{prox}_{th}(\boldsymbol{v})=\arg\min_{\boldsymbol{u}}\{h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\}$ |
| $\nabla f^{*}$ | $f^{*}$ 的梯度；$f$ 强凸且闭时它处处存在，见[从原问题到对偶问题](dual-algorithms-dual-problem.md) 的定理 3.1 |
| $\delta_S$ | 集合 $S$ 的指示函数：$S$ 内取 $0$、$S$ 外取 $+\infty$ |
| $\mathcal{O}(\cdot)$ | 渐近上界记号，如 $\mathcal{O}(1/N)$ |

三张子页沿用这张表；判断 $h$ 是否好算，看的不是 $h(A\boldsymbol{x})$ 的邻近算子，而是 $h^{*}$ 的邻近算子。子页的编号从 1 起各自独立，跨页引用写作「目标页标题 的定理 X.Y」，链接文字用目标页 H1。

## 3. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [从原问题到对偶问题](dual-algorithms-dual-problem.md) | 分离形式与原–对偶问题、对偶问题为何适合一阶方法、强凸函数共轭的 $\frac{1}{\mu}$-Lipschitz 光滑性、复合项 $f^{*}(-A^{\top}\boldsymbol{z})$ 的 Lipschitz 常数 $\frac{\|A\|_2^2}{\mu}$ |
| [对偶近似点梯度法](dual-algorithms-proximal.md) | 对偶次梯度法与近似点格式、Moreau 分解与原始变量还原、交替极小的原始形式、范数项与分块范数的投影步、可分结构上的并行 |
| [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) | 极小–极大问题与鞍点、PDHG 的邻近算子形式、Chambolle–Pock 的外推、部分原始–对偶间隙、遍历平均的 $\mathcal{O}(1/N)$ 与点列收敛 |

三页按「翻译 → 只在对偶变量上迭代 → 两类变量交替更新」排成一条线：第一篇给出 $(D)$ 与光滑性常数；第二篇要求 $f$ $\mu$-强凸，把对偶目标写成光滑项加非光滑项，用 Moreau 分解还原原始变量；第三篇去掉强凸要求，改用鞍点与外推，在 $st\|A\|_2^2<1$ 下得到遍历平均的收敛速率。三页的编号结论各自独立，引用时写全目标页。

## 4. 两条路线与核心结论

两条路线的差别在于谁在动：一条只在对偶变量上迭代，另一条让原始与对偶变量交替走。它们共同的出发点是不去计算 $h(A\boldsymbol{x})$ 的邻近算子。

| 路线 | 每一步更新什么 | 主要代价 |
| :--- | :--- | :--- |
| 对偶近似点梯度法 | 只在 $\boldsymbol{z}$ 上做梯度上升与一次 $h^{*}$ 的邻近映射，再由 $\boldsymbol{x}=\nabla f^{*}(-A^{\top}\boldsymbol{z})$ 还原原始变量 | 要求 $f$ 强凸（$f^{*}$ 才光滑），$h$ 只需 $h^{*}$ 的邻近算子可算 |
| 原始–对偶混合梯度与 Chambolle–Pock | 交替更新 $\boldsymbol{z}$ 与 $\boldsymbol{x}$，每步一次 $f$ 或 $h^{*}$ 的邻近映射 | 不要求 $f$ 强凸，但步长受 $st\|A\|_2^2<1$ 限制 |

把两条路线的假设、速率与步长并排，得到核心结论速查：

| 方法 | 假设 | 速率 | 步长或每步代价 |
| :--- | :--- | :--- | :--- |
| 对偶近似点梯度法 | $f$ 适当闭凸且 $\mu$-强凸，$h$ 适当闭凸，对偶最优解存在 | 对偶目标值差 $\mathcal{O}(1/k)$（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1） | $t\le\mu/\|A\|_2^2$；每步一次梯度上升与一次 $h^{*}$ 的邻近映射 |
| Chambolle–Pock 外推 | $f,h$ 闭凸，鞍点存在 | 遍历平均部分原始–对偶间隙 $\mathcal{O}(1/N)$；点列收敛，但无速率 | 常步长 $st\|A\|_2^2<1$；每步一次 $f$ 与一次 $h^{*}$ 的邻近映射 |

表中两行速率的口径不同：第一行是对偶目标值差，第二行是遍历平均的部分原始–对偶间隙，都不表示迭代距离的线性收敛。

!!! warning "PDHG 与 Chambolle–Pock 的结论不能混用"
    PDHG 本身的收敛性需要更强条件，某些情形下未必收敛；上面的 $\mathcal{O}(1/N)$ 与点列收敛是 Chambolle–Pock 外推形式的结论，见[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 第 3 节与第 5 节。

其他核心结论与出处：

| 结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 强凸共轭的光滑性 | $f$ 强凸时 $f^{*}$ 可微，$\nabla f^{*}$ 是 $\frac1\mu$-Lipschitz 连续 | [从原问题到对偶问题](dual-algorithms-dual-problem.md) 的定理 3.1 |
| 复合项的光滑性 | $\nabla\bigl(f^{*}(-A^{\top}\cdot)\bigr)$ 的 Lipschitz 常数为 $\frac{\|A\|_2^2}{\mu}$ | [从原问题到对偶问题](dual-algorithms-dual-problem.md) 的命题 4.1 |
| Moreau 分解 | 恒等映射可拆成 $f$ 与 $f^{*}$ 的两个邻近算子之和 | [对偶近似点梯度法](dual-algorithms-proximal.md) 的定理 2.1 |
| 交替极小 | 先极小化 $L$，再解一个带二次罚的 $\boldsymbol{y}$ 子问题，最后上升 $\boldsymbol{z}$ | [对偶近似点梯度法](dual-algorithms-proximal.md) 的定理 3.1 |
| 范数项的共轭 | 对 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$，共轭是 $\boldsymbol{b}^{\top}\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_2\le1\}}(\boldsymbol{z})$，邻近映射是投影 | [对偶近似点梯度法](dual-algorithms-proximal.md) 的命题 4.1 |
| 分块范数之和 | 对偶变量被限制在若干个欧氏单位球的乘积中，各块投影互不耦合 | [对偶近似点梯度法](dual-algorithms-proximal.md) 的命题 4.2 |
| PDHG 的邻近形式 | 对偶半步是 $h^{*}$ 的邻近点，原始半步是 $f$ 的邻近点 | [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 的命题 2.1 |
| 外推与 Chambolle–Pock 迭代 | 对偶半步用外推点替换当前 $\boldsymbol{x}$ | [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 的命题 3.1 |
| 部分原始–对偶间隙 | 非负，在鞍点处为零 | [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 的命题 4.1 |
| 收敛性 | 在 $st\|A\|_2^2<1$ 下，平均间隙为 $\mathcal{O}(1/N)$，点列收敛到一个鞍点 | [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 的定理 5.1 |

这张表只给结论定位；证明与完整假设见对应子页，本页不重复证明。

## 5. 阅读路线

三页按「翻译 → 只在对偶变量上迭代 → 两类变量交替更新」依次读最省力，前一页的结论就是后一页的工具：

1. 先读[从原问题到对偶问题](dual-algorithms-dual-problem.md)：从辅助变量与 Lagrange 函数得到 $(D)$，再用 $f$ 强凸时 $f^{*}$ 的光滑性算出本组的两个常数 $\frac{1}{\mu}$ 与 $\frac{\|A\|_2^2}{\mu}$。
2. 再读[对偶近似点梯度法](dual-algorithms-proximal.md)：只在对偶变量上做近似点梯度上升，用 Moreau 分解把结果翻回原始变量；范数项与分块范数的非光滑步都化成投影。
3. 最后读[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)：不再要求 $f$ 强凸，改用鞍点与两类变量交替更新，外推在 $st\|A\|_2^2<1$ 下给出遍历平均的 $\mathcal{O}(1/N)$ 速率与点列收敛。

三页的依赖顺序不能倒过来：第二篇的原始变量还原用到第一篇的 $f$ 强凸与 $\nabla f^{*}$ 公式，第三篇的步长条件 $st\|A\|_2^2<1$ 与第一篇的复合光滑性常数同源。

跳读时按需要选入口：

- 只要结论与代价：看第 4 节的三张表，再核对各页的编号结论。
- 只关心从对偶解还原原始变量：读[对偶近似点梯度法](dual-algorithms-proximal.md) 第 2 节的 Moreau 分解。
- 只关心步长条件与收敛率：读[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 第 5 节。

## 6. 一个入口例题

下面的短例题只用到第一篇的对偶构造与第二篇的范数共轭，用来检查 $(P)$ 与 $(D)$ 的写法及还原公式。

!!! example "例 1（分离形式与对偶问题各写一遍）"
    设 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}\|_2^2$、$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$、$A=I$（$I$ 是单位矩阵）、$\boldsymbol{b}=(3,0)^{\top}$。写出 $(P)$ 与 $(D)$，再由对偶最优解还原原始最优解。

??? note "解答"
    $(P)$ 是 $\min_{\boldsymbol{x}}\frac12\|\boldsymbol{x}\|_2^2+\|\boldsymbol{x}-\boldsymbol{b}\|_2$。$\frac12\|\cdot\|_2^2$ 的共轭是它自己，而 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$ 的共轭是 $\boldsymbol{b}^{\top}\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_2\le1\}}(\boldsymbol{z})$（见[对偶近似点梯度法](dual-algorithms-proximal.md) 的命题 4.1），故
    
    $$(D)\quad\max_{\|\boldsymbol{z}\|_2\le1}\ -\frac12\|\boldsymbol{z}\|_2^2-\boldsymbol{b}^{\top}\boldsymbol{z}.$$
    
    对偶变量被限制在单位球里，非光滑步只是一次球投影。$\varphi$ 的梯度是 $-\boldsymbol{z}-\boldsymbol{b}$，无约束极大点在 $-\boldsymbol{b}=(-3,0)^{\top}$，投影到单位球后得 $\boldsymbol{z}^{*}=(-1,0)^{\top}$；再由 $\boldsymbol{x}^{*}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{*})=-\boldsymbol{z}^{*}=(1,0)^{\top}$。
    
    核验：$(P)$ 在 $\boldsymbol{x}^{*}=(1,0)^{\top}$ 处的值为 $\frac12+2=2.5$，与 $(D)$ 在 $\boldsymbol{z}^{*}$ 处的值 $-\frac12+3=2.5$ 相同；而 $\boldsymbol{x}=(2,0)^{\top}$ 给出 $2+1=3>2.5$，故 $(1,0)^{\top}$ 确实更优。

## 7. 术语速查

| 术语 | 英文 | 首次定义或使用 |
| :--- | :--- | :--- |
| 适当闭凸函数 | proper closed convex function | 第 1 节；[凸函数](convex-functions.md) |
| 共轭函数 | conjugate function | 第 1 节；[凸函数](convex-functions.md) |
| 邻近算子 | proximal operator | 第 1 节与第 2 节 |
| 强凸函数 | strongly convex function | 第 1 节；[凸函数](convex-functions.md) |
| 强对偶 | strong duality | 第 1 节；[对偶理论](duality.md) |
| 对偶问题 | dual problem | 第 1 节 |
| 指示函数 | indicator function | 第 2 节（$\delta_S$） |
| Moreau 分解 | Moreau decomposition | [对偶近似点梯度法](dual-algorithms-proximal.md) 的定理 2.1 |
| 交替极小 | alternating minimization | [对偶近似点梯度法](dual-algorithms-proximal.md) 的定理 3.1 |
| 对偶次梯度法 | dual subgradient method | [对偶近似点梯度法](dual-algorithms-proximal.md) 第 1 节 |
| 原始–对偶混合梯度 | primal–dual hybrid gradient，PDHG | [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 第 2 节 |
| 部分原始–对偶间隙 | partial primal–dual gap | 同页定义 4.1 |
| 遍历平均 | ergodic averaging | 同页定理 5.1 |
| Chambolle–Pock 外推 | extrapolation | 同页命题 3.1 |
| 鞍点 | saddle point | 同页定义 1.1 |

## 相关页面

- 子页：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[对偶近似点梯度法](dual-algorithms-proximal.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 前置：[对偶理论](duality.md)、[凸函数](convex-functions.md)、[梯度类方法与加速](gradient-accelerated.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 相关与工具：[最优性条件](optimality.md)、[牛顿法](newton.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)
- 栏目索引：[最优化](index.md)

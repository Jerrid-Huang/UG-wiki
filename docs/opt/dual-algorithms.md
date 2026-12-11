# 对偶算法

原问题的复合结构 $f(\boldsymbol{x})+h(A\boldsymbol{x})$ 常常让近端方法无从下手：即使 $h$ 的近似点算子有闭式解，$h(A\boldsymbol{x})$ 一般也没有。对偶算法把这一困难搬到对偶变量上，在对偶问题里做一阶方法，再用 Moreau 分解把结果翻译回原始变量。本页是这一组四页的入口：给出对偶问题的构造与统一记号，把两条路线分给三张子页，最后留一个把 $(P)$ 与 $(D)$ 各写一遍的短例题。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md) 中的共轭函数与次微分关系、[对偶理论](duality.md) 中的 Lagrange 对偶与鞍点刻画、[梯度类方法与加速](gradient-accelerated.md) 中的近似点梯度法。后续：[增广拉格朗日函数法](alm.md) 与[交替方向乘子法](admm.md) 从增广拉格朗日侧推出同一个迭代，[牛顿法](newton.md) 处理子问题中的二阶信息，[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md) 提供 $\lVert A\rVert_2$ 与对偶范数的记号。

## 1. 这一组页面讨论的问题

原问题取分离形式 $(P)\ \min_{\boldsymbol{x}}\ f(\boldsymbol{x})+h(A\boldsymbol{x})$，其中 $f$ 与 $h$ 分别是 $\mathbb{R}^n$ 与 $\mathbb{R}^m$ 上的适当闭凸函数，$A\in\mathbb{R}^{m\times n}$。引入辅助变量 $\boldsymbol{y}$ 把两个函数分开，约束问题 $\min f(\boldsymbol{x})+h(\boldsymbol{y})$、$A\boldsymbol{x}=\boldsymbol{y}$ 的拉格朗日函数是 $L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})=f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^T(A\boldsymbol{x}-\boldsymbol{y})$，对应的对偶问题是

$$\max_{\boldsymbol{z}}\ \varphi(\boldsymbol{z})=-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$

对偶问题对一阶算法友好：$(D)$ 无约束或只有简单约束，$\varphi$ 的光滑部分来自 $f^{*}$、非光滑部分 $h^{*}$ 常带闭式的近似点算子，而且 $\varphi$ 常有**可分**结构。直接对 $(P)$ 用次梯度法太慢且步长难选，用梯度法又要求 $h(A\boldsymbol{x})$ 可微，所以对偶侧的算法都把 $\varphi$ 拆成 “光滑项 + 近似点算子好算的非光滑项”。

## 2. 记号

| 记号 | 含义 |
| :--- | :--- |
| $f,\ h$ | 适当闭凸函数，$f$ 作用在 $\boldsymbol{x}$ 上、$h$ 作用在 $A\boldsymbol{x}$ 上 |
| $A\in\mathbb{R}^{m\times n}$ | 线性算子；$L=\lVert A\rVert_2^2$ 是它的谱范数平方 |
| $\boldsymbol{x},\boldsymbol{y},\boldsymbol{z}$ | 原始变量、分离变量与对偶变量 |
| $f^{*},\ h^{*}$ | $f$ 与 $h$ 的共轭函数 |
| $\varphi(\boldsymbol{z})$ | 对偶目标 $-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z})$ |
| $\alpha_k,\delta_k$ 或 $t,s$ | 原始变量与对偶变量的步长 |

三页沿用这张表；判断一个 $h$ 是否“好算”，看的是 $h^{*}$ 的近似点算子，而不是 $h(A\boldsymbol{x})$ 的。

## 3. 两条路线的分工

| 路线 | 每一步更新什么 | 主要代价 |
| :--- | :--- | :--- |
| 对偶近似点梯度法 | 只在 $\boldsymbol{z}$ 上做梯度上升与一次近似点映射，再由 $\boldsymbol{x}=\nabla f^{*}(-A^T\boldsymbol{z})$ 还原原始变量 | 要求 $f$ 强凸（$f^{*}$ 才光滑），对 $h$ 几乎无要求 |
| 原始–对偶混合梯度（PDHG、Chambolle–Pock） | 交替更新 $\boldsymbol{z}$ 与 $\boldsymbol{x}$，每步一次近似点算子 | 不要求 $f$ 强凸，但步长受 $st\lVert A\rVert_2^2<1$ 限制 |

两条路线都不去算 $h(A\boldsymbol{x})$ 的近似点算子，只用 $f$（或 $f^{*}$）与 $h^{*}$ 的近似点算子。

## 4. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [从原问题到对偶问题](dual-algorithms-dual-problem.md) | 分离形式与原–对偶问题、对偶问题为何适合一阶方法、强凸函数共轭的 $\frac{1}{\mu}$-Lipschitz 光滑性、复合项的 Lipschitz 常数 $\frac{\lVert A\rVert_2^2}{\mu}$ |
| [对偶近似点梯度法](dual-algorithms-proximal.md) | 对偶次梯度法与近似点格式、Moreau 分解、交替极小的原始形式、范数项与分块范数的投影步、可分结构上的并行 |
| [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) | 鞍点问题、PDHG 的近似点形式、Chambolle–Pock 的外推、部分原始–对偶间隙、遍历平均的 $\mathcal{O}(1/N)$ 与点列收敛 |

建议顺序：第一篇把原问题翻译成对偶问题、算出光滑性常数，第二篇只在对偶变量上迭代并用 Moreau 分解还原原始变量，第三篇让两类变量一起走，在更弱的假设下得到收敛率。每页都有 1–2 个例题与 2–3 道习题，习题答案折叠在页末。

## 5. 一个短例题

!!! example "例 1.1（分离形式与对偶问题各写一遍）"
    设 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}\|_2^2$、$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$、$A=I$、$\boldsymbol{b}=(3,0)^T$。写出 $(P)$ 与 $(D)$，再由对偶最优解还原原始最优解。

??? note "解答"
    $(P)$ 是 $\min_{\boldsymbol{x}}\frac12\|\boldsymbol{x}\|_2^2+\|\boldsymbol{x}-\boldsymbol{b}\|_2$。$\frac12\|\cdot\|_2^2$ 的共轭是它自己，而 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_2$ 的共轭是 $\boldsymbol{b}^T\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_2\le1\}}(\boldsymbol{z})$（推导见[对偶近似点梯度法](dual-algorithms-proximal.md) 的命题 4.1），故

    $$(D)\quad\max_{\|\boldsymbol{z}\|_2\le1}\ -\frac12\|\boldsymbol{z}\|_2^2-\boldsymbol{b}^T\boldsymbol{z},$$

    对偶变量被限制在单位球里，非光滑步只是一次球投影。$\varphi$ 的梯度是 $-\boldsymbol{z}-\boldsymbol{b}$，无约束极大点在 $-\boldsymbol{b}=(-3,0)^T$，投影到单位球后得 $\boldsymbol{z}^{*}=(-1,0)^T$；再由 $\boldsymbol{x}^{*}=\nabla f^{*}(-A^T\boldsymbol{z}^{*})=-\boldsymbol{z}^{*}=(1,0)^T$。

    核验：$(P)$ 在 $\boldsymbol{x}^{*}=(1,0)^T$ 处的值为 $\frac12+2=2.5$，与 $(D)$ 在 $\boldsymbol{z}^{*}$ 处的值 $-\frac12+3=2.5$ 相同；而 $\boldsymbol{x}=(2,0)^T$ 给出 $2+1=3>2.5$，故 $(1,0)^T$ 确实更优。

## 6. 相关页面

- 子页：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[对偶近似点梯度法](dual-algorithms-proximal.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 先修：[对偶理论](duality.md)、[凸函数](convex-functions.md)、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 相关：[最优性条件](optimality.md)、[牛顿法](newton.md)
- 记号与工具：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)

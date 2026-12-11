# 凸函数

凸集决定了可行区域的形状，凸函数决定了目标函数的形状：两者同时具备时，局部最优才等于全局最优，一阶条件才是充要条件，梯度法的收敛速度才有保证。

本页是「凸函数」主题的入口：三张子页依次回答「怎样判定一个函数凸」「凸性在组合、取上确界与部分最小化下怎样保持」「不凸时还能保留什么」。本页只保留主线、判定流程与一张内容表。

!!! tip "前置与后续"
    前置：凸集的定义与保凸的运算见[凸集](convex-sets.md)一组（先读[凸集、凸组合与凸包](convex-sets-basics.md)）；多元函数的梯度、海瑟矩阵与 Taylor 展开见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)与[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)。
    后续：[最优性条件](optimality.md)把一阶与二阶条件升级为最优性的充要条件，[对偶理论](duality.md)用共轭函数建立 Lagrange 对偶，[梯度下降法](gradient-descent.md)用强凸性给出线性收敛。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [凸函数的定义与一二阶判据](convex-functions-basics.md) | 广义实值函数与上方图判据、凸函数与强凸函数的定义、一阶条件、二阶条件 |
| [Jensen 不等式与保凸运算](convex-functions-operations.md) | Jensen 不等式、非负加权和与仿射复合、逐点上确界、部分最小化、与标量函数的复合和透视 |
| [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) | 共轭函数的定义与闭凸性、拟凸函数、对数凸与对数凹、$K$-凸函数 |

三张子页是一条单线：子页一把「$f$ 凸」翻译成可检验的条件（上方图是凸集、海瑟矩阵半正定），子页二用这些判据证明组合出来的函数仍是凸的，子页三先把凸函数装进对偶的语言，再在放弃凸性时退到拟凸与对数凸。读法上，子页一的定理 5.1 与定理 6.1、子页二的定理 2.1 至定理 5.1 覆盖了绝大多数判定，子页三按需再读。

## 判定流程

记号约定：$f$ 若无特别说明都是适当的广义实值函数，$\operatorname{dom} f$、$\operatorname{epi} f$ 分别指有效定义域与上方图，$\nabla f$、$\nabla^2f$ 指梯度与海瑟矩阵，$f^*$ 指共轭函数。

面对一个新函数 $f$，按下面的顺序试，命中一条即可停止：

1. 能否写成已知凸函数的非负加权和、逐点上确界、部分最小化或与标量函数的复合？能，则由[Jensen 不等式与保凸运算](convex-functions-operations.md)的定理 2.1、定理 3.1、定理 4.1 与定理 5.1 得凸。
2. 能否算出海瑟矩阵并验证 $\nabla^2f\succeq0$？能，则由[凸函数的定义与一二阶判据](convex-functions-basics.md)的定理 6.1 得凸。
3. 可微但算不动二阶导：改用一阶条件 $f(y)\ge f(x)+\nabla f(x)^T(y-x)$，见同一页的定理 5.1。
4. 都不成立：退一步问「只要求下水平集凸是否够用」，见[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)的定义 3.1。

前三条各自对应一条已证的封闭性或判据，第四条只在前三条都失效时才需要：拟凸弱于凸，但对分式线性规划、单调变换下的问题已经够用。

## 例题

!!! example "例 1（一题走完三张子页）"
    判断 $f(x)=e^{x_1+x_2}-\log x_2$（$x_2>0$）在 $\{x\mid x_2>0\}$ 上是否凸，并指出用到的结论分别来自哪张子页。

??? note "解答"
    第一步（$e^{x_1+x_2}$）：指数函数凸且单调递增，$x_1+x_2$ 是仿射函数，由[Jensen 不等式与保凸运算](convex-functions-operations.md)的定理 5.1 第一种情形（$g$ 凸、$\tilde h=e^{t}$ 凸且不减）知 $e^{x_1+x_2}$ 凸。

    第二步（$-\log x_2$）：$-\log t$ 凸且单调递减，$x_2$ 是仿射函数（既凸又凹），由定理 5.1 第二种情形知 $-\log x_2$ 凸；也可直接算出二阶导 $1/x_2^2>0$，见[凸函数的定义与一二阶判据](convex-functions-basics.md)的定理 6.1。

    第三步（求和）：两个凸函数的非负加权和仍凸（定理 2.1），故 $f$ 在 $\{x_2>0\}$ 上凸。若只问「下水平集是否凸」，那属于拟凸的范畴，见[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)的定义 3.1。

## 小结

- 凸性的三种等价刻画：弦不等式、上方图是凸集、一阶条件；二阶条件只对二阶可微的 $f$ 可用。
- 判定凸性几乎总是用保凸运算拼装，很少回到定义逐点验证。
- Jensen 不等式是 $f(\mathbb{E}z)\le\mathbb{E}f(z)$，凹函数不等号反向。
- 共轭函数与 $f$ 是否凸无关：只要 $f$ 适当，$f^*$ 就闭凸；$f^{**}\le f$，$f$ 闭凸时取等。
- 放弃凸性时，拟凸只保留下水平集凸，对数凸在对数尺度上保留凸性，$K$-凸把不等号换成锥序。
- 强凸是把凸性定量化：$g(x)=f(x)-\frac{m}{2}\lVert x\rVert^2$ 仍凸，它保证最小值点唯一，却不保证最小值存在。
- 两侧都要能用：一阶条件给出全局下界（切平面在图像下方），二阶条件给出可计算的判据，二者在证明里交替出现。

## 相关页面

- 子页：[凸函数的定义与一二阶判据](convex-functions-basics.md)（定义、上方图、强凸、一阶与二阶条件）
- 子页：[Jensen 不等式与保凸运算](convex-functions-operations.md)（Jensen、上确界、部分最小化、复合与透视）
- 子页：[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)（共轭、拟凸、对数凸、$K$-凸）
- 前置：[凸集](convex-sets.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[函数逼近与最小二乘拟合](../math/numerical-analysis/approximation.md)
- 相关：[随机过程引论](../math/probability/basics.md)、[鞅过程](../math/probability/martingale.md)
- 后续：[最优性条件](optimality.md)、[对偶理论](duality.md)、[梯度下降法](gradient-descent.md)
- 本区索引：[最优化](./index.md)

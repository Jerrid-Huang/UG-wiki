# 从原问题到对偶问题

复合结构 $f(\boldsymbol{x})+h(A\boldsymbol{x})$ 直接交给近似点方法会遇到一个障碍：即使 $h$ 的近似点算子有闭式解，$h(A\boldsymbol{x})$ 一般也没有。本页把两个函数用辅助变量分开，得到只含两个共轭的对偶问题，再算出对偶目标的光滑性常数——它决定了本组后两篇各自的步长上界。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md) 与[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 中的共轭函数、次微分关系与 Fenchel 等号情形，[Lagrange 函数与弱对偶](duality-basics.md) 中的 Lagrange 对偶函数，[梯度类方法与加速](gradient-accelerated.md) 中的 Lipschitz 光滑与近似点梯度法。本页是[对偶算法](dual-algorithms.md) 这一组的第一篇；后续：[对偶近似点梯度法](dual-algorithms-proximal.md) 用本页的 $\frac{\|A\|_2^2}{\mu}$ 定步长并把结果还原成原始变量，[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 在更弱的假设下同时更新两类变量。

## 1. 分离形式与原–对偶问题

!!! abstract "定义 1.1（分离形式与原–对偶问题）"
    设 $f$ 与 $h$ 分别是 $\mathbb{R}^n$ 与 $\mathbb{R}^m$ 上的适当闭凸函数，$A\in\mathbb{R}^{m\times n}$。称

    $$(P)\quad\min_{\boldsymbol{x}}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(A\boldsymbol{x})$$

    为**原问题**（primal problem）。引入辅助变量 $\boldsymbol{y}$ 把两个函数分离，得到等价约束问题 $\min f(\boldsymbol{x})+h(\boldsymbol{y})$ 与约束 $A\boldsymbol{x}=\boldsymbol{y}$，其拉格朗日函数 $L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})=f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^T(A\boldsymbol{x}-\boldsymbol{y})$ 对应的对偶问题是

    $$(D)\quad\max_{\boldsymbol{z}}\ \varphi(\boldsymbol{z})=-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$

## 2. 对偶问题为什么适合一阶方法

对偶问题对一阶算法很 “友好”，理由有三条：

- $(D)$ 无约束或只有简单约束，例如 $h(\boldsymbol{y})=\|\boldsymbol{y}\|$ 时 $\operatorname{dom}h^{*}$ 就是 $\|\cdot\|$ 对偶范数的单位球；
- $\varphi$ 可微，或者它的非光滑部分 $h^{*}$ 带有闭式的近似点算子；
- $\varphi$ 还常有**可分**结构，能拆成更小的并行子问题。

反过来，直接对 $(P)$ 用次梯度法太慢且步长难选，用梯度法又要求 $h(A\boldsymbol{x})$ 可微。于是对偶侧的算法都把 $\varphi$ 拆成 “梯度 Lipschitz 的光滑项 + 近似点算子好算的非光滑项”，本组后两篇各给一种拆法。

## 3. 强凸函数的共轭是光滑的

!!! abstract "定理 3.1（强凸函数共轭的光滑性）"
    设 $f$ 是适当且闭的强凸函数，强凸参数 $\mu>0$。则 $f^{*}$ 在全空间 $\mathbb{R}^n$ 上有定义且可微，并获得如下**余强制性**（coercivity）：对任意 $\boldsymbol{y}_1,\boldsymbol{y}_2$，

    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^T\left(\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\right)\ge\mu\left\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\right\|_2^2,$$

    从而 $\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz 连续的。

??? note "证明"
    **要证**：$f^{*}$ 在 $\mathbb{R}^n$ 上处处有限、可微，$\nabla f^{*}$ 满足常数为 $\frac{1}{\mu}$ 的 Lipschitz 估计，并且余强制性不等式成立。

    **已知**：$f$ 适当、闭、$\mu$-强凸（[凸函数的定义与一二阶判据](convex-functions-basics.md) 定义 4.1）；共轭定义 $f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{\boldsymbol{y}^T\boldsymbol{x}-f(\boldsymbol{x})\}$（[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定义 1.1）；共轭的次微分关系（Fenchel 等号情形）

    $$\boldsymbol{y}\in\partial f(\boldsymbol{x})\iff f(\boldsymbol{x})+f^{*}(\boldsymbol{y})=\boldsymbol{x}^T\boldsymbol{y}\iff\boldsymbol{x}\in\partial f^{*}(\boldsymbol{y}).$$

    **第一步：极小点存在且唯一，故 $f^{*}$ 处处有限。** 对固定 $\boldsymbol{y}$，$\varphi(\boldsymbol{x})=f(\boldsymbol{x})-\boldsymbol{y}^T\boldsymbol{x}$ 仍强凸且闭（减去线性项不改这两条）。强凸函数的下水平集有界，故由 Weierstrass 定理 $\varphi$ 有极小点，强凸性保证唯一，记为 $\boldsymbol{x}(\boldsymbol{y})$；于是 $f^{*}(\boldsymbol{y})=\boldsymbol{y}^T\boldsymbol{x}(\boldsymbol{y})-f(\boldsymbol{x}(\boldsymbol{y}))$ 是有限实数。

    **第二步：$\partial f^{*}(\boldsymbol{y})$ 是单点集，故 $f^{*}$ 可微。** 这一步把上一步的唯一极小点与 $f^{*}$ 的梯度对上。由已知的次微分关系，

    $$\boldsymbol{x}\in\partial f^{*}(\boldsymbol{y})\iff\boldsymbol{y}\in\partial f(\boldsymbol{x})\iff\boldsymbol{x}\in\arg\min_{\boldsymbol{x}}\left\{\boldsymbol{y}^T\boldsymbol{x}-f(\boldsymbol{x})\right\},$$

    右端是单点集 $\{\boldsymbol{x}(\boldsymbol{y})\}$，故 $\partial f^{*}(\boldsymbol{y})=\{\boldsymbol{x}(\boldsymbol{y})\}$；凸函数的次微分是单点集当且仅当它在该点可微，所以 $\nabla f^{*}(\boldsymbol{y})=\boldsymbol{x}(\boldsymbol{y})$。

    **第三步：对 $\tilde f$ 写两条次梯度不等式并相加。** 这一步给出内积 $\langle\boldsymbol{y}_1-\boldsymbol{y}_2,\boldsymbol{x}_1-\boldsymbol{x}_2\rangle$ 的下界。记 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$，则 $\boldsymbol{y}_i\in\partial f(\boldsymbol{x}_i)$。取 $\tilde f(\boldsymbol{x})=f(\boldsymbol{x})-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$：强凸性说明 $\tilde f$ 凸，且

    $$\partial\tilde f(\boldsymbol{x}_i)=\partial f(\boldsymbol{x}_i)-\mu\boldsymbol{x}_i\ \ni\ \boldsymbol{y}_i-\mu\boldsymbol{x}_i,$$

    这里用了 $\partial\big(\frac{\mu}{2}\|\cdot\|_2^2\big)(\boldsymbol{x})=\mu\boldsymbol{x}$。对凸函数 $\tilde f$ 在 $\boldsymbol{x}_1$、$\boldsymbol{x}_2$ 处各写一条次梯度不等式：

    $$\tilde f(\boldsymbol{x}_2)\ \ge\ \tilde f(\boldsymbol{x}_1)+\left\langle\boldsymbol{y}_1-\mu\boldsymbol{x}_1,\ \boldsymbol{x}_2-\boldsymbol{x}_1\right\rangle,\qquad\tilde f(\boldsymbol{x}_1)\ \ge\ \tilde f(\boldsymbol{x}_2)+\left\langle\boldsymbol{y}_2-\mu\boldsymbol{x}_2,\ \boldsymbol{x}_1-\boldsymbol{x}_2\right\rangle.$$

    两式相加时 $\tilde f$ 项抵消；记 $\boldsymbol{d}=\boldsymbol{x}_2-\boldsymbol{x}_1$，则第二式里的内积方向是 $-\boldsymbol{d}$，两内积之和为 $(\boldsymbol{y}_1-\boldsymbol{y}_2)^T\boldsymbol{d}+\mu\|\boldsymbol{d}\|_2^2$，故

    $$0\ \ge\ (\boldsymbol{y}_1-\boldsymbol{y}_2)^T\boldsymbol{d}+\mu\|\boldsymbol{d}\|_2^2\iff(\boldsymbol{y}_1-\boldsymbol{y}_2)^T(\boldsymbol{x}_1-\boldsymbol{x}_2)\ \ge\ \mu\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2^2.$$

    **第四步：用 Cauchy–Schwarz 约去公因子，得 Lipschitz 估计。** 把 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$ 代回上式即余强制性。再用 Cauchy–Schwarz 把左端放大，得

    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^T(\boldsymbol{x}_1-\boldsymbol{x}_2)\ \le\ \|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2,\qquad \mu\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2^2\ \le\ (\boldsymbol{y}_1-\boldsymbol{y}_2)^T(\boldsymbol{x}_1-\boldsymbol{x}_2).$$

    若 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2=0$，则 $\nabla f^{*}$ 在两点取值相同，Lipschitz 估计平凡；否则两边约去正数 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2$，得 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2\le\frac{1}{\mu}\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2$，即 $\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz 的。

    **结论**：强凸函数的共轭处处可微，其梯度就是强凸函数的最优解映射，Lipschitz 常数为强凸参数的倒数。$\square$

## 4. 复合项的光滑性与步长尺度

!!! abstract "命题 4.1（复合项的光滑性）"
    在与定理 3.1 相同的假设下，$g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$ 可微，且 $\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^T\boldsymbol{z})$ 是 $\frac{\|A\|_2^2}{\mu}$-Lipschitz 连续的。

??? note "证明"
    **要证**：$\|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2$ 对一切 $\boldsymbol{z}_1,\boldsymbol{z}_2$ 成立。

    **已知**：定理 3.1（$f^{*}$ 处处可微，$\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz）；$g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$；谱范数的定义 $\|A\boldsymbol{u}\|_2\le\|A\|_2\|\boldsymbol{u}\|_2$，且 $A$ 与 $A^T$ 的谱范数相同。

    **第一步：用链式法则说明 $g$ 可微并写出 $\nabla g$。** 内层映射 $\boldsymbol{z}\mapsto-A^T\boldsymbol{z}$ 的 Jacobi 矩阵是 $-A$，$f^{*}$ 处处可微（定理 3.1），故复合后可微且

    $$\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^T\boldsymbol{z}).$$

    **第二步：把两次取值之差的范数逐层放大。** 下面链条的三个不等号依次是：谱范数不等式（用于 $A$）、定理 3.1 的 Lipschitz 估计（自变量之差为 $-A^T\boldsymbol{z}_1-(-A^T\boldsymbol{z}_2)=-A^T(\boldsymbol{z}_1-\boldsymbol{z}_2)$）、谱范数不等式（用于 $A^T$）：

    $$\left\|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\right\|_2=\left\|A\left(\nabla f^{*}(-A^T\boldsymbol{z}_1)-\nabla f^{*}(-A^T\boldsymbol{z}_2)\right)\right\|_2\le\|A\|_2\left\|\nabla f^{*}(-A^T\boldsymbol{z}_1)-\nabla f^{*}(-A^T\boldsymbol{z}_2)\right\|_2\le\frac{\|A\|_2}{\mu}\left\|A^T(\boldsymbol{z}_1-\boldsymbol{z}_2)\right\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2.$$

    **第三步：读出 Lipschitz 常数。** 上式对任意 $\boldsymbol{z}_1,\boldsymbol{z}_2$ 成立，故 $\nabla g$ 的 Lipschitz 常数不超过 $\frac{\|A\|_2^2}{\mu}$，即命题所说的 $\frac{\|A\|_2^2}{\mu}$-Lipschitz 连续。

    **结论**：复合项 $g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$ 与 $f^{*}$ 一样光滑，其梯度 Lipschitz 常数被 $\frac{\|A\|_2^2}{\mu}$ 控制。$\square$

于是 $\varphi(\boldsymbol{z})=-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z})$ 正好是“光滑项 + 简单非光滑项”的复合结构，适合用近似点梯度法求解；矩阵的尺度通过 $\frac{\|A\|_2^2}{\mu}$ 直接决定了可用的步长。

## 例题

!!! example "例 1.1（二次函数的共轭与复合项的光滑性）"
    设 $f(\boldsymbol{x})=\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$（$\mu>0$）、$A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$。求 $f^{*}$ 与 $\nabla f^{*}$，验证定理 3.1 的余强制性不等式与 Lipschitz 估计，再算出 $g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$ 的 Lipschitz 常数，并与命题 4.1 的界 $\frac{\|A\|_2^2}{\mu}$ 比较。

??? note "解答"
    共轭是一个一元二次上确界：$\sup_{\boldsymbol{x}}\{\boldsymbol{y}^T\boldsymbol{x}-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2\}$ 在 $\boldsymbol{x}=\boldsymbol{y}/\mu$ 处取到，故 $f^{*}(\boldsymbol{y})=\frac{\|\boldsymbol{y}\|_2^2}{2\mu}$、$\nabla f^{*}(\boldsymbol{y})=\boldsymbol{y}/\mu$。

    验证定理 3.1：取 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)=\boldsymbol{y}_i/\mu$，左端为 $(\boldsymbol{y}_1-\boldsymbol{y}_2)^T(\boldsymbol{y}_1-\boldsymbol{y}_2)/\mu=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，右端为 $\mu\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu^2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，两端相等，故余强制性取等号；再由 $\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\|_2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2/\mu$ 读出 Lipschitz 常数 $\frac{1}{\mu}$。

    复合项：$g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})=\frac{\|A^T\boldsymbol{z}\|_2^2}{2\mu}=\frac{z_1^2+4z_2^2}{2\mu}$，故 $\nabla g(\boldsymbol{z})=\frac{1}{\mu}(z_1,4z_2)^T$，它是 $\frac{4}{\mu}$-Lipschitz 的。另一方面 $\|A\|_2^2=\lambda_{\max}(A^TA)=4$，命题 4.1 的上界 $\frac{\|A\|_2^2}{\mu}=\frac{4}{\mu}$ 恰好取到。

    **结论**：$\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz 的，$\nabla g$ 是 $\frac{\|A\|_2^2}{\mu}$-Lipschitz 的，本例中这两个界都取等号。$\square$

## 习题

1. 设 $f(\boldsymbol{x})=\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$，写出 $f^{*}$ 与 $\nabla f^{*}$，并把定理 3.1 的余强制性不等式两端分别算出，说明它取等号。

2. 设 $f$ 强凸、$h(\boldsymbol{y})=\delta_{\{\boldsymbol{0}\}}(\boldsymbol{y})$（即原问题是 $\min f(\boldsymbol{x})$ s.t. $A\boldsymbol{x}=\boldsymbol{0}$）。写出 $h^{*}$ 与 $(D)$，并说明对偶问题是无约束的凹极大化。

3. 设 $A$ 是正交矩阵（$A^TA=I$）、$f$ 是 $\mu$-强凸的。用命题 4.1 说明 $g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$ 的梯度 Lipschitz 常数就是 $\frac{1}{\mu}$。

??? note "习题答案"
    **1.** $f^{*}(\boldsymbol{y})=\frac{\|\boldsymbol{y}\|_2^2}{2\mu}$、$\nabla f^{*}(\boldsymbol{y})=\boldsymbol{y}/\mu$。取 $\boldsymbol{x}_i=\boldsymbol{y}_i/\mu$，左端为 $\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，右端为 $\mu\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu^2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，两端相等，不等式取等号；又 $\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\|_2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2/\mu$，故 Lipschitz 常数为 $\frac{1}{\mu}$。

    **2.** $h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^T\boldsymbol{y}-\delta_{\{\boldsymbol{0}\}}(\boldsymbol{y})\}=0$，故 $(D)$ 为 $\max_{\boldsymbol{z}}-f^{*}(-A^T\boldsymbol{z})$，没有约束；$f$ 强凸时 $f^{*}$ 可微（定理 3.1），于是 $(D)$ 是光滑凹函数的无约束极大化。

    **3.** 正交矩阵满足 $\|A\|_2=1$ 与 $\|A^T\boldsymbol{u}\|_2=\|\boldsymbol{u}\|_2$，故命题 4.1 给出常数 $\frac{\|A\|_2^2}{\mu}=\frac{1}{\mu}$。取 $f(\boldsymbol{x})=\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$，则 $g(\boldsymbol{z})=\frac{\|A^T\boldsymbol{z}\|_2^2}{2\mu}=\frac{\|\boldsymbol{z}\|_2^2}{2\mu}$，$\nabla g(\boldsymbol{z})=\boldsymbol{z}/\mu$ 的 Lipschitz 常数恰为 $\frac{1}{\mu}$，故这个界不能改小。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 兄弟页：[对偶近似点梯度法](dual-algorithms-proximal.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 先修：[凸函数](convex-functions.md)、[对偶理论](duality.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 记号与工具：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)

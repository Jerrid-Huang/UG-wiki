# 从原问题到对偶问题

把一个函数与一个线性映射复合后直接交给近似点方法会遇到障碍：即使未复合的函数有闭式的近似点算子，复合后的项一般也没有。

本页引入辅助变量把两个函数分开，得到只含两个共轭的对偶问题，再算出对偶目标中光滑项的 Lipschitz 常数；这个常数决定了对偶近似点梯度法的步长上界。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md) 与[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 中的共轭函数与次微分关系，[Lagrange 函数与弱对偶](duality-basics.md) 中的对偶函数，[梯度类方法与加速](gradient-accelerated.md) 中的近似点梯度法。
    后续：[对偶近似点梯度法](dual-algorithms-proximal.md) 用本页算出的光滑性常数决定步长并还原原始变量；[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 在更弱的假设下同时更新两类变量。

## 1. 分离形式与原–对偶问题

复合项把两个函数绑在一起，直接求它的近似点算子一般不可行。

用一个辅助变量把两个函数分开，对偶变量就只通过两个共轭函数起作用。

!!! abstract "定义 1.1（分离形式与原–对偶问题）"
    设 $f:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 与 $h:\mathbb{R}^m\to\mathbb{R}\cup\{+\infty\}$ 为适当闭凸函数，$A\in\mathbb{R}^{m\times n}$。称

    $$(P)\quad \min_{\boldsymbol{x}\in\mathbb{R}^n}\ f(\boldsymbol{x})+h(A\boldsymbol{x})$$

    为**原问题**（primal problem）。记 $f^{*}$、$h^{*}$ 分别为 $f$、$h$ 的共轭函数（[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定义 1.1）。

    引入 $\boldsymbol{y}\in\mathbb{R}^m$ 与 $A\boldsymbol{x}=\boldsymbol{y}$，$(P)$ 等价于约束问题 $\min_{\boldsymbol{x},\boldsymbol{y}}\ f(\boldsymbol{x})+h(\boldsymbol{y})$，其**拉格朗日函数**（Lagrangian）为

    $$L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})=f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^{\top}(A\boldsymbol{x}-\boldsymbol{y}),\qquad \boldsymbol{z}\in\mathbb{R}^m,$$

    其中 $\boldsymbol{z}$ 是等式约束的乘子，符号不受限制。

    记**对偶函数**（dual function）$\varphi(\boldsymbol{z})=\inf_{\boldsymbol{x},\boldsymbol{y}}L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})$；逐项取下确界得

    $$\varphi(\boldsymbol{z})=-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z}),$$

    相应的**对偶问题**（dual problem）为

    $$(D)\quad \max_{\boldsymbol{z}\in\mathbb{R}^m}\ \varphi(\boldsymbol{z})=-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$

由此，$\boldsymbol{z}$ 没有显式约束，约束全部藏在 $h^{*}$ 的有限定义域里。

余下的问题是 $f^{*}$ 有多光滑。

## 2. 对偶问题为什么适合一阶方法

$(D)$ 把原问题中的复合项换成了两个共轭函数的和。

这样写对一阶方法有三条便利：

- 变量 $\boldsymbol{z}$ 无显式约束，约束藏在 $h^{*}$ 的有限定义域里；例如 $h(\boldsymbol{y})=\|\boldsymbol{y}\|_2$ 时 $h^{*}$ 在单位球 $\{\|\boldsymbol{z}\|_2\le1\}$ 内取 $0$、球外取 $+\infty$；
- 只要 $f^{*}$ 可微，光滑项就能直接取梯度，而非光滑项 $h^{*}$ 常带闭式的近似点算子；
- $\varphi$ 常具有**可分**（separable）结构，能拆成多个并行的子问题。

由共轭函数恒为闭凸（[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定理 2.1），$\varphi$ 是凹函数，所以 $(D)$ 是凹极大化。

反过来，对 $(P)$ 用次梯度法步长难选，用梯度法又要求 $h(A\boldsymbol{x})$ 可微。

于是对偶侧的算法都把 $(D)$ 拆成「梯度 Lipschitz 的光滑项 + 近似点算子好算的非光滑项」。

要定步长，先要算出光滑项的 Lipschitz 常数。

## 3. 强凸函数的共轭是光滑的

上面的便利之一要求 $f^{*}$ 可微。

强凸性正好保证这一点，并且把强凸参数 $\mu$ 转成梯度的 Lipschitz 常数 $\frac{1}{\mu}$。

!!! abstract "定理 3.1（强凸函数共轭的光滑性）"
    设 $f:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 适当、闭且 $\mu$-强凸，$\mu>0$（[凸函数的定义与一二阶判据](convex-functions-basics.md) 定义 4.1，参数换记为 $\mu$）。则 $f^{*}$ 在 $\mathbb{R}^n$ 上处处有限且可微，对一切 $\boldsymbol{y}_1,\boldsymbol{y}_2\in\mathbb{R}^n$ 满足**余强制性**（co-coercivity）

    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^{\top}\bigl(\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\bigr)\ge\mu\bigl\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\bigr\|_2^2,$$

    从而 $\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz 连续的。

??? note "证明"
    **要证**：$f^{*}$ 在 $\mathbb{R}^n$ 上处处有限、可微，$\nabla f^{*}$ 满足余强制性不等式与 $\frac{1}{\mu}$-Lipschitz 估计。

    **已知**：$f$ 适当、闭、$\mu$-强凸（[凸函数的定义与一二阶判据](convex-functions-basics.md) 定义 4.1）；共轭定义 $f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\}$（[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定义 1.1）；共轭函数恒为闭凸（[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 定理 2.1）；次微分关系

    $$\boldsymbol{y}\in\partial f(\boldsymbol{x})\iff f(\boldsymbol{x})+f^{*}(\boldsymbol{y})=\boldsymbol{x}^{\top}\boldsymbol{y}\iff \boldsymbol{x}\in\partial f^{*}(\boldsymbol{y}).$$

    **第一步（极小点存在且唯一）**：这一步保证 $f^{*}$ 处处有限。固定 $\boldsymbol{y}$，令 $\phi(\boldsymbol{x})=f(\boldsymbol{x})-\boldsymbol{y}^{\top}\boldsymbol{x}$。减去线性函数不改变强凸性与闭性，故 $\phi$ 仍 $\mu$-强凸且闭。

    由定义 4.1 的等价形式，$f-\frac{\mu}{2}\|\cdot\|_2^2$ 凸，对 $\phi$ 同理；于是对任意 $\boldsymbol{x}_0$ 与 $\boldsymbol{g}\in\partial\phi(\boldsymbol{x}_0)$，

    $$\phi(\boldsymbol{x})\ge\phi(\boldsymbol{x}_0)+\boldsymbol{g}^{\top}(\boldsymbol{x}-\boldsymbol{x}_0)+\frac{\mu}{2}\|\boldsymbol{x}-\boldsymbol{x}_0\|_2^2.$$

    于是下水平集有界，由 Weierstrass 定理取得极小点；强凸性保证极小点唯一，记为 $\boldsymbol{x}(\boldsymbol{y})$。故 $f^{*}(\boldsymbol{y})=\boldsymbol{y}^{\top}\boldsymbol{x}(\boldsymbol{y})-f(\boldsymbol{x}(\boldsymbol{y}))\in\mathbb{R}$。

    **第二步（$\partial f^{*}$ 是单点集，故可微）**：这一步把唯一极小点与 $f^{*}$ 的梯度对上。

    由已知的次微分关系，

    $$\boldsymbol{x}\in\partial f^{*}(\boldsymbol{y})\iff\boldsymbol{y}\in\partial f(\boldsymbol{x})\iff\boldsymbol{x}\in\arg\min_{\boldsymbol{x}}\{\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\}=\{\boldsymbol{x}(\boldsymbol{y})\}.$$

    凸函数的次微分是单点集当且仅当它在该点可微，故 $\nabla f^{*}(\boldsymbol{y})=\boldsymbol{x}(\boldsymbol{y})$。

    **第三步（两条次梯度不等式相加）**：这一步给出内积的下界。任取 $\boldsymbol{y}_1,\boldsymbol{y}_2$，记 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$，则 $\boldsymbol{y}_i\in\partial f(\boldsymbol{x}_i)$。

    令 $\tilde f(\boldsymbol{x})=f(\boldsymbol{x})-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$；强凸性定义说明 $\tilde f$ 凸，且

    $$\partial\tilde f(\boldsymbol{x}_i)=\partial f(\boldsymbol{x}_i)-\mu\boldsymbol{x}_i\ni\boldsymbol{y}_i-\mu\boldsymbol{x}_i.$$

    对凸函数 $\tilde f$ 在 $\boldsymbol{x}_1$、$\boldsymbol{x}_2$ 处各写一条次梯度不等式并相加：

    $$\tilde f(\boldsymbol{x}_2)\ge\tilde f(\boldsymbol{x}_1)+(\boldsymbol{y}_1-\mu\boldsymbol{x}_1)^{\top}(\boldsymbol{x}_2-\boldsymbol{x}_1),\qquad \tilde f(\boldsymbol{x}_1)\ge\tilde f(\boldsymbol{x}_2)+(\boldsymbol{y}_2-\mu\boldsymbol{x}_2)^{\top}(\boldsymbol{x}_1-\boldsymbol{x}_2).$$

    两式相加消去 $\tilde f$，记 $\boldsymbol{d}=\boldsymbol{x}_2-\boldsymbol{x}_1$，得

    $$0\ge(\boldsymbol{y}_1-\boldsymbol{y}_2)^{\top}\boldsymbol{d}+\mu\|\boldsymbol{d}\|_2^2.$$

    **第四步（Cauchy–Schwarz 给出 Lipschitz 估计）**：把上式改写为

    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^{\top}(\boldsymbol{x}_1-\boldsymbol{x}_2)\ge\mu\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2^2,$$

    代回 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$ 即得余强制性不等式。

    若 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2=0$ 则 Lipschitz 估计平凡；否则由 Cauchy–Schwarz，

    $$\mu\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2^2\le(\boldsymbol{y}_1-\boldsymbol{y}_2)^{\top}(\boldsymbol{x}_1-\boldsymbol{x}_2)\le\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2,$$

    约去正数 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2$ 得 $\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\|_2\le\frac{1}{\mu}\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2$。

    **结论**：强凸函数的共轭处处可微，$\nabla f^{*}(\boldsymbol{y})$ 是 $\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})$ 的唯一极大点，Lipschitz 常数为 $\frac{1}{\mu}$。$\square$

定理把 $f$ 的强凸性换成了 $f^{*}$ 的可微性与 $\frac{1}{\mu}$-Lipschitz 梯度。

强凸参数越大，对偶目标的光滑项越光滑。

## 4. 复合项的光滑性与步长尺度

对偶目标里出现 $f^{*}(-A^{\top}\boldsymbol{z})$；它先经线性映射 $-A^{\top}$ 再进入 $f^{*}$，梯度中会多出 $\|A\|_2^2$ 因子。

这一节把定理 3.1 的 $\frac{1}{\mu}$ 与 $\|A\|_2^2$ 合起来，得到对偶目标的定量光滑性。

!!! abstract "命题 4.1（复合项的光滑性）"
    在定理 3.1 的假设下，$g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})$ 在 $\mathbb{R}^m$ 上可微，且对一切 $\boldsymbol{z}_1,\boldsymbol{z}_2\in\mathbb{R}^m$，

    $$\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^{\top}\boldsymbol{z}),\qquad \|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2.$$

??? note "证明"
    **要证**：$g$ 在 $\mathbb{R}^m$ 上可微，且 $\nabla g$ 满足上述 Lipschitz 估计。

    **已知**：定理 3.1（$f^{*}$ 处处可微，$\nabla f^{*}$ 为 $\frac{1}{\mu}$-Lipschitz）；谱范数的性质 $\|A\boldsymbol{u}\|_2\le\|A\|_2\|\boldsymbol{u}\|_2$ 与 $\|A^{\top}\boldsymbol{u}\|_2\le\|A\|_2\|\boldsymbol{u}\|_2$。

    **第一步（链式法则）**：$\boldsymbol{z}\mapsto-A^{\top}\boldsymbol{z}$ 的 Jacobi 矩阵为 $-A$，$f^{*}$ 处处可微，故复合后 $g$ 可微，且

    $$\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^{\top}\boldsymbol{z}).$$

    **第二步（逐层放大）**：对任意 $\boldsymbol{z}_1,\boldsymbol{z}_2$，先用谱范数不等式，再用定理 3.1，

    $$\|A(\nabla f^{*}(-A^{\top}\boldsymbol{z}_1)-\nabla f^{*}(-A^{\top}\boldsymbol{z}_2))\|_2\le\|A\|_2\|\nabla f^{*}(-A^{\top}\boldsymbol{z}_1)-\nabla f^{*}(-A^{\top}\boldsymbol{z}_2)\|_2\le\frac{\|A\|_2}{\mu}\|A^{\top}(\boldsymbol{z}_1-\boldsymbol{z}_2)\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2.$$

    左端正是 $\|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\|_2$，故 $\nabla g$ 是 $\frac{\|A\|_2^2}{\mu}$-Lipschitz 的。

    **结论**：复合项 $f^{*}(-A^{\top}\boldsymbol{z})$ 的梯度 Lipschitz 常数由 $\frac{\|A\|_2^2}{\mu}$ 控制。$\square$

这个常数就是后续算法中光滑梯度项的 Lipschitz 参数。

$A$ 的尺度越大、$\mu$ 越小，可用的步长越小（见[对偶近似点梯度法](dual-algorithms-proximal.md)）。

## 例题

!!! example "例 1（二次函数的共轭与复合项的光滑性）"
    设 $f(\boldsymbol{x})=\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$（$\mu>0$）、$A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$。求 $f^{*}$ 与 $\nabla f^{*}$，验证定理 3.1 的余强制性不等式，再算出 $g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})$ 的 Lipschitz 常数，并与命题 4.1 的界 $\frac{\|A\|_2^2}{\mu}$ 比较。

??? note "解答"
    由共轭定义配方，

    $$f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\left\{\boldsymbol{y}^{\top}\boldsymbol{x}-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2\right\}=\frac{1}{2\mu}\|\boldsymbol{y}\|_2^2,\qquad \nabla f^{*}(\boldsymbol{y})=\frac{\boldsymbol{y}}{\mu}.$$

    取 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)=\boldsymbol{y}_i/\mu$。余强制性左端为 $\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，右端为 $\mu\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu^2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2^2/\mu$，两端相等。

    又 $\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\|_2=\|\boldsymbol{y}_1-\boldsymbol{y}_2\|_2/\mu$，故 $f^{*}$ 的梯度是 $\frac{1}{\mu}$-Lipschitz 的。

    复合项：写 $\boldsymbol{z}=(z_1,z_2)^{\top}$，则 $g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})=\frac{z_1^2+4z_2^2}{2\mu}$，$\nabla g(\boldsymbol{z})=\frac{1}{\mu}(z_1,4z_2)^{\top}$ 是 $\frac{4}{\mu}$-Lipschitz 的。

    又 $A^{\top}A=\begin{pmatrix}1&0\\0&4\end{pmatrix}$，$\|A\|_2^2=4$，命题 4.1 的界 $\frac{4}{\mu}$ 恰好取到。

    **结论**：本例中定理 3.1 与命题 4.1 的界都取等号。

!!! example "例 2（非光滑项与盒约束）"
    设 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}\|_2^2$、$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_1$、$A=I$（单位矩阵）、$\boldsymbol{b}=(2,-1)^{\top}$。写出 $(D)$，求 $\boldsymbol{z}^{*}$ 与 $\boldsymbol{x}^{*}$，并核对最优值。

??? note "解答"
    由 $f$ 的二次共轭 $f^{*}(\boldsymbol{y})=\frac12\|\boldsymbol{y}\|_2^2$。

    对 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|_1$，令 $\boldsymbol{u}=\boldsymbol{y}-\boldsymbol{b}$，则

    $$h^{*}(\boldsymbol{z})=\boldsymbol{b}^{\top}\boldsymbol{z}+\sup_{\boldsymbol{u}}\{\boldsymbol{z}^{\top}\boldsymbol{u}-\|\boldsymbol{u}\|_1\}=\begin{cases}\boldsymbol{b}^{\top}\boldsymbol{z},&\|\boldsymbol{z}\|_\infty\le1,\\+\infty,&\text{否则}.\end{cases}$$

    故 $(D)$ 为

    $$(D)\quad\max_{\|\boldsymbol{z}\|_\infty\le1}\ -\frac12\|\boldsymbol{z}\|_2^2-\boldsymbol{b}^{\top}\boldsymbol{z}.$$

    这是二次函数在盒 $[-1,1]^2$ 上的极大化，等价于把无约束极大点 $-\boldsymbol{b}=(-2,1)^{\top}$ 投影到盒上，得 $\boldsymbol{z}^{*}=(-1,1)^{\top}$。

    由对偶最优性 $\boldsymbol{x}^{*}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{*})=-\boldsymbol{z}^{*}$ 得 $\boldsymbol{x}^{*}=(1,-1)^{\top}$。

    核对：原问题的值为 $\frac12\|(1,-1)\|_2^2+\|(1,-1)-(2,-1)\|_1=1+1=2$；

    对偶值为 $-\frac12\|(-1,1)\|_2^2-\boldsymbol{b}^{\top}\boldsymbol{z}^{*}=-1-\bigl(2(-1)+(-1)(1)\bigr)=2$，两者相等。

    **结论**：$(D)$ 把 $h$ 的非光滑性转成盒约束，梯度步仍只处理光滑项。

## 习题

1. 设 $f(\boldsymbol{x})=\frac{\mu}{2}\|\boldsymbol{x}\|_2^2+\boldsymbol{c}^{\top}\boldsymbol{x}$（$\mu>0$、$\boldsymbol{c}\in\mathbb{R}^n$）。求 $f^{*}$ 与 $\nabla f^{*}$，并说明线性项是否改变梯度 Lipschitz 常数。
2. 设 $f$ 强凸（参数 $\mu>0$），$h$ 满足 $h(\boldsymbol{0})=0$、其余点取 $+\infty$。此时原问题为 $\min_{\boldsymbol{x}}f(\boldsymbol{x})$、约束 $A\boldsymbol{x}=\boldsymbol{0}$。写出 $h^{*}$ 与 $(D)$，并说明 $(D)$ 为什么是无约束的光滑凹极大化。

??? note "习题答案"
    **1.** 由共轭定义，$f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{(\boldsymbol{y}-\boldsymbol{c})^{\top}\boldsymbol{x}-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2\}=\frac{1}{2\mu}\|\boldsymbol{y}-\boldsymbol{c}\|_2^2$，$\nabla f^{*}(\boldsymbol{y})=(\boldsymbol{y}-\boldsymbol{c})/\mu$。

    平移只改变自变量，梯度 Lipschitz 常数仍为 $\frac{1}{\mu}$。

    **2.** $h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^{\top}\boldsymbol{y}-h(\boldsymbol{y})\}=0$（因为 $\boldsymbol{y}=\boldsymbol{0}$ 时取 $0$，其余点 $h=+\infty$）。故 $(D)$ 为 $\max_{\boldsymbol{z}}-f^{*}(-A^{\top}\boldsymbol{z})$，没有约束；$f$ 强凸使 $f^{*}$ 可微，故这是光滑凹函数的无约束极大化。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 同组：[对偶近似点梯度法](dual-algorithms-proximal.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 先修：[对偶理论](duality.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)

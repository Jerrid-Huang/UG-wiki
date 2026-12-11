# 凸函数的定义与一二阶判据

凸集决定了可行区域的形状，凸函数决定了目标函数的形状：两者同时具备时，局部最优才等于全局最优，一阶条件才是充要条件，梯度法的收敛速度才有保证。本页从扩展实值函数出发给出凸函数的定义与上方图判据，再把凸性化为可检验的导数条件——一阶条件把「弦在图像上方」翻译成「切平面在图像下方」，二阶条件把凸性变成海瑟矩阵的半正定检验；强凸性作为凸性的定量加强一并给出。

!!! tip "前置与后续"
    前置：凸集的定义、凸组合与仿射映射下的原像见[凸集、凸组合与凸包](convex-sets-basics.md)与[保凸运算与分离超平面](convex-sets-operations.md)；向量与矩阵的度量见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)，海瑟矩阵的特征值判别见[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)。
    后续：兄弟页[Jensen 不等式与保凸运算](convex-functions-operations.md)用本页的判据验证拼装出来的函数，[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)在放松凸性要求时保留本页的部分结论；[最优性条件](optimality.md)把一阶条件升级为无约束与约束问题的充要条件。

## 1. 广义实值函数与有效的定义域

把定义域与约束并入函数本身是凸分析的基本技巧：让函数在定义域外取 $+\infty$，则「$x\in\operatorname{dom} f$」这一约束自动由目标函数表达，上确界、部分最小化等运算也只有在扩展实值框架下才陈述得干净。

!!! abstract "定义 1.1（广义实值函数与适当函数）"
    令 $\overline{\mathbb{R}}=\mathbb{R}\cup\{+\infty,-\infty\}$ 为广义实数空间，映射 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 称为**广义实值函数**（extended real-valued function），并规定 $-\infty<a<+\infty$、$+\infty+a=+\infty$ 对一切 $a\in\mathbb{R}$ 成立。

    设 $X$ 非空。若存在 $x\in X$ 使 $f(x)<+\infty$，且对一切 $x\in X$ 有 $f(x)>-\infty$，则称 $f$ 关于 $X$ 是**适当的**（proper）。

对适当函数 $f$，记其**有效定义域**（domain）、**上方图**（epigraph）与 **$\alpha$-下水平集**（$\alpha$-sublevel set）为

$$\operatorname{dom} f=\{x\mid f(x)<+\infty\},\qquad \operatorname{epi} f=\{(x,t)\in\mathbb{R}^{n+1}\mid f(x)\le t\},\qquad C_\alpha=\{x\mid f(x)\le\alpha\}.$$

## 2. 凸函数、严格凸函数与凹函数

!!! abstract "定义 2.1（凸函数）"
    设 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 为适当函数。若 $\operatorname{dom} f$ 是凸集，且对任意 $x,y\in\operatorname{dom} f$、$0\le\theta\le1$ 有

    $$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y),$$

    则称 $f$ 为**凸函数**（convex function）。

!!! abstract "定义 2.2（严格凸函数与凹函数）"
    若定义 2.1 中的不等式对 $x\ne y$ 与 $0<\theta<1$ 严格成立，则称 $f$ 为**严格凸函数**（strictly convex）；若 $-f$ 是凸函数，则称 $f$ 为**凹函数**（concave function）。

定义 2.1 说的是：图像上任意两点连成的弦不低于图像本身。把这条不等式与「$\operatorname{dom} f$ 是凸集」合起来，凸性就变成一个可以逐点验证的代数条件；第 3 节的上方图判据与第 5、6 节的导数条件都只是它的改写。

一元情形：仿射函数 $ax+b$、$e^{ax}$、$\lvert x\rvert^p$（$p\ge1$）、$x^\alpha$（$\alpha\ge1$ 或 $\alpha\le0$）、负熵 $x\log x$ 在各自定义域上都是凸函数，而 $0\le\alpha\le1$ 时的 $x^\alpha$ 与 $\log x$ 在 $\mathbb{R}_{++}$ 上是凹函数。多元情形：仿射函数 $a^Tx+b$、任意范数 $\lVert x\rVert_p$、矩阵上的 $-\log\det X$ 与谱范数 $\sigma_{\max}(X)$ 都凸；$x_1x_2$ 既非凸也非凹。

## 3. 上方图判据

把「弦在图像上方」换成「线段仍在上方图内」，凸函数就成了一个凸集，于是第 1 节的 $\operatorname{epi} f$ 定义可以当作判据使用，后续证明（例如共轭函数恒为闭凸）都借这条判据把函数问题化为集合问题。

!!! abstract "定理 3.1（上方图判据）"
    $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 是凸函数当且仅当 $\operatorname{epi} f$ 是 $\mathbb{R}^{n+1}$ 中的凸集。

??? note "证明"
    **要证**：$\operatorname{epi} f$ 对线段封闭，与定义 2.1 的凸性不等式等价。

    **已知**：定义 2.1（$f$ 凸指 $\operatorname{dom} f$ 凸且凸性不等式成立）；$\operatorname{epi} f=\{(x,t)\mid f(x)\le t\}$ 的定义。

    **第一步**（必要性，先把它化成只含 $f$ 的不等式）：设 $f$ 凸，则 $\operatorname{dom} f$ 已是凸集，只需验证 $\operatorname{epi} f$ 对线段封闭。取 $(x_1,t_1),(x_2,t_2)\in\operatorname{epi} f$，即 $f(x_i)\le t_i$；记 $x_\theta=\theta x_1+(1-\theta)x_2$、$t_\theta=\theta t_1+(1-\theta)t_2$，要证的是 $f(x_\theta)\le t_\theta$。

    **第二步**（两次单调放大，把 $t_\theta$ 换到 $f(x_\theta)$）：由 $t_i\ge f(x_i)$ 与 $\theta\ge0$、$1-\theta\ge0$ 得 $t_\theta=\theta t_1+(1-\theta)t_2\ge\theta f(x_1)+(1-\theta)f(x_2)$；再把定义 2.1 的不等式用在 $x_1,x_2$ 上得 $\theta f(x_1)+(1-\theta)f(x_2)\ge f(x_\theta)$。两式相接即 $f(x_\theta)\le t_\theta$，故 $(x_\theta,t_\theta)\in\operatorname{epi} f$。

    **第三步**（充分性，上方图上的点取最小的 $t_i=f(x_i)$）：设 $\operatorname{epi} f$ 凸，取 $x_1,x_2\in\operatorname{dom} f$，则 $(x_i,f(x_i))\in\operatorname{epi} f$，由凸性得 $(x_\theta,\theta f(x_1)+(1-\theta)f(x_2))=\theta(x_1,f(x_1))+(1-\theta)(x_2,f(x_2))\in\operatorname{epi} f$，按 $\operatorname{epi} f$ 的定义这就是 $f(x_\theta)\le\theta f(x_1)+(1-\theta)f(x_2)$。

    **第四步**（补上定义 2.1 对定义域的要求）：$\operatorname{dom} f$ 是 $\operatorname{epi} f$ 在 $(x,t)\mapsto x$ 下的像，凸集的线性像仍凸，故 $\operatorname{dom} f$ 也凸；与上式合起来正是定义 2.1。

    **结论**：$f$ 凸当且仅当 $\operatorname{epi} f$ 凸。$\square$

## 4. 强凸函数

!!! abstract "定义 4.1（强凸函数）"
    若存在常数 $m>0$ 使 $g(x)=f(x)-\frac{m}{2}\lVert x\rVert^2$ 是凸函数，则称 $f$ 为 **$m$-强凸函数**（strongly convex function），$m$ 称为强凸参数。等价的刻画是：对任意 $x,y\in\operatorname{dom} f$ 与 $\theta\in(0,1)$ 有

    $$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)-\frac{m}{2}\theta(1-\theta)\lVert x-y\rVert^2.$$

    若 $f$ 二阶可微，则 $m$-强凸还等价于 $\nabla^2f(x)\succeq mI$ 对一切 $x\in\operatorname{dom} f$ 成立。

!!! abstract "命题 4.1（强凸函数的最小值点唯一）"
    若 $m$-强凸函数 $f$ 在 $\operatorname{dom} f$ 上取得最小值，则最小值点唯一。

??? note "证明"
    **要证**：$f$ 不可能在两个不同点上取到同一个最小值。

    **已知**：定义 4.1 的等价刻画——对 $x\ne y$、$\theta\in(0,1)$ 有 $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)-\frac{m}{2}\theta(1-\theta)\lVert x-y\rVert^2$，其中 $m>0$。

    **第一步**（反证设定，并确认中点落在定义域内）：设 $x\ne y$ 都取到最小值 $f^\star$，即 $f(x)=f(y)=f^\star$。要在两点中点处逼出严格小于 $f^\star$ 的值，而中点 $\frac{x+y}{2}$ 属于凸集 $\operatorname{dom} f$，故等价刻画可以用。

    **第二步**（代入 $\theta=1/2$，把系数算清楚）：此时 $\theta f(x)+(1-\theta)f(y)=\frac{1}{2}(f^\star+f^\star)=f^\star$，而 $\theta(1-\theta)=\frac{1}{4}$，故 $f\big(\frac{x+y}{2}\big)\le f^\star-\frac{m}{2}\cdot\frac{1}{4}\lVert x-y\rVert^2=f^\star-\frac{m}{8}\lVert x-y\rVert^2$。

    **第三步**（读出与最小性的矛盾）：因 $x\ne y$、$m>0$，有 $\frac{m}{8}\lVert x-y\rVert^2>0$，故 $f\big(\frac{x+y}{2}\big)<f^\star$；但 $\frac{x+y}{2}\in\operatorname{dom} f$，与 $f^\star$ 是最小值矛盾。

    **结论**：最小值点至多一个，故唯一。$\square$

注意强凸并不意味着最小值一定存在：$f(x)=x^2$ 限制在开区间 $(-1,1)$ 上是 $2$-强凸的，却取不到最小值。

## 5. 一阶条件

判定凸性最方便的工具是导数：一阶条件把「弦在图像上方」翻译成「切平面在图像下方」，二阶条件把凸性化为矩阵的半正定性检验。以下记 $\nabla f(x)$ 与 $\nabla^2f(x)$ 分别为 $f$ 的梯度与海瑟矩阵（二阶连续可微时 $\nabla^2f(x)$ 对称）。

!!! abstract "定理 5.1（一阶条件）"
    设 $f$ 在凸集 $D$ 上可微。则 $f$ 是凸函数当且仅当对任意 $x,y\in D$ 有

    $$f(y)\ge f(x)+\nabla f(x)^T(y-x).$$

??? note "证明"
    **要证**：$f(y)\ge f(x)+\nabla f(x)^T(y-x)$ 对一切 $x,y\in D$ 成立，与 $f$ 在凸集 $D$ 上的凸性等价。

    **已知**：定义 2.1 的凸性不等式；$f$ 在 $D$ 上可微，故差商 $\frac{f(x+t(y-x))-f(x)}{t}$ 当 $t\to0^+$ 时趋于方向导数 $\nabla f(x)^T(y-x)$；$D$ 凸保证 $x+t(y-x)\in D$（$0\le t\le1$）。

    **第一步**（必要性，把凸性不等式移项成差商作上界）：设 $f$ 凸。对 $0<t<1$，定义 2.1 给 $f(x+t(y-x))\le tf(y)+(1-t)f(x)$，即 $f(x+t(y-x))-f(x)\le t\big(f(y)-f(x)\big)$，除以 $t>0$ 得 $\frac{f(x+t(y-x))-f(x)}{t}\le f(y)-f(x)$。

    **第二步**（令 $t\to0^+$，用上界的封闭性）：左端趋于 $\nabla f(x)^T(y-x)$，而右端 $f(y)-f(x)$ 与 $t$ 无关；由 $s_t\le C$ 且 $s_t\to s$ 蕴含 $s\le C$，得 $\nabla f(x)^T(y-x)\le f(y)-f(x)$，即所需不等式。

    **第三步**（充分性，在中间点 $z$ 处把不等式用两次）：设不等式对一切点成立，取 $z=tx+(1-t)y$（$0<t<1$），分别对 $(z,x)$ 与 $(z,y)$ 使用，得 $f(x)\ge f(z)+\nabla f(z)^T(x-z)$ 与 $f(y)\ge f(z)+\nabla f(z)^T(y-z)$。

    **第四步**（加权相加，梯度项因系数和为 1 而抵消）：第一式乘 $t$、第二式乘 $1-t$ 后相加，梯度项为 $\nabla f(z)^T\big(t(x-z)+(1-t)(y-z)\big)$，括号内 $=tx+(1-t)y-z=0$，故只剩 $tf(x)+(1-t)f(y)\ge f(z)$，正是定义 2.1 的不等式。

    **结论**：两个方向都成立，一阶条件与凸性等价。$\square$

一阶条件还有等价的微分形式：$f$ 可微且凸，当且仅当 $\nabla f$ 是单调映射，即 $(\nabla f(x)-\nabla f(y))^T(x-y)\ge0$ 恒成立。它是单调算子理论与变分不等式解法的出发点。

## 6. 二阶条件

!!! abstract "定理 6.1（二阶条件）"
    设 $f$ 在凸集 $D$ 上二阶连续可微。则 $f$ 是凸函数当且仅当 $\nabla^2f(x)\succeq0$ 对一切 $x\in D$ 成立；若进一步有 $\nabla^2f(x)\succ0$，则 $f$ 是严格凸函数。

??? note "证明"
    **要证**：$\nabla^2f(x)\succeq0$ 对一切 $x\in D$ 成立，与 $f$ 在 $D$ 上凸等价；且 $\nabla^2f(x)\succ0$ 推出严格凸。

    **已知**：$f$ 在凸集 $D$ 上二阶连续可微；定义 2.2（严格凸）；定理 5.1（$f$ 凸 $\iff f(y)\ge f(x)+\nabla f(x)^T(y-x)$）；带 Peano 余项与带 Lagrange 余项的 Taylor 公式。

    **第一步**（必要性，反设存在负曲率方向）：反设存在 $x\in D$ 与非零 $v$ 使 $v^T\nabla^2f(x)v<0$。要找一个使 $f$ 低于切平面的点，故沿方向 $v$ 作展开（$t>0$ 充分小使 $x+tv\in D$）：

    $$f(x+tv)=f(x)+t\nabla f(x)^Tv+\frac{t^2}{2}v^T\nabla^2f(x)v+o(t^2).$$

    **第二步**（除以 $t^2$，看主导项决定符号）：两边减去 $f(x)+t\nabla f(x)^Tv$ 并除以 $t^2>0$，得 $\frac{1}{2}v^T\nabla^2f(x)v+o(1)$。$t$ 充分小时 $\lvert o(1)\rvert<\frac{1}{4}\big\lvert v^T\nabla^2f(x)v\big\rvert$，符号由负项决定，故 $f(x+tv)<f(x)+t\nabla f(x)^Tv$，与定理 5.1 矛盾，于是 $\nabla^2f(x)\succeq0$。

    **第三步**（充分性，用 Lagrange 余项把二次项显式写出）：设 $\nabla^2f\succeq0$ 处处成立。对任意 $x,y\in D$，存在 $t\in(0,1)$ 使

    $$f(y)=f(x)+\nabla f(x)^T(y-x)+\frac{1}{2}(y-x)^T\nabla^2f\big(x+t(y-x)\big)(y-x).$$

    因 $x+t(y-x)\in D$（$D$ 凸），二次项非负，故 $f(y)\ge f(x)+\nabla f(x)^T(y-x)$，即定理 5.1 的不等式成立，$f$ 凸。

    **第四步**（正定把上式加强为严格不等式）：若 $\nabla^2f\succ0$，则 $y\ne x$ 时二次项 $>0$，故 $f(y)>f(x)+\nabla f(x)^T(y-x)$。取 $z=tx+(1-t)y$，把严格不等式分别用在 $(z,x)$、$(z,y)$ 上，同样乘 $t$、$1-t$ 相加并抵消梯度项，得 $tf(x)+(1-t)f(y)>f(z)$，按定义 2.2 即 $f$ 严格凸。

    **结论**：半正定与凸性等价，正定是严格凸的充分条件。$\square$

二阶条件把凸性检验变成了矩阵半正定检验。二次函数 $f(x)=\frac12x^TPx+q^Tx+r$ 满足 $\nabla f(x)=Px+q$、$\nabla^2f(x)=P$，故它凸当且仅当 $P\succeq0$；最小二乘 $f(x)=\lVert Ax-b\rVert_2^2$ 的 $\nabla^2f=2A^TA\succeq0$，对任意 $A$ 都凸。注意正定只是严格凸的充分条件而非必要条件：$f(x)=x^4$ 严格凸，但 $\nabla^2f(0)=0$。两个非平凡的实例是 log-sum-exp（见例 2）与 $f(x,y)=x^2/y$：后者在 $\{y>0\}$ 上满足

$$\nabla^2f(x,y)=\frac{2}{y^3}\begin{pmatrix}y\\-x\end{pmatrix}\begin{pmatrix}y\\-x\end{pmatrix}^T\succeq0.$$

## 例题

!!! example "例 1（二次函数的凸性判别）"
    设 $f(x)=x_1^2+2x_1x_2+3x_2^2$、$g(x)=x_1x_2$。判断 $f$ 与 $g$ 在 $\mathbb{R}^2$ 上是否凸；$g$ 若不凸，请给出一对违背凸性的点。

??? note "解答"
    $f$ 的海瑟矩阵为 $P=\begin{pmatrix}2&2\\2&6\end{pmatrix}$，一阶顺序主子式 $2>0$、$\det P=12-4=8>0$，故 $P\succ0$，由定理 6.1 知 $f$ 严格凸。

    $g$ 的海瑟矩阵 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 的特征值为 $\pm1$，不定，故 $g$ 不凸。直接验证：取 $x=(1,0)$、$y=(0,1)$，则 $g(x)=g(y)=0$，而 $g\big(\frac{x+y}{2}\big)=\frac14>0$，违背定义 2.1。$\square$

!!! example "例 2（log-sum-exp 函数的二阶条件）"
    设 $f(x)=\log(e^{x_1}+e^{x_2})$。用二阶条件证明 $f$ 在 $\mathbb{R}^2$ 上凸，并写出 $x=(0,0)$ 处的海瑟矩阵。

??? note "解答"
    记 $z_k=e^{x_k}$、$S=z_1+z_2$。直接求导得 $\nabla f(x)=\frac{1}{S}(z_1,z_2)^T$ 与

    $$\nabla^2f(x)=\frac{1}{S}\operatorname{diag}(z)-\frac{1}{S^2}zz^T.$$

    对任意 $v$，

    $$v^T\nabla^2f(x)v=\frac{(z_1v_1^2+z_2v_2^2)(z_1+z_2)-(z_1v_1+z_2v_2)^2}{S^2}\ge0,$$

    后一步是 Cauchy–Schwarz 不等式（把 $z_k$ 拆成 $\sqrt{z_k}\cdot\sqrt{z_k}$），故 $f$ 凸。在 $x=(0,0)$ 处 $z=(1,1)$、$S=2$，

    $$\nabla^2f(0,0)=\frac12I-\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac14\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0.$$

    与定理 6.1 的判断一致。$\square$

## 习题

1. 设 $f(x)=\frac12x^TPx+q^Tx+r$，$P=\operatorname{diag}(1,-1)$。判断 $f$ 是否凸；若不凸，给出 $f$ 的一条限制为凹函数的直线。
2. 用定义 2.1 与三角不等式证明 $f(x)=\sqrt{x_1^2+x_2^2}$ 是 $\mathbb{R}^2$ 上的凸函数。
3. 设 $f$ 在 $\mathbb{R}^n$ 上可微且凸，$x^\star$ 是 $f$ 的全局最小值点。证明 $\nabla f(x^\star)=\mathbf{0}$。

??? note "习题答案"
    **1.** $P$ 的特征值为 $1,-1$，不定，由定理 6.1 知 $f$ 不凸。取直线 $x=(0,t)$ 得 $f=-t^2/2+\cdots$，它是 $t$ 的凹函数，故 $f$ 不能凸。

    **2.** 由齐次性与三角不等式，$\lVert\theta x+(1-\theta)y\rVert_2\le\theta\lVert x\rVert_2+(1-\theta)\lVert y\rVert_2$，即 $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)$。

    **3.** 反设 $\nabla f(x^\star)=d\ne\mathbf{0}$，取 $y=x^\star-td$（$t>0$）。由可微性 $f(y)=f(x^\star)-t\lVert d\rVert^2+o(t)<f(x^\star)$ 对充分小的 $t$ 成立，与 $x^\star$ 为全局最小值点矛盾。

## 相关页面

- 兄弟页：[Jensen 不等式与保凸运算](convex-functions-operations.md)（Jensen、上确界、部分最小化、复合与透视）
- 兄弟页：[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)（共轭函数、拟凸、对数凸、$K$-凸）
- 上级概览：[凸函数](convex-functions.md)（三张子页的分工与判定流程）
- 先修：[凸集、凸组合与凸包](convex-sets-basics.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[最优性条件](optimality.md)（把一阶与二阶条件升级为最优性的充要条件）
- 本区索引：[最优化](./index.md)

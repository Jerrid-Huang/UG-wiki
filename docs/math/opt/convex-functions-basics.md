# 凸函数的定义与一二阶判据

凸集决定可行区域的形状，凸函数决定目标函数的形状：两者同时具备时，局部最优才等于全局最优，一阶条件才升为充要条件。本页先把凸性写成广义实值函数上的不等式与上方图判据，再给出可计算的导数条件：一阶条件把「弦在图像上方」翻译成「切平面在图像下方」，二阶条件把凸性化为海瑟矩阵的半正定检验；强凸性作为凸性的定量加强一并给出。这些判据在[最优性条件](optimality.md)与[Jensen 不等式与保凸运算](convex-functions-operations.md)中反复使用。

!!! tip "前置与后续"
    前置：凸集的定义、凸组合与仿射映射下的原像见[凸集、凸组合与凸包](convex-sets-basics.md)与[保凸运算与分离超平面](convex-sets-operations.md)；向量范数、梯度与海瑟矩阵的记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)，对称矩阵特征值的判别见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)。
    后续：保凸运算见[Jensen 不等式与保凸运算](convex-functions-operations.md)，拟凸等弱化见[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)，最优性条件见[最优性条件](optimality.md)。

## 1. 广义实值函数与有效定义域

把定义域并入函数本身是凸分析的标准做法：让函数在定义域外取 $+\infty$，则 $\boldsymbol{x}\in\operatorname{dom} f$ 这一限制自动由函数值表达，后续的上确界与部分最小化等运算也才能在统一框架下陈述。

!!! abstract "定义 1.1（广义实值函数与恰当函数）"
    设 $\overline{\mathbb{R}}=\mathbb{R}\cup\{+\infty,-\infty\}$。映射 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 称为**广义实值函数**（extended real-valued function）。若存在 $\boldsymbol{x}$ 使 $f(\boldsymbol{x})<+\infty$，且对一切 $\boldsymbol{x}$ 有 $f(\boldsymbol{x})>-\infty$，则称 $f$ 为**恰当函数**（proper function）。

对恰当函数 $f$，记其**有效定义域**（domain）与**上方图**（epigraph）为

$$\operatorname{dom} f=\{\boldsymbol{x}\mid f(\boldsymbol{x})<+\infty\},\qquad \operatorname{epi} f=\{(\boldsymbol{x},t)\in\mathbb{R}^{n+1}\mid f(\boldsymbol{x})\le t\}.$$

恰当性保证 $\operatorname{dom} f$ 非空且 $f$ 不取 $-\infty$；本页的凸函数都在恰当函数的范围内讨论。

## 2. 凸函数、严格凸函数与凹函数

凸性的几何原型是「图像上任意两点连成的弦不低于图像」；把这句话写成点态不等式，就得到可以逐点验证的定义。

!!! abstract "定义 2.1（凸函数）"
    设 $f$ 为恰当函数。若 $\operatorname{dom} f$ 是凸集，且对任意 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} f$、$0\le\theta\le1$ 有

    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}),$$

    则称 $f$ 为**凸函数**（convex function）。

!!! abstract "定义 2.2（严格凸函数与凹函数）"
    若定义 2.1 中的不等式在 $\boldsymbol{x}\ne\boldsymbol{y}$、$0<\theta<1$ 时严格成立，则称 $f$ 为**严格凸函数**（strictly convex）。

    若 $-f$ 为凸函数，则称 $f$ 为**凹函数**（concave function）。

定义 2.1 把凸性归结为定义域凸与弦不等式两件事；后续的上方图与导数判据都只是这组条件的等价改写。

常见例子如下。

- 一元：仿射函数 $ax+b$、$e^{ax}$、$|x|^p$（$p\ge1$）、$x^\alpha$（$\alpha\ge1$ 或 $\alpha\le0$）与负熵 $x\log x$（$x>0$）在各自定义域上凸；$0\le\alpha\le1$ 时 $x^\alpha$ 与 $\log x$ 在 $x>0$ 上凹。
- 多元：仿射函数 $\boldsymbol{a}^{\top}\boldsymbol{x}+b$、任意范数 $\|\boldsymbol{x}\|_p$、矩阵变量 $X\succ0$ 上的 $-\log\det X$ 与矩阵谱范数 $\|X\|_2$ 凸；$x_1x_2$ 既非凸也非凹。

## 3. 上方图判据

把「弦在图像上方」换成「上方图对线段封闭」，函数问题就化为集合问题：上方图是凸集时，凸性可以借凸集的运算与分离超平面来论证。

!!! abstract "定理 3.1（上方图判据）"
    设 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 为恰当函数。则 $f$ 是凸函数当且仅当 $\operatorname{epi} f$ 是 $\mathbb{R}^{n+1}$ 中的凸集。

??? note "证明"
    **要证**：$\operatorname{epi} f$ 对线段封闭，与定义 2.1 的凸性不等式等价。

    **已知**：定义 2.1（$f$ 凸指 $\operatorname{dom} f$ 凸且凸性不等式成立）；$\operatorname{epi} f=\{(\boldsymbol{x},t)\mid f(\boldsymbol{x})\le t\}$ 的定义与 $f$ 恰当；凸集的线性像保持凸性（[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1）。

    **第一步（必要性：把上方图内的点化成只含 $f$ 的不等式）**：设 $f$ 凸，则 $\operatorname{dom} f$ 已凸；取 $(\boldsymbol{x}_1,t_1),(\boldsymbol{x}_2,t_2)\in\operatorname{epi} f$，即 $f(\boldsymbol{x}_i)\le t_i$。记 $\boldsymbol{x}_\theta=\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2$、$t_\theta=\theta t_1+(1-\theta)t_2$，要证的是 $f(\boldsymbol{x}_\theta)\le t_\theta$。

    **第二步（两次单调放大，把 $t_\theta$ 换到 $f(\boldsymbol{x}_\theta)$）**：由 $t_i\ge f(\boldsymbol{x}_i)$ 与 $\theta\ge0$、$1-\theta\ge0$ 得 $t_\theta=\theta t_1+(1-\theta)t_2\ge\theta f(\boldsymbol{x}_1)+(1-\theta)f(\boldsymbol{x}_2)$；再用定义 2.1 得 $\theta f(\boldsymbol{x}_1)+(1-\theta)f(\boldsymbol{x}_2)\ge f(\boldsymbol{x}_\theta)$。两式相接即 $f(\boldsymbol{x}_\theta)\le t_\theta$，故 $(\boldsymbol{x}_\theta,t_\theta)\in\operatorname{epi} f$。

    **第三步（充分性：在上方图上取最小的 $t_i=f(\boldsymbol{x}_i)$）**：设 $\operatorname{epi} f$ 凸。取 $\boldsymbol{x}_1,\boldsymbol{x}_2\in\operatorname{dom} f$，则 $(\boldsymbol{x}_i,f(\boldsymbol{x}_i))\in\operatorname{epi} f$，凸性给出 $\big(\boldsymbol{x}_\theta,\theta f(\boldsymbol{x}_1)+(1-\theta)f(\boldsymbol{x}_2)\big)\in\operatorname{epi} f$，按定义即 $f(\boldsymbol{x}_\theta)\le\theta f(\boldsymbol{x}_1)+(1-\theta)f(\boldsymbol{x}_2)$。

    **第四步（补上定义域要求）**：$\operatorname{dom} f$ 是 $\operatorname{epi} f$ 在线性映射 $(\boldsymbol{x},t)\mapsto\boldsymbol{x}$ 下的像，由已知的线性像保凸性，$\operatorname{dom} f$ 凸；与上式合起来正是定义 2.1。$f$ 恰当保证 $\operatorname{epi} f$ 非空，第三步才能取到点。

    **结论**：$f$ 凸当且仅当 $\operatorname{epi} f$ 凸。$\square$

上方图判据把函数凸性变成集合凸性；[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)中「共轭函数恒为闭凸」的证明正是这条判据的延伸。

## 4. 强凸函数

凸性只要求两点之间的平均曲率非负；若把下界提高为正常数 $m$，就得到能控制最小值点唯一性与算法线性收敛的定量加强。

!!! abstract "定义 4.1（强凸函数）"
    设 $f$ 为恰当函数，$m>0$。若 $\operatorname{dom} f$ 是凸集，且对任意 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} f$ 与 $\theta\in(0,1)$ 有

    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})-\frac{m}{2}\theta(1-\theta)\|\boldsymbol{x}-\boldsymbol{y}\|_2^2,$$

    则称 $f$ 为 **$m$-强凸函数**（strongly convex function），$m$ 称为强凸参数。等价地，$g(\boldsymbol{x})=f(\boldsymbol{x})-\frac{m}{2}\|\boldsymbol{x}\|_2^2$ 是凸函数。

!!! abstract "命题 4.1（强凸函数的最小值点唯一）"
    若 $m$-强凸函数 $f$ 在 $\operatorname{dom} f$ 上取得最小值，则最小值点唯一。

??? note "证明"
    **要证**：$f$ 不可能在两个不同点上取到同一个最小值。

    **已知**：定义 4.1 的二次不等式（$\boldsymbol{x}\ne\boldsymbol{y}$、$\theta\in(0,1)$，$m>0$）；$\operatorname{dom} f$ 是凸集。

    **第一步（反证设定，并确认中点落在定义域内）**：设 $\boldsymbol{x}\ne\boldsymbol{y}$ 都取到最小值 $f^*$，即 $f(\boldsymbol{x})=f(\boldsymbol{y})=f^*$。中点 $\frac{\boldsymbol{x}+\boldsymbol{y}}{2}$ 属于凸集 $\operatorname{dom} f$，故定义 4.1 的不等式可用。

    **第二步（代入 $\theta=1/2$，把系数算清楚）**：此时 $\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y})=\frac{1}{2}(f^*+f^*)=f^*$，而 $\theta(1-\theta)=\frac{1}{4}$，故 $f\big(\frac{\boldsymbol{x}+\boldsymbol{y}}{2}\big)\le f^*-\frac{m}{2}\cdot\frac{1}{4}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2=f^*-\frac{m}{8}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2$。

    **第三步（读出与最小性的矛盾）**：因 $\boldsymbol{x}\ne\boldsymbol{y}$、$m>0$，有 $\frac{m}{8}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2>0$，故 $f\big(\frac{\boldsymbol{x}+\boldsymbol{y}}{2}\big)<f^*$；但 $\frac{\boldsymbol{x}+\boldsymbol{y}}{2}\in\operatorname{dom} f$，与 $f^*$ 是最小值矛盾。

    **结论**：最小值点至多一个，故唯一。$\square$

强凸并不意味着最小值一定存在：$f(t)=t^2$ 限制在开区间 $(-1,1)$ 上是 $2$-强凸的，却取不到最小值。

## 5. 一阶条件

直接验证弦不等式要对所有点对检查；一阶条件把它改写为一点处的切平面下界，只需要梯度。

以下记 $\nabla f(\boldsymbol{x})$ 为 $f$ 的梯度，$\nabla^2f(\boldsymbol{x})$ 为**海瑟矩阵**（Hessian）；$f$ 二阶连续可微时 $\nabla^2f(\boldsymbol{x})$ 对称。

!!! abstract "定理 5.1（一阶条件）"
    设 $D\subseteq\mathbb{R}^n$ 为非空开凸集，$f:D\to\mathbb{R}$ 在 $D$ 上可微。则 $f$ 在 $D$ 上凸当且仅当对一切 $\boldsymbol{x},\boldsymbol{y}\in D$ 有

    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x}).$$

??? note "证明"
    **要证**：上述不等式对一切 $\boldsymbol{x},\boldsymbol{y}\in D$ 成立，与 $f$ 在 $D$ 上凸等价。

    **已知**：定义 2.1 的凸性不等式；$f$ 在 $D$ 上可微，故差商 $\frac{f(\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x}))-f(\boldsymbol{x})}{t}$ 当 $t\to0^+$ 时趋于方向导数 $\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$；$D$ 凸保证 $\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})\in D$（$0\le t\le1$）。

    **第一步（必要性：把凸性不等式移项成差商的上界）**：设 $f$ 凸。对 $0<t<1$，定义 2.1 给 $f(\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x}))\le tf(\boldsymbol{y})+(1-t)f(\boldsymbol{x})$，即 $f(\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x}))-f(\boldsymbol{x})\le t\big(f(\boldsymbol{y})-f(\boldsymbol{x})\big)$，除以 $t>0$ 得 $\frac{f(\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x}))-f(\boldsymbol{x})}{t}\le f(\boldsymbol{y})-f(\boldsymbol{x})$。

    **第二步（令 $t\to0^+$，用上界的封闭性）**：左端趋于 $\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$，而右端 $f(\boldsymbol{y})-f(\boldsymbol{x})$ 与 $t$ 无关；由 $s_t\le C$ 且 $s_t\to s$ 蕴含 $s\le C$，得 $\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})\le f(\boldsymbol{y})-f(\boldsymbol{x})$，即所需不等式。

    **第三步（充分性：在中间点 $\boldsymbol{z}$ 处把不等式用两次）**：设不等式对一切点成立，取 $\boldsymbol{z}=t\boldsymbol{x}+(1-t)\boldsymbol{y}$（$0<t<1$），分别对 $(\boldsymbol{z},\boldsymbol{x})$ 与 $(\boldsymbol{z},\boldsymbol{y})$ 使用，得 $f(\boldsymbol{x})\ge f(\boldsymbol{z})+\nabla f(\boldsymbol{z})^{\top}(\boldsymbol{x}-\boldsymbol{z})$ 与 $f(\boldsymbol{y})\ge f(\boldsymbol{z})+\nabla f(\boldsymbol{z})^{\top}(\boldsymbol{y}-\boldsymbol{z})$。

    **第四步（加权相加，梯度项因系数和为 $1$ 而抵消）**：第一式乘 $t$、第二式乘 $1-t$ 后相加，梯度项为 $\nabla f(\boldsymbol{z})^{\top}\big(t(\boldsymbol{x}-\boldsymbol{z})+(1-t)(\boldsymbol{y}-\boldsymbol{z})\big)$，括号内等于 $t\boldsymbol{x}+(1-t)\boldsymbol{y}-\boldsymbol{z}=0$，故只剩 $tf(\boldsymbol{x})+(1-t)f(\boldsymbol{y})\ge f(\boldsymbol{z})$，正是定义 2.1 的不等式。

    **结论**：两个方向都成立，一阶条件与凸性等价。$\square$

一阶条件把凸性写成切平面的全局下界；下一节的二阶条件再把这一检验化为海瑟矩阵的半正定性。

## 6. 二阶条件

一阶条件仍要处理梯度不等式；对二阶连续可微函数，凸性等价于海瑟矩阵的半正定条件，检验更直接。

!!! abstract "定理 6.1（二阶条件）"
    设 $D\subseteq\mathbb{R}^n$ 为非空开凸集，$f:D\to\mathbb{R}$ 在 $D$ 上二阶连续可微。则

    1. $f$ 在 $D$ 上凸当且仅当 $\nabla^2f(\boldsymbol{x})\succeq0$ 对一切 $\boldsymbol{x}\in D$ 成立；
    2. 若进一步有 $\nabla^2f(\boldsymbol{x})\succ0$ 对一切 $\boldsymbol{x}\in D$ 成立，则 $f$ 严格凸。

??? note "证明"
    **要证**：$\nabla^2f(\boldsymbol{x})\succeq0$ 对一切 $\boldsymbol{x}\in D$ 成立，与 $f$ 在 $D$ 上凸等价；且 $\nabla^2f(\boldsymbol{x})\succ0$ 对一切 $\boldsymbol{x}\in D$ 成立推出 $f$ 严格凸。

    **已知**：$f$ 在开凸集 $D$ 上二阶连续可微；定义 2.2（严格凸）；定理 5.1（$f$ 凸 $\iff f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$）；带 Peano 余项与带 Lagrange 余项的 Taylor 公式。

    **第一步（必要性：反设存在负曲率方向）**：反设存在 $\boldsymbol{x}\in D$ 与非零 $\boldsymbol{v}$ 使 $\boldsymbol{v}^{\top}\nabla^2f(\boldsymbol{x})\boldsymbol{v}<0$。要找一个使 $f$ 低于切平面的点，故沿方向 $\boldsymbol{v}$ 展开（$t>0$ 充分小使 $\boldsymbol{x}+t\boldsymbol{v}\in D$）：

    $$f(\boldsymbol{x}+t\boldsymbol{v})=f(\boldsymbol{x})+t\nabla f(\boldsymbol{x})^{\top}\boldsymbol{v}+\frac{t^2}{2}\boldsymbol{v}^{\top}\nabla^2f(\boldsymbol{x})\boldsymbol{v}+o(t^2).$$

    **第二步（除以 $t^2$，看主导项决定符号）**：两边减去 $f(\boldsymbol{x})+t\nabla f(\boldsymbol{x})^{\top}\boldsymbol{v}$ 并除以 $t^2>0$，得 $\frac{1}{2}\boldsymbol{v}^{\top}\nabla^2f(\boldsymbol{x})\boldsymbol{v}+o(1)$。$t$ 充分小时 $\lvert o(1)\rvert<\frac{1}{4}\big\lvert\boldsymbol{v}^{\top}\nabla^2f(\boldsymbol{x})\boldsymbol{v}\big\rvert$，符号由负项决定，故 $f(\boldsymbol{x}+t\boldsymbol{v})<f(\boldsymbol{x})+t\nabla f(\boldsymbol{x})^{\top}\boldsymbol{v}$，与定理 5.1 矛盾，于是 $\nabla^2f(\boldsymbol{x})\succeq0$。

    **第三步（充分性：用 Lagrange 余项把二次项显式写出）**：设 $\nabla^2f\succeq0$ 在 $D$ 上处处成立。对任意 $\boldsymbol{x},\boldsymbol{y}\in D$，存在 $t\in(0,1)$ 使

    $$f(\boldsymbol{y})=f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{1}{2}(\boldsymbol{y}-\boldsymbol{x})^{\top}\nabla^2f\big(\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})\big)(\boldsymbol{y}-\boldsymbol{x}).$$

    因 $\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})\in D$（$D$ 凸），二次项非负，故 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$，即定理 5.1 的不等式成立，$f$ 凸。

    **第四步（正定把上式加强为严格不等式）**：若 $\nabla^2f\succ0$ 在 $D$ 上处处成立，则 $\boldsymbol{y}\ne\boldsymbol{x}$ 时第三步的二次项 $>0$，故 $f(\boldsymbol{y})>f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$。取 $\boldsymbol{z}=t\boldsymbol{x}+(1-t)\boldsymbol{y}$，把严格不等式分别用在 $(\boldsymbol{z},\boldsymbol{x})$、$(\boldsymbol{z},\boldsymbol{y})$ 上，同样乘 $t$、$1-t$ 相加并抵消梯度项，得 $tf(\boldsymbol{x})+(1-t)f(\boldsymbol{y})>f(\boldsymbol{z})$，按定义 2.2 即 $f$ 严格凸。

    **结论**：半正定与凸性等价，正定是严格凸的充分条件。$\square$

二阶条件把凸性检验变成矩阵半正定检验，几条直接推论如下。

- 二次函数：对对称矩阵 $P\in\mathbb{R}^{n\times n}$、$\boldsymbol{q}\in\mathbb{R}^n$、$r\in\mathbb{R}$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}P\boldsymbol{x}+\boldsymbol{q}^{\top}\boldsymbol{x}+r$ 满足 $\nabla^2f(\boldsymbol{x})=P$，故它凸当且仅当 $P\succeq0$。
- 最小二乘：$f(\boldsymbol{x})=\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$ 的 $\nabla^2f=2A^{\top}A\succeq0$，对任意 $A$ 都凸。
- 严格凸与正定：$f(t)=t^4$ 严格凸，但 $\nabla^2f(0)=0$，故正定只是严格凸的充分条件而非必要条件。
- 强凸：若 $f$ 二阶连续可微，则由定理 6.1，$m$-强凸等价于 $\nabla^2f(\boldsymbol{x})\succeq mI$ 对一切 $\boldsymbol{x}$ 成立（对 $f-\frac{m}{2}\|\cdot\|_2^2$ 用定理 6.1；$I$ 为单位矩阵）。

## 例题

!!! example "例 1（二次函数的凸性判别）"
    设 $\boldsymbol{x}=(x_1,x_2)\in\mathbb{R}^2$，$f(\boldsymbol{x})=x_1^2+2x_1x_2+3x_2^2$、$g(\boldsymbol{x})=x_1x_2$。判断 $f$ 与 $g$ 在 $\mathbb{R}^2$ 上是否凸；$g$ 若不凸，请给出一对违背凸性的点。

??? note "解答"
    **解**：$f$ 的海瑟矩阵为 $P=\begin{pmatrix}2&2\\2&6\end{pmatrix}$，一阶顺序主子式 $2>0$、$\det P=12-4=8>0$，故 $P\succ0$，由定理 6.1 知 $f$ 严格凸。

    $g$ 的海瑟矩阵 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 的特征值为 $\pm1$，不定，故 $g$ 不凸。直接验证：取 $\boldsymbol{x}=(1,0)$、$\boldsymbol{y}=(0,1)$，则 $g(\boldsymbol{x})=g(\boldsymbol{y})=0$，而 $g\big(\frac{\boldsymbol{x}+\boldsymbol{y}}{2}\big)=\frac14>0$，违背定义 2.1。$\square$

!!! example "例 2（log-sum-exp 函数的二阶条件）"
    设 $f(\boldsymbol{x})=\log(e^{x_1}+e^{x_2})$。用二阶条件证明 $f$ 在 $\mathbb{R}^2$ 上凸，并写出 $\boldsymbol{x}=(0,0)$ 处的海瑟矩阵。

??? note "解答"
    **解**：记 $z_k=e^{x_k}$、$S=z_1+z_2$、$\boldsymbol{z}=(z_1,z_2)^{\top}$。直接求导得 $\nabla f(\boldsymbol{x})=\frac1S\boldsymbol{z}$ 与

    $$\nabla^2f(\boldsymbol{x})=\frac1S\operatorname{diag}(z_1,z_2)-\frac1{S^2}\boldsymbol{z}\boldsymbol{z}^{\top}.$$

    对任意 $\boldsymbol{v}$，

    $$\boldsymbol{v}^{\top}\nabla^2f(\boldsymbol{x})\boldsymbol{v}=\frac{(z_1v_1^2+z_2v_2^2)(z_1+z_2)-(z_1v_1+z_2v_2)^2}{S^2}\ge0,$$

    后一步是 Cauchy–Schwarz 不等式（把 $z_k$ 拆成 $\sqrt{z_k}\cdot\sqrt{z_k}$），故 $f$ 凸。在 $\boldsymbol{x}=(0,0)$ 处 $z_1=z_2=1$、$S=2$，

    $$\nabla^2f(0,0)=\frac12I-\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac14\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0.$$

    与定理 6.1 的判断一致。$\square$

## 习题

1. 设 $\boldsymbol{x}\in\mathbb{R}^2$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}P\boldsymbol{x}+\boldsymbol{q}^{\top}\boldsymbol{x}+r$，$P=\operatorname{diag}(1,-1)$，$\boldsymbol{q}\in\mathbb{R}^2$、$r\in\mathbb{R}$。判断 $f$ 是否凸；若不凸，给出 $f$ 的一条使限制为凹函数的直线。
2. 用定义 2.1 与三角不等式证明 $f(\boldsymbol{x})=\|\boldsymbol{x}\|_2$ 是 $\mathbb{R}^2$ 上的凸函数。
3. 设 $f$ 在 $\mathbb{R}^n$ 上可微。证明：$f$ 凸当且仅当对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $\big(\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\big)^{\top}(\boldsymbol{x}-\boldsymbol{y})\ge0$。

??? note "习题答案"
    **1.** $P$ 的特征值为 $1,-1$，不定，由定理 6.1 知 $f$ 不凸。取直线 $\boldsymbol{x}=(0,t)$（$t\in\mathbb{R}$），则 $f(0,t)=-\frac12t^2+q_2t+r$ 是 $t$ 的凹函数，故 $f$ 不能凸。

    **2.** 由范数的齐次性与三角不等式，$\|\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\|_2\le\theta\|\boldsymbol{x}\|_2+(1-\theta)\|\boldsymbol{y}\|_2$，即定义 2.1 的不等式。

    **3.** 若 $f$ 凸，把定理 5.1 的不等式分别用在 $(\boldsymbol{x},\boldsymbol{y})$ 与 $(\boldsymbol{y},\boldsymbol{x})$ 上并相加，得 $\big(\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\big)^{\top}(\boldsymbol{x}-\boldsymbol{y})\ge0$。反之，设该不等式成立，令 $\boldsymbol{z}(t)=\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})$、$h(t)=f(\boldsymbol{z}(t))-t\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$；对 $0<t\le1$，单调性给 $\big(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\big)^{\top}(\boldsymbol{y}-\boldsymbol{x})\ge0$，故 $h'(t)\ge0$，$h$ 单调不减。于是 $h(1)\ge h(0)$，即 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$，由定理 5.1 知 $f$ 凸。$\square$

## 相关页面

- 兄弟页：[Jensen 不等式与保凸运算](convex-functions-operations.md)、[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)
- 上级概览：[凸函数](convex-functions.md)
- 先修：[凸集、凸组合与凸包](convex-sets-basics.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[最优性条件](optimality.md)
- 本区索引：[最优化](index.md)

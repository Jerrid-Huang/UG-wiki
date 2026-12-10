# 凸函数

凸集决定了可行区域的形状，凸函数决定了目标函数的形状：两者同时具备时，局部最优才等于全局最优，一阶条件才是充要条件，梯度法的收敛速度才有保证。本页从扩展实值函数出发给出凸函数的定义与上方图判据，整理一阶条件、二阶条件与 Jensen 不等式，系统列出保凸运算，最后介绍共轭函数以及拟凸、对数凸等推广。

!!! tip "前置与后续"
    前置：$n$ 维 Euclid 空间的向量与内积、多元函数的梯度与海瑟矩阵、多元 Taylor 展开；范数与半正定矩阵的背景见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)与[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)。后续：凸集与分离超平面，以及最优性条件、对偶理论、梯度下降法等算法页——本页的凸性判据与保凸运算在这些页面中被反复引用。

## 1. 凸函数的定义与扩展值

把定义域与约束并入函数本身是凸分析的基本技巧：让函数在定义域外取 $+\infty$，则“$x\in\operatorname{dom} f$”这一约束自动由目标函数表达，上确界、部分最小化等运算也只有在扩展实值框架下才陈述得干净。

!!! abstract "定义 1.1（广义实值函数与适当函数）"
    令 $\overline{\mathbb{R}}=\mathbb{R}\cup\{+\infty,-\infty\}$ 为广义实数空间，映射 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 称为**广义实值函数**（extended real-valued function），并规定 $-\infty<a<+\infty$、$+\infty+a=+\infty$ 对一切 $a\in\mathbb{R}$ 成立。

    设 $X$ 非空。若存在 $x\in X$ 使 $f(x)<+\infty$，且对一切 $x\in X$ 有 $f(x)>-\infty$，则称 $f$ 关于 $X$ 是**适当的**（proper）。

对适当函数 $f$，记其**有效定义域**（domain）、**上方图**（epigraph）与 **$\alpha$-下水平集**（$\alpha$-sublevel set）为

$$\operatorname{dom} f=\{x\mid f(x)<+\infty\},\qquad \operatorname{epi} f=\{(x,t)\in\mathbb{R}^{n+1}\mid f(x)\le t\},\qquad C_\alpha=\{x\mid f(x)\le\alpha\}.$$

!!! abstract "定义 1.2（凸函数）"
    设 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 为适当函数。若 $\operatorname{dom} f$ 是凸集，且对任意 $x,y\in\operatorname{dom} f$、$0\le\theta\le1$ 有

    $$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y),$$

    则称 $f$ 为**凸函数**（convex function）。

!!! abstract "定义 1.3（严格凸函数与凹函数）"
    若定义 1.2 中的不等式对 $x\ne y$ 与 $0<\theta<1$ 严格成立，则称 $f$ 为**严格凸函数**（strictly convex）；若 $-f$ 是凸函数，则称 $f$ 为**凹函数**（concave function）。

定义 1.2 说的是：图像上任意两点连成的弦不低于图像本身。把弦换成上方图中的线段，就得到下面这个最常用的代数化归判据。

!!! abstract "定理 1.1（上方图判据）"
    $f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 是凸函数当且仅当 $\operatorname{epi} f$ 是 $\mathbb{R}^{n+1}$ 中的凸集。

??? note "证明"
    **要证**：$\operatorname{epi} f$ 对线段封闭，与定义 1.2 的凸性不等式等价。

    **已知**：定义 1.2（$f$ 凸指 $\operatorname{dom} f$ 凸且凸性不等式成立）；$\operatorname{epi} f=\{(x,t)\mid f(x)\le t\}$ 的定义。

    **第一步**（必要性，先把它化成只含 $f$ 的不等式）：设 $f$ 凸，则 $\operatorname{dom} f$ 已是凸集，只需验证 $\operatorname{epi} f$ 对线段封闭。取 $(x_1,t_1),(x_2,t_2)\in\operatorname{epi} f$，即 $f(x_i)\le t_i$；记 $x_\theta=\theta x_1+(1-\theta)x_2$、$t_\theta=\theta t_1+(1-\theta)t_2$，要证的是 $f(x_\theta)\le t_\theta$。

    **第二步**（两次单调放大，把 $t_\theta$ 换到 $f(x_\theta)$）：由 $t_i\ge f(x_i)$ 与 $\theta\ge0$、$1-\theta\ge0$ 得 $t_\theta=\theta t_1+(1-\theta)t_2\ge\theta f(x_1)+(1-\theta)f(x_2)$；再把定义 1.2 的不等式用在 $x_1,x_2$ 上得 $\theta f(x_1)+(1-\theta)f(x_2)\ge f(x_\theta)$。两式相接即 $f(x_\theta)\le t_\theta$，故 $(x_\theta,t_\theta)\in\operatorname{epi} f$。

    **第三步**（充分性，上方图上的点取最小的 $t_i=f(x_i)$）：设 $\operatorname{epi} f$ 凸，取 $x_1,x_2\in\operatorname{dom} f$，则 $(x_i,f(x_i))\in\operatorname{epi} f$，由凸性得 $(x_\theta,\theta f(x_1)+(1-\theta)f(x_2))=\theta(x_1,f(x_1))+(1-\theta)(x_2,f(x_2))\in\operatorname{epi} f$，按 $\operatorname{epi} f$ 的定义这就是 $f(x_\theta)\le\theta f(x_1)+(1-\theta)f(x_2)$。

    **第四步**（补上定义 1.2 对定义域的要求）：$\operatorname{dom} f$ 是 $\operatorname{epi} f$ 在 $(x,t)\mapsto x$ 下的像，凸集的线性像仍凸，故 $\operatorname{dom} f$ 也凸；与上式合起来正是定义 1.2。

    **结论**：$f$ 凸当且仅当 $\operatorname{epi} f$ 凸。$\square$

一元情形：仿射函数 $ax+b$、$e^{ax}$、$|x|^p$（$p\ge1$）、$x^\alpha$（$\alpha\ge1$ 或 $\alpha\le0$）、负熵 $x\log x$ 在各自定义域上都是凸函数，而 $0\le\alpha\le1$ 时的 $x^\alpha$ 与 $\log x$ 在 $\mathbb{R}_{++}$ 上是凹函数。多元情形：仿射函数 $a^Tx+b$、任意范数 $\|x\|_p$、矩阵上的 $-\log\det X$ 与谱范数 $\sigma_{\max}(X)$ 都凸；$x_1x_2$ 既非凸也非凹。

!!! abstract "定义 1.4（强凸函数）"
    若存在常数 $m>0$ 使 $g(x)=f(x)-\frac{m}{2}\|x\|^2$ 是凸函数，则称 $f$ 为 **$m$-强凸函数**（strongly convex function），$m$ 称为强凸参数。等价的刻画是：对任意 $x,y\in\operatorname{dom} f$ 与 $\theta\in(0,1)$ 有

    $$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)-\frac{m}{2}\theta(1-\theta)\|x-y\|^2.$$

    若 $f$ 二阶可微，则 $m$-强凸还等价于 $\nabla^2f(x)\succeq mI$ 对一切 $x\in\operatorname{dom} f$ 成立。

!!! abstract "命题 1.1（强凸函数的最小值点唯一）"
    若 $m$-强凸函数 $f$ 在 $\operatorname{dom} f$ 上取得最小值，则最小值点唯一。

??? note "证明"
    **要证**：$f$ 不可能在两个不同点上取到同一个最小值。

    **已知**：定义 1.4 的等价刻画——对 $x\ne y$、$\theta\in(0,1)$ 有 $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)-\frac{m}{2}\theta(1-\theta)\|x-y\|^2$，其中 $m>0$。

    **第一步**（反证设定，并确认中点落在定义域内）：设 $x\ne y$ 都取到最小值 $f^\star$，即 $f(x)=f(y)=f^\star$。要在两点中点处逼出严格小于 $f^\star$ 的值，而中点 $\frac{x+y}{2}$ 属于凸集 $\operatorname{dom} f$，故等价刻画可以用。

    **第二步**（代入 $\theta=1/2$，把系数算清楚）：此时 $\theta f(x)+(1-\theta)f(y)=\frac{1}{2}(f^\star+f^\star)=f^\star$，而 $\theta(1-\theta)=\frac{1}{4}$，故 $f\big(\frac{x+y}{2}\big)\le f^\star-\frac{m}{2}\cdot\frac{1}{4}\|x-y\|^2=f^\star-\frac{m}{8}\|x-y\|^2$。

    **第三步**（读出与最小性的矛盾）：因 $x\ne y$、$m>0$，有 $\frac{m}{8}\|x-y\|^2>0$，故 $f\big(\frac{x+y}{2}\big)<f^\star$；但 $\frac{x+y}{2}\in\operatorname{dom} f$，与 $f^\star$ 是最小值矛盾。

    **结论**：最小值点至多一个，故唯一。$\square$

注意强凸并不意味着最小值一定存在：$f(x)=x^2$ 限制在开区间 $(-1,1)$ 上是 $2$-强凸的，却取不到最小值。

## 2. 一阶条件与二阶条件

判定凸性最方便的工具是导数：一阶条件把“弦在图像上方”翻译成“切平面在图像下方”，二阶条件则把凸性化为矩阵的半正定性检验。以下记 $\nabla f(x)$ 与 $\nabla^2f(x)$ 分别为 $f$ 的梯度与海瑟矩阵（二阶连续可微时 $\nabla^2f(x)$ 对称）。

!!! abstract "定理 2.1（一阶条件）"
    设 $f$ 在凸集 $D$ 上可微。则 $f$ 是凸函数当且仅当对任意 $x,y\in D$ 有

    $$f(y)\ge f(x)+\nabla f(x)^T(y-x).$$

??? note "证明"
    **要证**：$f(y)\ge f(x)+\nabla f(x)^T(y-x)$ 对一切 $x,y\in D$ 成立，与 $f$ 在凸集 $D$ 上的凸性等价。

    **已知**：定义 1.2 的凸性不等式；$f$ 在 $D$ 上可微，故差商 $\frac{f(x+t(y-x))-f(x)}{t}$ 当 $t\to0^+$ 时趋于方向导数 $\nabla f(x)^T(y-x)$；$D$ 凸保证 $x+t(y-x)\in D$（$0\le t\le1$）。

    **第一步**（必要性，把凸性不等式移项成差商作上界）：设 $f$ 凸。对 $0<t<1$，定义 1.2 给 $f(x+t(y-x))\le tf(y)+(1-t)f(x)$，即 $f(x+t(y-x))-f(x)\le t\big(f(y)-f(x)\big)$，除以 $t>0$ 得 $\frac{f(x+t(y-x))-f(x)}{t}\le f(y)-f(x)$。

    **第二步**（令 $t\to0^+$，用上界的封闭性）：左端趋于 $\nabla f(x)^T(y-x)$，而右端 $f(y)-f(x)$ 与 $t$ 无关；由 $s_t\le C$ 且 $s_t\to s$ 蕴含 $s\le C$，得 $\nabla f(x)^T(y-x)\le f(y)-f(x)$，即所需不等式。

    **第三步**（充分性，在中间点 $z$ 处把不等式用两次）：设不等式对一切点成立，取 $z=tx+(1-t)y$（$0<t<1$），分别对 $(z,x)$ 与 $(z,y)$ 使用，得 $f(x)\ge f(z)+\nabla f(z)^T(x-z)$ 与 $f(y)\ge f(z)+\nabla f(z)^T(y-z)$。

    **第四步**（加权相加，梯度项因系数和为 1 而抵消）：第一式乘 $t$、第二式乘 $1-t$ 后相加，梯度项为 $\nabla f(z)^T\big(t(x-z)+(1-t)(y-z)\big)$，括号内 $=tx+(1-t)y-z=0$，故只剩 $tf(x)+(1-t)f(y)\ge f(z)$，正是定义 1.2 的不等式。

    **结论**：两个方向都成立，一阶条件与凸性等价。$\square$

!!! abstract "定理 2.2（二阶条件）"
    设 $f$ 在凸集 $D$ 上二阶连续可微。则 $f$ 是凸函数当且仅当 $\nabla^2f(x)\succeq0$ 对一切 $x\in D$ 成立；若进一步有 $\nabla^2f(x)\succ0$，则 $f$ 是严格凸函数。

??? note "证明"
    **要证**：$\nabla^2f(x)\succeq0$ 对一切 $x\in D$ 成立，与 $f$ 在 $D$ 上凸等价；且 $\nabla^2f(x)\succ0$ 推出严格凸。

    **已知**：$f$ 在凸集 $D$ 上二阶连续可微；定义 1.3（严格凸）；定理 2.1（$f$ 凸 $\iff f(y)\ge f(x)+\nabla f(x)^T(y-x)$）；带 Peano 余项与带 Lagrange 余项的 Taylor 公式。

    **第一步**（必要性，反设存在负曲率方向）：反设存在 $x\in D$ 与非零 $v$ 使 $v^T\nabla^2f(x)v<0$。要找一个使 $f$ 低于切平面的点，故沿方向 $v$ 作展开（$t>0$ 充分小使 $x+tv\in D$）：

    $$f(x+tv)=f(x)+t\nabla f(x)^Tv+\frac{t^2}{2}v^T\nabla^2f(x)v+o(t^2).$$

    **第二步**（除以 $t^2$，看主导项决定符号）：两边减去 $f(x)+t\nabla f(x)^Tv$ 并除以 $t^2>0$，得 $\frac{1}{2}v^T\nabla^2f(x)v+o(1)$。$t$ 充分小时 $|o(1)|<\frac{1}{4}\big|v^T\nabla^2f(x)v\big|$，符号由负项决定，故 $f(x+tv)<f(x)+t\nabla f(x)^Tv$，与定理 2.1 矛盾，于是 $\nabla^2f(x)\succeq0$。

    **第三步**（充分性，用 Lagrange 余项把二次项显式写出）：设 $\nabla^2f\succeq0$ 处处成立。对任意 $x,y\in D$，存在 $t\in(0,1)$ 使

    $$f(y)=f(x)+\nabla f(x)^T(y-x)+\frac{1}{2}(y-x)^T\nabla^2f\big(x+t(y-x)\big)(y-x).$$

    因 $x+t(y-x)\in D$（$D$ 凸），二次项非负，故 $f(y)\ge f(x)+\nabla f(x)^T(y-x)$，即定理 2.1 的不等式成立，$f$ 凸。

    **第四步**（正定把上式加强为严格不等式）：若 $\nabla^2f\succ0$，则 $y\ne x$ 时二次项 $>0$，故 $f(y)>f(x)+\nabla f(x)^T(y-x)$。取 $z=tx+(1-t)y$，把严格不等式分别用在 $(z,x)$、$(z,y)$ 上，同样乘 $t$、$1-t$ 相加并抵消梯度项，得 $tf(x)+(1-t)f(y)>f(z)$，按定义 1.3 即 $f$ 严格凸。

    **结论**：半正定与凸性等价，正定是严格凸的充分条件。$\square$

二阶条件把凸性检验变成了矩阵半正定检验。二次函数 $f(x)=\frac12x^TPx+q^Tx+r$ 满足 $\nabla f(x)=Px+q$、$\nabla^2f(x)=P$，故它凸当且仅当 $P\succeq0$；最小二乘 $f(x)=\|Ax-b\|_2^2$ 的 $\nabla^2f=2A^TA\succeq0$，对任意 $A$ 都凸。注意正定只是严格凸的充分条件而非必要条件：$f(x)=x^4$ 严格凸，但 $\nabla^2f(0)=0$。两个非平凡的实例是 log-sum-exp（见例 2）与 $f(x,y)=x^2/y$：后者在 $\{y>0\}$ 上满足

$$\nabla^2f(x,y)=\frac{2}{y^3}\begin{pmatrix}y\\-x\end{pmatrix}\begin{pmatrix}y\\-x\end{pmatrix}^T\succeq0.$$

一阶条件还有等价的微分形式：$f$ 可微且凸，当且仅当 $\nabla f$ 是单调映射，即 $(\nabla f(x)-\nabla f(y))^T(x-y)\ge0$ 恒成立。它是单调算子理论与变分不等式解法的出发点。

## 3. Jensen 不等式

凸函数最重要的不等式形式是“函数的期望不小于期望的函数”，它是熵与相对熵非负、EM 算法与变分推断的出发点。

!!! abstract "定理 3.1（Jensen 不等式）"
    设 $f$ 是凸函数且在 $\operatorname{dom} f$ 上连续（$f$ 在 $\mathbb{R}^n$ 上取有限值时自动成立），$z$ 是取值于 $\operatorname{dom} f$ 的随机变量，$\mathbb{E}\|z\|$ 与 $\mathbb{E}f(z)$ 都存在。则

    $$f(\mathbb{E}z)\le\mathbb{E}f(z).$$

??? note "证明"
    **要证**：$f(\mathbb{E}z)\le\mathbb{E}f(z)$。

    **已知**：定义 1.2 的凸性不等式；$f$ 凸且在 $\operatorname{dom} f$ 上连续；$\mathbb{E}\|z\|<+\infty$，$\mathbb{E}f(z)$ 有限。

    **第一步**（离散情形，对取值个数 $n$ 归纳）：设 $z$ 以概率 $\theta_i\ge0$ 取 $x_i$，$\sum_{i=1}^n\theta_i=1$。$n=2$ 就是定义 1.2，设 $n-1$ 时成立。若 $\theta_1=1$ 结论平凡，故设 $\theta_1<1$，令 $\tilde\theta_i=\theta_i/(1-\theta_1)$，则 $\tilde\theta_i\ge0$ 且 $\sum_{i\ge2}\tilde\theta_i=1$。

    **第二步**（把第 1 项与其余点的加权平均分开）：把两点 $x_1$ 与 $\sum_{i\ge2}\tilde\theta_ix_i$ 按权重 $\theta_1$、$1-\theta_1$ 代入定义 1.2，得

    $$f\Big(\sum_{i=1}^n\theta_ix_i\Big)\le\theta_1f(x_1)+(1-\theta_1)f\Big(\sum_{i\ge2}\tilde\theta_ix_i\Big).$$

    **第三步**（对剩下的 $n-1$ 个点用归纳假设）：右端第二项满足 $f\big(\sum_{i\ge2}\tilde\theta_ix_i\big)\le\sum_{i\ge2}\tilde\theta_if(x_i)$，两边乘 $1-\theta_1>0$ 并与 $\theta_1f(x_1)$ 相加，得 $f\big(\sum_i\theta_ix_i\big)\le\sum_i\theta_if(x_i)$，归纳完成。

    **第四步**（一般情形：离散近似后取极限）：取 $z_n$ 为 $z$ 的截断—量化版本，它只取有限个值且 $z_n\to z$；$\mathbb{E}\|z\|<+\infty$ 保证截断误差可控，故 $\mathbb{E}z_n\to\mathbb{E}z$。对每个 $n$ 用离散结论得 $f(\mathbb{E}z_n)\le\mathbb{E}f(z_n)$；由 $f$ 连续得 $f(\mathbb{E}z_n)\to f(\mathbb{E}z)$，由 $f(z_n)\to f(z)$ 与截断上的控制收敛得 $\mathbb{E}f(z_n)\to\mathbb{E}f(z)$。令 $n\to\infty$ 即得 $f(\mathbb{E}z)\le\mathbb{E}f(z)$。

    **结论**：$f(\mathbb{E}z)\le\mathbb{E}f(z)$；反之在两点分布上它就是定义 1.2 的不等式，故两者等价。$\square$

对凹函数不等号反向。条件期望形式 $\mathbb{E}[f(z)\mid\mathcal{G}]\ge f(\mathbb{E}[z\mid\mathcal{G}])$ 是鞅论中构造下鞅的标准手段。

## 4. 保凸运算

按定义验证凸性往往繁琐。更常用的办法是把目标函数写成简单凸函数经保凸运算的组合：非负加权和、与仿射函数复合、逐点取上确界、与标量或向量函数复合、取下确界，以及透视。

!!! abstract "定理 4.1（非负加权和与仿射复合）"
    设 $f,f_1,f_2$ 是凸函数，$\alpha\ge0$，$A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$ 且 $\operatorname{dom} f_1\cap\operatorname{dom} f_2\ne\varnothing$。则 $\alpha f$、$f_1+f_2$ 与 $f(Ax+b)$ 都是凸函数。

前两条由定义 1.2 直接验证。第三条是因为 $\operatorname{epi} f(Ax+b)$ 恰为凸集 $\operatorname{epi} f$ 在仿射映射 $(x,t)\mapsto(Ax+b,t)$ 下的原像，而凸集在仿射映射下的原像仍凸。

!!! abstract "定理 4.2（逐点上确界保凸）"
    设对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 是凸函数，则 $g(x)=\sup_{y\in\mathcal{A}}f(x,y)$ 是凸函数。

??? note "证明"
    **要证**：$g(\theta x_1+(1-\theta)x_2)\le\theta g(x_1)+(1-\theta)g(x_2)$ 对一切 $x_1,x_2$ 与 $\theta\in[0,1]$ 成立。

    **已知**：对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 凸；$g(x)=\sup_{y\in\mathcal{A}}f(x,y)$，故 $f(x_i,y)\le g(x_i)$ 对一切 $y$ 成立。

    **第一步**（固定 $y$，把凸性与上确界拼起来）：对任意 $y\in\mathcal{A}$，$f(\cdot,y)$ 的凸性给 $f(\theta x_1+(1-\theta)x_2,y)\le\theta f(x_1,y)+(1-\theta)f(x_2,y)$；又 $f(x_i,y)\le g(x_i)$ 且权重非负，故 $\theta f(x_1,y)+(1-\theta)f(x_2,y)\le\theta g(x_1)+(1-\theta)g(x_2)$。两式相接得 $f(\theta x_1+(1-\theta)x_2,y)\le R$，其中 $R=\theta g(x_1)+(1-\theta)g(x_2)$。

    **第二步**（对 $y$ 取上确界，用 $R$ 与 $y$ 无关）：$R$ 不含 $y$，故它是左端关于 $y$ 的上确界的一个上界，即 $g(\theta x_1+(1-\theta)x_2)=\sup_{y\in\mathcal{A}}f(\theta x_1+(1-\theta)x_2,y)\le R$。

    **结论**：$g$ 满足定义 1.2 的不等式，故 $g$ 凸。$\square$

由此得一批结论：分段线性函数 $\max_i(a_i^Tx+b_i)$ 凸；前 $r$ 大分量之和 $x_{[1]}+\cdots+x_{[r]}=\max\{\sum_{k=1}^rx_{i_k}\}$ 凸；支撑函数 $S_C(x)=\sup_{y\in C}y^Tx$ 凸；点到集合的最远距离 $\sup_{y\in C}\|x-y\|$ 凸；最大特征值 $\lambda_{\max}(X)=\sup_{\|y\|_2=1}y^TXy$ 关于 $X$ 凸。

!!! abstract "定理 4.3（部分最小化保凸）"
    设 $f(x,y)$ 关于 $(x,y)$ 联合凸，$C$ 为凸集，则 $g(x)=\inf_{y\in C}f(x,y)$ 是凸函数。

??? note "证明"
    **要证**：$g(x)=\inf_{y\in C}f(x,y)$ 仍满足凸性不等式。

    **已知**：$f(x,y)$ 关于 $(x,y)$ 联合凸；$C$ 是凸集；$\inf$ 的含义：$g(x)\le f(x,y)$ 对一切 $y\in C$ 成立。

    **第一步**（取 $\varepsilon$-最优的 $y_1,y_2$）：取 $x_1,x_2$ 与 $\theta\in[0,1]$。若某个 $g(x_i)=-\infty$，右端为 $-\infty$，结论自动成立，故设 $g(x_i)$ 有限。任给 $\varepsilon>0$，可取 $y_1,y_2\in C$ 使 $f(x_i,y_i)\le g(x_i)+\varepsilon$。

    **第二步**（凸组合仍是可行点，故可直接用 $f$ 估计 $g$）：由 $C$ 凸得 $y_\theta=\theta y_1+(1-\theta)y_2\in C$，它是 $x_\theta=\theta x_1+(1-\theta)x_2$ 处的一个可行选择，故 $g(x_\theta)\le f(x_\theta,y_\theta)$。

    **第三步**（用联合凸性，再令 $\varepsilon\to0^+$）：$f(x_\theta,y_\theta)\le\theta f(x_1,y_1)+(1-\theta)f(x_2,y_2)\le\theta g(x_1)+(1-\theta)g(x_2)+\varepsilon$。上式对一切 $\varepsilon>0$ 成立，令 $\varepsilon\to0^+$ 得 $g(x_\theta)\le\theta g(x_1)+(1-\theta)g(x_2)$。

    **结论**：$g$ 满足定义 1.2 的不等式，故凸。$\square$

重要例子是 Schur 补：若二次型 $f(x,y)=x^TAx+2x^TBy+y^TCy$ 的系数矩阵 $\begin{pmatrix}A&B\\B^T&C\end{pmatrix}\succeq0$ 且 $C\succ0$，则 $f$ 凸，对 $y$ 求最小值得 $g(x)=x^T(A-BC^{-1}B^T)x$，由定理 4.3 知 $g$ 凸，从而 Schur 补 $A-BC^{-1}B^T\succeq0$。另一例：点到凸集的距离 $\operatorname{dist}(x,S)=\inf_{y\in S}\|x-y\|$ 是凸函数。

!!! abstract "定理 4.4（与标量函数的复合）"
    设 $f(x)=h(g(x))$，其中 $g:\mathbb{R}^n\to\mathbb{R}$、$h:\mathbb{R}\to\mathbb{R}$。若 $g$ 凸、$h$ 凸且其延拓 $\tilde h$ 单调不减，或 $g$ 凹、$h$ 凸且 $\tilde h$ 单调不增，则 $f$ 是凸函数。这里 $\tilde h$ 指 $h$ 在 $\operatorname{dom} f$ 之外取 $+\infty$ 的延拓；单调性必须加在 $\tilde h$ 上，只对 $h$ 要求会得到反例。

??? note "推导"
    **目标**：在一元且 $g,h$ 二阶可微时写出 $f''$ 的表达式，并逐项判定符号。

    **已知**：$g$ 凸给 $g''\ge0$，$g$ 凹给 $g''\le0$；$\tilde h$ 与 $h$ 在内部导数相同，故 $\tilde h$ 凸给 $h''(g(x))\ge0$；$\tilde h$ 单调不减给 $h'(g(x))\ge0$，单调不增给 $h'(g(x))\le0$（单调性必须加在 $\tilde h$ 上，见定理 4.4 的说明）。

    **第一步**（算 $f''$，看清两项各自的符号来源）：由链式法则

    $$f''(x)=h''(g(x))g'(x)^2+h'(g(x))g''(x).$$

    第一项的符号由 $h''$ 决定，第二项是 $h'(g(x))$ 的符号与 $g''$ 的符号之积。

    **第二步**（$g$ 凸、$\tilde h$ 凸不减）：此处 $g''\ge0$、$h''\ge0$、$h'(g(x))\ge0$，故 $h''(g(x))g'(x)^2\ge0$ 与 $h'(g(x))g''(x)\ge0$ 同时成立。

    **第三步**（$g$ 凹、$\tilde h$ 凸不增）：此处 $g''\le0$、$h''\ge0$、$h'(g(x))\le0$，第一项仍 $\ge0$，第二项是两个非正数之积，也 $\ge0$。

    **结论**：两种情形都有 $f''(x)\ge0$，由定理 2.2 知 $f$ 凸。$\square$

由此得两条常用推论：$g$ 凸时 $e^{g}$ 凸；$g$ 正值凹时 $1/g$ 凸。线性不等式的对数障碍函数 $f(x)=-\sum_{i=1}^{m}\log(b_i-a_i^Tx)$ 就是后者：在 $\{x\mid a_i^Tx<b_i\}$ 上每个 $b_i-a_i^Tx$ 是正值的仿射函数。透视函数 $g(x,t)=tf(x/t)$（$t>0$）同样保凸，$f(x)=-\log x$ 给出相对熵 $t\log t-t\log x$。

## 5. 共轭函数

共轭函数把 $f$ 换成“一族斜率为 $y$ 的直线能把 $f$ 压到多低”的信息，是 Fenchel 对偶、弱对偶与强对偶以及各类对偶算法的语言。

!!! abstract "定义 5.1（共轭函数）"
    设 $f$ 为适当函数，其**共轭函数**（conjugate function）定义为

    $$f^*(y)=\sup_{x\in\operatorname{dom} f}\big(y^Tx-f(x)\big).$$

    几何上，$f^*(y)$ 是过原点、斜率为 $y$ 的直线与 $f$ 的图像之间最大的垂直距离；等价地，$(y,-1)$ 是 $\operatorname{epi} f$ 在 $(x,f(x))$ 处的支撑超平面的法向，而 $f^*(y)$ 等于该超平面在 $t$ 轴上截距的相反数。

!!! abstract "定理 5.1（共轭函数恒为凸函数）"
    对任意适当函数 $f$（不必是凸函数），$f^*$ 都是闭凸函数。

??? note "证明"
    **要证**：$f^*$ 满足凸性不等式，且 $\operatorname{epi} f^*$ 是闭集。

    **已知**：定义 5.1（$f^*(y)=\sup_{x\in\operatorname{dom} f}\big(y^Tx-f(x)\big)$）；定理 4.2（逐点上确界保凸）；$f$ 适当，故存在 $x_0$ 使 $f(x_0)<+\infty$；仿射函数的上方图是闭半空间。

    **第一步**（固定 $x$，把 $f^*$ 看成 $y$ 的函数族的上确界）：当 $f(x)<+\infty$ 时映射 $y\mapsto y^Tx-f(x)$ 是仿射函数，既凸又凹；$f(x)=+\infty$ 的项恒等于 $-\infty$，不影响上确界，故只需看 $x\in\operatorname{dom} f$ 这族项。

    **第二步**（上确界保凸，并确认 $f^*$ 不取 $-\infty$）：$f^*$ 是这族仿射函数关于 $y$ 的逐点上确界，由定理 4.2 得 $f^*$ 凸；又 $f^*(y)\ge y^Tx_0-f(x_0)>-\infty$，故 $f^*$ 是凸函数而不是恒 $-\infty$。

    **第三步**（闭性写成闭集之交）：每个 $\operatorname{epi}\big(y\mapsto y^Tx-f(x)\big)=\{(y,t)\mid y^Tx-f(x)\le t\}$ 是闭半空间；而 $f^*(y)\le t$ 当且仅当每项 $y^Tx-f(x)\le t$，故 $\operatorname{epi} f^*=\bigcap_{x\in\operatorname{dom} f}\operatorname{epi}\big(y\mapsto y^Tx-f(x)\big)$ 是闭集之交，仍闭。

    **结论**：$f^*$ 是闭凸函数。$\square$

共轭还给出“双共轭”信息：$f^{**}\le f$，且当 $f$ 闭凸时 $f^{**}=f$，这正是 Fenchel 对偶与强对偶的代数来源。具体计算见例 3。

## 6. 凸函数的推广

要求目标函数凸过于苛刻，许多问题只有更弱的结构。本节介绍三种推广：只要求下水平集凸的拟凸函数、在对数尺度上凸的对数凸函数，以及取值落在锥序中的 $K$-凸函数。

!!! abstract "定义 6.1（拟凸函数）"
    设 $\operatorname{dom} f$ 为凸集。若对任意 $\alpha$，下水平集 $S_\alpha=\{x\in\operatorname{dom} f\mid f(x)\le\alpha\}$ 都是凸集，则称 $f$ 为**拟凸函数**（quasiconvex function）。若 $-f$ 拟凸则称 $f$ **拟凹**，既拟凸又拟凹的函数称为**拟线性函数**（quasilinear function）。

凸函数必拟凸，反之不然：$\sqrt{|x|}$ 在 $\mathbb{R}$ 上拟凸却非凸；$\operatorname{ceil}(x)$ 与 $\log x$（$x>0$）是拟线性的；$f(x_1,x_2)=x_1x_2$ 在 $\mathbb{R}^2_{++}$ 上拟凹；分式线性函数 $(a^Tx+b)/(c^Tx+d)$ 在 $\{x\mid c^Tx+d>0\}$ 上拟线性。注意两个拟凸函数之和不一定是拟凸函数。

!!! abstract "定理 6.1（拟凸的类 Jensen 不等式）"
    设 $\operatorname{dom} f$ 为凸集。则 $f$ 拟凸当且仅当对任意 $x,y\in\operatorname{dom} f$ 与 $0\le\theta\le1$ 有 $f(\theta x+(1-\theta)y)\le\max\{f(x),f(y)\}$。

??? note "证明"
    **要证**：类 Jensen 不等式与“每个下水平集 $S_\alpha$ 都是凸集”等价。

    **已知**：定义 6.1（拟凸指每个 $S_\alpha$ 是凸集）；$\operatorname{dom} f$ 是凸集；$f$ 适当，故 $f>-\infty$，从而 $\alpha=\max\{f(x),f(y)\}$ 有限。

    **第一步**（必要性，把 $x,y$ 塞进同一个下水平集）：设 $f$ 拟凸，取 $x,y$ 与 $\alpha=\max\{f(x),f(y)\}$。由 $f(x)\le\alpha$ 与 $f(y)\le\alpha$ 得 $x,y\in S_\alpha$。

    **第二步**（用 $S_\alpha$ 的凸性读出不等式）：由 $S_\alpha$ 凸得 $\theta x+(1-\theta)y\in S_\alpha$，按 $S_\alpha$ 的定义即 $f(\theta x+(1-\theta)y)\le\alpha=\max\{f(x),f(y)\}$。

    **第三步**（充分性，任取一个下水平集验证它凸）：设不等式恒成立，任取 $\alpha$ 与 $x,y\in S_\alpha$，则 $\max\{f(x),f(y)\}\le\alpha$，故 $f(\theta x+(1-\theta)y)\le\max\{f(x),f(y)\}\le\alpha$，即 $\theta x+(1-\theta)y\in S_\alpha$。

    **结论**：每个 $S_\alpha$ 都是凸集，故 $f$ 拟凸。$\square$

拟凸函数还有一阶刻画：定义在凸集上的可微函数 $f$ 拟凸，当且仅当 $f(y)\le f(x)$ 蕴含 $\nabla f(x)^T(y-x)\le0$，即下降方向落在可行方向之内。

!!! abstract "定义 6.2（对数凸与对数凹函数）"
    设正值函数 $f$ 满足 $\log f$ 是凸函数，则称 $f$ 为**对数凸函数**（log-convex function），即对 $0\le\theta\le1$ 有 $f(\theta x+(1-\theta)y)\le f(x)^{\theta}f(y)^{1-\theta}$；若 $\log f$ 是凹函数，则称 $f$ 为**对数凹函数**（log-concave function）。

幂函数 $x^a$ 在 $\mathbb{R}_{++}$ 上，$a\le0$ 时对数凸、$a\ge0$ 时对数凹。正态分布的密度是对数凹的，因为其指数是负的凹二次函数；标准正态分布函数 $\Phi(x)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{x}e^{-u^2/2}\,du$ 也对数凹。对数凹性在概率中特别有用：对数凹函数的乘积仍对数凹，但两个对数凹函数之和不必然对数凹；若 $f(x,y)$ 关于 $(x,y)$ 对数凹，则边缘 $g(x)=\int f(x,y)\,dy$ 对数凹。

!!! abstract "定理 6.2（对数凹的二阶刻画）"
    设 $f$ 在凸集上二阶可微且 $f>0$。则 $f$ 对数凹当且仅当 $f(x)\nabla^2f(x)\preceq\nabla f(x)\nabla f(x)^T$ 对一切 $x\in\operatorname{dom} f$ 成立。

??? note "推导"
    **目标**：把“$\log f$ 凹”的二阶条件 $\nabla^2\log f\preceq0$ 改写成只含 $f$ 及其导数的不等式。

    **已知**：定理 2.2（$-\log f$ 凸 $\iff$ $\nabla^2\log f\preceq0$）；$f>0$ 且二阶可微；链式法则与商法则。

    **第一步**（先算 $\log f$ 的一、二阶导）：由链式法则与商法则

    $$\nabla\log f=\frac{\nabla f}{f},\qquad \nabla^2\log f=\frac{\nabla^2f}{f}-\frac{\nabla f\,\nabla f^T}{f^2}.$$

    两项分母不同（$f$ 与 $f^2$），所以不能直接逐项比较，要先通分。

    **第二步**（写成半负定的标准形式）：$\nabla^2\log f\preceq0$ 即 $\frac{1}{f}\nabla^2f-\frac{1}{f^2}\nabla f\nabla f^T\preceq0$，通分得 $\frac{1}{f^2}\big(f\nabla^2f-\nabla f\nabla f^T\big)\preceq0$。

    **第三步**（乘正标量不改变半正定序）：对任意向量 $v$，$v^T\big(\frac{1}{f^2}A\big)v=\frac{1}{f^2}v^TAv$ 与 $v^TAv$ 同号（$\frac{1}{f^2}>0$），故上式等价于 $f\nabla^2f-\nabla f\nabla f^T\preceq0$，即 $f\nabla^2f\preceq\nabla f\nabla f^T$。

    **结论**：$f$ 对数凹当且仅当 $f\nabla^2f\preceq\nabla f\nabla f^T$ 处处成立。$\square$

!!! abstract "定义 6.3（K-凸函数）"
    设 $K\subseteq\mathbb{R}^m$ 为真锥。若 $f:\mathbb{R}^n\to\mathbb{R}^m$ 的 $\operatorname{dom} f$ 是凸集，且 $f(\theta x+(1-\theta)y)\preceq_K\theta f(x)+(1-\theta)f(y)$ 对一切 $x,y\in\operatorname{dom} f$、$0\le\theta\le1$ 成立，则称 $f$ 为 **$K$-凸函数**。例：$f(X)=X^2$ 是 $\mathbb{S}^m_+$-凸的——对每个 $z\in\mathbb{R}^m$，$z^TX^2z=\|Xz\|_2^2$ 关于 $X$ 是凸函数，即 $z^T\big(\theta X+(1-\theta)Y\big)^2z\le\theta z^TX^2z+(1-\theta)z^TY^2z$，因 $z$ 任意便得 $\big(\theta X+(1-\theta)Y\big)^2\preceq\theta X^2+(1-\theta)Y^2$。

## 例题

!!! example "例 1（二次函数的凸性判别）"
    设 $f(x)=x_1^2+2x_1x_2+3x_2^2$、$g(x)=x_1x_2$。判断 $f$ 与 $g$ 在 $\mathbb{R}^2$ 上是否凸；$g$ 若不凸，请给出一对违背凸性的点。

??? note "解答"
    $f$ 的海瑟矩阵为 $P=\begin{pmatrix}2&2\\2&6\end{pmatrix}$，一阶顺序主子式 $2>0$、$\det P=12-4=8>0$，故 $P\succ0$，由定理 2.2 知 $f$ 严格凸。

    $g$ 的海瑟矩阵 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 的特征值为 $\pm1$，不定，故 $g$ 不凸。直接验证：取 $x=(1,0)$、$y=(0,1)$，则 $g(x)=g(y)=0$，而 $g\big(\frac{x+y}{2}\big)=\frac14>0$，违背定义 1.2。$\square$

!!! example "例 2（log-sum-exp 函数的二阶条件）"
    设 $f(x)=\log(e^{x_1}+e^{x_2})$。用二阶条件证明 $f$ 在 $\mathbb{R}^2$ 上凸，并写出 $x=(0,0)$ 处的海瑟矩阵。

??? note "解答"
    记 $z_k=e^{x_k}$、$S=z_1+z_2$。直接求导得 $\nabla f(x)=\frac{1}{S}(z_1,z_2)^T$ 与

    $$\nabla^2f(x)=\frac{1}{S}\operatorname{diag}(z)-\frac{1}{S^2}zz^T.$$

    对任意 $v$，

    $$v^T\nabla^2f(x)v=\frac{(z_1v_1^2+z_2v_2^2)(z_1+z_2)-(z_1v_1+z_2v_2)^2}{S^2}\ge0,$$

    后一步是 Cauchy–Schwarz 不等式（把 $z_k$ 拆成 $\sqrt{z_k}\cdot\sqrt{z_k}$），故 $f$ 凸。在 $x=(0,0)$ 处 $z=(1,1)$、$S=2$，

    $$\nabla^2f(0,0)=\frac12I-\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac14\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0.$$

    与定理 2.2 的判断一致。$\square$

!!! example "例 3（共轭函数的计算）"
    求 $f(x)=-\log x$（$x>0$）与 $h(x)=|x|$ 的共轭函数，并验证 $f^*\!(-e^{-2})=1$。

??? note "解答"
    对 $f$，被最大化的量是 $xy+\log x$。若 $y\ge0$，$x\to+\infty$ 时它趋于 $+\infty$，故 $f^*(y)=+\infty$；若 $y<0$，令导数为零得 $x=-1/y$，代入得 $f^*(y)=-1-\log(-y)$。

    取 $y=-e^{-2}$ 时最优点为 $x=e^2$，$f^*\!(-e^{-2})=-1-\log(e^{-2})=1$，与直接计算 $-1+2=1$ 一致。

    对 $h$，$yx-|x|\le0$ 且 $x=0$ 时取到 $0$；若 $|y|>1$，令 $x$ 沿 $y$ 的符号趋于无穷则该量无上界。故 $h^*(y)=0$（$|y|\le1$），$|y|>1$ 时为 $+\infty$。$\square$

## 习题

1. 设 $f(x)=\frac12x^TPx+q^Tx+r$，$P=\operatorname{diag}(1,-1)$。判断 $f$ 是否凸；若不凸，给出 $f$ 的一条限制为凹函数的直线。
2. 用定义 1.2 与三角不等式证明 $f(x)=\sqrt{x_1^2+x_2^2}$ 是 $\mathbb{R}^2$ 上的凸函数。
3. 设 $f$ 在 $\mathbb{R}^n$ 上可微且凸，$x^\star$ 是 $f$ 的全局最小值点。证明 $\nabla f(x^\star)=\mathbf{0}$。
4. 设 $g$ 是正值凹函数，用定理 4.4 证明 $1/g$ 是凸函数，并说明 $g(x)=1-x^2$ 在 $(-1,1)$ 上满足全部条件。

??? note "习题答案"
    **1.** $P$ 的特征值为 $1,-1$，不定，由定理 2.2 知 $f$ 不凸。取直线 $x=(0,t)$ 得 $f=-t^2/2+\cdots$，它是 $t$ 的凹函数，故 $f$ 不能凸。

    **2.** 由齐次性与三角不等式，$\|\theta x+(1-\theta)y\|_2\le\theta\|x\|_2+(1-\theta)\|y\|_2$，即 $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)$。

    **3.** 反设 $\nabla f(x^\star)=d\ne\mathbf{0}$，取 $y=x^\star-td$（$t>0$）。由可微性 $f(y)=f(x^\star)-t\|d\|^2+o(t)<f(x^\star)$ 对充分小的 $t$ 成立，与 $x^\star$ 为全局最小值点矛盾。

    **4.** $-\log$ 凸且单调递减、$g$ 凹，由定理 4.4 的第二种情形知 $\log(1/g)=-\log g$ 凸，即 $1/g$ 凸。$g(x)=1-x^2$ 在 $(-1,1)$ 上为正且 $g''=-2<0$，满足条件。

## 相关页面

- 先修：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)
- 后续：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[函数逼近与最小二乘拟合](../math/numerical-analysis/approximation.md)
- 相关：[随机过程引论](../math/probability/basics.md)、[鞅过程](../math/probability/martingale.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 3 讲「凸函数」，PDF p.1–53。

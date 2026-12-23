# 共轭函数与凸性推广

共轭函数把 $f$ 换成「一族斜率为 $\boldsymbol{y}$ 的仿射函数在 $f$ 下方能抬到多高」的信息，是 Fenchel 对偶、弱对偶与强对偶以及各类对偶算法的语言。要求目标函数凸有时过于苛刻，本页随后给出三种更弱的推广：只要求下水平集凸的拟凸函数、在对数尺度上凸的对数凸函数，以及取值落在锥序中的 $K$-凸函数；共轭部分服务于[对偶理论](duality.md)，三种推广补足凸性判别的边界。

!!! tip "前置与后续"
    前置：广义实值函数、恰当函数、上方图、凸性不等式与二阶条件见[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 1.1、定义 2.1、定理 6.1；逐点上确界保凸见[Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 3.1；支撑超平面、适当锥与广义不等式见[保凸运算与分离超平面](convex-sets-operations.md) 的定义 3.1、定义 3.2、定义 5.1。
    后续：对偶的一般理论见[对偶理论](duality.md)（Lagrange 对偶、弱对偶与强对偶）；强拟凸与最小值点唯一性见[最优性条件](optimality.md)。

## 1. 共轭函数的定义与几何意义

给定 $f$ 与一个斜率向量 $\boldsymbol{y}$，$\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})$ 度量斜率为 $\boldsymbol{y}$ 的仿射函数能在 $f$ 下方抬多高；把 $\boldsymbol{x}$ 取遍再把这类信息收拢，就得到共轭函数。

以下沿用[凸函数的定义与一二阶判据](convex-functions-basics.md) 定义 1.1 的记号：$f:\mathbb{R}^n\to\overline{\mathbb{R}}$ 为适当函数，$\operatorname{dom}f$ 与 $\operatorname{epi}f$ 分别为有效定义域与上方图；向量用粗体表示。

!!! abstract "定义 1.1（共轭函数）"
    设 $f$ 为适当函数，其**共轭函数**（conjugate function）定义为

    $$f^*(\boldsymbol{y})=\sup_{\boldsymbol{x}\in\operatorname{dom}f}\big(\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\big),\qquad \boldsymbol{y}\in\mathbb{R}^n.$$

固定 $\boldsymbol{y}$ 时，$\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})$ 是 $f$ 与斜率为 $\boldsymbol{y}$ 的直线之间的竖直间隙，取上确界就得到最大间隙 $f^*(\boldsymbol{y})$；当上确界取到时，直线 $t=\boldsymbol{y}^{\top}\boldsymbol{x}-f^*(\boldsymbol{y})$ 与 $f$ 相贴。因此 $f^*$ 记录的是 $f$ 在所有方向上的支撑信息。

由定义直接得到 **Fenchel 不等式**

$$\boldsymbol{y}^{\top}\boldsymbol{x}\le f(\boldsymbol{x})+f^*(\boldsymbol{y}),\qquad \boldsymbol{x}\in\operatorname{dom}f,\ \boldsymbol{y}\in\mathbb{R}^n,$$

等号成立当且仅当 $\boldsymbol{x}$ 是该上确界的一个取到点。这一不等式是下面双共轭命题与对偶理论的出发点。

特别地，取 $\boldsymbol{y}=\boldsymbol{0}$ 得 $f^*(\boldsymbol{0})=-\inf_{\boldsymbol{x}\in\operatorname{dom}f}f(\boldsymbol{x})$（下确界为 $-\infty$ 时取 $+\infty$），这是共轭在最简单方向上的取值。

## 2. 共轭函数恒为闭凸函数

共轭的第一个结构性质与 $f$ 本身是否凸无关：只要 $f$ 适当，$f^*$ 就自动是闭凸函数。先约定术语：若广义实值函数 $g$ 的上方图 $\operatorname{epi}g$ 是闭凸集，则称 $g$ 为**闭凸函数**（closed convex function）；这里不要求 $g$ 适当，因此 $g\equiv+\infty$ 也符合。若 $g$ 还适当，则称**适当闭凸函数**。

!!! abstract "定理 2.1（共轭函数恒为闭凸函数）"
    对任意适当函数 $f$（不必是凸函数），$f^*$ 都是闭凸函数且不取 $-\infty$。

??? note "证明"
    **要证**：$\operatorname{epi}f^*$ 是闭凸集，且 $f^*(\boldsymbol{y})>-\infty$ 对一切 $\boldsymbol{y}$ 成立。

    **已知**：定义 1.1；$f$ 适当，故存在 $\boldsymbol{x}_0\in\operatorname{dom}f$；对固定 $\boldsymbol{x}$，$\boldsymbol{y}\mapsto\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})$ 是仿射函数；[Jensen 不等式与保凸运算](convex-functions-operations.md) 的定理 3.1（逐点上确界保凸）；仿射不等式定义的集合是闭半空间。

    **第一步（把 $f^*$ 写成仿射函数族的上确界，并排除 $-\infty$）**：对每个 $\boldsymbol{x}\in\operatorname{dom}f$，映射 $\boldsymbol{y}\mapsto\boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})$ 是仿射函数；$f(\boldsymbol{x})=+\infty$ 的项等于 $-\infty$，不影响上确界。又 $\boldsymbol{y}^{\top}\boldsymbol{x}_0-f(\boldsymbol{x}_0)$ 是 $f^*(\boldsymbol{y})$ 的有限下界，故 $f^*(\boldsymbol{y})>-\infty$。

    **第二步（凸性：逐点上确界）**：$f^*$ 是上述仿射函数关于 $\boldsymbol{y}$ 的逐点上确界，由已知的逐点上确界保凸得 $f^*$ 凸。

    **第三步（闭性：上方图是闭半空间的交）**：对每个 $\boldsymbol{x}\in\operatorname{dom}f$，集合 $\{(\boldsymbol{y},t)\mid \boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\le t\}$ 是闭半空间；并且

    $$f^*(\boldsymbol{y})\le t\iff \boldsymbol{y}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\le t\quad(\forall\boldsymbol{x}\in\operatorname{dom}f),$$

    故 $\operatorname{epi}f^*$ 等于这些闭半空间的交，因而是闭凸集，按约定 $f^*$ 为闭凸函数。

    **结论**：$f^*$ 闭凸且不取 $-\infty$。$\square$

注意结论只说明闭凸，不保证 $f^*$ 适当：例如 $f(\boldsymbol{x})=-\|\boldsymbol{x}\|_2^2$ 时，对每个 $\boldsymbol{y}$，$\boldsymbol{y}^{\top}\boldsymbol{x}+\|\boldsymbol{x}\|_2^2$ 沿 $\boldsymbol{x}$ 无上界，故 $f^*\equiv+\infty$。几何上，若某个 $\boldsymbol{y}$ 的上确界在 $\boldsymbol{x}$ 处取到，则超平面 $\{(\boldsymbol{x},t)\mid t=\boldsymbol{y}^{\top}\boldsymbol{x}-f^*(\boldsymbol{y})\}$ 是 $\operatorname{epi}f$ 在 $(\boldsymbol{x},f(\boldsymbol{x}))$ 处的支撑超平面（[保凸运算与分离超平面](convex-sets-operations.md) 的定义 5.1），$f^*(\boldsymbol{y})$ 是其 $t$ 轴上截距的相反数。

当 $f^*$ 不恒为 $+\infty$ 时，$f^*$ 适当（定理 2.1 已排除 $-\infty$），于是可再取共轭。记 $f^{**}=(f^*)^*$ 为 $f$ 的**双共轭**（biconjugate）。

!!! abstract "命题 2.2（双共轭不等式）"
    设 $f$ 为适当函数且 $f^*$ 不恒为 $+\infty$。则 $f^{**}(\boldsymbol{x})\le f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 成立。

??? note "证明"
    **要证**：$\sup_{\boldsymbol{y}}\big(\boldsymbol{y}^{\top}\boldsymbol{x}-f^*(\boldsymbol{y})\big)\le f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 成立。

    **已知**：定义 1.1 与 Fenchel 不等式 $\boldsymbol{y}^{\top}\boldsymbol{x}\le f(\boldsymbol{x})+f^*(\boldsymbol{y})$（对一切 $\boldsymbol{x}$ 与 $\boldsymbol{y}$）；$f^*$ 不恒为 $+\infty$，故 $f^{**}$ 有定义。

    **第一步（移项得到每个 $\boldsymbol{y}$ 给出的上界）**：由 Fenchel 不等式，对每个 $\boldsymbol{y}\in\mathbb{R}^n$ 有 $\boldsymbol{y}^{\top}\boldsymbol{x}-f^*(\boldsymbol{y})\le f(\boldsymbol{x})$。

    **第二步（取上确界）**：右端 $f(\boldsymbol{x})$ 与 $\boldsymbol{y}$ 无关，故对 $\boldsymbol{y}$ 取上确界仍不超过 $f(\boldsymbol{x})$，即 $f^{**}(\boldsymbol{x})\le f(\boldsymbol{x})$。

    **结论**：双共轭不超过原函数。$\square$

读法：不等式 $f^{**}\le f$ 不需要凸性；当 $f$ 为适当闭凸函数时 $f^*$ 也适当且等号成立，即 $f^{**}=f$（Fenchel–Moreau 定理），这是强对偶与 Fenchel 对偶的代数来源；例 1 在 $h(x)=\lvert x\rvert$ 与 $f(x)=-\log x$ 上验证了这一等式。

## 3. 拟凸函数

凸函数的下水平集必凸，因为 Jensen 不等式把两个点的函数值压在加权平均之下；若只保留下水平集凸，就得到允许「先降后升」的拟凸函数，它足以描述单调变换下的可行性与分式线性规划。

!!! abstract "定义 3.1（拟凸函数）"
    设 $f$ 为适当函数且 $\operatorname{dom}f$ 为凸集。若对一切 $\alpha\in\mathbb{R}$，下水平集

    $$S_\alpha=\{\boldsymbol{x}\in\operatorname{dom}f\mid f(\boldsymbol{x})\le\alpha\}$$

    都是凸集，则称 $f$ 为**拟凸函数**（quasiconvex function）。若对一切 $\alpha$，上水平集 $\{\boldsymbol{x}\in\operatorname{dom}f\mid f(\boldsymbol{x})\ge\alpha\}$ 都是凸集，则称 $f$ 为**拟凹函数**（quasiconcave function）；既拟凸又拟凹的函数称为**拟线性函数**（quasilinear function）。

凸函数必拟凸但不反之：$\sqrt{\lvert x\rvert}$ 在 $\mathbb{R}$ 上拟凸却非凸；单调函数（如 $x^3$）是拟线性的；分式线性函数 $(a^{\top}\boldsymbol{x}+b)/(c^{\top}\boldsymbol{x}+d)$ 在 $c^{\top}\boldsymbol{x}+d>0$ 上拟线性（$a,c\in\mathbb{R}^n$）。两个拟凸函数之和不一定是拟凸函数（习题 2）。

!!! abstract "定理 3.1（拟凸的类 Jensen 不等式）"
    设 $f$ 为适当函数且 $\operatorname{dom}f$ 为凸集。则 $f$ 拟凸当且仅当对一切 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom}f$ 与 $0\le\theta\le1$ 有

    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}.$$

??? note "证明"
    **要证**：上式对一切 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom}f$ 与 $0\le\theta\le1$ 成立，与定义 3.1 中每个 $S_\alpha$ 都是凸集等价。

    **已知**：定义 3.1；$\operatorname{dom}f$ 是凸集；$f$ 适当，故 $f$ 在 $\operatorname{dom}f$ 上取有限值。

    **第一步（必要性：把 $\boldsymbol{x},\boldsymbol{y}$ 放进同一个下水平集）**：设 $f$ 拟凸，取 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom}f$ 并令 $\alpha=\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}$。由 $f(\boldsymbol{x})\le\alpha$ 与 $f(\boldsymbol{y})\le\alpha$ 得 $\boldsymbol{x},\boldsymbol{y}\in S_\alpha$。

    **第二步（用 $S_\alpha$ 的凸性读出不等式）**：由 $S_\alpha$ 凸得 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in S_\alpha$，按定义即 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\alpha=\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}$。

    **第三步（充分性：任取一个下水平集验证它凸）**：设不等式恒成立，任取 $\alpha$ 与 $\boldsymbol{x},\boldsymbol{y}\in S_\alpha$，则 $\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}\le\alpha$，故 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}\le\alpha$，即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in S_\alpha$；因此每个 $S_\alpha$ 都是凸集，$f$ 拟凸。

    **结论**：下水平集凸与类 Jensen 不等式等价。$\square$

读法与凸性的差别在于：拟凸性只控制下水平集的形状，不控制函数值沿线段的下降速率；它没有凸函数那样的全局仿射下界与二阶判别，但足以保证由下水平集描述的区域凸。

若 $g$ 单调不减，则 $g\circ f$ 的每个下水平集是若干嵌套的 $f$ 的下水平集之并，仍凸，故拟凸性在单调不减变换下保持。

## 4. 对数凸与对数凹函数

概率密度与似然常常取正值，直接在函数值上要求凸或凹未必自然；取对数后凸性恢复，就得到对数凸与对数凹函数。

!!! abstract "定义 4.1（对数凸与对数凹函数）"
    设 $f$ 在凸集 $D$ 上取正值。若 $\log f$ 是凸函数，则称 $f$ 为**对数凸函数**（log-convex function），等价于对一切 $\boldsymbol{x},\boldsymbol{y}\in D$、$0\le\theta\le1$ 有

    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le f(\boldsymbol{x})^{\theta}f(\boldsymbol{y})^{1-\theta}.$$

    若 $\log f$ 是凹函数，则称 $f$ 为**对数凹函数**（log-concave function），等价于上式不等号反向。

取 $f(x)=x^a$（$x>0$）：$a\le0$ 时对数凸、$a\ge0$ 时对数凹；正态密度 $p(t)=\frac{1}{\sqrt{2\pi}\sigma}\mathrm{e}^{-(t-\mu)^2/(2\sigma^2)}$ 的 $\log p$ 是凹二次函数，故 $p$ 对数凹。两个对数凹函数的乘积仍对数凹，两个对数凹函数之和则不一定（例如两个相离较远的正态密度之和）。

!!! abstract "定理 4.1（对数凹的二阶刻画）"
    设 $D\subseteq\mathbb{R}^n$ 为非空开凸集，$f:D\to\mathbb{R}$ 二阶连续可微且 $f>0$。则 $f$ 对数凹当且仅当对一切 $\boldsymbol{x}\in D$ 有

    $$f(\boldsymbol{x})\nabla^2f(\boldsymbol{x})\preceq\nabla f(\boldsymbol{x})\nabla f(\boldsymbol{x})^{\top}.$$

??? note "证明"
    **要证**：$f$ 对数凹，等价于 $f(\boldsymbol{x})\nabla^2f(\boldsymbol{x})\preceq\nabla f(\boldsymbol{x})\nabla f(\boldsymbol{x})^{\top}$ 对一切 $\boldsymbol{x}\in D$ 成立。

    **已知**：$f>0$ 且二阶连续可微；[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 6.1（$-\log f$ 凸当且仅当 $\nabla^2\log f\preceq0$）；链式法则与商法则。

    **第一步（计算 $\log f$ 的一、二阶导数）**：由链式法则与商法则

    $$\nabla\log f=\frac{\nabla f}{f},\qquad \nabla^2\log f=\frac{\nabla^2f}{f}-\frac{\nabla f\nabla f^{\top}}{f^2}.$$

    **第二步（把对数凹写成半负定条件）**：$f$ 对数凹即 $\log f$ 凹，即 $-\log f$ 凸；由已知定理 6.1，这等价于 $\nabla^2\log f\preceq0$，即

    $$\frac{1}{f}\nabla^2f-\frac{1}{f^2}\nabla f\nabla f^{\top}\preceq0.$$

    **第三步（通分并消去正分母）**：上式通分为 $\frac{1}{f^2}\big(f\nabla^2f-\nabla f\nabla f^{\top}\big)\preceq0$；对任意向量 $\boldsymbol{v}$，乘以正数 $1/f^2$ 不改变二次型 $\boldsymbol{v}^{\top}(\cdot)\boldsymbol{v}$ 的符号，故等价于 $f\nabla^2f-\nabla f\nabla f^{\top}\preceq0$，即所要求的不等式。

    **结论**：$f$ 对数凹当且仅当 $f\nabla^2f\preceq\nabla f\nabla f^{\top}$ 处处成立。$\square$

二阶条件把对数凹性化为海瑟矩阵的不等式；一维时它退化为 $ff''\le(f')^2$。对数凹性在概率中特别有用，因为对数凹分布在乘积与边缘化下封闭。

在定理 4.1 的假设下，同一计算还给出对数凸的二阶条件：$\log f$ 凸等价于 $f\nabla^2f\succeq\nabla f\nabla f^{\top}$。

## 5. $K$-凸函数

多目标优化与半定规划要比较向量或矩阵，而不是实数；把标量不等号换成适当锥诱导的广义不等式，凸性的定义就整体搬到向量值函数上。

!!! abstract "定义 5.1（$K$-凸函数）"
    设 $K\subseteq\mathbb{R}^m$ 为适当锥，$\preceq_K$ 为它诱导的广义不等式（[保凸运算与分离超平面](convex-sets-operations.md) 定义 3.1、定义 3.2），$D\subseteq\mathbb{R}^n$ 为非空凸集，$f:D\to\mathbb{R}^m$。若对一切 $\boldsymbol{x},\boldsymbol{y}\in D$ 与 $0\le\theta\le1$ 有

    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\preceq_K\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}),$$

    则称 $f$ 为 **$K$-凸函数**（$K$-convex function）。

取 $K=\mathbb{R}_+^m$ 时，$K$-凸就是每个分量都是普通凸函数。记 $\mathbb{S}^m$ 为 $m\times m$ 对称矩阵空间，$\mathbb{S}_+^m=\{A\in\mathbb{S}^m\mid \boldsymbol{z}^{\top}A\boldsymbol{z}\ge0\ \forall \boldsymbol{z}\in\mathbb{R}^m\}$ 为其半正定锥；取 $K=\mathbb{S}_+^m$ 时得到矩阵值凸性。由定义与适当锥的对偶锥（[保凸运算与分离超平面](convex-sets-operations.md) 定义 4.1）可得：若 $f$ 是 $K$-凸的，则对每个 $\boldsymbol{\lambda}\in K^*$，标量函数 $\boldsymbol{\lambda}^{\top}f$ 是凸函数。矩阵情形的具体判别见例 2。

特别地，对 $K=\mathbb{S}_+^m$ 与 $F:\mathbb{S}^m\to\mathbb{S}^m$，由半正定序的二次型刻画，$F$ 是 $\mathbb{S}_+^m$-凸当且仅当对每个 $\boldsymbol{z}\in\mathbb{R}^m$，标量函数 $X\mapsto\boldsymbol{z}^{\top}F(X)\boldsymbol{z}$ 在 $\mathbb{S}^m$ 上凸。

## 例题

!!! example "例 1（共轭函数与双共轭的计算）"
    求 $f(x)=-\log x$（$x>0$）与 $h(x)=\lvert x\rvert$ 的共轭函数，并验证 $f^*(-e^{-2})=1$ 与 $h^{**}=h$。

??? note "解答"
    **解**：对 $f$，需最大化 $xy+\log x$。若 $y\ge0$，则 $x\to+\infty$ 时该量趋于 $+\infty$，故 $f^*(y)=+\infty$；若 $y<0$，令导数为零得 $x=-1/y$，代入得 $f^*(y)=-1-\log(-y)$。

    取 $y=-e^{-2}$ 时最优点为 $x=e^2$，$f^*(-e^{-2})=-1-\log(e^{-2})=1$。

    对 $h$，若 $\lvert y\rvert\le1$，则 $yx-\lvert x\rvert\le0$ 且 $x=0$ 时取到 $0$；若 $\lvert y\rvert>1$，令 $x$ 沿 $y$ 的符号趋于无穷则该量无上界。故 $h^*(y)=0$（$\lvert y\rvert\le1$），$\lvert y\rvert>1$ 时为 $+\infty$。于是

    $$h^{**}(x)=\sup_{\lvert y\rvert\le1}yx=\lvert x\rvert=h(x),$$

    验证了闭凸函数 $h$ 的双共轭取等。

    对 $f$ 再取共轭：$f^*(y)$ 只在 $y<0$ 有限，故当 $x>0$ 时 $f^{**}(x)=\sup_{y<0}(xy+1+\log(-y))$；令 $u=-y>0$，最大值在 $u=1/x$ 处取到，值为 $-\log x=f(x)$，也验证了 $f^{**}=f$。$\square$

!!! example "例 2（矩阵值 $K$-凸的判别）"
    证明 $F(X)=X^2$ 是 $\mathbb{S}_+^m$-凸函数。

??? note "解答"
    **解**：任取 $X,Y\in\mathbb{S}^m$ 与 $\theta\in[0,1]$。展开得

    $$\theta X^2+(1-\theta)Y^2-\big(\theta X+(1-\theta)Y\big)^2=\theta(1-\theta)(X-Y)^2.$$

    由于 $X-Y$ 对称，$(X-Y)^2\succeq0$，故上式左端 $\succeq0$，即

    $$F(\theta X+(1-\theta)Y)\preceq_{\mathbb{S}_+^m}\theta F(X)+(1-\theta)F(Y).$$

    因此 $F$ 满足定义 5.1，是 $\mathbb{S}_+^m$-凸函数；这里必须按锥序检验，不能把矩阵不等式降成逐个元素的比较。$\square$

## 习题

1. 证明 $f(x)=\sqrt{\lvert x\rvert}$ 在 $\mathbb{R}$ 上拟凸但不是凸函数。
2. 举一对拟凸函数 $f_1,f_2$，使 $f_1+f_2$ 不是拟凸函数，并指出哪个下水平集不凸。
3. 说明正态分布的密度是对数凹的，并证明两个对数凹函数的乘积仍对数凹。

??? note "习题答案"
    **1.** 拟凸：$\alpha\ge0$ 时下水平集 $S_\alpha=\{x\mid\sqrt{\lvert x\rvert}\le\alpha\}=[-\alpha^2,\alpha^2]$，是区间故凸；$\alpha<0$ 时 $S_\alpha=\varnothing$ 也凸，故 $f$ 拟凸。非凸：取 $x=0$、$y=1$，则 $f(x)=0$、$f(y)=1$，而 $f\big(\frac{x+y}{2}\big)=\sqrt{0.5}>0.5=\frac12f(x)+\frac12f(y)$，违背[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.1，故 $f$ 非凸。

    **2.** 取 $f_1(x)=x^3$、$f_2(x)=-x$。二者都单调，故都拟凸（$f_1$ 的下水平集是 $(-\infty,\alpha^{1/3}]$，$f_2$ 的下水平集是 $[-\alpha,+\infty)$，都是区间）。但 $(f_1+f_2)(x)=x^3-x$ 满足 $x^3-x\le0$ 当且仅当 $x\le-1$ 或 $0\le x\le1$，故零下水平集 $(-\infty,-1]\cup[0,1]$ 不是凸集，由定义 3.1 知和不拟凸。

    **3.** 设正态密度 $p(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/(2\sigma^2)}$，则 $\log p(x)=-\frac{(x-\mu)^2}{2\sigma^2}-\log(\sqrt{2\pi}\sigma)$ 是凹二次函数加常数，故 $p$ 对数凹。乘积：$\log(fg)=\log f+\log g$，而两个凹函数之和仍是凹函数，故 $fg$ 对数凹。

## 相关页面

- 概览：[凸函数](convex-functions.md)（三张子页的分工与判定流程）
- 同组：[凸函数的定义与一二阶判据](convex-functions-basics.md)（凸性、上方图与二阶条件）、[Jensen 不等式与保凸运算](convex-functions-operations.md)（上确界与保凸运算）
- 前置：[保凸运算与分离超平面](convex-sets-operations.md)（支撑超平面与广义不等式）
- 后续：[对偶理论](duality.md)（Lagrange 对偶与鞍点）、[最优性条件](optimality.md)（强拟凸与最小值点）
- 本区索引：[最优化](index.md)

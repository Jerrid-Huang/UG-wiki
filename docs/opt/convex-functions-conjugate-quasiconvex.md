# 共轭函数与凸性推广

共轭函数把 $f$ 换成「一族斜率为 $y$ 的直线能把 $f$ 压到多低」的信息，是 Fenchel 对偶、弱对偶与强对偶以及各类对偶算法的语言。要求目标函数凸有时过于苛刻，本页随后给出三种更弱的推广：只要求下水平集凸的拟凸函数、在对数尺度上凸的对数凸函数，以及取值落在锥序中的 $K$-凸函数。

!!! tip "前置与后续"
    前置：[凸函数的定义与一二阶判据](convex-functions-basics.md)的定义 2.1（凸性不等式）与定理 6.1（二阶条件），以及[Jensen 不等式与保凸运算](convex-functions-operations.md)的定理 3.1（逐点上确界保凸）——这三条是本页全部证明的工具。
    后续：[对偶理论](duality.md)用本页的共轭函数写出 Lagrange 对偶函数并给出弱对偶与强对偶，[最优性条件](optimality.md)用拟凸的一阶刻画讨论可行下降方向。

## 1. 共轭函数的定义与几何意义

!!! abstract "定义 1.1（共轭函数）"
    设 $f$ 为适当函数，其**共轭函数**（conjugate function）定义为

    $$f^*(y)=\sup_{x\in\operatorname{dom} f}\big(y^Tx-f(x)\big).$$

    几何上，$f^*(y)$ 是过原点、斜率为 $y$ 的直线与 $f$ 的图像之间最大的垂直距离；等价地，$(y,-1)$ 是 $\operatorname{epi} f$ 在 $(x,f(x))$ 处的支撑超平面的法向，而 $f^*(y)$ 等于该超平面在 $t$ 轴上截距的相反数。

共轭函数的自变量 $y$ 可以看成「斜率」：固定 $y$ 后 $y^Tx-f(x)$ 是 $f$ 与直线的竖直间隙，取上确界就得到这条直线能贴到的最低位置。因此 $f^*$ 记录了 $f$ 的所有支撑超平面，与[保凸运算与分离超平面](convex-sets-operations.md)中的支撑超平面是同一对象。

## 2. 共轭函数恒为闭凸函数

共轭的第一个结构性质与 $f$ 本身是否凸无关：只要 $f$ 适当，$f^*$ 就自动是闭凸函数。这条性质是后文双共轭 $f^{**}=f$ 与对偶理论的基础。

!!! abstract "定理 2.1（共轭函数恒为凸函数）"
    对任意适当函数 $f$（不必是凸函数），$f^*$ 都是闭凸函数。

??? note "证明"
    **要证**：$f^*$ 满足凸性不等式，且 $\operatorname{epi} f^*$ 是闭集。

    **已知**：定义 1.1（$f^*(y)=\sup_{x\in\operatorname{dom} f}\big(y^Tx-f(x)\big)$）；[Jensen 不等式与保凸运算](convex-functions-operations.md)的定理 3.1（逐点上确界保凸）；$f$ 适当，故存在 $x_0$ 使 $f(x_0)<+\infty$；仿射函数的上方图是闭半空间。

    **第一步**（固定 $x$，把 $f^*$ 看成 $y$ 的函数族的上确界）：当 $f(x)<+\infty$ 时映射 $y\mapsto y^Tx-f(x)$ 是仿射函数，既凸又凹；$f(x)=+\infty$ 的项恒等于 $-\infty$，不影响上确界，故只需看 $x\in\operatorname{dom} f$ 这族项。

    **第二步**（上确界保凸，并确认 $f^*$ 不取 $-\infty$）：$f^*$ 是这族仿射函数关于 $y$ 的逐点上确界，由上确界保凸得 $f^*$ 凸；又 $f^*(y)\ge y^Tx_0-f(x_0)>-\infty$，故 $f^*$ 是凸函数而不是恒 $-\infty$。

    **第三步**（闭性写成闭集之交）：每个 $\operatorname{epi}\big(y\mapsto y^Tx-f(x)\big)=\{(y,t)\mid y^Tx-f(x)\le t\}$ 是闭半空间；而 $f^*(y)\le t$ 当且仅当每项 $y^Tx-f(x)\le t$，故 $\operatorname{epi} f^*=\bigcap_{x\in\operatorname{dom} f}\operatorname{epi}\big(y\mapsto y^Tx-f(x)\big)$ 是闭集之交，仍闭。

    **结论**：$f^*$ 是闭凸函数。$\square$

共轭还给出「双共轭」信息：$f^{**}\le f$，且当 $f$ 闭凸时 $f^{**}=f$，这正是 Fenchel 对偶与强对偶的代数来源。具体计算见下面例 1。

## 3. 拟凸函数

许多问题只要求下水平集凸，而不要求函数本身凸——这样的函数在单变量时表现为「先降后升」的任意形状。

!!! abstract "定义 3.1（拟凸函数）"
    设 $\operatorname{dom} f$ 为凸集。若对任意 $\alpha$，下水平集 $S_\alpha=\{x\in\operatorname{dom} f\mid f(x)\le\alpha\}$ 都是凸集，则称 $f$ 为**拟凸函数**（quasiconvex function）。若 $-f$ 拟凸则称 $f$ **拟凹**，既拟凸又拟凹的函数称为**拟线性函数**（quasilinear function）。

凸函数必拟凸，反之不然：$\sqrt{\lvert x\rvert}$ 在 $\mathbb{R}$ 上拟凸却非凸；$\operatorname{ceil}(x)$ 与 $\log x$（$x>0$）是拟线性的；$f(x_1,x_2)=x_1x_2$ 在 $\mathbb{R}^2_{++}$ 上拟凹；分式线性函数 $(a^Tx+b)/(c^Tx+d)$ 在 $\{x\mid c^Tx+d>0\}$ 上拟线性。注意两个拟凸函数之和不一定是拟凸函数（见习题 2）。

!!! abstract "定理 3.1（拟凸的类 Jensen 不等式）"
    设 $\operatorname{dom} f$ 为凸集。则 $f$ 拟凸当且仅当对任意 $x,y\in\operatorname{dom} f$ 与 $0\le\theta\le1$ 有 $f(\theta x+(1-\theta)y)\le\max\{f(x),f(y)\}$。

??? note "证明"
    **要证**：类 Jensen 不等式与「每个下水平集 $S_\alpha$ 都是凸集」等价。

    **已知**：定义 3.1（拟凸指每个 $S_\alpha$ 是凸集）；$\operatorname{dom} f$ 是凸集；$f$ 适当，故 $f>-\infty$，从而 $\alpha=\max\{f(x),f(y)\}$ 有限。

    **第一步**（必要性，把 $x,y$ 塞进同一个下水平集）：设 $f$ 拟凸，取 $x,y$ 与 $\alpha=\max\{f(x),f(y)\}$。由 $f(x)\le\alpha$ 与 $f(y)\le\alpha$ 得 $x,y\in S_\alpha$。

    **第二步**（用 $S_\alpha$ 的凸性读出不等式）：由 $S_\alpha$ 凸得 $\theta x+(1-\theta)y\in S_\alpha$，按 $S_\alpha$ 的定义即 $f(\theta x+(1-\theta)y)\le\alpha=\max\{f(x),f(y)\}$。

    **第三步**（充分性，任取一个下水平集验证它凸）：设不等式恒成立，任取 $\alpha$ 与 $x,y\in S_\alpha$，则 $\max\{f(x),f(y)\}\le\alpha$，故 $f(\theta x+(1-\theta)y)\le\max\{f(x),f(y)\}\le\alpha$，即 $\theta x+(1-\theta)y\in S_\alpha$。

    **结论**：每个 $S_\alpha$ 都是凸集，故 $f$ 拟凸。$\square$

拟凸函数还有一阶刻画：定义在凸集上的可微函数 $f$ 拟凸，当且仅当 $f(y)\le f(x)$ 蕴含 $\nabla f(x)^T(y-x)\le0$，即下降方向落在可行方向之内。

## 4. 对数凸与对数凹函数

!!! abstract "定义 4.1（对数凸与对数凹函数）"
    设正值函数 $f$ 满足 $\log f$ 是凸函数，则称 $f$ 为**对数凸函数**（log-convex function），即对 $0\le\theta\le1$ 有 $f(\theta x+(1-\theta)y)\le f(x)^{\theta}f(y)^{1-\theta}$；若 $\log f$ 是凹函数，则称 $f$ 为**对数凹函数**（log-concave function）。

幂函数 $x^a$ 在 $\mathbb{R}_{++}$ 上，$a\le0$ 时对数凸、$a\ge0$ 时对数凹。正态分布的密度是对数凹的，因为其指数是负的凹二次函数；标准正态分布函数 $\Phi(x)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{x}e^{-u^2/2}\,du$ 也对数凹。对数凹性在概率中特别有用：对数凹函数的乘积仍对数凹，但两个对数凹函数之和不必然对数凹；若 $f(x,y)$ 关于 $(x,y)$ 对数凹，则边缘 $g(x)=\int f(x,y)\,dy$ 对数凹。

!!! abstract "定理 4.1（对数凹的二阶刻画）"
    设 $f$ 在凸集上二阶可微且 $f>0$。则 $f$ 对数凹当且仅当 $f(x)\nabla^2f(x)\preceq\nabla f(x)\nabla f(x)^T$ 对一切 $x\in\operatorname{dom} f$ 成立。

??? note "推导"
    **目标**：把「$\log f$ 凹」的二阶条件 $\nabla^2\log f\preceq0$ 改写成只含 $f$ 及其导数的不等式。

    **已知**：[凸函数的定义与一二阶判据](convex-functions-basics.md)的定理 6.1（$f$ 凸 $\iff$ $\nabla^2f\succeq0$；故 $-\log f$ 凸 $\iff$ $\nabla^2\log f\preceq0$）；$f>0$ 且二阶可微；链式法则与商法则。

    **第一步**（先算 $\log f$ 的一、二阶导）：由链式法则与商法则

    $$\nabla\log f=\frac{\nabla f}{f},\qquad \nabla^2\log f=\frac{\nabla^2f}{f}-\frac{\nabla f\,\nabla f^T}{f^2}.$$

    两项分母不同（$f$ 与 $f^2$），所以不能直接逐项比较，要先通分。

    **第二步**（写成半负定的标准形式）：$\nabla^2\log f\preceq0$ 即 $\frac{1}{f}\nabla^2f-\frac{1}{f^2}\nabla f\nabla f^T\preceq0$，通分得 $\frac{1}{f^2}\big(f\nabla^2f-\nabla f\nabla f^T\big)\preceq0$。

    **第三步**（乘正标量不改变半正定序）：对任意向量 $v$，$v^T\big(\frac{1}{f^2}A\big)v=\frac{1}{f^2}v^TAv$ 与 $v^TAv$ 同号（$\frac{1}{f^2}>0$），故上式等价于 $f\nabla^2f-\nabla f\nabla f^T\preceq0$，即 $f\nabla^2f\preceq\nabla f\nabla f^T$。

    **结论**：$f$ 对数凹当且仅当 $f\nabla^2f\preceq\nabla f\nabla f^T$ 处处成立。$\square$

## 5. $K$-凸函数

把不等号换成锥序，凸性的定义可以整体搬到向量值函数上；这是多目标优化与半定规划的记号基础。

!!! abstract "定义 5.1（K-凸函数）"
    设 $K\subseteq\mathbb{R}^m$ 为真锥。若 $f:\mathbb{R}^n\to\mathbb{R}^m$ 的 $\operatorname{dom} f$ 是凸集，且 $f(\theta x+(1-\theta)y)\preceq_K\theta f(x)+(1-\theta)f(y)$ 对一切 $x,y\in\operatorname{dom} f$、$0\le\theta\le1$ 成立，则称 $f$ 为 **$K$-凸函数**。例：$f(X)=X^2$ 是 $\mathbb{S}^m_+$-凸的——对每个 $z\in\mathbb{R}^m$，$z^TX^2z=\lVert Xz\rVert_2^2$ 关于 $X$ 是凸函数，即 $z^T\big(\theta X+(1-\theta)Y\big)^2z\le\theta z^TX^2z+(1-\theta)z^TY^2z$，因 $z$ 任意便得 $\big(\theta X+(1-\theta)Y\big)^2\preceq\theta X^2+(1-\theta)Y^2$。

## 例题

!!! example "例 1（共轭函数的计算）"
    求 $f(x)=-\log x$（$x>0$）与 $h(x)=\lvert x\rvert$ 的共轭函数，并验证 $f^*\!(-e^{-2})=1$。

??? note "解答"
    对 $f$，被最大化的量是 $xy+\log x$。若 $y\ge0$，$x\to+\infty$ 时它趋于 $+\infty$，故 $f^*(y)=+\infty$；若 $y<0$，令导数为零得 $x=-1/y$，代入得 $f^*(y)=-1-\log(-y)$。

    取 $y=-e^{-2}$ 时最优点为 $x=e^2$，$f^*\!(-e^{-2})=-1-\log(e^{-2})=1$，与直接计算 $-1+2=1$ 一致。

    对 $h$，$yx-\lvert x\rvert\le0$ 且 $x=0$ 时取到 $0$；若 $\lvert y\rvert>1$，令 $x$ 沿 $y$ 的符号趋于无穷则该量无上界。故 $h^*(y)=0$（$\lvert y\rvert\le1$），$\lvert y\rvert>1$ 时为 $+\infty$。$\square$

## 习题

1. 证明 $f(x)=\sqrt{\lvert x\rvert}$ 在 $\mathbb{R}$ 上拟凸但不是凸函数。
2. 举一对拟凸函数 $f_1,f_2$，使 $f_1+f_2$ 不是拟凸函数，并指出哪个下水平集不凸。
3. 说明正态分布的密度是对数凹的，并证明两个对数凹函数的乘积仍对数凹。

??? note "习题答案"
    **1.** 拟凸：$\alpha\ge0$ 时下水平集 $S_\alpha=\{x\mid\sqrt{\lvert x\rvert}\le\alpha\}=[-\alpha^2,\alpha^2]$，是区间故凸；$\alpha<0$ 时 $S_\alpha=\varnothing$ 也凸，故 $f$ 拟凸。非凸：取 $x=0$、$y=1$，则 $f(x)=0$、$f(y)=1$，而 $f\big(\frac{x+y}{2}\big)=\sqrt{0.5}>0.5=\frac12f(x)+\frac12f(y)$，违背[凸函数的定义与一二阶判据](convex-functions-basics.md)的定义 2.1，故 $f$ 非凸。

    **2.** 取 $f_1(x)=x^3$、$f_2(x)=-x$。二者都单调，故都拟凸（$f_1$ 的下水平集是 $(-\infty,\alpha^{1/3}]$，$f_2$ 的下水平集是 $[-\alpha,+\infty)$，都是区间）。但 $(f_1+f_2)(x)=x^3-x$ 满足 $x^3-x\le0$ 当且仅当 $x\le-1$ 或 $0\le x\le1$，故零下水平集 $(-\infty,-1]\cup[0,1]$ 不是凸集，由定义 3.1 知和不拟凸。

    **3.** 设正态密度 $p(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/(2\sigma^2)}$，则 $\log p(x)=-\frac{(x-\mu)^2}{2\sigma^2}-\log(\sqrt{2\pi}\sigma)$ 是凹二次函数加常数，故 $p$ 对数凹。乘积：$\log(fg)=\log f+\log g$，而两个凹函数之和仍是凹函数，故 $fg$ 对数凹。

## 相关页面

- 前置：[凸函数的定义与一二阶判据](convex-functions-basics.md)（凸性不等式、上方图判据、二阶条件）
- 兄弟页：[Jensen 不等式与保凸运算](convex-functions-operations.md)（Jensen、上确界、部分最小化、复合与透视）
- 上级概览：[凸函数](convex-functions.md)（三张子页的分工与判定流程）
- 后续：[对偶理论](duality.md)（Lagrange 对偶与 Fenchel 对偶）、[最优性条件](optimality.md)（可行下降方向）
- 相关：[保凸运算与分离超平面](convex-sets-operations.md)（支撑超平面与共轭的几何解释）
- 本区索引：[最优化](./index.md)

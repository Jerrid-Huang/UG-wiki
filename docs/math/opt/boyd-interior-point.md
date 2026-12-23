# 内点法

内点法把不等式约束转化为可行域内部的无约束问题：对数障碍在边界发散，使迭代点留在严格可行域；参数 $t$ 增大时，障碍问题的解沿中心路径逼近原问题最优解，且对偶间隙为 $m/t$。本页先建立中心路径及其对偶解释，再给出求解障碍问题的牛顿法与外层结构，最后介绍同时更新原始、对偶变量的原始–对偶内点法（primal–dual interior-point method）。

!!! tip "前置与后续"
    前置：严格内点见[凸集](convex-sets.md)，复合保凸与一阶条件见[凸函数](convex-functions.md)，弱对偶与 Lagrange 对偶函数见[对偶理论](duality.md)，无约束子问题的求解见[牛顿法](newton.md)。
    后续：约束问题的另外两条路线见[增广拉格朗日函数法](alm.md)与[交替方向乘子法](admm.md)。

## 1. 障碍函数与中心路径

考虑只含不等式约束的凸问题

$$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ f_0(\boldsymbol{x})\quad\text{s.t.}\quad f_i(\boldsymbol{x})\le0,\quad i=1,\dots,m,$$

其中 $f_0,f_1,\dots,f_m:\mathbb{R}^n\to\mathbb{R}$ 凸且可微，$f^*$ 为其最优值且有限，并假设存在严格可行点 $\bar{\boldsymbol{x}}$（**Slater 条件**）：$f_i(\bar{\boldsymbol{x}})<0$ 对所有 $i$。记 Lagrange 对偶函数

$$g(\boldsymbol{\lambda})=\inf_{\boldsymbol{x}}\left(f_0(\boldsymbol{x})+\sum_{i=1}^{m}\lambda_i f_i(\boldsymbol{x})\right),\qquad \boldsymbol{\lambda}\ge0,$$

对偶问题为 $\max_{\boldsymbol{\lambda}\ge0}g(\boldsymbol{\lambda})$，弱对偶给出 $g(\boldsymbol{\lambda})\le f^*$。

!!! abstract "定义 1.1（对数障碍与障碍问题）"
    在严格可行域上定义**对数障碍**（logarithmic barrier）

    $$\phi(\boldsymbol{x})=-\sum_{i=1}^{m}\log\bigl(-f_i(\boldsymbol{x})\bigr),\qquad \operatorname{dom}\phi=\{\boldsymbol{x}:f_i(\boldsymbol{x})<0,\ i=1,\dots,m\}.$$

    对参数 $t>0$，**障碍问题**为

    $$\min_{\boldsymbol{x}}\ F_t(\boldsymbol{x}):=t f_0(\boldsymbol{x})+\phi(\boldsymbol{x}).$$

    假设 $F_t$ 在 $\operatorname{dom}\phi$ 上有极小点，任取一个记作 $\boldsymbol{x}^*(t)$；所有 $\boldsymbol{x}^*(t)$ 的集合称为**中心路径**（central path）。

由于 $-\log$ 是凸且单调递减的函数、$-f_i$ 是凹函数，$\phi$ 在 $\operatorname{dom}\phi$ 上凸，$F_t$ 也是凸函数。$t$ 控制障碍项的相对权重：$t$ 小的时候解靠近可行域中心，$t$ 增大时障碍项相对变弱，$\boldsymbol{x}^*(t)$ 趋向原问题的最优点；下面把这一趋势量化为对偶间隙。

!!! abstract "定理 1.1（中心路径上的对偶间隙）"
    设 $f_0,f_1,\dots,f_m$ 凸且可微，Slater 条件成立，$f^*$ 有限，$t>0$，$\boldsymbol{x}^*(t)$ 是障碍问题的一个极小点。令

    $$\lambda_i^*(t)=-\frac{1}{t f_i(\boldsymbol{x}^*(t))}>0,\qquad i=1,\dots,m,$$

    并记 $\boldsymbol{\lambda}^*(t)=(\lambda_1^*(t),\dots,\lambda_m^*(t))$。则 $\boldsymbol{\lambda}^*(t)$ 是原问题的对偶可行点，且

    $$f_0(\boldsymbol{x}^*(t))-g\bigl(\boldsymbol{\lambda}^*(t)\bigr)=\frac{m}{t},$$

    从而 $f_0(\boldsymbol{x}^*(t))-f^*\le m/t$。

??? note "证明"
    **要证**：$\boldsymbol{\lambda}^*(t)$ 对偶可行，且 $f_0(\boldsymbol{x}^*(t))-g\bigl(\boldsymbol{\lambda}^*(t)\bigr)=m/t$。

    **已知**：$\boldsymbol{x}^*(t)\in\operatorname{dom}\phi$ 是 $F_t$ 在开集 $\operatorname{dom}\phi$ 上的极小点，故

    $$t\nabla f_0(\boldsymbol{x}^*(t))-\sum_{i=1}^{m}\frac{\nabla f_i(\boldsymbol{x}^*(t))}{f_i(\boldsymbol{x}^*(t))}=\boldsymbol{0};$$

    记 $L(\boldsymbol{x},\boldsymbol{\lambda})=f_0(\boldsymbol{x})+\sum_{i=1}^{m}\lambda_i f_i(\boldsymbol{x})$，$f_0,f_i$ 凸，弱对偶 $g(\boldsymbol{\lambda}^*(t))\le f^*$。

    **第一步（把驻点条件写成乘子形式）**：由 $f_i(\boldsymbol{x}^*(t))<0$ 与 $t>0$ 得 $\lambda_i^*(t)>0$。将驻点等式除以 $t$ 并用 $\lambda_i^*(t)$ 替换，得到

    $$\nabla f_0(\boldsymbol{x}^*(t))+\sum_{i=1}^{m}\lambda_i^*(t)\nabla f_i(\boldsymbol{x}^*(t))=\boldsymbol{0}.$$

    **第二步（求对偶函数值）**：$L(\cdot,\boldsymbol{\lambda}^*(t))$ 是凸函数，且上式说明它在 $\boldsymbol{x}^*(t)$ 处梯度为零，因此 $\boldsymbol{x}^*(t)$ 是其全局最小点。于是

    $$g\bigl(\boldsymbol{\lambda}^*(t)\bigr)=f_0(\boldsymbol{x}^*(t))+\sum_{i=1}^{m}\lambda_i^*(t)f_i(\boldsymbol{x}^*(t)).$$

    **第三步（代入互补关系）**：由 $\lambda_i^*(t)f_i(\boldsymbol{x}^*(t))=-1/t$，右端和式为 $-m/t$，故 $g\bigl(\boldsymbol{\lambda}^*(t)\bigr)=f_0(\boldsymbol{x}^*(t))-m/t$，间隙为 $m/t$。该值有限且 $\boldsymbol{\lambda}^*(t)>\boldsymbol{0}$，故 $\boldsymbol{\lambda}^*(t)$ 对偶可行；再由弱对偶 $g\bigl(\boldsymbol{\lambda}^*(t)\bigr)\le f^*$ 得 $f_0(\boldsymbol{x}^*(t))-f^*\le m/t$。

    **结论**：中心路径上的点自带对偶可行乘子，间隙 $m/t$ 随 $t$ 增大而缩小。$\square$

读法：$t=m/\varepsilon$ 时中心路径上的点已是 $\varepsilon$-最优，因此 $t$ 就是控制精度的参数；剩下的问题是如何对给定的 $t$ 求 $\boldsymbol{x}^*(t)$。

!!! note "注（等式约束）"
    本页只写不等式约束。若问题还含线性等式约束 $A\boldsymbol{x}=\boldsymbol{b}$，在障碍问题中保留该等式；对偶变量增加等式乘子 $\boldsymbol{\nu}$，Lagrange 函数增加 $\boldsymbol{\nu}^{\top}(A\boldsymbol{x}-\boldsymbol{b})$，一阶条件增加 $A^{\top}\boldsymbol{\nu}$，中心路径上的对偶间隙仍为 $m/t$。

## 2. 用牛顿法求障碍问题

对固定的 $t$，$F_t$ 是开集 $\operatorname{dom}\phi$ 上的凸函数；在二阶可微的点上可用带线搜索的牛顿法求解。

!!! abstract "定义 2.1（阻尼牛顿迭代）"
    设 $F_t$ 在 $\boldsymbol{x}$ 处二阶可微且 $\nabla^2F_t(\boldsymbol{x})\succ0$，**牛顿方向**为

    $$\Delta\boldsymbol{x}_{\mathrm{nt}}=-\nabla^2F_t(\boldsymbol{x})^{-1}\nabla F_t(\boldsymbol{x}).$$

    取步长 $\alpha\in(0,1]$，迭代为

    $$\boldsymbol{x}^+=\boldsymbol{x}+\alpha\Delta\boldsymbol{x}_{\mathrm{nt}},$$

    其中 $\alpha$ 由回溯线搜索选取，并要求 $\boldsymbol{x}^+\in\operatorname{dom}\phi$ 且 $F_t(\boldsymbol{x}^+)<F_t(\boldsymbol{x})$。

!!! note "注（障碍的海瑟矩阵）"
    设 $f_0,f_1,\dots,f_m$ 二阶可微，则 $F_t$ 的海瑟矩阵（Hessian）为

    $$\nabla^2F_t(\boldsymbol{x})=t\nabla^2f_0(\boldsymbol{x})+\sum_{i=1}^{m}\left(\frac{\nabla f_i(\boldsymbol{x})\nabla f_i(\boldsymbol{x})^{\top}}{f_i(\boldsymbol{x})^2}-\frac{\nabla^2f_i(\boldsymbol{x})}{f_i(\boldsymbol{x})}\right),$$

    当 $f_i$ 凸且 $f_i(\boldsymbol{x})<0$ 时，括号内两块均半正定，因此障碍项给 $F_t$ 增加非负曲率。

当 $\nabla F_t(\boldsymbol{x})\ne\boldsymbol{0}$ 时 $\nabla F_t(\boldsymbol{x})^{\top}\Delta\boldsymbol{x}_{\mathrm{nt}}<0$，牛顿方向是下降方向；每一步需要解一个 $n\times n$ 线性方程组。障碍问题的局部收敛性与线搜索细节见[牛顿法](newton.md)。实际中不需要把每个子问题解到机器精度：上一轮的 $\boldsymbol{x}^*(t)$ 是下一轮的良好初值，参数放大后只需少量牛顿步。

## 3. 障碍法

定理 1.1 说明，只要 $t\ge m/\varepsilon$，中心路径上的点就是 $\varepsilon$-最优；障碍法（barrier method）把这种参数提升做成外层迭代，每个外层步解一个第 2 节的牛顿子问题。

!!! abstract "定义 3.1（障碍法）"
    取 $t_0>0$、$\mu>1$、$\varepsilon>0$。对 $k=0,1,\dots$，令 $t_k=\mu^k t_0$，并令

    $$\boldsymbol{x}^k=\boldsymbol{x}^*(t_k).$$

    当 $m/t_k\le\varepsilon$ 时停止。计算时第一轮从任一严格可行点出发，后面每轮以上一轮的解为初值，用第 2 节的牛顿法求 $\boldsymbol{x}^*(t_k)$。

!!! abstract "定理 3.1（障碍法的外层轮数）"
    在定理 1.1 的假设下，设 $t_k=\mu^k t_0$、$\boldsymbol{x}^k=\boldsymbol{x}^*(t_k)$，并记

    $$K=\max\left\{0,\left\lceil\frac{\log\bigl(m/(\varepsilon t_0)\bigr)}{\log\mu}\right\rceil\right\}.$$

    则对一切 $k\ge K$ 有 $m/t_k\le\varepsilon$，从而

    $$f_0(\boldsymbol{x}^k)-f^*\le\frac{m}{t_k}\le\varepsilon.$$

??? note "证明"
    **要证**：对一切 $k\ge K$，$t_k\ge m/\varepsilon$，且 $f_0(\boldsymbol{x}^k)-f^*\le\varepsilon$。

    **已知**：$t_k=\mu^k t_0$、$\mu>1$；$K$ 的定义；定理 1.1 的间隙界。

    **第一步（参数提升的等价条件）**：由 $t_k=\mu^k t_0$ 与 $\mu>1$ 得

    $$t_k\ge\frac{m}{\varepsilon}\iff k\log\mu\ge\log\frac{m}{\varepsilon t_0}.$$

    若右端大于 $0$，则 $k\ge K$ 直接给出该不等式；若右端不大于 $0$，则 $K=0$ 且 $t_0\ge m/\varepsilon$，故 $t_k\ge t_0\ge m/\varepsilon$ 仍成立。

    **第二步（代入间隙界）**：由 $\boldsymbol{x}^k=\boldsymbol{x}^*(t_k)$ 与定理 1.1，$f_0(\boldsymbol{x}^k)-f^*\le m/t_k$；再用 $t_k\ge m/\varepsilon$ 得 $m/t_k\le\varepsilon$。

    **结论**：对偶间隙按 $m/t_k=(m/t_0)\mu^{-k}$ 几何缩小，指标 $k=K$ 即可达到精度 $\varepsilon$。$\square$

读法：这一定理只计外层轮数，每轮仍要解一个牛顿子问题；$\mu$ 取大时外层轮数减少，但相邻两个中心路径点相距较远，内层通常需要更多牛顿步。实际中常取 $\mu=10$–$20$，在轮数与每轮代价之间折中；它不影响定理 1.1 给出的 $m/t_k$ 间隙界。

!!! note "注（总牛顿步数）"
    定理 3.1 只计外层轮数，不含每个障碍子问题的内层牛顿步。
    在 $F_t$ 自和谐（self-concordant，三阶方向导数的绝对值不超过二阶方向导数 $3/2$ 次幂的两倍的一类凸函数）的标准复杂度分析中，取 $\mu=1+1/\sqrt{m}$ 并配合内层牛顿估计，可把总牛顿步数压到 $\mathcal{O}(\sqrt{m}\log(1/\varepsilon))$；本页不展开这一估计。

## 4. 原始–对偶内点法

障碍法只优化 $\boldsymbol{x}$，对偶变量 $\boldsymbol{\lambda}^*(t)$ 要等解出 $\boldsymbol{x}^*(t)$ 后由定理 1.1 读出；原始–对偶内点法把两者同时作为未知量，直接求解刻画中心路径的方程。

!!! abstract "定义 4.1（原始–对偶内点法）"
    对 $t>0$，**扰动 KKT 系统**为

    $$\nabla f_0(\boldsymbol{x})+\sum_{i=1}^{m}\lambda_i\nabla f_i(\boldsymbol{x})=\boldsymbol{0},\qquad \lambda_i f_i(\boldsymbol{x})=-\frac{1}{t},\qquad i=1,\dots,m,$$

    并附加 $f_i(\boldsymbol{x})<0$、$\lambda_i>0$；第一组是平稳性条件，第二组把互补松弛（complementary slackness）$\lambda_i f_i(\boldsymbol{x})=0$ 松弛为 $-1/t$。把上述 $n+m$ 个方程的左端按顺序排成残差向量 $\boldsymbol{r}_t(\boldsymbol{x},\boldsymbol{\lambda})\in\mathbb{R}^{n+m}$，记 $\nabla_{(\boldsymbol{x},\boldsymbol{\lambda})}\boldsymbol{r}_t$ 为其雅可比矩阵（Jacobian）；**原始–对偶内点法**每步解

    $$\nabla_{(\boldsymbol{x},\boldsymbol{\lambda})}\boldsymbol{r}_t(\boldsymbol{x},\boldsymbol{\lambda})\begin{pmatrix}\Delta\boldsymbol{x}\\\ \Delta\boldsymbol{\lambda}\end{pmatrix}=-\boldsymbol{r}_t(\boldsymbol{x},\boldsymbol{\lambda}),$$

    再取 $(\boldsymbol{x},\boldsymbol{\lambda})\leftarrow(\boldsymbol{x}+\alpha\Delta\boldsymbol{x},\ \boldsymbol{\lambda}+\alpha\Delta\boldsymbol{\lambda})$，其中 $\alpha\in(0,1]$ 由线搜索选取并保持 $f_i(\boldsymbol{x})<0$、$\lambda_i>0$。

!!! abstract "命题 4.1（扰动系统与中心路径的等价）"
    设 $f_0,f_1,\dots,f_m$ 凸且可微，$t>0$。则 $\boldsymbol{x}$ 是 $F_t$ 的极小点，当且仅当存在 $\boldsymbol{\lambda}$ 使 $(\boldsymbol{x},\boldsymbol{\lambda})$ 满足定义 4.1 的扰动 KKT 系统；此时 $\lambda_i=-1/(t f_i(\boldsymbol{x}))$。

??? note "证明"
    **要证**：$\boldsymbol{x}$ 为 $F_t$ 的极小点与 $(\boldsymbol{x},\boldsymbol{\lambda})$ 满足定义 4.1 的扰动 KKT 系统互为充要条件，且乘子由 $\lambda_i=-1/(t f_i(\boldsymbol{x}))$ 给出。

    **已知**：定义 4.1 的扰动 KKT 系统；$F_t(\boldsymbol{x})=t f_0(\boldsymbol{x})+\phi(\boldsymbol{x})$；当 $\boldsymbol{x}\in\operatorname{dom}\phi$ 时

    $$\nabla F_t(\boldsymbol{x})=t\nabla f_0(\boldsymbol{x})-\sum_{i=1}^{m}\frac{\nabla f_i(\boldsymbol{x})}{f_i(\boldsymbol{x})},$$

    且 $F_t$ 在开集 $\operatorname{dom}\phi$ 上凸。

    **第一步（从系统到极小点）**：设 $(\boldsymbol{x},\boldsymbol{\lambda})$ 满足定义 4.1 的扰动 KKT 系统。由 $\lambda_i f_i(\boldsymbol{x})=-1/t$ 与 $t>0$ 得 $\lambda_i=-1/(t f_i(\boldsymbol{x}))$。将它代入第一组方程再乘以 $t$，得

    $$t\nabla f_0(\boldsymbol{x})-\sum_{i=1}^{m}\frac{\nabla f_i(\boldsymbol{x})}{f_i(\boldsymbol{x})}=\boldsymbol{0},$$

    即 $\nabla F_t(\boldsymbol{x})=\boldsymbol{0}$。由于 $F_t$ 凸且 $\operatorname{dom}\phi$ 为开集，$\boldsymbol{x}$ 是 $F_t$ 的极小点。

    **第二步（从极小点到系统）**：设 $\boldsymbol{x}$ 是 $F_t$ 的极小点，则 $\boldsymbol{x}\in\operatorname{dom}\phi$ 且 $\nabla F_t(\boldsymbol{x})=\boldsymbol{0}$。定义 $\lambda_i=-1/(t f_i(\boldsymbol{x}))>0$，则 $\lambda_i f_i(\boldsymbol{x})=-1/t$；把 $\nabla F_t(\boldsymbol{x})=\boldsymbol{0}$ 除以 $t$ 并用 $\lambda_i$ 代换，即得第一组方程，故 $(\boldsymbol{x},\boldsymbol{\lambda})$ 满足定义 4.1 的扰动 KKT 系统。

    **结论**：中心路径点与其乘子恰好是扰动 KKT 系统的解。$\square$

每步代价是一次 $(n+m)\times(n+m)$ 线性方程组求解。该方法不需要显式构造 $\phi$ 的二阶导数；允许不可行初值的版本还可以在迭代中同时压缩系统残差与目标间隙 $m/t$，这是它在求解器中被广泛使用的原因。

## 例题

!!! example "例 1（一维中心路径与间隙）"
    求 $\min x^2$ s.t. $x\ge1$ 的中心路径与对偶间隙，并取 $t=10^3$ 给出近似精度。

??? note "解答"
    约束写成 $f_1(x)=1-x\le0$，故 $\phi(x)=-\log(x-1)$，障碍问题是 $\min t x^2-\log(x-1)$（$x>1$）。令导数为零得

    $$2t x-\frac{1}{x-1}=0\iff 2t x^2-2t x-1=0,$$

    取 $x>1$ 的根，得

    $$x^*(t)=\frac{1+\sqrt{1+2/t}}{2},\qquad \lambda^*(t)=\frac{1}{t(x^*(t)-1)}=2x^*(t).$$

    由定理 1.1，间隙为 $m/t=1/t$；也可直接算 $g(\lambda^*)=2x^*-x^{*2}$，于是 $f_0(x^*)-g(\lambda^*)=2x^*(x^*-1)=1/t$，与定理 1.1 一致。$t=10^3$ 时 $x^*(t)\approx1.0005$，间隙为 $10^{-3}$。

!!! example "例 2（障碍法的轮数估计）"
    对 $\min -x_1-x_2$ s.t. $x_1\le1,\ x_2\le1$，取 $t_0=1$、$\mu=2$，求中心路径，并用定理 3.1 求使间隙不超过 $10^{-1}$ 的 $K$。

??? note "解答"
    令 $f_i(\boldsymbol{x})=x_i-1\le0$（$i=1,2$），障碍问题为 $\min -t(x_1+x_2)-\log(1-x_1)-\log(1-x_2)$（$x_i<1$）。一阶条件 $-t+1/(1-x_i)=0$ 给出 $x_i^*(t)=1-1/t$（$i=1,2$），故 $m=2$，间隙 $m/t=2/t$。要 $2/t\le0.1$，需要 $t\ge20$。由定理 3.1，

    $$K=\left\lceil\frac{\log 20}{\log2}\right\rceil=5,$$

    此时 $t_5=2^5=32$。直接核对：$f_0(\boldsymbol{x}^5)=-2+2/32=-31/16$，而 $f^*=-2$，所以 $f_0(\boldsymbol{x}^5)-f^*=1/16=0.0625\le0.1$，与定理 3.1 一致。

## 习题

1. 对 $\min x$ s.t. $x\ge1$，求中心路径与 $\boldsymbol{\lambda}^*(t)$，并验证定理 1.1 的间隙公式。
2. 对 $\min x$ s.t. $x\ge0,\ -x\ge0$，说明定义 1.1 的障碍函数为什么无法定义，并指出定理 1.1 的哪条假设失效。

??? note "习题答案"
    **1.** 写成 $f_1(x)=1-x\le0$，障碍问题为 $\min tx-\log(x-1)$。由 $t-1/(x-1)=0$ 得 $x^*(t)=1+1/t$；$\lambda^*(t)=1/(t(x^*(t)-1))=1$。$g(1)=\inf_x[x+(1-x)]=1$，而 $f_0(x^*(t))=1+1/t$，故 $f_0-g=1/t=m/t$。

    **2.** 约束 $f_1(x)=-x\le0$ 与 $f_2(x)=x\le0$ 的公共可行集是 $\{0\}$，不存在满足 $f_i(x)<0$ 的点，故 $\operatorname{dom}\phi$ 为空，障碍函数无法定义。失效的是 Slater 条件；定理 1.1 的其余假设（凸、可微、$f^*$ 有限）均成立，但中心路径为空，间隙界无从谈起。

## 相关页面

- 概览与同栏目：[最优化](index.md)、[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md)、[几何规划与凸松弛](boyd-gp-relaxation.md)
- 前置：[凸集](convex-sets.md)、[凸函数](convex-functions.md)、[对偶理论](duality.md)、[牛顿法](newton.md)
- 对照：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)

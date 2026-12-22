# 非线性规划

线性规划的目标函数与约束都是线性的，可行域是凸集，因此局部最优就是全局最优。目标或约束中一旦出现非线性函数，可行域可能非凸，局部极小点未必是全局极小点，也没有像单纯形法那样统一的通用算法。本页按运筹学的处理路线，先给出数学模型与化归，再建立无约束、等式约束和不等式约束的一阶与二阶最优性条件，最后讨论凸规划与外点罚函数。

!!! tip "前置与后续"
    前置：多元函数微分、梯度与 Hessian 矩阵；线性规划的可行域与影子价格见[线性规划](linear-programming.md)与[对偶理论与敏感性分析](lp-duality.md)；凸集与凸函数见[最优化](../opt/index.md)区的[凸集](../opt/convex-sets.md)与[凸函数](../opt/convex-functions.md)。

    后续：数值算法见[无约束优化方法](unconstrained-optimization.md)与[二次规划与可行方向法](quadratic-programming.md)；更一般的 KKT 与对偶证明见[最优性条件](../opt/optimality.md)和[对偶理论](../opt/duality.md)，约束转化方法见[增广拉格朗日函数法](../opt/alm.md)，多阶段决策见[动态规划](../../cs/algo/dp.md)。

## 1. 基本模型与化归

设决策变量 $X=(x_1,\dots,x_n)^{\mathrm T}\in\mathbb R^n$，非线性规划的标准形式为

$$
\begin{aligned}
\min\quad & f(X)\\
\text{s.t.}\quad & h_i(X)=0,\quad i=1,\dots,m,\\
& g_j(X)\ge 0,\quad j=1,\dots,\ell,
\end{aligned}
$$

其中 $f,h_i,g_j$ 中至少有一个非线性函数。

!!! abstract "定义 1.1（非线性规划）"
    在约束 $h_i(X)=0$、$g_j(X)\ge0$ 下求 $\min f(X)$；若 $f,h_i,g_j$ 中至少有一个是非线性函数，则称该问题为非线性规划。

化归时只需考虑极小化，因为 $\max f=-\min(-f)$；约束 $u\le0$ 两端乘 $-1$ 化为 $-u\ge0$；等式约束也可拆成 $h_i\ge0$ 与 $-h_i\ge0$ 两条不等式，但两者的梯度互为相反数，后续判断 KKT 的正则性时仍应保留等式形式，避免人为制造线性相关。

与线性规划不同，非线性规划的局部极小点未必是全局极小点。若某可行点不是极小点，就应存在一个“沿它能走且函数下降”的方向；这正是下面一阶条件的出发点。

## 2. 无约束问题的最优性条件

先看 $\min_{X\in R}f(X)$，其中 $R\subseteq\mathbb R^n$ 为开集。若存在 $\varepsilon>0$，使 $\|X-X^*\|<\varepsilon$ 且 $X\in R$ 时总有 $f(X)\ge f(X^*)$，则称 $X^*$ 为局部极小点；把邻域换成整个 $R$ 则为全局极小点；对 $X\ne X^*$ 严格成立时冠以“严格”二字。

!!! abstract "定理 2.1（一阶必要条件）"
    设 $f$ 在开集 $R\subseteq\mathbb R^n$ 上连续可微。若 $X^*\in R$ 是 $f$ 的局部极小点，则 $\nabla f(X^*)=0$。

??? note "证明"
    **要证**：局部极小点满足 $\nabla f(X^*)=0$。
    **已知**：(1) $f$ 在 $R$ 上连续可微；(2) $X^*$ 是局部极小点，即存在 $\varepsilon>0$，使 $\|X-X^*\|<\varepsilon$ 且 $X\in R$ 时 $f(X)\ge f(X^*)$。

    **第一步**（固定非零方向 $D$，沿射线化为一元问题）。取 $D\ne0$，当 $0<t<\varepsilon/\|D\|$ 时 $X^*+tD\in R$ 且 $f(X^*+tD)\ge f(X^*)$，故差商 $\dfrac{f(X^*+tD)-f(X^*)}{t}\ge0$。

    **第二步**（令 $t\to0^+$，再把 $D$ 换成 $-D$）。由连续性，第一步令 $t\to0^+$ 得 $\nabla f(X^*)^{\mathrm T}D\ge0$；把 $D$ 换成 $-D$ 得 $\nabla f(X^*)^{\mathrm T}D\le0$，故 $\nabla f(X^*)^{\mathrm T}D=0$。

    **第三步**（$D$ 任意推出梯度为零）。取 $D$ 为第 $j$ 个标准基向量 $e_j$，得 $\partial f/\partial x_j(X^*)=0$，令 $j=1,\dots,n$ 即得 $\nabla f(X^*)=0$。

    **结论**：局部极小点必为驻点。$\square$

!!! abstract "定理 2.2（二阶必要条件）"
    设 $f$ 在开集 $R$ 上二阶连续可微，$X^*$ 是局部极小点，则 Hessian 矩阵 $H(X^*)=\nabla^2f(X^*)$ 半正定，即 $D^{\mathrm T}H(X^*)D\ge0$ 对一切 $D\in\mathbb R^n$ 成立。

??? note "证明"
    **要证**：局部极小点处的 Hessian 矩阵半正定。
    **已知**：(1) $f$ 二阶连续可微；(2) $X^*$ 局部极小；(3) 由定理 2.1，$\nabla f(X^*)=0$。

    **第一步**（沿任一非零方向看差商）。固定 $D\ne0$，令 $\varphi(t)=f(X^*+tD)$。当 $|t|$ 充分小时 $\varphi(t)\ge\varphi(0)$。

    **第二步**（二阶泰勒展开后取极限）。$\varphi(t)=\varphi(0)+\frac12t^2D^{\mathrm T}H(X^*)D+o(t^2)$；两边减去 $\varphi(0)$、除以 $t^2$ 并令 $t\to0$，得 $D^{\mathrm T}H(X^*)D\ge0$。

    **结论**：$H(X^*)$ 半正定。$\square$

!!! abstract "定理 2.3（二阶充分条件）"
    设 $f$ 在开集 $R$ 上二阶连续可微，$X^*\in R$，$\nabla f(X^*)=0$，且 $H(X^*)$ 正定。则 $X^*$ 是严格局部极小点。

??? note "证明"
    **要证**：在 $\nabla f(X^*)=0$ 且 $H(X^*)$ 正定时，存在 $\delta>0$ 使 $0<\|D\|<\delta$ 时 $f(X^*+D)>f(X^*)$。
    **已知**：(1) $f$ 二阶连续可微；(2) $\nabla f(X^*)=0$；(3) $H(X^*)$ 正定，记其最小特征值为 $\lambda>0$。

    **第一步**（二阶泰勒展开）。对充分小的 $D$，存在 $\theta\in(0,1)$，使 $f(X^*+D)=f(X^*)+\frac12D^{\mathrm T}H(X^*+\theta D)D$；一阶项因 $\nabla f(X^*)=0$ 消失。

    **第二步**（正定性在邻域内保持一致）。由 $H$ 的连续性与 $H(X^*)$ 的最小特征值为 $\lambda$，存在 $\delta>0$，使 $\|D\|<\delta$ 时 $H(X^*+\theta D)$ 的最小特征值不小于 $\lambda/2$，故 $f(X^*+D)-f(X^*)\ge\frac{\lambda}{4}\|D\|^2>0$。

    **结论**：$X^*$ 是严格局部极小点。$\square$

二阶充分条件中的正定不能减弱为半正定：$f(x)=x^4$ 在 $0$ 处 $f''(0)=0$，仍是严格局部极小点。定理 2.1 与 2.3 合起来说明：先解 $\nabla f=0$ 找驻点，再用 $H$ 的正定性筛选，这是无约束求解的基本流程。

## 3. 等式约束与拉格朗日乘子

考虑等式约束问题

$$
(P)\qquad \min f(X)\quad \text{s.t.}\quad h_i(X)=0,\quad i=1,\dots,m,
$$

其中 $f,h_i$ 连续可微。在约束曲面上，梯度可以沿曲面的法向被约束“抵消”，所以不能直接要求 $\nabla f(X^*)=0$。引入拉格朗日函数 $L(X,\lambda)=f(X)-\sum_{i=1}^m\lambda_i h_i(X)$ 与乘子 $\lambda$，把梯度条件修正为 $\nabla_xL=0$。

!!! abstract "定理 3.1（等式约束的一阶必要条件）"
    设 $f,h_i$ 在 $X^*$ 附近连续可微，$X^*$ 是 $(P)$ 的局部极小点，且约束矩阵 $h_x(X^*)=(\partial h_i/\partial x_j)$ 行满秩（$m\le n$）。则存在 $\lambda^*=(\lambda_1^*,\dots,\lambda_m^*)$，使 $\nabla f(X^*)-\sum_{i=1}^m\lambda_i^*\nabla h_i(X^*)=0$ 且 $h_i(X^*)=0$。

??? note "证明"
    **要证**：行满秩时存在 $\lambda^*$，使 $\nabla f(X^*)=\sum_{i=1}^m\lambda_i^*\nabla h_i(X^*)$。
    **已知**：(1) $f,h_i$ 连续可微；(2) $X^*$ 是 $(P)$ 的局部极小点；(3) $h_x(X^*)$ 行满秩。

    **第一步**（把约束解成图）。行满秩意味着可在 $h_x(X^*)$ 中取出 $m\times m$ 可逆子块 $h_u$。由隐函数定理，在 $X^*$ 附近可用其余 $n-m$ 个变量 $y$ 可微地解出 $u=u(y)$，使 $h(y,u(y))=0$。

    **第二步**（化为无约束极值）。令 $\phi(y)=f(y,u(y))$。由于 $X^*$ 是 $(P)$ 的局部极小点，$y^*$ 是 $\phi$ 的无约束局部极小点，故 $\phi_y(y^*)=0$，即 $f_y+f_uu_y=0$。

    **第三步**（对约束恒等式求导并消去 $u_y$）。由 $h_y+h_uu_y=0$ 得 $u_y=-h_u^{-1}h_y$，代入第二步得 $f_y-f_uh_u^{-1}h_y=0$。令行向量 $\lambda^*=f_uh_u^{-1}$，则 $f_y=\lambda^*h_y$ 且 $f_u=\lambda^*h_u$，合并即 $f_x=\lambda^*h_x$，按分量写就是所需的梯度等式。

    **结论**：存在 $\lambda^*$ 使 $\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)$。$\square$

!!! abstract "定理 3.2（等式约束的二阶充分条件）"
    设 $f,h_i$ 二阶连续可微，$X^*$ 满足定理 3.1 的拉格朗日条件，乘子为 $\lambda^*$。若对一切满足 $h_x(X^*)D=0$ 的非零 $D\in\mathbb R^n$ 有 $D^{\mathrm T}L_{xx}(X^*,\lambda^*)D>0$，其中 $L_{xx}=\nabla^2f-\sum_i\lambda_i^*\nabla^2h_i$，则 $X^*$ 是 $(P)$ 的严格局部极小点。

??? note "证明"
    **要证**：在上述切空间二阶条件成立时，存在 $\delta>0$，对一切可行且 $0<\|X-X^*\|<\delta$ 的 $X$ 有 $f(X)>f(X^*)$。
    **已知**：(1) $f,h_i$ 二阶连续可微；(2) $X^*$ 与 $\lambda^*$ 满足拉格朗日条件；(3) $D^{\mathrm T}L_{xx}(X^*,\lambda^*)D>0$ 对所有非零 $D$ 且 $h_x(X^*)D=0$ 成立。

    **第一步**（用乘子把目标换成拉格朗日函数）。可行点满足 $h(X)=h(X^*)=0$，故 $f(X)-f(X^*)=L(X,\lambda^*)-L(X^*,\lambda^*)$。由 $L_x(X^*,\lambda^*)=0$，二阶泰勒展开给出 $f(X)-f(X^*)=\frac12(X-X^*)^{\mathrm T}L_{xx}(\xi,\lambda^*)(X-X^*)$，其中 $\xi$ 在线段 $(X^*,X)$ 上。

    **第二步**（反设存在不优于 $X^*$ 的可行序列）。若不然，取可行 $X_k\to X^*$、$X_k\ne X^*$ 使 $f(X_k)\le f(X^*)$。记 $\Delta_k=X_k-X^*$、$D_k=\Delta_k/\|\Delta_k\|$；有界性使子列（仍记为 $D_k$）收敛到某个单位向量 $D$。

    **第三步**（方向落在切空间，二阶项为正导致矛盾）。由 $h(X_k)=h(X^*)$ 及泰勒公式得 $h_x(X^*)\Delta_k=o(\|\Delta_k\|)$，除以 $\|\Delta_k\|$ 后令 $k\to\infty$ 得 $h_x(X^*)D=0$。由假设与 $L_{xx}$ 的连续性，充分大时 $\Delta_k^{\mathrm T}L_{xx}(\xi_k,\lambda^*)\Delta_k>0$，与 $f(X_k)\le f(X^*)$ 矛盾。

    **结论**：$X^*$ 是 $(P)$ 的严格局部极小点。$\square$

!!! abstract "命题 3.3（乘子的影子价格解释）"
    对单约束问题 $\min\{f(X):h_1(X)=\alpha\}$，记最优值为 $F(\alpha)$。若最优解 $X(\alpha)$ 与乘子 $\lambda(\alpha)$ 在 $\alpha$ 附近可微，则 $F'(\alpha)=\lambda(\alpha)$。

??? note "证明"
    **要证**：最优值对约束右端的导数等于拉格朗日乘子。
    **已知**：(1) $X(\alpha)$、$\lambda(\alpha)$ 可微且满足 $\nabla f(X(\alpha))=\lambda(\alpha)\nabla h_1(X(\alpha))$（定理 3.1）；(2) $h_1(X(\alpha))=\alpha$；(3) $F(\alpha)=f(X(\alpha))$。

    **第一步**（对约束恒等式求导）。由 $h_1(X(\alpha))=\alpha$ 对 $\alpha$ 求导得 $\nabla h_1(X(\alpha))^{\mathrm T}X'(\alpha)=1$。

    **第二步**（链式求导并代入一阶条件）。$F'(\alpha)=\nabla f(X(\alpha))^{\mathrm T}X'(\alpha)=\lambda(\alpha)\nabla h_1(X(\alpha))^{\mathrm T}X'(\alpha)=\lambda(\alpha)$。

    **结论**：$F'(\alpha)=\lambda(\alpha)$。$\square$

乘子的经济含义由此清楚：$\lambda$ 是约束右端每增加一个单位带来的目标值边际变化，即资源的影子价格，与[线性规划的对偶理论](lp-duality.md)中的对偶变量一致。

## 4. 可行方向与 KKT 条件

现在回到含不等式约束的问题

$$
(P)\qquad \min f(X)\quad \text{s.t.}\quad h_i(X)=0,\ i=1,\dots,m;\quad g_j(X)\ge0,\ j=1,\dots,\ell.
$$

若 $g_j(X^{(0)})=0$，称约束 $j$ 在 $X^{(0)}$ 处起作用（有效），记 $J(X^{(0)})=\{j:g_j(X^{(0)})=0\}$；若 $g_j(X^{(0)})>0$ 则称其不起作用。等式约束对每个可行点都起作用。

对可行点 $X^{(0)}$，方向 $D$ 称为可行方向，若存在 $\lambda_0>0$，使 $X^{(0)}+\lambda D$ 对一切 $\lambda\in[0,\lambda_0]$ 可行；若 $\nabla f(X^{(0)})^{\mathrm T}D<0$，则称 $D$ 为下降方向（因 $f(X^{(0)}+\lambda D)=f(X^{(0)})+\lambda\nabla f^{\mathrm T}D+o(\lambda)$）。两者兼具时称为可行下降方向。极小点处不存在可行下降方向，这是下面 KKT 条件的几何内核。

一阶近似给出可行方向的必要条件：对起作用约束作泰勒展开得 $\nabla h_i(X^{(0)})^{\mathrm T}D=0$ 与 $\nabla g_j(X^{(0)})^{\mathrm T}D\ge0$（$j\in J$）。反过来，对起作用的不等式约束若严格大于零，由连续性，充分小步长仍可行；等式约束则需沿约束曲面修正，正则性条件正是为此服务。若起作用约束的梯度线性无关，则称该点为**正则点**。

!!! abstract "定理 4.1（KKT 必要条件）"
    设 $f,h_i,g_j$ 在 $X^*$ 附近连续可微，$X^*$ 是 $(P)$ 的局部极小点，且所有起作用约束的梯度 $\nabla h_i(X^*)$ 与 $\nabla g_j(X^*)$（$j\in J(X^*)$）线性无关。则存在 $\lambda^*\in\mathbb R^m$ 与 $\mu^*\in\mathbb R^\ell$，使 $\nabla f(X^*)-\sum_{i=1}^m\lambda_i^*\nabla h_i(X^*)-\sum_{j=1}^\ell\mu_j^*\nabla g_j(X^*)=0$，并满足 $h_i(X^*)=0$、$g_j(X^*)\ge0$、$\mu_j^*\ge0$ 与互补松弛 $\mu_j^*g_j(X^*)=0$。

??? note "证明"
    **要证**：正则点处存在满足一阶梯度等式、非负性与互补松弛的乘子。
    **已知**：(1) $f,h_i,g_j$ 连续可微；(2) $X^*$ 局部极小；(3) 起作用约束梯度线性无关；(4) $J=J(X^*)$。

    **第一步**（写出线性化可行方向锥）。令 $T=\{D:\nabla h_i(X^*)^{\mathrm T}D=0\ (i=1,\dots,m),\ \nabla g_j(X^*)^{\mathrm T}D\ge0\ (j\in J)\}$。由正则性，$T$ 中每个方向都有可行曲线 $X(t)=X^*+tD+o(t)$（$t>0$ 充分小）。

    **第二步**（局部极小排除下降的切向）。沿此曲线 $f(X(t))\ge f(X^*)$，故 $0\le\frac{\mathrm d}{\mathrm dt}f(X(t))\big|_{t=0}=\nabla f(X^*)^{\mathrm T}D$。于是 $\nabla f(X^*)$ 属于 $T$ 的极锥：对所有 $D\in T$ 有 $\nabla f(X^*)^{\mathrm T}D\ge0$。

    **第三步**（Farkas 引理给出非负组合）。有限维 Farkas 引理指出：$\nabla f(X^*)^{\mathrm T}D\ge0$ 对所有 $D\in T$ 成立，当且仅当 $\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)+\sum_{j\in J}\mu_j^*\nabla g_j(X^*)$，其中 $\mu_j^*\ge0$ 而 $\lambda_i^*$ 无符号限制。对 $j\notin J$ 取 $\mu_j^*=0$，即得全部约束上的等式与互补松弛。

    **结论**：三组 KKT 条件成立。$\square$

KKT 条件（Kuhn–Tucker 条件，也称 K-T 条件）是确定最优点的一阶必要条件；满足它的可行点称为 KKT 点。一般问题中 KKT 条件不是充分条件，极小点也不一定满足它（正则性失效时尤其如此）；但当问题是凸规划时，它恰好变成充分条件，见定理 5.2。由可行方向还能构造可行方向法：在可行点求可行下降方向，沿该方向做保持可行的线搜索；罚函数法则放松可行性要求，用无约束方法处理约束。

## 5. 凸规划与罚函数

若标准型中 $f$ 是凸函数、$h_i$ 是仿射函数、$g_j$ 是凹函数（等价于 $-g_j$ 凸），则可行域是凸集，问题称为凸规划。线性规划是凸规划的特例；凸规划中局部最优就是全局最优，KKT 条件也升级为充分条件。

!!! abstract "定理 5.1（凸规划的局部最优即全局最优）"
    设 $f$ 在凸可行域 $R$ 上凸。若 $X^*\in R$ 是 $f$ 在 $R$ 上的局部极小点，则 $X^*$ 是全局极小点。

??? note "证明"
    **要证**：对一切 $X\in R$ 有 $f(X)\ge f(X^*)$。
    **已知**：(1) $R$ 凸；(2) $f$ 凸；(3) 存在 $\varepsilon>0$，使 $X\in R$ 且 $\|X-X^*\|<\varepsilon$ 时 $f(X)\ge f(X^*)$。

    **第一步**（反设存在更优点）。若存在 $Y\in R$ 使 $f(Y)<f(X^*)$，对 $0<t<1$ 令 $X_t=(1-t)X^*+tY$；由 $R$ 凸，$X_t\in R$。

    **第二步**（凸性给严格下降，与局部性矛盾）。由凸性 $f(X_t)\le(1-t)f(X^*)+tf(Y)<f(X^*)$。当 $t\to0^+$ 时 $X_t\to X^*$，最终落入 $X^*$ 的邻域，与局部极小矛盾。

    **结论**：$X^*$ 是全局极小点。$\square$

!!! abstract "定理 5.2（凸规划中 KKT 条件的充分性）"
    设凸规划中 $f,h_i,g_j$ 连续可微，$f$ 凸、$h_i$ 仿射、$g_j$ 凹。若可行点 $X^*$ 与乘子 $\lambda^*$、$\mu^*\ge0$ 满足定理 4.1 的 KKT 条件，则 $X^*$ 是全局极小点。

??? note "证明"
    **要证**：任意可行 $X$ 满足 $f(X)\ge f(X^*)$。
    **已知**：(1) $f$ 凸，$h_i$ 仿射，$g_j$ 凹；(2) $X^*$ 可行且满足 KKT；(3) $X$ 可行。

    **第一步**（用凸性线性化目标）。$f(X)\ge f(X^*)+\nabla f(X^*)^{\mathrm T}(X-X^*)$。

    **第二步**（用 KKT 把目标梯度换成约束梯度）。由 KKT，$\nabla f(X^*)^{\mathrm T}(X-X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)^{\mathrm T}(X-X^*)+\sum_j\mu_j^*\nabla g_j(X^*)^{\mathrm T}(X-X^*)$。由仿射性，$\nabla h_i(X^*)^{\mathrm T}(X-X^*)=h_i(X)-h_i(X^*)=0$。

    **第三步**（用凹性给非负贡献）。由 $g_j$ 凹，$\nabla g_j(X^*)^{\mathrm T}(X-X^*)\ge g_j(X)-g_j(X^*)=g_j(X)\ge0$；又 $\mu_j^*\ge0$，故第二项非负。未起作用约束的乘子为零，同样不影响结论。

    **结论**：$f(X)\ge f(X^*)$，$X^*$ 为全局极小点。$\square$

凸规划之外，常把约束问题化为无约束问题。取外点罚函数

$$
P_\sigma(X)=f(X)+\sigma\Phi(X),\qquad \Phi(X)=\sum_{i=1}^m h_i(X)^2+\sum_{j=1}^\ell\bigl[\max\{0,-g_j(X)\}\bigr]^2,
$$

其中 $\sigma>0$ 为罚参数，$\Phi(X)\ge0$ 且 $\Phi(X)=0$ 当且仅当 $X$ 可行。算法取 $\sigma_k\to+\infty$，依次求解 $\min P_{\sigma_k}(X)$，属于序列无约束极小化（SUMT）；由于迭代点通常从可行域外逼近边界，故称外点法。

!!! abstract "定理 5.3（外点罚函数的收敛性）"
    设 $f,h_i,g_j$ 连续，$\sigma_k\to+\infty$，$X^k$ 是 $\min P_{\sigma_k}$ 的全局极小点，且 $\{X^k\}$ 有界。则 $\{X^k\}$ 的任一聚点都是原问题的全局最优解，且 $P_{\sigma_k}(X^k)\to f^*$。

??? note "证明"
    **要证**：任一聚点 $X^*$ 可行且达到原问题最优值 $f^*$，且 $P_{\sigma_k}(X^k)\to f^*$。
    **已知**：(1) $f,h_i,g_j$ 连续；(2) $\sigma_k\to+\infty$；(3) $X^k$ 全局极小化 $P_{\sigma_k}$；(4) $\{X^k\}$ 有界；(5) 原问题最优值为 $f^*$，取可行点 $Y$ 使 $f(Y)=f^*$。

    **第一步**（最优值比较给违反量上界）。由 $X^k$ 的最优性，$f(X^k)+\sigma_k\Phi(X^k)=P_{\sigma_k}(X^k)\le P_{\sigma_k}(Y)=f^*$，故 $0\le\Phi(X^k)\le(f^*-f(X^k))/\sigma_k$。有界性与连续性给出 $f(X^k)\ge M$，于是 $\Phi(X^k)\le(f^*-M)/\sigma_k\to0$。

    **第二步**（聚点可行）。取子列 $X^{k_j}\to X^*$，由 $\Phi$ 连续得 $\Phi(X^*)=0$，即 $X^*$ 满足全部约束。

    **第三步**（聚点达到最优值）。由第一步 $f(X^{k_j})\le f^*$，令 $j\to\infty$ 得 $f(X^*)\le f^*$；而 $X^*$ 可行给 $f(X^*)\ge f^*$，故 $f(X^*)=f^*$。进一步，任一子列都有再子列使 $f(X^k)\to f^*$，且 $f(X^k)\le P_{\sigma_k}(X^k)\le f^*$，夹逼得 $P_{\sigma_k}(X^k)\to f^*$。

    **结论**：任一聚点为全局最优解，罚函数最优值收敛到 $f^*$。$\square$

罚函数法的优点是只需无约束极小化，缺点是 $\sigma$ 很大时矩阵病态；改进方向是把乘子也迭代起来，即增广拉格朗日函数法（见[增广拉格朗日函数法](../opt/alm.md)）。

## 例题

!!! example "例 1.1（营业计划的非线性化归）"
    某公司经营甲、乙两种产品，单件售价分别为 $30$ 元与 $450$ 元；甲产品每件占服务时间 $0.5$ 小时，乙产品每件的平均服务时间为 $2+0.25x_2$ 小时（$x_2$ 为乙产品件数）。总服务时间不超过 $800$ 小时，求营业额最大的营业计划，并写成标准型。

??? note "解答"
    设 $x_1,x_2\ge0$ 为两种产品的件数，营业额为 $30x_1+450x_2$。服务时间约束为 $0.5x_1+(2+0.25x_2)x_2\le800$，即 $0.5x_1+2x_2+0.25x_2^2\le800$。

    化为标准型：目标改为极小化并把约束写成“$\ge$”形式，得 $\min\,-30x_1-450x_2$，$g_1=800-0.5x_1-2x_2-0.25x_2^2\ge0$，$g_2=x_1\ge0$，$g_3=x_2\ge0$。约束含二次项，故为非线性规划。

!!! example "例 2.1（驻点的分类）"
    求 $f(x_1,x_2)=x_1^3-3x_1+x_2^2$ 的驻点，并用二阶条件判断其类型。

??? note "解答"
    令 $\nabla f=(3x_1^2-3,\,2x_2)^{\mathrm T}=0$，得驻点 $(1,0)$ 与 $(-1,0)$。Hessian 矩阵为

    $$
    H(X)=\begin{pmatrix}6x_1&0\\0&2\end{pmatrix}.
    $$

    在 $(1,0)$ 处 $H=\operatorname{diag}(6,2)$ 正定，故它是严格局部极小点。在 $(-1,0)$ 处 $H=\operatorname{diag}(-6,2)$ 不定，二阶必要条件不满足，故不是极小点（是鞍点）。又 $x_1\to-\infty$ 时 $f(x_1,0)=x_1^3-3x_1\to-\infty$，故无全局极小点，可见局部极小不等于全局最优。

!!! example "例 3.1（用 KKT 条件求解凸规划）"
    求解 $\min f(X)=x_1^2+x_2^2$，约束为 $g_1(X)=x_1+x_2-2\ge0$。

??? note "解答"
    目标是凸函数、约束是仿射函数，故为凸规划；由定理 5.2，满足 KKT 条件的可行点就是全局最优解。KKT 条件为

    $$
    2x_1-\mu_1=0,\qquad 2x_2-\mu_1=0,\qquad \mu_1\ge0,\qquad x_1+x_2-2\ge0,\qquad \mu_1(x_1+x_2-2)=0.
    $$

    若约束不起作用（$\mu_1=0$），则 $x_1=x_2=0$，不可行；故约束起作用，$x_1=x_2$ 且 $x_1+x_2=2$，得 $x_1^*=x_2^*=1$、$\mu_1^*=2>0$，满足全部条件。因此 $(1,1)$ 是全局最优解，最优值为 $2$。

## 习题

**习题 1.** 用拉格朗日乘子法求 $\min\,-x_1x_2$，约束为 $x_1+x_2=2$，验证乘子并检查二阶条件。

**习题 2.** 求凸规划 $\min\,(x_1-1)^2+(x_2-2)^2$，约束为 $x_1+x_2\le1$ 的最优解与 KKT 乘子。

**习题 3.** 对 $\min x^2$、约束 $x\ge1$，写出外点罚函数 $P_\sigma(x)=x^2+\sigma[\max\{0,1-x\}]^2$ 的极小点 $x_\sigma$，并验证 $x_\sigma\to1$。

??? note "习题答案"
    **习题 1**：拉格朗日函数 $L=-x_1x_2-\lambda(x_1+x_2-2)$，$\nabla_xL=0$ 给出 $x_2+\lambda=0$、$x_1+\lambda=0$，结合约束得 $x_1^*=x_2^*=1$、$\lambda^*=-1$。消去 $x_2=2-x_1$ 得 $f=(x_1-1)^2-1\ge-1$，故这是全局最优值。$L_{xx}=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$ 不定，但对切空间中的 $D=(1,-1)$ 有 $D^{\mathrm T}L_{xx}D=2>0$，符合定理 3.2；这说明二阶条件必须限制在切空间上。

    **习题 2**：令 $g=1-x_1-x_2\ge0$。KKT 为 $2(x_1-1)+\mu=0$、$2(x_2-2)+\mu=0$、$\mu(1-x_1-x_2)=0$。解得 $x_2=x_1+1$；由约束起作用得 $x_1^*=0$、$x_2^*=1$、$\mu^*=2>0$。凸规划满足 KKT，故 $(0,1)$ 是全局最优解，最优值为 $2$。

    **习题 3**：$x\ge1$ 时 $P_\sigma=x^2\ge1$，在 $x=1$ 取最小值 $1$；$x<1$ 时令 $P_\sigma'=2x+2\sigma(x-1)=0$，得 $x_\sigma=\sigma/(1+\sigma)$，且 $P_\sigma(x_\sigma)=\sigma/(1+\sigma)<1$。故全局极小点为 $x_\sigma=\sigma/(1+\sigma)$，当 $\sigma\to\infty$ 时 $x_\sigma\to1$，$P_\sigma(x_\sigma)\to1=f^*$，且 $x_\sigma<1$ 从可行域外逼近边界，符合外点法的特点。

## 相关页面

- [最优化](../opt/index.md)：凸优化全景，含凸集、凸函数、对偶与算法。
- [最优性条件](../opt/optimality.md)：KKT 条件与二阶条件的严格推导。
- [凸函数](../opt/convex-functions.md)：凸性判别、共轭与拟凸函数。
- [对偶理论](../opt/duality.md)：拉格朗日对偶与影子价格。
- [增广拉格朗日函数法](../opt/alm.md)：罚函数的乘子改进。
- [动态规划](../../cs/algo/dp.md)：多阶段决策的另一种最优性原理。
- [无约束优化方法](unconstrained-optimization.md)：一维搜索、梯度法、共轭梯度与拟 Newton 法。
- [二次规划与可行方向法](quadratic-programming.md)：二次规划的 KKT 线性化与 Zoutendijk 可行方向法。
- [运筹学总览](index.md)：本区全部知识点与阅读顺序。

# 非线性规划

目标或约束中一旦出现非线性函数，就得到非线性规划（nonlinear programming, NLP）：可行域可能非凸，局部极小未必是全局极小，也不存在像单纯形法那样的统一算法。本页先给出模型与化归，再建立无约束、等式约束和不等式约束的最优性条件，最后讨论凸规划与外点罚函数。结论形态是局部/全局最优解与一阶最优性条件给出的候选点；适用边界取决于可微性、约束规格与凸性。

!!! tip "前置与后续"
    前置：多元函数微分、梯度与 Hessian；[线性规划](linear-programming.md) 的可行域与[对偶理论与敏感性分析](lp-duality.md) 的影子价格；凸集与凸函数见[凸集](../opt/convex-sets.md)与[凸函数](../opt/convex-functions.md)。
    
    后续：数值算法见[无约束优化方法](unconstrained-optimization.md)与[二次规划与可行方向法](quadratic-programming.md)；更一般的 KKT、对偶与约束转化见[最优化](../opt/index.md)、[最优性条件](../opt/optimality.md)、[对偶理论](../opt/duality.md)与[增广拉格朗日函数法](../opt/alm.md)；多阶段决策见[动态规划](../../cs/algo/dp.md)。本区目录见[运筹学](index.md)。
    
## 1. 模型与化归

本节把管理或决策情境写成非线性规划的标准形式，并给出等价化归规则；后文都在标准型 $(P)$ 上讨论。

!!! abstract "定义 1.1（非线性规划）"
    设决策变量 $X=(x_1,\dots,x_n)^{\mathrm T}\in\mathbb R^n$，$f,h_i,g_j$ 中至少一个为非线性函数。称
    
    $$\min f(X)\quad\text{s.t.}\quad h_i(X)=0\ (i=1,\dots,m),\quad g_j(X)\ge0\ (j=1,\dots,\ell)$$
    
    为非线性规划的标准形式。其中 $f$ 为目标函数，$h_i$ 为等式约束，$g_j$ 为不等式约束，$S=\{X:h_i(X)=0,\ g_j(X)\ge0\}$ 为可行域。
    
    本页假设 $f,h_i,g_j$ 连续可微（二阶条件处要求二阶连续可微），$g_j\ge0$；$m\le n$ 只在等式约束的隐函数定理处使用。线性规划是 $f,h_i,g_j$ 全为仿射函数的特例。
    
化归时只需考虑极小化：$\max f=-\min(-f)$，$u\le0$ 两端乘 $-1$ 化为 $-u\ge0$。等式约束可拆成 $h_i\ge0$ 与 $-h_i\ge0$，但两条梯度互为相反数，会破坏后文需要的约束规格，因此保留等式形式。与线性规划不同，非线性规划的可行域未必凸，局部极小点未必是全局极小点。

## 2. 无约束问题的最优性条件

先看不含约束的情形 $\min_{X\in R}f(X)$，其中 $R\subseteq\mathbb R^n$ 为开集；最优性由梯度是否为零与 Hessian 的定性决定。

!!! abstract "定义 2.1（局部极小点与全局极小点）"
    设 $R\subseteq\mathbb R^n$ 为开集。若存在 $\varepsilon>0$，使满足 $\|X-X^*\|<\varepsilon$ 的 $X\in R$ 恒有 $f(X)\ge f(X^*)$，则称 $X^*$ 为局部极小点；若对一切 $X\in R$ 成立，则称全局极小点。当 $X\ne X^*$ 时严格不等号成立，分别称严格局部/全局极小点。
    
!!! abstract "定理 2.1（一阶必要条件）"
    设 $f$ 在开集 $R\subseteq\mathbb R^n$ 上连续可微。若 $X^*\in R$ 是局部极小点，则 $\nabla f(X^*)=0$。
    
??? note "证明"
    **要证**：局部极小点满足 $\nabla f(X^*)=0$。
    **已知**：$f$ 连续可微；存在 $\varepsilon>0$，使 $\|X-X^*\|<\varepsilon$ 且 $X\in R$ 时 $f(X)\ge f(X^*)$。
    **第一步（沿射线看差商）**：取 $D\ne0$。当 $0<t<\varepsilon/\|D\|$ 时 $X^*+tD\in R$，故 $\dfrac{f(X^*+tD)-f(X^*)}{t}\ge0$；令 $t\to0^+$ 得 $\nabla f(X^*)^{\mathrm T}D\ge0$。
    **第二步（换方向得等式）**：把 $D$ 换成 $-D$ 得 $\nabla f(X^*)^{\mathrm T}D\le0$，故对一切 $D\ne0$ 有 $\nabla f(X^*)^{\mathrm T}D=0$；取 $D=e_j$（第 $j$ 个单位坐标向量）得 $\partial f/\partial x_j(X^*)=0$，合即 $\nabla f(X^*)=0$。
    **结论**：局部极小点必为驻点，供无约束算法先解 $\nabla f=0$ 缩小候选集。$\square$
    
!!! abstract "定理 2.2（二阶必要与充分条件）"
    设 $f$ 在开集 $R$ 上二阶连续可微，$H(X)=\nabla^2f(X)$。(i) 若 $X^*\in R$ 是局部极小点，则 $H(X^*)$ 半正定，即 $D^{\mathrm T}H(X^*)D\ge0$ 对一切 $D\in\mathbb R^n$ 成立；(ii) 若 $\nabla f(X^*)=0$ 且 $H(X^*)$ 正定，则 $X^*$ 是严格局部极小点。
    
??? note "证明"
    **要证**：(i) 局部极小点处 $H(X^*)$ 半正定；(ii) 在 $\nabla f(X^*)=0$ 且 $H(X^*)$ 正定时，存在 $\delta>0$，使 $0<\|D\|<\delta$ 时 $f(X^*+D)>f(X^*)$。
    **已知**：$f$ 二阶连续可微；$H(X^*)$ 的最小特征值在 (ii) 中记为 $\lambda>0$；定理 2.1。
    **第一步（必要条件）**：任取 $u\ne0$，令 $\varphi(t)=f(X^*+tu)$。由定理 2.1，$\nabla f(X^*)=0$；泰勒展开 $\varphi(t)-\varphi(0)=\frac12t^2u^{\mathrm T}H(X^*)u+o(t^2)$。由局部极小性 $\varphi(t)\ge\varphi(0)$，除以 $t^2>0$ 并令 $t\to0$ 得 $u^{\mathrm T}H(X^*)u\ge0$。
    **第二步（充分条件）**：由 $H$ 的连续性，存在 $\delta>0$，使 $\|D\|<\delta$ 时 $H(X^*+\theta D)$（$0<\theta<1$）的最小特征值不小于 $\lambda/2$；一阶项因 $\nabla f(X^*)=0$ 消失，二阶泰勒展开给 $f(X^*+D)-f(X^*)=\frac12D^{\mathrm T}H(X^*+\theta D)D\ge\frac{\lambda}{4}\|D\|^2>0$。
    **结论**：$H(X^*)$ 半正定是局部极小的必要条件，$\nabla f(X^*)=0$ 且 $H(X^*)$ 正定是严格局部极小的充分条件。$\square$
    
正定不是严格局部极小的必要条件：$f(x)=x^4$ 在 $0$ 处 $H(0)=0$ 仍为严格局部极小点；反之 $f(x)=x^3$ 在 $0$ 处 $\nabla f=0$、$H(0)=0$ 半正定却不是极小点，故充分条件中的正定不能减弱为半正定。二阶条件只判定局部性质；例如 $f(x_1,x_2)=x_1^3-3x_1+x_2^2$ 在 $(1,0)$ 有严格局部极小点，但 $x_1\to-\infty$ 时 $f(x_1,0)\to-\infty$，无全局极小点。

## 3. 等式约束与拉格朗日乘子

先考虑 $(P)$ 中没有不等式约束（$\ell=0$）的情形。可行点被限制在约束曲面上，目标梯度不必为零，而应与约束梯度成线性组合。

设 $X^*$ 附近 $f,h_i$ 连续可微，$h_X(X^*)=(\partial h_i/\partial x_j)$。引入拉格朗日函数 $L(X,\lambda)=f(X)-\sum_{i=1}^m\lambda_i h_i(X)$，其中 $\lambda=(\lambda_1,\dots,\lambda_m)^{\mathrm T}$ 为拉格朗日乘子（Lagrange multiplier）。

!!! abstract "定理 3.1（等式约束的一阶必要条件）"
    设 $f,h_i$ 在 $X^*$ 附近连续可微，$X^*$ 是 $(P)$（$\ell=0$）的局部极小点，且约束矩阵 $h_X(X^*)$ 行满秩（$m\le n$）。则存在 $\lambda^*\in\mathbb R^m$，使 $\nabla f(X^*)-\sum_{i=1}^m\lambda_i^*\nabla h_i(X^*)=0$，且 $h_i(X^*)=0$。
    
??? note "证明"
    **要证**：行满秩时存在 $\lambda^*$ 使 $\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)$。
    **已知**：$f,h_i$ 连续可微；$X^*$ 为局部极小点；$h_X(X^*)$ 行满秩。
    **第一步（把约束解成图）**：记 $X^*=(y^*,u^*)$，从 $h_X(X^*)$ 中取 $m\times m$ 可逆子块 $h_u$（对 $u$ 的偏导），其余变量为 $y$。由隐函数定理，在 $y^*$ 附近 $h(y,u(y))=0$ 且 $u(y^*)=u^*$。
    **第二步（化为无约束极值并消元）**：$\phi(y)=f(y,u(y))$ 在 $y^*$ 取局部极小，故 $f_y+f_uu_y=0$；对 $h(y,u(y))=0$ 求导得 $h_y+h_uu_y=0$，代入得 $f_y-f_uh_u^{-1}h_y=0$。令 $\lambda^*=f_uh_u^{-1}$，则 $f_y=\lambda^*h_y$、$f_u=\lambda^*h_u$，即 $\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)$。
    **结论**：在行满秩的约束规格下，等式约束局部极小点必满足拉格朗日乘子条件。$\square$
    
若 $f,h_i$ 二阶连续可微，$X^*$ 满足定理 3.1 的拉格朗日条件、乘子为 $\lambda^*$，记 $L_{xx}(X^*,\lambda^*)=\nabla^2f(X^*)-\sum_{i=1}^m\lambda_i^*\nabla^2h_i(X^*)$。若对一切满足 $h_X(X^*)D=0$ 的非零 $D$ 有 $D^{\mathrm T}L_{xx}(X^*,\lambda^*)D>0$，则 $X^*$ 是严格局部极小点（二阶充分条件）。二阶条件只作用在约束切空间上，$L_{xx}$ 在全空间不定时仍可能是极小点。

!!! abstract "命题 3.1（乘子的影子价格解释）"
    对单约束问题 $\min\{f(X):h_1(X)=\alpha\}$，记最优值为 $F(\alpha)$。若最优解 $X(\alpha)$ 与乘子 $\lambda(\alpha)$ 在 $\alpha$ 附近可微，则 $F'(\alpha)=\lambda(\alpha)$。
    
??? note "证明"
    **要证**：最优值对约束右端的导数等于拉格朗日乘子。
    **已知**：$X(\alpha)$、$\lambda(\alpha)$ 可微，满足定理 3.1 的 $\nabla f(X(\alpha))=\lambda(\alpha)\nabla h_1(X(\alpha))$ 与 $h_1(X(\alpha))=\alpha$，且 $F(\alpha)=f(X(\alpha))$。
    **第一步（约束求导）**：由 $h_1(X(\alpha))=\alpha$ 求导得 $\nabla h_1(X(\alpha))^{\mathrm T}X'(\alpha)=1$。
    **第二步（目标求导）**：$F'(\alpha)=\nabla f(X(\alpha))^{\mathrm T}X'(\alpha)=\lambda(\alpha)\nabla h_1(X(\alpha))^{\mathrm T}X'(\alpha)=\lambda(\alpha)$。
    **结论**：乘子等于约束右端每增加一单位时最优值的边际变化，即影子价格；其符号随约束方向与 $\max/\min$ 的约定而定，与[对偶理论与敏感性分析](lp-duality.md)中的对偶变量一致。$\square$
    
## 4. 不等式约束、可行方向与 KKT 条件

现在回到含不等式约束的 $(P)$。最优点可能位于边界，判定最优性的几何条件是：从该点出发不存在既可行又使目标下降的方向。

!!! abstract "定义 4.1（起作用约束与可行方向）"
    设 $X^{(0)}$ 是 $(P)$ 的可行点。若 $g_j(X^{(0)})=0$，称约束 $j$ 在 $X^{(0)}$ 处起作用，记 $J(X^{(0)})=\{j:g_j(X^{(0)})=0\}$；等式约束对每个可行点都起作用。若存在 $\delta>0$，使 $X^{(0)}+tD$ 对一切 $t\in[0,\delta]$ 可行，称 $D$ 为可行方向（feasible direction）；若 $\nabla f(X^{(0)})^{\mathrm T}D<0$，称 $D$ 为下降方向；兼具两者称可行下降方向。
    
局部极小点处不存在可行下降方向。对起作用约束作一阶展开，可行方向须满足 $\nabla h_i(X^{(0)})^{\mathrm T}D=0$ 与 $\nabla g_j(X^{(0)})^{\mathrm T}D\ge0$（$j\in J(X^{(0)})$）；约束规格（constraint qualification）保证反过来线性化方向也能由可行曲线逼近。本页采用线性无关约束规格（linear independence constraint qualification, LICQ）：$X^*$ 处所有起作用约束的梯度 $\nabla h_i(X^*)$ 与 $\nabla g_j(X^*)$（$j\in J(X^*)$）线性无关，此时称 $X^*$ 为正则点。约束规格不能省：$\min x$ 受 $g(x)=-x^2\ge0$ 约束时，唯一可行点 $x^*=0$ 是最优解，但 $\nabla f=1$、$\nabla g=0$，一阶条件 $1-\mu\cdot0=0$ 无解。

!!! abstract "定理 4.1（KKT 必要条件）"
    设 $f,h_i,g_j$ 在 $X^*$ 附近连续可微，$X^*$ 是 $(P)$ 的局部极小点且为正则点。则存在 $\lambda^*\in\mathbb R^m$ 与 $\mu^*\in\mathbb R^\ell$，使
    
    $$\nabla f(X^*)-\sum_{i=1}^m\lambda_i^*\nabla h_i(X^*)-\sum_{j=1}^\ell\mu_j^*\nabla g_j(X^*)=0,$$
    
    $$h_i(X^*)=0,\quad g_j(X^*)\ge0,\quad \mu_j^*\ge0,\quad \mu_j^*g_j(X^*)=0.$$
    
    上述条件称为 KKT 条件（Karush–Kuhn–Tucker conditions，也称 K–T 条件）；满足它的可行点称为 KKT 点。
    
??? note "证明"
    **要证**：正则点处存在满足梯度等式、原始可行、乘子非负与互补松弛的 $\lambda^*,\mu^*$。
    **已知**：$f,h_i,g_j$ 连续可微；$X^*$ 为局部极小点；$X^*$ 正则，$J=J(X^*)$。
    **第一步（线性化可行方向锥）**：令 $T=\{D:\nabla h_i(X^*)^{\mathrm T}D=0,\ \nabla g_j(X^*)^{\mathrm T}D\ge0\ (j\in J)\}$。由 LICQ，$T$ 中每个方向都可由可行曲线 $X(t)=X^*+tD+o(t)$（$t>0$ 充分小）逼近；沿该曲线 $f(X(t))\ge f(X^*)$，故 $0\le\frac{\mathrm d}{\mathrm dt}f(X(t))\big|_{t=0}=\nabla f(X^*)^{\mathrm T}D$，即 $\nabla f(X^*)$ 在 $T$ 上非负。
    **第二步（Farkas 引理）**：有限维 Farkas 引理给出 $\nabla f(X^*)^{\mathrm T}D\ge0\ (\forall D\in T)$ 当且仅当 $\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)+\sum_{j\in J}\mu_j^*\nabla g_j(X^*)$，其中 $\mu_j^*\ge0$、$\lambda_i^*$ 无符号限制。令 $j\notin J$ 时 $\mu_j^*=0$，因 $g_j(X^*)>0$ 得互补松弛；$j\in J$ 时 $g_j(X^*)=0$，互补松弛也成立。
    **结论**：全部 KKT 条件成立；它是一阶必要条件，不是一般问题的充分条件。$\square$
    
KKT 条件一般只是局部极小的必要条件，还需约束规格；即使满足 KKT 也不能保证极小（可能为鞍点）。可行方向法据此在可行点求可行下降方向并作保持可行的线搜索，见[二次规划与可行方向法](quadratic-programming.md)。

## 5. 凸规划与外点罚函数

本节讨论两类把问题化简的情形：目标与约束具有凸性时，局部最优升为全局最优、KKT 由必要变为充分；一般情形可用外点罚函数把约束并入目标，以无约束极小化逼近原问题。

!!! abstract "定义 5.1（凸规划）"
    若 $(P)$ 中 $f$ 是凸函数、$h_i$ 是仿射函数、$g_j$ 是凹函数（即 $-g_j$ 凸），则可行域 $S$ 是凸集，称 $(P)$ 为凸规划（convex programming）。线性规划是凸规划的特例。
    
!!! abstract "定理 5.1（凸规划的局部最优即全局最优）"
    设 $f$ 在凸可行域 $S$ 上凸。若 $X^*\in S$ 是 $f$ 在 $S$ 上的局部极小点，则 $X^*$ 是全局极小点。
    
??? note "证明"
    **要证**：对一切 $X\in S$ 有 $f(X)\ge f(X^*)$。
    **已知**：$S$ 凸、$f$ 凸；$X^*\in S$ 是局部极小点。
    **第一步（反设更优点）**：若存在 $Y\in S$ 使 $f(Y)<f(X^*)$，对 $0<t<1$ 令 $X_t=(1-t)X^*+tY$。由 $S$ 凸，$X_t\in S$。
    **第二步（凸性导致矛盾）**：$f(X_t)\le(1-t)f(X^*)+tf(Y)<f(X^*)$，而当 $t\to0^+$ 时 $X_t\to X^*$，与 $X^*$ 的局部极小性矛盾。
    **结论**：$X^*$ 是全局极小点，因此凸规划只需找任一局部极小点。$\square$
    
!!! abstract "定理 5.2（凸规划中 KKT 条件的充分性）"
    设 $(P)$ 为凸规划且 $f,h_i,g_j$ 连续可微。若可行点 $X^*$ 与乘子 $\lambda^*\in\mathbb R^m$、$\mu^*\in\mathbb R^\ell_{\ge0}$ 满足定理 4.1 的 KKT 条件，则 $X^*$ 是全局极小点。
    
??? note "证明"
    **要证**：任意可行 $X\in S$ 满足 $f(X)\ge f(X^*)$。
    **已知**：$f$ 凸、$h_i$ 仿射、$g_j$ 凹；$X^*$ 可行且满足 KKT；$X$ 可行。
    **第一步（凸性线性化目标）**：$f(X)\ge f(X^*)+\nabla f(X^*)^{\mathrm T}(X-X^*)$；由 KKT，$\nabla f(X^*)=\sum_i\lambda_i^*\nabla h_i(X^*)+\sum_j\mu_j^*\nabla g_j(X^*)$。
    **第二步（约束项非负）**：由 $h_i$ 仿射，$\nabla h_i(X^*)^{\mathrm T}(X-X^*)=h_i(X)-h_i(X^*)=0$。对 $\mu_j^*>0$ 的约束，互补松弛给出 $g_j(X^*)=0$，由 $g_j$ 凹得 $\nabla g_j(X^*)^{\mathrm T}(X-X^*)\ge g_j(X)-g_j(X^*)=g_j(X)\ge0$；其余 $\mu_j^*=0$ 不贡献。故 $\nabla f(X^*)^{\mathrm T}(X-X^*)\ge0$，从而 $f(X)\ge f(X^*)$。
    **结论**：$X^*$ 为全局极小点；凸规划中 KKT 条件由必要条件升级为充分条件。$\square$
    
对非凸问题或一般约束，取外点罚函数（exterior penalty function）

$$P_\sigma(X)=f(X)+\sigma\Phi(X),\qquad \Phi(X)=\sum_{i=1}^m h_i(X)^2+\sum_{j=1}^\ell[\max\{0,-g_j(X)\}]^2,$$

其中 $\sigma>0$ 为罚参数，$\Phi(X)\ge0$ 且 $\Phi(X)=0$ 当且仅当 $X$ 可行。算法属于序列无约束极小化（sequential unconstrained minimization technique, SUMT）：

1. 初始化：取 $\sigma_0>0$、放大因子 $c>1$、初值 $X^0$ 与容差 $\varepsilon$。
2. 无约束极小化：求 $X^k\in\arg\min P_{\sigma_k}(X)$。
3. 更新：令 $\sigma_{k+1}=c\sigma_k$，以 $X^k$ 为初值，返回第 2 步。
4. 停止：当 $\Phi(X^k)<\varepsilon$ 或相邻 $P_{\sigma_k}(X^k)$ 之差小于容差时停止，输出 $X^k$ 为近似最优解。

!!! abstract "定理 5.3（外点罚函数的收敛性）"
    设 $f,h_i,g_j$ 连续，$(P)$ 可行且最优值 $f^*$ 有限，$\sigma_k\to+\infty$，$X^k$ 是 $\min P_{\sigma_k}$ 的全局极小点，且 $\{X^k\}$ 有界。则 $\{X^k\}$ 的任一聚点是 $(P)$ 的全局最优解，且 $P_{\sigma_k}(X^k)\to f^*$。
    
??? note "证明"
    **要证**：任一聚点 $X^*$ 可行且 $f(X^*)=f^*$，并且 $P_{\sigma_k}(X^k)\to f^*$。
    **已知**：$f,h_i,g_j$ 连续；$\sigma_k\to+\infty$；$X^k$ 全局极小化 $P_{\sigma_k}$；$\{X^k\}$ 有界。
    **第一步（违反量趋于零）**：对任一可行 $Y$，由 $X^k$ 最优，$f(X^k)+\sigma_k\Phi(X^k)=P_{\sigma_k}(X^k)\le P_{\sigma_k}(Y)=f(Y)$，故 $P_{\sigma_k}(X^k)\le f^*$，从而 $0\le\Phi(X^k)\le(f^*-f(X^k))/\sigma_k$。有界性与连续性给 $f(X^k)$ 有下界 $M$，于是 $0\le\Phi(X^k)\le(f^*-M)/\sigma_k\to0$。
    **第二步（聚点可行且最优）**：取子列 $X^{k_j}\to X^*$。由 $\Phi$ 连续得 $\Phi(X^*)=0$，即 $X^*$ 可行；同理由第一步 $f(X^{k_j})\le f^*$，令 $j\to\infty$ 得 $f(X^*)\le f^*$，而可行性给 $f(X^*)\ge f^*$，故 $f(X^*)=f^*$。
    **第三步（罚函数值收敛）**：由前两步，$\{X^k\}$ 的每个聚点都满足 $f=f^*$；结合 $f(X^k)\le f^*$ 与连续性得 $f(X^k)\to f^*$，而 $f(X^k)\le P_{\sigma_k}(X^k)\le f^*$，夹逼得 $P_{\sigma_k}(X^k)\to f^*$。
    **结论**：任一聚点为全局最优解，罚函数极小值收敛到 $f^*$；收敛是 $\sigma_k\to\infty$ 的极限结论，实际以违反量充分小为停止依据，且定理要求子问题取全局极小点。$\square$
    
外点法的优点是只需无约束极小化，缺点是 $\sigma$ 很大时 Hessian 病态、收敛变慢；改进方向是把乘子也迭代起来，即[增广拉格朗日函数法](../opt/alm.md)。

## 例题

!!! example "例 1.1（非线性化归：营业计划）"
    某公司经营甲、乙两种产品，单件售价分别为 $30$ 元与 $450$ 元；甲产品每件占服务时间 $0.5$ 小时，乙产品每件的平均服务时间为 $2+0.25x_2$ 小时（$x_2$ 为乙产品件数）。总服务时间不超过 $800$ 小时，写出营业额最大问题的非线性规划标准型。
    
??? note "解答"
    设 $x_1,x_2\ge0$ 为两种产品的件数，营业额为 $30x_1+450x_2$。服务时间约束为 $0.5x_1+(2+0.25x_2)x_2\le800$，即 $0.5x_1+2x_2+0.25x_2^2\le800$。
    
    化标准型：目标改为极小化，约束写成“$\ge$”形式，得 $\min\,-30x_1-450x_2$，$g_1=800-0.5x_1-2x_2-0.25x_2^2\ge0$，$g_2=x_1\ge0$，$g_3=x_2\ge0$。约束含二次项，故为非线性规划。
    
!!! example "例 4.1（KKT 条件：凸规划求解）"
    求解 $\min f(X)=x_1^2+x_2^2$，约束为 $g_1(X)=x_1+x_2-2\ge0$。
    
??? note "解答"
    目标是凸函数、约束是仿射函数，故为凸规划；由定理 5.2，满足 KKT 条件的可行点就是全局最优解。KKT 条件为
    
    $$2x_1-\mu_1=0,\quad 2x_2-\mu_1=0,\quad \mu_1\ge0,\quad x_1+x_2-2\ge0,\quad \mu_1(x_1+x_2-2)=0.$$
    
    若约束不起作用（$\mu_1=0$），则 $x_1=x_2=0$，不可行；故约束起作用、$\mu_1>0$，由 $x_1=x_2$ 与 $x_1+x_2=2$ 得 $x_1^*=x_2^*=1$、$\mu_1^*=2>0$，满足全部条件。因此 $(1,1)$ 是全局最优解，最优值为 $2$。
    
## 习题

1. 用拉格朗日乘子法求 $\min\,-x_1x_2$，约束为 $x_1+x_2=2$，验证乘子并检查切空间上的二阶条件。
2. 判断：若 $\nabla f(X^*)=0$ 且 $H(X^*)$ 半正定，是否必有 $X^*$ 为严格局部极小点？举例说明。
3. 对 $\min x^2$、约束 $x\ge1$，写出外点罚函数 $P_\sigma(x)=x^2+\sigma[\max\{0,1-x\}]^2$ 的极小点 $x_\sigma$，并验证 $x_\sigma\to1$。

??? note "习题答案"
    **1.** 取 $L=-x_1x_2-\lambda(x_1+x_2-2)$，由 $\nabla_xL=0$ 得 $x_1=x_2=-\lambda$，结合约束得 $x_1^*=x_2^*=1$、$\lambda^*=-1$。消去 $x_2=2-x_1$ 得 $f=(x_1-1)^2-1\ge-1$，故这是全局最优值。$L_{xx}=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$ 不定，但切空间方向 $D=(1,-1)$ 满足 $D^{\mathrm T}L_{xx}D=2>0$，符合第 3 节的切空间二阶充分条件。
    
    **2.** 不一定。$f(x)=x^3$ 在 $X^*=0$ 处 $\nabla f=0$、$H(0)=0$ 半正定，但 $0$ 不是极小点（$x<0$ 时 $f(x)<0$）。半正定不是严格局部极小的充分条件；正定才是充分条件，但也不是必要条件，如 $f(x)=x^4$ 在 $0$ 处 $H(0)=0$ 仍为严格局部极小点。
    
    **3.** $x\ge1$ 时 $P_\sigma=x^2\ge1$，在 $x=1$ 取最小值 $1$；$x<1$ 时令 $P_\sigma'=2x+2\sigma(x-1)=0$，得 $x_\sigma=\sigma/(1+\sigma)$，且 $P_\sigma(x_\sigma)=\sigma/(1+\sigma)<1$。故全局极小点为 $x_\sigma=\sigma/(1+\sigma)$，当 $\sigma\to\infty$ 时 $x_\sigma\to1$、$P_\sigma(x_\sigma)\to1=f^*$，且 $x_\sigma<1$ 从可行域外逼近边界，符合外点法的特点。
    
## 相关页面

- [线性规划](linear-programming.md)：先修；LP 模型、可行域与影子价格。
- [无约束优化方法](unconstrained-optimization.md)：后续；一维搜索、梯度法、Newton 与拟 Newton 法。
- [二次规划与可行方向法](quadratic-programming.md)：后续；KKT 线性化与 Zoutendijk 可行方向法。
- [最优化](../opt/index.md)：对照；凸分析、KKT、对偶与内点法的连续优化体系。
- [运筹学](index.md)：本区目录与阅读顺序。

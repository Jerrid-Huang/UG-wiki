# 二次罚函数与乘子更新

等式约束的增广拉格朗日函数法（augmented Lagrangian method，ALM）只有两件事：求增广拉格朗日函数的极小点，用约束违反度更新乘子。本页先说明二次罚函数为何必须让罚因子趋于无穷，再说明乘子项如何平移罚项中心，把可行性的责任从罚因子转给乘子；随后读出乘子更新格式，证明乘子精确时原问题的最优解是子问题的严格局部极小点，最后讨论罚因子的增长节奏。

!!! tip "前置与后续"
    前置：KKT 条件与二阶充分条件见[最优性条件](optimality.md)，拉格朗日对偶函数见[对偶理论](duality.md)。
    后续：不等式约束与收敛性见[一般约束与收敛性](alm-general-constraints.md)，基追踪与对偶视角见[基追踪与对偶视角](alm-basis-pursuit-dual.md)。

## 1. 二次罚函数与罚因子的困难

先固定问题与记号。本页只讨论等式约束问题

$$\min_{x\in\mathbb{R}^n}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E,$$

其中 $E$ 是等式约束的下标集，$f$ 与 $c_i$ 至少连续可微，记 $c(x)=(c_i(x))_{i\in E}$；含不等式约束的情形见[一般约束与收敛性](alm-general-constraints.md)。

!!! abstract "定义 1.1（二次罚函数）"
    设罚因子 $\sigma>0$，称

    $$P_E(x,\sigma)=f(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$$

    为等式约束问题的**二次罚函数**（quadratic penalty function）。

罚项把约束违反度换算成目标代价：$\sigma$ 越大，极小点越接近可行域。但

$$\nabla^2P_E(x,\sigma)=\nabla^2f(x)+\sigma\sum_{i\in E}\Big(\nabla c_i(x)\nabla c_i(x)^\top+c_i(x)\nabla^2c_i(x)\Big),$$

其中与 $\sigma$ 同阶增长的项使子问题的条件数随 $\sigma$ 变差。

!!! abstract "命题 1.1（违反度与罚因子成反比）"
    设 $\sigma_k>0$，$x^k$ 是 $P_E(\cdot,\sigma_k)$ 的极小点，$x^k\to x^\ast$，且 $x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子，$x^\ast$ 处线性无关约束品性（linear independence constraint qualification，LICQ）成立。则

    $$c_i(x^k)=\frac{\lambda_i^\ast}{\sigma_k}+o\Big(\frac{1}{\sigma_k}\Big),\qquad i\in E.$$

    特别地，$\lambda_i^\ast\ne0$ 时必须 $\sigma_k\to+\infty$ 才有 $c_i(x^k)\to0$。

??? note "证明"
    **要证**：$\sigma_kc_i(x^k)\to\lambda_i^\ast$ 对每个 $i\in E$ 成立。

    **已知**：$x^k$ 是定义 1.1 中 $P_E(\cdot,\sigma_k)$ 的极小点、$\sigma_k>0$；$x^k\to x^\ast$，$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子；$x^\ast$ 处 LICQ 成立，即 $\{\nabla c_i(x^\ast)\}_{i\in E}$ 线性无关；$\nabla f$ 与 $\nabla c_i$ 连续。

    **第一步（把极小条件写成矩阵方程）**：记 $\beta_i^k=\sigma_kc_i(x^k)$。由 $\nabla P_E(x^k,\sigma_k)=0$ 与原问题的 KKT 条件分别得

    $$B_k\beta^k=-\nabla f(x^k),\qquad B\lambda^\ast=-\nabla f(x^\ast),$$

    其中 $B_k$ 以 $\nabla c_i(x^k)$ 为列，$B$ 以 $\nabla c_i(x^\ast)$ 为列。

    **第二步（先用 LICQ 证 $\beta^k$ 有界）**：记 $\nu>0$ 为 $B$ 的最小奇异值，则 $\|Bv\|_2\ge\nu\|v\|_2$。由 $\nabla c_i$ 连续与 $x^k\to x^\ast$ 得 $B_k\to B$，故 $k$ 充分大时 $\|B_k-B\|_2\le\nu/2$，从而 $\|B_kv\|_2\ge\frac{\nu}{2}\|v\|_2$。取 $v=\beta^k$ 并用第一式，

    $$\frac{\nu}{2}\|\beta^k\|_2\le\|B_k\beta^k\|_2=\|\nabla f(x^k)\|_2,$$

    右端因 $\nabla f(x^k)\to\nabla f(x^\ast)$ 而有界，故 $\{\beta^k\}$ 有界。

    **第三步（聚点唯一，故全序列收敛）**：取收敛子列 $\beta^{k_j}\to\beta$。在 $B_{k_j}\beta^{k_j}=-\nabla f(x^{k_j})$ 中令 $j\to\infty$ 得 $B\beta=-\nabla f(x^\ast)$；与 $B\lambda^\ast=-\nabla f(x^\ast)$ 相减得 $B(\beta-\lambda^\ast)=0$，列满秩给出 $\beta=\lambda^\ast$。所有聚点都等于 $\lambda^\ast$，故 $\beta^k\to\lambda^\ast$。

    **第四步（除以 $\sigma_k$）**：由 $\beta_i^k=\sigma_kc_i(x^k)$ 得 $c_i(x^k)=\beta_i^k/\sigma_k=\lambda_i^\ast/\sigma_k+(\beta_i^k-\lambda_i^\ast)/\sigma_k$，末项为 $o(1/\sigma_k)$。

    **结论**：由第四步，$c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$；$\lambda_i^\ast\ne0$ 时必须 $\sigma_k\to+\infty$ 才有 $c_i(x^k)\to0$。$\square$

所以，二次罚函数法只有一条让违反度趋于零的路：$\sigma_k\to+\infty$。代价是子问题的海瑟矩阵（Hessian）中 $\sigma_k\sum_{i\in E}\nabla c_i(x^k)\nabla c_i(x^k)^\top$ 这一项越来越大，条件数随之恶化；下一节让乘子来承担可行性的责任。

## 2. 增广拉格朗日函数

罚因子必须无限增大的根源是罚项以 $c_i=0$ 为中心；若按最优乘子把中心移动，有限的罚因子就能给出可行点。为此在拉格朗日函数上再加同样的二次罚项。

!!! abstract "定义 2.1（等式约束问题的增广拉格朗日函数）"
    设乘子 $\lambda=(\lambda_i)_{i\in E}$，罚因子 $\sigma>0$，称

    $$L_\sigma(x,\lambda)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$$

    为**增广拉格朗日函数**（augmented Lagrangian function）。

对每个约束配方：

$$\lambda_ic_i(x)+\frac{\sigma}{2}c_i^2(x)=\frac{\sigma}{2}\Big(c_i(x)+\frac{\lambda_i}{\sigma}\Big)^2-\frac{\lambda_i^2}{2\sigma},$$

所以乘子项等价于把罚项中心从 $c_i=0$ 平移到 $c_i=-\lambda_i/\sigma$，且不破坏光滑性；只要 $\lambda$ 接近最优乘子，有限的 $\sigma$ 就能给出满足约束的极小点。文献中把以增广拉格朗日函数为子问题的算法称为**乘子法**（multiplier method）。

## 3. 乘子的更新格式

固定 $\sigma_k$ 与 $\lambda^k$ 后，第 $k$ 步只需极小化 $L_{\sigma_k}(\cdot,\lambda^k)$。它对 $x$ 的一阶条件是

$$\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0.$$

把它与原问题的 KKT 条件并列，就得到乘子的更新格式。

!!! abstract "命题 3.1（乘子与违反度的一致性条件）"
    设 $x^{k+1}$ 满足子问题的稳定点条件 $\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=0$，$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子，$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关。若 $x^{k+1}=x^\ast$，则

    $$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1}),\qquad i\in E.$$

??? note "证明"
    **要证**：在 $x^{k+1}=x^\ast$ 处有 $\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$，$i\in E$。

    **已知**：$x^{k+1}$ 满足子问题的稳定点条件 $\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=0$；$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子；$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关；$x^{k+1}=x^\ast$，$\sigma_k>0$。

    **第一步（并排两个一阶条件）**：把子问题的稳定点条件与原问题的 KKT 条件写在一起：

    $$\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0,\qquad \nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0.$$

    **第二步（代入 $x^{k+1}=x^\ast$ 后相减）**：代入后 $\nabla f$ 项相同、每个 $\nabla c_i$ 的自变量也相同，逐项作差得

    $$\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast\big)\nabla c_i(x^{k+1})=0.$$

    **第三步（用线性无关读出系数）**：线性无关的含义是：若 $\sum_i a_i\nabla c_i(x^{k+1})=0$ 则一切 $a_i=0$。取 $a_i=\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast$，即知这些系数全为零。

    **结论**：$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$。$\square$

于是把更新取为 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$，就是把上式在 $x^{k+1}\ne x^\ast$ 时当作近似使用；右端 $\lambda^k+\sigma_kc(x^{k+1})$ 称为当前的有效乘子。

!!! abstract "定义 3.2（等式约束的增广拉格朗日函数法）"
    给定初值 $x^0$、$\lambda^0$、$\sigma_0>0$ 与参数 $\rho\ge1$。第 $k$ 步先求满足

    $$\|\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)\|_2\le\eta_k$$

    的近似极小点 $x^{k+1}$，再按 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$ 与 $\sigma_{k+1}=\rho\sigma_k$ 更新；若 $\|c(x^{k+1})\|_2\le\varepsilon$ 则停机。其中 $\eta_k>0$ 是子问题精度，$\varepsilon>0$ 是可行性容差；$\rho=1$ 即固定罚因子。

每步的主要代价在子问题的极小化：一般没有闭式解，只能迭代求到精度 $\eta_k$；若 $f$ 为二次函数、约束为仿射，则化为一个线性方程组。

收敛性与子问题只需近似求解时的条件在一般约束下一并讨论，见[一般约束与收敛性](alm-general-constraints.md)。

三种方法因此排成一条线：取 $\lambda\equiv0$ 就是二次罚函数法；只更新 $\lambda$ 而不加罚项（$\sigma\to0$）是拉格朗日对偶上升，它的子问题可能没有下界；ALM 介于两者之间，罚项保证子问题有极小点，乘子保证违反度不必靠 $\sigma\to+\infty$ 来压。

## 4. 乘子精确时子问题的极小点

上一节给出了更新规则，但没有回答：如果乘子已经等于 $\lambda^\ast$，$x^\ast$ 是否真是 $L_\sigma(\cdot,\lambda^\ast)$ 的极小点？这决定了算法能否在固定的 $\sigma$ 上稳定工作。

!!! abstract "定理 4.1（乘子精确时 $x^\ast$ 是严格局部极小点）"
    设问题只有等式约束，$f$ 与 $c_i$ 二阶连续可微，$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子，且 $x^\ast$ 处 LICQ 与二阶充分条件成立。记 $J$ 为以 $\nabla c_i(x^\ast)^\top$ 为行的矩阵，

    $$H=\nabla^2f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla^2c_i(x^\ast),$$

    且存在 $\mu>0$ 使 $z^\top Hz\ge\mu\|z\|_2^2$ 对一切 $z\in\ker J$ 成立。则存在 $\bar\sigma>0$，使一切 $\sigma\ge\bar\sigma$ 都有 $x^\ast$ 是 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点。

??? note "证明"
    **要证**：存在 $\bar\sigma>0$，使 $\sigma\ge\bar\sigma$ 时 $\nabla_xL_\sigma(x^\ast,\lambda^\ast)=0$ 且 $\nabla^2_{xx}L_\sigma(x^\ast,\lambda^\ast)$ 正定。

    **已知**：$L_\sigma$ 为定义 2.1；$x^\ast$ 可行且满足 KKT 条件 $\nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0$；记 $J$ 为以 $\nabla c_i(x^\ast)^\top$ 为行的矩阵，LICQ 给出 $J$ 行满秩，故其 Moore–Penrose 伪逆 $J^\dagger$ 存在且 $\|J^\dagger\|_2<\infty$；二阶充分条件中的常数 $\mu>0$ 与 $H$ 同上。

    **第一步（梯度为零）**：在 $x^\ast$ 处 $c_i(x^\ast)=0$，故 $\nabla_xL_\sigma(x^\ast,\lambda^\ast)=\nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0$，与 $\sigma$ 无关。

    **第二步（写出海瑟矩阵）**：直接求导得

    $$\nabla^2_{xx}L_\sigma(x^\ast,\lambda^\ast)=H+\sigma J^\top J.$$

    与 $\sigma$ 有关的只有半正定的 $\sigma J^\top J$，它在 $\ker J$ 上为零；所以只需证明 $\sigma$ 足够大时右端正定。

    **第三步（把任意方向拆成 $\ker J$ 与它的正交补）**：令 $z_T=\Pi_{\ker J}z$、$z_N=z-z_T=J^\dagger Jz$，其中 $\Pi_{\ker J}=I-J^\dagger J$ 是到 $\ker J$ 的正交投影。则 $Jz=Jz_N$ 且 $\|z_N\|_2\le\|J^\dagger\|_2\|Jz_N\|_2$。记 $C=\|H\|_2$，由二阶充分条件与 $z_T\perp z_N$ 得

    $$z^\top(H+\sigma J^\top J)z=z^\top Hz+\sigma\|Jz\|_2^2\ \ge\ \mu\|z_T\|_2^2-2C\|z_T\|_2\|z_N\|_2-C\|z_N\|_2^2+\sigma\|Jz_N\|_2^2.$$

    **第四步（取足够大的 $\sigma$ 吸收交叉项）**：由 $2ab\le\frac{\mu}{2}a^2+\frac{2C^2}{\mu}b^2$（取 $a=\|z_T\|_2$、$b=C\|z_N\|_2$）与 $\|Jz_N\|_2\ge\|z_N\|_2/\|J^\dagger\|_2$ 得

    $$z^\top(H+\sigma J^\top J)z\ \ge\ \frac{\mu}{2}\|z_T\|_2^2+\Big(\frac{\sigma}{\|J^\dagger\|_2^2}-C-\frac{2C^2}{\mu}\Big)\|z_N\|_2^2.$$

    取 $\bar\sigma=\|J^\dagger\|_2^2\big(C+\frac{2C^2}{\mu}+\frac{\mu}{2}\big)$，则 $\sigma\ge\bar\sigma$ 时右端 $\ge\frac{\mu}{2}(\|z_T\|_2^2+\|z_N\|_2^2)=\frac{\mu}{2}\|z\|_2^2>0$。

    **结论**：$\sigma\ge\bar\sigma$ 时 $\nabla_xL_\sigma(x^\ast,\lambda^\ast)=0$ 且 $\nabla^2_{xx}L_\sigma(x^\ast,\lambda^\ast)\succeq\frac{\mu}{2}I\succ0$，故 $x^\ast$ 是 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点。$\square$

!!! note "注（定理的假设不能省）"
    $x^\ast$ 在 $\sigma<\bar\sigma$ 时只是 $L_\sigma(\cdot,\lambda^\ast)$ 的稳定点，不一定是极小点：例如 $\ker J=\{0\}$ 时二阶充分条件自动成立，但 $H$ 仍可能不定，$\sigma$ 不足时 $H+\sigma J^\top J$ 也不正定。定理把 $\sigma\ge\bar\sigma$ 写进结论，正是为了排除这种退化。

于是乘子准确时，只要 $\sigma$ 不小于 $\bar\sigma$，$x^\ast$ 就是子问题的严格局部极小点；在 $x^\ast$ 的适当邻域内求解就能得到它，固定罚因子因此是可能的。

## 5. 罚因子的增长节奏

$\sigma_k$ 不该增长太快：$\sigma_k$ 越大，$L_{\sigma_k}$ 关于 $x$ 的海瑟矩阵条件数越大，子问题越难解。

同时 $\sigma_{k+1}$ 与 $\sigma_k$ 相差过大时，前一步的解 $x^k$ 不再是好的初始点，热启动失效。

它也不该增长太慢：惩罚不足会让整体收敛变慢。实用做法是把 $\rho$ 控制在 $[2,10]$ 内；由于乘子承担了可行性的主要责任，很多实现干脆固定 $\sigma$。线性等式约束的二次子问题化为与[最小二乘问题](../numerical-linear-algebra/least-squares.md)同型的正规方程；子问题变大时可用[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)，非线性情形则回到[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。[基追踪与对偶视角](alm-basis-pursuit-dual.md) 的迭代显示，固定罚因子同样能收敛。

## 例题

!!! example "例 1（同一罚因子下两种函数的比较）"
    考虑 $\min x+\sqrt3\,y$ s.t. $x^2+y^2=1$，最优解为 $(x^\ast,y^\ast)=(-1/2,-\sqrt3/2)$，对应乘子 $\lambda^\ast=1$。取 $\sigma=2$，分别求二次罚函数与增广拉格朗日函数（$\lambda=0.9$）的极小点。

??? note "解答"
    由 $\nabla f=(1,\sqrt3)$、$\nabla c=2(x,y)$ 知 $f+\lambda c$ 在最优解处的梯度为 $(1-\lambda)(1,\sqrt3)$，故 $\lambda^\ast=1$。两函数在极小点处都满足 $y=\sqrt3x$；记 $c=4x^2-1$，梯度方程都化为

    $$1+2x(\lambda+2c)=0.$$

    代入 $\sigma=2$ 与两种 $\lambda$ 得

    $$16x^3-2.2x+1=0\ (\lambda=0.9),\qquad 16x^3-4x+1=0\ (\lambda=0),$$

    前者的根为 $x\approx-0.5100$，违反度 $|4x^2-1|\approx0.0404$，到最优解的距离约 $0.02$；后者的根为 $x\approx-0.5957$，违反度约 $0.4194$，距离约 $0.1915$。同样的 $\sigma=2$，乘子接近最优值后违反度小了一个量级。

    **结论**：$\lambda=0.9$ 时极小点约为 $(-0.5100,-0.8833)$，罚函数情形约为 $(-0.5957,-1.0319)$；差别全部来自乘子项。$\square$

!!! example "例 2（固定罚因子下的迭代）"
    用 ALM 解 $\min\frac12(x^2+y^2)$ s.t. $x+y=1$，取 $\sigma=1$、$\lambda^0=0$，写出 $\lambda^k$ 与 $x^{k+1}$ 的通项。

??? note "解答"
    $L_\sigma=\frac12(x^2+y^2)+\lambda(x+y-1)+\frac{\sigma}{2}(x+y-1)^2$。两个偏导方程相减得 $x=y$，记 $s=x+y$，则 $s/2+\lambda+\sigma(s-1)=0$，即 $s=(\sigma-\lambda)/(\sigma+1/2)$。取 $\sigma=1$ 得 $x^{k+1}=y^{k+1}=\frac13(1-\lambda^k)$，违反度 $c(x^{k+1})=s-1=-\frac{1+2\lambda^k}{3}$，乘子更新为 $\lambda^{k+1}=(\lambda^k-1)/3$。

    与不动点相减得 $\lambda^{k+1}+\frac12=\frac13(\lambda^k+\frac12)$，故 $\lambda^k=-\frac12+\frac12(\frac13)^k$，$x^{k+1}=y^{k+1}=\frac12-\frac16(\frac13)^k$，违反度 $c(x^{k+1})=-(\frac13)^{k+1}$。罚因子一直固定为 $1$，违反度却按 $1/3$ 的比例趋于零，这只能由乘子收敛来解释。

    **结论**：$\lambda^k\to-1/2$、$(x^k,y^k)\to(1/2,1/2)$，误差每步按 $1/3$ 的比例下降。$\square$

## 习题

1. 对 $\min\frac12x^\top Qx$ s.t. $Ax=b$（$Q$ 对称正定），写出增广拉格朗日函数与 $x^{k+1}$ 的闭式解，并说明 $\sigma$ 增大时子问题为何变病态。
2. 若坚持取 $\lambda^k\equiv0$（即退回二次罚函数法），用命题 1.1 说明为什么固定 $\sigma$ 时违反度不会随 $k$ 趋于零。
3. 对 $\min -x^2$ s.t. $x=1$，验证 $\lambda^\ast=2$，并求出使 $x^\ast=1$ 成为 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点的罚因子门槛 $\bar\sigma$；再说明 $\sigma$ 不超过 $\bar\sigma$ 时定理 4.1 的结论为什么真的不成立。

??? note "习题答案"
    **1.** $L_\sigma=\frac12x^\top Qx+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|^2$，梯度条件为 $Qx+A^\top\lambda+\sigma A^\top(Ax-b)=0$，即 $(Q+\sigma A^\top A)x=\sigma A^\top b-A^\top\lambda^k$。$\sigma$ 增大时 $Q+\sigma A^\top A$ 的条件数与 $\sigma$ 同阶增长。

    **2.** $\lambda^k\equiv0$ 时每步子问题都是同一个二次罚函数，迭代不产生新点；命题 1.1 的渐近关系给出 $c_i\approx\lambda_i^\ast/\sigma$，固定 $\sigma$ 时这个量不随 $k$ 下降，要让违反度趋于零只能 $\sigma\to+\infty$。ALM 固定 $\sigma$ 时，乘子更新把有效乘子 $\lambda^k+\sigma_kc(x^{k+1})$ 推向 $\lambda^\ast$，违反度因此可以趋于零（见例 2）。

    **3.** KKT 条件为 $-2x+\lambda=0$ 与 $x=1$，故 $x^\ast=1$、$\lambda^\ast=2$。于是 $L_\sigma(x,2)=-x^2+2(x-1)+\frac{\sigma}{2}(x-1)^2$，其二阶导数为 $\sigma-2$，故 $\sigma>2$ 时 $x^\ast=1$ 是严格局部极小点，门槛 $\bar\sigma=2$。$\sigma=2$ 时 $L_2(x,2)\equiv-1$ 是常数，每一点都是极小点而 $c(x)=x-1$ 一般不零，所以此时定理 4.1 的结论确实失效。

## 相关页面

- 概览：[增广拉格朗日函数法](alm.md)
- 同组：[一般约束与收敛性](alm-general-constraints.md)、[基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 后续：[交替方向乘子法](admm.md)、[牛顿法](newton.md)

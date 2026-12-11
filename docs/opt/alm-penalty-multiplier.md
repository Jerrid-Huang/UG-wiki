# 二次罚函数与乘子更新

等式约束的增广拉格朗日函数法只有两件事：求增广拉格朗日函数的极小点、用违反度更新乘子。本页把这两件事拆开讲透。先说明二次罚函数为什么非要罚因子趋于无穷——违反度只能按 $1/\sigma$ 衰减；再引入增广拉格朗日函数，它把罚项的中心平移了 $\lambda/\sigma$，于是乘子可以接管可行性的责任，罚因子不必变大。随后由子问题的一阶条件读出乘子更新格式，给出「乘子精确时子问题的最优解就是原问题最优解」的二阶证明，最后讨论罚因子该怎样增长。

!!! tip "前置与后续"
    前置：[最优性条件](./optimality.md) 中的 KKT 条件与二阶充分条件、[对偶理论](./duality.md) 中的拉格朗日对偶函数。本页属于[增广拉格朗日函数法](alm.md) 这一组：[一般约束与收敛性](alm-general-constraints.md) 把结果推广到不等式约束并补上收敛性，[基追踪与对偶视角](alm-basis-pursuit-dual.md) 给出两个具体出口。

## 1. 二次罚函数与罚因子的困难

先固定记号。本页只讨论等式约束问题

$$\min_{x\in\mathbb{R}^n}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E,$$

其中 $E$ 是等式约束的下标集，$f$ 与 $c_i$ 至少连续可微；含不等式约束的情形留到[一般约束与收敛性](alm-general-constraints.md)。

!!! abstract "定义 1.1（二次罚函数）"
    设罚因子 $\sigma>0$，称

    $$P_E(x,\sigma)=f(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$$

    为等式约束问题的**二次罚函数**（quadratic penalty function）。它的极小点在 $\sigma\to+\infty$ 时趋向原问题的可行解。

罚因子的作用是把违反度换算成代价：$\sigma$ 越大，极小点越靠近可行域，但子问题的条件数也越差。

!!! abstract "命题 1.1（约束违反度与罚因子成反比）"
    设 $\sigma_k>0$，$x^k$ 是 $P_E(\cdot,\sigma_k)$ 的极小点，$x^k\to x^\ast$，且 $x^\ast$ 是原问题的最优解、$\lambda^\ast$ 是它的乘子，$x^\ast$ 处 LICQ 成立。则

    $$c_i(x^k)=\frac{\lambda_i^\ast}{\sigma_k}+o\Big(\frac{1}{\sigma_k}\Big),\qquad i\in E,$$

    即约束违反度只随 $1/\sigma_k$ 衰减；当 $\lambda_i^\ast\ne0$ 时必须有 $\sigma_k\to+\infty$ 才能让 $c_i(x^k)\to0$。

??? note "证明"
    **要证**：$c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$，即 $\sigma_kc_i(x^k)\to\lambda_i^\ast$ 对每个 $i\in E$ 成立。

    **已知**：$x^k$ 是定义 1.1 中 $P_E(\cdot,\sigma_k)$ 的极小点，$\sigma_k>0$；$x^k\to x^\ast$，且 $x^\ast$ 是原问题最优解、$\lambda^\ast$ 为其乘子；$x^\ast$ 处 LICQ 成立，即 $\{\nabla c_i(x^\ast)\}_{i\in E}$ 线性无关。

    **第一步（把“极小”换成代数）。** 这一步要消掉目标里的 $f$，只留下乘子与违反度的关系，后面才谈得上取极限。记 $\beta_i^k=\sigma_kc_i(x^k)$，由 $\nabla P_E(x^k,\sigma_k)=0$ 与原问题的 KKT 条件分别得

    $$B_k\beta^k=-\nabla f(x^k),\qquad B\lambda^\ast=-\nabla f(x^\ast),$$

    其中 $B_k$ 以 $\nabla c_i(x^k)$ 为列，$B$ 以 $\nabla c_i(x^\ast)$ 为列。

    **第二步（先证 $\beta^k$ 有界）。** 没有有界性就取不出收敛子列，所以先把这一步补上。由 LICQ，$B$ 列满秩，记 $\mu=\sigma_{\min}(B)>0$，则 $\|Bv\|_2\ge\mu\|v\|_2$；又 $\nabla c_i$ 连续、$x^k\to x^\ast$，故 $B_k\to B$，于是 $k$ 充分大时 $\|B_k-B\|_2\le\mu/2$，从而 $\|B_kv\|_2\ge\frac{\mu}{2}\|v\|_2$。取 $v=\beta^k$ 并用上式第一式：$\frac{\mu}{2}\|\beta^k\|_2\le\|B_k\beta^k\|_2=\|\nabla f(x^k)\|_2$，右端因 $\nabla f(x^k)\to\nabla f(x^\ast)$ 而有界，故 $\{\beta^k\}$ 有界。

    **第三步（聚点唯一，故全序列收敛）。** 有界序列必有收敛子列，设 $\beta^{k_j}\to\beta$。在 $B_{k_j}\beta^{k_j}=-\nabla f(x^{k_j})$ 中令 $j\to\infty$：右边趋于 $-\nabla f(x^\ast)$，左边趋于 $B\beta$（一个因子有界、一个因子收敛），故 $B\beta=-\nabla f(x^\ast)$。与 $B\lambda^\ast=-\nabla f(x^\ast)$ 相减得 $B(\beta-\lambda^\ast)=0$，列满秩给出 $\beta=\lambda^\ast$：所有聚点都等于 $\lambda^\ast$，所以整个序列收敛，$\beta^k\to\lambda^\ast$。

    **第四步（除以 $\sigma_k$）。** 这一步是纯代数，只用到 $\sigma_k>0$ 这个非零常数因子：$c_i(x^k)=\sigma_k^{-1}\beta_i^k=\lambda_i^\ast/\sigma_k+\sigma_k^{-1}(\beta_i^k-\lambda_i^\ast)$，而 $\beta_i^k-\lambda_i^\ast\to0$，故末项为 $o(1/\sigma_k)$。

    **结论**：$c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$，即 $|c_i(x^k)|\sim|\lambda_i^\ast|/\sigma_k$；$\lambda_i^\ast\ne0$ 时必须 $\sigma_k\to+\infty$，违反度才会趋于零。$\square$

所以二次罚函数法必须让罚因子持续增大。随之增大的是 $\nabla^2P_E$ 中 $\sigma\sum_{i\in E}\nabla c_i\nabla c_i^\top$ 这一项，子问题的条件数随之恶化，这就是二次罚函数法的数值困难：可行性的唯一来源是不断增大的 $\sigma$，路径只有一条，而且代价越来越高。

## 2. 增广拉格朗日函数

!!! abstract "定义 2.1（等式约束问题的增广拉格朗日函数）"
    设乘子 $\lambda=(\lambda_i)_{i\in E}$，罚因子 $\sigma>0$，称

    $$L_\sigma(x,\lambda)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$$

    为**增广拉格朗日函数**（augmented Lagrangian function）。它是拉格朗日函数再添上等式约束的二次罚项。

对每个约束配方可以看出：$\lambda_ic_i(x)+\frac{\sigma}{2}c_i^2(x)=\frac{\sigma}{2}\big(c_i(x)+\frac{\lambda_i}{\sigma}\big)^2-\frac{\lambda_i^2}{2\sigma}$。也就是说，乘子项等价于把罚项的中心由 $c_i=0$ 平移到 $c_i=-\lambda_i/\sigma$，而且不破坏光滑性。与罚函数相比，这个平移是“免费”的：只要 $\lambda$ 接近最优乘子，有限的 $\sigma$ 就能给出满足约束的极小点。

三种方法因此可以串成一条线：取 $\lambda\equiv0$ 就是二次罚函数法；只更新 $\lambda$ 而不加罚项（$\sigma\to0$）就是拉格朗日对偶上升，它的子问题可能没有下界；ALM 介于两者之间，罚项保证子问题有极小点，乘子保证违反度不必靠 $\sigma\to+\infty$ 来压。文献中把后者称为**乘子法**（multiplier method）。

## 3. 乘子的更新格式

第 $k$ 步固定 $\sigma_k$ 与 $\lambda^k$，求 $L_{\sigma_k}(\cdot,\lambda^k)$ 的近似极小点 $x^{k+1}$。它对 $x$ 的梯度条件是

$$\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0.$$

把它与原问题的 KKT 条件并列，就得到乘子该怎样更新。

!!! abstract "命题 3.1（乘子与违反度的一致性条件）"
    设 $x^{k+1}$ 满足上式，$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子，$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关。若 $x^{k+1}=x^\ast$，则

    $$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1}),\qquad i\in E.$$

??? note "证明"
    **要证**：在 $x^{k+1}=x^\ast$ 处有 $\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$，$i\in E$。

    **已知**：$x^{k+1}$ 满足子问题的梯度条件 $\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=0$（第 3 节第一式）；$x^\ast$ 是原问题最优解、$\lambda^\ast$ 为其乘子；$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关；且 $x^{k+1}=x^\ast$，$\sigma_k>0$。

    **第一步（并排两个一阶条件）。** 只有把“子问题的稳定点条件”与“原问题的 KKT 条件”写在一起，才看得出两者差在哪里。它们分别是

    $$\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0,\qquad \nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0.$$

    **第二步（代入 $x^{k+1}=x^\ast$ 后相减）。** 这一步没有技巧：代入后 $\nabla f$ 项相同、每个 $\nabla c_i$ 的自变量也相同，逐项作差只剩系数乘 $\nabla c_i(x^{k+1})$，即 $\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast\big)\nabla c_i(x^{k+1})=0$。

    **第三步（用线性无关读出系数）。** 线性无关在这里的准确形式是：若 $\sum_i a_i\nabla c_i(x^{k+1})=0$ 则一切 $a_i=0$。取 $a_i=\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast$，即知这些系数全为零。

    **结论**：$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$。于是把更新式取成 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$，就是在 $x^{k+1}\ne x^\ast$ 时把这个恒等式当作近似使用。$\square$

于是迭代可以写成一个很短的循环：以 $x^k$ 为初始点，求 $L_{\sigma_k}(\cdot,\lambda^k)$ 的近似极小点 $x^{k+1}$，满足 $\|\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)\|\le\eta_k$；若 $\|c(x^{k+1})\|\le\varepsilon$ 则停机并返回 $(x^{k+1},\lambda^k)$；否则更新 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$，并按 $\sigma_{k+1}=\rho\sigma_k$ 放大罚因子。

## 4. 乘子精确时子问题的极小点

!!! abstract "定理 4.1（乘子精确时 $x^*$ 是增广拉格朗日的严格局部极小点）"
    设问题只有等式约束，$x^*$ 满足 LICQ 与二阶充分条件：记 $J=J_c(x^*)$、$H=\nabla^2f(x^*)+\sum_{i\in E}\lambda_i^*\nabla^2c_i(x^*)$，存在 $\mu>0$ 使

    $$\boldsymbol{z}^{\top}H\boldsymbol{z}\ \ge\ \mu\|\boldsymbol{z}\|_2^2\qquad\text{对一切}\ \boldsymbol{z}\in\ker J\ \text{成立}.$$

    则存在 $\bar\sigma>0$，使一切 $\sigma\ge\bar\sigma$ 都有 $x^*$ 是 $L_\sigma(\cdot,\lambda^*)$ 的**严格局部极小点**；特别地，子问题若在 $x^*$ 的该邻域内求解，其解必是 $x^*$。

??? note "证明"
    **要证**：存在 $\bar\sigma$，使 $\sigma\ge\bar\sigma$ 时 $\nabla_xL_\sigma(x^*,\lambda^*)=\boldsymbol{0}$ 且 $\nabla^2_{xx}L_\sigma(x^*,\lambda^*)\succ0$（正定即给出严格局部极小）。

    **已知**：$L_\sigma(x,\lambda^*)=f(x)+\sum_{i\in E}\lambda_i^*c_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$（定义 2.1）；$x^*$ 可行（$c_i(x^*)=0$）且满足 KKT 条件 $\nabla f(x^*)+\sum_{i\in E}\lambda_i^*\nabla c_i(x^*)=\boldsymbol{0}$；LICQ 给出 $J$ 行满秩，故 $\|J^{\dagger}\|_2<\infty$；二阶充分条件即上面的 $\mu$。

    **第一步（梯度为零）。** 在 $x^*$ 处 $c_i(x^*)=0$，故 $\nabla_xL_\sigma(x^*,\lambda^*)=\nabla f(x^*)+\sum_{i\in E}\lambda_i^*\nabla c_i(x^*)=\boldsymbol{0}$，与 $\sigma$ 无关。这一步说明 $x^*$ 对每个 $\sigma$ 都是稳定点，下面的工作全在二阶项上。

    **第二步（写出海瑟矩阵）。** 直接求导得

    $$\nabla^2_{xx}L_\sigma(x^*,\lambda^*)=H+\sigma J^{\top}J.$$

    与 $\sigma$ 有关的只有半正定的 $\sigma J^{\top}J$，它在 $\ker J$ 上为零、在 $\ker J$ 的正交补上"无限大"。诀窍是把任意方向拆成这两块。

    **第三步（把方向拆成 $\ker J$ 与正交补两块）。** 对任意 $\boldsymbol{z}$ 令 $\boldsymbol{z}_T=\Pi_{\ker J}\boldsymbol{z}$、$\boldsymbol{z}_N=\boldsymbol{z}-\boldsymbol{z}_T=J^{\dagger}J\boldsymbol{z}$，则 $J\boldsymbol{z}=J\boldsymbol{z}_N$、$\|\boldsymbol{z}_N\|_2\le\|J^{\dagger}\|_2\|J\boldsymbol{z}_N\|_2$。记 $C=\|H\|_2$，展开

    $$\boldsymbol{z}^{\top}H_\sigma\boldsymbol{z}=\boldsymbol{z}^{\top}H\boldsymbol{z}+\sigma\|J\boldsymbol{z}\|_2^2\ \ge\ \mu\|\boldsymbol{z}_T\|_2^2-2C\|\boldsymbol{z}_T\|_2\|\boldsymbol{z}_N\|_2-C\|\boldsymbol{z}_N\|_2^2+\sigma\|J\boldsymbol{z}_N\|_2^2,$$

    其中第一项用了二阶充分条件（$\boldsymbol{z}_T\in\ker J$），后三项来自 $H$ 的展开与 $\sigma J^{\top}J$。

    **第四步（取足够大的 $\sigma$，把交叉项吸收掉）。** 由 $2ab\le\frac{\mu}{2}a^2+\frac{2C^2}{\mu}b^2$ 得

    $$\boldsymbol{z}^{\top}H_\sigma\boldsymbol{z}\ \ge\ \frac{\mu}{2}\|\boldsymbol{z}_T\|_2^2+\Big(\frac{\sigma}{\|J^{\dagger}\|_2^2}-C-\frac{2C^2}{\mu}\Big)\|\boldsymbol{z}_N\|_2^2 .$$

    于是取 $\bar\sigma=\|J^{\dagger}\|_2^2\big(C+\frac{2C^2}{\mu}+\frac{\mu}{2}\big)$，则 $\sigma\ge\bar\sigma$ 时 $\boldsymbol{z}^{\top}H_\sigma\boldsymbol{z}\ge\frac{\mu}{2}(\|\boldsymbol{z}_T\|_2^2+\|\boldsymbol{z}_N\|_2^2)=\frac{\mu}{2}\|\boldsymbol{z}\|_2^2>0$（$\boldsymbol{z}\ne\boldsymbol{0}$），即 $H_\sigma$ 正定。

    **结论**：$\sigma\ge\bar\sigma$ 时 $\nabla_xL_\sigma(x^*,\lambda^*)=\boldsymbol{0}$、$\nabla^2_{xx}L_\sigma(x^*,\lambda^*)\succeq\frac{\mu}{2}I\succ0$，故 $x^*$ 是 $L_\sigma(\cdot,\lambda^*)$ 的严格局部极小点。$\square$

    **注（为什么不能只假设"乘子精确"）。** 若只要求 $x^{k+1}$ 是 $L_{\sigma_k}(\cdot,\lambda^*)$ 的任意稳定点、$\sigma_k$ 任意，结论会假：取 $\min -x^2$ s.t. $x=1$（$x^*=1$、$\lambda^*=2$），则 $\sigma=2$ 时 $L_2(x,2)=-x^2+2(x-1)+(x-1)^2\equiv-1$ 是常数，每一点都是稳定点，而 $c(x)=x-1\ne0$。上面把"$\sigma$ 足够大"与"二阶充分条件"显式写进前提，正是为了排除这种退化；同时这也解释了第 5 节里 $\sigma$ 可以固定（只要够大），而不必趋于无穷。

## 5. 罚因子的增长节奏

$\sigma_k$ 不该增长太快：罚因子越大，$L_{\sigma_k}$ 关于 $x$ 的海瑟（Hessian）矩阵条件数越大，子问题越难解；同时 $\sigma_{k+1}$ 与 $\sigma_k$ 相差过大时，前一步的解 $x^k$ 也不再是好的初始点，热启动失效。它也不该增长太慢：惩罚不足，整体收敛速度会明显变慢。实用做法是把 $\rho$ 控制在 $[2,10]$ 内；由于乘子承担了可行性的主要责任，很多实现干脆固定 $\sigma$；[基追踪与对偶视角](alm-basis-pursuit-dual.md) 中的数值现象表明，固定罚因子同样能收敛。

## 例题

!!! example "例 1.1（同一罚因子下罚函数与增广拉格朗日函数的比较）"
    考虑 $\min x+\sqrt3\,y$ s.t. $x^2+y^2=1$，最优解为 $x^\ast=(-1/2,-\sqrt3/2)$，对应乘子 $\lambda^\ast=1$。取 $\sigma=2$，分别求二次罚函数与增广拉格朗日函数（$\lambda=0.9$）的极小点。

??? note "解答"
    由 $\nabla f=(1,\sqrt3)$、$\nabla c=2x=(-1,-\sqrt3)$ 知 $f+\lambda c$ 在 $x^\ast$ 处的梯度为 $(1-\lambda)(1,\sqrt3)$，故 $\lambda^\ast=1$。两函数在极小点处都满足 $y=\sqrt3x$，记 $c=4x^2-1$，梯度方程都化为

    $$1+2x(\lambda+2c)=0.$$

    取 $\lambda=0.9$ 得 $16x^3-2.2x+1=0$，解得 $x\approx-0.5100$，违反度 $|4x^2-1|\approx0.0403$，到最优解的距离约 $0.02$。取 $\lambda=0$（二次罚函数）得 $16x^3-4x+1=0$，解得 $x\approx-0.5957$，违反度约 $0.4197$，距离约 $0.1915$。同样的 $\sigma=2$，乘子接近最优值后违反度小了一个量级。

    **结论**：$\lambda=0.9$ 时极小点为 $(-0.5100,-0.8833)$，罚函数情形为 $(-0.5957,-1.0319)$；差别全部来自乘子项。$\square$

!!! example "例 1.2（固定罚因子下的三步迭代）"
    用 ALM 解 $\min\frac12(x^2+y^2)$ s.t. $x+y=1$，取 $\sigma=1$、$\lambda^0=0$，写出 $x^k$、$\lambda^k$ 的通项。

??? note "解答"
    $L_\sigma=\frac12(x^2+y^2)+\lambda(x+y-1)+\frac{\sigma}{2}(x+y-1)^2$。两个偏导方程相减得 $x=y$，记 $s=x+y$，则 $s/2+\lambda+\sigma(s-1)=0$，即 $s=(\sigma-\lambda)/(\sigma+1/2)$。取 $\sigma=1$ 得 $s=\frac23(1-\lambda)$，于是 $x=y=\frac13(1-\lambda)$，违反度 $c=s-1=-\frac{1+2\lambda}{3}$，乘子更新为 $\lambda^{k+1}=(\lambda^k-1)/3$。

    与不动点相减得 $\lambda^{k+1}+\frac12=\frac13(\lambda^k+\frac12)$，故 $\lambda^k=-\frac12+\frac12(\frac13)^k$，$x^k=y^k=\frac12-\frac16(\frac13)^k$，违反度为 $-(\frac13)^{k+1}$。罚因子一直固定为 $1$，违反度却按 $1/3$ 的比例趋于零，这只能由乘子收敛来解释。

    **结论**：$\lambda^k\to-1/2$、$(x^k,y^k)\to(1/2,1/2)$，线性收敛比为 $1/3$。$\square$

## 习题

1. 对 $\min\frac12x^\top Qx$ s.t. $Ax=b$（$Q$ 对称正定），写出增广拉格朗日函数与 $x^{k+1}$ 的闭式解，并说明 $\sigma$ 增大时子问题为何变病态。
2. 若坚持取 $\lambda^k\equiv0$（即退回二次罚函数法），用命题 1.1 说明为什么 $\sigma$ 固定时违约度不会随 $k$ 趋于零。
3. 对 $\min -x^2$ s.t. $x=1$，验证 $\lambda^\ast=2$，并求出使 $x^\ast=1$ 成为 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点的罚因子门槛 $\bar\sigma$；再说明 $\sigma$ 不超过 $\bar\sigma$ 时定理 4.1 的结论为什么真的不成立。

??? note "习题答案"
    **1.** $L_\sigma=\frac12x^\top Qx+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|^2$，梯度条件为 $Qx+A^\top\lambda+\sigma A^\top(Ax-b)=0$，即 $(Q+\sigma A^\top A)x=\sigma A^\top b-A^\top\lambda^k$。$\sigma$ 增大时 $Q+\sigma A^\top A$ 的条件数与 $\sigma$ 同阶增长。

    **2.** $\lambda^k\equiv0$ 时命题 1.1 给出 $c_i(x^k)\approx\lambda_i^\ast/\sigma$，违约度停在 $|\lambda_i^\ast|/\sigma$ 这一量级，不随 $k$ 下降；ALM 里 $\lambda^k\to\lambda^\ast$，同一公式给出 $c_i(x^k)\approx(\lambda_i^\ast-\lambda_i^k)/\sigma_k\to0$。

    **3.** KKT 条件为 $-2x+\lambda=0$ 与 $x=1$，故 $x^\ast=1$、$\lambda^\ast=2$。于是 $L_\sigma(x,2)=-x^2+2(x-1)+\frac{\sigma}{2}(x-1)^2$，其二阶导数为 $\sigma-2$，故 $\sigma>2$ 时 $x^\ast=1$ 是严格局部极小点，门槛 $\bar\sigma=2$。$\sigma=2$ 时 $L_2(x,2)\equiv-1$ 是常数，每个点都是极小点而 $c(x)=x-1$ 一般不零，正是定理 4.1 的注里的退化情形。

## 相关页面

- 概览：[增广拉格朗日函数法](alm.md)
- 兄弟页：[一般约束与收敛性](alm-general-constraints.md)、[基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 先修：[最优性条件](./optimality.md)、[对偶理论](./duality.md)
- 后续：[交替方向乘子法](./admm.md)、[牛顿法](./newton.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)、[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)
- 相关：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)

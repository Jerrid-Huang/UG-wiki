# 增广拉格朗日函数法

二次罚函数法把约束违反度写进目标函数，却要求罚因子趋于无穷才能得到可行解；而罚因子一大，子问题就变得病态。增广拉格朗日函数法（augmented Lagrangian method，ALM）在拉格朗日函数上加上同样的二次罚项，再用子问题的解更新乘子：罚因子取有限值，约束违反度仍然收敛到零。本页给出等式约束与不等式约束的增广拉格朗日函数与迭代格式，说明它与罚函数法、乘子法的关系，并以基追踪问题为例讨论收敛性。

!!! tip "前置与后续"
    前置：[最优性条件](./optimality.md) 中的 KKT 条件、[对偶理论](./duality.md) 中的对偶函数与 Slater 条件，以及 [梯度类方法与加速](./gradient-accelerated.md) 中的邻近算子。后续：[对偶算法](./dual-algorithms.md) 讨论对偶问题的近似点方法，[牛顿法](./newton.md) 提供子问题的二阶解法；在此基础上，交替方向乘子法（ADMM）把 ALM 与变量分裂结合成可分块的迭代。

## 1. 二次罚函数的困难与增广拉格朗日函数

本页讨论约束优化问题

$$\min_{x\in\mathbb{R}^n}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E;\qquad c_i(x)\le0,\ i\in I,$$

其中 $E$ 与 $I$ 分别是等式约束与不等式约束的下标集，$f$ 与 $c_i$ 至少连续可微。$I=\varnothing$ 时问题只有等式约束。

### 1.1 二次罚函数为什么需要无限大的罚因子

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
    
    **第四步（除以 $\sigma_k$）。** 这一步是纯代数，“显然”的原因只是 $\sigma_k>0$ 为非零常数因子：$c_i(x^k)=\sigma_k^{-1}\beta_i^k=\lambda_i^\ast/\sigma_k+\sigma_k^{-1}(\beta_i^k-\lambda_i^\ast)$，而 $\beta_i^k-\lambda_i^\ast\to0$，故末项为 $o(1/\sigma_k)$。
    
    **结论**：$c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$，即 $|c_i(x^k)|\sim|\lambda_i^\ast|/\sigma_k$；$\lambda_i^\ast\ne0$ 时必须 $\sigma_k\to+\infty$，违反度才会趋于零。$\square$

所以二次罚函数法必须让罚因子持续增大。随之增大的是 $\nabla^2P_E$ 中 $\sigma\sum_{i\in E}\nabla c_i\nabla c_i^\top$ 这一项，子问题的条件数随之恶化，这就是讲义 p.11 所说的数值困难：路径只有一条，而且代价越来越高。

### 1.2 增广拉格朗日函数及其与罚函数、乘子法的关系

!!! abstract "定义 1.2（等式约束问题的增广拉格朗日函数）"
    设乘子 $\lambda=(\lambda_i)_{i\in E}$，罚因子 $\sigma>0$，称
    
    $$L_\sigma(x,\lambda)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$$
    
    为**增广拉格朗日函数**（augmented Lagrangian function）。它是拉格朗日函数再添上等式约束的二次罚项。

对每个约束配方可以看出：$\lambda_ic_i(x)+\frac{\sigma}{2}c_i^2(x)=\frac{\sigma}{2}\big(c_i(x)+\frac{\lambda_i}{\sigma}\big)^2-\frac{\lambda_i^2}{2\sigma}$。也就是说，乘子项等价于把罚项的中心由 $c_i=0$ 平移到 $c_i=-\lambda_i/\sigma$，而且不破坏光滑性。与罚函数相比，这个平移是“免费”的：只要 $\lambda$ 接近最优乘子，有限的 $\sigma$ 就能给出满足约束的极小点。

三种方法因此可以串成一条线：取 $\lambda\equiv0$ 就是二次罚函数法；只更新 $\lambda$ 而不加罚项（$\sigma\to0$）就是拉格朗日对偶上升，它的子问题可能没有下界；ALM 介于两者之间，罚项保证子问题有极小点，乘子保证违反度不必靠 $\sigma\to+\infty$ 来压。经典文献里把后者称为**乘子法**（multiplier method）。

## 2. 等式约束问题的算法

### 2.1 乘子的更新格式

第 $k$ 步固定 $\sigma_k$ 与 $\lambda^k$，求 $L_{\sigma_k}(\cdot,\lambda^k)$ 的近似极小点 $x^{k+1}$。它对 $x$ 的梯度条件是

$$\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0.$$

把它与原问题的 KKT 条件并列，就得到乘子该怎样更新。

!!! abstract "命题 2.1（乘子与违反度的一致性条件）"
    设 $x^{k+1}$ 满足上式，$x^\ast$ 是原问题的最优解、$\lambda^\ast$ 为其乘子，$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关。若 $x^{k+1}=x^\ast$，则
    
    $$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1}),\qquad i\in E.$$

??? note "证明"
    **要证**：在 $x^{k+1}=x^\ast$ 处有 $\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$，$i\in E$。
    
    **已知**：$x^{k+1}$ 满足子问题的梯度条件 $\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)=0$（2.1 节第一式）；$x^\ast$ 是原问题最优解、$\lambda^\ast$ 为其乘子；$x^{k+1}$ 处 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关；且 $x^{k+1}=x^\ast$，$\sigma_k>0$。
    
    **第一步（并排两个一阶条件）。** 只有把“子问题的稳定点条件”与“原问题的 KKT 条件”写在一起，才看得出两者差在哪里。它们分别是
    
    $$\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0,\qquad \nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0.$$
    
    **第二步（代入 $x^{k+1}=x^\ast$ 后相减）。** 这一步没有技巧：代入后 $\nabla f$ 项相同、每个 $\nabla c_i$ 的自变量也相同，逐项作差只剩系数乘 $\nabla c_i(x^{k+1})$，即 $\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast\big)\nabla c_i(x^{k+1})=0$。
    
    **第三步（用线性无关读出系数）。** 线性无关在这里的准确形式是：若 $\sum_i a_i\nabla c_i(x^{k+1})=0$ 则一切 $a_i=0$。取 $a_i=\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast$，即知这些系数全为零。
    
    **结论**：$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$。于是把更新式取成 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$，就是在 $x^{k+1}\ne x^\ast$ 时把这个恒等式当作近似使用。$\square$

!!! abstract "定理 2.1（乘子精确时 $x^*$ 是增广拉格朗日的严格局部极小点）"
    设问题只有等式约束，$x^*$ 满足 LICQ 与二阶充分条件：记 $J=J_c(x^*)$、$H=\nabla^2f(x^*)+\sum_{i\in E}\lambda_i^*\nabla^2c_i(x^*)$，存在 $\mu>0$ 使
    
    $$\boldsymbol{z}^{\top}H\boldsymbol{z}\ \ge\ \mu\|\boldsymbol{z}\|_2^2\qquad\text{对一切}\ \boldsymbol{z}\in\ker J\ \text{成立}.$$
    
    则存在 $\bar\sigma>0$，使一切 $\sigma\ge\bar\sigma$ 都有 $x^*$ 是 $L_\sigma(\cdot,\lambda^*)$ 的**严格局部极小点**；特别地，子问题若在 $x^*$ 的该邻域内求解，其解必是 $x^*$。

??? note "证明"
    **要证**：存在 $\bar\sigma$，使 $\sigma\ge\bar\sigma$ 时 $\nabla_xL_\sigma(x^*,\lambda^*)=\boldsymbol{0}$ 且 $\nabla^2_{xx}L_\sigma(x^*,\lambda^*)\succ0$（正定即给出严格局部极小）。
    
    **已知**：$L_\sigma(x,\lambda^*)=f(x)+\sum_{i\in E}\lambda_i^*c_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$（定义 1.2）；$x^*$ 可行（$c_i(x^*)=0$）且满足 KKT 条件 $\nabla f(x^*)+\sum_{i\in E}\lambda_i^*\nabla c_i(x^*)=\boldsymbol{0}$；LICQ 给出 $J$ 行满秩，故 $\|J^{\dagger}\|_2<\infty$；二阶充分条件即上面的 $\mu$。
    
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
    
    **注（为什么不能只假设"乘子精确"）。** 若只要求 $x^{k+1}$ 是 $L_{\sigma_k}(\cdot,\lambda^*)$ 的任意稳定点、$\sigma_k$ 任意，结论会假：取 $\min -x^2$ s.t. $x=1$（$x^*=1$、$\lambda^*=2$），则 $\sigma=2$ 时 $L_2(x,2)=-x^2+2(x-1)+(x-1)^2\equiv-1$ 是常数，每一点都是稳定点，而 $c(x)=x-1\ne0$。上面把"$\sigma$ 足够大"与"二阶充分条件"显式写进前提，正是为了排除这种退化；同时这也解释了 2.2 节里 $\sigma$ 可以固定（只要够大），而不必趋于无穷。

于是迭代可以写成一个很短的循环：以 $x^k$ 为初始点，求 $L_{\sigma_k}(\cdot,\lambda^k)$ 的近似极小点 $x^{k+1}$，满足 $\|\nabla_xL_{\sigma_k}(x^{k+1},\lambda^k)\|\le\eta_k$；若 $\|c(x^{k+1})\|\le\varepsilon$ 则停机并返回 $(x^{k+1},\lambda^k)$；否则更新 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$，并按 $\sigma_{k+1}=\rho\sigma_k$ 放大罚因子。

### 2.2 罚因子的增长节奏

$\sigma_k$ 不该增长太快：罚因子越大，$L_{\sigma_k}$ 关于 $x$ 的海瑟（Hessian）矩阵条件数越大，子问题越难解；同时 $\sigma_{k+1}$ 与 $\sigma_k$ 相差过大时，前一步的解 $x^k$ 也不再是好的初始点，热启动失效。它也不该增长太慢：惩罚不足，整体收敛速度会明显变慢。实用做法是把 $\rho$ 控制在 $[2,10]$ 内；由于乘子承担了可行性的主要责任，很多实现干脆固定 $\sigma$，讲义 p.24 的基追踪实验表明固定罚因子同样能收敛。

## 3. 一般约束问题

### 3.1 松弛变量与增广拉格朗日函数

含不等式约束时，先用松弛变量 $s_i\ge0$ 把 $c_i(x)\le0$ 改写成等式：

$$\min_{x,s}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E;\qquad c_i(x)+s_i=0,\ s_i\ge0,\ i\in I.$$

!!! abstract "定义 3.1（一般约束问题的增广拉格朗日函数）"
    记 $p(x,s)=\sum_{i\in E}c_i^2(x)+\sum_{i\in I}(c_i(x)+s_i)^2$，$\lambda$ 对应等式约束，$\mu$ 对应不等式约束。称
    
    $$L_\sigma(x,s,\lambda,\mu)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\sum_{i\in I}\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}p(x,s),\qquad s_i\ge0,\ i\in I$$
    
    为一般约束问题的增广拉格朗日函数。

### 3.2 消去松弛变量

!!! abstract "引理 3.1（关于松弛变量的闭式极小点）"
    固定 $x,\sigma,\mu$，内层问题 $\min_{s\ge0}\sum_{i\in I}\big[\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}(c_i(x)+s_i)^2\big]$ 的唯一极小点为
    
    $$s_i=\max\Big\{-\frac{\mu_i}{\sigma}-c_i(x),\ 0\Big\},\qquad i\in I.$$

??? note "推导"
    **目标**：对每个 $i\in I$ 求使 $\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}(c_i(x)+s_i)^2$ 最小且 $s_i\ge0$ 的 $s_i$，并说明它唯一。
    
    **已知**：$x,\sigma,\mu$ 固定、$\sigma>0$；定义 3.1 内层问题的求和关于 $i\in I$ 可分；每个被加项是关于 $s_i$ 的严格凸二次函数。
    
    **第一步（换元，把约束搬到变量上）。** 求和可分离，故 $|I|$ 个一维问题各自独立，只需逐个求解；令 $t_i=c_i(x)+s_i$，则 $s_i\ge0$ 等价于 $t_i\ge c_i(x)$，被加项变成 $g_i(t)=\mu_it+\frac{\sigma}{2}t^2$。严格凸保证极小点唯一，剩下只是判断它在不在可行区间 $[c_i(x),+\infty)$ 里。
    
    **第二步（无约束极小点落在区间内就直接取）。** $g_i'(t)=\mu_i+\sigma t$，无约束极小点 $t_i^\ast=-\mu_i/\sigma$。若 $t_i^\ast\ge c_i(x)$，它属于可行区间且 $g_i$ 在它左侧递减、右侧递增，就是极小点。
    
    **第三步（落在区间外则取端点）。** 若 $t_i^\ast<c_i(x)$，即 $\mu_i+\sigma c_i(x)>0$，则对一切 $t\ge c_i(x)$ 有 $g_i'(t)=\mu_i+\sigma t\ge\mu_i+\sigma c_i(x)>0$，$g_i$ 在可行区间上严格递增，下确界在左端点取到：$t_i=c_i(x)$。
    
    **第四步（合写并减回 $c_i(x)$）。** 两种情形合起来是 $t_i=\max\{c_i(x),-\mu_i/\sigma\}$，减去 $c_i(x)$ 得 $s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$，即把 $-c_i(x)$ 截断到 $[0,+\infty)$。由这个表达式还读出 $s_i>0\iff\mu_i+\sigma c_i(x)<0$，这条等价关系下一节的推导要用。
    
    **结论**：$s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$，且 $s_i>0$ 当且仅当 $\mu_i+\sigma c_i(x)<0$，故 $s_i$ 与 $\mu_i+\sigma c_i(x)$ 不能同时为正。$\square$

!!! abstract "命题 3.1（消元后的乘子更新）"
    把引理 3.1 的 $s^{k+1}$ 代回，乘子的更新格式为
    
    $$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})\ (i\in E),\qquad \mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}\ (i\in I).$$

??? note "推导"
    **目标**：由消去 $s$ 后子问题关于 $x$ 的最优性条件，读出乘子 $\lambda^{k+1}$、$\mu^{k+1}$ 的更新式，并验证互补松弛。
    
    **已知**：引理 3.1（$s^{k+1}$ 的闭式解，以及 $s_i^{k+1}>0\iff\mu_i^k+\sigma_kc_i(x^{k+1})<0$）；定义 3.1 的增广拉格朗日函数；原问题的 KKT 条件（稳定性与互补松弛）。
    
    **第一步（写出消元后子问题的稳定性条件）。** 消去 $s$ 后对 $x$ 求稳定点，条件与 KKT 的稳定性条件同形，这就是能把两边的“系数”对上的原因：
    
    $$0=\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})+\sum_{i\in I}\big(\mu_i^k+\sigma_k(c_i(x^{k+1})+s_i^{k+1})\big)\nabla c_i(x^{k+1}).$$
    
    **第二步（与 KKT 对照，读出等式乘子）。** 原问题的 KKT 稳定性条件是 $0=\nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)+\sum_{i\in I}\mu_i^\ast\nabla c_i(x^\ast)$，与上式逐项对得上；ALM 的做法就是把上式里每个约束“自带”的系数认作新乘子，于是 $\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})$（$i\in E$），$\mu_i^{k+1}=\mu_i^k+\sigma_k\big(c_i(x^{k+1})+s_i^{k+1}\big)$（$i\in I$）。
    
    **第三步（不等式乘子分两种情形，$\max$ 的来源）。** 关键是把 $\mu^{k+1}$ 化成只含 $c_i(x^{k+1})$ 的形式，这要靠引理 3.1 的等价关系。若 $s_i^{k+1}>0$，则 $\mu_i^k+\sigma_kc_i(x^{k+1})<0$，且闭式解给出 $\sigma_k\big(c_i(x^{k+1})+s_i^{k+1}\big)=-\mu_i^k$，故 $\mu_i^{k+1}=0$，而这恰等于 $\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$（括号内为负）。若 $s_i^{k+1}=0$，则 $\mu_i^k+\sigma_kc_i(x^{k+1})\ge0$，故 $\mu_i^{k+1}=\mu_i^k+\sigma_kc_i(x^{k+1})\ge0$，也等于同一个 $\max$。两种情形的并恰覆盖一切可能，故 $\max$ 式与定义等价。
    
    **第四步（互补松弛）。** 第一种情形有 $s_i^{k+1}>0$ 而 $\mu_i^{k+1}=0$，第二种有 $s_i^{k+1}=0$；两种都给出 $\mu_i^{k+1}s_i^{k+1}=0$。
    
    **结论**：$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})$、$\mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$，且互补松弛自动成立；把 $s^{k+1}$ 代回定义 3.1（对 $s$ 的内层极小值为 $\frac{\sigma}{2}\big[(\max\{0,\mu_i/\sigma+c_i(x)\})^2-(\mu_i/\sigma)^2\big]$，两种情形分别代入即得）就得到定义 3.2 的紧凑形式。$\square$

### 3.3 纯不等式情形的紧凑形式

当 $E=\varnothing$ 时，把引理 3.1 的消元结果并入定义 3.1，得到只含 $x$ 的光滑函数，也就是讲义 p.18 使用的凸问题 ALM 形式。

!!! abstract "定义 3.2（凸不等式约束问题的增广拉格朗日函数）"
    对凸问题 $\min f(x)$ s.t. $c_i(x)\le0,\ i=1,\dots,m$，定义
    
    $$L_\sigma(x,\lambda)=f(x)+\frac{\sigma}{2}\sum_{i=1}^m\Big(\big(\max\{\lambda_i/\sigma+c_i(x),0\}\big)^2-\frac{\lambda_i^2}{\sigma^2}\Big),$$
    
    迭代格式为 $x^{k+1}\approx\arg\min_xL_{\sigma_k}(x,\lambda^k)$ 与 $\lambda^{k+1}=\max\{0,\lambda^k+\sigma_kc(x^{k+1})\}$。其中 $\max$ 项正是引理 3.1 消去 $s$ 后留下的投影结构。

## 4. 不精确子问题与收敛性

### 4.1 子问题的不精确条件

!!! abstract "定义 4.1（不精确条件）"
    记 $\phi_k(x)=L_{\sigma_k}(x,\lambda^k)$。若近似解 $x^{k+1}$ 满足
    
    $$\phi_k(x^{k+1})-\inf\phi_k\le\frac{\varepsilon_k^2}{2\sigma_k},\qquad \varepsilon_k\ge0,\qquad\sum_{k=1}^\infty\varepsilon_k<+\infty,$$
    
    则称 $x^{k+1}$ 满足**不精确条件**（inexact condition）。其中的 $\inf\phi_k$ 未知，因此这个条件不能直接验证。

!!! abstract "命题 4.1（强凸情形下可验证的不精确条件）"
    若 $\phi_k$ 是 $\alpha$-强凸的，则对任意 $x$ 与 $g\in\partial\phi_k(x)$ 有 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\operatorname{dist}^2(0,\partial\phi_k(x))$。特别地，只要 $\operatorname{dist}(0,\partial\phi_k(x^{k+1}))\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$，$x^{k+1}$ 就满足定义 4.1 的不精确条件。

??? note "证明"
    **要证**：$\phi_k$ 为 $\alpha$-强凸时，对任意 $x$ 与 $g\in\partial\phi_k(x)$ 有 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|_2^2$；对 $g$ 取下确界得距离形式，再代入 $\operatorname{dist}\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$ 即得定义 4.1 的不精确条件。
    
    **已知**：$\phi_k=L_{\sigma_k}(\cdot,\lambda^k)$ 为 $\alpha$-强凸，即对一切 $y$ 有 $\phi_k(y)\ge\phi_k(x)+g^\top(y-x)+\frac{\alpha}{2}\|y-x\|_2^2$，其中 $g\in\partial\phi_k(x)$ 任取；定义 4.1 的不精确条件。
    
    **第一步（对 $y$ 求极小，把含 $y$ 的下界变成含 $g$ 的下界）。** 这样做是因为 $y$ 是自由的，取它能使下界最紧；而 $x$ 与 $g$ 是给定的，化成 $g$ 的表达式后才能再对 $g$ 优化。右端关于 $y$ 的凸二次函数梯度为 $g+\alpha(y-x)$，在 $y=x-g/\alpha$ 处取最小，代入得 $\phi_k(x)-g^\top g/\alpha+\frac{\alpha}{2}\cdot\frac{\|g\|_2^2}{\alpha^2}=\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$。故对一切 $y$ 有 $\phi_k(y)\ge\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$，左边取下确界得 $\inf\phi_k\ge\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$。
    
    **第二步（对 $g$ 取下确界）。** 上式即 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|_2^2$，对每个 $g\in\partial\phi_k(x)$ 成立；右边对 $g$ 取最小，就是把 $\|g\|_2$ 换成 $\operatorname{dist}(0,\partial\phi_k(x))$。
    
    **第三步（代入可验证的判据）。** 取 $x=x^{k+1}$ 并设 $\operatorname{dist}(0,\partial\phi_k(x^{k+1}))\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$，则 $\phi_k(x^{k+1})-\inf\phi_k\le\frac{1}{2\alpha}\cdot\frac{\alpha}{\sigma_k}\varepsilon_k^2=\varepsilon_k^2/(2\sigma_k)$，正是定义 4.1 要求的那条。
    
    **结论**：强凸性把不可验证的“到最优值的间隙”换成了可计算的“到次梯度的距离”，于是定义 4.1 可以用一个停机准则来检查。$\square$

### 4.2 收敛性

!!! abstract "定理 4.1（凸问题增广拉格朗日函数法的收敛性）"
    设 $\{x^k\}$、$\{\lambda^k\}$ 由定义 3.2 的迭代格式（$\sigma_k\uparrow\sigma_\infty$）生成，$x^{k+1}$ 满足定义 4.1 的不精确条件。若问题满足 Slater 约束品性，则 $\{\lambda^k\}$ 有界且收敛到对偶问题的一个最优解 $\lambda^\ast$。若还存在 $\gamma$ 使下水平集 $\{x\in X: f(x)\le\gamma\}$ 非空有界，则 $\{x^k\}$ 也有界，并且它的所有聚点都是原问题的最优解。

定理 4.1 只保证聚点性质，没有给出收敛速率：乘子更新本质上是一个只看对偶一阶信息的方法，乘子序列通常只有线性收敛。若对偶函数光滑且乘子已足够准确，子问题解得更精、$\sigma$ 不再增大时，才可能观察到超线性。

## 5. 基追踪：原始问题的增广拉格朗日函数法

### 5.1 问题与迭代格式

!!! abstract "定义 5.1（基追踪问题及其对偶）"
    设 $A\in\mathbb{R}^{m\times n}$（$m\le n$）、$b\in\mathbb{R}^m$。**基追踪问题**（basis pursuit）为 $\min\|x\|_1$ s.t. $Ax=b$；它的对偶问题是 $\min b^\top y$ s.t. $\|A^\top y\|_\infty\le1$，引入 $s\in\mathbb{R}^n$ 后可写成 $\min b^\top y$ s.t. $A^\top y-s=0$，$\|s\|_\infty\le1$。

!!! abstract "定义 5.2（基追踪问题的增广拉格朗日函数与迭代格式）"
    
    $$L_\sigma(x,\lambda)=\|x\|_1+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|_2^2,$$
    
    固定 $\sigma$ 时第 $k$ 步的更新为 $x^{k+1}=\arg\min_x\big\{\|x\|_1+\frac{\sigma}{2}\|Ax-b+\lambda^k/\sigma\|_2^2\big\}$，$\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$。

### 5.2 乘子与解的次微分

!!! abstract "命题 5.1（乘子的次梯度刻画）"
    设 $x^{k+1}$ 是 $L_\sigma(\cdot,\lambda^k)$ 的全局极小点，则
    
    $$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1.$$

??? note "推导"
    **目标**：由子问题的全局极小性条件，推出 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$（即 $\lambda^{k+1}$ 落在 $\|x^{k+1}\|_1$ 的次微分的负像上）。
    
    **已知**：定义 5.2 的增广拉格朗日函数与更新式 $x^{k+1}=\arg\min_x\big\{\|x\|_1+\frac{\sigma}{2}\|Ax-b+\lambda^k/\sigma\|_2^2\big\}$、$\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$；$x^{k+1}$ 是该子问题的**全局**极小点；$\sigma>0$。
    
    **第一步（写出子问题的一阶条件）。** 这一步把“极小”换成次微分条件：$\|x\|_1$ 与二次项都是闭凸真函数，故全局极小点满足 $0\in\partial\|x\|_1\big|_{x^{k+1}}+\sigma A^\top\big(Ax^{k+1}-b+\lambda^k/\sigma\big)$（二次项的梯度是 $\sigma A^\top(Ax-b+\lambda^k/\sigma)$）。
    
    **第二步（认出括号就是新乘子除以 $\sigma$）。** 这一步是纯代入：把定义 5.2 的更新式移项得 $Ax^{k+1}-b=(\lambda^{k+1}-\lambda^k)/\sigma$，于是 $Ax^{k+1}-b+\lambda^k/\sigma=\lambda^{k+1}/\sigma$；乘上 $\sigma>0$ 后，第一步的 $\sigma A^\top(\cdot)$ 变成 $A^\top\lambda^{k+1}$。
    
    **第三步（移项成所需的包含式）。** 第一步的条件于是写成 $0\in\partial\|x^{k+1}\|_1+A^\top\lambda^{k+1}$，移项即得 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$。这一步没有用到 $A$ 的任何性质，$A^\top\lambda^{k+1}$ 只是一个给定的向量。
    
    **结论**：$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$；又 $\partial|x_i|$ 在 $x_i\ne0$ 时只含 $\operatorname{sign}(x_i)$，故在 $x^{k+1}$ 的非零分量上这个包含退化为等式 $-A^\top\lambda^{k+1}=\operatorname{sign}(x^{k+1})$——乘子恰是“非零分量的符号”，这是定理 5.1 有限步终止论证的出发点。$\square$

!!! abstract "定理 5.1（简单基追踪问题的有限步终止）"
    设基追踪问题的可行域非空，$\{x^k\}$、$\{\lambda^k\}$ 由定义 5.2 的格式从 $x^0=\lambda^0=0$ 生成，则存在正整数 $K$，使一切 $k\ge K$ 的 $x^k$ 都是该问题的最优解。

这是 ALM 少见的强结论：罚因子固定、迭代有限步后即可停机。讲义 p.24 的数值实验（$512\times1024$ 的随机 $A$、稀疏度 $r=0.1$ 与 $0.2$、$\eta_k=10^{-k}$、BB 步长）也显示，固定 $\sigma$ 时约束违反度与到最优解的距离都能降到 $10^{-8}$ 以下。

## 6. 对偶问题与近似点算法

### 6.1 复合凸问题及其对偶

!!! abstract "定义 6.1（复合凸问题及其对偶函数）"
    设 $f,h$ 是适当闭凸函数，$A\in\mathbb{R}^{m\times n}$，考虑 $\min_x f(x)+h(Ax)$。引入 $y$ 后拉格朗日函数为 $L(x,y,z)=f(x)+h(y)+z^\top(Ax-y)$，对偶函数为
    
    $$\psi(z)=\inf_{x,y}L(x,y,z)=-f^\ast(-A^\top z)-h^\ast(z),$$
    
    其中 $f^\ast,h^\ast$ 为共轭函数。取 $h$ 为单点集 $\{b\}$ 的示性函数就得线性约束问题 $\min f(x)$ s.t. $Ax=b$。

### 6.2 与近似点算法的等价性

!!! abstract "定理 6.1（增广拉格朗日函数法与对偶近似点算法的等价性）"
    对任意 $t>0$ 与 $z$，设 $(\hat x,\hat y)$ 是增广拉格朗日函数 $f(x)+h(y)+z^\top(Ax-y)+\frac{t}{2}\|Ax-y\|_2^2$ 的极小点，则
    
    $$z+t(A\hat x-\hat y)=\arg\min_u\Big\{f^\ast(-A^\top u)+h^\ast(u)+\frac{1}{2t}\|u-z\|_2^2\Big\}.$$
    
    右端是 $-\psi$ 的近似点步（因为 $f^\ast(-A^\top u)+h^\ast(u)=-\psi(u)$），即讲义所说的对偶问题的一步**近似点算法**（proximal point algorithm，PPA）。也就是说，ALM 的“极小化增广拉格朗日函数 + 更新乘子”一步，恰是对偶问题的一步近似点迭代。

??? note "证明"
    **要证**：$u=z+t(A\hat x-\hat y)$ 当且仅当 $u$ 使右端关于 $u$ 的凸函数取极小；也就是“增广拉格朗日函数的一步极小”与“对偶函数的一步近似点迭代”是同一件事。
    
    **已知**：定义 6.1 的对偶函数 $\psi(z)=-f^\ast(-A^\top z)-h^\ast(z)$；$f,h$ 为适当闭凸函数，故可用共轭函数的次微分逆关系 $v\in\partial f(x)\iff x\in\partial f^\ast(v)$；$(\hat x,\hat y)$ 是 $f(x)+h(y)+z^\top(Ax-y)+\frac{t}{2}\|Ax-y\|_2^2$ 的极小点，$t>0$。
    
    **第一步（引入 $w$ 与乘子，把无约束问题写成带线性约束的问题）。** 直接对 $x,y$ 求导会让 $A\hat x-\hat y$ 同时出现在两处，无法单独解出；把残差提成独立变量 $w$ 后，一阶条件变成四条线性可消的方程。两种写法有同一个极小点（$w$ 被约束唯一确定，两者只差常数 $\frac{1}{2t}\|z\|_2^2$），故改写不改变问题：
    
    $$\min_{x,y,w}\ f(x)+h(y)+\frac{t}{2}\|w\|_2^2\quad\text{s.t.}\quad Ax-y+z/t=w .$$
    
    **第二步（写出四条一阶条件并消去 $w$）。** 这一步把“极小点”翻译成方程组，$u$ 就是约束的乘子。拉格朗日函数为 $f(x)+h(y)+\frac{t}{2}\|w\|_2^2+u^\top(Ax-y+z/t-w)$，最优性条件是
    
    $$A\hat x-\hat y+z/t=\hat w,\qquad -A^\top u\in\partial f(\hat x),\qquad u\in\partial h(\hat y),\qquad t\hat w=u,$$
    
    最后一条来自对 $w$ 的偏导 $t\hat w-u=0$。把它代入第一条得 $u=t(A\hat x-\hat y+z/t)=z+t(A\hat x-\hat y)$——乘子的表达式到此已经确定。
    
    **第三步（用共轭的次微分逆关系改写前两条）。** 这一步把“关于 $f,h$”的条件换成“关于 $f^\ast,h^\ast$”的条件，因为后者才是右端函数的组成部分：$-A^\top u\in\partial f(\hat x)$ 等价于 $\hat x\in\partial f^\ast(-A^\top u)$，$u\in\partial h(\hat y)$ 等价于 $\hat y\in\partial h^\ast(u)$；再代入 $A\hat x-\hat y=(u-z)/t$。
    
    **第四步（拼成右端问题的次微分条件）。** 链式法则给出 $\partial_u\big[f^\ast(-A^\top u)\big]=-A\,\partial f^\ast(-A^\top u)$（$u\mapsto-A^\top u$ 是线性映射），于是把第三步的两条与 $(u-z)/t$ 相加得
    
    $$0\in\partial\Big[f^\ast(-A^\top u)+h^\ast(u)+\frac{1}{t}(u-z)\Big],$$
    
    其中 $(u-z)/t=A\hat x-\hat y$，两项正好相消。这就是 $u$ 为 $f^\ast(-A^\top\cdot)+h^\ast(\cdot)+\frac{1}{2t}\|\cdot-z\|_2^2$ 极小点的条件；该函数是闭凸真函数之和，次微分条件既必要又充分。
    
    **结论**：$u=z+t(A\hat x-\hat y)$ 恰使右端取到最小，所以 ALM 的“极小化增广拉格朗日函数 + 更新乘子”一步，就是 $f^\ast(-A^\top\cdot)+h^\ast(\cdot)$ 上的（亦即 $-\psi$ 上的）一步近似点迭代。$\square$

这条等价关系很有用：对偶问题可以直接套加速近似点算法来加速，而 ALM 的“先粗略求一个不精确极小点”也正好对应 PPA 的容错性。对基追踪的对偶问题，关于 $s$ 的子问题就是到 $\|\cdot\|_\infty$ 单位球的投影：记 $z=A^\top y+\lambda/\sigma$，则 $s$ 逐分量取 $\max\{\min\{z_i,1\},-1\}$；消元后乘子更新写成 $\lambda^{k+1}=\sigma_k\mathcal{T}(A^\top y^{k+1}+\lambda^k/\sigma_k)$，其中 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{|z|-1,0\}$（讲义 p.30 记作 $\psi$，与对偶函数同名，本页改记 $\mathcal{T}$）。

## 例题

!!! example "例 7.1（同一罚因子下罚函数与增广拉格朗日函数的比较）"
    考虑 $\min x+\sqrt3\,y$ s.t. $x^2+y^2=1$，最优解为 $x^\ast=(-1/2,-\sqrt3/2)$，对应乘子 $\lambda^\ast=1$。取 $\sigma=2$，分别求二次罚函数与增广拉格朗日函数（$\lambda=0.9$）的极小点。

??? note "解答"
    由 $\nabla f=(1,\sqrt3)$、$\nabla c=2x=(-1,-\sqrt3)$ 知 $f+\lambda c$ 在 $x^\ast$ 处的梯度为 $(1-\lambda)(1,\sqrt3)$，故 $\lambda^\ast=1$。两函数在极小点处都满足 $y=\sqrt3x$，记 $c=4x^2-1$，梯度方程都化为
    
    $$1+2x(\lambda+2c)=0.$$
    
    取 $\lambda=0.9$ 得 $16x^3-2.2x+1=0$，解得 $x\approx-0.5100$，违反度 $|4x^2-1|\approx0.0403$，到最优解的距离约 $0.02$。取 $\lambda=0$（二次罚函数）得 $16x^3-4x+1=0$，解得 $x\approx-0.5957$，违反度约 $0.4197$，距离约 $0.1915$。同样的 $\sigma=2$，乘子接近最优值后违反度小了一个量级。
    
    **结论**：$\lambda=0.9$ 时极小点为 $(-0.5100,-0.8833)$，罚函数情形为 $(-0.5957,-1.0319)$；差别全部来自乘子项。$\square$

!!! example "例 7.2（固定罚因子下的三步迭代）"
    用 ALM 解 $\min\frac12(x^2+y^2)$ s.t. $x+y=1$，取 $\sigma=1$、$\lambda^0=0$，写出 $x^k$、$\lambda^k$ 的通项。

??? note "解答"
    $L_\sigma=\frac12(x^2+y^2)+\lambda(x+y-1)+\frac{\sigma}{2}(x+y-1)^2$。两个偏导方程相减得 $x=y$，记 $s=x+y$，则 $s/2+\lambda+\sigma(s-1)=0$，即 $s=(\sigma-\lambda)/(\sigma+1/2)$。取 $\sigma=1$ 得 $s=\frac23(1-\lambda)$，于是 $x=y=\frac13(1-\lambda)$，违反度 $c=s-1=-\frac{1+2\lambda}{3}$，乘子更新为 $\lambda^{k+1}=(\lambda^k-1)/3$。
    
    与不动点相减得 $\lambda^{k+1}+\frac12=\frac13(\lambda^k+\frac12)$，故 $\lambda^k=-\frac12+\frac12(\frac13)^k$，$x^k=y^k=\frac12-\frac16(\frac13)^k$，违反度为 $-(\frac13)^{k+1}$。罚因子一直固定为 $1$，违反度却按 $1/3$ 的比例趋于零，这只能由乘子收敛来解释。
    
    **结论**：$\lambda^k\to-1/2$、$(x^k,y^k)\to(1/2,1/2)$，线性收敛比为 $1/3$。$\square$

!!! example "例 7.3（投影与软阈值的一步）"
    设 $\sigma_k=2$、$\lambda^k=0$、$A^\top y^{k+1}=(0.4,-1.5,2.2,-0.3)^\top$，按基追踪对偶问题的 ALM 求 $s^{k+1}$ 与 $\lambda^{k+1}$。

??? note "解答"
    记 $z=A^\top y+\lambda/\sigma=(0.4,-1.5,2.2,-0.3)^\top$。投影 $s=P_{\|\cdot\|_\infty\le1}(z)$ 逐分量裁剪得 $s^{k+1}=(0.4,-1,1,-0.3)^\top$，故
    
    $$\lambda^{k+1}=\lambda^k+\sigma_k(A^\top y^{k+1}-s^{k+1})=2(0,-0.5,1.2,0)^\top=(0,-1,2.4,0)^\top.$$
    
    只有被压回盒子的两个分量产生了非零乘子，它们正好是 $|z_i|>1$ 的分量，也即 $\mathcal{T}(z)$ 的非零分量。乘子记录的是“把违反度推出可行集”的那部分。
    
    **结论**：$\lambda^{k+1}=(0,-1,2.4,0)^\top=\sigma_k\mathcal{T}(z)$，$\|s^{k+1}\|_\infty=1$。$\square$

## 习题

1. 对 $\min\frac12x^\top Qx$ s.t. $Ax=b$（$Q$ 对称正定），写出增广拉格朗日函数与 $x^{k+1}$ 的闭式解，并说明 $\sigma$ 增大时子问题为何变病态。
2. 若坚持取 $\lambda^k\equiv0$（即退回二次罚函数法），用命题 1.1 说明为什么 $\sigma$ 固定时违约度不会随 $k$ 趋于零。
3. 某个不等式约束满足 $\mu_i^k=0$、$c_i(x^{k+1})=-2$、$\sigma_k=1$，用命题 3.1 求 $\mu_i^{k+1}$ 与 $s_i^{k+1}$，并验证互补松弛。
4. 证明 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{|z|-1,0\}$ 是 $\|\cdot\|_1$ 的邻近算子，即 $\mathcal{T}(z)=\arg\min_u\big\{\frac12(u-z)^2+|u|\big\}$。

??? note "习题答案"
    **1.** $L_\sigma=\frac12x^\top Qx+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|^2$，梯度条件为 $Qx+A^\top\lambda+\sigma A^\top(Ax-b)=0$，即 $(Q+\sigma A^\top A)x=\sigma A^\top b-A^\top\lambda^k$。$\sigma$ 增大时 $Q+\sigma A^\top A$ 的条件数与 $\sigma$ 同阶增长。
    
    **2.** $\lambda^k\equiv0$ 时命题 1.1 给出 $c_i(x^k)\approx\lambda_i^\ast/\sigma$，违约度停在 $|\lambda_i^\ast|/\sigma$ 这一量级，不随 $k$ 下降；ALM 里 $\lambda^k\to\lambda^\ast$，同一公式给出 $c_i(x^k)\approx(\lambda_i^\ast-\lambda_i^k)/\sigma_k\to0$。
    
    **3.** $\mu_i^{k+1}=\max\{0+1\cdot(-2),0\}=0$；$s_i^{k+1}=\max\{-0/1-(-2),0\}=2$。于是 $\mu_i^{k+1}s_i^{k+1}=0$，约束不活跃、乘子仍为零，与互补松弛一致。
    
    **4.** 目标关于 $u$ 可分且凸。$u>0$ 时导数为 $u-z+1=0$ 给出 $u=z-1$（要求 $z>1$）；$u<0$ 时给出 $u=z+1$（要求 $z<-1$）；$|z|\le1$ 时 $u=0$。合起来正是 $\mathcal{T}(z)$。

## 相关页面

- 先修：[最优性条件](./optimality.md)、[对偶理论](./duality.md)
- 后续：[对偶算法](./dual-algorithms.md)、[牛顿法](./newton.md)
- 相关：[梯度类方法与加速](./gradient-accelerated.md)、[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)、[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 9 讲「ALM：增广拉格朗日函数法」，PDF p.1–38。
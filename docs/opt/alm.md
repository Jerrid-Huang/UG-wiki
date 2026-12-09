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
    **要证**：次级系数 $\beta_i^k=\sigma_kc_i(x^k)$ 收敛到最优乘子 $\lambda_i^\ast$，即 $c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$。
    
    由 $x^k$ 的极小性 $\nabla P_E(x^k,\sigma_k)=0$ 与原问题的 KKT 条件，分别有
    
    $$\nabla f(x^k)+\sum_{i\in E}\beta_i^k\nabla c_i(x^k)=0,\qquad \nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0.$$
    
    记 $B_k$ 为以 $\nabla c_i(x^k)$ 为列的矩阵，则第一式即 $B_k\beta^k=-\nabla f(x^k)$。由 $x^k\to x^\ast$ 与 $\nabla f$、$\nabla c_i$ 的连续性，$B_k\to B$ 且 $\nabla f(x^k)\to\nabla f(x^\ast)$。又 $B$ 列满秩，$\beta^k$ 必收敛到唯一解 $\beta$，它满足 $B\beta=-\nabla f(x^\ast)$。由 LICQ 下乘子的唯一性得 $\beta=\lambda^\ast$。
    
    **结论**：$c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$，违反度只能按 $1/\sigma_k$ 的速度降为零。$\square$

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
    **要证**：把子问题的梯度条件与 KKT 条件相减，乘子之差恰为 $\sigma_kc_i(x^{k+1})$。
    
    子问题的稳定点条件与原问题的 KKT 条件分别是
    
    $$\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})=0,\qquad \nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)=0.$$
    
    在 $x^{k+1}=x^\ast$ 处两式相减得 $\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})-\lambda_i^\ast\big)\nabla c_i(x^{k+1})=0$。由 $\{\nabla c_i(x^{k+1})\}$ 线性无关，全部系数为零。
    
    **结论**：$\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$，故更新 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$ 是一致性条件的截断近似。$\square$

!!! abstract "定理 2.1（乘子精确时子问题给出原问题的解）"
    设 $\lambda^k=\lambda^\ast$，$x^{k+1}$ 是 $L_{\sigma_k}(\cdot,\lambda^\ast)$ 的稳定点，且 $\{\nabla c_i(x^{k+1})\}_{i\in E}$ 线性无关。则 $c_i(x^{k+1})=0$ 对一切 $i\in E$ 成立，$x^{k+1}$ 满足原问题的 KKT 条件。

??? note "证明"
    **要证**：乘子取最优值时，子问题的稳定点自动可行，从而满足 KKT 条件。
    
    由命题 2.1 的推导，$\lambda^k=\lambda^\ast$ 时相减结果化为 $\sum_{i\in E}\sigma_kc_i(x^{k+1})\nabla c_i(x^{k+1})=0$。由线性无关性，$\sigma_kc_i(x^{k+1})=0$，即 $c_i(x^{k+1})=0$，$x^{k+1}$ 可行。
    
    再把 $\lambda^k=\lambda^\ast$ 与 $c_i(x^{k+1})=0$ 代回子问题的梯度条件，得 $\nabla f(x^{k+1})+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^{k+1})=0$，这正是 KKT 条件中的稳定性条件。
    
    **结论**：$x^{k+1}$ 是原问题的 KKT 点；乘子越准，同样的 $\sigma_k$ 得到的违反度越小。$\square$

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
    **目标**：对每个 $i\in I$ 求使 $\mu_i(c_i+s_i)+\frac{\sigma}{2}(c_i+s_i)^2$ 最小且 $s_i\ge0$ 的 $s_i$。
    
    各分量可分离。令 $t_i=c_i(x)+s_i$，约束 $s_i\ge0$ 等价于 $t_i\ge c_i(x)$，目标化为凸二次函数 $g_i(t)=\mu_it+\frac{\sigma}{2}t^2$，其导数为 $g_i'(t)=\mu_i+\sigma t$，无约束极小点 $t_i^\ast=-\mu_i/\sigma$。若 $t_i^\ast\ge c_i(x)$ 就取它；否则 $g_i$ 在 $[c_i(x),+\infty)$ 上单调递增，最小值在 $t_i=c_i(x)$ 处取到。合起来即 $t_i=\max\{c_i(x),-\mu_i/\sigma\}$，减去 $c_i(x)$ 得 $s_i$。
    
    **结论**：$s_i=\max\{-\mu_i/\sigma-c_i(x),\ 0\}$；并且 $s_i>0$ 当且仅当 $\mu_i+\sigma c_i(x)<0$。$\square$

!!! abstract "命题 3.1（消元后的乘子更新）"
    把引理 3.1 的 $s^{k+1}$ 代回，乘子的更新格式为
    
    $$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})\ (i\in E),\qquad \mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}\ (i\in I).$$

??? note "推导"
    **目标**：由子问题关于 $s$ 的最优性条件与互补松弛，得到 $(\lambda^{k+1},\mu^{k+1})$ 的表达式。
    
    子问题关于 $x$ 的稳定点条件是 $0=\nabla f+\sum_{i\in E}(\lambda_i^k+\sigma_kc_i)\nabla c_i+\sum_{i\in I}\big(\mu_i^k+\sigma_k(c_i+s_i^{k+1})\big)\nabla c_i$，与题目 KKT 条件逐项对照即知等式部分的乘子应取 $\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})$。不等式部分取 $\mu_i^{k+1}=\mu_i^k+\sigma_k(c_i(x^{k+1})+s_i^{k+1})$，分两种情形：$s_i^{k+1}>0$ 时由引理 3.1 有 $\sigma_k(c_i+s_i^{k+1})=-\mu_i^k$，故 $\mu_i^{k+1}=0$；$s_i^{k+1}=0$ 时 $\mu_i^{k+1}=\mu_i^k+\sigma_kc_i(x^{k+1})\ge0$。
    
    **结论**：$\mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$，且 $\mu_i^{k+1}s_i^{k+1}=0$，即互补松弛条件。$\square$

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
    **要证**：$\alpha$-强凸时 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|^2$ 对每个 $g\in\partial\phi_k(x)$ 成立，再取 $g$ 的下确界即得距离形式。
    
    由强凸性，对任意 $y$ 有 $\phi_k(y)\ge\phi_k(x)+g^\top(y-x)+\frac{\alpha}{2}\|y-x\|^2$。右端关于 $y$ 的二次函数在 $y=x-g/\alpha$ 处取最小值 $\phi_k(x)-\frac{1}{2\alpha}\|g\|^2$，故 $\inf_y\phi_k(y)\ge\phi_k(x)-\frac{1}{2\alpha}\|g\|^2$。
    
    于是 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|^2$，对 $g\in\partial\phi_k(x)$ 取下确界得 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\operatorname{dist}^2(0,\partial\phi_k(x))$。代入 $\operatorname{dist}(0,\partial\phi_k(x^{k+1}))\le\sqrt{\alpha/\sigma_k}\varepsilon_k$ 即得 $\phi_k(x^{k+1})-\inf\phi_k\le\varepsilon_k^2/(2\sigma_k)$。
    
    **结论**：强凸性把不可验证的“到最优值的间隙”换成了可计算的“到次梯度的距离”。$\square$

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
    **目标**：从极小性条件推出 $\lambda^{k+1}$ 落在 $\|x^{k+1}\|_1$ 的次微分的负像上。
    
    由 $x^{k+1}$ 的全局极小性，$0\in\partial\|x^{k+1}\|_1+\sigma A^\top\big(Ax^{k+1}-b+\lambda^k/\sigma\big)$。末一项里的括号恰为 $\lambda^{k+1}/\sigma$，故
    
    $$0\in\partial\|x^{k+1}\|_1+A^\top\lambda^{k+1}.$$
    
    **结论**：$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$；在 $x^{k+1}$ 的非零分量上它退化为等式 $-A^\top\lambda^{k+1}=\operatorname{sign}(x^{k+1})$。$\square$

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
    **要证**：$u=z+t(A\hat x-\hat y)$ 当且仅当 $u$ 使右端那个关于 $u$ 的凸函数取到最小值。
    
    把子问题写成带约束的形式 $\min_{x,y,w} f(x)+h(y)+\frac{t}{2}\|w\|_2^2$ s.t. $Ax-y+z/t=w$，对约束引入乘子 $u$，最优性条件为 $A\hat x-\hat y+z/t=\hat w$，$-A^\top u\in\partial f(\hat x)$，$u\in\partial h(\hat y)$，$t\hat w=u$。消去 $\hat w$ 得 $u=z+t(A\hat x-\hat y)$。
    
    由共轭函数的次微分关系，前两条等价于 $\hat x\in\partial f^\ast(-A^\top u)$ 与 $\hat y\in\partial h^\ast(u)$。代入 $A\hat x-\hat y=(u-z)/t$ 得
    
    $$0\in-A\partial f^\ast(-A^\top u)+\partial h^\ast(u)+\frac{1}{t}(u-z),$$
    
    这正是 $u$ 为 $f^\ast(-A^\top\cdot)+h^\ast(\cdot)+\frac{1}{2t}\|\cdot-z\|_2^2$ 极小点的最优性条件；该函数凸，条件充分。
    
    **结论**：$u=z+t(A\hat x-\hat y)$ 恰使右端取到最小，ALM 的乘子更新就是对偶近似点算法的一步迭代。$\square$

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
    $L_\sigma=\frac12(x^2+y^2)+\lambda(x+y-1)+\frac{\sigma}{2}(x+y-1)^2$。两个偏导方程相减得 $x=y$，记 $s=x+y$，则 $s/2+\lambda+\sigma(s-1)=0$，即 $s=(\sigma-\lambda)/(\sigma+1/2)$。取 $\sigma=1$ 得 $s=\frac23(1-\lambda)$，于是 $x=y=\frac13(1-\lambda)$，违反度 $c=-\frac{\lambda+1}{3}$，乘子更新为 $\lambda^{k+1}=(\lambda^k-1)/3$。
    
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
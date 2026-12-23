# 机器学习与最优化

监督学习把训练归结为在参数空间里极小化平均损失，而「什么叫解」「怎样走到解」都由最优化回答。本页立起课程的最小词汇表：优化问题的标准形式与分类、机器学习中的典型目标、算法的评价指标，最后给出本区理论—算法双主线地图。

!!! tip "前置与后续"
    前置：线性代数（矩阵的秩、特征值与正定性）与范数记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)，最小二乘的建模见[最小二乘问题](../numerical-linear-algebra/least-squares.md)；多元微积分（梯度与海瑟矩阵，Hessian）与概率论（期望与方差）是后续推导的常用语言。后续：本页只交代语言与地图，展开依次见[凸集](convex-sets.md)、[凸函数](convex-functions.md)、[最优性条件](optimality.md)、[对偶理论](duality.md)；算法从[梯度下降法](gradient-descent.md)开始，大规模时落到[随机优化算法](sgd.md)。

## 1. 优化问题的标准形式

所有模型都先写成同一个骨架：在可行集上极小化一个标量函数；先把记号定死，后面才能谈「解」。

!!! abstract "定义 1.1（优化问题的标准形式）"
    设 $\boldsymbol{x}\in\mathbb{R}^n$，$f:\mathbb{R}^n\to\mathbb{R}$，$c_i:\mathbb{R}^n\to\mathbb{R}$（$i=1,\dots,m+l$）。称

    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ f(\boldsymbol{x})\quad \text{s.t.}\quad c_i(\boldsymbol{x})\le 0\ (i\le m),\qquad c_i(\boldsymbol{x})=0\ (m<i\le m+l)$$

    为优化问题的**标准形式**，其中 $m,l\ge0$；$\boldsymbol{x}$ 为**决策变量**，$n$ 为问题规模，$f$ 为**目标函数**，$m$ 个不等式约束与 $l$ 个等式约束的公共解集

    $$\mathcal{X}=\{\boldsymbol{x}\in\mathbb{R}^n\mid c_i(\boldsymbol{x})\le0\ (i\le m),\ c_i(\boldsymbol{x})=0\ (m<i\le m+l)\}$$

    为**可行域**；$\mathcal{X}=\mathbb{R}^n$ 时称**无约束问题**。

!!! abstract "定义 1.2（最优值与极小点）"
    记 $f^*=\inf_{\boldsymbol{x}\in\mathcal{X}}f(\boldsymbol{x})$ 为**最优值**；若 $\boldsymbol{x}^*\in\mathcal{X}$ 且 $f(\boldsymbol{x}^*)=f^*$，称 $\boldsymbol{x}^*$ 为**全局极小点**。若存在 $\delta>0$ 使 $f(\boldsymbol{x}^*)\le f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathcal{X}\cap B(\boldsymbol{x}^*,\delta)$ 成立，称 $\boldsymbol{x}^*$ 为**局部极小点**，等号仅在 $\boldsymbol{x}=\boldsymbol{x}^*$ 处取到时称为**严格局部极小点**；其中 $B(\boldsymbol{x}^*,\delta)=\{\boldsymbol{x}:\|\boldsymbol{x}-\boldsymbol{x}^*\|_2<\delta\}$。

同一问题的常见改写有：极大化改极小化 $\max f=-\min(-f)$，等式约束消元，以及把约束违反量以正系数加到目标中（罚项）；前两者保持最优解集，罚项的构造见[增广拉格朗日函数法](alm.md)。

## 2. 问题的分类

分类不是贴标签，而是决定可用的理论工具与每步代价。可按六个切面切开：

| 切面 | 两类 | 对理论与算法的后果 |
| :--- | :--- | :--- |
| 目标与约束形式 | 线性 / 非线性 | 线性有单纯形法与内点法的全局保证 |
| 解的性质 | 凸 / 非凸 | 凸：局部极小即全局；非凸：只保证局部 |
| 光滑性 | 光滑 / 非光滑 | 梯度与牛顿法 vs 次梯度与邻近算子 |
| 变量取值 | 连续 / 离散 | 微积分与凸分析 vs 分支定界、割平面 |
| 有无约束 | 无约束 / 有约束 | 线搜索 vs 投影、罚函数、增广拉格朗日、交替方向 |
| 数据来源 | 确定 / 随机 | 每步全梯度 vs 无偏梯度，速率受方差制约 |

最要紧的一刀是凸性。

!!! abstract "定义 2.1（凸优化问题）"
    若标准形式中的目标函数 $f$ 是凸函数、可行域 $\mathcal{X}$ 是凸集，则称该问题为**凸优化问题**，否则为**非凸优化问题**。

定义只要求 $\mathcal{X}$ 凸；常见的「$c_i$（$i\le m$）凸、$c_i$（$i>m$）仿射」是判定可行域凸的充分条件，不是定义的一部分。相关理论见[最优性条件](optimality.md)。

!!! abstract "定理 2.1（凸问题的局部极小点即全局极小点）"
    设问题为凸优化问题，$\mathcal{X}\ne\varnothing$。若 $\boldsymbol{x}^*\in\mathcal{X}$ 是局部极小点，则 $\boldsymbol{x}^*$ 是全局极小点。

??? note "证明"
    **要证**：在 $f$ 凸、$\mathcal{X}$ 凸的条件下，局部极小点 $\boldsymbol{x}^*$ 满足 $f(\boldsymbol{x}^*)\le f(\boldsymbol{y})$ 对一切 $\boldsymbol{y}\in\mathcal{X}$ 成立。

    **已知**：定义 2.1 与定义 1.2；$f$ 凸即 $f\big((1-\lambda)\boldsymbol{u}+\lambda\boldsymbol{v}\big)\le(1-\lambda)f(\boldsymbol{u})+\lambda f(\boldsymbol{v})$；$\mathcal{X}$ 凸即对两点连线封闭。

    **第一步（反设并造出更低的可行点）**：若存在 $\boldsymbol{y}\in\mathcal{X}$ 使 $f(\boldsymbol{y})<f(\boldsymbol{x}^*)$，则对任意 $\lambda\in(0,1)$ 有点 $\boldsymbol{x}_\lambda=(1-\lambda)\boldsymbol{x}^*+\lambda\boldsymbol{y}\in\mathcal{X}$，且

    $$f(\boldsymbol{x}_\lambda)\le(1-\lambda)f(\boldsymbol{x}^*)+\lambda f(\boldsymbol{y})=f(\boldsymbol{x}^*)+\lambda\big(f(\boldsymbol{y})-f(\boldsymbol{x}^*)\big)<f(\boldsymbol{x}^*).$$

    **第二步（取足够小的 $\lambda$ 进入邻域）**：由 $\|\boldsymbol{x}_\lambda-\boldsymbol{x}^*\|_2=\lambda\|\boldsymbol{y}-\boldsymbol{x}^*\|_2$，当 $0<\lambda<\min\{1,\delta/\|\boldsymbol{y}-\boldsymbol{x}^*\|_2\}$ 时 $\boldsymbol{x}_\lambda\in B(\boldsymbol{x}^*,\delta)\cap\mathcal{X}$，这与 $\boldsymbol{x}^*$ 为局部极小点矛盾。

    **结论**：反设不成立，凸问题的局部极小点必为全局极小点。$\square$

## 3. 机器学习中的优化

监督学习把「学得好」翻译成「平均损失小」：模型、损失与正则项相加，训练目标就是经验风险最小化。

!!! abstract "定义 3.1（经验风险最小化的有限和形式）"
    给定数据 $(\boldsymbol{a}_i,y_i)$（$i=1,\dots,N$），参数 $\boldsymbol{\theta}\in\mathbb{R}^n$、模型 $h(\cdot;\boldsymbol{\theta})$、损失 $\ell$ 与正则项 $\phi$，称

    $$\min_{\boldsymbol{\theta}\in\mathbb{R}^n}\ \frac{1}{N}\sum_{i=1}^{N}\ell\big(h(\boldsymbol{a}_i,\boldsymbol{\theta}),y_i\big)+\mu\phi(\boldsymbol{\theta})$$

    为**经验风险最小化**（empirical risk minimization）的**有限和形式**；$\mu\ge0$ 为**正则化参数**，$\phi(\boldsymbol{\theta})=\|\boldsymbol{\theta}\|_2^2$ 时称**岭回归**，$\phi(\boldsymbol{\theta})=\|\boldsymbol{\theta}\|_1$ 时称 **LASSO**（least absolute shrinkage and selection operator）。

训练误差由模型误差、估计误差与优化误差组成；优化只负责最后一项，却决定训练能否复现。

!!! abstract "定义 3.2（逻辑回归与交叉熵损失）"
    设标签 $y_i\in\{-1,1\}$、特征 $\boldsymbol{a}_i\in\mathbb{R}^n$、参数 $\boldsymbol{\theta}\in\mathbb{R}^n$，Sigmoid 函数 $S(z)=\dfrac{1}{1+\exp(-z)}$。逻辑回归假设 $y_i$ 的条件概率为 $S(y_i\boldsymbol{a}_i^{\top}\boldsymbol{\theta})$，其最大似然估计为

    $$\min_{\boldsymbol{\theta}\in\mathbb{R}^n}\ \sum_{i=1}^{N}\ln\big(1+\exp(-y_i\boldsymbol{a}_i^{\top}\boldsymbol{\theta})\big)+\mu\|\boldsymbol{\theta}\|_2^2\quad\text{或}\quad\mu\|\boldsymbol{\theta}\|_1,$$

    第一项称为**交叉熵损失**（logistic loss）；它是凸函数，加上 $\mu>0$ 的平方正则后成为强凸问题。

!!! abstract "定义 3.3（合页损失与支持向量机）"
    **合页损失**（hinge loss）为 $\ell_{\mathrm{hinge}}(z)=\max\{0,1-z\}$。支持向量机求解

    $$\min_{\boldsymbol{\theta}\in\mathbb{R}^n}\ \frac{\mu}{2}\|\boldsymbol{\theta}\|_2^2+\frac{1}{N}\sum_{i=1}^{N}\max\big\{0,1-y_i\boldsymbol{\theta}^{\top}\boldsymbol{a}_i\big\},$$

    它是凸优化问题，$\mu$ 控制间隔最大化与训练误差的折中。

线性回归取平方损失；逻辑回归取交叉熵损失，支持向量机取合页损失。

!!! abstract "命题 3.1（高斯噪声下最小二乘即最大似然）"
    设 $A\in\mathbb{R}^{N\times n}$、$\boldsymbol{\theta}\in\mathbb{R}^n$，记 $A$ 的第 $i$ 行为 $\boldsymbol{a}_i^{\top}$，观测 $\boldsymbol{b}=A\boldsymbol{\theta}+\boldsymbol{\varepsilon}\in\mathbb{R}^N$，其中 $\varepsilon_i\sim\mathcal{N}(0,\sigma^2)$ 相互独立（$i=1,\dots,N$）。则对数似然函数极大化与最小二乘问题

    $$\min_{\boldsymbol{\theta}\in\mathbb{R}^n}\ \frac12\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2$$

    的解相同，且求解时不需要知道 $\sigma^2$。

??? note "推导"
    **要证**：极大化对数似然 $\ell_{\mathrm{lik}}(\boldsymbol{\theta})$ 与极小化 $\frac12\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2$ 有相同解集，且求解不必知道 $\sigma^2$。

    **已知**：$b_i=\boldsymbol{a}_i^{\top}\boldsymbol{\theta}+\varepsilon_i$，$\varepsilon_i\sim\mathcal{N}(0,\sigma^2)$ 相互独立；独立随机变量的联合密度等于各自密度之积；$\ln$ 在 $(0,\infty)$ 上严格增；$\sigma^2>0$。

    **第一步（写出单个观测的密度）**：由 $\varepsilon_i=b_i-\boldsymbol{a}_i^{\top}\boldsymbol{\theta}$ 得

    $$p(b_i\mid\boldsymbol{a}_i;\boldsymbol{\theta})=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\Big(-\frac{(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{\theta})^2}{2\sigma^2}\Big).$$

    **第二步（连乘、取对数）**：似然为 $N$ 个密度之积，取对数后

    $$\ell_{\mathrm{lik}}(\boldsymbol{\theta})=-\frac{N}{2}\ln(2\pi)-N\ln\sigma-\frac{1}{2\sigma^2}\sum_{i=1}^{N}(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{\theta})^2,$$

    其中平方和等于 $\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2$。

    **第三步（比较）**：前两项与 $\boldsymbol{\theta}$ 无关，第三项的系数 $\frac{1}{2\sigma^2}>0$，故使 $\ell_{\mathrm{lik}}$ 最大的 $\boldsymbol{\theta}$ 恰使 $\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2$ 最小；$\sigma^2$ 只出现在系数与常数项中。

    **结论**：高斯噪声假设下最小二乘解即最大似然解，$\sigma^2$ 不参与 $\boldsymbol{\theta}$ 的比较。$\square$

!!! abstract "命题 3.2（合页损失是 0–1 损失的凸上界）"
    记 0–1 损失 $\ell_{01}(z)=\mathbf{1}\{z<0\}$（$z<0$ 时取 $1$，否则取 $0$）。则对一切 $z\in\mathbb{R}$ 有 $\ell_{01}(z)\le\ell_{\mathrm{hinge}}(z)$，且 $\ell_{\mathrm{hinge}}$ 是凸函数。

??? note "证明"
    **要证**：$\ell_{01}(z)\le\ell_{\mathrm{hinge}}(z)$ 对一切 $z\in\mathbb{R}$ 成立，且 $\ell_{\mathrm{hinge}}$ 是凸函数。

    **已知**：$\ell_{01}(z)=\mathbf{1}\{z<0\}$ 只取 $0,1$ 两个值；$\ell_{\mathrm{hinge}}(z)=\max\{0,1-z\}$；凸函数满足 $g(\lambda u+(1-\lambda)v)\le\lambda g(u)+(1-\lambda)g(v)$（$\lambda\in[0,1]$）。

    **第一步（按分段点比较）**：$z\ge1$ 时两者都为 $0$；$0\le z<1$ 时 $\ell_{01}(z)=0$、$\ell_{\mathrm{hinge}}(z)=1-z>0$；$z<0$ 时 $\ell_{01}(z)=1$、$\ell_{\mathrm{hinge}}(z)=1-z>1$。三种情形覆盖 $\mathbb{R}$，均有 $\ell_{01}\le\ell_{\mathrm{hinge}}$。

    **第二步（验证凸性）**：对任意 $z_1,z_2$ 与 $\lambda\in[0,1]$，记 $z_\lambda=\lambda z_1+(1-\lambda)z_2$。因为 $0$ 与 $\lambda(1-z_1)+(1-\lambda)(1-z_2)$ 都不超过 $\lambda\max\{0,1-z_1\}+(1-\lambda)\max\{0,1-z_2\}$，故

    $$\ell_{\mathrm{hinge}}(z_\lambda)=\max\big\{0,\lambda(1-z_1)+(1-\lambda)(1-z_2)\big\}\le\lambda\ell_{\mathrm{hinge}}(z_1)+(1-\lambda)\ell_{\mathrm{hinge}}(z_2).$$

    **结论**：合页损失逐点控制 0–1 损失且自身凸，故最小化合页损失是 0–1 损失的一个凸代理（surrogate）。$\square$

深度学习把模型换成多层复合，目标通常非凸、非光滑，参数与样本量都很大，只能停在局部极小点附近；对应的算法见[随机优化算法](sgd.md)与[方差缩减与前沿](variance-reduction.md)。

## 4. 算法的评价指标

算法页固定追问四件事：假设、迭代格式、停止准则与收敛率；前三节已经给出问题分类与最优性语言，剩下要看迭代式本身。

!!! abstract "定义 4.1（迭代格式与下降方向）"
    称

    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}_k$$

    为算法的**迭代格式**，其中 $\alpha_k>0$ 为**步长**（机器学习中亦称**学习率**），$\boldsymbol{d}_k$ 为**搜索方向**；若 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}_k<0$，称 $\boldsymbol{d}_k$ 为**下降方向**。取 $\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}^k)$ 是梯度法，取 $\boldsymbol{d}_k=-[\nabla^2f(\boldsymbol{x}^k)]^{-1}\nabla f(\boldsymbol{x}^k)$ 是牛顿法。

!!! abstract "定义 4.2（收敛阶）"
    记误差 $e_k=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2$（$k\ge0$）。若存在 $0<c<1$ 使 $e_{k+1}\le ce_k$，称 **Q-线性收敛**；若 $e_{k+1}/e_k\to0$，称 **Q-超线性收敛**；若存在 $c>0$ 使 $e_{k+1}\le ce_k^2$，称 **Q-二次收敛**；若 $e_k=\mathcal{O}(1/k)$ 或 $\mathcal{O}(1/\sqrt{k})$，称**次线性收敛**；若 $\limsup_{k\to\infty}e_k^{1/k}<1$，称 **R-线性收敛**。

!!! abstract "命题 4.1（Q-线性收敛的迭代复杂度）"
    设 $e_{k+1}\le ce_k$、$0<c<1$，则对任意 $\varepsilon\in(0,e_0)$，当 $k\ge\dfrac{\ln(e_0/\varepsilon)}{\ln(1/c)}$ 时有 $e_k\le\varepsilon$，即迭代复杂度为 $\mathcal{O}(\log(1/\varepsilon))$。

??? note "推导"
    **要证**：在 $e_{k+1}\le ce_k$、$0<c<1$ 下，$k\ge\ln(e_0/\varepsilon)/\ln(1/c)$ 时 $e_k\le\varepsilon$，即 $k=\mathcal{O}(\log(1/\varepsilon))$。

    **已知**：$e_{k+1}\le ce_k$ 且 $0<c<1$，故 $\ln c<0$、$\ln(1/c)>0$；$0<\varepsilon<e_0$；$\ln$ 严格增。

    **第一步（展开递推）**：对 $k$ 归纳（$k=0$ 时 $e_0\le e_0$）得 $e_k\le c^ke_0$。

    **第二步（解出 $k$）**：由 $c^ke_0\le\varepsilon$ 得 $k\ln c\le\ln(\varepsilon/e_0)$，除以负数 $\ln c$ 后不等号反向，

    $$k\ge\frac{\ln(\varepsilon/e_0)}{\ln c}=\frac{\ln(e_0/\varepsilon)}{\ln(1/c)}.$$

    **结论**：达到 $e_k\le\varepsilon$ 需 $k=\mathcal{O}(\log(1/\varepsilon))$ 步。$\square$

由命题 4.1，Q-线性收敛只需 $\mathcal{O}(\log(1/\varepsilon))$ 步；次线性 $e_k=\mathcal{O}(1/k)$ 与 $e_k=\mathcal{O}(1/\sqrt{k})$ 分别需要 $\mathcal{O}(1/\varepsilon)$ 与 $\mathcal{O}(1/\varepsilon^2)$ 步。每步代价也要与迭代次数一起看：梯度法每步 $\mathcal{O}(n)$，牛顿法解线性方程组每步 $\mathcal{O}(n^3)$。

停止准则来自最优性条件：无约束光滑问题停在 $\|\nabla f(\boldsymbol{x}^k)\|_2\le\varepsilon$，约束问题停在相应最优性条件的残差足够小，随机方法只在期望意义下成立。相邻函数值之差与步长下界是两种廉价替代判据，但可能被平坦区骗过。

误差口径必须写明：凸问题谈函数值差 $f(\boldsymbol{x}^k)-f^*\le\varepsilon$，非凸问题谈梯度范数，随机问题谈期望；三者不能混用。

## 5. 本区地图

本区共 49 页，沿理论、算法两条主线展开，两条线在对偶处交汇；每组四页的完整阅读顺序与逐页清单见[最优化](index.md)。

**理论主线**：[凸集](convex-sets.md) → [凸函数](convex-functions.md) → [最优性条件](optimality.md) → [对偶理论](duality.md)。

**算法主线**：[梯度下降法](gradient-descent.md) → [梯度类方法与加速](gradient-accelerated.md) → [牛顿法](newton.md) → [对偶算法](dual-algorithms.md) → [增广拉格朗日函数法](alm.md) → [交替方向乘子法](admm.md) → [随机优化算法](sgd.md) → [方差缩减与前沿](variance-reduction.md)。

**建模与补充**：[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md) → [内点法](boyd-interior-point.md) → [几何规划与凸松弛](boyd-gp-relaxation.md)，按需读。

选算法的口诀是：**结构定工具**（凸性、光滑性、约束形态决定方法类型），**数据定批量**（百万级样本只能走随机），**精度定阶数**（高精度小规模用二阶，低精度大模型用一阶）。

求解器的版图是这三句话的工程版本：CVX、CVXPY 这类建模语言按凸性规则判定模型，CPLEX、GUROBI、MOSEK、IPOPT 这类求解器负责迭代。

## 例题

!!! example "例 1（最小二乘与岭回归的凸性）"
    设 $A\in\mathbb{R}^{N\times n}$、$\boldsymbol{b}\in\mathbb{R}^N$。目标 $f(\boldsymbol{\theta})=\frac12\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2$ 的海瑟矩阵为 $A^{\top}A\succeq0$（半正定），故无约束问题为凸问题；$A$ 列满秩时 $A^{\top}A\succ0$（正定），目标强凸、解唯一。加上 $\mu\|\boldsymbol{\theta}\|_2^2$（$\mu>0$）后海瑟矩阵为 $A^{\top}A+2\mu I\succ0$（$I$ 为单位矩阵），无论 $A$ 是否列满秩都强凸、解唯一。

!!! example "例 2（局部极小点不唯一）"
    考察一元函数 $f(t)=t^4-2t^2$。$f'(t)=4t(t^2-1)$ 的零点为 $0,\pm1$；$f''(t)=12t^2-4$，故 $f''(\pm1)=8>0$，$\pm1$ 都是局部极小点且函数值同为 $-1$，而 $f''(0)=-4<0$，$0$ 是局部极大点。两个局部极小点等值只是对称性的巧合：加一个小的线性项后，它们的高度一般不同，从不同初值出发的算法可能停在不同高度。

## 习题

1. 写出岭回归的标准形式，判断其凸性类型，并讨论 $N<n$ 时 $\mu=0$ 与 $\mu>0$ 下解集的差别。
2. 某算法每步代价为 $\mathcal{O}(n^2)$、达到 $f(\boldsymbol{x}^k)-f^*\le\varepsilon$ 的迭代复杂度为 $\mathcal{O}(1/\varepsilon)$；另一算法每步代价为 $\mathcal{O}(n)$、同一误差口径下迭代复杂度为 $\mathcal{O}(\log(1/\varepsilon))$。在 $\varepsilon=10^{-6}$ 时粗算两者的总代价，并据此说明什么规模下选哪个。

??? note "习题答案"
    **1.** 标准形式为 $\min_{\boldsymbol{\theta}}\frac12\|A\boldsymbol{\theta}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{\theta}\|_2^2$；海瑟矩阵为 $A^{\top}A+2\mu I$。$\mu>0$ 时正定，强凸、解唯一；$\mu=0$ 且 $A$ 列满秩时仍唯一。$N<n$ 时 $A^{\top}A$ 奇异：$\mu=0$ 时解集不唯一，$\mu>0$ 恢复唯一性。

    **2.** 第一法总代价约为 $10^{6}n^{2}$，第二法约为 $\ln(10^{6})n\approx14n$，比值约 $7\times10^{4}n$。$n$ 越大第二法优势越明显；大规模问题偏向低每步代价的方法。

## 相关页面

- [凸集](convex-sets.md)：可行域凸性的展开。
- [凸函数](convex-functions.md)：目标凸性与强凸性的判别。
- [最优化](index.md)：本区 49 页的阅读顺序与逐页清单。

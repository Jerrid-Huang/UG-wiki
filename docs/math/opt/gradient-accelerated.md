# 梯度类方法与加速

目标函数不可微（如 $\ell_1$ 范数、核范数）或带约束时，梯度下降不再直接适用，而基追踪、矩阵补全、LASSO（least absolute shrinkage and selection operator）这类问题恰好属于这种情况。本页是这一组页面的入口：先用一个复合问题把三条主线放到同一框架里，再统一记号、并列各页的假设与速率，最后用一个数值例子把三页的结论各用一次。每条定理的证明与推导细节都在对应的主题页中。

!!! tip "前置与后续"
    前置：[梯度下降法](gradient-descent.md)（步长与线搜索、光滑强凸下的线性收敛）、[凸函数](convex-functions.md)（一阶条件、$L$-光滑与 $\mu$-强凸的定义）、[凸集](convex-sets.md)（分离超平面定理与法锥）、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（内积与 2 范数）。
    后续：按本页对照表的顺序读[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)；读完后回到[最优化](index.md) 看全区的安排；把非线性方程组改写为范数极小化见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 这一组页面讨论的问题

[梯度下降法](gradient-descent.md) 的收敛分析默认目标可微，且每一步没有约束。实际问题常在两处越出这个前提：目标在最优点附近不可微（$\ell_1$ 极小、基追踪、矩阵补全），或者还带有一条必须每步满足的约束 $\boldsymbol{x}\in C$（$C$ 为非空闭凸集）；即使目标光滑，梯度下降只看当前梯度，在病态问题上的路径也会呈锯齿状。这三类诉求分别对应次梯度法（subgradient method）、投影（projection）与邻近算子（proximal operator）、动量（momentum）三条路线。

把“光滑部分 + 非光滑或约束部分”写成复合问题

$$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(\boldsymbol{x}),$$

其中 $f$ 凸且 $L$-光滑，$h$ 为适当闭凸函数。$h\equiv0$ 时是光滑无约束问题；$h=I_C$ 取闭凸集 $C$ 的指示函数时，复合方法退化为投影梯度法；$h=\|\cdot\|_1$ 或核范数时，是 LASSO 与矩阵补全这类稀疏、低秩问题。若 $f$ 本身不可微、也没有可分离的光滑项，就只能用它自己的次梯度（subgradient），这是[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的起点。

三页不是同一条假设链上的逐层放松，而是三种互补的结构。次梯度法只要 $f$ 凸与次梯度有界，得到 $\mathcal{O}(1/\sqrt{k})$；邻近算子把 $h$ 一次解到最优，在 $f$ 光滑时把速率提到 $\mathcal{O}(1/k)$；动量与外推不改一阶信息的用量，把光滑情形提到 $\mathcal{O}(1/k^2)$。每提高一阶，都要多付一点结构上的代价；本页后面的对照表把代价与速率并排列出。

还有一条边界要记住：按[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 第 5 节，只用函数值与梯度的线性组合的一阶方法，在光滑凸问题上不可能突破 $\mathcal{O}(1/k^2)$；所以加速不是把方法做复杂，而是把一阶方法能做到的阶做到头。

## 2. 记号

三页沿用下表；本组只讨论确定性方法，迭代点一律用上标，步长符号在各子页独立，跨页比较时只看假设与阶。

| 记号 | 含义 |
| :--- | :--- |
| $\boldsymbol{x}^k$ | 第 $k$ 步迭代点，$k=0,1,2,\dots$；重球法取 $\boldsymbol{x}^{-1}=\boldsymbol{x}^0$ |
| $N$ | 迭代步数（取前 $N$ 个点比较时） |
| $\boldsymbol{x}^*,\ f^*,\ \psi^*$ | 相应问题的极小点与最优值 $f^*=\min f$、$\psi^*=\min\psi$ |
| $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$ | 第 $k$ 步的误差 |
| $\bar{\boldsymbol{x}}^N$ | 前 $N$ 个迭代点中函数值最小的那个 |
| $L,\ \mu,\ \kappa$ | 光滑常数、强凸常数与条件数 $\kappa=L/\mu$ |
| $\alpha_k,\ t_k,\ \eta_k$ | 次梯度法、近似点梯度法、重球法的步长；省略下标时分别记 $\alpha,\ t,\ \eta$ |
| $s$ | Nesterov 加速的步长，通常取 $s\le1/L$ |
| $\theta_k$ | 重球法的动量系数 |
| $\partial f(\boldsymbol{x}),\ \partial h(\boldsymbol{x})$ | 次微分（subdifferential），其中的元素称为次梯度（subgradient） |
| $\boldsymbol{g}_k$ | 第 $k$ 步取的一个次梯度，$\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$ |
| $\boldsymbol{s}$ | 非光滑项 $h$ 的一个次梯度，$\boldsymbol{s}\in\partial h(\boldsymbol{x})$ |
| $\boldsymbol{y}$ | 梯度步后的中间点，或 Nesterov 加速中的外推点 |
| $\operatorname{Proj}_C$ | 到非空闭凸集 $C$ 的投影 |
| $I_C$ | 闭凸集 $C$ 的指示函数 |
| $\operatorname{prox}_{th}$ | $h$ 的邻近算子，定义见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定义 1.1 |
| $R,\ G$ | 初值误差 $R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$ 与次梯度上界 $\|\boldsymbol{g}_k\|_2\le G$ |
| $\epsilon$ | 目标精度，函数值差或迭代误差的阈值 |
| $\operatorname{sgn}$ | 符号函数，$\operatorname{sgn}(0)=0$ |
| $\mathcal{O}(\cdot)$ | 渐近上界记号，如 $\mathcal{O}(1/k)$ |

约定：$(\cdot)^{\top}$ 记转置，$\|\cdot\|_1$ 与 $\|\cdot\|_2$ 分别为 1 范数与 2 范数（见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)）。三页的编号结论各自独立，跨页引用时要写全目标页。

## 3. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) | 次梯度与次微分、$\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 取代“梯度为零”、次梯度法的 $\mathcal{O}(1/\sqrt{k})$ 与步长选取、到闭凸集的投影与投影梯度法。 |
| [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) | 邻近算子的存在唯一性与变分刻画、$\ell_1$ 范数与核范数的软阈值（soft thresholding）、复合问题 $\psi=f+h$ 与近似点梯度法（proximal gradient method，ISTA）的 $\mathcal{O}(1/k)$、步长选择。 |
| [重球法与 Nesterov 加速](gradient-accelerated-momentum.md) | 动量与阻尼系统、二次问题的重球法（heavy ball method）收敛因子 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$、Nesterov 加速梯度法（Nesterov's accelerated gradient method）的 $\mathcal{O}(1/k^2)$ 与最优性下界、连续极限与 Lyapunov 分析。 |

三页按“次梯度 → 邻近 → 加速”排成一条线：第一页处理最一般的不可微目标与约束，第二页把非光滑部分换成一次可精确求解的子问题，第三页再利用历史信息加速光滑问题。每页各有例题与习题，证明与推导都折叠在各自页内；本页不重复证明，只把结论并排放在一起。

要直接跳到结论，可记住三页的主定理：次梯度法的 $\mathcal{O}(1/\sqrt{k})$ 在[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定理 3.1，投影的非扩张性在同页定理 4.1；邻近算子的良定义与软阈值在[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 2.1 与定理 3.1，ISTA 的 $\mathcal{O}(1/k)$ 在同页定理 6.1；重球法与 Nesterov 的速率在[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 的定理 3.1 与定理 5.1。

三页的依赖与假设强弱：

- 次梯度页自足：从定义 1.1 的次微分到定理 4.1 的投影非扩张，只用凸函数与分离超平面定理。
- 邻近页把投影当作 $h=I_C$ 的特例：定义 1.1 的邻近算子包含投影，定理 2.1 的变分刻画以次梯度定义 1.1 为工具，定理 6.1 的 $\mathcal{O}(1/k)$ 以定义 4.1 的 ISTA 为对象。
- 动量页只需 $f$ 光滑与梯度下降的下降引理，不依赖前两页；只有把外推用到复合问题（FISTA）时才回到邻近页的 ISTA。

三页的迭代格式并排如下：

| 方法 | 迭代格式 |
| :--- | :--- |
| 次梯度法 | $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\boldsymbol{g}_k$，$\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$ |
| 投影梯度法 | $\boldsymbol{x}^{k+1}=\operatorname{Proj}_C(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k))$ |
| ISTA | $\boldsymbol{x}^{k+1}=\operatorname{prox}_{t_kh}(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k))$ |
| 重球法 | $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\eta_k\nabla f(\boldsymbol{x}^k)+\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$，$\boldsymbol{x}^{-1}=\boldsymbol{x}^0$ |
| Nesterov 加速 | 取 $\boldsymbol{y}^0=\boldsymbol{x}^0$，对 $k\ge1$：$\boldsymbol{x}^k=\boldsymbol{y}^{k-1}-s\nabla f(\boldsymbol{y}^{k-1})$，$\boldsymbol{y}^k=\boldsymbol{x}^k+\frac{k-1}{k+2}(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$ |

## 4. 代价与速率对照

| 方法 | 假设 | 速率 | 步长与每步代价 |
| :--- | :--- | :--- | :--- |
| 次梯度法 | $f$ 凸，$\|\boldsymbol{g}_k\|_2\le G$ | $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt N=\mathcal{O}(1/\sqrt N)$ | 固定步长 $R/(G\sqrt N)$（给定 $N$）或递减步长；每步一次次梯度与一次减法 |
| 投影梯度法 | $f$ 为 $\mu$-强凸且 $L$-光滑、最优解在 $C$ 内部时可线性收敛；$f$ 仅凸且 $L$-光滑时只保证次线性 | 强凸且内部最优：$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le(1-\mu/L)^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$；仅凸：$f(\boldsymbol{x}^k)-f^*=\mathcal{O}(1/k)$ | 步长 $1/L$（强凸还可取 $2/(L+\mu)$）；每步一次梯度步与一次投影 |
| 近似点梯度法（ISTA） | $f$ 凸且 $L$-光滑，$h$ 适当闭凸且邻近算子可算，步长 $t\le1/L$ | $\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)=\mathcal{O}(1/k)$ | 步长 $t\le1/L$；每步一次梯度步与一次邻近算子 |
| 重球法 | 二次 $f$，已知 $L$ 与 $\mu$ | 误差的渐近每步因子 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$，总迭代 $\mathcal{O}(\sqrt\kappa\log(1/\epsilon))$ | $\eta=4/(\sqrt L+\sqrt\mu)^2$，$\theta=\max\{(1-\sqrt{\eta L})^2,(1-\sqrt{\eta\mu})^2\}$；每步一次梯度与外推 |
| Nesterov 加速 | $f$ 凸且 $L$-光滑 | $f(\boldsymbol{x}^k)-f^*\le2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2=\mathcal{O}(1/k^2)$ | 步长 $s=1/L$；每步一次梯度与外推；用于复合问题即 FISTA，需再加一次邻近算子 |

表中次梯度法的界来自 [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定理 3.1，投影梯度法的收敛性来自同页第 5 节，ISTA 的界来自 [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1；重球法与 Nesterov 的两行来自 [重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 的定理 3.1 与定理 5.1。把 Nesterov 的外推用到 ISTA 上就是 FISTA（fast iterative shrinkage-thresholding algorithm），复合问题同样达到 $\mathcal{O}(1/k^2)$。

每提高一阶，多付的结构代价都写在表里：次梯度法每步最便宜，ISTA 每步多一次邻近算子，加速法每步多一次外推。把函数值差降到 $\epsilon$ 的迭代次数为：

| 方法 | 误差口径 | 迭代次数 |
| :--- | :--- | :--- |
| 次梯度法 | $f(\bar{\boldsymbol{x}}^N)-f^*$ | $\mathcal{O}(1/\epsilon^2)$ |
| ISTA | $\psi(\boldsymbol{x}^k)-\psi^*$ | $\mathcal{O}(1/\epsilon)$ |
| Nesterov 加速 | $f(\boldsymbol{x}^k)-f^*$ | $\mathcal{O}(1/\sqrt\epsilon)$ |

注意“每步成本”与“迭代次数”是两笔账：次梯度法每步最便宜但次数最多，加速法每步多一次外推但次数最少；比较方法时要把表中两列一起看。

选哪一条只看两件事：目标里的非光滑部分能不能一次解到最优——能就用邻近算子与 ISTA，不能才退回次梯度；以及要不要动量带来的加速——要就在光滑或复合迭代上加外推，代价是步长必须按 $L$（重球法还要 $\mu$）来定。

## 5. 阅读路线

三页按“次梯度 → 邻近 → 加速”的顺序读最省力，前一页的工具就是后一页的起点：

1. 先读[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)：它把“梯度为零”换成 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$，给出次梯度法的步长与 $\mathcal{O}(1/\sqrt{k})$，再把约束处理成一次投影。
2. 再读[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)：它把投影推广成邻近算子，用 $\ell_1$ 范数与核范数的软阈值说明“$h$ 一次解到最优”，从而把速率提到 $\mathcal{O}(1/k)$。
3. 最后读[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)：它在光滑问题上加历史位移，二次问题每步因子为 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$，一般凸光滑问题达到 $\mathcal{O}(1/k^2)$。

跳读入口：

- 只想要结论：看第 4 节的对照表，再核对三页的收敛定理——[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定理 3.1、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 的定理 3.1 与定理 5.1。
- 只关心具体算法：直接读第一页第 4–5 节的投影与投影梯度法、第二页第 4–6 节的 ISTA，或第三页第 2–5 节的重球法与 Nesterov 格式。
- 只关心连续解释：读第三页第 6 节的阻尼方程与 Lyapunov 分析，数值验证见[常微分方程数值解](../numerical-analysis/ode.md)。
- 只关心应用：LASSO 与最小二乘的联系见[最小二乘问题](../numerical-linear-algebra/least-squares.md)，核范数与矩阵补全见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)。

## 6. 一个入口例题

!!! example "例 1（三页各用一次）"
    设 $f(\boldsymbol{x})=\frac12(x_1-2)^2+2(x_2+1)^2$、$h(\boldsymbol{x})=\|\boldsymbol{x}\|_1$、$\boldsymbol{x}^0=(0,0)^{\top}$，于是 $L=4$、$\mu=1$、$\kappa=4$。取次梯度步长 $\alpha=0.25$、邻近步长 $t=1/L=0.25$。(1) 用次梯度法走一步（取 $\boldsymbol{s}=\boldsymbol{0}\in\partial h(\boldsymbol{x}^0)$）；(2) 用近似点梯度法走一步，求出复合问题的极小点并判断一步后是否到达；(3) 若去掉 $h$，按相对误差 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2/\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$ 计，估计重球法与步长 $2/(L+\mu)$ 的梯度法把误差降到 $10^{-3}$ 所需步数。

??? note "解答"
    **(1)（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定义 1.1 与第 2 节）**：$\nabla f(\boldsymbol{x}^0)=(-2,4)^{\top}$，$\partial h(\boldsymbol{x}^0)=[-1,1]^2$，取 $\boldsymbol{s}=\boldsymbol{0}$，则 $\boldsymbol{g}_0=(-2,4)^{\top}\in\partial\psi(\boldsymbol{x}^0)$。由该页第 2 节的迭代格式，
    
    $$\boldsymbol{x}^1=\boldsymbol{x}^0-\alpha\boldsymbol{g}_0=(0.5,-1)^{\top} .$$
    
    **(2)（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定义 4.1 与定理 3.1）**：先做梯度步 $\boldsymbol{y}=\boldsymbol{x}^0-t\nabla f(\boldsymbol{x}^0)=(0.5,-1)^{\top}$，再对 $\ell_1$ 范数做阈值 $t=0.25$ 的软阈值：
    
    $$\boldsymbol{x}^1=\big(\operatorname{sgn}(0.5)\max\{0.5-0.25,0\},\ \operatorname{sgn}(-1)\max\{1-0.25,0\}\big)^{\top}=(0.25,-0.75)^{\top} .$$
    
    极小点由 $\boldsymbol{0}\in\partial\psi(\boldsymbol{x}^*)$ 求：$\nabla f(\boldsymbol{x}^*)=(1-2,\,4(-0.75+1))^{\top}=(-1,1)^{\top}$，而 $\partial\|\boldsymbol{x}^*\|_1=\{1\}\times\{-1\}$，取 $\boldsymbol{s}=(1,-1)^{\top}$ 便有 $\nabla f(\boldsymbol{x}^*)+\boldsymbol{s}=\boldsymbol{0}$。$\psi$ 为凸函数，由[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定理 1.1，$\boldsymbol{x}^*=(1,-0.75)^{\top}$ 是全局极小点。一步后的 $\boldsymbol{x}^1=(0.25,-0.75)^{\top}$ 与 $\boldsymbol{x}^*$ 不等，尚未到达；第二步得 $\boldsymbol{x}^2=(0.4375,-0.75)^{\top}$，第一分量继续向 $1$ 移动。按[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1，函数值差以 $\mathcal{O}(1/k)$ 的速度下降；顺带算出 $\psi(\boldsymbol{x}^1)=2.625$、$\psi(\boldsymbol{x}^*)=2.375$，次梯度一步只取了 $\partial h$ 中的一个元素，没有把 $h$ 解到最优。
    
    **(3)（[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 的定理 3.1 与[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的定理 4.1）**：去掉 $h$ 后 $f$ 为二次函数，$L=4$、$\mu=1$、$\kappa=4$，极小点为 $(2,-1)^{\top}$。重球法的渐近每步因子为 $(\sqrt4-1)/(\sqrt4+1)=1/3$，由 $(1/3)^k\le10^{-3}$ 得 $k\ge\ln1000/\ln3\approx6.29$，取 $7$ 步。梯度法取 $\alpha=2/(L+\mu)=0.4$，平方误差的每步因子为 $((\kappa-1)/(\kappa+1))^2=(3/5)^2$，由 $(3/5)^{2k}\le10^{-6}$ 得 $k\ge\ln1000/\ln(5/3)\approx13.52$，取 $14$ 步。两者每步都只算一次梯度，差距来自条件数的依赖：重球法的迭代数是 $\mathcal{O}(\sqrt\kappa\log(1/\epsilon))$，梯度法是 $\mathcal{O}(\kappa\log(1/\epsilon))$。
    
    三问依次用到次梯度页的次梯度定义与定理 1.1、邻近页的定理 3.1 与定理 6.1、动量页的定理 3.1；同一框架下每多一条结构假设，速率提高一阶。

## 术语速查

| 术语 | 一句话 |
| :--- | :--- |
| **次梯度** / **次微分**（subgradient / subdifferential） | 使 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\boldsymbol{g}^{\top}(\boldsymbol{y}-\boldsymbol{x})$ 对一切 $\boldsymbol{y}$ 成立的斜率；全体构成 $\partial f(\boldsymbol{x})$ |
| **投影**（projection）$\operatorname{Proj}_C$ | 到闭凸集 $C$ 的最近点，$1$-Lipschitz，投影梯度法每步调用一次 |
| **邻近算子**（proximal operator） | 把“$h$ 小”与“离 $\boldsymbol{x}$ 近”折中的一次子问题，见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定义 1.1 |
| **软阈值**（soft thresholding） | $\ell_1$ 范数的邻近算子的逐分量形式，LASSO 稀疏性的来源 |
| **LASSO**（least absolute shrinkage and selection operator） | 带 $\ell_1$ 正则的最小二乘；软阈值使其解稀疏 |
| **核范数** | 矩阵奇异值之和，矩阵补全中的低秩正则项；其邻近算子对奇异值做软阈值 |
| **动量**（momentum） / **重球法**（heavy ball method） | 在上一步位移上加惯性以平滑路径；二次问题上的因子见第 4 节 |
| **Nesterov 加速** | 在梯度步之外再做一次外推，光滑凸问题达到 $\mathcal{O}(1/k^2)$ 的最优阶 |
| **ISTA** / **FISTA** | 近似点梯度法及其加速版；FISTA 即 fast iterative shrinkage-thresholding algorithm |
| **条件数**（condition number） | $\kappa=L/\mu$，光滑强凸问题上线性速率由它决定 |

## 小结

- 这一组围绕复合问题 $\psi=f+h$：$h=0$ 是光滑问题，$h=I_C$ 是约束问题，$h$ 为 $\ell_1$ 范数或核范数是稀疏、低秩问题。
- 次梯度法用 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 替代“梯度为零”，但只有 $\mathcal{O}(1/\sqrt{k})$，适合最一般的凸非光滑目标。
- 邻近算子把 $h$ 一次解到最优，ISTA 在 $f$ 光滑时达到 $\mathcal{O}(1/k)$；投影梯度法是 $h=I_C$ 的特例。
- 重球法在二次问题上每步因子为 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$，Nesterov 加速在光滑凸问题上达到 $\mathcal{O}(1/k^2)$ 且是最优阶。
- 选方法先看非光滑部分能否一次解到最优，再看是否需要动量加速；每提高一阶都要多付结构假设或每步计算。
- 这里的每条结论都在子页有完整假设与折叠证明；本页只做对照与导航，不重证。

## 相关页面

- 子页：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)
- 前置：[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)、[凸集](convex-sets.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 相邻与延伸：[牛顿法](newton.md)（二阶信息）、[对偶算法](dual-algorithms.md)（分裂方法）、[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)（约束问题的分裂解法）
- 应用与对照：[最小二乘问题](../numerical-linear-algebra/least-squares.md)（LASSO）、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)（核范数与矩阵补全）、[常微分方程数值解](../numerical-analysis/ode.md)（连续极限）、[非线性方程求根](../numerical-analysis/nonlinear-equations.md)
- 栏目索引：[最优化](index.md)

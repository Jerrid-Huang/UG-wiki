# 机器学习与最优化

监督学习要从 $N$ 个样本里学出从输入到标签的映射，而能被计算的只有「参数化模型 + 损失 + 正则」这一条式子；训练于是归结为在一个参数空间里反复迭代，让目标函数下降，直到最优性条件被满足。最优化为这件事提供两样东西：判断「什么叫解」的语言（标准形式、凸性、KKT 条件、对偶），和「怎样走到解」的算法（梯度、牛顿、增广拉格朗日、交替方向、随机方法）。本页立起这门语言的最小词汇表：标准形式与最优解、问题的分类与凸性的意义、机器学习中的五类典型优化问题、评价算法的四个指标，最后是本栏目的理论—算法双主线地图。

!!! tip "前置与后续"
    前置：线性代数（矩阵的秩、特征值与正定性）、多元微积分（梯度与 Hessian）、概率论（期望与方差）。后续：本页只交代语言与地图，展开依次见[凸集](convex-sets.md)、[凸函数](convex-functions.md)、[最优性条件](optimality.md)、[对偶理论](duality.md)；算法从[梯度下降法](gradient-descent.md)开始，规模大到百万维时落到[随机优化算法](sgd.md)。

## 1. 优化问题的标准形式

所有具体模型，无论是拟合一条直线还是训练一个大模型，都先被写成同一个骨架：在一个可行集上极小化一个标量函数。先把记号定死，后面各页才能谈「解」。

!!! abstract "定义 1.1（优化问题的标准形式）"
    设 $\boldsymbol{x}\in\mathbb{R}^n$，称
    
    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ f(\boldsymbol{x})\quad \text{s.t.}\quad c_i(\boldsymbol{x})\le 0,\ i=1,\dots,m,\qquad c_i(\boldsymbol{x})=0,\ i=m+1,\dots,m+l$$
    
    为优化问题的**标准形式**。其中 $\boldsymbol{x}$ 称为**决策变量**，$n$ 称为问题规模；$f:\mathbb{R}^n\to\mathbb{R}$ 称为**目标函数**；$m$ 个不等式约束与 $l$ 个等式约束的公共解集
    
    $$\mathcal{X}=\{\boldsymbol{x}\in\mathbb{R}^n\mid c_i(\boldsymbol{x})\le 0,\ i\le m;\ c_i(\boldsymbol{x})=0,\ i>m\}$$
    
    称为**可行域**。约束的集合写法 $\boldsymbol{x}\in\mathcal{X}$ 与函数写法就可行性与最优值而言等价，但代数形式决定了后面能用哪条约束品性（LICQ、MFCQ），故两种写法按需切换；$\mathcal{X}=\mathbb{R}^n$ 时称**无约束问题**。
    
!!! abstract "定义 1.2（最优值、全局极小点与局部极小点）"
    设 $\mathcal{X}$ 为可行域，$f^*=\inf_{\boldsymbol{x}\in\mathcal{X}}f(\boldsymbol{x})$ 称为**最优值**。若 $\boldsymbol{x}^*\in\mathcal{X}$ 且 $f(\boldsymbol{x}^*)=f^*$，称 $\boldsymbol{x}^*$ 为**全局极小点**，全体全局极小点记作 $\mathcal{X}^*$。若存在 $\delta>0$，使 $f(\boldsymbol{x}^*)\le f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathcal{X}\cap B(\boldsymbol{x}^*,\delta)$ 成立，称 $\boldsymbol{x}^*$ 为**局部极小点**；当等号仅在 $\boldsymbol{x}=\boldsymbol{x}^*$ 处取到，称为**严格局部极小点**。$\mathcal{X}=\varnothing$ 时称问题**不可行**，$f^*=-\infty$ 时称**无下界**。

求问题 (1) 时我们想要的是全局极小点，但实际问题的复杂性往往只允许得到局部极小点；非凸目标的局部极小点可以有无穷多个且都未必全局，这正是第 2 节要把凸性单独拎出来的原因。

同一问题的三种**等价变形**值得记住：极大化改极小化，即 $\max_{\boldsymbol{x}\in\mathcal{X}}f(\boldsymbol{x})=-\min_{\boldsymbol{x}\in\mathcal{X}}\big(-f(\boldsymbol{x})\big)$，两个问题的最优解集相同；等式约束可以消元，例如 $\min x_1^2+x_2^2$ 受 $x_1+x_2=1$ 约束，消去 $x_2$ 得 $f=2x_1^2-2x_1+1$，故 $\boldsymbol{x}^*=(1/2,1/2)$、$f^*=1/2$；约束还可以转成罚项，代价是解不再严格可行，好处是子问题变成无约束的。

!!! abstract "命题 1.1（罚问题给出原问题的下界）"
    设 $P:\mathbb{R}^n\to\mathbb{R}$ 满足 $P(\boldsymbol{x})\ge 0$ 对一切 $\boldsymbol{x}$ 成立、且 $P(\boldsymbol{x})=0$ 当且仅当 $\boldsymbol{x}\in\mathcal{X}$。对 $\mu>0$ 记罚问题的最优值
    
    $$g(\mu)=\inf_{\boldsymbol{x}\in\mathbb{R}^n}\big[f(\boldsymbol{x})+\mu P(\boldsymbol{x})\big],$$
    
    则 $g(\mu)\le f^*$ 对一切 $\mu>0$ 成立，且 $g$ 关于 $\mu$ 单调不减（$f^*=\pm\infty$ 时按扩展实数的不等式理解，两侧同号无穷时结论显然）。
    
??? note "证明"
    **要证**：$g(\mu)\le f^*$ 对一切 $\mu>0$ 成立，且 $g$ 关于 $\mu$ 单调不减。
    
    **已知**：$P(\boldsymbol{x})\ge0$ 且 $P(\boldsymbol{x})=0$ 当且仅当 $\boldsymbol{x}\in\mathcal{X}$（命题 1.1 的假设）；$f^*=\inf_{\boldsymbol{x}\in\mathcal{X}}f(\boldsymbol{x})$（定义 1.2）；下确界的定义——$\inf$ 是最大的下界，故任何下界都不超过它，且下确界保序：$u(\boldsymbol{x})\le v(\boldsymbol{x})$ 处处成立时 $\inf u\le\inf v$。
    
    **第一步（让罚项在可行点上消失）**：先把罚问题的目标值在可行点上退回 $f$，否则无由把 $g(\mu)$ 与 $f^*$ 联系起来。取任一 $\boldsymbol{x}\in\mathcal{X}$，由 $P(\boldsymbol{x})=0$ 得
    
    $$f(\boldsymbol{x})+\mu P(\boldsymbol{x})=f(\boldsymbol{x}).$$
    
    **第二步（把全空间的下确界压到可行域上）**：$g(\mu)$ 是全体 $\boldsymbol{x}\in\mathbb{R}^n$ 上的下确界，而 $\mathcal{X}\subseteq\mathbb{R}^n$ 只是其中一部分，故第一步的等式给出 $g(\mu)\le f(\boldsymbol{x})$ 对每个 $\boldsymbol{x}\in\mathcal{X}$ 成立；对这个不等式在 $\mathcal{X}$ 上取下确界（$g(\mu)$ 是集合 $\{f(\boldsymbol{x})\mid\boldsymbol{x}\in\mathcal{X}\}$ 的一个下界，而 $\inf$ 是最大的下界），得
    
    $$g(\mu)\le\inf_{\boldsymbol{x}\in\mathcal{X}}f(\boldsymbol{x})=f^*.$$
    
    **第三步（单调性）**：这一步不需要 $P$ 在可行域上为零，只用 $P\ge0$。设 $0<\mu_1\le\mu_2$，对每个 $\boldsymbol{x}\in\mathbb{R}^n$ 有 $\mu_1P(\boldsymbol{x})\le\mu_2P(\boldsymbol{x})$，于是
    
    $$f(\boldsymbol{x})+\mu_1P(\boldsymbol{x})\le f(\boldsymbol{x})+\mu_2P(\boldsymbol{x}),$$
    
    两边同取下确界，由「已知」第三条的保序性得 $g(\mu_1)\le g(\mu_2)$。
    
    **结论**：$g(\mu)\le f^*$ 恒成立且 $g$ 单调不减，即 $\{g(\mu)\}_{\mu>0}$ 是 $f^*$ 的一串下界，$\mu\to\infty$ 时单调上升逼近 $f^*$（一定条件下相等）——这正是二次罚函数法与增广拉格朗日法的出发点。$\square$
    
## 2. 问题的分类

分类不是给问题贴标签，而是决定可用的理论工具与每步代价：同一模型换个写法就落到不同切面，能用的算法也随之改变。课本按六个切面切开（第 1 讲 p.12），每一个切面都对应一整套语言。

| 切面 | 两类 | 对理论与算法的后果 |
| :--- | :--- | :--- |
| 目标与约束的形式 | 线性 / 非线性 | 线性有单纯形法与内点法的全局保证 |
| 解的性质 | 凸 / 非凸 | 凸：稳定点即全局；非凸：只保证局部 |
| 光滑性 | 光滑 / 非光滑 | 梯度与牛顿 vs 次梯度与邻近算子 |
| 变量取值 | 连续 / 离散 | 微积分与凸分析 vs 分支定界、割平面 |
| 有无约束 | 无约束 / 有约束 | 线搜索 vs 投影、罚函数、ALM、ADMM |
| 数据来源 | 确定 / 随机 | 只用无偏梯度，速率受方差制约 |

其中最要紧的一刀是凸性。凸优化问题指目标函数与可行域同时为凸的情形，此时局部与全局之间的鸿沟消失。

!!! abstract "定义 2.1（凸优化问题）"
    若标准形式中的目标函数 $f$ 是凸函数、可行域 $\mathcal{X}$ 是凸集，则称该问题为**凸优化问题**，否则为**非凸优化问题**。

    定义只要求 $\mathcal{X}$ 凸。教材与讲义常用的写法「$c_i$（$i\le m$）凸、$c_i$（$i>m$）仿射」是判定 $\mathcal{X}$ 凸的一种**充分条件**——凸函数的下水平集之交仍凸、仿射等式约束给出超平面之交——而不是定义的一部分，也不是必要条件：同一个凸集可以有无数种写法，其中不少既不凸也不仿射，却仍刻画出凸集（见下方注）。

!!! note "注（约束形式与凸性）"
    约束函数凸/仿射只是**给出**凸可行域的一种方式，不是凸性的必要条件。$\mathcal{X}=\{(x_1,x_2):x_1^2+x_2^2\le 1\}$ 是凸集，除了写成「凸函数 $\le 0$」之外，也等于无穷多条仿射不等式的交：
    
    $$\mathcal{X}=\{(x_1,x_2):\boldsymbol{a}^{\top}\boldsymbol{x}\le 1\ \text{对一切}\ \|\boldsymbol{a}\|_2\le 1\},$$
    
    反方向要小心：若某组 $c_i$ 让 $\mathcal{X}$ 非凸，问题一定非凸（定义要求 $\mathcal{X}$ 凸）；但这不说明凸约束的写法唯一，也不说明非凸写法不能描述凸集。
    
    判断建模是否为凸，正确顺序是：先看 $\mathcal{X}$ 是否凸（直接验证，或由[保凸运算](convex-sets.md)推出），再看 $f$ 是否凸；只有当 $\mathcal{X}$ 由 $c_i$ 显式给出时，才用「$c_i$ 凸 / 仿射」这条充分条件去验证。

!!! abstract "定理 2.1（凸问题的局部极小点即全局极小点）"
    设问题为凸优化问题、可行域 $\mathcal{X}\neq\varnothing$，若 $\boldsymbol{x}^*\in\mathcal{X}$ 是局部极小点，则 $\boldsymbol{x}^*$ 是全局极小点。
    
??? note "证明"
    **要证**：设 $\mathcal{X}$ 凸、$f$ 凸，若 $\boldsymbol{x}^*\in\mathcal{X}$ 是局部极小点，则 $f(\boldsymbol{x}^*)\le f(\boldsymbol{y})$ 对一切 $\boldsymbol{y}\in\mathcal{X}$ 成立。
    
    **已知**：定义 2.1（凸优化问题：$f$ 凸、$\mathcal{X}$ 凸）；定义 1.2（$\boldsymbol{x}^*$ 局部极小，即存在 $\delta>0$ 使 $f(\boldsymbol{x}^*)\le f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathcal{X}\cap B(\boldsymbol{x}^*,\delta)$ 成立）；$f$ 凸即 $f\big((1-\lambda)\boldsymbol{u}+\lambda\boldsymbol{v}\big)\le(1-\lambda)f(\boldsymbol{u})+\lambda f(\boldsymbol{v})$（$\lambda\in[0,1]$）；$\mathcal{X}$ 凸即对连接两点的线段封闭。
    
    **第一步（反设并造出连接点）**：直接比较所有可行点的函数值与 $f(\boldsymbol{x}^*)$ 无从下手，于是反设存在更低的点，再用凸性把整条线段压到更低。设存在 $\boldsymbol{y}\in\mathcal{X}$ 使 $f(\boldsymbol{y})<f(\boldsymbol{x}^*)$。由 $\mathcal{X}$ 凸，对 $\lambda\in(0,1)$ 有点 $\boldsymbol{x}_\lambda=(1-\lambda)\boldsymbol{x}^*+\lambda\boldsymbol{y}\in\mathcal{X}$。
    
    **第二步（用凸性把函数值压到 $f(\boldsymbol{x}^*)$ 以下）**：这一步只需把 Jensen 型不等式右侧的 $f(\boldsymbol{x}^*)$ 提出来，严格不等号来自 $f(\boldsymbol{y})<f(\boldsymbol{x}^*)$ 与 $\lambda>0$：
    
    $$f(\boldsymbol{x}_\lambda)\le(1-\lambda)f(\boldsymbol{x}^*)+\lambda f(\boldsymbol{y})=f(\boldsymbol{x}^*)+\lambda\big(f(\boldsymbol{y})-f(\boldsymbol{x}^*)\big)<f(\boldsymbol{x}^*).$$
    
    **第三步（取足够小的 $\lambda$ 进入邻域）**：要撞上局部极小点的定义，还得让 $\boldsymbol{x}_\lambda$ 落在 $B(\boldsymbol{x}^*,\delta)$ 内。注意 $\|\boldsymbol{x}_\lambda-\boldsymbol{x}^*\|=\lambda\|\boldsymbol{y}-\boldsymbol{x}^*\|$，而 $f(\boldsymbol{y})<f(\boldsymbol{x}^*)$ 说明 $\boldsymbol{y}\neq\boldsymbol{x}^*$、$\|\boldsymbol{y}-\boldsymbol{x}^*\|>0$，故取 $0<\lambda<\min\{1,\ \delta/\|\boldsymbol{y}-\boldsymbol{x}^*\|\}$ 时 $\|\boldsymbol{x}_\lambda-\boldsymbol{x}^*\|<\delta$ 与 $\boldsymbol{x}_\lambda\in\mathcal{X}$ 同时成立，于是 $\boldsymbol{x}_\lambda\in B(\boldsymbol{x}^*,\delta)\cap\mathcal{X}$，从而 $f(\boldsymbol{x}^*)\le f(\boldsymbol{x}_\lambda)$，与第二步的严格不等式矛盾。
    
    **结论**：反设不成立，凸问题的局部极小点 $\boldsymbol{x}^*$ 满足 $f(\boldsymbol{x}^*)\le f(\boldsymbol{y})$ 对一切 $\boldsymbol{y}\in\mathcal{X}$，即它是全局极小点。$\square$
    
凸性的第二个好处是 KKT 条件从必要条件升级为充分条件：只要找到一个满足 KKT 的点，就已经解决了问题，不必再比较函数值。

!!! abstract "命题 2.1（凸问题的 KKT 点即全局最优）"
    设 $f$ 与 $c_i$（$i\le m$）为凸函数、$c_i$（$i>m$）为仿射函数（这一组条件保证 $\mathcal{X}$ 凸），$\boldsymbol{x}^*\in\mathcal{X}$。若存在乘子 $\lambda_i\ge 0$（$i\le m$）使
    
    $$\nabla f(\boldsymbol{x}^*)+\sum_{i=1}^{m+l}\lambda_i\nabla c_i(\boldsymbol{x}^*)=\boldsymbol{0},\qquad \lambda_i c_i(\boldsymbol{x}^*)=0,\ i\le m,$$
    
    则 $\boldsymbol{x}^*$ 是全局极小点。
    
??? note "证明"
    **要证**：若 $\boldsymbol{x}^*\in\mathcal{X}$ 且存在乘子 $\lambda_i$ 使 KKT 条件成立，则 $f(\boldsymbol{x}^*)\le f(\boldsymbol{y})$ 对一切 $\boldsymbol{y}\in\mathcal{X}$ 成立。
    
    **已知**：$f$ 凸、$c_i$（$i\le m$）凸、$c_i$（$i>m$）仿射，故约束的公共解集 $\mathcal{X}$ 凸（命题 2.1 的假设与定义 2.1 下的注）；凸函数的一阶下界 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)+\nabla f(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)$，对每个 $c_i$ 同样适用（[凸函数](convex-functions.md) 中的一阶条件）；乘子条件 $\nabla f(\boldsymbol{x}^*)+\sum_{i=1}^{m+l}\lambda_i\nabla c_i(\boldsymbol{x}^*)=\boldsymbol{0}$、$\lambda_i c_i(\boldsymbol{x}^*)=0$ 与 $\lambda_i\ge0$（$i\le m$）；$\boldsymbol{y}\in\mathcal{X}$ 即 $c_i(\boldsymbol{y})\le0$（$i\le m$）、$c_i(\boldsymbol{y})=0$（$i>m$）。
    
    **第一步（把函数值比较化归为一个内积的符号）**：一阶下界把 $f(\boldsymbol{y})-f(\boldsymbol{x}^*)$ 压到一个线性项上，所以只要证明这个线性项非负就够了。对任意 $\boldsymbol{y}\in\mathcal{X}$，由 $f$ 凸的一阶下界，只需证
    
    $$\nabla f(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)\ge0.$$
    
    **第二步（逐类估计约束的内积）**：乘子等式把梯度写成 $\nabla c_i$ 的组合，故逐个估计 $\nabla c_i(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)$ 的符号。对 $i\le m$：由 $c_i$ 凸的一阶下界、$c_i(\boldsymbol{y})\le0$ 得 $\nabla c_i(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)\le c_i(\boldsymbol{y})-c_i(\boldsymbol{x}^*)\le -c_i(\boldsymbol{x}^*)$。若 $\lambda_i=0$，该项在求和里直接消失，无需估计；若 $\lambda_i>0$，互补松弛 $\lambda_i c_i(\boldsymbol{x}^*)=0$ 给出 $c_i(\boldsymbol{x}^*)=0$，于是该内积 $\le0$，而求和式前有负号、乘上 $\lambda_i\ge0$ 后该项 $\ge0$——互补松弛在这里恰好补上了「$c_i(\boldsymbol{x}^*)<0$ 时内积可能为正」这个缺口。对 $i>m$：$c_i$ 仿射给出中值等式，
    
    $$\nabla c_i(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)=c_i(\boldsymbol{y})-c_i(\boldsymbol{x}^*)=0-0=0.$$
    
    **第三步（合并）**：把乘子等式移项，代入第二步的符号结论：
    
    $$\nabla f(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)=-\sum_{i=1}^{m+l}\lambda_i\nabla c_i(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)\ge0.$$
    
    把上式代入第一步的一阶下界：$f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)+\nabla f(\boldsymbol{x}^*)^{\top}(\boldsymbol{y}-\boldsymbol{x}^*)\ge f(\boldsymbol{x}^*)$。
    
    **结论**：满足 KKT 条件的可行点 $\boldsymbol{x}^*$ 是全局极小点，即凸问题的 KKT 条件是充分的——找到这样的点就不必再比较函数值。$\square$
    
非凸情形没有这两个礼物：稳定点可能是局部极小点、全局极小点，也可能是鞍点，只能指望算法停在 $\|\nabla f\|\le\varepsilon$ 的稳定点。深度学习正落在最难的交点上——非凸、非光滑、随机三样都占。

## 3. 机器学习中的优化

监督学习把「学得好」翻译成「平均损失小」。模型写成 $\hat f=h(\boldsymbol{x},\boldsymbol{\theta})$，损失 $\ell$ 控制拟合不足，正则项 $\phi$ 控制过拟合，两者相加再平均就是训练目标。

!!! abstract "定义 3.1（经验风险最小化的有限和形式）"
    给定数据对 $(\boldsymbol{x}_i,y_i)$、$i=1,\dots,N$，取模型 $h(\cdot;\boldsymbol{\theta})$、损失 $\ell$ 与正则项 $\phi$，称
    
    $$\min_{\boldsymbol{\theta}\in\mathcal{W}}\ \frac{1}{N}\sum_{i=1}^{N}\ell\big(h(\boldsymbol{x}_i,\boldsymbol{\theta}),y_i\big)+\mu\phi(\boldsymbol{\theta})$$
    
    为**经验风险最小化**（empirical risk minimization）的**有限和形式**；$\mu\ge0$ 为**正则化参数**，$\phi(\boldsymbol{\theta})=\|\boldsymbol{\theta}\|_2^2$ 时称**岭回归**，$\phi(\boldsymbol{\theta})=\|\boldsymbol{\theta}\|_1$ 时称 **LASSO**。

训练误差由三部分组成：模型误差（模型类不够富）、估计误差（数据有限）、优化误差（没算到最优）。优化只负责第三项，却决定了训练能否复现；问题非凸、算力不足、算法选错，都会让这一项留下来。

线性回归取平方损失。若噪声是独立同分布的高斯白噪声，最小二乘不是随手挑的损失，而是最大似然估计的必然结果。

!!! abstract "命题 3.1（高斯噪声下最小二乘即最大似然）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{x}\in\mathbb{R}^n$，观测 $\boldsymbol{b}=A\boldsymbol{x}+\boldsymbol{\varepsilon}\in\mathbb{R}^m$，其中 $\varepsilon_i\sim N(0,\sigma^2)$ 相互独立。则对数似然函数极大化与最小二乘问题
    
    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \frac{1}{2}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$$
    
    的解相同，且求解时不需要知道 $\sigma^2$。
    
??? note "推导"
    **要证**：极大化对数似然 $\ell(\boldsymbol{x})$ 与极小化 $\frac{1}{2}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$ 有相同的解集，且求解不必知道 $\sigma^2$。
    
    **已知**：$\varepsilon_i=b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x}\sim N(0,\sigma^2)$ 相互独立（$i=1,\dots,m$，$A$ 的第 $i$ 行为 $\boldsymbol{a}_i^{\top}$）；相互独立时联合密度等于各自密度之积；$\ln$ 在 $(0,\infty)$ 上严格增，故不改变极大点的位置；$\sigma^2>0$。
    
    **第一步（写单个样本的密度）**：把 $b_i$ 的分布中心从 $0$ 平移到 $\boldsymbol{a}_i^{\top}\boldsymbol{x}$，即把 $\varepsilon_i=b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x}$ 代入 $N(0,\sigma^2)$ 的密度：
    
    $$p(b_i\mid\boldsymbol{a}_i;\boldsymbol{x})=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\Big(-\frac{(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x})^2}{2\sigma^2}\Big).$$
    
    **第二步（连乘、取对数，化为平方和）**：独立性给出似然是 $m$ 个因子之积，取对数把积变成和：
    
    $$\ell(\boldsymbol{x})=\ln\prod_{i=1}^{m}p(b_i\mid\boldsymbol{a}_i;\boldsymbol{x})=-\frac{m}{2}\ln(2\pi)-m\ln\sigma-\frac{1}{2\sigma^2}\sum_{i=1}^{m}(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x})^2,$$
    
    其中 $\sum_{i=1}^{m}(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x})^2=\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$。
    
    **第三步（丢掉与 $\boldsymbol{x}$ 无关的项）**：前两项只含 $m$ 与 $\sigma$，第三项的系数 $\frac{1}{2\sigma^2}>0$，故对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2$ 有 $\ell(\boldsymbol{x}_1)\ge\ell(\boldsymbol{x}_2)$ 当且仅当 $\|A\boldsymbol{x}_1-\boldsymbol{b}\|_2^2\le\|A\boldsymbol{x}_2-\boldsymbol{b}\|_2^2$（不等式两边同乘一个正数、同加一个常数，方向不变），两种准则的 argmax 与 argmin 因此重合；$\sigma^2$ 只出现在系数里，不参与 $\boldsymbol{x}$ 的比较。
    
    **结论**：高斯噪声假设下最小二乘解就是最大似然解，$\sigma^2$ 只影响似然的常数项。$\square$
    
噪声不是高斯时两者不再等价：重尾噪声下应换成最小一乘 $\min\|A\boldsymbol{x}-\boldsymbol{b}\|_1$，一般形式写成 $\min\rho(A\boldsymbol{x}-\boldsymbol{b})$，$\rho$ 取 Laplace、Tukey 或 Student-$t$ 对应不同的稳健性。

逻辑回归把二分类的概率取为 Sigmoid 变换，再用最大似然得到交叉熵损失。

!!! abstract "定义 3.2（逻辑回归与交叉熵损失）"
    设标签 $y\in\{-1,1\}$，Sigmoid 函数 $\theta(z)=\dfrac{1}{1+\exp(-z)}$。逻辑回归假设 $p(y\mid\boldsymbol{a};\boldsymbol{x})=\theta(y\,\boldsymbol{a}^{\top}\boldsymbol{x})$，其最大似然估计为
    
    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \sum_{i=1}^{m}\ln\big(1+\exp(-y_i\boldsymbol{a}_i^{\top}\boldsymbol{x})\big)+\lambda\|\boldsymbol{x}\|_2^2\quad\text{或}\quad\lambda\|\boldsymbol{x}\|_1,$$
    
    第一项称为**交叉熵损失**（logistic loss）；它是凸函数，加上 $\lambda>0$ 的平方正则后成为强凸问题。
    
支持向量机把分类间隔写进损失：只要间隔 $y\,\boldsymbol{a}^{\top}\boldsymbol{w}\ge 1$ 就不罚，否则按超过 $1$ 的差额线性受罚。

!!! abstract "定义 3.3（hinge 损失与支持向量机）"
    **hinge 损失**（合页损失）为 $\ell_{\mathrm{hinge}}(z)=\max\{0,1-z\}$。支持向量机求解
    
    $$\min_{\boldsymbol{w}\in\mathbb{R}^n}\ \frac{\lambda}{2}\|\boldsymbol{w}\|_2^2+\frac{1}{N}\sum_{i=1}^{N}\max\big\{0,1-y_i\boldsymbol{w}^{\top}\boldsymbol{a}_i\big\},$$
    
    它是凸优化问题，且 $\lambda$ 控制间隔最大化与训练误差之间的折中。
    
!!! abstract "命题 3.2（hinge 损失是 0–1 损失的凸上界）"
    记 0–1 损失 $\ell_{01}(z)=\mathbf{1}\{z<0\}$。则对一切 $z$ 有 $\ell_{01}(z)\le\ell_{\mathrm{hinge}}(z)$，且 $\ell_{\mathrm{hinge}}$ 是凸函数。
    
??? note "证明"
    **要证**：$\ell_{01}(z)\le\ell_{\mathrm{hinge}}(z)$ 对一切 $z\in\mathbb{R}$ 成立，且 $\ell_{\mathrm{hinge}}$ 是凸函数。
    
    **已知**：$\ell_{01}(z)=\mathbf{1}\{z<0\}$ 只取 $0,1$ 两个值；$\ell_{\mathrm{hinge}}(z)=\max\{0,1-z\}$；仿射函数是凸函数，且有限个凸函数的逐点最大值仍是凸函数（[凸函数](convex-functions.md) 保凸运算中的两条）。
    
    **第一步（按 $z$ 的三段逐一比较）**：两个函数都是分段仿射的，分段点分别是 $\ell_{01}$ 的跳变点 $z=0$ 与 $\ell_{\mathrm{hinge}}$ 的折点 $z=1$，故把实轴切成三段，段内直接代入。$z\ge1$：$\ell_{01}(z)=0$，$\ell_{\mathrm{hinge}}(z)=0$，等号成立；$0\le z<1$：$\ell_{01}(z)=0$，而 $\ell_{\mathrm{hinge}}(z)=1-z>0$；$z<0$：$\ell_{01}(z)=1$，而 $\ell_{\mathrm{hinge}}(z)=1-z>1$。三种情形覆盖 $\mathbb{R}$，且都有 $\ell_{01}\le\ell_{\mathrm{hinge}}$。
    
    **第二步（凸性的准备：两个仿射函数保持凸组合）**：凸性不能靠「取最大值看起来像凸」断言，要落到定义上。记 $g_1(z)=0$、$g_2(z)=1-z$，二者都是仿射函数，故对 $\theta\in[0,1]$ 与任意 $z_1,z_2$ 有
    
    $$g_j\big(\theta z_1+(1-\theta)z_2\big)=\theta g_j(z_1)+(1-\theta)g_j(z_2)\qquad(j=1,2).$$
    
    **第三步（取 $\max$ 得凸性）**：把上面的等式代入 $\ell_{\mathrm{hinge}}=\max_{j}g_j$ 的定义，得到待验证的链式不等式：
    
    $$\ell_{\mathrm{hinge}}\big(\theta z_1+(1-\theta)z_2\big)=\max_{j=1,2}\big[\theta g_j(z_1)+(1-\theta)g_j(z_2)\big]\le\theta\max_{j=1,2}g_j(z_1)+(1-\theta)\max_{j=1,2}g_j(z_2),$$
    
    最后一步是因为 $\theta g_j(z_1)\le\theta\max_{k}g_k(z_1)$ 与 $(1-\theta)g_j(z_2)\le(1-\theta)\max_{k}g_k(z_2)$ 对 $j=1,2$ 都成立，再在最外层取 $\max$。
    
    **结论**：0–1 损失被 hinge 损失逐点控制，且 hinge 是凸函数，所以最小化 hinge 是 0–1 损失的一个凸代理（surrogate）；0–1 损失本身既不凸也不连续（在 $z=0$ 处跳变），无法直接最小化。$\square$
    
这一条给出了「用 hinge 代替 0–1」的合法理由：0–1 损失既不凸也不连续，最小化它无从下手；hinge 是它的凸上界，于是最小化 hinge 相当于最小化 0–1 损失的一个凸代理（surrogate）。

带 $\ell_2^2$ 正则的线性回归（Tikhonov 正则化、岭回归）还有两个值得对照的写法：罚形式 $\min\frac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_2^2$ 的目标函数因正则项而强凸，解的性质因此改善；约束形式 $\min\frac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$ 受 $\|\boldsymbol{x}\|_2\le\sigma$ 约束，两者最优性条件同类，$\mu$ 与 $\sigma$ 取到一定关系时解相同。稀疏性则要靠 $\ell_1$：LASSO、约束版 $\|\boldsymbol{x}\|_1\le\sigma$、以及 $\min\|\boldsymbol{x}\|_1$ 受 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2\le\nu$ 约束在思想上相近但所属问题种类不同；融合 LASSO 再对 $F\boldsymbol{x}$ 加 $\ell_1$ 罚，用来控制相邻系数的平稳度。矩阵情形同理：秩 $\operatorname{rank}(X)$ 不可算，换成核范数 $\|X\|_*=\sum_i\sigma_i(X)$ 得到凸松弛。

深度学习把 $h$ 换成 $L$ 层复合 $\boldsymbol{y}^{(l)}=\phi\big(W^{(l)}\boldsymbol{y}^{(l-1)}+\boldsymbol{b}^{(l)}\big)$，最后一层接 softmax、损失取交叉熵。这一步跨过了凸性的边界：参数 $\boldsymbol{W}=(W^{(1)},\dots,W^{(L+1)})$ 高维（VGG16 约 1.4 亿、GPT-3 约 1750 亿、GPT-4 约 1.8 万亿），损失曲面上有大量鞍点与平坦区，训练只能停在局部最优附近；样本量也大（ImageNet 约 1400 万张图），每步都算全梯度不可行。实际用的是 Adam 这类自适应随机方法，这也解释了为什么本栏目的最后一组页面要讲随机优化与方差缩减。

## 4. 算法的评价指标

算法页固定追问四件事：假设（凸？光滑？）、迭代式、停止准则、收敛率。四件事在前三节已有两个前提——问题类型给了假设，最优性条件给了停止的信号——剩下的全在迭代式上。

!!! abstract "定义 4.1（迭代格式与下降方向）"
    称
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k$$
    
    为算法的**迭代格式**，其中 $\alpha_k>0$ 为**步长**（机器学习中称**学习率**），$\boldsymbol{d}_k$ 为**搜索方向**；若 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k<0$，称 $\boldsymbol{d}_k$ 为**下降方向**。取 $\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$ 是梯度法，取 $\boldsymbol{d}_k=-[\nabla^2f(\boldsymbol{x}_k)]^{-1}\nabla f(\boldsymbol{x}_k)$ 是牛顿法。

!!! abstract "定义 4.2（收敛阶）"
    记误差 $e_k=\|\boldsymbol{x}_k-\boldsymbol{x}^*\|$。若存在 $0<c<1$ 使 $e_{k+1}\le ce_k$，称 **Q-线性收敛**；若 $e_{k+1}/e_k\to0$，称 **Q-超线性收敛**；若存在 $c>0$ 使 $e_{k+1}\le ce_k^2$，称 **Q-二次收敛**；若 $e_k=\mathcal{O}(1/k)$ 或 $\mathcal{O}(1/\sqrt{k})$，称**次线性收敛**。若 $\limsup_{k\to\infty}e_k^{1/k}<1$，称 **R-线性收敛**，即误差被某个 Q-线性序列控制。

上界与误差的关系直接决定迭代次数：速率给出的是每步缩小多少，迭代复杂度给出的是缩小到 $\varepsilon$ 要多少步。

!!! abstract "命题 4.1（Q-线性收敛的迭代复杂度）"
    设 $\{e_k\}$ 满足 $e_{k+1}\le ce_k$、$0<c<1$，则对任意 $\varepsilon\in(0,e_0)$，当
    
    $$k\ge\frac{\ln(e_0/\varepsilon)}{\ln(1/c)}$$
    
    时有 $e_k\le\varepsilon$；即迭代复杂度为 $\mathcal{O}(\log(1/\varepsilon))$。
    
??? note "推导"
    **要证**：在 $e_{k+1}\le ce_k$、$0<c<1$ 下，对任意 $\varepsilon\in(0,e_0)$，只要 $k\ge\dfrac{\ln(e_0/\varepsilon)}{\ln(1/c)}$ 就有 $e_k\le\varepsilon$，即迭代复杂度为 $\mathcal{O}(\log(1/\varepsilon))$。
    
    **已知**：$e_{k+1}\le ce_k$ 与 $0<c<1$，故 $\ln c<0$、$\ln(1/c)=-\ln c>0$；$0<\varepsilon<e_0$，故 $\ln(e_0/\varepsilon)>0$；$\ln$ 严格增，故 $c^ke_0\le\varepsilon$ 等价于 $k\ln c+\ln e_0\le\ln\varepsilon$。
    
    **第一步（把递推展开成闭式）**：要求 $e_k$ 的界，先把 $k$ 步递推叠起来。对 $k$ 归纳：$k=0$ 时 $e_0=c^0e_0$；若 $e_k\le c^ke_0$，则 $e_{k+1}\le ce_k\le c^{k+1}e_0$。故
    
    $$e_k\le c^{k}e_0.$$
    
    **第二步（解出 $k$）**：取对数时要注意 $\ln c<0$，除以它必须把不等号反向。由 $c^ke_0\le\varepsilon$ 得 $k\ln c\le\ln(\varepsilon/e_0)$，两边除以负数 $\ln c$ 得
    
    $$k\ge\frac{\ln(\varepsilon/e_0)}{\ln c}=\frac{\ln(e_0/\varepsilon)}{-\ln c}=\frac{\ln(e_0/\varepsilon)}{\ln(1/c)}.$$
    
    **第三步（读成 $\mathcal{O}$ 记号）**：$\ln(1/c)$ 是与 $\varepsilon$ 无关的常数（只由收敛率决定），故右端关于 $\varepsilon$ 的阶就是 $\ln(1/\varepsilon)$，即 $k=\mathcal{O}(\log(1/\varepsilon))$；再与第一步的界合起来：$k$ 满足上式时 $e_k\le c^{k}e_0\le\varepsilon$。
    
    **结论**：达到 $e_k\le\varepsilon$ 只需 $k=\mathcal{O}(\log(1/\varepsilon))$ 步；对照之下，$e_k=\mathcal{O}(1/k)$ 的次线性速率需要 $k=\mathcal{O}(1/\varepsilon)$ 步，$e_k=\mathcal{O}(1/\sqrt{k})$ 的次梯度法需要 $\mathcal{O}(1/\varepsilon^2)$ 步。$\square$
    
**每步代价**必须与迭代次数一起看。梯度法每步 $\mathcal{O}(n)$，拟牛顿法 $\mathcal{O}(n^2)$ 并另需 $\mathcal{O}(n^2)$ 内存，牛顿法解一个线性方程组要 $\mathcal{O}(n^3)$；这正是「牛顿法步数少、梯度法每步便宜」这句老话的量化版本，也是大规模问题上二阶方法退居次席的原因。

**停止准则**来自最优性条件而非猜测：无约束光滑问题停在 $\|\nabla f(\boldsymbol{x}_k)\| \le \varepsilon$，而不是「$\boldsymbol{x}_{k+1}$ 与 $\boldsymbol{x}_k$ 差不多近」这类几何直觉；约束问题停在 KKT 残差足够小；非凸问题只能保证 $\min_{k\le T}\|\nabla f(\boldsymbol{x}_k)\|\le\varepsilon$；随机方法的界只在期望意义下成立。相邻函数值之差与步长下界是两种廉价的替代判据，但都可能被平坦区骗过。

还有一个口径问题：凸问题谈「函数值差 $f(\boldsymbol{x}_k)-f^*\le\varepsilon$」，非凸问题谈「梯度范数 $\le\varepsilon$」，随机问题谈「期望意义下的界」。三种口径不能混用，否则「收敛更快」这句话没有意义。

## 5. 本栏目地图

本栏目共 13 页，沿两条主线展开，两条线在「对偶」处交汇：对偶给下界与证书，同时把约束问题化成可迭代的无约束子问题。

**理论主线**：语言从集合与函数开始，结论落在最优性条件与对偶。

- 凸集：[凸集](convex-sets.md)——范数、凸集与保凸运算、分离超平面定理；
- 凸函数：[凸函数](convex-functions.md)——一阶/二阶判别、保凸运算、Jensen 不等式、共轭与拟凸；
- 最优性条件：[最优性条件](optimality.md)——无约束一阶与二阶条件、KKT 条件、凸问题的充要条件；
- 对偶：[对偶理论](duality.md)——Lagrange 对偶、弱对偶、Slater 条件、鞍点刻画。

**算法主线**：先一阶、后二阶、再分解、最后随机，每一页都在同一张评价表上加一行。

- 一阶：[梯度下降法](gradient-descent.md)（线搜索、$\mathcal{O}(1/k)$、强凸线性收敛）→ [梯度类方法与加速](gradient-accelerated.md)（次梯度、投影、邻近算子、重球、Nesterov 加速）；
- 二阶：[牛顿法](newton.md)（局部二次收敛、阻尼、BFGS/L-BFGS）；
- 分解：[对偶算法](dual-algorithms.md) → [增广拉格朗日函数法](alm.md) → [交替方向乘子法](admm.md)，把对偶用于约束问题；
- 随机：[随机优化算法](sgd.md)（小批量、动量、自适应步长）→ [方差缩减与前沿](variance-reduction.md)（SAG/SAGA、SVRG、SARAH）。

选算法的口诀只有三句：**结构定工具**（凸性、光滑性、约束形态决定用哪类方法），**数据定批量**（百万级样本只能走随机），**精度定阶数**（高精度小规模上二阶，低精度大模型用一阶）。第 1 讲末尾的求解器版图——CPLEX、GUROBI、MOSEK、IPOPT 这类求解器，加上 CVX/CVXPY、AMPL、YALMIP 这类建模语言——是这三句话的工程版本：建模语言描述模型并按 DCP 规则判定凸性，求解器负责迭代。

## 例题

!!! example "例 6.1（把最小二乘与逻辑回归写成标准形式并判断凸性）"
    对线性回归：目标 $\frac{1}{2}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$ 是凸二次函数，其 Hessian 为 $A^{\top}A\succeq0$，故凸；无约束可行域全空间，故它是凸的**无约束**问题，最优性条件就是 $A^{\top}(A\boldsymbol{x}-\boldsymbol{b})=\boldsymbol{0}$。写成标准形式：$\min f_0(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}A^{\top}A\boldsymbol{x}-\boldsymbol{b}^{\top}A\boldsymbol{x}+\frac12\boldsymbol{b}^{\top}\boldsymbol{b}$，受 $\boldsymbol{x}\in\mathbb{R}^n$ 约束。若 $A$ 列满秩则 $A^{\top}A\succ0$，目标强凸、解唯一；否则解集是一个仿射集，算法停在哪一点取决于初值。
    
    对逻辑回归：$\sum_i\ln(1+\exp(-y_i\boldsymbol{a}_i^{\top}\boldsymbol{x}))$ 的每一项是 $\ln(1+e^{z})$ 型复合，二阶导为 $\theta(z)\big(1-\theta(z)\big)\ge0$ 乘以 $\boldsymbol{a}_i\boldsymbol{a}_i^{\top}$，故每项凸、和凸；无约束、连续、凸、非光滑性取决于是否加 $\ell_1$ 正则。加上 $\lambda\|\boldsymbol{x}\|_2^2$ 后目标强凸，梯度法拿到线性收敛。
    
!!! example "例 6.2（一个非凸反例：局部极小点不唯一）"
    考察 $f(\boldsymbol{x})=x_1^4-2x_1^2$（一维情形）。$f'(x)=4x(x^2-1)$ 的零点是 $x=0,\pm1$；$f''(x)=12x^2-4$，故 $f''(\pm1)=8>0$，$x=\pm1$ 都是局部极小点，函数值同为 $-1$，而 $f''(0)=-4<0$，$x=0$ 是局部极大点。两个局部极小点取值相同只是对称性带来的巧合：在 $f$ 上加一个小的线性项，由连续性每个极小点附近仍有局部极小点，而它们的函数值一般互不相同——于是从不同初值出发的算法会停在不同高度上，谁也没法保证自己站在最低的那一个。
    
    更典型的非凸来源是**组合约束**：矩阵补全的原始模型 $\min\operatorname{rank}(X)$ 受 $X_{ij}=M_{ij}$、$(i,j)\in\Omega$ 约束，秩只取整数、可行域不是凸集，且 $\operatorname{rank}(X_1+X_2)\le\operatorname{rank}(X_1)+\operatorname{rank}(X_2)$ 说明它是「凹」的方向；换成核范数 $\|X\|_*$ 得到凸松弛，才落回第 2 节的可解领土。同理，0–1 损失非凸，hinge 才是它的凸代理（命题 3.2）。

## 习题

1. 把岭回归写成标准形式，判断它的凸性类型（凸、严格凸、强凸），并说明 $\mu>0$ 为什么能改善解的唯一性。若 $A$ 的列数为 $n$ 而样本数 $N<n$，结论有何变化？

2. 说明 $\min\|\boldsymbol{x}\|_1$ 受 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2\le\nu$ 约束是凸问题，写出它的 Lagrange 对偶形式；再说明 $\min\operatorname{rank}(X)$ 为何不是凸问题，并写出它的凸松弛。

3. 某算法每步代价为 $\mathcal{O}(n^2)$、达到 $f(\boldsymbol{x}_k)-f^*\le\varepsilon$ 的迭代复杂度为 $\mathcal{O}(1/\varepsilon)$；另一算法每步代价 $\mathcal{O}(n)$、迭代复杂度 $\mathcal{O}(\log(1/\varepsilon))$。在 $\varepsilon=10^{-6}$ 时粗算两者的总代价，并据此说明什么规模下该选哪个。

??? note "习题答案"
    1. 标准形式：$\min\frac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_2^2$，Hessian 为 $A^{\top}A+2\mu I\succ0$（$\mu>0$），故强凸、解唯一。$\mu=0$ 时只保证 $A^{\top}A\succeq0$，若 $A$ 列满秩则仍唯一。当 $N<n$ 时 $A^{\top}A$ 奇秩，$\mu=0$ 的解集是仿射集（不唯一），$\mu>0$ 则把解拉到最小范数方向，唯一性恢复。
    
    2. 目标 $\|\boldsymbol{x}\|_1$ 凸、约束 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2-\nu\le0$ 的左侧是凸函数复合仿射映射，故可行域凸、问题是凸优化问题；对偶为 $\max_{\lambda\ge0}\ \min_{\boldsymbol{x}}\|\boldsymbol{x}\|_1+\lambda(\|A\boldsymbol{x}-\boldsymbol{b}\|_2-\nu)$。$\operatorname{rank}(X)$ 取值离散且可行域是仿射集，秩函数不是凸函数，故非凸；凸松弛为 $\min\|X\|_*$ 受同一约束。
    
    3. 第一法总代价约 $10^{6}\,n^{2}$，第二法约 $\ln(10^{6})\,n\approx14\,n$，比值约 $7\times10^{4}\,n$。即使 $n=1$ 第二法也更快，$n$ 越大差距越悬殊；这正是大规模问题偏向低每步代价方法（一阶与随机方法）的算术原因——精度要求把迭代次数从 $10^{6}$ 压到 $14$，也抵不过每步代价从 $n$ 涨到 $n^{2}$。
    
## 相关页面

- [凸集](convex-sets.md)：范数、凸集、保凸运算与分离超平面定理，本页「可行域是凸集」的含义在那里展开。
- [凸函数](convex-functions.md)：一阶/二阶判别与强凸性，第 2、3 节的凸性判断都用它。
- [最优性条件](optimality.md)：KKT 条件的完整推导，命题 2.1 只是它的充分性一半。
- [梯度下降法](gradient-descent.md)：第 4 节的迭代格式在凸光滑情形下的标准实现与收敛率。
- [随机优化算法](sgd.md)：有限和形式在大规模数据下的标准解法，第 3 节的 $N$ 很大时从这里继续。

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 1 讲「优化理论基础：简介」，PDF p.1–50。本页对应 p.5–26（监督学习与三类误差、标准形式与分类、投资组合与回归实例）、p.26–41（低秩矩阵恢复、子空间恢复、深度学习）与 p.41–50（求解器与优化模型语言）；凸性与最优性条件的一般理论见第 2–4 讲，第 4 节的收敛率口径与第 6、11 讲的总表一致。讲义列出的参考书为 Boyd & Vandenberghe《Convex Optimization》、Nocedal & Wright《Numerical Optimization》与刘浩洋等的《最优化：建模、算法与理论》。

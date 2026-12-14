# 机器学习的连续优化

训练一个机器学习模型，最后总要落到「把某个可微的目标函数压到最小」这件事上：数据与参数都在 $\mathbb{R}^D$ 里，所以这是**连续优化**（continuous optimization）而不是组合优化。这一页从机器学习的视角走完这条线索：梯度下降与学习率究竟在调什么、动量与加速为什么有效、凸性何时保证全局最优、约束怎样变成对偶与罚函数、小批量噪声和非凸地形又如何限制能到达的精度。严格的收敛率、对偶定理与罚函数分析在[最优化](../../opt/index.md)子模块里，本页只保留训练时真正用得上的形式与几何直觉。

!!! tip "前置与后续"
    前置：[多变量微分](../calculus/multivariable-differential.md)中的梯度、Hessian 与 Taylor 展开（写下降量与判凸性都要用），[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中的谱范数与条件数。后续：步长的完整理论见[梯度下降的迭代格式与步长](../../opt/gradient-descent-stepsize.md)，收敛率见[光滑与强凸假设下的收敛率](../../opt/gradient-descent-convergence.md)，加速见[重球法与 Nesterov 加速](../../opt/gradient-accelerated-momentum.md)，对偶与最优性条件见[Lagrange 函数与弱对偶](../../opt/duality-basics.md)与[最优性条件](../../opt/optimality.md)，随机梯度见[随机梯度的收敛性](../../opt/sgd-convergence.md)。工程侧的训练流程见[深度网络的训练](../../ml/deep-learning-training.md)。

## 1. 梯度下降：把「下山」写成一行迭代

闭式解在机器学习里几乎从不存在：参数上百万、目标函数是求和或复合。梯度指向最陡上坡、且与等高线正交，于是负梯度是局部最陡下坡方向，但它只给出方向、不给出距离——距离就是学习率（step-size）。

!!! abstract "定义 1.1（目标函数与梯度下降）"
    设 $f:\mathbb{R}^d\to\mathbb{R}$ 可微，目标是求 $\boldsymbol{x}^*\in\arg\min f$。从初值 $\boldsymbol{x}^0$ 出发，按
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\gamma_k\nabla f(\boldsymbol{x}^k)$$
    
    迭代，称为**梯度下降**（gradient descent），$\gamma_k$ 在机器学习里叫**学习率**（learning rate）。

「沿负梯度走函数值必降」只在步长足够小时成立，界由曲率给出。

!!! abstract "定理 1.2（一步下降与可行学习率）"
    设 $f$ 可微且 $\nabla f$ 是 $L$-利普希茨的，即 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$。则对 $0<\gamma<2/L$ 有
    
    $$f(\boldsymbol{x}-\gamma\nabla f(\boldsymbol{x}))\le f(\boldsymbol{x})-\gamma\Bigl(1-\frac{\gamma L}{2}\Bigr)\bigl\|\nabla f(\boldsymbol{x})\bigr\|_2^2,$$
    
    且 $\gamma=1/L$ 时右端的下降量最大，为 $\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2$。

??? note "证明"
    **要证**：$0<\gamma<2/L$ 时上式成立，并在 $\gamma=1/L$ 取得最大下降量。
    
    **已知**：$\nabla f$ 满足 $L$-利普希茨条件；由此得二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（证明见[光滑与强凸假设下的收敛率](../../opt/gradient-descent-convergence.md)引理 2.1）。
    
    **第一步（代入二次上界）**：取 $\boldsymbol{y}=\boldsymbol{x}-\gamma\nabla f(\boldsymbol{x})$，则 $\boldsymbol{y}-\boldsymbol{x}=-\gamma\nabla f(\boldsymbol{x})$，代入得
    
    $$f(\boldsymbol{x}-\gamma\nabla f)\le f(\boldsymbol{x})-\gamma\|\nabla f\|_2^2+\frac{\gamma^2L}{2}\|\nabla f\|_2^2.$$
    
    **第二步（读下降系数）**：右端后两项合并为 $-\gamma(1-\gamma L/2)\|\nabla f\|_2^2$。系数 $\gamma(1-\gamma L/2)>0$ 当且仅当 $\gamma<2/L$，此时函数值严格下降。
    
    **第三步（最优步长）**：$\gamma(1-\gamma L/2)$ 是 $\gamma$ 的二次函数，顶点在 $\gamma=1/L$，最大值为 $\frac{1}{2L}$。
    
    **结论**：每步至少把函数值压低 $\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2$，且 $2/L$ 是硬上限；超过它，二次上界不再能保证下降，迭代可能发散。$\square$

定理 1.2 把学习率变成一个有量纲的量：$\gamma$ 的量级由最大曲率 $L=\lambda_{\max}(\nabla^2f)$ 决定。对二次目标，第 $i$ 个特征方向每步乘以 $1-\gamma\lambda_i$，于是两条经验同时读出来：$\gamma>\lambda_{\max}^{-1}$ 时最快方向过冲变号（轨迹在狭谷两壁间来回，此即**之字形**（zigzag）），而慢方向的比例是 $1-\lambda_{\min}/L=1-1/\kappa$，要 $k\gtrsim\kappa\ln(1/\epsilon)$ 步才到 $\epsilon$ 精度，条件数 $\kappa$ 直接决定训练要多久。实践里 $L$ 未知，就用「函数值上升就把步长减半」的回溯线搜索（[梯度下降的迭代格式与步长](../../opt/gradient-descent-stepsize.md)第 4 节），或交给逐坐标自适应的 Adam（[深度网络的训练](../../ml/deep-learning-training.md)第 5 节）。

## 2. 动量：给迭代加记忆

狭谷里梯度几乎与最短方向正交，所以纯梯度下降每一步都只能横着走，收敛慢得与条件数成正比。修法是给迭代加**记忆**：不只看当前梯度，还保留上一步的速度。

!!! abstract "定义 2.1（重球法）"
    设动量系数 $\alpha\in[0,1)$。重球法（heavy ball，机器学习里直接叫**动量法**）维护速度序列
    
    $$\boldsymbol{v}^{k+1}=\alpha\boldsymbol{v}^k-\gamma\nabla f(\boldsymbol{x}^k),\qquad\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\boldsymbol{v}^{k+1},$$
    
    等价地 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\gamma\nabla f(\boldsymbol{x}^k)+\alpha(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$。框架默认 $\alpha=0.9$。

动量真正隐藏的收益在噪声上：训练时梯度是估计值，动量对历史梯度做指数加权平均，把独立噪声平均掉。

!!! abstract "命题 2.2（动量对梯度噪声的抑制）"
    设随机梯度为 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x})+\boldsymbol{\xi}_k$，$\boldsymbol{g}=\nabla f(\boldsymbol{x})$ 在几步内视为常数，$\boldsymbol{\xi}_k$ 独立、零均值、协方差 $\sigma^2I$，且 $\boldsymbol{v}^0=\boldsymbol0$。则速度的漂移为 $-\gamma\boldsymbol{g}/(1-\alpha)$、方差趋于 $\gamma^2\sigma^2/(1-\alpha^2)$，信噪比相对单步提升
    
    $$\frac{1+\alpha}{1-\alpha}\ \text{倍},\qquad\text{方差压到}\ \frac{1-\alpha}{1+\alpha}\ \text{倍}.$$
    
    $\alpha=0.9$ 时方差是单步的 $1/19\approx5.3\%$，信噪比提高 $19$ 倍。

??? note "证明"
    **要证**：速度的期望、方差极限，以及信噪比倍数。
    
    **已知**：$\boldsymbol{v}^{k+1}=\alpha\boldsymbol{v}^k-\gamma\boldsymbol{g}_k$，$\boldsymbol{v}^0=\boldsymbol0$；$\boldsymbol{g}_k=\boldsymbol{g}+\boldsymbol{\xi}_k$，$\mathbb{E}\boldsymbol{\xi}_k=\boldsymbol0$，$\operatorname{Cov}(\boldsymbol{\xi}_k)=\sigma^2I$，不同 $k$ 相互独立。
    
    **第一步（展开递推）**：反复代入得 $\boldsymbol{v}^k=-\gamma\sum_{i=0}^{k-1}\alpha^{k-1-i}\boldsymbol{g}_i$。取期望，$\mathbb{E}\boldsymbol{v}^k=-\gamma\boldsymbol{g}\sum_{j=0}^{k-1}\alpha^{j}\to-\gamma\boldsymbol{g}/(1-\alpha)$，这就是漂移。
    
    **第二步（方差是几何级数）**：随机部分为 $-\gamma\sum_j\alpha^{j}\boldsymbol{\xi}_{k-1-j}$，由独立性得 $\operatorname{Var}=\gamma^2\sigma^2\sum_{j=0}^{k-1}\alpha^{2j}\to\gamma^2\sigma^2/(1-\alpha^2)$。
    
    **第三步（比信噪比）**：漂移平方与方差之比为 $\frac{\gamma^2\|\boldsymbol{g}\|^2}{(1-\alpha)^2}\cdot\frac{1-\alpha^2}{\gamma^2\sigma^2}=\frac{1+\alpha}{1-\alpha}\cdot\frac{\|\boldsymbol{g}\|^2}{\sigma^2}$。
    
    **结论**：因式 $1-\alpha^2=(1-\alpha)(1+\alpha)$ 只抵消掉期望分母中的一个 $(1-\alpha)$，剩下的 $(1+\alpha)/(1-\alpha)$ 就是「平均噪声」的净收益。$\square$

要把两件事分开：恒定梯度下动量把**有效步长**放大 $1/(1-\alpha)$（[深度网络的训练](../../ml/deep-learning-training.md)命题 5.1），命题 2.2 说的是同一份记忆把**噪声方差**压到 $(1-\alpha)/(1+\alpha)$。代价是滞后：目标曲率突变或参数尺度切换时，旧速度会把迭代带过冲，所以大动量要配 warmup。

!!! abstract "定理 2.3（Nesterov 加速的速率）"
    设 $f$ 凸、$L$-光滑，$\boldsymbol{x}^0=\boldsymbol{y}^0$，按下式迭代（**Nesterov 加速梯度**，NAG）
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{y}^k-\gamma\nabla f(\boldsymbol{y}^k),\qquad\boldsymbol{y}^{k+1}=\boldsymbol{x}^{k+1}+\alpha_k(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k),$$
    
    取 $\gamma=1/L$、$\alpha_k=\frac{k-1}{k+2}$，则 $f(\boldsymbol{x}^k)-f^*\le\dfrac{2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{(k+1)^2}$；且对只使用一阶梯度的算法，$O(1/k^2)$ 已是凸、$L$-光滑类上的最优速率。

与定理 1.2 的 $O(1/k)$ 相比，达到 $10^{-4}$ 精度所需步数从 $10^4$ 量级降到 $10^2$ 量级。机制是把梯度**取在外推点** $\boldsymbol{y}^k$ 上：先按惯性迈一步，再在新位置修正，惯性因此不会累积成过冲。定理证明（Lyapunov 函数形式）与下界见[重球法与 Nesterov 加速](../../opt/gradient-accelerated-momentum.md)；深度学习中 `nesterov=True` 就是这种「先走再看」，但非凸网络上的收益远小于凸情形。

## 3. 凸性：什么时候初值不重要

非凸时终点由初值决定：$x^4+7x^3+5x^2-17x+3$ 从 $x_0=-6$ 出发会把迭代带到全局极小 $x\approx-4.5$，从 $x_0=0$ 出发却停在 $x\approx0.7$ 的局部极小。凸性把这种依赖性一次性去掉，而逻辑回归、岭回归、线性 SVM 的目标恰好都凸。

!!! abstract "定义 3.1（凸集与凸函数）"
    集合 $C$ 是**凸集**（convex set）：对一切 $\boldsymbol{x},\boldsymbol{y}\in C$、$0\le\theta\le1$ 有 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C$。定义在凸集上的 $f$ 是**凸函数**：
    
    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}).$$
    
    可微时等价于 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})$（切线是支撑超平面），二阶可微时等价于 $\nabla^2f(\boldsymbol{x})\succeq0$；$-f$ 凸则 $f$ **凹**。

几何上「弦在图像上方」，填充图像得到的上方图是凸集。实际判凸很少从定义出发，而用保凸运算：非负加权和、逐点最大、仿射复合、部分最小化（[Jensen 不等式与保凸运算](../../opt/convex-functions-operations.md)）。

!!! abstract "定理 3.2（凸问题的局部极小即全局极小）"
    设 $f$ 凸、可行域 $C$ 凸。则 $f$ 在 $C$ 上的任一局部极小点都是全局极小点，且全局极小点集是凸集。

??? note "证明"
    **要证**：局部极小点 $\boldsymbol{x}$ 满足 $f(\boldsymbol{x})=\min_C f$，且极小点集对凸组合封闭。
    
    **已知**：$f$ 凸、$C$ 凸；$\boldsymbol{x}$ 是局部极小点，即存在 $\rho>0$，使 $\boldsymbol{y}\in C$、$\|\boldsymbol{y}-\boldsymbol{x}\|_2<\rho$ 时 $f(\boldsymbol{y})\ge f(\boldsymbol{x})$。
    
    **第一步（反设）**：若存在 $\boldsymbol{z}\in C$ 使 $f(\boldsymbol{z})<f(\boldsymbol{x})$，取 $\boldsymbol{y}_t=(1-t)\boldsymbol{x}+t\boldsymbol{z}$，$t\in(0,1)$。由 $C$ 凸得 $\boldsymbol{y}_t\in C$，且当 $t<\rho/\|\boldsymbol{z}-\boldsymbol{x}\|_2$ 时 $\|\boldsymbol{y}_t-\boldsymbol{x}\|_2=t\|\boldsymbol{z}-\boldsymbol{x}\|_2<\rho$。
    
    **第二步（凸性给出矛盾）**：$f(\boldsymbol{y}_t)\le(1-t)f(\boldsymbol{x})+tf(\boldsymbol{z})<f(\boldsymbol{x})$，与第一步中的局部极小性矛盾，故不存在更低的可行点。
    
    **第三步（极小点集凸）**：若 $f(\boldsymbol{x})=f(\boldsymbol{z})=f^*$，则 $f(\boldsymbol{y}_t)\le(1-t)f^*+tf^*=f^*$，而 $f^*$ 是最小值，故等号成立，$\boldsymbol{y}_t$ 也是极小点。
    
    **结论**：凸性把「局部」升级为「全局」，并把最优解集变成凸集；于是凸模型的训练与初始化无关，随机种子只影响速度。$\square$

凸性保证「停下的地方就是最优」，但不保证唯一：目标有平坦方向时极小点集是线段，$\ell_1$ 型目标的最优解集是多面体（稀疏性的来源）。加上强凸才唯一。

!!! abstract "命题 3.3（两个标准损失的凸性）"
    设 $\boldsymbol{x}_n\in\mathbb{R}^D$、$y_n\in\{-1,+1\}$。逻辑回归的负对数似然 $L(\boldsymbol{w})=\sum_n\log\bigl(1+e^{-y_n\boldsymbol{w}^{\mathsf T}\boldsymbol{x}_n}\bigr)$ 与 hinge 损失 $L(\boldsymbol{w})=\sum_n\max\{0,1-y_n\boldsymbol{w}^{\mathsf T}\boldsymbol{x}_n\}$ 都关于 $\boldsymbol{w}$ 凸。

??? note "证明"
    **要证**：两个损失函数都是凸函数。
    
    **已知**：$\sigma(u)=1/(1+e^{-u})$ 满足 $\sigma'(u)=\sigma(u)(1-\sigma(u))\in(0,\frac14]$；凸函数的逐点最大仍凸、仿射复合保凸（[Jensen 不等式与保凸运算](../../opt/convex-functions-operations.md)定理 2.1、3.1）。
    
    **第一步（逻辑损失逐项判）**：记 $u_n=y_n\boldsymbol{w}^{\mathsf T}\boldsymbol{x}_n$，单样本项 $\log(1+e^{-u})$ 对 $u$ 的二阶导为 $\sigma(u)(1-\sigma(u))>0$，故关于 $u$ 凸。
    
    **第二步（复合回参数）**：$u_n$ 是 $\boldsymbol{w}$ 的仿射函数，故每项关于 $\boldsymbol{w}$ 凸；其 Hessian 为 $\sum_n\sigma(u_n)(1-\sigma(u_n))\boldsymbol{x}_n\boldsymbol{x}_n^{\mathsf T}$，是半正定矩阵的非负加权和。
    
    **第三步（hinge）**：$\max\{0,1-u\}$ 是两个仿射函数 $\phi_0\equiv0$、$\phi_1(u)=1-u$ 的逐点最大，故凸；再与仿射映射 $u_n(\boldsymbol{w})$ 复合仍凸。
    
    **结论**：两个损失都凸，因此线性分类器的训练不依赖初始化，且 KKT 条件充要。$\square$

## 4. Lagrange 乘子、对偶与 KKT

约束把解推到可行域边界上：那里梯度一般不为零，但沿**可行方向**的方向导数为零，所以梯度必须落在约束的梯度所张成的空间里——这就是乘子的几何含义。SVM 的最大间隔、公平性约束、策略的熵约束都长这个样子。

!!! abstract "定义 4.1（Lagrange 函数与对偶问题）"
    考虑 $\min f(\boldsymbol{x})$ s.t. $g_i(\boldsymbol{x})\le0$（$i=1,\dots,m$）。引入**乘子** $\lambda_i\ge0$，**Lagrange 函数**为 $L(\boldsymbol{x},\boldsymbol{\lambda})=f(\boldsymbol{x})+\sum_i\lambda_ig_i(\boldsymbol{x})$。原问题是 $p^*=\min_{\boldsymbol{x}}\max_{\boldsymbol{\lambda}\ge0}L$，**对偶问题**是 $d^*=\max_{\boldsymbol{\lambda}\ge0}D(\boldsymbol{\lambda})$，其中对偶函数 $D(\boldsymbol{\lambda})=\min_{\boldsymbol{x}}L(\boldsymbol{x},\boldsymbol{\lambda})$。

!!! abstract "定理 4.2（弱对偶）"
    对任意 $\boldsymbol{\lambda}\ge0$ 与任一可行点 $\boldsymbol{x}$ 有 $D(\boldsymbol{\lambda})\le f(\boldsymbol{x})$，从而 $d^*\le p^*$；$p^*-d^*$ 称**对偶间隙**。

证明只有两步：$D(\boldsymbol{\lambda})\le L(\boldsymbol{x},\boldsymbol{\lambda})$ 是「最小值不超过取值」，而 $\boldsymbol{\lambda}\ge0$、$g_i(\boldsymbol{x})\le0$ 使 $L(\boldsymbol{x},\boldsymbol{\lambda})\le f(\boldsymbol{x})$。它的用处是把对偶值当作下界证书：训练时若间隙已知，就能判断离最优还有多远。更关键的是 $D$ 恒为凹函数——它是仿射函数族 $\{\boldsymbol{\lambda}\mapsto L(\boldsymbol{x},\boldsymbol{\lambda})\}$ 的逐点最小，与 $f,g_i$ 是否凸无关，所以对偶问题总是凸的（细节见[Lagrange 函数与弱对偶](../../opt/duality-basics.md)）。凸问题加 Slater 条件时间隙为零（[Slater 条件与鞍点](../../opt/duality-strong.md)）。

!!! abstract "定理 4.3（KKT 条件）"
    设 $f,g_i,h_j$ 可微、约束品性成立。若 $\boldsymbol{x}^*$ 是局部极小点，则存在 $\lambda_i^*\ge0$ 与 $\nu_j^*$ 使
    
    $$\nabla f(\boldsymbol{x}^*)+\sum_i\lambda_i^*\nabla g_i(\boldsymbol{x}^*)+\sum_j\nu_j^*\nabla h_j(\boldsymbol{x}^*)=\boldsymbol0,\qquad\lambda_i^*g_i(\boldsymbol{x}^*)=0;$$
    
    反之若 $f,g_i$ 凸、$h_j$ 仿射且该条件成立，则 $\boldsymbol{x}^*$ 是全局极小点。（推导见[最优性条件](../../opt/optimality.md)定理 4.2、4.3。）

四条读作检查表：平稳性（梯度被约束梯度抵消）、原始可行（$g_i\le0$）、对偶可行（$\lambda_i\ge0$）、互补松弛（$\lambda_i^*g_i(\boldsymbol{x}^*)=0$）。最后一条是稀疏性的来源：只有 $g_i(\boldsymbol{x}^*)=0$ 的**积极约束**才可能有非零乘子，SVM 里「不是支持向量的样本乘子为零」就是它。

!!! abstract "命题 4.4（零间隙给出互补松弛与最优性证书）"
    设 $\boldsymbol{x}^*$ 可行、$\boldsymbol{\lambda}^*\ge0$，且 $f(\boldsymbol{x}^*)=D(\boldsymbol{\lambda}^*)$。则 $\boldsymbol{x}^*$ 与 $\boldsymbol{\lambda}^*$ 分别是原问题与对偶问题的最优解，且 $\lambda_i^*g_i(\boldsymbol{x}^*)=0$ 对一切 $i$ 成立。

??? note "证明"
    **要证**：两端最优性成立，且每个乘子与对应约束互补。
    
    **已知**：$\boldsymbol{x}^*$ 可行（$g_i(\boldsymbol{x}^*)\le0$）、$\boldsymbol{\lambda}^*\ge0$、$f(\boldsymbol{x}^*)=D(\boldsymbol{\lambda}^*)$；弱对偶 $d^*\le p^*$（定理 4.2）；对偶函数定义给出 $D(\boldsymbol{\lambda}^*)\le L(\boldsymbol{x}^*,\boldsymbol{\lambda}^*)=f(\boldsymbol{x}^*)+\sum_i\lambda_i^*g_i(\boldsymbol{x}^*)$。
    
    **第一步（把间隙夹成零）**：串起不等式得 $f(\boldsymbol{x}^*)=D(\boldsymbol{\lambda}^*)\le f(\boldsymbol{x}^*)+\sum_i\lambda_i^*g_i(\boldsymbol{x}^*)\le f(\boldsymbol{x}^*)$，两端相等，故中间两处都是等号。
    
    **第二步（读互补松弛）**：等号给出 $\sum_i\lambda_i^*g_i(\boldsymbol{x}^*)=0$；每项 $\lambda_i^*g_i(\boldsymbol{x}^*)\le0$，非正项之和为零只能每项为零。
    
    **第三步（最优性）**：$f(\boldsymbol{x}^*)=D(\boldsymbol{\lambda}^*)\le d^*\le p^*\le f(\boldsymbol{x}^*)$ 中全是等号，故 $\boldsymbol{x}^*$、$\boldsymbol{\lambda}^*$ 最优。
    
    **结论**：只要找到一个可行点和一个非负乘子使目标值相等，就同时拿到原、对偶最优解；这正是 SVM 对偶解法「构造候选然后验证」的依据。$\square$

## 5. 约束怎么落地：罚函数与投影

通用优化器只接受无约束目标，所以约束在工程上被改写成三种形式之一：**软罚**（罚因子有限，如权重衰减）、**精确罚**（$\ell_1$，有限罚因子就能精确）或**投影/参数化**（每步投回可行集，或让参数天生满足约束）。

!!! abstract "定义 5.1（二次罚与 $\ell_1$ 罚）"
    对 $\min f$ s.t. $g_i(\boldsymbol{x})\le0$，记 $(z)_+=\max\{0,z\}$。**二次罚**（quadratic penalty，外点法）用 $\phi_\mu(\boldsymbol{x})=f(\boldsymbol{x})+\frac{\mu}{2}\sum_i(g_i(\boldsymbol{x}))_+^2$，**$\ell_1$ 罚**用 $\psi_\mu(\boldsymbol{x})=f(\boldsymbol{x})+\mu\sum_i(g_i(\boldsymbol{x}))_+$，$\mu>0$ 称**罚因子**。

二次罚光滑，可直接交给 SGD/Adam，但它的解永远在可行域外，违反度约 $1/\mu$，且 Hessian 条件数随 $\mu$ 线性变差：精确性只能靠 $\mu\to\infty$ 换，而越换越难优化。$\ell_1$ 罚不光滑，却有阈值：$\mu$ 足够大时一次求解就精确。

!!! abstract "命题 5.2（$\ell_1$ 罚的精确阈值）"
    设 $f,g$ 凸可微，约束为单个 $g(\boldsymbol{x})\le0$ 且 Slater 条件成立，$\boldsymbol{x}^*$ 为最优解，对应乘子 $\lambda^*\ge0$。则 $\mu\ge\lambda^*$ 时 $\boldsymbol{x}^*$ 是 $\psi_\mu$ 的全局极小点；而二次罚 $\phi_\mu$ 的极小点只在 $\mu\to\infty$ 时趋于 $\boldsymbol{x}^*$。

??? note "证明"
    **要证**：$\mu\ge\lambda^*$ 时 $\boldsymbol0\in\partial\psi_\mu(\boldsymbol{x}^*)$，由凸性即得全局极小。
    
    **已知**：$f,g$ 凸可微，$\boldsymbol{x}^*$ 满足 KKT（定理 4.3）：$\nabla f(\boldsymbol{x}^*)+\lambda^*\nabla g(\boldsymbol{x}^*)=\boldsymbol0$、$\lambda^*g(\boldsymbol{x}^*)=0$；$h=(g)_+$ 凸，$\psi_\mu=f+\mu h$ 凸。
    
    **第一步（约束不积极）**：若 $g(\boldsymbol{x}^*)<0$，则由 $\lambda^*g(\boldsymbol{x}^*)=0$ 得 $\lambda^*=0$，且在 $\boldsymbol{x}^*$ 邻域内 $h\equiv0$，故 $\partial h(\boldsymbol{x}^*)=\{\boldsymbol0\}$，$\partial\psi_\mu(\boldsymbol{x}^*)=\{\nabla f(\boldsymbol{x}^*)\}=\{\boldsymbol0\}$。
    
    **第二步（约束积极的次微分）**：若 $g(\boldsymbol{x}^*)=0$，则 $h=\max\{0,g\}$ 是两个可微凸函数的逐点最大，其次微分是两梯度连线的凸包，即 $\partial h(\boldsymbol{x}^*)=\{t\nabla g(\boldsymbol{x}^*):0\le t\le1\}$。
    
    **第三步（取 $t=\lambda^*/\mu$）**：$\mu\ge\lambda^*$ 保证 $t\in[0,1]$，于是 $\nabla f(\boldsymbol{x}^*)+\mu t\nabla g(\boldsymbol{x}^*)=-\lambda^*\nabla g(\boldsymbol{x}^*)+\lambda^*\nabla g(\boldsymbol{x}^*)=\boldsymbol0$。
    
    **结论**：两种情形都有 $\boldsymbol0\in\partial\psi_\mu(\boldsymbol{x}^*)$，故 $\boldsymbol{x}^*$ 全局极小；阈值由乘子给出，而二次罚没有阈值。$\square$

这条命题解释了两个常见现象：$\ell_1$ 正则化把坐标压到恰好 $0$（稀疏），因为它是精确罚；$\ell_2$ 正则化只会把参数整体缩小，因为它是二次罚。工程映射有三条：框架里的 weight decay 作用在参数更新上，而 L2 正则作用在损失上，只有在纯 SGD 下两者才等价，自适应步长把两者拉开（AdamW 拆开正是为此）；不等式约束（概率单纯形、box、流量）用**投影梯度**，即每步投影回可行集；等式或结构约束（概率和为 $1$、Lipschitz 常数有界）常改成**参数化**——softmax、谱归一化，把约束吸收进模型结构。罚因子病态时改用增广拉格朗日与乘子更新（[二次罚函数与乘子更新](../../opt/alm-penalty-multiplier.md)、[交替方向乘子法](../../opt/admm.md)）。

## 6. 随机梯度与鞍点：精度与地形

训练集上百万时，一次全梯度要扫一遍数据，而收敛只需要梯度的**无偏估计**。这带来一个结构性后果：噪声让迭代能更快、但也让它在最优附近停不下来，能降到多低只由噪声与步长的比值决定。

!!! abstract "定义 6.1（小批量随机梯度）"
    对有限和目标 $L(\boldsymbol{\theta})=\frac1N\sum_{n=1}^N L_n(\boldsymbol{\theta})$，随机取 $B$ 个下标构成 $\mathcal{B}$，**小批量梯度**为 $\boldsymbol{g}_B=\frac{1}{B}\sum_{n\in\mathcal{B}}\nabla L_n(\boldsymbol{\theta})$，它是无偏的：$\mathbb{E}[\boldsymbol{g}_B\mid\boldsymbol{\theta}]=\nabla L(\boldsymbol{\theta})$，协方差按 $1/B$ 缩小。$B=1$ 即原始 SGD，$B=N$ 退回批量梯度。

!!! abstract "定理 6.2（噪声底与线性缩放）"
    设 $L$ 是 $\mu$-强凸、$L$-光滑，$\operatorname{Cov}(\boldsymbol{g}_B\mid\boldsymbol{\theta})\preceq\frac{\sigma^2}{B}I$，固定步长 $0<\gamma<2\mu/L^2$。则
    
    $$\mathbb{E}\|\boldsymbol{\theta}^k-\boldsymbol{\theta}^*\|_2^2\le(1-2\gamma\mu+\gamma^2L^2)^k\|\boldsymbol{\theta}^0-\boldsymbol{\theta}^*\|_2^2+\frac{\gamma\sigma^2}{\mu B(2-\gamma L^2/\mu)},$$
    
    第二项即**噪声底**（noise floor），量级 $\gamma\sigma^2/(\mu B)$：只依赖比值 $\gamma/B$。故把 $B$ 与 $\gamma$ 同时放大 $k$ 倍，精度不变而每步走得更远——**线性缩放规则**（linear scaling rule），上限是 $\gamma<2\mu/L^2$。

数值感受一下：取 $\mu=1$、$L=4$、$\sigma^2=2$、$B=32$、$\gamma=0.05$，收敛因子 $1-2\gamma\mu+\gamma^2L^2=0.94$，噪声底 $0.1/(32\times1.2)\approx2.6\times10^{-3}$，即 $\|\boldsymbol{\theta}^k-\boldsymbol{\theta}^*\|_2\lesssim0.05$。步长小于稳定性上限 $2\mu/L^2=0.125$，最优值是 $\gamma=\mu/L^2=0.0625$——两者的差决定了「大步快跑、后期衰减」的空间，余弦退火与分段衰减都在这个区间里挑曲线（[随机梯度的收敛性](../../opt/sgd-convergence.md)第 5 节）。批量与步长的配合细节、以及无放回采样如何再降方差见[随机梯度与采样](../../opt/sgd-sampling.md)，方差缩减（SVRG、SAGA）见[方差缩减与前沿](../../opt/variance-reduction.md)。

非凸地形上是另一类问题：一阶方法只能保证停在 $\|\nabla L\|\le\epsilon$ 的**稳定点**，而稳定点分三类——Hessian 正定的局部极小、同时有正负特征值的**严格鞍点**（strict saddle）、以及含零特征值、曲率不足以判定的平坦点（定义与「负曲率方向必可下降」见[深度网络的训练](../../ml/deep-learning-training.md)定义 4.1、命题 4.1）。参数维数百万时，曲率符号在 $d$ 个方向独立，全部为正的概率按 $2^{-d}$ 衰减，所以临界点几乎全是鞍点。要问的是：一阶方法在鞍点处会**卡住**还是被**弹开**？

!!! abstract "命题 6.3（鞍点处的线性化逃逸）"
    设 $\nabla f(\boldsymbol{x}^*)=\boldsymbol0$，$H=\nabla^2f(\boldsymbol{x}^*)$ 有特征对 $(\lambda,\boldsymbol{v})$，$\lambda<0$、$\|\boldsymbol{v}\|_2=1$。忽略高阶项时，从 $\boldsymbol{x}^0=\boldsymbol{x}^*+t_0\boldsymbol{v}$ 出发的梯度下降满足 $t_k=(1-\gamma\lambda)^kt_0$，其中 $|1-\gamma\lambda|=1+\gamma|\lambda|>1$：扰动沿负曲率方向指数放大。

??? note "证明"
    **要证**：沿负特征方向的分量按因子 $1+\gamma|\lambda|$ 指数增长。
    
    **已知**：$\nabla f(\boldsymbol{x}^*)=\boldsymbol0$，$H\boldsymbol{v}=\lambda\boldsymbol{v}$，$\lambda<0$；迭代 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\gamma\nabla f(\boldsymbol{x}^k)$；在 $\boldsymbol{x}^*$ 附近用二次近似 $\nabla f(\boldsymbol{x})\approx H(\boldsymbol{x}-\boldsymbol{x}^*)$。
    
    **第一步（分解）**：把 $\boldsymbol{x}^k-\boldsymbol{x}^*$ 写成 $t_k\boldsymbol{v}+\boldsymbol{w}_k$，其中 $\boldsymbol{w}_k\perp\boldsymbol{v}$；则 $\nabla f(\boldsymbol{x}^k)\approx t_k\lambda\boldsymbol{v}+H\boldsymbol{w}_k$。
    
    **第二步（取 $\boldsymbol{v}$ 分量）**：$t_{k+1}=t_k-\gamma\lambda t_k=(1-\gamma\lambda)t_k$，归纳得 $t_k=(1-\gamma\lambda)^kt_0$。
    
    **第三步（量化增长）**：$\lambda<0$ 给出 $1-\gamma\lambda=1+\gamma|\lambda|>1$，每步放大 $1+\gamma|\lambda|$ 倍；$\gamma=0.1$、$|\lambda|=2$ 时因子是 $1.2$，$t_0=10^{-2}$ 长到 $1$ 只需 $\ln100/\ln1.2\approx25$ 步。
    
    **结论**：鞍点在负曲率方向上是不稳定平衡点，梯度下降不会停在那里；真正拖住训练的是曲率很小的平坦区与病态条件数（那里 $|\lambda|$ 或 $\lambda_{\min}$ 太小，放大与推进都慢）。$\square$

由此得到几条训练经验。小批量噪声给鞍点一个 $\sqrt{\gamma\sigma^2/B}$ 量级的初始扰动，配合放大因子，鞍点附近的停留时间约 $\ln(1/\epsilon)/\ln(1+\gamma|\lambda|)$，所以学习率太小、批量太大都会在鞍点附近磨蹭——这正是大批量训练更容易收敛到尖锐极小的部分原因（尖锐处曲率大、$|\lambda|$ 大，离开快，但噪声下不宽容，泛化更差）。曲率与泛化的关系、以及批归一化与 SAM 一类方法如何压锐度，见[深度网络的训练](../../ml/deep-learning-training.md)第 4 节。

## 例题

!!! example "例 1.1（二次目标上的梯度下降与条件数）"
    取 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}Q\boldsymbol{x}-\boldsymbol{c}^{\mathsf T}\boldsymbol{x}$，$Q=\begin{pmatrix}2&1\\1&20\end{pmatrix}$，$\boldsymbol{c}=(5,3)^{\mathsf T}$，步长 $\gamma=0.085$，初值 $\boldsymbol{x}^0=(-3,-1)^{\mathsf T}$。求曲率界、稳定步长区间、$\boldsymbol{x}^1,\boldsymbol{x}^2$ 与最优解，并解释轨迹形状。

??? note "解答"
    梯度与曲率：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}-\boldsymbol{c}$，$\lambda_{\max}=11+\sqrt{82}\approx20.06$，故 $\gamma<2/L\approx0.0997$，$0.085$ 在区间内。
    
    第一步：$\nabla f(\boldsymbol{x}^0)=(-7,-23)^{\mathsf T}-(5,3)^{\mathsf T}=(-12,-26)^{\mathsf T}$，$\boldsymbol{x}^1=(-1.98,1.21)^{\mathsf T}$。
    
    第二步：$\nabla f(\boldsymbol{x}^1)=(-7.75,19.22)^{\mathsf T}$，$\boldsymbol{x}^2=(-1.32,-0.42)^{\mathsf T}$。
    
    最优解：$\boldsymbol{x}^*=Q^{-1}\boldsymbol{c}=\frac{1}{39}(97,1)^{\mathsf T}\approx(2.487,0.026)^{\mathsf T}$，$f^*=-\frac12\boldsymbol{c}^{\mathsf T}\boldsymbol{x}^*=-\frac{244}{39}\approx-6.256$。
    
    读轨迹：$x_2$ 分量 $-1\to1.21\to-0.42$ 反复变号，因为 $\gamma\lambda_{\max}=1.705>1$，该方向每步过冲；慢方向 $\lambda_{\min}\approx1.94$ 的收缩比是 $1-\gamma\lambda_{\min}\approx0.835$，条件数 $\kappa\approx10.3$ 决定还要几十步才收敛。$\square$

!!! example "例 3.1（负熵的凸性校验）"
    取 $f(x)=x\log_2x$（$x>0$），测试点 $x=2$、$y=4$。分别用定义与一阶判据验 $f(3)\le\frac12f(2)+\frac12f(4)$ 与 $f(4)\ge f(2)+f'(2)(4-2)$。

??? note "解答"
    定义判据：$f(3)=3\log_23\approx4.755$，右端 $=\frac12\cdot2+\frac12\cdot8=5$，$4.755\le5$ 成立。
    
    一阶判据：$f'(x)=\log_2x+\frac{1}{\ln2}$，$f'(2)=1+1.4427=2.4427$，右端 $=2+2.4427\times2=6.885$，而 $f(4)=8$，成立。
    
    二阶判据：$f''(x)=\frac{1}{x\ln2}>0$，故 $f$ 在整个 $(0,\infty)$ 上凸。
    
    意义：负熵凸 $\Rightarrow$ 熵凹 $\Rightarrow$ 交叉熵 $-\sum_ny_n\log p_n$ 关于 $p$ 凸，这就是 softmax 分类的负对数似然凸、局部最优即全局最优的原因。$\square$

!!! example "例 4.1（hard-margin SVM 的对偶与 KKT 验证）"
    取 $\boldsymbol{x}=(1,2)^{\mathsf T}$，解 $\min_{\boldsymbol{w}}\frac12\|\boldsymbol{w}\|_2^2$ s.t. $\boldsymbol{w}^{\mathsf T}\boldsymbol{x}\ge1$。求对偶最优 $\lambda^*$ 与 $\boldsymbol{w}^*$，并用命题 4.4 验证。

??? note "解答"
    Lagrange 函数：$L(\boldsymbol{w},\lambda)=\frac12\|\boldsymbol{w}\|_2^2+\lambda(1-\boldsymbol{w}^{\mathsf T}\boldsymbol{x})$，$\lambda\ge0$。
    
    对 $\boldsymbol{w}$ 求极小：$\nabla_{\boldsymbol{w}}L=\boldsymbol{w}-\lambda\boldsymbol{x}=\boldsymbol0$，故 $\boldsymbol{w}=\lambda\boldsymbol{x}$；代回得 $D(\lambda)=\lambda-\frac12\lambda^2\|\boldsymbol{x}\|_2^2$。
    
    $\|\boldsymbol{x}\|_2^2=5$，故 $D(\lambda)=\lambda-\frac52\lambda^2$，在 $\lambda^*=\frac15=0.2$ 取最大，$d^*=0.2-0.1=0.1$。
    
    原问题：$\boldsymbol{w}^*=0.2\boldsymbol{x}=(0.2,0.4)^{\mathsf T}$，$\boldsymbol{w}^{*\mathsf T}\boldsymbol{x}=1$ 可行且积极，$f(\boldsymbol{w}^*)=\frac12(0.04+0.16)=0.1=p^*$，间隙为零。
    
    验证：互补松弛 $\lambda^*(\boldsymbol{w}^{*\mathsf T}\boldsymbol{x}-1)=0.2\times0=0$；平稳性 $\boldsymbol{w}^*-\lambda^*\boldsymbol{x}=(0.2,0.4)-0.2(1,2)=\boldsymbol0$。换 $\boldsymbol{x}=(1,1)^{\mathsf T}$ 得 $\lambda^*=0.5$、$\boldsymbol{w}^*=(0.5,0.5)^{\mathsf T}$、$f^*=0.25$：$\|\boldsymbol{x}\|$ 越小，间隔越「贵」。$\square$

## 习题

1. 对 $\min x^2$ s.t. $x\ge1$ 用二次罚 $\phi_\mu(x)=x^2+\frac{\mu}{2}(\max\{0,1-x\})^2$：(a) 求 $\mu=2$ 时的极小点、约束违反度与 $\phi_\mu$ 的值；(b) 求使违反度不超过 $0.1$ 的最小整数 $\mu$。
2. 设 $\mu=1$、$L=4$、$\sigma^2=2$、$B=32$、$\gamma=0.05$，按定理 6.2 算收敛因子与噪声底；再把 $B$ 放大到 $128$ 并令 $\gamma=0.2$，检查是否越过稳定性上限，并给出可行的最大放大倍数。
3. 对 $f(x_1,x_2)=x_1^2-x_2^2+x_2^3$：求全部稳定点并分类；用命题 6.3 估计 $\gamma=0.1$ 时沿负曲率方向的逃逸步数；说明它为什么印证「局部极小不等于全局极小」。

??? note "习题答案"
    **1.** (a) $x<1$ 时 $\phi_\mu'(x)=2x-\mu(1-x)=0$，得 $x_\mu=\frac{\mu}{2+\mu}$。$\mu=2$ 时 $x=0.5$，违反度 $1-0.5=0.5$，$\phi_2(0.5)=0.25+1\times0.25=0.5$，低于真最优值 $1$——罚函数的解在可行域外，目标值也偏低。(b) 违反度 $\frac{2}{2+\mu}\le0.1$ 要求 $\mu\ge18$；此时 $\phi_\mu$ 在 $x<1$ 上的二阶导为 $2+\mu=20$，条件数随 $\mu$ 变差，这正是不用二次罚求精确解的原因。
    
    **2.** 收敛因子 $1-2\gamma\mu+\gamma^2L^2=1-0.1+0.04=0.94$；噪声底 $\frac{\gamma\sigma^2}{\mu B(2-\gamma L^2/\mu)}=\frac{0.1}{32\times1.2}\approx2.6\times10^{-3}$（近似式 $\gamma\sigma^2/(\mu B)=3.1\times10^{-3}$）。稳定性上限 $2\mu/L^2=0.125$，故 $\gamma=0.2$ 越界（因子 $1-0.4+0.64>1$，发散），最大放大倍数为 $2.5$ 倍，取整为 $2$ 倍：$B=64$、$\gamma=0.1$ 时因子 $1-0.2+0.16=0.96$，噪声底近似值不变，但精确界里的分母 $2-\gamma L^2/\mu$ 变小，说明「贴近稳定性边界会吃掉精度」。
    
    **3.** $\nabla f=(2x_1,-2x_2+3x_2^2)$，故 $x_1=0$、$x_2(3x_2-2)=0$，稳定点为 $(0,0)$ 与 $(0,\frac23)$。Hessian 是 $\operatorname{diag}(2,-2+6x_2)$：$(0,0)$ 处特征值 $2,-2$，是严格鞍点；$(0,\frac23)$ 处特征值 $2,2$，是局部极小，$f=-\frac{4}{27}\approx-0.148$。沿 $e_2$ 逃逸：$|1-\gamma\lambda|=1+0.2=1.2$，从 $t_0=10^{-2}$ 到 $1$ 需 $\ln100/\ln1.2\approx26$ 步。而 $x_1=0$ 时 $f=-x_2^2+x_2^3\to-\infty$（$x_2\to-\infty$），全局下确界是 $-\infty$，所以那个局部极小离全局最优差得无穷远。

## 相关页面

- 先修：[多变量微分](../calculus/multivariable-differential.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 同模块：[机器学习数学基础](index.md)、[线性代数概览](../linear-algebra/index.md)
- 最优化：子模块总览[最优化](../../opt/index.md)、[梯度下降的迭代格式与步长](../../opt/gradient-descent-stepsize.md)、[光滑与强凸假设下的收敛率](../../opt/gradient-descent-convergence.md)、[重球法与 Nesterov 加速](../../opt/gradient-accelerated-momentum.md)、[Lagrange 函数与弱对偶](../../opt/duality-basics.md)、[最优性条件](../../opt/optimality.md)、[二次罚函数与乘子更新](../../opt/alm-penalty-multiplier.md)
- 机器学习：[深度网络的训练](../../ml/deep-learning-training.md)、[机器学习与深度学习](../../ml/index.md)

# 机器学习的连续优化

训练一个机器学习模型，最终要把一个可微目标函数压到最小，而参数与数据都是高维向量，这就是**连续优化**（continuous optimization）。这一页按「梯度下降与步长 → 动量与加速 → 凸性 → Lagrange 对偶与 KKT → 罚函数与投影 → 随机梯度与鞍点」走一遍：先写显式迭代式与一步下降，再解释几何与约束，最后说明小批量噪声和非凸地形如何限制精度。这里只保留训练真正用到的形式，严格收敛率、对偶定理与罚函数分析见[最优化](../opt/index.md)子模块。

!!! tip "前置与后续"
    前置：[向量微积分与反向传播](vector-calculus.md)中的梯度、Hessian 与 Taylor 展开，[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中的谱范数与条件数，严格版本见[多元函数微分学](../calculus/multivariable-differential.md)；本子模块地图见[机器学习数学基础](index.md)。
    后续：步长与收敛率见[梯度下降的迭代格式与步长](../opt/gradient-descent-stepsize.md)、[光滑与强凸假设下的收敛率](../opt/gradient-descent-convergence.md)；加速见[重球法与 Nesterov 加速](../opt/gradient-accelerated-momentum.md)；对偶与最优性见[Lagrange 函数与弱对偶](../opt/duality-basics.md)、[最优性条件](../opt/optimality.md)；随机梯度见[随机梯度的收敛性](../opt/sgd-convergence.md)。工程训练见[深度网络的训练：正则化、优化与归一化](../../cs/ml/deep-learning-training.md)，模型落地见[从数据到模型](models-from-data.md)。

## 1. 梯度下降：把「下山」写成一行迭代

闭式解在机器学习里几乎不存在：参数上百万，目标函数是求和或复合。负梯度是局部最陡下坡方向，但它只给出方向、不给出距离；距离由学习率决定。

!!! abstract "定义 1.1（目标函数与梯度下降）"
    设 $f:\mathbb{R}^d\to\mathbb{R}$ 可微，目标是求 $\boldsymbol{x}^*\in\arg\min f$。本页梯度与参数都取列向量，与[向量微积分与反向传播](vector-calculus.md)的分子布局（梯度为行向量）互为转置；从 $\boldsymbol{x}^0$ 出发按
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\gamma_k\nabla f(\boldsymbol{x}^k)$$
    
    迭代，称为**梯度下降**（gradient descent），$\gamma_k$ 在机器学习里叫**学习率**（learning rate）。

!!! abstract "定理 1.1（一步下降与可行学习率）"
    设 $f$ 可微、$\nabla f$ 为 $L$-利普希茨（Lipschitz），即 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$。则对 $0<\gamma<2/L$ 有
    
    $$f(\boldsymbol{x}-\gamma\nabla f(\boldsymbol{x}))\le f(\boldsymbol{x})-\gamma\Bigl(1-\frac{\gamma L}{2}\Bigr)\|\nabla f(\boldsymbol{x})\|_2^2,$$
    
    且 $\gamma=1/L$ 时下降量最大，为 $\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2$。

??? note "证明"
    **要证**：$0<\gamma<2/L$ 时上式成立，并在 $\gamma=1/L$ 取得最大下降量。
    
    **已知**：$\nabla f$ 为 $L$-利普希茨，故有二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（证明见[光滑与强凸假设下的收敛率](../opt/gradient-descent-convergence.md)）。
    
    **第一步（代入二次上界）**：取 $\boldsymbol{y}=\boldsymbol{x}-\gamma\nabla f(\boldsymbol{x})$，代入得
    
    $$f(\boldsymbol{x}-\gamma\nabla f(\boldsymbol{x}))\le f(\boldsymbol{x})-\gamma\|\nabla f(\boldsymbol{x})\|_2^2+\frac{\gamma^2L}{2}\|\nabla f(\boldsymbol{x})\|_2^2.$$
    
    **第二步（合并下降系数）**：右端后两项合并为 $-\gamma(1-\gamma L/2)\|\nabla f(\boldsymbol{x})\|_2^2$；系数为正当且仅当 $\gamma<2/L$。
    
    **第三步（最优步长）**：$\gamma(1-\gamma L/2)$ 是 $\gamma$ 的二次函数，顶点在 $\gamma=1/L$、最大值 $\frac{1}{2L}$。
    
    **结论**：每步至少下降 $\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2$，$2/L$ 是保证下降的硬上限。$\square$

设 Hessian $H=\nabla^2f$ 的特征值为 $\lambda_i$，条件数 $\kappa=\lambda_{\max}/\lambda_{\min}$。对二次目标（此时 $L=\lambda_{\max}$），第 $i$ 个特征方向每步乘 $1-\gamma\lambda_i$：$\gamma\lambda_{\max}>1$ 时快方向过冲变号，轨迹在狭谷两壁间来回，称**之字形**（zigzag）；慢方向的收缩比 $1-\lambda_{\min}/L=1-1/\kappa$ 决定收敛所需步数。$L$ 未知时可用回溯线搜索（[梯度下降的迭代格式与步长](../opt/gradient-descent-stepsize.md)），完整收敛率见[光滑与强凸假设下的收敛率](../opt/gradient-descent-convergence.md)。

## 2. 动量：给迭代加记忆

狭谷里梯度几乎与最短方向正交，纯梯度下降只能横着走，收敛被条件数拖累；给迭代加**记忆**、保留上一步速度，就是动量。

!!! abstract "定义 2.1（重球法）"
    设动量系数 $\alpha\in[0,1)$。重球法（heavy ball，机器学习里称**动量法**，momentum）维护速度
    
    $$\boldsymbol{v}^{k+1}=\alpha\boldsymbol{v}^k-\gamma\nabla f(\boldsymbol{x}^k),\qquad \boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\boldsymbol{v}^{k+1},$$
    
    等价于 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\gamma\nabla f(\boldsymbol{x}^k)+\alpha(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$。

!!! abstract "命题 2.1（动量对梯度噪声的抑制）"
    设随机梯度 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x})+\boldsymbol{\xi}_k$，$\boldsymbol{x}$ 附近 $\nabla f(\boldsymbol{x})$ 视为常数，$\boldsymbol{\xi}_k$ 独立、零均值、协方差 $\operatorname{Cov}(\boldsymbol{\xi}_k)=\sigma^2I$（$I$ 为单位矩阵），$\boldsymbol{v}^0=\boldsymbol{0}$。则速度的漂移为 $-\gamma\nabla f(\boldsymbol{x})/(1-\alpha)$、协方差趋于 $\gamma^2\sigma^2I/(1-\alpha^2)$；信噪比相对单步提高 $(1+\alpha)/(1-\alpha)$ 倍（按漂移归一后的噪声方差压到 $(1-\alpha)/(1+\alpha)$）。

??? note "证明"
    **要证**：$k\to\infty$ 时 $\mathbb{E}\boldsymbol{v}^k\to-\gamma\nabla f(\boldsymbol{x})/(1-\alpha)$，$\operatorname{Cov}(\boldsymbol{v}^k)\to\gamma^2\sigma^2I/(1-\alpha^2)$，且信噪比提高 $(1+\alpha)/(1-\alpha)$ 倍。
    
    **已知**：$\boldsymbol{v}^{k+1}=\alpha\boldsymbol{v}^k-\gamma\boldsymbol{g}_k$，$\boldsymbol{v}^0=\boldsymbol{0}$，$\boldsymbol{g}_k=\nabla f(\boldsymbol{x})+\boldsymbol{\xi}_k$，$\mathbb{E}\boldsymbol{\xi}_k=\boldsymbol{0}$，$\operatorname{Cov}(\boldsymbol{\xi}_k)=\sigma^2I$，各 $\boldsymbol{\xi}_k$ 独立。
    
    **第一步（展开递推）**：反复代入得 $\boldsymbol{v}^k=-\gamma\sum_{i=0}^{k-1}\alpha^{k-1-i}\boldsymbol{g}_i$；取期望并令 $k\to\infty$，几何级数给出 $\mathbb{E}\boldsymbol{v}^k\to-\gamma\nabla f(\boldsymbol{x})/(1-\alpha)$。
    
    **第二步（协方差为几何级数）**：随机部分是 $-\gamma\sum_{j=0}^{k-1}\alpha^j\boldsymbol{\xi}_{k-1-j}$，由独立性得 $\operatorname{Cov}(\boldsymbol{v}^k)=\gamma^2\sigma^2I\sum_{j=0}^{k-1}\alpha^{2j}\to\gamma^2\sigma^2I/(1-\alpha^2)$。
    
    **第三步（比信噪比）**：漂移平方与方差之比为 $\frac{\gamma^2\|\nabla f(\boldsymbol{x})\|_2^2/(1-\alpha)^2}{\gamma^2\sigma^2/(1-\alpha^2)}=\frac{1+\alpha}{1-\alpha}\cdot\frac{\|\nabla f(\boldsymbol{x})\|_2^2}{\sigma^2}$。
    
    **结论**：动量对历史梯度做指数加权平均，把独立噪声平均掉；$\alpha=0.9$ 时信噪比提高约 $19$ 倍。$\square$

把动量用于凸、$\nabla f$ 为 $L$-利普希茨（$L$-光滑）的目标，**Nesterov 加速梯度**（Nesterov accelerated gradient，NAG）把梯度取在外推点：从 $\boldsymbol{x}^0=\boldsymbol{y}^0$ 出发，$\boldsymbol{x}^{k+1}=\boldsymbol{y}^k-\gamma\nabla f(\boldsymbol{y}^k)$、$\boldsymbol{y}^{k+1}=\boldsymbol{x}^{k+1}+\alpha_k(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k)$。取 $\gamma=1/L$、$\alpha_k=(k-1)/(k+2)$ 时 $f(\boldsymbol{x}^k)-f^*\le 2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2$（$f^*=\min f$），比梯度下降的 $O(1/k)$ 快；证明与下界见[重球法与 Nesterov 加速](../opt/gradient-accelerated-momentum.md)。

动量有两个不同作用：恒定梯度下把有效步长放大 $1/(1-\alpha)$，命题 2.1 则把随机梯度噪声按上述倍数平均。代价是滞后：曲率突变或参数尺度切换时，旧速度会带过冲，所以大动量常配 warmup（热身，见[深度网络的训练：正则化、优化与归一化](../../cs/ml/deep-learning-training.md)）。

## 3. 凸性：什么时候初值不重要

非凸时终点由初值决定；凸性把这种依赖去掉，而逻辑回归、岭回归与线性支持向量机（support vector machine，SVM）的目标恰好都凸。

!!! abstract "定义 3.1（凸集与凸函数）"
    集合 $C$ 是**凸集**（convex set）：对一切 $\boldsymbol{x},\boldsymbol{y}\in C$、$0\le\theta\le1$ 有 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C$。定义在凸集 $C$ 上的 $f$ 是**凸函数**（convex function）：对一切 $\boldsymbol{x},\boldsymbol{y}\in C$、$0\le\theta\le1$ 有
    
    $$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}).$$
    
    可微时等价于 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top(\boldsymbol{y}-\boldsymbol{x})$，二阶可微时等价于 $\nabla^2f(\boldsymbol{x})\succeq0$；若还存在 $\mu>0$ 使 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top(\boldsymbol{y}-\boldsymbol{x})+\frac{\mu}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$，称 $f$ 为**$\mu$-强凸**（$\mu$-strongly convex）。

!!! abstract "定理 3.1（凸问题的局部极小即全局极小）"
    设 $f$ 凸、可行域 $C$ 凸。则 $f$ 在 $C$ 上的任一局部极小点都是全局极小点，且全局极小点集是凸集。

??? note "证明"
    **要证**：局部极小点 $\boldsymbol{x}$ 满足 $f(\boldsymbol{x})=\min_C f$，且极小点集对凸组合封闭。
    
    **已知**：$f$ 凸、$C$ 凸；$\boldsymbol{x}$ 局部极小，即存在 $\rho>0$，当 $\boldsymbol{y}\in C$、$\|\boldsymbol{y}-\boldsymbol{x}\|_2<\rho$ 时 $f(\boldsymbol{y})\ge f(\boldsymbol{x})$；记 $f^*=\min_C f$。
    
    **第一步（反设）**：若存在 $\boldsymbol{z}\in C$ 使 $f(\boldsymbol{z})<f(\boldsymbol{x})$，取 $\boldsymbol{y}_t=(1-t)\boldsymbol{x}+t\boldsymbol{z}$。$C$ 凸给出 $\boldsymbol{y}_t\in C$，且当 $t<\rho/\|\boldsymbol{z}-\boldsymbol{x}\|_2$ 时 $\boldsymbol{y}_t$ 落在 $\boldsymbol{x}$ 的邻域内。
    
    **第二步（凸性给出矛盾）**：$f(\boldsymbol{y}_t)\le(1-t)f(\boldsymbol{x})+tf(\boldsymbol{z})<f(\boldsymbol{x})$，与局部极小性矛盾，故不存在更低的可行点。
    
    **第三步（极小点集凸）**：若 $f(\boldsymbol{x})=f(\boldsymbol{z})=f^*$，则 $f(\boldsymbol{y}_t)\le(1-t)f^*+tf^*=f^*$；因 $f^*$ 是最小值，上式取等，$\boldsymbol{y}_t$ 也是极小点。
    
    **结论**：凸性把局部极小升级为全局极小，使凸模型训练与初始化无关；极小点不唯一时最优解集为凸集，加 $\mu$-强凸才唯一。$\square$

逻辑回归与线性 SVM 的目标都凸，因此其训练与初始化无关；保凸运算的判据见[Jensen 不等式与保凸运算](../opt/convex-functions-operations.md)。凸性只保证局部即全局、不保证唯一；强凸与光滑假设下的收敛率见[光滑与强凸假设下的收敛率](../opt/gradient-descent-convergence.md)。

## 4. Lagrange 乘子、对偶与 KKT

约束把解推到可行域边界：那里梯度一般不为零，但沿可行方向的方向导数为零，于是梯度必须落在约束梯度张成的空间里——乘子就是它的代数形式。

!!! abstract "定义 4.1（Lagrange 函数与对偶问题）"
    考虑 $\min f(\boldsymbol{x})$ s.t. $g_i(\boldsymbol{x})\le0$（$i=1,\dots,m$）。引入**乘子** $\lambda_i\ge0$，记 $\boldsymbol{\lambda}=(\lambda_1,\dots,\lambda_m)^\top$，**Lagrange 函数**为 $L(\boldsymbol{x},\boldsymbol{\lambda})=f(\boldsymbol{x})+\sum_i\lambda_ig_i(\boldsymbol{x})$。原问题是 $p^*=\min_{\boldsymbol{x}}\max_{\boldsymbol{\lambda}\ge0}L$，**对偶问题**是 $d^*=\max_{\boldsymbol{\lambda}\ge0}D(\boldsymbol{\lambda})$，其中对偶函数 $D(\boldsymbol{\lambda})=\min_{\boldsymbol{x}}L(\boldsymbol{x},\boldsymbol{\lambda})$。

!!! abstract "定理 4.1（弱对偶）"
    对任意 $\boldsymbol{\lambda}\ge0$ 与任一可行点 $\boldsymbol{x}$，有 $D(\boldsymbol{\lambda})\le f(\boldsymbol{x})$，从而 $d^*\le p^*$；$p^*-d^*$ 称**对偶间隙**（duality gap）。

??? note "证明"
    **要证**：$D(\boldsymbol{\lambda})\le f(\boldsymbol{x})$ 对任意 $\boldsymbol{\lambda}\ge0$、可行 $\boldsymbol{x}$ 成立，进而 $d^*\le p^*$。
    
    **已知**：$D(\boldsymbol{\lambda})=\min_{\boldsymbol{z}}L(\boldsymbol{z},\boldsymbol{\lambda})$，$L(\boldsymbol{z},\boldsymbol{\lambda})=f(\boldsymbol{z})+\sum_i\lambda_ig_i(\boldsymbol{z})$，$\lambda_i\ge0$，$g_i(\boldsymbol{x})\le0$。
    
    **第一步（最小值不超过取值）**：$D(\boldsymbol{\lambda})\le L(\boldsymbol{x},\boldsymbol{\lambda})$。
    
    **第二步（约束符号）**：$\lambda_i\ge0$ 与 $g_i(\boldsymbol{x})\le0$ 给出 $\sum_i\lambda_ig_i(\boldsymbol{x})\le0$，故 $L(\boldsymbol{x},\boldsymbol{\lambda})\le f(\boldsymbol{x})$。
    
    **第三步（取极值）**：对 $\boldsymbol{x}$ 取最小得 $D(\boldsymbol{\lambda})\le p^*$，再对 $\boldsymbol{\lambda}\ge0$ 取最大得 $d^*\le p^*$。
    
    **结论**：对偶值恒为原问题最优值的下界，可以用作最优性证书；对偶函数 $D$ 是仿射函数的逐点最小，恒为凹函数（细节见[Lagrange 函数与弱对偶](../opt/duality-basics.md)）。$\square$

**KKT 条件**（Karush–Kuhn–Tucker conditions）把最优性写成检查表：可行点 $\boldsymbol{x}^*$ 与乘子 $\lambda_i^*\ge0$ 满足平稳性 $\nabla f(\boldsymbol{x}^*)+\sum_i\lambda_i^*\nabla g_i(\boldsymbol{x}^*)=\boldsymbol{0}$、原始可行 $g_i(\boldsymbol{x}^*)\le0$、对偶可行 $\lambda_i^*\ge0$ 与互补松弛 $\lambda_i^*g_i(\boldsymbol{x}^*)=0$；若 $f,g_i$ 凸可微，该条件也是全局最优的充分条件。必要性、约束品性（constraint qualification）与 Slater 条件（存在严格可行点）见[最优性条件](../opt/optimality.md)与[Slater 条件与鞍点](../opt/duality-strong.md)。

乘子只在积极约束上可能非零：只有 $g_i(\boldsymbol{x}^*)=0$ 时 $\lambda_i^*$ 才可能为正，SVM 中非支持向量的乘子为零（对偶推导见[从数据到模型](models-from-data.md)第 5 节）。

## 5. 约束怎么落地：罚函数与投影

通用优化器只接受无约束目标，所以约束在工程上被改写成罚函数或投影/参数化；核心区别是罚因子有限时解是否精确落在可行域上。

!!! abstract "定义 5.1（二次罚与 $\ell_1$ 罚）"
    对 $\min f$ s.t. $g_i(\boldsymbol{x})\le0$，记 $(z)_+=\max\{0,z\}$。**二次罚**（quadratic penalty）为 $\phi_\mu(\boldsymbol{x})=f(\boldsymbol{x})+\frac{\mu}{2}\sum_i(g_i(\boldsymbol{x}))_+^2$，**$\ell_1$ 罚**（$\ell_1$ penalty）为 $\psi_\mu(\boldsymbol{x})=f(\boldsymbol{x})+\mu\sum_i(g_i(\boldsymbol{x}))_+$，$\mu>0$ 称**罚因子**（penalty parameter）。对凸函数 $h$，记 $\partial h(\boldsymbol{x})=\{\boldsymbol{s}:h(\boldsymbol{y})\ge h(\boldsymbol{x})+\boldsymbol{s}^\top(\boldsymbol{y}-\boldsymbol{x})\ \forall\boldsymbol{y}\}$ 为其**次微分**（subdifferential）。

二次罚光滑，可直接交给一阶优化器（如 Adam），但它的解永远在可行域外，约束违反度约 $O(1/\mu)$，且 Hessian 条件数随 $\mu$ 变差；$\ell_1$ 罚不光滑，却有精确阈值。

!!! abstract "命题 5.1（$\ell_1$ 罚的精确阈值）"
    设 $f,g$ 凸可微，约束为单个 $g(\boldsymbol{x})\le0$，且存在严格可行点（Slater 条件成立）；$\boldsymbol{x}^*$ 为最优解、对应乘子 $\lambda^*\ge0$。则 $\mu\ge\lambda^*$ 时 $\boldsymbol{x}^*$ 是 $\psi_\mu$ 的全局极小点。

??? note "证明"
    **要证**：$\mu\ge\lambda^*$ 时 $\boldsymbol{0}\in\partial\psi_\mu(\boldsymbol{x}^*)$，从而 $\boldsymbol{x}^*$ 是全局极小点。
    
    **已知**：$f,g$ 凸可微；$\boldsymbol{x}^*$ 满足 KKT（第 4 节）：$\nabla f(\boldsymbol{x}^*)+\lambda^*\nabla g(\boldsymbol{x}^*)=\boldsymbol{0}$、$\lambda^*g(\boldsymbol{x}^*)=0$；$(g)_+$ 凸（因 $g$ 凸），故 $\psi_\mu=f+\mu(g)_+$ 凸。
    
    **第一步（约束不积极）**：若 $g(\boldsymbol{x}^*)<0$，则 $\lambda^*=0$，且在 $\boldsymbol{x}^*$ 邻域内 $(g)_+\equiv0$，故 $\partial\psi_\mu(\boldsymbol{x}^*)=\{\nabla f(\boldsymbol{x}^*)\}=\{\boldsymbol{0}\}$。
    
    **第二步（约束积极的次微分）**：若 $g(\boldsymbol{x}^*)=0$，则 $(g)_+=\max\{0,g\}$ 的次微分为 $\partial(g)_+(\boldsymbol{x}^*)=\{t\nabla g(\boldsymbol{x}^*):0\le t\le1\}$。
    
    **第三步（取 $t=\lambda^*/\mu$）**：$\mu\ge\lambda^*$ 保证 $t\in[0,1]$，于是 $\nabla f(\boldsymbol{x}^*)+\mu t\nabla g(\boldsymbol{x}^*)=-\lambda^*\nabla g(\boldsymbol{x}^*)+\lambda^*\nabla g(\boldsymbol{x}^*)=\boldsymbol{0}$。
    
    **结论**：两种情形都有 $\boldsymbol{0}\in\partial\psi_\mu(\boldsymbol{x}^*)$，由凸性得 $\boldsymbol{x}^*$ 全局极小；阈值由乘子 $\lambda^*$ 给出。$\square$

因此 $\ell_1$ 正则化产生稀疏解，$\ell_2$ 正则化只整体缩小参数；框架的权重衰减（weight decay）作用于参数更新，$\ell_2$ 正则作用于损失，只有在原始随机梯度更新（无自适应步长）下两者等价（AdamW 正是把两者拆开）。不等式约束（概率单纯形、box 约束）用**投影梯度**每步投回可行集，结构约束用**参数化**（softmax、谱归一化）吸收进模型；罚因子病态时改用增广拉格朗日与乘子法（[二次罚函数与乘子更新](../opt/alm-penalty-multiplier.md)、[交替方向乘子法](../opt/admm.md)）。

## 6. 随机梯度与鞍点：精度与地形

训练集上百万时，一次全梯度要扫一遍数据，而收敛只需要梯度的无偏估计。这带来结构性后果：噪声让迭代更快，但也让它在最优附近停不下来，能降到多低由噪声与步长的比值决定。

!!! abstract "定义 6.1（小批量随机梯度）"
    设参数 $\boldsymbol{\theta}\in\mathbb{R}^D$，有限和目标 $\mathcal{L}(\boldsymbol{\theta})=\frac{1}{N}\sum_{n=1}^N\mathcal{L}_n(\boldsymbol{\theta})$。随机取 $B$ 个下标构成集合 $\mathcal{B}$，**小批量梯度**（mini-batch gradient）为 $\boldsymbol{g}_B=\frac{1}{B}\sum_{n\in\mathcal{B}}\nabla\mathcal{L}_n(\boldsymbol{\theta})$；它无偏，$\mathbb{E}[\boldsymbol{g}_B\mid\boldsymbol{\theta}]=\nabla\mathcal{L}(\boldsymbol{\theta})$，协方差按 $1/B$ 缩小。$B=1$ 即随机梯度下降（stochastic gradient descent，SGD），$B=N$ 退回批量梯度。

!!! abstract "定理 6.1（噪声底与线性缩放）"
    设 $\mathcal{L}$ 为 $\mu$-强凸、$\nabla\mathcal{L}$ 为 $L$-光滑，$\boldsymbol{\theta}^*$ 为全局极小点，$\operatorname{Cov}(\boldsymbol{g}_B\mid\boldsymbol{\theta})\preceq\frac{\sigma^2}{B}I$（$I$ 为单位矩阵，$\preceq$ 为半正定序），固定步长 $0<\gamma<2\mu/L^2$。则
    
    $$\mathbb{E}\|\boldsymbol{\theta}^k-\boldsymbol{\theta}^*\|_2^2\le(1-2\gamma\mu+\gamma^2L^2)^k\|\boldsymbol{\theta}^0-\boldsymbol{\theta}^*\|_2^2+\frac{\gamma\sigma^2}{\mu B(2-\gamma L^2/\mu)},$$
    
    第二项即**噪声底**（noise floor），量级 $\gamma\sigma^2/(\mu B)$；把 $B$ 与 $\gamma$ 同时放大相同倍数时近似精度不变而每步更远，即**线性缩放规则**（linear scaling rule），上限是 $\gamma<2\mu/L^2$。

??? note "证明"
    **要证**：$\mathbb{E}\|\boldsymbol{\theta}^k-\boldsymbol{\theta}^*\|_2^2$ 满足上述递推上界。
    
    **已知**：$\mathcal{L}$ 为 $\mu$-强凸、$L$-光滑，$\boldsymbol{\theta}^*$ 为极小点；记 $\boldsymbol{e}_k=\boldsymbol{\theta}^k-\boldsymbol{\theta}^*$，在 $\boldsymbol{\theta}^k$ 处的随机梯度记为 $\boldsymbol{g}_k$，则 $\mathbb{E}[\boldsymbol{g}_k\mid\boldsymbol{\theta}^k]=\nabla\mathcal{L}(\boldsymbol{\theta}^k)$、$\operatorname{Cov}(\boldsymbol{g}_k\mid\boldsymbol{\theta}^k)\preceq\frac{\sigma^2}{B}I$。
    
    **第一步（展开一步）**：$\boldsymbol{e}_{k+1}=\boldsymbol{e}_k-\gamma\boldsymbol{g}_k$，取期望得 $\mathbb{E}\|\boldsymbol{e}_{k+1}\|_2^2=\mathbb{E}\|\boldsymbol{e}_k\|_2^2-2\gamma\mathbb{E}[\boldsymbol{g}_k^\top\boldsymbol{e}_k]+\gamma^2\mathbb{E}\|\boldsymbol{g}_k\|_2^2$。
    
    **第二步（强凸与光滑给界）**：由条件期望与强凸性，$\mathbb{E}[\boldsymbol{g}_k^\top\boldsymbol{e}_k]=\mathbb{E}[\nabla\mathcal{L}(\boldsymbol{\theta}^k)^\top\boldsymbol{e}_k]\ge\mu\mathbb{E}\|\boldsymbol{e}_k\|_2^2$；由 $L$-光滑，$\|\nabla\mathcal{L}(\boldsymbol{\theta}^k)\|_2^2\le L^2\|\boldsymbol{e}_k\|_2^2$，故 $\mathbb{E}\|\boldsymbol{g}_k\|_2^2\le L^2\mathbb{E}\|\boldsymbol{e}_k\|_2^2+\frac{\sigma^2}{B}$。
    
    **第三步（递推并求和）**：$\mathbb{E}\|\boldsymbol{e}_{k+1}\|_2^2\le(1-2\gamma\mu+\gamma^2L^2)\mathbb{E}\|\boldsymbol{e}_k\|_2^2+\frac{\gamma^2\sigma^2}{B}$。令 $q=1-2\gamma\mu+\gamma^2L^2$，则 $1-q=\gamma\mu(2-\gamma L^2/\mu)$，反复代入得
    
    $$\mathbb{E}\|\boldsymbol{e}_k\|_2^2\le q^k\|\boldsymbol{e}_0\|_2^2+\frac{\gamma^2\sigma^2}{B(1-q)}=q^k\|\boldsymbol{e}_0\|_2^2+\frac{\gamma\sigma^2}{\mu B(2-\gamma L^2/\mu)}.$$
    
    **结论**：噪声底由 $\gamma\sigma^2/(\mu B)$ 控制，只依赖比值 $\gamma/B$；收缩要求 $q<1$，即 $\gamma<2\mu/L^2$。$\square$

非凸地形上，一阶方法只能保证停在 $\|\nabla\mathcal{L}\|_2\le\epsilon$ 的稳定点；给定 $\epsilon>0$，稳定点可能是局部极小、**严格鞍点**（strict saddle，Hessian 有正负特征值）或曲率不足以判定的平坦点。考虑一般非凸目标 $f$，在鞍点 $\boldsymbol{x}^*$（$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$）沿曲率为 $\lambda<0$ 的单位方向 $\boldsymbol{v}$ 扰动 $\boldsymbol{x}^0=\boldsymbol{x}^*+t_0\boldsymbol{v}$，记第 $k$ 步系数为 $t_k$，忽略高阶项时 $t_k=(1-\gamma\lambda)^kt_0$，因子 $1+\gamma|\lambda|>1$ 指数放大，所以梯度下降会被弹开；平坦区与病态条件数才是慢的根源。小批量噪声给鞍点一个 $\sqrt{\gamma\sigma^2/B}$ 量级的初始扰动，学习率太小、批量太大都会在鞍点附近停留更久。完整收敛率见[随机梯度的收敛性](../opt/sgd-convergence.md)；所以学习率与批量要配合，后期衰减步长压低噪声底（[随机梯度与采样](../opt/sgd-sampling.md)）。

## 例题

!!! example "例 1.1（二次目标上的梯度下降与条件数）"
    取 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^\top Q\boldsymbol{x}-\boldsymbol{c}^\top\boldsymbol{x}$，$Q=\begin{pmatrix}2&1\\1&20\end{pmatrix}$，$\boldsymbol{c}=(5,3)^\top$，步长 $\gamma=0.085$，初值 $\boldsymbol{x}^0=(-3,-1)^\top$。求曲率界、稳定步长区间、$\boldsymbol{x}^1,\boldsymbol{x}^2$ 与最优解，并解释轨迹形状。

??? note "解答"
    梯度与最优解：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}-\boldsymbol{c}$。$Q$ 的特征多项式为 $(2-\lambda)(20-\lambda)-1=\lambda^2-22\lambda+39$，故 $\lambda_{\max}=11+\sqrt{82}\approx20.06$、$\lambda_{\min}=11-\sqrt{82}\approx1.94$。稳定区间 $0<\gamma<2/L\approx0.0997$，$0.085$ 在区间内。
    
    第一步：$\nabla f(\boldsymbol{x}^0)=(-7,-23)^\top-(5,3)^\top=(-12,-26)^\top$，$\boldsymbol{x}^1=(-3,-1)^\top-0.085(-12,-26)^\top=(-1.98,1.21)^\top$。
    
    第二步：$\nabla f(\boldsymbol{x}^1)=(-2.75,22.22)^\top-(5,3)^\top=(-7.75,19.22)^\top$，$\boldsymbol{x}^2=(-1.32,-0.42)^\top$。
    
    最优解：$\boldsymbol{x}^*=Q^{-1}\boldsymbol{c}=\frac{1}{39}(97,1)^\top\approx(2.487,0.026)^\top$，$f^*=-\frac12\boldsymbol{c}^\top\boldsymbol{x}^*=-\frac{244}{39}\approx-6.256$。
    
    读轨迹：$\gamma\lambda_{\max}\approx1.705>1$，快方向每步变号过冲；慢方向的收缩比为 $1-\gamma\lambda_{\min}\approx0.835$，条件数 $\kappa\approx10.3$ 决定还要几十步才收敛。

!!! example "例 4.1（硬间隔 SVM 的对偶与 KKT 验证）"
    取 $\boldsymbol{x}=(1,2)^\top$，解 $\min_{\boldsymbol{w}}\frac12\|\boldsymbol{w}\|_2^2$ s.t. $\boldsymbol{w}^\top\boldsymbol{x}\ge1$。求对偶最优 $\lambda^*$ 与 $\boldsymbol{w}^*$，并用 KKT 条件验证。

??? note "解答"
    Lagrange 函数：$L(\boldsymbol{w},\lambda)=\frac12\|\boldsymbol{w}\|_2^2+\lambda(1-\boldsymbol{w}^\top\boldsymbol{x})$，$\lambda\ge0$（约束写成 $g(\boldsymbol{w})=1-\boldsymbol{w}^\top\boldsymbol{x}\le0$）。
    
    对 $\boldsymbol{w}$ 求极小：$\nabla_{\boldsymbol{w}}L=\boldsymbol{w}-\lambda\boldsymbol{x}=\boldsymbol{0}$，故 $\boldsymbol{w}=\lambda\boldsymbol{x}$；代回得 $D(\lambda)=\lambda-\frac12\lambda^2\|\boldsymbol{x}\|_2^2$。$\|\boldsymbol{x}\|_2^2=5$，故 $D(\lambda)=\lambda-\frac52\lambda^2$，在 $\lambda^*=\frac15=0.2$ 取最大，$d^*=0.2-0.1=0.1$。
    
    原问题：$\boldsymbol{w}^*=0.2\boldsymbol{x}=(0.2,0.4)^\top$，$\boldsymbol{w}^{*\top}\boldsymbol{x}=1$ 可行且积极，$f(\boldsymbol{w}^*)=\frac12(0.04+0.16)=0.1=p^*$，间隙为零。验证 KKT：平稳性 $\boldsymbol{w}^*-\lambda^*\boldsymbol{x}=\boldsymbol{0}$，互补松弛 $\lambda^*(\boldsymbol{w}^{*\top}\boldsymbol{x}-1)=0$。换 $\boldsymbol{x}=(1,1)^\top$ 得 $\lambda^*=0.5$、$\boldsymbol{w}^*=(0.5,0.5)^\top$、$f^*=0.25$。

## 习题

1. 对 $\min x^2$ s.t. $x\ge1$ 用二次罚 $\phi_\mu(x)=x^2+\frac{\mu}{2}(\max\{0,1-x\})^2$：(a) 求 $\mu=2$ 时的极小点、约束违反度与 $\phi_\mu$ 的值；(b) 求使违反度不超过 $0.1$ 的最小整数 $\mu$。
2. 设 $\mu=1$、$L=4$、$\sigma^2=2$、$B=32$、$\gamma=0.05$，按定理 6.1 算收敛因子与噪声底；再把 $B$ 放大到 $128$ 并令 $\gamma=0.2$，检查是否越过稳定性上限，并给出可行的最大放大倍数。

??? note "习题答案"
    **1.** (a) $x<1$ 时 $\phi_\mu'(x)=2x-\mu(1-x)=0$，得 $x_\mu=\frac{\mu}{2+\mu}$。$\mu=2$ 时 $x=0.5$，违反度 $1-0.5=0.5$，$\phi_2(0.5)=0.25+1\times0.25=0.5$，低于真最优值 $1$。(b) 违反度 $\frac{2}{2+\mu}\le0.1$ 要求 $\mu\ge18$，故最小整数为 $18$。
    
    **2.** 收敛因子 $1-2\gamma\mu+\gamma^2L^2=1-0.1+0.04=0.94$；噪声底 $\frac{\gamma\sigma^2}{\mu B(2-\gamma L^2/\mu)}=\frac{0.1}{32\times1.2}\approx2.6\times10^{-3}$。稳定性上限 $2\mu/L^2=0.125$，故 $\gamma=0.2$ 越界（因子 $1-0.4+0.64=1.24>1$）；最大放大倍数为 $2.5$ 倍，取整数倍得 $2$ 倍：$B=64$、$\gamma=0.1$ 时因子 $1-0.2+0.16=0.96$。近似噪声底 $\gamma\sigma^2/(\mu B)=0.003125$ 不变，但精确界中的分母 $2-\gamma L^2/\mu$ 从 $1.2$ 降到 $0.4$，说明贴近稳定性边界会吃掉精度。

## 相关页面

- 同模块：[机器学习数学基础](index.md)、[线性代数与矩阵分解](linear-algebra.md)、[从数据到模型](models-from-data.md)：本页是第 5 页，对偶与 KKT 直接服务 SVM。
- 先修：[向量微积分与反向传播](vector-calculus.md)（梯度、Hessian、Taylor）、[多元函数微分学](../calculus/multivariable-differential.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（谱范数与条件数）。
- 最优化（严格版本）：[最优化](../opt/index.md)总览；步长见[梯度下降的迭代格式与步长](../opt/gradient-descent-stepsize.md)，收敛率见[光滑与强凸假设下的收敛率](../opt/gradient-descent-convergence.md)，加速见[重球法与 Nesterov 加速](../opt/gradient-accelerated-momentum.md)，对偶见[Lagrange 函数与弱对偶](../opt/duality-basics.md)与[Slater 条件与鞍点](../opt/duality-strong.md)，最优性见[最优性条件](../opt/optimality.md)，凸性运算见[Jensen 不等式与保凸运算](../opt/convex-functions-operations.md)。
- 约束与随机梯度：[二次罚函数与乘子更新](../opt/alm-penalty-multiplier.md)、[交替方向乘子法](../opt/admm.md)、[随机梯度的收敛性](../opt/sgd-convergence.md)、[随机梯度与采样](../opt/sgd-sampling.md)、[方差缩减与前沿](../opt/variance-reduction.md)。
- 应用：[深度网络的训练：正则化、优化与归一化](../../cs/ml/deep-learning-training.md)、[机器学习](../../cs/ml/index.md)：把动量、自适应步长与大批量训练落到网络训练流程。

# 梯度下降法

迭代法的一般格式是「当前点加步长乘方向」；取负梯度作方向，得到的就是最朴素的无约束极小化算法。本页是梯度下降一组的入口：先固定三页共用的迭代格式与记号，再对照三个主题页的分工、假设强弱与收敛速率，最后用一个二次函数把三页的结论串起来。

!!! tip "前置与后续"
    前置：多元微积分中的梯度与海瑟矩阵（Hessian）见[多元函数微分学](../calculus/multivariable-differential.md)，范数与条件数见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)；凸性判别见[凸函数](convex-functions.md)。
    后续：非光滑与加速见[梯度类方法与加速](gradient-accelerated.md)，随机与非凸见[随机优化算法](sgd.md)；二阶方法对照见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)与[牛顿法](newton.md)。
    
## 1. 迭代格式与记号

本组讨论无约束问题 $\min_{\boldsymbol{x}}f(\boldsymbol{x})$，其中 $f:\mathbb{R}^n\to\mathbb{R}$ 连续可微。先固定迭代格式，再把三页共用的符号列成表。

!!! abstract "定义 1.1（迭代格式与梯度下降法）"
    迭代法的一般格式为
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}^k,$$
    
    其中 $\boldsymbol{x}^k$ 是第 $k$ 个迭代点，$\boldsymbol{d}^k$ 是搜索方向，$\alpha_k>0$ 是步长。若 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$，则称 $\boldsymbol{d}^k$ 是**下降方向**（descent direction）；取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 即得**梯度下降法**（gradient descent, GD）：
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k).$$
    
| 记号 | 含义 |
| :--- | :--- |
| $\boldsymbol{x}^k,\boldsymbol{x}^0$ | 第 $k$ 个迭代点与初值；$\boldsymbol{x}^*$ 为极小点，$f^*$ 为最优值，$f^*=\inf f$（极小点存在时 $f^*=f(\boldsymbol{x}^*)$） |
| $\nabla f$ | $f$ 的梯度；$\alpha_k$ 为第 $k$ 步步长，$\boldsymbol{d}^k$ 为搜索方向 |
| $L$ | $L$-光滑（$L$-smooth）中的梯度利普希茨常数，见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)第 1 节 |
| $m$ | $m$-强凸（$m$-strongly convex）中的曲率下界，见同一页第 1 节 |
| $\nabla^2 f$ | $f$ 的海瑟矩阵；二阶可微时，$L$-光滑与 $m$-强凸分别对应 $\nabla^2 f\preceq LI$ 与 $\nabla^2 f\succeq mI$ |
| $\mu$ | Polyak–Łojasiewicz 条件（PŁ 条件）的常数，或规则性条件（regularity condition）的参数，见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)第 1 节 |
| $\kappa$ | 条件数（condition number）$\kappa=L/m$；只在 $m>0$ 的强凸情形使用 |
| $D$ | 初值到最优点的距离 $D=\lVert\boldsymbol{x}^0-\boldsymbol{x}^*\rVert_2$ |

两个基本问题贯穿全组：

- 一步怎么走：给定下降方向后，如何选 $\alpha_k$，使每步合法且代价可控；这只需 $f$ 可微。
- 走 $k$ 步之后有多近：在 $f$ 的曲率或结构假设下，误差按什么速率下降；这必须对假设作限制。

## 2. 本页内容

三页按「一步怎么走 → 在什么假设下有多快 → 假设变弱后还能保证什么」分工。

| 页面 | 主要内容 |
| :--- | :--- |
| [梯度下降的迭代格式与步长](gradient-descent-stepsize.md) | 迭代格式与下降方向；局部二次模型；二次目标上的最优常数步长；精确线搜索（exact line search）、Armijo 回溯、Goldstein 与 Wolfe 准则 |
| [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) | $L$-光滑与 $m$-强凸；二次上界引理；凸情形的 $\mathcal O(1/k)$；强凸情形的 $Q$-线性收敛与条件数的作用 |
| [结构性条件与非凸收敛](gradient-descent-nonconvex.md) | 局部强凸性、PŁ 条件与规则性条件；过参数化线性回归的隐式正则（implicit regularization）；非凸情形下降到稳定点（stationary point）；随机初始化与鞍点 |

依赖是单线的：步长页给出格式与合法步长，收敛页在这些步长范围内推出速率，结构页再把强凸性换成更弱的条件。下文把三页依次简称步长页、收敛页与结构页。

## 3. 核心结论速查

以下结论的完整表述与证明在各自主题页；这里只对照假设、误差口径与步长。下表记 $T\ge0$ 为迭代步数上界，$\varepsilon>0$ 为稳定点精度。

除最后一行外，表中各行都假设最优值 $f^*$ 在某点 $\boldsymbol{x}^*$ 取到；最后一行只要求 $f$ 下方有界。

| 情形 | 假设 | 速率（误差口径） | 步长 |
| :--- | :--- | :--- | :--- |
| 凸 | $f$ 凸且 $L$-光滑 | $f(\boldsymbol{x}^k)-f^*\le\frac{LD^2}{2k}$，即 $\mathcal O(1/k)$ | $0<\alpha<1/L$，取 $\alpha=1/L$ 得该界 |
| 强凸 | $f$ 是 $m$-强凸且 $L$-光滑 | $\lVert\boldsymbol{x}^k-\boldsymbol{x}^*\rVert_2^2\le\left(\frac{\kappa-1}{\kappa+1}\right)^{2k}D^2$，$Q$-线性 | $0<\alpha<\frac{2}{m+L}$，取 $\alpha=\frac{2}{m+L}$ 得该界 |
| PŁ | 不要求凸，PŁ 常数 $\mu$，$L$-光滑 | $f(\boldsymbol{x}^k)-f^*\le(1-\mu/L)^k\bigl(f(\boldsymbol{x}^0)-f^*\bigr)$ | $\alpha=1/L$ |
| 规则性 | 规则性条件，参数 $0<\mu\le L$，不要求凸 | $\lVert\boldsymbol{x}^k-\boldsymbol{x}^*\rVert_2^2\le(1-\mu/L)^kD^2$ | $\alpha=1/L$ |
| 非凸 | $f$ $L$-光滑且下方有界 | $\min_{0\le k\le T}\lVert\nabla f(\boldsymbol{x}^k)\rVert_2^2\le\frac{2L(f(\boldsymbol{x}^0)-f^*)}{T+1}$；找到 $\varepsilon$-稳定点需 $\mathcal O(1/\varepsilon^2)$ 步 | $\alpha=1/L$ |

表中前两行是[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的定理 3.1 与定理 4.1，后三行是[结构性条件与非凸收敛](gradient-descent-nonconvex.md) 的定理 2.1、定理 3.1 与定理 5.1。这里 $Q$-线性指相邻误差之比有固定上界，即误差每步按比例收缩；$O(1/k)$ 是次线性，不能与线性混称。

二次目标上，海瑟矩阵的最大、最小特征值就是 $L$ 与 $m$，[梯度下降的迭代格式与步长](gradient-descent-stepsize.md) 的定理 2.1 给出的距离因子为 $\left(\frac{\kappa-1}{\kappa+1}\right)^k$，平方后与强凸行一致。

[梯度下降的迭代格式与步长](gradient-descent-stepsize.md) 的命题 3.1 还给出二次目标上精确线搜索的最坏情形因子，同样为 $\left(\frac{\kappa-1}{\kappa+1}\right)^{2k}$，代价是每步要解一维极小化。

条件数的意义集中在强凸行：$\kappa$ 越接近 $1$，收缩因子越小；$\kappa$ 很大时，$Q$-线性的每一步也可能只缩小一点点。凸行没有 $m$，只能给出次线性的 $\mathcal O(1/k)$；非凸行连迭代点是否收敛都不保证，只承诺轨迹中出现近似稳定点。

按定理给出的界换算：凸情形由 $k\ge LD^2/(2\varepsilon)$ 需要 $\mathcal O(1/\varepsilon)$ 步，强凸情形由固定比例收缩只需 $\mathcal O(\log(1/\varepsilon))$ 步（常数依赖 $\kappa$）；这一对数依赖是强凸性换来的。

实际计算中，$L$ 可用回溯法边迭代边估计，而 $m$ 没有同样便宜的估计；强凸行的最优步长 $2/(m+L)$ 需要 $m$，取不到时就退回 $1/L$ 与 $\mathcal O(1/k)$，或只验证 PŁ 条件。

PŁ 行只控制函数值：极小点可以不唯一，$f(\boldsymbol{x}^k)\to f^*$ 也不推出 $\boldsymbol{x}^k$ 收敛到预先指定的 $\boldsymbol{x}^*$；要控制迭代点，需要规则性条件并固定一个极小点。

## 4. 步长规则与每步代价

速率要配上步长规则才有可执行性；各规则的代价并不相同，下表按每步额外计算量排列。

| 步长规则 | 需要的信息 | 每步代价 | 出现在 |
| :--- | :--- | :--- | :--- |
| 固定 $1/L$ | 知道 $L$ | 一次梯度 | 收敛页、结构页 |
| 最优 $2/(m+L)$ | 知道 $m,L$ | 一次梯度 | 收敛页（强凸）、步长页（二次） |
| Armijo 回溯 | 下降方向，无需 $L$ | 多次函数值试探，直到满足准则 | 步长页 |
| 精确线搜索 | 一维函数 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$ | 解一维极小化，一般无闭式 | 步长页 |
| Wolfe 或 Goldstein | 方向与曲率检查 | 函数值检查；Wolfe 另需梯度 | 步长页 |

回溯法的合法性由步长页命题 4.1 保证：只要方向是下降方向，它必在有限步内给出满足 Armijo 准则的步长。若已知 $L$，固定步长不增加额外计算；不知道 $L$ 时，回溯法本身就是估计 $L$ 的手段。

## 5. 阅读路线

三页可以按顺序读，也可以按需要的结论跳读。

1. 先读[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)：它把一步拆成方向与步长，用局部二次模型说明步长为何要与曲率匹配，并给出精确线搜索、Armijo 回溯与 Wolfe 与 Goldstein 准则。
2. 再读[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)：它先定义 $L$-光滑与 $m$-强凸、证明二次上界，再给出凸情形的定理 3.1 与强凸情形的定理 4.1，最后一节解释条件数。
3. 最后读[结构性条件与非凸收敛](gradient-descent-nonconvex.md)：它先说明局部强凸性为何够用，再给出 PŁ 条件下的函数值线性收敛（定理 2.1）与规则性条件下的迭代点线性收敛（定理 3.1）；非凸时只有定理 5.1 的稳定点保证，鞍点由命题 5.1 处理。

只想要结论时，可按下面的清单检查假设：

- 目标凸且 $L$-光滑：用收敛页定理 3.1，速率为 $\mathcal O(1/k)$。
- 能验证 $m>0$ 的强凸性：用收敛页定理 4.1，速率由 $\kappa$ 决定。
- 不能强凸但能验证 PŁ 条件：用结构页定理 2.1，函数值线性收敛。
- 需要迭代点收敛：验证规则性条件后用结构页定理 3.1。
- 若以上都不成立，但 $f$ 仍 $L$-光滑且下方有界，则只剩结构页定理 5.1 的稳定点保证。

要看回溯法为何必然停下，见步长页命题 4.1；要比较步长与条件数，见步长页定理 2.1 与本页第 3 节。

## 6. 一个入口例题

!!! example "例 1（同一个二次函数上三页的结论）"
    设 $\boldsymbol{x}=(x,y)^{\top}$，$f(\boldsymbol{x})=\frac12(x^2+9y^2)$，$\boldsymbol{x}^0=(1,1)^{\top}$，$\boldsymbol{x}^*=\boldsymbol{0}$。
    
    1. 按[梯度下降的迭代格式与步长](gradient-descent-stepsize.md) 的定理 2.1，求二次目标上的最优常数步长与距离收缩因子。
    2. 按[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的定理 4.1，求 $m,L,\kappa$ 与平方距离的收缩因子，并算出 $\boldsymbol{x}^1$ 与 $f(\boldsymbol{x}^1)-f^*$。
    3. 该函数满足 PŁ 条件（$\mu=1$）与规则性条件。按[结构性条件与非凸收敛](gradient-descent-nonconvex.md) 的定理 2.1、定理 3.1，步长取 $1/L$ 时两种误差各以什么因子收缩？
    4. [结构性条件与非凸收敛](gradient-descent-nonconvex.md) 的定理 5.1 对非凸问题给出的保证，在这里又能说明什么？
    
??? note "解答"
    该二次目标的海瑟矩阵为 $Q=\operatorname{diag}(1,9)$，故 $m=1$、$L=9$、$\kappa=9$。
    
    **1.** 最优常数步长 $\eta=\frac{2}{m+L}=\frac{2}{10}=0.2$；距离收缩因子 $\frac{\kappa-1}{\kappa+1}=\frac{8}{10}=0.8$。
    
    **2.** 同样取 $\alpha=0.2$。收敛页定理 4.1 的因子为 $\left(\frac{8}{10}\right)^2=0.64$，这是平方距离的收缩因子。梯度 $\nabla f(1,1)=(1,9)^{\top}$，故
    
    $$\boldsymbol{x}^1=(1,1)^{\top}-0.2(1,9)^{\top}=(0.8,-0.8)^{\top},\qquad f(\boldsymbol{x}^1)=\frac12(0.64+9\cdot0.64)=3.2=0.64\,f(\boldsymbol{x}^0).$$
    
    再走一步得 $\boldsymbol{x}^2=(0.64,0.64)^{\top}$，$f(\boldsymbol{x}^2)=0.64^2\,f(\boldsymbol{x}^0)$，正好验证了平方距离按 $0.64$ 逐次收缩。
    
    **3.** 先验证条件：$\|\nabla f(\boldsymbol{x})\|_2^2=x^2+81y^2\ge x^2+9y^2=2(f(\boldsymbol{x})-f^*)$，故 PŁ 常数可取 $\mu=1$；再对 $Q$ 的任一特征值 $\lambda\in\{1,9\}$ 检验 $\lambda\ge\frac{\mu}{2}+\frac{\lambda^2}{2L}$ 均成立，故规则性条件也成立。取 $\alpha=1/L=1/9$ 时，PŁ 给出 $f(\boldsymbol{x}^k)-f^*\le(1-\mu/L)^k(f(\boldsymbol{x}^0)-f^*)=(8/9)^k\cdot5$，规则性给出 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le(8/9)^k\cdot2$。两者都慢于第 2 问的 $0.64$：结构页的这两个定理只使用 $L$ 与 $\mu$，不需要 $m$；不知道 $m$ 时步长只能取 $1/L$；该函数本身是强凸的，所以第 2 问在最优步长下的界更强。
    
    **4.** $f$ 光滑且下方有界，定理 5.1 给出 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\cdot5}{T+1}=\frac{90}{T+1}$；要让梯度范数不超过 $\varepsilon$ 需要 $\mathcal O(1/\varepsilon^2)$ 步。这只是稳定点保证，远弱于前几问的线性速率。
    
    四问依次用到三个主题页的结论：步长页给出最优步长，收敛页把步长与条件数变成速率，结构页说明没有强凸性时还剩下什么。对同一个函数，能用更强假设时得到的界也更强。
    
## 术语速查

| 术语 | 含义与出处 |
| :--- | :--- |
| 梯度下降法（gradient descent, GD） | 取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 的迭代，见本页定义 1.1 |
| 搜索方向（search direction） | 迭代格式中的 $\boldsymbol{d}^k$；满足 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$ 时是下降方向 |
| 步长（step size） | 迭代格式中的 $\alpha_k>0$，见本页定义 1.1 |
| 下降方向（descent direction） | 满足 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$ 的方向，见步长页定义 1.1 |
| 精确线搜索（exact line search） | 取 $\alpha_k=\arg\min_{\alpha>0}f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，见步长页定义 3.1 |
| Armijo 准则（Armijo condition） | 要求 $f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k$ 的步长条件，其中 $0<c_1<1$ |
| 回溯法（backtracking） | 按固定因子缩小步长直到满足 Armijo 准则，见步长页定义 4.1 |
| 二次上界（quadratic upper bound） | $L$-光滑导出的 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac L2\lVert\boldsymbol{y}-\boldsymbol{x}\rVert_2^2$，见收敛页引理 2.1 |
| $L$-光滑（$L$-smooth） | $\lVert\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\rVert_2\le L\lVert\boldsymbol{x}-\boldsymbol{y}\rVert_2$，见收敛页定义 1.1 |
| $m$-强凸（$m$-strongly convex） | $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac m2\lVert\boldsymbol{y}-\boldsymbol{x}\rVert_2^2$，见收敛页定义 1.2 |
| 条件数（condition number） | $\kappa=L/m$，衡量强凸问题各方向曲率差异，见收敛页第 5 节 |
| PŁ 条件 | $\lVert\nabla f(\boldsymbol{x})\rVert_2^2\ge2\mu(f(\boldsymbol{x})-f^*)$，见结构页定义 1.1 |
| 规则性条件（regularity condition） | $\langle\nabla f(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\frac\mu2\lVert\boldsymbol{x}-\boldsymbol{x}^*\rVert_2^2+\frac{1}{2L}\lVert\nabla f(\boldsymbol{x})\rVert_2^2$，见结构页定义 1.2 |
| $Q$-线性收敛（$Q$-linear convergence） | 相邻误差之比有固定上界；强凸行的因子是 $\left(\frac{\kappa-1}{\kappa+1}\right)^2$ |
| 次线性收敛（sublinear convergence） | 误差按 $1/k$ 等多项式速率下降；凸行的 $\mathcal O(1/k)$ 属于此类 |
| 稳定点（stationary point） | 满足 $\nabla f(\boldsymbol{x})=\boldsymbol{0}$ 的点；非凸情形只能保证近似稳定点 |
| 下方有界（bounded below） | 存在有限下界 $f^*=\inf f$；非凸行的假设之一 |
| 隐式正则（implicit regularization） | 从适当初值出发，梯度法自动收敛到最小范数解，见结构页第 4 节 |

## 小结

- 步长页只关心一步：步长必须与曲率匹配，回溯法保证步长合法，但函数值单调下降本身不保证收敛。
- 收敛页在凸与强凸假设下给出两条基准速率：$\mathcal O(1/k)$ 与 $Q$-线性；后者由 $\kappa$ 决定。
- 结构页把强凸性换成 PŁ 条件（函数值线性）与规则性条件（迭代点线性），都不要求 $f$ 凸。
- 非凸情形只能保证轨迹中出现近似稳定点；要保全局最优必须回到凸性或额外结构。
- 使用顺序是凸、强凸、PŁ 或规则性、非凸；假设越弱，步长与结论越保守。

## 相关页面

- 栏目索引：[最优化](index.md)
- 同组：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)、[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)、[结构性条件与非凸收敛](gradient-descent-nonconvex.md)
- 前置：[凸函数](convex-functions.md)、[最优性条件](optimality.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)、[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
- 对照与应用：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)、[牛顿法](newton.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)

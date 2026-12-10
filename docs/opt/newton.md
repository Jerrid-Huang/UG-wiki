# 牛顿法

无约束优化的一阶方法只看梯度，牛顿法（Newton method）则同时使用海瑟矩阵（Hessian）提供曲率信息：它在当前点构造二次模型，并以该模型的最小点作为下一步。本页从「梯度法为什么在病态问题上慢」出发展开命题 1.1，导出牛顿方程与经典牛顿法，证明局部 Q-二次收敛（定理 3.1），讨论步长取法、线搜索与非精确求解，最后把海瑟矩阵换成只由梯度差决定的近似矩阵，得到 BFGS 与 L-BFGS，并比较各类方法的每步代价与收敛速度。

!!! tip "前置与后续"
    前置：[最优性条件](optimality.md)（$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 与二阶充分条件）、[凸函数](convex-functions.md)（海瑟矩阵正定与二阶判别），以及多元微积分中的二阶 Taylor 展开；线搜索与步长的细节见[梯度下降法](gradient-descent.md)。后续：[梯度类方法与加速](gradient-accelerated.md)（一阶方法的加速与邻近算子）、[随机优化算法](sgd.md)（大规模数据下的一阶替代）与[方差缩减与前沿](variance-reduction.md)；解方程背景见[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)。

## 1. 梯度法的困难与二阶信息

考虑无约束问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，$f$ 二阶连续可微。梯度下降法给出的迭代是 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla f(\boldsymbol{x}_k)$：它沿一阶最速下降方向前进，**只用到一阶信息**。当 $\nabla^2f(\boldsymbol{x})$ 的条件数较大时，它的收敛速度比较缓慢（讲义 p.2–3）：等高线是狭长的椭球，负梯度方向与指向极小点的方向几乎正交，迭代点在「山谷」两侧来回折返。下面的命题把这个直觉变成可以计算的速率。

!!! abstract "命题 1.1（二次模型上梯度法的条件数依赖）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，特征值 $0<\lambda_1\le\cdots\le\lambda_n$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$，极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$，条件数 $\kappa=\lambda_n/\lambda_1$。取固定步长 $\alpha\in(0,2/\lambda_n)$ 的梯度下降从 $\boldsymbol{x}_0$ 出发，则 $\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$ 满足
    
    $$\boldsymbol{e}_{k+1}=(I-\alpha Q)\boldsymbol{e}_k,\qquad \|\boldsymbol{e}_k\|_2\le\Big(\max_{1\le i\le n}|1-\alpha\lambda_i|\Big)^k\|\boldsymbol{e}_0\|_2 .$$
    
    当取 $\alpha=2/(\lambda_1+\lambda_n)$ 时，最坏收缩率 $\max_i|1-\alpha\lambda_i|$ 取到最小值 $(\kappa-1)/(\kappa+1)$。

??? note "推导"
    **目标**：说明梯度下降的误差沿 $Q$ 的特征方向独立衰减，并求出使最坏收缩率最小的固定步长 $\alpha$ 与对应的收缩率。
    
    **已知**：$Q$ 对称正定、特征值 $0<\lambda_1\le\cdots\le\lambda_n$、$\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$、$\kappa=\lambda_n/\lambda_1$；实对称矩阵的谱定理（存在单位正交特征向量组）；$\alpha\in(0,2/\lambda_n)$；命题 1.1 的迭代 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha\nabla f(\boldsymbol{x}_k)$。
    
    **第一步（把梯度写成 $Q$ 乘误差，迭代就变成线性映射）**：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}=Q\boldsymbol{x}-Q\boldsymbol{x}^*=Q(\boldsymbol{x}-\boldsymbol{x}^*)$（把 $\boldsymbol{b}=-Q\boldsymbol{x}^*$ 代入算出），故 $\boldsymbol{e}_{k+1}=\boldsymbol{e}_k-\alpha Q\boldsymbol{e}_k=(I-\alpha Q)\boldsymbol{e}_k$：误差被一个与 $k$ 无关的矩阵反复作用。
    
    **第二步（沿特征方向展开：每个方向按自己的速率衰减）**：写 $\boldsymbol{e}_0=\sum_ic_i\boldsymbol{v}_i$（$c_i=\boldsymbol{v}_i^T\boldsymbol{e}_0$），由 $(I-\alpha Q)\boldsymbol{v}_i=(1-\alpha\lambda_i)\boldsymbol{v}_i$ 反复代入得 $\boldsymbol{e}_k=\sum_i(1-\alpha\lambda_i)^kc_i\boldsymbol{v}_i$；再用 $\{\boldsymbol{v}_i\}$ 单位正交把范数平方拆成各方向之和：
    
    $$\|\boldsymbol{e}_k\|_2^2=\sum_{i=1}^n(1-\alpha\lambda_i)^{2k}c_i^2\le\Big(\max_{1\le i\le n}|1-\alpha\lambda_i|\Big)^{2k}\sum_{i=1}^nc_i^2=\Big(\max_i|1-\alpha\lambda_i|\Big)^{2k}\|\boldsymbol{e}_0\|_2^2 .$$
    
    **第三步（收敛条件与最坏收缩率只由两个端点特征值决定）**：$|1-\alpha\lambda_i|<1$ 对一切 $i$ 成立 $\iff$ $-1<1-\alpha\lambda_i<1$ $\iff$ $0<\alpha\lambda_i<2$ 对一切 $i$；由 $\lambda_i\in[\lambda_1,\lambda_n]$，这等价于 $\alpha<2/\lambda_n$（$\alpha>0$ 已设，而 $\alpha\lambda_n<2$ 是最紧的上界）。又 $|1-\alpha\lambda|$ 关于 $\lambda$ 是凸函数，凸函数在区间上的最大值必在端点取到，故最坏收缩率为 $\rho(\alpha)=\max\{|1-\alpha\lambda_1|,\ |1-\alpha\lambda_n|\}$。
    
    **第四步（求最优 $\alpha$：两端点一降一升，交点即最小值）**：在 $\alpha\in\big(0,\frac{2}{\lambda_1+\lambda_n}\big]$ 上 $1-\alpha\lambda_1\ge0$、$1-\alpha\lambda_n\le0$，故 $|1-\alpha\lambda_1|=1-\alpha\lambda_1$ 关于 $\alpha$ 递减、$|1-\alpha\lambda_n|=\alpha\lambda_n-1$ 递增，$\rho$ 在两者相等处取极小，由 $1-\alpha\lambda_1=\alpha\lambda_n-1$ 解得 $\alpha=2/(\lambda_1+\lambda_n)$。若 $\alpha$ 更大，则 $\alpha\lambda_n-1>\frac{2\lambda_n}{\lambda_1+\lambda_n}-1=\frac{\lambda_n-\lambda_1}{\lambda_1+\lambda_n}$ 已超过该点的值。故 $\alpha^*=2/(\lambda_1+\lambda_n)$ 最优，此时
    
    $$\rho(\alpha^*)=1-\frac{2\lambda_1}{\lambda_1+\lambda_n}=\frac{\lambda_n-\lambda_1}{\lambda_1+\lambda_n}=\frac{\kappa-1}{\kappa+1}.$$
    
    **结论**：$\|\boldsymbol{e}_k\|_2\le\big(\frac{\kappa-1}{\kappa+1}\big)^k\|\boldsymbol{e}_0\|_2$；$\kappa=1$ 时一步收敛，$\kappa\gg1$ 时收缩率接近 $1$，要把误差压到 $\varepsilon$ 需要 $\mathcal{O}\big(\kappa\log(1/\varepsilon)\big)$ 步。$\square$

要摆脱条件数的影响，就得让迭代方向自带尺度：在 $\boldsymbol{x}_k$ 处用二次函数近似 $f$，把该二次函数的最小点当作下一步。这个二次模型对二次函数是精确的（故一步到位），对一般光滑函数是最好的局部二阶近似，这正是牛顿法不依赖坐标、迭代次数几乎与条件数无关的原因。

## 2. 经典牛顿法

把 $f$ 在 $\boldsymbol{x}_k$ 处作二阶 Taylor 展开（讲义 p.4）：$f(\boldsymbol{x}_k+\boldsymbol{d})=f(\boldsymbol{x}_k)+\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}+\frac12\boldsymbol{d}^T\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}+o(\|\boldsymbol{d}\|^2)$。忽略高阶项，把右端当作 $\boldsymbol{d}$ 的函数并极小化，就得到牛顿方程。

!!! abstract "定义 2.1（牛顿方程与经典牛顿法）"
    设 $f$ 二阶连续可微，$\nabla^2f(\boldsymbol{x}_k)$ 对称。称线性方程组
    
    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}=-\nabla f(\boldsymbol{x}_k)$$
    
    为**牛顿方程**（Newton equation）；其解 $\boldsymbol{d}_k$ 称为**牛顿方向**（Newton direction），当 $\nabla^2f(\boldsymbol{x}_k)$ 非奇异时存在且唯一。若海瑟矩阵非奇异，则迭代
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$$
    
    在 $\alpha_k\equiv1$ 时称为**经典牛顿法**（classical Newton method）；一般的 $\alpha_k>0$ 见第 4 节。

牛顿法最初并非为优化而设，而是为解一般非线性方程组 $F(\boldsymbol{x})=\boldsymbol{0}$，迭代为 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-J_F(\boldsymbol{x}_k)^{-1}F(\boldsymbol{x}_k)$；取 $F=\nabla f$ 即退化到经典牛顿法，此时 Jacobi 矩阵就是海瑟矩阵（讲义 p.5）。所以求凸问题的最小值，本质上是在解 $\nabla f(\boldsymbol{x})=\boldsymbol{0}$，两种视角的迭代完全一致。

!!! abstract "命题 2.1（正定二次函数上一步到达最优点）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$，$Q$ 对称正定。则从任意 $\boldsymbol{x}_0$ 出发，经典牛顿法第一步即得唯一极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$。

??? note "推导"
    **目标**：证明 $\boldsymbol{x}_1=\boldsymbol{x}^*$，即二次函数上牛顿方向直指极小点。
    
    **已知**：$f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$、$Q$ 对称正定（故可逆）、$\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$；定义 2.1 的牛顿方程 $\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$ 与经典牛顿法 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{d}_k$（即 $\alpha_k=1$）。
    
    **第一步（二次函数的梯度与海瑟都是常数）**：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}$、$\nabla^2f(\boldsymbol{x})=Q$ 都与 $\boldsymbol{x}$ 无关；又 $Q\boldsymbol{x}^*+\boldsymbol{b}=\boldsymbol{0}$，即 $\boldsymbol{x}^*$ 是驻点，而 $Q\succ0$ 使它成为唯一极小点（定理 1.1 的最优性条件）。
    
    **第二步（解牛顿方程）**：第一步给出 $Q\boldsymbol{d}_0=-(Q\boldsymbol{x}_0+\boldsymbol{b})$，$Q$ 可逆故解唯一：
    
    $$\boldsymbol{d}_0=-\boldsymbol{x}_0-Q^{-1}\boldsymbol{b}=\boldsymbol{x}^*-\boldsymbol{x}_0 .$$
    
    **第三步（一步迭代：$\boldsymbol{x}_0$ 被完全消掉）**：$\boldsymbol{x}_1=\boldsymbol{x}_0+\boldsymbol{d}_0=\boldsymbol{x}^*$，与初值 $\boldsymbol{x}_0$ 的取法无关。
    
    **结论**：正定二次函数上经典牛顿法第一步即到达唯一极小点。$\square$

!!! abstract "命题 2.2（仿射不变性，讲义 p.9）"
    设 $A\in\mathbb{R}^{n\times n}$ 可逆，$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$，并设两个点列沿途的海瑟矩阵都非奇异（否则牛顿方向无定义）。若 $\{\boldsymbol{x}_k\}$ 是 $f$ 的经典牛顿法点列，$\{\boldsymbol{y}_k\}$ 是 $\varphi$ 的经典牛顿法点列，且 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，则对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$。

??? note "证明"
    **要证**：对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$，即换基后牛顿点列只是被同一个 $A^{-1}$ 拉回去。
    
    **已知**：$A$ 可逆、$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$、$\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$；两个点列都由经典牛顿法（定义 2.1，$\alpha_k\equiv1$）产生，故各自的牛顿方向都存在（即默认 $\nabla^2f(\boldsymbol{x}_k)$ 与 $\nabla^2\varphi(\boldsymbol{y}_k)$ 非奇异，否则该步无定义）。
    
    **第一步（链式法则：$\varphi$ 的梯度与海瑟只是在 $f$ 的两边各夹一个 $A^T$ 与 $A$）**：$\nabla\varphi(\boldsymbol{y})=A^T\nabla f(A\boldsymbol{y})$、$\nabla^2\varphi(\boldsymbol{y})=A^T\nabla^2f(A\boldsymbol{y})A$；因 $A$ 可逆，$A^T\nabla^2f(A\boldsymbol{y})A$ 的非奇异性与 $\nabla^2f(A\boldsymbol{y})$ 的非奇异性等价，两步的可解性一致。
    
    **第二步（$\varphi$ 的牛顿方程左乘 $A^{-T}$ 就是 $f$ 的牛顿方程）**：设 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$，记 $\varphi$ 的牛顿方向为 $\boldsymbol{d}$，则 $A^T\nabla^2f(\boldsymbol{x}_k)A\boldsymbol{d}=-A^T\nabla f(\boldsymbol{x}_k)$；左乘可逆矩阵 $A^{-T}$ 得 $\nabla^2f(\boldsymbol{x}_k)(A\boldsymbol{d})=-\nabla f(\boldsymbol{x}_k)$，与 $f$ 的牛顿方程比较即知 $A\boldsymbol{d}$ 就是 $f$ 的牛顿方向，即 $A\boldsymbol{d}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$，故 $\boldsymbol{d}=A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)$。
    
    **第三步（归纳：一步保持「拉回」关系）**：$\boldsymbol{y}_{k+1}=\boldsymbol{y}_k+\boldsymbol{d}=A^{-1}\boldsymbol{x}_k+A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)=A^{-1}\boldsymbol{x}_{k+1}$；结合初值 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，归纳得对一切 $k\ge0$ 成立。
    
    **结论**：$\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$ 对一切 $k\ge0$ 成立，故牛顿法的迭代次数与收敛速度不随坐标变换而变。$\square$

仿射不变性的含义是：把变量换一组基，牛顿法的点列只是被同一个 $A^{-1}$ 拉回去，迭代次数与收敛速度都不变；梯度法没有这个性质，它的快慢依赖坐标系的选择（命题 1.1 中的 $\kappa$ 就是这种依赖的度量）。不过牛顿法只是**局部**方法：初始点离最优解太远时可能不收敛，讲义 p.6 的例子（见例 1）中迭代点在 $0$ 与 $1$ 之间无限循环。

## 3. 局部收敛性分析

牛顿法收敛得非常快，但实际使用中有三处限制（讲义 p.11）：初始点 $\boldsymbol{x}_0$ 必须离最优解充分近；$\nabla^2f(\boldsymbol{x}^*)$ 需要正定，半正定时可能退化为 Q-线性收敛；海瑟矩阵条件数较高时，对初值的要求更苛刻。第一条限制的来源正是下面的局部定理。

!!! abstract "定理 3.1（经典牛顿法的局部 Q-二次收敛，讲义 p.12–15）"
    设 $f$ 二阶连续可微，存在 $\boldsymbol{x}^*$ 的邻域 $N_\delta(\boldsymbol{x}^*)$ 与常数 $L>0$，使 $\|\nabla^2f(\boldsymbol{x})-\nabla^2f(\boldsymbol{y})\|\le L\|\boldsymbol{x}-\boldsymbol{y}\|$ 对一切 $\boldsymbol{x},\boldsymbol{y}\in N_\delta(\boldsymbol{x}^*)$ 成立。若 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 且 $\nabla^2f(\boldsymbol{x}^*)\succ0$，则当 $\boldsymbol{x}_0$ 离 $\boldsymbol{x}^*$ 足够近时，经典牛顿法的点列 $\{\boldsymbol{x}_k\}$ 收敛到 $\boldsymbol{x}^*$，并且
    
    1. $\{\boldsymbol{x}_k\}$ Q-二次收敛到 $\boldsymbol{x}^*$，具体地 $\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^*\|\le L\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|\,\|\boldsymbol{x}_k-\boldsymbol{x}^*\|^2$；
    2. $\{\|\nabla f(\boldsymbol{x}_k)\|\}$ Q-二次收敛到 $0$，具体地 $\|\nabla f(\boldsymbol{x}_{k+1})\|\le 2L\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|^2\,\|\nabla f(\boldsymbol{x}_k)\|^2$。

??? note "证明"
    **要证**：存在 $\delta_0>0$，使 $\|\boldsymbol{x}_0-\boldsymbol{x}^*\|\le\delta_0$ 时迭代点列留在 $N_\delta(\boldsymbol{x}^*)$ 内、收敛到 $\boldsymbol{x}^*$，并给出两条二次型误差估计。
    
    **已知**：$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$、$\nabla^2f(\boldsymbol{x}^*)\succ0$、$\|\nabla^2f(\boldsymbol{x})-\nabla^2f(\boldsymbol{y})\|\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 在 $N_\delta(\boldsymbol{x}^*)$ 上成立；牛顿方向 $\boldsymbol{d}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 满足 $\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$（定义 2.1）；Newton–Leibniz 公式 $\nabla f(\boldsymbol{x}_k)-\nabla f(\boldsymbol{x}^*)=\int_0^1\nabla^2f(\boldsymbol{x}_k+t(\boldsymbol{x}^*-\boldsymbol{x}_k))\boldsymbol{e}_k\,dt$。
    
    **第一步（把误差递推写成「海瑟乘误差减梯度差」）**：记 $\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$。牛顿步减去 $\boldsymbol{x}^*$ 得 $\boldsymbol{e}_{k+1}=\boldsymbol{e}_k-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)=\nabla^2f(\boldsymbol{x}_k)^{-1}\big[\nabla^2f(\boldsymbol{x}_k)\boldsymbol{e}_k-(\nabla f(\boldsymbol{x}_k)-\nabla f(\boldsymbol{x}^*))\big]$（末步用了 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$）：牛顿步把梯度的一阶部分精确消掉，剩下的方括号正是第二步要估的量。
    
    **第二步（用 Lipschitz 条件把方括号估成 $\frac L2\|\boldsymbol{e}_k\|_2^2$）**：把积分形式的梯度差代入方括号得 $\int_0^1\big[\nabla^2f(\boldsymbol{x}_k)-\nabla^2f(\boldsymbol{x}_k+t(\boldsymbol{x}^*-\boldsymbol{x}_k))\big]\boldsymbol{e}_k\,dt$，两个海瑟矩阵对应的点相距 $t\|\boldsymbol{e}_k\|_2$（$t\in[0,1]$ 时积分路径留在 $N_\delta$ 内）；取范数并用 Lipschitz 条件：
    
    $$\Big\|\nabla^2f(\boldsymbol{x}_k)\boldsymbol{e}_k-\big(\nabla f(\boldsymbol{x}_k)-\nabla f(\boldsymbol{x}^*)\big)\Big\|_2\le\int_0^1Lt\|\boldsymbol{e}_k\|_2^2\,dt=\frac L2\|\boldsymbol{e}_k\|_2^2 .$$
    
    **第三步（逆矩阵在 $\boldsymbol{x}^*$ 附近一致有界，于是得到 $\|\boldsymbol{e}_{k+1}\|_2\le c\|\boldsymbol{e}_k\|_2^2$）**：写 $B=\nabla^2f(\boldsymbol{x}^*)$、$M=\|B^{-1}\|$。由 $\nabla^2f$ 在 $\boldsymbol{x}^*$ 连续，取 $r\le\delta$ 使 $\|\boldsymbol{x}-\boldsymbol{x}^*\|\le r$ 时 $\|\nabla^2f(\boldsymbol{x})-B\|\le\frac{1}{2M}$，记 $E=\nabla^2f(\boldsymbol{x})-B$；则 $\nabla^2f(\boldsymbol{x})^{-1}=(B+E)^{-1}=(I+B^{-1}E)^{-1}B^{-1}$，而 $\|B^{-1}E\|\le M\cdot\frac{1}{2M}=\frac12<1$ 给出 $\|(I+B^{-1}E)^{-1}\|\le\frac{1}{1-\|B^{-1}E\|}\le2$，即 $\|\nabla^2f(\boldsymbol{x})^{-1}\|\le2M$。取 $c=LM$、$\delta_0=\min\{\delta/3,\ r,\ (2c)^{-1}\}$，由前两步得 $\|\boldsymbol{e}_{k+1}\|_2\le2M\cdot\frac L2\|\boldsymbol{e}_k\|_2^2=c\|\boldsymbol{e}_k\|_2^2$。
    
    **第四步（归纳：$t_k=c\|\boldsymbol{e}_k\|_2$ 满足 $t_{k+1}\le t_k^2$，故 $t_k\le2^{-2^k}\to0$）**：由第三步 $t_{k+1}\le t_k^2$，且 $t_0=c\|\boldsymbol{e}_0\|_2\le c\delta_0\le\frac12$；于是归纳得 $t_k\le\frac12$（从而 $\|\boldsymbol{e}_k\|_2=t_k/c\le\delta_0$，点列留在 $N_\delta$ 内）与 $t_k\le(1/2)^{2^k}=2^{-2^k}$，点列收敛到 $\boldsymbol{x}^*$，第一条估计 $\|\boldsymbol{e}_{k+1}\|_2\le c\|\boldsymbol{e}_k\|_2^2$ 成立。
    
    **第五步（第二条：对 $\nabla f$ 本身做同样的积分估计）**：由牛顿方程与 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 得 $\nabla f(\boldsymbol{x}_{k+1})=\nabla f(\boldsymbol{x}_k)+\int_0^1\nabla^2f(\boldsymbol{x}_k+t\boldsymbol{d}_k)\boldsymbol{d}_k\,dt-\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=\int_0^1\big[\nabla^2f(\boldsymbol{x}_k+t\boldsymbol{d}_k)-\nabla^2f(\boldsymbol{x}_k)\big]\boldsymbol{d}_k\,dt$，故 $\|\nabla f(\boldsymbol{x}_{k+1})\|\le\frac L2\|\boldsymbol{d}_k\|_2^2$；又 $\|\boldsymbol{d}_k\|_2=\|\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)\|_2\le2M\|\nabla f(\boldsymbol{x}_k)\|_2$（$\delta_0\le\delta/3$ 保证积分路径也在 $N_\delta$ 内），代入得
    
    $$\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le\frac L2\cdot4M^2\|\nabla f(\boldsymbol{x}_k)\|_2^2=2L\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|^2\,\|\nabla f(\boldsymbol{x}_k)\|_2^2 .$$
    
    **结论**：$\boldsymbol{x}_k\to\boldsymbol{x}^*$ 且两种误差都按平方缩小（Q-二次收敛）；常数中的 $L$ 与 $\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|$ 决定允许的初值邻域大小。$\square$

两个结论出自同一个机制：牛顿步把 $\nabla f$ 的一阶偏差精确消掉，剩下的只是海瑟矩阵的变化率乘上二次小量，故误差每步「平方」。常数中的 $\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|$ 与 $L$ 决定了初值邻域的大小：条件数越大，允许的初值范围越小，这正是讲义 p.11 第三条限制的定量形式。

## 4. 阻尼牛顿、线搜索与非精确牛顿法

定理 3.1 是局部的。初始点较远时牛顿方向可能把迭代点抛到更差的位置，甚至像例 1 那样在两点间循环；而海瑟矩阵不正定时，牛顿方向甚至可能是上升方向。

!!! abstract "命题 4.1（牛顿方向的下降性）"
    设 $\nabla^2f(\boldsymbol{x}_k)$ 非奇异，$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)\ne\boldsymbol{0}$，$\boldsymbol{d}_k$ 为牛顿方向，则 $\boldsymbol{g}^T\boldsymbol{d}_k=-\boldsymbol{g}^T\nabla^2f(\boldsymbol{x}_k)^{-1}\boldsymbol{g}$。特别地，$\nabla^2f(\boldsymbol{x}_k)$ 正定时 $\boldsymbol{d}_k$ 必为下降方向；若 $\nabla^2f(\boldsymbol{x}_k)$ 有负特征值且 $\boldsymbol{g}$ 落在该负特征子空间内，则 $\boldsymbol{g}^T\boldsymbol{d}_k>0$，牛顿方向成为上升方向。

??? note "证明"
    **要证**：$\boldsymbol{g}^T\boldsymbol{d}_k=-\boldsymbol{g}^T\nabla^2f(\boldsymbol{x}_k)^{-1}\boldsymbol{g}$，并由此判断 $\boldsymbol{d}_k$ 何时是下降方向、何时是上升方向。
    
    **已知**：$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)\ne\boldsymbol{0}$、$Q:=\nabla^2f(\boldsymbol{x}_k)$ 非奇异且对称、牛顿方向 $\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$（定义 2.1）；实对称矩阵有正交特征分解 $Q=\sum_i\lambda_i\boldsymbol{v}_i\boldsymbol{v}_i^T$，故 $Q^{-1}=\sum_i\lambda_i^{-1}\boldsymbol{v}_i\boldsymbol{v}_i^T$。
    
    **第一步（沿特征基展开内积）**：写 $\boldsymbol{g}=\sum_ig_i\boldsymbol{v}_i$（$g_i=\boldsymbol{v}_i^T\boldsymbol{g}$），由 $\{\boldsymbol{v}_i\}$ 单位正交得 $\boldsymbol{g}^TQ^{-1}\boldsymbol{g}=\sum_i\lambda_i^{-1}g_i^2$；又 $\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$，故
    
    $$\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_{i=1}^n\frac{g_i^2}{\lambda_i}.$$
    
    **第二步（正定时每一项都非正，且至少一项严格为负 $\Rightarrow$ 下降）**：若一切 $\lambda_i>0$，则 $-\frac{g_i^2}{\lambda_i}\le0$；又 $\boldsymbol{g}\ne\boldsymbol{0}$ 保证某个 $g_i\ne0$，那一项严格为负，故 $\boldsymbol{g}^T\boldsymbol{d}_k<0$，即 $\boldsymbol{d}_k$ 是下降方向。
    
    **第三步（梯度落在负特征子空间时该项反号 $\Rightarrow$ 上升）**：若 $g_i=0$（$i\ne j$）而 $\lambda_j<0$，则求和式只剩 $-\frac{g_j^2}{\lambda_j}>0$，沿 $\boldsymbol{d}_k$ 走一小步目标函数上升，故此时牛顿方向不能配线搜索使用（须改用正定矩阵，见第 4 节末）。
    
    **结论**：$\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_ig_i^2/\lambda_i$：海瑟矩阵正定时牛顿方向下降，存在负特征值且梯度落在对应特征子空间时牛顿方向上升。$\square$

!!! abstract "定义 4.1（阻尼牛顿法）"
    设 $\nabla^2f(\boldsymbol{x}_k)$ 正定。取 $\boldsymbol{d}_k=-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$，由线搜索（如 Armijo 或 Wolfe 准则）确定 $\alpha_k\in(0,1]$，令
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k ,$$
    
    称为**阻尼牛顿法**（damped Newton method），$\alpha_k$ 称为**阻尼步长**；$\alpha_k\equiv1$ 时即经典牛顿法。

由命题 4.1，正定海瑟矩阵保证 $\boldsymbol{d}_k$ 下降，线搜索才有意义；离最优点远时线搜索自动取小步长以获得充分下降，靠近最优点时牛顿方向已使二阶模型取极小，$\alpha_k=1$ 会被接受，故局部二次收敛速度不受影响。海瑟矩阵不正定时常用 $\nabla^2f(\boldsymbol{x}_k)+\mu\boldsymbol{I}$（$\mu>0$ 足够大）替代它，讲义 p.27 引用的自适应二次正则化牛顿法正是这一路线。

维数很大时牛顿法还有两处困难（讲义 p.17）：海瑟矩阵本身的计算、存储不易，求逆或 Cholesky 分解的代价也很高。折中办法是不精确求解牛顿方程。

!!! abstract "定义 4.2（非精确牛顿法）"
    用迭代法（如共轭梯度法）近似求解牛顿方程，记残差为 $\boldsymbol{r}_k$，即所得 $\boldsymbol{d}_k$ 满足
    
    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)+\boldsymbol{r}_k ,$$
    
    并要求终止条件 $\|\boldsymbol{r}_k\|\le\eta_k\|\nabla f(\boldsymbol{x}_k)\|$。这样的迭代称为**非精确牛顿法**（inexact Newton method），$\{\eta_k\}$ 称为**强迫序列**（forcing sequence）。

!!! abstract "定理 4.1（非精确牛顿法的收敛速度，讲义 p.18）"
    设 $f$ 二阶连续可微，$\nabla^2f(\boldsymbol{x}^*)$ 正定。在非精确牛顿法中：
    
    1. 若存在 $t<1$ 使 $0<\eta_k<t$，且初值充分靠近 $\boldsymbol{x}^*$、迭代最终收敛到 $\boldsymbol{x}^*$，则 $\nabla f(\boldsymbol{x}_k)$ Q-线性收敛到 $\boldsymbol{0}$；
    2. 若 $\lim_{k\to\infty}\eta_k=0$，则 $\nabla f(\boldsymbol{x}_k)$ Q-超线性收敛到 $\boldsymbol{0}$；
    3. 若 (1) 或 (2) 成立，$\nabla^2f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续且 $\eta_k=\mathcal{O}\big(\|\nabla f(\boldsymbol{x}_k)\|\big)$，则 $\nabla f(\boldsymbol{x}_k)$ Q-二次收敛到 $\boldsymbol{0}$。

$\eta_k$ 是一步线性求解允许的相对误差：它越小，牛顿方程的近似解越接近真解，收敛阶越高；(3) 中 $\eta_k$ 与梯度同阶，意味着靠近最优解时求解精度必须同步提高。实际实现常取 $\eta_k=\min\big(0.5,\sqrt{\|\nabla f(\boldsymbol{x}_k)\|}\big)$。与此配套的**线搜索 Newton–CG 法**用共轭梯度（见 [Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)）求解牛顿方程：每步只需海瑟矩阵—向量积 $\boldsymbol{p}_j^T\boldsymbol{B}_k\boldsymbol{p}_j$，无需求出或存储 $\nabla^2f$，故可做成 Hessian-free 方法；CG 迭代中若检测到 $\boldsymbol{p}_j^T\boldsymbol{B}_k\boldsymbol{p}_j\le0$（负曲率），就提前停机并返回 $\boldsymbol{z}_j$（$j=0$ 时退回 $-\nabla f(\boldsymbol{x}_k)$），再由线搜索定步长（讲义 p.19–20）。

## 5. 拟牛顿条件与 BFGS

把 $\nabla^2f(\boldsymbol{x}_k)$ 换成只由梯度信息构造的近似矩阵 $\boldsymbol{B}_k$（或直接近似其逆 $\boldsymbol{H}_k=\boldsymbol{B}_k^{-1}$），就得到**拟牛顿法**（quasi-Newton method）的框架：$\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$，$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k$，再用新的信息更新 $\boldsymbol{B}_k$ 或 $\boldsymbol{H}_k$。更新公式必须满足的首要条件，是让近似矩阵沿 $\boldsymbol{s}_k$ 方向与真实海瑟矩阵作用相同（讲义 p.29）。

!!! abstract "命题 5.1（割线方程）"
    设 $f$ 二阶连续可微，$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 为**点差**，$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ 为**梯度差**。若要求近似海瑟矩阵 $\boldsymbol{B}_{k+1}$ 在 $\boldsymbol{s}_k$ 上与 $\nabla^2f$ 的一阶行为一致（略去 $\mathcal{O}(\|\boldsymbol{s}_k\|^2)$ 的余项），则它应满足
    
    $$\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k ,$$
    
    等价地，其逆近似 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$ 满足 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。这两个方程都称为**割线方程**（secant equation）。

??? note "推导"
    **目标**：从 $\nabla f$ 的一阶 Taylor 近似推出割线方程 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$ 及其逆形式 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。
    
    **已知**：$f$ 二阶连续可微；$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 为点差、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ 为梯度差；$\boldsymbol{B}_{k+1}$ 要求在 $\boldsymbol{s}_k$ 上与 $\nabla^2f$ 的一阶行为一致（略去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 的余项）。
    
    **第一步（在 $\boldsymbol{x}_{k+1}$ 处展开 $\nabla f$）**：这一步把「近似海瑟该满足什么」翻译成 $\nabla f$ 的差商：$\nabla f(\boldsymbol{x})=\nabla f(\boldsymbol{x}_{k+1})+\nabla^2f(\boldsymbol{x}_{k+1})(\boldsymbol{x}-\boldsymbol{x}_{k+1})+\mathcal{O}(\|\boldsymbol{x}-\boldsymbol{x}_{k+1}\|_2^2)$。
    
    **第二步（取 $\boldsymbol{x}=\boldsymbol{x}_k$，注意 $\boldsymbol{x}_k-\boldsymbol{x}_{k+1}=-\boldsymbol{s}_k$）**：代入上式、移项并把 $\boldsymbol{s}_k$ 提到前面：
    
    $$\nabla^2f(\boldsymbol{x}_{k+1})\boldsymbol{s}_k+\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)=\boldsymbol{y}_k .$$
    
    **第三步（略去余项：要求 $\boldsymbol{B}_{k+1}$ 沿 $\boldsymbol{s}_k$ 的作用与海瑟矩阵相同）**：略去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 得 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$；若 $\boldsymbol{B}_{k+1}$ 可逆，两端左乘 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$ 得 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{B}_{k+1}^{-1}\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{s}_k$。
    
    **结论**：割线方程 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$（等价地 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$）是所有拟牛顿法共同的约束，不同公式的区别只在于「在满足割线方程的矩阵中如何挑选」。$\square$

!!! abstract "定义 5.1（曲率条件）"
    若拟牛顿法的点差与梯度差满足 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 对一切 $k$ 成立，则称迭代满足**曲率条件**（curvature condition）。它是 $\boldsymbol{B}_{k+1}$ 正定的必要条件：由割线方程 $\boldsymbol{s}_k^T\boldsymbol{y}_k=\boldsymbol{s}_k^T\boldsymbol{B}_{k+1}\boldsymbol{s}_k$，$\boldsymbol{B}_{k+1}$ 正定时该式自动成立（讲义 p.30）。

!!! abstract "命题 5.2（Wolfe 线搜索保证曲率条件）"
    设步长 $\alpha_k$ 满足 Wolfe 准则 $\nabla f(\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k)^T\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$，其中 $c_2\in(0,1)$，且 $\boldsymbol{d}_k$ 是下降方向。则 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$。

??? note "推导"
    **目标**：由 Wolfe 准则推出 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$，即线搜索自动提供曲率条件。
    
    **已知**：$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k=\alpha_k\boldsymbol{d}_k$（$\alpha_k>0$）、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$；Wolfe 准则 $\nabla f(\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k)^T\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$（$c_2\in(0,1)$）；$\boldsymbol{d}_k$ 是下降方向，即 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k<0$。
    
    **第一步（把 Wolfe 不等式两端乘 $\alpha_k>0$，再把 $\boldsymbol{d}_k$ 换成 $\boldsymbol{s}_k$）**：乘正数不改变不等号方向；由 $\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k=\boldsymbol{x}_{k+1}$ 与 $\alpha_k\boldsymbol{d}_k=\boldsymbol{s}_k$，每个 $\boldsymbol{d}_k$ 都换成 $\boldsymbol{s}_k$，得 $\nabla f(\boldsymbol{x}_{k+1})^T\boldsymbol{s}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k$。
    
    **第二步（两端同减 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k$，左端就是 $\boldsymbol{y}_k^T\boldsymbol{s}_k$）**：$\nabla f(\boldsymbol{x}_{k+1})^T\boldsymbol{s}_k-\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k=\big(\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)\big)^T\boldsymbol{s}_k=\boldsymbol{y}_k^T\boldsymbol{s}_k$，故
    
    $$\boldsymbol{y}_k^T\boldsymbol{s}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k .$$
    
    **第三步（右端是两个负数之积）**：$c_2-1<0$，而 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k=\alpha_k\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k<0$（下降方向乘正数），故右端严格大于 $0$，即 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$。
    
    **结论**：$\boldsymbol{s}_k^T\boldsymbol{y}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k>0$，配合正定的初始矩阵即可望保持拟牛顿矩阵正定。$\square$

最朴素的更新是秩一修正（SR1 公式）$\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+a\boldsymbol{u}\boldsymbol{u}^T$：代入割线方程得 $a(\boldsymbol{u}^T\boldsymbol{s}_k)\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$，取 $\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$、$a=1/(\boldsymbol{u}^T\boldsymbol{s}_k)$ 即可。但 $\boldsymbol{u}^T\boldsymbol{s}_k$ 的符号无法控制，即使 $\boldsymbol{B}_k$ 正定、曲率条件成立，更新后的 $\boldsymbol{B}_{k+1}$ 仍可能不正定，故实际算法很少单独使用 SR1（讲义 p.32–35），主流做法是秩二修正。

!!! abstract "定义 5.2（BFGS 公式）"
    设曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 成立。称
    
    $$\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+\frac{\boldsymbol{y}_k\boldsymbol{y}_k^T}{\boldsymbol{y}_k^T\boldsymbol{s}_k}-\frac{\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^T\boldsymbol{B}_k}{\boldsymbol{s}_k^T\boldsymbol{B}_k\boldsymbol{s}_k}$$
    
    为 **BFGS 公式**（Broyden–Fletcher–Goldfarb–Shanno），它是对 $\boldsymbol{B}_k$ 的秩二修正；记 $\rho_k=1/(\boldsymbol{y}_k^T\boldsymbol{s}_k)$、$\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T$，由 Sherman–Morrison–Woodbury 公式可得逆矩阵形式
    
    $$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T .$$
    
    与之对偶的是 DFP 公式（对 $\boldsymbol{H}_k$ 作秩二修正）；Powell 在二次函数上的试验表明 DFP 所需迭代步数可比 BFGS 多数十倍，故实践中几乎总用 BFGS（讲义 p.41–45）。

!!! abstract "命题 5.3（BFGS 更新保持正定性，讲义 p.39）"
    设 $\boldsymbol{B}_k$（等价地 $\boldsymbol{H}_k$）正定，且曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 成立，则按 BFGS 公式更新得到的 $\boldsymbol{B}_{k+1}$ 与 $\boldsymbol{H}_{k+1}$ 都正定。

??? note "证明"
    **要证**：$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T$ 正定，从而 $\boldsymbol{B}_{k+1}$ 也正定。
    
    **已知**：$\boldsymbol{B}_k$（等价地 $\boldsymbol{H}_k$）正定、曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$、定义 5.2 的 $\rho_k=1/(\boldsymbol{y}_k^T\boldsymbol{s}_k)$ 与 $\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T$，以及 Sherman–Morrison–Woodbury 给出的 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$。
    
    **第一步（$\rho_k>0$：曲率条件保证第二个二次型非负）**：由 $\boldsymbol{y}_k^T\boldsymbol{s}_k=\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 得 $\rho_k>0$，故 $\rho_k(\boldsymbol{s}_k^T\boldsymbol{w})^2\ge0$ 对任意 $\boldsymbol{w}$ 成立，这是第三步「两项都为零」推理的基础。
    
    **第二步（把二次型拆开，说明它非负）**：注意 $\boldsymbol{w}^T\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T\boldsymbol{w}=(\boldsymbol{V}_k^T\boldsymbol{w})^T\boldsymbol{H}_k(\boldsymbol{V}_k^T\boldsymbol{w})$，故
    
    $$\boldsymbol{w}^T\boldsymbol{H}_{k+1}\boldsymbol{w}=(\boldsymbol{V}_k^T\boldsymbol{w})^T\boldsymbol{H}_k(\boldsymbol{V}_k^T\boldsymbol{w})+\rho_k(\boldsymbol{s}_k^T\boldsymbol{w})^2\ge0 .$$
    
    **第三步（若为零则两项为零，导出 $\boldsymbol{w}=\boldsymbol{0}$ 的矛盾）**：第二项为零给出 $\boldsymbol{s}_k^T\boldsymbol{w}=0$，于是 $\boldsymbol{V}_k^T\boldsymbol{w}=\boldsymbol{w}-\rho_k\boldsymbol{y}_k(\boldsymbol{s}_k^T\boldsymbol{w})=\boldsymbol{w}$，代回第一项得 $\boldsymbol{w}^T\boldsymbol{H}_k\boldsymbol{w}=0$；而 $\boldsymbol{H}_k$ 正定、$\boldsymbol{w}\ne\boldsymbol{0}$，矛盾。故 $\boldsymbol{H}_{k+1}\succ0$，其逆 $\boldsymbol{B}_{k+1}=\boldsymbol{H}_{k+1}^{-1}$ 亦正定。
    
    **结论**：BFGS 更新在曲率条件下保持 $\boldsymbol{B}$ 与 $\boldsymbol{H}$ 正定，故配 Wolfe 线搜索时每步方向都是下降方向。$\square$

由命题 5.2 与命题 5.3，BFGS 配 Wolfe 线搜索能始终保持拟牛顿矩阵正定，因而方向总是下降的——这正是它实用的原因。BFGS 还有一个变分解释：$\boldsymbol{H}_{k+1}$ 是问题 $\min_{\boldsymbol{H}}\|\boldsymbol{H}-\boldsymbol{H}_k\|_W$（约束 $\boldsymbol{H}=\boldsymbol{H}^T$、$\boldsymbol{H}\boldsymbol{y}_k=\boldsymbol{s}_k$）的解，其中 $\|\boldsymbol{H}\|_W=\|W^{1/2}HW^{1/2}\|_F$ 且 $W$ 满足 $W\boldsymbol{s}_k=\boldsymbol{y}_k$（讲义 p.40）：在所有满足割线方程的对称矩阵中取离 $\boldsymbol{H}_k$ 最近的一个，加权范数的选择使该公式同样具有仿射不变性。

## 6. 收敛速度、L-BFGS 与梯度法的对比

拟牛顿法只用海瑟矩阵的近似，因此速度上低一档。讲义 p.47–49 的结论如下：

!!! abstract "定理 6.1（BFGS 的收敛性，讲义 p.47–49）"
    设 $f$ 二阶连续可微，下水平集 $L=\{\boldsymbol{x}:f(\boldsymbol{x})\le f(\boldsymbol{x}_0)\}$ 凸，且存在 $m,M>0$ 使 $m\|\boldsymbol{z}\|^2\le\boldsymbol{z}^T\nabla^2f(\boldsymbol{x})\boldsymbol{z}\le M\|\boldsymbol{z}\|^2$ 对一切 $\boldsymbol{x}\in L$、$\boldsymbol{z}\in\mathbb{R}^n$ 成立。若初始矩阵 $\boldsymbol{B}_0$ 对称正定，则 BFGS 格式结合 Wolfe 线搜索的拟牛顿算法全局收敛到 $f$ 的极小点 $\boldsymbol{x}^*$。进一步，若点列 $\{\boldsymbol{x}_k\}$ 收敛到 $\boldsymbol{x}^*$ 且 $\nabla^2f(\boldsymbol{x}^*)$ 对称正定，则存在 $0\le c<1$ 与 $K$ 使 $f(\boldsymbol{x}_{k+1})-f(\boldsymbol{x}^*)\le c^{k-K+1}\big(f(\boldsymbol{x}_K)-f(\boldsymbol{x}^*)\big)$，即 Q-线性收敛；若再要求 $\nabla^2f$ 在 $\boldsymbol{x}^*$ 处 Lipschitz 连续，则 $\lim_{k\to\infty}\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^*\|/\|\boldsymbol{x}_k-\boldsymbol{x}^*\|=0$，即 Q-超线性收敛。

拟牛顿类算法只用了海瑟矩阵的近似，很难达到二阶收敛速度，最多是 Q-超线性；但更新近似矩阵的代价远小于计算海瑟矩阵，所以在大规模问题上总开销可能远小于牛顿法（讲义 p.49–50）。BFGS 的主要瓶颈是存储 $n\times n$ 的矩阵，于是有了有限内存版本。

!!! abstract "定义 6.1（L-BFGS 方法，讲义 p.52–53）"
    只保留最近 $m$ 组点差与梯度差。利用定义 5.2 的紧凑形式
    
    $$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T ,\qquad \rho_k=\frac{1}{\boldsymbol{y}_k^T\boldsymbol{s}_k},\quad \boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T ,$$
    
    $\boldsymbol{H}_k$ 完全由 $\{ (\boldsymbol{s}_i,\boldsymbol{y}_i)\}_{i=k-m}^{k-1}$ 与一个初始矩阵 $\boldsymbol{H}^{(0)}$ 递推确定。不形成 $\boldsymbol{H}_k$、而用这 $m$ 组数据递推计算 $\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$（双循环递推，two-loop recursion）的算法称为 **L-BFGS**（limited-memory BFGS），存储量为 $\mathcal{O}(mn)$，每步计算量为 $\mathcal{O}(mn)$；每步之后删去最旧的 $(\boldsymbol{s}_{k-m},\boldsymbol{y}_{k-m})$、存入新的 $(\boldsymbol{s}_k,\boldsymbol{y}_k)$。

最后把三类方法放在一起对比（讲义 p.2、p.11、p.17、p.49–50）。**梯度法**每步只需 $\mathcal{O}(n)$ 次运算、存储 $\mathcal{O}(n)$，但收敛是 Q-线性的，速率由条件数决定（命题 1.1），病态问题上步数可达 $\mathcal{O}(\kappa)$ 量级。**经典牛顿法**每步要形成海瑟矩阵并解一个 $n$ 阶线性方程组，代价 $\mathcal{O}(n^3)$，换来局部 Q-二次收敛，迭代次数与条件数几乎无关，却要求初值足够近、海瑟矩阵正定。**BFGS / L-BFGS** 介于两者之间：每步 $\mathcal{O}(n^2)$（L-BFGS 为 $\mathcal{O}(mn)$），收敛 Q-超线性。讲义 p.50 的算例很能说明问题：极小化 $c^T\boldsymbol{x}-\sum_{i=1}^{500}\ln(b_i-\boldsymbol{a}_i^T\boldsymbol{x})$（$n=100$）时，BFGS 的迭代次数多于牛顿法，但每步只需 $\mathcal{O}(n^2)$，故达到同样精度所需的总时间反而可能更少。

## 例题

!!! example "例 1（初始点太远：牛顿法不收敛，讲义 p.6）"
    用牛顿法求 $F(x)=x^3-2x+2=0$ 的根，即 $x_{k+1}=x_k-F(x_k)/F'(x_k)$，其中 $F'(x)=3x^2-2$。分别取 $x_0=1$ 与 $x_0=-3$，比较迭代点的走向。

??? note "解答"
    从 $x_0=1$ 出发：$F(1)=1$、$F'(1)=1$，故 $x_1=1-1/1=0$；又 $F(0)=2$、$F'(0)=-2$，故 $x_2=0-2/(-2)=1$。此后 $x_3=0$、$x_4=1$，迭代点被困在 $0$ 与 $1$ 之间，不收敛。
    
    从 $x_0=-3$ 出发：$F(-3)=-19$、$F'(-3)=25$，得 $x_1=-3+19/25=-2.24$，继续迭代依次为 $-1.875371$、$-1.776556$、$-1.769330$，收敛到 $x^*\approx-1.769292$。前几步误差 $0.47$、$0.11$、$0.007$、$3.8\times10^{-5}$，可见靠近根时误差按平方缩小。同一个函数、同一套公式，只因初值不同而一个收敛一个循环：牛顿法必须与「先把初值拉进收敛域」的手段（线搜索、先跑几步梯度法）配合使用。

!!! example "例 2（逻辑回归的梯度与海瑟矩阵，讲义 p.22–24）"
    二分类逻辑回归的目标函数为 $\ell(\boldsymbol{x})=\frac1m\sum_{i=1}^m\ln\big(1+\exp(-b_i\boldsymbol{a}_i^T\boldsymbol{x})\big)+\lambda\|\boldsymbol{x}\|_2^2$。取 $m=1$、$\boldsymbol{a}_1=(1,2)^T$、$b_1=1$、$\lambda=0.1$，求 $\nabla\ell(\boldsymbol{0})$ 与 $\nabla^2\ell(\boldsymbol{0})$，并写出从 $\boldsymbol{0}$ 出发的牛顿方向。

??? note "解答"
    记 $p_i(\boldsymbol{x})=1/\big(1+\exp(-b_i\boldsymbol{a}_i^T\boldsymbol{x})\big)$，求导得 $\nabla\ell(\boldsymbol{x})=-\frac1m\sum_i(1-p_i)\boldsymbol{a}_i+2\lambda\boldsymbol{x}$ 与 $\nabla^2\ell(\boldsymbol{x})=\frac1m\sum_ip_i(1-p_i)\boldsymbol{a}_i\boldsymbol{a}_i^T+2\lambda\boldsymbol{I}$（讲义 p.22–23）。在 $\boldsymbol{x}=\boldsymbol{0}$ 处 $\boldsymbol{a}_1^T\boldsymbol{x}=0$，故 $p_1=1/2$，
    
    $$\nabla\ell(\boldsymbol{0})=-\frac12(1,2)^T,\qquad \nabla^2\ell(\boldsymbol{0})=\frac14\begin{pmatrix}1&2\\2&4\end{pmatrix}+0.2\boldsymbol{I}=\begin{pmatrix}0.45&0.5\\0.5&1.2\end{pmatrix}.$$
    
    $2\lambda=0.2>0$ 使海瑟矩阵正定（若 $\lambda=0$，它只是秩一矩阵，牛顿方程无唯一解，这正是逻辑回归必须加正则项的原因之一）。解牛顿方程得
    
    $$\boldsymbol{d}_0=-\nabla^2\ell(\boldsymbol{0})^{-1}\nabla\ell(\boldsymbol{0})=\Big(\frac{10}{29},\frac{20}{29}\Big)^T\approx(0.345,0.690)^T .$$
    
    由于目标函数只通过 $\boldsymbol{a}_1^T\boldsymbol{x}$ 与 $\|\boldsymbol{x}\|^2$ 依赖 $\boldsymbol{x}$，最优点必平行于 $\boldsymbol{a}_1=(1,2)^T$，故 $\boldsymbol{d}_0$ 与 $\boldsymbol{x}^*$ 同向：一次牛顿步就把方向定准。真实数据上 $m$ 可达 $10^5$ 量级，不会显式形成 $m\times m$ 的权重矩阵，而是用 $\nabla^2\ell(\boldsymbol{x})$ 与向量的乘积做 Newton–CG，这就是讲义 p.25–26 数值实验的做法。

!!! example "例 3（一次 BFGS 更新）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}$，$Q=\operatorname{diag}(1,2)$，$\boldsymbol{x}_0=(1,1)^T$，$\boldsymbol{B}_0=\boldsymbol{I}$，第一步用精确线搜索。求 $\boldsymbol{s}_0$、$\boldsymbol{y}_0$ 与更新后的 $\boldsymbol{B}_1$，并验证割线方程。

??? note "解答"
    $\nabla f(\boldsymbol{x}_0)=Q\boldsymbol{x}_0=(1,2)^T$，$\boldsymbol{d}_0=-\nabla f(\boldsymbol{x}_0)=-(1,2)^T$。精确线搜索步长为 $-\frac{\nabla f^T\boldsymbol{d}_0}{\boldsymbol{d}_0^TQ\boldsymbol{d}_0}=\frac{5}{9}$，故 $\boldsymbol{x}_1=\big(\frac49,-\frac19\big)^T$，从而
    
    $$\boldsymbol{s}_0=\boldsymbol{x}_1-\boldsymbol{x}_0=\Big(-\frac59,-\frac{10}9\Big)^T,\qquad \boldsymbol{y}_0=Q\boldsymbol{s}_0=\Big(-\frac59,-\frac{20}9\Big)^T .$$
    
    此时 $\boldsymbol{y}_0^T\boldsymbol{s}_0=\frac{25}9>0$、$\boldsymbol{s}_0^T\boldsymbol{B}_0\boldsymbol{s}_0=\frac{125}{81}$，代入定义 5.2 的公式得
    
    $$\boldsymbol{B}_1=\frac1{45}\begin{pmatrix}41&2\\2&89\end{pmatrix},\qquad \boldsymbol{B}_1\boldsymbol{s}_0=\frac1{45}\Big(-\frac{225}9,-\frac{900}9\Big)^T=\Big(-\frac59,-\frac{20}9\Big)^T=\boldsymbol{y}_0 ,$$
    
    割线方程成立；再用 $\boldsymbol{B}_1$ 作方向、精确线搜索走一步，即得 $\boldsymbol{x}_2=(0,0)^T$。对 $n$ 元正定二次函数，BFGS 配精确线搜索至多 $n$ 步终止，本例 $n=2$ 恰好两步。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}$，$Q=\operatorname{diag}(1,100)$。由命题 1.1 求梯度法最优固定步长的最坏收缩率，并估计把误差降低 $10^6$ 倍所需的步数；若改用经典牛顿法需要几步？
2. 设 $\nabla^2f(\boldsymbol{x}_k)$ 正定，$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)$。证明 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k\le-\|\boldsymbol{g}\|^2/\lambda_{\max}$ 且 $\|\boldsymbol{d}_k\|\le\|\boldsymbol{g}\|/\lambda_{\min}$，并据此说明条件数很大时牛顿步虽下降却可能很长。
3. 证明：对一维问题，BFGS 公式退化为 $\boldsymbol{B}_{k+1}=\boldsymbol{y}_k/\boldsymbol{s}_k$（梯度差商），并说明它在二次函数上一步即得精确的二阶导数。
4. 设 $f(\boldsymbol{x})=x_1^2-x_2^2$，$\boldsymbol{x}_k=(0,1)^T$。求牛顿方向 $\boldsymbol{d}_k$ 与 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$，说明牛顿方向不是下降方向，并指出这对应命题 4.1 的哪一条。

??? note "习题答案"
    **1.** $\kappa=100$，收缩率 $(\kappa-1)/(\kappa+1)=99/101\approx0.9802$。由 $0.9802^k\le10^{-6}$ 得 $k\ge\ln10^6/\ln(101/99)\approx691$ 步。经典牛顿法对正定二次函数一步到达最优点（命题 2.1）。
    
    **2.** 由命题 4.1 的谱分解 $\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_ig_i^2/\lambda_i$，而 $\lambda_i\le\lambda_{\max}$，故每项满足 $-g_i^2/\lambda_i\le-g_i^2/\lambda_{\max}$，求和得第一式。又 $\|\boldsymbol{d}_k\|=\|Q^{-1}\boldsymbol{g}\|\le\lambda_{\max}(Q^{-1})\|\boldsymbol{g}\|=\|\boldsymbol{g}\|/\lambda_{\min}$。条件数大时 $\lambda_{\min}$ 很小，步长可以远大于 $\|\boldsymbol{x}_k-\boldsymbol{x}^*\|$，一步就可能越过极小点，故需要阻尼牛顿（定义 4.1）。
    
    **3.** 一维时 $\boldsymbol{y}_k\boldsymbol{y}_k^T/(\boldsymbol{y}_k^T\boldsymbol{s}_k)=y_k^2/(s_ky_k)=y_k/s_k$，而 $\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^T\boldsymbol{B}_k/(\boldsymbol{s}_k^T\boldsymbol{B}_k\boldsymbol{s}_k)=B_k^2s_k^2/(B_ks_k^2)=B_k$，故 $B_{k+1}=B_k+y_k/s_k-B_k=y_k/s_k$。对 $f(x)=\frac12ax^2+bx$ 有 $y_k=a(x_{k+1}-x_k)=as_k$，故 $B_1=a$，一步即得精确二阶导数。
    
    **4.** $\nabla f(\boldsymbol{x})=(2x_1,-2x_2)^T$，在 $(0,1)^T$ 处为 $(0,-2)^T$；$\nabla^2f=\operatorname{diag}(2,-2)$，解 $\operatorname{diag}(2,-2)\boldsymbol{d}=(0,2)^T$ 得 $\boldsymbol{d}_k=(0,-1)^T$，故 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k=0\cdot0+(-2)\cdot(-1)=2>0$，是上升方向。负特征值 $-2$ 对应特征向量 $(0,1)$，而梯度 $(0,-2)$ 正落在该负特征子空间内，对应命题 4.1 的最后一条。

## 相关页面

- 先修：[最优性条件](optimality.md)、[凸函数](convex-functions.md)
- 一阶方法：[梯度下降法](gradient-descent.md)、[梯度类方法与加速](gradient-accelerated.md)
- 线性代数工具：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../math/numerical-linear-algebra/gauss-lu.md)
- 解方程与应用：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)、[机器学习与最优化](intro.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 7 讲「牛顿法」，PDF p.1–53。

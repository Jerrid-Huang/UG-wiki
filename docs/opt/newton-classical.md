# 经典牛顿法与局部二次收敛

无约束优化的一阶方法只看梯度，牛顿法（Newton method）则同时使用海瑟矩阵（Hessian）提供曲率信息：它在当前点构造二次模型，并以该模型的最小点作为下一步。本页先用量化的命题说明梯度法为什么受条件数拖累，再导出牛顿方程与经典牛顿法，证明「正定二次函数上一步到达最优点」与「换基后点列只是被同一个矩阵拉回」两件结构性事实，最后在最优解附近证明局部 Q-二次收敛。

!!! tip "前置与后续"
    前置：[最优性条件](optimality.md)（$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 与二阶充分条件）、[凸函数](convex-functions.md)（海瑟矩阵正定与二阶判别），以及多元微积分中的二阶 Taylor 展开；[梯度下降法](gradient-descent.md) 给出步长、线搜索与条件数的细节。后续：海瑟矩阵不正定、初始点离最优解太远时的补救见[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)；把海瑟矩阵换成只由梯度差决定的近似矩阵见[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)；三页的总入口是概览[牛顿法](newton.md)。解方程背景见[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)。
    
## 1. 梯度法的困难与二阶信息

考虑无约束问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，$f$ 二阶连续可微。梯度下降法给出的迭代是 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla f(\boldsymbol{x}_k)$：它沿一阶最速下降方向前进，**只用到一阶信息**。当 $\nabla^2f(\boldsymbol{x})$ 的条件数较大时，它的收敛速度比较缓慢：等高线是狭长的椭球，负梯度方向与指向极小点的方向几乎正交，迭代点在「山谷」两侧来回折返。下面的命题把这个直觉变成可以计算的速率。

!!! abstract "命题 1.1（二次模型上梯度法的条件数依赖）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，特征值 $0<\lambda_1\le\cdots\le\lambda_n$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$，极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$，条件数 $\kappa=\lambda_n/\lambda_1$。取固定步长 $\alpha\in(0,2/\lambda_n)$ 的梯度下降从 $\boldsymbol{x}_0$ 出发，则 $\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$ 满足
    
    $$\boldsymbol{e}_{k+1}=(I-\alpha Q)\boldsymbol{e}_k,\qquad \|\boldsymbol{e}_k\|_2\le\Big(\max_{1\le i\le n}|1-\alpha\lambda_i|\Big)^k\|\boldsymbol{e}_0\|_2 .$$
    
    当取 $\alpha=2/(\lambda_1+\lambda_n)$ 时，最坏收缩率 $\max_i|1-\alpha\lambda_i|$ 取到最小值 $(\kappa-1)/(\kappa+1)$。
    
??? note "推导"
    **要证**：说明梯度下降的误差沿 $Q$ 的特征方向独立衰减，并求出使最坏收缩率最小的固定步长 $\alpha$ 与对应的收缩率。
    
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

把 $f$ 在 $\boldsymbol{x}_k$ 处作二阶 Taylor 展开：$f(\boldsymbol{x}_k+\boldsymbol{d})=f(\boldsymbol{x}_k)+\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}+\frac12\boldsymbol{d}^T\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}+o(\|\boldsymbol{d}\|^2)$。忽略高阶项，把右端当作 $\boldsymbol{d}$ 的函数并极小化，就得到牛顿方程。

!!! abstract "定义 2.1（牛顿方程与经典牛顿法）"
    设 $f$ 二阶连续可微，$\nabla^2f(\boldsymbol{x}_k)$ 对称。称线性方程组
    
    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}=-\nabla f(\boldsymbol{x}_k)$$
    
    为**牛顿方程**（Newton equation）；其解 $\boldsymbol{d}_k$ 称为**牛顿方向**（Newton direction），当 $\nabla^2f(\boldsymbol{x}_k)$ 非奇异时存在且唯一。若海瑟矩阵非奇异，则迭代
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$$
    
    在 $\alpha_k\equiv1$ 时称为**经典牛顿法**（classical Newton method）；一般的 $\alpha_k>0$ 见[阻尼牛顿法](newton-damped-inexact.md) 第 3 节。
    
牛顿法最初并非为优化而设，而是为解一般非线性方程组 $F(\boldsymbol{x})=\boldsymbol{0}$，迭代为 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-J_F(\boldsymbol{x}_k)^{-1}F(\boldsymbol{x}_k)$；取 $F=\nabla f$ 即退化到经典牛顿法，此时 Jacobi 矩阵就是海瑟矩阵。所以求凸问题的最小值，本质上是在解 $\nabla f(\boldsymbol{x})=\boldsymbol{0}$，两种视角的迭代完全一致。

## 3. 二次函数上的一步与仿射不变性

二次函数是唯一能把牛顿法一步走完的情形：因为二次模型对二次函数是精确的，牛顿方向直指极小点。本节把这句话写成命题，再证明牛顿法还有一条更强的结构性质——换一组基之后，点列只是被同一个矩阵拉回去。

!!! abstract "命题 3.1（正定二次函数上一步到达最优点）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$，$Q$ 对称正定。则从任意 $\boldsymbol{x}_0$ 出发，经典牛顿法第一步即得唯一极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$。
    
??? note "推导"
    **要证**：证明 $\boldsymbol{x}_1=\boldsymbol{x}^*$，即二次函数上牛顿方向直指极小点。
    
    **已知**：$f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$、$Q$ 对称正定（故可逆）、$\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$；定义 2.1 的牛顿方程 $\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$ 与经典牛顿法 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{d}_k$（即 $\alpha_k=1$）。
    
    **第一步（二次函数的梯度与海瑟都是常数）**：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}$、$\nabla^2f(\boldsymbol{x})=Q$ 都与 $\boldsymbol{x}$ 无关；又 $Q\boldsymbol{x}^*+\boldsymbol{b}=\boldsymbol{0}$，即 $\boldsymbol{x}^*$ 是驻点，而 $Q\succ0$ 使它成为唯一极小点（[最优性条件](optimality.md) 的定理 1.1）。
    
    **第二步（解牛顿方程）**：第一步给出 $Q\boldsymbol{d}_0=-(Q\boldsymbol{x}_0+\boldsymbol{b})$，$Q$ 可逆故解唯一：
    
    $$\boldsymbol{d}_0=-\boldsymbol{x}_0-Q^{-1}\boldsymbol{b}=\boldsymbol{x}^*-\boldsymbol{x}_0 .$$
    
    **第三步（一步迭代：$\boldsymbol{x}_0$ 被完全消掉）**：$\boldsymbol{x}_1=\boldsymbol{x}_0+\boldsymbol{d}_0=\boldsymbol{x}^*$，与初值 $\boldsymbol{x}_0$ 的取法无关。
    
    **结论**：正定二次函数上经典牛顿法第一步即到达唯一极小点。$\square$
    
!!! abstract "命题 3.2"
    设 $A\in\mathbb{R}^{n\times n}$ 可逆，$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$，并设两个点列沿途的海瑟矩阵都非奇异（否则牛顿方向无定义）。若 $\{\boldsymbol{x}_k\}$ 是 $f$ 的经典牛顿法点列，$\{\boldsymbol{y}_k\}$ 是 $\varphi$ 的经典牛顿法点列，且 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，则对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$。
    
??? note "证明"
    **要证**：对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$，即换基后牛顿点列只是被同一个 $A^{-1}$ 拉回去。
    
    **已知**：$A$ 可逆、$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$、$\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$；两个点列都由经典牛顿法（定义 2.1，$\alpha_k\equiv1$）产生，故各自的牛顿方向都存在（即默认 $\nabla^2f(\boldsymbol{x}_k)$ 与 $\nabla^2\varphi(\boldsymbol{y}_k)$ 非奇异，否则该步无定义）。
    
    **第一步（链式法则：$\varphi$ 的梯度与海瑟只是在 $f$ 的两边各夹一个 $A^T$ 与 $A$）**：$\nabla\varphi(\boldsymbol{y})=A^T\nabla f(A\boldsymbol{y})$、$\nabla^2\varphi(\boldsymbol{y})=A^T\nabla^2f(A\boldsymbol{y})A$；因 $A$ 可逆，$A^T\nabla^2f(A\boldsymbol{y})A$ 的非奇异性与 $\nabla^2f(A\boldsymbol{y})$ 的非奇异性等价，两步的可解性一致。
    
    **第二步（$\varphi$ 的牛顿方程左乘 $A^{-T}$ 就是 $f$ 的牛顿方程）**：设 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$，记 $\varphi$ 的牛顿方向为 $\boldsymbol{d}$，则 $A^T\nabla^2f(\boldsymbol{x}_k)A\boldsymbol{d}=-A^T\nabla f(\boldsymbol{x}_k)$；左乘可逆矩阵 $A^{-T}$ 得 $\nabla^2f(\boldsymbol{x}_k)(A\boldsymbol{d})=-\nabla f(\boldsymbol{x}_k)$，与 $f$ 的牛顿方程比较即知 $A\boldsymbol{d}$ 就是 $f$ 的牛顿方向，即 $A\boldsymbol{d}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$，故 $\boldsymbol{d}=A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)$。
    
    **第三步（归纳：一步保持「拉回」关系）**：$\boldsymbol{y}_{k+1}=\boldsymbol{y}_k+\boldsymbol{d}=A^{-1}\boldsymbol{x}_k+A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)=A^{-1}\boldsymbol{x}_{k+1}$；结合初值 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，归纳得对一切 $k\ge0$ 成立。
    
    **结论**：$\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$ 对一切 $k\ge0$ 成立，故牛顿法的迭代次数与收敛速度不随坐标变换而变。$\square$
    
仿射不变性的含义是：把变量换一组基，牛顿法的点列只是被同一个 $A^{-1}$ 拉回去，迭代次数与收敛速度都不变；梯度法没有这个性质，它的快慢依赖坐标系的选择（命题 1.1 中的 $\kappa$ 就是这种依赖的度量）。不过牛顿法只是**局部**方法：初始点离最优解太远时可能不收敛，例如[例 1](newton-damped-inexact.md) 中迭代点在 $0$ 与 $1$ 之间无限循环。

## 4. 局部二次收敛

牛顿法收敛得非常快，但实际使用中有三处限制：初始点 $\boldsymbol{x}_0$ 必须离最优解充分近；$\nabla^2f(\boldsymbol{x}^*)$ 需要正定，半正定时可能退化为 Q-线性收敛；海瑟矩阵条件数较高时，对初值的要求更苛刻。第一条限制的来源正是下面的局部定理。

!!! abstract "定理 4.1"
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
    
两个结论出自同一个机制：牛顿步把 $\nabla f$ 的一阶偏差精确消掉，剩下的只是海瑟矩阵的变化率乘上二次小量，故误差每步「平方」。常数中的 $\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|$ 与 $L$ 决定了初值邻域的大小：条件数越大，允许的初值范围越小，这正是第三条限制的定量形式。

## 例题

!!! example "例 1（逻辑回归的牛顿方向）"
    二分类逻辑回归的目标函数为 $\ell(\boldsymbol{x})=\frac1m\sum_{i=1}^m\ln\big(1+\exp(-b_i\boldsymbol{a}_i^T\boldsymbol{x})\big)+\lambda\|\boldsymbol{x}\|_2^2$。取 $m=1$、$\boldsymbol{a}_1=(1,2)^T$、$b_1=1$、$\lambda=0.1$，求 $\nabla\ell(\boldsymbol{0})$ 与 $\nabla^2\ell(\boldsymbol{0})$，并写出从 $\boldsymbol{0}$ 出发的牛顿方向。
    
??? note "解答"
    记 $p_i(\boldsymbol{x})=1/\big(1+\exp(-b_i\boldsymbol{a}_i^T\boldsymbol{x})\big)$，求导得 $\nabla\ell(\boldsymbol{x})=-\frac1m\sum_i(1-p_i)\boldsymbol{a}_i+2\lambda\boldsymbol{x}$ 与 $\nabla^2\ell(\boldsymbol{x})=\frac1m\sum_ip_i(1-p_i)\boldsymbol{a}_i\boldsymbol{a}_i^T+2\lambda\boldsymbol{I}$。在 $\boldsymbol{x}=\boldsymbol{0}$ 处 $\boldsymbol{a}_1^T\boldsymbol{x}=0$，故 $p_1=1/2$，
    
    $$\nabla\ell(\boldsymbol{0})=-\frac12(1,2)^T,\qquad \nabla^2\ell(\boldsymbol{0})=\frac14\begin{pmatrix}1&2\\2&4\end{pmatrix}+0.2\boldsymbol{I}=\begin{pmatrix}0.45&0.5\\0.5&1.2\end{pmatrix}.$$
    
    $2\lambda=0.2>0$ 使海瑟矩阵正定（若 $\lambda=0$，它只是秩一矩阵，牛顿方程无唯一解，这正是逻辑回归必须加正则项的原因之一）。解牛顿方程得
    
    $$\boldsymbol{d}_0=-\nabla^2\ell(\boldsymbol{0})^{-1}\nabla\ell(\boldsymbol{0})=\Big(\frac{10}{29},\frac{20}{29}\Big)^T\approx(0.345,0.690)^T .$$
    
    由于目标函数只通过 $\boldsymbol{a}_1^T\boldsymbol{x}$ 与 $\|\boldsymbol{x}\|^2$ 依赖 $\boldsymbol{x}$，最优点必平行于 $\boldsymbol{a}_1=(1,2)^T$，故 $\boldsymbol{d}_0$ 与 $\boldsymbol{x}^*$ 同向：一次牛顿步就把方向定准。真实数据上 $m$ 可达 $10^5$ 量级，不会显式形成 $m\times m$ 的权重矩阵，而是用 $\nabla^2\ell(\boldsymbol{x})$ 与向量的乘积做 Newton–CG，这就是数值实验中的常见做法（每步只做海瑟矩阵—向量积，见[非精确牛顿法](newton-damped-inexact.md)）。
    
## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}$，$Q=\operatorname{diag}(1,100)$。由命题 1.1 求梯度法最优固定步长的最坏收缩率，并估计把误差降低 $10^6$ 倍所需的步数。
2. 同一个目标函数上若改用经典牛顿法，需要几步？说明理由，并指出这个步数与条件数是否有关。

??? note "习题答案"
    **1.** $\kappa=100$，收缩率 $(\kappa-1)/(\kappa+1)=99/101\approx0.9802$。由 $0.9802^k\le10^{-6}$ 得 $k\ge\ln10^6/\ln(101/99)\approx691$ 步。
    
    **2.** 经典牛顿法对正定二次函数一步到达最优点（命题 3.1）：牛顿方向由 $Q$ 本身定出，迭代次数与条件数无关。
    
## 相关页面

- 概览：[牛顿法](newton.md)
- 同组：[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)、[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)
- 栏目索引：[最优化](index.md)
- 前置：[最优性条件](optimality.md)、[凸函数](convex-functions.md)、[梯度下降法](gradient-descent.md)
- 对照：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)
- 应用：[机器学习与最优化](intro.md)

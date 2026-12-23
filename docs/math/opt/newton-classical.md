# 经典牛顿法与局部二次收敛

无约束优化的一阶方法只看梯度，海瑟矩阵（Hessian）条件数大时收敛缓慢；牛顿法（Newton method）同时使用它提供的曲率信息，在当前点构造二次模型并取模型的最小点作为下一步。
本页先量化一阶方法在二次模型上的条件数依赖，再导出牛顿方程与经典牛顿法，证明正定二次函数上一步到达最优点与仿射不变性，最后在最优解附近证明局部 Q-二次收敛。

!!! tip "前置与后续"
    前置：$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 与二阶条件见[最优性条件](optimality.md)，海瑟矩阵正定判别见[凸函数](convex-functions.md)，固定步长与条件数见[梯度下降法](gradient-descent.md)。
    后续：海瑟矩阵不正定或初始点过远时的补救见[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)，用梯度差近似海瑟矩阵见[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)；三页总入口是[牛顿法](newton.md)，解方程背景见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 一阶方法的条件数瓶颈

考虑无约束问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，$f$ 二阶连续可微。梯度下降法 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla f(\boldsymbol{x}_k)$（$\alpha_k>0$ 为步长）只用到一阶信息：当 $\nabla^2f(\boldsymbol{x})$ 的条件数较大时，等高线是狭长椭球，负梯度方向与指向极小点的方向接近正交，迭代在「山谷」两侧折返。

下面的命题把这个直觉写成可以计算的速率。

!!! abstract "命题 1.1（二次模型上梯度法的条件数依赖）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，特征值 $0<\lambda_1\le\cdots\le\lambda_n$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^\top Q\boldsymbol{x}+\boldsymbol{b}^\top\boldsymbol{x}$，极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$，条件数 $\kappa=\lambda_n/\lambda_1$。取固定步长 $\alpha\in(0,2/\lambda_n)$ 的梯度迭代 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha\nabla f(\boldsymbol{x}_k)$，从 $\boldsymbol{x}_0$ 出发，则 $\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$ 满足

    $$\boldsymbol{e}_{k+1}=(I-\alpha Q)\boldsymbol{e}_k,\qquad \|\boldsymbol{e}_k\|_2\le\Big(\max_{1\le i\le n}|1-\alpha\lambda_i|\Big)^k\|\boldsymbol{e}_0\|_2.$$

    当取 $\alpha=2/(\lambda_1+\lambda_n)$ 时，最坏收缩率 $\max_i|1-\alpha\lambda_i|$ 取到最小值 $(\kappa-1)/(\kappa+1)$。

??? note "推导"
    **要证**：$\boldsymbol{e}_{k+1}=(I-\alpha Q)\boldsymbol{e}_k$，$\|\boldsymbol{e}_k\|_2\le\big(\max_i|1-\alpha\lambda_i|\big)^k\|\boldsymbol{e}_0\|_2$，且 $\alpha=2/(\lambda_1+\lambda_n)$ 使最坏收缩率最小。

    **已知**：$Q$ 对称正定，特征值 $0<\lambda_1\le\cdots\le\lambda_n$，$\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$，$\kappa=\lambda_n/\lambda_1$；实对称矩阵有单位正交特征向量组；$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}$；$\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$；$\alpha\in(0,2/\lambda_n)$。

    **第一步（把梯度写成 $Q$ 乘误差）**：由 $\boldsymbol{b}=-Q\boldsymbol{x}^*$ 得 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$，故

    $$\boldsymbol{e}_{k+1}=\boldsymbol{e}_k-\alpha Q\boldsymbol{e}_k=(I-\alpha Q)\boldsymbol{e}_k.$$

    误差被一个与 $k$ 无关的矩阵反复作用。

    **第二步（沿特征方向分解）**：写 $\boldsymbol{e}_0=\sum_{i=1}^nc_i\boldsymbol{v}_i$，其中 $c_i=\boldsymbol{v}_i^\top\boldsymbol{e}_0$。由 $(I-\alpha Q)\boldsymbol{v}_i=(1-\alpha\lambda_i)\boldsymbol{v}_i$ 得 $\boldsymbol{e}_k=\sum_i(1-\alpha\lambda_i)^kc_i\boldsymbol{v}_i$；用单位正交性把范数平方拆开：

    $$\|\boldsymbol{e}_k\|_2^2=\sum_{i=1}^n(1-\alpha\lambda_i)^{2k}c_i^2\le\Big(\max_{1\le i\le n}|1-\alpha\lambda_i|\Big)^{2k}\|\boldsymbol{e}_0\|_2^2.$$

    **第三步（确定收敛条件与最坏收缩率）**：对一切 $i$ 有 $|1-\alpha\lambda_i|<1$ 等价于 $0<\alpha\lambda_i<2$，即 $\alpha<2/\lambda_n$。又 $\lambda\mapsto|1-\alpha\lambda|$ 是凸函数，最大值在区间端点取到，故

    $$\rho(\alpha)=\max_{1\le i\le n}|1-\alpha\lambda_i|=\max\{|1-\alpha\lambda_1|,\ |1-\alpha\lambda_n|\}.$$

    **第四步（求最优步长）**：在 $\alpha\in(0,2/(\lambda_1+\lambda_n)]$ 上 $1-\alpha\lambda_1\ge0$、$1-\alpha\lambda_n\le0$，前者随 $\alpha$ 递减、后者递增，故 $\rho$ 在两者相等处最小。由 $1-\alpha\lambda_1=\alpha\lambda_n-1$ 解得 $\alpha=2/(\lambda_1+\lambda_n)$，且更大的 $\alpha$ 只会让 $\alpha\lambda_n-1$ 继续增大。代入得

    $$\rho(\alpha)=\frac{\lambda_n-\lambda_1}{\lambda_1+\lambda_n}=\frac{\kappa-1}{\kappa+1}.$$

    **结论**：$\|\boldsymbol{e}_k\|_2\le\big(\frac{\kappa-1}{\kappa+1}\big)^k\|\boldsymbol{e}_0\|_2$；$\kappa=1$ 时一步收敛，$\kappa\gg1$ 时要把误差压到 $\varepsilon$ 需 $\mathcal{O}(\kappa\log(1/\varepsilon))$ 步。$\square$

命题 1.1 说明一阶方法的收缩率由两个端点特征值决定：$\kappa=1$ 时一步收敛，$\kappa\gg1$ 时 $(\kappa-1)/(\kappa+1)$ 接近 $1$。要摆脱这个依赖，就不能只沿负梯度方向走，而要让迭代方向自带尺度——这正是牛顿法的出发点。

## 2. 牛顿方程与经典牛顿法

在 $\boldsymbol{x}_k$ 处把 $f$ 作二阶 Taylor 展开：

$$f(\boldsymbol{x}_k+\boldsymbol{d})=f(\boldsymbol{x}_k)+\nabla f(\boldsymbol{x}_k)^\top\boldsymbol{d}+\frac12\boldsymbol{d}^\top\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}+o(\|\boldsymbol{d}\|_2^2).$$

忽略高阶项，把右端当作 $\boldsymbol{d}$ 的二次函数极小化，就得到牛顿方程。

!!! abstract "定义 2.1（牛顿方程与经典牛顿法）"
    设 $f$ 二阶连续可微，$\nabla^2f(\boldsymbol{x}_k)$ 对称。称线性方程组

    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}=-\nabla f(\boldsymbol{x}_k)$$

    为**牛顿方程**（Newton equation），其解 $\boldsymbol{d}_k$ 为**牛顿方向**（Newton direction）；当 $\nabla^2f(\boldsymbol{x}_k)$ 非奇异时解存在且唯一。对步长 $\alpha_k>0$，迭代

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$$

    在 $\alpha_k\equiv1$ 时称为**经典牛顿法**（classical Newton method）；一般 $\alpha_k$ 的选取见[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)。

读法：牛顿方程正是二次模型的驻点条件；当 $\nabla^2f(\boldsymbol{x}_k)\succ0$ 时，牛顿方程的解就是该模型的最小点，$\alpha_k=1$ 的一步到达它。

牛顿法并非为优化而设：解非线性方程组 $F(\boldsymbol{x})=\boldsymbol{0}$ 的牛顿迭代为 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-J_F(\boldsymbol{x}_k)^{-1}F(\boldsymbol{x}_k)$，其中 $J_F$ 是 $F$ 的 Jacobi 矩阵；取 $F=\nabla f$ 即得经典牛顿法，此时 Jacobi 矩阵就是海瑟矩阵。因此求极小值等价于解 $\nabla f(\boldsymbol{x})=\boldsymbol{0}$；解方程背景见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 3. 二次函数上的一步与仿射不变性

二次模型对二次函数是精确的，所以牛顿方向直指极小点；换一组变量基后，牛顿点列也只是被同一个矩阵拉回去。前者说明牛顿法为什么不受条件数拖累，后者是**仿射不变性**（affine invariance）：换基不改变迭代次数与收敛速度。下一节将证明，最优解附近还有 Q-二次收敛。

!!! abstract "命题 3.1（正定二次函数上一步到达最优点）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^\top Q\boldsymbol{x}+\boldsymbol{b}^\top\boldsymbol{x}$，$Q$ 对称正定。则从任意 $\boldsymbol{x}_0$ 出发，经典牛顿法第一步即得到唯一极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$。

??? note "推导"
    **要证**：从任意 $\boldsymbol{x}_0$ 出发，经典牛顿法第一步得到 $\boldsymbol{x}_1=\boldsymbol{x}^*$。

    **已知**：$f(\boldsymbol{x})=\frac12\boldsymbol{x}^\top Q\boldsymbol{x}+\boldsymbol{b}^\top\boldsymbol{x}$，$Q$ 对称正定，$\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$；定义 2.1 中 $\alpha_k\equiv1$ 的迭代。

    **第一步（梯度、海瑟矩阵与极小点）**：$\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}$、$\nabla^2f(\boldsymbol{x})=Q$。由 $Q\boldsymbol{x}^*+\boldsymbol{b}=\boldsymbol{0}$ 得 $f(\boldsymbol{x})=f(\boldsymbol{x}^*)+\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^\top Q(\boldsymbol{x}-\boldsymbol{x}^*)$，故 $Q\succ0$ 使 $\boldsymbol{x}^*$ 为唯一极小点。

    **第二步（解牛顿方程）**：第一步给出 $Q\boldsymbol{d}_0=-(Q\boldsymbol{x}_0+\boldsymbol{b})$，由 $Q$ 可逆得

    $$\boldsymbol{d}_0=-\boldsymbol{x}_0-Q^{-1}\boldsymbol{b}=\boldsymbol{x}^*-\boldsymbol{x}_0.$$

    **第三步（一步迭代）**：$\boldsymbol{x}_1=\boldsymbol{x}_0+\boldsymbol{d}_0=\boldsymbol{x}^*$，与初值 $\boldsymbol{x}_0$ 无关。

    **结论**：正定二次函数上经典牛顿法第一步即到达唯一极小点。$\square$

命题 3.1 说明二次目标上的牛顿步一步消掉初值误差，迭代次数与条件数无关；对一般目标，下一节证明牛顿法只在最优解附近才保证 Q-二次收敛。

牛顿法还有一条坐标无关的结构性质。

!!! abstract "命题 3.2（仿射不变性）"
    设 $A\in\mathbb{R}^{n\times n}$ 可逆，$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$，且两个点列沿途的海瑟矩阵都非奇异。若 $\{\boldsymbol{x}_k\}$ 是 $f$ 的经典牛顿点列，$\{\boldsymbol{y}_k\}$ 是 $\varphi$ 的经典牛顿点列，且 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，则对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$。

??? note "证明"
    **要证**：对一切 $k\ge0$ 有 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$。

    **已知**：$\varphi(\boldsymbol{y})=f(A\boldsymbol{y})$，$A$ 可逆；两个点列都由经典牛顿法（定义 2.1，$\alpha_k\equiv1$）产生，且沿途海瑟矩阵非奇异；链式法则。

    **第一步（链式法则）**：$\nabla\varphi(\boldsymbol{y})=A^\top\nabla f(A\boldsymbol{y})$，$\nabla^2\varphi(\boldsymbol{y})=A^\top\nabla^2f(A\boldsymbol{y})A$。因 $A$ 可逆，$A^\top\nabla^2f(A\boldsymbol{y})A$ 非奇异当且仅当 $\nabla^2f(A\boldsymbol{y})$ 非奇异。

    **第二步（把 $\varphi$ 的牛顿方程化成 $f$ 的牛顿方程）**：设 $\boldsymbol{y}_k=A^{-1}\boldsymbol{x}_k$，$\varphi$ 的牛顿方向为 $\boldsymbol{d}$。由 $\nabla^2\varphi(\boldsymbol{y}_k)\boldsymbol{d}=-\nabla\varphi(\boldsymbol{y}_k)$ 得

    $$A^\top\nabla^2f(\boldsymbol{x}_k)A\boldsymbol{d}=-A^\top\nabla f(\boldsymbol{x}_k).$$

    左乘 $(A^\top)^{-1}$ 得 $\nabla^2f(\boldsymbol{x}_k)(A\boldsymbol{d})=-\nabla f(\boldsymbol{x}_k)$。由牛顿方程解的唯一性，$A\boldsymbol{d}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$，即 $\boldsymbol{d}=A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)$。

    **第三步（归纳）**：$\boldsymbol{y}_{k+1}=\boldsymbol{y}_k+\boldsymbol{d}=A^{-1}\boldsymbol{x}_k+A^{-1}(\boldsymbol{x}_{k+1}-\boldsymbol{x}_k)=A^{-1}\boldsymbol{x}_{k+1}$；结合 $\boldsymbol{y}_0=A^{-1}\boldsymbol{x}_0$，对一切 $k\ge0$ 成立。

    **结论**：换基后牛顿点列只被同一个 $A^{-1}$ 拉回，迭代次数与收敛速度不随坐标变换改变。$\square$

仿射不变性说明换一组基不改变迭代次数与收敛速度；梯度法没有这一性质，命题 1.1 的 $\kappa$ 正是它依赖坐标的度量。牛顿法只是**局部**方法：初始点离 $\boldsymbol{x}^*$ 太远时可能不收敛，[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 给出循环的例子并给出补救。

## 4. 局部 Q-二次收敛

牛顿法每步只需解一个线性方程组，但下面的结论只在 $\boldsymbol{x}^*$ 附近成立。实际使用中还有两处限制：$\nabla^2f(\boldsymbol{x}^*)$ 必须正定（半正定时可能退化为线性收敛）；条件数高时允许的初值邻域更小。

!!! abstract "定理 4.1（局部 Q-二次收敛）"
    设 $f$ 二阶连续可微，存在 $\boldsymbol{x}^*$ 的邻域 $N$ 与常数 $L>0$，使

    $$\|\nabla^2f(\boldsymbol{x})-\nabla^2f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$$

    对一切 $\boldsymbol{x},\boldsymbol{y}\in N$ 成立，其中矩阵范数取谱范数。若 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 且 $\nabla^2f(\boldsymbol{x}^*)\succ0$，则当 $\boldsymbol{x}_0$ 离 $\boldsymbol{x}^*$ 足够近时，经典牛顿点列 $\{\boldsymbol{x}_k\}$ 收敛到 $\boldsymbol{x}^*$，且
    1. $\{\boldsymbol{x}_k\}$ Q-二次收敛，具体地 $\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^*\|_2\le L\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|_2\|\boldsymbol{x}_k-\boldsymbol{x}^*\|_2^2$；
    2. $\{\|\nabla f(\boldsymbol{x}_k)\|_2\}$ Q-二次收敛到 $0$，具体地 $\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le2L\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|_2^2\|\nabla f(\boldsymbol{x}_k)\|_2^2$。

??? note "证明"
    **要证**：存在 $\delta_0>0$，当 $\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2\le\delta_0$ 时点列留在 $N$ 内并收敛，且两条误差估计成立。

    **已知**：$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$，$\nabla^2f(\boldsymbol{x}^*)\succ0$，$\nabla^2f$ 在 $N$ 上满足利普希茨条件；牛顿方向 $-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$（定义 2.1）；$\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{x}^*)=\int_0^1\nabla^2f(\boldsymbol{x}+t(\boldsymbol{x}^*-\boldsymbol{x}))(\boldsymbol{x}-\boldsymbol{x}^*)\,dt$；取 $\delta>0$ 使以 $\boldsymbol{x}^*$ 为心、半径 $\delta$ 的球含于 $N$。

    **第一步（写出误差递推）**：记 $\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}^*$。由 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$，

    $$\boldsymbol{e}_{k+1}=\boldsymbol{e}_k-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)=\nabla^2f(\boldsymbol{x}_k)^{-1}\Big[\nabla^2f(\boldsymbol{x}_k)\boldsymbol{e}_k-\big(\nabla f(\boldsymbol{x}_k)-\nabla f(\boldsymbol{x}^*)\big)\Big].$$

    **第二步（用利普希茨条件估计方括号）**：把梯度差写成积分，方括号等于 $\int_0^1\big[\nabla^2f(\boldsymbol{x}_k)-\nabla^2f(\boldsymbol{x}_k+t(\boldsymbol{x}^*-\boldsymbol{x}_k))\big]\boldsymbol{e}_k\,dt$；当 $\|\boldsymbol{e}_k\|_2\le\delta/3$ 时积分路径在 $N$ 内，两点的距离为 $t\|\boldsymbol{e}_k\|_2$，故

    $$\Big\|\nabla^2f(\boldsymbol{x}_k)\boldsymbol{e}_k-\big(\nabla f(\boldsymbol{x}_k)-\nabla f(\boldsymbol{x}^*)\big)\Big\|_2\le\int_0^1Lt\|\boldsymbol{e}_k\|_2^2\,dt=\frac L2\|\boldsymbol{e}_k\|_2^2.$$

    **第三步（逆矩阵在 $\boldsymbol{x}^*$ 附近一致有界）**：记 $B=\nabla^2f(\boldsymbol{x}^*)$、$M=\|B^{-1}\|_2$。由连续性取 $r>0$，使 $\|\boldsymbol{x}-\boldsymbol{x}^*\|\le r$ 时 $\|\nabla^2f(\boldsymbol{x})-B\|_2\le\frac1{2M}$；记 $E=\nabla^2f(\boldsymbol{x})-B$，则 $\|B^{-1}E\|_2\le\frac12$，由 $(B+E)^{-1}=(I+B^{-1}E)^{-1}B^{-1}$ 得

    $$\|\nabla^2f(\boldsymbol{x})^{-1}\|_2\le\frac{1}{1-\|B^{-1}E\|_2}M\le2M.$$

    于是取 $c=LM$、$\delta_0=\min\{\delta/3,r,(2c)^{-1}\}$，前三步给出 $\|\boldsymbol{e}_{k+1}\|_2\le c\|\boldsymbol{e}_k\|_2^2$。

    **第四步（归纳：点列留在 $N$ 内并收敛）**：若 $\|\boldsymbol{e}_k\|_2\le\delta_0$，则 $\|\boldsymbol{e}_{k+1}\|_2\le c\delta_0^2\le\frac{\delta_0}2$，故从 $\|\boldsymbol{e}_0\|_2\le\delta_0$ 归纳得 $\|\boldsymbol{e}_k\|_2\le\delta_0\le\delta/3$。令 $t_k=c\|\boldsymbol{e}_k\|_2$，则 $t_{k+1}\le t_k^2$、$t_0\le\frac12$，故 $t_k\le2^{-2^k}$，即 $\boldsymbol{e}_k\to\boldsymbol{0}$。

    **第五步（对梯度也做同样的积分估计）**：由牛顿方程与 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 得

    $$\nabla f(\boldsymbol{x}_{k+1})=\int_0^1\big[\nabla^2f(\boldsymbol{x}_k+t\boldsymbol{d}_k)-\nabla^2f(\boldsymbol{x}_k)\big]\boldsymbol{d}_k\,dt,$$

    故 $\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le\frac L2\|\boldsymbol{d}_k\|_2^2$；又 $\|\boldsymbol{d}_k\|_2\le2M\|\nabla f(\boldsymbol{x}_k)\|_2$（由 $\|\boldsymbol{e}_k\|_2,\|\boldsymbol{e}_{k+1}\|_2\le\delta_0$ 知 $\|\boldsymbol{d}_k\|_2\le2\delta_0$，故积分路径也在 $N$ 内），代入得

    $$\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le2LM^2\|\nabla f(\boldsymbol{x}_k)\|_2^2.$$

    **结论**：$\boldsymbol{x}_k\to\boldsymbol{x}^*$，且 $\|\boldsymbol{e}_{k+1}\|_2\le c\|\boldsymbol{e}_k\|_2^2$、$\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le2LM^2\|\nabla f(\boldsymbol{x}_k)\|_2^2$，即两类误差都按平方缩小。$\square$

证明的关键是牛顿步把 $\nabla f$ 的一阶偏差精确消掉，剩下的方括号由海瑟矩阵的利普希茨条件估成 $\mathcal{O}(\|\boldsymbol{e}_k\|_2^2)$，于是误差每步平方。常数 $L$ 与 $\|\nabla^2f(\boldsymbol{x}^*)^{-1}\|_2$ 共同决定允许的初值邻域：它们越大，要求的初值越靠近 $\boldsymbol{x}^*$。

## 例题

!!! example "例 1（逻辑回归的牛顿方向）"
    二分类逻辑回归的目标函数为

    $$\ell(\boldsymbol{x})=\frac1m\sum_{i=1}^m\ln\big(1+\exp(-b_i\boldsymbol{a}_i^\top\boldsymbol{x})\big)+\lambda\|\boldsymbol{x}\|_2^2.$$

    取 $m=1$、$\boldsymbol{a}_1=(1,2)^\top$、$b_1=1$、$\lambda=0.1$，求 $\nabla\ell(\boldsymbol{0})$ 与 $\nabla^2\ell(\boldsymbol{0})$，并写出从 $\boldsymbol{0}$ 出发的牛顿方向。

??? note "解答"
    记 $p_i(\boldsymbol{x})=1/\big(1+\exp(-b_i\boldsymbol{a}_i^\top\boldsymbol{x})\big)$。求导得

    $$\nabla\ell(\boldsymbol{x})=-\frac1m\sum_{i=1}^m(1-p_i(\boldsymbol{x}))b_i\boldsymbol{a}_i+2\lambda\boldsymbol{x},\qquad\nabla^2\ell(\boldsymbol{x})=\frac1m\sum_{i=1}^mp_i(\boldsymbol{x})(1-p_i(\boldsymbol{x}))\boldsymbol{a}_i\boldsymbol{a}_i^\top+2\lambda\boldsymbol{I}.$$

    在 $\boldsymbol{x}=\boldsymbol{0}$ 处 $p_1=1/2$，于是

    $$\nabla\ell(\boldsymbol{0})=-\frac12(1,2)^\top,\qquad\nabla^2\ell(\boldsymbol{0})=\frac14\begin{pmatrix}1&2\\2&4\end{pmatrix}+0.2\boldsymbol{I}=\begin{pmatrix}0.45&0.5\\0.5&1.2\end{pmatrix}.$$

    $2\lambda=0.2>0$ 使海瑟矩阵正定；若 $\lambda=0$，它只是秩一矩阵，牛顿方程无唯一解。解牛顿方程得

    $$\boldsymbol{d}_0=-\nabla^2\ell(\boldsymbol{0})^{-1}\nabla\ell(\boldsymbol{0})=\Big(\frac{10}{29},\frac{20}{29}\Big)^\top.$$

    目标函数只通过 $\boldsymbol{a}_1^\top\boldsymbol{x}$ 与 $\|\boldsymbol{x}\|_2^2$ 依赖 $\boldsymbol{x}$，故最优点必平行于 $\boldsymbol{a}_1$，牛顿方向与它同向。$m$ 很大时不必显式形成海瑟矩阵，只需做海瑟矩阵—向量积并用共轭梯度解牛顿方程（见[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)）。

!!! example "例 2（海瑟矩阵在极小点退化时失去二次收敛）"
    设 $f(x)=x^4$，极小点 $x^*=0$ 满足 $\nabla f(0)=0$，但 $\nabla^2f(0)=0$。取 $x_0\ne0$，写出经典牛顿迭代并判断收敛速率；说明定理 4.1 的哪条假设失效。

??? note "解答"
    $f'(x)=4x^3$、$f''(x)=12x^2$，故 $x\ne0$ 时

    $$x_{k+1}=x_k-\frac{4x_k^3}{12x_k^2}=\frac23x_k,$$

    从而 $x_k=(2/3)^kx_0$。误差每步只乘常数 $2/3$，是 Q-线性（不是 Q-二次）收敛。这里 $\nabla^2f(x^*)=0$ 只是半正定，定理 4.1 要求的 $\nabla^2f(\boldsymbol{x}^*)\succ0$ 失效，所以不能从该定理得到平方收敛。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^\top Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,100)$。由命题 1.1 求梯度法最优固定步长的最坏收缩率，并估计把误差降低 $10^6$ 倍所需的步数。
2. 同一个目标函数改用经典牛顿法需要几步？说明理由，并指出这个步数与条件数是否有关。

??? note "习题答案"
    **1.** $\kappa=100$，收缩率 $(\kappa-1)/(\kappa+1)=99/101\approx0.9802$。由 $0.9802^k\le10^{-6}$ 得 $k\ge\ln10^6/\ln(101/99)\approx691$。

    **2.** 经典牛顿法对正定二次函数一步到达最优点（命题 3.1）：牛顿方向由 $Q$ 与 $\nabla f$ 直接定出，迭代次数与条件数无关。

## 相关页面

- 概览：[牛顿法](newton.md)
- 同组：[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)、[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)
- 前置：[最优性条件](optimality.md)、[凸函数](convex-functions.md)、[梯度下降法](gradient-descent.md)
- 对照与应用：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[机器学习与最优化](intro.md)
- 栏目索引：[最优化](index.md)

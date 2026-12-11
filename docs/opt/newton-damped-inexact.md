# 阻尼、线搜索与非精确牛顿法

经典牛顿法的二次收敛是**局部**结论：初始点必须落在最优解附近，海瑟矩阵还必须正定。本页处理这两条限制的工程对策——先判断牛顿方向在什么条件下才是下降方向，再用线搜索把步长缩到「充分下降」的范围（阻尼牛顿法），最后允许牛顿方程只被近似求解（非精确牛顿法），把每步解一个线性方程组的代价降到若干次海瑟矩阵—向量积。

!!! tip "前置与后续"
    前置：[经典牛顿法与局部二次收敛](newton-classical.md) 中的牛顿方程（定义 2.1）、经典牛顿法与定理 4.1 的局部二次收敛；[梯度下降法](gradient-descent.md) 中的 Armijo 回溯与 Wolfe 准则。后续：[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md) 用梯度差近似海瑟矩阵，连海瑟矩阵都不再出现；三页的总入口是概览[牛顿法](newton.md)。求解牛顿方程所用的迭代法见 [Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)。
    
## 1. 局部定理之外的两个缺口

[经典牛顿法](newton-classical.md) 的定理 4.1 只保证初值充分靠近 $\boldsymbol{x}^*$ 时的 Q-二次收敛，它对「初始点很远」与「海瑟矩阵不正定」两种情况都没有说法；若海瑟矩阵在 $\boldsymbol{x}^*$ 处只是半正定，还可能退化为 Q-线性收敛。初始点较远时牛顿方向可能把迭代点抛到更差的位置，甚至像例 1 那样在两点间无限循环；而海瑟矩阵不正定时，牛顿方向甚至可能是上升方向。第 2 节把「方向对不对」变成可检查的命题，第 3 节用线搜索把「步子多大」交给一维搜索，第 4 节讨论海瑟矩阵不正定时怎么改方向，第 5 节则把「牛顿方程解得准不准」也变成可调的参数。

## 2. 牛顿方向的下降性

牛顿方向是牛顿方程的解，它是否下降完全由海瑟矩阵的谱决定。下面的命题把 $\boldsymbol{g}^T\boldsymbol{d}_k$ 写成谱分解下的一个求和，从而把「正定 $\Rightarrow$ 下降」变成逐项符号的判断。

!!! abstract "命题 2.1（牛顿方向的下降性）"
    设 $\nabla^2f(\boldsymbol{x}_k)$ 非奇异，$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)\ne\boldsymbol{0}$，$\boldsymbol{d}_k$ 为牛顿方向，则 $\boldsymbol{g}^T\boldsymbol{d}_k=-\boldsymbol{g}^T\nabla^2f(\boldsymbol{x}_k)^{-1}\boldsymbol{g}$。特别地，$\nabla^2f(\boldsymbol{x}_k)$ 正定时 $\boldsymbol{d}_k$ 必为下降方向；若 $\nabla^2f(\boldsymbol{x}_k)$ 有负特征值且 $\boldsymbol{g}$ 落在该负特征子空间内，则 $\boldsymbol{g}^T\boldsymbol{d}_k>0$，牛顿方向成为上升方向。
    
??? note "证明"
    **要证**：$\boldsymbol{g}^T\boldsymbol{d}_k=-\boldsymbol{g}^T\nabla^2f(\boldsymbol{x}_k)^{-1}\boldsymbol{g}$，并由此判断 $\boldsymbol{d}_k$ 何时是下降方向、何时是上升方向。
    
    **已知**：$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)\ne\boldsymbol{0}$、$Q:=\nabla^2f(\boldsymbol{x}_k)$ 非奇异且对称、牛顿方向 $\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$（定义 2.1）；实对称矩阵有正交特征分解 $Q=\sum_i\lambda_i\boldsymbol{v}_i\boldsymbol{v}_i^T$，故 $Q^{-1}=\sum_i\lambda_i^{-1}\boldsymbol{v}_i\boldsymbol{v}_i^T$。
    
    **第一步（沿特征基展开内积）**：写 $\boldsymbol{g}=\sum_ig_i\boldsymbol{v}_i$（$g_i=\boldsymbol{v}_i^T\boldsymbol{g}$），由 $\{\boldsymbol{v}_i\}$ 单位正交得 $\boldsymbol{g}^TQ^{-1}\boldsymbol{g}=\sum_i\lambda_i^{-1}g_i^2$；又 $\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$，故
    
    $$\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_{i=1}^n\frac{g_i^2}{\lambda_i}.$$
    
    **第二步（正定时每一项都非正，且至少一项严格为负 $\Rightarrow$ 下降）**：若一切 $\lambda_i>0$，则 $-\frac{g_i^2}{\lambda_i}\le0$；又 $\boldsymbol{g}\ne\boldsymbol{0}$ 保证某个 $g_i\ne0$，那一项严格为负，故 $\boldsymbol{g}^T\boldsymbol{d}_k<0$，即 $\boldsymbol{d}_k$ 是下降方向。
    
    **第三步（梯度落在负特征子空间时该项反号 $\Rightarrow$ 上升）**：若 $g_i=0$（$i\ne j$）而 $\lambda_j<0$，则求和式只剩 $-\frac{g_j^2}{\lambda_j}>0$，沿 $\boldsymbol{d}_k$ 走一小步目标函数上升，故此时牛顿方向不能配线搜索使用（须改用正定矩阵，见第 4 节末）。
    
    **结论**：$\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_ig_i^2/\lambda_i$：海瑟矩阵正定时牛顿方向下降，存在负特征值且梯度落在对应特征子空间时牛顿方向上升。$\square$
    
值得注意正定只是充分条件：若 $\boldsymbol{g}$ 恰好与全部负特征子空间正交，求和式里属于负特征值的项为零，$\boldsymbol{g}^T\boldsymbol{d}_k$ 仍然为负。但这一条依赖 $\boldsymbol{g}$ 的巧合，不能当作算法的前提——工程上宁可用第 4 节的正则化把海瑟矩阵改成正定的，从而每一步都由命题 2.1 保证下降。

## 3. 阻尼牛顿法

阻尼牛顿法把「走多远」从牛顿法里分离出来：方向仍取牛顿方向，步长交给一维搜索，于是即使初始点很远，函数值也不会被一个过大的牛顿步抬高。

!!! abstract "定义 3.1（阻尼牛顿法）"
    设 $\nabla^2f(\boldsymbol{x}_k)$ 正定。取 $\boldsymbol{d}_k=-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$，由线搜索（如 Armijo 或 Wolfe 准则）确定 $\alpha_k\in(0,1]$，令
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k ,$$
    
    称为**阻尼牛顿法**（damped Newton method），$\alpha_k$ 称为**阻尼步长**；$\alpha_k\equiv1$ 时即经典牛顿法。
    
由命题 2.1，正定海瑟矩阵保证 $\boldsymbol{d}_k$ 下降，线搜索才有意义；离最优点远时线搜索自动取小步长以获得充分下降，靠近最优点时牛顿方向已使二阶模型取极小，$\alpha_k=1$ 会被接受，故局部二次收敛速度不受影响。

限制 $\alpha_k\le1$ 有明确的含义：$\alpha_k=1$ 就是纯牛顿步，而 $\alpha_k<1$ 只是沿牛顿方向走一部分。Armijo 条件 $f(\boldsymbol{x}_k+\alpha\boldsymbol{d}_k)\le f(\boldsymbol{x}_k)+c_1\alpha\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$（$c_1\in(0,1)$）只要 $\boldsymbol{d}_k$ 是下降方向就必能在有限次缩步后满足，于是阻尼牛顿法不会出现例 1 那种函数值不降的循环。

## 4. 海瑟矩阵不正定：二次正则化

阻尼解决的是「方向对、步子太大」；方向本身不是下降方向时，只能换方向。常用做法是把 $\nabla^2f(\boldsymbol{x}_k)$ 换成 $\nabla^2f(\boldsymbol{x}_k)+\mu\boldsymbol{I}$（$\mu>0$ 足够大）：只要 $\mu>-\lambda_{\min}\big(\nabla^2f(\boldsymbol{x}_k)\big)$，正则化后的矩阵就正定，命题 2.1 于是保证新方向必为下降方向。自适应二次正则化牛顿法正是这一路线：$\mu$ 按上一步模型与真函数的吻合程度调节，吻合就减小、不吻合就增大；实现时每步都检查 $\boldsymbol{d}_k^T\nabla f(\boldsymbol{x}_k)<0$，不满足就加大 $\mu$ 重解。

还可以把「用正定矩阵替换海瑟矩阵」做到底：不再计算 $\nabla^2f(\boldsymbol{x}_k)$，而是用梯度差一步步更新一个正定近似矩阵，这正是下一页[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md) 的出发点。

## 5. 非精确牛顿法与强迫序列

维数很大时牛顿法还有两处困难：海瑟矩阵本身的计算、存储不易，求逆或 Cholesky 分解的代价也很高。折中办法是不精确求解牛顿方程。

!!! abstract "定义 5.1（非精确牛顿法）"
    用迭代法（如共轭梯度法）近似求解牛顿方程，记残差为 $\boldsymbol{r}_k$，即所得 $\boldsymbol{d}_k$ 满足
    
    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)+\boldsymbol{r}_k ,$$
    
    并要求终止条件 $\|\boldsymbol{r}_k\|\le\eta_k\|\nabla f(\boldsymbol{x}_k)\|$。这样的迭代称为**非精确牛顿法**（inexact Newton method），$\{\eta_k\}$ 称为**强迫序列**（forcing sequence）。
    
!!! abstract "定理 5.1"
    设 $f$ 二阶连续可微，$\nabla^2f(\boldsymbol{x}^*)$ 正定。在非精确牛顿法中：
    
    1. 若存在 $t<1$ 使 $0<\eta_k<t$，且初值充分靠近 $\boldsymbol{x}^*$、迭代最终收敛到 $\boldsymbol{x}^*$，则 $\nabla f(\boldsymbol{x}_k)$ Q-线性收敛到 $\boldsymbol{0}$；
    2. 若 $\lim_{k\to\infty}\eta_k=0$，则 $\nabla f(\boldsymbol{x}_k)$ Q-超线性收敛到 $\boldsymbol{0}$；
    3. 若 (1) 或 (2) 成立，$\nabla^2f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续且 $\eta_k=\mathcal{O}\big(\|\nabla f(\boldsymbol{x}_k)\|\big)$，则 $\nabla f(\boldsymbol{x}_k)$ Q-二次收敛到 $\boldsymbol{0}$。
    
$\eta_k$ 是一步线性求解允许的相对误差：它越小，牛顿方程的近似解越接近真解，收敛阶越高；(3) 中 $\eta_k$ 与梯度同阶，意味着靠近最优解时求解精度必须同步提高。实际实现常取 $\eta_k=\min\big(0.5,\sqrt{\|\nabla f(\boldsymbol{x}_k)\|}\big)$。与此配套的**线搜索 Newton–CG 法**用共轭梯度（见 [Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)）求解牛顿方程：每步只需海瑟矩阵—向量积 $\boldsymbol{p}_j^T\boldsymbol{B}_k\boldsymbol{p}_j$，无需求出或存储 $\nabla^2f$，故可做成 Hessian-free 方法；CG 迭代中若检测到 $\boldsymbol{p}_j^T\boldsymbol{B}_k\boldsymbol{p}_j\le0$（负曲率），就提前停机并返回 $\boldsymbol{z}_j$（$j=0$ 时退回 $-\nabla f(\boldsymbol{x}_k)$），再由线搜索定步长。

三条路线处理的是同一件事的不同环节，代价与保证可以并排看：

| 做法 | 每步代价 | 需要的前提 | 得到的保证 |
| :--- | :--- | :--- | :--- |
| 经典牛顿法 | 形成海瑟矩阵并解 $n$ 阶方程组，$\mathcal{O}(n^3)$ | 初值足够近、海瑟矩阵正定 | 局部 Q-二次收敛 |
| 阻尼牛顿法 | 同上再加一次一维线搜索 | 海瑟矩阵正定（或正则化后正定） | 方向必下降，函数值单调不增 |
| 非精确牛顿法 | 若干次海瑟矩阵—向量积 | 有高效的线性求解器 | 收敛阶由强迫序列 $\eta_k$ 决定 |

最后一行是维数很大时的关键：$\mathcal{O}(n^3)$ 的分解被换成若干次 $\mathcal{O}(n^2)$ 的矩阵—向量积，再配合[共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)就得到 Newton–CG。

## 例题

下面这个一维求根的例子说明局部性的实际后果：同一个函数、同一套公式，初值不同就从收敛变成循环。

!!! example "例 1（初值决定收敛还是循环）"
    用牛顿法求 $F(x)=x^3-2x+2=0$ 的根，即 $x_{k+1}=x_k-F(x_k)/F'(x_k)$，其中 $F'(x)=3x^2-2$。分别取 $x_0=1$ 与 $x_0=-3$，比较迭代点的走向。
    
??? note "解答"
    从 $x_0=1$ 出发：$F(1)=1$、$F'(1)=1$，故 $x_1=1-1/1=0$；又 $F(0)=2$、$F'(0)=-2$，故 $x_2=0-2/(-2)=1$。此后 $x_3=0$、$x_4=1$，迭代点被困在 $0$ 与 $1$ 之间，不收敛。
    
    从 $x_0=-3$ 出发：$F(-3)=-19$、$F'(-3)=25$，得 $x_1=-3+19/25=-2.24$，继续迭代依次为 $-1.875371$、$-1.776556$、$-1.769330$，收敛到 $x^*\approx-1.769292$。前几步误差 $0.47$、$0.11$、$0.007$、$3.8\times10^{-5}$，可见靠近根时误差按平方缩小。同一个函数、同一套公式，只因初值不同而一个收敛一个循环：牛顿法必须与「先把初值拉进收敛域」的手段（线搜索、先跑几步梯度法）配合使用。
    
## 习题

1. 设 $\nabla^2f(\boldsymbol{x}_k)$ 正定，$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)$。证明 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k\le-\|\boldsymbol{g}\|^2/\lambda_{\max}$。
2. 再证 $\|\boldsymbol{d}_k\|\le\|\boldsymbol{g}\|/\lambda_{\min}$，并据此说明条件数很大时牛顿步虽然下降却可能很长。
3. 设 $f(\boldsymbol{x})=x_1^2-x_2^2$，$\boldsymbol{x}_k=(0,1)^T$。求牛顿方向 $\boldsymbol{d}_k$ 与 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$，说明牛顿方向不是下降方向，并指出这对应命题 4.1 的哪一条。

??? note "习题答案"
    **1.** 由命题 2.1 的谱分解 $\boldsymbol{g}^T\boldsymbol{d}_k=-\sum_ig_i^2/\lambda_i$，而 $\lambda_i\le\lambda_{\max}$，故每项满足 $-g_i^2/\lambda_i\le-g_i^2/\lambda_{\max}$，求和得 $\boldsymbol{g}^T\boldsymbol{d}_k\le-\sum_ig_i^2/\lambda_{\max}=-\|\boldsymbol{g}\|^2/\lambda_{\max}$。
    
    **2.** 又 $\|\boldsymbol{d}_k\|=\|Q^{-1}\boldsymbol{g}\|\le\lambda_{\max}(Q^{-1})\|\boldsymbol{g}\|=\|\boldsymbol{g}\|/\lambda_{\min}$。条件数大时 $\lambda_{\min}$ 很小，步长可以远大于 $\|\boldsymbol{x}_k-\boldsymbol{x}^*\|$，一步就可能越过极小点，故需要阻尼牛顿（定义 3.1）。
    
    **3.** $\nabla f(\boldsymbol{x})=(2x_1,-2x_2)^T$，在 $(0,1)^T$ 处为 $(0,-2)^T$；$\nabla^2f=\operatorname{diag}(2,-2)$，解 $\operatorname{diag}(2,-2)\boldsymbol{d}=(0,2)^T$ 得 $\boldsymbol{d}_k=(0,-1)^T$，故 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k=0\cdot0+(-2)\cdot(-1)=2>0$，是上升方向。负特征值 $-2$ 对应特征向量 $(0,1)$，而梯度 $(0,-2)$ 正落在该负特征子空间内，对应命题 2.1 的最后一条。
    
## 相关页面

- 概览：[牛顿法](newton.md)
- 同组：[经典牛顿法与局部二次收敛](newton-classical.md)、[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)
- 栏目索引：[最优化](index.md)
- 前置：[梯度下降法](gradient-descent.md)（Armijo 回溯与 Wolfe 准则）、[最优性条件](optimality.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)
- 对照：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)

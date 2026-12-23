# 阻尼、线搜索与非精确牛顿法

经典牛顿法的二次收敛是局部结论：初值必须足够靠近最优解，且海瑟矩阵（Hessian）在迭代点正定（见[经典牛顿法与局部二次收敛](newton-classical.md) 的定理 4.1）。本页处理这两条限制的工程对策：用谱分解判定牛顿方向何时下降，用线搜索控制步长得到阻尼牛顿法，用二次正则化修复不正定的海瑟矩阵，再允许牛顿方程只被近似求解以降低每步代价。这些结论最终接到[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)：连海瑟矩阵都不必再显式形成。

!!! tip "前置与后续"
    前置：[经典牛顿法与局部二次收敛](newton-classical.md) 的牛顿方程（定义 2.1）与局部二次收敛定理 4.1，[梯度下降法](gradient-descent.md) 的 Armijo 回溯与 Wolfe 准则，[最优性条件](optimality.md) 的二阶最优性条件。后续：[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 用正定近似矩阵替代海瑟矩阵；求解牛顿方程的迭代法见 [Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)。本组入口见[牛顿法](newton.md)。

## 1. 局部定理之外的两个缺口

[经典牛顿法与局部二次收敛](newton-classical.md) 的定理 4.1 只保证初值充分靠近 $\boldsymbol{x}^*$ 时的局部 Q-二次收敛，对初始点很远与海瑟矩阵不正定两种情形都没有说法；海瑟矩阵在 $\boldsymbol{x}^*$ 处只是半正定时，还可能退化为 Q-线性收敛。第 2 节把「方向对不对」写成可检查的命题，第 3 节用线搜索控制「步子多大」，第 4 节用正则化修复不正定的海瑟矩阵，第 5 节把「牛顿方程解得准不准」也变成可调参数。

!!! abstract "定义 1.1（牛顿方向，回顾）"
    设 $\nabla^2f(\boldsymbol{x}_k)$ 可逆。称
    
    $$\boldsymbol{d}_k=-\nabla^2f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)$$
    
    为在 $\boldsymbol{x}_k$ 处的**牛顿方向**（Newton direction），它由[经典牛顿法与局部二次收敛](newton-classical.md) 定义 2.1 的牛顿方程唯一确定。

## 2. 牛顿方向的下降性

牛顿方向是否下降完全由 $\nabla^2f(\boldsymbol{x}_k)$ 的谱决定。下面的命题把内积写成谱分解下的求和，从而把「正定 $\Rightarrow$ 下降」变成逐项符号判断。

!!! abstract "命题 2.1（牛顿方向的下降性）"
    设 $Q:=\nabla^2f(\boldsymbol{x}_k)$ 非奇异且对称，$\boldsymbol{g}:=\nabla f(\boldsymbol{x}_k)\ne\boldsymbol{0}$，$\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$。若 $Q$ 的特征值为 $\lambda_1,\dots,\lambda_n$，则
    
    $$\boldsymbol{g}^{\top}\boldsymbol{d}_k=-\sum_{i=1}^n\frac{g_i^2}{\lambda_i},$$
    
    其中 $g_i=\boldsymbol{v}_i^{\top}\boldsymbol{g}$，$\{\boldsymbol{v}_i\}$ 为对应的单位正交特征向量。特别地，$Q$ 正定时 $\boldsymbol{g}^{\top}\boldsymbol{d}_k<0$，即 $\boldsymbol{d}_k$ 是下降方向（下降方向的定义见[最优性条件](optimality.md) 的定义 2.1）；若 $\boldsymbol{g}$ 落在某个负特征值的特征子空间内，则 $\boldsymbol{d}_k$ 是上升方向。

??? note "证明"
    **要证**：$\boldsymbol{g}^{\top}\boldsymbol{d}_k=-\sum_i g_i^2/\lambda_i$，并由此判下降与上升。

    **已知**：$Q$ 对称非奇异，有正交特征分解 $Q=\sum_i\lambda_i\boldsymbol{v}_i\boldsymbol{v}_i^{\top}$，故 $Q^{-1}=\sum_i\lambda_i^{-1}\boldsymbol{v}_i\boldsymbol{v}_i^{\top}$；$\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$。

    **第一步（沿特征基展开内积）**：写 $\boldsymbol{g}=\sum_i g_i\boldsymbol{v}_i$，由 $\{\boldsymbol{v}_i\}$ 单位正交得

    $$\boldsymbol{g}^{\top}\boldsymbol{d}_k=-\boldsymbol{g}^{\top}Q^{-1}\boldsymbol{g}=-\sum_{i=1}^n\frac{g_i^2}{\lambda_i}.$$

    **第二步（正定时判号）**：若一切 $\lambda_i>0$，则每项 $-g_i^2/\lambda_i\le0$；又 $\boldsymbol{g}\ne\boldsymbol{0}$ 保证某个 $g_i\ne0$，那一项严格为负，故 $\boldsymbol{g}^{\top}\boldsymbol{d}_k<0$。

    **第三步（负特征子空间上反号）**：若仅有 $g_j\ne0$ 且 $\lambda_j<0$，求和式只剩 $-g_j^2/\lambda_j>0$，故 $\boldsymbol{d}_k$ 是上升方向。

    **结论**：$\boldsymbol{g}^{\top}\boldsymbol{d}_k=-\sum_i g_i^2/\lambda_i$；$Q$ 正定时方向下降，梯度落在负特征子空间时方向上升。$\square$

正定只是充分条件：若 $\boldsymbol{g}$ 与全部负特征子空间正交，负特征值对应的项为零，方向仍下降。但这依赖 $\boldsymbol{g}$ 的巧合，算法上宁可用第 4 节的正则化保证 $Q$ 正定。

!!! abstract "命题 2.2（牛顿步的大小）"
    设 $Q:=\nabla^2f(\boldsymbol{x}_k)$ 正定，特征值为 $\lambda_{\min}\le\dots\le\lambda_{\max}$，$\boldsymbol{g}=\nabla f(\boldsymbol{x}_k)$，$\boldsymbol{d}_k=-Q^{-1}\boldsymbol{g}$。则
    
    $$\boldsymbol{g}^{\top}\boldsymbol{d}_k\le-\frac{\|\boldsymbol{g}\|_2^2}{\lambda_{\max}},\qquad \|\boldsymbol{d}_k\|_2\le\frac{\|\boldsymbol{g}\|_2}{\lambda_{\min}}.$$

??? note "证明"
    **要证**：上述两个界。

    **已知**：命题 2.1 的谱分解 $\boldsymbol{g}^{\top}\boldsymbol{d}_k=-\sum_i g_i^2/\lambda_i$，其中 $\lambda_{\min}\le\lambda_i\le\lambda_{\max}$；$\|Q^{-1}\|_2=1/\lambda_{\min}$。

    **第一步（方向性估计）**：每项 $-g_i^2/\lambda_i\le-g_i^2/\lambda_{\max}$，求和得 $\boldsymbol{g}^{\top}\boldsymbol{d}_k\le-\frac{\|\boldsymbol{g}\|_2^2}{\lambda_{\max}}$。

    **第二步（步长估计）**：$\|\boldsymbol{d}_k\|_2=\|Q^{-1}\boldsymbol{g}\|_2\le\lambda_{\max}(Q^{-1})\|\boldsymbol{g}\|_2=\frac{\|\boldsymbol{g}\|_2}{\lambda_{\min}}$。

    **结论**：条件数 $\kappa=\lambda_{\max}/\lambda_{\min}$ 大时，牛顿方向仍保证下降，但步长可以远大于到最优点的距离，一步就可能越过极小点；这正是第 3 节引入阻尼步长的原因。$\square$

## 3. 阻尼牛顿法

方向保证下降还不够：条件数大时牛顿步可能远长于到最优点的距离，直接把迭代点甩过极小点。阻尼牛顿法把「走多远」从牛顿法中分离出来，交给线搜索。

!!! abstract "定义 3.1（阻尼牛顿法）"
    设 $Q_k:=\nabla^2f(\boldsymbol{x}_k)$ 正定，$\boldsymbol{g}_k:=\nabla f(\boldsymbol{x}_k)$，取牛顿方向 $\boldsymbol{d}_k=-Q_k^{-1}\boldsymbol{g}_k$。取 $c_1\in(0,1)$，由 Armijo 条件
    
    $$f(\boldsymbol{x}_k+\alpha\boldsymbol{d}_k)\le f(\boldsymbol{x}_k)+c_1\alpha\boldsymbol{g}_k^{\top}\boldsymbol{d}_k$$
    
    或 Wolfe 准则确定**阻尼步长** $\alpha_k\in(0,1]$，令
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k.$$
    
    这一迭代称为**阻尼牛顿法**（damped Newton method）；$\alpha_k\equiv1$ 时就是经典牛顿法。

步长限制 $\alpha_k\le1$ 有明确含义：$\alpha_k=1$ 是纯牛顿步，而牛顿方向让二次模型取极小而非让 $f$ 取极小，远处纯牛顿步可能过长；线搜索则保证每一步都有充分下降。

!!! abstract "命题 3.1（Armijo 步长存在）"
    设 $f$ 在 $\boldsymbol{x}_k$ 可微，$\boldsymbol{d}_k$ 是下降方向（$\boldsymbol{g}_k^{\top}\boldsymbol{d}_k<0$）。则对任意 $c_1\in(0,1)$，存在 $\bar\alpha>0$，使一切 $\alpha\in(0,\bar\alpha]$ 满足上述 Armijo 条件。

??? note "证明"
    **要证**：存在 $\bar\alpha>0$，使 $0<\alpha\le\bar\alpha$ 时 $f(\boldsymbol{x}_k+\alpha\boldsymbol{d}_k)\le f(\boldsymbol{x}_k)+c_1\alpha\boldsymbol{g}_k^{\top}\boldsymbol{d}_k$。

    **已知**：$\varphi(\alpha):=f(\boldsymbol{x}_k+\alpha\boldsymbol{d}_k)$ 在 $0$ 处可导，$\varphi'(0)=\boldsymbol{g}_k^{\top}\boldsymbol{d}_k<0$；$c_1\in(0,1)$。

    **第一步（取与 $c_1$ 相关的邻域半径）**：由导数定义，$\frac{\varphi(\alpha)-\varphi(0)}{\alpha}\to\varphi'(0)$。取 $\varepsilon=(1-c_1)|\varphi'(0)|>0$，存在 $\bar\alpha>0$，使 $0<\alpha\le\bar\alpha$ 时 $\left|\frac{\varphi(\alpha)-\varphi(0)}{\alpha}-\varphi'(0)\right|<\varepsilon$。

    **第二步（化为 Armijo 不等式）**：此时 $\frac{\varphi(\alpha)-\varphi(0)}{\alpha}<\varphi'(0)+\varepsilon=\varphi'(0)+(1-c_1)(-\varphi'(0))=c_1\varphi'(0)$，即 $\varphi(\alpha)\le\varphi(0)+c_1\alpha\varphi'(0)$。

    **结论**：充分小的正步长必满足 Armijo 条件，故由命题 2.1，只要海瑟矩阵正定，阻尼牛顿法的线搜索不会因无步长可选而失败。$\square$

在最优解附近，牛顿方向让二次模型取极小，纯牛顿步会被线搜索接受；下面的命题给出这一事实的定量条件，从而阻尼不破坏局部二次收敛。

!!! abstract "命题 3.2（靠近最优解时接受纯牛顿步）"
    设 $f$ 二阶连续可微，$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$，$\nabla^2f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续（常数 $L$），$\nabla^2f(\boldsymbol{x}^*)$ 正定，$c_1\in(0,\tfrac12)$。则存在 $\boldsymbol{x}^*$ 的邻域，使其中任一点 $\boldsymbol{x}_k$ 的纯牛顿步（$\alpha=1$）满足 Armijo 条件。

??? note "证明"
    **要证**：$\boldsymbol{x}_k$ 充分靠近 $\boldsymbol{x}^*$ 时，$f(\boldsymbol{x}_k+\boldsymbol{d}_k)\le f(\boldsymbol{x}_k)+c_1\boldsymbol{g}_k^{\top}\boldsymbol{d}_k$。

    **已知**：$Q_k=\nabla^2f(\boldsymbol{x}_k)$ 在 $\boldsymbol{x}^*$ 附近正定，$\boldsymbol{d}_k=-Q_k^{-1}\boldsymbol{g}_k$，且 $\|\boldsymbol{d}_k\|_2\to0$ 当 $\boldsymbol{x}_k\to\boldsymbol{x}^*$；$\nabla^2f$ 局部 Lipschitz，常数 $L$。

    **第一步（带余项的二阶展开）**：在 $\boldsymbol{x}_k$ 处展开，得
    
    $$f(\boldsymbol{x}_k+\boldsymbol{d}_k)=f(\boldsymbol{x}_k)+\boldsymbol{g}_k^{\top}\boldsymbol{d}_k+\frac12\boldsymbol{d}_k^{\top}Q_k\boldsymbol{d}_k+R_k,\qquad |R_k|\le\frac{L}{6}\|\boldsymbol{d}_k\|_2^3.$$

    **第二步（把 Armijo 化为小步长条件）**：由 $\boldsymbol{g}_k^{\top}\boldsymbol{d}_k=-\boldsymbol{d}_k^{\top}Q_k\boldsymbol{d}_k$，Armijo 条件只需 $\frac12\boldsymbol{d}_k^{\top}Q_k\boldsymbol{d}_k+\frac{L}{6}\|\boldsymbol{d}_k\|_2^3\le(1-c_1)\boldsymbol{d}_k^{\top}Q_k\boldsymbol{d}_k$，即 $\frac{L}{6}\|\boldsymbol{d}_k\|_2\le(\tfrac12-c_1)\lambda_{\min}(Q_k)$，这里用了 $\boldsymbol{d}_k^{\top}Q_k\boldsymbol{d}_k\ge\lambda_{\min}(Q_k)\|\boldsymbol{d}_k\|_2^2$。

    **第三步（邻近时成立）**：$Q_k$ 正定且 $\lambda_{\min}(Q_k)$ 有正下界，而 $\|\boldsymbol{d}_k\|_2\to0$，故充分靠近 $\boldsymbol{x}^*$ 时第二步的充分条件成立。

    **结论**：靠近最优解时 $\alpha_k=1$ 被接受，故在[经典牛顿法与局部二次收敛](newton-classical.md) 定理 4.1 的假设下仍为局部 Q-二次收敛；额外代价只是一次一维搜索。$\square$

## 4. 海瑟矩阵不正定：二次正则化

若 $\nabla^2f(\boldsymbol{x}_k)$ 有负特征值，命题 2.1 说明牛顿方向可能不是下降方向，阻尼解决不了这个问题，必须换方向。最简单的修正是给海瑟矩阵加一个正的数量矩阵。

!!! abstract "定义 4.1（二次正则化牛顿方向）"
    设 $Q_k:=\nabla^2f(\boldsymbol{x}_k)$，$\mu\ge0$。称
    
    $$\boldsymbol{d}_k(\mu)=-(Q_k+\mu\boldsymbol{I})^{-1}\boldsymbol{g}_k,\qquad \boldsymbol{g}_k=\nabla f(\boldsymbol{x}_k)$$
    
    为**二次正则化牛顿方向**；若 $Q_k+\mu\boldsymbol{I}$ 正定，它就是矩阵 $Q_k+\mu\boldsymbol{I}$ 上的牛顿方向。

!!! abstract "命题 4.1（正则化后方向必下降）"
    设 $Q_k$ 对称，$\lambda_{\min}$ 为其最小特征值，取 $\mu>\max\{0,-\lambda_{\min}\}$。则 $Q_k+\mu\boldsymbol{I}$ 正定，从而 $\boldsymbol{d}_k(\mu)$ 是下降方向。

??? note "证明"
    **要证**：$\mu>\max\{0,-\lambda_{\min}\}$ 时 $Q_k+\mu\boldsymbol{I}$ 正定且 $\boldsymbol{d}_k(\mu)$ 下降。

    **已知**：$Q_k$ 对称，特征值均满足 $\lambda_i\ge\lambda_{\min}$；命题 2.1。

    **第一步（平移谱）**：$Q_k+\mu\boldsymbol{I}$ 的特征值为 $\lambda_i+\mu$；由 $\mu>-\lambda_{\min}$ 得 $\lambda_i+\mu\ge\lambda_{\min}+\mu>0$，故它正定。

    **第二步（套用下降性）**：按定义 4.1，$\boldsymbol{d}_k(\mu)$ 是以正定矩阵 $Q_k+\mu\boldsymbol{I}$ 代替 $Q_k$ 的牛顿方向；由命题 2.1，$\boldsymbol{g}_k^{\top}\boldsymbol{d}_k(\mu)<0$，即它是下降方向。

    **结论**：取 $\mu$ 超过负特征值的绝对值即可把牛顿方向变回下降方向。$\square$

$\mu$ 可以自适应调节：上一步二次模型与 $f$ 吻合得好就减小 $\mu$，不吻合就增大；实现时每步检查 $\boldsymbol{d}_k(\mu)^{\top}\boldsymbol{g}_k<0$，不满足就加大 $\mu$ 重解。把「用正定矩阵替换海瑟矩阵」做到底，就是下一组页面的拟牛顿法。

## 5. 非精确牛顿法与强迫序列

维数很大时，海瑟矩阵的形成与存储、牛顿方程的分解都很贵。折中是不精确求解牛顿方程，把每步的 $\mathcal{O}(n^3)$ 分解换成若干次海瑟矩阵—向量积。

!!! abstract "定义 5.1（非精确牛顿法与强迫序列）"
    用迭代法近似求解 $\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$，记残差为 $\boldsymbol{r}_k$，即
    
    $$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)+\boldsymbol{r}_k,$$
    
    终止条件为 $\|\boldsymbol{r}_k\|_2\le\eta_k\|\nabla f(\boldsymbol{x}_k)\|_2$，并令 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{d}_k$（也可再乘第 3 节的线搜索步长 $\alpha_k$）。这一迭代称为**非精确牛顿法**（inexact Newton method），$\{\eta_k\}$ 称为**强迫序列**（forcing sequence）。

!!! abstract "定义 5.2（Newton–CG 法）"
    设 $B_k:=\nabla^2f(\boldsymbol{x}_k)$。对牛顿方程 $B_k\boldsymbol{d}=-\boldsymbol{g}_k$ 用共轭梯度法迭代，记第 $j$ 步的搜索方向为 $\boldsymbol{p}_j$、当前近似解为 $\boldsymbol{z}_j$；当残差满足定义 5.1 的条件时取 $\boldsymbol{d}_k=\boldsymbol{z}_j$。若 $\boldsymbol{p}_j^{\top}B_k\boldsymbol{p}_j\le0$（负曲率），则提前停机并返回 $\boldsymbol{z}_j$，$j=0$ 时退回 $-\boldsymbol{g}_k$。这一迭代称为**Newton–CG 法**，它每步只需海瑟矩阵—向量积 $\boldsymbol{p}_j^{\top}B_k\boldsymbol{p}_j$，不必形成或存储 $B_k$；共轭梯度法的构造见 [Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)。

!!! abstract "定理 5.1（非精确牛顿法的局部收敛阶）"
    设 $f$ 二阶连续可微，$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$，$\nabla^2f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续，$\nabla^2f(\boldsymbol{x}^*)$ 正定，且 $0\le\eta_k<1$。非精确牛顿法取 $\alpha_k=1$ 时，若迭代点 $\boldsymbol{x}_k$ 充分靠近 $\boldsymbol{x}^*$，则
    
    $$\|\nabla f(\boldsymbol{x}_{k+1})\|_2\le\bigl(\eta_k+C\|\nabla f(\boldsymbol{x}_k)\|_2\bigr)\|\nabla f(\boldsymbol{x}_k)\|_2$$
    
    对某个常数 $C>0$ 成立。因此：$\eta_k\le t<1$ 时梯度 Q-线性收敛；$\eta_k\to0$ 时 Q-超线性收敛；$\eta_k=\mathcal{O}(\|\nabla f(\boldsymbol{x}_k)\|_2)$ 时 Q-二次收敛。

??? note "证明"
    **要证**：充分靠近 $\boldsymbol{x}^*$ 时 $\|\boldsymbol{g}_{k+1}\|_2\le(\eta_k+C\|\boldsymbol{g}_k\|_2)\|\boldsymbol{g}_k\|_2$，并由此读出三种速率。

    **已知**：$\boldsymbol{g}_k=\nabla f(\boldsymbol{x}_k)$，$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{d}_k$，$Q_k=\nabla^2f(\boldsymbol{x}_k)$ 满足 $Q_k\boldsymbol{d}_k=-\boldsymbol{g}_k+\boldsymbol{r}_k$ 与 $\|\boldsymbol{r}_k\|_2\le\eta_k\|\boldsymbol{g}_k\|_2$；$\nabla^2f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续，常数为 $L$；$\nabla^2f(\boldsymbol{x}^*)$ 正定，故在 $\boldsymbol{x}^*$ 的充分小邻域内 $Q_k$ 正定且 $\|Q_k^{-1}\|_2\le2\|Q_*^{-1}\|_2$，其中 $Q_*=\nabla^2f(\boldsymbol{x}^*)$。

    **第一步（Taylor 展开）**：由二阶 Taylor 公式与 $\nabla^2f$ 的 Lipschitz 性，
    
    $$\boldsymbol{g}_{k+1}=\boldsymbol{g}_k+Q_k\boldsymbol{d}_k+\int_0^1\bigl(\nabla^2f(\boldsymbol{x}_k+t\boldsymbol{d}_k)-Q_k\bigr)\boldsymbol{d}_k\,dt=\boldsymbol{r}_k+\boldsymbol{e}_k,$$
    
    其中 $\|\boldsymbol{e}_k\|_2\le\frac{L}{2}\|\boldsymbol{d}_k\|_2^2$。

    **第二步（用残差界控制步长）**：由 $\boldsymbol{d}_k=-Q_k^{-1}(\boldsymbol{g}_k-\boldsymbol{r}_k)$ 与 $0\le\eta_k<1$，得 $\|\boldsymbol{d}_k\|_2\le\|Q_k^{-1}\|_2(1+\eta_k)\|\boldsymbol{g}_k\|_2\le4\|Q_*^{-1}\|_2\|\boldsymbol{g}_k\|_2=:c\|\boldsymbol{g}_k\|_2$。代入第一步的界，得 $\|\boldsymbol{g}_{k+1}\|_2\le\eta_k\|\boldsymbol{g}_k\|_2+\frac{L}{2}c^2\|\boldsymbol{g}_k\|_2^2$，令 $C=Lc^2/2$ 即得主不等式。

    **第三步（分别读出速率）**：若 $\eta_k\le t<1$，限制 $\boldsymbol{x}_k$ 使 $C\|\boldsymbol{g}_k\|_2\le(1-t)/2$，则 $\|\boldsymbol{g}_{k+1}\|_2\le\frac{1+t}{2}\|\boldsymbol{g}_k\|_2$，为 Q-线性；若 $\eta_k\to0$，则对任意 $\varepsilon>0$ 最终 $\eta_k+C\|\boldsymbol{g}_k\|_2\le\varepsilon$，为 Q-超线性；若 $\eta_k=\mathcal{O}(\|\boldsymbol{g}_k\|_2)$，右端为 $\mathcal{O}(\|\boldsymbol{g}_k\|_2^2)$，为 Q-二次。

    **结论**：误差收缩因子是「求解相对精度 $\eta_k$」与「当前梯度大小」之和；把 $\eta_k$ 压到与梯度同阶就恢复二次收敛。$\square$

$\eta_k$ 是每步线性求解允许的相对误差，越小则解越准、收敛阶越高；实际实现常取 $\eta_k=\min\{0.5,\sqrt{\|\nabla f(\boldsymbol{x}_k)\|_2}\}$。

三种做法的代价与保证可以并排看：

| 做法 | 每步代价 | 需要的前提 | 得到的保证 |
| :--- | :--- | :--- | :--- |
| 经典牛顿法 | 形成海瑟矩阵并解 $n$ 阶方程组，$\mathcal{O}(n^3)$ | 初值足够近、海瑟矩阵正定 | 局部 Q-二次收敛 |
| 阻尼牛顿法 | 同上再加一次一维线搜索 | 海瑟矩阵正定（或正则化后正定） | 方向必下降，纯牛顿步在最优解附近被接受 |
| 非精确牛顿法 | 若干次海瑟矩阵—向量积 | 有高效的线性求解器 | 收敛阶由强迫序列 $\eta_k$ 决定 |

## 例题

!!! example "例 1（初值决定收敛还是循环）"
    用牛顿法求 $F(x)=x^3-2x+2=0$ 的根，迭代为 $x_{k+1}=x_k-F(x_k)/F'(x_k)$，其中 $F'(x)=3x^2-2$。分别取 $x_0=1$ 与 $x_0=-3$，比较迭代走向。

??? note "解答"
    从 $x_0=1$ 出发：$F(1)=1$、$F'(1)=1$，得 $x_1=0$；又 $F(0)=2$、$F'(0)=-2$，得 $x_2=1$。此后 $x_3=0$、$x_4=1$，迭代在 $0$ 与 $1$ 之间循环，不收敛。

    从 $x_0=-3$ 出发：$F(-3)=-19$、$F'(-3)=25$，得 $x_1=-2.24$，继续迭代依次为 $-1.875371$、$-1.776556$、$-1.769330$，收敛到 $x^*\approx-1.769292$；误差 $0.47$、$0.11$、$0.007$、$3.8\times10^{-5}$ 按平方缩小。同一个函数只因初值不同就一个收敛、一个循环，说明纯牛顿步需要线搜索或先跑几步梯度法把初值拉进收敛域。

!!! example "例 2（不正定的海瑟矩阵与正则化）"
    设 $f(\boldsymbol{x})=x_1^2-x_2^2$，$\boldsymbol{x}_k=(0,1)^{\top}$。求牛顿方向与 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k$，并取 $\mu=3$ 求正则化后的方向。

??? note "解答"
    $\nabla f(\boldsymbol{x})=(2x_1,-2x_2)^{\top}$，在 $(0,1)^{\top}$ 处为 $(0,-2)^{\top}$；$\nabla^2f=\operatorname{diag}(2,-2)$，解 $\operatorname{diag}(2,-2)\boldsymbol{d}=(0,2)^{\top}$ 得 $\boldsymbol{d}_k=(0,-1)^{\top}$。于是 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k=(-2)\cdot(-1)=2>0$，是上升方向；梯度 $(0,-2)$ 落在特征值 $-2$ 的特征子空间内，对应命题 2.1 的上升情形。

    取 $\mu=3>2=-\lambda_{\min}$，$Q_k+3\boldsymbol{I}=\operatorname{diag}(5,1)$ 正定，$\boldsymbol{d}_k(3)=-\operatorname{diag}(5,1)^{-1}(0,-2)^{\top}=(0,2)^{\top}$，于是 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k(3)=-4<0$，正则化把方向变回下降方向，对应命题 4.1。

## 习题

1. 设 $f(x)=x^2$，$x_k=1$，$\boldsymbol{d}_k=-2$，$c_1=1/4$。求使 Armijo 条件成立的 $\alpha\in(0,1]$ 的范围。
2. 设 $Q=\operatorname{diag}(2,8)$，某点处 $\boldsymbol{g}=(2,-4)^{\top}$，取残差 $\boldsymbol{r}=(0.1,-0.2)^{\top}$。验证 $\eta_k=0.06$ 时残差条件成立，求 $\boldsymbol{d}_k$，并对二次函数写出 $\boldsymbol{g}_{k+1}$ 与一次迭代的收缩率。

??? note "习题答案"
    **1.** $f(x_k+\alpha d_k)=(1-2\alpha)^2$，$\nabla f(x_k)^{\top}d_k=2\cdot(-2)=-4$，Armijo 条件为 $(1-2\alpha)^2\le1-\alpha$，即 $4\alpha^2-3\alpha\le0$。结合 $\alpha\in(0,1]$ 得 $0<\alpha\le3/4$。

    **2.** $\|\boldsymbol{r}\|_2=\sqrt{0.05}\approx0.2236$，$\|\boldsymbol{g}\|_2=\sqrt{20}\approx4.472$，$\eta_k\|\boldsymbol{g}\|_2\approx0.2683$，故残差条件成立。由 $Q\boldsymbol{d}=-\boldsymbol{g}+\boldsymbol{r}=(1.9,-3.8)^{\top}$ 得 $\boldsymbol{d}_k=(-0.95,0.475)^{\top}$。对二次函数 $\boldsymbol{g}_{k+1}=\boldsymbol{g}+Q\boldsymbol{d}_k=\boldsymbol{r}=(0.1,-0.2)^{\top}$，收缩率 $\|\boldsymbol{g}_{k+1}\|_2/\|\boldsymbol{g}\|_2=\sqrt{0.05}/\sqrt{20}\approx0.05$，小于 $\eta_k$。

## 相关页面

- 概览：[牛顿法](newton.md)
- 同组：[经典牛顿法与局部二次收敛](newton-classical.md)、[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)
- 对照：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)
- 栏目索引：[最优化](index.md)
